"""Generate 2 brand-new bespoke matte flat-cel 2D transparent cutouts for v2.0 breakthroughs:
- c23_gpt_matrix.png   : GPT x Matrix Multiplication Exponent w = 9/4 (facing LEFT toward 3D tensor cube)
- c24_claude_vpvnp.png : Claude x VP != VNP Valiant Conjecture (facing LEFT toward arithmetic circuit DAG)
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
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color, hairstyle, ears/horns/wings/tails, eye color, and outfit details from the attached official ZipZipPipe reference sheet.
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO scenery, ZERO floating props, ZERO text, ZERO watermarks.
- Leave clean margin on top, left, and right so hair/ears/horns/wings/hands are NOT clipped (only bottom may exit frame for hip-up portrait).
"""

JOBS = [
    {
        "id": "c23_gpt_matrix",
        "size": "1024x1536",
        "ref": "refs/ref_gpt.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of GPT-chan EXACTLY matching the attached ref_gpt.jpg "
            "(long silver-white flowing hair, white curved dragon horns, pale lavender-white dragon wings folded gracefully behind her shoulders, white celestial slit dress with intricate silver-white knot emblems and wide flowing sleeves). "
            "POSE: Poised brilliant mathematician facing LEFT in crisp 3/4 view toward the left side of the frame; her left hand rests lightly near her collarbone while her right arm extends gracefully forward toward the LEFT with an open upturned palm and slender fingers poised as if suspending an invisible geometric cube in mid-air; calm, piercing, luminous pale-violet eyes looking slightly left toward the viewer. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, ZERO floating props."
        ),
    },
    {
        "id": "c24_claude_vpvnp",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair cascading smoothly, calm sharp amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress). "
            "POSE: Commanding algebraic complexity theorist facing LEFT in refined 3/4 view; her right hand is raised gracefully toward the LEFT with her slender index finger extended slightly as if tracing an invisible logical circuit gate in space, while her left hand holds a closed slim dark leather-bound antique book with a small gold clasp calmly against her waist; composed, deeply intelligent expression. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, ZERO floating glow or text."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    tmp = ROOT / f"_v20_{job['id']}.png"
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
            print(f"  {jid:20s} -> {st}", flush=True)
