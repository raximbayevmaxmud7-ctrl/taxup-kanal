"""Kanal avatarini assets/avatar.png ga o'rnatadi (botda kanal ma'lumotini o'zgartirish huquqi kerak)."""
import os, re, requests
T = re.sub(r"\s+", "", os.environ["TELEGRAM_BOT_TOKEN"])
API = f"https://api.telegram.org/bot{T}/"
CHAT = os.environ["CHANNEL_ID"].strip()
with open("assets/avatar.png", "rb") as f:
    r = requests.post(API + "setChatPhoto", data={"chat_id": CHAT}, files={"photo": f}, timeout=60).json()
print("Kanal avatari:", "OK" if r.get("ok") else r)
with open("assets/avatar.png", "rb") as f:
    r = requests.post(API + "setMyProfilePhoto", data={"photo": '{"type":"static","photo":"attach://p"}'}, files={"p": f}, timeout=60).json()
print("Bot avatari:", "OK" if r.get("ok") else r.get("description"))
