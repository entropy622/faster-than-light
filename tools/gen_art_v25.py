"""Generate 2 bespoke matte flat-cel 2D transparent Claude cutouts for 4:10-4:17 Riemann Finale:
"No, Claude flew, and danced, and sparkled near that finish line." — Lewent (2026.11.20)
- c25_claude_dance_a.png : Full-body weightless zero-gravity soaring ballet dance pose (all 4 margins clean!)
- c25_claude_dance_b.png : Full-body buoyant upward pirouette / starlight leap pose (all 4 margins clean!)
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
- Authentic Japanese 2D anime key-animation frame / genga-to-cel style (like Kyoto Animation or Studio Khara): thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO watercolor grain or paper noise, NO volumetric glow, NO floating sparkles/particles/equations/magic circles, NO lens flares, NO backgrounds!
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color, hairstyle, eye color, hair ribbon/sunburst ornament, Victorian blouse, black corset, white-and-black pleated skirt, white stockings, and black boots from the attached official ZipZipPipe reference sheet.
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO scenery, ZERO floating props, ZERO text, ZERO watermarks.
- FULL BODY WITH CLEAN MARGINS ON ALL FOUR SIDES (top, bottom, left, right): DO NOT clip hair, fingers, skirt, or boots against any edge!
"""

JOBS = [
    {
        "id": "c25_claude_dance_a",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Full-body 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, bright warm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, flowing white-and-black pleated skirt, white stockings, black heeled lace-up boots). "
            "POSE: Ethereal weightless zero-gravity soaring dance pose, floating gracefully diagonally upward toward the upper-left; her body arches lightly and joyously in mid-air like a celestial dancer gliding effortlessly through space, one slender arm reaching gracefully upward-left with open fingers, the other arm sweeping gracefully back in ballet balance, her pleated skirt and long vivid tangerine-orange hair billowing weightlessly in flowing anime ribbons, legs gracefully extended in an airy ballet attitude with pointed toes; radiant, transcendent, joyful gentle smile and sparkling warm amber eyes filled with pure mathematical wonder. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, FULL BODY cleanly framed inside all 4 borders, ZERO drawn sparkles/glow/background."
        ),
    },
    {
        "id": "c25_claude_dance_b",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Full-body 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, bright warm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, flowing white-and-black pleated skirt, white stockings, black lace-up boots). "
            "POSE: Graceful mid-air weightless waltz / pirouette spin in zero gravity, turning gently toward the viewer with her arms swept wide and buoyant like wings of light, head tilted slightly up with a serene luminous ecstatic smile as if dancing effortlessly across an invisible golden finish line; her long orange hair and white-and-black ruffled skirt swirl dynamically in a sweeping spiral arc around her, legs lightly bent in an airborne ballet leap. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, FULL BODY cleanly framed inside all 4 borders, ZERO drawn sparkles/glow/background."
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
