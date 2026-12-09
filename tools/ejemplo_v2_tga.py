import sys
sys.path.insert(0, "/home/claude/dk")
from render_v2 import photo, collage, render

I = "/home/claude/img/"
CR = "Imágenes: Xbox / Steam / Nintendo / editores oficiales"
nom5 = [
    {"img": I + "gta_hero.jpg", "label": "GTA VI · el favorito", "span": 5, "pos": "center 30%"},
    {"img": I + "bond_library_hero.jpg", "label": "007", "pos": "70% center", "lsz": 26},
    {"img": I + "control_ss2.jpg", "label": "Control", "pos": "62% center", "lsz": 26},
    {"img": I + "re_ss1.jpg", "label": "RE Requiem", "pos": "45% center", "lsz": 26},
    {"img": I + "pbz_ss1.jpg", "label": "Phantom Blade", "pos": "40% center", "lsz": 26},
    {"img": I + "zelda_9fb8fa.jpg", "label": "Zelda", "pos": "45% center", "lsz": 26},
]
nom = [
    {"img": I + "bond_library_hero.jpg", "label": "007 First Light", "pos": "70% center"},
    {"img": I + "control_ss2.jpg", "label": "Control Resonant"},
    {"img": I + "re_ss1.jpg", "label": "RE Requiem"},
    {"img": I + "pbz_ss1.jpg", "label": "Phantom Blade Zero"},
]

T = 8
posts = {
    "tga1": [
        collage(nom5, """<span class='tag'>The Game Awards · mañana</span>
<h1 class='l' style='margin-top:26px'>¿Quién gana<br><span class='g'>el GOTY?</span></h1>
<p class='sub'>GTA VI llega como favorito. ¿Alguien se lo quita?</p>""", CR, swipe=True, cols=5),
        photo(I + "bond_library_hero.jpg", """<p class='meta'>Nominado GOTY · IO Interactive</p>
<h1 class='l'>007<br>First Light</h1><p class='sub'>Bond, hecho por los creadores de Hitman.</p>""", CR, 2, T, pos="68% center"),
        photo(I + "control_ss2.jpg", """<p class='meta'>Nominado GOTY · Remedy</p>
<h1 class='l'>Control<br>Resonant</h1><p class='sub'>Remedy vuelve a doblar la realidad.</p>""", CR, 3, T, pos="62% center"),
        photo(I + "re_ss1.jpg", """<p class='meta'>Nominado GOTY · Capcom</p>
<h1 class='l'>Resident Evil<br>Requiem</h1><p class='sub'>Survival horror y regreso a Raccoon City.</p>""", CR, 4, T, pos="45% center"),
        photo(I + "pbz_ss1.jpg", """<p class='meta'>Nominado GOTY · S-GAME</p>
<h1 class='l'>Phantom<br>Blade Zero</h1><p class='sub'>Kung fu y espadas con estilo de película.</p>""", CR, 5, T, pos="40% center"),
        photo(I + "zelda_9fb8fa.jpg", """<p class='meta'>Nominado GOTY · Nintendo</p>
<h1 class='l'>Zelda: Ocarina<br>of Time</h1><p class='sub'>El clásico de N64 renace en Switch 2. La nostalgia también vota.</p>""", "Imágenes: Nintendo", 6, T, pos="24% center"),
        photo(I + "gta_hero.jpg", """<p class='meta'>El gran favorito · Rockstar Games</p>
<h1 class='l'>GTA VI</h1><p class='sub'>Llega con 8 nominaciones, más que nadie. ¿Hay sorpresa o se lo lleva caminando?</p>""", "Imágenes: Xbox / Rockstar Games", 7, T, pos="58% center"),
        collage(nom5, """<span class='tag'>Jueves 10 · Ecuador</span>
<h1 class='m' style='margin-top:24px'>Previa 19:30<br><span class='g'>Show 20:00</span></h1>
<div class='box'><p>Gratis en YouTube, Twitch, TikTok y Disney+. Deja tu predicción en comentarios 👇</p></div>""", CR, cols=5),
    ],
    "tga2": [
        collage(nom5, """<span class='tag'>Hoy · 20:00 Ecuador</span>
<h1 class='xl' style='margin-top:22px'>Hoy es<br><span class='g'>la noche</span></h1>
<p class='sub'>The Game Awards 2026. ¿Quién se lleva el GOTY?</p>""", CR, cols=5),
    ],
}
render(posts, "/home/claude/dk/v2")
print("ok")
