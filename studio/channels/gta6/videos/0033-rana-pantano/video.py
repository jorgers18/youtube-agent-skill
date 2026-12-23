"""EASTER EGG #33 — GTA 6 te convierte en rana (misión secundaria del pantano, juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En la cadena secundaria de Kirk (la del Skunk Ape / Mr. Mangrove,
la misma del Bigfoot del #16), en una misión nocturna por el pantano, el personaje se acerca a una criatura, respira
unas esporas/polen raros y pierde el conocimiento: pasas a manejar una rana que salta por el pantano comiendo moscas
(con caimanes cerca) y después una mosca. Es contenido de la misión (no hace falta "confirmación"): lo cuentan las
guías de la prensa seria.
Prensa seria (por resúmenes de búsqueda; gamespot.com, kotaku.com y 3djuegos.com no accesibles desde el entorno):
  - GamesRadar, "GTA 6 Bigfoot and Skunk Ape quest walkthrough": te acercas demasiado a la espora de Mr. Mangrove,
    "vision quest" en la que controlas ranas y moscas.
  - VGC, "GTA 6 Skunk Ape questline walkthrough": polen extraño -> alucinación; manejas una rana, comes moscas en tres
    sitios del pantano (animales muertos junto al muelle), hay caimanes; luego manejas una mosca.
  - GameSpot, "How To Solve The GTA 6 Bigfoot Mystery": Jason inhala esporas, se desmaya, sección de rana.
  - 3DJuegos (noticia): pantalla de muerte exclusiva si mueres siendo rana ("Croando malvas" en español; "Croaked"
    en inglés según Screen Rant / theGeek). SOLO UN MEDIO SERIO -> fuera de la voz y de la pantalla.
Fuera de la voz: quién la juega (Jason o Lucia: difiere), nombre de la misión, capítulo, identidad de Mr. Mangrove,
final y elección de disparar (spoiler y tono), recompensa (5.000/10.000 $: difiere), pantalla "Croaked".

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis te convierte en rana."                       <- ELEGIDO (imposible, 6 palabras, título en voz)
  2. "En Ge te a seis puedes ser una rana."                      (más flojo)
  3. "¿Sabías que en Ge te a seis acabas comiendo moscas?"        (pregunta, menos claro en miniatura)
Bucle: la última frase acaba en "porque" y enlaza con "Ge te a seis te convierte en rana."

Own art only: a cartoon frog, a generic person, spore clouds, flies and a cartoon alligator in a drawn swamp.
No screenshot, no game character (Jason/Lucia/Kirk/Mr. Mangrove are never drawn), no logo.
"""
import math
from art import person, animal, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #33"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6.
    "Ge te a seis te convierte en rana.",
    "En una misión secundaria del pantano, unas esporas raras te dejan inconsciente y te despiertas siendo una rana.",
    "Tienes que ir saltando por el pantano y comiendo moscas, con los caimanes al acecho.",
    "Y cuando lo consigues... te conviertes en mosca.",
    "¿Qué animal te gustaría ser a ti? Comenta y sígueme, porque",
]

GUY = dict(skin="tan", hair="short", haircol="#3b2a20", shirt="#ff9f1c", pants="#1d3557")
PINK, CYAN, GOLD, LIME, RED, PURP = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946", "#c77dff"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'

SWAMP = ('<rect width="1080" height="1920" fill="#0b2e24"/>'
         '<circle cx="860" cy="560" r="90" fill="#fefae0" opacity=".85"/>'
         '<rect y="1300" width="1080" height="620" fill="#1b4332"/>'
         '<ellipse cx="540" cy="1560" rx="620" ry="160" fill="#2d6a4f" opacity=".7"/>'
         + "".join(f'<path d="M{x} 1320 q{10 - (x % 3) * 10} -{180 + (x * 7) % 120} {-5 + (x % 5) * 3} -{260 + (x * 3) % 140}" '
                   f'stroke="#40916c" stroke-width="10" fill="none" stroke-linecap="round"/>'
                   for x in range(30, 1080, 70)))


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def fly(x, y, s=1.0, t=0.0):
    """Small cartoon fly with buzzing wings (our drawing)."""
    w = 0.6 + 0.4 * abs(math.sin(t * 40 + x))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse cx="-22" cy="-26" rx="{26 * w:.1f}" ry="16" fill="#e0fbfc" opacity=".8" stroke="#111" stroke-width="3"/>'
            f'<ellipse cx="22" cy="-26" rx="{26 * w:.1f}" ry="16" fill="#e0fbfc" opacity=".8" stroke="#111" stroke-width="3"/>'
            f'<ellipse cx="0" cy="0" rx="26" ry="20" fill="#222"/>'
            f'<circle cx="-12" cy="-6" r="9" fill="{RED}"/><circle cx="12" cy="-6" r="9" fill="{RED}"/></g>')


def gator(x, y, s=1.0, t=0.0, flip=False):
    """Cartoon alligator peeking out of the water (our drawing)."""
    sx = -s if flip else s
    jaw = 6 + 10 * abs(math.sin(t * 3))
    return (f'<g transform="translate({x},{y}) scale({sx:.2f},{s:.2f})">'
            f'<path d="M-260 0 Q-200 -60 -40 -50 L200 -40 Q260 -38 260 -10 L200 {jaw:.0f} L-40 10 Q-200 20 -260 0Z" '
            f'fill="#52b788" stroke="#111" stroke-width="6"/>'
            + "".join(f'<path d="M{px} -44 l14 -22 l14 22" fill="#2d6a4f"/>' for px in range(-200, 120, 50))
            + '<circle cx="-60" cy="-62" r="22" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="-56" cy="-62" r="9" fill="#111"/>'
            + "".join(f'<path d="M{px} -10 l8 14 l8 -14" fill="#fff"/>' for px in range(0, 200, 30))
            + '<rect x="-300" y="10" width="600" height="40" fill="#1b4332" opacity=".9"/></g>')


def spores(cx, cy, k, t):
    if k <= 0:
        return ""
    out = ""
    for i in range(14):
        ang = i * 0.9 + t * 0.8
        r = 40 + 160 * k * (0.5 + 0.5 * math.sin(i * 1.7))
        out += (f'<circle cx="{cx + r * math.cos(ang):.0f}" cy="{cy + r * math.sin(ang) * 0.7 - 80 * k:.0f}" '
                f'r="{14 + (i % 4) * 8}" fill="{PURP}" opacity="{0.35 + 0.4 * k:.2f}"/>')
    return out


def hut(x, y, s=1.0):
    """Wooden swamp shack on stilts (our drawing)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + "".join(f'<rect x="{px}" y="0" width="16" height="140" fill="#5c4033"/>' for px in (-180, -60, 60, 170))
            + '<rect x="-200" y="-200" width="400" height="210" fill="#7f5539" stroke="#111" stroke-width="6"/>'
            '<path d="M-240 -190 L0 -320 L240 -190Z" fill="#9c6644" stroke="#111" stroke-width="6"/>'
            '<rect x="-50" y="-140" width="100" height="150" fill="#2b2118"/>'
            '<rect x="90" y="-150" width="70" height="60" fill="#ffd166" opacity=".7"/></g>')


def s0(t, a, W, D):  # hook: the frog is there from frame 0, full size
    hop = abs(math.sin(t * 4)) * 40
    return (animal(540, 1320 - hop, 1.15, kind="rana", face="joy", mouth=a if a > 0.05 else None,
                   hands=((-190, -40), (190, -40)))
            + fly(200, 1080, 1.3, t) + fly(880, 1000, 1.1, t) + fly(840, 1250, 0.9, t)
            + badge(540, 1780, ease((t - wt(W, "rana", D * 0.7)) / 0.3), "¡Y ERES TÚ!", fill=LIME, fs=70, rot=-4))


def s1(t, a, W, D):  # side mission in the swamp: spores, you pass out, you wake up as a frog
    k = ease((t - wt(W, "esporas", D * 0.25)) / 0.6)
    faint = ease((t - wt(W, "inconsciente", D * 0.5)) / 0.5)
    frog = ease((t - wt(W, "rana", D * 0.85)) / 0.4)
    return (hut(300, 1060, 0.9)
            + person(700, 1520, 0.5, face="shock" if faint < 0.5 else "sad", tilt=-70 * faint,
                     hands=((-160, -120), (160, -120)), **GUY)
            + spores(700, 1250, k, t)
            + badge(540, 760, k, "ESPORAS RARAS", fill=PURP, ink="#111", fs=60, rot=-3)
            + (animal(320, 1640, 0.55 * frog, kind="rana", face="shock") if frog > 0 else ""))


def s2(t, a, W, D):  # hop around eating flies, gators lurking
    hop = abs(math.sin(t * 5)) * 120
    eaten = int(3 * ease((t - wt(W, "moscas", D * 0.4)) / (D * 0.4)))
    flies = [(260, 900), (560, 820), (860, 930)]
    g = ease((t - wt(W, "caimanes", D * 0.75)) / 0.4)
    return (animal(540, 1260 - hop, 0.8, kind="rana", face="joy", mouth=a if a > 0.05 else None)
            + "".join(fly(fx, fy, 1.1, t) for i, (fx, fy) in enumerate(flies) if i >= eaten)
            + f'<text x="540" y="740" {FONT} font-size="80" text-anchor="middle" fill="{GOLD}" stroke="#111" '
              f'stroke-width="4">MOSCAS: {eaten}/3</text>'
            + gator(540 + 300 * (1 - g), 1690, 0.9, t, flip=True)
            + badge(540, 1820, g, "¡CAIMANES!", fill=RED, ink="#fff", fs=56, rot=3))


def s3(t, a, W, D):  # then you turn into a fly
    k = ease((t - wt(W, "mosca", D * 0.75)) / 0.4)
    return (animal(540, 1250, 0.8 * (1 - k) + 0.001, kind="rana", face="shock") if k < 1 else "") + (
        fly(540 + 120 * math.sin(t * 2), 1150 + 60 * math.cos(t * 3), 1 + 5 * k, t)
        + badge(540, 1650, k, "¡AHORA ERES MOSCA!", fill=CYAN, fs=58, rot=-3))


def s4(t, a, W, D):  # CTA, loops back to the frog of the hook
    return (animal(300, 1350, 0.7, kind="rana", face="joy", hands=((-170, -60), (170, -60)))
            + fly(300, 900, 1.0, t)
            + person(800, 1560, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GUY)
            + badge(540, 760, 1.0, "¿QUÉ ANIMAL SERÍAS?", fs=54, rot=4 * math.sin(t * 2)))


SCENES = [
    dict(bg=SWAMP, fn=s0, big="¡RANA!", h="GTA 6 te convierte en rana", sub="Easter egg del juego"),
    dict(bg=SWAMP, fn=s1, h="Misión del pantano", sub="Unas esporas raras..."),
    dict(bg=SWAMP, fn=s2, h="A comer moscas", sub="Cuidado con los caimanes"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s3, h="Y después...", sub="¡Mosca!"),
    dict(bg=bg_beach_sunset(), fn=s4, h="¿Qué animal serías?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 te convierte en RANA",
    thumb="#33 ¡RANA!",
    description="GTA 6 te convierte en rana: en una misión secundaria del pantano de Leonida, unas esporas raras te "
                "dejan inconsciente y pasas a jugar como una rana que salta comiendo moscas entre caimanes... y después "
                "como una mosca. Lo cuentan GamesRadar, VGC y GameSpot. Easter egg #33 de la serie. Sin spoilers del "
                "final. Arte propio, sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #eastereggs #gtavi #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 rana", "GTA 6 easter egg", "GTA 6 secretos", "GTA 6 misiones secundarias",
          "GTA 6 pantano", "easter eggs GTA 6", "Leonida", "Rockstar Games"],
    made_for_kids=False,
    pinned="¿Qué animal te gustaría ser en GTA 6? Esta noche, el #34: alguien muy importante se esconde en el juego. "
           "Y si te gustan los secretos del pantano, mira el #16: el Bigfoot de Leonida.",
    related="Easter egg #16: el Bigfoot del pantano (0016-bigfoot-pantano), misma zona y misma cadena de misiones",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0032", "consultado 2026-12-23"),
    ("En una misión secundaria del pantano (cadena de Kirk / Skunk Ape), unas esporas/polen dejan inconsciente al "
     "personaje y pasas a manejar una rana",
     "GamesRadar (gamesradar.com/games/grand-theft-auto/gta-6-bigfoot-skunk-ape-mr-mangrove/); VGC "
     "(videogameschronicle.com/guide/gta-6-skunk-ape-questline-walkthrough-all-effigy-locations-and-choices/); "
     "GameSpot (gamespot.com/articles/how-to-solve-the-gta-6-bigfoot-mystery/); también Vandal (guía de Kirk), "
     "Screen Rant", "consultado 2026-12-23 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("La rana come moscas por el pantano y hay caimanes en la zona", "VGC (guía); GamesRadar (guía); 3DJuegos, Screen Rant",
     "consultado 2026-12-23"),
    ("Después pasas a manejar una mosca", "GamesRadar ('controlling frogs and flies'); VGC (guía)",
     "consultado 2026-12-23"),
    ("NO usados: pantalla 'Croaked'/'Croando malvas' (solo 3DJuegos como seria), quién la juega (Jason/Lucia: "
     "difiere), nombre y capítulo de la misión, identidad de Mr. Mangrove, final, recompensa (5.000/10.000 $)",
     "una sola fuente seria, difiere o spoiler", "descartado"),
]
