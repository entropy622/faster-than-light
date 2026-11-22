"""Generate 1080p 16:9 + Bilibili 4:3 HD covers and synced multilingual .srt subtitle pack for Faster Than Light."""
import json, os, sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
sys.path.insert(0, str(ROOT / "mv"))
from core import W, H, LYRICS, STAR_WHITE, WARM_GOLD, ICE_CYAN, COL_CLAUDE, to_u8, draw_text, post
from scenes import render_frame

# 1. Export clean .srt subtitle pack (bilingual, English, Chinese)
SUB_DIR = ROOT / "out" / "subtitles"
SUB_DIR.mkdir(parents=True, exist_ok=True)


def fmt_srt(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


for mode, fname in [("bi", "ftl_bilingual.srt"), ("en", "ftl_en.srt"), ("zh", "ftl_zh.srt")]:
    lines = []
    for i, item in enumerate(LYRICS, 1):
        t0 = float(item["t"])
        t1 = float(LYRICS[i]["t"]) - 0.35 if i < len(LYRICS) else t0 + 7.2
        t1 = min(t1, t0 + 6.9)
        if mode == "bi":
            txt = f"{item['en']}\n{item['zh']}"
        elif mode == "en":
            txt = item["en"]
        else:
            txt = item["zh"]
        lines.append(f"{i}\n{fmt_srt(t0)} --> {fmt_srt(t1)}\n{txt}\n")
    (SUB_DIR / fname).write_text("\n".join(lines), encoding="utf-8")
print("Wrote subtitles in", SUB_DIR)

# 2. Generate crisp 16:9 (1920x1080) & Bilibili 4:3 (1440x1080) covers directly from our cinema engine!
from scenes import s_finale_cd_ascension, LT
from core import new_canvas, draw_video, draw_cel_char, add_anamorphic_flare, clamp, lerp, ALL_AI_COLS

def build_cover(ens_h=725, title_y=162, sub_y=252, title_sz=92, sub_sz=26):
    c = new_canvas()
    t_cov = 261.5
    draw_video(c, "footage/eso_milkyway.mp4", 4.0, t_min=4.0, t_max=32.0, speed=0.45, zoom=1.04, grade=(0.74, 0.82, 1.04))
    draw_video(c, "footage/nasa_sun_sdo.mp4", 4.0, t_min=14.0, t_max=44.0, speed=0.95, alpha=0.88, mode="screen", zoom=1.08, grade=(1.08, 0.92, 0.70))
    draw_cel_char(c, "chars/c09_ensemble_back.png", W * 0.5, H + 12, target_h=ens_h, alpha=1.0,
                  ambient=(0.95, 0.84, 0.74), rim_col=WARM_GOLD, rim_dir=(0, 11),
                  rim_strength=1.35, bottom_fade=True, anchor=(0.5, 1.0), backlit=0.58)
    add_anamorphic_flare(c, W * 0.5, H * 0.46, col=WARM_GOLD, strength=0.38, width=0.92)
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
    scrim = np.exp(-((yy - 0.19) / 0.14) ** 2) * 0.52
    c[:] *= (1.0 - scrim)
    draw_text(c, "FASTER THAN LIGHT", W * 0.5, title_y, size=title_sz, kind="en_light", col=STAR_WHITE, alpha=0.99, tracking=18, glow=0.60)
    draw_text(c, "2026.11.20  ·  黎曼猜想攻克纪念  ·  AI 群像硬科幻 PV", W * 0.5, sub_y, size=sub_sz, kind="serif", col=WARM_GOLD, alpha=0.96, tracking=5, glow=0.35)
    return to_u8(post(c, t_cov, bloom=0.45, grain=0.010, vig=0.70, flash=0.0, fade_black=0.0))

rgb16 = build_cover(ens_h=725, title_y=162, sub_y=252, title_sz=94, sub_sz=27)
cov16 = ROOT / "out" / "cover_16x9_ftl.jpg"
cv2.imwrite(str(cov16), rgb16[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95])

# Dedicated 4:3 framing so ALL 7 AI girls (Kimi through Grok!) fit 100% uncut inside 1440x1080!
rgb43_full = build_cover(ens_h=600, title_y=190, sub_y=276, title_sz=76, sub_sz=24)
x0 = (W - 1440) // 2
cov43 = ROOT / "out" / "cover_4x3_bilibili.jpg"
cv2.imwrite(str(cov43), rgb43_full[:, x0:x0 + 1440, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95])
print("Wrote polished covers:", cov16, cov43)
