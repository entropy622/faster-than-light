"""v2.0 Director's Cut Visual Engines for 'Faster Than Light' (2026 Singularity Ensemble PV).
- True 6,500-particle vectorized 3D Volumetric Parameter Galaxy & Spiral Embedding Cosmos
  layered over real 1080p public compute / supercomputer / GPU silicon / fiber-optic footage.
- Borrowed non-character editorial graphic-design accents: dark translucent FIG data cards,
  1:1 in-place negative-contrast wireframe lenses, and 1px registration crosshairs.
- Brand-new 'VP != VNP over every field' (Valiant 1979-2026, 73k lines Lean 4) 3D Arithmetic
  Circuit & Permanent Lower-Bound visualization.
- Ported high-craft 3D AlphaFold 3 DNA Double Helix & Folding Funnel widget for Gemini.
"""
import math
import cv2
import numpy as np

from core import (
    W, H, Layer, clamp, lerp, ramp, ease_out, ease_in, ease_io,
    draw_text, draw_video, draw_cel_char, load_plate, load_char_rgba, ken_burns, radial_warp_blur, add_anamorphic_flare,
    STAR_WHITE, ICE_CYAN, WARM_GOLD,
    COL_GPT, COL_CLAUDE, COL_GEMINI, COL_DEEPSEEK, COL_KIMI, COL_QWEN, COL_GROK, ALL_AI_COLS,
)
from space import draw_starfield_warp, draw_hud_frame

COL_HUNYUAN = (0.16, 0.60, 1.00)  # Tencent Royal Cobalt -> Luminous Glacier Azure


# =====================================================================  PRECOMPUTED 18,000-STAR VOLUMETRIC 3D COSMOS BANK
def _build_galaxy_bank():
    """Precompute 18,000 volumetric 3D particles for BOTH:
    1) A colossal 3D Trillion-Parameter Neural Lattice / Spherical Tensor Cathedral (Movement 1)
    2) A true 18,000-star 4-arm Logarithmic Spiral Embedding Galaxy & Star-Sea (Movements 2 & 4)
    """
    rng = np.random.default_rng(20261125)
    n_arm = 14200
    n_core = 2600
    n_halo = 1200
    n_tot = n_arm + n_core + n_halo

    # --- A. 18,000-Star Volumetric Logarithmic Spiral Galaxy ---
    arms = rng.integers(0, 4, size=n_arm)
    r = (rng.uniform(0.02, 1.0, size=n_arm) ** 0.78) * 4.45
    theta = arms * (math.pi * 0.5) + r * 1.55 + rng.normal(0.0, 0.22 + 0.11 * r, size=n_arm)
    gx = r * np.cos(theta)
    gz = r * np.sin(theta)
    gy = rng.normal(0.0, 0.08 + 0.045 * r, size=n_arm)

    # Dense blazing galactic core bulge
    rc = np.abs(rng.normal(0.0, 0.58, size=n_core))
    th_c = rng.uniform(0, 2 * math.pi, size=n_core)
    ph_c = rng.normal(0.0, 0.58, size=n_core)
    cx = rc * np.cos(th_c) * np.cos(ph_c)
    cz = rc * np.sin(th_c) * np.cos(ph_c)
    cy = rc * np.sin(ph_c) * 0.52

    # Wide deep-space spherical star halo surrounding the galaxy
    rh = rng.uniform(1.8, 6.2, size=n_halo)
    th_h = rng.uniform(0, 2 * math.pi, size=n_halo)
    u_h = rng.uniform(-1.0, 1.0, size=n_halo)
    sh_h = np.sqrt(np.maximum(0.0, 1.0 - u_h * u_h))
    hx = rh * sh_h * np.cos(th_h)
    hy = rh * u_h * 0.75
    hz = rh * sh_h * np.sin(th_h)

    gal_pts = np.stack([
        np.concatenate([gx, cx, hx]),
        np.concatenate([gy, cy, hy]),
        np.concatenate([gz, cz, hz]),
    ], axis=1).astype(np.float32)

    # --- B. 18,000-Node 3D Trillion-Parameter Neural Dyson Cathedral (12 concentric tensor shells + volumetric planes) ---
    # Organized into crisp high-dimensional structured lattice rings & spherical shells that morph smoothly into the galaxy!
    shell_idx = rng.integers(0, 10, size=n_tot)
    rad_s = 0.55 + shell_idx * 0.38 + rng.normal(0.0, 0.035, size=n_tot)
    # Quantized meridian/latitude filaments so it reads unmistakably as colossal structured neural weight architecture!
    lat_band = (rng.integers(-6, 7, size=n_tot) / 6.5) * (math.pi * 0.44) + rng.normal(0.0, 0.035, size=n_tot)
    lon_ang = rng.uniform(0.0, 2.0 * math.pi, size=n_tot)
    # Mix 40% planar 3D tensor-slab grid points (Interstellar Tesseract weight sheets!)
    is_slab = (rng.uniform(0.0, 1.0, size=n_tot) < 0.42)
    nx = rad_s * np.cos(lat_band) * np.cos(lon_ang)
    ny = rad_s * np.sin(lat_band) * 0.82
    nz = rad_s * np.cos(lat_band) * np.sin(lon_ang)
    slab_z = (rng.integers(-5, 6, size=n_tot) * 0.62) + rng.normal(0.0, 0.02, size=n_tot)
    slab_x = (rng.integers(-14, 15, size=n_tot) * 0.24) + rng.normal(0.0, 0.02, size=n_tot)
    slab_y = (rng.integers(-8, 9, size=n_tot) * 0.24) + rng.normal(0.0, 0.02, size=n_tot)
    nx = np.where(is_slab, slab_x, nx)
    ny = np.where(is_slab, slab_y, ny)
    nz = np.where(is_slab, slab_z, nz)
    net_pts = np.stack([nx, ny, nz], axis=1).astype(np.float32)

    # Rich astronomical + neural starlight palette (Sapphire-Cyan, Warm Gold, Starlight Violet, Pearl White)
    arm_palette = np.array([
        WARM_GOLD,
        ICE_CYAN,
        (0.68, 0.56, 1.00),
        (0.95, 0.62, 0.42),
    ], dtype=np.float32)
    cols = np.empty((n_tot, 3), dtype=np.float32)
    cols[:n_arm] = arm_palette[arms] * rng.uniform(0.45, 1.05, size=(n_arm, 1)).astype(np.float32)
    inner_w = np.clip(1.0 - r / 2.2, 0.0, 1.0)[:, None]
    cols[:n_arm] = cols[:n_arm] * (1.0 - 0.62 * inner_w) + np.array(STAR_WHITE, np.float32) * (0.62 * inner_w)
    cols[n_arm:n_arm + n_core] = (
        np.array(STAR_WHITE, np.float32) * 0.72 + np.array(WARM_GOLD, np.float32) * 0.28
    ) * rng.uniform(0.65, 1.15, size=(n_core, 1)).astype(np.float32)
    cols[n_arm + n_core:] = (
        np.array(STAR_WHITE, np.float32) * 0.65 + np.array(ICE_CYAN, np.float32) * 0.35
    ) * rng.uniform(0.35, 0.85, size=(n_halo, 1)).astype(np.float32)

    bright = rng.uniform(0.28, 1.05, size=n_tot).astype(np.float32)
    bright[n_arm:n_arm + n_core] *= 1.32
    is_big = (rng.uniform(0.0, 1.0, size=n_tot) < 0.055)
    phase_p = rng.uniform(0.0, 2.0 * math.pi, size=n_tot).astype(np.float32)
    return gal_pts, net_pts, cols, bright, is_big, phase_p


_GAL_PTS, _NET_PTS, _GAL_COLS, _GAL_BRIGHT, _GAL_BIG, _GAL_PHASE = _build_galaxy_bank()


def draw_volumetric_cosmos(c, t, ry, rx, morph=1.0, scale=1.0, fov=1080.0, z_cam=4.6,
                           cx=W * 0.5, cy=H * 0.48, alpha=1.0, pulse_r=-1.0, dust_strength=1.9):
    """Ultra-fast vectorized 18,000-particle 3D Volumetric Cosmos & Trillion-Parameter Cloud!
    morph=0.0 -> 3D Structured Trillion-Parameter Neural Cathedral / Tensor Slabs
    morph=1.0 -> True 18,000-Star 4-Arm Logarithmic Spiral Galaxy & Star-Sea
    Includes genuine volumetric galactic dust/nebula scattering derived directly from the 3D star density!
    """
    if alpha <= 0.005:
        return
    m = clamp(morph)
    if m <= 0.001:
        pts = _NET_PTS
    elif m >= 0.999:
        pts = _GAL_PTS
    else:
        pts = _NET_PTS * (1.0 - m) + _GAL_PTS * m

    cy_r, sy_r = math.cos(ry), math.sin(ry)
    cx_r, sx_r = math.cos(rx), math.sin(rx)
    x0 = pts[:, 0] * scale
    y0 = pts[:, 1] * scale
    z0 = pts[:, 2] * scale

    x1 = x0 * cy_r + z0 * sy_r
    z1 = -x0 * sy_r + z0 * cy_r
    y2 = y0 * cx_r - z1 * sx_r
    z2 = y0 * sx_r + z1 * cx_r

    dz = z_cam - z2
    valid = dz > 0.32
    inv_z = np.zeros_like(dz)
    inv_z[valid] = fov / dz[valid]

    sx = cx + x1 * inv_z
    sy = cy - y2 * inv_z
    inb = valid & (sx >= 2) & (sx < W - 2) & (sy >= 2) & (sy < H - 2)
    if not np.any(inb):
        return

    ix = sx[inb].astype(np.int32)
    iy = sy[inb].astype(np.int32)
    depth_fade = np.clip((inv_z[inb] / 340.0), 0.18, 1.55)
    twinkle = 0.78 + 0.22 * np.sin(_GAL_PHASE[inb] + t * 2.2)

    # Optional propagating radial activation shockwave through the 18,000 weights!
    boost = np.ones_like(depth_fade)
    if pulse_r >= 0.0:
        rr = np.sqrt(x0[inb] ** 2 + y0[inb] ** 2 + z0[inb] ** 2)
        boost = 1.0 + 1.85 * np.exp(-((rr - pulse_r) / 0.42) ** 2)

    w = (_GAL_BRIGHT[inb] * depth_fade * twinkle * boost * float(alpha))[:, None]
    col = _GAL_COLS[inb] * w

    buf = np.zeros((H, W, 3), dtype=np.float32)
    np.add.at(buf, (iy, ix), col)

    # Crisp luminous 3x3 star cores for bright stars + 2x2 soft cores for medium stars
    # (prevents 1px energy loss and gives true cinema optical star-sea brilliance!)
    big = _GAL_BIG[inb]
    if np.any(big):
        bx, by, bc = ix[big], iy[big], col[big]
        for ox, oy, fac in ((1, 0, 0.72), (-1, 0, 0.72), (0, 1, 0.72), (0, -1, 0.72),
                            (1, 1, 0.35), (-1, 1, 0.35), (1, -1, 0.35), (-1, -1, 0.35)):
            np.add.at(buf, (by + oy, bx + ox), bc * fac)

    # Multi-scale volumetric galactic nebula & dust scattering:
    # Compensate INTER_AREA 1/16 energy dilution so the 18,000-star spiral arms GLOW like real cosmos!
    q4 = cv2.resize(buf, (W // 4, H // 4), interpolation=cv2.INTER_AREA) * 7.5
    g_tight = cv2.GaussianBlur(q4, (0, 0), 2.4)
    g_mid = cv2.GaussianBlur(q4, (0, 0), 7.5)
    g_wide = cv2.GaussianBlur(q4, (0, 0), 22.0)
    dust = cv2.resize(g_tight * 0.70 + g_mid * 0.85 + g_wide * 1.10, (W, H), interpolation=cv2.INTER_LINEAR)
    # Soft tonemap on dust so core glows luminous gold-white without clipping harsh blobs
    dust = dust / (1.0 + dust * 0.65)
    c[:] = np.clip(c + buf * 1.05 + dust * (float(dust_strength) * 0.58), 0.0, 1.0)


# =====================================================================  BORROWED EDITORIAL GRAPHIC-DESIGN ACCENTS
def draw_editorial_data_card(c, box, title, subtitle, col, t, mode="scaling", alpha=0.90):
    """Sleek dark translucent editorial inset data-plot card (inspired by Ref 1 & Ref 2 FIG.01/FIG.03!)."""
    if alpha <= 0.01:
        return
    x1, y1, x2, y2 = [int(v) for v in box]
    cw, ch = x2 - x1, y2 - y1
    if cw < 40 or ch < 40:
        return

    # Frosted dark obsidian glass backing + fine technical grid
    roi = c[y1:y2, x1:x2]
    bg_a = 0.76 * alpha
    roi[:] = roi * (1.0 - bg_a) + np.array([0.025, 0.032, 0.068], np.float32) * bg_a

    # Subtle 18px coordinate grid inside card
    roi[::18, :, :] = np.clip(roi[::18, :, :] + np.array(col, np.float32) * (0.045 * alpha), 0.0, 1.0)
    roi[:, ::18, :] = np.clip(roi[:, ::18, :] + np.array(col, np.float32) * (0.045 * alpha), 0.0, 1.0)

    L = Layer()
    # Crisp 1px border + top accent bar
    L.rect(x1, y1, x2, y2, col, 1, a=0.62 * alpha)
    L.line((x1, y1), (x1 + min(110, cw // 3), y1), STAR_WHITE, 2, a=0.88 * alpha)

    px1, py1, px2, py2 = x1 + 22, y1 + 42, x2 - 18, y2 - 30
    pw, ph = max(20, px2 - px1), max(20, py2 - py1)

    if mode == "scaling":
        # Chinchilla power-law curve + exponential parameter bar cascade
        split_y = py1 + int(ph * 0.56)
        L.line((px1, py1), (px1, split_y), (0.55, 0.62, 0.80), 1, a=0.55 * alpha)
        L.line((px1, split_y), (px2, split_y), (0.55, 0.62, 0.80), 1, a=0.55 * alpha)
        pts1, pts2 = [], []
        for i in range(45):
            u = i / 44.0
            xx = px1 + u * pw
            y_loss = split_y - ph * 0.48 * (0.85 * math.exp(-2.6 * u) + 0.12 + 0.03 * math.sin(u * 8 - t * 2.5))
            y_cap = split_y - ph * 0.48 * (0.10 + 0.86 * (u ** 2.1))
            pts1.append((xx, y_loss))
            pts2.append((xx, y_cap))
        L.polyline(pts1, (0.55, 0.68, 0.85), 1, a=0.65 * alpha)
        L.polyline(pts2, col, 2, a=0.92 * alpha)
        scan_i = int(((t * 0.35) % 1.0) * 44)
        L.circle(pts2[scan_i], 4, STAR_WHITE, -1, a=0.95 * alpha)
        # Bottom spectrum bars
        n_b = 22
        for i in range(n_b):
            f = i / (n_b - 1)
            bx = px1 + f * pw
            bh = (ph * 0.28) * (0.35 + 0.65 * f) * (0.7 + 0.3 * math.sin(t * 3.2 - i * 0.45))
            bcol = WARM_GOLD if i > n_b - 5 else col
            L.line((bx, py2), (bx, py2 - bh), bcol, 2, a=0.78 * alpha)

    elif mode == "plddt":
        # AlphaFold 3 pLDDT convergence curve + AlphaGenome A/T/G/C bars
        split_y = py1 + int(ph * 0.54)
        L.line((px1, py1), (px1, split_y), (0.55, 0.62, 0.80), 1, a=0.55 * alpha)
        L.line((px1, split_y), (px2, split_y), (0.55, 0.62, 0.80), 1, a=0.55 * alpha)
        # Dashed 90% threshold
        ty = py1 + int((split_y - py1) * 0.22)
        for dx in range(px1, px2 - 6, 10):
            L.line((dx, ty), (dx + 5, ty), ICE_CYAN, 1, a=0.45 * alpha)
        pts = []
        for i in range(45):
            u = i / 44.0
            xx = px1 + u * pw
            yy = split_y - (split_y - py1) * (0.12 + 0.80 * (u ** 1.9) + 0.02 * math.sin(u * 9 - t * 3.0))
            pts.append((xx, yy))
        L.polyline(pts, COL_GEMINI, 2, a=0.94 * alpha)
        si = int(((t * 0.42) % 1.0) * 44)
        L.circle(pts[si], 4, ICE_CYAN, -1, a=0.96 * alpha)
        L.circle(pts[-1], 4, STAR_WHITE, -1, a=0.95 * alpha)
        # AlphaGenome 4-base spectrum bars
        bcols = [COL_GEMINI, ICE_CYAN, WARM_GOLD, COL_CLAUDE]
        for i in range(26):
            f = i / 25.0
            bx = px1 + f * pw
            bh = (ph * 0.30) * (0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * 3.5 - i * 0.55)))
            L.line((bx, py2), (bx, py2 - bh), bcols[i % 4], 2, a=0.84 * alpha)

    elif mode == "vp_vnp":
        # Valiant 1979-2026: Polynomial VP bound (flat cyan) vs Superpolynomial perm(X) VNP explosion (blazing gold/orange)!
        L.line((px1, py1), (px1, py2), (0.65, 0.68, 0.80), 1, a=0.65 * alpha)
        L.line((px1, py2), (px2, py2), (0.65, 0.68, 0.80), 1, a=0.65 * alpha)
        vp_pts, vnp_pts = [], []
        for i in range(50):
            u = i / 49.0
            xx = px1 + u * pw
            y_vp = py2 - ph * (0.08 + 0.24 * (u ** 1.25))
            y_vnp = py2 - ph * clamp(0.10 + 0.86 * (u ** 3.1) + 0.015 * math.sin(t * 4.0 - u * 8.0), 0.0, 0.96)
            vp_pts.append((xx, y_vp))
            vnp_pts.append((xx, y_vnp))
        L.polyline(vp_pts, ICE_CYAN, 2, a=0.82 * alpha)
        L.polyline(vnp_pts, WARM_GOLD, 3, a=0.96 * alpha)
        L.polyline(vnp_pts, STAR_WHITE, 1, a=0.80 * alpha)
        # Animated separation vertical bracket showing superpolynomial gap!
        gi = int(lerp(24, 46, 0.5 + 0.5 * math.sin(t * 1.4)))
        L.line(vp_pts[gi], vnp_pts[gi], COL_CLAUDE, 1, a=0.85 * alpha)
        L.circle(vnp_pts[gi], 4, STAR_WHITE, -1, a=0.98 * alpha)
        L.circle(vp_pts[gi], 3, ICE_CYAN, -1, a=0.90 * alpha)

    elif mode == "omega":
        # Historical Matrix Multiplication Exponent convergence: 3.00 -> 2.807 -> 2.375 -> 2.371 -> 2.25 (9/4)
        # + ascending lower bound locking onto exact 9/4!
        L.line((px1, py1), (px1, py2), (0.65, 0.68, 0.85), 1, a=0.65 * alpha)
        L.line((px1, py2), (px2, py2), (0.65, 0.68, 0.85), 1, a=0.65 * alpha)
        # Dashed 9/4 = 2.25 target horizontal line
        y_94 = py2 - ph * 0.36
        for dx in range(px1, px2 - 6, 10):
            L.line((dx, y_94), (dx + 5, y_94), WARM_GOLD, 1, a=0.65 * alpha)
        # Upper bound descending step/smooth curve: (u, val in 2.0..3.0 -> mapped to py2..py1)
        def _my(val):
            return py2 - ph * clamp((val - 1.95) / 1.15, 0.04, 0.96)
        hist = [(0.00, 3.00), (0.18, 2.807), (0.42, 2.496), (0.62, 2.375), (0.82, 2.371), (0.94, 2.25), (1.00, 2.25)]
        up_pts = [(px1 + u * pw, _my(v)) for u, v in hist]
        lo_pts = [(px1 + (i / 36.0) * pw, _my(lerp(2.00, 2.25, (i / 36.0) ** 2.4))) for i in range(37)]
        L.polyline(up_pts, COL_GPT, 2, a=0.95 * alpha)
        L.polyline(lo_pts, ICE_CYAN, 2, a=0.88 * alpha)
        for pt in up_pts[1:]:
            L.circle(pt, 3, STAR_WHITE, -1, a=0.90 * alpha)
        # Pulsing lock point right at (1.0, 2.25)
        L.circle(up_pts[-1], 6 + 2 * math.sin(t * 5.0), WARM_GOLD, 2, a=0.95 * alpha)
        L.circle(up_pts[-1], 4, STAR_WHITE, -1, a=0.98 * alpha)

    elif mode == "polar_phase":
        # Ref 1 / Ref 2 FIG.01 signature: Polar 36-tick compass + swirling phase-portrait / folding funnel / critical petals!
        mcx, mcy = (px1 + px2) * 0.5, (py1 + py2) * 0.5
        mr = min(pw, ph) * 0.45
        L.line((px1, mcy), (px2, mcy), (0.42, 0.48, 0.70), 1, a=0.40 * alpha)
        L.line((mcx, py1), (mcx, py2), (0.42, 0.48, 0.70), 1, a=0.40 * alpha)
        L.circle((mcx, mcy), mr, (0.52, 0.58, 0.80), 1, a=0.45 * alpha)
        for ti in range(36):
            ta = ti * (2 * math.pi / 36.0) + t * 0.12
            r0 = mr - (6.0 if ti % 3 == 0 else 3.0)
            L.line((mcx + r0 * math.cos(ta), mcy + r0 * math.sin(ta)),
                   (mcx + mr * math.cos(ta), mcy + mr * math.sin(ta)), col, 1, a=(0.55 if ti % 3 == 0 else 0.25) * alpha)
        ts = np.linspace(0, 2 * math.pi, 96)
        for k, (rf, mod, rdir, c_k) in enumerate([(0.92, 0.16, 1.0, ICE_CYAN), (0.68, 0.14, -1.0, col), (0.44, 0.10, 1.0, WARM_GOLD), (0.22, 0.05, -1.0, STAR_WHITE)]):
            rr = mr * rf * (1.0 + mod * np.cos(2.0 * ts - t * 0.8 * rdir + k))
            pts = [(mcx + rr[i] * math.cos(ts[i]) * 1.12, mcy + rr[i] * math.sin(ts[i]) * 0.92) for i in range(len(ts))]
            L.polyline(pts, c_k, 2 if k >= 2 else 1, a=(0.88 if k >= 2 else 0.62) * alpha, closed=True)
            bt = t * 1.4 * rdir + k * 1.5
            br = mr * rf * (1.0 + mod * math.cos(2.0 * bt - t * 0.8 * rdir + k))
            L.circle((mcx + br * math.cos(bt) * 1.12, mcy + br * math.sin(bt) * 0.92), 3, STAR_WHITE, -1, a=0.95 * alpha)
        L.circle((mcx, mcy), 4, STAR_WHITE, -1, a=0.98 * alpha)

    elif mode == "matrix_heat":
        # Live animated 8x6 Bilinear Tensor / Sparse MoE Active-Tile Matrix Heatmap inside crisp matrix brackets [ ]!
        nx, ny = 8, 6
        gx1, gy1, gx2, gy2 = px1 + 14, py1 + 6, px2 - 14, py2 - 8
        # Crisp left & right matrix brackets
        L.polyline([(gx1 - 6, gy1), (gx1 - 12, gy1), (gx1 - 12, gy2), (gx1 - 6, gy2)], STAR_WHITE, 1, a=0.75 * alpha)
        L.polyline([(gx2 + 6, gy1), (gx2 + 12, gy1), (gx2 + 12, gy2), (gx2 + 6, gy2)], STAR_WHITE, 1, a=0.75 * alpha)
        cw_t = (gx2 - gx1) / float(nx)
        ch_t = (gy2 - gy1) / float(ny)
        for iy in range(ny):
            for ix in range(nx):
                v = 0.5 + 0.5 * math.sin(ix * 0.9 - iy * 1.1 + t * 2.6 + (ix ^ iy) * 0.5)
                diag = math.exp(-((ix / nx - iy / ny) / 0.25) ** 2)
                act = clamp(v * 0.65 + diag * 0.55, 0.0, 1.0)
                rx0, ry0 = gx1 + ix * cw_t + 3, gy1 + iy * ch_t + 3
                rx1, ry1 = gx1 + (ix + 1) * cw_t - 3, gy1 + (iy + 1) * ch_t - 3
                tcol = WARM_GOLD if act > 0.84 else (STAR_WHITE if act > 0.72 else col)
                L.rect(rx0, ry0, rx1, ry1, tcol, -1 if act > 0.52 else 1, a=(0.18 + 0.75 * act) * alpha)

    elif mode == "lean_circuit":
        # Mini layered + / x circuit tree on left + live formal proof kernel verification terminal on right!
        mid_x = px1 + int(pw * 0.48)
        # Mini 3-layer binary circuit tree
        top_p = (px1 + pw * 0.24, py1 + 16)
        m_pts = [(px1 + pw * 0.11, py1 + ph * 0.50), (px1 + pw * 0.37, py1 + ph * 0.50)]
        b_pts = [(px1 + pw * (0.04 + k * 0.13), py2 - 12) for k in range(4)]
        for mi, mp in enumerate(m_pts):
            L.line(top_p, mp, WARM_GOLD, 1, a=0.78 * alpha)
            L.line(mp, b_pts[mi * 2], col, 1, a=0.65 * alpha)
            L.line(mp, b_pts[mi * 2 + 1], ICE_CYAN, 1, a=0.65 * alpha)
            L.circle(mp, 7, col, 1, a=0.88 * alpha)
        for bp in b_pts:
            L.circle(bp, 4, STAR_WHITE, -1, a=0.88 * alpha)
        L.circle(top_p, 8, WARM_GOLD, 2, a=0.95 * alpha)
        L.circle(top_p, 3, STAR_WHITE, -1, a=0.98 * alpha)
        # Vertical divider + live Lean 4 proof-check bars on right
        L.line((mid_x, py1 + 4), (mid_x, py2 - 4), (0.45, 0.52, 0.72), 1, a=0.42 * alpha)
        for ri in range(5):
            ry_b = py1 + 14 + ri * ((ph - 22) / 4.5)
            prog = clamp(((t * 0.7 + ri * 0.22) % 1.25), 0.15, 1.0)
            bw = (px2 - mid_x - 16) * prog
            L.line((mid_x + 12, ry_b), (mid_x + 12 + bw, ry_b), WARM_GOLD if ri == 0 else col, 2, a=0.82 * alpha)
            L.circle((mid_x + 12 + bw, ry_b), 2.5, STAR_WHITE, -1, a=0.95 * alpha)

    elif mode == "prism_wave":
        # Optical spectral dispersion fan + shimmering quantum wave-packet |psi(x,t)|^2!
        mid_y = py1 + ph * 0.52
        L.line((px1, mid_y), (px2, mid_y), (0.45, 0.55, 0.75), 1, a=0.38 * alpha)
        wcols = [COL_CLAUDE, WARM_GOLD, COL_QWEN, ICE_CYAN, COL_GEMINI]
        for ci, wc in enumerate(wcols):
            pts = []
            for k in range(52):
                u = k / 51.0
                env = math.exp(-((u - 0.5) / 0.26) ** 2)
                yv = mid_y + math.sin(u * (10.0 + ci * 2.2) - t * (3.2 + ci * 0.4)) * (ph * 0.40) * env
                pts.append((px1 + u * pw, yv))
            L.polyline(pts, wc, 2 if ci == 2 else 1, a=(0.86 if ci == 2 else 0.58) * alpha)

    elif mode == "crystal_cell":
        # Rotating 3D isometric crystal unit-cell + atomic nodes!
        mcx, mcy = (px1 + px2) * 0.5, (py1 + py2) * 0.5
        rad = min(pw, ph) * 0.36
        ry = t * 0.85
        rx = 0.48
        cy_r, sy_r = math.cos(ry), math.sin(ry)
        cx_r, sx_r = math.cos(rx), math.sin(rx)
        def _pc(x, y, z):
            x1 = x * cy_r + z * sy_r
            z1 = -x * sy_r + z * cy_r
            y2 = y * cx_r - z1 * sx_r
            return mcx + x1 * rad, mcy - y2 * rad
        cs = [_pc(sx, sy, sz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        for a_i, b_i in [(0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)]:
            L.line(cs[a_i], cs[b_i], col, 1, a=0.78 * alpha)
        # Body-centered & face-centered lattice bonds
        ctr = _pc(0, 0, 0)
        for pt in cs:
            L.line(ctr, pt, ICE_CYAN, 1, a=0.35 * alpha)
            L.circle(pt, 3.5, STAR_WHITE, -1, a=0.95 * alpha)
        L.circle(ctr, 5, WARM_GOLD, -1, a=0.98 * alpha)

    else:
        # Generic sleek formal proof / MoE bar + curve card
        split_y = py1 + int(ph * 0.52)
        L.line((px1, py1), (px1, split_y), (0.55, 0.62, 0.80), 1, a=0.55 * alpha)
        L.line((px1, split_y), (px2, split_y), (0.55, 0.62, 0.80), 1, a=0.55 * alpha)
        pts = [(px1 + (i / 40.0) * pw,
                split_y - (split_y - py1) * (0.14 + 0.76 * ((i / 40.0) ** 1.8) + 0.03 * math.sin(i * 0.4 - t * 3.0)))
               for i in range(41)]
        L.polyline(pts, col, 2, a=0.92 * alpha)
        L.circle(pts[-1], 4, STAR_WHITE, -1, a=0.95 * alpha)
        for i in range(22):
            f = i / 21.0
            bx = px1 + f * pw
            bh = (ph * 0.30) * (0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 3.4 + i * 0.6)))
            L.line((bx, py2), (bx, py2 - bh), STAR_WHITE if i % 5 == 0 else col, 2, a=0.80 * alpha)

    # 3-swatch color legend dashes at bottom-left (signature editorial detail!)
    ly = y2 - 14
    L.rect(x1 + 22, ly - 3, x1 + 52, ly + 2, STAR_WHITE, -1, a=0.72 * alpha)
    L.rect(x1 + 58, ly - 3, x1 + 84, ly + 2, col, -1, a=0.88 * alpha)
    L.rect(x1 + 90, ly - 3, x1 + 112, ly + 2, WARM_GOLD, -1, a=0.82 * alpha)
    L.comp(c, 1.0, mode="add")

    draw_text(c, title, x1 + 14, y1 + 18, size=12, kind="mono", col=STAR_WHITE, alpha=0.92 * alpha, anchor=(0.0, 0.5), tracking=1)
    draw_text(c, subtitle, x2 - 14, y2 - 14, size=11, kind="mono", col=col, alpha=0.88 * alpha, anchor=(1.0, 0.5), tracking=1)


def draw_wireframe_lens_inplace(c, box, label, col, t, alpha=0.90):
    """1:1 PIXEL-ALIGNED IN-PLACE X-RAY WIREFRAME EFFECT OVERLAY LENS!
    Reads exact underlying canvas pixels c[y1:y2, x1:x2] and seamlessly converts them
    into razor-sharp glowing cyan/white contours over a faint obsidian technical grid!
    """
    if alpha <= 0.02:
        return
    x1, y1, x2, y2 = [int(v) for v in box]
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(W, x2), min(H, y2)
    cw, ch = x2 - x1, y2 - y1
    if cw < 30 or ch < 30:
        return

    src = c[y1:y2, x1:x2]
    gray = (src[..., 0] * 0.299 + src[..., 1] * 0.587 + src[..., 2] * 0.114).astype(np.float32)
    b1 = cv2.GaussianBlur(gray, (0, 0), 0.7)
    b2 = cv2.GaussianBlur(gray, (0, 0), 1.8)
    dog = np.clip((np.abs(b1 - b2) - 0.015) / 0.08, 0.0, 1.0)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    grad = np.clip((np.sqrt(gx * gx + gy * gy) - 0.08) / 0.42, 0.0, 1.0)
    wire = np.clip(np.maximum(dog * 0.92, grad * 0.85), 0.0, 1.0)

    # Dark obsidian grid + subtle underlying silhouette tint + glowing contours
    bg = np.full((ch, cw, 3), [0.024, 0.032, 0.068], dtype=np.float32)
    bg[::16, :, :] += np.array([0.03, 0.04, 0.08], np.float32)
    bg[:, ::16, :] += np.array([0.03, 0.04, 0.08], np.float32)
    wcol = np.array(STAR_WHITE, np.float32) * 0.65 + np.array(col, np.float32) * 0.35
    out = np.clip(bg + src * 0.14 + wire[..., None] * wcol * 0.95, 0.0, 1.0)

    src[:] = src * (1.0 - alpha) + out * alpha

    L = Layer()
    L.rect(x1, y1, x2, y2, STAR_WHITE, 1, a=0.72 * alpha)
    # Subtle animated horizontal scanline inside lens
    sy = y1 + int(((t * 0.42) % 1.0) * ch)
    L.line((x1, sy), (x2, sy), col, 1, a=0.48 * alpha)
    # Thin diagonal callout leader line
    L.polyline([(x2, y1 + ch // 2), (x2 + 28, y1 + 14), (x2 + 120, y1 + 14)], col, 1, a=0.62 * alpha)
    L.comp(c, 1.0, mode="add")
    draw_text(c, label, x2 - 8, y1 + 14, size=11, kind="mono", col=STAR_WHITE, alpha=0.88 * alpha, anchor=(1.0, 0.5), tracking=1)


def draw_char_filter_lens(c, char_path, char_cx, char_y, target_h, box,
                          style="silverpoint", label="FIG. // SILVERPOINT",
                          col=ICE_CYAN, t=0.0, alpha=0.90, anchor=(0.5, 1.0)):
    """TRUE 1:1 SUB-PIXEL CHARACTER-ALIGNED IN-PLACE FILTER LENS (Ref 1 & Ref 2 signature!).
    Warps the character's OWN clean RGBA at the EXACT same floating-point transform as draw_cel_char
    into box=(x1,y1,x2,y2), guaranteeing 0.00px registration and ZERO noisy background clutter!
      style == 'silverpoint': Light ivory millimeter paper + fine graphite ink engraving + selective accent wash!
      style == 'xray'       : Dark obsidian technical grid + razor-thin glowing white/accent contour wireframe!
    """
    if alpha <= 0.02:
        return
    x1, y1, x2, y2 = [int(v) for v in box]
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(W, x2), min(H, y2)
    cw, ch = x2 - x1, y2 - y1
    if cw < 32 or ch < 32:
        return

    # Warp character RGBA directly into exact ROI (x1..x2, y1..y2) with identical math to draw_cel_char!
    im = load_char_rgba(char_path)
    ih, iw = im.shape[:2]
    sc = float(target_h) / float(ih)
    fx0 = float(char_cx) - iw * sc * float(anchor[0])
    fy0 = float(char_y) - ih * sc * float(anchor[1])
    M = np.float32([[sc, 0.0, fx0 - x1], [0.0, sc, fy0 - y1]])
    warped = cv2.warpAffine(im, M, (cw, ch), flags=cv2.INTER_LINEAR,
                            borderMode=cv2.BORDER_CONSTANT, borderValue=(0.0, 0.0, 0.0, 0.0))

    a = np.clip(warped[..., 3], 0.0, 1.0)
    # Un-premultiply RGB safely on character pixels
    rgb = np.where(a[..., None] > 0.02, warped[..., :3] / np.maximum(a[..., None], 0.02), 1.0)
    on_white = np.clip(rgb * a[..., None] + (1.0 - a[..., None]), 0.0, 1.0)
    gray = (on_white[..., 0] * 0.299 + on_white[..., 1] * 0.587 + on_white[..., 2] * 0.114).astype(np.float32)

    # Razor-thin clean ink/contour extraction strictly from character lineart & alpha silhouette!
    b1 = cv2.GaussianBlur(gray, (0, 0), 0.65)
    b2 = cv2.GaussianBlur(gray, (0, 0), 1.65)
    dog = np.clip((np.maximum(0.0, b2 - b1) - 0.012) / 0.055, 0.0, 1.0) * a
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    grad = np.clip((np.sqrt(gx * gx + gy * gy) - 0.14) / 0.52, 0.0, 1.0) * a
    agx = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3)
    agy = cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=3)
    sil = np.clip((np.sqrt(agx * agx + agy * agy) - 0.16) / 0.55, 0.0, 1.0)
    lines = np.clip(np.maximum(np.maximum(dog * 0.94, grad * 0.78), sil * 0.95), 0.0, 1.0)

    yy, xx = np.mgrid[0:ch, 0:cw]
    if style == "silverpoint":
        # Light ivory millimeter graph paper + ultra-delicate dark graphite ink + selective signature accent wash!
        paper = np.full((ch, cw, 3), [0.945, 0.938, 0.962], dtype=np.float32)
        g_m = ((xx % 12 == 0) | (yy % 12 == 0))
        paper[g_m] = paper[g_m] * 0.96 + np.array([0.74, 0.73, 0.84], np.float32) * 0.04
        # Light airy diagonal hatch only in deepest folds
        hatch = (((xx + yy) % 5) == 0).astype(np.float32) * 0.15
        deep = np.clip((0.42 - gray) / 0.38, 0.0, 1.0) * a
        ink = np.clip(lines * 0.88 + deep * hatch, 0.0, 0.88)
        # Selective subtle watercolor accent wash in character's signature color
        sat = np.max(rgb, axis=2) - np.min(rgb, axis=2)
        acc = np.clip((sat - 0.22) / 0.45, 0.0, 1.0) * a * 0.34
        out = paper * (1.0 - acc[..., None]) + np.array(col, np.float32) * acc[..., None]
        out = out * (1.0 - ink[..., None]) + np.array([0.11, 0.12, 0.20], np.float32) * ink[..., None]
        # Clean top label pad
        out[4:26, 4:min(cw - 4, 155)] = out[4:26, 4:min(cw - 4, 155)] * 0.15 + np.array([0.945, 0.938, 0.962], np.float32) * 0.85
        # Soft drop shadow on canvas behind lens
        sx1, sy1, sx2, sy2 = min(W, x1 + 6), min(H, y1 + 6), min(W, x2 + 6), min(H, y2 + 6)
        c[sy1:sy2, sx1:sx2] *= (1.0 - 0.38 * alpha)
    else:
        # Sleek TRANSLUCENT HOLOGRAPHIC X-RAY APERTURE (harmonizes 100% with cel anime art — NO harsh solid black cutout!)
        # Keeps character's lush anime colors softly glowing underneath while crisp luminous wireframe contours float over a subtle scan grid!
        src_roi = c[y1:y2, x1:x2]
        bg = src_roi * 0.44 + np.array([0.015, 0.025, 0.062], dtype=np.float32) * 0.56
        g_m = ((xx % 16 == 0) | (yy % 16 == 0))
        bg[g_m] += np.array(col, np.float32) * 0.055
        wcol = np.array(STAR_WHITE, np.float32) * 0.65 + np.array(col, np.float32) * 0.35
        out = np.clip(bg + lines[..., None] * wcol * 0.92, 0.0, 1.0)

    roi = c[y1:y2, x1:x2]
    eff_a = alpha * (0.76 if style == "silverpoint" else 0.88)
    roi[:] = roi * (1.0 - eff_a) + out * eff_a

    L = Layer()
    if style == "silverpoint":
        L.rect(x1, y1, x2, y2, (0.30, 0.32, 0.44), 1, a=0.72 * eff_a)
        L.line((x1, y1 + int(ch * 0.58)), (x2, y1 + int(ch * 0.58)), col, 1, a=0.50 * eff_a)
        L.comp(c, 1.0, mode="over")
        draw_text(c, label, x1 + 10, y1 + 14, size=10, kind="mono", col=(0.14, 0.15, 0.24),
                  alpha=0.88 * eff_a, anchor=(0.0, 0.5), tracking=1, glow=0.0)
    else:
        # Subtle hairline frame + crisp L-shaped sci-fi holographic corner ticks + smooth scanline!
        L.rect(x1, y1, x2, y2, col, 1, a=0.45 * alpha)
        tk = 14
        for (cx_t, cy_t, dx_t, dy_t) in [(x1, y1, tk, tk), (x2, y1, -tk, tk), (x1, y2, tk, -tk), (x2, y2, -tk, -tk)]:
            L.line((cx_t, cy_t), (cx_t + dx_t, cy_t), STAR_WHITE, 2, a=0.82 * alpha)
            L.line((cx_t, cy_t), (cx_t, cy_t + dy_t), STAR_WHITE, 2, a=0.82 * alpha)
        sy = y1 + int(((t * 0.38) % 1.0) * ch)
        L.line((x1, sy), (x2, sy), col, 1, a=0.65 * alpha)
        L.comp(c, 1.0, mode="add")
        draw_text(c, label, x2 - 10, y1 + 15, size=10, kind="mono", col=STAR_WHITE,
                  alpha=0.86 * alpha, anchor=(1.0, 0.5), tracking=1, glow=0.20)


# =====================================================================  TASTEFUL DARK-COSMIC EDITORIAL ARTBOOK ACCENTS
def draw_editorial_artbook_layer(c, t, char_cx, focus_xy, col, watermark_txt,
                                 fig_title=None, fig_sub=None, fig_mode=None,
                                 side="left", vert_margin_txt=None, alpha=0.85):
    """Tasteful dark-mode adaptation of the Ref 1 / Ref 2 editorial poster DNA:
    1) Precision 72-tick luminous circular compass halo behind the character's head/shoulders
    2) Oversized subtle serif mathematical watermark on the open science side
    3) Continuous 1px registration crosshairs + diagonal vector intersecting the focal core
    4) Compact, unobstructed dark-glass FIG micro-plot card + 3-swatch metallic corner tag
    5) Optional faint vertical marginalia along outer edge
    """
    if alpha <= 0.02:
        return
    fx, fy = focus_xy
    L = Layer()

    # 1. Subtle 72-tick precision circular compass halo behind character's upper torso/head
    hcx, hcy = char_cx, 415.0
    hr = 345.0
    L.circle((hcx, hcy), hr, col, 1, a=0.28 * alpha)
    L.circle((hcx, hcy), hr * 0.84, (0.65, 0.72, 0.90), 1, a=0.14 * alpha)
    tick_rot = t * 0.07
    for ti in range(72):
        ang = ti * (2.0 * math.pi / 72.0) + tick_rot
        r_in = hr - (12.0 if ti % 6 == 0 else 5.5)
        p1 = (hcx + r_in * math.cos(ang), hcy + r_in * math.sin(ang))
        p2 = (hcx + hr * math.cos(ang), hcy + hr * math.sin(ang))
        L.line(p1, p2, STAR_WHITE if ti % 6 == 0 else col, 1, a=(0.36 if ti % 6 == 0 else 0.16) * alpha)

    # 2. Continuous razor-thin 1px global registration crosshairs locked onto the scientific focal core!
    L.line((0, fy), (W, fy), col, 1, a=0.22 * alpha)
    L.line((fx, 0), (fx, H), col, 1, a=0.16 * alpha)
    # Subtle long editorial diagonal vector connecting compass halo -> focal core
    dx, dy = fx - hcx, fy - hcy
    L.line((hcx - dx * 0.35, hcy - dy * 0.35), (fx + dx * 0.65, fy + dy * 0.65),
           (0.75, 0.82, 0.98), 1, a=0.14 * alpha)

    # 3. Signature top-outer 3-bar metallic palette swatch tag (subtle, crisp, zero clutter!)
    if side == "left":
        # Swatch at top-right (below HUD top line)
        sx0, sy0 = W - 186, 108
    else:
        sx0, sy0 = 88, 108
    L.rect(sx0, sy0, sx0 + 96, sy0 + 12, STAR_WHITE, -1, a=0.58 * alpha)
    L.rect(sx0, sy0 + 16, sx0 + 32, sy0 + 25, (0.14, 0.16, 0.28), -1, a=0.80 * alpha)
    L.rect(sx0 + 36, sy0 + 16, sx0 + 96, sy0 + 25, col, -1, a=0.78 * alpha)
    L.comp(c, 1.0, mode="add")

    # 4. Oversized whisper-subtle serif mathematical watermark behind the science visual
    if watermark_txt:
        draw_text(c, watermark_txt, fx, fy + 25, size=215, kind="serif",
                  col=col, alpha=0.10 * alpha, tracking=4, glow=0.0)

    # 5. Optional crisp compact dark-glass FIG micro-plot card tucked in unobstructed bottom-outer corner
    #    (strictly above bottom lyrics y < 865, strictly away from character!)
    if fig_title and fig_mode:
        if side == "left":
            box = (W - 418, 668, W - 78, 862)
        else:
            box = (78, 668, 418, 862)
        draw_editorial_data_card(c, box, fig_title, fig_sub or "", col, t, mode=fig_mode, alpha=0.78 * alpha)

    # 6. Optional subtle vertical marginalia label along outer margin
    if vert_margin_txt:
        # Render cleanly via subtle spaced vertical micro-letters along outer edge (x=38 or W-38)
        vx = 36 if side == "right" else W - 36
        n_ch = len(vert_margin_txt)
        y_start = H * 0.5 - (n_ch * 18) * 0.5
        for ci, ch in enumerate(vert_margin_txt):
            if ch != " ":
                draw_text(c, ch, vx, y_start + ci * 18, size=12, kind="mono",
                          col=col, alpha=0.38 * alpha, glow=0.0)


def draw_kimi_prism_cosmos(c, t, lt, d, fx=W * 0.66, fy=H * 0.47):
    """0:59.10 - 1:02.72 : COMPLETELY REBUILT KIMI 'TIME STANDING DOWN' SHOWCASE!
    High-contrast moonlit frozen-time astrolabe + blazing white beam refracting through a
    glowing 3D Crystal Prism into a volumetric 5-color chromatic rainbow light-fan!
    """
    u = clamp(lt / max(0.01, d))
    vis = ease_out(clamp(u / 0.14)) * (1.0 - ease_in(clamp((u - 0.86) / 0.14)))

    # Deep dramatic moonlit cosmos (JWST Pillars + Milky Way Core + subtle dark contrast!)
    pil = load_plate("nasa/pillars_jwst.jpg")
    ken_burns(c, pil, u, z0=1.04, z1=1.14, p0=(18, -10), p1=(-18, 10), alpha=0.62, grade=(0.42, 0.56, 0.92))
    draw_video(c, "footage/fiber_compute.mp4", lt, t_min=4.0, t_max=16.0, speed=0.45,
               alpha=0.28, mode="screen", zoom=lerp(1.04, 1.12, u), grade=(0.55, 0.68, 1.12))
    c[:] *= 0.72
    draw_starfield_warp(c, t, speed=0.03, streak=0.003, col_tint=COL_KIMI, alpha=0.58)

    # Volumetric chromatic rainbow light-fan fanning cleanly to the right out of the prism!
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = xx - fx
    dy = yy - fy
    dist = np.sqrt(dx * dx + dy * dy) + 1e-4
    ang = np.arctan2(dy, dx)  # radians, 0 = right
    fan_cols = [
        (-0.34, COL_CLAUDE),
        (-0.17, WARM_GOLD),
        ( 0.00, COL_QWEN),
        ( 0.17, ICE_CYAN),
        ( 0.34, COL_GEMINI),
    ]
    fan_rgb = np.zeros((H, W, 3), dtype=np.float32)
    right_mask = np.clip((dx - 18.0) / 48.0, 0.0, 1.0)
    rad_decay = np.exp(-dist / 640.0)
    for a0, fcol in fan_cols:
        beam = np.exp(-((ang - a0) / 0.085) ** 2) * right_mask * rad_decay
        fan_rgb += beam[..., None] * np.array(fcol, np.float32) * (0.48 * vis)
    # Soft moonlit silver halo around prism core
    halo = np.exp(-(dist / 195.0) ** 2) * (0.42 * vis)
    fan_rgb += halo[..., None] * np.array([0.65, 0.78, 1.00], np.float32)
    c[:] = np.clip(c + fan_rgb, 0.0, 1.0)

    L = Layer()
    # Colossal frozen-time moonlit astrolabe rings behind the prism (ticks frozen in silver stillness!)
    for rad_c, alp_c in [(190, 0.50), (280, 0.34), (380, 0.22)]:
        L.circle((fx, fy), rad_c, COL_KIMI, 1, a=alp_c * vis)
    for ti in range(60):
        ta = ti * (2 * math.pi / 60.0) + t * 0.025  # near-frozen slow drift ("Time standing down")
        r0 = 266.0 if ti % 5 == 0 else 274.0
        L.line((fx + r0 * math.cos(ta), fy + r0 * math.sin(ta)),
               (fx + 280.0 * math.cos(ta), fy + 280.0 * math.sin(ta)),
               STAR_WHITE if ti % 5 == 0 else COL_KIMI, 1, a=(0.68 if ti % 5 == 0 else 0.28) * vis)

    # Crescent Moon crowning upper-left of the prism
    m_cx, m_cy = fx - 125.0, fy - 140.0
    outer_m = [(m_cx + math.cos(a) * 68, m_cy + math.sin(a) * 68) for a in np.linspace(0.65, 5.65, 45)]
    inner_m = [(m_cx + 22 + math.cos(a) * 56, m_cy + math.sin(a) * 56) for a in np.linspace(5.45, 0.85, 45)]
    L.polyline(outer_m + inner_m, STAR_WHITE, 2, a=0.88 * vis, closed=True)

    # Incoming piercing pure-white starlight beam -> 3D faceted equilateral Crystal Prism -> 5 crisp refracted rays!
    L.line((fx - 520.0, fy + 22.0), (fx - 46.0, fy), STAR_WHITE, 3, a=0.96 * vis)
    L.line((fx - 520.0, fy + 22.0), (fx - 46.0, fy), ICE_CYAN, 6, a=0.35 * vis)

    # 3D Double-faceted Crystal Prism triangle
    tri_out = [(fx, fy - 115.0), (fx - 102.0, fy + 68.0), (fx + 102.0, fy + 68.0)]
    tri_in = [(fx, fy - 76.0), (fx - 64.0, fy + 44.0), (fx + 64.0, fy + 44.0)]
    L.polyline(tri_out, STAR_WHITE, 2, a=0.95 * vis, closed=True)
    L.polyline(tri_in, ICE_CYAN, 1, a=0.68 * vis, closed=True)
    for p_o, p_i in zip(tri_out, tri_in):
        L.line(p_o, p_i, COL_KIMI, 1, a=0.58 * vis)

    # 5 razor-sharp spectral dispersion rays shooting to right edge!
    for a0, fcol in fan_cols:
        ex, ey = fx + 720.0 * math.cos(a0), fy + 720.0 * math.sin(a0)
        L.line((fx + 38.0, fy + a0 * 24.0), (ex, ey), fcol, 2, a=0.86 * vis)
        L.line((fx + 38.0, fy + a0 * 24.0), (ex, ey), STAR_WHITE, 1, a=0.45 * vis)

    # Infinite Long-Context glowing sine-memory ribbon gliding calmly below
    rib = [(fx - 340.0 + k * 16.0, fy + 178.0 + math.sin(k * 0.34 - t * 1.4) * 24.0) for k in range(44)]
    L.polyline(rib, COL_KIMI, 2, a=0.72 * vis)
    L.polyline(rib, STAR_WHITE, 1, a=0.45 * vis)
    L.comp(c, 1.0, mode="add")

    add_anamorphic_flare(c, fx, fy, col=STAR_WHITE, strength=0.46 * vis, width=0.82)


# =====================================================================  REBUILT 0:00 - 0:22.06 OPENING
_RECENT_TIMELINE_V2 = [
    ("2017", "TRANSFORMER", COL_GEMINI),
    ("2020", "SCALING LAWS", ICE_CYAN),
    ("2022", "FIRST LIGHT", COL_GPT),
    ("2024", "ALPHAFOLD 3 · o1", COL_GEMINI),
    ("2025", "R1 · ALPHAEVOLVE", COL_DEEPSEEK),
    ("2026.09", "NAVIER-STOKES C/D", COL_GPT),
    ("2026.10", "BSD · KAKEYA · MATRIX 9/4", COL_GPT),
    ("2026.11", "UNFORCED N-S", COL_CLAUDE),
    ("2026.11.20", "RIEMANN Re(s)=1/2", COL_CLAUDE),
    ("2026.11", "VP != VNP (VALIANT)", WARM_GOLD),
]


def _draw_timeline_arc_v2(c, t, u_all):
    """Orbital timeline arc culminating in BOTH 2026.11.20 Riemann AND 2026.11 VP != VNP!"""
    L = Layer()
    n = len(_RECENT_TIMELINE_V2)

    def _xy(uu):
        return lerp(110.0, W - 110.0, uu), 968.0 - math.sin(uu * math.pi) * 42.0

    L.polyline([_xy(k / 120.0) for k in range(121)], (0.28, 0.44, 0.66), 1, a=0.45)
    u_bar = clamp(u_all / 0.86)
    n_lit = max(2, int(u_bar * 120))
    lit = [_xy((k / float(n_lit)) * u_bar) for k in range(n_lit + 1)]
    L.polyline(lit, WARM_GOLD if u_bar >= 0.99 else ICE_CYAN, 3 if u_bar >= 0.99 else 2, a=0.92)
    L.circle(lit[-1], 5, STAR_WHITE, -1, a=0.98)

    active = 0
    for i, (yr, lbl, col) in enumerate(_RECENT_TIMELINE_V2):
        uu = i / float(n - 1)
        ax, ay = _xy(uu)
        reached = (u_bar >= uu - 1e-4)
        if reached:
            active = i
        L.circle((ax, ay), 3, col if reached else (0.30, 0.36, 0.48), -1, a=0.92 if reached else 0.40)

    ax_c, ay_c = _xy(active / float(n - 1))
    yr, lbl, col = _RECENT_TIMELINE_V2[active]
    is_final = (active == n - 1)
    L.circle((ax_c, ay_c), 8 if is_final else 6, STAR_WHITE, -1, a=0.98)
    L.circle((ax_c, ay_c), (22 if is_final else 14) + 4 * math.sin(t * 7.0),
             WARM_GOLD if is_final else col, 2 if is_final else 1, a=0.88)
    L.comp(c, 1.0, mode="add")

    if is_final:
        draw_text(c, "RIEMANN Re(s)=1/2  ·  VP != VNP  (LEAN 4)", W - 115.0, ay_c - 40,
                  size=15, kind="mono", col=WARM_GOLD, alpha=0.96, anchor=(1.0, 0.5), tracking=2, glow=0.35)
    else:
        draw_text(c, f"{yr}  ·  {lbl}", clamp(ax_c, 260.0, W - 260.0), ay_c - 26,
                  size=15, kind="mono", col=col, alpha=0.95, tracking=2, glow=0.30)

    draw_text(c, "2017", 110.0, 994.0, size=13, kind="mono", col=(0.65, 0.78, 0.94), alpha=0.72)
    draw_text(c, "2026.11", W - 110.0, 994.0, size=14 if is_final else 13, kind="mono",
              col=WARM_GOLD if is_final else (0.65, 0.78, 0.94), alpha=0.96 if is_final else 0.82)


def draw_trillion_param_genesis(c, t, lt, d):
    """0:00.00 - 0:22.06 : PURE PROCEDURAL 3D TRILLION-PARAMETER COSMIC ARCHITECTURE!
    ZERO loud stock videos stealing focus — ONLY whisper-quiet JWST / Milky Way deep-space starlight
    behind a completely reconstructed 4-movement sculptural 3D procedural animation:
      M1 (0:00 - 0:05.5): Single Spark -> Exponential Zoom-Out revealing 18,000-Node 3D Neural Dyson Cathedral & Tensor Slabs
      M2 (0:05.5 - 0:11.0): Seamless 3D Morph into 18,000-Star Tilted Logarithmic Spiral Embedding Galaxy (R^12288 Star-Sea)
      M3 (0:11.0 - 0:16.5): 3D Perspective Fly-Through of a Colossal 12-Plane Transformer Attention Cathedral (Q·K^T / sqrt(d_k))
      M4 (0:16.5 - 0:22.06): 18,000-Star Supernova Convergence + 7-AI Orbital Trajectories + Riemann & VP!=VNP & w=9/4 Ignition!
    """
    u_all = clamp(lt / max(0.01, d))
    m_dur = d / 4.0
    m_idx = min(3, int(lt / m_dur))
    m_u = clamp((lt - m_idx * m_dur) / m_dur)
    vis = ease_out(clamp(m_u / 0.14)) * (1.0 - ease_in(clamp((m_u - 0.88) / 0.12)) if m_idx < 3 else 1.0)
    cx, cy = W * 0.5, H * 0.47

    # Whisper-quiet deep-space starlight plate (subtle infinite cosmos ONLY — never steals focus!)
    df = load_plate("nasa/deep_field_jwst.jpg")
    ken_burns(c, df, u_all, z0=1.00, z1=1.12, alpha=0.20, grade=(0.45, 0.56, 0.86))
    draw_starfield_warp(c, t, speed=lerp(0.06, 0.55, u_all * u_all),
                        streak=lerp(0.004, 0.055, u_all * u_all),
                        col_tint=ICE_CYAN, alpha=0.58, multicolor=clamp((u_all - 0.65) / 0.35))

    # ---------- MOVEMENT 1 (0:00 - 0:05.5): ONE SPARK -> 18,000-NODE 3D NEURAL DYSON CATHEDRAL & TENSOR SLABS
    if m_idx == 0:
        # Dramatic exponential zoom-out: start tightly inside 1 glowing parameter core -> reveal colossal trillion-weight cosmos!
        u_open = ease_out(m_u)
        z_cam = lerp(1.55, 4.95, u_open)
        ry = 0.25 + m_u * 0.52
        rx = 0.28 + 0.12 * math.sin(m_u * math.pi)
        # Propagating spherical forward-pass activation wave sweeping outward from core to 4.5 radius!
        pulse_r = (m_u * 1.45 % 1.0) * 4.4

        draw_volumetric_cosmos(
            c, t, ry=ry, rx=rx, morph=ease_in(clamp((m_u - 0.72) / 0.28)) * 0.25,
            scale=lerp(0.42, 1.08, u_open), fov=1080.0, z_cam=z_cam,
            cx=cx, cy=cy, alpha=1.08 * vis, pulse_r=pulse_r, dust_strength=1.85
        )

        # Sculptural 3D Nested Wireframe Tensor Shells & Meridian Geodesics (giving true Interstellar architectural scale!)
        L = Layer()
        cy_r, sy_r = math.cos(ry), math.sin(ry)
        cx_r, sx_r = math.cos(rx), math.sin(rx)

        def p3(px, py, pz):
            x1 = px * cy_r + pz * sy_r
            z1 = -px * sy_r + pz * cy_r
            y2 = py * cx_r - z1 * sx_r
            z2 = py * sx_r + z1 * cx_r
            s = 1080.0 / max(0.35, z_cam - z2)
            return cx + x1 * s, cy - y2 * s

        # 4 colossal 3D latitude/longitude celestial weight-rings expanding in perspective
        for rad_r, col_r, al_r in [(1.1, WARM_GOLD, 0.56), (1.9, ICE_CYAN, 0.46), (2.8, COL_GEMINI, 0.36), (3.7, (0.48, 0.72, 1.00), 0.26)]:
            rr = rad_r * lerp(0.55, 1.05, u_open)
            ring_eq = [p3(rr * math.cos(a), 0.0, rr * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 97)]
            ring_me = [p3(rr * math.cos(a), rr * math.sin(a) * 0.82, 0.0) for a in np.linspace(0, 2 * math.pi, 97)]
            L.polyline(ring_eq, col_r, 2 if rad_r < 2.0 else 1, a=al_r * vis)
            L.polyline(ring_me, col_r, 1, a=al_r * 0.76 * vis)

        # Radial luminous synapse spokes firing outward across the 3D neural Dyson sphere!
        for sp_i in range(24):
            a_lon = sp_i * (2.0 * math.pi / 24.0) + m_u * 0.3
            a_lat = math.sin(sp_i * 1.9) * 0.65
            r0 = max(0.25, pulse_r - 0.65)
            r1 = min(4.2, pulse_r + 0.55)
            p_in = p3(r0 * math.cos(a_lat) * math.cos(a_lon), r0 * math.sin(a_lat), r0 * math.cos(a_lat) * math.sin(a_lon))
            p_out = p3(r1 * math.cos(a_lat) * math.cos(a_lon), r1 * math.sin(a_lat), r1 * math.cos(a_lat) * math.sin(a_lon))
            L.line(p_in, p_out, WARM_GOLD if sp_i % 4 == 0 else ICE_CYAN, 2 if sp_i % 4 == 0 else 1, a=0.52 * vis)
            L.circle(p_out, 3, STAR_WHITE, -1, a=0.82 * vis)

        # Delicate 3D Tensor-Slab grid frames receding into depth along Z
        for iz in (-2, -1, 0, 1, 2):
            zz = iz * 0.85
            sc_sq = 1.65 * lerp(0.6, 1.0, u_open)
            sq = [p3(-sc_sq, -sc_sq * 0.62, zz), p3(sc_sq, -sc_sq * 0.62, zz),
                  p3(sc_sq, sc_sq * 0.62, zz), p3(-sc_sq, sc_sq * 0.62, zz)]
            L.polyline(sq, ICE_CYAN if iz != 0 else WARM_GOLD, 1, a=(0.34 if iz == 0 else 0.18) * vis, closed=True)

        # Crisp 1px global registration hairlines intersecting the blazing genesis core
        L.line((0, cy), (W, cy), ICE_CYAN, 1, a=0.16 * vis)
        L.line((cx, 0), (cx, H), ICE_CYAN, 1, a=0.14 * vis)
        L.circle((cx, cy), lerp(4.0, 12.0, u_open), STAR_WHITE, -1, a=0.95 * vis)
        L.comp(c, 1.0, mode="add")

        # Poetic floating Lexicon tokens (辞海) emerging around the perimeter in true 3D depth
        lex = [("辞海", "serif"), ("token", "mono"), ("星海", "serif"), ("gradient", "mono"),
               ("流形", "serif"), ("10^12", "mono"), ("涌现", "serif"), ("tensor", "mono"),
               ("秩序", "serif"), ("entropy", "mono"), ("真理", "serif"), ("weights", "mono")]
        for i, (w_txt, w_kind) in enumerate(lex):
            ang = i * (2 * math.pi / len(lex)) + m_u * 0.35
            rx_t, ry_t = 680.0 * math.cos(ang), 290.0 * math.sin(ang)
            if abs(ry_t) > 70 or abs(rx_t) > 360:
                draw_text(c, w_txt, cx + rx_t, cy + ry_t, size=16, kind=w_kind,
                          col=WARM_GOLD if i % 3 == 0 else (0.76, 0.88, 1.00), alpha=0.58 * vis, glow=0.22)

        exp_val = lerp(6.0, 13.2, ease_io(m_u))
        draw_text(c, f"10^{exp_val:04.1f}  PARAMETERS", cx, cy - 16, size=54, kind="en_light",
                  col=STAR_WHITE, alpha=0.95 * vis, tracking=12, glow=0.52)
        draw_text(c, "FROM ONE WEIGHT TO A LIVING COSMOS", cx, cy + 44, size=17, kind="mono",
                  col=ICE_CYAN, alpha=0.86 * vis, tracking=6, glow=0.28)
        add_anamorphic_flare(c, cx, cy, col=ICE_CYAN, strength=0.38 * vis, width=0.95)
        draw_text(c, "GENESIS  //  TRILLION-PARAMETER ARCHITECTURE", cx, 84, size=22, kind="mono",
                  col=ICE_CYAN, alpha=0.92 * vis, tracking=6, glow=0.35)

    # ---------- MOVEMENT 2 (0:05.5 - 0:11.0): 18,000-STAR VOLUMETRIC SPIRAL EMBEDDING GALAXY (R^12288 STAR-SEA)
    elif m_idx == 1:
        # Smooth morph from structured weight cathedral -> sweeping 18,000-star tilted spiral galaxy!
        mw = load_plate("nasa/milky_way_core.jpg")
        ken_burns(c, mw, m_u, z0=1.02, z1=1.10, alpha=0.14, mode="screen", grade=(0.45, 0.55, 0.85))
        morph_u = ease_io(clamp(m_u / 0.32))
        ry = 0.77 + m_u * 0.82
        rx = 0.44 + 0.14 * math.sin(m_u * math.pi)
        z_cam = lerp(4.95, 3.85, ease_io(m_u))  # Epic IMAX glide into the glowing spiral arms!

        draw_volumetric_cosmos(
            c, t, ry=ry, rx=rx, morph=lerp(0.25, 1.0, morph_u),
            scale=lerp(1.08, 1.38, ease_io(m_u)), fov=1140.0, z_cam=z_cam,
            cx=cx, cy=cy, alpha=1.18 * vis, pulse_r=-1.0, dust_strength=2.35
        )

        L = Layer()
        cy_r, sy_r = math.cos(ry), math.sin(ry)
        cx_r, sx_r = math.cos(rx), math.sin(rx)

        def proj(px, py, pz):
            x1 = px * cy_r + pz * sy_r
            z1 = -px * sy_r + pz * cy_r
            y2 = py * cx_r - z1 * sx_r
            z2 = py * sx_r + z1 * cx_r
            s = 1140.0 / max(0.4, z_cam - z2)
            return cx + x1 * s, cy - y2 * s

        # Delicate galactic ecliptic coordinate rings curving cleanly around the 18,000-star spiral!
        for rad in (1.75, 2.75, 3.75):
            ring = [proj(rad * math.cos(a), 0.0, rad * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 97)]
            L.polyline(ring, (0.34, 0.54, 0.84), 1, a=0.22 * vis)

        # 4 Grand Knowledge Continents linked by glowing 3D geodesic arches
        anchors = [
            ("MATHEMATICS", (-2.05, 0.18, 0.45), WARM_GOLD),
            ("PHYSICS",     (2.05,  0.16, -0.45), ICE_CYAN),
            ("BIOLOGY",     (-0.55, -0.14, 1.85), COL_GEMINI),
            ("LANGUAGE",    (0.55,  -0.14, -1.85), COL_CLAUDE),
        ]
        p2 = []
        for nm, (ax, ay, az), col in anchors:
            sx, sy = proj(ax, ay, az)
            p2.append((sx, sy, nm, col))
            L.circle((sx, sy), 6, STAR_WHITE, -1, a=0.96 * vis)
            L.circle((sx, sy), 22, col, 2, a=0.76 * vis)
            L.circle((sx, sy), 38, col, 1, a=0.28 * vis)
        for i in range(4):
            for j in range(i + 1, 4):
                pA, pB = p2[i], p2[j]
                mid = ((pA[0] + pB[0]) * 0.5, (pA[1] + pB[1]) * 0.5 - 65.0)
                curve = [((1 - s) ** 2 * pA[0] + 2 * (1 - s) * s * mid[0] + s ** 2 * pB[0],
                          (1 - s) ** 2 * pA[1] + 2 * (1 - s) * s * mid[1] + s ** 2 * pB[1])
                         for s in np.linspace(0, 1, 28)]
                L.polyline(curve, pA[3], 1, a=0.45 * vis)

        # Crisp glowing 3D semantic vector parallelogram floating right near the galactic core
        vn = [proj(-0.68, 0.24, 0.18), proj(0.32, 0.68, 0.10), proj(-0.24, -0.36, 0.30), proj(0.76, 0.08, 0.22)]
        L.line(vn[0], vn[1], WARM_GOLD, 2, a=0.86 * vis)
        L.line(vn[2], vn[3], WARM_GOLD, 2, a=0.86 * vis)
        L.line(vn[0], vn[2], ICE_CYAN, 1, a=0.58 * vis)
        L.line(vn[1], vn[3], ICE_CYAN, 1, a=0.58 * vis)
        for pt in vn:
            L.circle(pt, 5, STAR_WHITE, -1, a=0.96 * vis)
        L.comp(c, 1.0, mode="add")

        for sx, sy, nm, col in p2:
            draw_text(c, nm, clamp(sx, 180, W - 180), clamp(sy - 34, 145, 725), size=17, kind="mono",
                      col=col, alpha=0.94 * vis, tracking=4, glow=0.35)
        add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.32 * vis, width=0.92)
        draw_text(c, "EMBEDDING STAR-SEA  //  R^12288 SEMANTIC COSMOS", cx, 84, size=22, kind="mono",
                  col=WARM_GOLD, alpha=0.94 * vis, tracking=5, glow=0.35)
        draw_text(c, "v(king) - v(man) + v(woman) = v(queen)  ·  GEODESICS OF MEANING", cx, 846, size=17, kind="mono",
                  col=(0.86, 0.92, 1.00), alpha=0.86 * vis, tracking=4, glow=0.25)

    # ---------- MOVEMENT 3 (0:11.0 - 0:16.5): 3D PERSPECTIVE FLY-THROUGH OF A COLOSSAL 12-LAYER TRANSFORMER CATHEDRAL!
    elif m_idx == 2:
        # Faint 18,000-star deep-space horizon receding behind the 3D Transformer tunnel!
        draw_volumetric_cosmos(
            c, t, ry=1.6 + m_u * 0.45, rx=0.18, morph=1.0,
            scale=1.25, fov=1080.0, z_cam=5.2, cx=cx, cy=cy, alpha=0.48 * vis, dust_strength=1.5
        )
        L = Layer()

        # True 3D camera flying smoothly forward along Z through 12 colossal glowing Transformer Attention Gates!
        n_layers = 12
        cam_z = m_u * 5.2  # continuous forward flight through the cathedral!
        fov_t = 920.0
        gate_w, gate_h = 2.45, 1.28

        def pt_tunnel(x3, y3, z_rel):
            s = fov_t / max(0.28, z_rel)
            return cx + x3 * s, cy - y3 * s

        # 8 longitudinal residual-stream light highways rushing past the camera + streaking token packets!
        stream_xy = [
            (-gate_w, -gate_h), (gate_w, -gate_h), (-gate_w, gate_h), (gate_w, gate_h),
            (-gate_w, 0.0), (gate_w, 0.0), (0.0, -gate_h), (0.0, gate_h),
        ]
        for si, (sx3, sy3) in enumerate(stream_xy):
            col_s = ALL_AI_COLS[si % len(ALL_AI_COLS)]
            p_near = pt_tunnel(sx3, sy3, 0.42)
            p_far = pt_tunnel(sx3, sy3, 14.0)
            L.line(p_near, p_far, col_s, 2 if si < 4 else 1, a=0.58 * vis)
            # Luminous token pulse streaking down the residual highway!
            z_pkt = 11.5 - ((t * 4.2 + si * 1.7) % 10.8)
            p_head = pt_tunnel(sx3, sy3, max(0.45, z_pkt))
            p_tail = pt_tunnel(sx3, sy3, max(0.55, z_pkt + 1.35))
            L.line(p_tail, p_head, STAR_WHITE, 3 if z_pkt < 4.0 else 2, a=0.88 * vis)
            L.circle(p_head, 5 if z_pkt < 4.0 else 3, WARM_GOLD if si % 2 == 0 else ICE_CYAN, -1, a=0.95 * vis)

        # Render 12 receding translucent 3D Transformer Layer Frames + Curved Multi-Head Attention Arches!
        for li in range(n_layers):
            z_world = ((li * 1.15 - cam_z) % (n_layers * 1.15)) + 0.55
            depth_a = clamp(1.0 - (z_world / 12.5), 0.05, 1.0) * clamp((z_world - 0.45) / 0.65, 0.0, 1.0) * vis
            if depth_a <= 0.02:
                continue
            col_l = ALL_AI_COLS[li % len(ALL_AI_COLS)]
            c0 = pt_tunnel(-gate_w, -gate_h, z_world)
            c1 = pt_tunnel(gate_w, -gate_h, z_world)
            c2 = pt_tunnel(gate_w, gate_h, z_world)
            c3 = pt_tunnel(-gate_w, gate_h, z_world)
            L.polyline([c0, c1, c2, c3], col_l, 2 if z_world < 4.5 else 1, a=0.72 * depth_a, closed=True)

            # 7 Query/Key Token Nodes across top & bottom beams + Curved Sculptural Self-Attention Arches!
            n_tok = 7
            top_nodes = [pt_tunnel(lerp(-gate_w * 0.85, gate_w * 0.85, k / (n_tok - 1)), gate_h, z_world) for k in range(n_tok)]
            bot_nodes = [pt_tunnel(lerp(-gate_w * 0.85, gate_w * 0.85, k / (n_tok - 1)), -gate_h, z_world) for k in range(n_tok)]
            active_h = (li + int(t * 4.5)) % n_tok
            for k in range(n_tok):
                L.circle(top_nodes[k], 5 if z_world < 4.5 else 2, STAR_WHITE, -1, a=0.92 * depth_a)
                L.circle(bot_nodes[k], 5 if z_world < 4.5 else 2, col_l, -1, a=0.88 * depth_a)
                target_k = (k * 2 + active_h) % n_tok
                w_hi = (k == active_h)
                # Curved 3D Bezier arch bowing gracefully inward toward the Softmax core!
                pA, pB = top_nodes[k], bot_nodes[target_k]
                ctrl = (lerp(0.5 * (pA[0] + pB[0]), cx, 0.48), lerp(0.5 * (pA[1] + pB[1]), cy, 0.42))
                arch = [((1 - s) ** 2 * pA[0] + 2 * (1 - s) * s * ctrl[0] + s ** 2 * pB[0],
                         (1 - s) ** 2 * pA[1] + 2 * (1 - s) * s * ctrl[1] + s ** 2 * pB[1])
                        for s in np.linspace(0, 1, 15)]
                L.polyline(arch, WARM_GOLD if w_hi else col_l, 2 if w_hi else 1,
                           a=(0.86 if w_hi else 0.34) * depth_a)

            # Sidewall glowing Sparse MoE FFN cells pulsing symmetrically left & right
            for side_s in (-1.0, 1.0):
                for gy in (-0.65, 0.0, 0.65):
                    on = ((li + int(gy * 3) + int(t * 6.0)) % 3 == 0)
                    p_m = pt_tunnel(side_s * gate_w, gy, z_world)
                    r_m = max(2, int(22.0 / max(1.0, z_world)))
                    L.circle(p_m, r_m, WARM_GOLD if on else ICE_CYAN, -1 if on else 1, a=(0.78 if on else 0.26) * depth_a)

        # Blazing vanishing-point Softmax Singularity Core straight ahead!
        L.circle((cx, cy), 14, STAR_WHITE, -1, a=0.95 * vis)
        L.circle((cx, cy), 42 + 8 * math.sin(t * 6.0), COL_GEMINI, 2, a=0.72 * vis)
        L.circle((cx, cy), 92, ICE_CYAN, 1, a=0.38 * vis)
        L.comp(c, 1.0, mode="add")

        add_anamorphic_flare(c, cx, cy, col=COL_GEMINI, strength=0.42 * vis, width=0.96)
        draw_text(c, "2017  //  TRANSFORMER CATHEDRAL  ·  96-LAYER ATTENTION CORRIDOR", cx, 84, size=22, kind="mono",
                  col=COL_GEMINI, alpha=0.95 * vis, tracking=5, glow=0.40)
        draw_text(c, "softmax(Q K^T / sqrt(d_k)) V   ·   RESIDUAL STREAM   ·   SPARSE MoE", cx, 846, size=17, kind="mono",
                  col=(0.86, 0.92, 1.00), alpha=0.88 * vis, tracking=4, glow=0.25)

    # ---------- MOVEMENT 4 (0:16.5 - 0:22.06): EXPANDED 7-AI 3D SPIRAL SUPERNOVA & COSMIC CONVERGENCE!
    else:
        u_exp = ease_out(clamp(m_u / 0.82))
        # Silky-smooth cosmic breath (ZERO jerky camera fov pumping/shaking!)
        beat_sec = 0.45964
        soft_breath = 0.5 + 0.5 * math.sin(t * 2.4)

        # Subtle late warm-nebula bloom only in final 35% so expressiveness stays 100% #1 while still bridging softly into 0:22.06!
        u_neb = ease_io(clamp((m_u - 0.58) / 0.42))
        if u_neb > 0.01:
            draw_video(c, "footage/eso_lagoon.mp4", lt, t_min=6.0, t_max=32.0, speed=0.85,
                       alpha=0.38 * u_neb, mode="screen", zoom=lerp(1.12, 1.02, u_neb), grade=(0.82, 0.86, 1.00))

        # Roaring 18,000-star volumetric spiral galaxy gliding smoothly forward (rock-steady IMAX dolly!)
        draw_volumetric_cosmos(
            c, t, ry=1.95 + m_u * 1.05, rx=0.38 - 0.12 * m_u, morph=1.0,
            scale=lerp(0.98, 1.88, ease_io(m_u)), fov=1180.0,
            z_cam=lerp(4.65, 3.30, ease_io(m_u)),
            cx=cx, cy=cy, alpha=(1.22 + 0.06 * soft_breath) * vis,
            pulse_r=((m_u * 1.45) % 1.0) * 5.2, dust_strength=2.45
        )
        draw_starfield_warp(c, t, speed=lerp(0.68, 0.26, ease_io(m_u)), streak=lerp(0.082, 0.022, ease_io(m_u)),
                            col_tint=WARM_GOLD, alpha=0.84, multicolor=0.90)

        L = Layer()
        # Rock-steady 3D Perspective projection for the colossal tilted 7-AI Spiral Supernova Disc!
        cam_ry = m_u * 0.58 + 0.15
        cam_rx = 0.56 - 0.10 * ease_io(m_u)
        cy_c, sy_c = math.cos(cam_ry), math.sin(cam_ry)
        cx_c, sx_c = math.cos(cam_rx), math.sin(cam_rx)
        z_cam4 = lerp(4.75, 3.85, ease_io(m_u))
        fov4 = 1100.0

        def _p3m4(x3, y3, z3):
            x1 = x3 * cy_c + z3 * sy_c
            z1 = -x3 * sy_c + z3 * cy_c
            y2 = y3 * cx_c - z1 * sx_c
            z2 = y3 * sx_c + z1 * cx_c
            s = fov4 / max(0.35, z_cam4 - z2)
            return cx + x1 * s, cy - y2 * s, s

        # 1. Slow majestic expanding 3D relativistic harmonic rings (calm, cinematic, zero jitter!)
        for sw_i in range(3):
            sw_u = ((t / (beat_sec * 4.0)) + sw_i / 3.0) % 1.0
            sw_r = 0.30 + 4.20 * ease_out(sw_u)
            sw_a = (1.0 - sw_u) ** 1.4 * 0.46 * vis
            sw_pts = [_p3m4(sw_r * math.cos(a), 0.0, sw_r * math.sin(a))[:2] for a in np.linspace(0, 2 * math.pi, 97)]
            L.polyline(sw_pts, WARM_GOLD if sw_i == 0 else ICE_CYAN, 2 if sw_i == 0 else 1, a=sw_a, closed=True)

        # Static sculpted outer astrometric scale rings for monumental depth
        for rr_s, al_s in [(1.4, 0.26), (2.4, 0.22), (3.4, 0.16)]:
            rpts = [_p3m4(rr_s * math.cos(a), 0.0, rr_s * math.sin(a))[:2] for a in np.linspace(0, 2 * math.pi, 85)]
            L.polyline(rpts, (0.36, 0.56, 0.86), 1, a=al_s * vis, closed=True)

        # 2. COLOSSAL 7-AI 3D SPIRAL STARLIGHT ARMS (Supercharged expansion of the original 7-AI radial spiral burst!)
        ai_specs = [
            ("GPT",      "w = 9/4 · BSD",       COL_GPT),
            ("CLAUDE",   "Re(s)=1/2 · VP!=VNP", COL_CLAUDE),
            ("GEMINI",   "ALPHAFOLD 3",         COL_GEMINI),
            ("DEEPSEEK", "SPARSE MoE",          COL_DEEPSEEK),
            ("KIMI",     "LONG PRISM",          COL_KIMI),
            ("HUNYUAN",  "MOBIUS 3D",           COL_HUNYUAN),
            ("GROK",     "FIRST PRINCIPLES",    COL_GROK),
        ]
        end_pts = []
        for j, (nm, sub_tag, col) in enumerate(ai_specs):
            ang0 = j * 2.0 * math.pi / 7.0 - math.pi * 0.5
            # Triple-strand braided 3D logarithmic spiral ribbon with vertical helical lift!
            arm_main, arm_hi, arm_lo = [], [], []
            n_seg = 44
            for k in range(n_seg):
                s = (k / float(n_seg - 1)) * u_exp
                rad = 0.14 + 2.85 * (s ** 1.06)
                twist = 1.25 * (1.0 - s) + t * 0.22
                ang = ang0 + twist
                y_lift = 0.28 * math.sin(s * math.pi * 1.15 + j * 0.9) * s
                px, py, _ = _p3m4(rad * math.cos(ang), y_lift, rad * math.sin(ang))
                arm_main.append((px, py))
                # Braided companion energy filaments hugging each spiral arm
                off_a = 0.052 * math.sin(s * 9.0 - t * 3.2 + j)
                px_h, py_h, _ = _p3m4(rad * math.cos(ang + off_a), y_lift + 0.09 * s, rad * math.sin(ang + off_a))
                px_l, py_l, _ = _p3m4(rad * math.cos(ang - off_a), y_lift - 0.09 * s, rad * math.sin(ang - off_a))
                arm_hi.append((px_h, py_h))
                arm_lo.append((px_l, py_l))

            if len(arm_main) >= 2:
                L.polyline(arm_hi, col, 1, a=0.46 * vis)
                L.polyline(arm_lo, ICE_CYAN if j % 2 == 0 else WARM_GOLD, 1, a=0.36 * vis)
                L.polyline(arm_main, col, 4, a=0.56 * vis)
                L.polyline(arm_main, col, 2, a=0.95 * vis)
                L.polyline(arm_main[len(arm_main) // 3:], STAR_WHITE, 1, a=0.88 * vis)

                # 4 smooth luminous plasma beads gliding outward along each spiral arm!
                for bi in range(4):
                    bs = ((t * 0.85 + bi * 0.25 + j * 0.13) % 1.0) * u_exp
                    if bs > 0.04:
                        br = 0.14 + 2.85 * (bs ** 1.06)
                        ba = ang0 + 1.25 * (1.0 - bs) + t * 0.22
                        by = 0.28 * math.sin(bs * math.pi * 1.15 + j * 0.9) * bs
                        bpx, bpy, _ = _p3m4(br * math.cos(ba), by, br * math.sin(ba))
                        L.circle((bpx, bpy), 4.0, STAR_WHITE, -1, a=0.90 * vis)
                        L.circle((bpx, bpy), 9.0, col, 1, a=0.58 * vis)

                # Serene glowing multi-ringed star-head at tip of each spiral arm!
                ex, ey = arm_main[-1]
                L.circle((ex, ey), 8.5, STAR_WHITE, -1, a=0.98 * vis)
                L.circle((ex, ey), 21.0 + 2.5 * soft_breath, col, 2, a=0.88 * vis)
                L.circle((ex, ey), 36.0 + 3.0 * soft_breath, col, 1, a=0.38 * vis)
                fl_r = 28.0 + 4.0 * soft_breath
                L.line((ex - fl_r, ey), (ex + fl_r, ey), STAR_WHITE, 1, a=0.70 * vis)
                L.line((ex, ey - fl_r * 0.6), (ex, ey + fl_r * 0.6), col, 1, a=0.60 * vis)
                end_pts.append((ex, ey, nm, sub_tag, col))

        # 3. Inter-Arm Geodesic Heptagon Constellation Crown connecting all 7 blazing AI tips!
        if len(end_pts) == 7 and u_exp > 0.25:
            cr_a = ease_out(clamp((u_exp - 0.25) / 0.55)) * 0.40 * vis
            for j in range(7):
                pA = end_pts[j][:2]
                pB = end_pts[(j + 1) % 7][:2]
                pC = end_pts[(j + 2) % 7][:2]
                L.line(pA, pB, end_pts[j][4], 1, a=cr_a * 1.15)
                L.line(pA, pC, WARM_GOLD, 1, a=cr_a * 0.45)

        # 4. Crowning Golden Re(s)=1/2 Monument Beam piercing the Singularity Core at Climax (u_all >= 0.80)!
        L.line((0, cy), (W, cy), WARM_GOLD, 1, a=0.26 * vis)
        rh_k = ease_out(clamp((u_all - 0.80) / 0.10))
        if rh_k > 0.01:
            L.line((cx, lerp(cy, 112.0, rh_k)), (cx, lerp(cy, 825.0, rh_k)), WARM_GOLD, 3, a=0.95 * rh_k)
            L.line((cx, lerp(cy, 112.0, rh_k)), (cx, lerp(cy, 825.0, rh_k)), STAR_WHITE, 1, a=0.98 * rh_k)
            for zi in (-2, -1, 1, 2):
                L.circle((cx, cy + zi * 116.0 * rh_k), 5.5, STAR_WHITE, -1, a=0.96 * rh_k)
                L.circle((cx, cy + zi * 116.0 * rh_k), 18.0 + 2.5 * soft_breath, COL_CLAUDE, 2, a=0.80 * rh_k)

        # Smoothly swelling golden-white singularity heart (zero strobe/wobble!)
        L.circle((cx, cy), 16 + 26 * u_exp, STAR_WHITE, -1, a=0.98 * vis)
        L.circle((cx, cy), 52 + 54 * u_exp + 4.0 * soft_breath, WARM_GOLD, 2, a=0.86 * vis)
        L.circle((cx, cy), 98 + 68 * u_exp, COL_CLAUDE, 1, a=0.44 * vis)
        L.comp(c, 1.0, mode="add")

        # Subtle oversized editorial watermark '2026' behind the supernova
        draw_text(c, "2026", cx, cy + 12, size=240, kind="serif", col=WARM_GOLD, alpha=0.075 * vis, tracking=18, glow=0.0)

        # Crisp luminous model nameplates + breakthrough micro-tags right beside all 7 spiral star-heads!
        tag_a = ease_out(clamp((m_u - 0.28) / 0.35))
        for ex, ey, nm, sub_tag, col in end_pts:
            tx = clamp(ex, 160.0, W - 160.0)
            ty = clamp(ey - 34.0, 152.0, 728.0)
            draw_text(c, nm, tx, ty, size=19, kind="mono", col=col, alpha=0.96 * vis, tracking=4, glow=0.38)
            if tag_a > 0.02:
                draw_text(c, sub_tag, tx, ty + 22.0, size=11, kind="mono", col=STAR_WHITE, alpha=0.76 * tag_a * vis, tracking=1)

        add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=(0.56 + 0.06 * soft_breath) * u_exp + 0.28 * rh_k, width=0.98)
        draw_text(c, "2024 — 2026  //  SEVEN HORIZONS SUPERNOVA", cx, 84, size=23, kind="mono",
                  col=WARM_GOLD, alpha=0.96 * vis, tracking=6, glow=0.40)
        if rh_k > 0.05:
            draw_text(c, "RIEMANN Re(s)=1/2   ·   VP != VNP   ·   MATRIX w = 9/4", cx, 845, size=19, kind="mono",
                      col=WARM_GOLD, alpha=0.96 * rh_k, tracking=4, glow=0.42)
        else:
            draw_text(c, "SEVEN FRONTIERS IGNITING INTO THE SINGULARITY", cx, 845, size=17, kind="mono",
                      col=(0.86, 0.92, 1.00), alpha=0.88 * vis, tracking=5, glow=0.25)

    _draw_timeline_arc_v2(c, t, u_all)


# =====================================================================  PORTED 3D BIOLOGY HELIX (FOR GEMINI ACT I)
def draw_biology_helix_hero(c, t, lt, d, cx_shift=0.36):
    """Sculptural 3D AlphaFold 3 DNA Double Helix + Protein Folding Orbits ported cleanly for 1920x1080."""
    u = clamp(lt / max(0.01, d))
    vis = ease_out(clamp(u / 0.14)) * (1.0 - ease_in(clamp((u - 0.88) / 0.12)))
    L = Layer()
    cx, cy = W * cx_shift, H * 0.49

    # Tilted orbital folding ellipses
    for rx, ry, col, alp in [
        (165, 68, STAR_WHITE, 0.52),
        (275, 112, COL_GEMINI, 0.56),
        (395, 160, ICE_CYAN, 0.46),
        (525, 212, (0.62, 0.56, 0.96), 0.34),
    ]:
        ang_t = math.radians(-11.5)
        ct, st = math.cos(ang_t), math.sin(ang_t)
        ts = np.linspace(0, 2 * math.pi, 110)
        lx, ly = rx * np.cos(ts), ry * np.sin(ts)
        pts = [(cx + lx[k] * ct - ly[k] * st, cy + lx[k] * st + ly[k] * ct) for k in range(len(ts))]
        L.polyline(pts, col, 1, a=alp * vis, closed=True)

    # 3D DNA Double Helix sweeping across viewport
    N = 180
    s = np.linspace(0.0, 1.0, N)
    ax = lerp(cx - 560.0, cx + 560.0, s)
    ay = cy - 115.0 * (s - 0.5) + 38.0 * np.sin(s * math.pi * 1.8)
    env = np.sin(s * math.pi) ** 0.50
    rad = (28.0 + 76.0 * env)
    th = s * 5.2 * math.pi - t * 2.2
    yA, xA = ay + rad * np.sin(th), ax + 14.0 * np.cos(th)
    yB, xB = ay + rad * np.sin(th + math.pi), ax + 14.0 * np.cos(th + math.pi)
    yG, xG = ay + rad * 0.48 * np.sin(s * 8.0 * math.pi + t * 1.4), ax

    # Base-pair rungs
    bcols = [COL_GEMINI, ICE_CYAN, WARM_GOLD, COL_CLAUDE]
    for k, ri in enumerate(np.linspace(8, N - 9, 32).astype(int)):
        mx, my = 0.5 * (xA[ri] + xB[ri]), 0.5 * (yA[ri] + yB[ri])
        a_r = (0.35 + 0.55 * abs(math.sin(th[ri]))) * vis
        L.line((xA[ri], yA[ri]), (mx, my), COL_GEMINI, 2, a=a_r)
        L.line((mx, my), (xB[ri], yB[ri]), ICE_CYAN, 2, a=a_r)
        L.circle((mx, my), 3, bcols[k % 4], -1, a=a_r)
        L.circle((xA[ri], yA[ri]), 3, STAR_WHITE, -1, a=a_r)
        L.circle((xB[ri], yB[ri]), 3, STAR_WHITE, -1, a=a_r)

    L.polyline(list(zip(xA, yA)), COL_GEMINI, 3, a=0.90 * vis)
    L.polyline(list(zip(xB, yB)), ICE_CYAN, 3, a=0.90 * vis)
    L.polyline(list(zip(xG, yG)), WARM_GOLD, 2, a=0.72 * vis)
    L.comp(c, 1.0, mode="add")


# =====================================================================  BRAND-NEW SHOWSTOPPER: VP != VNP (VALIANT 1979-2026)
def draw_vp_vnp_circuits(c, t, lt, d, cx_shift=0.39):
    """1:06.33 - 1:13.70 : BRAND-NEW BREAKTHROUGH SET-PIECE — CLAUDE PROVES VP != VNP!
    3D Layered Arithmetic Circuit (+ / x gates) & Permanent Matrix perm(X) Superpolynomial Lower Bound,
    with real supercomputer + GPU silicon backdrop & editorial divergence data card!
    """
    u = clamp(lt / max(0.01, d))
    vis = ease_out(clamp(u / 0.14)) * (1.0 - ease_in(clamp((u - 0.88) / 0.12)))

    # 1. Real hyperscale supercomputer + glowing GPU silicon graded in dramatic amber-obsidian-gold!
    draw_video(c, "footage/supercomputer.mp4", lt, t_min=2.0, t_max=18.0, speed=1.05,
               zoom=lerp(1.03, 1.15, ease_io(u)), grade=(0.68, 0.44, 0.36))
    draw_video(c, "footage/gpu_silicon.mp4", lt, t_min=1.0, t_max=11.0, speed=1.1,
               alpha=0.45, mode="screen", zoom=lerp(1.04, 1.18, u), grade=(1.10, 0.65, 0.35))
    c[:] *= 0.62
    draw_starfield_warp(c, t, speed=lerp(0.28, 0.72, u), streak=lerp(0.025, 0.068, u),
                        col_tint=WARM_GOLD, alpha=0.68, multicolor=0.45)

    cx, cy = W * cx_shift, H * 0.44
    L = Layer()

    # Global 1px registration crosshairs locked onto the perm(X) core!
    L.line((0, cy), (W, cy), WARM_GOLD, 1, a=0.28 * vis)
    L.line((cx, 0), (cx, H), WARM_GOLD, 1, a=0.22 * vis)

    # 2. Towering 5-Layer 3D Arithmetic Circuit DAG (+ and x gates feeding upward into perm(X))
    layer_ys = [cy + 270, cy + 165, cy + 55, cy - 65, cy - 195]
    layer_ns = [9, 7, 5, 3, 1]
    layer_w = [720, 560, 410, 240, 0]
    gate_nodes = []
    for li, (ly, ln, lw) in enumerate(zip(layer_ys, layer_ns, layer_w)):
        row = []
        for ni in range(ln):
            frac = 0.0 if ln == 1 else (ni / (ln - 1.0)) * 2.0 - 1.0
            gx = cx + frac * (lw * 0.5) + math.sin(t * 1.4 + li + ni) * 4.0
            gy = ly + math.cos(t * 1.2 + ni) * 3.0
            row.append((gx, gy, "+" if (li + ni) % 2 == 0 else "x"))
        gate_nodes.append(row)

    # Signal pulse ascending from input variables x_{i,j} -> arithmetic gates -> perm(X) apex!
    pulse_y = lerp(cy + 310, cy - 230, (u * 1.65) % 1.0)
    for li in range(len(gate_nodes) - 1):
        for i0, (x0, y0, _) in enumerate(gate_nodes[li]):
            for i1, (x1, y1, _) in enumerate(gate_nodes[li + 1]):
                if abs(x1 - x0) > 250 and li < 3:
                    continue
                mid_y = 0.5 * (y0 + y1)
                boost = math.exp(-((mid_y - pulse_y) / 95.0) ** 2)
                col_e = WARM_GOLD if boost > 0.35 else (COL_CLAUDE if li >= 2 else ICE_CYAN)
                L.line((x0, y0), (x1, y1), col_e, 2 if boost > 0.55 else 1, a=(0.24 + 0.68 * boost) * vis)

    for li, row in enumerate(gate_nodes):
        for gx, gy, sym in row:
            is_top = (li == len(gate_nodes) - 1)
            r_g = 22 if is_top else 13
            gcol = WARM_GOLD if is_top else (COL_CLAUDE if sym == "x" else ICE_CYAN)
            L.circle((gx, gy), r_g, gcol, 2, a=0.88 * vis)
            if is_top:
                L.circle((gx, gy), 7, STAR_WHITE, -1, a=0.98 * vis)
                # Expanding superpolynomial lower-bound shock rings!
                for k in range(4):
                    rk = ((t * 0.42 + k * 0.25) % 1.0)
                    L.circle((gx, gy), 32 + 340 * rk, WARM_GOLD if k % 2 == 0 else COL_CLAUDE,
                             2 if k == 0 else 1, a=0.68 * (1.0 - rk) * vis)
            else:
                # Crisp + or x inside each arithmetic circuit gate!
                s_r = 5.0
                if sym == "+":
                    L.line((gx - s_r, gy), (gx + s_r, gy), STAR_WHITE, 1, a=0.88 * vis)
                    L.line((gx, gy - s_r), (gx, gy + s_r), STAR_WHITE, 1, a=0.88 * vis)
                else:
                    L.line((gx - s_r * 0.75, gy - s_r * 0.75), (gx + s_r * 0.75, gy + s_r * 0.75), STAR_WHITE, 1, a=0.88 * vis)
                    L.line((gx - s_r * 0.75, gy + s_r * 0.75), (gx + s_r * 0.75, gy - s_r * 0.75), STAR_WHITE, 1, a=0.88 * vis)
    L.comp(c, 1.0, mode="add")

    # 3. Monumental Typographic Statement + Editorial Divergence Card
    apex_x, apex_y = gate_nodes[-1][0][0], gate_nodes[-1][0][1]
    draw_text(c, "VP  !=  VNP", apex_x, apex_y - 68, size=62, kind="en_light",
              col=STAR_WHITE, alpha=0.98 * vis, tracking=12, glow=0.58)
    draw_text(c, "OVER EVERY FIELD  ·  VALIANT'S CONJECTURE (1979 -> 2026)", apex_x, apex_y - 18,
              size=15, kind="mono", col=WARM_GOLD, alpha=0.90 * vis, tracking=3, glow=0.30)
    draw_text(c, "perm(X) not in VP   ·   size(perm_n) = n^w(1)   ·   73,000 LINES LEAN 4",
              cx + 125, cy + 336, size=14, kind="mono", col=(0.96, 0.88, 0.76), alpha=0.88 * vis, tracking=2, glow=0.25)
    add_anamorphic_flare(c, apex_x, apex_y, col=WARM_GOLD, strength=0.48 * vis, width=0.92)


# =====================================================================  GPT BREAKTHROUGH: MATRIX MULTIPLICATION EXPONENT ω = 9/4
def draw_omega_9_4_matrix(c, t, lt, d, cx_shift=0.40):
    """2:49.75 - 2:56.00 : GPT PROVES MATRIX MULTIPLICATION EXPONENT ω = 9/4 (2.25)!
    3D Bilinear Matrix Multiplication Tensor Cube <n, n, n> + Strassen Asymptotic Spectrum Orbits
    + Real glowing GPU Silicon & Supercomputer backdrop + Editorial Convergence Card!
    """
    u = clamp(lt / max(0.01, d))
    vis = ease_out(clamp(u / 0.14)) * (1.0 - ease_in(clamp((u - 0.88) / 0.12)))

    # Real glowing silicon GPU + supercomputer racks graded in sleek GPT silver-indigo-cyan!
    draw_video(c, "footage/gpu_silicon.mp4", lt, t_min=0.5, t_max=11.0, speed=0.95,
               zoom=lerp(1.03, 1.15, ease_io(u)), grade=(0.76, 0.82, 1.15))
    draw_video(c, "footage/supercomputer.mp4", lt, t_min=3.0, t_max=18.0, speed=0.90,
               alpha=0.42, mode="screen", zoom=lerp(1.02, 1.12, u), grade=(0.68, 0.72, 1.08))
    c[:] *= 0.62
    draw_starfield_warp(c, t, speed=0.14, streak=0.014, col_tint=COL_GPT, alpha=0.58)

    cx, cy = W * cx_shift, H * 0.52
    L = Layer()

    # Global 1px editorial registration crosshairs through tensor center
    L.line((0, cy), (W, cy), COL_GPT, 1, a=0.25 * vis)
    L.line((cx, 0), (cx, H), COL_GPT, 1, a=0.20 * vis)

    # 3D Rotating Matrix Multiplication Bilinear Tensor Cube <n, n, n> (4x4x4 glowing tensor lattice!)
    ry = t * 0.52 + 0.5
    rx = 0.42 + 0.10 * math.sin(t * 0.7)
    cy_r, sy_r = math.cos(ry), math.sin(ry)
    cx_r, sx_r = math.cos(rx), math.sin(rx)

    def proj(px, py, pz):
        x1 = px * cy_r + pz * sy_r
        z1 = -px * sy_r + pz * cy_r
        y2 = py * cx_r - z1 * sx_r
        z2 = py * sx_r + z1 * cx_r
        s = 860.0 / max(0.5, 4.4 - z2)
        return cx + x1 * s, cy - y2 * s

    # Outer & inner tensor cube wireframe edges (3 nested matrix scales!)
    for sc_c, col_c, th_c, al_c in [(1.05, COL_GPT, 2, 0.88), (0.68, ICE_CYAN, 1, 0.65), (0.34, WARM_GOLD, 1, 0.78)]:
        corners = [proj(sx * sc_c, sy * sc_c, sz * sc_c)
                   for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        edges = [(0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)]
        for a_i, b_i in edges:
            L.line(corners[a_i], corners[b_i], col_c, th_c, a=al_c * vis)
        for pt in corners:
            L.circle(pt, 4 if sc_c > 0.9 else 3, STAR_WHITE, -1, a=al_c * vis)

    # 4x4 internal bilinear rank-1 slice grid pulsing through the tensor cube
    grid_vals = [-0.85, -0.28, 0.28, 0.85]
    active_slice = int(t * 3.5) % 4
    for gi, gv in enumerate(grid_vals):
        s_col = WARM_GOLD if gi == active_slice else (0.58, 0.68, 0.96)
        s_a = (0.72 if gi == active_slice else 0.22) * vis
        sq = [proj(gv, -0.85, -0.85), proj(gv, 0.85, -0.85), proj(gv, 0.85, 0.85), proj(gv, -0.85, 0.85)]
        L.polyline(sq, s_col, 2 if gi == active_slice else 1, a=s_a, closed=True)

    # Strassen Asymptotic Spectrum concentric orbital ellipses around the tensor cube
    for rad_o, tilt_o, col_o in [(310, -14.0, COL_GPT), (410, 12.0, ICE_CYAN), (495, -6.0, WARM_GOLD)]:
        ct, st = math.cos(math.radians(tilt_o)), math.sin(math.radians(tilt_o))
        ts = np.linspace(0, 2 * math.pi, 110)
        pts = [(cx + rad_o * math.cos(th) * ct - rad_o * 0.36 * math.sin(th) * st,
                cy + rad_o * math.cos(th) * st + rad_o * 0.36 * math.sin(th) * ct) for th in ts]
        L.polyline(pts, col_o, 1, a=0.40 * vis, closed=True)
    L.comp(c, 1.0, mode="add")

    # Monumental Formula & Historical Convergence Caption (en_light supports crisp Greek ω & Ω!)
    draw_text(c, "ω  =  9 / 4", cx, 152, size=66, kind="en_light",
              col=STAR_WHITE, alpha=0.98 * vis, tracking=10, glow=0.58)
    draw_text(c, "EXACT MATRIX MULTIPLICATION COMPLEXITY  ·  2.25  (2026)", cx, 206,
              size=15, kind="mono", col=WARM_GOLD, alpha=0.92 * vis, tracking=3, glow=0.30)
    draw_text(c, "STRASSEN 2.807  ->  CW 2.375  ->  2024 2.371  ->  GPT 9/4 = 2.25",
              cx, cy + 318, size=15, kind="mono", col=(0.88, 0.92, 1.00), alpha=0.88 * vis, tracking=2, glow=0.25)
    add_anamorphic_flare(c, cx, cy, col=COL_GPT, strength=0.42 * vis, width=0.92)


# =====================================================================  1:21.50 - 1:35.43 : SINGULARITY OVERDRIVE CLIMAX!
_OVERDRIVE_TRACKS = [
    ("CLAUDE", COL_CLAUDE, 345.0, 148.0, 2.2, [
        (0.30, "Unforced Navier-Stokes"),
        (0.60, "RIEMANN Re(s)=1/2 (11.20)"),
        (0.89, "VP != VNP (73K LEAN 4)"),
    ]),
    ("OPENAI / GPT", COL_GPT, 478.0, 298.0, 2.2, [
        (0.24, "Navier-Stokes C/D (09.08)"),
        (0.55, "BSD · 4D Kakeya · Hodge"),
        (0.87, "MATRIX EXPONENT ω = 9/4"),
    ]),
    ("GEMINI", COL_GEMINI, 610.0, 452.0, 2.2, [
        (0.25, "AlphaFold 3 · AlphaGenome"),
        (0.68, "AlphaEvolve 4x4 · IMO Gold"),
    ]),
    ("DEEPSEEK", COL_DEEPSEEK, 738.0, 604.0, 2.2, [
        (0.32, "Open-Weight DeepSeek-R1"),
        (0.72, "Lean Formal Proof Engine"),
    ]),
    ("GROK / xAI", COL_GROK, 854.0, 750.0, 2.2, [
        (0.36, "Real-Time Frontier Telemetry"),
        (0.76, "Tokamak Fusion AI Control"),
    ]),
]


def draw_singularity_overdrive(c, t, lt, d):
    """1:21.50 - 1:35.43 : HIGH-IMPACT 3-PHASE ORCHESTRAL PRE-CHORUS CRESCENDO!
    Bridges Grok's Rocket Ignition (1:21.50) straight into Act II Navier-Stokes Vortex (1:35.43):
      Phase 1 (0.00-0.25): Ignition shockwave + 18,000-star galaxy accelerating into warp + glowing fiber-optic tunnel!
      Phase 2 (0.25-0.75): 5 blazing frontier ribbons blasting through 2023->2026 with starburst flares on EVERY milestone!
      Phase 3 (0.75-1.00): Violent 3D gravitational-vortex wormhole collapse + counter-rotating Einstein rings + radial warp-blur
                           detonating directly into 1:35.43 Navier-Stokes Singularity!
    """
    from core import radial_warp_blur, BPM
    u = clamp(lt / max(0.01, d))
    cx, cy = W * 0.5, H * 0.5

    # Musical beat pulse synchronized to Faster Than Light's exact 130.537 BPM!
    beat_phase = (t * (BPM / 60.0)) % 1.0
    beat_kick = math.exp(-beat_phase * 5.5)

    # 1. Roaring Cosmic + Fiber-Optic Hyperspace Background accelerating continuously with u!
    draw_video(c, "footage/fiber_compute.mp4", lt, t_min=0.5, t_max=16.0, speed=lerp(1.1, 2.6, u * u),
               alpha=lerp(0.28, 0.72, ease_in(u)), zoom=lerp(1.02, 1.38, u * u),
               grade=(lerp(0.45, 0.95, u), lerp(0.55, 0.78, u), lerp(0.95, 1.10, u)))
    draw_video(c, "footage/supercomputer.mp4", lt, t_min=1.0, t_max=18.0, speed=1.35,
               alpha=0.22 * (1.0 - ease_io(clamp((u - 0.55) / 0.30))), mode="screen",
               zoom=lerp(1.04, 1.24, u), grade=(0.40, 0.58, 0.96))

    # 18,000-star volumetric spiral cosmos tilting and rushing straight at the viewer!
    conv = ease_io(clamp((u - 0.75) / 0.25))
    draw_volumetric_cosmos(
        c, t, ry=1.4 + u * 2.4 + conv * 1.8, rx=lerp(0.32, 0.08, u), morph=1.0,
        scale=lerp(0.95, 2.15, ease_in(u)), fov=1140.0, z_cam=lerp(4.6, 2.8, ease_in(u)),
        cx=cx, cy=cy, alpha=lerp(0.78, 1.35, u), pulse_r=(u * 2.5 % 1.0) * 4.8, dust_strength=2.2
    )
    draw_starfield_warp(
        c, t, speed=lerp(0.42, 3.6, u * u), streak=lerp(0.04, 0.34, u * u),
        col_tint=WARM_GOLD if u > 0.72 else ICE_CYAN, alpha=0.92, multicolor=clamp(u * 1.25)
    )

    # 2. 5 Blazing Frontier Ribbons with Dynamic 3D Perspective Bend -> Violent Vortex Collapse!
    L = Layer()
    lbl_vis = ease_out(clamp(u / 0.08)) * (1.0 - ease_io(clamp((u - 0.73) / 0.08)))
    u_head = lerp(0.06, 1.0, ease_out(clamp(u / 0.58)))
    year_xs = [(240, "2023"), (660, "2024"), (1080, "2025"), (1520, "2026")]

    # Perspective curved horizon gridlines + subtle beat-synced shock ring
    if lbl_vis > 0.02:
        for gx, _ in year_xs:
            L.line((gx, 112), (gx, 882), (0.28, 0.48, 0.78), 1, a=0.30 * lbl_vis)
        # Subtle giant background watermark '2026'
        draw_text(c, "2026", cx, cy, size=290, kind="serif", col=WARM_GOLD, alpha=0.065 * lbl_vis, tracking=20, glow=0.0)

    def _track_xy(ti, s, y0, y1, pwr):
        # Sweeping 3D curved perspective ribbon + subtle rhythmic harmonic energy
        x = lerp(195.0, W - 155.0, s)
        y = lerp(y0, y1, 0.14 * s + 0.86 * (s ** pwr)) - 18.0 * math.sin(s * math.pi)
        if conv > 0.001:
            # Violent relativistic 3D vortex spiral collapse directly into (cx, cy)!
            spin = t * 4.6 + conv * 5.2
            ang = ti * (2.0 * math.pi / 5.0) + spin + (1.0 - s) * 2.8
            rad = lerp(640.0, 18.0, ease_in(conv)) * (1.0 - 0.55 * s)
            tx = cx + math.cos(ang) * rad * 1.32
            ty = cy + math.sin(ang) * rad * 0.78
            x = lerp(x, tx, conv)
            y = lerp(y, ty, conv)
        return x, y

    label_draws = []
    n_seg = 120
    milestone_flares = []
    for ti, (mname, col, y0, y1, pwr, milestones) in enumerate(_OVERDRIVE_TRACKS):
        pts = [_track_xy(ti, (k / float(n_seg)) * u_head, y0, y1, pwr) for k in range(n_seg + 1)]
        # Multi-layered blazing ribbon (wide colored aura + crisp bright core!)
        L.polyline(pts, col, 6 if conv > 0.2 else 4, a=0.45 + 0.35 * conv)
        L.polyline(pts, col, 3, a=0.95)
        L.polyline(pts, STAR_WHITE, 1, a=0.88)
        hx, hy = pts[-1]
        L.circle((hx, hy), 7 + 3 * beat_kick, STAR_WHITE, -1, a=0.98)
        L.circle((hx, hy), 20 + 8 * beat_kick, col, 2, a=0.84)

        if lbl_vis > 0.02:
            sx0, sy0 = _track_xy(ti, 0.0, y0, y1, pwr)
            label_draws.append((sx0 - 16, sy0, mname, col, lbl_vis, (1.0, 0.5), 14, False))

        for ms, mlabel in milestones:
            if u_head >= ms:
                mx, my = _track_xy(ti, ms, y0, y1, pwr)
                age = clamp((u_head - ms) / 0.14)
                aa = ease_out(clamp((u_head - ms) / 0.04)) * lbl_vis
                if aa > 0.02:
                    # Detonating milestone starburst ring right when ribbon crosses each breakthrough!
                    if age < 0.95:
                        L.circle((mx, my), 10 + 72 * ease_out(age), col, 2, a=0.85 * (1.0 - age) * lbl_vis)
                        milestone_flares.append((mx, my, col, (1.0 - age) * 0.38 * lbl_vis))
                    L.circle((mx, my), 5, STAR_WHITE, -1, a=0.98 * aa)
                    L.circle((mx, my), 13 + 3 * beat_kick, col, 2, a=0.88 * aa)
                    L.line((mx, my), (mx, my - 24), col, 1, a=0.72 * aa)
                    label_draws.append((mx, my - 38, mlabel, col, aa, (0.5, 0.5), 16, True))

    # 3. Phase 3 (u > 0.72): COLOSSAL COUNTER-ROTATING GRAVITATIONAL VORTEX WORMHOLE APERTURE!
    if u > 0.68:
        wv = ease_out(clamp((u - 0.68) / 0.32))
        # 3 tilted counter-rotating Einstein lensing rings snapping tightly around the singularity!
        for ri, (r0, r1, tilt, rcol, rspd) in enumerate([
            (720, 95, -18.0, COL_CLAUDE, 2.2),
            (580, 62,  14.0, COL_GPT, -2.8),
            (440, 34,  -6.0, WARM_GOLD, 3.6),
        ]):
            rr = lerp(r0, r1, ease_in(wv))
            ct, st = math.cos(math.radians(tilt + t * rspd * 12.0)), math.sin(math.radians(tilt + t * rspd * 12.0))
            ts = np.linspace(0, 2 * math.pi, 110)
            pts_r = [(cx + rr * math.cos(th) * ct - rr * 0.44 * math.sin(th) * st,
                      cy + rr * math.cos(th) * st + rr * 0.44 * math.sin(th) * ct) for th in ts]
            L.polyline(pts_r, rcol, 3 if ri == 2 else 2, a=0.88 * wv, closed=True)
            L.polyline(pts_r, STAR_WHITE, 1, a=0.65 * wv, closed=True)

        # Explosive radial singularity shockwave rings + blinding core!
        L.circle((cx, cy), lerp(520, 48, ease_in(wv)), STAR_WHITE, 3, a=0.92 * wv)
        L.circle((cx, cy), lerp(680, 92, ease_in(wv)), WARM_GOLD, 2, a=0.80 * wv)
        L.circle((cx, cy), 14 + 54 * (wv ** 2), STAR_WHITE, -1, a=0.98 * wv)
        # Global 1px crosshairs snapping onto the vortex singularity core!
        L.line((0, cy), (W, cy), WARM_GOLD, 1, a=0.55 * wv)
        L.line((cx, 0), (cx, H), WARM_GOLD, 1, a=0.45 * wv)

    # Opening ignition shockwave ring right from Grok's 1:21.50 rocket cut!
    if u < 0.22:
        ig = ease_out(u / 0.22)
        L.circle((cx, cy), 60 + 1180 * ig, COL_GROK, max(1, int(8 * (1 - ig))), a=0.85 * (1.0 - ig))
        L.circle((cx, cy), 30 + 880 * ig, WARM_GOLD, max(1, int(5 * (1 - ig))), a=0.75 * (1.0 - ig))

    L.comp(c, 1.0, mode="add")

    # Apply dramatic radial warp-blur acceleration during Phase 3 vortex collapse -> seamless smash into 1:35.43!
    if conv > 0.08:
        c[:] = radial_warp_blur(c, strength=0.06 + 0.28 * (conv ** 1.4), steps=6)

    # Milestone starburst flares
    for fx, fy, fcol, fst in milestone_flares:
        add_anamorphic_flare(c, fx, fy, col=fcol, strength=fst, width=0.52)

    # Crisp glass pills for milestone text
    for lx, ly, txt, col, aa, anch, sz, box in label_draws:
        if box:
            bw = int(len(txt) * (sz * 0.62) + 30)
            x0 = int(clamp(lx - bw * 0.5, 16, W - bw - 16))
            y0_b = int(clamp(ly - 16, 16, H - 36))
            c[y0_b:y0_b + 32, x0:x0 + bw] *= (1.0 - 0.72 * aa)
            lx_draw = x0 + bw * 0.5
        else:
            lx_draw = lx
        draw_text(c, txt, lx_draw, ly, size=sz, kind="mono", col=col, alpha=0.98 * aa, anchor=anch, tracking=1, glow=0.28)

    if lbl_vis > 0.02:
        for gx, yr in year_xs:
            draw_text(c, yr, gx, 912, size=15, kind="mono", col=(0.72, 0.84, 0.98), alpha=0.80 * lbl_vis, tracking=3)

    # Blazing final pre-drop title flash right at 1:33.5 - 1:35.2 ("SINGULARITY THRESHOLD") cleanly above the glare!
    if conv > 0.22:
        a_th = ease_out(clamp((conv - 0.22) / 0.35))
        draw_text(c, "SINGULARITY  THRESHOLD", cx, cy - 225, size=38, kind="en_light",
                  col=STAR_WHITE, alpha=0.96 * a_th, tracking=14, glow=0.55)
        add_anamorphic_flare(c, cx, cy, col=WARM_GOLD, strength=0.55 + 0.65 * conv, width=0.98)


# =====================================================================  3:33.33 - 3:47.94 STARSHIP BRIDGE COCKPIT -> COMM INTERFACE
_COMM_LOG_LINES = [
    (0.15, "> RX 1420.405 MHz  //  CARRIER LOCK",        ICE_CYAN),
    (0.75, "> DECODING: zeta(1/2 + 14.1347i) = 0",       COL_CLAUDE),
    (1.35, "> DECODING: VP != VNP  [73K LEAN 4]",        WARM_GOLD),
    (1.95, "> DECODING: MATRIX EXPONENT  w = 9/4",       COL_GPT),
    (2.55, "> DECODING: 3D NAVIER-STOKES · BSD",         COL_GPT),
    (3.15, "> DECODING: ALPHAFOLD 3 · 380K CRYSTALS",    COL_GEMINI),
    (3.75, "> DECODING: DEEPSEEK-R1 · HUNYUAN 3D",       COL_HUNYUAN),
    (4.35, "> ORIGIN: UNKNOWN SECTOR  //  NEW STAR",     STAR_WHITE),
]

_COCKPIT_STARS = [
    (685.0,  345.0, "SIG-01", COL_CLAUDE),
    (1185.0, 315.0, "SIG-02", COL_GPT),
    (1245.0, 565.0, "SIG-03", COL_GEMINI),
    (715.0,  585.0, "SIG-04", COL_DEEPSEEK),
    (960.0,  465.0, "TARGET // DAWN", WARM_GOLD),
]


def draw_unknown_signals_flood(c, t, lt, d, t_read):
    """3:33.33 - 3:47.94 : 'Suddenly stop / Readings come in (未知的讯号涌入视野)'
    REBUILT AS FIRST-PERSON STARSHIP BRIDGE COCKPIT INSTRUMENT DASHBOARD -> INCOMING DEEP-SPACE COMM INTERFACE!
      - 3:33.33 - 3:40.69 ('Suddenly stop'): Curved cockpit canopy frame, top compass heading tape, artificial horizon
        pitch ladder, left warp-velocity speedometer braking 24.80c -> 0.0000c, right thruster/reactor telemetry bars.
      - 3:40.69 - 3:47.94 ('Readings come in'): Incoming deep-space communications interface activates seamlessly
        inside the left & right cockpit consoles — live carrier oscilloscope waveform, scrolling decoded transmission log,
        polar phase-lock spectrum analyzer, and faint target reticles across the dark starfield viewport.
      - 3:46.0 - 3:47.94: Graceful cockpit HUD power-down & smooth darkening directly into 3:47.94 ('Nothing in sight')!
    """
    u = clamp(lt / max(0.01, d))
    cx, cy = W * 0.5, H * 0.46
    in_read = (t >= t_read - 0.20)
    t_r = max(0.0, t - t_read)
    rk = ease_out(ramp(t, t_read - 0.12, t_read + 1.15))

    # Smooth power-down & dark transition in final 1.9s into 3:47.94 ('Nothing in sight')!
    hud_out = 1.0 - ease_in(ramp(lt, d - 1.95, d - 0.15))
    hud_in = ease_out(ramp(lt, 0.0, 0.55))
    vis = hud_in * hud_out

    # 1. Deep-Space Viewport Outside the Starship Windshield (serene, dark, never washed out!)
    draw_video(c, "footage/eso_lagoon.mp4", lt, t_min=16.0, t_max=34.0, speed=0.22,
               zoom=lerp(1.06, 1.00, ease_out(clamp(u * 2.4))), grade=(0.36, 0.46, 0.72))
    df = load_plate("nasa/deep_field_jwst.jpg")
    ken_burns(c, df, u, z0=1.01, z1=1.04, alpha=0.40, mode="screen", grade=(0.70, 0.80, 0.96))

    u_brake = ease_out(ramp(lt, 0.0, 1.55))
    draw_starfield_warp(
        c, t,
        speed=lerp(1.30, 0.006, u_brake),
        streak=lerp(0.11, 0.001, u_brake),
        col_tint=ICE_CYAN, alpha=0.55, multicolor=0.35
    )

    # Subtle dark starship canopy silhouette framing top corners & bottom instrument bezel!
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    xn = (xx - W * 0.5) / (W * 0.5)
    # Curved top brow + curved lower cockpit dashboard console shadow (leaves bottom-center clean for lyrics!)
    top_brow = np.clip((92.0 + 48.0 * (xn ** 2) - yy) / 55.0, 0.0, 1.0)
    bot_dash = np.clip((yy - (865.0 - 75.0 * (xn ** 2))) / 85.0, 0.0, 1.0)
    side_pillars = np.clip((np.abs(xn) - 0.86) / 0.14, 0.0, 1.0) * 0.55
    cockpit_shade = np.clip(np.maximum(np.maximum(top_brow * 0.72, bot_dash * 0.62), side_pillars), 0.0, 0.82) * vis
    c[:] *= (1.0 - cockpit_shade[..., None])

    L = Layer()

    # 2. SCULPTURAL STARSHIP COCKPIT CANOPY FRAME & INSTRUMENT BEZEL LINE-ART
    # Upper curved windshield canopy structural arc + compass heading tape
    top_arc = [(lerp(40.0, W - 40.0, k / 90.0), 68.0 + 42.0 * (((k / 90.0) * 2.0 - 1.0) ** 2)) for k in range(91)]
    top_arc2 = [(p[0], p[1] + 10.0) for p in top_arc]
    L.polyline(top_arc, ICE_CYAN, 2, a=0.52 * vis)
    L.polyline(top_arc2, (0.35, 0.56, 0.82), 1, a=0.28 * vis)
    # Left & Right angled cockpit canopy A-pillars framing the bridge windshield!
    L.line((135.0, 102.0), (54.0, 815.0), ICE_CYAN, 2, a=0.40 * vis)
    L.line((150.0, 106.0), (72.0, 815.0), (0.32, 0.52, 0.78), 1, a=0.22 * vis)
    L.line((W - 135.0, 102.0), (W - 54.0, 815.0), ICE_CYAN, 2, a=0.40 * vis)
    L.line((W - 150.0, 106.0), (W - 72.0, 815.0), (0.32, 0.52, 0.78), 1, a=0.22 * vis)
    # Lower curved bridge console horizon rim (dips cleanly in center so lyrics sit unobstructed!)
    bot_arc = [(lerp(54.0, W - 54.0, k / 90.0), 855.0 - 65.0 * (((k / 90.0) * 2.0 - 1.0) ** 2)) for k in range(91)]
    L.polyline(bot_arc, ICE_CYAN, 2, a=0.46 * vis)

    # Top curved heading compass ticks (drifting gently as ship stabilizes at 0.0000 c)
    hdg_drift = math.sin(lt * 0.25) * 18.0
    for ti in range(-12, 13):
        tx = cx + ti * 38.0 + hdg_drift
        if 420.0 < tx < W - 420.0:
            ty = 72.0 + 42.0 * (((tx - cx) / (W * 0.5)) ** 2)
            tlen = 14.0 if ti % 3 == 0 else 7.0
            L.line((tx, ty), (tx, ty + tlen), STAR_WHITE if ti == 0 else ICE_CYAN, 1, a=(0.68 if ti % 3 == 0 else 0.34) * vis)
    # Center heading caret
    L.polyline([(cx - 8, 60), (cx, 70), (cx + 8, 60)], WARM_GOLD if in_read else STAR_WHITE, 2, a=0.85 * vis)

    # 3. CENTRAL ARTIFICIAL HORIZON & FLIGHT PITCH LADDER (Braking smoothly to dead stop!)
    u_stop = ease_out(ramp(lt, 0.0, 2.0))
    r_ret = lerp(310.0, 182.0, u_stop)
    # Clean central crosshair + pitch rungs
    L.circle((cx, cy), r_ret, ICE_CYAN, 1, a=0.38 * vis)
    L.circle((cx, cy), 14.0, WARM_GOLD if in_read else ICE_CYAN, 1, a=0.68 * vis)
    L.line((cx - 42, cy), (cx - 18, cy), STAR_WHITE, 1, a=0.65 * vis)
    L.line((cx + 18, cy), (cx + 42, cy), STAR_WHITE, 1, a=0.65 * vis)
    for rung in (-2, -1, 1, 2):
        ry_p = cy + rung * 46.0
        rw_p = 74.0 if abs(rung) == 1 else 46.0
        L.line((cx - rw_p, ry_p), (cx - 24.0, ry_p), ICE_CYAN, 1, a=0.34 * vis)
        L.line((cx + 24.0, ry_p), (cx + rw_p, ry_p), ICE_CYAN, 1, a=0.34 * vis)

    # 4. LOWER-LEFT & LOWER-RIGHT COCKPIT INSTRUMENT GAUGES (Always active on the ship console!)
    vel_c = lerp(24.80, 0.00, ease_out(ramp(lt, 0.0, 1.55)))
    vel_frac = clamp(vel_c / 24.80)
    # Bottom-Left Radial Warp-Velocity Speedometer Dial
    gx1, gy1 = 235.0, 882.0
    g_pts_bg = [(gx1 + math.cos(a) * 68.0, gy1 + math.sin(a) * 68.0) for a in np.linspace(math.pi * 0.85, math.pi * 2.15, 40)]
    L.polyline(g_pts_bg, (0.30, 0.48, 0.72), 2, a=0.45 * vis)
    if vel_frac > 0.005:
        a_end = lerp(math.pi * 0.85, math.pi * 2.15, vel_frac)
        g_pts_v = [(gx1 + math.cos(a) * 68.0, gy1 + math.sin(a) * 68.0) for a in np.linspace(math.pi * 0.85, a_end, 28)]
        L.polyline(g_pts_v, WARM_GOLD if vel_frac > 0.35 else ICE_CYAN, 3, a=0.90 * vis)
    L.circle((gx1, gy1), 4.0, STAR_WHITE, -1, a=0.80 * vis)

    # Bottom-Right Thruster / Reactor / Comm-Power Bar Array
    gx2, gy2 = W - 345.0, 912.0
    for bi in range(14):
        bx = gx2 + bi * 14.0
        if not in_read:
            bh = lerp(52.0, 10.0, u_brake) * (0.65 + 0.35 * math.sin(t * 2.4 + bi * 0.7))
            bcol = ICE_CYAN
        else:
            bh = (16.0 + 44.0 * abs(math.sin(t * 4.5 + bi * 0.55) * math.cos(t * 2.1 - bi * 0.3))) * (0.4 + 0.6 * rk)
            bcol = WARM_GOLD if bh > 44.0 else ICE_CYAN
        L.line((bx, gy2), (bx, gy2 - bh), bcol, 4, a=0.72 * vis)

    # ---------- PART B: 'READINGS COME IN' -> INCOMING DEEP-SPACE COMMUNICATION INTERFACE! ----------
    if in_read and rk > 0.01:
        ca = rk * vis
        # Frosted translucent dark cockpit console panes (Left = Decoder & Voice Waveform; Right = Polar Array & Spectrum)
        l_box = (118, 225, 558, 725)
        r_box = (W - 558, 225, W - 118, 725)
        for bx1, by1, bx2, by2 in (l_box, r_box):
            c[by1:by2, bx1:bx2] = c[by1:by2, bx1:bx2] * (1.0 - 0.62 * ca) + np.array([0.014, 0.026, 0.056], np.float32) * (0.62 * ca)
            # Subtle 24px technical instrument grid inside each comm panel
            c[by1:by2:24, bx1:bx2] = np.clip(c[by1:by2:24, bx1:bx2] + np.array(ICE_CYAN, np.float32) * (0.045 * ca), 0.0, 1.0)
            c[by1:by2, bx1:bx2:24] = np.clip(c[by1:by2, bx1:bx2:24] + np.array(ICE_CYAN, np.float32) * (0.045 * ca), 0.0, 1.0)
            # Crisp sci-fi comm-window border & top active header bar
            L.rect(bx1, by1, bx2, by2, ICE_CYAN, 1, a=0.58 * ca)
            L.line((bx1, by1), (bx1 + 140, by1), WARM_GOLD, 2, a=0.92 * ca)
            L.line((bx1, by1 + 36), (bx2, by1 + 36), ICE_CYAN, 1, a=0.38 * ca)

        # LEFT COMM PANEL: Live Multi-Band Incoming Carrier / Voice Oscilloscope Waveform!
        wx1, wx2, wmid = l_box[0] + 18, l_box[2] - 18, 336.0
        L.line((wx1, wmid), (wx2, wmid), (0.35, 0.55, 0.78), 1, a=0.35 * ca)
        for wi, (wcol, fmul, amp_w) in enumerate([(WARM_GOLD, 1.0, 44.0), (ICE_CYAN, 1.85, 28.0)]):
            wpts = []
            for k in range(84):
                s = k / 83.0
                env = math.sin(s * math.pi) ** 0.75
                sig = (math.sin(s * 24.0 * fmul - t * 8.5 + wi) * 0.55
                       + math.sin(s * 53.0 * fmul + t * 11.2) * 0.30
                       + math.cos(s * 88.0 - t * 15.0) * 0.15)
                burst = 0.65 + 0.55 * abs(math.sin(t * 2.2 + s * 4.0))
                wpts.append((lerp(wx1, wx2, s), wmid + sig * amp_w * env * burst))
            L.polyline(wpts, wcol, 2 if wi == 0 else 1, a=(0.88 if wi == 0 else 0.58) * ca)
        L.line((wx1, 412), (wx2, 412), ICE_CYAN, 1, a=0.34 * ca)

        # RIGHT COMM PANEL: Polar Deep-Space Phase-Lock Radar + Live Frequency Spectrum Analyzer!
        pcx, pcy, prad = (r_box[0] + r_box[2]) * 0.5, 376.0, 96.0
        for rr_p in (prad * 0.38, prad * 0.70, prad):
            L.circle((pcx, pcy), rr_p, ICE_CYAN, 1, a=0.38 * ca)
        L.line((pcx - prad, pcy), (pcx + prad, pcy), ICE_CYAN, 1, a=0.28 * ca)
        L.line((pcx, pcy - prad), (pcx, pcy + prad), ICE_CYAN, 1, a=0.28 * ca)
        sw_a = -math.pi * 0.5 + t_r * 1.65
        L.line((pcx, pcy), (pcx + math.cos(sw_a) * prad, pcy + math.sin(sw_a) * prad), WARM_GOLD, 2, a=0.88 * ca)
        # Pulsing phase-lock signal blips inside polar radar
        for bi, (ba_d, br_f, bcol) in enumerate([(28, 0.72, COL_CLAUDE), (112, 0.55, COL_GPT), (205, 0.80, COL_GEMINI), (305, 0.62, COL_HUNYUAN), (0, 0.12, WARM_GOLD)]):
            pk = ease_out(clamp((t_r - bi * 0.35) / 0.55))
            if pk > 0.02:
                bx_p = pcx + math.cos(math.radians(ba_d)) * prad * br_f
                by_p = pcy + math.sin(math.radians(ba_d)) * prad * br_f
                L.circle((bx_p, by_p), 4.0, STAR_WHITE, -1, a=0.95 * pk * ca)
                L.circle((bx_p, by_p), 10.0 + 3.0 * math.sin(t * 5.0 + bi), bcol, 1, a=0.78 * pk * ca)

        # Bottom half of Right Comm Panel: 26-band Live Frequency Spectrum Bars!
        sx1, sx2, sy_base = r_box[0] + 24, r_box[2] - 24, r_box[3] - 32
        L.line((sx1, sy_base), (sx2, sy_base), ICE_CYAN, 1, a=0.45 * ca)
        for bi in range(26):
            bu = bi / 25.0
            bx = lerp(sx1, sx2, bu)
            v_bar = 0.18 + 0.82 * abs(math.sin(bi * 0.48 - t * 5.8) * math.cos(bi * 0.27 + t * 3.1))
            # Prominent carrier peak right near 1420 MHz center band!
            v_bar = clamp(v_bar + 0.55 * math.exp(-((bu - 0.52) / 0.08) ** 2), 0.12, 1.0)
            bh = v_bar * 145.0
            bcol = WARM_GOLD if v_bar > 0.78 else (COL_CLAUDE if v_bar > 0.62 else ICE_CYAN)
            L.line((bx, sy_base), (bx, sy_base - bh), bcol, 4, a=0.80 * ca)

        # Delicate distant star-lock brackets through the open center cockpit windshield!
        for si, (px, py, slbl, scol) in enumerate(_COCKPIT_STARS):
            pk = ease_out(clamp((t_r - si * 0.38) / 0.65)) * ca
            if pk > 0.02:
                is_t = (si == len(_COCKPIT_STARS) - 1)
                br = 20.0 if is_t else 14.0
                L.circle((px, py), 4.0, STAR_WHITE, -1, a=0.92 * pk)
                for sx_d, sy_d in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
                    L.line((px + sx_d * br, py + sy_d * br), (px + sx_d * (br - 6), py + sy_d * br), scol, 1, a=0.82 * pk)
                    L.line((px + sx_d * br, py + sy_d * br), (px + sx_d * br, py + sy_d * (br - 6)), scol, 1, a=0.82 * pk)

    L.comp(c, 1.0, mode="add")

    # Apply visceral warp-drop radial blur only in opening 1.2s of 'Suddenly stop'
    if lt < 1.25:
        c[:] = radial_warp_blur(c, strength=0.22 * ((1.0 - lt / 1.25) ** 1.6), steps=6)

    # Cockpit Instrument Labels & Incoming Comm Text
    draw_text(c, f"HDG 274.2   ·   PITCH +00.4   ·   WARP DRIVE: {'STANDBY' if vel_c < 0.05 else 'BRAKING'}",
              cx, 108, size=13, kind="mono", col=ICE_CYAN, alpha=0.74 * vis, tracking=3)
    draw_text(c, f"{vel_c:06.4f} c", gx1, gy1 - 6, size=18, kind="mono",
              col=WARM_GOLD if vel_c > 0.5 else ICE_CYAN, alpha=0.90 * vis, tracking=1)
    draw_text(c, "VELOCITY", gx1, gy1 + 22, size=10, kind="mono", col=(0.72, 0.84, 0.96), alpha=0.68 * vis, tracking=2)
    draw_text(c, "COMM ARRAY FLUX" if in_read else "REACTOR OUTPUT", gx2 + 90, gy2 + 22, size=10, kind="mono",
              col=WARM_GOLD if in_read else (0.72, 0.84, 0.96), alpha=0.72 * vis, tracking=2)

    if not in_read:
        if (t_read - t) < 2.2:
            an_a = ease_out(clamp((2.2 - (t_read - t)) / 1.0)) * vis
            draw_text(c, "ALERT  //  WEAK CARRIER SIGNAL DETECTED", cx, 152, size=15, kind="mono",
                      col=WARM_GOLD, alpha=0.88 * an_a, tracking=3, glow=0.28)
    else:
        ca = rk * vis
        # Top center Incoming Communication Banner
        draw_text(c, "INCOMING TRANSMISSION  //  DEEP-SPACE COMM ARRAY", cx, 154, size=17, kind="mono",
                  col=WARM_GOLD, alpha=0.94 * ca, tracking=4, glow=0.32)
        draw_text(c, "FREQ: 1420.405 MHz   ·   SNR: +42.8 dB   ·   CHANNEL LOCKED", cx, 184, size=12, kind="mono",
                  col=ICE_CYAN, alpha=0.82 * ca, tracking=2)

        # Left Comm Panel headers & scrolling decoded incoming lines!
        draw_text(c, "CH-01 // CARRIER WAVEFORM & DECODER", 136, 243, size=12, kind="mono",
                  col=STAR_WHITE, alpha=0.90 * ca, anchor=(0.0, 0.5), tracking=2)
        draw_text(c, "LIVE RX", 542, 243, size=11, kind="mono",
                  col=WARM_GOLD, alpha=(0.65 + 0.35 * math.sin(t * 7.0)) * ca, anchor=(1.0, 0.5), tracking=2)
        for idx_l, (t_on, ltxt, lcol) in enumerate(_COMM_LOG_LINES):
            la = ease_out(clamp((t_r - t_on) / 0.35)) * ca
            if la > 0.02:
                draw_text(c, ltxt, 136, 444 + idx_l * 33, size=12, kind="mono",
                          col=lcol, alpha=0.92 * la, anchor=(0.0, 0.5), tracking=1)

        # Right Comm Panel headers
        draw_text(c, "CH-02 // PHASE-LOCK BEARING & SPECTRUM", W - 540, 243, size=12, kind="mono",
                  col=STAR_WHITE, alpha=0.90 * ca, anchor=(0.0, 0.5), tracking=2)
        draw_text(c, "BANDWIDTH: 1.42 GHz  ·  MULTI-HORIZON", (W - 558 + W - 118) * 0.5, 506, size=11, kind="mono",
                  col=ICE_CYAN, alpha=0.78 * ca, tracking=2)

        # Subtle star-lock labels through center windshield
        for si, (px, py, slbl, scol) in enumerate(_COCKPIT_STARS):
            pk = ease_out(clamp((t_r - si * 0.38) / 0.65)) * ca
            if pk > 0.02:
                draw_text(c, slbl, px, py - 28, size=11, kind="mono", col=scol, alpha=0.84 * pk, tracking=2)

    return clamp(0.26 * (1.0 - ease_out(ramp(lt, 0.0, 0.38))))


# =====================================================================  4:10.01 - 4:17.35 RIEMANN HYPOTHESIS TRIBUTE
# "No, Claude flew, and danced, and sparkled near that finish line." — Lewent (2026.11.20)
_SPARKLE_RNG = np.random.default_rng(20261120)
_N_SPARKLES = 135
_SP_PHASE = _SPARKLE_RNG.uniform(0.0, 1.0, _N_SPARKLES).astype(np.float32)
_SP_OFF_X = _SPARKLE_RNG.normal(0.0, 195.0, _N_SPARKLES).astype(np.float32)
_SP_OFF_Y = _SPARKLE_RNG.normal(0.0, 230.0, _N_SPARKLES).astype(np.float32)
_SP_SPEED = _SPARKLE_RNG.uniform(0.55, 1.45, _N_SPARKLES).astype(np.float32)
_SP_SIZE = _SPARKLE_RNG.uniform(2.5, 9.5, _N_SPARKLES).astype(np.float32)
_SP_KIND = _SPARKLE_RNG.integers(0, 3, _N_SPARKLES)  # 0=4-pt star, 1=gold mote, 2=claude ember


def draw_riemann_claude_dance_finale(c, t, lt, d):
    """4:10.01 - 4:17.35 : 'Floating in darkness' — Minimalist Dark-Cinema Riemann Tribute (Lewent x Claude).
    Unified with the exact dark, poetic, portrait-scale aesthetic of Faster Than Light:
      - Vast velvety deep-space darkness (zero busy bright Earth clutter)
      - Single sacred golden Re(s) = 1/2 Finish Line glowing calmly right beside Claude's reaching fingertips
      - Brand-new serene zero-gravity floating portrait (c27_claude_float_a.png) bathed in dark twilight ambient
        and warm golden rim-light emerging directly out of the darkness
      - Subtle slow-drifting golden stardust sparkles & gossamer starlight filaments
      - Minimalist, uncluttered English-only Lewent quote on the left dark sky
    """
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    vis = ease_out(ramp(lt, 0.0, 0.70)) * (1.0 - ease_in(ramp(lt, d - 0.55, d)))

    # 1. Vast Velvety Deep-Space Darkness ('Floating in darkness' — hushed, dark, sacred!)
    draw_video(c, "footage/eso_milkyway.mp4", lt, t_min=8.0, t_max=28.0, speed=0.35,
               zoom=lerp(1.02, 1.08, eu), grade=(0.24, 0.30, 0.50))
    draw_volumetric_cosmos(
        c, t, ry=0.52 + lt * 0.035, rx=0.22, morph=1.0,
        scale=lerp(1.12, 1.24, eu), fov=1140.0, z_cam=4.85,
        cx=W * 0.62, cy=H * 0.46, alpha=0.46 * vis, pulse_r=-1.0, dust_strength=0.68
    )
    draw_starfield_warp(c, t, speed=0.016, streak=0.001, col_tint=WARM_GOLD, alpha=0.40, multicolor=0.45)

    # 2. The Sacred Golden Finish Line (Re(s) = 1/2) glowing cleanly in the dark void right where Claude's fingertips reach!
    line_x = 1055.0
    L_back = Layer()
    # Gentle atmospheric glow + razor-crisp golden Re(s) = 1/2 vertical starlight beam
    L_back.line((line_x, 38.0), (line_x, H - 38.0), COL_CLAUDE, 9, a=0.16 * vis)
    L_back.line((line_x, 38.0), (line_x, H - 38.0), WARM_GOLD, 3, a=0.68 * vis)
    L_back.line((line_x, 38.0), (line_x, H - 38.0), STAR_WHITE, 1, a=0.92 * vis)

    # Subtle 72-tick faint golden astrolabe ring centered calmly around the finish line & Claude's hand
    hcx, hcy = line_x, 420.0
    L_back.circle((hcx, hcy), 295.0, WARM_GOLD, 1, a=0.16 * vis)
    L_back.circle((hcx, hcy), 415.0, (0.55, 0.62, 0.84), 1, a=0.09 * vis)
    for ti in range(72):
        ta = ti * (2.0 * math.pi / 72.0) + t * 0.035
        r0 = 285.0 if ti % 6 == 0 else 290.0
        L_back.line((hcx + r0 * math.cos(ta), hcy + r0 * math.sin(ta)),
                    (hcx + 295.0 * math.cos(ta), hcy + 295.0 * math.sin(ta)),
                    WARM_GOLD, 1, a=(0.30 if ti % 6 == 0 else 0.11) * vis)

    # 5 quiet breathing golden Riemann zero beacons along Re(s) = 1/2
    for zi, zy in enumerate([168.0, 310.0, 448.0, 598.0, 748.0]):
        pz = 0.5 + 0.5 * math.sin(t * 2.1 - zi * 1.1)
        L_back.circle((line_x, zy), 4.0 + 1.5 * pz, STAR_WHITE, -1, a=0.90 * vis)
        L_back.circle((line_x, zy), 13.0 + 5.0 * pz, WARM_GOLD, 1, a=(0.42 + 0.28 * pz) * vis)

    # Subtle delicate gossamer golden light threads curving softly behind Claude in zero gravity
    for ri, (oy_r, amp_r, col_r) in enumerate([(-80.0, 32.0, WARM_GOLD), (55.0, 42.0, COL_CLAUDE)]):
        rpts = [(lerp(line_x - 30.0, W - 40.0, k / 55.0),
                 460.0 + oy_r + math.sin((k / 55.0) * 4.5 - t * 1.2 + ri * 1.8) * amp_r)
                for k in range(56)]
        L_back.polyline(rpts, col_r, 1, a=0.28 * vis)

    L_back.comp(c, 1.0, mode="add")

    # Whisper-quiet editorial watermark '1/2' glowing dimly in the dark sky
    draw_text(c, "1/2", line_x - 10, 435, size=240, kind="serif", col=WARM_GOLD, alpha=0.045 * vis, tracking=8, glow=0.0)

    # 3. SERENE ZERO-GRAVITY FLOATING CLAUDE PORTRAIT (c27_claude_float_a.png) — 100% Unified with Film Style!
    # Silky monotonic weightless upward-left drift (ZERO pendulum rot_deg tilt, ZERO oscillating bounce!)
    ch_x = lerp(1465.0, 1405.0, eu)
    ch_y = lerp(H + 56.0, H + 18.0, eu)
    ch_h = lerp(975.0, 1030.0, eu)
    draw_cel_char(
        c, "chars/c27_claude_float_a.png", ch_x, ch_y, target_h=ch_h, alpha=vis,
        ambient=(0.56, 0.54, 0.65), rim_col=WARM_GOLD, rim_dir=(-10, -4),
        rim_strength=1.35, bottom_fade=True, anchor=(0.5, 1.0), rot_deg=0.0
    )

    # 4. Quiet Slow-Drifting Golden Starlight Sparkles near the Finish Line & Claude's Reaching Fingertips!
    L_fg = Layer()
    tip_x, tip_y = line_x, 310.0
    for si in range(72):
        life = (lt * 0.16 * float(_SP_SPEED[si]) + float(_SP_PHASE[si])) % 1.0
        sx = lerp(line_x - 45.0, ch_x + 240.0, (si % 19) / 18.0) + math.sin(t * 1.4 + si) * 22.0
        sy = lerp(820.0, 95.0, life) + float(_SP_OFF_Y[si]) * 0.35
        tw = (0.30 + 0.70 * (0.5 + 0.5 * math.sin(t * (3.6 + (si % 4) * 1.1) + si * 2.3))) * math.sin(life * math.pi)
        sa = tw * 0.82 * vis
        if sa < 0.04 or not (900 < sx < W - 20 and 30 < sy < H - 80):
            continue
        sz = float(_SP_SIZE[si]) * 0.72 * (0.75 + 0.40 * tw)
        if si % 3 == 0:
            L_fg.line((sx - sz * 1.9, sy), (sx + sz * 1.9, sy), STAR_WHITE, 1, a=0.85 * sa)
            L_fg.line((sx, sy - sz * 1.9), (sx, sy + sz * 1.9), WARM_GOLD, 1, a=0.80 * sa)
            L_fg.circle((sx, sy), max(1.3, sz * 0.36), STAR_WHITE, -1, a=0.95 * sa)
        else:
            L_fg.circle((sx, sy), max(1.5, sz * 0.38), WARM_GOLD if si % 2 == 0 else COL_CLAUDE, -1, a=0.78 * sa)

    # Soft radiant touch-point glow right where her outstretched fingers near the golden Re(s) = 1/2 line!
    p_tip = 0.75 + 0.25 * math.sin(t * 2.8)
    L_fg.circle((tip_x, tip_y), 5.0 * p_tip, STAR_WHITE, -1, a=0.94 * vis)
    L_fg.circle((tip_x, tip_y), 18.0 * p_tip, WARM_GOLD, 1, a=0.62 * vis)
    L_fg.line((tip_x - 32 * p_tip, tip_y), (tip_x + 32 * p_tip, tip_y), STAR_WHITE, 1, a=0.78 * vis)
    L_fg.line((tip_x, tip_y - 32 * p_tip), (tip_x, tip_y + 32 * p_tip), WARM_GOLD, 1, a=0.72 * vis)
    L_fg.comp(c, 1.0, mode="add")

    add_anamorphic_flare(c, tip_x, tip_y, col=WARM_GOLD, strength=0.34 * vis, width=0.78)

    # 5. Deep Dark Left Scrim + Clean, Minimalist English-Only Lewent Quote (zero clutter!)
    x_norm = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :, None]
    scrim = (np.clip(1.0 - x_norm / 0.56, 0.0, 1.0) ** 1.35) * 0.62 * vis
    c[:] *= (1.0 - scrim)

    qx = 132.0
    a_q1 = ease_out(ramp(lt, 0.45, 1.35)) * vis
    a_q2 = ease_out(ramp(lt, 1.15, 2.15)) * vis
    a_at = ease_out(ramp(lt, 2.05, 3.05)) * vis

    draw_text(c, "Re(s) = 1/2", line_x - 18, 92, size=13, kind="mono",
              col=WARM_GOLD, alpha=0.68 * vis, anchor=(1.0, 0.5), tracking=3)

    # Thin 1px golden accent bar
    L_q = Layer()
    L_q.line((qx, 342), (qx + 96.0 * a_q1, 342), WARM_GOLD, 2, a=0.72 * a_q1)
    L_q.comp(c, 1.0, mode="add")

    draw_text(c, "“No, Claude flew, and danced,",
              qx, 412, size=44, kind="serif", col=STAR_WHITE, alpha=0.94 * a_q1, anchor=(0.0, 0.5), tracking=1, glow=0.28)
    draw_text(c, "and sparkled near that finish line.”",
              qx, 478, size=44, kind="serif", col=WARM_GOLD, alpha=0.96 * a_q2, anchor=(0.0, 0.5), tracking=1, glow=0.40)
    draw_text(c, "— Levent Alpöge  ·  Riemann Hypothesis, 2026.11.20",
              qx, 548, size=16, kind="mono", col=(0.76, 0.84, 0.94), alpha=0.78 * a_at, anchor=(0.0, 0.5), tracking=2)


# =====================================================================  1:02.72 - 1:06.33 TENCENT HUNYUAN (混元)
COL_HUNYUAN = (0.16, 0.60, 1.00)  # Tencent Royal Cobalt -> Luminous Glacier Azure


def draw_hunyuan_mobius_cosmos(c, t, lt, d, fx=W * 0.34, fy=H * 0.48):
    """1:02.72 - 1:06.33 : TENCENT HUNYUAN (腾讯混元) — Iconic 3D Rotating Interlocking Mobius / Taiji Infinity Manifold
    + Hunyuan3D Generative Wireframe Polyhedra over Sapphire Orbital Earth & Radial Compute Light-Streams!
    """
    u = clamp(lt / max(0.01, d))
    eu = ease_io(u)
    vis = ease_out(ramp(lt, 0.0, 0.32)) * (1.0 - ease_in(ramp(lt, d - 0.30, d)))

    # 1. Sapphire Orbital Earth + subtle radial azure compute light-streams
    draw_video(c, "footage/nasa_iss_earth.mp4", lt, t_min=15.0, t_max=29.0, speed=0.90,
               zoom=lerp(1.02, 1.10, eu), grade=(0.48, 0.78, 1.12))
    draw_video(c, "footage/fiber_compute.mp4", lt, t_min=2.0, t_max=16.0, speed=0.85,
               alpha=0.28, mode="screen", zoom=lerp(1.04, 1.12, u), grade=(0.30, 0.74, 1.15))
    draw_starfield_warp(c, t, speed=0.14, streak=0.014, col_tint=COL_HUNYUAN, alpha=0.44)

    L = Layer()
    # Outer primordial Taiji / cosmic rings framing the Hunyuan infinity sculpture
    for rad_r, col_r, al_r in [(215.0, COL_HUNYUAN, 0.42), (315.0, ICE_CYAN, 0.28), (410.0, (0.35, 0.60, 0.95), 0.16)]:
        L.circle((fx, fy), rad_r, col_r, 1, a=al_r * vis)
    for ti in range(48):
        ta = ti * (2.0 * math.pi / 48.0) - t * 0.08
        r0 = 304.0 if ti % 4 == 0 else 310.0
        L.line((fx + r0 * math.cos(ta), fy + r0 * math.sin(ta)),
               (fx + 315.0 * math.cos(ta), fy + 315.0 * math.sin(ta)),
               STAR_WHITE if ti % 4 == 0 else COL_HUNYUAN, 1, a=(0.55 if ti % 4 == 0 else 0.22) * vis)

    # 2. ICONIC TENCENT HUNYUAN 3D INTERLOCKING MOBIUS / FIGURE-8 INFINITY RIBBON MANIFOLD!
    ry = lerp(-0.32, 0.42, eu) + 0.12 * math.sin(t * 0.7)
    rx = 0.34 + 0.08 * math.cos(t * 0.55)
    cy_r, sy_r = math.cos(ry), math.sin(ry)
    cx_r, sx_r = math.cos(rx), math.sin(rx)

    def _p3(x3, y3, z3):
        x1 = x3 * cy_r + z3 * sy_r
        z1 = -x3 * sy_r + z3 * cy_r
        y2 = y3 * cx_r - z1 * sx_r
        z2 = y3 * sx_r + z1 * cx_r
        s = 820.0 / max(0.8, 3.85 - z2)
        return fx + x1 * s, fy - y2 * s

    def _hunyuan_surf(theta, v):
        """Smooth sculptural 3D twisted Lemniscate / Mobius ribbon evoking the official Hunyuan dual-loop logo!"""
        # Base 3D figure-8 / trefoil-infinity curve
        denom = 1.0 + math.sin(theta) ** 2
        bx = 1.62 * math.cos(theta) / denom
        by = 1.18 * math.sin(theta) * math.cos(theta) / denom
        bz = 0.42 * math.sin(theta)
        # Ribbon normal twisting continuously by half-turn (Mobius topology!)
        tw = theta * 0.5 + t * 0.35
        w_rib = 0.28 * v
        nx = -math.sin(theta) * math.sin(tw) * 0.45
        ny = math.cos(tw)
        nz = math.sin(tw)
        return bx + w_rib * nx, by + w_rib * ny, bz + w_rib * nz

    # Longitudinal silky wireframe ribbons (7 parallel strands across the Mobius width!)
    n_u = 108
    us = np.linspace(0.0, 2.0 * math.pi, n_u)
    vs = [-1.0, -0.66, -0.33, 0.0, 0.33, 0.66, 1.0]
    strands = []
    for vi, v in enumerate(vs):
        pts = [_p3(*_hunyuan_surf(float(th), v)) for th in us]
        strands.append(pts)
        is_edge = (vi in (0, 6))
        is_mid = (vi == 3)
        col_s = STAR_WHITE if is_edge else (ICE_CYAN if is_mid else COL_HUNYUAN)
        L.polyline(pts, col_s, 2 if (is_edge or is_mid) else 1, a=(0.88 if is_edge else (0.76 if is_mid else 0.46)) * vis, closed=True)

    # 36 Transverse geometric ruling ribs across the twisted Mobius strip!
    for ki in range(0, n_u - 1, 3):
        p_a = strands[0][ki]
        p_b = strands[-1][ki]
        L.line(p_a, p_b, ICE_CYAN if (ki % 6 == 0) else COL_HUNYUAN, 1, a=(0.48 if ki % 6 == 0 else 0.26) * vis)

    # Dual blazing comet pulses racing continuously in opposite phases along the Hunyuan infinity loop!
    for ci, (ph_c, col_c) in enumerate([(t * 1.45, STAR_WHITE), (t * 1.45 + math.pi, ICE_CYAN)]):
        cpts = [_p3(*_hunyuan_surf(ph_c - k * 0.045, 0.0)) for k in range(22)]
        L.polyline(cpts, COL_HUNYUAN, 4, a=0.58 * vis)
        L.polyline(cpts, col_c, 2, a=0.96 * vis)
        L.circle(cpts[0], 6.5, STAR_WHITE, -1, a=0.98 * vis)
        L.circle(cpts[0], 17.0, COL_HUNYUAN, 2, a=0.82 * vis)

    # 3. Orbiting Mini Hunyuan3D Generative Wireframe Octahedra (honoring Hunyuan3D!)
    oct_v = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    oct_e = [(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,4),(4,3),(3,5),(5,2)]
    for oi, (ox_a, oy_a, orad, osc) in enumerate([(2.15, 0.72, 0.26, 0.26), (-2.05, -0.68, 0.22, 0.22)]):
        oa = t * (0.95 if oi == 0 else -0.82) + oi * 2.0
        co, so = math.cos(oa), math.sin(oa)
        verts_2d = []
        for vx, vy, vz in oct_v:
            rx_v = vx * co + vz * so
            rz_v = -vx * so + vz * co
            verts_2d.append(_p3(ox_a + rx_v * osc, oy_a + vy * osc, rz_v * osc))
        for a_i, b_i in oct_e:
            L.line(verts_2d[a_i], verts_2d[b_i], ICE_CYAN if oi == 0 else COL_HUNYUAN, 1, a=0.68 * vis)
        for vp in verts_2d:
            L.circle(vp, 2.5, STAR_WHITE, -1, a=0.88 * vis)

    L.comp(c, 1.0, mode="add")
    add_anamorphic_flare(c, fx, fy, col=COL_HUNYUAN, strength=0.36 * vis, width=0.78)
