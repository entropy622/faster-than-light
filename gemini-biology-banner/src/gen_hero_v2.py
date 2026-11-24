import pathlib
import subprocess
import sys
import cv2

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
REF_GEMINI = r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\refs\ref_gemini.jpg"
REF1_FULL = r"C:\Users\Aentro\.gemini\antigravity\brain\7c41f152-926d-4df7-801c-d569e209a810\scratch\ref1_full.jpg"
REF2_FULL = r"C:\Users\Aentro\.gemini\antigravity\brain\7c41f152-926d-4df7-801c-d569e209a810\scratch\ref2_full.jpg"

WORK_DIR = pathlib.Path(r"C:\Users\Aentro\Desktop\Projects\github\gemini-biology-banner")
SCRATCH_STYLE_1 = WORK_DIR / "assets" / "_style_ref1_crop.jpg"
SCRATCH_STYLE_2 = WORK_DIR / "assets" / "_style_ref2_crop.jpg"
OUT_PATH = WORK_DIR / "assets" / "gemini_hero_v2.png"

def make_style_crops():
    im1 = cv2.imread(REF1_FULL)
    im2 = cv2.imread(REF2_FULL)
    # Tight portrait crops showing exact face, slender eyes, thin linework, muted palette, gossamer sleeves
    cv2.imwrite(str(SCRATCH_STYLE_1), im1[0:1024, 860:1820], [cv2.IMWRITE_JPEG_QUALITY, 95])
    cv2.imwrite(str(SCRATCH_STYLE_2), im2[0:1024, 1080:2040], [cv2.IMWRITE_JPEG_QUALITY, 95])

PROMPT = f"""Generate a single ultra-refined, fine-art Japanese fashion-editorial character illustration and save it as a transparent-background RGBA PNG (1536x1024 wide landscape) at:
{OUT_PATH}

YOU ARE GIVEN 3 REFERENCE IMAGES:
- IMAGE 1 (first image): MANDATORY ART STYLE & POSE REFERENCE A (silver dragon girl). Study her EXACT art style, facial proportions, cool serene narrow half-lidded eyes, thin delicate fine-pen ink lineart, desaturated pale pearlescent-pastel watercolor shading, translucent gossamer chiffon sleeves, and poised aristocratic elegance.
- IMAGE 2 (second image): MANDATORY ART STYLE REFERENCE B (orange-haired girl by the SAME artist). Study her EXACT delicate thin linework, slender refined jaw/neck, calm aloof gaze, understated matte painterly shading, and intricate embroidery linework.
- IMAGE 3 (third image): CHARACTER IDENTITY DESIGN ONLY (Neon Catgirl Gemini). DO NOT copy Image 3's bright saturated moe/chibi art style or big round eyes! Translate ONLY Image 3's character motifs into the EXACT refined, cool, desaturated fine-art illustration style of Images 1 & 2!

STRICT ART STYLE REQUIREMENTS (MUST LOOK LIKE THE SAME ARTIST WHO DREW IMAGES 1 & 2):
- Slender, taller, aristocratic editorial anime proportions — delicate narrow chin, graceful long neck, refined shoulders.
- Cool, calm, serene, slightly aloof & intelligent gaze with NARROWER, delicate, half-lidded almond eyes and whisper-thin eyelashes (match the exact eye shape, nose bridge, and subtle calm smile of Images 1 & 2 — STRICTLY NO big round moe/idol eyes!).
- Whisper-thin, crisp fine dark-graphite / muted-indigo pen ink lineart (NO thick dark cartoon outlines).
- Muted, airy, low-saturation luminous palette — pale porcelain skin, misty silver-periwinkle & desaturated dusty-lavender translucent hair strands, sheer gossamer pearl-white chiffon fabric with subtle iridescent sheen, muted midnight-slate indigo fabric with fine delicate embroidery (STRICTLY NO neon/vivid/high-saturation purple or bright glossy mobile-gacha shading!).

CHARACTER MOTIFS FROM IMAGE 3 (reinterpreted into Image 1 & 2's haute-couture fine-art style):
- Long, ethereal, flowing translucent hair in pale misty silver-periwinkle gently fading into muted dusty-lavender and whisper-pale rose at the ends, with delicate individual fine hair strands drifting gracefully.
- Refined, slender misty periwinkle-silver cat ears with very pale blush inner ears and delicate fine fur tufts + a thin delicate ahoge strand.
- Subtle, luminous muted heterochromia eyes (narrow serene almond shape like Images 1 & 2!): viewer-left eye (her right eye) muted dusty rose-magenta; viewer-right eye (her left eye) pale luminous champagne-amber gold.
- Delicate refined iridescent four-pointed star hairpin & slender star-drop earring on the viewer-right side of her head beside an elegant braided side-bun.
- Haute-couture editorial reinterpretation of Image 3's celestial outfit: deep muted midnight-slate indigo & pearl-ivory structured silk bodice with ultra-fine delicate silver/pale-gold star embroidery and fine star-chain trim, translucent sheer gossamer ivory-and-misty-lavender wide flowing detached sleeves (echoing the sheer translucent draping silk sleeves in Image 1!), pleated muted indigo & pearl skirt edge visible at bottom, and a subtle glimpse of her pale misty blue-lavender fluffy cat tail curving softly behind her lower left hip.

EXACT POSE & CLEAN ISOLATION (1536x1024 landscape):
- Three-quarter upper-body portrait from hips up, positioned slightly left-of-center so there is generous empty space on the RIGHT for her fully extended arm.
- Her right hand (viewer-left) is lifted delicately near her collarbone with slender graceful fingers (echoing Image 1's poised elegance).
- Her left arm (viewer-right) extends smoothly and gracefully OUTWARD TO THE RIGHT, with her slender hand open palm-up / delicate fingers gently extended, as if cradling a tiny glowing point of light right above her palm.
- Leave ample transparent margin around her entire silhouette — DO NOT crop her cat ears, flowing hair tips, or outstretched right-side fingertips!
- ZERO background elements, ZERO circles, ZERO paper, ZERO text, ZERO boxes, ZERO glowing magic effects drawn in the image — ONLY the cleanly isolated character on a TRUE transparent RGBA background!

After saving {OUT_PATH}, verify with Python PIL that it is 1536x1024 RGBA with real transparent pixels around the silhouette."""

def main():
    make_style_crops()
    proc = subprocess.run(
        [
            CODEX, "exec",
            "--skip-git-repo-check",
            "-s", "workspace-write",
            "-C", str(WORK_DIR),
            "-c", 'model_reasoning_effort="low"',
            "-i", str(SCRATCH_STYLE_1),
            "-i", str(SCRATCH_STYLE_2),
            "-i", REF_GEMINI,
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
        print("STDERR:", proc.stderr[-1200:])
    sys.exit(proc.returncode)

if __name__ == "__main__":
    main()
