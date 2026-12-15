"""Sekali guna: padam salinan berulang post 2026-12-15_0830. MODE=list (default) | delete, KEEP=<id>."""
import json, os, urllib.error, urllib.parse, urllib.request
API = "https://graph.threads.net/v1.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ["THREADS_ACCESS_TOKEN"].strip()
PID = "2026-12-15_0830"


def call(method, path, **q):
    url = f"{API}/{path}?" + urllib.parse.urlencode({**q, "access_token": TOKEN})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method=method), timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code}: {e.read().decode(errors='replace')}") from None


text = next(p["text"] for p in json.load(open(os.path.join(ROOT, "threads", "posts.json"), encoding="utf-8")) if p["id"] == PID)
norm = lambda s: " ".join((s or "").split())
rows = call("GET", "me/threads", fields="id,text,timestamp,permalink", limit=15)["data"]
for r in rows[:6]:
    print("terkini:", r["id"], r["timestamp"], norm(r.get("text"))[:50])
dup = [r for r in rows if norm(r.get("text")) == norm(text) and r["timestamp"] >= "2026-12-15T02:45"]
for r in dup:
    try:
        ins = call("GET", f"{r['id']}/insights", metric="views,likes,replies")["data"]
        n = {i["name"]: i["values"][0]["value"] for i in ins}
    except RuntimeError as e:
        n = str(e)[:150]
    print("SALINAN", r["id"], r["timestamp"], r.get("permalink"), n)
if os.environ.get("MODE") == "delete":
    keep = os.environ.get("KEEP", "")
    assert keep in [r["id"] for r in dup] and 2 <= len(dup) <= 3, "semakan gagal, tiada yang dipadam"
    for r in dup:
        if r["id"] != keep:
            print("PADAM", r["id"], call("DELETE", r["id"]))
