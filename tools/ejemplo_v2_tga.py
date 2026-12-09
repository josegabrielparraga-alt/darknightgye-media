import sys
sys.path.insert(0, "/home/claude/dk")
from render_v2 import photo, collage, render

I = "/home/claude/img/"
CR = "Imágenes: Steam / editores oficiales"
nom = [
    {"img": I + "bond_library_hero.jpg", "label": "007 First Light", "pos": "70% center"},
    {"img": I + "control_ss2.jpg", "label": "Control Resonant"},
    {"img": I + "re_ss1.jpg", "label": "RE Requiem"},
    {"img": I + "pbz_ss1.jpg", "label": "Phantom Blade Zero"},
]

T = 7
posts = {
    "tga1": [
        collage(nom, """<span class='tag'>The Game Awards · mañana</span>
<h1 class='l' style='margin-top:26px'>¿Quién gana<br><span class='g'>el GOTY?</span></h1>
<p class='sub'>Los 6 nominados, en 1 minuto.</p>""", CR, swipe=True),
        photo(I + "bond_library_hero.jpg", """<p class='meta'>Nominado GOTY · IO Interactive</p>
<h1 class='l'>007<br>First Light</h1><p class='sub'>Bond, hecho por los creadores de Hitman.</p>""", CR, 2, T, pos="68% center"),
        photo(I + "control_ss2.jpg", """<p class='meta'>Nominado GOTY · Remedy</p>
<h1 class='l'>Control<br>Resonant</h1><p class='sub'>Remedy vuelve a doblar la realidad.</p>""", CR, 3, T, pos="62% center"),
        photo(I + "re_ss1.jpg", """<p class='meta'>Nominado GOTY · Capcom</p>
<h1 class='l'>Resident Evil<br>Requiem</h1><p class='sub'>Survival horror y regreso a Raccoon City.</p>""", CR, 4, T, pos="45% center"),
        photo(I + "pbz_ss1.jpg", """<p class='meta'>Nominado GOTY · S-GAME</p>
<h1 class='l'>Phantom<br>Blade Zero</h1><p class='sub'>Kung fu y espadas con estilo de película.</p>""", CR, 5, T, pos="40% center"),
        """<div class='s' style="background:radial-gradient(circle at 80% 10%, rgba(61,255,110,.25), transparent 45%), radial-gradient(circle at 0% 100%, rgba(16,124,16,.35), transparent 50%), #07090a">
<div class='brand'>@DARK<b>NIGHT</b>GYE</div><div class='count'>6/7</div>
<div class='content' style='bottom:auto;top:300px'><p class='meta'>Y los dos pesos pesados</p>
<h1 class='xl'>GTA VI</h1><h1 class='m g' style='margin:10px 0'>vs</h1><h1 class='xl'>Zelda</h1>
<p class='sub'>Rockstar con el juego más esperado de la década contra Nintendo y el remake de un clásico.</p></div></div>""",
        collage(nom, """<span class='tag'>Jueves 10 · Ecuador</span>
<h1 class='m' style='margin-top:24px'>Previa 19:30<br><span class='g'>Show 20:00</span></h1>
<div class='box'><p>Gratis en YouTube, Twitch, TikTok y Disney+. Deja tu predicción en comentarios 👇</p></div>""", CR),
    ],
    "tga2": [
        collage(nom, """<span class='tag'>Hoy · 20:00 Ecuador</span>
<h1 class='xl' style='margin-top:22px'>Hoy es<br><span class='g'>la noche</span></h1>
<p class='sub'>The Game Awards 2026. ¿Quién se lleva el GOTY?</p>""", CR),
    ],
}
render(posts, "/home/claude/dk/v2")
print("ok")
