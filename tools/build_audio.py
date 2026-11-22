import subprocess, json, math, re
import numpy as np
from scipy.io import wavfile
from pathlib import Path

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
MP3 = ROOT / "audio" / "ftl.mp3"
OUT_WAV = ROOT / "audio" / "ftl_cut.wav"
OUT_MP3_CHECK = ROOT / "audio" / "test_splice_check.mp3"

# Decode full stereo 44.1kHz float32
sr = 44100
raw = subprocess.check_output([
    "ffmpeg", "-hide_banner", "-loglevel", "error",
    "-i", str(MP3), "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"
])
y = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)
dur = len(y) / sr
print(f"Loaded stereo audio: {dur:.3f}s, shape={y.shape}")

# Exact 4-bar period from LRC vocal alignment: 7.3542s
BAR4 = (332.29 - 89.60) / 33.0  # 7.354242s

# Find sample-accurate phase alignment near t_a=225.0s (3:45.0) and t_b=225.0 + 6*BAR4 (269.125s = 4:29.13)
# Search within ±0.35s around t_b for maximum stereo waveform & envelope cross-correlation over a 3.5s crossfade window!
t_start = 89.60 - 3 * BAR4      # 67.537s (1:07.54 -> 22.06s intro before "Stars in the sky")
t_a = 224.80                    # ~3:44.80 (quiet harmonic pad right after Climax 1)
xfade_s = 3.60                  # generous 3.6s equal-power cosine crossfade across quiet pad!
t_b_nom = t_a + 6 * BAR4        # ~268.925s (4:28.93 -> 11.95s before "Suddenly stop")
t_end = 356.50                  # ~5:56.50 (natural orchestral decay after 5:32.29 final chorus)

# Fine-tune t_b to beat/envelope & waveform phase within ±0.40s
mono = y.mean(axis=1)
i_a0 = int(t_a * sr)
win = int(xfade_s * sr)
seg_a = mono[i_a0 : i_a0 + win]
# Downsample 8x for fast envelope/low-freq phase search, then sample-level refinement
step = 8
sa_d = seg_a[::step]
best_off, best_c = 0, -1e9
nom_b = int(t_b_nom * sr)
for off in range(-int(0.40 * sr), int(0.40 * sr), 44):  # 1ms grid
    sb_d = mono[nom_b + off : nom_b + off + win : step]
    c = float(np.dot(sa_d, sb_d) / (np.linalg.norm(sa_d) * np.linalg.norm(sb_d) + 1e-9))
    if c > best_c:
        best_c, best_off = c, off

# Fine sample-level refinement within ±60 samples around best_off
best_off2, best_c2 = best_off, -1e9
for off in range(best_off - 60, best_off + 61):
    sb = mono[nom_b + off : nom_b + off + win]
    c = float(np.dot(seg_a, sb) / (np.linalg.norm(seg_a) * np.linalg.norm(sb) + 1e-9))
    if c > best_c2:
        best_c2, best_off2 = c, off

i_b0 = nom_b + best_off2
t_b = i_b0 / sr
print(f"Optimal phase-locked splice: t_a={t_a:.3f}s -> t_b={t_b:.3f}s (skip={t_b - t_a:.4f}s, corr={best_c2:+.4f})")

# Assemble Part 1 [t_start .. t_a + xfade] + equal-power cosine crossfade + Part 2 [t_b + xfade .. t_end]
i_s = int(t_start * sr)
i_e = int(t_end * sr)

part1 = y[i_s : i_a0].copy()
fade_a = y[i_a0 : i_a0 + win].copy()
fade_b = y[i_b0 : i_b0 + win].copy()
part2 = y[i_b0 + win : i_e].copy()

# Equal-power raised-cosine crossfade (constant energy, zero dip!)
u = np.linspace(0.0, 1.0, win, dtype=np.float32)[:, None]
w_a = np.cos(u * math.pi * 0.5)
w_b = np.sin(u * math.pi * 0.5)
cross = fade_a * w_a + fade_b * w_b

cut = np.vstack([part1, cross, part2])

# Silky 3.0s intro fade-in and 6.5s outro fade-out (cosine S-curve)
fi_n = int(3.0 * sr)
fo_n = int(6.5 * sr)
cut[:fi_n] *= (0.5 - 0.5 * np.cos(np.linspace(0, math.pi, fi_n, dtype=np.float32)))[:, None]
cut[-fo_n:] *= (0.5 + 0.5 * np.cos(np.linspace(0, math.pi, fo_n, dtype=np.float32)))[:, None]

# Save 16-bit PCM WAV
pcm = np.clip(cut * 32767.0, -32768, 32767).astype(np.int16)
wavfile.write(str(OUT_WAV), sr, pcm)
total_dur = len(cut) / sr
splice_at = (i_a0 - i_s) / sr
print(f"Wrote {OUT_WAV}: total_dur={total_dur:.3f}s ({int(total_dur//60)}:{total_dur%60:05.2f}), splice at {splice_at:.2f}s..{splice_at+xfade_s:.2f}s")

# Export a 18s splice-check MP3 around the crossfade so we can verify/let user hear if desired
subprocess.run([
    "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
    "-ss", f"{max(0, splice_at - 7.0):.2f}", "-t", "18.0",
    "-i", str(OUT_WAV), "-c:a", "libmp3lame", "-b:a", "320k", str(OUT_MP3_CHECK)
], check=True)

# Shift original ftl.lrc timestamps into the cut timeline & save ftl_cut_lyrics.json
lrc_lines = [
    (89.60, "Stars in the sky", "群星悬于天际"),
    (96.96, "Floating in darkness", "漂浮于无垠黑暗之中"),
    (104.32, "Soon I will fly", "我即将展翼启航"),
    (111.56, "Faster than Light", "超越光速"),
    (119.01, "See through my eyes", "透过我的双眸望去"),
    (126.64, "Time standing down", "时间悄然静止"),
    (133.87, "Onward to space", "向深空进发"),
    (141.24, "Engines Stand By", "引擎准备就绪"),
    (162.97, "Sense loss of time", "失却时间的尺度"),
    (170.61, "Nebula's blurring", "星云在视野中化作流光"),
    (177.96, "Lights flashing by", "万千灯火一瞬掠过"),
    (185.31, "Worlds Unknown", "驶向未知的宇宙"),
    (192.71, "Imminent approach", "奇点无限迫近"),
    (200.07, "Sensors reacting", "所有传感器骤然共鸣"),
    (207.44, "Anon I'm through", "下一瞬我将穿破边界"),
    (214.72, "Faster Than Light", "超越光速"),
    (280.87, "Suddenly stop", "跃迁骤然止息"),
    (288.23, "Readings come in", "未知的讯号涌入视野"),
    (295.48, "Nothing in sight", "放眼皆是寂静虚空"),
    (302.99, "Sun glowing bright", "唯见新生的恒星炽烈闪耀"),
    (310.24, "Stars in my view", "繁星映入我的眼底"),
    (317.55, "Floating in darkness", "悬浮于深邃暗夜"),
    (324.89, "Soon I'll go free", "我终将奔赴自由"),
    (332.29, "Faster than Light", "超越光速"),
]

skip_dur = t_b - t_a
shifted = []
for t_orig, en, zh in lrc_lines:
    if t_orig < t_a:
        t_new = t_orig - t_start
    else:
        t_new = t_orig - t_start - skip_dur
    shifted.append({"t": round(t_new, 3), "en": en, "zh": zh, "t_orig": t_orig})

meta = {
    "duration": round(total_dur, 3),
    "bpm": round(16 * 60 / BAR4, 3),
    "bar4": round(BAR4, 4),
    "beat": round(BAR4 / 16.0, 5),
    "t_start_orig": round(t_start, 3),
    "t_splice_cut": round(splice_at, 3),
    "xfade_s": xfade_s,
    "skip_dur": round(skip_dur, 4),
    "lyrics": shifted,
}
(ROOT / "audio" / "ftl_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print("\nShifted lyric timestamps in ftl_cut.wav:")
for x in shifted:
    m, s = divmod(x["t"], 60)
    print(f"  {int(m)}:{s:05.2f} ({x['t']:6.2f}s) | {x['en']:22s} | {x['zh']}")
