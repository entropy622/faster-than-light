import re, sys, urllib.request, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

OUT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\footage")
OUT.mkdir(parents=True, exist_ok=True)
bad = OUT / "nasa_bh_scale.mp4"
if bad.exists() and bad.stat().st_size < 10000:
    bad.unlink()

# 6 diverse real moving 1080p public/CC video clips via yt-dlp (fast, parallel, 35s slices!)
TASKS = [
    ("eso_milkyway.mp4", "ytsearch1:ESO Voyage in the Milky Way eso0932a", "*00:00:05-00:00:45"),
    ("eso_lagoon.mp4", "ytsearch1:ESO Diving into the Lagoon Nebula zoom", "*00:00:05-00:00:45"),
    ("nasa_sun_sdo.mp4", "ytsearch1:NASA Thermonuclear Art Sun SDO 4K", "*00:02:10-00:02:55"),
    ("nasa_iss_earth.mp4", "ytsearch1:NASA ISS 4K Earth at night city lights timelapse", "*00:00:25-00:01:15"),
    ("metro_night.mp4", "ytsearch1:subway train tunnel night lights POV window 4K", "*00:00:20-00:00:55"),
    ("nasa_rocket.mp4", "ytsearch1:SpaceX Falcon Heavy OR Artemis night launch 4K slow motion", "*00:00:15-00:00:55"),
]


def grab(item):
    fname, q, sec = item
    dst = OUT / fname
    if dst.exists() and dst.stat().st_size > 500_000:
        return fname, f"skip {dst.stat().st_size/1e6:.1f}MB"
    try:
        subprocess.run([
            sys.executable, "-m", "yt_dlp", "--no-playlist", "--quiet",
            "-f", "bestvideo[height<=1080][ext=mp4]/best[height<=1080][ext=mp4]/best[height<=1080]",
            "--download-sections", sec, "--force-keyframes-at-cuts",
            "-o", str(dst), q
        ], check=True, timeout=90)
        if dst.exists() and dst.stat().st_size > 100_000:
            return fname, f"OK {dst.stat().st_size/1e6:.1f}MB"
        return fname, "EMPTY"
    except Exception as e:
        return fname, f"ERR: {e}"


with ThreadPoolExecutor(max_workers=3) as ex:
    for fn, st in ex.map(grab, TASKS):
        print(f"  {fn:22s} -> {st}", flush=True)
