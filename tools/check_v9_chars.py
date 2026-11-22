import cv2, numpy as np
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
CDIR = ROOT / "assets" / "chars"
names = [
    "c10_gpt_solver.png", "c11_gemini_bio.png", "c12_grok_fusion.png",
    "c13_claude_zeta_surface.png", "c14_claude_critical_orbit.png", "c15_deepseek_odyssey.png"
]
tiles = []
for nm in names:
    im = cv2.imdecode(np.fromfile(str(CDIR / nm), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    bg = np.full((im.shape[0], im.shape[1], 3), (24, 30, 48), np.uint8)
    a = im[..., 3:4].astype(np.float32) / 255.0
    rgb = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2RGB)
    comp = (rgb * a + bg * (1.0 - a)).astype(np.uint8)
    tile = np.array(Image.fromarray(comp).resize((340, 510), Image.Resampling.LANCZOS))
    cv2.rectangle(tile, (0, 0), (340, 28), (10, 12, 22), -1)
    cv2.putText(tile, nm, (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (140, 235, 255), 1)
    tiles.append(tile)
sheet = np.vstack([np.hstack(tiles[:3]), np.hstack(tiles[3:])])
out = ROOT / "preview" / "v9_chars_check.jpg"
Image.fromarray(sheet).save(out, quality=90)
print("Saved", out)
