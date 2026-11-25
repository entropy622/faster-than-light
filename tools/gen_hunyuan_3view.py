"""Generate a professional Japanese anime production character turnaround sheet (三视图: Front / Side / Back)
strictly faithful to our finalized Tencent Hunyuan-chan cutout (assets/chars/c26_hunyuan_a.png)!
"""
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2
import numpy as np

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets")
DOCS = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\docs")
DOCS.mkdir(parents=True, exist_ok=True)

TURNAROUND_STYLE = """CRITICAL ART STYLE & CHARACTER CONSISTENCY:
- Authentic Japanese anime studio character design turnaround sheet (キャラクター設定画 / 角色三视图, like Kyoto Animation / Mihoyo / Studio Khara official concept art).
- Thin, crisp, hand-drawn dark ink lineart, FLAT MATTE cel color fills, 1-2 clean hard-edged cel shadows ONLY.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic highlights, NO watercolor grain, NO messy text garbling, NO watermarks!
- STRICT 100% CHARACTER FIDELITY to the attached reference image (c26_hunyuan_a.png):
  * Hair: Long wavy midnight-indigo hair with bright glacier-azure gradient tips, playful curved ahoge on top, braided half-updo tied with the EXACT silver-and-cyan Mobius infinity twin-loop hairpin and sky-cyan ribbon.
  * Eyes: Bright clear sapphire-blue eyes.
  * Outfit: Pearl-white and Tencent royal-blue (#0052D9) neo-Chinese high-collar mandarin-inspired tailored coat dress with silver Chinese frog-button clasps, distinctive interlocking cyan Mobius cutout across the upper chest, wide flared white sleeves with royal-blue inner lining and silver-blue geometric lattice trim, silver Mobius infinity waist buckle holding a long translucent glacier-cyan Taiji silk ribbon sash, and dark-navy swallowtail asymmetric layered pleated skirt.
  * Footwear (full body consistent with outfit): Sleek pearl-white & midnight-navy thigh-high stockings and refined royal-blue/white ankle boots with subtle silver-cyan trim.
- Layout: Clean horizontal 1536x1024 studio character sheet on a crisp, flat, pure light off-white / pale cool-gray studio paper (#F4F6FA) with subtle alignment height guide lines and clean color palette swatches at bottom-left.
- FULL BODY standing straight in neutral studio turnaround poses with ALL THREE VIEWS cleanly separated side-by-side (FRONT VIEW on left, SIDE PROFILE VIEW in center, BACK VIEW on right), head-to-toe unclipped with clean margins on all 4 sides!
"""

JOBS = [
    {
        "id": "hunyuan_3view_a",
        "size": "1536x1024",
        "ref": "chars/c26_hunyuan_a.png",
        "prompt": (
            "Official Japanese 2D anime character design turnaround sheet (三视图) of Tencent Hunyuan-chan (混元娘) "
            "EXACTLY matching every costume, hair, and Mobius infinity detail of the attached c26_hunyuan_a.png! "
            "Three full-body standing views neatly aligned side-by-side at identical height on a clean flat pale studio background (#F4F6FA) with thin horizontal height alignment lines: "
            "1) LEFT: Full-body FRONT VIEW standing gracefully facing forward, arms slightly angled away from torso so the pearl-white & royal-blue mandarin coat, chest Mobius cutout, silver frog buttons, wide flared sleeves, translucent ice-cyan Taiji ribbon sash, navy swallowtail skirt, and white/navy boots are completely clear; "
            "2) CENTER: Full-body SIDE PROFILE VIEW facing left, clearly showing her braided updo with the silver-and-cyan Mobius infinity hairpin, flared sleeve silhouette, swallowtail drape, and boots; "
            "3) RIGHT: Full-body BACK VIEW clearly showing the back of her long indigo-to-cyan hair, the braided crown with Mobius infinity hairpin & cyan trailing ribbons, the back tailoring of her pearl-white & royal-blue coat, and the dark-navy swallowtail hem. "
            "Include a tiny clean row of 5 flat color swatch squares (midnight indigo, Tencent royal blue, glacier cyan, pearl white, metallic silver) in the bottom-left corner and a small neat close-up icon of the silver-cyan Mobius infinity hairpin in the upper-right corner. "
            "Do NOT write messy random text; at most simple clean English labels 'FRONT', 'SIDE', 'BACK' beneath each view. Pure matte flat-cel 2D anime character sheet."
        ),
    },
    {
        "id": "hunyuan_3view_b",
        "size": "1536x1024",
        "ref": "chars/c26_hunyuan_a.png",
        "prompt": (
            "Clean official Japanese anime production model sheet (角色三视图) of Tencent Hunyuan-chan (混元娘) "
            "100% faithfully adapted into full-body turnaround from the attached c26_hunyuan_a.png. "
            "Side-by-side full-body standing views at exact matching proportions on a flat off-white drafting background (#F5F7FB) with faint thin gray horizontal guide lines: "
            "LEFT: Full-body FRONT VIEW; CENTER: Full-body LEFT SIDE PROFILE VIEW; RIGHT: Full-body BACK VIEW. "
            "Preserve EVERY exact detail from c26_hunyuan_a.png: midnight-indigo hair fading to glacier-cyan tips, top ahoge, braided hair knot with silver-and-cyan Mobius infinity loop hairpin, sapphire eyes, pearl-white and Tencent royal-blue (#0052D9) neo-Chinese coat dress with silver frog buttons, cyan Mobius chest cutout, wide flared sleeves with blue lining, silver Mobius waist buckle with flowing translucent glacier-cyan ribbon sash, dark-navy swallowtail skirt, and matching pearl-white & royal-blue heeled ankle boots with white thigh-high stockings. "
            "Minimalist clean labels 'FRONT', 'SIDE', 'BACK' below the feet and 5 neat flat color palette swatches at bottom-left. Pure matte Kyoto Animation flat-cel lineart."
        ),
    },
]


def run_job(job):
    out = DOCS / f"{job['id']}.png"
    tmp = ROOT / f"_v28_{job['id']}.png"
    if tmp.exists():
        tmp.unlink()
    prompt = (
        f"Use your image generation tool to create exactly ONE image, then copy the resulting PNG file to {tmp}. "
        f"Do nothing else. Reply only with the saved path.\n\n"
        f"IMAGE: {job['prompt']}\nAspect / size: {job['size']}.\n\n{TURNAROUND_STYLE}"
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
            tmp.replace(out)
            return job["id"], f"OK in {time.time() - t0:.1f}s (shape={None if im is None else im.shape})"
    return job["id"], f"FAILED after {time.time() - t0:.1f}s"


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as ex:
        for jid, st in ex.map(run_job, JOBS):
            print(f"  {jid:22s} -> {st}", flush=True)
