"""Fetch clean 1080p public-domain / CC / free-stock compute, data-center, GPU silicon, and neural architecture footage."""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2
import numpy as np

OUT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\footage")
PREV = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\preview")
OUT.mkdir(parents=True, exist_ok=True)
PREV.mkdir(parents=True, exist_ok=True)

CLIPS = [
    ("dc_corridor.mp4",    "ytsearch3:data center server room corridor blue lights free stock footage 4k no copyright", "*00:00:02-00:00:22"),
    ("gpu_silicon.mp4",    "ytsearch3:microchip processor cpu circuit board zoom macro free stock footage 4k no copyright", "*00:00:02-00:00:22"),
    ("fiber_compute.mp4",  "ytsearch3:fiber optic light data stream blue futuristic background free stock footage 4k no copyright", "*00:00:02-00:00:22"),
    ("neural_network.mp4", "ytsearch3:3d neural network particles glowing blue gold free stock footage 4k no copyright", "*00:00:02-00:00:22"),
    ("supercomputer.mp4",  "ytsearch3:supercomputer server racks glowing lights 4k free stock footage no copyright", "*00:00:02-00:00:22"),
]

def grab(item):
    fname, query, sec = item
    dst = OUT / fname
    if dst.exists() and dst.stat().st_size > 400_000:
        return fname, f"SKIP ({dst.stat().st_size/1e6:.1f} MB)"
    try:
        res = subprocess.run(
            [sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-json", query],
            capture_output=True, text=True, timeout=30
        )
        url, title, dur = None, "", 0
        for line in res.stdout.splitlines():
            if not line.strip():
                continue
            info = json.loads(line)
            d = info.get("duration") or 0
            u = info.get("url") or info.get("webpage_url")
            if u and not u.startswith("http"):
                u = f"https://www.youtube.com/watch?v={u}"
            if d >= 10:
                url, title, dur = u, info.get("title", ""), d
                break
        if not url:
            return fname, "NO RESULT"
        sec_use = f"*00:00:01-00:00:{min(int(dur)-1, 20):02d}" if dur < 24 else sec
        subprocess.run([
            sys.executable, "-m", "yt_dlp", "--no-playlist", "--quiet",
            "-f", "bestvideo[height<=1080][ext=mp4]/best[height<=1080][ext=mp4]/best[height<=1080]",
            "--download-sections", sec_use, "--force-keyframes-at-cuts",
            "-o", str(dst), url
        ], check=True, timeout=90)
        if dst.exists() and dst.stat().st_size > 100_000:
            return fname, f"OK ({dst.stat().st_size/1e6:.2f} MB) <- {title[:55]}"
        return fname, "EMPTY"
    except Exception as e:
        return fname, f"ERR: {e}"

with ThreadPoolExecutor(max_workers=4) as ex:
    for fn, st in ex.map(grab, CLIPS):
        print(f"  {fn:20s} -> {st}", flush=True)

# Build visual verification contact sheet (4 frames per clip!)
rows = []
for fname, _, _ in CLIPS:
    p = OUT / fname
    if not p.exists():
        continue
    cap = cv2.VideoCapture(str(p))
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cells = []
    for frac in (0.12, 0.36, 0.62, 0.86):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(max(0, min(n - 1, n * frac))))
        ok, fr = cap.read()
        if not ok:
            fr = np.zeros((216, 384, 3), np.uint8)
        else:
            fr = cv2.resize(fr, (384, 216), interpolation=cv2.INTER_AREA)
        cv2.rectangle(fr, (0, 0), (384, 22), (0, 0, 0), -1)
        cv2.putText(fr, f"{fname} ({w}x{h} {fps:.0f}fps) @{frac:.0%}", (6, 16),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.43, (140, 235, 255), 1)
        cells.append(fr)
    cap.release()
    rows.append(np.hstack(cells))

if rows:
    sheet_path = PREV / "v20_compute_footage_audit.jpg"
    cv2.imwrite(str(sheet_path), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
    print("WROTE AUDIT SHEET:", sheet_path)
