"""Recap The Game Awards 2026 (publicado 11 dic 2026). Imágenes oficiales en /home/claude/img."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render_v2 import photo, collage, render

I = "/home/claude/img/"
T = 7
CTA_CELLS = [
    {"img": I + "gta_wide.jpg", "label": "GTA VI", "pos": "62% 30%"},
    {"img": I + "p6.jpg", "label": "Persona 6", "pos": "25% center"},
    {"img": I + "spyro_bg.jpg", "label": "Spyro", "pos": "10% center"},
    {"img": I + "bio.jpg", "label": "BioShock"},
]

posts = {
    "recap": [
        photo(I + "gta_wide.jpg", """<span class='tag'>The Game Awards 2026</span>
<h1 class='xl' style='margin-top:26px'>Ganó<br><span class='g'>GTA VI</span></h1>
<p class='sub'>Juego del Año. Rockstar llegó como favorito y no dejó dudas.</p>""",
              "Imagen: Rockstar Games / Xbox Store", swipe=True, pos="62% center"),
        collage([
            {"img": I + "gta_ult.jpg", "label": "GTA VI", "pos": "center 30%"},
            {"img": I + "zelda.jpg", "label": "Zelda: Ocarina of Time", "pos": "center 40%"},
        ], """<p class='meta'>Los premios que más pesan</p>
<h1 class='m'>GTA VI <span class='g'>arrasó</span></h1>
<p class='sub' style='font-size:36px'>GOTY, Dirección, Narrativa, Acción/Aventura y Mejor Actuación (Manni L. Perez). Zelda: Ocarina of Time se llevó Dirección de Arte.</p>""",
            "Imágenes: Rockstar Games / Xbox Store · Nintendo", cols=1),
        photo(I + "p6.jpg", """<p class='meta'>Atlus · fecha por anunciar</p>
<h1 class='l'>Persona 6</h1>
<p class='sub'>Día uno en Game Pass. Diez años esperando y llega a Xbox desde el primer día.</p>""",
              "Imagen: Atlus / Xbox Store", 3, T, pos="24% center"),
        photo(I + "spyro_bg.jpg", """<p class='meta'>Toys for Bob · 2 de abril 2027</p>
<h1 class='l'>Spyro: A Realm<br><span class='g'>Beyond</span></h1>
<p class='sub'>Nuevo gameplay y fecha confirmada. Llega a Game Pass.</p>""",
              "Imagen: Activision / Steam", 4, T, pos="8% center"),
        photo(I + "fh6.jpg", """<p class='meta'>Playground Games · 21 de enero 2027</p>
<h1 class='m'>Forza Horizon 6<br><span class='g'>Racers Paradise</span></h1>
<p class='sub'>Primera expansión. Incluida en la Premium Edition; no viene en el Game Pass estándar.</p>""",
              "Imagen: Xbox Game Studios / Xbox Store", 5, T, pos="80% center", top=True),
        photo(I + "bio.jpg", """<p class='meta'>La sorpresa de la noche</p>
<h1 class='l'>BioShock<br><span class='g'>vuelve</span></h1>
<p class='sub'>Remake hecho por Certain Affinity para 2028, y un BioShock nuevo: Memento Mori.</p>""",
              "Imagen: BioShock: The Collection (2K) / Xbox Store", 6, T, pos="center"),
        collage(CTA_CELLS, """<h1 class='sm'>¿Acertaste tu <span class='g'>predicción?</span></h1>
<div class='box'><p>¿Qué anuncio te voló la cabeza? Cuéntame 👇 y sigue a @darknightgye para más Xbox.</p></div>""",
            "Imágenes: Rockstar / Atlus / Activision / 2K"),
    ],
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/dk/recap"
    render(posts, out)
    print("ok")
