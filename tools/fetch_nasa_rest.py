import urllib.request, urllib.parse, json
from pathlib import Path

OUT = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\nasa")
OUT.mkdir(parents=True, exist_ok=True)

QUERIES = [
    ("deep_field_jwst", "Hubble Ultra Deep Field galaxies"),
    ("sun_corona_sdo", "SDO sun solar flare"),
    ("milky_way_core", "Milky Way stars night sky"),
]

for name, query in QUERIES:
    dst = OUT / f"{name}.jpg"
    if dst.exists() and dst.stat().st_size > 80000:
        print(f"skip {name}")
        continue
    try:
        q = urllib.parse.urlencode({"q": query, "media_type": "image", "page_size": 8})
        req = urllib.request.Request(f"https://images-api.nasa.gov/search?{q}", headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8"))
        for it in data.get("collection", {}).get("items", []):
            href = it.get("href")
            if not href:
                continue
            assets = json.loads(urllib.request.urlopen(urllib.request.Request(href, headers={"User-Agent": "Mozilla/5.0"}), timeout=25).read().decode("utf-8"))
            cand = None
            for pref in ("~medium.jpg", "~large.jpg", ".jpg"):
                for a in assets:
                    if a.lower().endswith(pref):
                        cand = a
                        break
                if cand:
                    break
            if cand:
                cand_enc = urllib.parse.quote(cand, safe=":/?=&%._-~")
                req2 = urllib.request.Request(cand_enc, headers={"User-Agent": "Mozilla/5.0"})
                blob = urllib.request.urlopen(req2, timeout=30).read()
                if len(blob) > 50000:
                    dst.write_bytes(blob)
                    print(f"OK {name}: {len(blob)//1024} KB ({it['data'][0].get('title','')[:55]})")
                    break
    except Exception as e:
        print(f"ERR {name}: {e}")
