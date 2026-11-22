"""Generate 6 new matte flat-cel 2D transparent solver cutouts matching official ZipZipPipe refs."""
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
        "id": "c10_gpt_solver",
        "size": "1024x1536",
        "ref": "refs/ref_gpt.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of GPT-chan EXACTLY matching the attached ref_gpt.jpg "
            "(long silver-white hair, white curved dragon horns, pale lavender-white dragon wings folded cleanly, white slit dress with subtle knot emblems). "
            "POSE: Dignified serene scholar-conductor facing RIGHT in 3/4 view; both graceful hands raised gently forward and slightly apart at chest level as if sculpting an invisible fluid vortex or geometric curve in space; "
            "calm, razor-focused wise pale-violet eyes gazing right in quiet concentration. Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c11_gemini_bio",
        "size": "1024x1536",
        "ref": "refs/ref_gemini.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Gemini-chan EXACTLY matching the attached ref_gemini.jpg "
            "(long wavy purple-blue gradient hair, fluffy purple-blue cat ears, twin golden four-pointed star hairpins on left side, heterochromia eyes right pink / left gold, deep navy cropped top with white detached sleeves, ruffled navy skirt, purple-pink cat tail). "
            "POSE: Quiet scientific wonder facing LEFT in 3/4 view; her right hand raised softly palm-up at shoulder height as if delicately observing an invisible molecular strand floating above her fingers, eyes serene and fascinated. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c12_grok_fusion",
        "size": "1024x1536",
        "ref": "refs/ref_grok.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Grok-chan EXACTLY matching the attached ref_grok.jpg "
            "(long golden-blonde wavy twin-tails with black bows, small golden crown, small black bat-wing temple clips, sharp sky-blue eyes, black-and-gold gothic Victorian dress with crimson collar lining and gold chain belt). "
            "POSE (NO WEAPON): Intense focused hard-sci-fi pose facing RIGHT in 3/4 view, NO halberd/axe; one hand extended confidently forward with fingers slightly splayed as if stabilizing an invisible magnetic plasma torus, serious determined fierce gaze (subtle confident smirk, NOT goofy). "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c13_claude_zeta_surface",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, calm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress). "
            "POSE: Solemn master mathematician facing RIGHT in clean 3/4 view; her right hand lifted gracefully with index fingertip extended gently forward as if tracing a formal mathematical proof along an invisible complex surface in space, left hand poised softly near her waist; "
            "deeply concentrated, poised, reverent expression. Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c14_claude_critical_orbit",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg "
            "(long vivid tangerine-orange hair, calm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress). "
            "POSE: Poetic contemplative side-profile / slight back-three-quarter view facing RIGHT into the distance, long orange hair and dark ribbons flowing gently in zero gravity, head tilted slightly up in quiet awe and solemn wonder (NO big smile — serene, hushed, sacred hard-sci-fi expression). "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
    {
        "id": "c15_deepseek_odyssey",
        "size": "1024x1536",
        "ref": "refs/ref_deepseek_turnaround.png",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of DeepSeek-chan EXACTLY matching the attached 3-view turnaround sheet "
            "(long wavy deep-blue hair fading lighter at tips, SMALL sleek blue whale side-fin ears tucked neatly at her temples — NOT large wings, white lace maid headdress, dark navy maid dress with white frilled apron and small blue whale emblem, blue whale tail). "
            "POSE: Serene quiet voyager facing LEFT in 3/4 view, extending one open hand gently forward as if guiding a constellation of open-weight reasoning streams through deep space, peaceful focused blue eyes. "
            "Pure matte flat-cel 2D anime art on pure transparent alpha."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    if out.exists() and out.stat().st_size > 20000:
        return job["id"], "skip"
    tmp = ROOT / f"_v9_{job['id']}.png"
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
