import urllib.request, urllib.parse, json
from pathlib import Path

OUT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\nasa")
OUT.mkdir(parents=True, exist_ok=True)

# Public-domain NASA/ESA/JWST iconic cosmic imagery via official NASA Image API
QUERIES = [
    ("carina_jwst", "Carina Nebula Webb Cosmic Cliffs"),
    ("pillars_jwst", "Pillars of Creation Webb"),
    ("earth_night_iss", "Earth at night city lights ISS"),
    ("deep_field_jwst", "Webb First Deep Field SMACS 0723"),
    ("sun_corona_sdo", "Solar Dynamics Observatory solar flare corona"),
    ("milky_way_core", "Milky Way galactic center stars"),
]

def fetch_one(name, query):
    dst = OUT / f"{name}.jpg"
    if dst.exists():
        print(f"skip {name}")
        return
    q = urllib.parse.urlencode({"q": query, "media_type": "image", "page_size": 5})
    url = f"https://images-api.nasa.gov/search?{q}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
    items = data.get("collection", {}).get("items", [])
    for it in items:
        href = it.get("href")
        if not href:
            continue
        assets = json.loads(urllib.request.urlopen(urllib.request.Request(href, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("utf-8"))
        # Prefer ~large.jpg or ~medium.jpg or ~orig.jpg (reasonable download size, high-res >=1920px)
        cand = None
        for pref in ("~large.jpg", "~medium.jpg", "~orig.jpg", ".jpg"):
            for a in assets:
                if a.lower().endswith(pref):
                    cand = a
                    break
            if cand:
                break
        if cand:
            cand_enc = urllib.parse.quote(cand, safe=":/?=&%._-~")
            urllib.request.urlretrieve(cand_enc, str(dst))
            print(f"OK {name}: {dst.stat().st_size // 1024} KB  ({it['data'][0].get('title', '')[:60]})")
            return
    print(f"MISS {name}")

for name, q in QUERIES:
    try:
        fetch_one(name, q)
    except Exception as e:
        print(f"ERR {name}: {e}")
