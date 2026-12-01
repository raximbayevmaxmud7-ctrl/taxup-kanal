"""TaxUp post kartochkalari (1080x1080 PNG), HTML/CSS + Chrome orqali chiziladi.

Ishlatish:
    from tools.cards import card, GREEN, GOLD, VIOLET, RED
    card("images/D/1.png", "YANGILIK · 3-dekabr", "Sarlavha", ["band 1", "band 2"])
    card(..., accent=GOLD)                       # layfxak (bandlar raqamlanadi)
    card(..., accent=VIOLET, big="?")            # test
    card(..., accent=RED, big="15.12")           # muddat eslatmasi
    card(path, "VAZIYAT · SOLIQ", "Savol", ["holat 1", "holat 2"])   # muammoli vaziyat (to'q sariq)
    card(path, "YECHIM · SOLIQ", "Javob", ["asos", "hujjat"])        # yechim (moviy-yashil)
    card(path, "SOLIQ IMTIYOZI", "Sarlavha", ["kimga", "nima", "shart"])  # imtiyoz (ko'k)
Tur teg matnidan ham aniqlanadi: YANGILIK, LAYFXAK, TEST, ESLATMA, XUSH.
"""
import html
import os

from playwright.sync_api import sync_playwright

GREEN = "#10B981"
GOLD = "#F59E0B"
VIOLET = "#8B5CF6"
RED = "#EF4444"
BLUE = "#3B82F6"
ORANGE = "#F97316"
TEAL = "#14B8A6"

PHONE = "+998 94 116 16 17  ·  +998 99 967 55 77"
HANDLE = "@TaxUp_uz"

ICONS = {
    "news": '<path d="M4 5h13v14H6a2 2 0 0 1-2-2V5z"/><path d="M17 9h3v8a2 2 0 0 1-2 2"/><path d="M8 9h5M8 13h5M8 17h3"/>',
    "tip": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V17h5v-1.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
    "quiz": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17h.01"/>',
    "alert": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "gift": '<path d="M20 12v9H4v-9"/><path d="M2 7h20v5H2z"/><path d="M12 21V7"/><path d="M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7z"/><path d="M12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z"/>',
    "case": '<circle cx="12" cy="12" r="9"/><path d="M12 7v6"/><path d="M12 17h.01"/>',
    "solve": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16.5 9.5"/>',
    "hello": '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
}
CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
LOGO = '<svg viewBox="0 0 24 24"><path d="M4 18l6-6 4 4 6-7"/><path d="M14 9h6v6"/></svg>'


def _kind(tag, accent):
    t = tag.upper()
    for key, kind in (("ESLATMA", "alert"), ("LAYFXAK", "tip"), ("TEST", "quiz"),
                      ("XUSH", "hello"), ("IMTIYOZ", "gift"), ("VAZIYAT", "case"), ("YECHIM", "solve"), ("YANGILIK", "news")):
        if key in t:
            return kind
    return {GOLD: "tip", RED: "alert", VIOLET: "quiz"}.get(accent, "news")


DEFAULT_ACCENT = {"news": GREEN, "tip": GOLD, "quiz": VIOLET, "alert": RED, "hello": BLUE, "gift": BLUE, "case": ORANGE, "solve": TEAL}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;font-family:'Inter Display','Inter',sans-serif;color:#fff;
 background:#070F22;overflow:hidden;-webkit-font-smoothing:antialiased}
.c{position:relative;width:1080px;height:1080px;padding:72px 80px 64px;display:flex;flex-direction:column;
 background:radial-gradient(1100px 700px at 100% 0%,color-mix(in srgb,var(--a) 30%,transparent),transparent 60%),
 radial-gradient(900px 600px at 0% 100%,rgba(59,130,246,.14),transparent 60%),
 linear-gradient(160deg,#0C1A3A 0%,#070F22 70%)}
.grid{position:absolute;inset:0;opacity:.07;
 background-image:linear-gradient(#fff 1px,transparent 1px),linear-gradient(90deg,#fff 1px,transparent 1px);
 background-size:60px 60px;-webkit-mask-image:radial-gradient(circle at 80% 15%,#000,transparent 65%)}
.arrow{position:absolute;right:-60px;bottom:-40px;width:520px;height:520px;opacity:.06}
.arrow path{stroke:#fff;stroke-width:2.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
.top{position:relative;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:18px}
.logo{width:64px;height:64px;border-radius:18px;display:grid;place-items:center;
 background:linear-gradient(135deg,var(--a),color-mix(in srgb,var(--a) 55%,#fff));
 box-shadow:0 10px 30px color-mix(in srgb,var(--a) 45%,transparent)}
.logo svg{width:38px;height:38px}
.logo path{stroke:#06101F;stroke-width:2.6;fill:none;stroke-linecap:round;stroke-linejoin:round}
.name{font-size:38px;font-weight:800;letter-spacing:-.5px;line-height:1}
.sub{font-size:19px;color:#94A3C4;margin-top:6px;font-weight:500;letter-spacing:.2px}
.chip{display:flex;align-items:center;gap:12px;padding:14px 24px;border-radius:999px;font-size:22px;
 font-weight:700;letter-spacing:1.2px;color:var(--a);background:color-mix(in srgb,var(--a) 14%,transparent);
 border:1.5px solid color-mix(in srgb,var(--a) 45%,transparent)}
.chip svg{width:28px;height:28px}
.chip path,.chip circle{stroke:var(--a);stroke-width:2;fill:none;stroke-linecap:round;stroke-linejoin:round}
.main{position:relative;flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px}
.bar{width:88px;height:8px;border-radius:8px;background:var(--a)}
h1{font-size:var(--fs);line-height:1.08;font-weight:800;letter-spacing:-1.5px;max-width:900px}
.big{font-size:190px;font-weight:900;line-height:.9;letter-spacing:-6px;
 background:linear-gradient(135deg,var(--a),color-mix(in srgb,var(--a) 40%,#fff));
 -webkit-background-clip:text;color:transparent}
.list{display:flex;flex-direction:column;gap:18px;padding:34px 38px;border-radius:28px;
 background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.09)}
.it{display:flex;gap:20px;align-items:flex-start;font-size:31px;line-height:1.3;font-weight:500;color:#E6ECF8}
.dot{flex:none;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;margin-top:1px;
 background:color-mix(in srgb,var(--a) 18%,transparent);color:var(--a);font-size:22px;font-weight:800}
.dot svg{width:24px;height:24px}.dot path{stroke:var(--a);stroke-width:3;fill:none;stroke-linecap:round;stroke-linejoin:round}
.opts{display:flex;gap:16px}
.o{width:76px;height:76px;border-radius:20px;display:grid;place-items:center;font-size:32px;font-weight:800;
 background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.14);color:#CBD5EC}
.hint{font-size:26px;color:#94A3C4;font-weight:500;align-self:center;margin-left:10px}
.foot{position:relative;display:flex;justify-content:space-between;align-items:center;padding-top:26px;
 border-top:1px solid rgba(255,255,255,.1);font-size:22px;color:#94A3C4;font-weight:600}
.foot b{color:#fff;font-weight:700}
"""


def _html(tag, title, lines, accent, big):
    kind = _kind(tag, accent)
    a = accent or DEFAULT_ACCENT[kind]
    e = html.escape
    n = len(title)
    fs = 82 if n <= 40 else 72 if n <= 60 else 64 if n <= 80 else 56
    if big:
        fs = min(fs, 68)
    items = []
    for i, ln in enumerate(lines or []):
        mark = str(i + 1) if kind == "tip" else CHECK
        items.append(f'<div class="it"><div class="dot">{mark}</div><div>{e(ln)}</div></div>')
    if kind == "quiz":
        body = ('<div class="opts">' + "".join(f'<div class="o">{x}</div>' for x in "ABCD")
                + '<div class="hint">Javobni so\'rovnomada tanlang 👇</div></div>')
        lines_html = ""
    else:
        body = ""
        lines_html = f'<div class="list">{"".join(items)}</div>' if items else ""
    big_html = f'<div class="big">{e(big)}</div>' if big else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="c" style="--a:{a};--fs:{fs}px">
<div class="grid"></div>
<svg class="arrow" viewBox="0 0 24 24"><path d="M3 19l6-6 4 4 8-9"/><path d="M15 8h6v6"/></svg>
<div class="top"><div class="brand"><div class="logo">{LOGO}</div>
<div><div class="name">TaxUp</div><div class="sub">Soliq · Buxgalteriya · 1C</div></div></div>
<div class="chip"><svg viewBox="0 0 24 24">{ICONS[kind]}</svg>{e(tag.upper())}</div></div>
<div class="main"><div class="bar"></div>{big_html}<h1>{e(title)}</h1>{lines_html}{body}</div>
<div class="foot"><span><b>{HANDLE}</b> &nbsp;·&nbsp; t.me/TaxUp_uz</span><span>{PHONE}</span></div>
</div></body></html>"""


_PW = None
_BROWSER = None


def _browser():
    global _PW, _BROWSER
    if _BROWSER is None:
        _PW = sync_playwright().start()
        exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        _BROWSER = _PW.chromium.launch(executable_path=exe, args=["--no-sandbox"])
    return _BROWSER


def card(path, tag, title, lines=(), accent=None, big=None):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    page = _browser().new_page(viewport={"width": 1080, "height": 1080}, device_scale_factor=1)
    page.set_content(_html(tag, title, list(lines), accent, big), wait_until="load")
    page.wait_for_timeout(150)
    page.screenshot(path=path, type="png")
    page.close()
    return path
