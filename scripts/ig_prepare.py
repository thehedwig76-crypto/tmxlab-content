"""Convert non-JPEG media in instagram/posts.json to JPEG inside the repo
(Instagram API only accepts JPEG images) and point posts at raw GitHub URLs."""
import io, json, os, hashlib, urllib.request
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "instagram", "posts.json")
MEDIA = os.path.join(ROOT, "instagram", "media")
REPO = os.environ.get("GITHUB_REPOSITORY", "thehedwig76-crypto/tmxlab-content")
posts = json.load(open(P, encoding="utf-8"))
os.makedirs(MEDIA, exist_ok=True)
changed = False
for p in posts:
    if p.get("type") == "REELS":
        continue
    new = []
    for u in p["media"]:
        low = u.lower().split("?")[0]
        if low.endswith((".jpg", ".jpeg")):
            new.append(u); continue
        name = hashlib.sha1(u.encode()).hexdigest()[:16] + ".jpg"
        path = os.path.join(MEDIA, name)
        if not os.path.exists(path):
            data = urllib.request.urlopen(u, timeout=60).read()
            Image.open(io.BytesIO(data)).convert("RGB").save(path, "JPEG", quality=92)
        new.append(f"https://raw.githubusercontent.com/{REPO}/main/instagram/media/{name}")
        changed = True
    p["media"] = new
if changed:
    json.dump(posts, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("converted" if changed else "nothing to convert")
