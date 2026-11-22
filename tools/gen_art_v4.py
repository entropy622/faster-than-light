"""Regenerate fixed c07_grok.png (clean straight vertical X-halberd) and new c04_claude_climax.png (Singularity Approach)."""
import subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets")
CHARS = ROOT / "chars"

FLAT_CEL_STYLE = """CRITICAL ART STYLE (ANTI-AI-LOOK — MUST FOLLOW STRICTLY):
- Authentic Japanese 2D anime key-animation frame / genga-to-cel style (like Kyoto Animation, Shaft, or Studio Khara): thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO volumetric glow, NO floating sparkles/particles, NO lens flares, NO bokeh, NO painterly rendering, NO busy backgrounds!
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color, hairstyle, ears/accessories, eye color, and outfit details from the attached official ZipZipPipe reference image. Do NOT invent new ears or outfits.
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO gradients, ZERO shadows, ZERO floor, ZERO scenery.
- Leave clean margin on the top, left, and right so hair/weapon/ears are NOT clipped by the edges (only bottom may exit the frame for hip-up portraits).
- NO text, NO watermark, NO logos.
"""

JOBS = [
    {
        "id": "c07_grok",
        "size": "1024x1536",
        "ref": "refs/ref_grok.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Grok-chan EXACTLY matching the attached reference sheet: "
            "long golden-blonde wavy twin-tails tied with black bows, small black bat-wing hair clips at her temples, sharp sky-blue eyes with a fearless mischievous smirk (tiny fang), "
            "black-and-gold Victorian gothic dress with crimson inner lining and gold chain belt. "
            "POSE & WEAPON CRITICAL: Three-quarter view facing right, left hand confidently on hip, right hand gripping a PERFECTLY STRAIGHT, RIGID VERTICAL black-and-gold X-shaped halberd/spear standing cleanly upright beside her right side "
            "(the wooden/metal shaft MUST be ONE perfectly straight vertical line from bottom to top with ZERO bending and MUST NOT pass behind her neck or shoulders; keep the entire golden X-emblem axe head cleanly upright beside her right shoulder). "
            "Pure clean matte 2D cel animation look on pure transparent alpha."
        ),
    },
    {
        "id": "c04_claude_climax",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached reference sheet: "
            "long vivid orange hair, calm luminous amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuff embroidery, black lace-up corset waist, white-and-black pleated dress. "
            "POSE: Dramatic cinematic three-quarter view facing LEFT toward an unseen singularity horizon; her long orange hair and dark ribbon tails sweep gracefully backward in relativistic wind; "
            "she raises her open right hand gently forward and upward as if reaching out to touch a beam of starlight, expression awe-struck, serene, and deeply resolute. "
            "Pure clean matte 2D cel animation look on pure transparent alpha."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    tmp = ROOT / f"_v4_{job['id']}.png"
    if tmp.exists():
        tmp.unlink()
    prompt = (
        f"Use your image generation tool to create exactly ONE image, then copy the resulting PNG file to {tmp}. "
        f"Do nothing else. Reply only with the saved path.\n\n"
        f"IMAGE: {job['prompt']}\nAspect / size: {job['size']}.\n\n{FLAT_CEL_STYLE}"
    )
    args = [CODEX, "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", str(ROOT),
            "-c", 'model_reasoning_effort="low"', "-i", str(ROOT / job["ref"]), "-"]
    t0 = time.time()
    for attempt in range(3):
        p = subprocess.run(args, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if tmp.exists() and tmp.stat().st_size > 20000:
            im = cv2.imdecode(np.fromfile(str(tmp), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
            has_a = (im is not None and im.ndim == 3 and im.shape[2] == 4 and int((im[..., 3] < 20).sum()) > 10000)
            tmp.replace(out)
            return job["id"], f"ok {time.time() - t0:.0f}s shape={None if im is None else im.shape} real_alpha={has_a}"
        time.sleep(5)
    return job["id"], f"FAILED rc={p.returncode} {p.stderr[-300:]}"


with ThreadPoolExecutor(max_workers=2) as ex:
    for jid, st in ex.map(run_job, JOBS):
        print(jid, st, flush=True)
