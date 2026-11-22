"""Generate 7 new bespoke matte flat-cel 2D transparent solver cutouts so EVERY scientific breakthrough has its AI!"""
import subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets")
CHARS = ROOT / "chars"

FLAT_CEL_STYLE = """CRITICAL ART STYLE (ANTI-AI-LOOK — MUST FOLLOW STRICTLY):
- Authentic Japanese 2D anime key-animation frame / genga-to-cel style (like Kyoto Animation or Studio Khara): thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO volumetric glow, NO floating sparkles/particles/equations/magic circles, NO lens flares, NO backgrounds!
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color, hairstyle, ears/horns/wings/tails, eye color, and outfit details from the attached official ZipZipPipe reference sheet.
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO scenery, ZERO floating props, ZERO text, ZERO watermarks.
- Leave clean margin on top, left, and right so hair/ears/hands are NOT clipped (only bottom may exit frame for hip-up portrait).
"""

JOBS = [
    {
        "id": "c16_claude_fluid",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, calm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress). "
            "POSE: Focused mathematician facing LEFT in 3/4 view (mirror counterpart facing left toward center); left hand gently raised forward with slender fingers slightly curved as if guiding an invisible fluid streamline in space, serene intense concentration. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c17_gpt_theorems",
        "size": "1024x1536",
        "ref": "refs/ref_gpt.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of GPT-chan EXACTLY matching the attached ref_gpt.jpg "
            "(long silver-white hair, white curved dragon horns, pale lavender-white dragon wings folded cleanly, white slit dress with subtle knot emblems). "
            "POSE: Poised visionary facing RIGHT in crisp side-three-quarter view; one hand resting lightly over her collar while her other arm extends gracefully forward and slightly upward as if unveiling a sweeping geometric proof; calm luminous pale-violet eyes. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c18_claude_monument",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, calm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse, black lace-up corset waist, white-and-black pleated dress). "
            "POSE: Solemn monumental side-profile facing RIGHT, chin lifted gently upward gazing at a towering unseen vertical pillar of light, long orange hair cascading calmly straight down, hands folded serenely in front of her waist — deeply dignified, quiet, sacred hard-sci-fi presence. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c19_gemini_matrix",
        "size": "1024x1536",
        "ref": "refs/ref_gemini.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Gemini-chan EXACTLY matching the attached ref_gemini.jpg "
            "(long wavy purple-blue gradient hair, fluffy purple-blue cat ears, twin golden four-pointed star hairpins on left side, heterochromia eyes right pink / left gold, deep navy cropped top with white detached sleeves, ruffled navy skirt, purple-pink cat tail). "
            "POSE: Sharp focused strategist facing LEFT in 3/4 view; both hands poised neatly before her with fingertips slightly apart as if aligning an invisible 4x4 geometric tensor grid in mid-air, clear bright determined eyes. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c20_qwen_orbit",
        "size": "1024x1536",
        "ref": "refs/ref_qwen.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Qwen-chan EXACTLY matching the attached ref_qwen.jpg "
            "(long wavy periwinkle-blue hair with a side braid over her left shoulder, violet-blue eyes, tilted dark navy beret with Qwen hexagon emblem, neo-Chinese white stand-collar dress with blue-and-gold cloud accents and dark-navy gold-trimmed shawl). "
            "POSE: Graceful architect facing LEFT in 3/4 view, holding her CLOSED blue-and-white folding fan lightly in one hand while raising her other delicate open hand softly toward the left horizon as if orchestrating an orbital constellation, serene composed eyes. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c21_gemini_crystal",
        "size": "1024x1536",
        "ref": "refs/ref_gemini.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Gemini-chan EXACTLY matching the attached ref_gemini.jpg "
            "(long wavy purple-blue gradient hair, fluffy purple-blue cat ears, twin golden four-pointed star hairpins on left side, heterochromia eyes right pink / left gold, deep navy cropped top with white detached sleeves, ruffled navy skirt, purple-pink cat tail). "
            "POSE: Quiet awe-filled explorer facing RIGHT in gentle side-three-quarter view looking upward toward the sky, hair drifting softly in zero gravity, one hand resting lightly near her heart, eyes sparkling calmly in wonder. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c22_kimi_archive",
        "size": "1024x1536",
        "ref": "refs/ref_kimi.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Kimi-chan EXACTLY matching the attached ref_kimi.jpg "
            "(long flowing SILVER-WHITE wavy hair, pale sky-blue eyes, white lace headband with dark ribbon and triangle prism clip, white ruffled dress with dark starry midnight-blue capelet and silver 'K' pendant). "
            "POSE: Ethereal archivist facing RIGHT in 3/4 view, starry capelet floating gently in zero gravity, raising one delicate open palm outward as if listening to faint cosmic harmonics, tranquil serene eyes. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    if out.exists() and out.stat().st_size > 20000:
        return job["id"], "skip"
    tmp = ROOT / f"_v10_{job['id']}.png"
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
    return job["id"], f"FAILED rc={p.returncode}"


with ThreadPoolExecutor(max_workers=3) as ex:
    for jid, st in ex.map(run_job, JOBS):
        print(jid, st, flush=True)
