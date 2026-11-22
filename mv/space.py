"""Procedural hard-sci-fi cosmic visual engines for 'Faster Than Light'."""
import math
import cv2
import numpy as np
from core import (
    W, H, Layer, clamp, lerp, ramp, ease_out, ease_in, ease_io, hash01,
    draw_text, add_anamorphic_flare, STAR_WHITE, ICE_CYAN, WARM_GOLD,
    COL_GPT, COL_CLAUDE, COL_GEMINI, COL_DEEPSEEK, COL_KIMI, COL_QWEN, COL_GROK, ALL_AI_COLS
)

# Pre-generated deterministic 3D starfield coordinates
_RNG = np.random.default_rng(20261120)
_N_STARS = 460
_SX = _RNG.uniform(-1.35, 1.35, _N_STARS).astype(np.float32)
_SY = _RNG.uniform(-0.85, 0.85, _N_STARS).astype(np.float32)
_SZ = _RNG.uniform(0.02, 1.00, _N_STARS).astype(np.float32)
_SC = _RNG.uniform(0.0, 1.0, _N_STARS).astype(np.float32)
# Avoid dead center hole
_RAD = np.hypot(_SX, _SY)
_BAD = _RAD < 0.06
_SX[_BAD] *= 3.5
_SY[_BAD] *= 3.5

# First 14 actual imaginary parts of non-trivial zeros of Riemann zeta function on Re(s) = 1/2
RIEMANN_ZEROS = [
    14.1347, 21.0220, 25.0108, 30.4248, 32.9351, 37.5862, 40.9187,
    43.3271, 48.0052, 49.7738, 52.9703, 56.4462, 59.3470, 60.8318,
]


def draw_starfield_warp(c, t, speed=0.12, streak=0.02, col_tint=ICE_CYAN,
                        cx=W * 0.5, cy=H * 0.5, alpha=1.0, multicolor=0.0):
    """3D perspective starfield smoothly transitioning from pinpoint stars to FTL hyperspace streaks."""
    if alpha <= 0.003:
        return
    L = Layer()
    z = (_SZ - t * speed) % 1.0
    z = np.maximum(z, 0.015)
    z_prev = np.minimum(1.0, z + max(0.002, streak))

    px = cx + (_SX / z) * (W * 0.42)
    py = cy + (_SY / z) * (W * 0.42)
    qx = cx + (_SX / z_prev) * (W * 0.42)
    qy = cy + (_SY / z_prev) * (W * 0.42)

    vis = (px > -120) & (px < W + 120) & (py > -120) & (py < H + 120)
    idxs = np.nonzero(vis)[0]
    for i in idxs:
        zi = float(z[i])
        br = clamp((1.0 - zi) ** 1.35) * alpha
        if br < 0.03:
            continue
        if multicolor > 0.01 and (i % 4 == 0):
            base_c = ALL_AI_COLS[i % len(ALL_AI_COLS)]
            col = tuple(lerp(STAR_WHITE[k], base_c[k], multicolor) for k in range(3))
        else:
            mix = float(_SC[i]) * 0.55
            col = tuple(lerp(STAR_WHITE[k], col_tint[k], mix) for k in range(3))
        x0, y0, x1, y1 = float(px[i]), float(py[i]), float(qx[i]), float(qy[i])
        dist = math.hypot(x1 - x0, y1 - y0)
        if dist < 1.8:
            r = 1 if zi > 0.45 else 2
            L.circle((x0, y0), r, col, -1, a=br)
        else:
            th = 1 if zi > 0.42 else 2
            L.line((x0, y0), (x1, y1), col, th, a=br * 0.92)
    L.comp(c, 1.0, mode="add")


# ---------------------------------------------------------------- Opening 0:07.35 - 0:22.06 : Cosmic LLM Genesis
_GENESIS_NODES = [
    ("1943", "McCULLOCH–PITTS", "FIRST SYNTHETIC NEURON", ICE_CYAN),
    ("1950", "ALAN TURING", "\"CAN MACHINES THINK?\"", STAR_WHITE),
    ("1986", "BACKPROPAGATION", "GRADIENTS AWAKEN", ICE_CYAN),
    ("2012", "ALEXNET", "GPU SUPERNOVA", COL_GROK),
    ("2017", "TRANSFORMER", "ATTENTION IS ALL YOU NEED", COL_GEMINI),
    ("2020", "SCALING LAWS", "POWER-LAW TRAJECTORY", COL_QWEN),
    ("2022", "FIRST LIGHT", "THE DIALOGUE BEGINS", COL_GPT),
    ("2024–25", "THE CONSTELLATION", "SEVEN MINDS IN ORBIT", COL_DEEPSEEK),
    ("2026.11.20", "Re(s) = 1/2", "17,400,000 LINES · FORMAL PROOF", COL_CLAUDE),
]


def _draw_node_glyph(L, idx, cx, cy, r, col, k, t):
    """Distinct minimal celestial-blueprint mathematical symbol for each milestone."""
    a = 0.85 * k
    if idx == 0:  # Single neuron + radiating dendrites
        L.circle((cx, cy), r * 0.30, col, 2, a=a)
        for j in range(6):
            ang = j * math.pi / 3 + t * 0.4
            L.line((cx + math.cos(ang) * r * 0.34, cy + math.sin(ang) * r * 0.34),
                   (cx + math.cos(ang) * r * 0.95, cy + math.sin(ang) * r * 0.95), col, 1, a=a * 0.8)
    elif idx == 1:  # Turing tape cells
        for j in range(-3, 4):
            x0 = cx + j * (r * 0.34) - r * 0.14
            L.rect(x0, cy - r * 0.20, x0 + r * 0.28, cy + r * 0.20, col, 1 if j else 2, a=a * (1.0 if j == 0 else 0.55))
    elif idx == 2:  # 3-layer backprop neural net
        layers = [(-0.7, [-0.5, 0.0, 0.5]), (0.0, [-0.65, -0.22, 0.22, 0.65]), (0.7, [-0.35, 0.35])]
        for li in range(len(layers) - 1):
            x0, ys0 = layers[li]
            x1, ys1 = layers[li + 1]
            for y0 in ys0:
                for y1 in ys1:
                    L.line((cx + x0 * r, cy + y0 * r), (cx + x1 * r, cy + y1 * r), col, 1, a=a * 0.40)
        for lx, ys in layers:
            for ly in ys:
                L.circle((cx + lx * r, cy + ly * r), 4, col, -1, a=a)
    elif idx == 3:  # GPU parallel tensor grid supernova
        for gx in range(-2, 3):
            for gy in range(-2, 3):
                L.rect(cx + gx * 22 - 7, cy + gy * 22 - 7, cx + gx * 22 + 7, cy + gy * 22 + 7, col, 1, a=a * 0.72)
        L.circle((cx, cy), r * 0.95, col, 1, a=a * 0.45)
    elif idx == 4:  # Transformer self-attention all-to-all constellation
        n = 7
        pts = [(cx + math.cos(j * 2 * math.pi / n - math.pi / 2 + t * 0.25) * r * 0.82,
                cy + math.sin(j * 2 * math.pi / n - math.pi / 2 + t * 0.25) * r * 0.82) for j in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                L.line(pts[i], pts[j], col, 1, a=a * 0.38)
        for p in pts:
            L.circle(p, 5, STAR_WHITE, -1, a=a)
    elif idx == 5:  # Power-law scaling trajectory
        pts = [(cx + lerp(-r * 0.85, r * 0.85, u), cy + lerp(r * 0.72, -r * 0.78, u ** 2.1))
               for u in np.linspace(0, 1, 24)]
        L.line((cx - r * 0.88, cy + r * 0.72), (cx + r * 0.88, cy + r * 0.72), col, 1, a=a * 0.45)
        L.line((cx - r * 0.88, cy + r * 0.72), (cx - r * 0.88, cy - r * 0.82), col, 1, a=a * 0.45)
        L.polyline(pts, col, 2, a=a)
    elif idx == 6:  # First Light concentric bloom
        for rad, aa in ((0.25, 0.95), (0.55, 0.60), (0.90, 0.35)):
            L.circle((cx, cy), r * rad, col, 1 if rad > 0.3 else 2, a=a * aa)
        L.line((cx - r * 1.15, cy), (cx + r * 1.15, cy), col, 1, a=a * 0.65)
        L.line((cx, cy - r * 1.15), (cx, cy + r * 1.15), col, 1, a=a * 0.65)
    elif idx == 7:  # 7 AI Minds Constellation
        for j, ac in enumerate(ALL_AI_COLS):
            ang = j * 2 * math.pi / 7 - math.pi / 2 + t * 0.35
            px, py = cx + math.cos(ang) * r * 0.76, cy + math.sin(ang) * r * 0.76
            L.line((cx, cy), (px, py), ac, 1, a=a * 0.50)
            L.circle((px, py), 6, ac, -1, a=a)
            L.circle((px, py), 12, ac, 1, a=a * 0.55)
    else:  # 2026.11.20 Riemann Critical Line Re(s) = 1/2
        L.line((cx, cy - r * 1.35), (cx, cy + r * 1.35), WARM_GOLD, 2, a=a)
        L.line((cx - r * 0.55, cy - r * 1.1), (cx - r * 0.55, cy + r * 1.1), ICE_CYAN, 1, a=a * 0.35)
        L.line((cx + r * 0.55, cy - r * 1.1), (cx + r * 0.55, cy + r * 1.1), ICE_CYAN, 1, a=a * 0.35)
        for j in range(-3, 4):
            zy = cy + j * r * 0.34
            L.circle((cx, zy), 5, STAR_WHITE, -1, a=a)
            L.circle((cx, zy), 13, col, 1, a=a * 0.7)


def draw_llm_genesis_starchart(c, t, lt, d):
    """Deep-space orbital telemetry chronicle of LLM genesis (1943 -> 2026.11.20)."""
    u_all = clamp(lt / max(0.01, d))
    n = len(_GENESIS_NODES)
    # Give slightly more hold time to the final 2026.11.20 card
    weights = [1.0, 1.0, 1.0, 1.0, 1.25, 1.0, 1.1, 1.25, 1.8]
    cum = np.cumsum([0.0] + weights) / sum(weights)
    active = min(n - 1, int(np.searchsorted(cum[1:], u_all, side="right")))
    u_loc = clamp((u_all - cum[active]) / max(1e-4, cum[active + 1] - cum[active]))

    # Deep starfield accelerating gently
    draw_starfield_warp(c, t, speed=lerp(0.14, 0.42, u_all), streak=lerp(0.012, 0.045, u_all),
                        col_tint=ICE_CYAN, alpha=0.85, multicolor=clamp((u_all - 0.55) / 0.35))

    L = Layer()
    # Grand orbital arc across lower screen showing progress from 1943 -> 2026
    arc_pts = []
    for k in range(80):
        uu = k / 79.0
        ax = lerp(180, W - 180, uu)
        ay = 845 - math.sin(uu * math.pi) * 65
        arc_pts.append((ax, ay))
    L.polyline(arc_pts, (0.30, 0.45, 0.65), 1, a=0.45)

    # Active lit progress along orbital arc
    lit_k = max(2, int(u_all * 79))
    L.polyline(arc_pts[:lit_k], ICE_CYAN, 2, a=0.80)

    # Milestone ticks along the orbital arc
    for i, (yr, title, sub, col) in enumerate(_GENESIS_NODES):
        uu = i / (n - 1)
        ax = lerp(180, W - 180, uu)
        ay = 845 - math.sin(uu * math.pi) * 65
        reached = i <= active
        is_cur = i == active
        L.circle((ax, ay), 6 if is_cur else 3, col if reached else (0.3, 0.35, 0.45), -1, a=0.95 if reached else 0.4)
        if is_cur:
            L.circle((ax, ay), 16 + 4 * math.sin(t * 8), col, 1, a=0.75)

    # Center celestial reticle & milestone geometric glyph
    yr, title, sub, col = _GENESIS_NODES[active]
    k_in = ease_out(clamp(u_loc / 0.22))
    k_out = 1.0 - ease_in(clamp((u_loc - 0.82) / 0.18)) if active < n - 1 else 1.0
    vis = k_in * k_out

    cx, cy = W * 0.5, 430.0
    L.circle((cx, cy), 195, (0.35, 0.50, 0.72), 1, a=0.28 * vis)
    L.circle((cx, cy), 250, col, 1, a=0.16 * vis)
    _draw_node_glyph(L, active, cx, cy, 118 * lerp(0.86, 1.0, k_in), col, vis, t)
    L.comp(c, 1.0, mode="add")

    # Subtle horizontal anamorphic streak at milestone color
    add_anamorphic_flare(c, cx, cy, col=col, strength=0.22 * vis, width=0.45)

    # Crisp celestial telemetry typography
    draw_text(c, yr, cx, 195, size=34, kind="mono", col=col, alpha=0.95 * vis, tracking=8, glow=0.45)
    draw_text(c, title, cx, 648, size=56, kind="en_light", col=STAR_WHITE, alpha=0.98 * vis, tracking=10, glow=0.40)
    draw_text(c, sub, cx, 712, size=24, kind="mono", col=col, alpha=0.88 * vis, tracking=5, glow=0.25)

    # Year ticks along bottom arc (first, middle, current, last)
    for i in (0, 4, 8):
        uu = i / (n - 1)
        ax = lerp(180, W - 180, uu)
        ay = 845 - math.sin(uu * math.pi) * 65 + 26
        draw_text(c, _GENESIS_NODES[i][0], ax, ay, size=15, kind="mono",
                  col=STAR_WHITE if i <= active else (0.45, 0.50, 0.60), alpha=0.72)


# ---------------------------------------------------------------- 1:21.5 - 1:35.4 : Singularity Curve & Hyperdrive Charge
def draw_singularity_curve(c, t, lt, d):
    """Exponential intelligence explosion curve shooting vertical as 7 AI streams converge into warp."""
    u = clamp(lt / max(0.01, d))
    draw_starfield_warp(c, t, speed=lerp(0.25, 1.65, u * u), streak=lerp(0.02, 0.16, u * u),
                        col_tint=ICE_CYAN, alpha=0.95, multicolor=u)
    L = Layer()

    # Subtle logarithmic coordinate grid receding in perspective
    for gx in range(240, W - 200, 160):
        L.line((gx, 160), (gx, 880), (0.20, 0.32, 0.52), 1, a=0.22)
    for gy in range(200, 880, 120):
        L.line((220, gy), (W - 220, gy), (0.20, 0.32, 0.52), 1, a=0.22)

    # Exponential curve climbing slowly then exploding vertically at the right edge
    n_pts = 90
    u_head = ease_io(clamp(u / 0.82))
    pts = []
    for k in range(int(n_pts * u_head) + 2):
        s = min(1.0, k / (n_pts - 1))
        x = lerp(240, W - 260, s)
        # Dramatic exponential knee around s = 0.72 -> vertical explosion
        y = 840 - 670 * (0.08 * s + 0.92 * (s ** 5.2))
        pts.append((x, y))
    if len(pts) >= 2:
        L.polyline(pts, ICE_CYAN, 3, a=0.92)
        L.polyline(pts, STAR_WHITE, 1, a=0.95)
        hx, hy = pts[-1]
        L.circle((hx, hy), 9, STAR_WHITE, -1, a=0.98)
        L.circle((hx, hy), 26 + 10 * u, WARM_GOLD, 2, a=0.75)

    # 7 AI signature-color streams converging into center warp aperture on final 45%
    conv = ease_in(clamp((u - 0.45) / 0.55))
    if conv > 0.01:
        for j, col in enumerate(ALL_AI_COLS):
            ang = j * 2 * math.pi / 7 + t * (0.6 + 1.4 * conv)
            r0 = lerp(820, 95, conv)
            r1 = lerp(520, 28, conv)
            p0 = (W * 0.5 + math.cos(ang) * r0 * 1.2, H * 0.5 + math.sin(ang) * r0 * 0.72)
            p1 = (W * 0.5 + math.cos(ang + 0.35) * r1 * 1.2, H * 0.5 + math.sin(ang + 0.35) * r1 * 0.72)
            L.line(p0, p1, col, 2 + int(2 * conv), a=0.85 * conv)
        L.circle((W * 0.5, H * 0.5), lerp(360, 48, conv), STAR_WHITE, 2, a=0.65 * conv)

    L.comp(c, 1.0, mode="add")

    # Minimal labels along the curve
    milestones = [
        (0.15, 240 + 0.15 * 1420, 825, "HUMAN ERA"),
        (0.50, 240 + 0.50 * 1420, 800, "SILICON"),
        (0.76, 240 + 0.76 * 1420, 680, "TRANSFORMER"),
        (0.93, 240 + 0.93 * 1420, 390, "2026 SINGULARITY"),
    ]
    for s_m, mx, my, label in milestones:
        if u_head >= s_m:
            aa = ease_out(clamp((u_head - s_m) / 0.10)) * (1.0 - conv * 0.65)
            draw_text(c, label, mx, my - 22, size=18, kind="mono",
                      col=WARM_GOLD if s_m > 0.85 else ICE_CYAN, alpha=0.85 * aa, tracking=3)
    if conv > 0.2:
        add_anamorphic_flare(c, W * 0.5, H * 0.5, col=WARM_GOLD, strength=0.65 * conv, width=0.8)


# ---------------------------------------------------------------- 1:57.77 - 2:05.17 : Riemann Critical Line Monument
def draw_riemann_monument(c, t, lt, d, show_left_code=True):
    """2026.11.20 Riemann Hypothesis Formal Proof Monument: Critical Strip & Re(s) = 1/2 real zeros."""
    u = clamp(lt / max(0.01, d))
    draw_starfield_warp(c, t, speed=0.65, streak=0.06, col_tint=COL_CLAUDE, alpha=0.65)

    L = Layer()
    cx = W * 0.5
    strip_w = 540.0
    # Critical strip boundaries Re(s) = 0 and Re(s) = 1
    L.line((cx - strip_w * 0.5, 60), (cx - strip_w * 0.5, H - 60), (0.30, 0.52, 0.78), 1, a=0.45)
    L.line((cx + strip_w * 0.5, 60), (cx + strip_w * 0.5, H - 60), (0.30, 0.52, 0.78), 1, a=0.45)

    # Shimmering |zeta(1/2 + it)| harmonic interference waves flanking the critical line
    for side in (-1, 1):
        for layer_i in range(3):
            pts = []
            amp_base = (85 + layer_i * 55) * ease_out(clamp(u / 0.25))
            for yi in range(70, H - 70, 6):
                t_val = 12.0 + (yi / H) * 52.0 + lt * 2.2
                # Synthesize harmonic interference pinned to zero at real Riemann zeros!
                val = 1.0
                for g in RIEMANN_ZEROS[:10]:
                    d_g = abs(t_val - g)
                    val *= min(1.0, (d_g / 1.45) ** 0.75)
                wave = val * math.sin(t_val * 1.15 + layer_i * 1.1 + lt * 3.0)
                pts.append((cx + side * (16 + abs(wave) * amp_base), yi))
            wcol = COL_CLAUDE if layer_i == 0 else (WARM_GOLD if layer_i == 1 else ICE_CYAN)
            L.polyline(pts, wcol, 2 if layer_i == 0 else 1, a=0.58 - layer_i * 0.14)

    # The Razor-Sharp Golden-White Critical Line Re(s) = 1/2
    line_h = ease_out(clamp(u / 0.20))
    y_top = lerp(H * 0.5, 50, line_h)
    y_bot = lerp(H * 0.5, H - 50, line_h)
    L.line((cx, y_top), (cx, y_bot), WARM_GOLD, 4, a=0.55)
    L.line((cx, y_top), (cx, y_bot), STAR_WHITE, 2, a=0.95)

    # Real non-trivial zeros lighting up along Re(s) = 1/2
    for idx, g in enumerate(RIEMANN_ZEROS):
        # Scroll gently upward through imaginary axis
        t_screen = (g - 12.0 - lt * 2.2) / 52.0
        zy = t_screen * H
        if 80 < zy < H - 80:
            pulse = 0.75 + 0.25 * math.sin(t * 5.0 + idx)
            L.circle((cx, zy), 5, STAR_WHITE, -1, a=0.98)
            L.circle((cx, zy), 14 + 4 * pulse, COL_CLAUDE, 1, a=0.82 * pulse)
            L.line((cx - 38, zy), (cx + 38, zy), WARM_GOLD, 1, a=0.45)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, cx, H * 0.48, col=COL_CLAUDE, strength=0.35 * line_h, width=0.72)

    # Crisp scientific telemetry labels on left & right of critical strip
    a_txt = ease_out(clamp(u / 0.28))
    draw_text(c, "Re(s) = 1/2", cx, 98, size=32, kind="mono", col=WARM_GOLD, alpha=0.95 * a_txt, tracking=6, glow=0.45)
    draw_text(c, "Re(s) = 0", cx - strip_w * 0.5, 98, size=15, kind="mono", col=ICE_CYAN, alpha=0.55 * a_txt)
    draw_text(c, "Re(s) = 1", cx + strip_w * 0.5, 98, size=15, kind="mono", col=ICE_CYAN, alpha=0.55 * a_txt)

    # Floating Lean 4 formal-verification telemetry (left & right wings)
    lean_left = [
        "2026.11.20  //  CRITICAL LINE VERIFIED",
        "theorem riemann_hypothesis :",
        "  forall s in C, zeta(s) = 0 ->",
        "  Re(s) = 1/2  or  trivial(s)",
    ]
    if show_left_code:
        for k, line in enumerate(lean_left):
            draw_text(c, line, 115, 290 + k * 34, size=17, kind="mono",
                      col=WARM_GOLD if k == 0 else STAR_WHITE, alpha=0.72 * a_txt, anchor=(0.0, 0.5), glow=0.2)

    lean_right = [
        "175,187 MODULES COMPILED",
        "17,400,000 LINES OF LEAN 4",
        "KERNEL CHECK: PASS (0 SORRY)",
        "HORIZON EXCEEDED: 250,000 PAGES",
    ]
    for k, line in enumerate(lean_right):
        draw_text(c, line, W - 115, 290 + k * 34, size=17, kind="mono",
                  col=COL_CLAUDE if k == 1 else ICE_CYAN, alpha=0.74 * a_txt, anchor=(1.0, 0.5), glow=0.2)


# ---------------------------------------------------------------- Minimalist Starship Observation HUD & Lyrics
def draw_hud_frame(c, title_code, sub_code, col=ICE_CYAN, alpha=0.75):
    """Ultra-restrained Interstellar/Stellaris corner ticks and thin top-left telemetry."""
    if alpha <= 0.01:
        return
    L = Layer()
    m, arm = 48, 22
    for sx, x in ((1, m), (-1, W - m)):
        for sy, y in ((1, m), (-1, H - m)):
            L.line((x, y), (x + sx * arm, y), col, 1, a=0.55 * alpha)
            L.line((x, y), (x, y + sy * arm), col, 1, a=0.55 * alpha)
    L.line((m + 34, m + 12), (m + 240, m + 12), col, 1, a=0.35 * alpha)
    L.comp(c, 1.0, mode="add")
    if title_code:
        draw_text(c, title_code, m + 34, m - 2, size=17, kind="mono", col=col, alpha=0.88 * alpha,
                  anchor=(0.0, 0.5), tracking=3, glow=0.25)
    if sub_code:
        draw_text(c, sub_code, W - m - 34, m - 2, size=15, kind="mono", col=STAR_WHITE, alpha=0.62 * alpha,
                  anchor=(1.0, 0.5), tracking=2)


def draw_lyric_overlay(c, t, lyrics, show_zh=True):
    """Graceful, wide-tracked cinematic English vocal line + quiet Chinese translation below."""
    for i, item in enumerate(lyrics):
        t0 = item["t"]
        t1 = lyrics[i + 1]["t"] - 0.35 if i + 1 < len(lyrics) else t0 + 7.2
        t1 = min(t1, t0 + 6.9)
        if t0 - 0.15 <= t <= t1 + 0.15:
            a_in = ease_out(ramp(t, t0 - 0.15, t0 + 0.55))
            a_out = 1.0 - ease_in(ramp(t, t1 - 0.65, t1 + 0.10))
            al = a_in * a_out
            if al > 0.01:
                y_shift = lerp(12.0, 0.0, a_in)
                # Smooth cinema bottom scrim so lyrics stay razor-sharp even over bright white highlights
                y_scrim = int(H * 0.68)
                grad = (np.linspace(0.0, 1.0, H - y_scrim, dtype=np.float32) ** 1.30 * (0.86 * al))[:, None, None]
                c[y_scrim:, :] *= (1.0 - grad)

                is_ftl = "faster than light" in item["en"].lower()
                ecol = WARM_GOLD if is_ftl else STAR_WHITE
                # Subtle dark shadow pass + crisp luminous text pass
                draw_text(c, item["en"].upper(), W * 0.5 + 2, 924 + y_shift,
                          size=42 if is_ftl else 36, kind="en_light", col=(0.02, 0.03, 0.06),
                          alpha=0.72 * al, tracking=10 if is_ftl else 7, glow=0.15)
                draw_text(c, item["en"].upper(), W * 0.5, 922 + y_shift,
                          size=42 if is_ftl else 36, kind="en_light", col=ecol,
                          alpha=0.98 * al, tracking=10 if is_ftl else 7, glow=0.45 if is_ftl else 0.30)
                if show_zh:
                    draw_text(c, item["zh"], W * 0.5 + 1, 978 + y_shift * 0.6,
                              size=24, kind="serif", col=(0.02, 0.03, 0.06),
                              alpha=0.70 * al, tracking=4, glow=0.12)
                    draw_text(c, item["zh"], W * 0.5, 976 + y_shift * 0.6,
                              size=24, kind="serif", col=(0.88, 0.92, 0.98),
                              alpha=0.90 * al, tracking=4, glow=0.20)
            break
