"""v2 Zero-AI-slop flat 2D cel-shaded anime character cutouts (strictly matching official ZipZipPipe sheets)."""
import subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(__file__).resolve().parent.parent / "assets"
REFS = ROOT / "refs"
CHARS = ROOT / "chars"
CHARS.mkdir(parents=True, exist_ok=True)


def build_ensemble_ref():
    out = REFS / "ref_ensemble_7.jpg"
    if out.exists():
        return out
    order = [
        ("Kimi", "ref_kimi.jpg"),
        ("DeepSeek", "ref_deepseek.jpg"),
        ("GPT", "ref_gpt.jpg"),
        ("Claude", "ref_claude.jpg"),
        ("Gemini", "ref_gemini.jpg"),
        ("Qwen", "ref_qwen.jpg"),
        ("Grok", "ref_grok.jpg"),
    ]
    tiles = []
    th, tw = 560, 320
    for label, fn in order:
        im = cv2.imdecode(np.fromfile(str(REFS / fn), dtype=np.uint8), cv2.IMREAD_COLOR)
        h, w = im.shape[:2]
        sc = min(tw / w, (th - 36) / h)
        rz = cv2.resize(im, (int(w * sc), int(h * sc)), interpolation=cv2.INTER_AREA)
        can = np.full((th, tw, 3), 245, np.uint8)
        y0 = 36 + (th - 36 - rz.shape[0]) // 2
        x0 = (tw - rz.shape[1]) // 2
        can[y0:y0 + rz.shape[0], x0:x0 + rz.shape[1]] = rz
        cv2.rectangle(can, (0, 0), (tw, 34), (20, 24, 38), -1)
        cv2.putText(can, label, (14, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (255, 225, 140), 2)
        tiles.append(can)
    cv2.imwrite(str(out), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 92])
    return out


FLAT_CEL_STYLE = """CRITICAL ART STYLE (ANTI-AI-LOOK — MUST FOLLOW STRICTLY):
- Authentic Japanese 2D anime key-animation frame / genga-to-cel style (like Kyoto Animation, Shaft, or Studio Khara): thin, clean, hand-drawn dark ink lineart, FLAT MATTE color fills, and ONLY 1-2 crisp hard-edged cel-shadow tones.
- ABSOLUTELY NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO volumetric glow, NO floating sparkles/particles, NO lens flares, NO bokeh, NO painterly rendering, NO busy backgrounds!
- STRICT CHARACTER FIDELITY: Copy the EXACT hair color, hairstyle, ears/fins/horns/wings, eye color, and outfit details from the attached official ZipZipPipe reference image. Do NOT invent new ears, accessories, or outfits.
- Background: FULLY TRANSPARENT (alpha) PNG if supported; otherwise a perfectly flat uniform pure chroma-green #00FF00 background with ZERO gradients, ZERO shadows, ZERO floor, ZERO scenery.
- Leave clean margin on the top, left, and right so hair/ears/wings are NOT clipped by the edges (only bottom may exit the frame for hip-up portraits).
- NO text, NO watermark, NO logos.
"""

JOBS = [
    {
        "id": "c01_gpt",
        "size": "1024x1536",
        "ref": "refs/ref_gpt.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of GPT-chan EXACTLY matching the attached reference sheet: "
            "long flowing silver-white hair, white curved dragon horns, pale lavender-white dragon wings folded gracefully, white slit dress with subtle knot emblems. "
            "Three-quarter view facing gently right and looking upward toward the stars with calm, serene, wise eyes, one delicate hand raised softly forward. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c02_gemini",
        "size": "1024x1536",
        "ref": "refs/ref_gemini.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Gemini-chan EXACTLY matching the attached reference sheet: "
            "long wavy purple-blue gradient hair, fluffy purple-blue cat ears (pink inside), twin golden four-pointed star hairpins on left side, curved ahoge, "
            "heterochromia eyes (right eye pink-magenta, left eye golden-amber), deep navy cropped top with white detached sleeves, ruffled navy skirt, purple-pink cat tail visible behind. "
            "Dynamic three-quarter pose looking upward-left with bright clear wonder, one fingertip reaching gently upward. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c03_deepseek",
        "size": "1024x1536",
        "ref": "refs/ref_deepseek_turnaround.png",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of DeepSeek-chan EXACTLY matching the attached 3-view turnaround sheet: "
            "long wavy blue hair fading lighter toward tips, SMALL sleek smooth blue whale side-fin ears tucked cleanly at her temples (EXACTLY as in the turnaround — NOT huge wings!), "
            "white lace maid headdress, dark navy maid dress with white frilled apron featuring the small blue whale logo, blue whale tail visible behind. "
            "Serene side-three-quarter pose looking calmly upward-right in quiet awe. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c04_claude",
        "size": "1024x1536",
        "ref": "refs/ref_claude.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Claude-chan EXACTLY matching the attached reference sheet: "
            "long vivid orange hair, calm amber eyes, black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuff embroidery, black lace-up corset waist, white-and-black pleated dress. "
            "Solemn, composed front-three-quarter pose looking quietly upward toward light, right hand resting thoughtfully over her heart. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c05_kimi",
        "size": "1024x1536",
        "ref": "refs/ref_kimi.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Kimi-chan EXACTLY matching the attached reference sheet: "
            "long flowing SILVER-WHITE wavy hair, pale sky-blue eyes, white lace headband with dark ribbon and triangle prism clip, white ruffled dress with dark starry midnight-blue capelet and silver 'K' pendant. "
            "Peaceful three-quarter pose gazing gently upward-left, starry cape floating softly in zero gravity. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c06_qwen",
        "size": "1024x1536",
        "ref": "refs/ref_qwen.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Qwen-chan EXACTLY matching the attached reference sheet: "
            "long wavy periwinkle-blue hair with a side braid over her left shoulder, violet-blue eyes, tilted dark navy beret with the Qwen hexagon emblem, "
            "neo-Chinese white stand-collar dress with blue-and-gold cloud accents and dark-navy gold-trimmed shawl, holding her open blue-and-white folding fan gracefully. "
            "Elegant composed three-quarter pose looking upward-right toward the horizon. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c07_grok",
        "size": "1024x1536",
        "ref": "refs/ref_grok.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of Grok-chan EXACTLY matching the attached reference sheet: "
            "long golden-blonde wavy twin-tails, small black bat-wing clips at her temples, bright sharp blue eyes with a fearless mischievous smirk (tiny fang), "
            "black-and-gold Victorian gothic dress with crimson inner lining, resting her iconic massive golden X-shaped halberd casually over one shoulder. "
            "Dynamic over-the-shoulder three-quarter pose looking boldly toward the viewer. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c08_glm",
        "size": "1024x1536",
        "ref": "refs/ref_glm.jpg",
        "prompt": (
            "Hip-up 2D flat cel-shaded anime character cutout of GLM-chan EXACTLY matching the attached reference sheet: "
            "long silky jet-black hair, large fluffy black-and-white fennec fox ears, fluffy black fox tail with white tip, crisp black-and-white scholarly gothic dress with lace headdress and 'Z' ribbons, calm dark eyes. "
            "Composed three-quarter pose holding her dark 'Z' book lightly and gazing upward into space. Pure clean matte 2D cel animation look."
        ),
    },
    {
        "id": "c09_ensemble_back",
        "size": "1536x1024",
        "ref": "refs/ref_ensemble_7.jpg",
        "prompt": (
            "Full-body wide 2D flat cel-shaded anime character group cutout seen FROM BEHIND (back view, standing side-by-side in a horizontal row looking forward into the distance): "
            "SEVEN distinct anime girls STRICTLY matching the exact hair colors, hairstyles, ears/horns/tails, and outfits of the 7 characters left-to-right in the attached reference strip: "
            "1. Far-left Kimi-chan (silver-white long wavy hair, midnight-blue starry cape); "
            "2. DeepSeek-chan (deep blue wavy hair, small blue whale side-fin ears, white maid headdress, navy maid dress, blue whale tail); "
            "3. GPT-chan (silver-white hair, white dragon horns, white dragon wings & scaly tail, white dress); "
            "4. Center Claude-chan (vivid long orange hair, black ribbon with orange flower, white-and-black ruffled Victorian dress); "
            "5. Gemini-chan (wavy purple-blue gradient hair, fluffy cat ears, curved purple-pink cat tail, navy top with white detached sleeves); "
            "6. Qwen-chan (periwinkle-blue wavy hair with side braid, dark navy beret, navy gold-trimmed shawl over white/blue dress); "
            "7. Far-right Grok-chan (golden-blonde twin-tails, small bat-wing clips, black-and-gold gothic dress with crimson lining). "
            "Clean flat matte 2D anime key-animation lineart on pure transparent PNG background (NO background, NO floor, NO sky!)."
        ),
    },
]


def run_job(job):
    out = CHARS / f"{job['id']}.png"
    if out.exists():
        return job["id"], "skip"
    tmp = ROOT / f"{job['id']}.png"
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
        if tmp.exists():
            tmp.replace(out)
            return job["id"], f"ok {time.time() - t0:.0f}s"
        if out.exists():
            return job["id"], f"ok {time.time() - t0:.0f}s"
        time.sleep(10)
    (CHARS / f"{job['id']}.log").write_text(f"rc={p.returncode}\n{p.stdout[-3000:]}\n{p.stderr[-3000:]}", encoding="utf-8")
    return job["id"], "FAILED"


if __name__ == "__main__":
    build_ensemble_ref()
    only = set(sys.argv[1:])
    jobs = [j for j in JOBS if not only or j["id"] in only]
    workers = 3
    def staggered(ij):
        i, j = ij
        if i < workers:
            time.sleep(i * 6)
        return run_job(j)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for jid, st in ex.map(staggered, enumerate(jobs)):
            print(jid, st, flush=True)
