"""Generate 2 bespoke matte flat-cel 2D transparent cutouts of Tencent Hunyuan-chan (混元娘)
in official ZipZipPipe aesthetic (incorporating Hunyuan's iconic cobalt-azure Mobius/Taiji infinity logo
& sleek neo-Chinese/celestial Tencent couture) for the 1:02.72-1:06.33 showcase slot!
"""
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2
import numpy as np

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets")
CHARS = ROOT / "chars"

FLAT_CEL_STYLE = """CRITICAL ART STYLE (ANTI-AI-LOOK — MUST FOLLOW STRICTLY):
- Authentic Japanese 2D anime key-animation frame / genga-to-cel style (like Kyoto Animation or Studio Khara) matching the exact flat-cel line weight, proportions, and refined elegance of the attached ZipZipPipe reference sheet (ref_deepseek.jpg is attached ONLY for exact drawing style, lineart thickness, and flat cel-shading consistency — DO NOT copy her whale hair or outfit; create a completely distinct, original character for Tencent Hunyuan!).
- Thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO watercolor grain or paper noise, NO volumetric glow, NO floating sparkles/particles/equations/magic circles, NO lens flares, NO backgrounds!
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO scenery, ZERO floating props, ZERO text, ZERO watermarks.
- Leave clean margin on top, left, and right so hair, ribbons, and hands are NOT clipped (only bottom may exit frame for hip-up portrait).
"""

JOBS = [
    {
        "id": "c26_hunyuan_a",
        "size": "1024x1536",
        "ref": "refs/ref_deepseek.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of an original graceful female anthropomorphism of 'Tencent Hunyuan' (混元娘, AI model girl) matching the exact refined anime lineart & flat cel-shading aesthetic of the attached reference sheet (DO NOT copy the reference character's whale features or outfit). "
            "CHARACTER DESIGN: Long flowing midnight-indigo hair fading subtly to bright glacier-azure at the tips, tied partially with a sleek silver-and-cyan Mobius infinity loop hair ornament (inspired by the iconic interlocking dual-loop Mobius / Taiji ribbon emblem); clear luminous sapphire-blue eyes; elegant modern neo-Chinese celestial sci-fi couture — a crisp pearl-white and deep Tencent royal-blue (#0052D9) tailored high-collar mandarin-inspired jacket with silver-cyan geometric Mobius infinity trim, sleek dark-navy swallowtail coattails, and a long translucent ice-cyan silk ribbon sash flowing gracefully around her waist and sleeves like an orbital Taiji flow. "
            "POSE: Poised, radiant cosmic architect facing LEFT in crisp 3/4 view toward the left side of the frame; her right hand extends gracefully forward toward the LEFT with delicate poised fingers as if sculpting an invisible 3D Mobius manifold in space, while her left hand rests lightly near her silk ribbon; calm, confident, warm intelligent smile. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, ZERO floating glow, props, or text."
        ),
    },
    {
        "id": "c26_hunyuan_b",
        "size": "1024x1536",
        "ref": "refs/ref_kimi.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of an original graceful female anthropomorphism of 'Tencent Hunyuan' (混元娘, AI model girl) matching the exact refined anime lineart & flat cel-shading aesthetic of the attached reference sheet (DO NOT copy the reference character's design). "
            "CHARACTER DESIGN: Sleek silver-white hair with vivid cobalt-blue (#0052D9) inner strands cascading smoothly past her shoulders, adorned with a geometric turquoise-and-royal-blue Mobius infinity twin-loop hairpin and subtle pearl-white ribbon; serene bright azure eyes; high-fashion futuristic neo-Chinese coat dress in crisp pearl-white, deep royal cobalt blue, and luminous cyan accents, featuring an asymmetric standing collar with a stylized interlocking infinity clasp at the chest, wide billowing sleeves lined in sky-cyan, and graceful dark-navy tuxedo-inspired waist pleats. "
            "POSE: Confident, serene visionary facing LEFT in 3/4 view; her right hand raised gracefully toward the LEFT with palm gently tilted upward as if cradling an invisible glowing orb of primordial unity, her left hand resting gracefully at her side; composed, intelligent, welcoming expression. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, ZERO floating glow, props, or text."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    tmp = ROOT / f"_v25_{job['id']}.png"
    if tmp.exists():
        tmp.unlink()
    prompt = (
        f"Use your image generation tool to create exactly ONE image, then copy the resulting PNG file to {tmp}. "
        f"Do nothing else. Reply only with the saved path.\n\n"
        f"IMAGE: {job['prompt']}\nAspect / size: {job['size']}.\n\n{FLAT_CEL_STYLE}"
    )
    args = [
        CODEX, "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", str(ROOT),
        "-c", 'model_reasoning_effort="low"', "-i", str(ROOT / job["ref"]), "-"
    ]
    t0 = time.time()
    for attempt in range(3):
        subprocess.run(args, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if tmp.exists() and tmp.stat().st_size > 20000:
            im = cv2.imdecode(np.fromfile(str(tmp), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
            has_a = (im is not None and im.ndim == 3 and im.shape[2] == 4 and int((im[..., 3] < 20).sum()) > 10000)
            tmp.replace(out)
            return job["id"], f"OK in {time.time() - t0:.1f}s (real_alpha={has_a}, shape={None if im is None else im.shape})"
    return job["id"], f"FAILED after {time.time() - t0:.1f}s"


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as ex:
        for jid, st in ex.map(run_job, JOBS):
            print(f"  {jid:22s} -> {st}", flush=True)
