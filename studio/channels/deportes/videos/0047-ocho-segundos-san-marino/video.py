"""LOCURAS DEL FÚTBOL #47 — San Marino marcó a Inglaterra a los 8 segundos (17-11-1993).

San Marino 1-7 Inglaterra (clasificación para el Mundial 1994, Stadio Renato Dall'Ara, Bolonia, 17-11-1993): Davide
Gualtieri roba un pase atrás corto de Stuart Pearce y marca a los 8,3 s. Fue el gol más rápido de la historia de los
Mundiales (clasificación o fase final) hasta Benteke (7 s, Gibraltar-Bélgica, 10-10-2016): unos 23 años.
Inglaterra ganó 7-1 pero se quedó sin Mundial (Países Bajos ganó en Polonia).
Evitado en voz: "8,3" exacto (algunas fuentes redondean a 8), goleadores ingleses, último partido de Graham Taylor.

CRECIMIENTO.md §11 y §13 ("la cenicienta / selección pequeña"): "8 SEGUNDOS" enorme desde el fotograma 0, 5 frases,
~60 palabras, 19-23 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Ocho segundos: San Marino marcó a Inglaterra."              <- ELEGIDO: cifra en la 1.ª palabra; bucle "...solo fueron..."
  2. "La selección más débil de Europa humilló a Inglaterra."      (sin cifra, "humilló" exagera: perdieron 1-7)
  3. "¿Cuánto tardó San Marino en marcarle a Inglaterra?"          (pregunta, cifra escondida)
Título + portada (title.py): "8 segundos: San Marino marcó a Inglaterra" (41 car.) + "¡GOL ANTES DE TOCARLA!".
Cierre del canal (ESTADIO.md): barra 72/100, "FALTAN 28" (porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, confetti
from core import ease, wt

SUBS, GOAL = 72, 100  # suscriptores y siguiente meta (porterías y banquillos)
TAG = "LOCURAS DEL FÚTBOL #47"

LINES = [
    "Ocho segundos: San Marino marcó a Inglaterra.",
    "San Marino, una de las selecciones más débiles del mundo, jugaba contra Inglaterra en 1993, y un pase atrás se quedó corto.",
    "Gualtieri la robó y marcó a los ocho segundos: el gol más rápido de un partido de Mundial, contando la clasificación, durante veintitrés años.",
    "Inglaterra remontó y ganó siete a uno... pero aun así se quedó sin Mundial.",
    "¿Qué selección pequeña te ha sorprendido más? Comenta y sales en la grada... porque solo fueron...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
SMR = dict(skin="light", hair="short", haircol="#2b1d14", shirt="#60a5fa", shorts="#ffffff", num="9", numcol="#ffffff")
ENG = dict(skin="light", hair="buzz", haircol="#6b4226", shirt="#ffffff", shorts="#1e3a8a", num="3", numcol="#1e3a8a")
GKE = dict(skin="light", hair="short", haircol="#111111", shirt="#facc15", shorts="#111111", num="1", numcol="#111111")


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
    """Cierre del canal: barra del estadio 72/100 + 'faltan 28' + '¡Comenta y sales en la grada!'."""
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


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="560" {FONT} font-size="300" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">8</text><text x="540" y="690" {FONT} font-size="104" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">SEGUNDOS</text>')
HOOK_BG = bg_stadium(night=True, seed=47) + HOOK_TXT


def clock(x, y, sec, s=1.0):
    ang = sec / 60 * 360
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><circle r="110" fill="#ffffff" stroke="#111" stroke-width="12"/>'
            f'<line x1="0" y1="0" x2="0" y2="-85" stroke="#e63946" stroke-width="10" stroke-linecap="round" '
            f'transform="rotate({ang:.0f})"/><circle r="12" fill="#111"/>'
            f'<text x="0" y="170" {FONT} font-size="60" fill="#ffd60a" stroke="#111" stroke-width="6" '
            f'paint-order="stroke">{sec:.0f} s</text></g>')


def hook_image(t, a):
    return player(540, 1690 + 4 * math.sin(t * 5), 0.42, face="joy", mouth=m(a), hands=((-170, -180), (170, -180)),
                  pose="celebrate", **SMR)


def s0(t, a, W, D):  # gancho: "8 SEGUNDOS" desde el fotograma 0
    o = hook_image(t, a)
    tm = wa(W, ["inglaterra"], D * 0.6)
    if t >= tm:
        o += board(540, 900, "¡A INGLATERRA!", 0.3 + 0.5 * ease((t - tm) / 0.3), col="#3ddc97", w=1000, fs=100)
    return o


def s1(t, a, W, D):  # San Marino, de las más débiles; 1993; pase atrás corto
    o = board(540, 720, "SAN MARINO", 0.75, col="#60a5fa", w=900, fs=120)
    tp = wa(W, ["pase", "corto"], D * 0.7)
    o += player(260, 1700, 0.36, face="smile", mouth=m(a), **SMR)
    if t < tp:
        o += player(800, 1700, 0.36, face="smile", flip=True, **ENG)
        o += ball_svg(700, 1640, 30, rot=t * 100)
    else:
        k = ease((t - tp) / 0.8)
        o += player(800, 1700, 0.36, face="shock", flip=True, **ENG)
        o += ball_svg(700 - 250 * k, 1640 + 20 * math.sin(k * math.pi), 30, rot=t * 400)
        o += board(540, 960, "PASE ATRÁS... ¡CORTO!", 0.3 + 0.4 * ease((t - tp) / 0.3), col="#e63946", w=1300, fs=90)
    return o


def s2(t, a, W, D):  # Gualtieri roba y marca a los 8 s; récord 23 años
    sec = min(8.0, t / max(0.1, D * 0.45) * 8)
    o = clock(820, 820, sec, 0.9)
    phase = min(1.0, t / (D * 0.45))
    o += player(260 + 300 * phase, 1600, 0.38, face="joy" if phase >= 1 else "smile", mouth=m(a), **SMR)
    o += ball_svg(380 + 500 * phase, 1520 - 80 * math.sin(phase * math.pi), 30, rot=t * 600)
    o += player(900, 1620, 0.34, face="shock", flip=True, tilt=-20 * phase, **GKE)
    tr = wa(W, ["rápido", "récord"], D * 0.6)
    if t >= tr:
        o += board(540, 1060, "RÉCORD 23 AÑOS", 0.3 + 0.35 * ease((t - tr) / 0.3), col="#ffd60a", w=1100, fs=100)
        o += confetti(seed=47)
    return o


def s3(t, a, W, D):  # 7-1 ... y sin Mundial
    o = player(540, 1700, 0.42, face="sad" if t > D * 0.6 else "smile", mouth=m(a), **ENG)
    tm = wa(W, ["mundial", "sin"], D * 0.65)
    if t >= tm:
        o += board(540, 900, "¡Y SIN MUNDIAL!", 0.3 + 0.5 * ease((t - tm) / 0.3), col="#e63946", w=1050, fs=100)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **SMR)
        o += (f'<text x="540" y="430" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿QUÉ SELECCIÓN</text><text x="540" y="530" {FONT} font-size="80" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">PEQUEÑA TE SORPRENDIÓ?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=1993), fn=s1, h="Bolonia, 1993", sub="camino del Mundial 94"),
    dict(bg=bg_pitch(), fn=s2, h="Davide Gualtieri"),
    dict(bg=bg_scoreboard("S. MARINO", "INGLATERRA", "1", "7", "#60a5fa", "#ffffff", "FINAL"), fn=s3),
    dict(bg=bg_stadium(night=True, seed=72), fn=s4),
]

META = dict(
    title="8 segundos: San Marino marcó a Inglaterra",
    thumb="¡GOL ANTES DE TOCARLA!",
    description="17 de noviembre de 1993, Bolonia: San Marino, una de las selecciones más débiles del mundo, recibe a "
                "Inglaterra en la clasificación para el Mundial 94. Un pase atrás de Stuart Pearce se queda corto, Davide "
                "Gualtieri lo roba y marca a los 8 segundos: el gol más rápido de un partido de Mundial (contando la clasificación) hasta "
                "2016 (Benteke). Inglaterra ganó 7-1... y aun así se quedó sin Mundial. Locuras del fútbol #47.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #sanmarino #inglaterra #curiosidadesfutbol",
    tags=["San Marino", "San Marino Inglaterra", "Davide Gualtieri", "gol más rápido", "gol 8 segundos",
          "Mundial 1994", "selección más débil", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Qué selección pequeña te ha sorprendido más? Esta noche, la #48. Mañana, episodio 4 del estadio: vota el "
           "color de la camiseta y sales en la grada",
    related="Mi estadio ya tiene nombre (71/100)",
    made_for_kids=False,
)

facts = [
    ("San Marino 1-7 Inglaterra (clasificación Mundial 1994, Bolonia, 17-11-1993): Davide Gualtieri marca a los 8,3 s "
     "tras un pase atrás corto de Stuart Pearce; Inglaterra se quedó sin Mundial",
     "UEFA.com ('The goal San Marino will never forget' y 'England v San Marino background'); FourFourTwo (entrevista "
     "a Gualtieri); The FA ('Gualtieri stuns England'); FSGC (federación de San Marino, 30.º aniversario) (vía buscador, 29/12)",
     "verificado"),
    ("Fue el gol más rápido de la historia de los Mundiales (clasificación o fase final) hasta Benteke, 7 s ante "
     "Gibraltar el 10-10-2016",
     "Guinness WR 446584 ('Fastest goal scored in a FIFA World Cup qualifier'); UEFA.com; NZ Herald (vía buscador, 29/12)",
     "verificado"),
]
