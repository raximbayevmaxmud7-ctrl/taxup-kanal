import sys; sys.path.insert(0, ".")
from tools.cards import card
A = "images/2026-12-01/"; B = "images/2026-12-02/"
card(A+"1.png","XUSH KELIBSIZ","TaxUp — soliq, 1C va buxgalteriya har kuni",
 ["08:30 yangilik · 11:00 1C layfxak","14:30 soliq layfxak · 17:30 imtiyoz","13:00 · 16:00 · 19:00 — viktorina","Muddatlar 3 kun oldin eslatiladi"])
card(A+"2.png","YANGILIK · 1-dekabr","Qarz va omborda saqlash shartnomalari endi soliqda ro'yxatga olinadi",
 ["PF-95-son Farmon (19.05.2026)","my.soliq.uz da yangi interaktiv xizmat","Sotuvchi ham, xaridor ham kirita oladi"])
card(A+"3.png","SOLIQ LAYFXAK","Qarz shartnomasini 2 daqiqada ro'yxatdan o'tkazing",
 ["Barcha xizmatlar → Yuridik shaxslar","Soliq hisobi → Shartnomalarni ro'yxatdan o'tkazish","Kataklarni to'ldiring va yuboring"])
card(A+"4.png","TEST · 1/3","Jismoniy shaxslardan olinadigan daromad solig'i stavkasi necha foiz?",big="%")
card(A+"5.png","TEST · 2/3","Foyda solig'ining umumiy stavkasi necha foiz?",big="%")
card(A+"6.png","TEST · 3/3","Qarz shartnomasini my.soliq.uz da qaysi xizmatda ro'yxatga qo'yamiz?",big="?")
card(A+"7.png","1C LAYFXAK","1C da vaqtni tejaydigan 3 ta tezkor tugma",["Ctrl+F — ro'yxatdan tez qidirish","Ctrl+F2 — kalkulyator","Ctrl+F3 — kalendar"])
card(A+"8.png","SOLIQ IMTIYOZI","Farzandingiz xususiy bog'cha yoki maktabda o'qisa — JShDS imtiyozi",
 ["Kimga: ota-ona yoki farzandlikka oluvchi","Nima: oyiga 3 mln so'mgacha soliqsiz","Hujjat: ariza, shartnoma, metrika"])
card(B+"1.png","YANGILIK · 2-dekabr","Mol-mulk va yer solig'i imtiyozi: 2026 yil yakuni hal qiladi",
 ["Daromad imtiyoz summasidan ko'p bo'lsin","Har bir xodimga oyiga kamida 2 MHTEKM","O'rtacha xodimlar soni kamida 3 nafar"])
card(B+"2.png","1C LAYFXAK","Yil yopilishidan oldin hujjatlarni guruh bo'lib qayta o'tkazing",
 ["Arxiv nusxa oling","Operatsiyalar → Davrni yopish → Guruh bo'yicha qayta o'tkazish","Davr: 01.01 – 30.11.2026"])
card(B+"3.png","TEST · 1/3","Imtiyoz uchun o'rtacha xodimlar soni kamida nechta bo'lishi kerak?",big="?")
card(B+"4.png","TEST · 2/3","QQSning umumiy stavkasi necha foiz?",big="%")
card(B+"5.png","TEST · 3/3","Noyabr uchun QQS hisobotining oxirgi kuni qachon?",big="20?")
card(B+"6.png","SOLIQ LAYFXAK","Soliq qarzini \"Soliq\" ilovasi orqali to'lash",["Soliq biznes → Qarzdorlik","Shaxsiy kartani biriktiring","Qarzni to'lang"])
card(B+"7.png","SOLIQ IMTIYOZI","AOSdan foyda solig'iga birinchi marta o'tsangiz: 1 yil ozod",
 ["Kimga: birinchi marta o'tgan korxona","Nima: keyingi yil foyda solig'isiz","Asos: O'RQ-1108, 2026 yildan"])
print("ok")
