"""EASTER EGG #10 — El cartel de la puerta de una tienda en el primer tráiler de GTA 6 (05-12-2023): "We will no
longer accept cash stored in underwear" ("Ya no aceptaremos dinero guardado en la ropa interior"), junto a otro
cartel "Petty Forever" (guiño a Tom Petty, cuya canción "Love Is a Long Road" suena en el tráiler). Lo vieron los
fans pausando el tráiler y lo recogió la prensa (Kotaku, VGC). Rockstar no lo ha comentado: se dice en voz.

Own art only: a generic shop door with our own hand-drawn signs (texts re-written by us, no logos, no store name),
a generic phone with a pause icon, a magnifying glass, a generic wallet/underwear gag drawn as a cartoon. The
narrators are the channel's generic hosts (same as 0007-0009); no game character is drawn. The trailer scene
(an armed robbery) is NOT recreated: only the door and its sign. No screenshots, no real people.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Peti Fórever" / "Tom Peti" = Petty Forever / Tom Petty.
    # En pantalla y META, bien escrito.
    "¡En el primer tráiler de Ge te a seis hay un cartel que casi nadie llegó a leer!",
    "Está en la puerta de una tienda, casi al final, y sale menos de un segundo.",
    "Dice: «Ya no aceptaremos dinero guardado en la ropa interior». Sí, tal cual.",
    "Lo cazaron los fans pausando el tráiler, y la prensa de videojuegos lo recogió después.",
    "Al lado hay otro cartel, «Peti Fórever», un guiño a Tom Peti, que suena en el tráiler.",
    "Rockstar no lo ha explicado. ¿Qué cartel raro has visto tú? ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def sign(x, y, s, lines, rot=0.0, fill="#fff8e1", ink="#111", w=520, h=300):
    """Generic paper sign taped to a door, our own text."""
    if s <= 0:
        return ""
    fs = 46 if len(lines) > 2 else 58
    y0 = -h / 2 + 30 + fs
    txt = "".join(f'<text y="{y0 + i * (fs + 14):.0f}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{ln}</text>'
                  for i, ln in enumerate(lines))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})">'
            f'<rect x="{-w / 2 + 10}" y="{-h / 2 + 12}" width="{w}" height="{h}" fill="rgba(0,0,0,.25)"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{fill}"/>'
            f'<rect x="-60" y="{-h / 2 - 18}" width="120" height="36" fill="#f1faee" opacity=".7" transform="rotate(-4)"/>'
            f'{txt}</g>')


def door(x, y, s, signs=""):
    """Generic glass shop door with a metal frame and a push bar."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="-640" width="840" height="1280" rx="16" fill="#495057"/>'
            f'<rect x="-370" y="-590" width="740" height="1180" fill="#a8dadc" opacity=".55"/>'
            f'<path d="M-370 -590 L-150 -590 L-370 -200 Z" fill="#fff" opacity=".18"/>'
            f'<rect x="-300" y="80" width="600" height="40" rx="20" fill="#adb5bd"/>'
            f'<text y="-500" {FONT} font-size="64" text-anchor="middle" fill="{RED}">ABIERTO 24 H</text>'
            f'{signs}</g>')


def underwear(x, y, s, t=0.0):
    """Cartoon boxer shorts with a banknote peeking out (gag)."""
    if s <= 0:
        return ""
    wob = 6 * math.sin(t * 6)
    return (f'<g transform="translate({x},{y}) rotate({wob:.1f}) scale({s:.2f})">'
            f'<rect x="-95" y="-120" width="190" height="80" rx="10" fill="{GREEN}" stroke="#1b4332" stroke-width="6"/>'
            f'<text y="-66" {FONT} font-size="48" text-anchor="middle" fill="#1b4332">$</text>'
            f'<path d="M-160 -60 L160 -60 L180 120 L20 120 L0 30 L-20 120 L-180 120 Z" fill="{PINK}" stroke="#111" stroke-width="10"/>'
            f'<rect x="-160" y="-60" width="320" height="34" fill="#fff" stroke="#111" stroke-width="8"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{GOLD}"/>' for cx, cy in ((-100, 30), (90, 10), (110, 80), (-120, 95)))
            + '</g>')


def nope(x, y, s):
    """Big red 'not allowed' ring."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<circle r="230" fill="none" stroke="{RED}" stroke-width="36"/>'
            f'<line x1="-160" y1="-160" x2="160" y2="160" stroke="{RED}" stroke-width="36"/></g>')


def phone(x, y, s, inner="", label=""):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-200" y="-360" width="400" height="720" rx="50" fill="#111" stroke="{CYAN}" stroke-width="10"/>'
            f'<rect x="-170" y="-310" width="340" height="560" rx="20" fill="#0b2545"/>{inner}'
            f'<text y="320" {FONT} font-size="48" text-anchor="middle" fill="{PINK}">{label}</text></g>')


def lens(x, y, s):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="90" y="90" width="60" height="230" rx="24" fill="#6c3b1e" transform="rotate(-45 120 120)"/>'
            f'<circle r="150" fill="rgba(255,255,255,.18)" stroke="{GOLD}" stroke-width="24"/></g>')


def s0(t, a, W, D):  # hook: hosts on the neon street, a sign flies in and spins, "?" pops
    k = ease((t - wt(W, "cartel", D * 0.45)) / 0.5)
    return (sign(540, 1080, 1.2 * k, ["¿QUÉ PONE", "AQUÍ?"], rot=-8 + 360 * (1 - k))
            + person(250, 1720, 0.42, face="shock" if k > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1720, 0.42, flip=True, face="smile", **GIRL))


def s1(t, a, W, D):  # the shop door, a sign flashes for a split second
    z = ease(t / 0.6)
    flash = 1 if wt(W, "segundo", D * 0.7) <= t < wt(W, "segundo", D * 0.7) + 0.6 else 0
    s = sign(0, -200, 0.9, ["· · · · ·", "· · · ·"]) if flash else ""
    return (door(540, 1120, 0.6 + 0.15 * z, s)
            + person(880, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s2(t, a, W, D):  # the sign read out, zoomed; underwear gag + "nope" ring
    k = ease(t / 0.5)
    u = ease((t - wt(W, "ropa", D * 0.6)) / 0.4)
    return (sign(540, 900, 1.1 * k, ["YA NO ACEPTAREMOS", "DINERO GUARDADO", "EN LA ROPA INTERIOR"],
                 rot=-3, w=820, h=330)
            + underwear(540, 1420, 0.9 * u, t) + nope(540, 1420, 0.85 * ease((t - wt(W, "tal", D * 0.85)) / 0.3))
            + person(200, 1760, 0.36, face="joy", mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # fans: phone with pause icon, magnifying glass sweeps over a tiny sign
    k = ease(t / 0.4)
    p = ease((t - wt(W, "pausando", D * 0.35)) / 0.3)
    inner = (sign(0, -40, 0.35, ["YA NO...", "ROPA INTERIOR"])
             + (f'<g opacity="{p:.2f}"><rect x="-60" y="120" width="40" height="110" fill="#fff"/>'
                f'<rect x="20" y="120" width="40" height="110" fill="#fff"/></g>'))
    lx = 470 + 90 * math.sin(t * 2.2)
    press = ease((t - wt(W, "prensa", D * 0.65)) / 0.4)
    news = (f'<g transform="translate(860,820) rotate(6) scale({press:.2f})"><rect x="-150" y="-110" width="300" height="220" fill="#f8f9fa"/>'
            f'<rect x="-120" y="-80" width="240" height="30" fill="#111"/>'
            + "".join(f'<rect x="-120" y="{-30 + i * 34}" width="{240 - 40 * (i % 2)}" height="14" fill="#adb5bd"/>' for i in range(4))
            + '</g>') if press > 0 else ""
    return (phone(470, 1060, 1.0 * k, inner, "PAUSA" if p > 0.5 else "") + lens(lx, 1020, 0.9 * p) + news
            + person(860, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # the second sign + music notes
    k = ease(t / 0.4)
    m = ease((t - wt(W, "Tom", D * 0.6)) / 0.4)
    notes = "".join(f'<text x="{x + 30 * math.sin(t * 3 + i)}" y="{y - 160 * ((t * 0.5 + i * 0.25) % 1):.0f}" '
                    f'font-size="90" fill="{CYAN}" opacity="{m * (1 - (t * 0.5 + i * 0.25) % 1):.2f}">♪</text>'
                    for i, (x, y) in enumerate(((180, 1300), (820, 1250), (300, 1150), (880, 1420))))
    signs = (sign(-170, -180, 0.62, ["YA NO...", "ROPA INTERIOR"], rot=-3)
             + sign(200, -150, 0.62 * k, ["PETTY", "FOREVER"], rot=5, fill="#ffe5ec"))
    return (door(540, 1120, 0.7, signs) + notes
            + person(220, 1760, 0.38, mouth=a if a > 0.05 else None, **GUY))


def s5(t, a, W, D):  # beach CTA: car drives by, hosts wave, "?" sign
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + sign(540, 1180, 0.8, ["¿Y TÚ QUÉ", "HAS VISTO?"], rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(31), fn=s0, big="🪧", h="El cartel escondido", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#22223b"/>', fn=s1, h="Menos de un segundo", sub="Primer tráiler (2023)"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s2, h="¿En serio?", sub="Sí, eso pone"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s3, h="Lo vieron los fans", sub="Pausando el tráiler"),
    dict(bg='<rect width="1080" height="1920" fill="#2b0a3d"/>', fn=s4, h="Y al lado…", sub="Guiño a Tom Petty"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué cartel has visto?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="El cartel más absurdo del tráiler de GTA 6 #shorts",
    thumb="¿QUÉ PONE AHÍ?",
    description="En el primer tráiler de Grand Theft Auto VI (diciembre de 2023), en la puerta de una tienda, hay un "
                "cartel que pasa en menos de un segundo: \"We will no longer accept cash stored in underwear\" "
                "(\"Ya no aceptaremos dinero guardado en la ropa interior\"). Al lado hay otro, \"Petty Forever\", "
                "un guiño a Tom Petty, cuya canción suena en el tráiler. Lo encontraron los fans pausando el vídeo y "
                "lo recogió la prensa de videojuegos (Kotaku, VGC). Rockstar Games no lo ha comentado. "
                "¿Qué otro cartel raro has visto tú? Arte propio, sin capturas ni personajes del juego. "
                "#gta6 #gtavi #eastereggs #leonida #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "easter eggs GTA 6", "GTA 6 cartel", "GTA 6 tráiler",
          "secretos GTA 6", "detalles GTA 6", "Tom Petty GTA 6", "Leonida", "Vice City", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("Primer tráiler de GTA 6 (05-12-2023): en la puerta de una tienda (licorería 'Uncle Jacks' según VGC) hay un "
     "cartel que dice 'We will no longer accept cash stored in underwear'",
     "Kotaku, 'GTA 6 trailer jokes' (kotaku.com/grand-theft-auto-gta-6-vi-trailer-jokes-florida-1851074373/6, "
     "diapositiva 'Store will no longer accept cash stored in underwear') y VGC, 'GTA 6 trailer easter eggs: here's "
     "everything we've found so far' (videogameschronicle.com/features/gta-6-trailer-easter-eggs-heres-everything-"
     "weve-found-so-far). También Push Square y The Tab",
     "consultado 2026-12-06 por resúmenes de búsqueda (kotaku/VGC/Push Square no accesibles desde la red del estudio)"),
    ("Junto a él hay un cartel 'Petty Forever', guiño a Tom Petty, cuya canción ('Love Is a Long Road') suena en el "
     "tráiler",
     "Kotaku (misma pieza)", "consultado 2026-12-06 por resumen de búsqueda"),
    ("Lo detectaron fans y prensa revisando el tráiler; Rockstar no lo ha comentado",
     "Kotaku, VGC, Push Square, The Tab", "consultado 2026-12-06"),
    ("NO usados: que el mismo cartel aparezca en GTA Trilogy Definitive Edition tras su parche de noviembre de 2024 "
     "(solo Sportskeeda/Dexerto citando GTAForums, sin segunda fuente seria verificada); la cerveza 'Pindayho' "
     "(alcohol, público adolescente); el contexto de la escena (atraco: no se recrea violencia); estado de "
     "lanzamiento del juego",
     "prensa", "descartado"),
]
