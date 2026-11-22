import subprocess, cv2
from pathlib import Path

FDIR = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\footage")

for name in ("eso_milkyway.mp4", "eso_lagoon.mp4"):
    src = FDIR / name
    tmp = FDIR / f"_trim_{name}"
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", "5.5", "-i", str(src), "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        str(tmp)
    ], check=True)
    tmp.replace(src)
    cap = cv2.VideoCapture(str(src))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    ok, bgr = cap.read()
    mean_b = float(bgr.mean()) if ok else -1
    cap.release()
    print(f"TRIMMED {name}: {w}x{h} @ {fps:.1f}fps, {nf/fps:.1f}s, frame0_mean={mean_b:.1f}")
