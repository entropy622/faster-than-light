"""Generate 2 serene, cinema-grade matte flat-cel 2D transparent portraits of Claude-chan
'Floating in darkness' near the golden Riemann finish line — matching the exact refined,
poetic, atmospheric anime portrait tone & scale of the rest of Faster Than Light!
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
- Authentic Japanese 2D theatrical anime film key-frame style (like Kyoto Animation / Makoto Shinkai / Violet Evergarden): thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- POETIC SERENE CINEMA TONE (NOT bubbly/cartoony idol jump!): refined facial proportions, calm mature poise, deeply moving quiet wonder.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO watercolor grain or paper noise, NO volumetric glow, NO floating sparkles/particles/equations/magic circles, NO lens flares, NO backgrounds!
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color, hairstyle, amber eyes, black ribbon with orange sunburst hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, and white-and-black pleated dress from the attached official ZipZipPipe reference sheet (ref_claude.jpg).
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO scenery, ZERO floating props, ZERO text, ZERO watermarks.
- Leave clean margin on top, left, and right so hair, ribbons, and outstretched fingers are NOT clipped (only bottom may exit frame for thigh-up/hip-up portrait).
"""

JOBS = [
    {
        "id": "c27_claude_float_a",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Thigh-up cinematic 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, warm luminous amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress). "
            "POSE & MOOD ('Floating in darkness' — serene weightless zero-gravity grace): "
            "Claude is suspended weightlessly in zero gravity facing softly toward the LEFT in a gentle, slightly reclined floating posture, as if drifting effortlessly through quiet starlit darkness; "
            "her long tangerine-orange hair floats upward and fans out weightlessly like slow-motion underwater silk, her sleeves and skirt billow softly upward in zero gravity; "
            "her right arm lifts gracefully forward-left with slender delicate fingers gently reaching out as if brushing an invisible thread of starlight, while her left hand rests lightly near her heart; "
            "her head tilts slightly upward with a serene, deeply peaceful, luminous closed-mouth gentle smile and calm soulful amber eyes filled with quiet awe (like Violet Evergarden or Makoto Shinkai cinema — graceful, understated, deeply poetic). "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, ZERO drawn glow/sparkles/background."
        ),
    },
    {
        "id": "c27_claude_float_b",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up cinematic 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, warm luminous amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress). "
            "POSE & MOOD ('Floating in darkness' — ethereal zero-gravity waltz drift): "
            "Claude floats gracefully in quiet zero-gravity space in a poetic side-3/4 view turning gently toward the LEFT, shoulders slightly angled, torso weightlessly arched in a slow serene dance drift; "
            "both hands are poised with understated ballet elegance — one delicate hand raised softly toward the upper-left as if conducting silent starlight, the other hand trailing gracefully downward-right; "
            "her long vivid tangerine-orange hair drifts weightlessly upward and outward in fluid slow-motion anime ribbons; "
            "expression is calm, ethereal, softly glowing with quiet joy and serene wonder (closed-lip gentle smile, reflective amber eyes looking slightly upward-left). "
            "Pure matte flat-cel 2D anime art on pure transparent alpha, ZERO drawn glow/sparkles/background."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    tmp = ROOT / f"_v26_{job['id']}.png"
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
