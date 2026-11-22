import subprocess, json, math
import numpy as np
from scipy.io import wavfile
from pathlib import Path

ROOT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light")
MP3 = ROOT / "audio" / "ftl.mp3"
OUT_WAV = ROOT / "audio" / "ftl_uncut.wav"

sr = 44100
raw = subprocess.check_output([
    "ffmpeg", "-hide_banner", "-loglevel", "error",
    "-i", str(MP3), "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"
])
y = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)

BAR4 = (332.29 - 89.60) / 33.0  # 7.354242s
# Start cleanly 3 four-bar phrases before 1:29.60 ("Stars in the sky") -> 22.06s intro
# Run 100% CONTINUOUS, ZERO MID-SONG SPLICE straight through 5:56.50!
t_start = 89.60 - 3 * BAR4      # 67.537s (1:07.54)
t_end = 356.50                  # 5:56.50 -> total 288.96s (4:48.96)

cut = y[int(t_start * sr) : int(t_end * sr)].copy()

# Silky 3.2s cosine intro fade-in and 7.0s natural outro fade-out
fi_n = int(3.2 * sr)
fo_n = int(7.0 * sr)
cut[:fi_n] *= (0.5 - 0.5 * np.cos(np.linspace(0, math.pi, fi_n, dtype=np.float32)))[:, None]
cut[-fo_n:] *= (0.5 + 0.5 * np.cos(np.linspace(0, math.pi, fo_n, dtype=np.float32)))[:, None]

pcm = np.clip(cut * 32767.0, -32768, 32767).astype(np.int16)
wavfile.write(str(OUT_WAV), sr, pcm)
total_dur = len(cut) / sr
print(f"Wrote UNCUT zero-splice {OUT_WAV}: {total_dur:.3f}s ({int(total_dur//60)}:{total_dur%60:05.2f})")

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

shifted = [{"t": round(t_o - t_start, 3), "en": en, "zh": zh, "t_orig": t_o} for t_o, en, zh in lrc_lines]
meta = {
    "duration": round(total_dur, 3),
    "bpm": round(16 * 60 / BAR4, 3),
    "bar4": round(BAR4, 4),
    "beat": round(BAR4 / 16.0, 5),
    "t_start_orig": round(t_start, 3),
    "uncut": True,
    "lyrics": shifted,
}
(ROOT / "audio" / "ftl_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
for x in shifted:
    m, s = divmod(x["t"], 60)
    print(f"  {int(m)}:{s:05.2f} ({x['t']:6.2f}s) | {x['en']}")
