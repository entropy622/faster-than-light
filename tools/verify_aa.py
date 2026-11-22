import sys, cv2
from pathlib import Path
ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
sys.path.insert(0, str(ROOT / "mv"))
from core import to_u8
from scenes import render_frame

# 1. Native 1:1 1080p center crop of t=17.3 (matching user's screenshot 2!)
im1 = to_u8(render_frame(17.3))[:, :, ::-1]
crop1 = im1[260:740, 560:1360]
cv2.imwrite(str(ROOT / "preview" / "aa_verify_17s.jpg"), crop1, [cv2.IMWRITE_JPEG_QUALITY, 96])

# 2. Native 1:1 1080p crop of t=90.0 (matching user's screenshot 1!)
im2 = to_u8(render_frame(90.0))[:, :, ::-1]
crop2 = im2[120:860, 480:1680]
cv2.imwrite(str(ROOT / "preview" / "aa_verify_90s.jpg"), crop2, [cv2.IMWRITE_JPEG_QUALITY, 96])
print("Saved 1:1 AA verification crops!")
