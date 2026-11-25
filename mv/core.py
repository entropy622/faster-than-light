"""Core cinema rendering primitives for 'Faster Than Light' (2026 Singularity Ensemble PV)."""
import json, math, os
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
AUDIO_DIR = ROOT / "audio"
OUT = ROOT / "out"
PREV = ROOT / "preview"

META = json.loads((AUDIO_DIR / "ftl_meta.json").read_text(encoding="utf-8"))
DURATION = float(META["duration"])
BPM = float(META["bpm"])
BAR4 = float(META["bar4"])
BEAT = float(META["beat"])
LYRICS = META["lyrics"]

# Deep-space cinema palette (RGB 0..1)
BG_VOID = (0.015, 0.025, 0.055)
STAR_WHITE = (0.94, 0.96, 1.00)
ICE_CYAN = (0.42, 0.84, 1.00)
WARM_GOLD = (1.00, 0.82, 0.46)

# Signature colors for the 7 ZipZipPipe AI ensemble members
COL_GPT = (0.86, 0.88, 0.98)       # silver-lavender white dragon
COL_CLAUDE = (0.93, 0.52, 0.30)    # warm Claude amber-orange
COL_GEMINI = (0.64, 0.46, 0.98)    # purple-blue starlight catgirl
COL_DEEPSEEK = (0.28, 0.74, 0.98)  # ocean bioluminescent cyan whale
COL_KIMI = (0.56, 0.68, 0.98)      # moonlit silver-indigo
COL_QWEN = (0.30, 0.90, 0.84)      # aurora orbital teal
COL_GROK = (1.00, 0.62, 0.24)      # crimson-gold overdrive

ALL_AI_COLS = [COL_GPT, COL_CLAUDE, COL_GEMINI, COL_DEEPSEEK, COL_KIMI, COL_QWEN, COL_GROK]


def clamp(x, a=0.0, b=1.0):
    return a if x < a else (b if x > b else x)


def lerp(a, b, u):
    return a + (b - a) * u


def ramp(t, a, b):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return clamp((t - a) / (b - a))


def ease_out(u):
    u = clamp(u)
    return 1.0 - (1.0 - u) ** 3


def ease_in(u):
    u = clamp(u)
    return u ** 3


def ease_io(u):
    u = clamp(u)
    return 3.0 * u * u - 2.0 * u * u * u


def hash01(*vals):
    h = 2166136261
    for v in vals:
        h ^= int(v * 1000003) & 0xFFFFFFFF
        h = (h * 16777619) & 0xFFFFFFFF
    return (h & 0xFFFFFF) / float(0x1000000)


def new_canvas(col=BG_VOID):
    c = np.empty((H, W, 3), np.float32)
    c[..., 0], c[..., 1], c[..., 2] = col
    return c


def to_u8(c):
    return (np.clip(c, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)


# ---------------------------------------------------------------- fonts & crisp glowing typography
def _find_font(candidates):
    for p in candidates:
        if os.path.exists(p):
            return p
    return r"C:\Windows\Fonts\arial.ttf"


FONT_PATHS = {
    "serif": _find_font([
        r"C:\Windows\Fonts\NotoSerifSC-VF.ttf",
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\STSONG.TTF",
    ]),
    "sans": _find_font([
        r"C:\Windows\Fonts\NotoSansSC-VF.ttf",
        r"C:\Windows\Fonts\segoeuil.ttf",
        r"C:\Windows\Fonts\msyhl.ttc",
    ]),
    "en_light": _find_font([
        r"C:\Windows\Fonts\segoeuil.ttf",
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\NotoSerifSC-VF.ttf",
    ]),
    "mono": _find_font([
        r"C:\Windows\Fonts\CascadiaMono.ttf",
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\lucon.ttf",
    ]),
}


@lru_cache(maxsize=64)
def _font(kind, size):
    return ImageFont.truetype(FONT_PATHS.get(kind, FONT_PATHS["sans"]), size)


@lru_cache(maxsize=512)
def text_rgba(text, size, kind="en_light", col=STAR_WHITE, tracking=0, glow=0.0):
    """Render premultiplied float32 RGBA text with optional subtle halo glow."""
    f = _font(kind, size)
    pad = max(16, int(size * 0.45))
    # Measure width with optional letter-spacing (tracking)
    if tracking > 0:
        advs = [int(f.getlength(ch)) + tracking for ch in text]
        tw = max(4, sum(advs) - tracking)
    else:
        tw = max(4, int(f.getlength(text)) + 4)
    bbox = f.getbbox(text) or (0, 0, tw, size)
    th = max(size, bbox[3] - min(0, bbox[1]) + 8)
    iw, ih = tw + pad * 2, th + pad * 2

    mask = Image.new("L", (iw, ih), 0)
    dr = ImageDraw.Draw(mask)
    y0 = pad - min(0, bbox[1])
    if tracking > 0:
        x = pad
        for ch in text:
            dr.text((x, y0), ch, fill=255, font=f)
            x += int(f.getlength(ch)) + tracking
    else:
        dr.text((pad, y0), text, fill=255, font=f)

    a = np.asarray(mask, dtype=np.float32) / 255.0
    rgb_col = np.array(col, dtype=np.float32)[None, None, :]
    out = np.zeros((ih, iw, 4), np.float32)

    if glow > 0.01:
        k = max(5, int(size * 0.35) | 1)
        ga = cv2.GaussianBlur(a, (k, k), size * 0.14) * glow
        out[..., :3] = rgb_col * np.clip(a + ga * 0.85, 0, 1.3)[..., None]
        out[..., 3] = np.clip(a + ga * 0.65, 0, 1.0)
    else:
        out[..., :3] = rgb_col * a[..., None]
        out[..., 3] = a
    return out


def put(c, rgba, x, y, scale=1.0, alpha=1.0, anchor=(0.5, 0.5), mode="over"):
    """Composite premultiplied float32 RGBA onto canvas c."""
    if alpha <= 0.002 or scale <= 0.002:
        return
    h, w = rgba.shape[:2]
    if abs(scale - 1.0) > 1e-3:
        nw, nh = max(1, int(round(w * scale))), max(1, int(round(h * scale)))
        interp = cv2.INTER_AREA if scale < 1.0 else cv2.INTER_LINEAR
        rgba = cv2.resize(rgba, (nw, nh), interpolation=interp)
        h, w = nh, nw
    x0 = int(round(x - w * anchor[0]))
    y0 = int(round(y - h * anchor[1]))
    x1, y1 = x0 + w, y0 + h
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(W, x1), min(H, y1)
    if cx1 <= cx0 or cy1 <= cy0:
        return
    sx0, sy0 = cx0 - x0, cy0 - y0
    sub = rgba[sy0:sy0 + (cy1 - cy0), sx0:sx0 + (cx1 - cx0)]
    dst = c[cy0:cy1, cx0:cx1]
    if mode == "add":
        dst[:] = np.clip(dst + sub[..., :3] * alpha, 0.0, 1.0)
    elif mode == "screen":
        src = np.clip(sub[..., :3] * alpha, 0.0, 1.0)
        dst[:] = 1.0 - (1.0 - dst) * (1.0 - src)
    else:
        a = sub[..., 3:4] * alpha
        dst[:] = np.clip(dst * (1.0 - a) + sub[..., :3] * alpha, 0.0, 1.0)


def draw_text(c, text, x, y, size=42, kind="en_light", col=STAR_WHITE, alpha=1.0,
              anchor=(0.5, 0.5), tracking=0, glow=0.35, scale=1.0, mode="over"):
    if alpha <= 0.003 or not text:
        return
    rgba = text_rgba(text, size, kind, tuple(round(v, 3) for v in col), tracking, round(glow, 2))
    put(c, rgba, x, y, scale=scale, alpha=alpha, anchor=anchor, mode=mode)


# ---------------------------------------------------------------- real 1080p video clip reader (fast sequential cache)
_VID_CACHE = {}


def _get_vid(rel_path):
    p = str(ASSETS / rel_path)
    if p not in _VID_CACHE:
        cap = cv2.VideoCapture(p)
        n = max(1, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)))
        fps = float(cap.get(cv2.CAP_PROP_FPS) or 30.0)
        _VID_CACHE[p] = [cap, n, fps, -999, None]
    return _VID_CACHE[p]


def draw_video(c, rel_path, t_local, t_min=0.0, t_max=None, speed=1.0, alpha=1.0,
               grade=None, mode="over", zoom=1.0, fit="cover", warp_blur=0.0):
    """Composite a real moving 1080p public-domain video frame cleanly onto canvas c."""
    if alpha <= 0.002:
        return
    p = ASSETS / rel_path
    if not p.exists():
        return
    ent = _get_vid(rel_path)
    cap, n, fps, last_f, last_rgb = ent
    dur_v = n / fps
    hi = min(dur_v - 0.1, t_max) if t_max is not None else max(0.2, dur_v - 0.1)
    lo = clamp(t_min, 0.0, max(0.0, hi - 0.1))
    span = max(0.1, hi - lo)
    tv = lo + ((t_local * speed) % span)
    fi = int(clamp(tv * fps, 0, n - 1))

    if fi == last_f and last_rgb is not None:
        rgb = last_rgb
    else:
        if fi != last_f + 1:
            cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
        ok, bgr = cap.read()
        if not ok or bgr is None:
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(lo * fps))
            ok, bgr = cap.read()
        if not ok or bgr is None:
            return
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
        ent[3] = fi
        ent[4] = rgb

    ih, iw = rgb.shape[:2]
    # Exact sub-pixel floating-point affine transform (ZERO integer-parity zoom jitter!)
    sc = (min(W / iw, H / ih) if fit == "contain" else max(W / iw, H / ih)) * float(zoom)
    M = np.float32([
        [sc, 0.0, W * 0.5 - iw * 0.5 * sc],
        [0.0, sc, H * 0.5 - ih * 0.5 * sc],
    ])
    bmode = cv2.BORDER_CONSTANT if fit == "contain" else cv2.BORDER_REPLICATE
    frame = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=bmode, borderValue=(0.0, 0.0, 0.0))

    if warp_blur > 0.01:
        frame = radial_warp_blur(frame, strength=warp_blur, steps=8)
    if grade is not None:
        frame = np.clip(frame * np.array(grade, np.float32)[None, None, :], 0.0, 1.0)
    if mode == "add":
        c[:] = np.clip(c + frame * alpha, 0.0, 1.0)
    elif mode == "screen":
        s = frame * alpha
        c[:] = 1.0 - (1.0 - c) * (1.0 - s)
    elif alpha >= 0.999:
        c[:] = frame
    else:
        c[:] = c * (1.0 - alpha) + frame * alpha


# ---------------------------------------------------------------- flat-cel 2D character loader + directional rim-lighting
@lru_cache(maxsize=16)
def load_char_rgba(rel_path):
    """Load flat-cel 2D transparent PNG as strictly premultiplied float32 RGBA (0..1), tightly cropped with margin."""
    p = ASSETS / rel_path
    data = np.fromfile(str(p), dtype=np.uint8)
    raw = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)
    if raw is None:
        return np.zeros((100, 100, 4), np.float32)
    if raw.shape[2] == 3:
        rgb = cv2.cvtColor(raw, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
        a = np.ones((raw.shape[0], raw.shape[1], 1), np.float32)
    else:
        rgb = cv2.cvtColor(raw[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
        a = raw[..., 3:4].astype(np.float32) / 255.0
    # Crop to non-transparent bounding box with clean 18px transparent rim-light margin (top/left/right) and 0px bottom gap
    ys, xs = np.nonzero(a[..., 0] > 0.06)
    if len(xs) > 0:
        x0, x1 = int(xs.min()), int(xs.max()) + 1
        y0, y1 = int(ys.min()), int(ys.max()) + 1
        rgb = rgb[y0:y1, x0:x1]
        a = a[y0:y1, x0:x1]
        pad = 18
        rgb = cv2.copyMakeBorder(rgb, pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0))
        a = cv2.copyMakeBorder(a[..., 0], pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=0.0)[..., None]
    # Strictly premultiply RGB by alpha
    out = np.concatenate([rgb * a, a], axis=2).astype(np.float32)
    return out


@lru_cache(maxsize=32)
def _char_rim_cached(rel_path, rim_dir, bottom_fade):
    """Precompute directional rim-light & bottom-fade masks once at native resolution (3x faster, zero shimmer!)."""
    im = load_char_rgba(rel_path)
    ih, iw = im.shape[:2]
    a = im[..., 3:4]
    sc_n = ih / 1000.0
    dx = int(round(rim_dir[0] * sc_n))
    dy = int(round(rim_dir[1] * sc_n))
    shift_a = np.zeros_like(a)
    sx0, sx1 = max(0, dx), min(iw, iw + dx)
    sy0, sy1 = max(0, dy), min(ih, ih + dy)
    tx0, tx1 = max(0, -dx), min(iw, iw - dx)
    ty0, ty1 = max(0, -dy), min(ih, ih - dy)
    shift_a[sy0:sy1, sx0:sx1] = a[ty0:ty1, tx0:tx1]
    rim_sharp = np.clip(a - shift_a, 0.0, 1.0)
    k = max(5, int(round(11 * sc_n)) | 1)
    rim_soft = cv2.GaussianBlur(rim_sharp[..., 0], (k, k), 3.6 * sc_n)[..., None] * a
    rim_comb = (rim_sharp * 0.78 + rim_soft * 0.52).astype(np.float32)

    if bottom_fade:
        vh = np.linspace(0.0, 1.0, ih, dtype=np.float32)[:, None, None]
        ff = (1.0 - 0.85 * np.clip((vh - 0.78) / 0.22, 0.0, 1.0)).astype(np.float32)
    else:
        ff = np.ones((1, 1, 1), np.float32)
    return (im[..., :3] * ff).astype(np.float32), (a * ff).astype(np.float32), (rim_comb * ff).astype(np.float32)


def draw_cel_char(c, rel_path, x, y, target_h=960, alpha=1.0,
                  ambient=(0.76, 0.80, 0.90), rim_col=ICE_CYAN, rim_dir=(10, 4),
                  rim_strength=0.85, bottom_fade=True, anchor=(0.5, 0.5), backlit=0.0, rot_deg=0.0):
    """Sub-pixel floating-point affine compositing of flat-cel 2D character with directional rim-light!
    ZERO integer-pixel quantization jitter, ZERO parity bounce, silky-smooth 30fps cinema motion.
    Supports optional rot_deg for zero-gravity floating/dancing sequences.
    """
    if alpha <= 0.003:
        return
    rgb_ff, a_ff, rim_ff = _char_rim_cached(rel_path, (int(rim_dir[0]), int(rim_dir[1])), bool(bottom_fade))
    ih, iw = rgb_ff.shape[:2]
    sc = float(target_h) / float(ih)
    amb = np.array(ambient, np.float32)[None, None, :] * (1.0 - 0.72 * float(backlit))
    rcol = np.array(rim_col, np.float32)[None, None, :]
    out = np.empty((ih, iw, 4), np.float32)
    out[..., :3] = np.clip(rgb_ff * amb + rim_ff * rcol * float(rim_strength), 0.0, 1.0)
    out[..., 3:4] = a_ff

    if abs(float(rot_deg)) > 1e-4:
        # Sub-pixel rotated affine around character anchor (pivot) directly into tight canvas ROI!
        px_src = iw * float(anchor[0])
        py_src = ih * float(anchor[1])
        M_full = cv2.getRotationMatrix2D((px_src, py_src), float(rot_deg), sc)
        M_full[0, 2] += float(x) - px_src
        M_full[1, 2] += float(y) - py_src
        corners = np.array([[0, 0, 1], [iw, 0, 1], [iw, ih, 1], [0, ih, 1]], dtype=np.float32)
        tc = corners @ M_full.T
        cx0 = max(0, int(math.floor(float(tc[:, 0].min()))) - 2)
        cy0 = max(0, int(math.floor(float(tc[:, 1].min()))) - 2)
        cx1 = min(W, int(math.ceil(float(tc[:, 0].max()))) + 2)
        cy1 = min(H, int(math.ceil(float(tc[:, 1].max()))) + 2)
        if cx1 <= cx0 or cy1 <= cy0:
            return
        M = M_full.astype(np.float32).copy()
        M[0, 2] -= cx0
        M[1, 2] -= cy0
    else:
        fx0 = float(x) - iw * sc * float(anchor[0])
        fy0 = float(y) - ih * sc * float(anchor[1])
        fx1 = fx0 + iw * sc
        fy1 = fy0 + ih * sc

        cx0 = max(0, int(math.floor(fx0)) - 1)
        cy0 = max(0, int(math.floor(fy0)) - 1)
        cx1 = min(W, int(math.ceil(fx1)) + 1)
        cy1 = min(H, int(math.ceil(fy1)) + 1)
        if cx1 <= cx0 or cy1 <= cy0:
            return
        # Exact sub-pixel floating-point affine warp directly into the tight canvas ROI (ZERO jitter!)
        M = np.float32([
            [sc, 0.0, fx0 - cx0],
            [0.0, sc, fy0 - cy0],
        ])

    warped = cv2.warpAffine(out, M, (cx1 - cx0, cy1 - cy0),
                            flags=cv2.INTER_LINEAR,
                            borderMode=cv2.BORDER_CONSTANT, borderValue=(0.0, 0.0, 0.0, 0.0))
    dst = c[cy0:cy1, cx0:cx1]
    a = np.clip(warped[..., 3:4] * float(alpha), 0.0, 1.0)
    dst[:] = np.clip(dst * (1.0 - a) + warped[..., :3] * float(alpha), 0.0, 1.0)


# ---------------------------------------------------------------- full-bleed widescreen image loader + Ken Burns
@lru_cache(maxsize=24)
def load_plate(rel_path):
    """Load an opaque widescreen image (assets/art/... or assets/nasa/...) as float32 RGB."""
    p = ASSETS / rel_path
    if not p.exists():
        # Graceful fallback dark star gradient if art is still generating
        im = np.zeros((1024, 1536, 3), np.float32)
        im[..., 2] = 0.08
        return im
    data = np.fromfile(str(p), dtype=np.uint8)
    bgr = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if bgr is None:
        return np.zeros((1024, 1536, 3), np.float32)
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0


def ken_burns(c, img, u, z0=1.02, z1=1.10, p0=(0.0, 0.0), p1=(0.0, 0.0), alpha=1.0,
              grade=None, mode="over", rot_deg=0.0):
    """Smooth cover-fill Ken Burns camera move (ZERO beat-pumping)."""
    if alpha <= 0.002:
        return
    ih, iw = img.shape[:2]
    eu = ease_io(u)
    z = lerp(z0, z1, eu)
    base_s = max(W / iw, H / ih) * z
    px = lerp(p0[0], p1[0], eu)
    py = lerp(p0[1], p1[1], eu)
    cx, cy = iw * 0.5 - px / base_s, ih * 0.5 - py / base_s
    M = cv2.getRotationMatrix2D((cx, cy), rot_deg * eu, base_s)
    M[0, 2] += W * 0.5 - cx
    M[1, 2] += H * 0.5 - cy
    warped = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if grade is not None:
        warped = np.clip(warped * np.array(grade, np.float32)[None, None, :], 0.0, 1.0)
    if mode == "add":
        c[:] = np.clip(c + warped * alpha, 0.0, 1.0)
    elif mode == "screen":
        s = warped * alpha
        c[:] = 1.0 - (1.0 - c) * (1.0 - s)
    elif alpha >= 0.999:
        c[:] = warped
    else:
        c[:] = c * (1.0 - alpha) + warped * alpha


def radial_warp_blur(img, strength=0.35, steps=10):
    """Fast radial zoom-streak blur for 'Nebula's blurring' / hyperspace approach."""
    if strength <= 0.01:
        return img
    acc = np.zeros_like(img)
    for i in range(steps):
        f = 1.0 + strength * (i / max(1, steps - 1))
        M = np.float32([[f, 0, W * 0.5 * (1 - f)], [0, f, H * 0.5 * (1 - f)]])
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return acc / float(steps)


# ---------------------------------------------------------------- vector overlay layer (TRUE 256-level LINE_AA + 1/16px sub-pixel!)
_SUB_SHIFT = 4
_SUB_MUL = float(1 << _SUB_SHIFT)


class Layer:
    """High-precision anti-aliased vector layer.
    Uses uint8 backing buffers so OpenCV's genuine 256-level cv2.LINE_AA runs (OpenCV silently disables LINE_AA on float32!)
    combined with shift=4 (1/16-pixel sub-pixel coordinates) for silky-smooth zero-aliasing curves & circles.
    """
    def __init__(self):
        self.img = np.zeros((H, W, 3), np.uint8)
        self.al = np.zeros((H, W), np.uint8)

    @staticmethod
    def _c8(col, a):
        s = clamp(float(a)) * 255.0
        return (int(clamp(col[0] * s, 0, 255)), int(clamp(col[1] * s, 0, 255)), int(clamp(col[2] * s, 0, 255)))

    @staticmethod
    def _a8(a):
        return int(clamp(float(a) * 255.0, 0, 255))

    def line(self, p0, p1, col, th=1, a=1.0):
        if a <= 0.004:
            return
        pt0 = (int(round(p0[0] * _SUB_MUL)), int(round(p0[1] * _SUB_MUL)))
        pt1 = (int(round(p1[0] * _SUB_MUL)), int(round(p1[1] * _SUB_MUL)))
        cv2.line(self.img, pt0, pt1, self._c8(col, a), max(1, int(th)), cv2.LINE_AA, _SUB_SHIFT)
        cv2.line(self.al, pt0, pt1, self._a8(a), max(1, int(th)), cv2.LINE_AA, _SUB_SHIFT)

    def circle(self, p, r, col, th=-1, a=1.0):
        if a <= 0.004 or r <= 0.1:
            return
        ctr = (int(round(p[0] * _SUB_MUL)), int(round(p[1] * _SUB_MUL)))
        ri = max(1, int(round(r * _SUB_MUL)))
        cv2.circle(self.img, ctr, ri, self._c8(col, a), th, cv2.LINE_AA, _SUB_SHIFT)
        cv2.circle(self.al, ctr, ri, self._a8(a), th, cv2.LINE_AA, _SUB_SHIFT)

    def rect(self, x0, y0, x1, y1, col, th=1, a=1.0):
        if a <= 0.004:
            return
        p0 = (int(round(x0 * _SUB_MUL)), int(round(y0 * _SUB_MUL)))
        p1 = (int(round(x1 * _SUB_MUL)), int(round(y1 * _SUB_MUL)))
        cv2.rectangle(self.img, p0, p1, self._c8(col, a), th, cv2.LINE_AA, _SUB_SHIFT)
        cv2.rectangle(self.al, p0, p1, self._a8(a), th, cv2.LINE_AA, _SUB_SHIFT)

    def polyline(self, pts, col, th=1, a=1.0, closed=False):
        if a <= 0.004 or len(pts) < 2:
            return
        arr = np.array([[int(round(x * _SUB_MUL)), int(round(y * _SUB_MUL))] for x, y in pts], np.int32)
        cv2.polylines(self.img, [arr], closed, self._c8(col, a), max(1, int(th)), cv2.LINE_AA, _SUB_SHIFT)
        cv2.polylines(self.al, [arr], closed, self._a8(a), max(1, int(th)), cv2.LINE_AA, _SUB_SHIFT)

    def comp(self, c, alpha=1.0, mode="over"):
        if alpha <= 0.002:
            return
        img_f = self.img.astype(np.float32) * (float(alpha) / 255.0)
        if mode == "add":
            c[:] = np.clip(c + img_f, 0.0, 1.0)
        else:
            a = np.clip(self.al.astype(np.float32) * (float(alpha) / 255.0), 0.0, 1.0)[..., None]
            c[:] = np.clip(c * (1.0 - a) + img_f, 0.0, 1.0)


# ---------------------------------------------------------------- cinema post-processing
_Y_NORM, _X_NORM = np.mgrid[0:H, 0:W].astype(np.float32)
_VIG_R = np.hypot((_X_NORM - W * 0.5) / (W * 0.62), (_Y_NORM - H * 0.5) / (H * 0.62))
_VIG_MASK = np.clip(1.0 - 0.42 * (_VIG_R ** 2.1), 0.35, 1.0)[..., None].astype(np.float32)


def add_anamorphic_flare(c, cx, cy, col=ICE_CYAN, strength=0.35, width=0.55):
    """Subtle Interstellar-style horizontal anamorphic optical streak."""
    if strength <= 0.005:
        return
    dy = np.abs(_Y_NORM - cy)
    dx = np.abs(_X_NORM - cx) / (W * width)
    band = np.exp(-dy / 7.5) * np.exp(-(dx ** 1.6)) * strength
    soft = np.exp(-dy / 45.0) * np.exp(-(dx ** 1.4)) * (strength * 0.35)
    f = (band + soft)[..., None] * np.array(col, np.float32)[None, None, :]
    c[:] = np.clip(c + f, 0.0, 1.0)


def post(c, t, bloom=0.32, grain=0.018, vig=0.75, flash=0.0, fade_black=0.0, letterbox=0.0):
    """Clean theatrical cinema grade: selective highlight bloom, soft vignette, fine grain."""
    if bloom > 0.01:
        sm = cv2.resize(c, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
        hi = np.clip(sm - 0.52, 0.0, None)
        gl = cv2.GaussianBlur(hi, (0, 0), 7.5)
        c[:] = np.clip(c + cv2.resize(gl, (W, H), interpolation=cv2.INTER_LINEAR) * bloom, 0.0, 1.0)
    if vig > 0.01:
        c[:] *= lerp(1.0, _VIG_MASK, vig)
    if grain > 0.001:
        rng = np.random.default_rng(int(t * FPS) * 7919 + 13)
        # True fine 1:1 1080p film grain (no blocky 2x2 INTER_NEAREST pixels!)
        g_fine = rng.normal(0.0, grain * 0.62, (H, W, 1)).astype(np.float32)
        c[:] = np.clip(c + g_fine, 0.0, 1.0)
    if flash > 0.003:
        c[:] = np.clip(c + flash * (1.0 - c * 0.4), 0.0, 1.0)
    if fade_black > 0.003:
        c[:] *= (1.0 - clamp(fade_black))
    if letterbox > 0.005:
        bh = int(round(68 * letterbox))
        if bh > 0:
            c[:bh, :] = 0.0
            c[H - bh:, :] = 0.0
    return c
