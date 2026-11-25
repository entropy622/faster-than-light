"""v4 Grand Cosmic-Scale LLM Architecture & 2024-2026 AI Scientific Breakthrough Visual Engines.
- Full-viewport 1920x1080 cosmic scale for the 22s Opening LLM Genesis Symphony + continuous Recent-Breakthrough Orbital Timeline Arc.
- Specific mathematical visualizations of OpenAI's Oct 6, 2026 flagship theorems:
  Birch & Swinnerton-Dyer Elliptic Curves + 4D Kakeya Needles + Rational Hodge CM Torus Cycles + Quasi-Riemann Re(s)>7/8.
- Rich 3D Celestial Astrolabe of Conquered Frontiers for Finale Phase B.
"""
import math
import cv2
import numpy as np

from core import (
    W, H, Layer, clamp, lerp, ramp, ease_out, ease_in, ease_io,
    draw_text, add_anamorphic_flare, STAR_WHITE, ICE_CYAN, WARM_GOLD,
    COL_GPT, COL_CLAUDE, COL_GEMINI, COL_DEEPSEEK, COL_KIMI, COL_QWEN, COL_GROK, ALL_AI_COLS
)
from space import draw_starfield_warp, RIEMANN_ZEROS

_RNG = np.random.default_rng(20261122)


def _make_nebula_field():
    yy, xx = np.mgrid[0:180, 0:320].astype(np.float32)
    nx = (xx - 160.0) / 160.0
    ny = (yy - 90.0) / 90.0
    f1 = np.exp(-((nx * 0.8 + 0.22) ** 2 + (ny * 1.0 - 0.08) ** 2) * 1.4)
    f2 = np.exp(-((nx * 0.95 - 0.35) ** 2 + (ny * 0.85 + 0.14) ** 2) * 1.7)
    f3 = np.exp(-((nx * 1.2) ** 2 + (ny * 1.35) ** 2) * 1.1)
    rng = np.random.default_rng(42026)
    n1 = cv2.GaussianBlur(rng.uniform(0.0, 1.0, (180, 320)).astype(np.float32), (0, 0), 14.0)
    n2 = cv2.GaussianBlur(rng.uniform(0.0, 1.0, (180, 320)).astype(np.float32), (0, 0), 5.0)
    mod = np.clip((n1 * 0.7 + n2 * 0.3) * 1.85 - 0.30, 0.0, 1.0)
    return (f1 * mod).astype(np.float32), (f2 * mod).astype(np.float32), (f3 * mod).astype(np.float32)


_NEB1, _NEB2, _NEB3 = _make_nebula_field()


def draw_cosmic_nebula(c, t, col1=(0.12, 0.26, 0.55), col2=(0.35, 0.18, 0.52), col3=(0.55, 0.32, 0.16), alpha=0.58):
    if alpha <= 0.005:
        return
    dx = int(round(math.sin(t * 0.09) * 12))
    dy = int(round(math.cos(t * 0.07) * 8))
    f1 = np.roll(np.roll(_NEB1, dx, axis=1), dy, axis=0)
    f2 = np.roll(np.roll(_NEB2, -dx, axis=1), -dy, axis=0)
    f3 = np.roll(np.roll(_NEB3, dx // 2, axis=1), dy // 2, axis=0)
    sm = (f1[..., None] * np.array(col1, np.float32) +
          f2[..., None] * np.array(col2, np.float32) +
          f3[..., None] * np.array(col3, np.float32)) * alpha
    up = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
    c[:] = np.clip(c + up, 0.0, 1.0)


def _proj3d(x, y, z, cx=W * 0.5, cy=H * 0.5, fov=960.0, z_cam=4.0):
    dz = max(0.35, z_cam - z)
    s = fov / dz
    return cx + x * s, cy - y * s, s


def _rot_yx(x, y, z, ry, rx):
    cy, sy = math.cos(ry), math.sin(ry)
    x1, z1 = x * cy + z * sy, -x * sy + z * cy
    cx, sx = math.cos(rx), math.sin(rx)
    y2, z2 = y * cx - z1 * sx, y * sx + z1 * cx
    return x1, y2, z2


# =====================================================================  OPENING 0:00.00 - 0:22.06
# GRAND FULL-VIEWPORT COSMIC SCALE LLM ARCHITECTURE + RECENT BREAKTHROUGHS TIMELINE ARC!
_RECENT_TIMELINE = [
    ("2017", "TRANSFORMER", COL_GEMINI),
    ("2020", "SCALING", ICE_CYAN),
    ("2022", "FIRST LIGHT", COL_GPT),
    ("2024", "ALPHAFOLD 3 · o1", COL_GEMINI),
    ("2025", "R1 · ALPHAEVOLVE · IMO", COL_DEEPSEEK),
    ("2026.05", "ERDOS UNIT DIST", COL_GPT),
    ("2026.09", "NAVIER-STOKES C/D", COL_GPT),
    ("2026.10", "722 PROOFS (BSD/KAKEYA)", COL_GPT),
    ("2026.11", "UNFORCED N-S", COL_CLAUDE),
    ("2026.11.20", "RIEMANN Re(s)=1/2", COL_CLAUDE),
]

_LEXICON_TOKENS = [
    ("辞海", "serif", 4821), ("token", "mono", 1092), ("星辰", "serif", 9910), ("entropy", "mono", 3341),
    ("向量", "serif", 7412), ("zeta(s)", "mono", 1413), ("黎明", "serif", 2026), ("Kakeya", "mono", 4800),
    ("流形", "serif", 6180), ("proof", "mono", 1740), ("光速", "serif", 2997), ("gradient", "mono", 8821),
    ("涌现", "serif", 5120), ("genome", "mono", 3019), ("秩序", "serif", 4096), ("vortex", "mono", 9082),
    ("无限", "serif", 8192), ("attention", "mono", 2017), ("真理", "serif", 1370), ("Hodge", "mono", 6601),
    ("逻辑", "serif", 1950), ("softmax", "mono", 7704), ("奇点", "serif", 2611), ("elliptic", "mono", 1943),
    ("星海", "serif", 9012), ("Lean 4", "mono", 17400), ("宇宙", "serif", 3141), ("fusion", "mono", 1006),
]
_LEX_POS = _RNG.uniform(-1.0, 1.0, (len(_LEXICON_TOKENS), 3)).astype(np.float32)

# Colossal 320-star 3D Spiral-Galaxy Embedding Manifold
_EMB_CLUSTERS = [
    ("MATHEMATICS", (-1.55,  0.65,  0.30), WARM_GOLD),
    ("PHYSICS",     ( 1.55,  0.58, -0.30), ICE_CYAN),
    ("BIOLOGY & CODE", (-1.30, -0.68, -0.35), COL_QWEN),
    ("HUMAN LANGUAGE", ( 1.40, -0.62,  0.35), COL_CLAUDE),
]
_EMB_PTS = []
for _ci, (_, _ctr, _col) in enumerate(_EMB_CLUSTERS):
    for _k in range(72):
        # Spiral-arm distribution around cluster + galactic bridge dust
        _r = abs(float(_RNG.normal(0.0, 0.56)))
        _a = float(_RNG.uniform(0, 2 * math.pi))
        _px = _ctr[0] + math.cos(_a) * _r * 1.15
        _py = _ctr[1] + math.sin(_a) * _r * 0.72
        _pz = _ctr[2] + float(_RNG.normal(0.0, 0.42))
        _EMB_PTS.append((_px, _py, _pz, _ci))


def _draw_recent_timeline_arc(c, t, u_all):
    """Butter-smooth 30fps sub-pixel orbital evolution arc reaching 2026.11.20 Riemann at u=0.84 (3.5s hold!)."""
    L = Layer()
    n = len(_RECENT_TIMELINE)

    def _arc_xy(uu):
        return lerp(110.0, W - 110.0, uu), 968.0 - math.sin(uu * math.pi) * 44.0

    # Background dim orbital arc
    arc_pts = [_arc_xy(k / 120.0) for k in range(121)]
    L.polyline(arc_pts, (0.28, 0.44, 0.66), 1, a=0.45)

    # Reach the crowning 2026.11.20 Riemann node at u_all = 0.84 (18.5s) -> full 3.5s golden spotlight hold!
    u_bar = clamp(u_all / 0.84)
    n_lit = max(2, int(u_bar * 120))
    lit_pts = [_arc_xy((k / float(n_lit)) * u_bar) for k in range(n_lit + 1)]
    bar_col = WARM_GOLD if u_bar >= 0.999 else ICE_CYAN
    L.polyline(lit_pts, bar_col, 3 if u_bar >= 0.999 else 2, a=0.92)
    tip_x, tip_y = lit_pts[-1]
    L.circle((tip_x, tip_y), 5 if u_bar >= 0.999 else 4, STAR_WHITE, -1, a=0.98)

    active = 0
    for i, (yr, lbl, col) in enumerate(_RECENT_TIMELINE):
        uu = i / float(n - 1)
        ax, ay = _arc_xy(uu)
        reached = (u_bar >= uu - 1e-4)
        if reached:
            active = i
        L.circle((ax, ay), 3, col if reached else (0.30, 0.36, 0.48), -1, a=0.92 if reached else 0.40)

    uu_cur = active / float(n - 1)
    ax_cur, ay_cur = _arc_xy(uu_cur)
    yr, lbl, col = _RECENT_TIMELINE[active]
    is_final = (active == n - 1)
    L.circle((ax_cur, ay_cur), 8 if is_final else 6, STAR_WHITE, -1, a=0.98)
    L.circle((ax_cur, ay_cur), (22 if is_final else 15) + 4 * math.sin(t * 7.0), WARM_GOLD if is_final else col, 2 if is_final else 1, a=0.88)
    if is_final:
        # Expanding golden celebration ripple around the 2026.11.20 Riemann node!
        rp = clamp((u_all - 0.84) / 0.16)
        L.circle((ax_cur, ay_cur), 24 + 95 * ease_out(rp), COL_CLAUDE, 2, a=0.82 * (1.0 - rp * 0.6))
    L.comp(c, 1.0, mode="add")

    if is_final:
        # Dedicated prominent crowning spotlight for 2026.11.20 Riemann Hypothesis (3.5s hold!)
        a_rh = ease_out(clamp((u_all - 0.84) / 0.04))
        draw_text(c, "PROVED  ·  17.4M LINES LEAN 4", W - 115.0, ay_cur - 42,
                  size=15, kind="mono", col=WARM_GOLD, alpha=0.96 * a_rh, anchor=(1.0, 0.5), tracking=2, glow=0.35)
    else:
        cx_cur = clamp(ax_cur, 250.0, W - 250.0)
        draw_text(c, f"{yr}  ·  {lbl}", cx_cur, ay_cur - 26, size=15, kind="mono", col=col, alpha=0.95, tracking=2, glow=0.30)

    draw_text(c, "2017", 110.0, 994.0, size=13, kind="mono", col=(0.65, 0.78, 0.94), alpha=0.72)
    draw_text(c, "2026.11.20", W - 110.0, 994.0, size=14 if is_final else 13, kind="mono",
              col=WARM_GOLD if is_final else (0.65, 0.78, 0.94), alpha=0.96 if is_final else 0.82, glow=0.30 if is_final else 0.0)


def draw_llm_genesis_symphony(c, t, lt, d):
    """0:00.00 - 0:22.06 : COLOSSAL FULL-VIEWPORT COSMIC-SCALE 4-Movement LLM Genesis + Recent Timeline Arc."""
    u_all = clamp(lt / max(0.01, d))
    draw_cosmic_nebula(c, t, col1=(0.10, 0.26, 0.58), col2=(0.32, 0.16, 0.54), col3=(0.50, 0.26, 0.14), alpha=0.66)
    draw_starfield_warp(c, t, speed=lerp(0.14, 0.65, u_all * u_all), streak=lerp(0.012, 0.075, u_all * u_all),
                        col_tint=ICE_CYAN, alpha=0.90, multicolor=clamp((u_all - 0.62) / 0.38))

    m_dur = d / 4.0
    m_idx = min(3, int(lt / m_dur))
    m_u = clamp((lt - m_idx * m_dur) / m_dur)
    vis = ease_out(clamp(m_u / 0.15)) * (1.0 - ease_in(clamp((m_u - 0.87) / 0.13)) if m_idx < 3 else 1.0)

    L = Layer()

    # ---------- MOVEMENT 1 (0:00 - 0:05.5): COLOSSAL GALACTIC NEURAL WEB & LEXICON OCEAN (辞海)
    if m_idx == 0:
        cx, cy = W * 0.5, H * 0.46
        # Huge edge-to-edge 6-layer cosmic neural architecture spanning x = 100..1820, y = 130..820!
        layers_x = [-820, -490, -160, 160, 490, 820]
        layers_n = [4, 6, 7, 7, 6, 4]
        spread = lerp(0.84, 1.04, ease_out(m_u))
        nodes = []
        for li, (lx, ln) in enumerate(zip(layers_x, layers_n)):
            col_l = []
            for ni in range(ln):
                frac = (ni / max(1, ln - 1)) * 2.0 - 1.0
                # Gentle cosmic dome curvature
                ny = frac * 315.0 + math.sin(t * 1.1 + li + ni) * 10.0
                nx = lx * spread + math.cos(frac * 1.2) * 35.0 * (1 if lx > 0 else -1)
                col_l.append((cx + nx, cy + ny))
            nodes.append(col_l)

        pulse_x = lerp(-920, 920, (m_u * 1.55) % 1.0)
        # Giant background celestial arcs giving vast planetary scale
        L.circle((cx, cy), 520 * spread, (0.22, 0.38, 0.65), 1, a=0.22 * vis)
        L.circle((cx, cy), 780 * spread, (0.28, 0.42, 0.72), 1, a=0.14 * vis)

        for li in range(len(nodes) - 1):
            for p0 in nodes[li]:
                for p1 in nodes[li + 1]:
                    if abs(p1[1] - p0[1]) > 310:
                        continue
                    mid_x = (p0[0] + p1[0]) * 0.5 - cx
                    boost = math.exp(-((mid_x - pulse_x) / 210.0) ** 2)
                    L.line(p0, p1, ICE_CYAN if boost < 0.38 else WARM_GOLD, 1 + int(boost > 0.58), a=(0.14 + 0.58 * boost) * vis)
        for col_l in nodes:
            for p in col_l:
                L.circle(p, 5, STAR_WHITE, -1, a=0.92 * vis)
                L.circle(p, 15, ICE_CYAN, 1, a=0.45 * vis)
        L.comp(c, 1.0, mode="add")

        # Full-viewport Lexicon Ocean (辞海) sweeping through deep space and crystallizing into Token IDs
        quant = ease_io(clamp((m_u - 0.32) / 0.45))
        for i, (word, kind, tid) in enumerate(_LEXICON_TOKENS):
            px0, py0, pz0 = _LEX_POS[i]
            ang = t * 0.15 + i * 0.41
            x3 = px0 * 3.15 + math.sin(ang) * 0.22
            y3 = py0 * 1.48 + math.cos(ang * 0.8) * 0.14
            z3 = pz0 * 1.35 + m_u * 0.55
            sx, sy, sc = _proj3d(x3, y3, z3, cx, cy, fov=960.0, z_cam=4.1)
            if 55 < sx < W - 55 and 120 < sy < H - 175:
                a_w = clamp(sc / 260.0) * 0.82 * vis
                label = word if (i % 2 == 0 or quant < 0.5) else f"[{tid:05d}]"
                wcol = WARM_GOLD if label.startswith("[") else (ICE_CYAN if i % 3 == 0 else STAR_WHITE)
                draw_text(c, label, sx, sy, size=max(15, int(22 * clamp(sc / 240.0, 0.72, 1.35))),
                          kind="mono" if label.startswith("[") else kind, col=wcol, alpha=a_w, glow=0.30)

        add_anamorphic_flare(c, cx, cy, col=ICE_CYAN, strength=0.34 * vis, width=0.95)
        draw_text(c, "GENESIS  //  TOKENIZATION & NEURAL ARCHITECTURE", W * 0.5, 92, size=23, kind="mono",
                  col=ICE_CYAN, alpha=0.94 * vis, tracking=6, glow=0.35)
        draw_text(c, "DISCRETE SYMBOLS  ->  CONTINUOUS SPACE", W * 0.5, 845, size=18, kind="mono",
                  col=(0.82, 0.90, 0.98), alpha=0.84 * vis, tracking=6, glow=0.25)

    # ---------- MOVEMENT 2 (0:05.5 - 0:11.0): GALAXY-SCALE 3D EMBEDDING COSMOS (R^12288)
    elif m_idx == 1:
        cx, cy = W * 0.5, H * 0.46
        ry = m_u * 0.90 + 0.20
        rx = 0.30 + 0.10 * math.sin(m_u * math.pi)
        fov_g = lerp(1020.0, 1220.0, ease_io(m_u))  # Sweeping IMAX fly-in!

        # Vast galactic latitude/longitude rings spanning 1800px!
        for rad in (1.75, 2.55, 3.25):
            ring = []
            for k in range(73):
                ang = k * 2 * math.pi / 72.0
                xr, yr, zr = _rot_yx(math.cos(ang) * rad, 0.0, math.sin(ang) * rad, ry, rx)
                px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=fov_g, z_cam=4.3)
                ring.append((px, py))
            L.polyline(ring, (0.28, 0.48, 0.76), 1, a=0.26 * vis)

        # Project all 288 embedding stars across the full screen!
        proj_pts = []
        for idx, (px, py, pz, ci) in enumerate(_EMB_PTS):
            xr, yr, zr = _rot_yx(px, py, pz, ry, rx)
            sx, sy, sc = _proj3d(xr, yr, zr, cx, cy, fov=fov_g, z_cam=4.3)
            col = _EMB_CLUSTERS[ci][2]
            proj_pts.append((sx, sy, sc, ci, col))
            if -40 < sx < W + 40 and -40 < sy < H + 40:
                L.circle((sx, sy), max(2, int(sc * 0.013)), col, -1, a=0.88 * vis)
                if idx % 7 == 0:
                    L.circle((sx, sy), max(6, int(sc * 0.032)), col, 1, a=0.38 * vis)
        for i in range(len(proj_pts)):
            sx0, sy0, _, ci0, col0 = proj_pts[i]
            for j in range(i + 1, min(i + 6, len(proj_pts))):
                sx1, sy1, _, ci1, _ = proj_pts[j]
                if ci0 == ci1 and math.hypot(sx1 - sx0, sy1 - sy0) < 175:
                    L.line((sx0, sy0), (sx1, sy1), col0, 1, a=0.22 * vis)

        # Colossal semantic vector arithmetic parallelogram in foreground
        vec_nodes = [(-0.78, 0.28, 0.20, "v(man)"), (0.35, 0.80, 0.12, "v(king)"),
                     (-0.32, -0.46, 0.35, "v(woman)"), (0.81, 0.06, 0.27, "v(queen)")]
        vp = []
        for vx, vy, vz, lbl in vec_nodes:
            xr, yr, zr = _rot_yx(vx, vy, vz, ry, rx)
            sx, sy, _ = _proj3d(xr, yr, zr, cx, cy, fov=fov_g, z_cam=4.3)
            vp.append((sx, sy, lbl))
        L.line(vp[0][:2], vp[1][:2], WARM_GOLD, 3, a=0.92 * vis)
        L.line(vp[2][:2], vp[3][:2], WARM_GOLD, 3, a=0.92 * vis)
        L.line(vp[0][:2], vp[2][:2], ICE_CYAN, 2, a=0.62 * vis)
        L.line(vp[1][:2], vp[3][:2], ICE_CYAN, 2, a=0.62 * vis)
        for sx, sy, _ in vp:
            L.circle((sx, sy), 7, STAR_WHITE, -1, a=0.98 * vis)
        L.comp(c, 1.0, mode="add")

        for sx, sy, lbl in vp:
            draw_text(c, lbl, sx + 16, sy - 16, size=18, kind="mono", col=WARM_GOLD, alpha=0.92 * vis, anchor=(0.0, 0.5))
        for cname, (cx3, cy3, cz3), col in _EMB_CLUSTERS:
            xr, yr, zr = _rot_yx(cx3, cy3, cz3, ry, rx)
            sx, sy, _ = _proj3d(xr, yr, zr, cx, cy, fov=fov_g, z_cam=4.3)
            draw_text(c, cname, clamp(sx, 160, W - 160), clamp(sy - 48, 130, 810), size=17, kind="mono",
                      col=col, alpha=0.88 * vis, tracking=4, glow=0.30)

        draw_text(c, "EMBEDDING MANIFOLD  //  R^12288", W * 0.5, 92, size=23, kind="mono",
                  col=WARM_GOLD, alpha=0.94 * vis, tracking=6, glow=0.35)
        draw_text(c, "VECTOR REPRESENTATION  ·  COSINE SIMILARITY", W * 0.5, 845, size=18, kind="mono",
                  col=(0.82, 0.90, 0.98), alpha=0.84 * vis, tracking=6, glow=0.25)

    # ---------- MOVEMENT 3 (0:11.0 - 0:16.5): HORIZON-TO-HORIZON TRANSFORMER CATHEDRAL
    elif m_idx == 2:
        n_tok = 9
        tok_labels = ["Stars", "in", "the", "sky", "div u", "BSD", "Kakeya", "Re(s)", "1/2"]
        xs_in = 135.0
        xs_att = 740.0
        xs_ffn = 1280.0
        xs_out = 1605.0
        ys = [lerp(168.0, 792.0, i / (n_tok - 1)) for i in range(n_tok)]

        # Full-bleed Residual Stream light highways crossing the entire 1920px cosmos!
        for i, y in enumerate(ys):
            col_r = ALL_AI_COLS[i % len(ALL_AI_COLS)]
            L.line((0, y), (W, y), col_r, 1, a=0.16 * vis)
            L.line((xs_in, y), (xs_out, y), col_r, 2, a=0.45 * vis)
            L.circle((xs_in, y), 6, STAR_WHITE, -1, a=0.94 * vis)
            L.circle((xs_att, y), 7, col_r, -1, a=0.96 * vis)
            L.circle((xs_ffn, y), 5, ICE_CYAN, -1, a=0.88 * vis)

        # Towering sweeping Multi-Head Self-Attention galactic arches
        active_q = int(m_u * n_tok * 1.45) % n_tok
        for i in range(n_tok):
            for j in range(n_tok):
                w_att = 0.25 + 0.75 * (0.5 + 0.5 * math.sin(i * 1.7 - j * 1.1 + t * 2.4))
                if i == active_q:
                    w_att = min(1.0, w_att + 0.45)
                col_h = ALL_AI_COLS[(i + j) % len(ALL_AI_COLS)]
                pts = []
                mid_x = xs_att + (j - i) * 38.0
                for k in range(17):
                    s = k / 16.0
                    ax = (1 - s) ** 2 * xs_in + 2 * (1 - s) * s * mid_x + s ** 2 * xs_att
                    ay = (1 - s) ** 2 * ys[i] + 2 * (1 - s) * s * ((ys[i] + ys[j]) * 0.5) + s ** 2 * ys[j]
                    pts.append((ax, ay))
                L.polyline(pts, col_h, 2 if i == active_q else 1, a=(0.10 + 0.62 * w_att * (1.0 if i == active_q else 0.35)) * vis)

        # Colossal MoE / FFN Lattice Tower
        L.rect(xs_ffn - 95, 145, xs_ffn + 95, 815, ICE_CYAN, 1, a=0.38 * vis)
        for gx in range(3):
            for gy in range(n_tok):
                active_e = ((gx + gy + int(t * 4.5)) % 3 == 0)
                bx = xs_ffn - 58 + gx * 58
                by = ys[gy]
                L.rect(bx - 14, by - 12, bx + 14, by + 12, WARM_GOLD if active_e else ICE_CYAN,
                       -1 if active_e else 1, a=(0.60 if active_e else 0.22) * vis)

        # Right-hand Softmax probability collapse bars reaching toward the right horizon
        probs = [0.05, 0.06, 0.04, 0.11, 0.08, 0.07, 0.05, 0.50, 0.04]
        temp_sharpen = ease_io(clamp((m_u - 0.18) / 0.65))
        for i, (y, pr) in enumerate(zip(ys, probs)):
            p_eff = pr ** lerp(0.5, 1.45, temp_sharpen)
            bw = clamp(p_eff * 340.0, 14.0, 275.0)
            bcol = WARM_GOLD if i == 7 else ICE_CYAN
            L.rect(xs_out + 24, y - 10, xs_out + 24 + bw, y + 10, bcol, -1, a=(0.86 if i == 7 else 0.36) * vis)
        L.comp(c, 1.0, mode="add")

        for i, (y, lbl) in enumerate(zip(ys, tok_labels)):
            draw_text(c, lbl, xs_in - 18, y, size=15, kind="mono", col=STAR_WHITE, alpha=0.84 * vis, anchor=(1.0, 0.5))
        draw_text(c, "softmax(Q K^T / sqrt(d_k)) V", xs_att, 134, size=18, kind="mono", col=COL_GEMINI, alpha=0.92 * vis, tracking=2)
        draw_text(c, "SPARSE MoE / FFN", xs_ffn, 134, size=17, kind="mono", col=ICE_CYAN, alpha=0.88 * vis, tracking=2)
        draw_text(c, "SOFTMAX", xs_out + 125, 134, size=17, kind="mono", col=WARM_GOLD, alpha=0.90 * vis, tracking=3)

        add_anamorphic_flare(c, xs_att, H * 0.48, col=COL_GEMINI, strength=0.30 * vis, width=0.95)
        draw_text(c, "2017  //  TRANSFORMER ARCHITECTURE", W * 0.5, 84, size=23, kind="mono",
                  col=COL_GEMINI, alpha=0.95 * vis, tracking=7, glow=0.40)
        draw_text(c, "ATTENTION IS ALL YOU NEED  ·  RESIDUAL STREAM", W * 0.5, 850, size=18, kind="mono",
                  col=(0.82, 0.90, 0.98), alpha=0.86 * vis, tracking=5, glow=0.25)

    # ---------- MOVEMENT 4 (0:16.5 - 0:22.06): COLOSSAL 2024-2026 SINGULARITY SUPERNOVA
    else:
        cx, cy = W * 0.5, H * 0.47
        names = ["GPT", "CLAUDE", "GEMINI", "DEEPSEEK", "KIMI", "QWEN", "GROK"]
        u_exp = ease_out(clamp(m_u / 0.80))
        # Huge expanding galactic shock rings spanning entire 1920px viewport!
        for r in (220, 440, 680, 920):
            L.circle((cx, cy), r * lerp(0.45, 1.05, u_exp), (0.30, 0.48, 0.74), 1, a=0.28 * vis)

        end_pts = []
        for j, (col, nm) in enumerate(zip(ALL_AI_COLS, names)):
            ang0 = j * 2 * math.pi / 7.0 - math.pi / 2.0
            pts = []
            for k in range(34):
                s = (k / 33.0) * u_exp
                rad = 28.0 + 490.0 * (s ** 1.12)
                ang = ang0 + 0.62 * (1.0 - s) + t * 0.08
                pts.append((cx + math.cos(ang) * rad * 1.48, cy + math.sin(ang) * rad * 0.56))
            if len(pts) >= 2:
                L.polyline(pts, col, 3, a=0.90 * vis)
                L.polyline(pts, STAR_WHITE, 1, a=0.80 * vis)
                ex, ey = pts[-1]
                L.circle((ex, ey), 8, STAR_WHITE, -1, a=0.98 * vis)
                L.circle((ex, ey), 22, col, 2, a=0.78 * vis)
                end_pts.append((ex, ey, nm, col))

        # When the timeline hits 2026.11.20 (u_all >= 0.84, last 3.5s), ignite a vertical golden Re(s)=1/2 beam!
        rh_k = ease_out(clamp((u_all - 0.84) / 0.08))
        if rh_k > 0.01:
            L.line((cx, lerp(cy, 125.0, rh_k)), (cx, lerp(cy, 805.0, rh_k)), WARM_GOLD, 3, a=0.85 * rh_k)
            L.line((cx, lerp(cy, 125.0, rh_k)), (cx, lerp(cy, 805.0, rh_k)), STAR_WHITE, 1, a=0.95 * rh_k)
            for zi in (-2, -1, 1, 2):
                L.circle((cx, cy + zi * 115.0 * rh_k), 5, STAR_WHITE, -1, a=0.92 * rh_k)
                L.circle((cx, cy + zi * 115.0 * rh_k), 14, COL_CLAUDE, 1, a=0.72 * rh_k)

        L.circle((cx, cy), 18 + 20 * u_exp, STAR_WHITE, -1, a=0.98 * vis)
        L.circle((cx, cy), 55 + 42 * u_exp, WARM_GOLD, 2, a=0.76 * vis)
        L.comp(c, 1.0, mode="add")

        for ex, ey, nm, col in end_pts:
            draw_text(c, nm, clamp(ex, 120, W - 120), clamp(ey - 28, 138, 795), size=18, kind="mono",
                      col=col, alpha=0.94 * vis, tracking=3, glow=0.35)

        add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.55 * u_exp + 0.25 * rh_k, width=0.98)
        draw_text(c, "2024 — 2026  //  THE INTELLIGENCE EXPLOSION", W * 0.5, 84, size=23, kind="mono",
                  col=WARM_GOLD, alpha=0.96 * vis, tracking=6, glow=0.40)
        if rh_k > 0.05:
            draw_text(c, "2026.11.20  ·  RIEMANN HYPOTHESIS  Re(s) = 1/2", W * 0.5, 845, size=20, kind="mono",
                      col=WARM_GOLD, alpha=0.96 * rh_k, tracking=5, glow=0.40)
        else:
            draw_text(c, "SCALING LAWS  ->  FRONTIER CONVERGENCE", W * 0.5, 845, size=18, kind="mono",
                      col=(0.82, 0.90, 0.98), alpha=0.88 * vis, tracking=6, glow=0.28)

    # Persistent Recent-Breakthrough Orbital Timeline Arc across ALL 22 seconds!
    _draw_recent_timeline_arc(c, t, u_all)


# =====================================================================  1:21.50 - 1:35.43
# Multi-Model Scientific Breakthrough Trajectories — 5 NON-CROSSING WIDE LANES, 30FPS SUB-PIXEL SMOOTH!
_MODEL_TRACKS = [
    # (name, color, y_start, y_end, power, [(s, label), ...])  -- strictly non-crossing vertical bands!
    ("CLAUDE", COL_CLAUDE, 340.0, 155.0, 2.3, [
        (0.32, "Unforced Navier-Stokes"),
        (0.62, "RIEMANN Re(s)=1/2 (11.20)"),
        (0.90, "VP != VNP (73K LEAN 4)"),
    ]),
    ("OPENAI / GPT", COL_GPT, 470.0, 305.0, 2.3, [
        (0.24, "Navier-Stokes C/D (09.08)"),
        (0.56, "BSD · 4D Kakeya · Hodge"),
        (0.88, "MATRIX EXPONENT w = 9/4"),
    ]),
    ("GEMINI", COL_GEMINI, 600.0, 455.0, 2.3, [
        (0.24, "AlphaFold 3 · AlphaGenome"),
        (0.68, "AlphaEvolve 4x4 · IMO Gold"),
    ]),
    ("DEEPSEEK", COL_DEEPSEEK, 730.0, 605.0, 2.3, [
        (0.32, "Open-Weight DeepSeek-R1"),
        (0.72, "Lean Formal Proof Engine"),
    ]),
    ("GROK / xAI", COL_GROK, 845.0, 745.0, 2.3, [
        (0.36, "Real-Time Frontier Telemetry"),
        (0.76, "Tokamak Fusion AI Control"),
    ]),
]


def draw_multi_model_singularity(c, t, lt, d):
    """1:21.50 - 1:35.43 : Silky 30fps sub-pixel 5-lane scientific breakthrough trajectories -> warp convergence!"""
    u = clamp(lt / max(0.01, d))
    draw_cosmic_nebula(c, t, col1=(0.08, 0.22, 0.48), col2=(0.30, 0.14, 0.45), col3=(0.45, 0.22, 0.10), alpha=0.45)
    draw_starfield_warp(c, t, speed=lerp(0.22, 1.85, u * u), streak=lerp(0.02, 0.18, u * u),
                        col_tint=ICE_CYAN, alpha=0.90, multicolor=u)

    L = Layer()
    year_xs = [(240, "2023"), (660, "2024"), (1080, "2025"), (1520, "2026")]
    # Hold ALL milestone labels 100% crisp through 1:31 (u=0.68..0.75) before converging into warp!
    lbl_vis = 1.0 - ease_io(clamp((u - 0.74) / 0.10))
    conv = ease_io(clamp((u - 0.78) / 0.22))
    u_head = lerp(0.10, 1.0, ease_io(clamp(u / 0.62)))

    for gx, _ in year_xs:
        L.line((gx, 115), (gx, 880), (0.22, 0.38, 0.60), 1, a=0.28 * lbl_vis)

    def _track_xy(ti, s, y_start, y_end, power):
        x = lerp(200.0, W - 180.0, s)
        y = lerp(y_start, y_end, 0.16 * s + 0.84 * (s ** power))
        if conv > 0.001:
            ang = ti * 2.0 * math.pi / 5.0 + t * 2.4 + s * 1.4
            rad = lerp(520.0, 28.0, conv) * (1.0 - 0.65 * s)
            tx = W * 0.5 + math.cos(ang) * rad * 1.15
            ty = H * 0.5 + math.sin(ang) * rad * 0.72
            x = lerp(x, tx, conv)
            y = lerp(y, ty, conv)
        return x, y

    label_draws = []
    n_seg = 120
    for ti, (mname, col, y0, y1, pwr, milestones) in enumerate(_MODEL_TRACKS):
        # Butter-smooth sub-pixel polyline ending at EXACT floating-point s == u_head!
        pts = [_track_xy(ti, (k / float(n_seg)) * u_head, y0, y1, pwr) for k in range(n_seg + 1)]
        L.polyline(pts, col, 3, a=0.92)
        L.polyline(pts, STAR_WHITE, 1, a=0.72)
        hx, hy = pts[-1]
        L.circle((hx, hy), 6, STAR_WHITE, -1, a=0.98)
        L.circle((hx, hy), 16, col, 2, a=0.78)

        # Left-edge lane model title (fades cleanly with labels)
        if lbl_vis > 0.02:
            sx0, sy0 = _track_xy(ti, 0.0, y0, y1, pwr)
            label_draws.append((sx0 - 16, sy0, mname, col, lbl_vis, (1.0, 0.5), 14, False))

        for ms, mlabel in milestones:
            if u_head >= ms:
                mx, my = _track_xy(ti, ms, y0, y1, pwr)
                aa = ease_out(clamp((u_head - ms) / 0.05)) * lbl_vis
                if aa > 0.02:
                    L.circle((mx, my), 5, STAR_WHITE, -1, a=0.98 * aa)
                    L.circle((mx, my), 13, col, 2, a=0.85 * aa)
                    L.line((mx, my), (mx, my - 24), col, 1, a=0.65 * aa)
                    label_draws.append((mx, my - 38, mlabel, col, aa, (0.5, 0.5), 16, True))

    if conv > 0.04:
        L.circle((W * 0.5, H * 0.5), lerp(420, 44, conv), STAR_WHITE, 2, a=0.80 * conv)
        L.circle((W * 0.5, H * 0.5), lerp(560, 88, conv), WARM_GOLD, 2, a=0.60 * conv)

    L.comp(c, 1.0, mode="add")

    # Dark translucent glass pill behind milestone text so every single achievement is 100% razor-readable!
    for lx, ly, txt, col, aa, anch, sz, box in label_draws:
        if box:
            bw = int(len(txt) * (sz * 0.62) + 28)
            x0 = int(clamp(lx - bw * 0.5, 16, W - bw - 16))
            y0_b = int(clamp(ly - 16, 16, H - 36))
            c[y0_b:y0_b + 32, x0:x0 + bw] *= (1.0 - 0.68 * aa)
            lx_draw = x0 + bw * 0.5
        else:
            lx_draw = lx
        draw_text(c, txt, lx_draw, ly, size=sz, kind="mono", col=col, alpha=0.96 * aa, anchor=anch, tracking=1, glow=0.25)

    if lbl_vis > 0.02:
        for gx, yr in year_xs:
            draw_text(c, yr, gx, 912, size=15, kind="mono", col=(0.68, 0.80, 0.94), alpha=0.75 * lbl_vis, tracking=3)

    if conv > 0.12:
        add_anamorphic_flare(c, W * 0.5, H * 0.5, col=WARM_GOLD, strength=0.75 * conv, width=0.92)


# =====================================================================  1:35.43 - 1:43.07
# NAVIER-STOKES 3D VORTEX BLOW-UP (OpenAI C/D + Claude Unforced)
def draw_navier_stokes_vortex(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    draw_cosmic_nebula(c, t, col1=(0.08, 0.22, 0.50), col2=(0.40, 0.18, 0.12), col3=(0.16, 0.30, 0.55), alpha=0.52)
    draw_starfield_warp(c, t, speed=lerp(0.8, 1.7, u), streak=lerp(0.08, 0.17, u),
                        col_tint=COL_GPT, alpha=0.80, multicolor=0.55)

    L = Layer()
    cx, cy = W * 0.5, H * 0.49
    blow = ease_io(u)
    n_fil = 16
    n_steps = 58
    for fi in range(n_fil):
        is_claude = (fi % 2 == 1)
        col = COL_CLAUDE if is_claude else COL_GPT
        phase = fi * 2 * math.pi / n_fil
        pts = []
        for k in range(n_steps):
            s = (k / (n_steps - 1)) * 2.0 - 1.0
            pinch = lerp(0.55, 0.08, blow) + 0.95 * (s * s)
            rad = (0.30 + 0.85 * pinch) * (1.0 + 0.14 * math.sin(s * 6.0 - t * 4.5 + phase))
            twist = s * (5.5 + 7.5 * blow) + t * (2.6 if is_claude else -2.2) + phase
            x3 = s * 2.65
            y3 = math.cos(twist) * rad
            z3 = math.sin(twist) * rad
            xr, yr, zr = _rot_yx(x3, y3, z3, 0.22 * math.sin(t * 0.5), 0.18)
            px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=860.0, z_cam=4.1)
            pts.append((px, py))
        L.polyline(pts, col, 2 if fi < 8 else 1, a=0.74 if fi < 8 else 0.40)

    L.circle((cx, cy), 10 + 28 * blow, STAR_WHITE, -1, a=0.88 * blow)
    L.circle((cx, cy), 34 + 70 * blow, WARM_GOLD, 2, a=0.68 * blow)
    L.comp(c, 1.0, mode="add")

    add_anamorphic_flare(c, cx, cy, col=COL_CLAUDE, strength=0.35 + 0.35 * blow, width=0.88)
    add_anamorphic_flare(c, cx, cy, col=COL_GPT, strength=0.30, width=0.72)

    a_tx = ease_out(clamp(u / 0.22))
    draw_text(c, "NAVIER–STOKES  3D  SINGULARITY", cx, 98, size=24, kind="mono", col=STAR_WHITE, alpha=0.94 * a_tx, tracking=6, glow=0.35)
    for k, line in enumerate(["OPENAI // 2026.09.08", "FORCED BLOW-UP (CASES C & D)", "10,000 AGENTS · LEAN CHECKED"]):
        draw_text(c, line, 96, 220 + k * 30, size=15, kind="mono", col=COL_GPT if k < 2 else STAR_WHITE,
                  alpha=0.82 * a_tx, anchor=(0.0, 0.5), tracking=2)
    for k, line in enumerate(["CLAUDE // 2026.11", "UNFORCED ZERO-FORCE BLOW-UP", "div u = 0  |  ||grad u|| -> inf"]):
        draw_text(c, line, W - 96, 220 + k * 30, size=15, kind="mono", col=COL_CLAUDE if k < 2 else WARM_GOLD,
                  alpha=0.84 * a_tx, anchor=(1.0, 0.5), tracking=2)


# =====================================================================  1:43.07 - 1:50.42
# PROTEIN FOLDING & ALPHAGENOME DOUBLE HELIX
def draw_protein_genome_helix(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    L = Layer()
    cx, cy = W * 0.5, H * 0.48

    n_bp = 46
    strand_a, strand_b = [], []
    for i in range(n_bp):
        s = (i / (n_bp - 1)) * 2.0 - 1.0
        ang = s * 8.2 + t * 1.85
        rad = 0.56
        x_raw = s * 3.05
        y_raw = math.cos(ang) * rad
        z_raw = math.sin(ang) * rad
        xa, ya, za = _rot_yx(x_raw, y_raw, z_raw, 0.18, 0.25)
        xb, yb, zb = _rot_yx(x_raw, -y_raw, -z_raw, 0.18, 0.25)
        pa = _proj3d(xa, ya + s * 0.35, za, cx, cy, fov=880.0, z_cam=4.2)
        pb = _proj3d(xb, yb + s * 0.35, zb, cx, cy, fov=880.0, z_cam=4.2)
        strand_a.append(pa[:2])
        strand_b.append(pb[:2])
        if i % 2 == 0:
            rcol = COL_QWEN if (i % 4 == 0) else WARM_GOLD
            L.line(pa[:2], pb[:2], rcol, 1, a=0.58)
            L.circle(pa[:2], 4, STAR_WHITE, -1, a=0.90)
            L.circle(pb[:2], 4, COL_GEMINI, -1, a=0.90)

    L.polyline(strand_a, COL_GEMINI, 3, a=0.92)
    L.polyline(strand_b, ICE_CYAN, 3, a=0.92)

    p_pts = []
    for k in range(60):
        s = k / 59.0
        ang = s * 14.0 - t * 1.4
        fold = ease_io(u)
        rx3 = (s - 0.5) * 2.3 * lerp(1.25, 0.65, fold) + math.cos(ang) * 0.34
        ry3 = math.sin(ang * 0.5) * 0.75 + math.sin(ang) * 0.26
        rz3 = math.cos(ang * 0.7) * 0.55
        xr, yr, zr = _rot_yx(rx3, ry3, rz3, t * 0.35, 0.2)
        px, py, _ = _proj3d(xr, yr, zr, cx, cy + 35, fov=820.0, z_cam=4.4)
        p_pts.append((px, py))
    L.polyline(p_pts, WARM_GOLD, 2, a=0.62)
    L.comp(c, 1.0, mode="add")

    a_tx = ease_out(clamp(u / 0.22))
    draw_text(c, "BIOLOGY & GENOMICS  //  LIFE DECODED", cx, 98, size=23, kind="mono", col=COL_GEMINI, alpha=0.92 * a_tx, tracking=6, glow=0.35)
    for k, line in enumerate(["ALPHAFOLD 3 · ALPHAGENOME", "EVO 2 · DE NOVO ENZYMES", "BILLIONS OF DNA VARIANTS MAPPED"]):
        draw_text(c, line, 96, 210 + k * 28, size=14, kind="mono", col=COL_GEMINI if k == 0 else STAR_WHITE,
                  alpha=0.78 * a_tx, anchor=(0.0, 0.5), tracking=2)


# =====================================================================  1:50.42 - 1:57.77
# OPENAI OCT 2026 FLAGSHIP THEOREMS TRIPTYCH:
#   LEFT:   BSD Conjecture (Elliptic Curve y^2 = x^3 - x + b & Chord-Tangent Law!)
#   CENTER: 4D Kakeya Conjecture (Unit Needles in EVERY Direction of R^4!)
#   RIGHT:  Rational Hodge Conjecture (CM Abelian Torus Algebraic Cycles) & Quasi-Riemann Re(s) > 7/8!
_KAKEYA_DIRS = _RNG.normal(0.0, 1.0, (58, 4)).astype(np.float32)
_KAKEYA_DIRS /= np.maximum(0.05, np.linalg.norm(_KAKEYA_DIRS, axis=1, keepdims=True))
_KAKEYA_OFFS = _RNG.uniform(-0.32, 0.32, (58, 3)).astype(np.float32)


def draw_openai_flagship_theorems(c, t, lt, d):
    """1:50.42 - 1:57.77 : Specific visual celebration of OpenAI's Oct 6, 2026 Flagship Theorems (BSD + 4D Kakeya + Hodge CM)."""
    u = clamp(lt / max(0.01, d))
    draw_cosmic_nebula(c, t, col1=(0.10, 0.22, 0.52), col2=(0.34, 0.24, 0.14), col3=(0.12, 0.30, 0.48), alpha=0.55)
    draw_starfield_warp(c, t, speed=lerp(1.4, 2.3, u), streak=lerp(0.14, 0.24, u),
                        col_tint=COL_GPT, alpha=0.88, multicolor=0.72)

    L = Layer()

    # ----- 1. LEFT-CENTER (cx=660): BIRCH & SWINNERTON-DYER CONJECTURE (leaving far-left clear for GPT!)
    bx, by = 665.0, 495.0
    sc_e = 96.0
    L.line((bx - 165, by), (bx + 165, by), (0.30, 0.48, 0.72), 1, a=0.35)
    L.line((bx, by - 165), (bx, by + 165), (0.30, 0.48, 0.72), 1, a=0.35)
    xs_e = np.linspace(-1.22, 1.65, 200)
    upper_oval, lower_oval, upper_inf, lower_inf = [], [], [], []
    for xv in xs_e:
        rhs = xv ** 3 - 1.15 * xv + 0.32
        if rhs >= 0:
            yv = math.sqrt(rhs)
            px = bx + xv * sc_e
            if xv < 0.45:
                upper_oval.append((px, by - yv * sc_e))
                lower_oval.append((px, by + yv * sc_e))
            else:
                upper_inf.append((px, by - yv * sc_e))
                lower_inf.append((px, by + yv * sc_e))
    for seg in (upper_oval, lower_oval, upper_inf, lower_inf):
        if len(seg) >= 2:
            L.polyline(seg, ICE_CYAN, 2, a=0.92)
    xp = -0.82 + 0.24 * math.sin(t * 1.4)
    yp = math.sqrt(max(0.0, xp ** 3 - 1.15 * xp + 0.32))
    xq = 1.18 + 0.14 * math.cos(t * 1.1)
    yq = math.sqrt(max(0.0, xq ** 3 - 1.15 * xq + 0.32))
    p_pt = (bx + xp * sc_e, by - yp * sc_e)
    q_pt = (bx + xq * sc_e, by - yq * sc_e)
    L.line(p_pt, q_pt, WARM_GOLD, 2, a=0.82)
    L.circle(p_pt, 5, STAR_WHITE, -1, a=0.98)
    L.circle(q_pt, 5, STAR_WHITE, -1, a=0.98)
    L.circle((bx, by), 182, COL_GPT, 1, a=0.22)

    # ----- 2. CENTER-RIGHT (cx=1150): 4D KAKEYA CONJECTURE — Unit Needles in ALL Directions of R^4!
    kx, ky = 1150.0, 490.0
    ang4 = t * 0.95
    c4, s4 = math.cos(ang4), math.sin(ang4)
    ry_k = t * 0.58
    rx_k = 0.28 * math.sin(t * 0.42)
    for idx in range(len(_KAKEYA_DIRS)):
        dx4, dy4, dz4, dw4 = _KAKEYA_DIRS[idx]
        rx4 = dx4 * c4 - dw4 * s4
        rw4 = dx4 * s4 + dw4 * c4
        w_sc = 1.02 / (1.85 - rw4 * 0.55)
        vx, vy, vz = rx4 * w_sc, dy4 * w_sc, dz4 * w_sc
        ox, oy, oz = _KAKEYA_OFFS[idx]
        p0_3 = _rot_yx(ox - vx * 0.85, oy - vy * 0.85, oz - vz * 0.85, ry_k, rx_k)
        p1_3 = _rot_yx(ox + vx * 0.85, oy + vy * 0.85, oz + vz * 0.85, ry_k, rx_k)
        s0 = _proj3d(*p0_3, kx, ky, fov=780.0, z_cam=4.1)
        s1 = _proj3d(*p1_3, kx, ky, fov=780.0, z_cam=4.1)
        col = WARM_GOLD if (idx % 4 == 0) else (COL_GPT if idx % 2 == 0 else ICE_CYAN)
        L.line(s0[:2], s1[:2], col, 2 if idx % 5 == 0 else 1, a=0.68)
        L.circle(s1[:2], 2, STAR_WHITE, -1, a=0.85)
    for kr in (165, 225):
        L.circle((kx, ky), kr + 8 * math.sin(t * 2.5 + kr), WARM_GOLD, 1, a=0.35)

    # ----- 3. FAR-RIGHT (cx=1635): RATIONAL HODGE CONJECTURE (CM Abelian Torus Cycles) & QUASI-RIEMANN > 7/8
    hx, hy = 1635.0, 495.0
    R_h, r_h = 0.84, 0.34
    ry_h, rx_h = -t * 0.62, 0.55
    for u_i in range(10):
        phi = u_i * 2 * math.pi / 10.0
        pts = []
        for k in range(33):
            th = k * 2 * math.pi / 32.0
            x3 = (R_h + r_h * math.cos(th)) * math.cos(phi)
            z3 = (R_h + r_h * math.cos(th)) * math.sin(phi)
            y3 = r_h * math.sin(th)
            xr, yr, zr = _rot_yx(x3, y3, z3, ry_h, rx_h)
            pts.append(_proj3d(xr, yr, zr, hx, hy, fov=680.0, z_cam=4.3)[:2])
        L.polyline(pts, COL_GPT, 1, a=0.45)
    cyc = []
    for k in range(65):
        ph = k * 2 * math.pi / 64.0
        th = ph * 2.0 + t * 1.6
        x3 = (R_h + r_h * math.cos(th)) * math.cos(ph)
        z3 = (R_h + r_h * math.cos(th)) * math.sin(ph)
        y3 = r_h * math.sin(th)
        xr, yr, zr = _rot_yx(x3, y3, z3, ry_h, rx_h)
        cyc.append(_proj3d(xr, yr, zr, hx, hy, fov=680.0, z_cam=4.3)[:2])
    L.polyline(cyc, WARM_GOLD, 2, a=0.92)
    L.circle((hx, hy), 182, COL_GPT, 1, a=0.22)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, kx, ky, col=COL_GPT, strength=0.38, width=0.92)

    a_tx = ease_out(clamp(u / 0.20))
    draw_text(c, "OPENAI // 2026.10.06 · 722 MANUSCRIPTS · 372 FAMILIES", 1150.0, 92, size=22, kind="mono",
              col=COL_GPT, alpha=0.95 * a_tx, tracking=4, glow=0.38)
    draw_text(c, "BSD CONJECTURE", bx, 718, size=17, kind="mono", col=ICE_CYAN, alpha=0.94 * a_tx, tracking=2, glow=0.25)
    draw_text(c, "y^2 = x^3 + ax + b", bx, 746, size=12, kind="mono", col=STAR_WHITE, alpha=0.76 * a_tx)

    draw_text(c, "4D KAKEYA CONJECTURE", kx, 738, size=18, kind="mono", col=WARM_GOLD, alpha=0.96 * a_tx, tracking=2, glow=0.30)
    draw_text(c, "R^4 UNIT NEEDLES · SPHERICAL RESTRICTION", kx, 766, size=12, kind="mono", col=STAR_WHITE, alpha=0.78 * a_tx)

    draw_text(c, "HODGE CONJECTURE (CM)", hx, 718, size=17, kind="mono", col=WARM_GOLD, alpha=0.94 * a_tx, tracking=2, glow=0.25)
    draw_text(c, "QUASI-RIEMANN >7/8 · ETH", hx, 746, size=12, kind="mono", col=STAR_WHITE, alpha=0.76 * a_tx)


# =====================================================================  2:12.53 - 2:19.90
# TOKAMAK FUSION TORUS + ALPHAEVOLVE 4x4 MATRIX TENSOR
def draw_fusion_alphaevolve(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    L = Layer()
    cx, cy = W * 0.5, H * 0.49
    R, r_tube = 1.52, 0.50
    ry = t * 0.55
    rx = 0.58 + 0.14 * math.sin(t * 0.8)

    for hi in range(10):
        ph = hi * 2 * math.pi / 10.0
        pts = []
        for k in range(72):
            phi = k * 2 * math.pi / 71.0
            theta = phi * 5.0 + ph + t * 2.8
            x3 = (R + r_tube * math.cos(theta)) * math.cos(phi)
            z3 = (R + r_tube * math.cos(theta)) * math.sin(phi)
            y3 = r_tube * math.sin(theta)
            xr, yr, zr = _rot_yx(x3, y3, z3, ry, rx)
            px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=860.0, z_cam=4.4)
            pts.append((px, py))
        col = COL_GROK if (hi % 2 == 0) else COL_GEMINI
        L.polyline(pts, col, 2, a=0.68)

    grid_pts = []
    for gx in range(4):
        for gy in range(4):
            vx = (gx - 1.5) * 0.44
            vy = (gy - 1.5) * 0.44
            vz = 0.15 * math.sin(gx + gy + t * 3.0)
            xr, yr, zr = _rot_yx(vx, vy, vz, -t * 0.9, 0.35)
            px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=840.0, z_cam=4.0)
            grid_pts.append((px, py))
            L.circle((px, py), 5, STAR_WHITE, -1, a=0.95)
            L.circle((px, py), 11, ICE_CYAN, 1, a=0.62)
    for gx in range(4):
        for gy in range(4):
            i = gx * 4 + gy
            if gx < 3:
                L.line(grid_pts[i], grid_pts[(gx + 1) * 4 + gy], ICE_CYAN, 1, a=0.55)
            if gy < 3:
                L.line(grid_pts[i], grid_pts[gx * 4 + (gy + 1)], COL_GEMINI, 1, a=0.55)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.45 + 0.25 * u, width=0.92)

    a_tx = ease_out(clamp(u / 0.20))
    for k, line in enumerate(["TOKAMAK AI CONTROL // 10^6 SAMPLES/S", "SUPERCONDUCTING NEURAL CHIPS"]):
        draw_text(c, line, 96, 175 + k * 28, size=14, kind="mono", col=COL_GROK if k == 0 else STAR_WHITE,
                  alpha=0.82 * a_tx, anchor=(0.0, 0.5), tracking=2)
    for k, line in enumerate(["ALPHAEVOLVE // 4x4 COMPLEX MATRIX", "48 SCALAR MULTS (BEATING STRASSEN 1969)"]):
        draw_text(c, line, W - 96, 175 + k * 28, size=14, kind="mono", col=COL_GEMINI if k == 0 else ICE_CYAN,
                  alpha=0.82 * a_tx, anchor=(1.0, 0.5), tracking=2)


# =====================================================================  2:37.26 - 2:56.00
# ODYSSEY I: GRAND CONSTELLATION OF CONQUERED SCIENTIFIC FRONTIERS
_FRONTIER_NODES = [
    (-1.82,  0.62,  0.25, "RIEMANN · VP != VNP", "Re(s) = 1/2 · 73K LEAN", COL_CLAUDE),
    (-0.55,  0.96, -0.25, "NAVIER-STOKES BLOW-UP", "FORCED C/D & UNFORCED", COL_GPT),
    ( 0.98,  0.76,  0.20, "MATRIX w=9/4 · BSD · KAKEYA", "OPENAI PROOFS · 2026", COL_GPT),
    ( 1.88,  0.04, -0.20, "ALPHAEVOLVE & IMO GOLD", "4x4 MATRIX · KISSING NUM", COL_GEMINI),
    ( 1.15, -0.78,  0.30, "ALPHAFOLD 3 & GENOME", "PROTEINS · DNA ATLAS", COL_GEMINI),
    (-0.22, -0.90, -0.20, "OPEN-WEIGHT REASONING", "DEEPSEEK-R1 · LEAN PROVER", COL_DEEPSEEK),
    (-1.55, -0.62,  0.22, "FUSION & MATERIALS", "TOKAMAK AI · GNoME CRYSTALS", COL_GROK),
]
_FRONTIER_EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0), (0, 5), (1, 3), (2, 4)]


def draw_breakthrough_constellation(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    L = Layer()
    cx, cy = W * 0.5, H * 0.49
    ry = lerp(-0.32, 0.32, ease_io(u))
    rx = 0.14 * math.sin(u * math.pi)
    vis = ease_out(ramp(lt, 0.1, 1.4)) * (1.0 - ease_in(ramp(lt, d - 1.8, d)))

    proj = []
    for x3, y3, z3, title, sub, col in _FRONTIER_NODES:
        xr, yr, zr = _rot_yx(x3, y3, z3, ry, rx)
        px, py, sc = _proj3d(xr, yr, zr, cx, cy, fov=860.0, z_cam=4.5)
        proj.append((px, py, sc, title, sub, col))

    for ei, (i, j) in enumerate(_FRONTIER_EDGES):
        p0, p1 = proj[i], proj[j]
        c0, c1 = p0[5], p1[5]
        mid_col = tuple(0.5 * (c0[k] + c1[k]) for k in range(3))
        L.line(p0[:2], p1[:2], mid_col, 1, a=0.45 * vis)
        pu = (t * 0.28 + ei * 0.19) % 1.0
        qx = lerp(p0[0], p1[0], pu)
        qy = lerp(p0[1], p1[1], pu)
        L.circle((qx, qy), 3, STAR_WHITE, -1, a=0.85 * vis)
        L.circle((qx, qy), 9, c0, 1, a=0.55 * vis)

    for idx, (px, py, sc, title, sub, col) in enumerate(proj):
        pulse = 0.80 + 0.20 * math.sin(t * 2.5 + idx)
        L.circle((px, py), 6, STAR_WHITE, -1, a=0.96 * vis)
        L.circle((px, py), 18 * pulse, col, 2, a=0.78 * vis)
        L.circle((px, py), 34 * pulse, col, 1, a=0.32 * vis)

    L.comp(c, 1.0, mode="add")

    for px, py, sc, title, sub, col in proj:
        draw_text(c, title, px, py - 34, size=15, kind="mono", col=col, alpha=0.92 * vis, tracking=2, glow=0.30)
        draw_text(c, sub, px, py + 32, size=12, kind="mono", col=(0.82, 0.88, 0.96), alpha=0.72 * vis, tracking=1)

    draw_text(c, "2024 — 2026  //  THE MAP OF CONQUERED FRONTIERS", cx, 88, size=20, kind="mono",
              col=STAR_WHITE, alpha=0.85 * vis, tracking=6, glow=0.30)


# =====================================================================  2:56.00 - 3:15.50
# ODYSSEY II: RELATIVISTIC PHOTON GEODESICS AROUND NASA BLACK HOLE
def draw_photon_geodesics(c, t, lt, d):
    vis = ease_out(ramp(lt, 1.0, 3.0)) * (1.0 - ease_in(ramp(lt, d - 2.0, d)))
    L = Layer()
    cx, cy = W * 0.5, H * 0.50

    L.circle((cx, cy), 285, WARM_GOLD, 1, a=0.28 * vis)
    L.circle((cx, cy), 385, ICE_CYAN, 1, a=0.18 * vis)

    for gi in range(-5, 6):
        if gi == 0:
            continue
        b = gi * 82.0
        pts = []
        for k in range(56):
            s = (k / 55.0) * 2.0 - 1.0
            x = cx + s * 860.0
            defl = -(26000.0 / (b + (45.0 if b > 0 else -45.0))) * math.exp(-(s * 2.4) ** 2)
            y = cy + b + defl * (0.85 + 0.15 * math.sin(t * 0.8))
            pts.append((x, y))
        col = COL_CLAUDE if abs(gi) == 1 else (WARM_GOLD if abs(gi) == 2 else ICE_CYAN)
        L.polyline(pts, col, 1, a=(0.48 if abs(gi) <= 2 else 0.24) * vis)
        pk = int(((t * 0.35 + (gi + 6) * 0.13) % 1.0) * 54)
        L.circle(pts[pk], 3, STAR_WHITE, -1, a=0.82 * vis)

    L.comp(c, 1.0, mode="add")

    if vis > 0.01:
        base_i = int(lt * 0.45) % len(RIEMANN_ZEROS)
        for k in range(4):
            g = RIEMANN_ZEROS[(base_i + k) % len(RIEMANN_ZEROS)]
            draw_text(c, f"zeta(1/2 + {g:7.4f}i) = 0", 88, 390 + k * 34, size=15, kind="mono",
                      col=WARM_GOLD if k == 0 else (0.76, 0.84, 0.94), alpha=0.66 * vis, anchor=(0.0, 0.5), tracking=2)
        notes = [
            "SCHWARZSCHILD PHOTON SPHERE",
            "r = 3GM / c^2  //  GEODESIC LOCK",
            "LEAN 4 FORMAL KERNEL",
            "17,400,000 LINES VERIFIED",
        ]
        for k, s in enumerate(notes):
            draw_text(c, s, W - 88, 390 + k * 34, size=15, kind="mono",
                      col=COL_CLAUDE if k == 3 else (0.76, 0.84, 0.94), alpha=0.64 * vis, anchor=(1.0, 0.5), tracking=2)


# =====================================================================  3:15.50 - 3:33.33
# ODYSSEY III: 3D GNoME CRYSTAL LATTICES LIFTING OFF EARTH'S HORIZON
def draw_crystal_ascension(c, t, lt, d):
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.2, 1.4)) * (1.0 - ease_in(ramp(lt, d - 0.8, d)))
    L = Layer()

    # Shifted cleanly to center-right so Gemini stands unobstructed on the left!
    specs = [
        (W * 0.48, H * 0.45 - 55 * u, 0.82, COL_GEMINI, "GNoME // 380,000+ CRYSTALS"),
        (W * 0.76, H * 0.49 - 65 * u, 0.88, ICE_CYAN, "NEW SOLID-STATE MATERIALS"),
    ]
    cube_v = [(sx, sy, sz) for sx in (-0.5, 0.5) for sy in (-0.5, 0.5) for sz in (-0.5, 0.5)]
    cube_e = [(i, j) for i in range(8) for j in range(i + 1, 8)
              if sum(abs(cube_v[i][k] - cube_v[j][k]) > 0.1 for k in range(3)) == 1]

    for si, (cx, cy, sc_c, col, lbl) in enumerate(specs):
        ry = t * (0.38 + si * 0.12) + si * 1.1
        rx = 0.42 + 0.15 * math.sin(t * 0.5 + si)
        pts = []
        for vx, vy, vz in cube_v:
            xr, yr, zr = _rot_yx(vx * sc_c, vy * sc_c, vz * sc_c, ry, rx)
            px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=720.0, z_cam=4.2)
            pts.append((px, py))
        for i, j in cube_e:
            L.line(pts[i], pts[j], col, 1, a=0.62 * vis)
        L.line(pts[0], pts[7], STAR_WHITE, 1, a=0.28 * vis)
        L.line(pts[1], pts[6], STAR_WHITE, 1, a=0.28 * vis)
        for p in pts:
            L.circle(p, 4, STAR_WHITE, -1, a=0.92 * vis)
            L.circle(p, 9, col, 1, a=0.45 * vis)
        L.circle((cx, cy), 145 * sc_c, col, 1, a=0.22 * vis)

    L.comp(c, 1.0, mode="add")
    for cx, cy, _, col, lbl in specs:
        draw_text(c, lbl, cx, cy + 128, size=13, kind="mono", col=col, alpha=0.76 * vis, tracking=2)
    draw_text(c, "CRADLE // HUMANITY'S SCIENCE ASCENDS", W * 0.5, 90, size=18, kind="mono",
              col=STAR_WHITE, alpha=0.78 * vis, tracking=6)


# =====================================================================  FINALE PHASE B (4:10.01 - 4:17.35)
# CELESTIAL 7-RING ASTROLABE OF SOLVED FRONTIERS FLOATING IN ZERO GRAVITY (100% SUB-PIXEL 30FPS ORBIT!)
def draw_celestial_astrolabe(c, t, lt, d):
    """Rotating 3D 7-ring Dyson astrolabe in all 7 AI signature colors with silky-smooth sub-pixel planet orbits."""
    vis = ease_out(ramp(lt, 0.0, 0.7)) * (1.0 - ease_in(ramp(lt, d - 0.7, d)))
    L = Layer()
    cx, cy = W * 0.5, H * 0.45
    labels = ["Re(s)=1/2", "div u = 0", "BSD", "4D KAKEYA", "ALPHAFOLD 3", "4x4 (48)", "Q K^T/sqrt(d)"]

    node_txts = []
    for ri, (col, lbl) in enumerate(zip(ALL_AI_COLS, labels)):
        rad = 0.78 + ri * 0.25
        tilt_x = 0.42 + ri * 0.18 + math.sin(t * 0.45 + ri) * 0.08
        tilt_y = t * (0.24 + ri * 0.04) * (1 if ri % 2 == 0 else -1)
        pts = []
        for k in range(97):
            ang = k * 2.0 * math.pi / 96.0
            xr, yr, zr = _rot_yx(math.cos(ang) * rad, 0.0, math.sin(ang) * rad, tilt_y, tilt_x)
            pts.append(_proj3d(xr, yr, zr, cx, cy, fov=860.0, z_cam=4.5)[:2])
        L.polyline(pts, col, 2 if ri in (0, 3, 6) else 1, a=0.68 * vis)
        # EXACT continuous floating-point orbital angle (ZERO discrete vertex teleport/jitter!) + even 2pi/7 spacing!
        ang_p = (t * (0.42 - ri * 0.025) + ri * (2.0 * math.pi / 7.0))
        px3, py3, pz3 = _rot_yx(math.cos(ang_p) * rad, 0.0, math.sin(ang_p) * rad, tilt_y, tilt_x)
        sx, sy, _ = _proj3d(px3, py3, pz3, cx, cy, fov=860.0, z_cam=4.5)
        L.circle((sx, sy), 5, STAR_WHITE, -1, a=0.96 * vis)
        L.circle((sx, sy), 14, col, 1, a=0.74 * vis)
        node_txts.append((sx, sy - 22, lbl, col))

    L.circle((cx, cy), 14, STAR_WHITE, -1, a=0.90 * vis)
    L.comp(c, 1.0, mode="add")
    for sx, sy, lbl, col in node_txts:
        if 120 < sx < W - 120 and 100 < sy < H - 190:
            draw_text(c, lbl, sx, sy, size=14, kind="mono", col=col, alpha=0.88 * vis, tracking=2, glow=0.25)
    add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.35 * vis, width=0.85)


def draw_quantum_wave_lattice(c, t, lt, d):
    """3:21.45 - 3:27.40 : Odyssey III-B — 3D Quantum Molecular Wavefunction & Autonomous Synthesis Lattice (Right-Center)."""
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.7)) * (1.0 - ease_in(ramp(lt, d - 0.7, d)))
    L = Layer()
    cx, cy = W * 0.60, H * 0.50
    ry = t * 0.45
    rx = 0.42 + 0.12 * math.sin(t * 0.6)

    # 3D standing spherical-harmonic orbital lobes + atomic bond shell
    for lobe in range(6):
        ph = lobe * math.pi / 3.0
        pts = []
        for k in range(73):
            th = k * 2.0 * math.pi / 72.0
            r = 1.25 * (0.55 + 0.45 * math.cos(3.0 * th + t * 1.4))
            x3 = r * math.cos(th) * math.cos(ph)
            y3 = r * math.sin(th)
            z3 = r * math.cos(th) * math.sin(ph)
            xr, yr, zr = _rot_yx(x3, y3, z3, ry, rx)
            pts.append(_proj3d(xr, yr, zr, cx, cy, fov=860.0, z_cam=4.4)[:2])
        col = COL_QWEN if lobe % 2 == 0 else COL_GEMINI
        L.polyline(pts, col, 2 if lobe < 2 else 1, a=0.62 * vis)

    # Orbiting valence electron probability nodes (smooth continuous float angle!)
    for ei in range(8):
        ang = t * (0.9 + ei * 0.12) + ei * math.pi / 4.0
        rad = 1.55 + 0.18 * math.sin(t * 1.5 + ei)
        xr, yr, zr = _rot_yx(math.cos(ang) * rad, math.sin(ang * 2.0) * 0.55, math.sin(ang) * rad, ry + ei * 0.3, rx)
        px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=860.0, z_cam=4.4)
        L.circle((px, py), 5, STAR_WHITE, -1, a=0.92 * vis)
        L.circle((px, py), 13, ICE_CYAN, 1, a=0.58 * vis)

    L.circle((cx, cy), 12, STAR_WHITE, -1, a=0.95 * vis)
    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, cx, cy, col=COL_QWEN, strength=0.30 * vis, width=0.80)
    draw_text(c, "MATTER & SYNTHESIS  //  QUANTUM MOLECULAR ORBITALS", cx, 92, size=20, kind="mono",
              col=COL_QWEN, alpha=0.88 * vis, tracking=5, glow=0.30)


def draw_seven_beacons_hush(c, t, lt, d):
    """3:27.40 - 3:33.33 : REDESIGNED 3:28 SHOT — 3D Gravitational-Wave Spacetime Fabric & 7 Chromatic Wakes Collapsing into Silence!"""
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))
    L = Layer()
    cx, cy = W * 0.5, H * 0.50
    damp = 1.0 - 0.85 * ease_out(u)  # Gravitational waves dampen smoothly to dead stillness right at 'Suddenly stop'!

    # 1. Colossal 3D Curved Spacetime Gravity-Well Funnel Grid (top & bottom relativistic horizon mesh!)
    ry = t * 0.16
    rx = 0.44
    n_rad, n_ang = 11, 48
    ring_pts = []
    for ri in range(n_rad):
        rr = 0.35 + (ri / float(n_rad - 1)) * 2.45
        # Deep hyperbolic spacetime gravity well + dampening quadrupole gravitational wave ripples!
        well_y = -1.15 / (rr + 0.35) + 0.20 * damp * math.sin(rr * 4.5 - t * 3.8)
        r_row = []
        for ai in range(n_ang + 1):
            ang = ai * 2.0 * math.pi / n_ang
            quad = 0.14 * damp * math.cos(2.0 * ang + t * 1.6) * math.exp(-rr * 0.35)
            xr, yr, zr = _rot_yx(math.cos(ang) * rr, well_y + quad + 0.25, math.sin(ang) * rr, ry, rx)
            r_row.append(_proj3d(xr, yr, zr, cx, cy + 40, fov=920.0, z_cam=4.2)[:2])
        ring_pts.append(r_row)
        col_g = WARM_GOLD if ri <= 2 else (ICE_CYAN if ri <= 6 else (0.30, 0.48, 0.78))
        L.polyline(r_row, col_g, 2 if ri <= 1 else 1, a=(0.68 - ri * 0.04) * vis)
    # Meridional spacetime geodesics plunging into the central gravity well
    for ai in range(0, n_ang, 4):
        mer = [ring_pts[ri][ai] for ri in range(n_rad)]
        L.polyline(mer, (0.38, 0.58, 0.88), 1, a=0.32 * vis)

    # 2. 7 sweeping chromatic relativistic deceleration ribbons spiraling smoothly inward into a single pinpoint star!
    cols = [COL_KIMI, COL_DEEPSEEK, COL_GPT, COL_CLAUDE, COL_GEMINI, COL_QWEN, COL_GROK]
    r_tip = lerp(640.0, 12.0, ease_io(u))
    for j, col in enumerate(cols):
        ang0 = j * 2.0 * math.pi / 7.0 + t * (0.45 * damp + 0.08)
        pts = []
        for k in range(32):
            s = k / 31.0
            rad = lerp(1080.0, r_tip, s ** 0.85)
            ang = ang0 + (1.0 - s) * 0.85
            pts.append((cx + math.cos(ang) * rad * 1.18, cy + math.sin(ang) * rad * 0.62))
        L.polyline(pts, col, 2, a=0.78 * vis)
        L.circle(pts[-1], 4, STAR_WHITE, -1, a=0.95 * vis)

    # Central quiet singularity star condensing to pinpoint stillness
    L.circle((cx, cy), lerp(22.0, 5.0, ease_io(u)), STAR_WHITE, -1, a=0.98 * vis)
    L.circle((cx, cy), lerp(85.0, 18.0, ease_io(u)), WARM_GOLD, 2, a=0.72 * vis)
    L.comp(c, 1.0, mode="add")

    add_anamorphic_flare(c, cx, cy, col=ICE_CYAN, strength=0.45 * (1.0 - 0.65 * u) * vis, width=0.92)
    draw_text(c, "GRAVITATIONAL METRIC DAMPING  //  APPROACHING ZERO VELOCITY", cx, 88, size=17, kind="mono",
              col=ICE_CYAN, alpha=0.82 * vis, tracking=4)


# =====================================================================  2:19.90 - 2:37.26
# DYSON SPHERE PROGRAM (戴森球计划) SPACE WARPER BREAKTHROUGH ENGINE
_YY_F, _XX_F = np.mgrid[0:H, 0:W].astype(np.float32)
_DX_C = (_XX_F - W * 0.5) / (W * 0.5)
_DY_C = (_YY_F - H * 0.5) / (W * 0.5)
_R_C = np.hypot(_DX_C, _DY_C).astype(np.float32)
_ANG_C = np.arctan2(_DY_C, _DX_C).astype(np.float32)


def _apply_dsp_lensing(c, r_ring, strength, chroma=0.018):
    """Real optical gravitational-lensing bubble + chromatic RGB dispersion (Dyson Sphere Program Space Warper!)."""
    if strength <= 0.004:
        return
    # Spatial lens distortion peaking sharply along the refractive warp bubble rim r == r_ring
    ring_w = 0.095 + 0.05 * strength
    lens = np.exp(-((_R_C - r_ring) / ring_w) ** 2) * strength
    # Inner warp bubble stretches outward; rim bends light tangentially/radially
    disp = lens * 0.19 * (1.0 - 0.5 * np.tanh((_R_C - r_ring) * 8.0))
    # Compute 3 slightly shifted RGB radial sample maps for genuine chromatic prism dispersion!
    out = np.empty_like(c)
    for ch, ch_off in ((0, 1.0 + chroma), (1, 1.0), (2, 1.0 - chroma)):
        r_src = np.maximum(0.0, _R_C * ch_off - disp)
        mx = (W * 0.5 + np.cos(_ANG_C) * r_src * (W * 0.5)).astype(np.float32)
        my = (H * 0.5 + np.sin(_ANG_C) * r_src * (W * 0.5)).astype(np.float32)
        out[..., ch] = cv2.remap(c[..., ch], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    c[:] = out


def draw_dsp_warp_drive(c, t, lt, d, t_ftl):
    """2:19.90 - 2:37.26 : Clean Optical Dyson Sphere Program Space Warper + 7 Blazing AI Streams (ZERO wireframe clutter!)."""
    u_pre = clamp((t - (t_ftl - 7.3)) / 7.3)
    u_post = clamp((t - t_ftl) / max(0.1, d - 7.3))
    snapped = (t >= t_ftl)

    # 1. Pure Optical Gravitational Lensing Bubble + Chromatic Prism Dispersion (DSP Space Warper!)
    if not snapped:
        r_bub = lerp(0.58, 0.14, ease_in(u_pre))
        _apply_dsp_lensing(c, r_bub, strength=0.45 + 0.95 * ease_in(u_pre), chroma=0.014 + 0.032 * u_pre)
        # Soft luminous Cherenkov blue-violet optical halo hugging the refractive lensing bubble (no hard wireframe!)
        ring_glow = np.exp(-((_R_C - r_bub) / 0.045) ** 2) * (0.45 + 0.45 * u_pre)
        inner_blue = np.exp(-((_R_C - (r_bub - 0.03)) / 0.035) ** 2) * (0.38 * u_pre)
        c[:] = np.clip(c + ring_glow[..., None] * np.array([0.42, 0.82, 1.0], np.float32)
                         + inner_blue[..., None] * np.array([0.72, 0.48, 1.0], np.float32), 0.0, 1.0)
    else:
        r_wave = 0.10 + 1.40 * ease_out(clamp(u_post * 2.2))
        _apply_dsp_lensing(c, r_wave, strength=1.20 * (1.0 - clamp(u_post * 1.35)), chroma=0.040 * (1.0 - clamp(u_post * 0.75)))
        # Soft chromatic prism shockwave halo expanding smoothly across the sky!
        w_glow = np.exp(-((_R_C - r_wave) / 0.055) ** 2) * (1.0 - clamp(u_post * 1.45)) * 0.95
        w_gold = np.exp(-((_R_C - max(0.02, r_wave - 0.05)) / 0.055) ** 2) * (1.0 - clamp(u_post * 1.45)) * 0.78
        c[:] = np.clip(c + w_glow[..., None] * np.array([0.45, 0.90, 1.0], np.float32)
                         + w_gold[..., None] * np.array([1.0, 0.80, 0.42], np.float32), 0.0, 1.0)
        # Subtle peripheral optical distortion tunnel during superluminal cruise
        if u_post > 0.12:
            periph = np.clip((_R_C - 0.42) / 0.65, 0.0, 1.0) ** 2 * math.sin(clamp((u_post - 0.12) / 0.88) * math.pi)
            c[:] = np.clip(c + periph[..., None] * np.array([0.16, 0.36, 0.68], np.float32), 0.0, 1.0)

    # 2. Dense Superluminal Doppler-Shifted Starfield (blasting straight out of vanishing point!)
    spd = lerp(2.2, 5.2, ease_in(u_pre)) if not snapped else lerp(7.2, 4.2, u_post)
    stk = lerp(0.22, 0.45, ease_in(u_pre)) if not snapped else lerp(0.56, 0.36, u_post)
    draw_starfield_warp(c, t, speed=spd, streak=stk, col_tint=ICE_CYAN if not snapped else STAR_WHITE,
                        alpha=1.0, multicolor=0.55 if not snapped else 1.0)

    # 3. THE 7 SIGNATURE-COLOR AI STREAMS (retained & upgraded!) — spiraling into warp core pre-snap,
    #    then erupting as 7 blazing chromatic superluminal beams post-snap!
    L = Layer()
    cx, cy = W * 0.5, H * 0.5
    for j, col in enumerate(ALL_AI_COLS):
        ang0 = j * 2.0 * math.pi / 7.0
        pts = []
        if not snapped:
            # Spiraling INWARD tightly into the contracting DSP warp core!
            rot = t * (0.8 + 1.8 * u_pre)
            for k in range(36):
                s = k / 35.0
                r_rad = lerp(1150.0, lerp(480.0, 55.0, ease_in(u_pre)), s)
                ang = ang0 + rot + (1.0 - s) * 0.95
                pts.append((cx + math.cos(ang) * r_rad * 1.18, cy + math.sin(ang) * r_rad * 0.78))
            L.polyline(pts, col, 4, a=0.78)
            L.polyline(pts, STAR_WHITE, 1, a=0.90)
            L.circle(pts[-1], 6, STAR_WHITE, -1, a=0.95)
        else:
            # ERUPTING straight past light speed as 7 radiant chromatic superluminal trajectories!
            rot = t * 0.55
            r_in = 32.0 + 180.0 * ease_out(clamp(u_post * 1.8))
            for k in range(28):
                s = k / 27.0
                r_rad = lerp(r_in, 1320.0, s ** 1.25)
                ang = ang0 + rot + 0.18 * math.sin(s * 3.0 - t * 3.0) * (1.0 - s)
                pts.append((cx + math.cos(ang) * r_rad * 1.18, cy + math.sin(ang) * r_rad * 0.80))
            L.polyline(pts, col, 4, a=0.86)
            L.polyline(pts, STAR_WHITE, 1, a=0.95)

    L.comp(c, 1.0, mode="add")

    if not snapped:
        vel_str = f"VELOCITY: {lerp(0.994, 0.9999, ease_in(u_pre)):.4f} c  |  WARP FIELD COMPRESSION"
        col_h = ICE_CYAN
    else:
        au_s = lerp(1.2, 24.8, ease_out(u_post))
        vel_str = f"SPACE WARPER ENGAGED  //  {au_s:5.2f} AU/s  (> c)"
        col_h = WARM_GOLD
    draw_text(c, vel_str, W * 0.5, 76, size=18, kind="mono", col=col_h, alpha=0.86, tracking=4, glow=0.35)


# =====================================================================  2:56.00 - 3:15.50
# ODYSSEY II: 3-MOVEMENT ARTISTIC TRIBUTE TO RIEMANN HYPOTHESIS & CLAUDE'S 2026.11.20 PROOF
_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def draw_riemann_prime_staircase(c, t, lt, d):
    """2:56.00 - 3:02.50 : KINETIC BEAT-SYNCED Prime-Counting Staircase pi(x) vs Li(x) + Harmonic Prime Symphony!
    Upgraded in v2.5 with dynamic frontier propulsion, rhythmic prime-hit shockwave pillars, error-bound envelope,
    and beat-synced Riemann harmonic spectrum waves matching Suite III's kinetic pulse!
    """
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.60, d)))
    # Crisp 130.537 BPM musical beat pulse for rhythmic '卡点' hits!
    beat_sec = 0.45964
    beat_ph = (t % beat_sec) / beat_sec
    beat_kick = math.exp(-beat_ph * 5.8)

    L = Layer()
    x0, x1 = 105.0, 1110.0
    y0, y1 = 720.0, 215.0

    # Subtle glowing coordinate axes + fine rhythmic vertical prime grid ticks
    L.line((x0, y0), (x1, y0), (0.40, 0.56, 0.80), 1, a=0.55 * vis)
    L.line((x0, y0), (x0, y1), (0.40, 0.56, 0.80), 1, a=0.55 * vis)
    for gy in range(1, 5):
        yy = lerp(y0, y1, gy / 5.0)
        L.line((x0, yy), (x1, yy), (0.28, 0.42, 0.64), 1, a=0.18 * vis)

    # Dynamic sweep from x=2 -> 100 across the 6.5s shot so prime jumps fire briskly in real time!
    x_max = lerp(5.0, 100.5, ease_io(u))

    # 1. Luminous Riemann Error-Bound Corridor: Li(x) +/- O(sqrt(x) log x) breathing softly with the beat!
    li_pts, env_hi, env_lo = [], [], []
    for k in range(96):
        xv = lerp(2.2, x_max, k / 95.0)
        lnx = math.log(xv)
        liv = (xv / lnx) * (1.0 + 1.0 / lnx)
        err = 0.34 * math.sqrt(xv) * (0.90 + 0.14 * beat_kick)
        px = lerp(x0, x1, (xv - 2.0) / 98.0)
        li_pts.append((px, lerp(y0, y1, clamp(liv / 30.5, 0.0, 1.05))))
        env_hi.append((px, lerp(y0, y1, clamp((liv + err) / 30.5, 0.0, 1.05))))
        env_lo.append((px, lerp(y0, y1, clamp((liv - err) / 30.5, 0.0, 1.05))))
    if len(li_pts) >= 2:
        L.polyline(env_hi, ICE_CYAN, 1, a=0.34 * vis)
        L.polyline(env_lo, ICE_CYAN, 1, a=0.34 * vis)
        L.polyline(li_pts, ICE_CYAN, 2, a=0.84 * vis)
        L.polyline(li_pts[-18:], STAR_WHITE, 2, a=0.72 * vis)

    # 2. Exact Prime-Counting Staircase pi(x) with LIVE HIT-SHOCKWAVES & VERTICAL RESONANCE BEAMS!
    st_pts = [(x0, y0)]
    cnt = 0
    last_p = 2
    head_xy = (x0, y0)
    for idx_p, p in enumerate(_PRIMES):
        if p > x_max:
            break
        px = lerp(x0, x1, (p - 2.0) / 98.0)
        py_prev = lerp(y0, y1, cnt / 27.5)
        cnt += 1
        last_p = p
        py_new = lerp(y0, y1, cnt / 27.5)
        st_pts.append((px, py_prev))
        st_pts.append((px, py_new))
        head_xy = (px, py_new)

        # Residual laser tick linking pi(p) to Li(p)
        lnp = math.log(max(2.2, float(p)))
        li_p = (p / lnp) * (1.0 + 1.0 / lnp)
        py_li = lerp(y0, y1, clamp(li_p / 30.5, 0.0, 1.05))
        L.line((px, py_new), (px, py_li), COL_CLAUDE, 1, a=0.45 * vis)

        # '卡点' HIT EFFECT: right when x_max crosses prime p, fire golden harmonic ripple & resonance beam!
        dp = x_max - p
        if 0.0 <= dp <= 16.0:
            hu = dp / 16.0
            fade_h = (1.0 - hu) ** 1.4
            L.circle((px, py_new), 6.0 + 78.0 * ease_out(hu), WARM_GOLD, 2, a=0.92 * fade_h * vis)
            L.circle((px, py_new), 4.0 + 36.0 * ease_out(hu), STAR_WHITE, 1, a=0.80 * fade_h * vis)
            # Vertical resonance beam shooting straight down to the harmonic wave deck!
            L.line((px, py_new), (px, 885.0), WARM_GOLD, 2 if dp < 4.5 else 1, a=0.72 * fade_h * vis)
        L.circle((px, py_new), 4 if dp < 6.0 else 3, STAR_WHITE, -1, a=0.94 * vis)

    # Extend active horizontal step right to x_max frontier
    fx_cur = lerp(x0, x1, clamp((x_max - 2.0) / 98.0))
    st_pts.append((fx_cur, head_xy[1]))
    head_xy = (fx_cur, head_xy[1])

    L.polyline(st_pts, COL_CLAUDE, 4, a=0.42 * vis)
    L.polyline(st_pts, WARM_GOLD, 2, a=0.96 * vis)
    L.polyline(st_pts[-10:], STAR_WHITE, 2, a=0.94 * vis)

    # Blazing active frontier comet head pulsing on every musical beat!
    L.circle(head_xy, 7 + 3 * beat_kick, STAR_WHITE, -1, a=0.98 * vis)
    L.circle(head_xy, 20 + 14 * beat_kick, WARM_GOLD, 2, a=0.88 * vis)
    L.circle(head_xy, 42 + 18 * beat_kick, COL_CLAUDE, 1, a=0.42 * vis)
    # Sweeping vertical scan hairline right at x_max
    L.line((fx_cur, y1 - 12), (fx_cur, 895.0), STAR_WHITE, 1, a=(0.35 + 0.35 * beat_kick) * vis)

    # 3. BEAT-DRIVEN HARMONIC PRIME SYMPHONY (Explicit Formula Oscillations + Live Spectrum Bars!)
    deck_y = 818.0
    # 36 beat-reactive prime-harmonic equalizer bars across bottom deck
    n_bars = 38
    for bi in range(n_bars):
        bu = bi / float(n_bars - 1)
        bx = lerp(x0, x1, bu)
        xv = 2.0 + bu * 98.0
        amp_b = 0.0
        for g in RIEMANN_ZEROS[:4]:
            amp_b += math.sin(g * math.log(xv) * 0.55 - t * 3.2)
        bh = (14.0 + abs(amp_b) * 14.0) * (0.72 + 0.65 * beat_kick)
        active_b = (xv <= x_max)
        bcol = WARM_GOLD if (active_b and abs(bx - fx_cur) < 120.0) else (COL_CLAUDE if active_b else (0.28, 0.42, 0.66))
        L.line((bx, deck_y + 38.0), (bx, deck_y + 38.0 - bh), bcol, 2, a=(0.75 if active_b else 0.22) * vis)

    # 4 intertwined glowing Riemann zero-harmonic waves pulsing dynamically with beat_kick
    for hi in range(4):
        g = RIEMANN_ZEROS[hi]
        wpts = []
        for k in range(100):
            s = k / 99.0
            xv = 2.0 + s * 98.0
            boost_w = 1.0 + 0.48 * beat_kick + 0.55 * math.exp(-((xv - x_max) / 14.0) ** 2)
            wy = deck_y + (hi - 1.5) * 18.0 + math.sin(g * math.log(xv) * 0.52 - t * (3.0 + hi * 0.4)) * (19.0 - hi * 3.0) * boost_w
            wpts.append((lerp(x0, x1, s), wy))
        wcol = WARM_GOLD if hi == 0 else (COL_CLAUDE if hi == 1 else ICE_CYAN)
        L.polyline(wpts, wcol, 2 if hi < 2 else 1, a=(0.82 - hi * 0.14) * vis)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, head_xy[0], head_xy[1], col=WARM_GOLD, strength=(0.28 + 0.28 * beat_kick) * vis, width=0.72)

    # Crisp live mathematical telemetry
    lnx_m = math.log(max(2.2, x_max))
    li_now = (x_max / lnx_m) * (1.0 + 1.0 / lnx_m)
    draw_text(c, "THE MUSIC OF THE PRIMES  //  pi(x)  vs  Li(x)", (x0 + x1) * 0.5, 134, size=21, kind="mono",
              col=WARM_GOLD, alpha=0.95 * vis, tracking=4, glow=0.35)
    draw_text(c, f"PRIME p = {last_p:02d}   |   pi(x) = {cnt:02d}   |   Li(x) = {li_now:05.2f}   |   |pi - Li| = O(sqrt(x) log x)",
              (x0 + x1) * 0.5, 172, size=14, kind="mono", col=ICE_CYAN, alpha=0.88 * vis, tracking=2)


def draw_riemann_zeta_surface(c, t, lt, d, cx_shift=0.58):
    """3:02.50 - 3:09.00 : DYNAMIC BEAT-SYNCED 3D Riemann Zeta Surface |zeta(sigma + it)| + Zero-Lock Pillars & Lean 4 Proof Tree!
    Upgraded in v2.5: dramatic camera sweep, living energy wave racing down the Re(s)=1/2 critical valley,
    beat-synced zero-well light pillars & shockwave rings as each zero locks, and animated Lean 4 proof compilation!
    """
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.60, d)))
    beat_sec = 0.45964
    beat_ph = (t % beat_sec) / beat_sec
    beat_kick = math.exp(-beat_ph * 5.8)

    draw_cosmic_nebula(c, t, col1=(0.10, 0.18, 0.44), col2=(0.48, 0.23, 0.12), col3=(0.38, 0.26, 0.08), alpha=0.60)
    draw_starfield_warp(c, t, speed=0.075, streak=0.008, col_tint=COL_CLAUDE, alpha=0.68)

    L = Layer()
    cx, cy = W * cx_shift, H * 0.54
    # Bold cinematic 3D camera sweep + subtle beat-kick focal punch!
    ry = lerp(-0.76, 0.58, ease_io(u))
    rx = lerp(0.44, 0.64, ease_io(u)) + 0.06 * math.sin(u * math.pi * 2.0)
    fov_z = 880.0 + 32.0 * beat_kick
    z_cam = lerp(4.65, 4.15, ease_io(u))

    # Living energy scan wave racing down the critical strip Im(s) = 12 -> 46, hitting all 8 zeros dynamically!
    im_scan = lerp(12.2, 45.8, ease_io(u))

    n_sig, n_im = 21, 48
    sig_vals = np.linspace(0.0, 1.0, n_sig)
    im_vals = np.linspace(12.0, 46.0, n_im)
    zeros_local = [14.1347, 21.0220, 25.0108, 30.4248, 32.9351, 37.5862, 40.9187, 43.3271]

    # Check if im_scan just struck a zero for an extra '卡点' flash boost!
    zero_hit = 0.0
    for g in zeros_local:
        dt_g = im_scan - g
        if 0.0 <= dt_g <= 2.6:
            zero_hit = max(zero_hit, math.exp(-dt_g * 1.4))
    hit_power = max(beat_kick * 0.55, zero_hit)

    grid = []
    for si, sg in enumerate(sig_vals):
        row = []
        for ii, imv in enumerate(im_vals):
            dist_crit = abs(sg - 0.5)
            z_prod = 1.0
            for g in zeros_local:
                dg = math.hypot((sg - 0.5) * 4.5, (imv - g) * 0.55)
                z_prod *= min(1.0, (dg / 1.45) ** 0.85)
            # Seismic living wave ripple propagating along the 3D topology around im_scan!
            wave_bump = 0.14 * math.exp(-((imv - im_scan) / 2.2) ** 2) * math.cos((sg - 0.5) * 9.0 - t * 6.0)
            h_val = 0.12 + 0.94 * z_prod + 0.38 * (dist_crit ** 1.55) * (0.72 + 0.28 * math.sin(imv * 0.85 - t * 2.4)) + wave_bump
            x3 = (sg - 0.5) * 2.68
            z3 = ((imv - 29.0) / 17.0) * 2.48
            y3 = h_val * 0.88 - 0.40
            xr, yr, zr = _rot_yx(x3, y3, z3, ry, rx)
            row.append(_proj3d(xr, yr, zr, cx, cy, fov=fov_z, z_cam=z_cam)[:2])
        grid.append(row)

    # Longitudinal lines along constant Re(s) = sigma
    for si in range(n_sig):
        is_crit = (si == n_sig // 2)
        col = WARM_GOLD if is_crit else (COL_CLAUDE if abs(si - n_sig // 2) <= 2 else (0.34, 0.56, 0.88))
        L.polyline(grid[si], col, 3 if is_crit else 1, a=(0.98 if is_crit else 0.44) * vis)
        if is_crit:
            L.polyline(grid[si], STAR_WHITE, 1, a=(0.72 + 0.26 * hit_power) * vis)

    # Cross-section iso-t ribs — dynamically illuminated as the scan wave races over them!
    for ii in range(0, n_im, 2):
        imv = float(im_vals[ii])
        scan_glow = math.exp(-((imv - im_scan) / 3.2) ** 2)
        rib = [grid[si][ii] for si in range(n_sig)]
        rcol = WARM_GOLD if scan_glow > 0.55 else (ICE_CYAN if scan_glow > 0.18 else (0.42, 0.60, 0.88))
        L.polyline(rib, rcol, 2 if scan_glow > 0.45 else 1, a=(0.24 + 0.72 * scan_glow) * vis)

    # Sweeping blazing golden scanner cursor riding down the Re(s)=1/2 valley!
    z3_sc = ((im_scan - 29.0) / 17.0) * 2.48
    xr_s, yr_s, zr_s = _rot_yx(0.0, -0.32, z3_sc, ry, rx)
    sx_s, sy_s, _ = _proj3d(xr_s, yr_s, zr_s, cx, cy, fov=fov_z, z_cam=z_cam)
    L.circle((sx_s, sy_s), 8 + 4 * hit_power, STAR_WHITE, -1, a=0.98 * vis)
    L.circle((sx_s, sy_s), 24 + 16 * hit_power, WARM_GOLD, 2, a=0.92 * vis)

    # Mark EVERY real non-trivial zero — detonating VERTICAL GOLDEN PILLARS & 3D SHOCKWAVES right as im_scan crosses it!
    n_locked = 0
    for idx, g in enumerate(zeros_local):
        z3 = ((g - 29.0) / 17.0) * 2.48
        xr, yr, zr = _rot_yx(0.0, -0.34, z3, ry, rx)
        px, py, _ = _proj3d(xr, yr, zr, cx, cy, fov=fov_z, z_cam=z_cam)
        dt_z = im_scan - g
        locked = (dt_z >= 0.0)
        if locked:
            n_locked += 1
        # Vertical glowing zero-well pillar shooting upward out of the surface when locked!
        if locked:
            pillar_k = clamp(dt_z / 1.8)
            xr_t, yr_t, zr_t = _rot_yx(0.0, lerp(-0.34, 1.05, ease_out(pillar_k)), z3, ry, rx)
            ptx, pty, _ = _proj3d(xr_t, yr_t, zr_t, cx, cy, fov=fov_z, z_cam=z_cam)
            L.line((px, py), (ptx, pty), WARM_GOLD, 2 if dt_z < 3.5 else 1, a=(0.88 if dt_z < 3.5 else 0.42) * vis)
            L.line((px, py), (ptx, pty), STAR_WHITE, 1, a=(0.75 if dt_z < 2.2 else 0.18) * vis)
            # Expanding 3D horizontal shockwave ring in the complex plane right on zero hit!
            if dt_z <= 5.5:
                ru = dt_z / 5.5
                rr_ring = 0.12 + 0.92 * ease_out(ru)
                ring_3d = []
                for k in range(37):
                    ang = k * 2.0 * math.pi / 36.0
                    rx3, ry3, rz3 = _rot_yx(rr_ring * math.cos(ang), -0.32, z3 + rr_ring * math.sin(ang) * 0.55, ry, rx)
                    ring_3d.append(_proj3d(rx3, ry3, rz3, cx, cy, fov=fov_z, z_cam=z_cam)[:2])
                L.polyline(ring_3d, WARM_GOLD, 2, a=0.92 * (1.0 - ru) * vis, closed=True)
        L.circle((px, py), 6 if locked else 4, STAR_WHITE if locked else ICE_CYAN, -1, a=(0.98 if locked else 0.55) * vis)
        L.circle((px, py), (18 + 6 * beat_kick) if locked else 11, WARM_GOLD if locked else (0.45, 0.62, 0.86),
                 2 if locked else 1, a=(0.88 if locked else 0.38) * vis)

    # Right-side Animated Lean 4 Proof Compilation Tree locking sequentially on musical beats into blazing Q.E.D. hub!
    root_x = W - 110.0
    hub_xy = (root_x - 135.0, 470.0)
    for k in range(6):
        by = 275.0 + k * 78.0
        k_done = (u >= (k + 0.5) / 6.8)
        L.line((root_x, by), hub_xy, WARM_GOLD if k_done else (0.32, 0.48, 0.72), 2 if k_done else 1,
               a=(0.76 if k_done else 0.28) * vis)
        # Travelling proof-verification photon racing down each branch into the Q.E.D. hub!
        pu = (t * 1.45 + k * 0.18) % 1.0
        pkx, pky = lerp(root_x, hub_xy[0], pu), lerp(by, hub_xy[1], pu)
        L.circle((pkx, pky), 3.5, STAR_WHITE, -1, a=(0.95 if k_done else 0.35) * vis)
        L.circle((root_x, by), 5 if k_done else 3.5, WARM_GOLD if k_done else STAR_WHITE, -1, a=0.92 * vis)
    L.circle(hub_xy, 9 + 4 * hit_power, STAR_WHITE, -1, a=0.98 * vis)
    L.circle(hub_xy, 22 + 12 * hit_power, WARM_GOLD, 2, a=0.90 * vis)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, sx_s, sy_s, col=WARM_GOLD, strength=(0.30 + 0.38 * hit_power) * vis, width=0.88)

    draw_text(c, "RIEMANN ZETA TOPOLOGY  //  |zeta(sigma + it)|", cx, 92, size=22, kind="mono",
              col=WARM_GOLD, alpha=0.95 * vis, tracking=4, glow=0.38)
    draw_text(c, f"Im(s) = {im_scan:6.2f}   |   ZERO LOCKS: {n_locked}/8 ON Re(s) = 1/2   |   175,187 LEAN 4 MODULES",
              cx, 130, size=13, kind="mono", col=ICE_CYAN, alpha=0.88 * vis, tracking=2)
    draw_text(c, "17,400,000 LINES · 0 SORRY", W - 102, 220, size=14, kind="mono", col=WARM_GOLD,
              alpha=0.88 * vis, anchor=(1.0, 0.5), tracking=2)
    draw_text(c, "Q.E.D.", hub_xy[0], hub_xy[1] + 38, size=14, kind="mono", col=WARM_GOLD,
              alpha=(0.70 + 0.28 * hit_power) * vis, tracking=3, glow=0.35)


# Precompute EXACT real complex trajectory of zeta(1/2 + it) for t in [0.5, 52.0] via Borwein/Dirichlet eta series!
def _precompute_zeta_critical_orbit():
    ts = np.linspace(0.5, 52.0, 2600, dtype=np.float64)
    # Fast high-accuracy Dirichlet eta alternating series with smooth Cesaro/Euler tail weighting for Re(s)=1/2
    N = 180
    ns = np.arange(1, N + 1, dtype=np.float64)[:, None]
    signs = np.where((np.arange(1, N + 1) % 2) == 1, 1.0, -1.0)[:, None]
    # Smooth Hanning tail window on last 35 terms eliminates Gibbs ringing completely!
    win = np.ones((N, 1), dtype=np.float64)
    win[-35:, 0] = 0.5 * (1.0 + np.cos(np.linspace(0.0, math.pi, 35)))
    amp = (signs * win) / np.sqrt(ns)
    phase = -np.log(ns) * ts[None, :]
    eta = np.sum(amp * (np.cos(phase) + 1j * np.sin(phase)), axis=0)
    denom = 1.0 - (2.0 ** (0.5 - 1j * ts))
    zeta = eta / denom
    return ts.astype(np.float32), zeta.real.astype(np.float32), zeta.imag.astype(np.float32)

_Z_TS, _Z_RE, _Z_IM = _precompute_zeta_critical_orbit()


def draw_riemann_qed_halo(c, t, lt, d, cx_shift=0.60):
    """3:09.00 - 3:15.50 : PURE MATHEMATICAL ART — Live Complex-Plane Orbit of zeta(1/2 + it) Passing Through (0, 0)!"""
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.7)) * (1.0 - ease_in(ramp(lt, d - 0.8, d)))
    draw_cosmic_nebula(c, t, col1=(0.08, 0.16, 0.38), col2=(0.42, 0.20, 0.10), col3=(0.30, 0.22, 0.08), alpha=0.58)
    draw_starfield_warp(c, t, speed=0.025, streak=0.002, col_tint=WARM_GOLD, alpha=0.55)

    L = Layer()
    cx, cy = W * cx_shift, H * 0.52
    sc = 185.0  # Complex plane scale (pixels per unit)

    # Complex-plane polar & Cartesian reference grid centered on the Origin (0, 0)
    L.line((cx - 720, cy), (cx + 720, cy), (0.30, 0.44, 0.68), 1, a=0.35 * vis)
    L.line((cx, cy - 420), (cx, cy + 420), (0.30, 0.44, 0.68), 1, a=0.35 * vis)
    for r_u in (1.0, 2.0, 3.0):
        L.circle((cx, cy), r_u * sc, (0.28, 0.40, 0.62), 1, a=0.22 * vis)

    # Smooth continuous sweep of Im(s) = t_now from 6.0 -> 48.0 (crossing the first 9 non-trivial zeros!)
    t_now = lerp(6.0, 48.0, ease_io(u))
    idx_end = int(np.searchsorted(_Z_TS, t_now))
    idx_end = max(4, min(len(_Z_TS) - 1, idx_end))

    # Draw glowing golden-amber full history of zeta(1/2 + it) orbiting through (0, 0)!
    pts = [(cx + float(_Z_RE[k]) * sc, cy - float(_Z_IM[k]) * sc) for k in range(0, idx_end, 2)]
    if len(pts) >= 2:
        L.polyline(pts, COL_CLAUDE, 2, a=0.68 * vis)
        # Bright recent ribbon tail (last ~5 units of t)
        tail = pts[max(0, len(pts) - 140):]
        L.polyline(tail, WARM_GOLD, 3, a=0.92 * vis)
        L.polyline(tail[-55:], STAR_WHITE, 2, a=0.95 * vis)
        hx, hy = pts[-1]
        L.circle((hx, hy), 7, STAR_WHITE, -1, a=0.98 * vis)
        L.circle((hx, hy), 18, WARM_GOLD, 2, a=0.78 * vis)

    # Every time t_now crosses a real non-trivial Riemann zero, pulse a golden harmonic wave from Origin (0, 0)!
    for g in RIEMANN_ZEROS[:10]:
        dt_z = t_now - g
        if 0.0 <= dt_z <= 4.5:
            ru = dt_z / 4.5
            L.circle((cx, cy), 12 + 390 * ease_out(ru), WARM_GOLD, 2, a=0.82 * (1.0 - ru) * vis)
    L.circle((cx, cy), 7, STAR_WHITE, -1, a=0.96 * vis)
    L.circle((cx, cy), 19, COL_CLAUDE, 2, a=0.78 * vis)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.40 * vis, width=0.88)

    # Crisp scientific telemetry (pure mathematical beauty, zero cheesy text!)
    draw_text(c, "THE CRITICAL ORBIT  //  zeta(1/2 + it)  IN THE COMPLEX PLANE", W * 0.5, 92, size=22, kind="mono",
              col=WARM_GOLD, alpha=0.94 * vis, tracking=5, glow=0.35)
    draw_text(c, f"Im(s) = {t_now:6.3f}   |   EVERY LOOP RETURNS TO ZERO (0 + 0i)", W * 0.5, 130, size=14, kind="mono",
              col=ICE_CYAN, alpha=0.84 * vis, tracking=3)
    draw_text(c, "0 + 0i", cx + 26, cy + 24, size=14, kind="mono", col=WARM_GOLD, alpha=0.82 * vis, anchor=(0.0, 0.5))
    # Move zero counter neatly to right side so Claude stands unobstructed on the left!
    passed = [g for g in RIEMANN_ZEROS[:10] if g <= t_now]
    for k, g in enumerate(passed[-5:]):
        draw_text(c, f"zero #{len(passed) - len(passed[-5:]) + k + 1:02d} :  t = {g:7.4f}", W - 92, 340 + k * 32,
                  size=15, kind="mono", col=WARM_GOLD if k == len(passed[-5:]) - 1 else (0.76, 0.84, 0.94),
                  alpha=0.82 * vis, anchor=(1.0, 0.5), tracking=2)


def draw_open_weight_tree(c, t, lt, d):
    """2:43.50 - 2:49.75 : Odyssey I-B — Sparse MoE Open-Weight Reasoning Constellation Tree (Left-Center)."""
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.65, d)))
    L = Layer()
    # Flowing horizontal Chain-of-Thought & Sparse MoE branching tree across left 65%
    cols_x = [180.0, 440.0, 740.0, 1060.0]
    counts = [1, 3, 6, 9]
    layers = []
    for li, (lx, cnt) in enumerate(zip(cols_x, counts)):
        pts = [(lx, lerp(240.0, 780.0, (i + 0.5) / cnt) + math.sin(t * 1.2 + li + i) * 7.0) for i in range(cnt)]
        layers.append(pts)
    wave_x = lerp(160.0, 1100.0, (u * 1.5) % 1.0)
    for li in range(len(layers) - 1):
        for i, p0 in enumerate(layers[li]):
            for j, p1 in enumerate(layers[li + 1]):
                if abs(p1[1] - p0[1]) > 210:
                    continue
                active = ((i + j + li) % 2 == 0)
                boost = math.exp(-(((p0[0] + p1[0]) * 0.5 - wave_x) / 140.0) ** 2)
                L.line(p0, p1, ICE_CYAN if active else (0.28, 0.45, 0.68), 2 if (active and boost > 0.4) else 1,
                       a=((0.28 + 0.58 * boost) if active else 0.14) * vis)
    for li, pts in enumerate(layers):
        for i, p in enumerate(pts):
            L.circle(p, 5, STAR_WHITE, -1, a=0.92 * vis)
            L.circle(p, 13, COL_DEEPSEEK, 1, a=0.55 * vis)
    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, 620.0, H * 0.5, col=COL_DEEPSEEK, strength=0.30 * vis, width=0.72)
    draw_text(c, "OPEN-WEIGHT REASONING  //  SPARSE MoE TREE", 620.0, 118, size=20, kind="mono",
              col=COL_DEEPSEEK, alpha=0.92 * vis, tracking=4, glow=0.30)


def draw_math_bio_resonance(c, t, lt, d):
    """2:49.75 - 2:56.00 : Odyssey I-C — Unified Mathematics & Structural Biology Harmonic Convergence."""
    u = clamp(lt / max(0.01, d))
    vis = ease_out(ramp(lt, 0.0, 0.65)) * (1.0 - ease_in(ramp(lt, d - 0.65, d)))
    L = Layer()
    cx, cy = W * 0.5, H * 0.50
    # Interlocking Lissajous harmonic resonance waves (Silver-Blue Math x Purple-Gold Biology)
    for fi, (a_f, b_f, ph, col) in enumerate([
        (3.0, 2.0, t * 0.7, COL_GPT),
        (5.0, 4.0, -t * 0.55, COL_GEMINI),
        (4.0, 3.0, t * 0.45 + 1.0, WARM_GOLD),
    ]):
        pts = []
        for k in range(180):
            s = k * 2.0 * math.pi / 179.0
            px = cx + math.sin(a_f * s + ph) * 580.0 * (0.85 + 0.15 * math.sin(u * math.pi))
            py = cy + math.sin(b_f * s) * 290.0
            pts.append((px, py))
        L.polyline(pts, col, 2 if fi < 2 else 1, a=(0.68 - fi * 0.12) * vis)
    L.circle((cx, cy), 14, STAR_WHITE, -1, a=0.92 * vis)
    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.32 * vis, width=0.88)
    draw_text(c, "MATHEMATICS  <->  LIFE SCIENCES  //  UNIFIED HORIZON", cx, 102, size=20, kind="mono",
              col=STAR_WHITE, alpha=0.90 * vis, tracking=5, glow=0.30)
