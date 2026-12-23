"""LOCURAS DEL FÚTBOL #33 — Barbados 4-2 Granada (1994): se marcan un gol en propia a propósito para poder ganar.

Hecho histórico cerrado. Clasificación de la Copa del Caribe 1994, último partido de grupo (27-01-1994, estadio nacional
de Barbados). Barbados necesitaba ganar por dos goles para pasar. Regla especial del torneo: el gol de oro de la
prórroga valía doble. Barbados ganaba 2-0, Granada hizo el 2-1 al final y, en el minuto 87, Barbados se marcó en propia
(Sealy, tras pasarse el balón con su portero Stoute) para empatar 2-2 y forzar la prórroga. Granada intentó entonces
marcar en cualquiera de las dos porterías y Barbados tuvo que defender las dos. En la prórroga, gol de oro de Barbados
(Thorne): 4-2 y clasificado. La FIFA no sancionó a Barbados.
Evitado en voz: el minuto del 2-1 (83' según unas fuentes, "a siete del final" según otras; en voz "al final"), nombres
de los jugadores, edición del torneo (5.ª/6.ª según fuente) y si la regla se suprimió después.
Sin nombres extranjeros en voz ("Barbados" y "Granada" se leen igual en español).

CRECIMIENTO.md §11 (fórmula viral): situación imposible que se entiende sin saber de fútbol (marcar en tu portería
para ganar), "AUTOGOL" en grande desde el fotograma 0, 5 frases, objetivo 20-24 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Se metió un gol en propia... para ganar."          32  <- ELEGIDO: contradicción pura en 8 palabras, igual que
     el título; el bucle cierra con "...porque este equipo..." -> "Se metió un gol en propia...".
  2. "Un gol en propia era su única salida."             32  (sin el "para ganar", se entiende peor)
  3. "¿Marcarías en tu portería para ganar?"             34  (pregunta; menos chocante en el primer segundo)
Título + portada (title.py): "Se metió un gol en propia… para ganar" (37 car., 94/100) + "AUTOGOL A PROPÓSITO".
Cierre del canal (ESTADIO.md): en la última frase, al decir "comenta", aparece la barra del estadio (44/50, curl del
23/12/2026) con "¡Comenta y sales en la grada!" (~2 s); desaparece en los últimos 0,35 s para que el bucle empalme
con la imagen del gancho.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_neon_city
from core import ease, wt, confetti_fall

TAG = "LOCURAS DEL FÚTBOL #33"
SUBS, GOAL = 44, 50  # suscriptores (curl 23/12/2026) y meta del césped

LINES = [
    "Se metió un gol en propia... para ganar.",
    "Mil novecientos noventa y cuatro: Barbados tiene que ganar a Granada por dos goles... y en la prórroga, el gol de oro vale doble.",
    "Van dos a uno y quedan tres minutos: un defensa de Barbados la mete en su propia portería. ¡Dos a dos!",
    "Granada intenta marcar en cualquier portería... ¡y Barbados tiene que defender las dos!",
    "En la prórroga, gol de oro: cuatro a dos y Barbados pasa. ¿Genialidad o trampa? Comenta y sales en la grada... porque este equipo...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos: Barbados azul y amarillo, Granada rojo y verde.
BAR = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#1d4ed8", shorts="#ffd60a", num="4", numcol="#ffd60a")
BAR_GK = dict(skin="brown", hair="short", haircol="#111111", shirt="#ffd60a", shorts="#111111", num="1", numcol="#111111")
GRE = dict(skin="dark", hair="curly", haircol="#111111", shirt="#d62828", shorts="#15803d", num="9", numcol="#ffd60a")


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


def goal_frame(x, y, s=1.0, flip=False):
    """Portería vista de frente (red incluida)."""
    net = "".join(f'<line x1="{-150 + i * 30}" y1="-160" x2="{-150 + i * 30}" y2="0" stroke="#ffffff" stroke-width="2" opacity=".6"/>'
                  for i in range(11))
    net += "".join(f'<line x1="-150" y1="{-160 + j * 32}" x2="150" y2="{-160 + j * 32}" stroke="#ffffff" stroke-width="2" opacity=".6"/>'
                   for j in range(6))
    return (f'<g transform="translate({x},{y}) scale({-s if flip else s:.2f},{s:.2f})">{net}'
            f'<path d="M-150 0 V-160 H150 V0" stroke="#ffffff" stroke-width="12" fill="none"/></g>')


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


# Cifra/imposible en grande desde el fotograma 0 (en el fondo: sin fundido). 170 px para que quepa "AUTOGOL".
HOOK_TXT = (f'<text x="540" y="470" {FONT} font-size="170" fill="#ffd60a" stroke="#111" stroke-width="12" '
            f'paint-order="stroke">AUTOGOL</text><text x="540" y="590" {FONT} font-size="84" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">...PARA GANAR</text>')


def hook_image(t, a):
    """El defensa de Barbados, de espaldas a su propia portería, chuta hacia ella; el portero alucina."""
    o = goal_frame(540, 1330, 1.25)
    o += player(560, 1380, 0.3, face="shock", **BAR_GK)
    o += player(300, 1640, 0.42, face="joy", mouth=m(a), hands=((-150, 240), (170, -120 + 25 * math.sin(t * 6))), **BAR)
    bx = 420 + 140 * ((t * 0.9) % 1.0)
    by = 1600 - 260 * ((t * 0.9) % 1.0)
    return o + ball_svg(bx, by, 40, rot=t * 360)


def s0(t, a, W, D):  # gancho: "AUTOGOL" en grande ya en el fotograma 0 (big)
    o = hook_image(t, a)
    tg = wa(W, ["ganar"], D * 0.7)
    if t >= tg:
        o += board(800, 1100, "¡PARA GANAR!", 0.3 + 0.45 * ease((t - tg) / 0.3), col="#3ddc97", w=760, fs=90)
    return o


def s1(t, a, W, D):  # la cuenta: tiene que ganar por 2; el gol de oro vale doble
    t2 = wa(W, ["dos goles", "goles"], D * 0.45)
    to = wa(W, ["oro"], D * 0.8)
    o = player(270, 1620, 0.4, face="smile", mouth=m(a) if t < to else None, **BAR)
    o += player(810, 1620, 0.4, face="smile", flip=True, **GRE)
    if t >= t2:
        o += board(540, 1050, "GANAR POR 2", 0.3 + 0.5 * ease((t - t2) / 0.3), w=820, fs=104)
    if t >= to:
        k = ease((t - to) / 0.35)
        o += (f'<g transform="translate(540,1330) scale({0.3 + 0.7 * k:.2f})"><circle r="120" fill="#ffd60a" stroke="#b8860b" '
              f'stroke-width="12"/><text x="0" y="-10" {FONT} font-size="44" fill="#111">GOL DE ORO</text>'
              f'<text x="0" y="60" {FONT} font-size="72" fill="#d62828">x2</text></g>')
    return o


def s2(t, a, W, D):  # 2-1, quedan 3 minutos; autogol -> 2-2
    tp = wa(W, ["propia"], D * 0.6)
    o = goal_frame(540, 1360, 1.1)
    o += player(560, 1400, 0.27, face="shock" if t >= tp else "smile", **BAR_GK)
    if t < tp:
        o += player(330, 1650, 0.4, face="smile", mouth=m(a), **BAR) + ball_svg(420, 1760, 38, rot=t * 200)
    else:
        k = min(1.0, (t - tp) / 0.5)
        o += player(330, 1650, 0.4, face="joy", mouth=m(a), pose="celebrate", **BAR)
        o += ball_svg(420 + 160 * k, 1700 - 400 * k, 38 - 10 * k, rot=t * 500)
        o += board(540, 1040, "2 - 2", 0.3 + 0.6 * ease((t - tp) / 0.3), w=560, fs=150)
    return o


def s3(t, a, W, D):  # Granada ataca las dos porterías; Barbados defiende las dos
    td = wa(W, ["defender", "dos!"], D * 0.6)
    o = goal_frame(170, 1500, 0.7) + goal_frame(910, 1500, 0.7)
    o += '<path d="M330 1300 L250 1300 M250 1300 l30 -24 M250 1300 l30 24" stroke="#ffd60a" stroke-width="12" fill="none"/>'
    o += '<path d="M750 1300 L830 1300 M830 1300 l-30 -24 M830 1300 l-30 24" stroke="#ffd60a" stroke-width="12" fill="none"/>'
    gx = 540 + 150 * math.sin(t * 2.4)
    o += player(gx, 1640, 0.4, face="joy", mouth=m(a) if t < td else None, flip=math.cos(t * 2.4) < 0, **GRE)
    o += ball_svg(gx + 90 * (1 if math.cos(t * 2.4) >= 0 else -1), 1770, 34, rot=t * 400)
    if t >= td:
        o += player(220, 1600, 0.3, face="shock", mouth=m(a), **BAR)
        o += player(860, 1600, 0.3, face="shock", flip=True, **dict(BAR, num="5"))
        o += board(540, 1060, "¡DEFIENDE LAS DOS!", 0.3 + 0.45 * ease((t - td) / 0.3), col="#ff7a00", w=1000, fs=80)
    return o


def s4(t, a, W, D):  # 4-2 (marcador del fondo); al decir "comenta", la barra del estadio; bucle: termina en el gancho
    tc = wa(W, ["comenta"], D * 0.62)
    if t < tc:
        o = player(540, 1660, 0.42, face="joy", mouth=m(a), pose="celebrate", tilt=6 * math.sin(t * 7), **BAR)
        o += (f'<text x="540" y="420" {FONT} font-size="92" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿GENIALIDAD</text><text x="540" y="530" {FONT} font-size="92" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">O TRAMPA?</text>')
        return o + confetti_fall(t, seed=33, n=60)
    o = HOOK_BG + hook_image(t, a)  # tapa el marcador: el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc)
    return o


HOOK_BG = bg_stadium(night=True, seed=33) + HOOK_TXT

SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_neon_city(seed=94), fn=s1, h="Barbados - Granada", sub="Copa del Caribe 1994"),
    dict(bg=bg_stadium(night=False, seed=7), fn=s2, h="Quedan 3 minutos", sub="Barbados 2 - Granada 1"),
    dict(bg=bg_pitch(), fn=s3, h="¡Granada ataca", sub="las dos porterías!"),
    dict(bg=bg_scoreboard("BARBADOS", "GRANADA", "4", "2", "#1d4ed8", "#d62828", "PRÓRROGA · GOL DE ORO"), fn=s4),
]

META = dict(
    title="Se metió un gol en propia… para ganar",
    thumb="AUTOGOL A PROPÓSITO",
    description="Copa del Caribe 1994: Barbados necesitaba ganar a Granada por dos goles y el gol de oro de la prórroga "
                "valía doble. Con 2-1 y tres minutos por jugar, Barbados se marcó en propia a propósito para forzar la "
                "prórroga... y Granada acabó intentando marcar en las dos porterías. Locuras del fútbol #33.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #autogol #barbados #curiosidadesfutbol",
    tags=["Barbados Granada 1994", "autogol a propósito", "gol en propia puerta", "gol de oro doble",
          "partido más raro de la historia", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Genialidad o trampa? Barbados se marcó en propia... para ganar. Esta noche, otra locura. Y comenta: sales "
           "en la grada del estadio",
    related="Un estadio que crece con cada suscriptor",
    made_for_kids=False,
)

facts = [
    ("Barbados-Granada (clasificación de la Copa del Caribe 1994, 27-01-1994): Barbados necesitaba ganar por dos goles y "
     "el gol de oro de la prórroga valía doble",
     "These Football Times ('The day scoring own goals was the only way to win an international football match', 2019); "
     "Mental Floss ('The Strangest Soccer Match Ever Played'); Sportskeeda; Planet Football (vía buscador, 23/12)",
     "pendiente"),
    ("Con 2-1 a favor, en el minuto 87, un defensa de Barbados marcó en propia a propósito (2-2) para forzar la prórroga",
     "These Football Times; Planet Football ('When Barbados & Grenada both tried to score deliberate own goals'); "
     "Mental Floss (vía buscador). Minuto del 2-1 omitido (83' o 'a siete del final' según fuente)",
     "pendiente"),
    ("Granada intentó marcar en cualquiera de las dos porterías y Barbados defendió las dos",
     "Mental Floss; These Football Times; Sportskeeda ('one team tries to score at both ends...') (vía buscador)",
     "pendiente"),
    ("Barbados marcó el gol de oro en la prórroga: 4-2 y se clasificó",
     "These Football Times; Mental Floss; Marginal Revolution (2010) (vía buscador)",
     "pendiente"),
]
