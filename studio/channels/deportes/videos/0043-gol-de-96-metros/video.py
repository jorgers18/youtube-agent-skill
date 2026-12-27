"""LOCURAS DEL FÚTBOL #43 — Un portero marca desde su área: 96 metros (Cheltenham 1-1 Newport County, 19-1-2021).

Tom King (Newport County, League Two) saca de puerta desde su área con el viento a favor; el balón cruza todo el campo
y supera al portero del Cheltenham (Joshua Griffiths). Guinness lo homologa el 21-1-2021: 96,01 m, el gol más largo;
récord anterior, Asmir Begovic (Stoke-Southampton, 2013), 91,9 m.
Evitado en voz: si botó o no antes de entrar, minuto, nombres (fonética si hiciera falta: "Tom Kin", "Niúport").

CRECIMIENTO.md §11: cifra absurda, "96 METROS" enorme desde el fotograma 0, 5 frases, ~55 palabras, 18-22 s,
primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Noventa y seis metros: un portero marcó desde su área."   <- ELEGIDO: cifra en la 1.ª palabra; bucle "...porque fueron..."
  2. "Un portero sacó de puerta... y marcó."                     (sin cifra)
  3. "¿Cuál es el gol más largo de la historia?"                  (pregunta floja)
Título + portada (title.py): "96 metros: un portero marcó desde su área" (41 car.) + "¡GOL DE PORTERÍA A PORTERÍA!".
Cierre del canal (ESTADIO.md): barra 67/100 (próxima meta: porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

SUBS, GOAL = 67, 100  # suscriptores y siguiente meta (porterías y banquillos)
TAG = "LOCURAS DEL FÚTBOL #43"

LINES = [
    "Noventa y seis metros: un portero marcó desde su área.",
    "Inglaterra, enero de dos mil veintiuno: saca de puerta con el viento a favor.",
    "El balón cruza todo el campo y se cuela por encima del otro portero.",
    "Los récords Guínes lo midieron: noventa y seis metros, el gol más largo de la historia.",
    "¿Desde dónde marcaste tu mejor gol? Comenta y sales en la grada... porque fueron...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
GK = dict(skin="light", hair="buzz", haircol="#3a2a1a", shirt="#ffb703", shorts="#111111", num="1", numcol="#111111")
GK2 = dict(skin="tan", hair="short", haircol="#111111", shirt="#7b2cbf", shorts="#ffffff", num="1", numcol="#ffffff")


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
    """Cierre del canal: barra del estadio + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL ESTADIO DE LA AFICIÓN</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · PORTERÍAS</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="600" {FONT} font-size="230" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">96</text><text x="540" y="740" {FONT} font-size="120" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">METROS</text>')
HOOK_BG = bg_stadium(night=True, seed=43) + HOOK_TXT


def flight(t, x0=180, y0=1640, x1=900, y1=860, h=520, period=1.6):
    """Balón en parábola, en bucle."""
    p = (t % period) / period
    x = x0 + (x1 - x0) * p
    y = y0 + (y1 - y0) * p - h * 4 * p * (1 - p)
    return ball_svg(x, y, 34, rot=t * 400)


def hook_image(t, a):
    o = flight(t)
    o += player(300, 1650 + 4 * math.sin(t * 5), 0.42, face="joy", mouth=m(a), hands=((-170, -180), (170, -180)), **GK)
    return o


def s0(t, a, W, D):  # gancho: "96 METROS" desde el fotograma 0
    o = hook_image(t, a)
    tp = wa(W, ["portero"], D * 0.4)
    if t >= tp:
        o += board(540, 960, "¡Y ERA EL PORTERO!", 0.3 + 0.5 * ease((t - tp) / 0.3), col="#3ddc97", w=1200, fs=100)
    return o


def s1(t, a, W, D):  # Inglaterra 2021, saque de puerta con viento
    tv = wa(W, ["viento"], D * 0.7)
    o = board(540, 640, "INGLATERRA · 2021", 0.75, col="#ffffff", w=1150, fs=96)
    if t >= tv:
        k = ease((t - tv) / 0.3)
        o += board(540, 870, "VIENTO A FAVOR", 0.3 + 0.45 * k, col="#8ecae6", w=1150, fs=96)
        for i in range(5):  # rachas de viento
            x = (t * 900 + i * 230) % 1300 - 150
            o += f'<path d="M{x:.0f} {1000 + i * 60} q60 -30 120 0 t120 0" stroke="#ffffff" stroke-width="10" fill="none" opacity=".6"/>'
    kick = wa(W, ["saca"], D * 0.4)
    o += player(330, 1650, 0.44, face="smile", mouth=m(a), pose="stand", **GK)
    if t >= kick:
        p = min(1.0, (t - kick) / 1.2)
        o += ball_svg(430 + 500 * p, 1780 - 700 * p * (2 - p), 34, rot=t * 400)
    else:
        o += ball_svg(430, 1780, 34)
    return o


def s2(t, a, W, D):  # cruza el campo y supera al otro portero
    tc = wa(W, ["cuela"], D * 0.6)
    o = player(760, 1620, 0.42, face="shock" if t >= tc else "smile", flip=True, mouth=m(a),
               hands=((-150, -230), (150, -230)) if t >= tc else None, **GK2)
    p = min(1.0, t / max(tc + 0.3, 0.5))
    x = 100 + 700 * p
    y = 600 + 1000 * p - 420 * 4 * p * (1 - p) * 0.6
    o += ball_svg(x, y, 34, rot=t * 400)
    if t >= tc:
        o += board(540, 700, "¡GOOOL!", 0.3 + 0.6 * ease((t - tc) / 0.3), col="#3ddc97", w=800, fs=140)
    return o


def s3(t, a, W, D):  # Guinness: 96,01 m, el gol más largo
    tm = wa(W, ["noventa"], D * 0.45)
    o = board(540, 640, "RÉCORD GUINNESS", 0.8, col="#ffffff", w=1100, fs=96)
    if t >= tm:
        k = ease((t - tm) / 1.0)
        o += board(540, 900, f"{96.01 * k:.2f} m".replace(".", ","), 0.4 + 0.5 * ease((t - tm) / 0.3), col="#ffd60a", w=900, fs=140)
    th = wa(W, ["historia"], D * 0.85)
    if t >= th:
        o += board(540, 1150, "EL GOL MÁS LARGO", 0.3 + 0.45 * ease((t - th) / 0.3), col="#3ddc97", w=1200, fs=96)
    o += player(540, 1720, 0.38, face="joy", mouth=m(a), pose="celebrate", **GK)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **GK)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿DESDE DÓNDE</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">FUE TU MEJOR GOL?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2021), fn=s1, h="Saque de puerta", sub="Inglaterra, enero de 2021"),
    dict(bg=bg_pitch(), fn=s2, h="¡Hasta la otra portería!"),
    dict(bg=bg_stadium(night=True, seed=9601), fn=s3, h="Récord del mundo"),
    dict(bg=bg_scoreboard("KING 2021", "BEGOVIC 2013", "96", "92", "#ffb703", "#7b2cbf", "METROS: GOLES MÁS LARGOS"), fn=s4),
]

META = dict(
    title="96 metros: un portero marcó desde su área",
    thumb="¡GOL DE PORTERÍA A PORTERÍA!",
    description="Inglaterra, 19 de enero de 2021: en el Cheltenham-Newport County (1-1, League Two), el portero Tom King "
                "saca de puerta desde su área con el viento a favor y el balón entra en la otra portería. Guinness World "
                "Records lo midió: 96,01 metros, el gol más largo de la historia (el récord anterior era de Asmir Begovic, "
                "91,9 m en 2013). Locuras del fútbol #43.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #portero #record #guinness #curiosidadesfutbol",
    tags=["gol más largo de la historia", "portero marca gol", "Tom King", "Newport County", "récord Guinness fútbol",
          "Begovic", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Desde dónde marcaste tu mejor gol? Esta noche, otra locura. Y comenta: sales en la grada del estadio",
    related="Mi estadio ya tiene césped (55/100)",
    made_for_kids=False,
)

facts = [
    ("Tom King, portero del Newport County, marcó de saque de puerta desde su área en el Cheltenham 1-1 Newport "
     "(League Two, 19-1-2021), con el viento a favor; el balón superó al portero rival",
     "Sky Sports ('Newport keeper's goal confirmed as world record'); ESPN; ITV Wales; FourFourTwo (vía buscador, 27/12)",
     "verificado"),
    ("Guinness World Records lo midió en 96,01 m (105 yardas) y lo homologó como el gol más largo (21-1-2021); "
     "récord anterior: Asmir Begovic, Stoke-Southampton 2013, 91,9 m",
     "Guinness World Records (news/2021/1 'British goalkeeper Tom King breaks record for longest football goal'); "
     "ESPN Deportes; Sky Sports (vía buscador, 27/12)",
     "verificado"),
]
