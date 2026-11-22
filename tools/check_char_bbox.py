import cv2, numpy as np
from pathlib import Path

CDIR = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\chars")
for p in sorted(CDIR.glob("*.png")):
    im = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    h, w = im.shape[:2]
    a = im[..., 3] > 20
    ys, xs = np.nonzero(a)
    if len(xs):
        print(f"{p.name}: {w}x{h}  bbox x=[{xs.min()},{xs.max()}] ({(xs.max()-xs.min())/w:.2f})  y=[{ys.min()},{ys.max()}] ({(ys.max()-ys.min())/h:.2f})  bottom_gap={h-1-ys.max()}")
