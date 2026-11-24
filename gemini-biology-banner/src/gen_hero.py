import pathlib
import subprocess
import sys

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
REF_GEMINI = r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\refs\ref_gemini.jpg"
REF_STYLE = r"C:\Users\Aentro\.gemini\antigravity\brain\7c41f152-926d-4df7-801c-d569e209a810\scratch\ref1_full.jpg"
WORK_DIR = pathlib.Path(r"C:\Users\Aentro\Desktop\Projects\github\gemini-biology-banner")
OUT_PATH = WORK_DIR / "assets" / "gemini_hero_raw.png"

PROMPT = f"""Generate a single ultra-refined high-fashion Japanese editorial anime character illustration and save it as a transparent-background RGBA PNG (wide landscape 1536x1024) at:
{OUT_PATH}

CRITICAL CHARACTER IDENTITY (follow image 1 strictly — official Neon Catgirl Gemini):
- Same exact girl from image 1: long flowing wavy periwinkle-blue fading into lavender-violet and pastel-pink hair with delicate translucent individual hair strands.
- Exact purple-blue cat ears with pale pink inner ear and soft white fluff, small ahoge curl on top.
- Exact heterochromia eyes: viewer-left eye (her right eye) is ruby pink-magenta; viewer-right eye (her left eye) is luminous golden-amber.
- Exact iridescent four-pointed star hairpin pinned on the viewer-right side of her head beside a small braided side-bun.
- Exact signature celestial outfit from image 1 upgraded with ultra-crisp editorial fabric folds and fine embroidery details: deep navy-indigo high-neck cropped celestial top with four-pointed star cutout & golden star-chain trim, white-and-navy wide detached sleeves with violet-gold cuffs, delicate ruffled navy/white skirt edge visible at bottom, and a glimpse of her fluffy blue-violet cat tail curving gently behind her lower waist.

ART STYLE (match the exquisite editorial illustration quality of the character in image 2, NOT flat chibi):
- Refined, graceful, slender editorial anime proportions (like top-tier Arknights / Japanese fashion-artbook character illustration).
- Ultra-crisp fine dark-ink lineart with delicate translucent hair strands, subtle iridescent pastel cel-shading, matte refined fabric textures, NO plastic glossy 3D airbrushing.
- Serene, poised, gently confident and slightly mysterious expression looking toward the viewer.

EXACT POSE & COMPOSITION (CRITICAL — MUST FIT ENTIRE EXTENDED ARM INSIDE FRAME!):
- Three-quarter upper-body portrait from hips up, positioned slightly left-of-center in the wide 1536x1024 canvas so there is generous empty space on the RIGHT for her extended arm.
- Her right hand (viewer-left) is raised gracefully near her collarbone with slender delicate fingers (similar poised elegance to the girl in image 2).
- Her left arm (viewer-right) extends smoothly and gracefully OUTWARD TO THE RIGHT, with her slender hand open palm-up / fingers gently outstretched toward the right, as if softly touching or awakening a luminous microscopic molecule right at her extended fingertips.
- Leave clean empty transparent space around the entire character silhouette and especially around her outstretched right-side hand/fingertips — DO NOT crop her hand, cat ears, or hair tips!
- NO background elements, NO circles, NO text, NO charts, NO glowing magic orbs or sparkles drawn in the image — ONLY the clean isolated character on a TRUE transparent RGBA background!

After generating the image, verify with Python PIL that {OUT_PATH} exists, has mode RGBA with real transparent pixels around the character, and print its dimensions and alpha stats."""

def main():
    proc = subprocess.run(
        [
            CODEX, "exec",
            "--skip-git-repo-check",
            "-s", "workspace-write",
            "-C", str(WORK_DIR),
            "-c", 'model_reasoning_effort="low"',
            "-i", REF_GEMINI,
            "-i", REF_STYLE,
            "-",
        ],
        input=PROMPT,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    print("EXIT:", proc.returncode)
    print(proc.stdout[-3000:])
    if proc.stderr:
        print("STDERR:", proc.stderr[-1500:])
    sys.exit(proc.returncode)

if __name__ == "__main__":
    main()
