import cv2
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
FDIR = ROOT / "assets" / "footage"

clips = sorted(FDIR.glob("*.mp4"))
rows = []
for p in clips:
    cap = cv2.VideoCapture(str(p))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    dur = nf / fps if fps > 0 else 0
    print(f"{p.name}: {w}x{h} @ {fps:.2f}fps, {dur:.1f}s, {p.stat().st_size/1e6:.2f}MB")
    if p.name in ("nasa_night_launch.mp4", "eso_milkyway.mp4", "eso_lagoon.mp4"):
        thumbs = []
        for frac in (0.12, 0.35, 0.60, 0.82):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(nf * frac))
            ok, bgr = cap.read()
            if ok:
                rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
                im = Image.fromarray(rgb).resize((400, 225), Image.Resampling.LANCZOS)
                dr = ImageDraw.Draw(im)
                dr.rectangle([0, 0, 260, 24], fill=(0, 0, 0))
                dr.text((6, 4), f"{p.name} t={dur*frac:.1f}s ({w}x{h})", fill=(255, 255, 160))
                thumbs.append(np.array(im))
        if thumbs:
            rows.append(np.concatenate(thumbs, axis=1))
    cap.release()

if rows:
    sheet = np.concatenate(rows, axis=0)
    out = ROOT / "preview" / "launch_check.jpg"
    Image.fromarray(sheet).save(out, quality=90)
    print("Saved:", out)
