import sys, json; sys.path.insert(0, ".")
from tools.cards import card
A = "images/2026-12-01/"; D = "2026-12-01"
F = "\n\n📌 @TaxUp_uz\n📞 +998 94 116 16 17 | +998 99 967 55 77"
Q = lambda t: f"\n\n💬 Javobingizni izohda yozing. ✅ Yechim bugun {t} da."
posts = [
 dict(n=9, time="16:50", tag="VAZIYAT · BUXGALTERIYA", title="Ketayotgan xodimda 5 mln so'm qaytarilmagan bo'nak bor",
  lines=["Oxirgi hisob-kitob: 6 mln so'm","Hammasini ushlab qolsa bo'ladimi?","Qolgan qarz nima bo'ladi?"],
  text="🧩 **Vaziyat · Buxgalteriya**\n\nXodim ishdan ketyapti. Unga xizmat safari uchun berilgan **5 mln so'm bo'nak** hisoboti topshirilmagan va qaytarilmagan.\n\nOxirgi hisob-kitob (ish haqi + ishlatilmagan ta'til kompensatsiyasi) — **6 mln so'm**.\n\n❓ Buxgalter 5 mln so'mning hammasini oxirgi hisob-kitobdan ushlab qola oladimi? Ushlab qolinmagan qismi bilan nima qilinadi?"+Q("19:00")),
 dict(n=10, time="17:30", tag="VAZIYAT · SOLIQ", title="Noyabr hisoboti 10 kun kechikdi. Jarima bormi?",
  lines=["Hisobot 25-dekabrda topshirildi","Soliq o'sha kuni to'landi","Avval hech qachon kechikmagan"],
  text="🧩 **Vaziyat · Soliq**\n\nKorxona noyabr oyi uchun ish haqi bo'yicha hisobotni (JShDS va ijtimoiy soliq) muddatidan **10 kun kechikib** — 25-dekabrda topshirdi. Soliq ham shu kuni to'liq to'landi.\n\nKorxona bungacha hisobotni hech qachon kechiktirmagan.\n\n❓ Direktorga jarima qo'llanadimi? Qanday shartlarda jarimadan qutulish mumkin?"+Q("20:00")),
 dict(n=11, time="18:15", tag="VAZIYAT · 1C", title="Ombor qoldig'i minusga tushib ketdi",
  lines=["Sotuv kirimdan oldin kiritilgan","Hisobotda: −20 dona","Tannarx noto'g'ri chiqdi"],
  text="🧩 **Vaziyat · 1C**\n\nOperator tovar sotuvini kiritdi, kirim hujjatini esa keyin, **keyingi sana bilan** kiritdi.\n\nNatijada ombor hisobotida tovar qoldig'i **−20 dona** ko'rinmoqda, sotuv tannarxi esa noto'g'ri hisoblandi.\n\n❓ 1C da buni qanday to'g'rilash kerak, va qaysi hisobot bilan tekshirasiz?"+Q("20:45")),
 dict(n=12, time="19:00", tag="YECHIM · BUXGALTERIYA", title="Bo'nak qarzini ushlab qolish: 50% chegarasi", reply=9,
  lines=["Mehnat kodeksi 270-modda","6 mln × 50% = 3 mln ushlanadi","Qolgan 2 mln — kelishuv yoki sud"],
  text="✅ **Yechim · Buxgalteriya: bo'nak qarzi**\n\n**Yo'q, 5 mln so'mning hammasini ushlab bo'lmaydi.**\n\n🔢 **Hisob:**\n• har bir to'lovda ushlab qolish hisoblangan ish haqining **50% idan** oshmasligi kerak\n• 6 mln × 50% = **3 mln so'm** ushlanadi\n• qolgan **2 mln so'm**ni xodim ixtiyoriy qaytaradi (kassaga yoki kartaga), aks holda sud orqali undiriladi\n\n📜 **Asos:** Mehnat kodeksi 270-modda. Aliment va axloq tuzatish ishlari bo'yicha ushlashda chegara 70%.\n\n📋 **Hujjatlar va provodka:**\n• ushlab qolish to'g'risida buyruq\n• xodimdan qarz bo'yicha tilxat yoki kelishuv\n• Dt 6710 – Kt 4220 (bo'nak turiga qarab hisob farq qilishi mumkin)\n\n⚠️ **Xato:** butun qarzni oxirgi hisob-kitobdan ushlash. Xodim shikoyat qilsa, ortiqcha ushlangan summa qaytariladi."),
 dict(n=13, time="20:00", tag="YECHIM · SOLIQ", title="Kechikkan hisobot: 3 shart bajarilsa — jarima yo'q", reply=10,
  lines=["1. Birinchi marta","2. 30 kun ichida topshirilgan","3. Soliq to'langan"],
  text="✅ **Yechim · Soliq: kechikkan hisobot**\n\n**Bu holatda jarima qo'llanmaydi**, chunki uchala shart ham bajarilgan.\n\n🔢 **Shartlar (bir vaqtda):**\n1. qoidabuzarlik **birinchi marta**\n2. hisobot aniqlangan kundan **30 kalendar kun ichida** topshirilgan\n3. zarar qoplangan, ya'ni **soliq to'langan**\n\nShart bajarilmasa, har bir hisobot uchun jarima — **BHMning 10 baravari**.\n\n📜 **Asos:** MJtK'dagi soliq hisobotini kechiktirish uchun javobgarlik va undan ozod qilish tartibi.\n\n📋 **Hujjatlar:** topshirilgan hisobot kvitansiyasi, to'lov topshiriqnomasi.\n\n⚠️ **Xato:** \"jarima yo'q — demak hech narsa yo'q\" deb o'ylash. Soliq muddatidan kech to'langan kunlar uchun **penya** baribir hisoblanadi."),
 dict(n=14, time="20:45", tag="YECHIM · 1C", title="Minus qoldiqni 3 qadamda to'g'rilang", reply=11,
  lines=["Kirim sanasini sotuvdan oldinga qo'ying","Hujjatlarni qayta o'tkazing","Ombor hisoboti bilan tekshiring"],
  text="✅ **Yechim · 1C: minus qoldiq**\n\n🔢 **Qadamlar:**\n1. Kirim hujjatini oching va uning sanasi/vaqtini **sotuvdan oldinga** qo'ying (haqiqiy kirim sanasi bo'yicha)\n2. **Operatsiyalar → Hujjatlarni guruh bo'yicha qayta o'tkazish** — davrni tanlang va qayta o'tkazing\n3. Oy yopilgan bo'lsa, **oyni yopishni** qayta bajaring\n\nTekshirish: **TMZ bo'yicha aylanma qaydnoma** yoki ombor qoldiqlari hisobotida minus yo'qolishi kerak.\n\n📜 **Asos:** BHMS 4 «Tovar-moddiy zaxiralar»: tovar kirim qilinmasdan hisobdan chiqarilmaydi.\n\n📋 **Hujjatlar:** yuk xati, hisobvaraq-faktura sanasi bilan solishtiring.\n\n⚠️ **Xato:** minusni «inventarizatsiya ortiqchasi» bilan yopish. Bu tannarxni buzadi.\n\nℹ️ Menyu nomlari 1C versiyasiga qarab farq qilishi mumkin."),
]
fn = f"posts/{D}.json"; data = json.load(open(fn)); have = {p["id"] for p in data}
for p in posts:
    pid = f"{D}-{p['n']}"; img = f"{A}{p['n']}.png"
    card(img, p["tag"], p["title"], p["lines"])
    if pid in have: continue
    item = dict(id=pid, time=p["time"], type="photo", image=img, text=p["text"]+F)
    if "reply" in p: item["reply_to"] = f"{D}-{p['reply']}"
    data.append(item)
json.dump(data, open(fn, "w"), ensure_ascii=False, indent=1)
import re
for p in data[-6:]:
    vis = re.sub(r"\*\*|\[|\]\([^)]*\)", "", p["text"])
    print(p["id"], p["time"], len(vis), "FinPlus" in p["text"])
