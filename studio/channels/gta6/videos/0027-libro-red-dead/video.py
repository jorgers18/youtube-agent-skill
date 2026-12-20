"""EASTER EGG #27 — Una novela del oeste en Key Lento que nombra a Flaco Hernández de Red Dead 2 (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en la oficina de un puerto deportivo de
Key Lento (Brian's Marina / Boat Works, Leonida Keys) una novela del oeste que se puede leer. En ella sale Flaco
Hernández, personaje de Red Dead Redemption 2, y se nombran sitios de Red Dead (Blackwater, Armadillo, New Austin).
La prensa lo lee como prueba de que GTA y Red Dead comparten universo. Rockstar no lo ha confirmado.
Prensa seria: Kotaku ("GTA 6 Includes Compelling Evidence That It's Set In The Same Universe As Red Dead Redemption",
por resumen de búsqueda) y Vandal ("Es oficial: GTA 6 está conectado con Red Dead Redemption 2 y este detalle lo
demuestra", noticia 2026333006, por resumen); también Insider Gaming (BR), BroBible, Rockstar Intel.
Fuera: título del libro y autor ficticio, lo que le pasa a Flaco en el libro (muerte: tono violento), Arthur Morgan,
oficina exacta (el wiki de GTA sitúa un libro parecido en Jacob's Tavern, Millport: dato que no coincide).

Ganchos (CRECIMIENTO.md §1):
  1. "Este libro esconde un secreto de Red Ded."              <- ELEGIDO ("esto no debería existir", 8 palabras)
  2. "Ge te a seis y Red Ded, ¿el mismo mundo?"             (pregunta, menos concreta)
  3. "Nadie lee los libros de Ge te a seis. Error."         (contradicción, sin la palabra Red Dead)
Bucle: la última frase acaba en "porque sí:" y enlaza con "Este libro esconde un secreto de Red Ded."

Own art only: a GENERIC book, a small marina office and a cartoon western landscape drawn by us. No screenshot, no
game character (no Jason, Lucia, Brian, Flaco or Arthur), no logo, no real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #27"

LINES = [
    # Fonética: "Red Ded" = Red Dead; "Ge te a seis" = GTA 6; "Redémpshon" = Redemption; "Ki Lento" = Key Lento;
    # "Blacuóter" = Blackwater; "Armadíyo" = Armadillo; "Rocstar" = Rockstar.
    "Este libro esconde un secreto de Red Ded.",
    "Los jugadores de Ge te a seis lo encontraron en un puerto deportivo de Ki Lento, en Leonida.",
    "Es una novela del oeste, y en sus páginas sale Flaco Hernández, un personaje de Red Ded Redémpshon dos.",
    "Y nombra sitios de Red Ded, como Blacuóter y Armadíyo.",
    "Rocstar no lo ha confirmado, pero para muchos es la prueba de que los dos juegos comparten mundo.",
    "¿Crees que pasan en el mismo universo? Comenta y sígueme, porque sí:",
]

GUY = dict(skin="light", hair="short", haircol="#6f1d1b", shirt="#80ffdb", pants="#1d3557", cap="#e63946")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ff4fd8", pants="#3a0ca3")
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def book(x, y, s, open_=0.0, t=0.0, glow=0.0, page=""):
    """Generic western novel (our drawing): closed cover with a cactus, or open with text lines."""
    if s <= 0:
        return ""
    g = (f'<circle r="{330 + 25 * math.sin(t * 5):.0f}" fill="{GOLD}" opacity="{0.35 * glow:.2f}"/>'
         if glow > 0 else "")
    if open_ < 0.5:
        cover = (f'<rect x="-230" y="-300" width="460" height="600" rx="18" fill="#7f4f24" stroke="#111" stroke-width="12"/>'
                 f'<rect x="-230" y="-300" width="46" height="600" fill="#582f0e"/>'
                 f'<circle cx="20" cy="-40" r="110" fill="#f4a261" stroke="#111" stroke-width="6"/>'
                 f'<path d="M20 120 V-80 M20 -10 H-40 V-70 M20 20 H80 V-40" stroke="#2d6a4f" stroke-width="34" '
                 f'stroke-linecap="round" fill="none"/>'
                 f'<rect x="-150" y="170" width="340" height="40" rx="10" fill="{GOLD}"/>'
                 f'<rect x="-110" y="230" width="260" height="24" rx="10" fill="#ddb892"/>')
        return f'<g transform="translate({x},{y}) scale({s:.2f})">{g}{cover}</g>'
    lines = "".join(f'<rect x="{px}" y="{-230 + 46 * i}" width="{150 - 30 * (i % 3)}" height="14" rx="7" fill="#9c6644"/>'
                    for px in (-230, 40) for i in range(10))
    word = (f'<rect x="-250" y="140" width="500" height="110" rx="20" fill="{GOLD}" stroke="#111" stroke-width="6"/>'
            f'<text y="215" {FONT} font-size="60" text-anchor="middle" fill="#111">{page}</text>') if page else ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{g}'
            f'<path d="M0 -270 Q-150 -310 -290 -270 V280 Q-150 240 0 280 Z" fill="#fefae0" stroke="#111" stroke-width="10"/>'
            f'<path d="M0 -270 Q150 -310 290 -270 V280 Q150 240 0 280 Z" fill="#fefae0" stroke="#111" stroke-width="10"/>'
            f'{lines}{word}</g>')


def marina(t):
    """Small marina office on stilts by the sea in the Keys (our drawing)."""
    boats = "".join(f'<g transform="translate({bx + 12 * math.sin(t * 2 + bx)},{1150})">'
                    f'<path d="M-110 0 L110 0 L80 50 L-80 50 Z" fill="#fff" stroke="#111" stroke-width="6"/>'
                    f'<line x1="0" y1="0" x2="0" y2="-200" stroke="#111" stroke-width="8"/>'
                    f'<path d="M6 -190 L100 -20 L6 -20 Z" fill="{c}" stroke="#111" stroke-width="5"/></g>'
                    for bx, c in ((170, CYAN), (900, PINK)))
    return (f'<rect width="1080" height="1920" fill="#a2d2ff"/><circle cx="880" cy="260" r="100" fill="{GOLD}"/>'
            f'<rect y="1000" width="1080" height="920" fill="#0096c7"/>'
            + "".join(f'<path d="M{x} {1250 + 60 * i} q40 -20 80 0" stroke="#caf0f8" stroke-width="7" fill="none" '
                      f'transform="translate({(t * 50) % 160},0)"/>' for i, x in enumerate((60, 420, 760, 240, 600, 880)))
            + f'<rect x="280" y="1080" width="520" height="40" fill="#9c6644" stroke="#111" stroke-width="6"/>'
            + "".join(f'<rect x="{px}" y="1120" width="26" height="200" fill="#7f5539"/>' for px in (300, 520, 760))
            + f'<rect x="340" y="760" width="400" height="320" fill="#f8edeb" stroke="#111" stroke-width="10"/>'
            + f'<polygon points="310,770 540,620 770,770" fill="{RED}" stroke="#111" stroke-width="10"/>'
            + f'<rect x="390" y="830" width="120" height="110" fill="#caf0f8" stroke="#111" stroke-width="6"/>'
            + f'<rect x="580" y="880" width="110" height="200" fill="#6c584c" stroke="#111" stroke-width="6"/>'
            + boats)


def western(t):
    """Cartoon old-west desert town (our drawing)."""
    cact = "".join(f'<g transform="translate({cx},{cy}) scale({cs})">'
                   f'<path d="M0 0 V-220 M0 -110 H-60 V-170 M0 -80 H60 V-150" stroke="#2d6a4f" stroke-width="44" '
                   f'stroke-linecap="round" fill="none"/></g>' for cx, cy, cs in ((140, 1500, 1.0), (960, 1440, 0.8)))
    houses = "".join(f'<rect x="{hx}" y="{1080 - hh}" width="200" height="{hh}" fill="{hc}" stroke="#111" stroke-width="8"/>'
                     f'<rect x="{hx + 70}" y="{1080 - 110}" width="60" height="110" fill="#582f0e"/>'
                     for hx, hh, hc in ((220, 260, "#bc6c25"), (460, 320, "#dda15e"), (700, 240, "#a98467")))
    return (f'<rect width="1080" height="1920" fill="#ffb703"/><circle cx="540" cy="560" r="190" fill="#fb8500"/>'
            f'<rect y="1080" width="1080" height="840" fill="#e9c46a"/>{houses}{cact}'
            + f'<circle cx="{(t * 260) % 1400 - 160:.0f}" cy="1640" r="60" fill="none" stroke="#9c6644" stroke-width="12" '
              f'stroke-dasharray="20 14"/>')


def s0(t, a, W, D):  # hook: glowing western book
    k = ease((t - wt(W, "secreto", D * 0.4)) / 0.5)
    return (book(540, 1100 + 14 * math.sin(t * 3), 0.9 + 0.1 * k, t=t, glow=k)
            + badge(540, 1560, ease((t - wt(W, "Red", D * 0.6)) / 0.4), "¿UN LIBRO DE RED DEAD?", fs=56, rot=-4)
            + person(900, 1880, 0.36, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # marina in Key Lento
    k = ease((t - wt(W, "puerto", D * 0.4)) / 0.5)
    return (marina(t)
            + book(460, 890, 0.16 * k, t=t, glow=k)
            + badge(540, 1440, ease((t - wt(W, "jugadores", D * 0.1)) / 0.4), "LO HALLARON LOS JUGADORES",
                    fill="#fff", fs=46, rot=2)
            + badge(540, 470, ease((t - wt(W, "Ki", D * 0.6)) / 0.4), "KEY LENTO, LEONIDA", fill=PINK, ink="#fff",
                    fs=58, rot=-3)
            + person(880, 1860, 0.4, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def s2(t, a, W, D):  # the book opens: Flaco Hernández
    k = ease((t - wt(W, "páginas", D * 0.4)) / 0.5)
    f = ease((t - wt(W, "Flaco", D * 0.5)) / 0.4)
    return (book(540, 1000, 1.25, open_=k, t=t, page="FLACO HERNÁNDEZ" if f > 0.5 else "")
            + badge(540, 500, ease((t - wt(W, "novela", D * 0.1)) / 0.4), "NOVELA DEL OESTE", fill="#fff", fs=56,
                    rot=-2)
            + badge(540, 1560, ease((t - wt(W, "Redémpshon", D * 0.8)) / 0.4), "PERSONAJE DE RED DEAD 2",
                    fill=GOLD, fs=52, rot=3)
            + person(540, 1900, 0.3, face="shock" if f > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # Red Dead places
    b = ease((t - wt(W, "Blacuóter", D * 0.5)) / 0.4)
    m = ease((t - wt(W, "Armadíyo", D * 0.8)) / 0.4)
    return (western(t)
            + badge(540, 300, ease((t - wt(W, "sitios", D * 0.1)) / 0.4), "SITIOS DE RED DEAD", fill="#fff", fs=56)
            + badge(330, 820, b, "BLACKWATER", fill=PINK, ink="#fff", fs=60, rot=-5)
            + badge(740, 960, m, "ARMADILLO", fill=CYAN, fs=60, rot=4)
            + book(540, 1480, 0.45, open_=1.0, t=t)
            + car(1300 - 1700 * ((t * 0.22) % 1), 1820, 0.45, color=LIME, flip=True, wheel_rot=t * 600))


def s4(t, a, W, D):  # Rockstar silent, same world?
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "mundo", D * 0.8)) / 0.4)
    globe = (f'<g transform="translate(540,1000) rotate({t * 20:.0f})">'
             f'<circle r="260" fill="#0096c7" stroke="#111" stroke-width="10"/>'
             f'<path d="M-200 -80 Q-120 -180 -20 -120 Q40 -60 -40 0 Q-140 40 -200 -80 Z" fill="#e9c46a"/>'
             f'<path d="M40 60 Q140 20 200 100 Q160 200 60 180 Z" fill="#80b918"/></g>')
    return (globe
            + book(260, 1250, 0.3, t=t)
            + car(820, 1300, 0.45, color=PINK, wheel_rot=-t * 300)
            + badge(540, 520, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=44, rot=-2)
            + badge(540, 1520, p, "¿EL MISMO MUNDO?", fill=PINK, ink="#fff", fs=58, rot=3)
            + person(540, 1900, 0.3, face="smile", mouth=a if a > 0.05 else None, **GIRL))


def s5(t, a, W, D):  # CTA, loops back to the hook image (the book)
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=CYAN, wheel_rot=-t * 600)
            + book(820, 1180 + 10 * math.sin(t * 3), 0.42, t=t, glow=1.0)
            + badge(540, 700, 1.0, "¿MISMO UNIVERSO?", fs=60, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(540, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(27), fn=s0, big="#27", h="Un libro con secreto", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#a2d2ff"/>', fn=s1, h="Un puerto de Key Lento",
         sub="Leonida Keys"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s2, h="Flaco Hernández",
         sub="Personaje de Red Dead Redemption 2"),
    dict(bg='<rect width="1080" height="1920" fill="#ffb703"/>', fn=s3, h="Blackwater y Armadillo",
         sub="Sitios de Red Dead"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?",
         sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Mismo universo?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 esconde un libro que lo conecta con Red Dead",
    thumb="#27 ¿MISMO MUNDO?",
    description="GTA 6 esconde una novela del oeste en un puerto deportivo de Key Lento (Leonida) donde sale Flaco "
                "Hernández, personaje de Red Dead Redemption 2, y sitios como Blackwater y Armadillo. Lo encontraron "
                "los jugadores de Grand Theft Auto VI; Rockstar Games no lo ha confirmado. Lo cuentan Kotaku y Vandal. "
                "Easter egg #27 de la serie. Sin spoilers de la historia. Arte propio, sin capturas ni personajes del "
                "juego.\n"
                "#shorts #gta6 #reddeadredemption2 #eastereggs #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Red Dead", "Flaco Hernández", "Red Dead Redemption 2",
          "GTA 6 mismo universo Red Dead", "easter eggs GTA 6", "Key Lento", "Leonida"],
    made_for_kids=False,
    pinned="¿GTA 6 y Red Dead pasan en el mismo universo o es solo un guiño? Te leo. Esta noche, el #28: un coche de "
           "película escondido en Vice City.",
    related="Easter egg #26: la caseta-mansión de Red Dead en Capri (0026-caseta-red-dead), misma conexión con Red Dead",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0026", "consultado 2026-12-20"),
    ("En el juego publicado, en la oficina de un puerto deportivo de Key Lento (Brian's Marina) hay una novela del "
     "oeste que se puede leer y en la que sale Flaco Hernández, personaje de Red Dead Redemption 2",
     "Kotaku (kotaku.com/gta-6-includes-compelling-evidence-that-its-set-in-the-same-universe-as-red-dead-redemption-"
     "2000758912); Vandal (vandal.elespanol.com/noticia/2026333006/, 'Cabo Lento'); también Insider Gaming BR, BroBible",
     "consultado 2026-12-20 por resúmenes de búsqueda (kotaku.com y vandal.elespanol.com no accesibles desde la sesión)"),
    ("El libro nombra sitios de Red Dead: Blackwater, Armadillo (y New Austin)",
     "Vandal (resumen: 'New Austin, Armadillo o Blackwater'); Kotaku/BroBible (resumen)", "consultado 2026-12-20"),
    ("Lo encontraron los jugadores; Rockstar no confirma el universo compartido",
     "ningún comunicado de Rockstar en las búsquedas; la prensa lo presenta como prueba/lectura", "consultado 2026-12-20"),
    ("NO usados: título del libro y autor, lo que le pasa a Flaco (muerte), Arthur Morgan, Brian Heder, matrículas de "
     "New Austin; ubicación alternativa Jacob's Tavern (Millport) del wiki de GTA",
     "guías / wiki (difieren o son violentos)", "descartado"),
]
