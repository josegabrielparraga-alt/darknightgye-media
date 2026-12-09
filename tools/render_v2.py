"""Plantilla v2 @darknightgye: imagen real del juego protagonista + texto corto.
Uso: definir POSTS = {"clave": [slide_html, ...]} con las helpers y ejecutar.
Las imágenes se referencian por ruta absoluta local (file://)."""
import pathlib
from playwright.sync_api import sync_playwright

FONTS = "/usr/share/fonts/truetype/google-fonts/ofl"
CSS = f"""
@font-face {{ font-family: Anton; src: url('file://{FONTS}/anton/Anton-Regular.ttf'); }}
@font-face {{ font-family: Mont; src: url('file://{FONTS}/montserrat/Montserrat[wght].ttf'); font-weight: 100 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; overflow:hidden; background:#07090a; color:#fff; font-family:Mont, sans-serif; }}
.s {{ position:relative; width:1080px; height:1350px; overflow:hidden; background:#07090a; }}
.bg {{ position:absolute; inset:0; background-size:cover; background-position:center; }}
.shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(7,9,10,.55) 0%, rgba(7,9,10,0) 22%, rgba(7,9,10,0) 42%, rgba(7,9,10,.88) 70%, #07090a 100%); }}
.shade.top {{ background:linear-gradient(180deg, #07090a 0%, rgba(7,9,10,.85) 30%, rgba(7,9,10,0) 60%, rgba(7,9,10,.7) 100%); }}
.content {{ position:absolute; left:72px; right:72px; bottom:120px; }}
.content.top {{ top:110px; bottom:auto; }}
.tag {{ display:inline-block; background:#3dff6e; color:#04140a; font-weight:800; font-size:30px; letter-spacing:3px; padding:12px 22px; border-radius:6px; text-transform:uppercase; }}
.brand {{ position:absolute; top:56px; left:72px; font-weight:900; font-size:28px; letter-spacing:3px; color:#fff; text-shadow:0 2px 12px rgba(0,0,0,.7); }}
.brand b {{ color:#3dff6e; }}
.count {{ position:absolute; top:56px; right:72px; font-weight:800; font-size:28px; color:#fff; text-shadow:0 2px 12px rgba(0,0,0,.7); }}
.credit {{ position:absolute; bottom:44px; left:72px; right:72px; display:flex; justify-content:space-between; font-size:22px; font-weight:600; color:rgba(255,255,255,.6); }}
.credit .sw {{ color:#3dff6e; font-weight:800; letter-spacing:2px; }}
h1 {{ font-family:Anton; font-weight:400; text-transform:uppercase; line-height:.92; text-shadow:0 4px 30px rgba(0,0,0,.6); }}
.xl {{ font-size:168px; }} .l {{ font-size:124px; }} .m {{ font-size:92px; }} .sm {{ font-size:70px; }}
.g {{ color:#3dff6e; }}
.sub {{ font-size:42px; font-weight:600; line-height:1.25; color:#e3e9e4; margin-top:26px; text-shadow:0 2px 16px rgba(0,0,0,.7); }}
.meta {{ font-size:30px; font-weight:800; letter-spacing:2px; color:#3dff6e; text-transform:uppercase; margin-bottom:18px; }}
.grid {{ position:absolute; top:0; left:0; right:0; height:820px; display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px; background:#07090a; }}
.cell {{ position:relative; background-size:cover; background-position:center; }}
.cell .lbl {{ position:absolute; left:18px; bottom:16px; font-family:Anton; font-size:40px; text-transform:uppercase; text-shadow:0 2px 14px rgba(0,0,0,.9); }}
.cell.txt {{ background:#0f1a12; display:flex; align-items:center; justify-content:center; text-align:center; }}
.cell.txt span {{ font-family:Anton; font-size:58px; text-transform:uppercase; line-height:1; }}
.box {{ background:rgba(7,9,10,.75); border:2px solid rgba(61,255,110,.55); border-radius:18px; padding:34px 38px; margin-top:34px; }}
.box p {{ font-size:40px; font-weight:700; line-height:1.3; }}
"""

def f(p):
    return f"file://{p}"

def photo(img, inner, credit="", idx=None, total=None, swipe=False, pos="center", top=False):
    cnt = f"<div class='count'>{idx}/{total}</div>" if idx else ""
    sw = "<span class='sw'>DESLIZA →</span>" if swipe else "<span></span>"
    return f"""<div class='s'><div class='bg' style="background-image:url('{f(img)}');background-position:{pos}"></div>
<div class='shade{" top" if top else ""}'></div><div class='brand'>@DARK<b>NIGHT</b>GYE</div>{cnt}
<div class='content{" top" if top else ""}'>{inner}</div>
<div class='credit'><span>{credit}</span>{sw}</div></div>"""

def collage(cells, inner, credit="", swipe=False, cols=2, rows=2):
    cs = ""
    for c in cells:
        if c.get("img"):
            span = f"grid-column:span {c['span']};" if c.get('span') else ""
            lsz = f"font-size:{c['lsz']}px" if c.get('lsz') else ""
            cs += f"<div class='cell' style=\"{span}background-image:url('{f(c['img'])}');background-position:{c.get('pos','center')}\"><div class='lbl' style='{lsz}'>{c.get('label','')}</div></div>"
        else:
            cs += f"<div class='cell txt'><span>{c['label']}</span></div>"
    sw = "<span class='sw'>DESLIZA →</span>" if swipe else "<span></span>"
    return f"""<div class='s'><div class='grid' style='grid-template-columns:repeat({cols},1fr);grid-template-rows:{"1.25fr 1fr" if cols>2 else "1fr 1fr"}'>{cs}</div><div class='shade' style='background:linear-gradient(180deg, rgba(7,9,10,.5) 0%, rgba(7,9,10,0) 12%, rgba(7,9,10,0) 48%, #07090a 64%)'></div><div class='brand'>@DARK<b>NIGHT</b>GYE</div>
<div class='content'>{inner}</div><div class='credit'><span>{credit}</span>{sw}</div></div>"""

def render(posts, out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for key, slides in posts.items():
            for i, body in enumerate(slides, 1):
                h = out / f"{key}_{i}.html"
                h.write_text(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
                pg.goto(f"file://{h}"); pg.wait_for_timeout(400)
                pg.screenshot(path=str(out / f"{key}_{i}.jpg"), type="jpeg", quality=92)
                h.unlink()
        b.close()
