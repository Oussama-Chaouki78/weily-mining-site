"""Génère le site statique Weily Mining (hors GoDaddy) dans ./dist
Usage :  python3 build_site.py            -> images servies depuis le CDN GoDaddy actuel
         python3 build_site.py --local    -> images servies depuis /assets/img (après fetch_images.sh)
Réglages à compléter avant mise en ligne : FORM_ENDPOINT et SITE_URL ci-dessous."""
import html, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opencc import OpenCC
import content as C
from content import IMG, IMG2, HOME, DISCOVER, MINE, ABOUT, TEAM
from ar import AR

BASE = os.environ.get("WM_BASE", "").rstrip("/")          # ex. /weily-mining-site pour la préversion GitHub Pages, vide sur weilymining.com
SITE_URL = os.environ.get("WM_SITE_URL", "https://weilymining.com").rstrip("/")
FORM_ENDPOINT = "https://formsubmit.co/ajax/contact@weilymining.com"   # vide = formulaire désactivé
LOCAL = "--local" in sys.argv

cc = OpenCC("s2tw")
LANGS = [("fr", "Français"), ("en", "English"), ("zh-tw", "繁體中文"), ("zh-cn", "简体中文"), ("ru", "Русский"), ("hi", "हिन्दी"), ("ar", "العربية")]
HTML_LANG = {"fr": "fr", "en": "en", "zh-tw": "zh-Hant", "zh-cn": "zh-Hans", "ru": "ru", "hi": "hi", "ar": "ar"}

_seen = []
def _walk(o):
    if isinstance(o, dict):
        if set(o.keys()) == {"fr", "en", "zh", "ru", "hi"}:
            if o["en"] not in _seen: _seen.append(o["en"])
        else:
            for v in o.values(): _walk(v)
    elif isinstance(o, (list, tuple)):
        for v in o: _walk(v)
for _n in ["HOME", "DISCOVER", "MINE", "ABOUT", "TEAM"]: _walk(getattr(C, _n))
assert len(_seen) == len(AR)
LRM = "‎"
AR_BY_EN = dict(zip(_seen, [x.replace("S.A.", "S.A." + LRM).replace("S.a.r.l.", "S.a.r.l." + LRM).replace("Ltd.", "Ltd." + LRM) for x in AR]))

def tr(t, lang):
    if lang == "zh-cn": return t["zh"]
    if lang == "zh-tw": return cc.convert(t["zh"])
    if lang == "ar": return AR_BY_EN[t["en"]]
    return t[lang]

def e(t, lang): return html.escape(tr(t, lang))

def U(fr, en, zh, ru, hi, ar):
    return {"fr": fr, "en": en, "zh-cn": zh, "zh-tw": cc.convert(zh), "ru": ru, "hi": hi, "ar": ar}

UI = {
 "home": U("Accueil", "Home", "首页", "Главная", "होम", "الرئيسية"),
 "contact": U("Contact", "Contact", "联系我们", "Контакты", "संपर्क", "اتصل بنا"),
 "news": U("Actualités", "News", "新闻", "Новости", "समाचार", "الأخبار"),
 "gallery": U("Galerie", "Gallery", "图片集", "Галерея", "गैलरी", "معرض الصور"),
 "contact_title": U("Contactez-nous", "Contact Us", "联系我们", "Свяжитесь с нами", "हमसे संपर्क करें", "اتصل بنا"),
 "contact_sub": U("Contactez notre équipe", "Get in touch with our team", "联系我们的团队", "Свяжитесь с нашей командой", "हमारी टीम से संपर्क करें", "تواصل مع فريقنا"),
 "contact_p": U("Pour toute demande commerciale, fournisseur, recrutement ou relations communautaires, envoyez-nous un message et notre équipe vous répondra. Nos bureaux sont joignables aux horaires ci-dessous.",
                "For business, supplier, recruitment or community enquiries, send us a message and our team will get back to you. Our offices can be reached during the business hours below.",
                "如有商务、供应商、招聘或社区事务方面的需求，请给我们留言，我们的团队会尽快回复。您可在以下办公时间联系我们。",
                "По вопросам сотрудничества, поставок, трудоустройства и работы с местными сообществами отправьте нам сообщение, и наша команда свяжется с вами. С нашим офисом можно связаться в указанные ниже часы работы.",
                "व्यावसायिक, आपूर्तिकर्ता, भर्ती या समुदाय से जुड़े प्रश्नों के लिए हमें संदेश भेजें, हमारी टीम आपसे संपर्क करेगी। हमारे कार्यालय से नीचे दिए गए समय में संपर्क किया जा सकता है।",
                "للاستفسارات التجارية أو استفسارات المورّدين أو التوظيف أو العلاقات المجتمعية، أرسل لنا رسالة وسيتواصل معك فريقنا. يمكن التواصل مع مكاتبنا خلال ساعات العمل أدناه."),
 "hours": U("Horaires de bureau", "Business Hours", "办公时间", "Часы работы", "कार्यालय समय", "ساعات العمل"),
 "addr": U("Niagassola, Siguiri, Guinée", "Niagassola, Siguiri, Guinea", "几内亚 锡吉里 尼亚加索拉", "Ниагассола, Сигири, Гвинея", "नियागासोला, सिगिरी, गिनी", "نياغاسولا، سيغيري، غينيا"),
 "f_name": U("Nom", "Name", "姓名", "Имя", "नाम", "الاسم"),
 "f_email": U("E-mail", "Email", "电子邮箱", "Эл. почта", "ईमेल", "البريد الإلكتروني"),
 "f_msg": U("Message", "Message", "留言", "Сообщение", "संदेश", "الرسالة"),
 "f_send": U("Envoyer", "Send", "发送", "Отправить", "भेजें", "إرسال"),
 "f_ok": U("Merci pour votre message. Nous vous répondrons sous 48 heures.", "Thank you for your inquiry. We will contact you within 48 hours.", "感谢您的留言，我们将在 48 小时内与您联系。", "Спасибо за ваше сообщение. Мы свяжемся с вами в течение 48 часов.", "आपके संदेश के लिए धन्यवाद। हम 48 घंटों के भीतर आपसे संपर्क करेंगे।", "شكراً على رسالتك. سنتواصل معك خلال 48 ساعة."),
 "f_err": U("L'envoi a échoué, merci de réessayer.", "Sending failed, please try again.", "发送失败，请重试。", "Не удалось отправить, попробуйте ещё раз.", "भेजना विफल रहा, कृपया पुनः प्रयास करें।", "تعذّر الإرسال، يرجى المحاولة مرة أخرى."),
 "rights": U("Tous droits réservés.", "All rights reserved.", "版权所有。", "Все права защищены.", "सर्वाधिकार सुरक्षित।", "جميع الحقوق محفوظة."),
 "menu": U("Menu", "Menu", "菜单", "Меню", "मेनू", "القائمة"),
 "lang": U("Langue", "Language", "语言", "Язык", "भाषा", "اللغة"),
 "news_empty": U("Aucune actualité pour le moment.", "No news at the moment.", "暂无新闻。", "Новостей пока нет.", "फ़िलहाल कोई समाचार नहीं है।", "لا توجد أخبار حالياً."),
}

PAGES = [  # (fichier, clé de menu ou texte, dans le menu)
 ("index.html", "home"), ("discover.html", HOME["c1"]), ("mine.html", HOME["c2"]), ("about.html", HOME["c3"]),
 ("team.html", HOME["c4"]), ("news.html", "news"), ("contact.html", "contact"),
]
GALLERY = ["Weily_Mining.jpg", "20250204_093156.jpg", "Image_1694089380915.jpg", "WhatsApp%20Image%202026-02-05%20at%2011.18.41.jpeg",
           "WhatsApp%20Image%202026-02-05%20at%2011.20.23.jpeg", "WhatsApp%20Image%202026-02-05%20at%2011.19.43.jpeg", "Map%20better.png",
           "IMG-20230826-WA0025.jpg", "20220411_015428-f2ee598.jpg", "WhatsApp%20Image%202026-02-05%20at%2011.19.13.jpeg", "Weily_mining2.jpg",
           "mmexport1650671324404.jpg", "20220712_091732.jpg", "IMG-20230723-WA0007.jpg", "20230524_110938.jpg", "DJI_20240605164345_0558_D.JPG",
           "20211022_235657.jpg", "IMG-20220709-WA0075.jpg"]
LOGO = "1000088058-d8ebe2b.jpg"
TEAM_LOCAL = ["team-diallo.png", "team-meyer.jpg", "team-treitlein.jpg"]

def local_name(n):
    from urllib.parse import unquote
    return unquote(n).replace(" ", "_")

def src(name, w=1200):
    if LOCAL: return BASE + "/assets/img/" + ("sm/" if w <= 800 else "") + local_name(name)
    return f"{IMG}{name}/:/rs=w:{w}"

def href(l, f): return BASE + "/" + l + "/" + ("" if f == "index.html" else f)
def path(l, f): return "/" + l + "/" + ("" if f == "index.html" else f)

def label(key, lang):
    return UI[key][lang] if isinstance(key, str) else tr(key, lang)

def layout(lang, page, title, desc, body):
    CUR, CURL = ' aria-current="page"', ' aria-current="true"'
    nav = "".join('<a href="%s"%s>%s</a>' % (href(lang, f), CUR if f == page else "", html.escape(label(k, lang))) for f, k in PAGES)
    langs = "".join('<a href="%s" lang="%s"%s>%s</a>' % (href(c, page), HTML_LANG[c], CURL if c == lang else "", n) for c, n in LANGS)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (HTML_LANG[c], SITE_URL, path(c, page)) for c, _ in LANGS)
    canon = SITE_URL + path(lang, page)
    og = (SITE_URL + "/assets/img/Weily_Mining.jpg") if LOCAL else (IMG + "Weily_Mining.jpg")
    xdef = SITE_URL + path("en", page)
    d = ' dir="rtl"' if lang == "ar" else ""
    return f'''<!doctype html>
<html lang="{HTML_LANG[lang]}"{d} data-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Weily Mining S.A.</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
{alts}<link rel="alternate" hreflang="x-default" href="{xdef}">
<meta property="og:title" content="{html.escape(title)} | Weily Mining S.A.">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og}">
<link rel="icon" href="{src(LOGO, 96)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{BASE}/assets/site.css">
</head>
<body>
<header class="hd">
<a class="logo" href="{BASE}/{lang}/" aria-label="Weily Mining S.A."><img src="{src(LOGO, 240)}" alt="Weily Mining S.A." width="120" height="58"></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav">{html.escape(UI["menu"][lang])}</button>
<nav id="nav" class="nav">{nav}</nav>
<details class="lg"><summary>{dict(LANGS)[lang]}</summary><div class="lgm">{langs}</div></details>
</header>
<main>{body}</main>
<footer class="ft"><div>© 2026 Weily Mining S.A. {html.escape(UI["rights"][lang])}</div><div>{html.escape(UI["addr"][lang])}</div></footer>
<script src="{BASE}/assets/site.js" defer></script>
</body>
</html>'''

def hero(lang, title_html, name, extra="", big=False):
    cls = "hero big" if big else "hero"
    bg = "background-image:linear-gradient(rgba(17,20,24,.55),rgba(17,20,24,.78)),url('%s')" % src(name, 1920)
    return (f'<section class="{cls}" style="{bg}">'
            f'<div class="eyebrow">{e(HOME["eyebrow"], lang)}</div>{title_html}{extra}</section>')

def stats(lang, items):
    return '<section class="stats">' + "".join(f'<div class="stat"><b>{v}</b><span>{e(t, lang)}</span></div>' for v, t in items) + '</section>'

def im(name, alt=""):
    return f'<img src="{src(name)}" alt="{html.escape(alt)}" loading="lazy">'

def p_home(lang):
    d = DISCOVER
    def card(href, t, name):
        return f'<a class="card" href="{BASE}/{lang}/{href}"><img src="{src(name, 800)}" alt="" loading="lazy"><span>{e(t, lang)}</span></a>'
    cta = (f'<div class="cta"><a class="btn" href="{BASE}/{lang}/mine.html">{e(HOME["c2"], lang)}</a>'
           f'<a class="btn ghost" href="{BASE}/{lang}/contact.html">{html.escape(UI["contact"][lang])}</a></div>')
    gal = "".join(f'<a href="{src(n, 1920)}"><img src="{src(n, 600)}" alt="" loading="lazy"></a>' for n in GALLERY)
    body = (hero(lang, f'<h1>{e(HOME["welcome"], lang)}</h1>', "Weily_Mining.jpg", f'<p class="sub">{e(HOME["title"], lang)}</p>{cta}', big=True)
            + f'<section class="sec"><div class="txt narrow"><p>{e(d["p1"], lang)}</p><p>{e(d["p2"], lang)}</p></div></section>'
            + stats(lang, [("115", d["s1"]), ("350", d["s2"]), ("3,000", d["s3"])])
            + '<section class="sec"><div class="cards">' + card("discover.html", HOME["c1"], "Weily_Mining.jpg") + card("mine.html", HOME["c2"], "20250204_093156.jpg")
            + card("about.html", HOME["c3"], "Weily_mining2.jpg") + card("team.html", HOME["c4"], "20230524_110938.jpg") + '</div></section>'
            + f'<section class="sec alt"><h2 class="h2">{html.escape(UI["gallery"][lang])}</h2><div class="gal">{gal}</div></section>')
    return tr(HOME["welcome"], lang), tr(HOME["title"], lang), body

def p_discover(lang):
    c = DISCOVER
    body = (hero(lang, f'<h1>{e(c["title"], lang)}</h1>', "WhatsApp%20Image%202026-02-05%20at%2011.19.43.jpeg")
            + f'<section class="sec"><div class="cols"><div class="txt"><p>{e(c["p1"], lang)}</p><p>{e(c["p2"], lang)}</p></div><div>{im("Weily_Mining.jpg", "Weily Mining")}</div></div></section>'
            + stats(lang, [("115", c["s1"]), ("350", c["s2"]), ("3,000", c["s3"])])
            + f'<section class="sec"><div class="strip">{im("20250204_093156.jpg")}{im("IMG-20230723-WA0007.jpg")}{im("WhatsApp%20Image%202026-02-05%20at%2011.18.41.jpeg")}</div></section>')
    return tr(c["title"], lang), tr(c["p2"], lang)[:155], body

def p_mine(lang):
    c = MINE
    body = (hero(lang, f'<h1>{e(c["title"], lang)}</h1>', "20250204_093156.jpg")
            + f'<section class="sec"><div class="cols"><div class="txt"><p>{e(c["p1"], lang)}</p></div><div>{im("IMG-20230723-WA0007.jpg")}</div></div></section>'
            + f'<section class="sec alt"><div class="cols"><div>{im("Image_1694089380915.jpg")}</div><div class="txt"><p>{e(c["p2"], lang)}</p><p>{e(c["p3"], lang)}</p></div></div></section>'
            + stats(lang, [("3", c["s1"]), ("7+", c["s2"]), ("70%", c["s3"])])
            + f'<section class="sec"><div class="strip">{im("IMG-20230826-WA0025.jpg")}{im("20211022_235657.jpg")}{im("20220712_091732.jpg")}</div></section>')
    return tr(HOME["c2"], lang), tr(c["p1"], lang)[:155], body

def p_about(lang):
    c = ABOUT
    tl = "".join(f'<li><b>{y}</b><span>{e(t, lang)}</span></li>' for y, t in c["timeline"])
    body = (hero(lang, f'<h1>{e(c["title"], lang)}</h1>', "Weily_mining2.jpg")
            + f'<section class="sec"><div class="cols"><div class="txt"><p>{e(c["p1"], lang)}</p><p>{e(c["p2"], lang)}</p></div><div>{im("Map%20better.png", "Guinea")}</div></div></section>'
            + f'<section class="sec alt"><h2 class="h2">{e(c["tl"], lang)}</h2><ul class="tl">{tl}</ul></section>')
    return tr(c["title"], lang), tr(c["p1"], lang)[:155], body

def p_team(lang):
    c = TEAM
    cards = ""
    for i, m in enumerate(c["people"]):
        q = f'<div class="qual">{html.escape(m["qual"])}</div>' if m["qual"] else ""
        pos = f' style="object-position:{m["pos"]}"' if m.get("pos") else ""
        s = BASE + "/assets/img/" + TEAM_LOCAL[i] if LOCAL else m["img"]
        cards += (f'<article class="person"><img src="{s}" alt="{html.escape(m["name"])}"{pos} loading="lazy"><div class="in"><h3>{html.escape(m["name"])}</h3>'
                  f'<div class="role">{e(m["role"], lang)}</div>{q}<p>{e(m["bio"], lang)}</p></div></article>')
    body = hero(lang, f'<h1>{e(c["title"], lang)}</h1>', "20230524_110938.jpg") + f'<section class="sec"><div class="people">{cards}</div></section>'
    return tr(c["title"], lang), tr(c["people"][2]["bio"], lang)[:155], body

def p_news(lang):
    body = hero(lang, f'<h1>{html.escape(UI["news"][lang])}</h1>', "DJI_20240605164345_0558_D.JPG") + f'<section class="sec"><p class="empty">{html.escape(UI["news_empty"][lang])}</p></section>'
    return UI["news"][lang], UI["news"][lang] + " | Weily Mining S.A.", body

def p_contact(lang):
    u = lambda k: html.escape(UI[k][lang])
    dis = "" if FORM_ENDPOINT else " disabled"
    ltr = 'dir="ltr"'
    form = (f'<form class="form" action="{html.escape(FORM_ENDPOINT)}" method="post" data-ok="{u("f_ok")}" data-err="{u("f_err")}">'
            f'<label>{u("f_name")}<input name="name" type="text" autocomplete="name"></label>'
            f'<label>{u("f_email")} *<input name="email" type="email" required autocomplete="email"></label>'
            f'<label>{u("f_msg")}<textarea name="message" rows="6"></textarea></label>'
            f'<input type="text" name="_honey" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">'
            f'<button class="btn dark" type="submit"{dis}>{u("f_send")}</button><p class="fmsg" role="status"></p></form>')
    body = (hero(lang, f'<h1>{u("contact_title")}</h1>', "WhatsApp%20Image%202026-02-05%20at%2011.20.23.jpeg")
            + f'<section class="sec"><div class="cols top"><div class="txt"><h2 class="h2">{u("contact_sub")}</h2><p>{u("contact_p")}</p>'
            f'<p><strong>Weily Mining S.A.</strong><br>{u("addr")}</p><p><strong>{u("hours")}</strong><br><span {ltr}>09:00 – 17:00</span></p></div>{form}</div></section>')
    return UI["contact_title"][lang], UI["contact_sub"][lang], body

BUILDERS = {"index.html": p_home, "discover.html": p_discover, "mine.html": p_mine, "about.html": p_about, "team.html": p_team, "news.html": p_news, "contact.html": p_contact}

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
shutil.rmtree(DIST, ignore_errors=True)
os.makedirs(os.path.join(DIST, "assets", "img"))
for lang, _ in LANGS:
    os.makedirs(os.path.join(DIST, lang))
    for page, fn in BUILDERS.items():
        title, desc, body = fn(lang)
        open(os.path.join(DIST, lang, page), "w", encoding="utf-8").write(layout(lang, page, title, desc, body))
codes = [c for c, _ in LANGS]
open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(
 '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Weily Mining S.A.</title><meta name="robots" content="noindex">'
 '<script>(function(){var c=' + json.dumps(codes) + ',l=(navigator.language||"en").toLowerCase(),t="en";'
 'try{var s=localStorage.getItem("wm_lang");if(s&&c.indexOf(s)>-1)t=s;else if(l.indexOf("zh")===0)t=(/tw|hk|mo|hant/.test(l))?"zh-tw":"zh-cn";'
 'else if(c.indexOf(l.slice(0,2))>-1)t=l.slice(0,2)}catch(e){}location.replace("' + BASE + '/"+t+"/")})()</script>'
 '<meta http-equiv="refresh" content="1;url=' + BASE + '/en/"></head><body><a href="' + BASE + '/en/">Weily Mining S.A.</a></body></html>')
shutil.copy(os.path.join(ROOT, "site_assets", "site.css"), os.path.join(DIST, "assets", "site.css"))
shutil.copy(os.path.join(ROOT, "site_assets", "site.js"), os.path.join(DIST, "assets", "site.js"))
urls = "".join("<url><loc>%s/%s/%s</loc></url>" % (SITE_URL, c, "" if p == "index.html" else p) for c in codes for p in BUILDERS)
if os.path.isdir(os.path.join(ROOT, "images")):
    shutil.copytree(os.path.join(ROOT, "images"), os.path.join(DIST, "assets", "img"), dirs_exist_ok=True)
open(os.path.join(DIST, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
# script de récupération des images (à lancer une fois, avant de résilier GoDaddy)
lines = ["#!/bin/sh", "# Copie les photos du CDN GoDaddy vers ./images (puis: python3 build_site.py --local)", "mkdir -p \"$(dirname \"$0\")/images\" && cd \"$(dirname \"$0\")/images\" || exit 1"]
for n in [LOGO] + GALLERY:
    lines.append(f'curl -fL -o "{local_name(n)}" "{IMG}{n}"')
for i, m in enumerate(TEAM["people"]):
    lines.append(f'curl -fL -o "{TEAM_LOCAL[i]}" "{m["img"]}"')
open(os.path.join(ROOT, "fetch_images.sh"), "w").write("\n".join(lines) + "\n")
print("pages:", sum(len(f) for _, _, f in os.walk(DIST)), "fichiers dans dist")
