"""OFICIAL #4 — GTA 6 en Netflix: "Grand Theft Auto VI: An Extended Look" (Rockstar + Netflix), estrenado el
27-8-2026, grabado en PS5, seis horas en exclusiva antes de YouTube; según Netflix, 31,1 millones de visualizaciones
y n.º 1 de su lista semanal de películas en inglés.

Own art only: neon city, beach, generic people, a generic TV with a play triangle, popcorn, a 6-hour clock,
a generic game pad and a view counter. No logos (no Netflix/YouTube/PlayStation marks), no footage, no game characters.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6, "Yutub" = YouTube, "Pléisteishon" = PlayStation. En pantalla y META, bien escrito.
    "¡Un adelanto de Ge te a seis arrasó en Netflix: más de treinta y un millones de vistas!",
    "Rockstar lo estrenó el veintisiete de agosto: un vistazo extendido al juego en Netflix.",
    "Eran más de veinte minutos de partida, grabados íntegramente en una Pléisteishon cinco.",
    "Durante seis horas fue exclusivo de Netflix, y después llegó a Yutub para todo el mundo.",
    "Según Netflix, fue lo más visto de esa semana, por delante de todas sus películas.",
    "¿Lo viste en Netflix o esperaste a Yutub? Cuéntamelo. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#1a120c", shirt="#ff7f50", pants="#264653", glasses=True)
GIRL = dict(skin="brown", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d0066")
PINK, CYAN, GOLD, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def tv(x, y, s=1.0, glow=0.0, inner=""):
    """Generic flat TV with a play triangle (no brand)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-330" y="-210" width="660" height="400" rx="28" fill="#111" stroke="{CYAN}" stroke-width="12"/>'
            f'<rect x="-300" y="-182" width="600" height="344" rx="12" fill="#1a0533"/>'
            f'<rect x="-300" y="-182" width="600" height="344" rx="12" fill="{PINK}" opacity="{0.25 * glow:.2f}"/>'
            f'{inner}<rect x="-30" y="190" width="60" height="60" fill="#333"/><rect x="-140" y="245" width="280" height="22" rx="10" fill="#333"/></g>')


def play(x=0, y=0, s=1.0, col="#fff"):
    return f'<g transform="translate({x},{y}) scale({s:.2f})"><circle r="90" fill="{RED}"/><path d="M-30 -50 L55 0 L-30 50 Z" fill="{col}"/></g>'


def popcorn(x, y, s=1.0):
    pops = "".join(f'<circle cx="{-70 + (i % 5) * 35}" cy="{-140 - (i // 5) * 30 + (i % 2) * 8}" r="28" fill="#fff8dc"/>' for i in range(10))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{pops}'
            f'<path d="M-100 -130 L100 -130 L75 120 L-75 120 Z" fill="#fff"/>'
            + "".join(f'<path d="M{-80 + i * 40} -130 L{-60 + i * 30} 120 L{-45 + i * 30} 120 L{-50 + i * 40} -130 Z" fill="{RED}"/>' for i in range(4))
            + '</g>')


def counter(x, y, txt, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-300" y="-120" width="600" height="220" rx="40" fill="#14002b" stroke="{CYAN}" stroke-width="12"/>'
            f'<text y="60" {FONT} font-size="150" text-anchor="middle" fill="{GOLD}">{txt}</text></g>')


def s0(t, a, W, D):  # a TV glows, the view counter climbs to 31,1 M on "treinta"
    tc = wt(W, "treinta", D * 0.7)
    v = min(31.1, 31.1 * t / max(0.5, tc))
    pulse = 1.0 + (0.05 * math.sin(t * 10) if v >= 31.1 else 0)
    return (tv(540, 1080, 0.85, glow=0.5 + 0.5 * math.sin(t * 4), inner=play(0, -10, 1.0 + 0.05 * math.sin(t * 6)))
            + counter(540, 1470, f"{v:.1f} M".replace(".", ","), pulse)
            + person(230, 1640, 0.5, face="joy" if t >= tc else "smile", pose="celebrate" if t >= tc else "stand",
                     mouth=a if a > 0.05 else None, **GUY)
            + popcorn(860, 1700, 0.7))


def s1(t, a, W, D):  # a calendar page "27 AGO" flips in; the TV turns on
    tv_on = ease((t - 0.3) / 0.5)
    k = ease((t - wt(W, "veintisiete", D * 0.3)) / 0.35)
    cal = (f'<g transform="translate(800,1500) rotate(-6) scale({0.4 + 0.6 * k:.2f})" opacity="{k:.2f}">'
           f'<rect x="-170" y="-170" width="340" height="340" rx="30" fill="#fff" stroke="{PINK}" stroke-width="10"/>'
           f'<rect x="-170" y="-170" width="340" height="90" rx="30" fill="{RED}"/>'
           f'<text y="-105" {FONT} font-size="60" text-anchor="middle" fill="#fff">AGO</text>'
           f'<text y="110" {FONT} font-size="170" text-anchor="middle" fill="#14002b">27</text></g>') if k > 0 else ""
    return (tv(540, 1080, 0.85, glow=tv_on, inner=play(0, -10, tv_on) if tv_on > 0 else "")
            + cal + person(290, 1610, 0.6, mouth=a if a > 0.05 else None, **GIRL))


def pad(x, y, s=1.0, tilt=0):
    """Generic game controller (no brand)."""
    return (f'<g transform="translate({x},{y}) rotate({tilt:.1f}) scale({s:.2f})">'
            '<path d="M-200 -60 Q-200 -110 -140 -110 L140 -110 Q200 -110 200 -60 L240 90 Q250 150 190 150 Q150 150 120 90 '
            'L-120 90 Q-150 150 -190 150 Q-250 150 -240 90 Z" fill="#e8e8f0" stroke="#14002b" stroke-width="10"/>'
            '<rect x="-160" y="-45" width="80" height="26" rx="6" fill="#14002b"/><rect x="-133" y="-72" width="26" height="80" rx="6" fill="#14002b"/>'
            f'<circle cx="110" cy="-60" r="18" fill="{PINK}"/><circle cx="150" cy="-25" r="18" fill="{CYAN}"/>'
            f'<circle cx="70" cy="-25" r="18" fill="{GOLD}"/><circle cx="110" cy="10" r="18" fill="{RED}"/></g>')


def s2(t, a, W, D):  # "+20 min" ticks up while a generic pad wobbles; a car crosses the screen on the TV
    tv_car = car(-330 + 660 * ((t * 0.4) % 1), 90, 0.45, color=CYAN, wheel_rot=-t * 600)
    k = ease((t - wt(W, "veinte", D * 0.25)) / 0.4)
    mins = (f'<text x="540" y="1420" {FONT} font-size="{110 + 30 * k:.0f}" text-anchor="middle" fill="{GOLD}" '
            f'stroke="#14002b" stroke-width="8" paint-order="stroke" opacity="{k:.2f}">+20 min</text>') if k > 0 else ""
    return (tv(540, 1030, 0.85, glow=0.6, inner=f'<g>{tv_car}</g>') + mins
            + pad(470, 1680, 0.9, tilt=8 * math.sin(t * 6))
            + person(900, 1650, 0.5, flip=True, face="joy", mouth=a if a > 0.05 else None, **GUY))


def clock(x, y, r, frac):
    """Generic clock face that fills a pink wedge up to frac (0..1) of six hours."""
    ang = -math.pi / 2 + 2 * math.pi * frac * 0.5  # six hours = half a turn
    large = 1 if frac * 0.5 > 0.5 else 0
    ex, ey = r * math.cos(ang), r * math.sin(ang)
    wedge = f'<path d="M0 0 L0 {-r} A{r} {r} 0 {large} 1 {ex:.0f} {ey:.0f} Z" fill="{PINK}" opacity="0.8"/>' if frac > 0.01 else ""
    ticks = "".join(f'<line x1="0" y1="{-r + 10}" x2="0" y2="{-r + 40}" stroke="#fff" stroke-width="8" transform="rotate({i * 30})"/>' for i in range(12))
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="#14002b" stroke="{CYAN}" stroke-width="14"/>{wedge}{ticks}'
            f'<line x1="0" y1="0" x2="{ex * 0.85:.0f}" y2="{ey * 0.85:.0f}" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/>'
            f'<circle r="18" fill="{GOLD}"/></g>')


def s3(t, a, W, D):  # a clock sweeps six hours; then the TV "opens up" to everyone (many little screens)
    td = wt(W, "después", D * 0.55)
    frac = min(1.0, t / max(0.5, td))
    k = ease((t - td) / 0.5) if t >= td else 0
    phones = "".join(
        f'<g transform="translate({140 + i * 200},{1420 + 40 * math.sin(t * 4 + i)}) scale({k:.2f})">'
        f'<rect x="-60" y="-100" width="120" height="200" rx="20" fill="#111" stroke="#fff" stroke-width="6"/>{play(0, 0, 0.45)}</g>'
        for i in range(5)) if k > 0 else ""
    return (clock(540, 1100 - 120 * k, 230 - 50 * k, frac) + phones
            + person(540, 1700, 0.42, face="joy" if k > 0 else "smile", pose="celebrate" if k > 0 else "stand",
                     mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # a podium "Nº 1" rises; trophy-like star and a 4-day strip
    k = ease((t - wt(W, "encabezó", D * 0.2)) / 0.5)
    days = "".join(
        f'<g transform="translate({190 + i * 175},1600)"><rect x="-80" y="-60" width="160" height="120" rx="20" '
        f'fill="{GOLD if t > (i + 1) * D / 5 else "#2a1450"}" stroke="#fff" stroke-width="6"/>'
        f'<text y="25" {FONT} font-size="70" text-anchor="middle" fill="#14002b">{i + 1}</text></g>' for i in range(4))
    pod = (f'<g transform="translate(540,{1250 - 120 * k:.0f})">'
           f'<rect x="-200" y="-40" width="400" height="300" rx="20" fill="{PINK}" stroke="#fff" stroke-width="10"/>'
           f'<text y="170" {FONT} font-size="130" text-anchor="middle" fill="#fff">Nº 1</text>'
           f'<path d="M0 -260 L35 -150 L150 -150 L58 -85 L92 25 L0 -40 L-92 25 L-58 -85 L-150 -150 L-35 -150 Z" '
           f'fill="{GOLD}" transform="rotate({8 * math.sin(t * 3):.1f} 0 -120)"/></g>')
    return pod + days + person(940, 1680, 0.45, flip=True, mouth=a if a > 0.05 else None, **GUY)


def s5(t, a, W, D):  # question + CTA on the couch-less beach: he holds popcorn, she waves
    sway = 6 * math.sin(t * 3)
    return (tv(540, 1000, 0.6, glow=0.5 + 0.5 * math.sin(t * 3), inner=play(0, -10, 1.0))
            + person(330, 1560, 0.8, tilt=sway, hands=((-170, -60), (170, -60)), **GUY)
            + popcorn(120, 1700, 0.55)
            + person(770, 1560, 0.8, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(10), fn=s0, big="31,1 M", h="Vistas en 4 días", sub="El adelanto de GTA 6 en Netflix"),
    dict(bg=bg_neon_city(11), fn=s1, h="27 de agosto de 2026", sub="Rockstar · Netflix: An Extended Look"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s2, h="Más de 20 minutos", sub="Grabado en PS5"),
    dict(bg=bg_neon_city(12), fn=s3, h="6 horas en exclusiva", sub="Después, gratis en YouTube"),
    dict(bg=bg_beach_sunset(), fn=s4, h="Nº 1 de la semana", sub="Datos de Netflix · 27-30 de agosto"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Netflix o YouTube?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6 arrasó en Netflix: 31 millones de vistas",
    thumb="¡31 MILLONES!",
    description="El 27 de agosto de 2026 Rockstar Games y Netflix estrenaron 'Grand Theft Auto VI: An Extended Look', más de "
                "20 minutos de juego grabados en PlayStation 5. Estuvo seis horas en exclusiva en Netflix y después se publicó en "
                "el canal de YouTube de Rockstar. Según los datos oficiales de Netflix, sumó 31,1 millones de visualizaciones y "
                "fue lo más visto de su lista semanal de películas en inglés (27-30 de agosto). Solo información oficial. "
                "#gta6 #gtavi #netflix #leonida #rockstar",
    tags=["GTA 6", "GTA VI", "GTA 6 Netflix", "An Extended Look", "GTA VI Extended Look", "gameplay GTA 6", "Leonida"],
    made_for_kids=False,
)

facts = [
    ("'Grand Theft Auto VI: An Extended Look' se estrenó en Netflix el 27-08-2026 (15:00 ET) en exclusiva seis horas; "
     "a las 21:00 ET llegó al YouTube de Rockstar y a la web del juego",
     "Anuncio de Rockstar (Newswire, citado; rockstargames.com no accesible desde la red del estudio) recogido por Game Informer "
     "(gameinformer.com/2026/08/06/grand-theft-auto-vi-is-getting-an-extended-look-on-netflix-august-27), TheWrap, PCWorld, Wccftech; "
     "Netflix Tudum (netflix.com/tudum/articles/grand-theft-auto-6-extended-first-look)",
     "verificado 2026-12-03 por resúmenes de búsqueda (netflix.com y gameinformer.com tampoco accesibles para lectura directa)"),
    ("Grabado íntegramente con imágenes del juego en PlayStation 5",
     "Netflix Tudum; GameRiv ('26 Minutes of PS5 Footage'); Game Informer (27-08-2026)", "verificado 2026-12-03"),
    ("Duración: 26-27 min según la fuente (Variety 27, GameRiv/Engadget 26, MobileSyrup 'casi 30'): la voz dice 'más de veinte minutos'",
     "Variety AU; GameRiv; Engadget; MobileSyrup", "verificado 2026-12-03; cifra exacta no usada por discrepancia"),
    ("Datos oficiales de Netflix: 31,1 millones de visualizaciones y n.º 1 de su Top 10 semanal de películas en inglés "
     "(27-30 de agosto, cuatro días)",
     "Comunicado de Netflix citado por What's on Netflix (top-10-reports/grand-theft-auto-6-extended-look-netflix-top-10-viewership); "
     "Variety AU ('Tops Netflix Charts With 31.1 Million Views in Four Days'); Engadget; PC Gamer; TheWrap",
     "verificado 2026-12-03"),
    ("'Lo más visto de la semana': ninguna otra película o serie de Netflix tuvo más visualizaciones del 24 al 30-08 "
     "(segunda: The Whisper Man, 23,2 M)",
     "TheWrap ('Got More Views Than Anything Else on Netflix Last Week'); PC Gamer ('the platform's biggest show last week'); "
     "What's on Netflix; Wccftech", "verificado 2026-12-03"),
    ("NO usados: n.º de países en que fue n.º 1 (87 de 93 según Netflix/What's on Netflix, 58 según Engadget), visualizaciones "
     "en YouTube (~17 M, otra métrica), caída de Netflix durante el estreno (Wccftech, sin confirmar oficialmente)",
     "las fuentes no coinciden o no es dato oficial", "descartado"),
]
