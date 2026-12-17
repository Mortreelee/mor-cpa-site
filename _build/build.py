"""בונה את עמודי האתר מתבנית אחת.

הכותרת, התפריט והתחתית נמצאים פעם אחת ב-layout.html, והתוכן של כל
עמוד ב-pages/. מוסיפים עמוד (למשל מחשבון)? מוסיפים שורה ל-PAGES,
ואם צריך גם ל-NAV, ומריצים:

    python _build/build.py

הסקריפט כותב את index.html בשורש, תיקייה עם index.html לכל עמוד אחר,
ואת sitemap.xml. GitHub Pages לא מפרסם תיקיות שמתחילות ב-_ ,
כך שהתיקייה הזו לא עולה לאתר.
"""
from pathlib import Path
from urllib.parse import quote

BUILD = Path(__file__).resolve().parent
SITE = BUILD.parent
DOMAIN = "https://mor-cpa.co.il/"

# path = הכתובת באתר ("" = דף הבית). file = קובץ התוכן ב-pages/.
PAGES = [
    {"path": "", "file": "home.html",
     "title": "YOURS by Mor Gal Ohana · החזרי מס, פרישה וקיבוע זכויות, דוחות שנתיים",
     "desc": "החזרי מס, מיסוי פרישה, קיבוע זכויות ודוחות שנתיים — ליווי אישי של רו״ח מוסמכת, בפגישה או בשיחה, לפי מה שנוח לך."},
    {"path": "hechzer-mas/", "file": "hechzer-mas.html", "js": "promo2020.js",
     "title": "החזרי מס לשכירים ולפנסיונרים · YOURS by Mor Gal Ohana",
     "desc": "בודקים בצ'אט קצר אם מגיע לך החזר מס, עד שש שנים אחורה. בדיקה ראשונית ללא עלות, ואם יש החזר — מגישים ועוקבים עד שהכסף נכנס."},
    {"path": "hechzer-mas/hefsedei-hon/", "file": "hefsedei-hon.html",
     "title": "חושבים שהפסדתם בבורסה? החזר מס על הפסדי הון · YOURS",
     "desc": "תיק השקעות ביותר מבנק אחד, גיל 60 עם הכנסה נמוכה או ריבית מפיקדון? ייתכן שהבנק ניכה יותר מדי מס. מה מקזזים, כמה שנים אחורה ומתי חייבים בדוח."},
    {"path": "prisha/", "file": "prisha.html",
     "title": "מיסוי פרישה וקיבוע זכויות · YOURS by Mor Gal Ohana",
     "desc": "פורשים? בודקים את המיסוי של מענקי הפרישה, פריסה, וקיבוע זכויות (טופס 161ד), כדי שיישאר לכם כמה שיותר מהכסף."},
    {"path": "prisha/alut-kibua/", "file": "alut-kibua.html",
     "title": "כמה עולה קיבוע זכויות ומה כולל הטיפול? · YOURS",
     "desc": "הגשת טופס 161ד לרשות המסים היא ללא עלות. מה כולל ליווי מקצועי, מי זכאי לקיבוע, מתי כדאי לבצע אותו ואילו מסמכים מכינים."},
    {"path": "prisha/prisa-doch-shnati/", "file": "prisa-doch-shnati.html",
     "title": "פרסתם מענק פרישה לשנים הבאות? אתם חייבים בהגשת דוח שנתי · YOURS",
     "desc": "מי שקיבל אישור לפרוס מענק פרישה או היוון קצבה לשנים הבאות חייב להגיש דוח שנתי בכל שנת פריסה. מה מגישים, מה מצרפים, ולמה הדוח יכול גם להחזיר מס."},
    {"path": "prisha/gidul-ptor/", "file": "gidul-ptor.html", "js": "gidul-calc.js",
     "title": "הפטור על הפנסיה גדל ב־2027: מה זה אומר למי שעשה קיבוע זכויות · YOURS",
     "desc": "ב־2027 שיעור הפטור על הקצבה המזכה עולה מ־57.5% ל־62.5% מהתקרה, וב־2028 ל־67%. למי זה נוגע, איך בודקים בתלוש שהפטור עודכן, ומה עושים אם לא."},
    {"path": "tiyum-mas/", "file": "tiyum-mas.html",
     "title": "תיאום מס לשנת 2027: למי זה נוגע ומה עושים בינואר · YOURS",
     "desc": "תיאום מס עושים לכל שנה בנפרד. למי שיש כמה מקורות הכנסה, ולמי שעשה קיבוע זכויות ונהנה מפטור שגדל ב־2027. מה זה, מה קורה בלי תיאום, ואיך מתחילים."},
    {"path": "dochot/", "file": "dochot.html",
     "title": "דוחות שנתיים · YOURS by Mor Gal Ohana",
     "desc": "מכינים ומגישים את הדוח השנתי לרשות המסים, כולל הדוחות שמוגשים בשנים שבהן נפרס מענק פרישה."},
    # עצמאים — עוסק פטור ועוסק מורשה. "bot": בעמוד מוטמע בוט פתיחת התיק (data-bot="atzmai")
    {"path": "atzmaim/", "file": "atzmaim.html", "bot": True,
     "title": "הנהלת חשבונות ודוחות לעצמאים · YOURS by Mor Gal Ohana",
     "desc": "עוסק פטור ועוסק מורשה: פתיחת תיק, דיווחי מע״מ ומקדמות, דוח שנתי ותכנון מס."},

    # הבוטים — תבנית אחת (bot.html). bot_file = שם הבוט בשרת (Apps Script); העץ עצמו לא באתר
    {"path": "bdika/hechzer/", "file": "bot.html", "bot": True,
     "title": "בדיקת החזר מס בחינם · YOURS by Mor Gal Ohana",
     "desc": "כמה שאלות קצרות, תוך כמה דקות, ויודעים אם מגיע לך החזר מס. בלי מסמכים ובלי עלות.",
     "bot_file": "hechzer", "bot_kicker": "בדיקת החזר מס",
     "bot_title": "מגיע לך <span class=\"grad\">החזר מס</span>?",
     "bot_lede": "כמה שאלות קצרות, תוך כמה דקות, בלי מסמכים ובלי עלות. בסוף תדעו אם יש כיוון."},
    {"path": "bdika/prisha/", "file": "bot.html", "bot": True,
     "title": "בדיקה מהירה לפורשים · YOURS by Mor Gal Ohana",
     "desc": "פורשים? בשתי דקות מבינים מה כדאי לבדוק: מיסוי המענק, פריסה, קיבוע זכויות והחזר מס.",
     "bot_file": "prisha", "bot_kicker": "בדיקה מהירה לפורשים",
     "bot_title": "מה כדאי לבדוק <span class=\"grad\">בפרישה שלך</span>?",
     "bot_lede": "שתי דקות של שאלות קצרות, ובסוף רשימה ברורה של מה ששווה לבדוק במקרה שלך."},
    {"path": "bdika/atzmai/", "file": "bot.html", "bot": True,
     "title": "פתיחת תיק לעצמאי · YOURS by Mor Gal Ohana",
     "desc": "פותחים עסק? שתי דקות של פרטים בסיסיים, ואנחנו מכינים את פתיחת התיקים מול הרשויות.",
     "bot_file": "atzmai", "bot_kicker": "פתיחת תיק לעצמאי",
     "bot_title": "יוצאים לדרך <span class=\"grad\">עצמאית</span>?",
     "bot_lede": "שתי דקות של פרטים בסיסיים, ואנחנו מכינים את פתיחת התיקים מול כל הרשויות."},

    # מחשבונים — "js" = קובץ ב-assets/ שנטען רק בעמוד הזה
    {"path": "maamarim/", "file": "maamarim.html",
     "title": "מאמרים: מס, פרישה וזכויות · YOURS",
     "desc": "מאמרים קצרים על החזרי מס, תיאום מס, פרישה וקיבוע זכויות: מה חשוב לדעת, ומה עושים."},
    {"path": "machshevon/", "file": "machshevon.html",
     "title": "מחשבונים למס — קיבוע זכויות, גיל פרישה ועוד · YOURS by Mor Gal Ohana",
     "desc": "מחשבונים חינמיים למס: קיבוע זכויות, גיל פרישה ועוד. תשובה מהירה, ובדיקה מלאה כשצריך."},
    {"path": "machshevon/gil-prisha/", "file": "machshevon-gil.html", "js": "gil-calc.js",
     "title": "מחשבון גיל פרישה — מתי תגיעו לגיל פרישה · YOURS by Mor Gal Ohana",
     "desc": "מחשבון גיל פרישה לפי חוק גיל פרישה: 67 לגבר, ולאישה בין 62 ל-65 לפי חודש הלידה. באיזה גיל ובאיזה חודש בדיוק."},
    {"path": "machshevon/kibua/", "file": "machshevon-kibua.html", "js": "kibua-calc.js",
     "title": "מחשבון קיבוע זכויות 2026 — כמה מהקצבה פטור ממס · YOURS by Mor Gal Ohana",
     "desc": "מחשבון קיבוע זכויות 2026: כמה מהקצבה שלך תהיה פטורה ממס, כמה זה חוסך בכל חודש, ואיך מענקי פרישה והיוון משפיעים על סל ההון הפטור."},
    {"path": "machshevon/madad/", "file": "machshevon-madad.html", "js": "madad-calc.js",
     "title": "מחשבון הצמדה למדד — כמה הסכום שווה היום · YOURS by Mor Gal Ohana",
     "desc": "מחשבון הצמדה למדד המחירים לצרכן: שכר דירה, מזונות, הלוואה או חוזה. מזינים סכום ושני חודשי מדד, ומקבלים את הסכום המוצמד, לפי נתוני הלמ\"ס."},
    {"path": "machshevon/hafkadot/", "file": "machshevon-hafkadot.html", "js": "hafkadot-calc.js",
     "title": "מחשבון הפקדות לעצמאי 2026 — כמה מס חוסכים בפנסיה ובקרן השתלמות · YOURS by Mor Gal Ohana",
     "desc": "מחשבון לעצמאים: כמה עוד כדאי להפקיד השנה לפנסיה ולקרן השתלמות, וכמה מס הכנסה זה חוסך. כולל ההטבה מגיל 50 וחובת ההפקדה לפנסיה."},
    {"path": "machshevon/mas-yachid/", "file": "machshevon-mas.html", "js": "mas-calc.js",
     "title": "מחשבון מס הכנסה 2020–2026 — כמה מס יורד לך · YOURS by Mor Gal Ohana",
     "desc": "מחשבון מס הכנסה ליחיד לשנים 2020–2026: מדרגות המס, נקודות זיכוי לילדים, תואר וחייל משוחרר, והטבת יישוב מוטב — כמה מס יורד וכמה נשאר לך."},

    {"path": "pratiut/", "file": "pratiut.html",
     "title": "מדיניות פרטיות · YOURS by Mor Gal Ohana",
     "desc": "איזה מידע אנחנו אוספים באתר, למה, למי הוא מועבר ואילו זכויות יש לכם."},
]

# התפריט העליון.
NAV = [
    ("hechzer-mas/", "החזרי מס"),
    ("tiyum-mas/", "תיאום מס"),
    ("prisha/", "פרישה וקיבוע זכויות"),
    ("dochot/", "דוחות שנתיים"),
    ("atzmaim/", "עצמאים"),
    ("maamarim/", "מאמרים"),
    ("machshevon/", "מחשבונים"),
]

WA_ICON = (BUILD / "wa-icon.svg").read_text(encoding="utf-8").strip()

# ---------- סימון מובנה לגוגל (JSON-LD) ----------
# בדף הבית: מי העסק (בלי כתובת). בשאר העמודים: פירורי לחם (בית › פרישה › העמוד).
# CRUMB = השם הקצר של כל עמוד בפירורי הלחם; עמוד שלא ברשימה מקבל את הכותרת עד " · " או " — ".
CRUMB = {
    "hechzer-mas/": "החזרי מס", "hechzer-mas/hefsedei-hon/": "הפסדים בבורסה",
    "prisha/": "פרישה וקיבוע זכויות",
    "prisha/alut-kibua/": "כמה עולה קיבוע זכויות",
    "prisha/prisa-doch-shnati/": "דוח שנתי למי שפרס מענק פרישה",
    "prisha/gidul-ptor/": "הפטור על הפנסיה גדל ב־2027",
    "tiyum-mas/": "תיאום מס לשנת 2027",
    "dochot/": "דוחות שנתיים",
    "atzmaim/": "עצמאים",
    "maamarim/": "מאמרים",
    "machshevon/": "מחשבונים",
    "pratiut/": "מדיניות פרטיות",
}
BUSINESS = {
    "@context": "https://schema.org",
    "@type": "AccountingService",
    "@id": DOMAIN + "#business",
    "name": "YOURS by Mor Gal Ohana",
    "alternateName": "מור גל אוחנה, רואת חשבון",
    "url": DOMAIN,
    "image": DOMAIN + "assets/home.jpg",
    "telephone": "+972-52-548-6486",
    "areaServed": {"@type": "Country", "name": "ישראל"},
    "inLanguage": "he",
    "knowsAbout": ["החזרי מס", "מיסוי פרישה", "קיבוע זכויות", "תיאום מס",
                   "דוחות שנתיים", "עצמאים"],
}


def crumb_name(p):
    if p["path"] in CRUMB:
        return CRUMB[p["path"]]
    return p["title"].split(" · ")[0].split(" — ")[0]


def schema(page):
    import json
    if not page["path"]:
        data = BUSINESS
    else:
        by_path = {p["path"]: p for p in PAGES}
        parts = page["path"].strip("/").split("/")
        items = [{"name": "בית", "item": DOMAIN}]
        for i in range(1, len(parts) + 1):
            path = "/".join(parts[:i]) + "/"
            if path in by_path:          # למשל bdika/ — אין עמוד, מדלגים
                items.append({"name": crumb_name(by_path[path]), "item": DOMAIN + path})
        data = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [dict({"@type": "ListItem", "position": n}, **it)
                                for n, it in enumerate(items, 1)],
        }
    return ('<script type="application/ld+json">\n'
            + json.dumps(data, ensure_ascii=False, indent=1) + "\n</script>")


def wa_link(text):
    return "https://wa.me/972525486486?text=" + quote(text)


def render(page):
    depth = page["path"].count("/")
    root = "../" * depth if depth else ""
    nav, foot = [], []
    for href, label in NAV:
        url = root + href
        active = ' aria-current="page"' if href == page["path"] else ""
        nav.append(f'      <a href="{url}"{active}>{label}</a>')
        foot.append(f'      <a href="{url}">{label}</a>')

    content = (BUILD / "pages" / page["file"]).read_text(encoding="utf-8")
    html = (BUILD / "layout.html").read_text(encoding="utf-8")
    for key, val in {
        "{{content}}": content,
        "{{nav}}": "\n".join(nav),
        "{{footer_nav}}": "\n".join(foot),
        "{{title}}": page["title"],
        "{{desc}}": page["desc"],
        "{{path}}": page["path"],
        "{{schema}}": schema(page),
        "{{scripts}}": (f'\n<script src="{root}assets/bot.js"></script>' if page.get("bot") else "")
                       + (f'\n<script src="{root}assets/{page["js"]}"></script>' if page.get("js") else ""),
    }.items():
        html = html.replace(key, val)
    for key in ("bot_file", "bot_kicker", "bot_title", "bot_lede"):
        html = html.replace("{{" + key + "}}", page.get(key, ""))
    # אחרי שהתוכן בפנים — מחליפים את הקיצורים שמופיעים גם בתוכו
    html = html.replace("{{wa_icon}}", WA_ICON)
    html = html.replace("{{wa_refund}}", wa_link("היי מור, אשמח לבדוק זכאות להחזר מס"))
    html = html.replace("{{wa_prisha}}", wa_link("היי מור, אני לקראת פרישה ואשמח לבדוק את המיסוי"))
    html = html.replace("{{wa_dochot}}", wa_link("היי מור, אשמח לקבל הצעה לדוח שנתי"))
    html = html.replace("{{wa_atzmai}}", wa_link("היי מור, אני עצמאי/ת ואשמח לשמוע על ליווי"))
    html = html.replace("{{wa_general}}", wa_link("היי מור, הגעתי מהאתר ואשמח לשמוע פרטים"))
    html = html.replace("{{root}}", root)
    return html


for page in PAGES:
    out = SITE / page["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(page), encoding="utf-8", newline="\n")
    print("wrote", out.relative_to(SITE))

urls = "\n".join(f"  <url>\n    <loc>{DOMAIN}{p['path']}</loc>\n  </url>" for p in PAGES)
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"{urls}\n</urlset>\n", encoding="utf-8", newline="\n")
print("wrote sitemap.xml")
