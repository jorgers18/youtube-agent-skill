"""EASTER EGG #14 — Los fans marcaron los teléfonos del tráiler 2 de GTA 6 en el móvil de GTA V.

Tráiler 2 (06-05-2025): en carteles y anuncios salen varios números de teléfono con prefijo de Miami (305 / 786) y el
555 de los números de ficción. Los fans los marcaron en el móvil del propio GTA V. El del cartel de "Watkins Auto
Parts" dio un sonido largo y distorsionado, como un módem antiguo de internet; otros, una melodía rara, un mensaje
automático de "no hay nadie" o colgaban. Prensa: Comicbook, VidaExtra (también Kotaku, Tech Princess). Rockstar no lo ha
explicado: se dice en voz que lo hicieron los fans y que puede ser pista o casualidad.

Own art only: a generic roadside billboard with an invented "TALLER" ad and a fictional 555 number, a generic
smartphone we draw with a keypad, sound waves, an old beige modem drawn by us. Narrators: the channel's generic hosts
(0007-0013). No game character, logo, real phone UI or screenshot; no real people. Numbers shown are 555 fictional.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Ge te a cinco" = GTA V; "Vais Síti" = Vice City; "Rocstar" = Rockstar.
    "¡Los fans de Ge te a seis llamaron a los teléfonos del tráiler... y pasó algo muy raro!",
    "En el segundo tráiler salen carteles y anuncios con números de teléfono de Vais Síti.",
    "Los fans los apuntaron y los marcaron en el móvil de Ge te a cinco, el juego anterior.",
    "El número del cartel de un taller sonó como un módem antiguo. Otros daban una melodía o colgaban.",
    "Rocstar no ha explicado nada: puede ser una pista escondida o pura casualidad.",
    "¿Tú qué crees que esconden? Cuéntamelo en comentarios. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN, SAND = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653", "#e9c46a"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
NUM = "305-555-0000"  # invented fictional 555 number (not the one in the trailer)


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def phone(x, y, s, rot=0.0, typed="", ring=0.0, t=0.0):
    """Generic smartphone drawn by us (no real or game UI)."""
    if s <= 0:
        return ""
    keys = "".join(f'<circle cx="{-110 + (i % 3) * 110}" cy="{-40 + (i // 3) * 105}" r="42" fill="#343a40"/>'
                   f'<text x="{-110 + (i % 3) * 110}" y="{-25 + (i // 3) * 105}" {FONT} font-size="40" text-anchor="middle" '
                   f'fill="#fff">{"123456789*0#"[i]}</text>' for i in range(12))
    call = (f'<circle cx="0" cy="390" r="48" fill="{GREEN}"/>'
            f'<path d="M-20 375 q10 -12 20 0 l-6 8 q8 14 22 22 l8 -6 q12 10 0 20 q-40 6 -50 -40 Z" fill="#fff"/>')
    rings = "".join(f'<circle r="{260 + i * 70 + 40 * ((t * 1.5) % 1):.0f}" fill="none" stroke="{CYAN}" stroke-width="8" '
                    f'opacity="{ring * (0.7 - i * 0.2):.2f}"/>' for i in range(3)) if ring > 0 else ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">{rings}'
            f'<rect x="-200" y="-400" width="400" height="800" rx="50" fill="#111" stroke="#adb5bd" stroke-width="10"/>'
            f'<rect x="-175" y="-360" width="350" height="720" rx="30" fill="#212529"/>'
            f'<text y="-200" {FONT} font-size="44" text-anchor="middle" fill="{CYAN}">{typed}</text>'
            f'{keys}{call}</g>')


def billboard(x, y, s, num=0.0):
    """Generic roadside billboard with an invented garage ad; the phone number highlights."""
    if s <= 0:
        return ""
    hl = (f'<rect x="-330" y="70" width="660" height="110" rx="20" fill="none" stroke="{GOLD}" stroke-width="12" '
          f'opacity="{num:.2f}"/>') if num > 0 else ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-30" y="250" width="60" height="500" fill="#495057"/>'
            f'<rect x="-420" y="-250" width="840" height="500" rx="16" fill="#f8f9fa" stroke="#111" stroke-width="12"/>'
            f'<rect x="-420" y="-250" width="840" height="150" rx="16" fill="{RED}"/>'
            f'<text y="-150" {FONT} font-size="90" text-anchor="middle" fill="#fff">TALLER</text>'
            f'<g transform="translate(-230,-10)"><circle r="70" fill="none" stroke="#111" stroke-width="22"/>'
            f'<circle r="24" fill="#111"/></g>'
            f'<text x="60" y="10" {FONT} font-size="58" text-anchor="middle" fill="#111">PIEZAS</text>'
            f'<text y="145" {FONT} font-size="72" text-anchor="middle" fill="#111">{NUM}</text>{hl}</g>')


def modem(x, y, s, t=0.0):
    """Old beige modem with blinking lights (our own drawing)."""
    if s <= 0:
        return ""
    leds = "".join(f'<circle cx="{-150 + i * 60}" cy="-10" r="14" fill="{GREEN}" '
                   f'opacity="{0.3 + 0.7 * (math.sin(t * 9 + i * 1.7) > 0):.2f}"/>' for i in range(6))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-260 60 L-220 -60 L220 -60 L260 60 Z" fill="#e9d8a6" stroke="#6c584c" stroke-width="10"/>'
            f'<rect x="-260" y="60" width="520" height="40" fill="#d4c29a" stroke="#6c584c" stroke-width="10"/>{leds}</g>')


def waves(x, y, k, t, col=PINK):
    if k <= 0:
        return ""
    pts = " ".join(f"{x - 420 + i * 12},{y + 90 * math.sin(i * 0.55 + t * 14) * math.sin(i * 0.11) * k:.0f}" for i in range(71))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="12" stroke-linejoin="round"/>'


def s0(t, a, W, D):  # hook: neon street, hosts, phone rings, "¿QUIÉN CONTESTA?"
    k = ease((t - wt(W, "llamaron", D * 0.3)) / 0.4)
    q = ease((t - wt(W, "raro", D * 0.8)) / 0.3)
    return (phone(540, 960, 0.7 * k, rot=6 * math.sin(t * 20) * (k > 0.9), typed="LLAMANDO...", ring=k, t=t)
            + badge(540, 1380, q, "¿QUIÉN CONTESTA?", fill=RED, ink="#fff", rot=-5, fs=64)
            + person(250, 1720, 0.42, face="shock" if q > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1720, 0.42, flip=True, face="smile", **GIRL))


def s1(t, a, W, D):  # roadside: billboard, car passes, number highlights
    k = ease(t / 0.5)
    n = ease((t - wt(W, "números", D * 0.6)) / 0.35)
    return (f'<rect x="0" y="1500" width="1080" height="420" fill="#343a40"/>'
            f'<rect x="0" y="1690" width="1080" height="16" fill="{GOLD}" opacity=".7"/>'
            + billboard(540, 900, 1.0 * k, num=n)
            + car(-300 + 1700 * ((t * 0.3) % 1), 1760, 0.5, color=CYAN, wheel_rot=-t * 600)
            + badge(540, 1400, n, "PREFIJO DE MIAMI", fill=CYAN, fs=58, rot=-3)
            + person(150, 1860, 0.24, mouth=a if a > 0.05 else None, **GUY))


def s2(t, a, W, D):  # host holds generic phone, number typed digit by digit
    k = ease(t / 0.4)
    st = wt(W, "marcaron", D * 0.45)
    n = max(0, min(len(NUM), int((t - st) * 9))) if t > st else 0
    g = ease((t - wt(W, "anterior", D * 0.8)) / 0.3)
    return (phone(560, 980, 0.8 * k, typed=NUM[:n])
            + badge(540, 1420, g, "EN EL MÓVIL DE GTA V", fill=GOLD, fs=54, rot=3)
            + person(220, 1820, 0.34, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (200, -60)), **GIRL))


def s3(t, a, W, D):  # modem screech: old modem, distorted wave, then melody notes / hang-up
    k = ease(t / 0.4)
    m = ease((t - wt(W, "módem", D * 0.35)) / 0.3)
    o = ease((t - wt(W, "melodía", D * 0.7)) / 0.3)
    notes = "".join(f'<text x="{250 + i * 200}" y="{1250 - 40 * math.sin(t * 6 + i)}" {FONT} font-size="110" fill="{GOLD}" '
                    f'opacity="{o:.2f}">♪</text>' for i in range(3)) if o > 0 else ""
    return (modem(540, 640, 1.3 * k, t=t)
            + waves(540, 900, m, t)
            + badge(540, 1060, m, "¡BIIIIIIP KSSSHHH!", fill=PINK, ink="#fff", fs=60, rot=-4)
            + notes
            + badge(540, 1430, o, "MELODÍA... O CUELGA", fill="#fff", fs=52, rot=2)
            + person(870, 1830, 0.3, flip=True, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GUY))


def s4(t, a, W, D):  # pista o casualidad: split question
    k = ease(t / 0.4)
    q = ease((t - wt(W, "pista", D * 0.45)) / 0.35)
    c = ease((t - wt(W, "casualidad", D * 0.8)) / 0.35)
    return (badge(540, 660, k, "ROCKSTAR NO LO EXPLICA", fill="#fff", fs=48, rot=-2)
            + f'<text x="290" y="1050" {FONT} font-size="260" text-anchor="middle" fill="{CYAN}" opacity="{q:.2f}">?</text>'
            + f'<text x="790" y="1050" {FONT} font-size="260" text-anchor="middle" fill="{PINK}" opacity="{c:.2f}">?</text>'
            + badge(290, 1200, q, "¿PISTA?", fill=CYAN, fs=60, rot=-4)
            + badge(790, 1200, c, "¿CASUALIDAD?", fill=PINK, ink="#fff", fs=56, rot=4)
            + person(220, 1820, 0.3, face="smile", mouth=a if a > 0.05 else None, **GUY)
            + person(860, 1820, 0.3, flip=True, face="smile", **GIRL))


def s5(t, a, W, D):  # beach CTA: car drives by, hosts wave
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿QUÉ ESCONDEN?", rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(44), fn=s0, big="📞", h="Llamaron al tráiler", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s1, h="Teléfonos en carteles", sub="Segundo tráiler (2025)"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s2, h="Los fans marcaron", sub="Desde GTA V"),
    dict(bg='<rect width="1080" height="1920" fill="#22223b"/>', fn=s3, h="Sonido de módem", sub="Lo probaron los fans"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="¿Pista o casualidad?", sub="Sin confirmar"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Tú qué crees?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="Los fans llamaron a los teléfonos del tráiler de GTA 6 #shorts",
    thumb="¿QUIÉN CONTESTA?",
    description="En el segundo tráiler de Grand Theft Auto VI (mayo de 2025) aparecen carteles y anuncios con números "
                "de teléfono con prefijo de Miami (Vice City) y el 555 de los números de ficción. Los fans los apuntaron "
                "y los marcaron en el móvil de GTA V: el del cartel de un taller sonó como un módem antiguo y otros "
                "daban una melodía, un mensaje automático o colgaban. Lo cuentan medios como Comicbook y VidaExtra. "
                "Rockstar Games no ha explicado nada: ¿pista escondida o casualidad? Arte propio, sin capturas ni "
                "personajes del juego. #gta6 #gtavi #gta5 #eastereggs #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 teléfonos", "GTA 6 tráiler 2", "GTA 5 números",
          "easter eggs GTA 6", "secretos GTA 6", "Vice City", "GTA 6 curiosidades", "GTA 6 misterio"],
    made_for_kids=False,
)

facts = [
    ("Tráiler 2 de GTA 6 (Rockstar, 06-05-2025): carteles y anuncios con números de teléfono con prefijos 305/786 (Miami) "
     "y 555; los fans los marcaron en el móvil de GTA V",
     "Comicbook, 'GTA 6 trailer secret phone numbers GTA 5' (comicbook.com/gaming/news/gta-6-trailer-secret-phone-numbers-"
     "gta-5); VidaExtra, 'Los fans de GTA 6 están llamando en GTA V a los números que aparecen en el segundo tráiler...' "
     "(vidaextra.com/accion/fans-gta-6-estan-llamando-gta-v-a-numeros-que-aparecen-segundo-trailer-respuesta-evidente)",
     "consultado 2026-12-08 por resúmenes de búsqueda (webs no leídas directamente)"),
    ("El número del cartel de 'Watkins Auto Parts' (305-555-0128) da un sonido largo y distorsionado tipo módem de "
     "conexión telefónica; otros: melodía rara, mensaje automático 'no hay nadie' o cuelga al instante",
     "Comicbook; Tech Princess (techprincess.it/gta-6-numeri-nascosti); Kotaku (resumen de búsqueda)",
     "consultado 2026-12-08; los medios no coinciden en cuántos números 'funcionan'"),
    ("Rockstar no lo ha explicado ni confirmado; puede ser comportamiento genérico de GTA V",
     "Comicbook ('the true meaning... remains a mystery')", "consultado 2026-12-08"),
    ("NO usados: el número exacto en pantalla (se muestra uno inventado 305-555-0000), la teoría del concesionario "
     "'27 Auto Sales', la teoría de IShowSpeed y 'Watkins', cualquier filtración", "prensa", "descartado"),
]
