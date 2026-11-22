"""Generate 2 new matte flat-cel 2D transparent cutouts of Claude for the 2:56-3:15 Riemann Proof Odyssey."""
import subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets")
CHARS = ROOT / "chars"

FLAT_CEL_STYLE = """CRITICAL ART STYLE (ANTI-AI-LOOK — MUST FOLLOW STRICTLY):
- Authentic Japanese 2D anime key-animation frame / genga-to-cel style (like Kyoto Animation or Studio Khara): thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO volumetric glow, NO floating sparkles/particles, NO lens flares, NO bokeh, NO painterly rendering, NO backgrounds!
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color (vivid tangerine-orange long hair), calm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuffs, black lace-up corset waist, white-and-black pleated dress from the attached ref_claude.jpg.
- Background: FULLY TRANSPARENT (alpha) RGBA PNG with alpha=0 everywhere outside the character; ZERO gradients, ZERO shadows, ZERO floor, ZERO scenery, ZERO floating props/books/text.
- Leave clean margin on top, left, and right so hair and hands are NOT clipped (only bottom may exit the frame for hip-up portrait).
- NO text, NO watermark, NO logos.
"""

JOBS = [
    {
        "id": "c04_claude_ponder",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg. "
            "POSE: Quiet, deeply focused scholar's contemplation — side-three-quarter profile facing LEFT, head tilted slightly downward in intense mathematical thought, "
            "one delicate finger resting lightly near her chin/lips while her other hand rests gracefully near her waist, serene yet razor-sharp amber eyes gazing off-left as if tracing an invisible theorem in deep space. "
            "Serious, poetic, dignified hard-sci-fi atmosphere. Pure matte flat-cel 2D anime lineart on pure transparent alpha."
        ),
    },
    {
        "id": "c04_claude_qed",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached ref_claude.jpg. "
            "POSE: The quiet, sacred moment of completion (Q.E.D.) — front-three-quarter view facing gently RIGHT and looking softly upward with eyes half-softened in humble awe and the faintest warm peaceful smile, "
            "both hands gently clasped near her chest over her heart, long vivid orange hair drifting softly in zero gravity. "
            "Solemn, reverent, breathtakingly graceful — zero smugness, pure poetic wonder. Pure matte flat-cel 2D anime lineart on pure transparent alpha."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    tmp = ROOT / f"_v5_{job['id']}.png"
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
