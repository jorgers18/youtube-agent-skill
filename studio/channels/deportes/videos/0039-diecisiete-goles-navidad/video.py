"""LOCURAS DEL FÚTBOL #39 — Tranmere 13-4 Oldham (26-12-1935): 17 goles y 9 de Bunny Bell.

Hecho histórico cerrado. Tranmere Rovers 13-4 Oldham Athletic (Tercera Norte inglesa, Prenton Park, 26-12-1935).
Al descanso, 8-1. Bunny Bell marca 9 y falla un penalti. 17 goles: récord de goles en un partido de la Football League.
Evitado en voz: "récord" (Bell tuvo el individual menos de 4 meses: Joe Payne marcó 10 en abril de 1936), el 4-1 del
Oldham el día de Navidad (detalle de una sola fuente leída), público y minuto del penalti.
Fonética en LINES: "Tránmer", "Óldam", "Bani Bel". En pantalla, nombres originales.

CRECIMIENTO.md §11: cifra absurda (17 goles, 9 de uno), "17" enorme desde el fotograma 0, 5 frases, ~60 palabras,
objetivo 20-24 s, primera frase = título en voz. Tema navideño (26-12, día después de Navidad).
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Diecisiete goles en un partido... y nueve de un solo jugador."  <- ELEGIDO: cifra en la 1.ª palabra + segunda
     cifra imposible; bucle: "...porque aquel día hubo..." -> "Diecisiete goles...".
  2. "Un delantero metió nueve goles en Navidad... y falló un penalti."  (la cifra grande llega después)
  3. "¿Cuántos goles caben en un partido?"                               (pregunta floja)
Título + portada (title.py): "17 goles en un partido: 9 de un solo jugador" (44 car.) + "¡Y FALLÓ UN PENALTI!".
Cierre del canal (ESTADIO.md): al decir "comenta", barra del estadio (45/50) con "¡Comenta y sales en la grada!";
desaparece en los últimos 0,35 s para que el bucle empalme con la imagen del gancho.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #39"
SUBS, GOAL = 45, 50  # suscriptores y meta del césped

LINES = [
    "Diecisiete goles en un partido... y nueve de un solo jugador.",
    "Inglaterra, el día después de Navidad de mil novecientos treinta y cinco: Tránmer contra Óldam.",
    "Al descanso ya van ocho a uno, y el delantero Bani Bel no para de marcar.",
    "Final: Tránmer trece, Óldam cuatro. Bel mete nueve... ¡y encima falla un penalti!",
    "¿Cuántos has metido tú en un partido? Comenta y sales en la grada... porque aquel día hubo...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos: Tranmere blanco y azul, Oldham azul y blanco.
TRA = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#ffffff", shorts="#1f3c88", num="9", numcol="#1f3c88")
OLD = dict(skin="light", hair="short", haircol="#6b4a2a", shirt="#1f5fbf", shorts="#ffffff", num="1", numcol="#ffffff")


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper writes numbers as digits, so pass both forms)."""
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
    """Cierre del canal: barra del estadio + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL ESTADIO DE LA AFICIÓN</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · CÉSPED</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


def snow(t, seed=0):
    o = ""
    for i in range(40):
        x = (i * 97 + seed) % 1080 + 20 * math.sin(t * 1.5 + i)
        y = (i * 211 + 120 * t * (1 + i % 3)) % 1920
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{6 + i % 4}" fill="#ffffff" opacity=".8"/>'
    return o


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="620" {FONT} font-size="170" fill="#ffd60a" stroke="#111" stroke-width="14" '
            f'paint-order="stroke">17 GOLES</text><text x="540" y="740" {FONT} font-size="68" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">¡9 DE UN SOLO JUGADOR!</text>')
HOOK_BG = bg_stadium(night=True, seed=39) + HOOK_TXT


def balls_row(n, y=1200, r=38):
    return "".join(ball_svg(130 + (j % 9) * 102, y + (j // 9) * 96, r, old=True) for j in range(n))


def hook_image(t, a):
    o = snow(t)
    o += player(330, 1650 + 8 * math.sin(t * 5), 0.42, face="smile", mouth=m(a), hands=((-170, -210), (170, -210)), **TRA)
    o += player(780, 1650, 0.38, face="sad", flip=True, **OLD)
    return o


def s0(t, a, W, D):  # gancho: "17 GOLES" ya en el fotograma 0
    o = hook_image(t, a)
    tj = wa(W, ["jugador"], D * 0.75)
    if t >= tj:
        o += board(540, 1040, "¡NUEVE!", 0.3 + 0.55 * ease((t - tj) / 0.3), col="#ff3b1f", w=640, fs=120)
    return o


def s1(t, a, W, D):  # 26-12-1935: Tranmere contra Oldham
    tt = wa(W, ["Tránmer", "Tranmere", "Tranmer"], D * 0.7)
    o = snow(t, 30)
    o += board(540, 900, "26-12-1935", 0.8, col="#ffffff", w=720, fs=110)
    o += player(280, 1640, 0.4, face="smile", mouth=m(a), ball=True, **TRA)
    o += player(800, 1640, 0.4, face="smile", flip=True, **OLD)
    if t >= tt:
        o += board(540, 1150, "TRANMERE - OLDHAM", 0.3 + 0.45 * ease((t - tt) / 0.3), col="#ffd60a", w=1100, fs=84)
    return o


def s2(t, a, W, D):  # descanso 8-1; Bell no para
    tb = wa(W, ["Bel", "Bell", "marcar"], D * 0.6)
    o = board(540, 880, "DESCANSO: 8-1", 0.8, col="#ffffff", w=1000, fs=110)
    o += player(300, 1650 + 10 * math.sin(t * 6), 0.42, face="smile", mouth=m(a), hands=((-170, -210), (170, -210)),
                **TRA)
    o += player(790, 1650, 0.38, face="shock", flip=True, **OLD)
    n = int(min(8, max(0, (t - 0.3) / 0.25)))
    o += balls_row(n, 1150)
    if t >= tb:
        o += board(540, 1380, "BUNNY BELL", 0.3 + 0.4 * ease((t - tb) / 0.3), col="#ffd60a", w=820, fs=96)
    return o


def s3(t, a, W, D):  # 13-4; Bell 9 goles... y falla un penalti
    tn = wa(W, ["nueve", "9"], D * 0.45)
    tp = wa(W, ["penalti", "penalty"], D * 0.8)
    n = int(min(9, max(0, (t - tn + 0.6) / 0.08))) if t >= tn - 0.6 else 0
    o = player(300, 1650, 0.42, face="shock" if t >= tp else "smile", mouth=m(a), **TRA)
    o += balls_row(n, 1150)
    o += board(540, 880, f"BELL: {n}", 0.85, col="#ffd60a", w=640, fs=130)
    if t >= tp:
        k = ease((t - tp) / 0.8)
        o += ball_svg(560 + 420 * k, 1600 - 700 * k, 40, old=True, rot=720 * k)  # el penalti se va fuera
        o += board(680, 1430, "¡FUERA!", 0.3 + 0.4 * ease((t - tp) / 0.3), col="#ff3b1f", w=560, fs=110)
    return o


def s4(t, a, W, D):  # marcador 13-4 (ganador primero); al decir "comenta", barra del estadio; bucle: gancho
    tc = wa(W, ["comenta"], D * 0.5)
    if t < tc:
        o = player(540, 1700, 0.38, face="smile", mouth=m(a), ball=True, **TRA)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿CUÁNTOS HAS</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">METIDO TÚ?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # tapa el marcador: el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=1935), fn=s1, h="Navidad de 1935", sub="Tranmere - Oldham"),
    dict(bg=bg_stadium(night=True, seed=81), fn=s2, h="Al descanso"),
    dict(bg=bg_pitch(), fn=s3, h="Nueve de uno"),
    dict(bg=bg_scoreboard("TRANMERE", "OLDHAM", "13", "4", "#1f3c88", "#1f5fbf", "26-12-1935 · 17 GOLES"), fn=s4),
]

META = dict(
    title="17 goles en un partido: 9 de un solo jugador",
    thumb="¡Y FALLÓ UN PENALTI!",
    description="26 de diciembre de 1935, Inglaterra: Tranmere Rovers 13, Oldham Athletic 4. Al descanso ya iban 8-1 y "
                "el delantero Bunny Bell marcó nueve goles... y aún falló un penalti. Son los 17 goles del partido con "
                "más goles de la historia de la liga inglesa. Locuras del fútbol #39.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #navidad #boxingday #tranmere #curiosidadesfutbol",
    tags=["Tranmere 13-4 Oldham", "Bunny Bell", "nueve goles", "Boxing Day 1935", "fútbol en Navidad",
          "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuántos goles has metido tú en un partido? Esta noche, otra locura. Y comenta: sales en la grada del estadio",
    related="Ya hay 4 aficionados en mi estadio",
    made_for_kids=False,
)

facts = [
    ("Tranmere Rovers 13-4 Oldham Athletic, 26-12-1935 (Tercera División Norte); 8-1 al descanso",
     "Wikipedia 'Bunny Bell'; 11v11 ('Goal blitz: the highest-scoring matches in English league history'); "
     "ryanferguson.co.uk ('Bunny Bell and the triple hat-trick of 1935') (vía buscador, 25/12)",
     "verificado"),
    ("Bunny Bell marcó 9 goles y falló un penalti en ese partido",
     "Wikipedia 'Bunny Bell'; ryanferguson.co.uk; efcheritagesociety.com ('Bunny: the Robert Bell story') (vía buscador)",
     "verificado"),
    ("17 goles: el partido con más goles de la Football League (solo en descripción, no en voz)",
     "11v11 ('Goal blitz'); Wikipedia 'Bunny Bell'", "verificado"),
]
