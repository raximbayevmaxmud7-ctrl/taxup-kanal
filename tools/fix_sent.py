"""Kanalga yuborilgan postlarni posts/*.json dagi joriy matn va rasm bilan yangilaydi.

Bot oxirgi 24 soatdagi kanal postlarini getUpdates orqali topadi va matn boshi
bo'yicha posts/D.json dagi postga moslab, rasm va izohni almashtiradi.
"""
import glob, json, re, sys
sys.path.insert(0, ".")
import requests
from send import API, CHAT, to_html

upd = requests.get(API + "getUpdates", params={"allowed_updates": json.dumps(["channel_post", "edited_channel_post"])}, timeout=60).json()
msgs = {}
for u in upd.get("result", []):
    m = u.get("channel_post") or u.get("edited_channel_post")
    if m and ("caption" in m or "text" in m):
        msgs[m["message_id"]] = m.get("caption") or m.get("text") or ""
print("Topilgan kanal postlari:", sorted(msgs))

posts = [p for f in sorted(glob.glob("posts/*.json")) for p in json.load(open(f, encoding="utf-8")) if p["type"] == "photo"]

def key(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\*\*", "", s).lower())[:40]

done = 0
for mid, cap in sorted(msgs.items()):
    p = next((p for p in posts if key(p["text"]) == key(cap)), None)
    if not p:
        continue
    media = {"type": "photo", "media": "attach://img", "caption": to_html(p["text"]), "parse_mode": "HTML"}
    with open(p["image"], "rb") as f:
        r = requests.post(API + "editMessageMedia", data={"chat_id": CHAT, "message_id": mid, "media": json.dumps(media, ensure_ascii=False)},
                          files={"img": f}, timeout=60).json()
    print("Yangilandi" if r.get("ok") else "XATO", mid, p["id"], "" if r.get("ok") else r)
    done += r.get("ok", False)
print("Jami yangilandi:", done)
