"""Kanal va bot holatini tekshiradi (diagnostika)."""
import json, os, re, requests
T = re.sub(r"\s+", "", os.environ["TELEGRAM_BOT_TOKEN"])
API = f"https://api.telegram.org/bot{T}/"
CHAT = os.environ["CHANNEL_ID"].strip()
me = requests.get(API + "getMe", timeout=30).json()
print("BOT:", me.get("ok"), me.get("result", {}).get("username"))
for c in [CHAT, "@TaxUp_uz"] + ([int(x) for x in [os.environ.get("NUMERIC_ID", "")] if x]):
    r = requests.get(API + "getChat", params={"chat_id": c}, timeout=30).json()
    res = r.get("result", {})
    print("getChat", c, "->", r.get("ok"), r.get("description", ""), "| id:", res.get("id"), "| title:", res.get("title"), "| username:", res.get("username"), "| type:", res.get("type"))
    if r.get("ok"):
        m = requests.get(API + "getChatMemberCount", params={"chat_id": c}, timeout=30).json()
        print("  a'zolar:", m.get("result"))
        a = requests.get(API + "getChatMember", params={"chat_id": c, "user_id": me["result"]["id"]}, timeout=30).json()
        print("  bot holati:", a.get("result", {}).get("status"), "| post huquqi:", a.get("result", {}).get("can_post_messages"))
w = requests.get(API + "getWebhookInfo", timeout=30).json().get("result", {})
print("WEBHOOK url bormi:", bool(w.get("url")), "| kutilayotgan:", w.get("pending_update_count"),
      "| oxirgi xato:", w.get("last_error_message"), "| xato vaqti:", w.get("last_error_date"))
# Web ilovani zararsiz soxta yangilanish bilan tekshirish (guruh xabari — skript hech narsa qilmaydi)
import time
url = w.get("url")
if url:
    fake = {"update_id": int(time.time()), "message": {"message_id": 1, "chat": {"id": -1, "type": "group"}, "text": "test"}}
    r = requests.post(url, json=fake, timeout=60, allow_redirects=False)
    print("WEBAPP POST status:", r.status_code, "| Location bor:", "Location" in r.headers)
    g = requests.get(url, timeout=60)
    print("WEBAPP GET status:", g.status_code, "| javobda 'ishlayapti':", "ishlayapti" in g.text, "| login sahifasi:", "accounts.google.com" in g.url)
# v2 sinovi: soxta mijoz /start 2026-12-01-8 bosadi → admin "Yangi murojaat" olishi kerak
if url and os.environ.get("TEST_START") == "1":
    fake = {"update_id": int(time.time()) + 7, "message": {"message_id": 1, "date": int(time.time()),
            "chat": {"id": 1, "type": "private"}, "from": {"id": 1, "first_name": "TEKSHIRUV (avtomatik sinov)"},
            "text": "/start 2026-12-01-8"}}
    r = requests.post(url, json=fake, timeout=60, allow_redirects=False)
    print("V2 SINOV POST status:", r.status_code)
