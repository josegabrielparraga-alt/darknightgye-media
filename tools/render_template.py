import json, sys, pathlib
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/home/claude/dk/out")
OUT.mkdir(parents=True, exist_ok=True)
FONTS = "/usr/share/fonts/truetype/google-fonts/ofl"

CSS = f"""
@font-face {{ font-family: Anton; src: url('file://{FONTS}/anton/Anton-Regular.ttf'); }}
@font-face {{ font-family: Mont; src: url('file://{FONTS}/montserrat/Montserrat[wght].ttf'); font-weight: 100 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; overflow:hidden; background:#07090a; color:#f2f5f2; font-family:Mont, sans-serif; }}
.s {{ position:relative; width:1080px; height:1350px; padding:90px 84px; display:flex; flex-direction:column;
  background:
    radial-gradient(circle at 85% 8%, rgba(61,255,110,.22), transparent 42%),
    radial-gradient(circle at 5% 100%, rgba(16,124,16,.30), transparent 45%),
    linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px) 0 0/54px 54px,
    linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px) 0 0/54px 54px, #07090a; }}
.tag {{ align-self:flex-start; background:#3dff6e; color:#04140a; font-weight:800; font-size:30px; letter-spacing:3px;
  padding:12px 24px; border-radius:6px; text-transform:uppercase; }}
.tag.out {{ background:transparent; color:#3dff6e; border:3px solid #3dff6e; }}
h1 {{ font-family:Anton; font-weight:400; text-transform:uppercase; line-height:.92; letter-spacing:1px; }}
.xl {{ font-size:190px; }} .l {{ font-size:132px; }} .m {{ font-size:96px; }} .sm {{ font-size:72px; }}
.g {{ color:#3dff6e; }}
.sub {{ font-size:44px; font-weight:600; line-height:1.25; color:#cfd8d1; }}
.big {{ font-size:52px; font-weight:800; line-height:1.15; }}
.item {{ border-left:8px solid #3dff6e; padding:8px 0 8px 32px; margin-bottom:46px; }}
.item .n {{ font-family:Anton; font-size:64px; text-transform:uppercase; line-height:1; }}
.item .d {{ font-size:36px; font-weight:500; color:#c3cec6; margin-top:12px; line-height:1.3; }}
.hero .n {{ font-size:120px; line-height:.95; }} .hero .d {{ font-size:46px; margin-top:28px; }} .hero {{ border-left-width:12px; padding-left:44px; }}
.item .k {{ font-size:28px; font-weight:800; color:#3dff6e; letter-spacing:2px; text-transform:uppercase; margin-bottom:8px; }}
.foot {{ position:absolute; left:84px; right:84px; bottom:56px; display:flex; justify-content:space-between; align-items:center;
  font-size:30px; font-weight:800; letter-spacing:2px; color:#8fa196; }}
.foot b {{ color:#f2f5f2; }}
.swipe {{ color:#3dff6e; }}
.sp {{ flex:1; }}
.num {{ display:inline-block; font-family:Anton; color:#04140a; background:#3dff6e; width:72px; height:72px; line-height:72px; text-align:center; border-radius:50%; font-size:44px; margin-right:28px; }}
.row {{ display:flex; align-items:center; font-size:48px; font-weight:800; margin-bottom:34px; }}
.vs {{ font-family:Anton; font-size:150px; color:#3dff6e; text-align:center; margin:20px 0; }}
.box {{ background:rgba(61,255,110,.08); border:2px solid rgba(61,255,110,.4); border-radius:18px; padding:40px; }}
"""

def page(body, idx=None, total=None, swipe=False):
    right = f"{idx}/{total}" if idx else ""
    if swipe: right = "DESLIZA →"
    return f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='s'>{body}
<div class='foot'><span><b>@DARKNIGHTGYE</b></span><span class='{"swipe" if swipe else ""}'>{right}</span></div></div></body></html>"""

def item(name, desc, k=None, hero=False):
    kk = f"<div class='k'>{k}</div>" if k else ""
    return f"<div class='item{' hero' if hero else ''}'>{kk}<div class='n'>{name}</div><div class='d'>{desc}</div></div>"

posts = {}

# 1 — Se van de Game Pass (carrusel)
T = 6
posts["p1"] = [
  page("""<div class='tag'>Último aviso</div><div class='sp'></div>
  <h1 class='xl'>Se van de<br><span class='g'>Game Pass</span></h1>
  <p class='sub' style='margin-top:40px'>8 juegos salen el <b style='color:#fff'>30 de noviembre</b>.<br>¿Tienes alguno a medias?</p><div class='sp'></div>""", swipe=True),
  page("<div class='tag out'>Los más fuertes</div><div style='height:70px'></div>" +
       item("Aliens: Dark Descent", "Estrategia táctica en tiempo real contra xenomorfos. Tenso, difícil y muy Aliens.") +
       item("Banishers: Ghosts of New Eden", "RPG de acción y narrativa de Don't Nod. De esos que te enganchan por la historia."), 2, T),
  page("<div class='tag out'>Para jugar con panas</div><div style='height:70px'></div>" +
       item("Moving Out 2", "Mudanzas caóticas en cooperativo. Risas y gritos garantizados.") +
       item("Totally Reliable Delivery Service", "Entregas con física absurda. Nada llega entero.") +
       item("Generation Zero", "Mundo abierto contra máquinas, solo o en co-op."), 3, T),
  page("<div class='tag out'>Y también se van</div><div style='height:70px'></div>" +
       item("Kill It With Fire! 2", "Cazar arañas con todo lo que encuentres. Literal.") +
       item("Star Trucker", "Simulador de camionero… en el espacio.") +
       item("Gabby's Dollhouse: Ready to Party", "Para los peques de la casa."), 4, T),
  page("""<div class='tag'>Pro tip</div><div class='sp'></div>
  <h1 class='l'>¿Te quedaste<br><span class='g'>a medias?</span></h1>
  <div class='box' style='margin-top:50px'><p class='big'>Cómpralo con el descuento de miembro antes del 30.</p>
  <p class='sub' style='margin-top:20px'>Tu progreso se mantiene: las partidas guardadas siguen en la nube.</p></div><div class='sp'></div>""", 5, T),
  page("""<div class='sp'></div><h1 class='m'>¿Cuál vas a<br><span class='g'>terminar antes<br>del domingo?</span></h1>
  <p class='sub' style='margin-top:50px'>Te leo en comentarios 👇</p>
  <div class='box' style='margin-top:70px'><p class='big'>Guarda este post y sigue a <span class='g'>@darknightgye</span></p>
  <p class='sub' style='margin-top:16px'>Lo que llega y lo que se va de Game Pass, sin relleno.</p></div><div class='sp'></div>""", 6, T),
]

# 2 — GOTY (simple)
posts["p2"] = [page("""<div class='tag'>The Game Awards · 10 dic</div><div style='height:50px'></div>
<h1 class='l'>¿Quién gana<br><span class='g'>el GOTY 2026?</span></h1><div style='height:60px'></div>
<div class='row'><span class='num'>1</span>007 First Light</div>
<div class='row'><span class='num'>2</span>Control Resonant</div>
<div class='row'><span class='num'>3</span>Grand Theft Auto VI</div>
<div class='row'><span class='num'>4</span>Phantom Blade Zero</div>
<div class='row'><span class='num'>5</span>Resident Evil Requiem</div>
<div class='row'><span class='num'>6</span>Zelda: Ocarina of Time</div>
<p class='sub' style='margin-top:24px'>Comenta solo el número 👇</p>""")]

# 3 — Series X vs S (simple)
posts["p3"] = [page("""<div class='tag'>Debate</div><div class='sp'></div>
<h1 class='l' style='text-align:center'>Series X</h1><div class='vs'>VS</div><h1 class='l' style='text-align:center'>Series S</h1>
<p class='sub' style='text-align:center;margin-top:60px'>En pleno 2026, si un pana te pide consejo…<br><b style='color:#fff'>¿cuál le recomiendas y por qué?</b></p><div class='sp'></div>""")]

# 4 — Llega en diciembre (carrusel)
T = 5
posts["p4"] = [
  page("""<div class='tag'>Lo confirmado hasta hoy</div><div class='sp'></div>
  <h1 class='xl'>Llega a<br><span class='g'>Game Pass</span></h1><h1 class='m' style='margin-top:20px'>en diciembre</h1>
  <p class='sub' style='margin-top:40px'>6 juegos ya tienen fecha. Guárdalo y no te pierdas ninguno.</p><div class='sp'></div>""", swipe=True),
  page("<div class='tag out'>1 de diciembre</div><div style='height:70px'></div>" +
       item("Hela: Of Mice & Magic", "Aventura cooperativa en 3D: eres un ratoncito explorando un mundo enorme. Día uno.", "Ultimate · PC Game Pass") +
       item("The Outlast Trials", "Terror cooperativo: experimentos humanos, solo o con hasta 3 panas.", "Ultimate · Premium · PC Game Pass"), 2, T),
  page("<div class='tag out'>3 y 4 de diciembre</div><div style='height:70px'></div>" +
       item("Freestyle Football 2", "Fútbol arcade. Series X|S, PC y nube.", "3 de diciembre") +
       item("Dumpster Gang", "Llega primero a PC; en consola Xbox está previsto para marzo.", "3 de diciembre · PC") +
       item("A Game About Digging A Hole Together", "Cavar un hueco… en cooperativo. Simple y adictivo.", "4 de diciembre"), 3, T),
  page("<div class='tag out'>Sin fecha exacta</div><div style='height:70px'></div>" +
       item("There Are No Ghosts At The Grand", "Llega en acceso anticipado para PC durante diciembre.", "Diciembre · PC") +
       """<div class='box' style='margin-top:30px'><p class='big'>Ojo:</p><p class='sub' style='margin-top:12px'>Xbox suele anunciar más juegos durante el mes. Aquí te los voy contando.</p></div>""", 4, T),
  page("""<div class='sp'></div><h1 class='m'>¿Cuál juegas<br><span class='g'>primero?</span></h1>
  <p class='sub' style='margin-top:50px'>Comenta y etiqueta a tu pana del squad 👇</p>
  <div class='box' style='margin-top:70px'><p class='big'>Sigue a <span class='g'>@darknightgye</span></p>
  <p class='sub' style='margin-top:16px'>Game Pass al día, sin relleno.</p></div><div class='sp'></div>""", 5, T),
]

# 5 — Hoy en Game Pass (simple)
posts["p5"] = [page("""<div class='tag'>Hoy en Game Pass</div><div class='sp'></div>
<div class='box'><p class='k' style='font-size:30px;font-weight:800;color:#3dff6e;letter-spacing:2px'>OPCIÓN A</p>
<h1 class='sm' style='margin-top:10px'>Un ratoncito tierno</h1><p class='sub' style='margin-top:10px'>Hela: Of Mice & Magic</p></div>
<div class='vs' style='font-size:110px'>O</div>
<div class='box'><p class='k' style='font-size:30px;font-weight:800;color:#3dff6e;letter-spacing:2px'>OPCIÓN B</p>
<h1 class='sm' style='margin-top:10px'>Experimentos humanos</h1><p class='sub' style='margin-top:10px'>The Outlast Trials</p></div>
<p class='big' style='text-align:center;margin-top:60px'>Mismo día. <span class='g'>Cero parecido.</span></p><div class='sp'></div>""")]

# 6 — 5 funciones (carrusel)
T = 7
posts["p6"] = [
  page("""<div class='tag'>Guárdalo</div><div class='sp'></div>
  <h1 class='xl'><span class='g'>5</span> funciones<br>de tu Xbox</h1><h1 class='m' style='margin-top:20px'>que casi nadie usa</h1>
  <p class='sub' style='margin-top:40px'>Series X y Series S. La #4 te va a servir este diciembre.</p><div class='sp'></div>""", swipe=True),
  page("<div class='tag out'>01</div><div class='sp'></div>" + item("Quick Resume", "Salta entre varios juegos y retómalos justo donde los dejaste, sin pantallas de carga. Fija tus favoritos en el grupo Quick Resume.", hero=True) + "<div class=\'sp\'></div>", 2, T),
  page("<div class='tag out'>02</div><div class='sp'></div>" + item("Auto HDR", "Le da HDR a juegos viejitos que nunca lo tuvieron. Actívalo en Configuración → General → TV y opciones de pantalla.", hero=True) + "<div class=\'sp\'></div>", 3, T),
  page("<div class='tag out'>03</div><div class='sp'></div>" + item("Modo noche", "Atenúa la pantalla, el botón Xbox y hasta el control para jugar de noche sin quemarte los ojos. Lo puedes programar por horario.", hero=True) + "<div class=\'sp\'></div>", 4, T),
  page("<div class='tag out'>04</div><div class='sp'></div>" + item("Juego remoto", "Juega tu consola desde el celular o la PC con la app de Xbox. Ideal si en casa la tele está ocupada.", hero=True) + "<div class=\'sp\'></div>", 5, T),
  page("<div class='tag out'>05</div><div class='sp'></div>" + item("Grupos en Inicio", "Arma grupos con tus juegos (\"Para el finde\", \"Co-op\") y fíjalos en Inicio. Se acabó buscar en la biblioteca.") + "<div class='sp'></div>", 6, T),
  page("""<div class='sp'></div><h1 class='m'>¿Cuál no<br><span class='g'>conocías?</span></h1>
  <p class='sub' style='margin-top:50px'>Mándaselo al pana que todavía busca sus juegos a mano 👀</p>
  <div class='box' style='margin-top:70px'><p class='big'>Sigue a <span class='g'>@darknightgye</span></p>
  <p class='sub' style='margin-top:16px'>Trucos y noticias de Xbox, sin relleno.</p></div><div class='sp'></div>""", 7, T),
]

# 7 — Freestyle Football 2 (simple)
posts["p7"] = [page("""<div class='tag'>Hoy en Game Pass</div><div class='sp'></div>
<h1 class='l'>Freestyle<br><span class='g'>Football 2</span></h1>
<p class='sub' style='margin-top:40px'>Fútbol arcade en Series X|S, PC y nube.</p>
<div class='box' style='margin-top:70px'><p class='big'>¿Le das una oportunidad o sigues fiel a tu juego de fútbol de siempre?</p></div><div class='sp'></div>""")]

# 8 — Qué jugar este finde (carrusel)
T = 6
posts["p8"] = [
  page("""<div class='tag'>Plan de finde</div><div class='sp'></div>
  <h1 class='xl'>Qué jugar<br><span class='g'>este finde</span></h1><h1 class='m' style='margin-top:20px'>en Game Pass</h1>
  <p class='sub' style='margin-top:40px'>Un juego para cada mood. Elige el tuyo.</p><div class='sp'></div>""", swipe=True),
  page("<div class='tag out'>Mood: con panas</div><div class='sp'></div>" + item("A Game About Digging A Hole Together", "Llegó ayer. Cavar, cavar y cavar en cooperativo. Suena tonto, engancha más de lo que crees.", hero=True) + "<div class=\'sp\'></div>", 2, T),
  page("<div class='tag out'>Mood: pasar miedo</div><div class='sp'></div>" + item("The Outlast Trials", "Terror cooperativo de hasta 4 jugadores. Apaga la luz, ponte audífonos.", hero=True) + "<div class=\'sp\'></div>", 3, T),
  page("<div class='tag out'>Mood: tranqui</div><div class='sp'></div>" + item("Hela: Of Mice & Magic", "Aventura bonita y relajada con un ratoncito. Perfecta para bajar revoluciones.", hero=True) + "<div class=\'sp\'></div>", 4, T),
  page("<div class='tag out'>Mood: futbolero</div><div class='sp'></div>" + item("Freestyle Football 2", "Fútbol arcade para partidas rápidas sin complicarte.", hero=True) + "<div class=\'sp\'></div>", 5, T),
  page("""<div class='sp'></div><h1 class='m'>¿Cuál es<br><span class='g'>tu mood hoy?</span></h1>
  <p class='sub' style='margin-top:50px'>Comenta: panas, miedo, tranqui o fútbol 👇</p>
  <div class='box' style='margin-top:70px'><p class='big'>Guarda el post y sigue a <span class='g'>@darknightgye</span></p></div><div class='sp'></div>""", 6, T),
]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width":1080, "height":1350})
    for key, slides in posts.items():
        for i, html in enumerate(slides, 1):
            f = OUT / f"{key}_{i}.html"
            f.write_text(html, encoding="utf-8")
            pg.goto(f"file://{f}")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / f"{key}_{i}.png"))
            f.unlink()
    b.close()
print("ok")
