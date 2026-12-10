import sys
sys.path.insert(0, "/home/claude/darknightgye-media/tools")
from render_v2 import photo, collage, render

I = "/home/claude/img3/"
ST = "Imágenes: Steam / editores oficiales"
XB = "Imágenes: Xbox"
FH6 = I + "2483190_library_hero_2x.jpg"
RE = I + "3764200_library_hero_2x.jpg"
PRA = I + "3357650_library_hero_2x.jpg"
EDAY = I + "3010850_page_bg_raw.jpg"
LUNA = I + "1933000_library_hero_2x.jpg"
DDLC = I + "1388880_ss1.jpg"
ECHO = I + "echo2_hero.jpg"
MOON = I + "865670_page_bg_raw.jpg"
AGODS = I + "1098293_page_bg_raw.jpg"
SHAT = I + "2721670_page_bg_raw.jpg"
WOLF = I + "650410_page_bg_raw.jpg"
HALO = I + "1240440_library_hero_2x.jpg"
SOT = I + "1172620_library_hero_2x.jpg"
DOOM = I + "782330_library_hero_2x.jpg"
STAR = I + "1716740_library_hero_2x.jpg"
GRL = I + "2523720_library_hero_2x.jpg"
G5 = I + "1097840_page_bg_raw.jpg"

# --- A: GOTY comunidad (sáb 12)
goty = [
    {"img": FH6, "label": "1 Forza", "pos": "62% center"},
    {"img": RE, "label": "2 RE Requiem", "pos": "45% center"},
    {"img": PRA, "label": "3 Pragmata", "pos": "30% center"},
    {"img": LUNA, "label": "5 Luna Abyss", "pos": "50% center"},
]
TA = 7
A = [
    collage(goty, """<span class='tag'>Votación de la comunidad</span>
<h1 class='l' style='margin-top:26px'>Tu GOTY<br><span class='g'>en Xbox</span></h1>
<p class='sub'>El jurado ya habló. Ahora te toca a ti: comenta el número.</p>""", ST, swipe=True),
    photo(FH6, """<p class='meta'>1 · Playground Games</p><h1 class='l'>Forza<br>Horizon 6</h1>
<p class='sub'>Japón, el Fuji de fondo y un garaje que nunca se llena.</p>""", ST, 2, TA, pos="62% center"),
    photo(RE, """<p class='meta'>2 · Capcom</p><h1 class='l'>Resident Evil<br>Requiem</h1>
<p class='sub'>Nominado al GOTY. Miedo del bueno.</p>""", ST, 3, TA, pos="47% center"),
    photo(PRA, """<p class='meta'>3 · Capcom</p><h1 class='l'>Pragmata</h1>
<p class='sub'>La apuesta sci-fi de Capcom que nadie vio venir.</p>""", ST, 4, TA, pos="28% center"),
    photo(EDAY, """<p class='meta'>4 · The Coalition</p><h1 class='l'>Gears of War:<br>E-Day</h1>
<p class='sub'>Marcus y Dom, de vuelta al día en que todo empezó.</p>""", ST, 5, TA, pos="center", top=True),
    photo(LUNA, """<p class='meta'>5 · Bullet hell en primera persona</p><h1 class='l'>Luna<br>Abyss</h1>
<p class='sub'>Lluvia de balas en una luna muy rara. Y llega a Game Pass el 15.</p>""", ST, 6, TA, pos="50% center"),
    collage(goty, """<span class='tag'>Comenta solo el número</span>
<div class='box'><p>1 Forza Horizon 6 · 2 RE Requiem · 3 Pragmata · 4 Gears E-Day · 5 Luna Abyss · 6 Otro (dinos cuál)</p></div>""", ST),
]

# --- B: Game Pass semanal (lun 14)
gp = [
    {"img": DDLC, "label": "Doki Doki", "pos": "60% center"},
    {"img": LUNA, "label": "Luna Abyss", "pos": "50% center"},
    {"img": ECHO, "label": "Echo Gen 2", "pos": "center"},
    {"img": AGODS, "label": "DLC Bethesda", "pos": "center"},
]
TB = 6
B = [
    collage(gp, """<span class='tag'>Game Pass · 14 al 18 dic</span>
<h1 class='l' style='margin-top:26px'>Lo que llega<br><span class='g'>esta semana</span></h1>
<p class='sub'>2 juegos, 6 DLC de Bethesda y 6 que se van mañana.</p>""", ST, swipe=True),
    photo(DDLC, """<p class='meta'>Mar 15 · Ultimate, Premium y PC</p><h1 class='m'>Doki Doki<br>Literature Club Plus</h1>
<p class='sub'>Parece un juego tierno de anime. No lo es. Quedas avisado.</p>""", ST, 2, TB, pos="62% center", top=True),
    photo(LUNA, """<p class='meta'>Mar 15 · Premium</p><h1 class='l'>Luna<br>Abyss</h1>
<p class='sub'>Shooter en primera persona con lluvia de balas estilo bullet hell.</p>""", ST, 3, TB, pos="50% center"),
    photo(ECHO, """<p class='meta'>Jue 17 · Premium</p><h1 class='l'>Echo<br>Generation 2</h1>
<p class='sub'>La secuela del RPG por turnos en estilo voxel de Cococucumber.</p>""", XB, 4, TB, pos="center"),
    photo(AGODS, """<p class='meta'>Jue 17 · 40 años de Bethesda</p><h1 class='l'>6 DLC de<br>Bethesda</h1>
<p class='sub'>Starfield, DOOM Eternal, Prey, Wolfenstein II y más. El miércoles te digo cuáles valen la pena.</p>""", ST, 5, TB, pos="center"),
    collage(gp, """<span class='tag'>Mañana mar 15 se van</span>
<div class='box'><p>For The King II · Clone Drone · Lost Records · Monster Sanctuary · Symphonia · A Game About Digging A Hole</p></div>""", ST),
]

# --- C: ¿Qué DLC vale la pena? (mié 16)
dlc = [
    {"img": MOON, "label": "Mooncrash", "pos": "center"},
    {"img": AGODS, "label": "Ancient Gods", "pos": "center"},
    {"img": SHAT, "label": "Shattered Space", "pos": "center"},
    {"img": WOLF, "label": "Freedom Chronicles", "pos": "center"},
]
TC = 6
C = [
    collage(dlc, """<span class='tag'>Llegan mañana a Game Pass</span>
<h1 class='l' style='margin-top:26px'>¿Qué DLC<br><span class='g'>vale la pena?</span></h1>
<p class='sub'>Los de Bethesda, del imprescindible al "solo si eres fan".</p>""", ST, swipe=True),
    photo(MOON, """<p class='meta'>1 · Imprescindible</p><h1 class='l'>Prey:<br>Mooncrash</h1>
<p class='sub'>Roguelike en una base lunar: cada partida cambia. De lo mejor de Arkane.</p>""", ST, 2, TC, pos="center"),
    photo(AGODS, """<p class='meta'>2 · Para los que aguantan</p><h1 class='m'>DOOM Eternal:<br>The Ancient Gods</h1>
<p class='sub'>Dos partes, dificultad brutal y el cierre de la historia del Slayer.</p>""", ST, 3, TC, pos="center"),
    photo(SHAT, """<p class='meta'>3 · Si te gustó Starfield</p><h1 class='l'>Shattered<br>Space</h1>
<p class='sub'>Una zona nueva y más oscura. Recibió opiniones mixtas, pero con Game Pass sale "gratis".</p>""", ST, 4, TC, pos="center"),
    photo(WOLF, """<p class='meta'>4 · Para un finde</p><h1 class='m'>Wolfenstein II:<br>Freedom Chronicles</h1>
<p class='sub'>Episodios cortos con personajes nuevos. Divertido, no esencial.</p>""", ST, 5, TC, pos="center"),
    collage(dlc, """<span class='tag'>5 · Solo fans y solo consola</span>
<div class='box'><p>The Evil Within (Season Pass) y RAGE. Ojo: cada DLC necesita su juego base. ¿Cuál juegas primero? 👇</p></div>""", ST),
]

# --- D: Humor cena navideña (jue 17)
TD = 7
fam = [
    {"img": FH6, "label": "1", "pos": "62% center"},
    {"img": HALO, "label": "2", "pos": "55% center"},
    {"img": SOT, "label": "3", "pos": "50% center"},
    {"img": DOOM, "label": "4", "pos": "50% center"},
]
D = [
    photo(HALO, """<span class='tag'>Edición navideña</span>
<h1 class='l' style='margin-top:26px'>Los gamers<br><span class='g'>en la cena</span><br>de Navidad</h1>
<p class='sub'>¿Cuál eres tú? Sé honesto.</p>""", ST, pos="55% center", swipe=True),
    photo(FH6, """<p class='meta'>Tipo 1</p><h1 class='l'>El que llega<br>tarde</h1>
<p class='sub'>"Una carrera más y voy". Llegó cuando ya habían repartido el pavo.</p>""", ST, 2, TD, pos="62% center"),
    photo(HALO, """<p class='meta'>Tipo 2</p><h1 class='l'>El que explica<br>el lore</h1>
<p class='sub'>La abuela preguntó qué hizo este año y terminó escuchando la historia completa de Halo.</p>""", ST, 3, TD, pos="40% center"),
    photo(SOT, """<p class='meta'>Tipo 3</p><h1 class='l'>El que arma<br>el squad</h1>
<p class='sub'>Antes del brindis ya tiene a los primos en un barco de Sea of Thieves.</p>""", ST, 4, TD, pos="50% center"),
    photo(DOOM, """<p class='meta'>Tipo 4</p><h1 class='l'>El que se pone<br>intenso</h1>
<p class='sub'>Perdió con el primo de 10 años y ahora nadie le puede hablar.</p>""", ST, 5, TD, pos="50% center"),
    photo(STAR, """<p class='meta'>Tipo 5</p><h1 class='l'>El de los<br>47 juegos</h1>
<p class='sub'>Lleva desde las 8 de la noche decidiendo cuál empezar. Spoiler: ninguno.</p>""", ST, 6, TD, pos="40% center"),
    collage(fam, """<span class='tag'>¿Cuál eres?</span>
<div class='box'><p>Comenta tu número (1 al 5) y etiqueta al primo que es el 4 😂</p></div>""", ST),
]

# --- E: Gears 20 años (vie 18)
TE = 5
gears = [
    {"img": GRL, "label": "Gears of War", "pos": "55% center", "span": 2},
    {"img": G5, "label": "Gears 5", "pos": "center"},
    {"img": EDAY, "label": "E-Day", "pos": "center"},
]
E = [
    photo(GRL, """<span class='tag'>20 años de Gears</span>
<h1 class='l' style='margin-top:26px'>Gears hizo<br><span class='g'>a Xbox</span></h1>
<p class='sub'>Opinión: sin Marcus Fenix, la 360 no habría sido lo mismo.</p>""", ST, pos="55% center", swipe=True),
    photo(G5, """<p class='meta'>Lo que nadie dice</p><h1 class='l'>Nos enseñó<br>a cubrirnos</h1>
<p class='sub'>Pegarse a la pared y recarga activa: medio mundo de shooters lo copió.</p>""", ST, 2, TE, pos="center"),
    photo(GRL, """<p class='meta'>El co-op de sofá</p><h1 class='l'>Pantalla<br>dividida</h1>
<p class='sub'>Un control prestado, el pana al lado y la motosierra del Lancer. Infancia.</p>""", ST, 3, TE, pos="75% center"),
    photo(EDAY, """<p class='meta'>2026</p><h1 class='l'>E-Day y el<br>regreso de Cole</h1>
<p class='sub'>La Temporada 2 "Legacy" trae a Cole Train y Baird al multijugador. Y este mes llega Gearsmas.</p>""", ST, 4, TE, pos="center", top=True),
    collage(gears, """<span class='tag'>¿Cuál es el mejor Gears?</span>
<div class='box'><p>1 Gears of War · 2 Gears 2 · 3 Gears 3 · 4 Judgment · 5 Gears 4 · 6 Gears 5 · 7 E-Day. Comenta el número 👇</p></div>""", ST),
]

render({"s3a_goty": A, "s3b_gamepass": B, "s3c_dlc": C, "s3d_navidad": D, "s3e_gears": E},
       "/home/claude/darknightgye-media/semana3")
print("ok")
