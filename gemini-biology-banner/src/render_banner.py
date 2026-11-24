"""
Gemini (Neon Catgirl) x Structural Biology (AlphaFold 3 / AlphaGenome)
Editorial Motion-Graphics Banner Engine
Native 2816x1024 | 30.00 fps | 6.00s (180 frames, exact seamless periodic loop)
All vector geometry uses uint8 256-level cv2.LINE_AA with shift=4 (1/16 px sub-pixel)
and 2x supersampled PIL typography for zero aliasing.
"""

import argparse
import math
import pathlib
import subprocess
import sys
import time

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# ---------------------------------------------------------------------------
# Constants & Paths
# ---------------------------------------------------------------------------
W, H = 2816, 1024
FPS = 30
N_FRAMES = 180  # 6.00s exact seamless loop
SHIFT = 4
SCALE_FP = 1 << SHIFT

ROOT = pathlib.Path(r"C:\Users\Aentro\Desktop\Projects\github\gemini-biology-banner")
HERO_RAW = ROOT / "assets" / "gemini_hero_v2.png"
HERO_CLEAN = ROOT / "assets" / "gemini_hero_clean.png"
PREVIEW_DIR = ROOT / "preview"
OUT_DIR = ROOT / "out"

FONT_SERIF_BOLD = r"C:\Windows\Fonts\georgiab.ttf"
FONT_SERIF_REG = r"C:\Windows\Fonts\georgia.ttf"
FONT_SERIF_ITAL = r"C:\Windows\Fonts\georgiai.ttf"
FONT_SANS_BOLD = r"C:\Windows\Fonts\bahnschrift.ttf"
FONT_SANS_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_MONO = r"C:\Windows\Fonts\CascadiaMono.ttf"
FONT_MONO_FALLBACK = r"C:\Windows\Fonts\consola.ttf"

# Palette (BGR for OpenCV, RGB tuple helpers where needed)
def rgb_to_bgr(c):
    return (c[2], c[1], c[0])

COL_PAPER = (242, 240, 247)       # RGB: cool moonlight alabaster paper
COL_DISC = (246, 244, 251)        # RGB: spotlight disc
COL_DARK = (9, 11, 23)            # RGB: obsidian-indigo torn canvas
COL_CARD_DARK = (8, 10, 21)       # RGB: FIG.01 dark widget
COL_CARD_LIGHT = (247, 246, 251)  # RGB: FIG.03 graph paper
COL_VIOLET = (155, 123, 255)      # RGB: Gemini starlight violet
COL_VIOLET_DEEP = (112, 76, 235)
COL_CYAN = (69, 235, 216)         # RGB: Bioluminescent DNA cyan-teal
COL_PINK = (242, 107, 174)        # RGB: Heterochromia magenta-pink
COL_GOLD = (246, 200, 110)        # RGB: Star hairpin / amber eye gold
COL_WHITE = (251, 249, 255)
COL_INK = (26, 28, 46)
COL_INK_MUTED = (128, 126, 152)

# Hero placement parameters (tuned for 1536x1024 hero_v2 on 2816x1024 canvas)
# Bottom skirt bleeds cleanly past y=1024, ahoge clears top at y~23px!
HERO_SCALE = 1.10
HERO_X0 = 490.0
HERO_Y0 = -18.0

# Exact palm active-site contact coordinate on 2816x1024 canvas:
# In hero_v2 (1536x1024), cupped palm is at (1358, 592), fingertips extend to (1423, 647).
PALM_X = HERO_X0 + 1356.0 * HERO_SCALE  # ~ 1981.6
PALM_Y = HERO_Y0 + 586.0 * HERO_SCALE   # ~ 626.6

# Giant spotlight disc behind Gemini's head/shoulders
DISC_CX, DISC_CY, DISC_R = 1232.0, 444.0, 480.0

# Widget bounding boxes (x1, y1, x2, y2) — FIG2 & CRYO are 1:1 in-place effect lenses!
FIG1_BOX = (108, 146, 766, 538)    # Top-left dark simulation card
FIG3_BOX = (128, 538, 712, 938)    # Bottom-left cream plot card
FIG2_BOX = (712, 296, 976, 654)    # 1:1 in-place silverpoint ink-engraving lens over left hair/sleeve
CRYO_BOX = (1650, 296, 2005, 512)  # 1:1 in-place dark wireframe X-ray lens over right sweeping hair curl

# ---------------------------------------------------------------------------
# Sub-pixel Anti-Aliased Vector Layer (uint8 + LINE_AA + shift=4)
# ---------------------------------------------------------------------------
class AALayer:
    """256-level anti-aliased RGBA/additive uint8 drawing canvas with 1/16px precision."""
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.rgb = np.zeros((h, w, 3), dtype=np.uint8)
        self.alpha = np.zeros((h, w), dtype=np.uint8)

    @staticmethod
    def _pt(x, y):
        return (int(round(x * SCALE_FP)), int(round(y * SCALE_FP)))

    def line(self, p1, p2, color_rgb, thickness=1, alpha=255):
        a = int(np.clip(alpha, 0, 255))
        if a <= 0:
            return
        pt1 = self._pt(p1[0], p1[1])
        pt2 = self._pt(p2[0], p2[1])
        cv2.line(self.rgb, pt1, pt2, color_rgb, thickness, cv2.LINE_AA, SHIFT)
        cv2.line(self.alpha, pt1, pt2, a, thickness, cv2.LINE_AA, SHIFT)

    def polyline(self, pts, color_rgb, thickness=1, closed=False, alpha=255):
        if len(pts) < 2:
            return
        a = int(np.clip(alpha, 0, 255))
        if a <= 0:
            return
        arr = np.round(np.asarray(pts, dtype=np.float64) * SCALE_FP).astype(np.int32).reshape(-1, 1, 2)
        cv2.polylines(self.rgb, [arr], closed, color_rgb, thickness, cv2.LINE_AA, SHIFT)
        cv2.polylines(self.alpha, [arr], closed, a, thickness, cv2.LINE_AA, SHIFT)

    def circle(self, cx, cy, r, color_rgb, thickness=1, alpha=255):
        a = int(np.clip(alpha, 0, 255))
        if a <= 0 or r <= 0:
            return
        c = self._pt(cx, cy)
        ir = int(round(r * SCALE_FP))
        cv2.circle(self.rgb, c, ir, color_rgb, thickness, cv2.LINE_AA, SHIFT)
        cv2.circle(self.alpha, c, ir, a, thickness, cv2.LINE_AA, SHIFT)

    def filled_circle(self, cx, cy, r, color_rgb, alpha=255):
        self.circle(cx, cy, r, color_rgb, -1, alpha)

    def composite_over(self, dst_rgb_f32):
        """Alpha-blend this layer onto float32 RGB canvas [0..255]."""
        mask = self.alpha > 0
        if not np.any(mask):
            return
        a = self.alpha.astype(np.float32)[..., None] * (1.0 / 255.0)
        dst_rgb_f32[:] = dst_rgb_f32 * (1.0 - a) + self.rgb.astype(np.float32) * a

    def composite_add(self, dst_rgb_f32, strength=1.0):
        """Additive blend for luminous bioluminescent curves and star sparks."""
        a = self.alpha.astype(np.float32)[..., None] * (strength / 255.0)
        dst_rgb_f32[:] = np.clip(dst_rgb_f32 + self.rgb.astype(np.float32) * a, 0.0, 255.0)


def load_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.truetype(FONT_MONO_FALLBACK, size)


def draw_text_2x(img_pil, pos, text, font_path, size, fill_rgba, anchor="lt", tracking=0):
    """2x supersampled crisp typography onto RGBA PIL image."""
    if tracking == 0:
        font2 = load_font(font_path, size * 2)
        # Measure tight box
        dummy = ImageDraw.Draw(Image.new("RGBA", (16, 16)))
        bbox = dummy.textbbox((0, 0), text, font=font2)
        tw = max(4, bbox[2] - bbox[0] + 24)
        th = max(4, bbox[3] - bbox[1] + 24)
        tmp = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        d = ImageDraw.Draw(tmp)
        d.text((12 - bbox[0], 12 - bbox[1]), text, font=font2, fill=fill_rgba)
        small = tmp.resize((tw // 2, th // 2), Image.Resampling.LANCZOS)
        w1, h1 = small.size
        ox = 6
        oy = 6
        x, y = pos
        if anchor[0] == "m":
            x -= (w1 - 12) / 2.0
        elif anchor[0] == "r":
            x -= (w1 - 12)
        if anchor[1] == "m":
            y -= (h1 - 12) / 2.0
        elif anchor[1] == "b":
            y -= (h1 - 12)
        img_pil.alpha_composite(small, (int(round(x - ox)), int(round(y - oy))))
    else:
        # Letter-spaced rendering at 2x
        font2 = load_font(font_path, size * 2)
        dummy = ImageDraw.Draw(Image.new("RGBA", (16, 16)))
        widths = [dummy.textlength(ch, font=font2) for ch in text]
        total_w = int(math.ceil(sum(widths) + tracking * 2 * max(0, len(text) - 1))) + 28
        ascent, descent = font2.getmetrics()
        th = ascent + descent + 28
        tmp = Image.new("RGBA", (max(8, total_w), max(8, th)), (0, 0, 0, 0))
        d = ImageDraw.Draw(tmp)
        cx = 14.0
        for ch, cw in zip(text, widths):
            d.text((cx, 14), ch, font=font2, fill=fill_rgba)
            cx += cw + tracking * 2
        small = tmp.resize((tmp.width // 2, tmp.height // 2), Image.Resampling.LANCZOS)
        w1, h1 = small.size
        x, y = pos
        if anchor[0] == "m":
            x -= (w1 - 14) / 2.0
        elif anchor[0] == "r":
            x -= (w1 - 14)
        if anchor[1] == "m":
            y -= (h1 - 14) / 2.0
        elif anchor[1] == "b":
            y -= (h1 - 14)
        img_pil.alpha_composite(small, (int(round(x - 7)), int(round(y - 7))))


def draw_hollow_vertical_text(img_pil, text, x_center, y_center, font_path, size, stroke_rgba, stroke_width=2, tracking=8):
    """Draw hollow outlined vertical marginalia text (rotated 90° CCW, reading bottom-to-top)."""
    font2 = load_font(font_path, size * 2)
    dummy = ImageDraw.Draw(Image.new("RGBA", (16, 16)))
    widths = [dummy.textlength(ch, font=font2) for ch in text]
    total_w = int(math.ceil(sum(widths) + tracking * 2 * max(0, len(text) - 1))) + 60
    ascent, descent = font2.getmetrics()
    th = ascent + descent + 60
    tmp = Image.new("RGBA", (max(16, total_w), max(16, th)), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    cx = 30.0
    for ch, cw in zip(text, widths):
        d.text(
            (cx, 30),
            ch,
            font=font2,
            fill=(0, 0, 0, 0),
            stroke_width=stroke_width * 2,
            stroke_fill=stroke_rgba,
        )
        cx += cw + tracking * 2
    # Rotate 90 degrees CCW (reading bottom-to-top just like Ref 1 SINGULARITY AT T*)
    rot = tmp.rotate(90, expand=True, resample=Image.Resampling.BICUBIC)
    small = rot.resize((rot.width // 2, rot.height // 2), Image.Resampling.LANCZOS)
    img_pil.alpha_composite(
        small,
        (int(round(x_center - small.width / 2.0)), int(round(y_center - small.height / 2.0))),
    )


def alpha_paste_rgba(dst_f32, src_rgba_u8, x0=0, y0=0):
    """Composite uint8 RGBA onto float32 RGB [0..255] with clipping."""
    sh, sw = src_rgba_u8.shape[:2]
    dh, dw = dst_f32.shape[:2]
    sx1 = max(0, -x0)
    sy1 = max(0, -y0)
    dx1 = max(0, x0)
    dy1 = max(0, y0)
    cw = min(sw - sx1, dw - dx1)
    ch = min(sh - sy1, dh - dy1)
    if cw <= 0 or ch <= 0:
        return
    patch = src_rgba_u8[sy1:sy1 + ch, sx1:sx1 + cw]
    a = patch[:, :, 3:4].astype(np.float32) * (1.0 / 255.0)
    rgb = patch[:, :, :3].astype(np.float32)
    roi = dst_f32[dy1:dy1 + ch, dx1:dx1 + cw]
    roi[:] = roi * (1.0 - a) + rgb * a


def warp_rgba_subpixel(src_rgba, dst_w, dst_h, x0, y0, scale=1.0, angle_deg=0.0):
    """Sub-pixel floating-point warpAffine for rock-solid zero-jitter compositing."""
    M = np.array([
        [scale, 0.0, x0],
        [0.0, scale, y0],
    ], dtype=np.float32)
    if abs(angle_deg) > 1e-4:
        cx = x0 + src_rgba.shape[1] * scale * 0.5
        cy = y0 + src_rgba.shape[0] * scale * 0.5
        R = cv2.getRotationMatrix2D((cx, cy), angle_deg, 1.0)
        M3 = np.vstack([M, [0, 0, 1]])
        R3 = np.vstack([R, [0, 0, 1]])
        M = (R3 @ M3)[:2, :].astype(np.float32)
    return cv2.warpAffine(
        src_rgba, M, (dst_w, dst_h),
        flags=cv2.INTER_LANCZOS4,
        borderMode=cv2.BORDER_CONSTANT,
        borderValue=(0, 0, 0, 0),
    )


# ---------------------------------------------------------------------------
# Step 1: Clean Hero Alpha Matte & Auto-Extract Authentic Collage Cutouts
# ---------------------------------------------------------------------------
def prepare_hero_rgba():
    """Clean residual haze from Codex alpha channel while preserving silky hair edges."""
    raw_bgra = cv2.imread(str(HERO_RAW), cv2.IMREAD_UNCHANGED)
    if raw_bgra is None:
        raise FileNotFoundError(f"Missing hero illustration: {HERO_RAW}")
    rgba = cv2.cvtColor(raw_bgra, cv2.COLOR_BGRA2RGBA)
    a = rgba[:, :, 3].astype(np.float32)
    # Strip faint alpha 0..14 background haze and lift solid interior 242+ -> 255
    a_clean = np.clip((a - 14.0) / (242.0 - 14.0), 0.0, 1.0)
    # Smooth slight S-curve near edge to preserve fine translucent hair strands without grey halo
    a_u8 = np.clip(np.round(a_clean * 255.0), 0, 255).astype(np.uint8)
    # Clean faint white fringe on semi-transparent boundary pixels
    out = rgba.copy()
    out[:, :, 3] = a_u8
    cv2.imwrite(str(HERO_CLEAN), cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA))
    return out


def build_silverpoint_lens(hero_on_canvas_rgba):
    """
    TRUE 1:1 PIXEL-ALIGNED IN-PLACE EFFECT OVERLAY LENS (FIG. 02 // SILVERPOINT)!
    Operates directly on hero_on_canvas_rgba[y1:y2, x1:x2] with ZERO crop shift or rescale,
    so Gemini's hair, shoulder, and sleeve contours continue SEAMLESSLY pixel-for-pixel
    across the frame boundary from full color outside -> delicate fine silverpoint ink linework
    on airy cream millimeter graph paper inside!
    """
    x1, y1, x2, y2 = FIG2_BOX
    cw, ch = x2 - x1, y2 - y1

    # Exact 1:1 canvas slice directly beneath FIG2_BOX!
    slice_rgba = hero_on_canvas_rgba[y1:y2, x1:x2]
    a = slice_rgba[:, :, 3:4].astype(np.float32) / 255.0
    rgb = slice_rgba[:, :, :3].astype(np.float32)
    on_white = rgb * a + 255.0 * (1.0 - a)
    gray = cv2.cvtColor(on_white.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)

    # Ultra-delicate thin silverpoint pen/pencil ink lines ONLY (airy 82%+ cream paper!)
    blur_s = cv2.GaussianBlur(gray, (0, 0), 0.65)
    blur_l = cv2.GaussianBlur(gray, (0, 0), 1.55)
    dog = np.maximum(0.0, blur_l - blur_s)
    line_raw = np.clip((dog - 2.4) / 8.5, 0.0, 1.0)

    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    grad = np.clip((np.sqrt(gx * gx + gy * gy) - 38.0) / 140.0, 0.0, 1.0)

    # Crisp outer alpha silhouette contour line so hair tips stay razor sharp
    agx = cv2.Sobel(a[:, :, 0] * 255.0, cv2.CV_32F, 1, 0, ksize=3)
    agy = cv2.Sobel(a[:, :, 0] * 255.0, cv2.CV_32F, 0, 1, ksize=3)
    sil = np.clip((np.sqrt(agx * agx + agy * agy) - 35.0) / 150.0, 0.0, 1.0)

    ink_lines = np.clip(np.maximum(np.maximum(line_raw * 0.90, grad * 0.68), sil * 0.85), 0.0, 0.86)

    # Ultra-light airy diagonal fine hatching ONLY in deepest fold crevices
    yy, xx = np.mgrid[0:ch, 0:cw]
    fine_hatch = (((xx + yy) % 6) == 0).astype(np.float32) * 0.11
    deep_shadow = np.clip((92.0 - gray) / 90.0, 0.0, 1.0) * a[:, :, 0]
    ink_total = np.clip((ink_lines * 0.84) + deep_shadow * fine_hatch, 0.0, 0.82)

    # Airy cream technical millimeter graph paper
    paper = np.zeros((ch, cw, 3), dtype=np.float32)
    paper[:] = np.array([248.0, 246.0, 251.0], dtype=np.float32)
    grid_mask = ((xx % 14 == 0) | (yy % 14 == 0))
    paper[grid_mask] = paper[grid_mask] * 0.968 + np.array([185.0, 182.0, 206.0]) * 0.032

    # Selective delicate lavender-violet watercolor wash ONLY on signature violet accents
    hsv = cv2.cvtColor(on_white.astype(np.uint8), cv2.COLOR_RGB2HSV)
    sat = hsv[:, :, 1].astype(np.float32) / 255.0
    val = hsv[:, :, 2].astype(np.float32) / 255.0
    hue = hsv[:, :, 0].astype(np.float32)
    violet_mask = ((hue >= 100) & (hue <= 165) & (sat > 0.18) & (val > 0.50)).astype(np.float32) * a[:, :, 0]
    violet_mask = cv2.GaussianBlur(violet_mask, (3, 3), 0.8) * 0.36

    card = paper * (1.0 - violet_mask[..., None]) + np.array([154.0, 128.0, 246.0]) * violet_mask[..., None]
    ink_col = np.array([32.0, 34.0, 54.0], dtype=np.float32)
    card = card * (1.0 - ink_total[..., None]) + ink_col * ink_total[..., None]

    # Small clean semi-opaque cream label tag behind FIG. 02 // SILVERPOINT so text is always crisp
    card[6:42, 6:104] = card[6:42, 6:104] * 0.18 + np.array([248.0, 246.0, 251.0]) * 0.82

    card_u8 = np.clip(card, 0, 255).astype(np.uint8)
    pil = Image.fromarray(card_u8).convert("RGBA")
    d = ImageDraw.Draw(pil)
    d.line([(0, int(ch * 0.56)), (cw, int(ch * 0.56))], fill=(140, 108, 242, 125), width=1)
    d.rectangle([(0, 0), (cw - 1, ch - 1)], outline=(58, 56, 82, 210), width=1)
    draw_text_2x(pil, (12, 11), "FIG. 02 //", FONT_MONO, 10, (44, 42, 68, 235))
    draw_text_2x(pil, (12, 24), "SILVERPOINT", FONT_MONO, 10, (44, 42, 68, 235))
    return np.array(pil, dtype=np.uint8)


def build_cryoem_wireframe_base(hero_on_canvas_rgba):
    """
    TRUE 1:1 PIXEL-ALIGNED IN-PLACE DARK X-RAY WIREFRAME LENS (CRYO-EM // 1.0 Å DENSITY)!
    Exact underlying slice of hero_on_canvas_rgba[y1:y2, x1:x2] transformed seamlessly
    into crisp glowing white-on-obsidian wireframe contours!
    """
    x1, y1, x2, y2 = CRYO_BOX
    cw, ch = x2 - x1, y2 - y1
    slice_rgba = hero_on_canvas_rgba[y1:y2, x1:x2]
    a = slice_rgba[:, :, 3].astype(np.float32) / 255.0
    gray = cv2.cvtColor(slice_rgba[:, :, :3], cv2.COLOR_RGB2GRAY).astype(np.float32) * a

    # Razor-thin 1px delicate white/cyan contour lines ONLY (no solid white blobs!)
    blur_s = cv2.GaussianBlur(gray, (0, 0), 0.6)
    blur_l = cv2.GaussianBlur(gray, (0, 0), 1.45)
    dog = np.clip((np.abs(blur_s - blur_l) - 3.4) / 11.5, 0.0, 1.0) * a
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    edge = np.clip((np.sqrt(gx * gx + gy * gy) - 38.0) / 160.0, 0.0, 1.0) * a
    agx = cv2.Sobel(a * 255.0, cv2.CV_32F, 1, 0, ksize=3)
    agy = cv2.Sobel(a * 255.0, cv2.CV_32F, 0, 1, ksize=3)
    sil = np.clip((np.sqrt(agx * agx + agy * agy) - 52.0) / 155.0, 0.0, 1.0)
    wire = np.clip(np.maximum(np.maximum(edge * 0.88, dog * 0.92), sil * 1.05), 0.0, 1.0)

    yy, xx = np.mgrid[0:ch, 0:cw]
    bg = np.zeros((ch, cw, 3), dtype=np.float32)
    bg[:] = np.array([9.0, 11.0, 24.0], dtype=np.float32)
    grid = ((xx % 16 == 0) | (yy % 16 == 0))
    bg[grid] += np.array([12.0, 16.0, 32.0], dtype=np.float32)
    bg += (a[..., None] * np.array([11.0, 15.0, 34.0], dtype=np.float32))

    wire_col = np.array([228.0, 244.0, 255.0], dtype=np.float32)
    img = np.clip(bg + wire[..., None] * wire_col * 0.95, 0, 255).astype(np.uint8)
    return img


# ---------------------------------------------------------------------------
# Step 2: Build Static Master Editorial Background (Paper + Torn Dark Canvas + Disc + Swatches + Marginalia)
# ---------------------------------------------------------------------------
def make_torn_canvas_mask(w, h):
    """
    Create realistic tilted dark torn-paper mask (~ -5.2 deg, matching Ref 1):
    - Top edge sweeps down from left (y ≈ -30) to right (y ≈ 210)
    - Left edge angles down-left from (x ≈ 265, y=0) to (x ≈ 160, y=1024)
    - Right edge angles down-left from (x ≈ 2665, y=210) to (x ≈ 2545, y=1024)
    - Authentic multi-octave jagged torn-paper deckle + tiny detached ink flecks!
    """
    rng = np.random.default_rng(20261124)

    def fractal_1d(n, amps):
        out = np.zeros(n, dtype=np.float32)
        t = np.linspace(0, 1, n)
        for freq, amp in amps:
            ph = rng.uniform(0, 2 * math.pi)
            out += amp * np.sin(2 * math.pi * freq * t + ph)
        # Fine jagged paper-tear micro-spikes
        raw_noise = rng.normal(0, 1.0, n).astype(np.float32)
        k1 = cv2.GaussianBlur(raw_noise.reshape(1, -1), (0, 0), 3.0).ravel()
        k2 = cv2.GaussianBlur(raw_noise.reshape(1, -1), (0, 0), 0.9).ravel()
        out += k1 * 6.5 + k2 * 3.8
        return out

    # Top tear edge: x = 0..w
    top_x = np.arange(w, dtype=np.float32)
    top_base = -58.0 + 0.100 * top_x  # tilts ~5.7 deg downward to the right
    top_tear = top_base + fractal_1d(w, [(3, 7.0), (9, 4.0), (23, 2.5), (55, 1.6)])

    # Left tear edge: y = 0..h
    y_arr = np.arange(h, dtype=np.float32)
    left_base = 278.0 - 0.115 * y_arr
    left_tear = left_base + fractal_1d(h, [(3, 5.5), (11, 3.0), (29, 2.0)])

    # Right tear edge: y = 0..h
    right_base = 2682.0 - 0.108 * y_arr
    right_tear = right_base + fractal_1d(h, [(4, 6.0), (13, 3.2), (31, 2.2)])

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d_top = yy - top_tear[None, :]
    d_left = xx - left_tear[:, None]
    d_right = right_tear[:, None] - xx
    signed = np.minimum(np.minimum(d_top, d_left), d_right)

    # Anti-aliased torn edge mask
    mask = np.clip((signed + 0.8) / 1.6, 0.0, 1.0)

    # Add delicate authentic torn-paper micro-flecks & fibers right along the torn borders
    fleck_layer = np.zeros((h, w), dtype=np.uint8)
    for _ in range(190):
        # Along top edge
        fx = int(rng.integers(320, 2640))
        fy = int(top_tear[fx] + rng.uniform(-11, 5))
        if 0 <= fy < h:
            rx = int(rng.integers(2, 10))
            ry = int(rng.integers(1, 3))
            cv2.ellipse(fleck_layer, (fx, fy), (rx, ry), float(rng.uniform(-15, 20)), 0, 360, 220, -1, cv2.LINE_AA)
    for _ in range(95):
        # Along right edge
        fy = int(rng.integers(210, h - 10))
        fx = int(right_tear[fy] + rng.uniform(-4, 12))
        if 0 <= fx < w:
            rx = int(rng.integers(1, 3))
            ry = int(rng.integers(2, 11))
            cv2.ellipse(fleck_layer, (fx, fy), (rx, ry), float(rng.uniform(-20, 15)), 0, 360, 220, -1, cv2.LINE_AA)

    mask = np.maximum(mask, fleck_layer.astype(np.float32) / 255.0)
    return mask


def build_static_backdrop():
    """
    Pre-render the rock-solid static editorial background (layers 0, 1, 2, metallic swatches,
    vertical marginalia, huge watermark typography, and bold lower-right headline).
    """
    rng = np.random.default_rng(4242)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    # 1. Outer Alabaster Paper Texture (woven fine cotton grain + gentle vignette)
    paper = np.zeros((H, W, 3), dtype=np.float32)
    paper[:] = np.array(COL_PAPER, dtype=np.float32)
    # Subtle warm/cool editorial gradient across paper
    gx = (xx / W) - 0.5
    gy = (yy / H) - 0.5
    vig = 1.0 - 0.032 * (gx * gx * 1.4 + gy * gy * 1.6)
    paper *= vig[..., None]
    # Fine cotton paper texture (1:1 native res)
    p_noise = rng.normal(0, 2.2, (H, W)).astype(np.float32)
    p_fiber = cv2.GaussianBlur(rng.normal(0, 1.8, (H, W)).astype(np.float32), (17, 1), 0)
    paper += (p_noise + p_fiber)[..., None]
    canvas = np.clip(paper, 0, 255)

    # 2. Tilted Torn-Paper Dark Canvas + Soft Drop Shadow
    torn_mask = make_torn_canvas_mask(W, H)
    # Realistic directional drop shadow onto paper
    shadow_src = np.roll(np.roll(torn_mask, 8, axis=0), 6, axis=1)
    shadow_src[:8, :] = 0
    shadow_src[:, :6] = 0
    shadow_blur = cv2.GaussianBlur(shadow_src, (0, 0), 11.0)
    canvas *= (1.0 - shadow_blur[..., None] * 0.28)

    # Rich deep obsidian-indigo dark canvas with subtle bioluminescent radial depth & tilted technical grid
    dark = np.zeros((H, W, 3), dtype=np.float32)
    dark[:] = np.array(COL_DARK, dtype=np.float32)
    # Soft nebula-like bioluminescent depth centered around PALM_X, PALM_Y
    dist_palm = np.sqrt(((xx - PALM_X) / 720.0) ** 2 + ((yy - PALM_Y) / 480.0) ** 2)
    glow_v = np.exp(-dist_palm * dist_palm * 1.55)
    dist_helix = np.sqrt(((xx - 2180.0) / 560.0) ** 2 + ((yy - 560.0) / 360.0) ** 2)
    glow_c = np.exp(-dist_helix * dist_helix * 1.8)
    dark[:, :, 0] += glow_v * 20.0 + glow_c * 8.0
    dark[:, :, 1] += glow_v * 14.0 + glow_c * 24.0
    dark[:, :, 2] += glow_v * 46.0 + glow_c * 34.0

    # Faint tilted technical millimeter grid inside dark canvas
    ang = math.radians(-5.4)
    ca, sa = math.cos(ang), math.sin(ang)
    rx = xx * ca - yy * sa
    ry = xx * sa + yy * ca
    grid_fine = ((np.abs(np.mod(rx, 48.0)) < 1.0) | (np.abs(np.mod(ry, 48.0)) < 1.0)).astype(np.float32)
    grid_major = ((np.abs(np.mod(rx, 192.0)) < 1.1) | (np.abs(np.mod(ry, 192.0)) < 1.1)).astype(np.float32)
    dark += (grid_fine * 4.5 + grid_major * 7.0)[..., None] * np.array([0.75, 0.85, 1.25], dtype=np.float32)
    # Subtle dark print grain
    dark += rng.normal(0, 1.6, (H, W, 1)).astype(np.float32)

    # Composite torn dark canvas onto alabaster paper
    canvas = canvas * (1.0 - torn_mask[..., None]) + np.clip(dark, 0, 255) * torn_mask[..., None]

    # 3. Huge Subtle Serif Watermark Typography on Dark Right Canvas (behind helix!)
    wm_pil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text_2x(wm_pil, (2060, 495), "α/β", FONT_SERIF_ITAL, 210, (148, 138, 208, 30), anchor="mm")
    draw_text_2x(wm_pil, (2185, 760), "ΔG", FONT_SERIF_ITAL, 255, (105, 165, 205, 26), anchor="mm")
    wm_arr = np.array(wm_pil, dtype=np.uint8)
    # Mask watermark cleanly to stay inside torn dark canvas
    wm_arr[:, :, 3] = np.clip(wm_arr[:, :, 3].astype(np.float32) * torn_mask, 0, 255).astype(np.uint8)
    alpha_paste_rgba(canvas, wm_arr)

    # 4. Giant Crisp Alabaster Spotlight Disc Behind Gemini + Dark Accent Crescent
    # Subtle dark obsidian circle tucked behind upper-left of disc (like Ref 1!)
    disc_layer = AALayer(W, H)
    # Secondary dark-indigo accent circle peeking left of disc
    dist_sec = np.sqrt((xx - 838.0) ** 2 + (yy - 322.0) ** 2)
    sec_m = np.clip(198.0 - dist_sec, 0.0, 1.0)
    canvas = canvas * (1.0 - sec_m[..., None] * 0.92) + np.array([12.0, 14.0, 30.0]) * (sec_m[..., None] * 0.92)

    # Main giant off-white circular disc with soft inner paper texture
    dist_disc = np.sqrt((xx - DISC_CX) ** 2 + (yy - DISC_CY) ** 2)
    disc_m = np.clip(DISC_R - dist_disc, 0.0, 1.0)
    disc_fill = np.zeros((H, W, 3), dtype=np.float32)
    disc_fill[:] = np.array(COL_DISC, dtype=np.float32)
    # Soft radial tonal modeling on disc so it feels like thick museum cotton board
    disc_fill *= (1.0 - 0.035 * np.clip(dist_disc / DISC_R, 0, 1) ** 2)[..., None]
    disc_fill += p_noise[..., None] * 0.75
    # Subtle soft drop shadow from disc onto dark canvas
    disc_sh = cv2.GaussianBlur(disc_m, (0, 0), 8.0)
    canvas *= (1.0 - np.clip(disc_sh - disc_m, 0, 1)[..., None] * 0.35)
    canvas = canvas * (1.0 - disc_m[..., None]) + np.clip(disc_fill, 0, 255) * disc_m[..., None]

    # Delicate geometric construction rings & lines on the giant disc (256-level AA!)
    disc_layer.circle(DISC_CX, DISC_CY, DISC_R - 1.5, (190, 186, 212), 1, 145)
    disc_layer.circle(DISC_CX, DISC_CY, DISC_R * 0.87, (195, 191, 218), 1, 95)
    disc_layer.circle(DISC_CX, DISC_CY, DISC_R * 0.68, (186, 182, 210), 1, 80)
    disc_layer.circle(DISC_CX, DISC_CY, DISC_R * 0.42, (182, 178, 208), 1, 75)
    # Diagonal editorial construction axes
    disc_layer.line((DISC_CX - 540, DISC_CY - 440), (DISC_CX + 560, DISC_CY + 460), (168, 164, 196), 1, 65)
    disc_layer.line((DISC_CX + 380, DISC_CY - 480), (DISC_CX - 340, DISC_CY + 520), (168, 164, 196), 1, 55)
    # Thin square registration crop frame around Gemini's upper head/ears
    fx1, fy1, fx2, fy2 = 795, 48, 1522, 742
    disc_layer.polyline([(fx1, fy1), (fx2, fy1), (fx2, fy2), (fx1, fy2)], (162, 158, 192), 1, closed=True, alpha=70)
    # Fine concentric dark-canvas arcs radiating around the disc on the right
    disc_layer.circle(DISC_CX + 45, DISC_CY + 30, DISC_R + 175, (125, 118, 178), 1, 55)
    disc_layer.composite_over(canvas)

    # 5. Top-Right Iridescent Metallic Color-Swatch Block + Vertical Hollow Marginalia + Micro Labels
    ui_pil = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # Micro-label cleanly inside unobstructed upper-left white disc!
    draw_text_2x(
        ui_pil, (DISC_CX - 188, 72),
        "ANFINSEN · EVOFORMER · DIFFUSION",
        FONT_MONO, 9, (92, 88, 118, 210), anchor="mm", tracking=0.6
    )

    # Top-Right Metallic Swatch Block (x=2592..2774, y=42..140)
    sx1, sy1, sx2, sy2 = 2592, 42, 2774, 140
    sw_w = sx2 - sx1
    # Top brushed metallic bar (h=52)
    bar1_h = 52
    u = np.linspace(0, 1, sw_w, dtype=np.float32)
    sheen = 0.55 + 0.35 * np.sin(u * math.pi * 3.1 + 0.6) + 0.14 * np.cos(u * math.pi * 7.0)
    sheen = np.clip(sheen, 0.15, 1.0)
    bar1 = np.zeros((bar1_h, sw_w, 4), dtype=np.uint8)
    for c_i, (lo, hi) in enumerate([(135, 242), (140, 244), (178, 255)]):
        row = lo + (hi - lo) * sheen
        bar1[:, :, c_i] = np.clip(row[None, :] + rng.normal(0, 1.8, (bar1_h, sw_w)), 0, 255).astype(np.uint8)
    bar1[:, :, 3] = 255
    ui_pil.alpha_composite(Image.fromarray(bar1, "RGBA"), (sx1, sy1))

    # Bottom-left obsidian swatch (w=52, h=36)
    d_ui = ImageDraw.Draw(ui_pil)
    d_ui.rectangle([(sx1, sy1 + 60), (sx1 + 52, sy2)], fill=(18, 20, 38, 255))

    # Bottom-right signature iridescent violet -> cyan-teal metallic gradient swatch
    b2_x1 = sx1 + 60
    b2_w = sx2 - b2_x1
    b2_h = sy2 - (sy1 + 60)
    v = np.linspace(0, 1, b2_w, dtype=np.float32)
    bar2 = np.zeros((b2_h, b2_w, 4), dtype=np.uint8)
    # Smooth metallic gradient: starlight violet -> luminous lavender -> bioluminescent cyan -> deep violet
    r_ch = 115 + 75 * np.sin(v * math.pi * 1.4 + 0.3) - 45 * v
    g_ch = 92 + 118 * np.exp(-((v - 0.62) / 0.28) ** 2) + 40 * (1 - v)
    b_ch = 228 + 26 * np.sin(v * math.pi * 2.0)
    bar2[:, :, 0] = np.clip(r_ch[None, :] + rng.normal(0, 1.5, (b2_h, b2_w)), 0, 255).astype(np.uint8)
    bar2[:, :, 1] = np.clip(g_ch[None, :] + rng.normal(0, 1.5, (b2_h, b2_w)), 0, 255).astype(np.uint8)
    bar2[:, :, 2] = np.clip(b_ch[None, :] + rng.normal(0, 1.5, (b2_h, b2_w)), 0, 255).astype(np.uint8)
    bar2[:, :, 3] = 255
    ui_pil.alpha_composite(Image.fromarray(bar2, "RGBA"), (b2_x1, sy1 + 60))

    # Subtle crisp drop shadow under swatches
    # Outer-Right Vertical Hollow Marginalia Typography: ATOMS OF LIFE
    draw_hollow_vertical_text(
        ui_pil, "ATOMS OF LIFE",
        x_center=2726, y_center=685,
        font_path=FONT_SANS_BOLD, size=56,
        stroke_rgba=(144, 138, 174, 215), stroke_width=2, tracking=7
    )

    # CRYO-EM callout leader line + equation readout right of CRYO_BOX
    cx2 = CRYO_BOX[2]
    cy_mid = (CRYO_BOX[1] + CRYO_BOX[3]) // 2
    l_layer = AALayer(W, H)
    l_layer.polyline(
        [(cx2, cy_mid + 12), (cx2 + 56, cy_mid - 54), (cx2 + 365, cy_mid - 54)],
        (190, 206, 245), 1, closed=False, alpha=175
    )
    l_layer.filled_circle(cx2 + 56, cy_mid - 54, 2.5, COL_CYAN, 230)
    l_layer.composite_over(canvas)
    draw_text_2x(
        ui_pil, (cx2 + 68, cy_mid - 68),
        "ΔG(r) = min  ·  pLDDT = 98.4  ·  1.0 Å",
        FONT_MONO, 11, (220, 232, 255, 228), anchor="lb", tracking=0.6
    )

    alpha_paste_rgba(canvas, np.array(ui_pil, dtype=np.uint8))

    # Pre-render crisp foreground lower-right headline overlay (composited ABOVE orbitals/helix!)
    hl_pil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text_2x(hl_pil, (2518, 764), "1972 — 2026", FONT_MONO, 12, (148, 202, 228, 215), anchor="rb", tracking=1.0)
    draw_text_2x(hl_pil, (2524, 816), "THE FOLDING CODE", FONT_SERIF_BOLD, 48, (8, 10, 24, 175), anchor="rm", tracking=0.5)
    draw_text_2x(hl_pil, (2522, 814), "THE FOLDING CODE", FONT_SERIF_BOLD, 48, (252, 250, 255, 255), anchor="rm", tracking=0.5)
    draw_text_2x(
        hl_pil, (2520, 858),
        "ALPHAFOLD 3  ·  ALPHAGENOME  ·  200M+ STRUCTURES  ·  2024 NOBEL",
        FONT_MONO, 10, (206, 208, 238, 235), anchor="rt", tracking=0.8
    )
    headline_rgba = np.array(hl_pil, dtype=np.uint8)
    return canvas, torn_mask, headline_rgba


# ---------------------------------------------------------------------------
# Step 3: Live Seamless-Loop Animated Modules (period = 2π over 180 frames)
# ---------------------------------------------------------------------------
def draw_hero_biology_3d(canvas_f32, torn_mask, phase, layer_mode="back"):
    """
    Draw the breathtaking 3D AlphaFold 3 Protein Ribbon + DNA Double Helix + Orbital
    Folding Energy Streamlines anchored directly at Gemini's palm (PALM_X, PALM_Y).
    layer_mode == 'back': sweeps behind her outstretched hand/sleeve
    layer_mode == 'front': luminous foreground strands + active-site catalytic star spark IN FRONT of her palm!
    """
    aa = AALayer(W, H)
    glow = AALayer(W, H)

    # --- A. Sleek 3D Tilted Orbital Folding Streamlines around Palm Active-Site ---
    # Mirrors Ref 1's razor-sharp tilted fluid ellipses, tuned to protein folding energy orbits!
    orbit_specs = [
        # (rx, ry, tilt_deg, shift_x, shift_y, col, thick, alpha, speed_mult, phase_off)
        (82,  34, -14.5, 10,  -3, COL_WHITE, 2, 215, 2, 0.0),
        (132, 54, -13.5, 28,  -6, (214, 198, 255), 1, 215, 2, 0.5),
        (195, 80, -12.2, 58, -10, COL_VIOLET, 2, 205, 1, 1.1),
        (274, 114, -11.0, 102, -16, COL_CYAN, 2, 195, 1, 2.0),
        (372, 154, -10.0, 158, -22, (192, 174, 255), 1, 165, 1, 3.0),
        (485, 202, -9.2, 218, -28, (118, 232, 240), 1, 145, 1, 4.1),
        (608, 252, -8.5, 278, -34, (164, 146, 244), 1, 118, 1, 5.1),
        (738, 304, -8.0, 336, -40, (108, 194, 235), 1, 92, 1, 0.4),
    ]
    if layer_mode == "back":
        for rx, ry, tilt, sx, sy, col, th, alp, mult, poff in orbit_specs:
            ang_t = math.radians(tilt)
            ct, st = math.cos(ang_t), math.sin(ang_t)
            breath = 1.0 + 0.025 * math.sin(phase + poff)
            ts = np.linspace(0, 2 * math.pi, 160)
            lx = rx * breath * np.cos(ts)
            ly = ry * breath * np.sin(ts)
            px = PALM_X + sx + lx * ct - ly * st
            py = PALM_Y + sy + lx * st + ly * ct
            pts = np.stack([px, py], axis=1)
            aa.polyline(pts, col, th, closed=True, alpha=alp)

            # Bright traveling comet data-streaks gliding seamlessly along each orbit!
            head_t = mult * phase + poff
            for k in range(2):
                ht = head_t + k * math.pi
                streak_ts = np.linspace(ht - 0.62, ht, 32)
                slx = rx * breath * np.cos(streak_ts)
                sly = ry * breath * np.sin(streak_ts)
                spx = PALM_X + sx + slx * ct - sly * st
                spy = PALM_Y + sy + slx * st + sly * ct
                spts = np.stack([spx, spy], axis=1)
                glow.polyline(spts, COL_WHITE if k == 0 else col, 2, closed=False, alpha=215 if k == 0 else 165)
                aa.polyline(spts[-14:], COL_WHITE if k == 0 else col, 2, closed=False, alpha=210 if k == 0 else 155)
                glow.filled_circle(spx[-1], spy[-1], 3.0 if k == 0 else 2.2, COL_WHITE, 250)

    # --- B. Hero 3D Intertwined DNA Double Helix & AlphaFold 3 Protein Ribbon ---
    N_HELIX = 280
    s = np.linspace(0.0, 1.0, N_HELIX)
    axis_x = 1690.0 + 915.0 * s
    axis_y = (
        PALM_Y + 6.0
        - 175.0 * (s - 0.31)
        + 40.0 * np.sin(s * math.pi * 1.85 - 0.55)
        + 9.0 * np.sin(phase + s * 2 * math.pi)
    )

    env = np.sin(np.clip(s, 0.0, 1.0) * math.pi) ** 0.50
    pinch = 1.0 - 0.36 * np.exp(-((s - 0.30) / 0.11) ** 2)
    h_rad = (32.0 + 88.0 * env) * pinch

    theta = s * (5.4 * math.pi) - phase * 2.0
    nx, ny = -0.15, 0.988
    yA = axis_y + h_rad * np.sin(theta) * ny
    xA = axis_x + h_rad * np.sin(theta) * nx + 16.0 * np.cos(theta)
    zA = np.cos(theta)

    yB = axis_y + h_rad * np.sin(theta + math.pi) * ny
    xB = axis_x + h_rad * np.sin(theta + math.pi) * nx + 16.0 * np.cos(theta + math.pi)
    zB = np.cos(theta + math.pi)

    theta_g = s * (8.0 * math.pi) + phase * 1.0
    g_rad = h_rad * 0.48
    xG = axis_x + g_rad * np.sin(theta_g) * nx
    yG = axis_y + g_rad * np.sin(theta_g) * ny
    zG = np.cos(theta_g)

    if layer_mode == "back":
        n_rungs = 40
        rung_indices = np.linspace(8, N_HELIX - 8, n_rungs).astype(int)
        base_cols = [COL_VIOLET, COL_CYAN, COL_GOLD, COL_PINK]
        for idx_i, ri in enumerate(rung_indices):
            pulse = 0.62 + 0.38 * math.sin(phase * 2.0 - s[ri] * 4 * math.pi)
            bcol = base_cols[idx_i % 4]
            d_vis = 0.45 + 0.55 * abs(math.sin(theta[ri]))
            alp = int(np.clip(210 * d_vis * pulse * env[ri], 40, 240))
            mx = 0.5 * (xA[ri] + xB[ri])
            my = 0.5 * (yA[ri] + yB[ri])
            aa.line((xA[ri], yA[ri]), (mx, my), (195, 170, 255), 2, int(alp * 0.9))
            aa.line((mx, my), (xB[ri], yB[ri]), (120, 248, 236), 2, int(alp * 0.9))
            if d_vis > 0.30:
                glow.filled_circle(mx, my, 2.5 + 1.3 * pulse, bcol, int(alp))
                aa.filled_circle(xA[ri], yA[ri], 2.8, COL_WHITE, int(alp))
                aa.filled_circle(xB[ri], yB[ri], 2.8, COL_WHITE, int(alp))

        for xs, ys, zs, col_lo, col_hi in [
            (xA, yA, zA, (125, 100, 215), COL_VIOLET),
            (xB, yB, zB, (55, 185, 192), COL_CYAN),
            (xG, yG, zG, (175, 142, 92), COL_GOLD),
        ]:
            for i in range(N_HELIX - 1):
                zm = 0.5 * (zs[i] + zs[i + 1])
                if zm < 0.15:
                    t_z = np.clip((zm + 1.0) * 0.5, 0.0, 1.0)
                    c = tuple(int(col_lo[k] * (1 - t_z) + col_hi[k] * t_z) for k in range(3))
                    alp = int(np.clip((105 + 125 * t_z) * (0.40 + 0.60 * env[i]), 45, 225))
                    aa.line((xs[i], ys[i]), (xs[i + 1], ys[i + 1]), c, 2, alp)

    else:
        # FRONT LAYER: luminous sculptural ribbons + 3D molecular active-site ring + razor-sharp star spark!
        for xs, ys, zs, col_main, is_gold in [
            (xA, yA, zA, COL_VIOLET, False),
            (xB, yB, zB, COL_CYAN, False),
            (xG, yG, zG, COL_GOLD, True),
        ]:
            for i in range(N_HELIX - 1):
                if s[i] < 0.18:
                    continue
                zm = 0.5 * (zs[i] + zs[i + 1])
                if zm >= 0.05:
                    t_z = np.clip(zm, 0.0, 1.0)
                    c = tuple(int(col_main[k] * (1 - 0.58 * t_z) + 255 * 0.58 * t_z) for k in range(3))
                    th = 2 if is_gold else (4 if t_z > 0.55 else 3)
                    alp = int(np.clip((175 + 80 * t_z) * (0.42 + 0.58 * env[i]), 75, 255))
                    aa.line((xs[i], ys[i]), (xs[i + 1], ys[i + 1]), c, th, alp)
                    if not is_gold and t_z > 0.35:
                        glow.line((xs[i], ys[i]), (xs[i + 1], ys[i + 1]), col_main, 5, int(130 * t_z))

        # --- C. Rotating 3D Catalytic Hexagonal Molecular Ring + Sharp 4-Point Star Spark at Palm ---
        breath = 0.90 + 0.10 * math.sin(phase * 2.0)
        # Tight refined radial halo (less hazy blob, crisper jewel-like core!)
        yy, xx = np.mgrid[max(0, int(PALM_Y - 170)):min(H, int(PALM_Y + 170)),
                          max(0, int(PALM_X - 170)):min(W, int(PALM_X + 170))].astype(np.float32)
        d2 = (xx - PALM_X) ** 2 + (yy - PALM_Y) ** 2
        g_inner = np.exp(-d2 / (2.0 * (10.5 * breath) ** 2))
        g_mid = np.exp(-d2 / (2.0 * (34.0 * breath) ** 2))
        g_outer = np.exp(-d2 / (2.0 * (96.0 * breath) ** 2))
        roi = canvas_f32[int(yy[0, 0]):int(yy[-1, 0]) + 1, int(xx[0, 0]):int(xx[0, -1]) + 1]
        add_rgb = (
            g_inner[..., None] * np.array([255.0, 253.0, 255.0]) * 0.95
            + g_mid[..., None] * np.array([158.0, 178.0, 255.0]) * 0.44
            + g_outer[..., None] * np.array([96.0, 196.0, 240.0]) * 0.20
        )
        roi[:] = np.clip(roi + add_rgb, 0.0, 255.0)

        # 3D rotating aromatic/nucleotide hexagonal molecular ring cradled right above her palm!
        hex_r = 34.0 * breath
        tilt_x = 0.58
        rot_y = phase  # exact 1 full rev per 6.00s
        hex_pts = []
        for k in range(6):
            a3 = rot_y + k * (math.pi / 3.0)
            hx = hex_r * math.cos(a3)
            hz = hex_r * math.sin(a3)
            hy = hz * tilt_x - 10.0 * math.sin(a3 * 2.0)
            # Slight -12 deg tilt
            px = PALM_X + hx * 0.978 - hy * 0.208
            py = PALM_Y + hx * 0.208 + hy * 0.978
            hex_pts.append((px, py, hz))
        for k in range(6):
            p1 = hex_pts[k]
            p2 = hex_pts[(k + 1) % 6]
            aa.line((p1[0], p1[1]), (p2[0], p2[1]), COL_CYAN if k % 2 == 0 else COL_WHITE, 2, 225)
            # Atom node bead
            aa.filled_circle(p1[0], p1[1], 3.0, COL_WHITE if k % 2 == 0 else COL_GOLD, 245)

        # Crisp concentric catalytic rings
        for r_ring, r_col, rot_s in [(20.0, COL_WHITE, 1.0), (48.0, COL_CYAN, -1.0), (70.0, COL_VIOLET, 1.0)]:
            aa.circle(PALM_X, PALM_Y, r_ring * breath, r_col, 1, 175)
            ea = phase * rot_s * 2.0 + r_ring
            ex = PALM_X + r_ring * breath * math.cos(ea)
            ey = PALM_Y + r_ring * breath * math.sin(ea)
            glow.filled_circle(ex, ey, 3.0, COL_WHITE, 245)

        # Razor-sharp 4-pointed Gemini star diffraction flare (long thin needles!)
        ray_h = 112.0 * breath
        ray_v = 86.0 * breath
        ray_d = 42.0 * breath
        aa.line((PALM_X - ray_h, PALM_Y), (PALM_X + ray_h, PALM_Y), COL_WHITE, 1, 245)
        aa.line((PALM_X, PALM_Y - ray_v), (PALM_X, PALM_Y + ray_v), COL_WHITE, 1, 245)
        glow.line((PALM_X - ray_h * 0.55, PALM_Y), (PALM_X + ray_h * 0.55, PALM_Y), COL_WHITE, 2, 240)
        glow.line((PALM_X, PALM_Y - ray_v * 0.55), (PALM_X, PALM_Y + ray_v * 0.55), COL_WHITE, 2, 240)
        aa.line((PALM_X - ray_d, PALM_Y - ray_d), (PALM_X + ray_d, PALM_Y + ray_d), COL_CYAN, 1, 200)
        aa.line((PALM_X - ray_d, PALM_Y + ray_d), (PALM_X + ray_d, PALM_Y - ray_d), COL_VIOLET, 1, 200)
        aa.filled_circle(PALM_X, PALM_Y, 4.8 * breath, COL_WHITE, 255)

        # Subtle floating micro amino-acid / starlight sparkles around the helix
        rng_sp = np.random.default_rng(777)
        for sp_i in range(36):
            sx_b = rng_sp.uniform(1740, 2560)
            sy_b = rng_sp.uniform(265, 775)
            sp_ph = rng_sp.uniform(0, 2 * math.pi)
            tw = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(phase * 2.0 + sp_ph))
            drift_y = 6.0 * math.sin(phase + sp_ph)
            scol = [COL_WHITE, COL_CYAN, COL_VIOLET, COL_GOLD][sp_i % 4]
            glow.filled_circle(sx_b, sy_b + drift_y, 1.5 + 1.2 * tw, scol, int(215 * tw))

    # Mask back layer cleanly inside torn canvas; front layer softly over canvas+palm
    if layer_mode == "back":
        aa.alpha = np.clip(aa.alpha.astype(np.float32) * torn_mask, 0, 255).astype(np.uint8)
        glow.alpha = np.clip(glow.alpha.astype(np.float32) * torn_mask, 0, 255).astype(np.uint8)
    else:
        # Soft fade near very right torn edge only
        right_m = np.clip((2630.0 - np.arange(W, dtype=np.float32)) / 30.0, 0.0, 1.0)[None, :]
        aa.alpha = np.clip(aa.alpha.astype(np.float32) * right_m, 0, 255).astype(np.uint8)
        glow.alpha = np.clip(glow.alpha.astype(np.float32) * right_m, 0, 255).astype(np.uint8)

    # Soft bloom blur on glow buffer before additive composite
    glow_blur = cv2.GaussianBlur(glow.rgb, (0, 0), 3.6)
    glow_a = cv2.GaussianBlur(glow.alpha, (0, 0), 3.6).astype(np.float32)[..., None] * (0.72 / 255.0)
    canvas_f32[:] = np.clip(canvas_f32 + glow_blur.astype(np.float32) * glow_a, 0.0, 255.0)
    aa.composite_over(canvas_f32)


def draw_fig1_folding_funnel(canvas_f32, phase):
    """
    FIG. 01 // FOLDING FUNNEL · ΔG(φ,ψ)
    Top-left dark rectangular scientific simulation card (exact Ref 1 rhythm!).
    Features rotating 3D Ramachandran phase orbits + glowing folding energy contours
    spiraling smoothly into the native-state minimum at center!
    """
    x1, y1, x2, y2 = FIG1_BOX
    cw, ch = x2 - x1, y2 - y1

    # Soft drop shadow onto paper/canvas
    sh_mask = np.zeros((H, W), dtype=np.float32)
    sh_mask[y1 + 8:y2 + 8, x1 + 6:x2 + 6] = 1.0
    sh_blur = cv2.GaussianBlur(sh_mask, (0, 0), 10.0)
    canvas_f32 *= (1.0 - sh_blur[..., None] * 0.34)

    # Card dark obsidian surface + technical coordinate grid
    card = np.zeros((ch, cw, 3), dtype=np.float32)
    card[:] = np.array(COL_CARD_DARK, dtype=np.float32)
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    cx, cy = cw * 0.5, ch * 0.515

    # Subtle radial violet-cyan glow in center of funnel
    r_dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    card[:, :, 0] += np.exp(-(r_dist / 135.0) ** 2) * 20.0
    card[:, :, 1] += np.exp(-(r_dist / 120.0) ** 2) * 14.0
    card[:, :, 2] += np.exp(-(r_dist / 150.0) ** 2) * 44.0

    # Faint technical grid
    grid = ((xx.astype(np.int32) % 24 == 0) | (yy.astype(np.int32) % 24 == 0))
    card[grid] += np.array([8.0, 10.0, 20.0], dtype=np.float32)

    aa = AALayer(cw, ch)
    glow = AALayer(cw, ch)

    # Polar coordinate axes + concentric reference circles + 72-tick precision compass ring
    aa.line((18, cy), (cw - 18, cy), (76, 82, 126), 1, 110)
    aa.line((cx, 38), (cx, ch - 18), (76, 82, 126), 1, 110)
    for r_ref in [52, 98, 146, 174]:
        aa.circle(cx, cy, r_ref, (88, 94, 146), 1, 88)
    for ti in range(72):
        ta = (ti / 72.0) * 2 * math.pi + phase / 72.0
        r0_t = 167.0 if ti % 6 == 0 else 171.0
        p1 = (cx + r0_t * math.cos(ta), cy + r0_t * math.sin(ta))
        p2 = (cx + 175.0 * math.cos(ta), cy + 175.0 * math.sin(ta))
        aa.line(p1, p2, (132, 142, 198), 1, 145 if ti % 6 == 0 else 80)

    # Subtle conformational field vector dots spiraling inward toward native basin
    for ri_dot in range(18):
        ang_d = (ri_dot / 18.0) * 2 * math.pi + phase * 0.5
        for rad_d in [74, 122, 160]:
            dx_p = cx + rad_d * 1.05 * math.cos(ang_d)
            dy_p = cy + rad_d * 0.94 * math.sin(ang_d)
            aa.filled_circle(dx_p, dy_p, 1.3, (150, 178, 232), 140)

    # 3D Folding Energy Funnel / Ramachandran saddle-lobe phase curves (echoing Ref 1 & Ref 2!)
    # Outer double-lobe folding conformational basin + spiraling energy trajectories
    ts = np.linspace(0, 2 * math.pi, 180)
    for k, (r0, mod2, rot_dir, col, alp) in enumerate([
        (158.0, 0.14, 1.0, (124, 158, 224), 125),
        (134.0, 0.18, -1.0, COL_CYAN, 145),
        (110.0, 0.12, 1.0, (152, 128, 250), 160),
        (86.0, 0.08, -1.0, COL_VIOLET, 185),
        (62.0, 0.05, 1.0, COL_PINK, 195),
        (40.0, 0.03, -1.0, COL_CYAN, 220),
        (23.0, 0.02, 1.0, COL_WHITE, 235),
    ]):
        # Smooth organic folding contour with exact periodic rotation
        ang_shift = phase * rot_dir * 0.5 + k * 0.65
        rr = r0 * (1.0 + mod2 * np.cos(2.0 * (ts - ang_shift)) + 0.05 * np.sin(3.0 * ts + phase))
        px = cx + rr * np.cos(ts) * 1.08
        py = cy + rr * np.sin(ts) * 0.94
        aa.polyline(np.stack([px, py], axis=1), col, 1 if k < 4 else 2, closed=True, alpha=alp)

        # Smoothly orbiting conformational particle beads along each trajectory
        for b_i in range(2):
            bt = phase * rot_dir * (1 + (k % 2)) + k * 1.1 + b_i * math.pi
            br = r0 * (1.0 + mod2 * math.cos(2.0 * (bt - ang_shift)) + 0.05 * math.sin(3.0 * bt + phase))
            bx = cx + br * math.cos(bt) * 1.08
            by = cy + br * math.sin(bt) * 0.94
            glow.filled_circle(bx, by, 2.3 if k < 4 else 2.8, COL_WHITE if b_i == 0 else col, 225)

    # Two distinct α-helix & β-sheet local-minimum saddle basins (upper & lower, echoing Ref 1's dual eddies!)
    for sign_y, b_col in [(-1.0, COL_CYAN), (1.0, COL_PINK)]:
        bx0 = cx + 10.0 * math.sin(phase) * sign_y
        by0 = cy + sign_y * 102.0
        for r_lobe in [16.0, 28.0, 40.0]:
            lt = np.linspace(0, 2 * math.pi, 72)
            lx = bx0 + r_lobe * 1.32 * np.cos(lt + phase * 0.5 * sign_y)
            ly = by0 + r_lobe * 0.68 * np.sin(lt + phase * 0.5 * sign_y)
            aa.polyline(np.stack([lx, ly], axis=1), b_col, 1, closed=True, alpha=145)
        glow.filled_circle(bx0, by0, 3.0, COL_WHITE, 220)

    # Glowing native-state global minimum core at center (ΔG min)
    core_b = 0.88 + 0.12 * math.sin(phase * 2.0)
    glow.filled_circle(cx, cy, 11.0 * core_b, COL_VIOLET, 210)
    aa.circle(cx, cy, 15.0 * core_b, COL_WHITE, 2, 235)
    aa.filled_circle(cx, cy, 4.5 * core_b, COL_WHITE, 255)

    # Soft bloom + composite inside card
    gb = cv2.GaussianBlur(glow.rgb, (0, 0), 3.0)
    ga = cv2.GaussianBlur(glow.alpha, (0, 0), 3.0).astype(np.float32)[..., None] * (0.75 / 255.0)
    card = np.clip(card + gb.astype(np.float32) * ga, 0.0, 255.0)
    aa.composite_over(card)

    # Crisp frame & mono technical headers
    card_pil = Image.fromarray(np.clip(card, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(card_pil)
    d.rectangle([(0, 0), (cw - 1, ch - 1)], outline=(128, 126, 172, 190), width=1)
    draw_text_2x(card_pil, (18, 14), "FIG. 01 // ΔG(φ,ψ) FOLDING FUNNEL", FONT_MONO, 11, (200, 204, 238, 220), tracking=0.4)
    draw_text_2x(card_pil, (cw - 18, 14), "NATIVE BASIN · RMSD 0.86 Å", FONT_MONO, 10, (124, 218, 216, 205), anchor="rt", tracking=0.4)

    canvas_f32[y1:y2, x1:x2] = np.array(card_pil, dtype=np.float32)[:, :, :3]


def draw_fig3_plots_card(canvas_f32, phase):
    """
    FIG. 03 // pLDDT CONVERGENCE & ALPHAGENOME SPECTRUM
    Bottom-left cream millimeter graph-paper card (exact Ref 1 & Ref 2 signature!).
    Top subplot: live animated AlphaFold pLDDT convergence curve + confidence envelope.
    Bottom subplot: live animated AlphaGenome base-pair regulatory bar spectrum + 3 swatch legend + Q.E.D.
    """
    x1, y1, x2, y2 = FIG3_BOX
    cw, ch = x2 - x1, y2 - y1

    # Soft drop shadow
    sh_mask = np.zeros((H, W), dtype=np.float32)
    sh_mask[y1 + 8:y2 + 8, x1 + 6:x2 + 6] = 1.0
    sh_blur = cv2.GaussianBlur(sh_mask, (0, 0), 9.0)
    canvas_f32 *= (1.0 - sh_blur[..., None] * 0.28)

    # Cream millimeter graph-paper background
    card = np.zeros((ch, cw, 3), dtype=np.float32)
    card[:] = np.array(COL_CARD_LIGHT, dtype=np.float32)
    yy, xx = np.mgrid[0:ch, 0:cw]
    grid_fine = ((xx % 12 == 0) | (yy % 12 == 0))
    grid_major = ((xx % 60 == 0) | (yy % 60 == 0))
    card[grid_fine] = card[grid_fine] * 0.968 + np.array([180.0, 178.0, 202.0]) * 0.032
    card[grid_major] = card[grid_major] * 0.935 + np.array([162.0, 158.0, 192.0]) * 0.065

    aa = AALayer(cw, ch)

    # --- Top Subplot: pLDDT / Atomic Folding Convergence Curve ---
    px1, py1, px2, py2 = 46, 52, cw - 34, 212
    pw, ph = px2 - px1, py2 - py1

    # Shaded confidence band (pLDDT > 90 native region)
    band_y1 = int(py1 + ph * 0.20)
    band_y2 = int(py1 + ph * 0.66)
    card[band_y1:band_y2, px1:px2] = (
        card[band_y1:band_y2, px1:px2] * 0.92 + np.array([218.0, 214.0, 238.0]) * 0.08
    )

    # Axes & dashed reference threshold line
    aa.line((px1, py1), (px1, py2), (58, 56, 80), 1, 210)
    aa.line((px1, py2), (px2, py2), (58, 56, 80), 1, 210)
    # Dashed threshold line at y = band_y1
    for dx in range(px1, px2 - 4, 8):
        aa.line((dx, band_y1), (min(px2, dx + 4), band_y1), (110, 106, 138), 1, 145)

    # Two smooth analytical curves (mirroring Ref 1's crossing dark + violet curves!)
    ns = 120
    u = np.linspace(0.0, 1.0, ns)
    # Curve 1 (dark ink): baseline RMSD energy decay / homology limit
    y_base = py2 - ph * (0.14 + 0.34 * (u ** 1.15) + 0.03 * np.sin(u * 4.5 - phase))
    # Curve 2 (vivid Gemini violet): AlphaFold 3 diffusion accuracy soaring exponentially to 98.4%!
    y_af = py2 - ph * (0.12 + 0.78 * (u ** 2.35) + 0.025 * np.sin(u * 6.0 - phase * 2.0) * u)
    # Slight smooth vertical ripple so the plot feels alive yet scientific
    pts_base = np.stack([px1 + u * pw, y_base], axis=1)
    pts_af = np.stack([px1 + u * pw, y_af], axis=1)

    aa.polyline(pts_base, (36, 38, 58), 2, closed=False, alpha=210)
    aa.polyline(pts_af, (124, 84, 244), 2, closed=False, alpha=245)

    # Traveling cyan highlight pulse gliding smoothly along AlphaFold curve (exact 6s period!)
    scan_u = (phase / (2 * math.pi)) % 1.0
    scan_idx = int(scan_u * (ns - 1))
    i0 = max(0, scan_idx - 10)
    i1 = min(ns, scan_idx + 2)
    if i1 - i0 >= 2:
        aa.polyline(pts_af[i0:i1], (38, 198, 186), 3, closed=False, alpha=230)
    # Glowing peak marker dot at right end + moving scan bead
    aa.filled_circle(pts_af[-1, 0], pts_af[-1, 1], 4.2, (124, 84, 244), 255)
    aa.filled_circle(pts_af[-1, 0], pts_af[-1, 1], 2.0, COL_WHITE, 255)
    aa.filled_circle(pts_af[scan_idx, 0], pts_af[scan_idx, 1], 3.2, (38, 198, 186), 240)

    # --- Bottom Subplot: AlphaGenome 1Mb Base-Pair Regulatory Spectrum Bars ---
    bx1, by_base, bx2, bh_max = 46, 344, cw - 34, 96
    aa.line((bx1, by_base), (bx2, by_base), (58, 56, 80), 1, 210)
    n_bars = 44
    bar_cols = [(126, 86, 242), (42, 44, 68), (40, 192, 180), (222, 92, 158)]
    for i in range(n_bars):
        frac = i / (n_bars - 1)
        bx = bx1 + frac * (bx2 - bx1)
        # Power-law envelope + lively periodic regulatory attention wave (seamless 6s loop!)
        env = 0.92 - 0.56 * (frac ** 0.9)
        wave = 0.72 + 0.28 * math.sin(phase * 2.0 - frac * 4 * math.pi + (i % 5) * 0.7)
        h_bar = max(8.0, bh_max * env * wave)
        bcol = bar_cols[i % 4]
        aa.line((bx, by_base), (bx, by_base - h_bar), bcol, 2, 225)
        aa.filled_circle(bx, by_base - h_bar, 2.1, bcol, 245)

    # Subtle trend envelope line across bar tops
    env_pts = [
        (bx1 + (i / (n_bars - 1)) * (bx2 - bx1), by_base - bh_max * (0.94 - 0.58 * ((i / (n_bars - 1)) ** 0.9)))
        for i in range(n_bars)
    ]
    aa.polyline(env_pts, (120, 116, 152), 1, closed=False, alpha=130)

    aa.composite_over(card)

    # Crisp border, headers, 3 color-swatch legend dashes, and bottom-right Q.E.D. / 1.0 Å
    card_pil = Image.fromarray(np.clip(card, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(card_pil)
    d.rectangle([(0, 0), (cw - 1, ch - 1)], outline=(140, 138, 166, 175), width=1)
    # 3 color-swatch legend bars at bottom-left (exact Ref 1 & Ref 2 signature!)
    ly = ch - 34
    d.rectangle([(46, ly), (112, ly + 8)], fill=(24, 26, 46, 255))
    d.rectangle([(120, ly), (168, ly + 8)], fill=(134, 94, 246, 255))
    d.rectangle([(176, ly), (212, ly + 8)], fill=(54, 206, 192, 255))

    draw_text_2x(card_pil, (24, 16), "FIG. 03 // pLDDT CONVERGENCE & GENOME SPECTRUM", FONT_MONO, 10, (52, 50, 74, 225), tracking=0.4)
    draw_text_2x(card_pil, (54, ch - 19), "CASP · 98.4%", FONT_MONO, 9, (68, 66, 92, 215), tracking=0.5)
    draw_text_2x(card_pil, (cw - 32, ch - 22), "Q.E.D.", FONT_MONO, 10, (44, 42, 66, 230), anchor="rt", tracking=0.6)

    canvas_f32[y1:y2, x1:x2] = np.array(card_pil, dtype=np.float32)[:, :, :3]


def draw_cryoem_window(canvas_f32, cryoem_base, phase):
    """
    CRYO-EM // 1.0 Å DENSITY
    Crisp thin-bordered dark wireframe cutout window over Gemini's flowing sleeve/hair,
    animated with subtle pulsing electron-density contour isolines!
    """
    x1, y1, x2, y2 = CRYO_BOX
    cw, ch = x2 - x1, y2 - y1
    card = cryoem_base.astype(np.float32).copy()

    aa = AALayer(cw, ch)
    # Subtle animated electron-density isoline wave sweeping across the cutout
    scan_x = ((phase / (2 * math.pi)) * cw) % cw
    aa.line((scan_x, 0), (scan_x, ch), COL_CYAN, 1, 95)
    # Delicate pulsing density contour rings around her hair/sleeve edge
    cx, cy = cw * 0.36, ch * 0.56
    for r_i, rad in enumerate([26.0, 48.0, 72.0]):
        rr = rad + 4.0 * math.sin(phase * 2.0 - r_i * 1.1)
        aa.circle(cx, cy, rr, COL_CYAN if r_i % 2 == 0 else COL_VIOLET, 1, 105)
    aa.composite_over(card)

    pil = Image.fromarray(np.clip(card, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(pil)
    d.rectangle([(0, 0), (cw - 1, ch - 1)], outline=(212, 222, 248, 215), width=1)
    draw_text_2x(pil, (cw - 10, 9), "CRYO-EM // 1.0 Å DENSITY", FONT_MONO, 9, (210, 226, 250, 220), anchor="rt", tracking=0.4)

    canvas_f32[y1:y2, x1:x2] = np.array(pil, dtype=np.float32)[:, :, :3]


def draw_global_registration_and_footer(canvas_f32, phase):
    """
    Continuous razor-thin 1px anti-aliased registration crosshairs intersecting directly
    at Gemini's glowing palm spark + subtle rotating disc ticks + bottom-center frosted
    equation banner: `·  ·   RMSD < 1.0 Å   ·  ·`
    """
    aa = AALayer(W, H)

    # 1. Subtle rotating fine calibration ticks along giant spotlight disc rim
    for i in range(36):
        ang = (i / 36.0) * 2 * math.pi + phase * (1.0 / 6.0)  # wait: keep exact integer period!
    # Exact seamless loop: 36 symmetric ticks rotating by 1/36 rev = 2π/36 over 6.00s -> 100% seamless!
    tick_shift = (phase / 36.0)
    for i in range(36):
        ang = (i / 36.0) * 2 * math.pi + tick_shift
        r_in = DISC_R - (11.0 if i % 3 == 0 else 6.0)
        r_out = DISC_R - 1.5
        p1 = (DISC_CX + r_in * math.cos(ang), DISC_CY + r_in * math.sin(ang))
        p2 = (DISC_CX + r_out * math.cos(ang), DISC_CY + r_out * math.sin(ang))
        aa.line(p1, p2, (148, 144, 182), 1, 120 if i % 3 == 0 else 72)

    # 2. Continuous razor-thin global crosshairs through Gemini's palm spark (PALM_X, PALM_Y)!
    # Horizontal line spanning full 2816px width
    aa.line((0, PALM_Y), (W, PALM_Y), (204, 198, 245), 1, 108)
    # Vertical line spanning full 1024px height
    aa.line((PALM_X, 0), (PALM_X, H), (204, 198, 245), 1, 92)
    # Iconic long diagonal construction vector passing from FIG.01 center -> Palm spark -> bottom-right edge (exact Ref 1 motif!)
    f1_cx = 0.5 * (FIG1_BOX[0] + FIG1_BOX[2])
    f1_cy = 0.5 * (FIG1_BOX[1] + FIG1_BOX[3])
    dx = PALM_X - f1_cx
    dy = PALM_Y - f1_cy
    aa.line((f1_cx - dx * 0.4, f1_cy - dy * 0.4), (PALM_X + dx * 0.7, PALM_Y + dy * 0.7), (196, 190, 240), 1, 78)

    aa.composite_over(canvas_f32)

    # 3. Bottom-Center Translucent Frosted Formula Banner: `· ·  RMSD < 1.0 Å  · ·`
    # Soft translucent dark editorial gradient bar at bottom center (matching Ref 1 & Ref 2)
    by1, by2 = 888, 994
    bx1, bx2 = 820, 1780
    yy, xx = np.mgrid[by1:by2, bx1:bx2].astype(np.float32)
    # Smooth horizontal feather + subtle top/bottom fade
    fx = np.clip(1.0 - ((xx - 1300.0) / 480.0) ** 2, 0.0, 1.0) ** 0.75
    fy = np.sin(np.clip((yy - by1) / (by2 - by1), 0.0, 1.0) * math.pi) ** 0.55
    band_a = fx * fy * 0.56
    roi = canvas_f32[by1:by2, bx1:bx2]
    roi[:] = roi * (1.0 - band_a[..., None]) + np.array([10.0, 12.0, 26.0]) * band_a[..., None]

    # Crisp white serif formula + subtle flanking dots
    txt_pil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Soft drop shadow for legibility over Gemini's skirt/hair
    draw_text_2x(txt_pil, (1302, 943), "·  ·   RMSD < 1.0 Å   ·  ·", FONT_SERIF_BOLD, 44, (8, 10, 24, 190), anchor="mm", tracking=1.0)
    draw_text_2x(txt_pil, (1300, 941), "·  ·   RMSD < 1.0 Å   ·  ·", FONT_SERIF_BOLD, 44, (252, 250, 255, 252), anchor="mm", tracking=1.0)
    alpha_paste_rgba(canvas_f32, np.array(txt_pil, dtype=np.uint8))


# ---------------------------------------------------------------------------
# Full Frame Assembly
# ---------------------------------------------------------------------------
class BannerRenderer:
    def __init__(self):
        t0 = time.time()
        print("Preparing clean Gemini hero matte...")
        self.hero_rgba = prepare_hero_rgba()
        print("Warping hero onto 2816x1024 canvas (sub-pixel Lanczos)...")
        self.hero_canvas = warp_rgba_subpixel(self.hero_rgba, W, H, HERO_X0, HERO_Y0, scale=HERO_SCALE)
        print("Building 1:1 in-place FIG. 02 // SILVERPOINT & CRYO-EM wireframe lenses from hero_canvas...")
        self.fig2_rgba = build_silverpoint_lens(self.hero_canvas)
        self.cryoem_base = build_cryoem_wireframe_base(self.hero_canvas)
        print("Building static editorial backdrop (paper + torn canvas + disc + typography)...")
        self.backdrop, self.torn_mask, self.headline_rgba = build_static_backdrop()

        # Precompute subtle drop shadow mask for FIG. 02 card
        x1, y1, x2, y2 = FIG2_BOX
        sh = np.zeros((H, W), dtype=np.float32)
        sh[y1 + 6:y2 + 6, x1 + 5:x2 + 5] = 1.0
        self.fig2_shadow = cv2.GaussianBlur(sh, (0, 0), 8.0)

        # Precompute subtle palm rim-light mask on hero's outstretched hand
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d_hand = np.sqrt((xx - PALM_X) ** 2 + (yy - (PALM_Y + 28.0)) ** 2)
        self.hand_rim = np.exp(-(d_hand / 165.0) ** 2) * (self.hero_canvas[:, :, 3].astype(np.float32) / 255.0)

        # Precompute subtle 1:1 print grain bank (12 cyclic noise patterns for gentle living texture)
        rng = np.random.default_rng(9001)
        self.grain_bank = [rng.normal(0, 1.5, (H, W, 1)).astype(np.float32) for _ in range(12)]
        print(f"Renderer initialized in {time.time() - t0:.2f}s (PALM = {PALM_X:.1f}, {PALM_Y:.1f})")

    def render_frame(self, frame_idx):
        phase = (2.0 * math.pi * frame_idx) / N_FRAMES
        canvas = self.backdrop.copy()

        # 1. Back-layer 3D Protein/DNA Helix + Orbital Folding Streamlines (passes behind Gemini's sleeve/hand)
        draw_hero_biology_3d(canvas, self.torn_mask, phase, layer_mode="back")

        # 2. Hero Character (Neon Catgirl Gemini — rock-solid editorial print crispness!)
        alpha_paste_rgba(canvas, self.hero_canvas)

        # Subtle bioluminescent palm rim-light kissing her outstretched hand & sleeve
        rim_pulse = 0.20 + 0.08 * math.sin(phase * 2.0)
        canvas[:] = np.clip(
            canvas + self.hand_rim[..., None] * np.array([115.0, 210.0, 255.0]) * rim_pulse,
            0.0, 255.0
        )

        # 3. Front-layer 3D Helix Strands + Radiant Catalytic Active-Site Star-Spark OVER her palm!
        draw_hero_biology_3d(canvas, self.torn_mask, phase, layer_mode="front")

        # 3b. Crisp Foreground Lower-Right Editorial Headline (always sharp above orbitals!)
        alpha_paste_rgba(canvas, self.headline_rgba)

        # 4. Floating Layered Editorial Widgets
        draw_fig1_folding_funnel(canvas, phase)
        draw_fig3_plots_card(canvas, phase)

        # FIG. 02 // SILVERPOINT (overlapping right beside Gemini's shoulder & over FIG.01/FIG.03 seam!)
        canvas *= (1.0 - self.fig2_shadow[..., None] * 0.28)
        alpha_paste_rgba(canvas, self.fig2_rgba, FIG2_BOX[0], FIG2_BOX[1])

        # CRYO-EM // 1.0 Å DENSITY dark wireframe cutout window
        draw_cryoem_window(canvas, self.cryoem_base, phase)

        # 5. Global 1px Registration Crosshairs + Rotating Disc Ticks + Bottom Equation Banner
        draw_global_registration_and_footer(canvas, phase)

        # 6. True 1:1 Native-Resolution Fine Print Grain
        canvas = np.clip(canvas + self.grain_bank[frame_idx % len(self.grain_bank)], 0.0, 255.0)
        return canvas.astype(np.uint8)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true", help="Render 4 key frames for visual inspection")
    parser.add_argument("--render", action="store_true", help="Render full 180-frame 6s seamless loop MP4 + 18s showcase + poster PNG")
    args = parser.parse_args()

    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    renderer = BannerRenderer()

    if args.preview or not args.render:
        for fi in [0, 45, 90, 135]:
            t0 = time.time()
            rgb = renderer.render_frame(fi)
            out_jpg = PREVIEW_DIR / f"frame_{fi:03d}.jpg"
            cv2.imwrite(str(out_jpg), cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
            print(f"Preview frame {fi:03d} saved -> {out_jpg} ({time.time() - t0:.2f}s)")

    if args.render:
        loop_mp4 = OUT_DIR / "gemini_biology_2816x1024_loop.mp4"
        showcase_mp4 = OUT_DIR / "gemini_biology_18s_showcase.mp4"
        poster_png = OUT_DIR / "gemini_biology_poster.png"

        cmd = [
            "ffmpeg", "-y",
            "-f", "rawvideo",
            "-vcodec", "rawvideo",
            "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}",
            "-r", str(FPS),
            "-i", "-",
            "-c:v", "libx264",
            "-preset", "slow",
            "-crf", "14",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(loop_mp4),
        ]
        print(f"Encoding {N_FRAMES} frames -> {loop_mp4} ...")
        t_start = time.time()
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        for fi in range(N_FRAMES):
            rgb = renderer.render_frame(fi)
            if fi == 30:
                cv2.imwrite(str(poster_png), cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
            proc.stdin.write(rgb.tobytes())
            if (fi + 1) % 30 == 0 or fi == N_FRAMES - 1:
                elapsed = time.time() - t_start
                print(f"  Frame {fi + 1:3d}/{N_FRAMES} ({elapsed:.1f}s elapsed)")
        proc.stdin.close()
        stderr = proc.stderr.read().decode("utf-8", errors="replace")
        ret = proc.wait()
        if ret != 0:
            print("FFMPEG ERROR:\n", stderr[-2000:])
            sys.exit(ret)

        # Create 3x seamless looped 18s showcase copy (stream copy, zero re-encoding loss!)
        subprocess.run(
            ["ffmpeg", "-y", "-stream_loop", "2", "-i", str(loop_mp4), "-c", "copy", "-movflags", "+faststart", str(showcase_mp4)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        print(f"DONE in {time.time() - t_start:.1f}s!")
        print(f"  Loop MP4:     {loop_mp4} ({loop_mp4.stat().st_size / 1e6:.2f} MB)")
        print(f"  18s Showcase: {showcase_mp4} ({showcase_mp4.stat().st_size / 1e6:.2f} MB)")
        print(f"  Poster PNG:   {poster_png} ({poster_png.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
