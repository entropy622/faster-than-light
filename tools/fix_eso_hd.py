import cv2, urllib.request, subprocess, re
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
FDIR = ROOT / "assets" / "footage"
HDR = {"User-Agent": "Mozilla/5.0"}

for fname, vid_id in [("eso_milkyway.mp4", "eso0932a"), ("eso_lagoon.mp4", "eso0936a")]:
    page = f"https://www.eso.org/public/videos/{vid_id}/"
    html = urllib.request.urlopen(urllib.request.Request(page, headers=HDR), timeout=20).read().decode("utf-8", "ignore")
    # Pick highest resolution clean direct video (hd_1080p25_screen > hd_and_apple > large > medium_podcast)
    url = None
    for pat in [
        r'https?://cdn\.eso\.org/videos/hd_1080p25_screen/[^\s"\']+\.(?:mp4|m4v)',
        r'https?://cdn\.eso\.org/videos/hd_and_apple/[^\s"\']+\.(?:mp4|m4v)',
        r'https?://cdn\.eso\.org/videos/large/[^\s"\']+\.(?:mp4|m4v)',
        r'https?://cdn\.eso\.org/videos/medium_podcast/[^\s"\']+\.(?:mp4|m4v)',
    ]:
        m = re.search(pat, html)
        if m:
            url = m.group(0)
            break
    print(f"{fname} <- {url}", flush=True)
    tmp = FDIR / f"_tmp_{fname}"
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=60) as r, open(tmp, "wb") as f:
        while True:
            ch = r.read(1 << 18)
            if not ch:
                break
            f.write(ch)
    out = FDIR / fname
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(tmp), "-t", "40", "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        str(out)
    ], check=True)
    tmp.unlink(missing_ok=True)
    cap = cv2.VideoCapture(str(out))
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()
    print(f"  DONE {fname}: {w}x{h} @ {fps:.1f}fps, {nf/fps:.1f}s", flush=True)
