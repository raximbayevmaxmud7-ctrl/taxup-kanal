"""Kanaldagi yuborilgan postlarni posts/*.json dagi joriy matn va rasm bilan yangilaydi.

Post raqamlari message_ids.json dan olinadi. Qo'shimcha ravishda IDS muhit
o'zgaruvchisi orqali qo'lda berish mumkin: "2026-12-01-1=5,2026-12-01-2=6".
"""
import glob, json, os, sys
sys.path.insert(0, ".")
import requests
from send import API, CHAT, to_html

ids = json.load(open("message_ids.json")) if os.path.exists("message_ids.json") else {}
for pair in filter(None, os.environ.get("IDS", "").replace(" ", "").split(",")):
    k, v = pair.split("=")
    ids[k] = int(v)

probe = [x for x in os.environ.get("PROBE", "").replace(" ", "").split(",") if x]
posts = {p["id"]: p for f in sorted(glob.glob("posts/*.json")) for p in json.load(open(f, encoding="utf-8"))}
if probe:
    # Raqamlari noma'lum postlar: 1..30 oralig'ida rasmli xabarlarni o'sish tartibida topib, ketma-ket moslaydi.
    for mid in range(1, 31):
        if not probe:
            break
        pid = probe[0]
        if pid in ids:
            probe.pop(0)
            continue
        p = posts[pid]
        media = {"type": "photo", "media": "attach://img", "caption": to_html(p["text"]), "parse_mode": "HTML"}
        with open(p["image"], "rb") as f:
            r = requests.post(API + "editMessageMedia", files={"img": f}, timeout=60,
                              data={"chat_id": CHAT, "message_id": mid, "media": json.dumps(media, ensure_ascii=False)}).json()
        print("tekshir", mid, "->", "OK" if r.get("ok") else r.get("description"))
        if r.get("ok") or "not modified" in str(r):
            ids[pid] = mid
            probe.pop(0)
    json.dump(ids, open("message_ids.json", "w"), indent=1)
    print("Topildi:", ids)
    sys.exit(0)
only = set(filter(None, os.environ.get("ONLY", "").replace(" ", "").split(",")))
ok = bad = 0
for pid, mid in ids.items():
    p = posts.get(pid)
    if not p or (only and pid not in only):
        continue
    if p["type"] == "quiz":
        if not p.get("image"):
            continue
        mid = mid - 1  # test rasmi so'rovnomadan bir xabar oldin yuboriladi
        media = {"type": "photo", "media": "attach://img"}
    elif p["type"] == "photo":
        media = {"type": "photo", "media": "attach://img", "caption": to_html(p["text"]), "parse_mode": "HTML"}
    else:
        continue
    with open(p["image"], "rb") as f:
        r = requests.post(API + "editMessageMedia", files={"img": f}, timeout=60,
                          data={"chat_id": CHAT, "message_id": mid, "media": json.dumps(media, ensure_ascii=False)}).json()
    if r.get("ok") or "not modified" in str(r):
        ok += 1
        print("Yangilandi:", pid, "->", mid)
    else:
        bad += 1
        print("XATO:", pid, mid, r)
json.dump(ids, open("message_ids.json", "w"), indent=1)
print("Jami:", ok, "yangilandi,", bad, "xato")
sys.exit(1 if bad else 0)
