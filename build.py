import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from opencc import OpenCC
from content import *
import content as _c
from ar import AR
_seen=[]
def _walk(o):
    if isinstance(o,dict):
        if set(o.keys())=={"fr","en","zh","ru","hi"}:
            if o["en"] not in _seen: _seen.append(o["en"])
        else:
            for v in o.values(): _walk(v)
    elif isinstance(o,(list,tuple)):
        for v in o: _walk(v)
for _n in ["HOME","DISCOVER","MINE","ABOUT","TEAM"]: _walk(getattr(_c,_n))
assert len(_seen)==len(AR),(len(_seen),len(AR))
AR_BY_EN=dict(zip(_seen,[x.replace("S.A.","S.A.\u200e").replace("S.a.r.l.","S.a.r.l.\u200e").replace("Ltd.","Ltd.\u200e") for x in AR]))

cc = OpenCC('s2tw')
LANGS = [("fr", "FR"), ("en", "EN"), ("zh-TW", "繁中"), ("zh-CN", "简中"), ("ru", "RU"), ("hi", "हिं"), ("ar", "ع")]

def full(t):
    return {"fr": t["fr"], "en": t["en"], "zh-CN": t["zh"], "zh-TW": cc.convert(t["zh"]), "ru": t["ru"], "hi": t["hi"], "ar": AR_BY_EN[t["en"]]}

CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:Inter,"Noto Sans SC","Noto Sans TC","Noto Sans Devanagari","PingFang SC","Microsoft YaHei",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;color:#14171A;background:#F7F4EE;line-height:1.65;font-size:17px}
h1,h2,h3{font-family:Manrope,Inter,"Noto Sans SC","Noto Sans TC","Noto Sans Devanagari","PingFang SC","Microsoft YaHei",system-ui,sans-serif;margin:0;line-height:1.15}
p{margin:0 0 18px}
img{display:block;max-width:100%}
.wm{background:#F7F4EE;overflow:hidden}
.top{background:#111418;color:#F7F4EE;padding:20px max(40px,calc(50% - 600px));display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between}
.brand{font-family:Manrope,Inter,sans-serif;font-weight:800;letter-spacing:.1em;font-size:14px;color:#E0B040}
.langs{display:flex;flex-wrap:wrap;gap:4px}
.langs button{min-width:44px;height:40px;padding:0 10px;border:1px solid #3A4048;border-radius:4px;background:#111418;color:#F7F4EE;font:600 13px Inter,system-ui,sans-serif;cursor:pointer}
.langs button:hover{border-color:#E0B040}
.langs button[aria-pressed="true"]{background:#E0B040;color:#14171A;border-color:#E0B040}
.hero{background:#1B1F24;color:#F7F4EE;padding:88px max(40px,calc(50% - 600px)) 80px}
.hero.photo{background-size:cover;background-position:center;padding-top:150px;padding-bottom:96px}.hero.big{padding-top:210px;padding-bottom:150px}.hero.big h1{font-size:clamp(38px,5.6vw,72px)}.sub{margin:22px 0 0;font-size:clamp(18px,2vw,24px);max-width:760px;color:#E8EAED;font-weight:600}
.eyebrow{font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#E0B040;margin-bottom:16px}
.hero h1{font-size:clamp(32px,4.6vw,56px);font-weight:800;max-width:900px}
.sec{padding:80px max(40px,calc(50% - 600px))}
.sec.alt{background:#FFFFFF}
.cols{display:flex;flex-wrap:wrap;gap:48px;align-items:center}
.cols>*{flex:1 1 380px;min-width:0}
.cols img{width:100%;height:380px;object-fit:cover;border-radius:6px}
.txt p{color:#2E343B;font-size:18px}
.stats{background:#111418;color:#F7F4EE;padding:52px max(40px,calc(50% - 600px));display:flex;flex-wrap:wrap;gap:32px}
.stat{flex:1 1 200px}
.stat b{display:block;font-family:Manrope,Inter,sans-serif;font-weight:800;font-size:48px;color:#E0B040;line-height:1.1}
.stat span{font-size:15px;color:#D5D9DE}
.strip{display:flex;flex-wrap:wrap;gap:16px;padding:0 max(40px,calc(50% - 600px)) 80px}
.strip img{flex:1 1 260px;min-width:0;width:100%;height:240px;object-fit:cover;border-radius:6px}
.h2{font-size:36px;font-weight:800;margin-bottom:36px}
.tl{list-style:none;margin:0;padding:0;border-inline-start:2px solid #E0B040}
.tl li{position:relative;padding:0 0 32px;padding-inline-start:32px}
.tl li:last-child{padding-bottom:0}
.tl li:before{content:"";position:absolute;inset-inline-start:-8px;top:8px;width:14px;height:14px;border-radius:50%;background:#E0B040;border:3px solid #F7F4EE}
.sec.alt .tl li:before{border-color:#FFFFFF}
.tl b{display:block;font-family:Manrope,Inter,sans-serif;font-weight:800;font-size:26px;color:#7A5A0E;line-height:1.2;margin-bottom:6px}
.tl span{font-size:17px;color:#2E343B}
.people{display:flex;flex-wrap:wrap;gap:32px}
.person{flex:1 1 320px;min-width:0;background:#FFFFFF;border-radius:6px;overflow:hidden;display:flex;flex-direction:column}
.person img{width:100%;height:360px;object-fit:cover;object-position:center 20%}
.person .in{padding:28px}
.person h3{font-size:24px;font-weight:800}
.role{color:#7A5A0E;font-weight:600;margin:6px 0 2px}
.qual{color:#555C64;font-size:15px;margin-bottom:14px}
.person p{font-size:16px;color:#2E343B;margin:14px 0 0}
.cards{display:flex;flex-wrap:wrap;gap:20px}
.card{flex:1 1 240px;min-width:0;position:relative;height:260px;border-radius:6px;overflow:hidden;background:#111418;color:#F7F4EE;text-decoration:none;display:flex;align-items:flex-end}
.card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55;transition:opacity .2s}
.card:hover img,.card:focus img{opacity:.35}
.card span{position:relative;padding:22px;font-family:Manrope,Inter,sans-serif;font-weight:800;font-size:21px;line-height:1.2}
.card span:after{content:" \\2192";color:#E0B040}[dir=rtl] .card span:after{content:" \\2190"}[dir=rtl] body,[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3{font-family:"Noto Sans Arabic","Segoe UI",Tahoma,Arial,sans-serif}[dir=rtl] .eyebrow{letter-spacing:0}
@media(max-width:640px){.top,.hero,.sec,.stats{padding-left:20px;padding-right:20px}.strip{padding:0 20px 48px}.hero{padding-top:48px;padding-bottom:44px}.hero.photo{padding-top:90px;padding-bottom:60px}.hero.big{padding-top:120px;padding-bottom:90px}.sec{padding-top:44px;padding-bottom:44px}.stat b{font-size:38px}.h2{font-size:28px}}
"""

JS = """
(function(){
try{var fe=window.frameElement,e=fe,P=['max-width','none','width','100%%','padding-left','0','padding-right','0','margin-left','0','margin-right','0'];while(e&&e.tagName!=='SECTION'&&e.tagName!=='BODY'){for(var q=0;q<P.length;q+=2)e.style.setProperty(P[q],P[q+1],'important');if(e.tagName==='SPAN')e.style.setProperty('display','block','important');e=e.parentElement}if(e&&e.tagName==='SECTION')e.style.setProperty('padding','0','important')}catch(x){}
var D=%s,L=%s,KEY='wm_lang';
function get(){try{var v=localStorage.getItem(KEY);if(v&&L.indexOf(v)>-1)return v}catch(e){}return 'fr'}
function set(l){
 try{localStorage.setItem(KEY,l)}catch(e){}
 document.documentElement.lang=l;document.documentElement.dir=(l==='ar'?'rtl':'ltr');
 var n=document.querySelectorAll('[data-k]');
 for(var i=0;i<n.length;i++){var d=D[n[i].getAttribute('data-k')];if(d)n[i].textContent=d[l]||d.fr}
 var b=document.querySelectorAll('.langs button');
 for(var j=0;j<b.length;j++)b[j].setAttribute('aria-pressed',b[j].getAttribute('data-l')===l?'true':'false');
 fit();
}
function fit(){try{var f=window.frameElement,w=document.querySelector('.wm');if(f&&w)f.style.setProperty('height',w.offsetHeight+'px','important')}catch(x){}}
window.addEventListener('load',fit);window.addEventListener('resize',fit);setTimeout(fit,800);setTimeout(fit,2500);
var b=document.querySelectorAll('.langs button');
for(var j=0;j<b.length;j++)b[j].addEventListener('click',function(){set(this.getAttribute('data-l'))});
window.addEventListener('storage',function(e){if(e.key===KEY&&e.newValue)set(get())});
set(get());
})();
"""

class Page:
    def __init__(self):
        self.d = {}
    def k(self, key, t, tag="span", cls=""):
        self.d[key] = full(t)
        c = f' class="{cls}"' if cls else ""
        return f'<{tag}{c} data-k="{key}">{html.escape(t["fr"])}</{tag}>'
    def render(self, body, extra_js=''):
        langs = "".join(f'<button type="button" data-l="{c}" aria-pressed="false">{l}</button>' for c, l in LANGS)
        top = f'<div class="top"><div class="brand" dir="ltr">WEILY MINING S.A.</div><div class="langs" role="group" aria-label="Language">{langs}</div></div>'
        js = JS % (json.dumps(self.d, ensure_ascii=False), json.dumps([c for c, _ in LANGS]))
        return ('<link rel="preconnect" href="https://fonts.googleapis.com">'
                '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">'
                f'<style>{CSS}</style><div class="wm">{top}{body}</div><script>{extra_js}{js}</script>')

def img(name, alt=""):
    return f'<img src="{IMG}{name}/:/rs=w:1200" alt="{html.escape(alt)}" loading="lazy">'

def hero(p, title, name, extra="", big=False):
    cls = "hero photo big" if big else "hero photo"
    bg = f"background-image:linear-gradient(rgba(17,20,24,.55),rgba(17,20,24,.78)),url('{IMG}{name}/:/rs=w:1920')"
    return f'<div class="{cls}" style="{bg}">{p.k("eyebrow", HOME["eyebrow"], "div", "eyebrow")}{title}{extra}</div>'

HIDE_NATIVE_HERO = """try{var pd=window.parent.document,t=pd.querySelector('[data-aid="HEADER_TAGLINE_RENDERED"]'),bg=pd.querySelector('[data-aid="BACKGROUND_IMAGE_RENDERED"]');if(t&&bg){var n=t;while(n&&n.parentElement!==bg)n=n.parentElement;if(n)n.style.setProperty('display','none','important');bg.style.setProperty('min-height','0','important');bg.style.setProperty('background-image','none','important');bg.style.setProperty('background-color','#111418','important')}}catch(x){}
"""

def stats(p, items):
    return '<div class="stats">' + "".join(f'<div class="stat"><b>{v}</b>{p.k(key, t)}</div>' for v, key, t in items) + '</div>'

def discover():
    p = Page(); c = DISCOVER
    body = (hero(p, p.k("title", c["title"], "h1"), "WhatsApp%20Image%202026-02-05%20at%2011.19.43.jpeg")
            + f'<div class="sec"><div class="cols"><div class="txt">{p.k("p1", c["p1"], "p")}{p.k("p2", c["p2"], "p")}</div>'
            f'<div>{img("Weily_Mining.jpg", "Weily Mining")}</div></div></div>'
            + stats(p, [("115", "s1", c["s1"]), ("350", "s2", c["s2"]), ("3,000", "s3", c["s3"])])
            + f'<div class="sec" style="padding-bottom:0"></div><div class="strip">{img("20250204_093156.jpg")}{img("IMG-20230723-WA0007.jpg")}{img("WhatsApp%20Image%202026-02-05%20at%2011.18.41.jpeg")}</div>')
    return p.render(body)

def mine():
    p = Page(); c = MINE
    body = (hero(p, p.k("title", c["title"], "h1"), "20250204_093156.jpg")
            + f'<div class="sec"><div class="cols"><div class="txt">{p.k("p1", c["p1"], "p")}</div>'
            f'<div>{img("IMG-20230723-WA0007.jpg")}</div></div></div>'
            f'<div class="sec alt"><div class="cols"><div>{img("Image_1694089380915.jpg")}</div>'
            f'<div class="txt">{p.k("p2", c["p2"], "p")}{p.k("p3", c["p3"], "p")}</div></div></div>'
            + stats(p, [("3", "s1", c["s1"]), ("7+", "s2", c["s2"]), ("70%", "s3", c["s3"])])
            + f'<div class="sec" style="padding-bottom:0"></div><div class="strip">{img("IMG-20230826-WA0025.jpg")}{img("20211022_235657.jpg")}{img("20220712_091732.jpg")}</div>')
    return p.render(body)

def about():
    p = Page(); c = ABOUT
    tl = "".join(f'<li><b>{y}</b>{p.k("t" + y, t)}</li>' for y, t in c["timeline"])
    body = (hero(p, p.k("title", c["title"], "h1"), "Weily_mining2.jpg")
            + f'<div class="sec"><div class="cols"><div class="txt">{p.k("p1", c["p1"], "p")}{p.k("p2", c["p2"], "p")}</div>'
            f'<div>{img("Map%20better.png", "Guinea map")}</div></div></div>'
            f'<div class="sec alt">{p.k("tl", c["tl"], "h2", "h2")}<ul class="tl">{tl}</ul></div>')
    return p.render(body)

def team():
    p = Page(); c = TEAM
    cards = ""
    for i, m in enumerate(c["people"]):
        q = f'<div class="qual">{html.escape(m["qual"])}</div>' if m["qual"] else ""
        pos = f' style="object-position:{m["pos"]}"' if m.get("pos") else ""
        cards += (f'<div class="person"><img src="{m["img"]}" alt="{html.escape(m["name"])}"{pos} loading="lazy"><div class="in">'
                  f'<h3>{html.escape(m["name"])}</h3>{p.k(f"r{i}", m["role"], "div", "role")}{q}{p.k(f"b{i}", m["bio"], "p")}</div></div>')
    body = (hero(p, p.k("title", c["title"], "h1"), "20230524_110938.jpg")
            + f'<div class="sec"><div class="people">{cards}</div></div>')
    return p.render(body)

def home():
    p = Page(); c = HOME; d = DISCOVER
    def card(href, key, t, name):
        return f'<a class="card" href="{href}" target="_top"><img src="{IMG}{name}/:/rs=w:800" alt="" loading="lazy">{p.k(key, t)}</a>'
    body = (hero(p, p.k("welcome", c["welcome"], "h1"), "Weily_Mining.jpg", p.k("title", c["title"], "p", "sub"), big=True)
            + f'<div class="sec"><div class="txt" style="max-width:880px">{p.k("p1", d["p1"], "p")}{p.k("p2", d["p2"], "p")}</div></div>'
            + stats(p, [("115", "s1", d["s1"]), ("350", "s2", d["s2"]), ("3,000", "s3", d["s3"])])
            + '<div class="sec"><div class="cards">'
            + card("/discover-weily-mining", "c1", c["c1"], "Weily_Mining.jpg")
            + card("/the-niagassola-mine", "c2", c["c2"], "20250204_093156.jpg")
            + card("/about-us", "c3", c["c3"], "Weily_mining2.jpg")
            + card("/the-team", "c4", c["c4"], "20230524_110938.jpg")
            + '</div></div>')
    return p.render(body, HIDE_NATIVE_HERO)

out = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(out, exist_ok=True)
for name, fn in [("home", home), ("discover", discover), ("mine", mine), ("about", about), ("team", team)]:
    s = fn()
    open(os.path.join(out, name + ".html"), "w", encoding="utf-8").write(s)
    print(name, len(s.encode("utf-8")), "octets")
