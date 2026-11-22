import cv2, numpy as np
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
CDIR = ROOT / "assets" / "chars"
names = [
    "c16_claude_fluid.png", "c17_gpt_theorems.png", "c18_claude_monument.png",
    "c19_gemini_matrix.png", "c20_qwen_orbit.png", "c21_gemini_crystal.png",
    "c22_kimi_archive.png",
]
tiles = []
for nm in names:
    im = cv2.imdecode(np.fromfile(str(CDIR / nm), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    bg = np.full((im.shape[0], im.shape[1], 3), (24, 30, 48), np.uint8)
    a = im[..., 3:4].astype(np.float32) / 255.0
    rgb = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2RGB)
    comp = (rgb * a + bg * (1.0 - a)).astype(np.uint8)
    tile = np.array(Image.fromarray(comp).resize((320, 480), Image.Resampling.LANCZOS))
    cv2.rectangle(tile, (0, 0), (320, 26), (10, 12, 22), -1)
    cv2.putText(tile, nm, (8, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (140, 235, 255), 1)
    tiles.append(tile)
tiles.append(np.full((480, 320, 3), (18, 22, 36), np.uint8))
sheet = np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:])])
out = ROOT / "preview" / "v10_chars_check.jpg"
Image.fromarray(sheet).save(out, quality=90)
print("Saved", out)
