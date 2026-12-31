"""DATO #50 — GTA 6: el mapa es el doble que el de GTA 5 (comparación GTA 6 vs GTA 5 con cifra de Rockstar).

Hecho (declaraciones de Rockstar recogidas por la prensa; consultado 31/12/2026 por resúmenes de búsqueda;
pcgamer.com, gamesradar.com y videogameschronicle.com no accesibles desde el entorno):
  - Rockstar (Rob Nelson, codirector de Rockstar North) comparó el tamaño: el mundo de GTA 6 es unas dos veces el de
    GTA 5 y tres veces el de Red Dead Redemption 2.
      · VGC, "Grand Theft Auto 6's map is three times bigger than Red Dead Redemption 2" (Nelson se lo contó al
        youtuber TGG en una visita a Rockstar North: "twice the size of GTA 5, three times RDR2").
      · PC Gamer, "GTA 6 map is apparently 3 times larger than Red Dead Redemption 2's, twice as large as GTA 5's".
  - Rockstar a la revista Edge: la superficie total de tierra es casi tan grande como los mapas jugables de GTA 4,
    GTA 5 y RDR2 juntos, y hasta los desarrolladores siguen descubriendo sitios que no habían visto.
      · GamesRadar, "GTA 6 map size is so big it rivals GTA 4, GTA 5 and Red Dead Redemption 2's combined and
        Rockstar devs are still discovering places they've never seen". También TweakTown, IBTimes, Shacknews.
OJO: es una comparación aproximada ("unas dos veces"), no una medida: Rockstar no ha dado kilómetros cuadrados. La voz
dice "unas dos veces" y "casi". PC Gamer titula "apparently" (vía TGG).
Fuera: "Vice City sola es el doble que Los Santos" (Nelson a Davy Jones: solo Insider Gaming y webs menores);
estimaciones de fans en km (2,4-2,7 veces); "11 veces Los Santos".

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: el mapa es el doble que el de Ge te a cinco."   <- ELEGIDO (comparación con GTA 5 + cifra simple)
  2. "Ge te a seis es casi tan grande como tres juegos de Rocstar juntos." (más llamativo, pero menos claro)
  3. "Ni los de Rocstar han visto entero el mapa de Ge te a seis."  (curioso, sin cifra)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50.

Arte propio: islas inventadas de dibujos (ni el contorno de Los Santos ni el de Leonida), explorador genérico con
mapa y prismáticos; nada de logotipos, capturas ni parecido con Jason o Lucía.
"""
import math
from art import person, toon, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "DATO #50"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Ge te a cinco" = GTA 5; "Rocstar"; "Red Ded" = Red Dead.
    "Ge te a seis: el mapa es el doble que el de Ge te a cinco.",
    "Lo dijo Rocstar: Leonida mide unas dos veces Ge te a cinco, y tres veces Red Ded Redémpshon dos.",
    "En tierra firme es casi como Ge te a cuatro, Ge te a cinco y Red Ded dos juntos.",
    "Tan grande que ni en Rocstar habían visto todos sus rincones.",
    "¿Ya lo has recorrido entero? Comenta y tu coche aparca en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
EXPLORER = dict(skin="light", hair="long", haircol="#c1121f", shirt="#2a9d8f", pants="#264653")
DEFS = (
    '<defs>'
    '<radialGradient id="m50big" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#b7e4c7"/>'
    '<stop offset=".6" stop-color="#52b788"/><stop offset="1" stop-color="#1b4332"/></radialGradient>'
    '<radialGradient id="m50small" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#e9ecef"/>'
    '<stop offset=".6" stop-color="#adb5bd"/><stop offset="1" stop-color="#495057"/></radialGradient>'
    '<radialGradient id="m50red" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffd6a5"/>'
    '<stop offset=".6" stop-color="#e76f51"/><stop offset="1" stop-color="#7f2d18"/></radialGradient>'
    '<linearGradient id="m50sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0096c7"/>'
    '<stop offset="1" stop-color="#023e8a"/></linearGradient>'
    '<linearGradient id="m50sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe8a3"/>'
    '<stop offset="1" stop-color="#e9c46a"/></linearGradient>'
    '</defs>')

# Islas inventadas (no son los contornos reales)
SMALL = "M-150 -170 Q-40 -230 90 -180 Q190 -120 170 10 Q150 140 30 190 Q-90 220 -160 120 Q-220 20 -190 -80 Z"
BIG = ("M-120 -380 Q60 -420 170 -330 Q260 -250 240 -110 Q300 -20 260 110 Q300 230 210 330 Q120 410 0 380 "
       "Q-60 450 -150 390 Q-260 320 -240 190 Q-300 80 -250 -40 Q-300 -170 -230 -280 Q-190 -360 -120 -380 Z")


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
            f'<rect x="{-w / 2 + 8}" y="-52" width="{w}" height="128" rx="64" fill="#000" opacity=".35"/>'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<rect x="{-w / 2 + 30}" y="-50" width="{w - 60}" height="30" rx="15" fill="#fff" opacity=".25"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche aparca en el garaje!'."""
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
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">APARCA EN EL GARAJE!</text></g>')


def island(x, y, s, path, fill, label, t, details=True):
    """Isla inventada con playa, degradado, carreteras, edificios y palmeras."""
    if s <= 0:
        return ""
    inner = (f'<path d="{path}" fill="url(#m50sand)" transform="scale(1.06)"/>'
             f'<path d="{path}" fill="{fill}"/>')
    if details:
        inner += ('<path d="M-120 -200 Q0 -60 -40 80 Q-60 200 60 260" stroke="#495057" stroke-width="16" fill="none"/>'
                  '<path d="M-120 -200 Q0 -60 -40 80 Q-60 200 60 260" stroke="#ffd60a" stroke-width="4" '
                  'stroke-dasharray="20 18" fill="none"/>'
                  + ''.join(f'<rect x="{bx}" y="{by}" width="34" height="{bh}" fill="#fff" stroke="#14213d" stroke-width="4"/>'
                            f'<rect x="{bx + 6}" y="{by + 8}" width="8" height="8" fill="{CYAN}"/>'
                            for bx, by, bh in ((40, 70, 60), (80, 40, 90), (120, 80, 50), (-20, 110, 40)))
                  + ''.join(f'<circle cx="{px}" cy="{py}" r="22" fill="#2d6a4f"/>' for px, py in
                            ((-100, -120), (-150, 40), (60, 190), (-80, 170), (140, -110))))
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})">' + toon(inner)
         + f'<text y="{20 + 10 * math.sin(t * 3):.0f}" {FONT} font-size="90" text-anchor="middle" fill="#fff" '
         f'stroke="#111" stroke-width="10" paint-order="stroke">{label}</text></g>')
    return o


def sea_waves(t, y0=0, y1=1920):
    o = ""
    for i in range(14):
        wx = (i * 190 + t * 50) % 1250 - 80
        wy = y0 + 120 + (i * 137) % max(1, y1 - y0 - 200)
        o += f'<path d="M{wx:.0f} {wy} q30 -16 60 0 t60 0" stroke="#fff" stroke-width="6" fill="none" opacity=".35"/>'
    return o


def times(x, y, s, txt, col=GOLD):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<text y="0" {FONT} font-size="260" text-anchor="middle" fill="{col}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke">{txt}</text></g>')


def binoculars(x, y, s, t):
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({4 * math.sin(t * 3):.1f})">'
            + toon('<rect x="-90" y="-50" width="80" height="120" rx="30" fill="#343a40"/>'
                   '<rect x="10" y="-50" width="80" height="120" rx="30" fill="#343a40"/>'
                   '<rect x="-15" y="-20" width="30" height="40" fill="#212529"/>'
                   '<circle cx="-50" cy="70" r="36" fill="#4cc9f0"/><circle cx="50" cy="70" r="36" fill="#4cc9f0"/>'
                   '<circle cx="-60" cy="60" r="10" fill="#fff" opacity=".8"/><circle cx="40" cy="60" r="10" fill="#fff" opacity=".8"/>')
            + '</g>')


def question_marks(t):
    o = ""
    for i, (x, y) in enumerate(((240, 900), (820, 1000), (700, 1350), (330, 1300))):
        k = 0.5 + 0.5 * math.sin(t * 4 + i)
        o += (f'<text x="{x}" y="{y - 20 * k:.0f}" {FONT} font-size="120" text-anchor="middle" fill="{GOLD}" '
              f'stroke="#111" stroke-width="8" paint-order="stroke" opacity="{0.5 + 0.5 * k:.2f}">?</text>')
    return o


def hook_image(t, a, talk=True):
    k = min(1.0, t / 0.9)
    o = DEFS + sea_waves(t, 650, 1900)
    o += island(270, 1180, 0.75, SMALL, "url(#m50small)", "GTA 5", t, details=True)
    o += island(700, 1150, 0.95 + 0.25 * ease(k) + 0.02 * math.sin(t * 4), BIG, "url(#m50big)", "GTA 6", t)
    o += times(330, 1620, 0.9 + 0.05 * math.sin(t * 5), "x2")
    o += person(930, 1760, 0.4, face="shock", mouth=m(a) if talk else None, **EXPLORER)
    return o


def s0(t, a, W, D):  # gancho: la isla grande crece al lado de la pequeña desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # Rockstar: unas dos veces GTA 5 y tres veces RDR2
    tr = wa(W, ["tres", "Red"], D * 0.6)
    o = DEFS + sea_waves(t, 650, 1900)
    o += badge(540, 780, ease(t / 0.35), "LO DIJO ROCKSTAR", fill=LIME, fs=58, rot=-2)
    if t < tr:
        o += island(300, 1240, 0.6, SMALL, "url(#m50small)", "GTA 5", t)
        o += island(720, 1250, 1.0, BIG, "url(#m50big)", "GTA 6", t)
        o += times(540, 1760, ease(t / 0.4), "x2")
    else:
        o += island(270, 1240, 0.5, SMALL, "url(#m50red)", "RDR 2", t, details=False)
        o += island(720, 1250, 1.0, BIG, "url(#m50big)", "GTA 6", t)
        o += times(540, 1760, ease((t - tr) / 0.3), "x3", col=PINK)
    return o


def s2(t, a, W, D):  # en tierra, casi GTA 4 + GTA 5 + RDR2 juntos
    o = DEFS + sea_waves(t, 650, 1900)
    for i, (lab, fill, x) in enumerate((("GTA 4", "url(#m50small)", 200), ("GTA 5", "url(#m50small)", 540),
                                        ("RDR 2", "url(#m50red)", 880))):
        k = ease((t - 0.25 * i) / 0.3)
        o += island(x, 900, 0.42 * k, SMALL, fill, lab, t, details=False)
    o += f'<text x="540" y="1130" {FONT} font-size="110" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">= CASI</text>'
    o += island(540, 1560, 0.78 * ease((t - 0.6) / 0.4) + 0.01, BIG, "url(#m50big)", "GTA 6", t)
    return o


def s3(t, a, W, D):  # ni en Rockstar lo habían visto todo
    o = DEFS + sea_waves(t, 650, 1900)
    o += island(540, 1280, 1.1, BIG, "url(#m50big)", "", t)
    o += question_marks(t)
    o += binoculars(780, 1620, 1.0, t)
    o += person(240, 1760, 0.42, face="shock", mouth=m(a), **EXPLORER)
    o += badge(540, 780, ease(t / 0.35), "¡NI ROCKSTAR!", fill=GOLD, fs=64, rot=3)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 780, ease(t / 0.3), "¿LO HAS RECORRIDO?", fill=PINK, ink="#fff", fs=56, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SEA = '<rect width="1080" height="1920" fill="url(#m50sea)"/>'
SEA_BG = DEFS + SEA
SCENES = [
    dict(bg=SEA_BG, fn=s0, big="x2", h="El mapa de GTA 6"),
    dict(bg=SEA_BG, fn=s1, h="2 veces GTA 5", sub="y 3 veces Red Dead 2"),
    dict(bg=SEA_BG, fn=s2, h="En tierra firme", sub="casi GTA 4 + GTA 5 + RDR 2"),
    dict(bg=SEA_BG, fn=s3, h="Ni Rockstar lo ha visto todo"),
    dict(bg=SEA_BG, fn=s4, big="x2", h="El mapa de GTA 6"),
]

META = dict(
    title="GTA 6: el mapa es el doble que GTA 5",
    thumb="#50 MAPA GIGANTE",
    description="¿Cuánto más grande es GTA 6 que GTA 5? Según Rockstar, el mapa de Leonida mide unas dos veces el de "
                "GTA 5 y tres veces el de Red Dead Redemption 2. Y a la revista Edge le contó que la superficie de "
                "tierra es casi tan grande como GTA 4, GTA 5 y Red Dead 2 juntos, y que hasta en el estudio seguían "
                "descubriendo sitios. Ojo: es una comparación aproximada; Rockstar no ha dado kilómetros cuadrados. Lo "
                "recogen VGC, PC Gamer y GamesRadar. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche aparca en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #gta5 #mapa",
    tags=["GTA 6", "GTA VI", "mapa GTA 6", "GTA 6 vs GTA 5", "tamaño mapa GTA 6", "Leonida", "GTA 6 comparación",
          "GTA 6 noticias", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Qué zona del mapa te ha sorprendido más? Mañana, más. Comenta y tu coche aparca en el garaje",
    related="Dato #44: GTA 6 contra los 230 millones de GTA 5 (0044-doscientos-treinta-millones)",
)

facts = [
    ("Rockstar (Rob Nelson, Rockstar North): el mundo de GTA 6 es unas dos veces el de GTA 5 y tres veces el de Red "
     "Dead Redemption 2",
     "VGC ('Grand Theft Auto 6's map is three times bigger than Red Dead Redemption 2'); PC Gamer ('GTA 6 map is "
     "apparently 3 times larger than Red Dead Redemption 2's, twice as large as GTA 5's'); también IBTimes, TweakTown",
     "consultado 2026-12-31 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("Rockstar a Edge: la tierra de GTA 6 es casi tan grande como los mapas jugables de GTA 4, GTA 5 y RDR2 juntos, y "
     "los desarrolladores seguían descubriendo sitios que no habían visto",
     "GamesRadar ('GTA 6 map size is so big it rivals GTA 4, GTA 5 and Red Dead Redemption 2's combined and Rockstar "
     "devs are still discovering places they've never seen'); también TweakTown, Shacknews",
     "consultado 2026-12-31; solo GamesRadar de la lista para la parte de 'descubriendo sitios'"),
    ("Fuera de la voz: Vice City = 2 veces Los Santos (Nelson a Davy Jones), estimaciones de fans en km (2,4-2,7x)",
     "Insider Gaming, Reddit", "no usado"),
]
