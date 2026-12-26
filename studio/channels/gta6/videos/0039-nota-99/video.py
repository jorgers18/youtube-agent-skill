"""DATO #39 — GTA 6 sacó un 99 en Metacritic... y lo perdió por una sola crítica.

No había un easter egg nuevo con dos artículos de medios serios (Domestobot: solo guía + post en X), así que el #39 es
una curiosidad con cifra bien cubierta por la prensa.
Hechos: en su lanzamiento (reseñas del 18-11-2026) GTA 6 llegó a 99 de media de la crítica en Metacritic y empató con
The Legend of Zelda: Ocarina of Time (1998) como el juego mejor valorado de la historia del sitio. El 10-12-2026 una
reseña menos entusiasta bajó la media a 98, por debajo de Ocarina.
Prensa seria (por resúmenes de búsqueda; gamesradar.com y gamespot.com no accesibles desde el entorno):
  - GamesRadar, "GTA 6 Metacritic score makes it the highest-rated game of all time, matching the OG Zelda: Ocarina
    of Time".
  - GameSpot, "GTA 6 Has A Metacritic Score So High It's Only Happened Once Before".
  - VGC, "Grand Theft Auto 6 is currently the highest scoring video game of all time, according to Metacritic".
  - Kotaku, "Grand Theft Auto 6 No Longer Has A 99 On Metacritic And That's Fine" (2001007945): bajó a 98 el 10-12.
Fuera de la voz: número de reseñas y de dieces (118/147: cifras distintas según fecha), nota de usuarios y "review
bombing" (polémica), OpenCritic, nota de GTA IV/V/RDR2, quién puso la reseña que la bajó.
AVISO: la nota se mueve; comprobar en Metacritic el día de producir que sigue en 98.

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis sacó un noventa y nueve... y lo perdió por una sola crítica."  <- ELEGIDO (cifra + giro)
  2. "Ge te a seis empató con un juego de 1998."                (cifra, menos giro)
  3. "Una sola crítica le quitó un punto a Ge te a seis."       (sin cifra grande)
Bucle: la última frase acaba en "porque..." y enlaza con "Ge te a seis sacó un noventa y nueve..."; la escena final es
la imagen del gancho (mismo marcador "99"); la barra del garaje desaparece en los últimos 0,35 s.
Cierre: al decir "comenta", barra de El Garaje de Leonida SUBS/50 + "¡Comenta y tu coche entra en el garaje!".

Arte propio: marcador de nota y críticos de dibujos genéricos; nada de logotipos de Metacritic, Nintendo ni Rockstar,
ni portadas, ni capturas.
"""
import math
from art import person, bg_neon_city
from core import ease, wt

TAG = "DATO #39"
SUBS, GOAL = 31, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar"; "Metacritic" se lee tal cual.
    "Ge te a seis sacó un noventa y nueve... y lo perdió por una sola crítica.",
    "En Metacritic, la media de la prensa, empató con el juego mejor valorado de la historia: un Zelda de 1998.",
    "Pero el diez de diciembre entró una crítica menos entusiasta... y bajó a noventa y ocho.",
    "Así que el Zelda vuelve a estar solo en lo más alto.",
    "¿Para ti es de cien? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="tan", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d405b")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=60):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche entra en el garaje!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="{PINK}" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" text-anchor="middle" fill="#ffffff">EL GARAJE DE LEONIDA</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" text-anchor="middle" fill="#ffffff" stroke="#111" '
            f'stroke-width="3" paint-order="stroke">{SUBS} / {GOAL} · PORTÓN</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">¡COMENTA Y TU COCHE</text>'
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">ENTRA EN EL GARAJE!</text></g>')



def score(x, y, s, val, col="#06d6a0", rot=0.0):
    """Marcador de nota genérico (dibujo propio)."""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-170" y="-170" width="340" height="340" rx="40" fill="{col}" stroke="#111" stroke-width="12"/>'
            f'<text y="70" {FONT} font-size="210" text-anchor="middle" fill="#111">{val}</text></g>')


def critic(x, y, s, face="joy", mouth=None, flip=False, shirt="#ffffff", sign=None):
    o = person(x, y, s, face=face, mouth=mouth, flip=flip, skin="light", hair="short", haircol="#5a3a1a", shirt=shirt,
               pants="#22223b", hands=((-120, -260), (120, -260)) if sign else None)
    if sign:
        o += (f'<g transform="translate({x},{y - 520 * s:.0f}) scale({s * 2.2:.2f})">'
              f'<rect x="-60" y="-40" width="120" height="80" rx="10" fill="#fff" stroke="#111" stroke-width="6"/>'
              f'<text y="22" {FONT} font-size="56" text-anchor="middle" fill="#111">{sign}</text></g>')
    return o


def hook_image(t, a, talk=True):
    o = score(540, 1150, 1.15 + 0.03 * math.sin(t * 5), "99", rot=3 * math.sin(t * 2))
    o += critic(200, 1800, 0.38, face="joy", sign="10")
    o += critic(880, 1800, 0.38, face="joy", flip=True, shirt=PINK, sign="10", mouth=m(a) if talk else None)
    return o


def s0(t, a, W, D):  # gancho: "99" en grande desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # empate con un juego de 1998
    tz = wa(W, ["Zelda"], D * 0.7)
    o = score(300, 1200, 0.85, "99")
    o += f'<text x="300" y="1450" {FONT} font-size="60" text-anchor="middle" fill="#fff">GTA 6 · 2026</text>'
    o += badge(540, 780, ease((t - D * 0.1) / 0.35), "MEDIA DE LA PRENSA", fill="#fff", fs=50, rot=-2)
    if t >= tz:
        k = ease((t - tz) / 0.4)
        o += score(780, 1200, 0.85 * k, "99", col=CYAN)
        o += f'<text x="780" y="1450" {FONT} font-size="60" text-anchor="middle" fill="{CYAN}" opacity="{k:.2f}">ZELDA · 1998</text>'
        o += badge(540, 1650, ease((t - tz - 0.2) / 0.3), "¡EMPATE!", fill=GOLD, fs=80, rot=3 + 2 * math.sin(t * 7))
    return o


def s2(t, a, W, D):  # una crítica lo baja a 98
    tb = wa(W, ["ocho"], D * 0.75)
    o = critic(800, 1800, 0.5, face="sad", flip=True, shirt="#adb5bd", sign="8", mouth=m(a))
    if t < tb:
        o += score(400, 1150, 0.9, "99")
    else:
        k = ease((t - tb) / 0.3)
        o += score(400, 1150 + 20 * (1 - k), 0.9, "98", col="#ffd166", rot=-6 * k)
        o += badge(400, 1480, k, "-1 PUNTO", fill=PINK, ink="#fff", fs=60, rot=-3)
    o += badge(540, 760, ease((t - D * 0.05) / 0.3), "10 DE DICIEMBRE", fill="#fff", fs=56, rot=2)
    return o


def s3(t, a, W, D):  # Zelda, solo arriba
    o = ('<rect x="390" y="1300" width="300" height="400" fill="#ffd60a" stroke="#111" stroke-width="8"/>'
         '<rect x="90" y="1450" width="300" height="250" fill="#adb5bd" stroke="#111" stroke-width="8"/>')
    o += score(540, 1120 + 10 * math.sin(t * 4), 0.6, "99", col=CYAN)
    o += score(240, 1300, 0.55, "98", col="#ffd166")
    o += (f'<text x="540" y="1520" {FONT} font-size="54" text-anchor="middle" fill="#111">ZELDA</text>'
          f'<text x="240" y="1600" {FONT} font-size="54" text-anchor="middle" fill="#111">GTA 6</text>')
    o += badge(540, 780, ease((t - D * 0.1) / 0.35), "SOLO EN LO MÁS ALTO", fill=GOLD, fs=52, rot=-2)
    o += person(880, 1820, 0.34, flip=True, face="shock", mouth=m(a), **FAN)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1480, ease(t / 0.3), "¿PARA TI ES DE 100?", fill=GOLD, fs=54, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(41), fn=s0, big="99", h="GTA 6 sacó un 99 y lo perdió por una nota"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="Empate histórico", sub="con un juego de 1998"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s2, h="Una sola crítica", sub="y baja un punto"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="Zelda, solo arriba", sub="nota de la prensa"),
    dict(bg=bg_neon_city(41), fn=s4, big="99", h="GTA 6 sacó un 99 y lo perdió por una nota"),
]

META = dict(
    title="GTA 6 sacó un 99 y lo perdió por una nota",
    thumb="#39 99 → 98",
    description="GTA 6 sacó un 99 en Metacritic y empató con Zelda: Ocarina of Time (1998) como el juego mejor valorado "
                "de la historia... hasta que el 10 de diciembre una crítica menos entusiasta lo bajó a 98. Lo cuentan "
                "GamesRadar, GameSpot, VGC y Kotaku. Sin spoilers. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #metacritic #zelda",
    tags=["GTA 6", "GTA VI", "GTA 6 Metacritic", "GTA 6 nota", "GTA 6 99", "Ocarina of Time", "GTA 6 récord",
          "GTA 6 críticas", "juego mejor valorado", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Para ti es de 100? Pon tu nota aquí abajo. Esta noche, el #40. Y comenta: tu coche entra en el garaje",
    related="Easter egg #37: ¿GTA 6 esconde a Messi en un cromo? (0037-cromo-de-messi)",
)

facts = [
    ("GTA 6 llegó a 99 de media de la crítica en Metacritic y empató con Zelda: Ocarina of Time (1998) como el juego "
     "mejor valorado de la historia del sitio",
     "GamesRadar (gta-6-metacritic-score-makes-it-the-highest-rated-game-of-all-time-matching-the-og-zelda-ocarina-of-"
     "time); GameSpot (gta-6-has-a-metacritic-score-so-high-its-only-happened-once-before); VGC (grand-theft-auto-6-is-"
     "currently-the-highest-scoring-video-game-of-all-time-according-to-metacritic)",
     "consultado 2026-12-26 por resúmenes de búsqueda"),
    ("El 10-12-2026 una reseña menos entusiasta bajó la media a 98, por debajo de Ocarina (99)",
     "Kotaku (grand-theft-auto-6-no-longer-has-a-99-on-metacritic-and-thats-fine-2001007945)",
     "consultado 2026-12-26 por resúmenes de búsqueda; comprobar en Metacritic el día de producir"),
    ("NO usados: número de reseñas/dieces (118/147, varía), nota de usuarios y review bombing (VGC), OpenCritic, notas "
     "de otros GTA", "cifras que cambian o polémica", "descartado"),
]
