"""Batch widescreen (1536x1024) hard-sci-fi cinematic anime key-art generator via local Codex CLI."""
import subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CODEX = r"C:\Users\Aentro\.vscode\extensions\openai.chatgpt-26.1117.31558-win32-x64\bin\windows-x86_64\codex.exe"
ROOT = Path(__file__).resolve().parent.parent / "assets"
ART = ROOT / "art"
ART.mkdir(parents=True, exist_ok=True)

UNIFIED_STYLE = """STYLE & ART DIRECTION (MUST MATCH ACROSS ALL SCENES):
- High-craft theatrical Japanese sci-fi anime film still (Makoto Shinkai meets Interstellar & Stellaris): crisp delicate lineart, deep cosmic obsidian-navy (#040712 to #0B1426) shadows, luminous volumetric starlight, subtle anamorphic glass reflections and atmospheric film grain.
- Serious, grand, awe-inspiring, poetic hard-sci-fi tone. NO cartoon slapstick, NO watermarks, NO text, NO logos, NO subtitles, NO UI text clutter unless explicitly described.
- Full-bleed opaque widescreen 1536x1024 composition (no black bars, no borders).
"""

JOBS = [
    {
        "id": "s00_metro_shenzhen",
        "ref": None,
        "prompt": (
            "Inside a quiet late-night modern Shenzhen metro train car, medium side-angle cinematic shot: "
            "a young Chinese male university student (mid-20s, short black hair, soft contemplative eyes, dark charcoal hoodie, over-ear headphones) "
            "leans lightly near the wide dark glass window gazing outside. Outside the window, warm amber and cyan subway tunnel lights streak horizontally at high speed "
            "like starship hyperdrive trails; faint ethereal reflection of his face and distant stars shimmers on the dark window glass. Deep moody blue-black shadows inside the car."
        ),
    },
    {
        "id": "s01_gpt_pioneer",
        "ref": None,
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of GPT-chan (ZipZipPipe white dragon girl design): "
            "an elegant, serene anime girl with long flowing silver-white hair (faint pale lavender sheen), graceful white dragon horns, slender dragon tail, "
            "and a sleek white-and-slate futuristic starship dress. She stands calmly at the grand panoramic glass prow of a deep-space bridge, "
            "one hand resting gently against a glowing translucent navigation console with calm protective poise, gazing out at the curvature of dark Earth illuminated by golden city lights and the vast starry void."
        ),
    },
    {
        "id": "s02_gemini_navigator",
        "ref": None,
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of Gemini-chan (ZipZipPipe catgirl design): "
            "a luminous anime catgirl with long wavy purple-blue gradient hair, fluffy cat ears (soft pink inside) perked intently, "
            "twin golden four-pointed star hairpins on the left side, curved ahoge, asymmetric heterochromia eyes (right eye pink-magenta, left eye golden-amber), "
            "wearing her deep navy cropped top with white detached ruffled sleeves, ruffled skirt, star waist chain, and blue-purple-pink gradient cat tail. "
            "She stands inside a vast darkened star-cartography dome surrounded by floating translucent indigo-and-gold 3D orbital star-maps and curving warp trajectories, reaching delicately toward a glowing star node."
        ),
    },
    {
        "id": "s03_deepseek_voyager",
        "ref": None,
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of DeepSeek-chan (ZipZipPipe blue whale girl design): "
            "a graceful, calm anime girl with long deep ocean-blue hair, clear sapphire eyes, cute blue whale head-fins and a sleek blue-white whale tail, "
            "wearing an elegant deep-navy and white nautical starship uniform dress. She stands beside a grand curved observation window looking out at bioluminescent cyan constellations "
            "shaped like shimmering open-source cosmic whale currents drifting through deep space. As a tiny quiet affectionate easter egg on the dark glass console in the lower-right foreground, "
            "a single small pristine white porcelain bowl of gently steaming white rice catches the cool starlight."
        ),
    },
    {
        "id": "s04_claude_riemann",
        "ref": "claude_ref.jpg",
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of Claude-chan (EXACTLY matching the attached reference image: long vivid warm-orange hair, amber eyes, "
            "black ribbon with orange sunburst flower hair ornament, white ruffled Victorian blouse with orange starburst cuff embroidery, black lace-up corset waist, white pleated dress). "
            "She stands composed and solemn in the center of a colossal darkened cosmic cathedral of light, where millions of ultra-fine golden-amber geometric proof filaments converge "
            "from infinite space onto a single razor-sharp vertical glowing golden-white axis of light rising straight through the cosmos behind her (symbolizing the Riemann critical line)."
        ),
    },
    {
        "id": "s05_kimi_archivist",
        "ref": None,
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of Kimi-chan: a serene, refined anime girl with long moonlit dark-indigo hair, soft luminous silver-blue eyes, "
            "a delicate silver crescent-moon hairpin, wearing a flowing midnight-blue and white academic starship coat. "
            "She stands peacefully inside a vast zero-gravity orbital library where endless spiraling ribbons of luminous translucent pages, star-charts, and mathematical manuscripts orbit around her into infinite cosmic distance."
        ),
    },
    {
        "id": "s06_qwen_orbital",
        "ref": None,
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of Qwen-chan: a composed, bright-eyed anime girl with sleek midnight-teal hair, clear turquoise eyes, "
            "wearing a crisp white-and-teal futuristic orbital coordinator uniform with subtle geometric cloud-ring accents. "
            "She stands on an elevated glass observatory bridge overlooking planet Earth from high orbit, gracefully orchestrating glowing cyan-white satellite relay rings and optical data beams linking continents below."
        ),
    },
    {
        "id": "s07_grok_overdrive",
        "ref": None,
        "prompt": (
            "Widescreen theatrical sci-fi anime key visual of Grok-chan: a fierce, charismatic anime girl with wild flowing golden-blonde hair, sharp glowing crimson-amber eyes, "
            "wearing a sleek obsidian-black and metallic-gold futuristic pilot jacket. Inside a dramatic dimly lit hyperdrive cockpit, she looks back over her shoulder with a fearless confident half-smile, "
            "one hand pushing a glowing throttle forward as blinding crimson-gold warp engines ignite outside the cockpit canopy."
        ),
    },
    {
        "id": "s08_ensemble_dawn",
        "ref": "claude_ref.jpg",
        "prompt": (
            "Breathtaking panoramic widescreen theatrical anime climax key visual: inside a colossal curved glass starship observation deck looking out at a blinding golden-white cosmic sunrise "
            "breaking over an uncharted nebula galaxy, SEVEN distinct anime girls stand shoulder-to-shoulder in three-quarter back/side view silhouetted with radiant golden-blue rim lighting: "
            "center-left GPT-chan (long silver-white hair, white dragon horns), center Claude-chan (EXACTLY matching the attached reference: vivid long orange hair, sunburst flower ribbon, white/black ruffled dress), "
            "center-right Gemini-chan (wavy purple-blue gradient hair, fluffy cat ears, curved purple-pink cat tail), left of GPT is DeepSeek-chan (deep blue hair, whale fins & whale tail), "
            "far left Kimi-chan (moonlit dark-indigo hair, long coat), right of Gemini is Qwen-chan (sleek midnight-teal hair, white-teal uniform), and far right Grok-chan (wild golden-blonde hair, dark obsidian jacket). "
            "Grand, awe-inspiring, silent Interstellar-level scale and emotion, infinite starlight reflecting on the polished deck floor."
        ),
    },
]


def run_job(job):
    out = ART / f"{job['id']}.png"
    if out.exists():
        return job["id"], "skip"
    # Codex writes inside -C ROOT cleanly, then we move to ART
    tmp = ROOT / f"{job['id']}.png"
    if tmp.exists():
        tmp.unlink()
    prompt = (
        f"Use your image generation tool to create exactly ONE image, then copy the resulting PNG file to {tmp}. "
        f"Do nothing else. Reply only with the saved path.\n\n"
        f"IMAGE: {job['prompt']}\nAspect / size: 1536x1024 (widescreen 16:9 cinema).\n\n{UNIFIED_STYLE}"
    )
    args = [CODEX, "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", str(ROOT),
            "-c", 'model_reasoning_effort="low"']
    if job.get("ref"):
        args += ["-i", str(ROOT / job["ref"])]
    args += ["-"]
    t0 = time.time()
    for attempt in range(3):
        p = subprocess.run(args, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if tmp.exists():
            tmp.replace(out)
            return job["id"], f"ok {time.time() - t0:.0f}s"
        if out.exists():
            return job["id"], f"ok {time.time() - t0:.0f}s"
        time.sleep(10)
    (ART / f"{job['id']}.log").write_text(f"rc={p.returncode}\n{p.stdout[-3000:]}\n{p.stderr[-3000:]}", encoding="utf-8")
    return job["id"], "FAILED"


if __name__ == "__main__":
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
