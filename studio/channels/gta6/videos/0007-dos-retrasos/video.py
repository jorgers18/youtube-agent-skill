"""OFICIAL #7 — Los dos retrasos de GTA 6: anunciado para otoño de 2025, Rockstar lo pasó al 26-5-2026 (anuncio del
2-5-2025, con disculpa) y después al 19-11-2026 (anuncio del 6-11-2025 en X, el mismo día de los resultados de Take-Two).

Own art only: generic calendar pages, a progress bar, a sofa with two generic gamers waiting, a generic console box,
a generic car. No logos, no screenshots, no game characters, no quotes on screen beyond our own wording.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6, "Teik Tu" = Take-Two. En pantalla y META, bien escrito.
    "¡Ge te a seis se hizo esperar! Antes de salir, Rockstar retrasó su lanzamiento dos veces.",
    "Al principio, el plan oficial era lanzarlo en otoño de dos mil veinticinco, sin día concreto.",
    "El dos de mayo de ese año, Rockstar lo pasó al veintiséis de mayo de dos mil veintiséis.",
    "El seis de noviembre llegó el segundo retraso: al diecinueve de noviembre de dos mil veintiséis.",
    "Rockstar pidió perdón y explicó que necesitaba más tiempo para pulir la calidad del juego.",
    "¿Mereció la pena tanta espera? Cuéntamelo en comentarios. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def cal(x, y, s, top, big, bottom, rot=0, col=RED, op=1.0, cross=0.0):
    """Generic calendar page; `cross` 0..1 draws a red X over it."""
    if s <= 0:
        return ""
    out = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})" opacity="{op:.2f}">'
           f'<rect x="-170" y="-170" width="340" height="340" rx="28" fill="#fff" stroke="{CYAN}" stroke-width="10"/>'
           f'<rect x="-170" y="-170" width="340" height="92" rx="28" fill="{col}"/>'
           f'<text y="-106" {FONT} font-size="54" text-anchor="middle" fill="#fff">{top}</text>'
           f'<text y="60" {FONT} font-size="{150 if len(big) <= 2 else 96}" text-anchor="middle" fill="#14002b">{big}</text>'
           f'<text y="140" {FONT} font-size="54" text-anchor="middle" fill="#14002b">{bottom}</text>')
    if cross > 0:
        L = 300 * cross
        out += (f'<path d="M-150 -150 l{L:.0f} {L:.0f}" stroke="{RED}" stroke-width="28" stroke-linecap="round"/>'
                f'<path d="M150 -150 l{-L:.0f} {L:.0f}" stroke="{RED}" stroke-width="28" stroke-linecap="round"/>')
    return out + "</g>"


def badge(x, y, s, txt, col=PINK):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><circle r="150" fill="{col}" stroke="#fff" stroke-width="12"/>'
            f'<text y="72" {FONT} font-size="210" text-anchor="middle" fill="{GOLD}">{txt}</text></g>') if s > 0 else ""


def arrow(x1, x2, y, k, col=GOLD):
    if k <= 0:
        return ""
    xe = x1 + (x2 - x1) * k
    return (f'<path d="M{x1} {y} L{xe:.0f} {y}" stroke="{col}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M{xe - 40:.0f} {y - 40} L{xe + 10:.0f} {y} L{xe - 40:.0f} {y + 40}" stroke="{col}" stroke-width="22" '
            f'fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def sofa(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-380" y="-120" width="760" height="170" rx="40" fill="#7b2cbf" stroke="#fff" stroke-width="8"/>'
            f'<rect x="-430" y="-60" width="90" height="140" rx="30" fill="#5a189a"/>'
            f'<rect x="340" y="-60" width="90" height="140" rx="30" fill="#5a189a"/></g>')


def s0(t, a, W, D):  # gamers on the sofa, a calendar page slides away twice, big "x2" lands on "dos veces"
    k1 = ease((t - 0.3) / 0.4)
    k2 = ease((t - wt(W, "retras", D * 0.5)) / 0.4)
    b = ease((t - wt(W, "veces", D * 0.8)) / 0.35)
    out = (cal(540 + 700 * k1, 1050, 0.9, "OTOÑO", "25", "2025", rot=-8 + 30 * k1, op=1 - k1)
           + cal(540 + 700 * k2, 1050, 0.9 * min(1, 2 * k1), "MAYO", "26", "2026", rot=4 + 30 * k2, op=1 - k2)
           + cal(540, 1050, 0.9 * k2, "NOV", "19", "2026", rot=-3, col=PINK)
           + badge(860, 800, b, "x2"))
    bob = 6 * math.sin(t * 5)
    return (out + sofa(540, 1760)
            + person(360, 1640 + bob, 0.55, face="shock" if b > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(720, 1640 - bob, 0.55, flip=True, face="shock" if k2 > 0.5 else "smile", **GIRL))


def s1(t, a, W, D):  # the original plan: "OTOÑO 2025" page with falling leaves and a "?" for the day
    k = ease(t / 0.45)
    q = ease((t - wt(W, "concreto", D * 0.75)) / 0.35)
    leaves = "".join(f'<ellipse cx="{(120 + i * 170 + 40 * math.sin(t * 2 + i)) % 1080:.0f}" '
                     f'cy="{(500 + i * 130 + t * 160) % 1500 + 450:.0f}" rx="26" ry="14" fill="{c}" '
                     f'transform="rotate({(t * 90 + i * 40) % 360:.0f} {(120 + i * 170) % 1080} {(500 + i * 130 + t * 160) % 1500 + 450:.0f})"/>'
                     for i, c in enumerate(("#f77f00", "#d62828", "#fcbf49", "#f77f00", "#d62828", "#fcbf49")))
    out = leaves + cal(540, 1100, 1.15 * k, "OTOÑO", "2025", "PLAN", rot=-4, col="#f77f00")
    if q > 0:
        out += (f'<g transform="translate(830,820) scale({q:.2f})"><circle r="110" fill="{GOLD}" stroke="#fff" stroke-width="10"/>'
                f'<text y="60" {FONT} font-size="170" text-anchor="middle" fill="#14002b">?</text></g>')
    return out + person(230, 1690, 0.5, mouth=a if a > 0.05 else None, **GIRL)


def s2(t, a, W, D):  # first delay: autumn page gets crossed out, arrow to "26 MAY 2026"
    c = ease((t - wt(W, "pasó", D * 0.45)) / 0.4)
    n = ease((t - wt(W, "veintiséis", D * 0.6)) / 0.4)
    return (cal(280, 1080, 0.75, "OTOÑO", "2025", "", rot=-6, col="#f77f00", cross=c)
            + arrow(470, 640, 1080, c)
            + cal(800, 1080, 0.85 * n, "MAYO", "26", "2026", rot=5, col=RED)
            + badge(540, 1600, ease((t - 0.2) / 0.35) * 0.7, "1")
            + person(170, 1740, 0.4, face="shock" if c > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # second delay: May page crossed out, arrow to "19 NOV 2026", badge "2"
    c = ease((t - wt(W, "segundo", D * 0.35)) / 0.4)
    n = ease((t - wt(W, "diecinueve", D * 0.6)) / 0.4)
    shake = 8 * math.sin(t * 30) if 0 < c < 1 else 0
    return (cal(280 + shake, 1080, 0.75, "MAYO", "26", "2026", rot=-6, col=RED, cross=c)
            + arrow(470, 640, 1080, c, PINK)
            + cal(800, 1080, 0.85 * n, "NOV", "19", "2026", rot=5, col=PINK)
            + badge(540, 1600, ease((t - 0.2) / 0.35) * 0.7, "2", CYAN)
            + person(910, 1740, 0.4, flip=True, face="shock" if c > 0.5 else "smile", mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # "polishing": a progress bar fills to 100 % with sparkles; the gamer bows "sorry"
    p = ease((t - 0.3) / max(0.6, D - 0.8))
    w = 760 * p
    sparks = "".join(f'<path d="M{x} {y - 30} l10 20 l20 10 l-20 10 l-10 20 l-10 -20 l-20 -10 l20 -10 Z" fill="{GOLD}" '
                     f'opacity="{0.4 + 0.6 * abs(math.sin(t * 4 + i)):.2f}"/>'
                     for i, (x, y) in enumerate(((200, 800), (880, 760), (300, 1380), (820, 1400), (540, 700))))
    bar = (f'<rect x="160" y="1040" width="760" height="110" rx="55" fill="#14002b" stroke="{CYAN}" stroke-width="10"/>'
           f'<rect x="170" y="1050" width="{max(0, w - 20):.0f}" height="90" rx="45" fill="{GREEN}"/>'
           f'<text x="540" y="1000" {FONT} font-size="80" text-anchor="middle" fill="#fff">{int(100 * p)} %</text>')
    bow = 14 * ease((t - wt(W, "perdón", D * 0.2)) / 0.3) * (1 if t < wt(W, "perdón", D * 0.2) + 1.2 else 0)
    return (sparks + bar + person(540, 1620, 0.6, tilt=bow, face="smile", mouth=a if a > 0.05 else None,
                                  hands=((-150, 240), (150, 240)), **GUY))


def s5(t, a, W, D):  # question + CTA on the beach: both gamers with a generic controller, a car drives past
    sway = 6 * math.sin(t * 3)
    pad = (f'<g transform="translate(540,1180) rotate({8 * math.sin(t * 4):.1f})">'
           f'<rect x="-150" y="-60" width="300" height="120" rx="60" fill="#22223b" stroke="{CYAN}" stroke-width="8"/>'
           f'<circle cx="-80" cy="0" r="22" fill="#888"/><circle cx="70" cy="-18" r="14" fill="{PINK}"/>'
           f'<circle cx="100" cy="12" r="14" fill="{GOLD}"/></g>')
    return (pad + car(-300 + (1680 * ((t * 0.25) % 1)), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + person(300, 1600, 0.75, tilt=sway, hands=((-170, -60), (170, -60)), **GUY)
            + person(780, 1600, 0.75, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(17), fn=s0, big="x2", h="Retrasos de GTA 6", sub="Antes de su lanzamiento"),
    dict(bg='<rect width="1080" height="1920" fill="#2b1a0f"/>', fn=s1, h="Plan: otoño de 2025", sub="Sin día concreto"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s2, h="1.er retraso: 2/5/2025", sub="Nueva fecha: 26/5/2026"),
    dict(bg='<rect width="1080" height="1920" fill="#14002b"/>', fn=s3, h="2.º retraso: 6/11/2025", sub="Nueva fecha: 19/11/2026"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s4, h="Rockstar pidió perdón", sub="Más tiempo para pulir el juego"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Mereció la pena?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6 se retrasó DOS veces: todas las fechas",
    thumb="¡RETRASADO x2!",
    description="Antes de salir, Grand Theft Auto VI cambió de fecha dos veces. Primero estaba previsto para otoño de "
                "2025. El 2 de mayo de 2025 Rockstar Games lo pasó al 26 de mayo de 2026, pidiendo perdón por la "
                "espera, y el 6 de noviembre de 2025, el mismo día de los resultados trimestrales de Take-Two, anunció "
                "la fecha definitiva: el 19 de noviembre de 2026. Rockstar explicó que necesitaba más tiempo para "
                "pulir el juego. ¿Mereció la pena la espera? Solo información oficial; arte propio, sin capturas del juego. "
                "#gta6 #gtavi #rockstargames #leonida #noticiasgta6",
    tags=["GTA 6", "GTA VI", "retraso GTA 6", "fecha GTA 6", "GTA 6 19 de noviembre", "GTA 6 mayo 2026",
          "Rockstar Games", "Take-Two", "Leonida", "noticias GTA 6", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("Plan inicial oficial: otoño de 2025 (Rockstar/Take-Two), sin fecha concreta",
     "Rockstar Games (rockstargames.com, no accesible desde la red del estudio) citada por PC Gamer "
     "(pcgamer.com/games/grand-theft-auto/grand-theft-auto-6-delayed-until-may-2026) y Tom's Guide "
     "(tomsguide.com/gaming/gta-6-delayed-until-2026-heres-the-confirmed-release-date)",
     "verificado 2026-12-05 por resúmenes de búsqueda"),
    ("02-05-2025: Rockstar retrasa GTA VI al 26-05-2026 y pide perdón ('We are very sorry that this is later than you "
     "expected... we need this extra time to deliver at the level of quality you expect and deserve')",
     "Rockstar Games (comunicado) citado por PC Gamer, Kotaku (kotaku.com/gta6-grand-theft-auto-6-release-date-delay-may-2026-"
     "1851778799), Hollywood Reporter, Business Today (02-05-2025)",
     "verificado 2026-12-05 por resúmenes de búsqueda (kotaku.com no accesible para lectura directa)"),
    ("06-11-2025: Rockstar anuncia en X el segundo retraso, al jueves 19-11-2026, con disculpa y más tiempo para pulir; "
     "coincide con los resultados trimestrales de Take-Two (carta de Strauss Zelnick: 'excited and confident')",
     "Rockstar Games (X) y Take-Two (resultados jul-sep 2025), citados por GamesRadar (gamesradar.com/games/grand-theft-auto/"
     "gta-6-delayed-6-more-months-as-rockstar-commits-to-november-2026-and-says-sorry), VGC, Tom's Hardware, Variety, "
     "Hollywood Reporter",
     "verificado 2026-12-05 por resúmenes de búsqueda (videogameschronicle.com no accesible para lectura directa)"),
    ("NO usados: despidos en Rockstar North/UK (Take-Two dice que no tienen relación), caída en bolsa de Take-Two, "
     "cifras de ventas del lanzamiento y que 'salió' el 19-11-2026 (no verificado hoy con dos fuentes)",
     "prensa", "descartado"),
]
