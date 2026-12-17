import sys
sys.path.insert(0, "/home/claude/darknightgye-media/tools")
from render_v2 import photo, collage, render

I = "/home/claude/img4/"
ST = "Imágenes: Steam / editores oficiales"
H = lambda i: I + f"{i}_library_hero_2x.jpg"
BG = lambda i: I + f"{i}_page_bg_raw.jpg"

FH6 = H(2483190); RE = H(3764200); PRA = H(3357650); LUNA = H(1933000)
STAR = H(1716740); DOOM = H(782330); HALOI = H(1240440); SOT = H(1172620)
MCC = BG(976730); ITT = H(1426210); SPLIT = H(2001120); OVC = H(728880); CUP = BG(268910)
FF = BG(1173770); LOM = H(1175830); TOM = H(924980); VOM = H(2490990); HF = H(613100); NICK = H(2017080)

# --- A: sáb 19 · Comunidad · ¿Qué te pasas en vacaciones?
va = [
    {"img": FH6, "label": "1 Forza 6", "pos": "60% center"},
    {"img": STAR, "label": "2 Starfield", "pos": "35% center"},
    {"img": DOOM, "label": "3 DOOM", "pos": "50% center"},
    {"img": LUNA, "label": "4 Luna Abyss", "pos": "47% center"},
]
TA = 7
A = [
    collage(va, """<span class='tag'>Encuesta de vacaciones</span>
<h1 class='l' style='margin-top:26px'>¿Qué te pasas<br><span class='g'>estas fiestas?</span></h1>
<p class='sub'>Aire acondicionado, control en mano y cero pendientes. Comenta el número.</p>""", ST, swipe=True),
    photo(FH6, """<p class='meta'>1 · Playground Games</p><h1 class='l'>Forza<br>Horizon 6</h1>
<p class='sub'>Japón de punta a punta mientras la familia ve el especial navideño.</p>""", ST, 2, TA, pos="60% center"),
    photo(STAR, """<p class='meta'>2 · Bethesda</p><h1 class='l'>Starfield +<br>Shattered Space</h1>
<p class='sub'>La expansión ya está en Game Pass. Segunda oportunidad, ¿sí o no?</p>""", ST, 3, TA, pos="35% center"),
    photo(DOOM, """<p class='meta'>3 · id Software</p><h1 class='l'>DOOM Eternal:<br>Ancient Gods</h1>
<p class='sub'>Para sacar el estrés del tráfico navideño en la 9 de Octubre.</p>""", ST, 4, TA, pos="50% center"),
    photo(LUNA, """<p class='meta'>4 · Bullet hell en primera persona</p><h1 class='l'>Luna<br>Abyss</h1>
<p class='sub'>Corto, intenso y ya está en Game Pass.</p>""", ST, 5, TA, pos="47% center"),
    photo(HALOI, """<p class='meta'>5 · 343 / Halo Studios</p><h1 class='l'>Halo<br>Infinite</h1>
<p class='sub'>Multijugador con el squad hasta que den las 3 de la mañana.</p>""", ST, 6, TA, pos="55% center"),
    collage(va, """<span class='tag'>Comenta solo el número</span>
<div class='box'><p>1 Forza Horizon 6 · 2 Starfield · 3 DOOM Eternal · 4 Luna Abyss · 5 Halo Infinite · 6 Otro (dinos cuál)</p></div>""", ST),
]

# --- B: lun 21 · Utilidad · Co-op de sofá para Navidad
co = [
    {"img": ITT, "label": "It Takes Two", "pos": "55% center"},
    {"img": SPLIT, "label": "Split Fiction", "pos": "50% center"},
    {"img": OVC, "label": "Overcooked! 2", "pos": "50% center"},
    {"img": CUP, "label": "Cuphead", "pos": "50% center"},
]
TB = 7
B = [
    collage(co, """<span class='tag'>Guárdalo para el 24</span>
<h1 class='l' style='margin-top:26px'>Co-op de sofá<br><span class='g'>para Navidad</span></h1>
<p class='sub'>5 juegos para jugar con el primo, la novia o el tío en la misma pantalla.</p>""", ST, swipe=True),
    photo(ITT, """<p class='meta'>1 · 2 jugadores · pantalla dividida</p><h1 class='l'>It Takes<br>Two</h1>
<p class='sub'>Para parejas. Solo no se puede: obliga a hablarse (y a pelearse).</p>""", ST, 2, TB, pos="55% center"),
    photo(SPLIT, """<p class='meta'>2 · 2 jugadores · pantalla dividida</p><h1 class='l'>Split<br>Fiction</h1>
<p class='sub'>Lo nuevo de los creadores de It Takes Two. Cada nivel cambia de género.</p>""", ST, 3, TB, pos="50% center"),
    photo(OVC, """<p class='meta'>3 · Hasta 4 jugadores en local</p><h1 class='l'>Overcooked! 2</h1>
<p class='sub'>Prueba de fuego para cualquier familia. Si sobreviven a esto, sobreviven a todo.</p>""", ST, 4, TB, pos="50% center"),
    photo(CUP, """<p class='meta'>4 · 2 jugadores en local</p><h1 class='l'>Cuphead</h1>
<p class='sub'>Bonito como dibujo animado de los años 30. Difícil como su abuela.</p>""", ST, 5, TB, pos="50% center"),
    photo(MCC, """<p class='meta'>5 · Campaña en pantalla dividida</p><h1 class='l'>Halo: The Master<br>Chief Collection</h1>
<p class='sub'>Como en los viejos tiempos: el pana a la izquierda, tú a la derecha.</p>""", ST, 6, TB, pos="22% center"),
    collage(co, """<span class='tag'>Tip de pana</span>
<div class='box'><p>Carga los controles hoy y ten pilas AA extra. El 24 nadie quiere esperar.</p></div>""", ST),
]

# --- C: mié 23 · Game Pass · Se van el 31
gp = [
    {"img": FF, "label": "Final Fantasy", "pos": "72% center"},
    {"img": VOM, "label": "Visions of Mana", "pos": "60% center"},
    {"img": TOM, "label": "Trials of Mana", "pos": "70% center"},
    {"img": HF, "label": "House Flipper", "pos": "50% center"},
]
TC = 6
C = [
    collage(gp, """<span class='tag'>Último aviso · Game Pass</span>
<h1 class='l' style='margin-top:26px'>Se van el<br><span class='g'>31 de diciembre</span></h1>
<p class='sub'>7 juegos dejan Game Pass. Te quedan 8 días.</p>""", ST, swipe=True),
    photo(FF, """<p class='meta'>Square Enix · el clásico de 1987</p><h1 class='l'>Final<br>Fantasy</h1>
<p class='sub'>El más corto de la lista. Si solo terminas uno, que sea este.</p>""", ST, 2, TC, pos="72% center"),
    photo(VOM, """<p class='meta'>La saga Mana completa se va</p><h1 class='l'>Visions,<br>Trials y Legend<br>of Mana</h1>
<p class='sub'>Tres RPG coloridos. Escoge uno, no los tres.</p>""", ST, 3, TC, pos="60% center"),
    photo(HF, """<p class='meta'>Para relajarse</p><h1 class='l'>House<br>Flipper</h1>
<p class='sub'>Pintar paredes en vacaciones: más terapéutico de lo que suena.</p>""", ST, 4, TC, pos="50% center"),
    photo(NICK, """<p class='meta'>Para la reunión familiar</p><h1 class='l'>Nickelodeon<br>All-Star Brawl 2</h1>
<p class='sub'>Bob Esponja contra las Tortugas Ninja. Con los sobrinos funciona.</p>""", ST, 5, TC, pos="55% center"),
    collage(gp, """<span class='tag'>Se van el 31</span>
<div class='box'><p>Final Fantasy · Visions of Mana · Trials of Mana · Legend of Mana · House Flipper · Nickelodeon All-Star Brawl 2 · Brews &amp; Bastards</p></div>""", ST),
]

# --- D: jue 24 · Humor · Estrenaste Xbox en Navidad
TD = 7
D = [
    photo(MCC, """<span class='tag'>Nochebuena gamer</span>
<h1 class='l' style='margin-top:26px'>Estrenaste Xbox<br><span class='g'>en Navidad</span></h1>
<p class='sub'>Lo que nadie te dice de la primera noche.</p>""", ST, swipe=True, pos="22% center"),
    photo(STAR, """<p class='meta'>1</p><h1 class='m'>La actualización<br>eterna</h1>
<p class='sub'>Abres la caja a las 00:01 y juegas a las 02:30.</p>""", ST, 2, TD, pos="35% center"),
    photo(HALOI, """<p class='meta'>2</p><h1 class='m'>El control<br>sin pilas</h1>
<p class='sub'>Y la única tienda abierta está a 20 minutos.</p>""", ST, 3, TD, pos="55% center"),
    photo(DOOM, """<p class='meta'>3</p><h1 class='m'>El primo de 10 años<br>te gana</h1>
<p class='sub'>Primera partida en tu consola nueva. Humillación pública.</p>""", ST, 4, TD, pos="50% center"),
    photo(SOT, """<p class='meta'>4</p><h1 class='m'>La familia pasa<br>frente a la tele</h1>
<p class='sub'>Justo en el jefe final. Todos. Uno por uno.</p>""", ST, 5, TD, pos="50% center"),
    photo(FH6, """<p class='meta'>5</p><h1 class='m'>Instalas 20 juegos,<br>juegas uno</h1>
<p class='sub'>Y es el mismo que jugabas en la consola vieja.</p>""", ST, 6, TD, pos="60% center"),
    collage([{"img": STAR, "label": "1", "pos": "35% center"}, {"img": HALOI, "label": "2", "pos": "55% center"},
             {"img": DOOM, "label": "3", "pos": "50% center"}, {"img": SOT, "label": "4", "pos": "50% center"}],
            """<span class='tag'>¿Cuál te pasó?</span>
<div class='box'><p>Comenta tu número del 1 al 5 y etiqueta al que estrena consola este año 🎄</p></div>""", ST),
]

# --- E: vie 25 · Opinión · Mi top 4 de Xbox 2026
top = [
    {"img": FH6, "label": "1 Forza 6", "pos": "60% center"},
    {"img": RE, "label": "2 RE Requiem", "pos": "45% center"},
    {"img": PRA, "label": "3 Pragmata", "pos": "30% center"},
    {"img": LUNA, "label": "4 Luna Abyss", "pos": "47% center"},
]
TE = 6
E = [
    collage(top, """<span class='tag'>Opinión de pana</span>
<h1 class='l' style='margin-top:26px'>Mi top de Xbox<br><span class='g'>en 2026</span></h1>
<p class='sub'>Sin GTA VI y sin pedir permiso. El quinto lo pones tú.</p>""", ST, swipe=True),
    photo(FH6, """<p class='meta'>#1</p><h1 class='l'>Forza<br>Horizon 6</h1>
<p class='sub'>El GOTY se lo llevó GTA VI. Nuestro control, se lo llevó Forza.</p>""", ST, 2, TE, pos="60% center"),
    photo(RE, """<p class='meta'>#2</p><h1 class='l'>Resident Evil<br>Requiem</h1>
<p class='sub'>Capcom en su mejor momento. Se juega con las luces prendidas.</p>""", ST, 3, TE, pos="47% center"),
    photo(PRA, """<p class='meta'>#3</p><h1 class='l'>Pragmata</h1>
<p class='sub'>El más subestimado del año. Merecía mucha más conversación.</p>""", ST, 4, TE, pos="28% center"),
    photo(LUNA, """<p class='meta'>#4</p><h1 class='l'>Luna<br>Abyss</h1>
<p class='sub'>La sorpresa que llegó calladita a Game Pass.</p>""", ST, 5, TE, pos="47% center"),
    collage(top, """<span class='tag'>Tu turno</span>
<div class='box'><p>¿Cuál es tu #5? ¿O mi lista es un desastre? Defiende tu top en comentarios.</p></div>""", ST),
]

render({"s4a_vacaciones": A, "s4b_coop": B, "s4c_sevan": C, "s4d_estreno": D, "s4e_top": E},
       "/home/claude/darknightgye-media/semana4")
