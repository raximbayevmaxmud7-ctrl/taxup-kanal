"""TaxUp kanaliga vaqti kelgan postlarni yuboradi.

posts/YYYY-MM-DD.json ichidagi har bir post "time" (Toshkent vaqti) kelgach
bir marta yuboriladi. Yuborilganlar sent.json ga yoziladi.
"""
import html
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone

import requests

TOKEN = re.sub(r"\s+", "", os.environ["TELEGRAM_BOT_TOKEN"])
if TOKEN.lower().startswith("bot"):
    TOKEN = TOKEN[3:]
CHAT = os.environ["CHANNEL_ID"].strip()
if CHAT.startswith("https://t.me/"):
    CHAT = "@" + CHAT.rsplit("/", 1)[-1]
API = f"https://api.telegram.org/bot{TOKEN}/"
TZ = timezone(timedelta(hours=5))  # Toshkent
CAPTION_MAX = 1024


def to_html(text):
    """**qalin** -> <b>qalin</b>, qolganini HTML uchun xavfsiz qiladi."""
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(text, quote=False), flags=re.S)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)


def call(method, files=None, **data):
    r = requests.post(API + method, data=data, files=files, timeout=60)
    body = r.json()
    if not body.get("ok"):
        raise RuntimeError(f"{method}: {body}")
    return body["result"]


REPLY_TO = {}


def send_photo(path, caption=None):
    with open(path, "rb") as f:
        data = {"chat_id": CHAT}
        if REPLY_TO.get("id"):
            data["reply_to_message_id"] = REPLY_TO["id"]
            data["allow_sending_without_reply"] = "true"
        if caption:
            data.update(caption=caption, parse_mode="HTML")
        return call("sendPhoto", files={"photo": f}, **data)


def send_post(p):
    """Yuborilgan xabar raqamini qaytaradi (keyin tahrirlash uchun)."""
    kind = p["type"]
    if kind in ("photo", "text"):
        text = to_html(p["text"])
        if kind == "photo" and len(text) <= CAPTION_MAX:
            return send_photo(p["image"], text)["message_id"]
        else:
            if p.get("image"):
                send_photo(p["image"])
            return call("sendMessage", chat_id=CHAT, text=text, parse_mode="HTML",
                        disable_web_page_preview="true")["message_id"]
    elif kind == "quiz":
        if p.get("image"):
            send_photo(p["image"])
        return call("sendPoll", chat_id=CHAT, question=p["question"],
             options=json.dumps(p["options"], ensure_ascii=False),
             type="quiz", correct_option_id=p["correct"], is_anonymous="true",
             explanation=p.get("explanation", ""))["message_id"]
    else:
        raise ValueError(f"Noma'lum tur: {kind}")


def main():
    me = requests.get(API + "getMe", timeout=30).json()
    print("Token tekshiruvi:", "OK, bot @" + me["result"]["username"] if me.get("ok") else "XATO, token noto'g'ri (" + str(len(TOKEN)) + " belgi, ':' bor: " + str(":" in TOKEN) + ")")
    now = datetime.now(TZ)
    today = now.strftime("%Y-%m-%d")
    path = f"posts/{today}.json"
    if not os.path.exists(path):
        print(f"{path} yo'q, bugun post yo'q.")
        return
    sent = set(json.load(open("sent.json"))) if os.path.exists("sent.json") else set()
    posts = json.load(open(path, encoding="utf-8"))
    ids = json.load(open("message_ids.json")) if os.path.exists("message_ids.json") else {}
    hhmm = now.strftime("%H:%M")
    errors = 0
    for p in sorted(posts, key=lambda x: x["time"]):
        if p["id"] in sent or p["time"] > hhmm or p.get("status") == "pending":
            continue
        try:
            REPLY_TO["id"] = ids.get(p["reply_to"]) if p.get("reply_to") else None
            mid = send_post(p)
            sent.add(p["id"])
            ids[p["id"]] = mid
            print("Yuborildi:", p["id"])
            time.sleep(8)  # Telegram cheklovidan saqlanish uchun postlar orasida pauza
        except Exception as e:  # bittasi xato bo'lsa, qolganlari to'xtamasin
            errors += 1
            print("XATO:", p["id"], e, file=sys.stderr)
    json.dump(sorted(sent), open("sent.json", "w"), indent=1)
    json.dump(ids, open("message_ids.json", "w"), indent=1)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
