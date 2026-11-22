"""Renderer CLI for 'Faster Than Light' (2026 Singularity Ensemble PV).
Usage:
  python render.py sheet NAME t1 t2 ...
  python render.py full540 NAME [a-b ...]
  python render.py video [workers]
"""
import os, subprocess, sys, time
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from core import W, H, FPS, DURATION, OUT, PREV, AUDIO_DIR, to_u8
from scenes import render_frame

AUDIO = AUDIO_DIR / "ftl_uncut.wav"
CW, CH = 960, 540


def sheet(name, times):
    PREV.mkdir(parents=True, exist_ok=True)
    tw, th = 480, 270
    cols = 4
    cells = []
    for t in times:
        im = cv2.resize(to_u8(render_frame(float(t)))[:, :, ::-1], (tw, th), interpolation=cv2.INTER_AREA)
        cv2.rectangle(im, (0, 0), (105, 24), (0, 0, 0), -1)
        m, s = divmod(float(t), 60)
        cv2.putText(im, f"{int(m)}:{s:05.2f}", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (120, 230, 255), 1)
        cells.append(im)
    while len(cells) % cols != 0:
        cells.append(np.zeros((th, tw, 3), np.uint8))
    rows = [np.hstack(cells[i:i + cols]) for i in range(0, len(cells), cols)]
    out = PREV / f"{name}.jpg"
    cv2.imwrite(str(out), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print("wrote", out)


def _seg540(args):
    idx, path, f0, f1 = args
    if path.exists() and path.with_suffix(".done").exists():
        return idx, 0.0
    t0 = time.time()
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{CW}x{CH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
           "-pix_fmt", "yuv420p", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        fr = cv2.resize(to_u8(render_frame(f / FPS)), (CW, CH), interpolation=cv2.INTER_AREA)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    path.with_suffix(".done").write_text("ok")
    return idx, time.time() - t0


def full540(name, dirty_ranges=(), workers=12):
    segdir = OUT / "seg540"
    segdir.mkdir(parents=True, exist_ok=True)
    F1 = int(round(DURATION * FPS))
    chunk = 150
    jobs = [(i, segdir / f"seg_{i:03d}.mp4", f, min(F1, f + chunk))
            for i, f in enumerate(range(0, F1, chunk))]
    inv = 0
    for idx, path, f0, f1 in jobs:
        s0, s1 = f0 / FPS, f1 / FPS
        if any(s1 > a and s0 < b for a, b in dirty_ranges):
            for fp in (path, path.with_suffix(".done")):
                if fp.exists():
                    fp.unlink()
            inv += 1
    todo = sum(1 for _, p, _, _ in jobs if not (p.exists() and p.with_suffix(".done").exists()))
    print(f"full540: {inv} invalidated, {todo}/{len(jobs)} segments to render", flush=True)
    st = time.time()
    if todo > 0:
        with Pool(min(workers, todo), maxtasksperchild=3) as pool:
            for idx, dt in pool.imap_unordered(_seg540, jobs):
                if dt > 0:
                    print(f"seg540 {idx:03d} done in {dt:4.1f}s  elapsed {time.time()-st:5.0f}s", flush=True)
    lst = segdir / "list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for _, p, _, _ in jobs))
    out = OUT / "clips" / f"{name}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(out)
    ], check=True)
    print("wrote", out, f"total {time.time() - st:.0f}s", flush=True)


def _seg1080(args):
    idx, path, f0, f1 = args
    if path.exists() and path.with_suffix(".done").exists():
        return idx, 0.0
    t0 = time.time()
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15",
           "-pix_fmt", "yuv420p", "-tune", "grain", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(to_u8(render_frame(f / FPS)).tobytes())
    p.stdin.close()
    p.wait()
    path.with_suffix(".done").write_text("ok")
    return idx, time.time() - t0


def video(workers=12):
    segdir = OUT / "seg1080"
    segdir.mkdir(parents=True, exist_ok=True)
    F1 = int(round(DURATION * FPS))
    chunk = 150
    jobs = [(i, segdir / f"seg_{i:03d}.mp4", f, min(F1, f + chunk))
            for i, f in enumerate(range(0, F1, chunk))]
    st = time.time()
    with Pool(workers, maxtasksperchild=3) as pool:
        for n, (idx, dt) in enumerate(pool.imap_unordered(_seg1080, jobs), 1):
            print(f"seg1080 {idx:03d} done in {dt:5.1f}s  [{n}/{len(jobs)}]  elapsed {time.time()-st:5.0f}s", flush=True)
    lst = segdir / "list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for _, p, _, _ in jobs))
    out = OUT / "Faster_Than_Light_2026_1080p.mp4"
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", str(out)
    ], check=True)
    print("wrote", out, f"total {time.time() - st:.0f}s", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "sheet":
        sheet(sys.argv[2], [float(x) for x in sys.argv[3:]])
    elif cmd == "full540":
        name = sys.argv[2]
        ranges = [tuple(map(float, a.split("-"))) for a in sys.argv[3:] if "-" in a]
        full540(name, ranges)
    elif cmd == "video":
        video(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
