"""v4 Master Cinema Storyboard for 'Faster Than Light' (2026 Singularity Ensemble PV, 4:48.96 Uncut).
- Grand full-viewport cosmic-scale Opening LLM Genesis Symphony + Recent-Breakthrough Orbital Timeline Arc.
- Fixed razor-straight X-halberd Grok cutout; crisp +/-9px theatrical rim-lighting on all characters.
- Specific mathematical visualizations of OpenAI's Oct 6, 2026 flagship theorems (BSD Elliptic Curves, 4D Kakeya, Hodge CM).
- 2:05-2:12 'Imminent approach' belongs to CLAUDE (brand-new wind-swept reach pose c04_claude_climax.png!).
- Rich 4-Phase Cinematic Finale (4:02-4:49): 7-AI Golden Close-Up Montage -> 3D Celestial Astrolabe over Earth ->
  7-AI Backlit Sunrise Reveal -> Upward Camera Tilt Ascension & 7-Star Epilogue Constellation!
"""
import math
import cv2
import numpy as np

from core import (
    W, H, FPS, DURATION, LYRICS, BAR4,
    BG_VOID, STAR_WHITE, ICE_CYAN, WARM_GOLD,
    COL_GPT, COL_CLAUDE, COL_GEMINI, COL_DEEPSEEK, COL_KIMI, COL_QWEN, COL_GROK, ALL_AI_COLS,
    clamp, lerp, ramp, ease_out, ease_in, ease_io, new_canvas,
    draw_video, draw_cel_char, load_plate, ken_burns, radial_warp_blur,
    Layer, draw_text, add_anamorphic_flare, post
)
from space import (
    draw_starfield_warp, draw_riemann_monument, draw_hud_frame, draw_lyric_overlay
)
from science_art import (
    draw_cosmic_nebula, draw_llm_genesis_symphony, draw_multi_model_singularity,
    draw_navier_stokes_vortex, draw_protein_genome_helix, draw_openai_flagship_theorems,
    draw_fusion_alphaevolve, draw_breakthrough_constellation, draw_photon_geodesics,
    draw_crystal_ascension, draw_celestial_astrolabe,
    draw_dsp_warp_drive, draw_riemann_prime_staircase, draw_riemann_zeta_surface, draw_riemann_qed_halo,
    draw_quantum_wave_lattice, draw_seven_beacons_hush,
    draw_open_weight_tree, draw_math_bio_resonance
)


def LT(idx):
    return float(LYRICS[idx]["t"])


_X_LIN = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :, None]


def _side_scrim(c, side="left", strength=0.40):
    if side == "left":
        m = np.clip(1.0 - _X_LIN / 0.52, 0.0, 1.0) ** 1.6
    else:
        m = np.clip((_X_LIN - 0.48) / 0.52, 0.0, 1.0) ** 1.6
    c[:] *= (1.0 - m * strength)


def _draw_char_motif(c, motif, cx, cy, col, t, u, alpha=0.65):
    """Unmistakable, completely distinct signature emblem + scientific achievement art for each AI model!"""
    if alpha <= 0.01:
        return
    L = Layer()
    if motif == "orbital_knot":
        # GPT: Iconic 6-Petal OpenAI Interwoven Blossom Knot + BSD Elliptic Curve y^2 = x^3 - 1.15x + 0.32!
        rot = t * 0.14
        for p in range(6):
            ang = p * math.pi / 3.0 + rot
            px = cx + math.cos(ang) * 76.0
            py = cy + math.sin(ang) * 76.0
            pts = []
            for k in range(37):
                th = k * 2.0 * math.pi / 36.0
                # Elongated petal loop oriented along ang
                lx = math.cos(th) * 112.0
                ly = math.sin(th) * 62.0
                rx = lx * math.cos(ang) - ly * math.sin(ang)
                ry = lx * math.sin(ang) + ly * math.cos(ang)
                pts.append((px + rx, py + ry))
            L.polyline(pts, col, 2, a=0.58 * alpha)
        # Subtle glowing Elliptic Curve sweeping cleanly beneath the blossom knot
        ec_u, ec_l = [], []
        for xv in np.linspace(-1.18, 1.55, 110):
            rhs = xv ** 3 - 1.15 * xv + 0.32
            if rhs >= 0:
                yv = math.sqrt(rhs)
                ec_u.append((cx + xv * 165.0, cy - yv * 110.0))
                ec_l.append((cx + xv * 165.0, cy + yv * 110.0))
        if len(ec_u) >= 2:
            L.polyline(ec_u, WARM_GOLD, 1, a=0.52 * alpha)
            L.polyline(ec_l, WARM_GOLD, 1, a=0.52 * alpha)

    elif motif == "astrolabe":
        # GEMINI: Iconic 4-Pointed Concave Gemini Sparkle Star (astroid) + AlphaFold 3 DNA Double Helix!
        for sc_s, th_s, aa_s in ((185.0, 2, 0.85), (105.0, 1, 0.55)):
            star = [(cx + math.cos(a) ** 3 * sc_s, cy + math.sin(a) ** 3 * sc_s)
                    for a in np.linspace(0, 2.0 * math.pi, 97)]
            L.polyline(star, col if th_s == 2 else WARM_GOLD, th_s, a=aa_s * alpha)
        # Secondary mini companion star (Gemini twins!)
        sx2, sy2 = cx + 155.0, cy - 130.0
        star2 = [(sx2 + math.cos(a) ** 3 * 52.0, sy2 + math.sin(a) ** 3 * 52.0)
                 for a in np.linspace(0, 2.0 * math.pi, 49)]
        L.polyline(star2, WARM_GOLD, 2, a=0.78 * alpha)
        # Sweeping diagonal DNA double-helix strand behind the Gemini stars
        sa, sb = [], []
        for k in range(36):
            s = (k / 35.0) * 2.0 - 1.0
            px = cx + s * 320.0
            ph = s * 5.2 + t * 1.4
            ya = cy + 165.0 + s * 65.0 + math.sin(ph) * 42.0
            yb = cy + 165.0 + s * 65.0 - math.sin(ph) * 42.0
            sa.append((px, ya))
            sb.append((px, yb))
            if k % 3 == 0:
                L.line((px, ya), (px, yb), ICE_CYAN, 1, a=0.38 * alpha)
        L.polyline(sa, col, 2, a=0.62 * alpha)
        L.polyline(sb, ICE_CYAN, 2, a=0.62 * alpha)

    elif motif == "moe_sonar":
        # DEEPSEEK: Geometric Whale-Fluke Wave Silhouette + Horizontal Sparse MoE Active-Expert Routing Matrix!
        # Top: sleek geometric whale tail-fluke curve
        fluke = []
        for k in range(41):
            s = (k / 40.0) * 2.0 - 1.0
            fx = cx + s * 220.0
            fy = cy - 175.0 - abs(s) * 48.0 + (s * s) * 62.0 + math.sin(t * 1.2 + s * 2.0) * 4.0
            fluke.append((fx, fy))
        L.polyline(fluke, ICE_CYAN, 2, a=0.72 * alpha)
        # Center: Sparse MoE Router (3 columns x 6 experts, lighting active 2-of-6 pathways!)
        cols_x = [cx - 230.0, cx, cx + 230.0]
        ys_e = [cy - 80.0 + i * 52.0 for i in range(6)]
        active_set = {(int(t * 1.6) + c_i) % 6 for c_i in range(2)} | {(int(t * 1.6) + 3) % 6}
        for ci in range(2):
            for i, y0 in enumerate(ys_e):
                for j, y1 in enumerate(ys_e):
                    if abs(i - j) > 2:
                        continue
                    on = (i in active_set and j in active_set)
                    L.line((cols_x[ci], y0), (cols_x[ci + 1], y1), ICE_CYAN if on else col,
                           2 if on else 1, a=(0.75 if on else 0.16) * alpha)
        for lx in cols_x:
            for i, ly in enumerate(ys_e):
                on = i in active_set
                L.rect(lx - 14, ly - 10, lx + 14, ly + 10, WARM_GOLD if on else col,
                       -1 if on else 1, a=(0.72 if on else 0.28) * alpha)

    elif motif == "critical_line":
        # CLAUDE: Iconic Golden Re(s) = 1/2 Critical Line + Non-Trivial Zero Harmonics!
        L.line((cx, 75), (cx, H - 75), WARM_GOLD, 2, a=0.72 * alpha)
        L.line((cx - 120, 120), (cx - 120, H - 120), col, 1, a=0.25 * alpha)
        L.line((cx + 120, 120), (cx + 120, H - 120), col, 1, a=0.25 * alpha)
        for k in range(5):
            zy = 220 + k * 145 + math.sin(t * 0.6 + k) * 6
            L.circle((cx, zy), 4, STAR_WHITE, -1, a=0.88 * alpha)
            L.circle((cx, zy), 14, col, 1, a=0.58 * alpha)

    elif motif == "archive_clock":
        # KIMI: Iconic Crescent Moon + Triangular Prism Spectral Fan + Infinite Long-Context Sliding Ribbon!
        # Crescent moon arc
        outer_m = [(cx - 80 + math.cos(a) * 145, cy - 85 + math.sin(a) * 145)
                   for a in np.linspace(0.65, 5.65, 45)]
        inner_m = [(cx - 30 + math.cos(a) * 118, cy - 85 + math.sin(a) * 118)
                   for a in np.linspace(5.45, 0.85, 45)]
        L.polyline(outer_m + inner_m, STAR_WHITE, 2, a=0.72 * alpha, closed=True)
        # Triangular prism + refracting spectrum rays!
        tri = [(cx + 40, cy - 145), (cx - 25, cy - 30), (cx + 105, cy - 30)]
        L.polyline(tri, col, 2, a=0.75 * alpha, closed=True)
        L.line((cx - 220, cy - 88), (cx + 8, cy - 88), STAR_WHITE, 2, a=0.70 * alpha)
        for si, scol in enumerate((COL_CLAUDE, WARM_GOLD, COL_QWEN, ICE_CYAN, COL_GEMINI)):
            L.line((cx + 72, cy - 88), (cx + 310, cy - 150 + si * 34), scol, 2, a=0.62 * alpha)
        # Infinite context horizontal memory ribbon beneath
        rib = [(cx - 270 + k * 14, cy + 145 + math.sin(k * 0.35 - t * 2.0) * 26.0) for k in range(40)]
        L.polyline(rib, col, 2, a=0.64 * alpha)
        L.line((cx - 270, cy + 145), (cx + 270, cy + 145), (0.40, 0.55, 0.80), 1, a=0.30 * alpha)

    elif motif == "hex_constellation":
        # QWEN: Iconic Isometric 3D Hexagonal Mobius-Cube Emblem + Open-Source Code Dependency Graph!
        ang0 = -math.pi / 2.0 + math.sin(t * 0.25) * 0.08
        outer = [(cx + math.cos(j * math.pi / 3.0 + ang0) * 175.0,
                  cy - 30.0 + math.sin(j * math.pi / 3.0 + ang0) * 175.0) for j in range(6)]
        inner = [(cx + math.cos(j * math.pi / 3.0 + ang0) * 86.0,
                  cy - 30.0 + math.sin(j * math.pi / 3.0 + ang0) * 86.0) for j in range(6)]
        L.polyline(outer, col, 2, a=0.82 * alpha, closed=True)
        L.polyline(inner, STAR_WHITE, 2, a=0.68 * alpha, closed=True)
        # Isometric Y-axis cube spokes + interlocking diagonal facets
        for j in (0, 2, 4):
            L.line((cx, cy - 30.0), outer[j], col, 2, a=0.70 * alpha)
            L.line(outer[j], inner[(j + 1) % 6], ICE_CYAN, 1, a=0.58 * alpha)
        # Open-source branching commit graph below
        L.line((cx - 220, cy + 205), (cx + 220, cy + 205), col, 2, a=0.55 * alpha)
        for bx in (-140, -40, 60, 150):
            L.circle((cx + bx, cy + 205), 5, STAR_WHITE, -1, a=0.88 * alpha)
            L.line((cx + bx, cy + 205), (cx + bx + 48, cy + 165), WARM_GOLD, 1, a=0.55 * alpha)
            L.circle((cx + bx + 48, cy + 165), 4, WARM_GOLD, -1, a=0.82 * alpha)

    elif motif == "ignition_vectors":
        # GROK: Iconic Tilted Slashed Black-Hole Emblem + Supersonic Mach-Diamond Thrust Chevrons!
        # Elliptical tilted ring + blazing diagonal slash (Grok icon!)
        ring = []
        for k in range(65):
            a = k * 2.0 * math.pi / 64.0
            rx = math.cos(a) * 175.0
            ry = math.sin(a) * 145.0
            # Slight tilt
            tx = rx * math.cos(-0.25) - ry * math.sin(-0.25)
            ty = rx * math.sin(-0.25) + ry * math.cos(-0.25)
            ring.append((cx + tx, cy - 20 + ty))
        L.polyline(ring, col, 3, a=0.78 * alpha)
        # Razor diagonal slash cutting cleanly across the emblem!
        L.line((cx - 210, cy + 165), (cx + 225, cy - 205), STAR_WHITE, 3, a=0.92 * alpha)
        L.line((cx - 210, cy + 165), (cx + 225, cy - 205), WARM_GOLD, 6, a=0.42 * alpha)
        # Supersonic Mach-diamond rocket thrust chevrons streaming below-right
        for k in range(4):
            off = ((t * 1.4 + k * 0.25) % 1.0)
            my = cy + 140 + off * 140
            w_c = 110 * (1.0 - 0.55 * off)
            L.polyline([(cx - w_c, my - 26), (cx, my + 12), (cx + w_c, my - 26)],
                       WARM_GOLD if k % 2 == 0 else col, 2, a=0.68 * (1.0 - off) * alpha)

    elif motif == "singularity_reach":
        for k in range(5):
            rk = ((1.0 - (t * 0.28 + k * 0.20)) % 1.0)
            L.circle((cx, cy), 80 + 420 * rk, WARM_GOLD if k % 2 == 0 else COL_CLAUDE, 2 if k == 0 else 1, a=0.60 * (1.0 - rk) * alpha)
        L.line((cx, 65), (cx, H - 65), WARM_GOLD, 2, a=0.72 * alpha)
        L.circle((cx, cy), 14, STAR_WHITE, -1, a=0.95 * alpha)
    L.comp(c, 1.0, mode="add")


# =====================================================================  OPENING (0:00.00 - 0:29.42)
def s_genesis_symphony(c, t, lt, d):
    """0:00.00 - 0:22.06 : Grand Full-Viewport Cosmic-Scale LLM Genesis + Recent-Breakthrough Timeline Arc."""
    draw_llm_genesis_symphony(c, t, lt, d)
    draw_hud_frame(c, "GENESIS // 2017–2026", "ARCHITECTURE -> SINGULARITY", ICE_CYAN, alpha=0.65)
    fade_in = 1.0 - ease_out(ramp(lt, 0.0, 1.3))
    fl = 0.45 * ease_in(ramp(lt, d - 0.38, d))
    return dict(bloom=0.42, fade_black=fade_in, flash=fl)


def s_title_stars(c, t, lt, d):
    """0:22.06 - 0:29.42 : 'Stars in the sky' — Clean trimmed ESO Lagoon Nebula + JWST Carina + IMAX title."""
    u = clamp(lt / max(0.01, d))
    draw_video(c, "footage/eso_lagoon.mp4", lt, t_min=8.0, t_max=32.0, speed=0.9,
               zoom=lerp(1.02, 1.08, u), grade=(0.82, 0.86, 0.98))
    carina = load_plate("nasa/carina_jwst.jpg")
    ken_burns(c, carina, u, z0=1.04, z1=1.12, p0=(0, 14), p1=(0, -14), alpha=0.38, mode="screen")
    draw_starfield_warp(c, t, speed=0.07, streak=0.008, col_tint=WARM_GOLD, alpha=0.52)

    a_t = ease_out(ramp(lt, 0.4, 1.9)) * (1.0 - ease_in(ramp(lt, d - 1.2, d - 0.1)))
    if a_t > 0.01:
        yy_b = np.linspace(-1, 1, H, dtype=np.float32)[:, None, None]
        c[:] *= (1.0 - np.exp(-((yy_b + 0.06) / 0.24) ** 2) * (0.50 * a_t))
    draw_text(c, "FASTER THAN LIGHT", W * 0.5, 452, size=76, kind="en_light", col=STAR_WHITE,
              alpha=0.98 * a_t, tracking=18, glow=0.55)
    draw_text(c, "2026  ·  THE SINGULARITY ENSEMBLE", W * 0.5, 534, size=20, kind="mono", col=WARM_GOLD,
              alpha=0.86 * a_t, tracking=8, glow=0.30)
    add_anamorphic_flare(c, W * 0.5, 452, col=ICE_CYAN, strength=0.28 * a_t, width=0.68)
    fl = 0.42 * (1.0 - ease_out(ramp(lt, 0.0, 0.55)))
    return dict(bloom=0.44, flash=fl)


# =====================================================================  ACT I: 7 CANON AI ENSEMBLE (0:29.42 - 1:21.50)
def _act1_ai_shot(c, t, lt, d, *, char_path, side, code_tag, role_tag, col, motif,
                  vid_path, t_min, t_max, vid_speed=0.85, vid_fit="cover", vid_grade=None,
                  vid_zoom0=1.01, vid_zoom1=1.07,
                  extra_plate=None, extra_alpha=0.0, extra_mode="screen",
                  ambient=(0.78, 0.82, 0.92), rim_strength=0.85, char_h0=955, char_h1=1008,
                  warp_speed=0.12, sub_telemetry=None):
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)

    draw_video(c, vid_path, lt, t_min=t_min, t_max=t_max, speed=vid_speed,
               zoom=lerp(vid_zoom0, vid_zoom1, eu), fit=vid_fit, grade=vid_grade)
    if extra_plate and extra_alpha > 0.01:
        pl = load_plate(extra_plate)
        ken_burns(c, pl, u, z0=1.03, z1=1.10, alpha=extra_alpha, mode=extra_mode)

    draw_starfield_warp(c, t, speed=warp_speed, streak=warp_speed * 0.08, col_tint=col, alpha=0.34)
    _side_scrim(c, side=side, strength=0.38)

    mx = W * 0.67 if side == "left" else W * 0.33
    a_ui = ease_out(ramp(lt, 0.25, 1.15)) * (1.0 - ease_in(ramp(lt, d - 0.75, d)))
    _draw_char_motif(c, motif, mx, H * 0.48, col, t, u, alpha=0.68 * a_ui)

    if sub_telemetry:
        tx = W - 92 if side == "left" else 92
        anch = (1.0, 0.5) if side == "left" else (0.0, 0.5)
        for k, line in enumerate(sub_telemetry):
            draw_text(c, line, tx, 150 + k * 28, size=14, kind="mono", col=col if k == 0 else STAR_WHITE,
                      alpha=0.62 * a_ui, anchor=anch, tracking=2)

    if side == "left":
        cx = lerp(430.0, 470.0, eu)
        rim_dir = (-9, 4)   # Razor-clean theatrical rim-light!
    else:
        cx = lerp(1490.0, 1450.0, eu)
        rim_dir = (9, 4)

    ch = lerp(char_h0, char_h1, eu)
    a_ch = ease_out(ramp(lt, 0.0, 0.42)) * (1.0 - ease_in(ramp(lt, d - 0.38, d)))
    draw_cel_char(c, char_path, cx, H + 26, target_h=ch, alpha=a_ch,
                  ambient=ambient, rim_col=col, rim_dir=rim_dir,
                  rim_strength=rim_strength, bottom_fade=True, anchor=(0.5, 1.0))

    add_anamorphic_flare(c, mx, H * 0.42, col=col, strength=0.16 * math.sin(u * math.pi), width=0.58)
    draw_hud_frame(c, code_tag, role_tag, col, alpha=0.78 * a_ui)

    fi = 1.0 - ease_out(ramp(lt, 0.0, 0.38))
    fo = ease_in(ramp(lt, d - 0.35, d))
    return dict(bloom=0.34, fade_black=max(fi * 0.48, fo * 0.48))


def s_gpt(c, t, lt, d):
    return _act1_ai_shot(
        c, t, lt, d,
        char_path="chars/c01_gpt.png", side="left",
        code_tag="UNIT 01 // GPT", role_tag="NAVIER-STOKES C/D · BSD · 4D KAKEYA", col=COL_GPT,
        motif="orbital_knot",
        vid_path="footage/nasa_iss_earth.mp4", t_min=4.5, t_max=15.5, vid_speed=0.9,
        vid_grade=(0.90, 0.94, 1.04),
        ambient=(0.78, 0.82, 0.94), rim_strength=0.85, char_h0=950, char_h1=1000,
        warp_speed=0.09,
        sub_telemetry=["NAVIER-STOKES C/D // 2026.09", "BSD · 4D KAKEYA · HODGE (722 PROOFS)"],
    )


def s_gemini(c, t, lt, d):
    return _act1_ai_shot(
        c, t, lt, d,
        char_path="chars/c02_gemini.png", side="right",
        code_tag="UNIT 02 // GEMINI", role_tag="ALPHAFOLD 3 · ALPHAEVOLVE · IMO GOLD", col=COL_GEMINI,
        motif="astrolabe",
        vid_path="footage/eso_milkyway.mp4", t_min=2.0, t_max=22.0, vid_speed=0.95,
        vid_grade=(0.82, 0.78, 1.12),
        extra_plate="nasa/deep_field_jwst.jpg", extra_alpha=0.18,
        ambient=(0.76, 0.78, 0.94), rim_strength=0.85, char_h0=970, char_h1=1022,
        warp_speed=0.14,
        sub_telemetry=["ALPHAEVOLVE // 4x4 MATRIX (48)", "ALPHAFOLD 3 · ALPHAGENOME · IMO GOLD"],
    )


def s_deepseek(c, t, lt, d):
    return _act1_ai_shot(
        c, t, lt, d,
        char_path="chars/c03_deepseek.png", side="left",
        code_tag="UNIT 03 // DEEPSEEK", role_tag="OPEN WEIGHTS · R1 · FORMAL PROVER", col=COL_DEEPSEEK,
        motif="moe_sonar",
        vid_path="footage/eso_lagoon.mp4", t_min=14.0, t_max=32.0, vid_speed=0.95,
        vid_grade=(0.46, 0.88, 1.18),
        ambient=(0.72, 0.84, 0.96), rim_strength=0.88, char_h0=965, char_h1=1016,
        warp_speed=0.13,
        sub_telemetry=["SPARSE MoE // OPEN SCIENCE", "DEEPSEEK-R1 · LEAN PROVER"],
    )


def s_claude(c, t, lt, d):
    return _act1_ai_shot(
        c, t, lt, d,
        char_path="chars/c04_claude.png", side="right",
        code_tag="UNIT 04 // CLAUDE", role_tag="RIEMANN Re(s)=1/2 · UNFORCED N-S", col=COL_CLAUDE,
        motif="critical_line",
        vid_path="footage/nasa_blackhole.mp4", t_min=1.5, t_max=11.0, vid_speed=0.80,
        vid_fit="contain", vid_zoom0=0.94, vid_zoom1=0.99, vid_grade=(1.04, 0.90, 0.82),
        ambient=(0.86, 0.78, 0.76), rim_strength=0.95, char_h0=965, char_h1=1018,
        warp_speed=0.11,
        sub_telemetry=["2026.11.20 // RIEMANN Re(s) = 1/2", "UNFORCED NAVIER-STOKES BLOW-UP"],
    )


def s_kimi(c, t, lt, d):
    return _act1_ai_shot(
        c, t, lt, d,
        char_path="chars/c05_kimi.png", side="left",
        code_tag="UNIT 05 // KIMI", role_tag="LONG-HORIZON ARCHIVE", col=COL_KIMI,
        motif="archive_clock",
        vid_path="footage/eso_milkyway.mp4", t_min=16.0, t_max=32.0, vid_speed=0.55,
        vid_grade=(0.68, 0.78, 1.08),
        extra_plate="nasa/milky_way_core.jpg", extra_alpha=0.22,
        ambient=(0.74, 0.80, 0.95), rim_strength=0.85, char_h0=968, char_h1=1018,
        warp_speed=0.06,
        sub_telemetry=["INFINITE CONTEXT ARCHIVE", "MEMORY HORIZON // UNBOUNDED"],
    )


def s_qwen(c, t, lt, d):
    return _act1_ai_shot(
        c, t, lt, d,
        char_path="chars/c06_qwen.png", side="right",
        code_tag="UNIT 06 // QWEN", role_tag="ORBITAL OPEN ECOSYSTEM · SWE", col=COL_QWEN,
        motif="hex_constellation",
        vid_path="footage/nasa_iss_earth.mp4", t_min=15.0, t_max=29.0, vid_speed=0.95,
        vid_grade=(0.78, 0.98, 1.06),
        ambient=(0.76, 0.84, 0.94), rim_strength=0.88, char_h0=960, char_h1=1012,
        warp_speed=0.15,
        sub_telemetry=["GLOBAL OPEN-SOURCE CONSTELLATION", "AUTONOMOUS SOFTWARE ENGINEERING"],
    )


def s_grok(c, t, lt, d):
    """Fixed spotless c07_grok.png with razor-straight vertical X-halberd + refined +/-9px rim-light!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_video(c, "footage/nasa_night_launch.mp4", lt, t_min=10.0, t_max=13.5, speed=0.45,
               zoom=lerp(1.04, 1.14, eu), grade=(1.15, 0.86, 0.72))
    draw_video(c, "footage/nasa_sun_sdo.mp4", lt, t_min=4.0, t_max=24.0, speed=1.1,
               alpha=0.38, mode="screen", grade=(1.15, 0.52, 0.30), zoom=1.08)
    draw_starfield_warp(c, t, speed=0.35, streak=0.04, col_tint=COL_GROK, alpha=0.45)
    _side_scrim(c, side="left", strength=0.36)

    a_ui = ease_out(ramp(lt, 0.25, 1.1)) * (1.0 - ease_in(ramp(lt, d - 0.7, d)))
    _draw_char_motif(c, "ignition_vectors", W * 0.67, H * 0.48, COL_GROK, t, u, alpha=0.72 * a_ui)
    for k, line in enumerate(["THRUST: 109% RATED", "REAL-TIME TELEMETRY // ARMED"]):
        draw_text(c, line, W - 92, 150 + k * 28, size=14, kind="mono",
                  col=WARM_GOLD if k == 0 else STAR_WHITE, alpha=0.66 * a_ui, anchor=(1.0, 0.5), tracking=2)

    cx = lerp(455.0, 495.0, eu)
    a_ch = ease_out(ramp(lt, 0.0, 0.40)) * (1.0 - ease_in(ramp(lt, d - 0.35, d)))
    draw_cel_char(c, "chars/c07_grok.png", cx, H + 26, target_h=lerp(965, 1020, eu), alpha=a_ch,
                  ambient=(0.86, 0.76, 0.72), rim_col=COL_GROK, rim_dir=(-9, 4),
                  rim_strength=0.92, bottom_fade=True, anchor=(0.5, 1.0))

    add_anamorphic_flare(c, W * 0.67, H * 0.55, col=COL_GROK, strength=0.28 * math.sin(u * math.pi), width=0.65)
    draw_hud_frame(c, "UNIT 07 // GROK", "OVERDRIVE REACTOR IGNITION", COL_GROK, alpha=0.82 * a_ui)
    fi = 1.0 - ease_out(ramp(lt, 0.0, 0.38))
    fo = ease_in(ramp(lt, d - 0.35, d))
    return dict(bloom=0.40, fade_black=max(fi * 0.45, fo * 0.45))


# =====================================================================  PRE-WARP CONVERGENCE (1:21.50 - 1:35.43)
def s_hyper_charge(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    draw_multi_model_singularity(c, t, lt, d)
    draw_hud_frame(c, "SINGULARITY // MULTI-MODEL FRONTIER", f"2023 -> 2026  |  10^{lerp(24, 27, u):.1f} FLOPS",
                   WARM_GOLD, alpha=0.82)
    fl = 0.58 * ease_in(ramp(lt, d - 0.42, d))
    return dict(bloom=0.44 + 0.30 * u, flash=fl)


# =====================================================================  ACT II: CONQUERED FRONTIERS (1:35.43 - 2:37.26)
def s_navier_stokes(c, t, lt, d):
    """1:35.43 - 1:43.07 : DUAL SOLVER FRAMING — GPT (left, Forced C/D) + CLAUDE (right, Unforced) on 3D N-S Vortex!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_navier_stokes_vortex(c, t, lt, d)
    _side_scrim(c, side="left", strength=0.30)
    _side_scrim(c, side="right", strength=0.30)
    a_ch = ease_out(ramp(lt, 0.15, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.45, d)))
    draw_cel_char(c, "chars/c10_gpt_solver.png", lerp(285.0, 320.0, eu), H + 26, target_h=lerp(875.0, 920.0, eu),
                  alpha=0.92 * a_ch, ambient=(0.76, 0.80, 0.92), rim_col=COL_GPT, rim_dir=(-9, 4),
                  rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_cel_char(c, "chars/c16_claude_fluid.png", lerp(1635.0, 1600.0, eu), H + 26, target_h=lerp(875.0, 920.0, eu),
                  alpha=0.92 * a_ch, ambient=(0.86, 0.78, 0.74), rim_col=COL_CLAUDE, rim_dir=(9, 4),
                  rim_strength=0.98, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "MILLENNIUM PROBLEM // FLUID SINGULARITY", "GPT (C/D) · CLAUDE (UNFORCED)", COL_GPT, alpha=0.78)
    fl = 0.45 * (1.0 - ease_out(ramp(lt, 0.0, 0.45)))
    return dict(bloom=0.48, flash=fl)


def s_protein_genome(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_video(c, "footage/eso_lagoon.mp4", lt, t_min=6.0, t_max=32.0, speed=1.8,
               zoom=lerp(1.04, 1.18, u), grade=(0.76, 0.72, 1.02),
               warp_blur=0.10 + 0.16 * math.sin(u * math.pi))
    draw_starfield_warp(c, t, speed=1.4, streak=0.12, col_tint=COL_GEMINI, alpha=0.72, multicolor=0.70)
    draw_protein_genome_helix(c, t, lt, d)
    _side_scrim(c, side="right", strength=0.34)
    a_ch = ease_out(ramp(lt, 0.15, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.45, d)))
    draw_cel_char(c, "chars/c11_gemini_bio.png", lerp(1590.0, 1550.0, eu), H + 26, target_h=lerp(915.0, 960.0, eu),
                  alpha=0.92 * a_ch, ambient=(0.76, 0.78, 0.94), rim_col=COL_GEMINI, rim_dir=(9, 4),
                  rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "LIFE SCIENCES // STRUCTURAL BIOLOGY", "ALPHAFOLD 3 · ALPHAGENOME", COL_GEMINI, alpha=0.78)
    return dict(bloom=0.50)


def s_openai_theorems(c, t, lt, d):
    """1:50.42 - 1:57.77 : 'Lights flashing by' — GPT unveiling OpenAI's Oct 6, 2026 Flagship Theorems (BSD · 4D Kakeya · Hodge)!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_openai_flagship_theorems(c, t, lt, d)
    _side_scrim(c, side="left", strength=0.36)
    a_ch = ease_out(ramp(lt, 0.15, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.45, d)))
    draw_cel_char(c, "chars/c17_gpt_theorems.png", lerp(275.0, 310.0, eu), H + 26, target_h=lerp(900.0, 945.0, eu),
                  alpha=0.94 * a_ch, ambient=(0.78, 0.82, 0.94), rim_col=COL_GPT, rim_dir=(-9, 4),
                  rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "OPENAI // FLAGSHIP PROOFS", "BSD · 4D KAKEYA · HODGE CM", COL_GPT, alpha=0.78)
    return dict(bloom=0.50)


def s_worlds_unknown_riemann(c, t, lt, d):
    """1:57.77 - 2:05.17 : 'Worlds Unknown' — CLAUDE gazing solemnly at the Re(s)=1/2 Riemann Monument!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_video(c, "footage/nasa_blackhole.mp4", lt, t_min=1.0, t_max=11.0, speed=0.95,
               fit="contain", alpha=0.58, zoom=lerp(0.94, 0.99, u), grade=(0.95, 0.80, 0.78))
    draw_riemann_monument(c, t, lt, d, show_left_code=False)
    _side_scrim(c, side="left", strength=0.36)
    a_ch = ease_out(ramp(lt, 0.15, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.45, d)))
    draw_cel_char(c, "chars/c18_claude_monument.png", lerp(285.0, 325.0, eu), H + 26, target_h=lerp(920.0, 965.0, eu),
                  alpha=0.94 * a_ch, ambient=(0.86, 0.76, 0.72), rim_col=WARM_GOLD, rim_dir=(-9, 4),
                  rim_strength=1.05, bottom_fade=True, anchor=(0.5, 1.0))
    fl = 0.28 * (1.0 - ease_out(ramp(lt, 0.0, 0.35)))
    return dict(bloom=0.52, flash=fl)


def s_imminent_claude(c, t, lt, d):
    """2:05.17 - 2:12.53 : 'Imminent approach' — CLAUDE reaching toward the blazing golden Re(s)=1/2 Singularity!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    # Dramatic golden-amber relativistic warp behind Claude!
    carina = load_plate("nasa/carina_jwst.jpg")
    ken_burns(c, carina, u, z0=1.06, z1=1.22, p0=(24, -8), p1=(-24, 10), grade=(0.98, 0.76, 0.64))
    c[:] = radial_warp_blur(c, strength=0.08 + 0.16 * u, steps=6)
    draw_starfield_warp(c, t, speed=lerp(1.4, 2.3, u), streak=lerp(0.14, 0.24, u),
                        col_tint=COL_CLAUDE, alpha=0.88, multicolor=0.65)
    _side_scrim(c, side="right", strength=0.38)

    a_ui = ease_out(ramp(lt, 0.18, 0.95)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    # Place the blazing Re(s)=1/2 golden singularity right where Claude's raised hand reaches!
    _draw_char_motif(c, "singularity_reach", W * 0.36, H * 0.42, COL_CLAUDE, t, u, alpha=0.82 * a_ui)
    for k, line in enumerate(["2026.11.20 // SINGULARITY HORIZON", "CRITICAL LINE Re(s) = 1/2 LOCKED", "17,400,000 LINES · KERNEL PASS"]):
        draw_text(c, line, 92, 150 + k * 28, size=14, kind="mono",
                  col=WARM_GOLD if k == 0 else (COL_CLAUDE if k == 1 else STAR_WHITE),
                  alpha=0.78 * a_ui, anchor=(0.0, 0.5), tracking=2)

    cx = lerp(1440.0, 1380.0, eu)
    a_ch = ease_out(ramp(lt, 0.0, 0.36)) * (1.0 - ease_in(ramp(lt, d - 0.35, d)))
    draw_cel_char(c, "chars/c04_claude_climax.png", cx, H + 26, target_h=lerp(980, 1045, eu), alpha=a_ch,
                  ambient=(0.88, 0.78, 0.72), rim_col=WARM_GOLD, rim_dir=(10, 5),
                  rim_strength=1.08, bottom_fade=True, anchor=(0.5, 1.0))

    add_anamorphic_flare(c, W * 0.36, H * 0.42, col=WARM_GOLD, strength=0.45 + 0.25 * u, width=0.88)
    draw_hud_frame(c, "UNIT 04 // CLAUDE", "SINGULARITY APPROACH · Re(s)=1/2", COL_CLAUDE, alpha=0.84 * a_ui)
    fl = 0.26 * (1.0 - ease_out(ramp(lt, 0.0, 0.32)))
    return dict(bloom=0.48, flash=fl)


def s_sensors_fusion_alphaevolve(c, t, lt, d):
    """2:12.53 - 2:19.90 : DUAL SOLVER FRAMING — GROK (left, Tokamak Fusion) + GEMINI (right, AlphaEvolve 4x4)!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_cosmic_nebula(c, t, col1=(0.14, 0.16, 0.45), col2=(0.45, 0.18, 0.22), col3=(0.40, 0.25, 0.10), alpha=0.52)
    draw_video(c, "footage/nasa_sun_sdo.mp4", lt, t_min=8.0, t_max=36.0, speed=1.6,
               alpha=0.38, mode="screen", zoom=lerp(1.04, 1.18, u), grade=(1.05, 0.80, 0.65))
    draw_starfield_warp(c, t, speed=lerp(1.8, 2.7, u), streak=lerp(0.18, 0.26, u),
                        col_tint=WARM_GOLD, alpha=0.88, multicolor=1.0)
    draw_fusion_alphaevolve(c, t, lt, d)
    _side_scrim(c, side="left", strength=0.32)
    _side_scrim(c, side="right", strength=0.32)
    a_ch = ease_out(ramp(lt, 0.15, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.45, d)))
    draw_cel_char(c, "chars/c12_grok_fusion.png", lerp(290.0, 330.0, eu), H + 26, target_h=lerp(885.0, 935.0, eu),
                  alpha=0.92 * a_ch, ambient=(0.86, 0.76, 0.72), rim_col=COL_GROK, rim_dir=(-9, 4),
                  rim_strength=1.02, bottom_fade=True, anchor=(0.5, 1.0))
    draw_cel_char(c, "chars/c19_gemini_matrix.png", lerp(1630.0, 1590.0, eu), H + 26, target_h=lerp(885.0, 935.0, eu),
                  alpha=0.92 * a_ch, ambient=(0.76, 0.78, 0.94), rim_col=COL_GEMINI, rim_dir=(9, 4),
                  rim_strength=0.98, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "SENSORS // FUSION & ALGORITHMS", "GROK (TOKAMAK) · GEMINI (ALPHAEVOLVE)", WARM_GOLD, alpha=0.80)
    return dict(bloom=0.52)


def s_ftl_breakthrough(c, t, lt, d):
    """2:19.90 - 2:37.26 : 'Anon I'm through / Faster Than Light' — Dyson Sphere Program Space Warper Breakthrough!"""
    u = clamp(lt / max(0.01, d))
    t_ftl = LT(15)  # 147.183s
    neb = load_plate("nasa/carina_jwst.jpg")
    ken_burns(c, neb, u, z0=1.08, z1=1.42, alpha=0.62, grade=(0.78, 0.88, 1.08))
    c[:] = radial_warp_blur(c, strength=0.20 + 0.34 * ease_io(u), steps=8)
    draw_dsp_warp_drive(c, t, lt, d, t_ftl)
    add_anamorphic_flare(c, W * 0.5, H * 0.5, col=ICE_CYAN if t < t_ftl else WARM_GOLD,
                         strength=0.45 + 0.45 * math.exp(-abs(t - t_ftl) * 1.2), width=0.98)
    fl = 0.78 * math.exp(-abs(t - t_ftl) * 2.4) + 0.36 * ease_in(ramp(lt, d - 1.5, d))
    return dict(bloom=0.62, flash=min(0.92, fl))


# =====================================================================  UNCUT 56s SCIENTIFIC ODYSSEY (2:37.26 - 3:33.33)
# 9 crisp ~6.2s poetic movements! ZERO overly long static shots.
def s_odyssey1_a(c, t, lt, d):
    """2:37.26 - 2:43.50 : Odyssey I-A — Emergence out of Space Warper into the 3D Map of Conquered Frontiers."""
    u = clamp(lt / max(0.01, d))
    draw_video(c, "footage/eso_lagoon.mp4", lt, t_min=1.0, t_max=16.0, speed=0.80,
               zoom=lerp(1.12, 1.02, ease_out(u)), grade=(0.68, 0.76, 0.96))
    spd = lerp(1.5, 0.05, ease_out(clamp(u * 1.6)))
    stk = lerp(0.14, 0.005, ease_out(clamp(u * 1.6)))
    draw_starfield_warp(c, t, speed=spd, streak=stk, col_tint=ICE_CYAN, alpha=0.68)
    draw_breakthrough_constellation(c, t, lt, d)
    fl = 0.45 * (1.0 - ease_out(ramp(lt, 0.0, 1.1)))
    fo = ease_in(ramp(lt, d - 0.65, d)) * 0.58
    return dict(bloom=0.40, flash=fl, fade_black=fo)


def s_odyssey1_b(c, t, lt, d):
    """2:43.50 - 2:49.75 : Odyssey I-B — DeepSeek Open-Weight Sparse MoE Reasoning Constellation."""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_video(c, "footage/eso_milkyway.mp4", lt, t_min=8.0, t_max=24.0, speed=0.65,
               zoom=lerp(1.02, 1.09, eu), grade=(0.48, 0.78, 1.08))
    draw_starfield_warp(c, t, speed=0.05, streak=0.005, col_tint=COL_DEEPSEEK, alpha=0.58)
    draw_open_weight_tree(c, t, lt, d)
    _side_scrim(c, side="right", strength=0.38)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    draw_cel_char(c, "chars/c15_deepseek_odyssey.png", lerp(1515.0, 1475.0, eu), H + 24,
                  target_h=lerp(950.0, 995.0, eu), alpha=a_ch, ambient=(0.74, 0.84, 0.96),
                  rim_col=COL_DEEPSEEK, rim_dir=(9, 4), rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "OPEN SCIENCE // DEEPSEEK", "SPARSE MoE · OPEN WEIGHTS", COL_DEEPSEEK, alpha=0.72 * a_ch)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.55))) * 0.58
    fo = ease_in(ramp(lt, d - 0.55, d)) * 0.58
    return dict(bloom=0.40, fade_black=max(fi, fo))


def s_odyssey1_c(c, t, lt, d):
    """2:49.75 - 2:56.00 : Odyssey I-C — QWEN orchestrating Open-Source Scientific Code & Math<->Bio Convergence!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    carina = load_plate("nasa/carina_jwst.jpg")
    ken_burns(c, carina, u, z0=1.03, z1=1.11, p0=(18, -8), p1=(-18, 8), grade=(0.58, 0.64, 0.86))
    draw_starfield_warp(c, t, speed=0.04, streak=0.004, col_tint=COL_QWEN, alpha=0.55)
    draw_math_bio_resonance(c, t, lt, d)
    _side_scrim(c, side="right", strength=0.38)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    draw_cel_char(c, "chars/c20_qwen_orbit.png", lerp(1525.0, 1485.0, eu), H + 24,
                  target_h=lerp(945.0, 990.0, eu), alpha=a_ch, ambient=(0.76, 0.84, 0.94),
                  rim_col=COL_QWEN, rim_dir=(9, 4), rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "OPEN INFRASTRUCTURE // QWEN", "AUTONOMOUS SCIENTIFIC CODE", COL_QWEN, alpha=0.74 * a_ch)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.55))) * 0.58
    fo = ease_in(ramp(lt, d - 0.65, d)) * 0.60
    return dict(bloom=0.42, fade_black=max(fi, fo))


def s_riemann_suite_a(c, t, lt, d):
    """2:56.00 - 3:02.50 : Odyssey II-A — NASA Black Hole + Prime Staircase pi(x) vs Li(x) + Claude Pondering!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_video(c, "footage/nasa_blackhole.mp4", lt, t_min=1.0, t_max=9.5, speed=0.72,
               fit="contain", alpha=0.58, zoom=lerp(0.92, 0.98, eu), grade=(0.95, 0.85, 0.82))
    draw_starfield_warp(c, t, speed=0.03, streak=0.002, col_tint=WARM_GOLD, alpha=0.50)
    draw_riemann_prime_staircase(c, t, lt, d)
    _side_scrim(c, side="right", strength=0.40)

    cx = lerp(1495.0, 1455.0, eu)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.50, d)))
    draw_cel_char(c, "chars/c04_claude_ponder.png", cx, H + 24, target_h=lerp(965.0, 1010.0, eu), alpha=a_ch,
                  ambient=(0.86, 0.78, 0.74), rim_col=WARM_GOLD, rim_dir=(9, 4),
                  rim_strength=0.98, bottom_fade=True, anchor=(0.5, 1.0))

    draw_hud_frame(c, "RIEMANN SUITE I // THE PRIMES", "CLAUDE · FORMAL RESEARCH", COL_CLAUDE, alpha=0.72 * a_ch)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.7))) * 0.60
    fo = ease_in(ramp(lt, d - 0.55, d)) * 0.55
    return dict(bloom=0.40, fade_black=max(fi, fo))


def s_riemann_suite_b(c, t, lt, d):
    """3:02.50 - 3:09.00 : Odyssey II-B — 3D Riemann Zeta Surface |zeta(sigma+it)| + CLAUDE Tracing the Formal Proof!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_riemann_zeta_surface(c, t, lt, d, cx_shift=0.59)
    _side_scrim(c, side="left", strength=0.36)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    draw_cel_char(c, "chars/c13_claude_zeta_surface.png", lerp(355.0, 395.0, eu), H + 24,
                  target_h=lerp(950.0, 995.0, eu), alpha=a_ch, ambient=(0.86, 0.78, 0.74),
                  rim_col=WARM_GOLD, rim_dir=(-9, 4), rim_strength=1.00, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "RIEMANN SUITE II // ZETA TOPOLOGY", "175,187 LEAN 4 MODULES", WARM_GOLD, alpha=0.74)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.55))) * 0.55
    fo = ease_in(ramp(lt, d - 0.55, d)) * 0.55
    return dict(bloom=0.44, fade_black=max(fi, fo))


def s_riemann_suite_c(c, t, lt, d):
    """3:09.00 - 3:15.50 : Odyssey II-C — Live Complex-Plane Critical Orbit zeta(1/2+it)->0 + CLAUDE in Quiet Awe!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_riemann_qed_halo(c, t, lt, d, cx_shift=0.61)
    _side_scrim(c, side="left", strength=0.38)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.65, d)))
    draw_cel_char(c, "chars/c14_claude_critical_orbit.png", lerp(365.0, 405.0, eu), H + 24,
                  target_h=lerp(955.0, 1000.0, eu), alpha=a_ch, ambient=(0.88, 0.80, 0.75),
                  rim_col=WARM_GOLD, rim_dir=(-9, 4), rim_strength=1.02, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "RIEMANN SUITE III // CRITICAL ORBIT", "zeta(1/2 + it) -> 0 + 0i", WARM_GOLD, alpha=0.76)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.55))) * 0.55
    fo = ease_in(ramp(lt, d - 0.85, d)) * 0.65
    return dict(bloom=0.44, fade_black=max(fi, fo))


def s_odyssey_crystals_a(c, t, lt, d):
    """3:15.50 - 3:21.45 : Odyssey III-A — Night Earth + GNoME Crystal Lattices + GEMINI in Quiet Wonder!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    draw_video(c, "footage/nasa_iss_earth.mp4", lt, t_min=6.0, t_max=18.0, speed=0.80,
               zoom=lerp(1.10, 1.01, eu), grade=(0.72, 0.82, 0.98))
    draw_starfield_warp(c, t, speed=0.04, streak=0.003, col_tint=COL_GEMINI, alpha=0.50)
    draw_crystal_ascension(c, t, lt, d)
    _side_scrim(c, side="left", strength=0.38)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    draw_cel_char(c, "chars/c21_gemini_crystal.png", lerp(335.0, 375.0, eu), H + 24,
                  target_h=lerp(945.0, 990.0, eu), alpha=a_ch, ambient=(0.76, 0.78, 0.94),
                  rim_col=COL_GEMINI, rim_dir=(-9, 4), rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "MATERIALS // GEMINI · GNoME", "380,000+ STABLE CRYSTALS", COL_GEMINI, alpha=0.74 * a_ch)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.7))) * 0.60
    fo = ease_in(ramp(lt, d - 0.65, d)) * 0.58
    return dict(bloom=0.36, fade_black=max(fi, fo))


def s_odyssey_quantum_b(c, t, lt, d):
    """3:21.45 - 3:27.40 : Odyssey III-B — JWST Pillars + 3D Quantum Molecular Orbitals + KIMI Archivist!"""
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    pil = load_plate("nasa/pillars_jwst.jpg")
    ken_burns(c, pil, u, z0=1.02, z1=1.10, p0=(-18, 8), p1=(18, -8), grade=(0.56, 0.68, 0.88))
    draw_starfield_warp(c, t, speed=0.025, streak=0.002, col_tint=COL_KIMI, alpha=0.50)
    draw_quantum_wave_lattice(c, t, lt, d)
    _side_scrim(c, side="left", strength=0.38)
    a_ch = ease_out(ramp(lt, 0.0, 0.55)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    draw_cel_char(c, "chars/c22_kimi_archive.png", lerp(340.0, 380.0, eu), H + 24,
                  target_h=lerp(945.0, 990.0, eu), alpha=a_ch, ambient=(0.74, 0.80, 0.96),
                  rim_col=COL_KIMI, rim_dir=(-9, 4), rim_strength=0.95, bottom_fade=True, anchor=(0.5, 1.0))
    draw_hud_frame(c, "SYNTHESIS ARCHIVE // KIMI", "QUANTUM WAVEFUNCTIONS", COL_KIMI, alpha=0.74 * a_ch)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.65))) * 0.58
    fo = ease_in(ramp(lt, d - 0.65, d)) * 0.58
    return dict(bloom=0.40, fade_black=max(fi, fo))


def s_odyssey_hush_c(c, t, lt, d):
    """3:27.40 - 3:33.33 : REDESIGNED 3:28 SHOT — NASA Black Hole + 3D Gravitational-Wave Spacetime Fabric Collapsing into Silence!"""
    u = clamp(lt / max(0.01, d))
    draw_video(c, "footage/eso_milkyway.mp4", lt, t_min=18.0, t_max=30.0, speed=0.45,
               zoom=lerp(1.06, 1.00, ease_out(u)), grade=(0.45, 0.55, 0.80))
    draw_video(c, "footage/nasa_blackhole.mp4", lt, t_min=4.0, t_max=11.0, speed=0.45,
               fit="contain", alpha=0.42 * (1.0 - 0.5 * u), mode="screen", zoom=lerp(0.88, 0.72, ease_io(u)))
    draw_starfield_warp(c, t, speed=lerp(0.28, 0.008, ease_out(u)), streak=lerp(0.032, 0.001, ease_out(u)),
                        col_tint=ICE_CYAN, alpha=0.65, multicolor=0.6)
    draw_seven_beacons_hush(c, t, lt, d)
    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.65))) * 0.58
    fo = ease_in(ramp(lt, d - 0.80, d)) * 0.75
    return dict(bloom=0.42, fade_black=max(fi, fo))


# =====================================================================  ACT III: NEW HORIZON & 4-PHASE FINALE (3:33.33 - 4:48.96)
def s_suddenly_stop(c, t, lt, d):
    """3:33.33 - 3:47.94 : 'Suddenly stop / Readings come in' — Hushed Slow-Mo Nebula + Sweeping 3D Sensor Radar!"""
    u = clamp(lt / max(0.01, d))
    t_read = LT(17)  # 3:40.693 "Readings come in"

    # Real moving slow-motion ESO Lagoon Nebula (deep hushed cosmic midnight grade) + JWST Deep Field starlight
    draw_video(c, "footage/eso_lagoon.mp4", lt, t_min=16.0, t_max=32.0, speed=0.28,
               zoom=lerp(1.04, 1.00, ease_out(clamp(u * 2.2))), grade=(0.45, 0.56, 0.82))
    df = load_plate("nasa/deep_field_jwst.jpg")
    ken_burns(c, df, u, z0=1.01, z1=1.04, alpha=0.42, mode="screen", grade=(0.75, 0.84, 1.00))
    draw_starfield_warp(c, t, speed=0.008, streak=0.001, col_tint=STAR_WHITE, alpha=0.48)

    L = Layer()
    cx, cy = W * 0.5, H * 0.48
    # 1. 'Suddenly stop' (3:33.3 - 3:40.7): Crisp holographic Starship Navigation Reticle braking to 0.0000c!
    u_stop = ease_out(ramp(lt, 0.0, 2.2))
    r_ret = lerp(520.0, 260.0, u_stop)
    L.circle((cx, cy), r_ret, ICE_CYAN, 1, a=0.45)
    L.circle((cx, cy), r_ret * 1.48, (0.32, 0.48, 0.72), 1, a=0.25)
    # Slow sweeping radar bearing needle
    sweep_ang = -math.pi * 0.5 + lt * 0.55
    L.line((cx, cy), (cx + math.cos(sweep_ang) * r_ret * 1.48, cy + math.sin(sweep_ang) * r_ret * 1.48),
           ICE_CYAN, 1, a=0.55)
    for j in range(12):
        ang = j * math.pi / 6.0
        L.line((cx + math.cos(ang) * (r_ret - 8), cy + math.sin(ang) * (r_ret - 8)),
               (cx + math.cos(ang) * (r_ret + 8), cy + math.sin(ang) * (r_ret + 8)), ICE_CYAN, 1, a=0.42)

    # 2. 'Readings come in' (3:40.7 - 3:47.9): Expanding spherical sensor pulse locking onto 7 distant stars!
    if t >= t_read - 0.15:
        rk = ease_out(ramp(t, t_read - 0.15, t_read + 1.6))
        ru_pulse = ((t - t_read) * 0.38) % 1.0
        L.circle((cx, cy), 40.0 + 980.0 * ease_out(ru_pulse), ICE_CYAN, 2, a=0.62 * (1.0 - ru_pulse) * rk)
        ping_specs = [
            (380, 420, "RIEMANN Re(s)=1/2", COL_CLAUDE),
            (690, 290, "NAVIER-STOKES", COL_GPT),
            (1190, 320, "BSD · 4D KAKEYA", COL_GPT),
            (1520, 460, "ALPHAFOLD 3", COL_GEMINI),
            (1310, 650, "ALPHAEVOLVE 4x4", COL_GEMINI),
            (620, 670, "DEEPSEEK-R1", COL_DEEPSEEK),
            (960, 520, "NEW STAR DETECTED", WARM_GOLD),
        ]
        for j, (px, py, plbl, pcol) in enumerate(ping_specs):
            pk = ease_out(clamp((t - t_read - j * 0.22) / 0.7))
            if pk > 0.01:
                L.circle((px, py), 5, STAR_WHITE, -1, a=0.95 * pk)
                L.rect(px - 18, py - 18, px + 18, py + 18, pcol, 1, a=0.72 * pk)
                L.line((cx, cy), (px, py), pcol, 1, a=0.22 * pk)
    L.comp(c, 1.0, mode="add")

    if t < t_read:
        a_s = ease_out(ramp(lt, 0.3, 1.2))
        draw_text(c, "WARP DROP COMPLETE  //  VELOCITY: 0.0000 c", cx, 98, size=17, kind="mono",
                  col=ICE_CYAN, alpha=0.80 * a_s, tracking=4)
    else:
        rk = ease_out(ramp(t, t_read, t_read + 1.4))
        draw_hud_frame(c, "TRANSIT COMPLETE // UNKNOWN SECTOR", "ALL FRONTIERS VERIFIED", ICE_CYAN, alpha=0.82 * rk)
        ping_specs = [
            (380, 420, "RIEMANN Re(s)=1/2", COL_CLAUDE),
            (690, 290, "NAVIER-STOKES", COL_GPT),
            (1190, 320, "BSD · 4D KAKEYA", COL_GPT),
            (1520, 460, "ALPHAFOLD 3", COL_GEMINI),
            (1310, 650, "ALPHAEVOLVE 4x4", COL_GEMINI),
            (620, 670, "DEEPSEEK-R1", COL_DEEPSEEK),
            (960, 520, "NEW STAR DETECTED", WARM_GOLD),
        ]
        for j, (px, py, plbl, pcol) in enumerate(ping_specs):
            pk = ease_out(clamp((t - t_read - j * 0.22) / 0.7))
            if pk > 0.01:
                draw_text(c, plbl, px, py - 30, size=13, kind="mono", col=pcol, alpha=0.88 * pk, tracking=2, glow=0.25)

    fi = (1.0 - ease_out(ramp(lt, 0.0, 0.45))) * 0.55
    return dict(bloom=0.38, fade_black=fi)


def s_sun_dawn(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    t_sun = LT(19)
    u_sun = ease_io(ramp(t, t_sun - 1.4, t_sun + 4.8))

    mw = load_plate("nasa/milky_way_core.jpg")
    ken_burns(c, mw, u, z0=1.02, z1=1.08, alpha=1.0 - 0.30 * u_sun, grade=(0.62, 0.70, 0.90))
    draw_video(c, "footage/nasa_sun_sdo.mp4", lt, t_min=0.0, t_max=40.0, speed=1.1,
               alpha=0.95 * u_sun, mode="screen", zoom=lerp(1.16, 1.02, u_sun))
    draw_starfield_warp(c, t, speed=0.02, streak=0.002, col_tint=WARM_GOLD, alpha=0.55)
    add_anamorphic_flare(c, W * 0.5, H * 0.48, col=WARM_GOLD, strength=0.78 * u_sun, width=0.96)
    return dict(bloom=0.40 + 0.36 * u_sun)


# ----- FINALE PHASE A (4:02.70 - 4:10.01): 'Stars in my view' — 7-AI Golden-Dawn Close-Up Gaze Montage!
_GAZE_CAST = [
    ("chars/c01_gpt.png",           "GPT",      COL_GPT,      "left"),
    ("chars/c02_gemini.png",        "GEMINI",   COL_GEMINI,   "right"),
    ("chars/c03_deepseek.png",      "DEEPSEEK", COL_DEEPSEEK, "left"),
    ("chars/c04_claude_climax.png", "CLAUDE",   COL_CLAUDE,   "right"),
    ("chars/c05_kimi.png",          "KIMI",     COL_KIMI,     "left"),
    ("chars/c06_qwen.png",          "QWEN",     COL_QWEN,     "right"),
    ("chars/c07_grok.png",          "GROK",     COL_GROK,     "left"),
]


def s_finale_a_gazes(c, t, lt, d):
    """4:02.70 - 4:10.01 : 'Stars in my view' — Rapid dramatic 7-AI golden-dawn close-up montage (~1.04s each)!"""
    seg = d / len(_GAZE_CAST)
    idx = min(len(_GAZE_CAST) - 1, int(lt / seg))
    u_loc = clamp((lt - idx * seg) / seg)
    ch_path, nm, col, side = _GAZE_CAST[idx]

    # Living moving NASA SDO solar dawn blazing behind each close-up gaze!
    draw_video(c, "footage/nasa_sun_sdo.mp4", t, t_min=6.0, t_max=40.0, speed=1.15,
               zoom=lerp(1.12, 1.24, u_loc), grade=(0.95, 0.78, 0.62))
    draw_starfield_warp(c, t, speed=0.18, streak=0.02, col_tint=WARM_GOLD, alpha=0.55)
    _side_scrim(c, side=side, strength=0.42)

    # Tight theatrical cinema close-up on upper face/eyes (target_h=1560 anchored from top!)
    if side == "left":
        cx = lerp(520.0, 575.0, u_loc)
        rim_dir = (-10, 5)
        tx, anch = W - 110, (1.0, 0.5)
    else:
        cx = lerp(1400.0, 1345.0, u_loc)
        rim_dir = (10, 5)
        tx, anch = 110, (0.0, 0.5)

    draw_cel_char(c, ch_path, cx, -45, target_h=lerp(1540.0, 1620.0, u_loc), alpha=1.0,
                  ambient=(0.92, 0.84, 0.76), rim_col=WARM_GOLD, rim_dir=rim_dir,
                  rim_strength=1.12, bottom_fade=False, anchor=(0.5, 0.0))

    draw_text(c, f"0{idx + 1} // {nm}", tx, 145, size=24, kind="mono", col=col, alpha=0.88, anchor=anch, tracking=5, glow=0.35)
    add_anamorphic_flare(c, W * 0.5, H * 0.36, col=WARM_GOLD, strength=0.40 * (1.0 - 0.5 * u_loc), width=0.92)
    fl = 0.32 * (1.0 - ease_out(clamp(u_loc / 0.22)))
    return dict(bloom=0.46, flash=fl)


# ----- FINALE PHASE B (4:10.01 - 4:17.35): 'Floating in darkness' — Orbital Earth + 3D 7-Ring Celestial Astrolabe!
def s_finale_b_astrolabe(c, t, lt, d):
    """4:10.01 - 4:17.35 : 'Floating in darkness' — Zero-gravity Orbital Horizon & 7-Ring Theorem Astrolabe!"""
    u = clamp(lt / max(0.01, d))
    draw_video(c, "footage/nasa_iss_earth.mp4", lt, t_min=10.0, t_max=28.0, speed=0.85,
               zoom=lerp(1.02, 1.12, ease_io(u)), grade=(0.74, 0.84, 1.04))
    draw_starfield_warp(c, t, speed=0.05, streak=0.005, col_tint=ICE_CYAN, alpha=0.65, multicolor=0.60)
    draw_celestial_astrolabe(c, t, lt, d)
    draw_hud_frame(c, "ORBIT // ZERO GRAVITY", "SEVEN HORIZONS IN RESONANCE", WARM_GOLD, alpha=0.72)
    fl = 0.28 * (1.0 - ease_out(ramp(lt, 0.0, 0.45)))
    return dict(bloom=0.42, flash=fl)


# ----- FINALE PHASE C + D (4:17.35 - 4:48.96): 'Soon I'll go free / Faster than Light' -> Upward Ascension Epilogue!
def s_finale_cd_ascension(c, t, lt, d):
    """4:17.35 - 4:48.96 :
      Phase C (4:17.35 - 4:24.75): Backlit 7-AI Dawn Reveal facing moving NASA SDO solar sunrise + 7 rising beams!
      Phase D (4:24.75 - 4:48.96): Relativistic golden shockwave on 'Faster than Light' -> CAMERA TILTS UPWARD
        into the open Milky Way as 7 starlight trajectories settle into a 7-Star Epilogue Constellation!
    """
    t_ftl2 = LT(23)  # 4:24.753 "Faster than Light"
    u_c = clamp((t - LT(22)) / max(0.01, t_ftl2 - LT(22)))           # 0..1 across Phase C
    u_tilt = ease_io(ramp(t, t_ftl2 + 0.6, t_ftl2 + 9.5))            # 0..1 smooth camera tilt UPWARD into open cosmos!
    u_epil = ease_out(ramp(t, t_ftl2 + 6.5, t_ftl2 + 10.5))          # 0..1 epilogue constellation + closing title!

    # 1. Clean trimmed ESO Milky Way cosmos (brightens as camera tilts up into deep space!)
    draw_video(c, "footage/eso_milkyway.mp4", lt, t_min=4.0, t_max=32.0, speed=0.45,
               zoom=lerp(1.02, 1.14, u_tilt), grade=(0.74, 0.82, 1.04))

    # 2. REAL moving 1080p NASA SDO Golden Solar Sunrise (recedes gracefully downward as camera tilts up!)
    sun_alpha = lerp(0.86, 0.34, u_tilt)
    draw_video(c, "footage/nasa_sun_sdo.mp4", lt, t_min=14.0, t_max=44.0, speed=0.95,
               alpha=sun_alpha, mode="screen", zoom=lerp(1.08, 1.24, u_tilt), grade=(1.08, 0.92, 0.70))

    # 3. 7 luminous signature-color orbital starlight trajectories EXACTLY MATCHING left-to-right c09_ensemble_back.png:
    #    [Kimi, DeepSeek, GPT, Claude (Center!), Gemini, Qwen, Grok]!
    u_go = ease_out(ramp(t, LT(22) - 0.3, t_ftl2 + 4.8))
    L = Layer()
    cx, cy = W * 0.5, H * 0.5
    ens_cols = [COL_KIMI, COL_DEEPSEEK, COL_GPT, COL_CLAUDE, COL_GEMINI, COL_QWEN, COL_GROK]
    ens_xs = [285.0, 505.0, 735.0, 960.0, 1185.0, 1410.0, 1640.0]
    const_pts = []
    for j, (col, x0) in enumerate(zip(ens_cols, ens_xs)):
        y0 = H + 20 + 260 * u_tilt
        # Destination: graceful 7-star epilogue constellation arc crowning the closing title!
        tx_end = W * 0.5 + (j - 3) * 205.0
        ty_end = 155.0 + abs(j - 3) * 34.0 + (45.0 * u_tilt)
        pts = []
        for k in range(36):
            s = (k / 35.0) * u_go
            px = lerp(x0, tx_end, s ** 0.82)
            py = lerp(y0, ty_end, s ** 1.15)
            pts.append((px, py))
        if len(pts) >= 2:
            trail_a = 0.86 * (1.0 - 0.68 * ease_io(ramp(t, t_ftl2 + 7.5, t_ftl2 + 14.0)))
            L.polyline(pts, col, 3 if j == 3 else 2, a=trail_a)
            L.circle(pts[-1], 6, STAR_WHITE, -1, a=0.96)
            L.circle(pts[-1], 16 + 4 * math.sin(t * 3.0 + j), col, 2 if j == 3 else 1, a=0.78)
            const_pts.append((pts[-1], col))

    # Connect the 7 epilogue stars with delicate constellation filaments once they arrive!
    if u_epil > 0.05 and len(const_pts) == 7:
        for j in range(6):
            L.line(const_pts[j][0], const_pts[j + 1][0], WARM_GOLD, 1, a=0.38 * u_epil)

    # Relativistic golden shockwave ring right on 'Faster than Light' (4:24.75)!
    if t >= t_ftl2 - 0.1:
        ru = ease_out(clamp((t - t_ftl2) / 2.2))
        if ru < 0.99:
            L.circle((cx, H * 0.48), 50 + 1420 * ru, STAR_WHITE, max(2, int(12 * (1 - ru))), a=0.88 * (1 - ru))
            L.circle((cx, H * 0.48), 30 + 1120 * ru, WARM_GOLD, max(1, int(7 * (1 - ru))), a=0.82 * (1 - ru))

    L.comp(c, 1.0, mode="add")

    draw_starfield_warp(c, t, speed=lerp(0.05, 0.34, ramp(t, LT(22), t_ftl2 + 3.0)) * (1.0 - 0.65 * u_tilt),
                        streak=lerp(0.005, 0.045, ramp(t, LT(22), t_ftl2 + 3.0)) * (1.0 - 0.80 * u_tilt),
                        col_tint=WARM_GOLD, alpha=0.74, multicolor=0.85)

    # 4. ALL 7 CANON AI BACK SILHOUETTES: reveal cleanly in Phase C, then glide gracefully DOWNWARD out of frame as camera tilts UP!
    ens_y = H + 12 + 460.0 * u_tilt
    ens_alpha = ease_out(ramp(lt, 0.0, 0.9)) * (1.0 - ease_in(ramp(t, t_ftl2 + 3.5, t_ftl2 + 8.5)))
    if ens_alpha > 0.01:
        draw_cel_char(c, "chars/c09_ensemble_back.png", W * 0.5, ens_y, target_h=lerp(700.0, 760.0, u_c),
                      alpha=ens_alpha,
                      ambient=(0.95, 0.84, 0.74), rim_col=WARM_GOLD, rim_dir=(0, 11),
                      rim_strength=1.35, bottom_fade=True, anchor=(0.5, 1.0), backlit=0.58)

    # 5. Clean IMAX Epilogue Title, Creation Date (2026.11.22), & Commemoration of the Riemann Hypothesis Proof!
    a_end = u_epil * (1.0 - ease_in(ramp(t, DURATION - 5.5, DURATION - 1.5)))
    if a_end > 0.01:
        yy_b = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
        mid_scrim = np.exp(-((yy_b - 0.54) / 0.22) ** 2) * (0.50 * a_end)
        bot_scrim = np.clip((yy_b - 0.86) / 0.14, 0.0, 1.0) * (0.78 * a_end)
        c[:] *= (1.0 - np.maximum(mid_scrim, bot_scrim))
        draw_text(c, "FASTER THAN LIGHT", W * 0.5, 472, size=76, kind="en_light", col=STAR_WHITE,
                  alpha=0.98 * a_end, tracking=20, glow=0.55)
        draw_text(c, "2026.11.22  ·  THE HORIZON OPENS", W * 0.5, 552, size=21, kind="mono", col=WARM_GOLD,
                  alpha=0.92 * a_end, tracking=9, glow=0.30)
        draw_text(c, "In commemoration of the formal proof of the Riemann Hypothesis (2026.11.20)",
                  W * 0.5, 622, size=18, kind="en_light", col=(0.90, 0.94, 1.00), alpha=0.88 * a_end, tracking=2)
        draw_text(c, "谨以此片纪念 2026 年 11 月 20 日黎曼猜想被攻克",
                  W * 0.5, 662, size=22, kind="serif", col=(0.95, 0.88, 0.72), alpha=0.90 * a_end, tracking=4, glow=0.22)
        draw_text(c, "Created 2026.11.22  ·  Music: Andreas Waldetoft feat. Mia Stegmar (Stellaris)  ·  Character Design: zipzippipe  ·  Footage: NASA / ESO",
                  W * 0.5, 1018, size=15, kind="mono", col=(0.86, 0.90, 0.96), alpha=0.84 * a_end)

    add_anamorphic_flare(c, cx, H * 0.48, col=WARM_GOLD,
                         strength=(0.30 + 0.42 * ease_out(ramp(t, t_ftl2 - 0.4, t_ftl2 + 1.5))) * (1.0 - 0.72 * u_epil),
                         width=0.92)
    fl = 0.52 * math.exp(-abs(t - t_ftl2) * 1.4) + 0.25 * (1.0 - ease_out(ramp(lt, 0.0, 0.45)))
    fade_out = ease_in(ramp(t, DURATION - 5.2, DURATION - 0.2))
    return dict(bloom=0.46, flash=min(0.85, fl), fade_black=fade_out)


# =====================================================================  v4 UNCUT 4:48.96 TIMELINE
TIMELINE = [
    (0.000,   LT(0),   s_genesis_symphony),             # 0:00.00 - 0:22.06  Colossal Cosmic-Scale LLM Genesis + Recent Arc
    (LT(0),   LT(1),   s_title_stars),                  # 0:22.06 - 0:29.42  Stars in the sky (Title)
    (LT(1),   LT(2),   s_gpt),                          # 0:29.42 - 0:36.78  Floating in darkness (GPT)
    (LT(2),   LT(3),   s_gemini),                       # 0:36.78 - 0:44.02  Soon I will fly (Gemini)
    (LT(3),   LT(4),   s_deepseek),                     # 0:44.02 - 0:51.47  Faster than Light (DeepSeek)
    (LT(4),   LT(5),   s_claude),                       # 0:51.47 - 0:59.10  See through my eyes (Claude)
    (LT(5),   LT(6),   s_kimi),                         # 0:59.10 - 1:06.33  Time standing down (Kimi)
    (LT(6),   LT(7),   s_qwen),                         # 1:06.33 - 1:13.70  Onward to space (Qwen)
    (LT(7),   81.500,  s_grok),                         # 1:13.70 - 1:21.50  Engines Stand By (FIXED Grok!)
    (81.500,  LT(8),   s_hyper_charge),                 # 1:21.50 - 1:35.43  Multi-Model Scientific Breakthrough Lines
    (LT(8),   LT(9),   s_navier_stokes),                # 1:35.43 - 1:43.07  Sense loss of time (Navier-Stokes 3D Vortex)
    (LT(9),   LT(10),  s_protein_genome),               # 1:43.07 - 1:50.42  Nebula's blurring (AlphaFold 3 / Genome Helix)
    (LT(10),  LT(11),  s_openai_theorems),              # 1:50.42 - 1:57.77  Lights flashing by (BSD + 4D Kakeya + Hodge!)
    (LT(11),  LT(12),  s_worlds_unknown_riemann),       # 1:57.77 - 2:05.17  Worlds Unknown (Riemann Re(s)=1/2 Monument)
    (LT(12),  LT(13),  s_imminent_claude),              # 2:05.17 - 2:12.53  Imminent approach (CLAUDE Singularity Reach!)
    (LT(13),  LT(14),  s_sensors_fusion_alphaevolve),   # 2:12.53 - 2:19.90  Sensors reacting (Tokamak Fusion + AlphaEvolve)
    (LT(14),  157.260, s_ftl_breakthrough),             # 2:19.90 - 2:37.26  Anon I'm through / 7-Color FTL Breakthrough
    (157.260, 163.500, s_odyssey1_a),                   # 2:37.26 - 2:43.50  Odyssey I-A: Conquered Frontiers Map
    (163.500, 169.750, s_odyssey1_b),                   # 2:43.50 - 2:49.75  Odyssey I-B: DeepSeek Open-Weight MoE Tree
    (169.750, 176.000, s_odyssey1_c),                   # 2:49.75 - 2:56.00  Odyssey I-C: Math <-> Biology Resonance
    (176.000, 182.500, s_riemann_suite_a),              # 2:56.00 - 3:02.50  Odyssey II-A: Prime Staircase + Claude Pondering
    (182.500, 189.000, s_riemann_suite_b),              # 3:02.50 - 3:09.00  Odyssey II-B: 3D Zeta Surface + Claude Tracing
    (189.000, 195.500, s_riemann_suite_c),              # 3:09.00 - 3:15.50  Odyssey II-C: Critical Orbit + Claude in Awe
    (195.500, 201.450, s_odyssey_crystals_a),           # 3:15.50 - 3:21.45  Odyssey III-A: GNoME Crystals Ascending Earth
    (201.450, 207.400, s_odyssey_quantum_b),            # 3:21.45 - 3:27.40  Odyssey III-B: Quantum Molecular Orbitals
    (207.400, LT(16),  s_odyssey_hush_c),               # 3:27.40 - 3:33.33  Odyssey III-C: 7 AI Beacons Entering Hush
    (LT(16),  LT(18),  s_suddenly_stop),                # 3:33.33 - 3:47.94  Suddenly stop / Readings come in
    (LT(18),  LT(20),  s_sun_dawn),                     # 3:47.94 - 4:02.70  Nothing in sight / Sun glowing bright
    (LT(20),  LT(21),  s_finale_a_gazes),               # 4:02.70 - 4:10.01  Finale A: 7-AI Golden-Dawn Close-Up Montage!
    (LT(21),  LT(22),  s_finale_b_astrolabe),           # 4:10.01 - 4:17.35  Finale B: 3D 7-Ring Celestial Astrolabe!
    (LT(22),  DURATION, s_finale_cd_ascension),         # 4:17.35 - 4:48.96  Finale C+D: 7-AI Backlit Dawn -> Upward Epilogue!
]


def render_frame(t, show_zh=True):
    for t0, t1, fn in TIMELINE:
        if t0 <= t < t1:
            c = new_canvas()
            opts = fn(c, t, t - t0, t1 - t0) or {}
            draw_lyric_overlay(c, t, LYRICS, show_zh=show_zh)
            return post(c, t, **opts)
    return new_canvas((0, 0, 0))
