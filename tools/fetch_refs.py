import urllib.request, urllib.parse, json
from pathlib import Path

REF_DIR = Path(r"C:\Users\Aentro\Desktop\Projects\github\faster-than-light\assets\refs")
REF_DIR.mkdir(parents=True, exist_ok=True)

# 1. Inspect shuaizenge/ai-girls full image list & download official ZipZipPipe originals
req = urllib.request.Request("https://api.github.com/repos/shuaizenge/ai-girls/git/trees/main?recursive=1",
                             headers={"User-Agent": "Mozilla/5.0"})
tree = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8")).get("tree", [])
imgs = [x["path"] for x in tree if x["path"].lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
print("=== shuaizenge/ai-girls ALL images ===")
for p in imgs:
    print(" ", p)

# Download official ZipZipPipe adult sheets for our core ensemble
targets = {
    "claude": None, "gpt": None, "gemini": None, "deepseek": None,
    "grok": None, "kimi": None, "qwen": None, "glm": None,
}
for p in imgs:
    pl = p.lower()
    for k in targets:
        if f"characters/{k}/adult/" in pl and "variant" not in pl and targets[k] is None:
            targets[k] = p
    if "characters/deepseek/turnarounds/adult-" in pl:
        targets["deepseek_turnaround"] = p

for k, path in targets.items():
    if not path:
        print("MISS in ai-girls:", k)
        continue
    ext = Path(path).suffix
    dst = REF_DIR / f"ref_{k}{ext}"
    if dst.exists():
        print("skip", dst.name)
        continue
    url = "https://raw.githubusercontent.com/shuaizenge/ai-girls/main/" + urllib.parse.quote(path, safe="/")
    urllib.request.urlretrieve(url, str(dst))
    print(f"OK {dst.name}: {dst.stat().st_size // 1024} KB  ({path})")
