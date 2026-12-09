"""Setiap kali post Threads keluar, post juga Story Instagram @tmxlab.

Dua langkah (dipanggil dari .github/workflows/threads-post.yml):
  python3 scripts/threads_story.py render   -> buat gambar 1080x1920 dalam threads/stories/<id>.jpg
  python3 scripts/threads_story.py post     -> post gambar tu sebagai Story (perlu STORY_SHA)

Gambar mesti dah di-push dulu supaya ada URL awam (raw GitHub ikut commit SHA).
Rekod disimpan dalam threads/stories.json. Story yang gagal dicuba semula maks 3 kali.

Env: IG_ACCESS_TOKEN, STORY_SHA (commit yang ada gambar), REPO (owner/name), DRY_RUN ("1")
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://graph.instagram.com/v21.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(ROOT, "threads", "posts.json")
POSTED = os.path.join(ROOT, "threads", "posted.json")
RECORD = os.path.join(ROOT, "threads", "stories.json")
OUTDIR = os.path.join(ROOT, "threads", "stories")
FONTS = os.path.join(ROOT, "scripts", "fonts")
WINDOW = timedelta(hours=2)   # hanya post Threads yang keluar dalam 2 jam lepas
MAX_TRIES = 3

W, H = 1080, 1920
BG, FG, MUTED = (14, 14, 14), (245, 245, 240), (140, 140, 135)

# buang emoji (font biasa tak ada glyph, nanti jadi kotak)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍←-⇿⬀-⯿]")


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)


def pending():
    """Post Threads yang baru keluar dan belum ada Story."""
    posts = {p["id"]: p for p in load(POSTS, [])}
    posted, rec = load(POSTED, {}), load(RECORD, {})
    now = datetime.now(timezone.utc)
    out = []
    for pid, info in sorted(posted.items()):
        if info.get("status") != "posted" or pid not in posts:
            continue
        r = rec.get(pid, {})
        if r.get("status") == "posted" or r.get("tries", 0) >= MAX_TRIES:
            continue
        at = datetime.fromisoformat(info["at"])
        if now - at > WINDOW:
            continue
        out.append(posts[pid])
    return out


def wrap(draw, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append("")
            continue
        cur = ""
        for word in para.split():
            test = (cur + " " + word).strip()
            if draw.textlength(test, font=font) <= maxw:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                cur = word
        lines.append(cur)
    while lines and not lines[-1]:
        lines.pop()
    return lines


def render(p, path):
    from PIL import Image, ImageDraw, ImageFont
    text = EMOJI.sub("", p["text"]).strip()
    text = re.sub(r"[ \t]+\n", "\n", text)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    bold = os.path.join(FONTS, "Inter-SemiBold.otf")
    reg = os.path.join(FONTS, "Inter-Regular.otf")
    margin, maxw = 110, W - 220
    # cari saiz font terbesar yang muat (teks pendek = besar)
    for size in range(84, 38, -4):
        font = ImageFont.truetype(bold, size)
        lines = wrap(d, text, font, maxw)
        lh = int(size * 1.3)
        block = sum(lh if l else lh // 2 for l in lines)
        if block <= H - 760:
            break
    small = ImageFont.truetype(reg, 34)
    d.text((margin, 290), "@tmxlab", font=small, fill=MUTED)
    y = (H - block) // 2 - 40
    for l in lines:
        if l:
            d.text((margin, y), l, font=font, fill=FG)
            y += lh
        else:
            y += lh // 2
    foot = "cerita penuh kat threads  →" if p.get("replies") else "sambung borak kat threads  →"
    d.line((margin, H - 440, margin + 90, H - 440), fill=MUTED, width=3)
    d.text((margin, H - 400), foot, font=small, fill=MUTED)
    img.save(path, "JPEG", quality=90)


def call(method, path, params):
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    req = (urllib.request.Request(f"{url}?{data.decode()}") if method == "GET"
           else urllib.request.Request(url, data=data, method="POST"))
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Instagram API {e.code}: {e.read().decode(errors='replace')}") from None


def publish_story(uid, url, token):
    cid = call("POST", f"{uid}/media", {"media_type": "STORIES", "image_url": url,
                                         "access_token": token})["id"]
    for _ in range(30):
        s = call("GET", cid, {"fields": "status_code", "access_token": token}).get("status_code")
        if s == "FINISHED":
            break
        if s in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {cid} status {s}")
        time.sleep(5)
    return call("POST", f"{uid}/media_publish", {"creation_id": cid, "access_token": token}).get("id")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "render"
    token = os.environ.get("IG_ACCESS_TOKEN", "").strip()
    if not token and os.environ.get("DRY_RUN") != "1":
        print("IG_ACCESS_TOKEN belum diset. Story IG dilangkau.")
        return 0
    todo = pending()
    if not todo:
        print("tiada story baru.")
        return 0

    if mode == "render":
        os.makedirs(OUTDIR, exist_ok=True)
        for p in todo:
            path = os.path.join(OUTDIR, f"{p['id']}.jpg")
            if not os.path.exists(path):
                render(p, path)
                print(f"render: {path}")
        return 0

    sha = os.environ.get("STORY_SHA", "main")
    repo = os.environ.get("REPO", "thehedwig76-crypto/tmxlab-content")
    rec = load(RECORD, {})
    uid = None
    for p in todo:
        url = f"https://raw.githubusercontent.com/{repo}/{sha}/threads/stories/{p['id']}.jpg"
        print(f"story: {p['id']} -> {url}")
        if os.environ.get("DRY_RUN") == "1":
            continue
        r = rec.setdefault(p["id"], {})
        try:
            if uid is None:
                me = call("GET", "me", {"fields": "user_id,username", "access_token": token})
                uid = me.get("user_id") or me.get("id")
            mid = publish_story(uid, url, token)
            r.update({"status": "posted", "media_id": mid,
                      "at": datetime.now(timezone.utc).isoformat()})
            r.pop("error", None)
        except Exception as e:  # jangan rosakkan aliran Threads; cuba semula run seterusnya
            r.update({"status": "failed", "tries": r.get("tries", 0) + 1, "error": str(e)[:300]})
            print(f"GAGAL story {p['id']}: {e}")
    if os.environ.get("DRY_RUN") != "1":
        save(RECORD, rec)
    return 0


if __name__ == "__main__":
    sys.exit(main())
