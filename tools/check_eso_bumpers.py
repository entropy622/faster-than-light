import cv2, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
FDIR = ROOT / "assets" / "footage"

rows = []
for name in ("eso_milkyway.mp4", "eso_lagoon.mp4"):
    cap = cv2.VideoCapture(str(FDIR / name))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    dur = nf / fps
    thumbs = []
    for sec in (0.5, 2.5, 4.5, 6.5, 8.5, dur - 6.0, dur - 3.0, dur - 0.5):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(max(0, min(nf - 1, sec * fps))))
        ok, bgr = cap.read()
        if ok:
            im = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).resize((240, 135), Image.Resampling.LANCZOS)
            dr = ImageDraw.Draw(im)
            dr.rectangle([0, 0, 120, 18], fill=(0, 0, 0))
            dr.text((4, 2), f"{name[:8]} {sec:.1f}s", fill=(255, 255, 140))
            thumbs.append(np.array(im))
    cap.release()
    rows.append(np.hstack(thumbs))

Image.fromarray(np.vstack(rows)).save(ROOT / "preview" / "eso_bumpers.jpg", quality=88)
print("Saved eso_bumpers.jpg")
