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
