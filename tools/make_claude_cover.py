"""Generate iconic Claude x Black Hole x Re(s)=1/2 16:9 & Bilibili 4:3 HD covers (256-level LINE_AA!)."""
import math, sys
from pathlib import Path
import cv2, numpy as np

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
sys.path.insert(0, str(ROOT / "mv"))
from core import (
    W, H, STAR_WHITE, WARM_GOLD, COL_CLAUDE, ICE_CYAN,
    new_canvas, draw_video, draw_cel_char, Layer, draw_text, add_anamorphic_flare, post, to_u8
)
from space import draw_starfield_warp


def make_claude_cover(is_43=False):
    c = new_canvas()
    t = 55.2
    # 1. Spinning NASA SVS Black Hole on deep cosmic void (slightly left of center for golden balance!)
    draw_video(c, "footage/nasa_blackhole.mp4", 4.2, t_min=1.5, t_max=11.0, speed=0.80,
               fit="contain", zoom=0.95 if not is_43 else 0.88, grade=(1.06, 0.90, 0.80))
    # Shift black hole slightly left in 16:9 so it sits magnificently between the critical line & Claude
    if not is_43:
        c[:] = np.roll(c, -85, axis=1)
        c[:, -85:] = 0.0
    else:
        c[:] = np.roll(c, -110, axis=1)
        c[:, -110:] = 0.0

    draw_starfield_warp(c, t, speed=0.06, streak=0.006, col_tint=COL_CLAUDE, alpha=0.42)

    # 2. Iconic razor-sharp anti-aliased Golden Critical Line Re(s) = 1/2 cleanly to the RIGHT of the title block!
    L = Layer()
    lx = 695.0 if not is_43 else 750.0
    L.line((lx, 55), (lx, H - 55), WARM_GOLD, 2, a=0.88)
    L.line((lx, 55), (lx, H - 55), STAR_WHITE, 1, a=0.95)
    L.line((lx - 115, 110), (lx - 115, H - 110), COL_CLAUDE, 1, a=0.20)
    L.line((lx + 115, 110), (lx + 115, H - 110), COL_CLAUDE, 1, a=0.20)
    for k in range(5):
        zy = 185 + k * 175
        L.circle((lx, zy), 5, STAR_WHITE, -1, a=0.96)
        L.circle((lx, zy), 15, COL_CLAUDE, 2, a=0.72)
    L.comp(c, 1.0, mode="add")

    # 3. Claude-chan (exact beloved hand-over-heart pose from 0:55!) with warm amber rim-light from the black hole!
    cx_cl = 1505.0 if not is_43 else 1375.0
    ch_cl = 1025.0 if not is_43 else 990.0
    draw_cel_char(c, "chars/c04_claude.png", cx_cl, H + 26, target_h=ch_cl, alpha=1.0,
                  ambient=(0.88, 0.79, 0.76), rim_col=COL_CLAUDE, rim_dir=(10, 4),
                  rim_strength=1.04, bottom_fade=True, anchor=(0.5, 1.0))

    add_anamorphic_flare(c, 920 if not is_43 else 880, H * 0.48, col=COL_CLAUDE, strength=0.30, width=0.85)

    # 4. Crisp IMAX Poster Typography cleanly inside the pure-black left space (ZERO overlap with critical line, ZERO missing glyphs!)
    if not is_43:
        draw_text(c, "FASTER", 96, 152, size=74, kind="en_light", col=STAR_WHITE,
                  alpha=0.98, anchor=(0.0, 0.5), tracking=12, glow=0.52)
        draw_text(c, "THAN LIGHT", 96, 234, size=74, kind="en_light", col=STAR_WHITE,
                  alpha=0.98, anchor=(0.0, 0.5), tracking=12, glow=0.52)
        draw_text(c, "2026.11.20 · 黎曼猜想攻克纪念", 100, 320, size=26, kind="serif", col=WARM_GOLD,
                  alpha=0.96, anchor=(0.0, 0.5), tracking=4, glow=0.32)
        draw_text(c, "Re(s) = 1/2  //  THE SINGULARITY ENSEMBLE", 100, 368, size=16, kind="mono", col=COL_CLAUDE,
                  alpha=0.88, anchor=(0.0, 0.5), tracking=2)
    else:
        draw_text(c, "FASTER", 285, 150, size=62, kind="en_light", col=STAR_WHITE,
                  alpha=0.98, anchor=(0.0, 0.5), tracking=10, glow=0.52)
        draw_text(c, "THAN LIGHT", 285, 220, size=62, kind="en_light", col=STAR_WHITE,
                  alpha=0.98, anchor=(0.0, 0.5), tracking=10, glow=0.52)
        draw_text(c, "2026.11.20 · 黎曼猜想攻克纪念", 288, 296, size=23, kind="serif", col=WARM_GOLD,
                  alpha=0.96, anchor=(0.0, 0.5), tracking=3, glow=0.32)
        draw_text(c, "Re(s) = 1/2 // AI SINGULARITY PV", 288, 338, size=15, kind="mono", col=COL_CLAUDE,
                  alpha=0.88, anchor=(0.0, 0.5), tracking=2)

    rgb = to_u8(post(c, t, bloom=0.38, grain=0.008, vig=0.68, flash=0.0, fade_black=0.0))
    if is_43:
        x0 = (W - 1440) // 2
        rgb = rgb[:, x0:x0 + 1440]
    return rgb


cov16 = ROOT / "out" / "cover_16x9_claude.jpg"
cov43 = ROOT / "out" / "cover_4x3_claude_bilibili.jpg"
cv2.imwrite(str(cov16), make_claude_cover(False)[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 96])
cv2.imwrite(str(cov43), make_claude_cover(True)[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 96])
print("Wrote Claude covers:", cov16, cov43)
