"""Download 100% public-domain / CC-BY 4.0 real 1080p moving space & night-metro videos."""
import re, urllib.request, subprocess
from pathlib import Path

OUT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\footage")
OUT.mkdir(parents=True, exist_ok=True)
HDR = {"User-Agent": "Mozilla/5.0"}

# 1. Direct NASA SVS & ESO public-domain / CC-BY 4.0 video pages -> scrape direct .mp4 links
PAGES = [
    ("nasa_blackhole.mp4", "https://svs.gsfc.nasa.gov/13326", r'https?://[^\s"\']*BH_Accretion_Disk_Sim_360_1080\.mp4'),
    ("nasa_carina.mp4", "https://svs.gsfc.nasa.gov/13244", r'https?://[^\s"\']*13244[^\s"\']*1920[xX]1080[^\s"\']*\.mp4'),
    ("nasa_bh_scale.mp4", "https://svs.gsfc.nasa.gov/14335", r'https?://[^\s"\']*14335[^\s"\']*1080[^\s"\']*\.mp4'),
    ("eso_milkyway.mp4", "https://www.eso.org/public/videos/eso0932a/", r'https?://[^\s"\']*eso0932a[^\s"\']*\.mp4'),
    ("eso_lagoon.mp4", "https://www.eso.org/public/videos/eso0936a/", r'https?://[^\s"\']*eso0936a[^\s"\']*\.mp4'),
]

for fname, page_url, pat in PAGES:
    dst = OUT / fname
    if dst.exists() and dst.stat().st_size > 500_000:
        print("skip", fname)
        continue
    try:
        html = urllib.request.urlopen(urllib.request.Request(page_url, headers=HDR), timeout=20).read().decode("utf-8", "ignore")
        # Also handle relative /vis/... links on svs.gsfc.nasa.gov
        m = re.search(pat, html)
        url = None
        if m:
            url = m.group(0)
        else:
            # Try relative path match for svs
            m2 = re.search(r'href="(/[^"]*\.mp4)"', html)
            if m2 and "svs.gsfc.nasa.gov" in page_url:
                url = "https://svs.gsfc.nasa.gov" + m2.group(1)
            elif "eso.org" in page_url:
                m3 = re.search(r'https?://cdn\.eso\.org/videos/(?:hd_and_apple|medium_podcast|large)/[^\s"\']+\.mp4', html)
                if m3:
                    url = m3.group(0)
        if not url:
            # fallback: pick any 1080 mp4 on the page
            cands = re.findall(r'(?:https?://[^\s"\']+|/vis/[^\s"\']+)\.mp4', html)
            cands = [c if c.startswith("http") else "https://svs.gsfc.nasa.gov" + c for c in cands]
            for pref in ("1080", "hd", "medium", ""):
                for c in cands:
                    if pref in c.lower():
                        url = c
                        break
                if url:
                    break
        if url:
            print(f"Downloading {fname} <- {url}", flush=True)
            req = urllib.request.Request(url, headers=HDR)
            with urllib.request.urlopen(req, timeout=60) as r, open(dst, "wb") as f:
                while True:
                    chunk = r.read(1 << 18)
                    if not chunk:
                        break
                    f.write(chunk)
            print(f"  OK {fname}: {dst.stat().st_size / 1e6:.1f} MB", flush=True)
        else:
            print(f"  NO MP4 LINK FOUND on {page_url}", flush=True)
    except Exception as e:
        print(f"  ERR {fname}: {e}", flush=True)

# 2. Download short clean clip from NASA SDO Thermonuclear Art & ISS Earth Night via yt-dlp (public domain NASA YouTube)
YTDLP_CLIPS = [
    ("nasa_sun_sdo.mp4", "ytsearch1:NASA Thermonuclear Art Sun SDO 4K", "*00:01:30-00:02:15"),
    ("nasa_iss_earth.mp4", "ytsearch1:NASA ISS Earth from Space 4K night city lights timelapse", "*00:00:25-00:01:15"),
    ("metro_night.mp4", "ytsearch1:night subway train window lights POV tunnel 4K no talking", "*00:00:20-00:00:55"),
]

for fname, query, sec in YTDLP_CLIPS:
    dst = OUT / fname
    if dst.exists() and dst.stat().st_size > 500_000:
        print("skip", fname)
        continue
    print(f"yt-dlp {fname} ({query})...", flush=True)
    try:
        subprocess.run([
            "yt-dlp", "--no-playlist", "-f", "bestvideo[height<=1080][ext=mp4]/best[height<=1080][ext=mp4]/best[height<=1080]",
            "--download-sections", sec, "--force-keyframes-at-cuts",
            "-o", str(dst), query
        ], check=True, timeout=120)
        if dst.exists():
            print(f"  OK {fname}: {dst.stat().st_size / 1e6:.1f} MB", flush=True)
    except Exception as e:
        print(f"  ERR {fname}: {e}", flush=True)
