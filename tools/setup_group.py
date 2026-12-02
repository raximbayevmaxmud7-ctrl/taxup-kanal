"""Kanalga ulangan muhokama guruhini sozlaydi: avatar, tavsif, qoidalar (qadaladi)."""
import os, re, requests
T = re.sub(r"\s+", "", os.environ["TELEGRAM_BOT_TOKEN"])
if T.lower().startswith("bot"): T = T[3:]
API = f"https://api.telegram.org/bot{T}/"
CH = os.environ["CHANNEL_ID"].strip()
m = re.search(r"t\.me/([\w_]+)", CH)
if m: CH = "@" + m.group(1)
elif not CH.startswith(("@", "-")): CH = "@" + CH
def call(method, **kw):
    r = requests.post(API + method, timeout=60, **kw).json()
    print(method, "OK" if r.get("ok") else r.get("description")); return r
ch = call("getChat", data={"chat_id": CH})["result"]
G = ch.get("linked_chat_id")
if not G: raise SystemExit("Kanalga muhokama guruhi ulanmagan")
g = call("getChat", data={"chat_id": G})["result"]
print("Guruh:", g.get("title"), G)
me = call("getMe")["result"]["id"]
mem = call("getChatMember", data={"chat_id": G, "user_id": me})["result"]
print("Bot holati:", mem.get("status"), {k: v for k, v in mem.items() if k.startswith("can_")})
with open("assets/avatar.png", "rb") as f:
    call("setChatPhoto", data={"chat_id": G}, files={"photo": f})
call("setChatDescription", data={"chat_id": G, "description":
 "TaxUp kanalining muhokama guruhi: soliq, buxgalteriya va 1C.\nKanal: @TaxUp_uz · Savol: @Taxupuz_bot\n📞 +998 94 116 16 17 | +998 99 967 55 77"})
rules = ("📌 <b>TaxUp | Muhokama qoidalari</b>\n\n"
 "Bu yerda @TaxUp_uz postlari bo'yicha fikr, savol va takliflaringizni yozasiz.\n\n"
 "✅ <b>Mumkin:</b>\n• post mavzusida savol va fikr\n• vaziyatlarga o'z javobingiz\n• tajriba va foydali manba bilan bo'lishish\n\n"
 "🚫 <b>Mumkin emas:</b>\n• reklama, havola va spam\n• haqorat, siyosat, mavzudan tashqari gaplar\n"
 "• shaxsiy ma'lumot: STIR, karta, parol, hisob raqami\n\n"
 "⚠️ Qoida buzilsa, xabar o'chiriladi, takrorlansa — guruhdan chiqariladi.\n\n"
 "🔒 Shaxsiy masala bo'lsa, ochiq yozmang — <a href=\"https://t.me/Taxupuz_bot?start=guruh\">botga yozing</a> "
 "yoki 📞 +998 94 116 16 17, +998 99 967 55 77.\n\n📌 @TaxUp_uz")
r = call("sendMessage", data={"chat_id": G, "text": rules, "parse_mode": "HTML", "disable_web_page_preview": "true"})
if r.get("ok"):
    call("pinChatMessage", data={"chat_id": G, "message_id": r["result"]["message_id"], "disable_notification": "true"})
