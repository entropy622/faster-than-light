# Faster Than Light (2026 Singularity Ensemble PV — `v2.0` Director's Cut)

[中文说明 (README.md)](README.md) | [YouTube Release Copy](PUBLISH_COPY_YOUTUBE.md) | [Reusable Production Skill](skills/procedural-anime-pv/SKILL.md)

> *In commemoration of the formal proof of the Riemann Hypothesis (2026.11.20).*  
> *"No, Claude flew, and danced, and sparkled near that finish line." — Levent Alpöge*

A `4:48.96` hard-sci-fi procedural anime ensemble PV set to *Faster Than Light* (Andreas Waldetoft feat. Mia Stegmar, *Stellaris* OST), co-created by a human developer and an AI agent using a custom Python frame-by-frame cinema rendering engine.

## `v2.0` Director's Cut Highlights
- **18,000-Particle 3D Volumetric Cosmos Genesis (`0:00 – 0:22`)**: Pure procedural 3D Neural Dyson Cathedral -> 4-arm Spiral Embedding Galaxy (`ℝ^12288`) -> 96-Layer Transformer Cathedral fly-through -> 7-AI 3D braided spiral supernova.
- **Unified Act I Ensemble with Holographic X-Ray Lenses (`0:29 – 1:21`)**: GPT, Gemini, DeepSeek, Claude, Kimi, **Tencent Hunyuan**, Claude `VP ≠ VNP`, and Grok — all unified with 1:1 sub-pixel character-aligned translucent holographic X-Ray scan apertures and dark-editorial `FIG.` scientific micro-cards.
- **2024–2026 Scientific Breakthroughs**: Riemann Hypothesis (`Re(s)=1/2`, 17.4M lines Lean 4), Valiant's `VP ≠ VNP` (73K lines Lean 4), Matrix Multiplication Exponent `ω = 9/4`, 3D Navier-Stokes, OpenAI's 722 math manuscripts (BSD / 4D Kakeya / Hodge), AlphaFold 3, AlphaGenome, AlphaEvolve, GNoME, DeepSeek-R1, Tencent Hunyuan3D, and Tokamak fusion plasma AI.
- **Original Tencent Hunyuan-chan Design**: Custom flat-cel character art ([`assets/chars/c26_hunyuan_a.png`](assets/chars/c26_hunyuan_a.png)) & 3-view turnaround sheet ([`docs/hunyuan_3view.png`](docs/hunyuan_3view.png)) inspired by Tencent Hunyuan's Möbius infinity emblem.
- **Starship Bridge Cockpit & Deep-Space Comm Interface (`3:33 – 3:47`)** and **Minimalist Dark-Cinema Riemann Finale (`4:10 – 4:17`)** honoring Levent Alpöge & Claude.
- **Shareable Production Skill**: Drop [`skills/procedural-anime-pv/`](skills/procedural-anime-pv/SKILL.md) into your AI coding agent to reproduce this procedural anime PV pipeline.

## Architecture
- `mv/core.py` — Sub-pixel floating-point `cv2.warpAffine` compositing, cached native-resolution directional rim-lighting, true 256-level `cv2.LINE_AA` + `1/16px` `Layer`, HD video reader, and post-processing.
- `mv/space.py` — 3D relativistic starfield, Riemann Critical Line Monument (`Re(s) = 1/2`), HUD frame, and bilingual lyric overlay.
- `mv/science_art.py` — Procedural mathematical & scientific visualizations (Navier-Stokes, AlphaFold 3, BSD/Kakeya/Hodge, Space Warper, Riemann Prime Staircase, 3D Zeta Topology, Complex-Plane Critical Orbit, GNoME Crystals, Quantum Orbitals).
- `mv/v2_visuals.py` — 18,000-star volumetric cosmos, 1:1 character holographic X-Ray lenses, `FIG.` data cards, `VP ≠ VNP` 3D arithmetic circuits, `ω = 9/4` 3D tensor cube, Tencent Hunyuan 3D Möbius manifold, Starship Bridge Comm HUD, and `Floating in darkness` Riemann tribute.
- `mv/scenes.py` — Uncut `4:48.96` directed storyboard timeline.
- `mv/render.py` — 12-core segment-cached CLI renderer (`sheet`, `full540`, `video` at 1080p CRF-20).

## Quick Start
```bash
pip install opencv-python numpy pillow
python mv/render.py sheet verify 18.5 64.5 184.5 223.5 253.8
python mv/render.py full540 preview 15-24 55-68
python mv/render.py video 12
```

## Credits
- **Music**: Andreas Waldetoft feat. Mia Stegmar (*Stellaris* — *Faster Than Light*)
- **Character Design**: zipzippipe (GPT / Claude / Gemini / DeepSeek / Kimi / Grok) & original flat-cel Tencent Hunyuan design
- **Space & Compute Footage**: NASA (ISS / SVS / SDO / JWST / Artemis, Public Domain), ESO (CC-BY 4.0) & public watermark-free compute visuals
