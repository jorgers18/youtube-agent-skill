"""LOCURAS DEL FÚTBOL #55 — Medio millón de habitantes y al Mundial (Cabo Verde, clasificación para 2026).

Cabo Verde (archipiélago del Atlántico, unos 525.000-550.000 habitantes según fuente) se clasificó por primera vez
para un Mundial el 13-10-2025 al ganar 3-0 a Esuatini en Praia, primero de su grupo por delante de Camerún
(8 Mundiales, récord africano). Apodo: "Tiburones Azules" (Tubarões Azuis).
Evitado en voz: cifra exacta de habitantes (se dice "medio millón"), goleadores y lo que hizo en el Mundial.

CRECIMIENTO.md §11/§15/§16: "½ MILLÓN" enorme desde el fotograma 0, 5 frases, ~55 palabras, 18-23 s, primera
frase = título en voz. Protagonista grande (jugador ~45 % del ancho) y tiburón propio con art.toon.
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Medio millón de habitantes... y se clasificó para el Mundial."  <- ELEGIDO: cifra en la 1.ª palabra; bucle
     "...porque tenía..." -> "medio millón".
  2. "Un país con menos gente que Valencia, en el Mundial."          (comparación sin cifra)
  3. "¿Cómo deja un archipiélago sin Mundial a Camerún?"              (pregunta, cifra escondida)
Título + portada (title.py): "Medio millón de habitantes... y al Mundial" (42 car.) + "¡TIBURONES AL MUNDIAL!"
(portada distinta del titular de la escena 1, "½ MILLÓN HABITANTES").
Cierre del canal (ESTADIO.md): barra 80/100, "FALTAN 20" con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_scoreboard, bg_beach_sunset, confetti, toon
from core import ease, wt

SUBS, GOAL = 80, 100
TAG = "LOCURAS DEL FÚTBOL #55"

LINES = [
    "Medio millón de habitantes... y se clasificó para el Mundial.",
    "Cabo Verde, unas islas en mitad del Atlántico, nunca había ido a uno.",
    "En su grupo estaba Camerún, con ocho Mundiales... y acabó por delante.",
    "En octubre de 2025 ganó tres a cero a Esuatini, y todo el país lo celebró.",
    "¿Qué selección pequeña llegará más lejos? Comenta y sales en la grada... porque tenía...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
CPV = dict(skin="dark", hair="buzz", haircol="#1a1a1a", shirt="#1d3fa8", shirt2="#d62828", shorts="#1d3fa8",
           num="10", numcol="#ffffff")
CPV2 = dict(skin="brown", hair="short", haircol="#2b1d14", shirt="#1d3fa8", shirt2="#ffffff", shorts="#ffffff",
            num="7", numcol="#ffffff")
CMR = dict(skin="dark", hair="short", haircol="#111111", shirt="#1f8a3a", shirt2="#d62828", shorts="#d62828",
           num="9", numcol="#ffd60a")
SWZ = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#e8b40f", shorts="#1d3fa8", num="4", numcol="#1d3fa8")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def board(x, y, txt, s=1.0, col="#ffd60a", w=700, fs=124):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-{w // 2}" y="-100" width="{w}" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="45" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio 80/100 + 'faltan 20' + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="470" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">ESTADIO SANTIAGO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL}</text>'
            f'<text x="540" y="{y + 110}" {FONT} font-size="40" fill="#ffffff">FALTAN {GOAL - SUBS} PARA LAS PORTERÍAS</text>'
            f'<text x="540" y="{y + 200}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 282}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


def bubbles(t, n=22, seed=55):
    """Burbujas que suben en bucle (mar, movimiento continuo)."""
    o = ''
    for i in range(n):
        x = (i * 197 + seed * 11) % 1080 + 14 * math.sin(t * 2 + i)
        y = 1920 - ((i * 151) % 1920 + t * (70 + (i % 4) * 30)) % 1920
        o += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{6 + i % 5}" fill="none" stroke="#bfefff" stroke-width="3" '
              f'opacity=".7"/>')
    return o


def shark(x, y, s, t, flip=False):
    """Tiburón azul (apodo de la selección): degradado, branquias, dientes, brillo y cola que se mueve."""
    sw = 8 * math.sin(t * 5)
    g = (f'<defs><linearGradient id="shk55" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f8df5"/>'
         f'<stop offset="1" stop-color="#173a8a"/></linearGradient></defs>'
         f'<path d="M-260 0 Q-120 -120 120 -70 Q230 -40 270 10 Q200 70 60 80 Q-120 90 -260 0 Z" fill="url(#shk55)"/>'
         f'<path d="M-250 10 Q-100 70 60 75 Q190 65 262 14 Q150 40 0 40 Q-150 40 -250 10 Z" fill="#e8f1ff"/>'
         f'<path d="M-20 -95 L40 -200 L80 -80 Z" fill="url(#shk55)"/>'
         f'<g transform="rotate({sw:.1f} -250 0)"><path d="M-250 0 L-350 -90 L-320 0 L-350 90 Z" fill="url(#shk55)"/></g>'
         f'<path d="M20 60 L-10 140 L80 70 Z" fill="#173a8a"/>'
         f'<path d="M120 -20 q-10 30 0 60 M145 -22 q-10 30 0 60 M170 -20 q-10 28 0 56" stroke="#0e2560" stroke-width="6" fill="none"/>'
         f'<circle cx="215" cy="-18" r="16" fill="#ffffff"/><circle cx="219" cy="-18" r="8" fill="#111"/>'
         f'<path d="M180 40 L195 55 L210 40 L225 55 L240 38" stroke="#ffffff" stroke-width="6" fill="none"/>'
         f'<ellipse cx="-40" cy="-60" rx="90" ry="14" fill="#ffffff" opacity=".35"/>')
    f = -1 if flip else 1
    return f'<g transform="translate({x},{y + 10 * math.sin(t * 3):.0f}) scale({s * f},{s})">{toon(g)}</g>'


def isles(x, y, s, t):
    """Archipiélago dibujado (islas libres, no un mapa): degradado, volcán, palmera y olas."""
    w = 6 * math.sin(t * 2)
    g = (f'<defs><linearGradient id="isl55" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9c46a"/>'
         f'<stop offset="1" stop-color="#a8742a"/></linearGradient><radialGradient id="sea55"><stop offset="0" '
         f'stop-color="#4cc9f0"/><stop offset="1" stop-color="#1b5e9a"/></radialGradient></defs>'
         f'<ellipse cx="0" cy="30" rx="340" ry="190" fill="url(#sea55)"/>'
         + ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#isl55)"/>'
                   for cx, cy, rx, ry in [(-200, -60, 60, 34), (-90, -100, 50, 28), (40, -70, 56, 30),
                                          (180, -20, 46, 26), (-160, 60, 70, 36), (40, 80, 64, 34), (190, 110, 40, 22)])
         + f'<path d="M10 80 l30 -60 l30 60 Z" fill="#6b4f3a"/><path d="M33 26 l7 -6 l7 6 Z" fill="#ff7a00"/>'
         f'<path d="M-160 50 q4 -40 10 -60" stroke="#6b4f3a" stroke-width="8" fill="none"/>'
         f'<path d="M-150 -10 q-30 -10 -50 10 M-150 -10 q30 -14 48 6 M-150 -10 q-10 -30 8 -40" stroke="#2f8a3a" '
         f'stroke-width="10" fill="none"/>'
         f'<path d="M-310 170 q30 -14 60 0 t60 0 t60 0 M70 180 q30 -14 60 0 t60 0 t60 0" stroke="#ffffff" '
         f'stroke-width="6" fill="none" opacity=".7"/>')
    return f'<g transform="translate({x},{y}) rotate({w:.1f}) scale({s})">{toon(g)}</g>'


def globe(x, y, s, t):
    """Trofeo genérico (copa dorada con degradado, asas, peana y destello): no es la Copa del Mundo."""
    g = (f'<defs><linearGradient id="cup55" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe58a"/>'
         f'<stop offset=".5" stop-color="#f4b400"/><stop offset="1" stop-color="#a86f00"/></linearGradient></defs>'
         f'<path d="M-110 -160 H110 Q110 0 0 40 Q-110 0 -110 -160 Z" fill="url(#cup55)"/>'
         f'<path d="M-110 -130 Q-180 -120 -160 -60 Q-140 -20 -90 -30" stroke="#d89a00" stroke-width="16" fill="none"/>'
         f'<path d="M110 -130 Q180 -120 160 -60 Q140 -20 90 -30" stroke="#d89a00" stroke-width="16" fill="none"/>'
         f'<rect x="-22" y="30" width="44" height="70" fill="url(#cup55)"/>'
         f'<rect x="-90" y="100" width="180" height="50" rx="10" fill="#2b2118"/>'
         f'<rect x="-60" y="112" width="120" height="24" rx="6" fill="#d9b24a"/>'
         f'<ellipse cx="-50" cy="-110" rx="18" ry="40" fill="#ffffff" opacity=".5"/>')
    spark = (f'<polygon points="150,-200 160,-176 186,-176 165,-160 173,-136 150,-150 127,-136 135,-160 114,-176 140,-176" '
             f'fill="#ffffff" opacity="{0.4 + 0.6 * abs(math.sin(t * 3)):.2f}"/>')
    return f'<g transform="translate({x},{y + 8 * math.sin(t * 3):.0f}) scale({s})">{toon(g)}{spark}</g>'


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="470" {FONT} font-size="165" fill="#ffd60a" stroke="#111" stroke-width="14" '
            f'paint-order="stroke">½ MILLÓN</text><text x="540" y="600" {FONT} font-size="110" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">HABITANTES</text>')
HOOK_BG = bg_stadium(night=True, seed=55) + HOOK_TXT


def hook_image(t, a):
    o = bubbles(t)
    o += player(540, 1335 + 6 * math.sin(t * 5), 1.15, face="joy", mouth=m(a), hands=((-170, -190), (170, -190)),
                pose="celebrate", **CPV)
    return o


def s0(t, a, W, D):  # gancho: "½ MILLÓN HABITANTES" desde el fotograma 0
    o = hook_image(t, a)
    ti = wa(W, ["Mundial", "clasificó"], D * 0.6)
    if t >= ti:
        o += board(540, 780, "¡AL MUNDIAL!", 0.3 + 0.55 * ease((t - ti) / 0.3), col="#3ddc97", w=900, fs=110)
    return o


def s1(t, a, W, D):  # islas en el Atlántico, nunca había ido
    o = bubbles(t, 14)
    o += isles(310, 860, 0.85, t)
    o += player(770, 1350 + 5 * math.sin(t * 4), 1.1, face="smile", mouth=m(a), hands=((-170, -120), (170, 200)), **CPV2)
    tp = wa(W, ["Cabo", "Verde"], D * 0.2)
    if t >= tp:
        o += board(540, 500, "CABO VERDE", 0.3 + 0.55 * ease((t - tp) / 0.3), col="#ffd60a", w=900, fs=110)
    tn = wa(W, ["nunca"], D * 0.7)
    if t >= tn:
        o += (f'<text x="310" y="1130" {FONT} font-size="76" fill="#ffffff" stroke="#111" stroke-width="9" '
              f'paint-order="stroke">0 MUNDIALES</text>')
    return o


def s2(t, a, W, D):  # Camerún, ocho Mundiales, y acabó por delante
    td = wa(W, ["delante"], D * 0.7)
    up = t >= td
    o = player(300, 1470, 1.05, face="joy" if up else "shock", mouth=m(a),
               pose="celebrate" if up else "stand", **CPV)
    o += player(790, 1470, 1.05, face="sad" if up else "smile", flip=True, pose="sad" if up else "stand", **CMR)
    t8 = wa(W, ["ocho"], D * 0.4)
    if t >= t8:
        o += (f'<text x="790" y="980" {FONT} font-size="110" fill="#ffd60a" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">8</text><text x="790" y="1040" {FONT} font-size="46" fill="#ffffff" stroke="#111" '
              f'stroke-width="7" paint-order="stroke">MUNDIALES</text>')
    o += (f'<text x="300" y="980" {FONT} font-size="110" fill="#ffd60a" stroke="#111" stroke-width="10" '
          f'paint-order="stroke">0</text><text x="300" y="1040" {FONT} font-size="46" fill="#ffffff" stroke="#111" '
          f'stroke-width="7" paint-order="stroke">MUNDIALES</text>')
    # tabla del grupo: 1.º y 2.º se cambian al decir "delante"
    k = ease((t - td) / 0.5) if up else 0
    ya, yb = 520 + 140 * (1 - k), 660 - 140 * (1 - k)
    o += (f'<rect x="170" y="420" width="740" height="330" rx="26" fill="#0d0f16" stroke="#ffd60a" stroke-width="8"/>'
          f'<text x="540" y="{ya + 40:.0f}" {FONT} font-size="66" fill="#4f8df5">{"1.º" if up else "2.º"} CABO VERDE</text>'
          f'<text x="540" y="{yb + 40:.0f}" {FONT} font-size="66" fill="#3ddc97">{"2.º" if up else "1.º"} CAMERÚN</text>')
    if up:
        o += shark(540, 830, 0.45, t)
    return o


def s3(t, a, W, D):  # 3-0 a Esuatini, fiesta
    tg = wa(W, ["celebró", "país"], D * 0.6)
    o = ''
    o += player(330, 1470 + 6 * math.sin(t * 5), 1.0, face="joy", mouth=m(a), pose="celebrate", **CPV2)
    o += player(810, 1480, 0.85, face="sad", flip=True, pose="sad", **SWZ)
    o += toon(ball_svg(570, 1700 - 60 * abs(math.sin(t * 4)), 70, rot=t * 90))
    if t >= tg:
        o += confetti(seed=551)
        o += globe(540, 1010, 0.7 * (0.4 + 0.6 * ease((t - tg) / 0.3)), t)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.45)
    if t < tc:
        o = bubbles(t)
        o += shark(540, 880, 0.9, t)
        o += player(540, 1420, 1.0, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **CPV)
        o += (f'<text x="540" y="430" {FONT} font-size="72" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿QUÉ SELECCIÓN PEQUEÑA</text><text x="540" y="530" {FONT} font-size="72" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">LLEGARÁ MÁS LEJOS?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_beach_sunset(), fn=s1),
    dict(bg=bg_stadium(night=False, seed=2025), fn=s2),
    dict(bg=bg_scoreboard("CABO VERDE", "ESUATINI", "3", "0", "#1d3fa8", "#e8b40f", note="PRAIA · 13-10-2025"), fn=s3),
    dict(bg=bg_stadium(night=True, seed=80), fn=s4),
]

META = dict(
    title="Medio millón de habitantes... y al Mundial",
    thumb="¡TIBURONES AL MUNDIAL!",
    description="Cabo Verde, un archipiélago del Atlántico de algo más de medio millón de habitantes, se clasificó por "
                "primera vez para un Mundial (2026): ganó 3-0 a Esuatini en Praia el 13 de octubre de 2025 y acabó "
                "primero de su grupo, por delante de Camerún. Locuras del fútbol #55.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #caboverde #mundial2026 #curiosidadesfutbol",
    tags=["Cabo Verde", "Cabo Verde Mundial", "Mundial 2026", "Cabo Verde Esuatini", "Tiburones Azules",
          "selección pequeña", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Qué selección pequeña llegará más lejos? Esta noche, la #56. Y vota la mascota del estadio en el episodio 5",
    related="Mi estadio ya tiene escudo (79/100)",
    made_for_kids=False,
)

facts = [
    ("Cabo Verde tiene algo más de medio millón de habitantes (525.000-550.000 según fuente) y nunca había jugado un "
     "Mundial",
     "Al Jazeera (14-10-2025, 'Cape Verde clinches historic first qualification'); ESPN Africa; theScore "
     "('2nd-smallest nation to qualify')",
     "verificado"),
    ("Se clasificó el 13-10-2025 ganando 3-0 a Esuatini en Praia",
     "Fox Sports/AP; Flashscore/Soccerway ('History written as Cape Verde beat Eswatini'); Al Jazeera",
     "verificado"),
    ("Acabó primero del grupo D por delante de Camerún (4 puntos), que tiene 8 Mundiales (récord africano)",
     "Al Jazeera; ESPN Africa; Fox Sports",
     "verificado"),
]
