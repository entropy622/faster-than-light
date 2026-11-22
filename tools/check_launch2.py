import cv2, urllib.request, subprocess
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
FDIR = ROOT / "assets" / "footage"

# 1. Check nasa_night_launch.mp4 at 22s..29.5s to find clean engine ignition window
cap = cv2.VideoCapture(str(FDIR / "nasa_night_launch.mp4"))
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
thumbs = []
for sec in (8.0, 10.5, 12.5, 23.0, 25.0, 27.0, 28.5, 29.5):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(sec * fps))
    ok, bgr = cap.read()
    if ok:
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        im = Image.fromarray(rgb).resize((400, 225), Image.Resampling.LANCZOS)
        dr = ImageDraw.Draw(im)
        dr.rectangle([0, 0, 130, 22], fill=(0, 0, 0))
        dr.text((6, 4), f"t={sec:.1f}s", fill=(255, 255, 160))
        thumbs.append(np.array(im))
cap.release()
if len(thumbs) == 8:
    sheet = np.vstack([np.hstack(thumbs[:4]), np.hstack(thumbs[4:])])
    Image.fromarray(sheet).save(ROOT / "preview" / "launch_detail.jpg", quality=90)
    print("Saved launch_detail.jpg")

# 2. Try upgrading ESO clips to 1080p from cdn.eso.org/videos/hd_1080p25_screen/
for name, vid_id in [("eso_milkyway.mp4", "eso1242a"), ("eso_lagoon.mp4", "eso1803a")]:
    for folder in ("hd_1080p25_screen", "hd_and_apple"):
        ext = "mp4" if "1080p" in folder else "m4v"
        url = f"https://cdn.eso.org/videos/{folder}/{vid_id}.{ext}"
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as r:
                sz = int(r.headers.get("Content-Length", "0"))
                print(f"FOUND {url} ({sz/1e6:.1f} MB)")
                if 3_000_000 < sz < 120_000_000:
                    tmp = FDIR / f"_tmp_{name}"
                    urllib.request.urlretrieve(url, tmp)
                    # Trim to 40s clean H.264 mp4
                    out = FDIR / name
                    subprocess.run([
                        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                        "-i", str(tmp), "-t", "40", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                        str(out)
                    ], check=True)
                    tmp.unlink(missing_ok=True)
                    print(f"UPGRADED {name} to HD!")
                    break
        except Exception as e:
            print(f"skip {url}: {e}")
