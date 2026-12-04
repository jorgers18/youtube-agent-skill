"""OFICIAL #5 — El récord del segundo tráiler de GTA 6: según Rockstar (a The Hollywood Reporter), 475 millones de
vistas en todas las plataformas en 24 horas tras su estreno el 6-5-2025; "el mayor lanzamiento de un vídeo de la
historia", por delante del tráiler de Deadpool & Wolverine (365 M). El primer tráiler: 93 M en 24 h solo en YouTube
(dato de YouTube).

Own art only: neon city, beach, generic people, generic phone/tablet/laptop/TV screens with a play triangle, a
calendar page, a 24-hour clock, a podium and bars. No logos (no YouTube/Instagram/X marks), no footage, no game
or film characters.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6, "Yutub" = YouTube, "Dedpul" = Deadpool. En pantalla y META, bien escrito.
    "¡Cuatrocientos setenta y cinco millones de vistas en un solo día! Es el récord de Ge te a seis.",
    "Lo contó Rockstar: es lo que sumó el segundo tráiler, estrenado el seis de mayo de dos mil veinticinco.",
    "Y no solo en Yutub: son las vistas de todas las plataformas en sus primeras veinticuatro horas.",
    "Rockstar lo llamó el mayor estreno de un vídeo de la historia, por delante de Dedpul y Lobezno.",
    "Para comparar: según Yutub, el primer tráiler había sumado noventa y tres millones en su primer día.",
    "¿Cuántas veces viste tú el segundo tráiler? Cuéntamelo. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="light", hair="short", haircol="#3b2314", shirt="#ffd60a", pants="#1d3557", cap="#e63946")
GIRL = dict(skin="tan", hair="curly", haircol="#2b1408", shirt="#ff4fd8", pants="#14213d", glasses=True)
PINK, CYAN, GOLD, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def play(x=0, y=0, s=1.0, col="#fff"):
    return f'<g transform="translate({x},{y}) scale({s:.2f})"><circle r="90" fill="{RED}"/><path d="M-30 -50 L55 0 L-30 50 Z" fill="{col}"/></g>'


def screen(x, y, w, h, s=1.0, glow=0.0, stand=False):
    """Generic screen (phone, tablet, laptop or TV, by proportions) with a play button. No brand."""
    base = (f'<rect x="{-w * 0.35}" y="{h / 2}" width="{w * 0.7}" height="24" rx="10" fill="#333"/>' if stand else "")
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="24" fill="#111" stroke="{CYAN}" stroke-width="10"/>'
            f'<rect x="{-w / 2 + 18}" y="{-h / 2 + 18}" width="{w - 36}" height="{h - 36}" rx="10" fill="#1a0533"/>'
            f'<rect x="{-w / 2 + 18}" y="{-h / 2 + 18}" width="{w - 36}" height="{h - 36}" rx="10" fill="{PINK}" opacity="{0.3 * glow:.2f}"/>'
            f'{play(0, 0, min(w, h) / 320)}{base}</g>')


def counter(x, y, txt, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-340" y="-120" width="680" height="220" rx="40" fill="#14002b" stroke="{CYAN}" stroke-width="12"/>'
            f'<text y="60" {FONT} font-size="150" text-anchor="middle" fill="{GOLD}">{txt}</text></g>')


def s0(t, a, W, D):  # a big screen glows and the counter climbs to 475 M on "cinco"
    tc = wt(W, "cinco", D * 0.45)
    v = min(475, 475 * t / max(0.5, tc))
    pulse = 1.0 + (0.05 * math.sin(t * 10) if v >= 475 else 0)
    return (screen(540, 1060, 640, 380, 1.0, glow=0.5 + 0.5 * math.sin(t * 4), stand=True)
            + counter(540, 1460, f"{v:.0f} M", pulse)
            + person(250, 1660, 0.5, face="joy" if t >= tc else "smile", pose="celebrate" if t >= tc else "stand",
                     mouth=a if a > 0.05 else None, **GUY)
            + person(840, 1660, 0.5, flip=True, face="joy" if t >= tc else "smile", **GIRL))


def s1(t, a, W, D):  # a calendar page "6 MAY 2025" flips in next to a "2" badge
    k = ease((t - wt(W, "seis", D * 0.45)) / 0.35)
    b = ease((t - wt(W, "segundo", D * 0.25)) / 0.4)
    badge = (f'<g transform="translate(300,1060) scale({b:.2f})"><circle r="170" fill="{PINK}" stroke="#fff" stroke-width="12"/>'
             f'<text y="25" {FONT} font-size="52" text-anchor="middle" fill="#fff">TRÁILER</text>'
             f'<text y="130" {FONT} font-size="120" text-anchor="middle" fill="{GOLD}">2</text></g>') if b > 0 else ""
    cal = (f'<g transform="translate(760,1080) rotate(-6) scale({0.4 + 0.6 * k:.2f})" opacity="{k:.2f}">'
           f'<rect x="-190" y="-190" width="380" height="380" rx="30" fill="#fff" stroke="{CYAN}" stroke-width="10"/>'
           f'<rect x="-190" y="-190" width="380" height="100" rx="30" fill="{RED}"/>'
           f'<text y="-118" {FONT} font-size="64" text-anchor="middle" fill="#fff">MAY</text>'
           f'<text y="70" {FONT} font-size="190" text-anchor="middle" fill="#14002b">6</text>'
           f'<text y="160" {FONT} font-size="60" text-anchor="middle" fill="#14002b">2025</text></g>') if k > 0 else ""
    return badge + cal + person(540, 1680, 0.55, mouth=a if a > 0.05 else None, **GIRL)


def clock24(x, y, r, frac):
    ang = -math.pi / 2 + 2 * math.pi * frac
    large = 1 if frac > 0.5 else 0
    ex, ey = r * math.cos(ang), r * math.sin(ang)
    wedge = (f'<circle r="{r}" fill="{PINK}" opacity="0.8"/>' if frac >= 0.999 else
             f'<path d="M0 0 L0 {-r} A{r} {r} 0 {large} 1 {ex:.0f} {ey:.0f} Z" fill="{PINK}" opacity="0.8"/>' if frac > 0.01 else "")
    ticks = "".join(f'<line x1="0" y1="{-r + 10}" x2="0" y2="{-r + 36}" stroke="#fff" stroke-width="7" transform="rotate({i * 15})"/>' for i in range(24))
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="#14002b" stroke="{CYAN}" stroke-width="12"/>{wedge}{ticks}'
            f'<text y="30" {FONT} font-size="{r * 0.45:.0f}" text-anchor="middle" fill="#fff">24 h</text></g>')


def s2(t, a, W, D):  # four generic screens pop in one by one; a 24 h clock fills
    pops = [(200, 1420, 150, 260), (430, 1440, 260, 190), (700, 1430, 300, 200), (920, 1420, 150, 260)]
    out = ""
    for i, (x, y, w, h) in enumerate(pops):
        k = ease((t - 0.3 - i * D * 0.12) / 0.35)
        if k > 0:
            out += screen(x, y + 20 * math.sin(t * 4 + i), w, h, k, glow=0.6)
    frac = min(1.0, t / max(0.5, D * 0.85))
    return clock24(540, 1030, 200, frac) + out + person(540, 1760, 0.32, face="joy", mouth=a if a > 0.05 else None, **GUY)


def s3(t, a, W, D):  # podium: 1st "475 M" rises above 2nd "365 M"; a crown wobbles
    k1 = ease((t - wt(W, "mayor", D * 0.25)) / 0.5)
    k2 = ease((t - wt(W, "delante", D * 0.6)) / 0.5)
    first = (f'<g transform="translate(400,{1560 - 0 * k1:.0f})">'
             f'<rect x="-180" y="{-420 * k1:.0f}" width="360" height="{420 * k1:.0f}" rx="16" fill="{GOLD}" stroke="#fff" stroke-width="8"/>'
             f'<text y="{-420 * k1 + 110:.0f}" {FONT} font-size="90" text-anchor="middle" fill="#14002b" opacity="{k1:.2f}">475 M</text>'
             f'<text y="-40" {FONT} font-size="64" text-anchor="middle" fill="#14002b" opacity="{k1:.2f}">GTA VI</text>'
             f'<path d="M-90 {-420 * k1 - 30:.0f} l30 -90 l60 60 l0 -80 l0 80 l60 -60 l30 90 Z" fill="{PINK}" opacity="{k1:.2f}" '
             f'transform="rotate({6 * math.sin(t * 4):.1f} 0 {-420 * k1 - 60:.0f})"/></g>')
    second = (f'<g transform="translate(780,1560)">'
              f'<rect x="-150" y="{-320 * k2:.0f}" width="300" height="{320 * k2:.0f}" rx="16" fill="#9aa0b5" stroke="#fff" stroke-width="8"/>'
              f'<text y="{-320 * k2 + 95:.0f}" {FONT} font-size="74" text-anchor="middle" fill="#14002b" opacity="{k2:.2f}">365 M</text></g>') if k2 > 0 else ""
    return first + second + person(160, 1700, 0.4, mouth=a if a > 0.05 else None, **GIRL)


def s4(t, a, W, D):  # two bars: trailer 1 (93 M, YouTube) vs trailer 2 (475 M, all platforms)
    k1 = ease((t - wt(W, "primer", D * 0.4)) / 0.5)
    h2, h1 = 620, 620 * 93 / 475
    bar2 = (f'<g transform="translate(720,1600)"><rect x="-150" y="{-h2}" width="300" height="{h2}" rx="16" fill="{PINK}" stroke="#fff" stroke-width="8"/>'
            f'<text y="{-h2 - 30}" {FONT} font-size="80" text-anchor="middle" fill="{GOLD}" stroke="#14002b" stroke-width="8" paint-order="stroke">475 M</text>'
            f'<text y="80" {FONT} font-size="54" text-anchor="middle" fill="#fff">TRÁILER 2</text></g>')
    bar1 = (f'<g transform="translate(340,1600)"><rect x="-150" y="{-h1 * k1:.0f}" width="300" height="{h1 * k1:.0f}" rx="16" fill="{CYAN}" stroke="#fff" stroke-width="8"/>'
            f'<text y="{-h1 * k1 - 30:.0f}" {FONT} font-size="80" text-anchor="middle" fill="{GOLD}" stroke="#14002b" stroke-width="8" paint-order="stroke" opacity="{k1:.2f}">93 M</text>'
            f'<text y="80" {FONT} font-size="54" text-anchor="middle" fill="#fff">TRÁILER 1</text></g>')
    return bar1 + bar2 + person(940, 1760, 0.32, flip=True, face="shock" if k1 > 0.5 else "smile",
                                mouth=a if a > 0.05 else None, **GUY)


def s5(t, a, W, D):  # question + CTA on the beach; a car drives past
    sway = 6 * math.sin(t * 3)
    return (car(-300 + (1680 * ((t * 0.25) % 1)), 1830, 0.55, color=CYAN, wheel_rot=-t * 600)
            + screen(540, 1000, 520, 320, 1.0, glow=0.5 + 0.5 * math.sin(t * 3), stand=True)
            + person(320, 1560, 0.8, tilt=sway, hands=((-170, -60), (170, -60)), **GUY)
            + person(770, 1560, 0.8, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(21), fn=s0, big="475 M", h="Vistas en 24 horas", sub="El segundo tráiler de GTA 6"),
    dict(bg=bg_neon_city(22), fn=s1, h="6 de mayo de 2025", sub="Dato de Rockstar Games"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s2, h="Todas las plataformas", sub="No solo YouTube"),
    dict(bg=bg_neon_city(23), fn=s3, h="Mayor estreno de vídeo", sub="Según Rockstar · 2.º: Deadpool & Wolverine"),
    dict(bg=bg_beach_sunset(), fn=s4, h="Tráiler 1: 93 M", sub="Solo YouTube, primer día (dato de YouTube)"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Cuántas veces lo viste?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6: el tráiler con 475 millones de vistas en un día",
    thumb="¡475 MILLONES!",
    description="El segundo tráiler de Grand Theft Auto VI se estrenó el 6 de mayo de 2025 y, según Rockstar Games "
                "(declaraciones a The Hollywood Reporter), sumó más de 475 millones de visualizaciones en todas las "
                "plataformas en sus primeras 24 horas: para Rockstar, el mayor lanzamiento de un vídeo de la historia, por "
                "delante del tráiler de Deadpool & Wolverine (365 millones). El primer tráiler (diciembre de 2023) sumó unos "
                "93 millones solo en YouTube en su primer día, según YouTube. Solo información oficial. "
                "#gta6 #gtavi #trailer2 #leonida #rockstar",
    tags=["GTA 6", "GTA VI", "GTA 6 trailer 2", "tráiler 2 GTA 6", "récord GTA 6", "GTA 6 vistas", "Leonida", "Vice City"],
    made_for_kids=False,
)

facts = [
    ("El segundo tráiler de GTA VI se estrenó el 06-05-2025 y, según Rockstar, superó los 475 millones de visualizaciones "
     "en todas las plataformas en sus primeras 24 horas ('the biggest video launch of all time')",
     "Declaración de Rockstar a The Hollywood Reporter (hollywoodreporter.com/business/business-news/gta-6-trailer-2-views-record-1236210396), "
     "recogida por VGC (videogameschronicle.com/news/at-nearly-half-a-billion-views-rockstar-says-gta-6s-new-trailer-is-the-biggest-video-launch-of-all-time), "
     "PC Gamer, TechRadar, KitGuru, TweakTown",
     "verificado 2026-12-04 por resúmenes de búsqueda (rockstargames.com, techradar.com y kitguru.net no accesibles para lectura directa)"),
    ("Comparación citada: el tráiler de Deadpool & Wolverine tenía el récord previo con 365 millones en 24 h",
     "The Hollywood Reporter (vía resúmenes); TweakTown ('blowing away Deadpool & Wolverine's record'); PC Gamer",
     "verificado 2026-12-04"),
    ("Primer tráiler (diciembre de 2023): más de 93 millones de vistas en 24 h solo en YouTube, dato de YouTube "
     "(Guinness homologó 90.421.491)",
     "GameSpot ('GTA 6's Trailer Had The Biggest YouTube Debut Ever'); Push Square; Kotaku",
     "verificado 2026-12-04; no es dato de Rockstar, se dice 'según Yutub' en voz"),
    ("NO usados: vistas del tráiler 2 solo en YouTube (~85 M en casi dos días, Push Square/otros); si es récord Guinness "
     "(GTABoom dice que quizá no)", "cifras no oficiales o métricas distintas", "descartado"),
]
