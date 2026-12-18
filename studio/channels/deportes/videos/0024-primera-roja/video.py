"""CURIOSIDAD #24 — Carlos Caszely, la primera tarjeta roja de la historia de los Mundiales (Mundial 1974).

Hecho histórico cerrado. Las tarjetas amarilla y roja se estrenaron en México 1970, pero allí no se mostró ninguna
roja. El 14-06-1974, en el Olímpico de Berlín, Alemania Federal 1-0 Chile (gol de Breitner): el chileno Carlos
Caszely, tras una entrada de Berti Vogts, responde con una patada y el turco Doğan Babacan le enseña la primera roja
de la historia de los Mundiales (Guinness WR 482316).
Evitado en voz: el minuto exacto (67, 68 u 80 según fuente), el nombre de Vogts y del árbitro, el público y el
detalle de la acción previa con Heynckes. Ojo: antes de 1970 ya había expulsiones (sin tarjetas): se dice "tarjeta
roja", nunca "primer expulsado".
Fonética: "Caséli" en LINES (Kokoro leería "sz"); en pantalla va "Caszely".

Gancho (/yt-script hookscore, 2026-12-18, puntuador calibrado en inglés): "¡Este chileno vio la primera tarjeta
roja de la historia de los Mundiales!" — sin puntuar por prisa de entrega (formato idéntico a 0018/0021, 30-40/100).
Título + portada (/yt-package title.py): "La primera tarjeta roja de un Mundial" + "1974" — sin puntuar (prisa).
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, confetti
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #24"

LINES = [
    "¡Este chileno vio la primera tarjeta roja de la historia de los Mundiales!",
    "Las tarjetas se estrenaron en México, en mil novecientos setenta... pero en todo ese Mundial no hubo ni una roja.",
    "Cuatro años después, en el Mundial de Alemania, Chile jugaba contra los anfitriones.",
    "Su delantero, Carlos Caséli, recibió una entrada dura... y respondió con una patada.",
    "Y el árbitro sacó, por primera vez en un Mundial... ¡la tarjeta roja!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Camisetas genéricas sin escudos ni patrocinadores.
CASZ = dict(skin="tan", hair="curly", haircol="#1a120b", shirt="#d62828", shorts="#ffffff", num="9", numcol="#ffffff")
GER = dict(skin="light", hair="short", haircol="#c9a227", shirt="#ffffff", shorts="#111111", num="2", numcol="#111111")
REF = dict(skin="light", hair="buzz", haircol="#2b1d14", shirt="#111111", shorts="#111111", num="", numcol="#111111")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits)."""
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


def card(x, y, s=1.0, col="#e63946", rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})"><rect x="-55" y="-80" width="110" height="160" '
            f'rx="12" fill="{col}" stroke="#ffffff" stroke-width="6"/></g>')


def s0(t, a, W, D):  # Caszely talks; a red card pops above him on "roja"
    tr = wa(W, ["roja"], D * 0.5)
    out = player(540, 1120, 0.5, face="shock" if t >= tr else "smile", mouth=m(a), **CASZ)
    if t >= tr:
        k = ease((t - tr) / 0.35)
        out += card(540, 760, 0.4 + 1.2 * k, rot=-8 + 4 * math.sin(t * 6))
    return out


def s1(t, a, W, D):  # 1970: yellow + red cards appear on "tarjetas"; "0 ROJAS" on "ni una"
    tc, ty, tn = wa(W, ["tarjetas"], D * 0.1), wa(W, ["setenta", "1970"], D * 0.4), wa(W, ["roja", "ni"], D * 0.85)
    out = ""
    if t >= tc:
        k = ease((t - tc) / 0.35)
        out += card(400, 860, 1.2 * k, col="#ffd60a", rot=-10) + card(680, 860, 1.2 * k, rot=10)
    if t >= ty:
        out += board(540, 1120, "MÉXICO 1970", 0.3 + 0.6 * ease((t - ty) / 0.3), w=900, fs=110)
    if t >= tn:
        out += board(540, 1330, "0 ROJAS", 0.3 + 0.6 * ease((t - tn) / 0.3), col="#ffffff", w=640, fs=120)
    out += person(540, 1560, 0.42, face="smile", mouth=m(a), shirt="#111111", pants="#111111",
                  hands=((-170, 40), (170, 40)) if t < tn else None)
    return out


def s2(t, a, W, D):  # 1974: two teams face each other; year board on "Alemania"
    ty = wa(W, ["alemania"], D * 0.35)
    out = ""
    if t >= ty:
        out += board(540, 780, "ALEMANIA 1974", 0.3 + 0.6 * ease((t - ty) / 0.3), w=960, fs=104)
    out += player(280, 1300, 0.45, face="smile", mouth=m(a), **CASZ)
    out += player(800, 1300, 0.45, face="smile", flip=True, **GER)
    out += ball_svg(540, 1700, 50, rot=t * 90)
    return out


def s3(t, a, W, D):  # tackle on "dura" (Caszely falls), kick back on "patada"
    td, tp = wa(W, ["dura"], D * 0.5), wa(W, ["patada"], D * 0.85)
    fall = ease((t - td) / 0.3) if t >= td else 0.0
    kick = ease((t - tp) / 0.25) if t >= tp else 0.0
    out = player(370, 1320, 0.42, face="sad" if t >= tp else ("shock" if t >= td else "smile"), mouth=m(a),
                 tilt=-25 * fall * (1 - kick) + 10 * kick, **CASZ)
    out += player(720 - 60 * fall + 40 * kick, 1320, 0.42, face="shock" if t >= tp else "smile", flip=True,
                  tilt=20 * kick, **GER)
    if t < td:
        out += board(540, 760, "CASZELY", 0.9, col="#ffffff", w=700, fs=110)
    if t >= tp:
        out += board(540, 760, "¡PATADA!", 0.3 + 0.6 * kick, w=700, fs=110)
    return out


def s4(t, a, W, D):  # the referee raises the first red card on "roja"; Caszely leaves
    tr = wa(W, ["roja"], D * 0.8)
    up = ease((t - tr) / 0.3) if t >= tr else 0.0
    hands = ((-170, 60), (150, -260 * up + 60 * (1 - up)))
    out = player(380, 1260, 0.46, face="sad" if t >= tr else "smile", mouth=m(a), flip=True, hands=hands, **REF)
    # the card follows the referee's right hand (local coords mirrored by flip, scaled by 0.46)
    if t >= tr:
        out += card(380 - 150 * 0.46, 1260 + hands[1][1] * 0.46 - 60, 0.9 * up)
        out += board(540, 700, "1.ª ROJA", 0.3 + 0.6 * up, col="#e63946", w=700, fs=120)
    out += player(800 + 80 * up, 1320, 0.4, face="sad" if t >= tr else "shock", **CASZ)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 46, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=24), fn=s0, h="La primera roja", sub="De la historia de los Mundiales"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1970", h="Nacen las tarjetas", sub="Y ninguna roja"),
    dict(bg=bg_stadium(night=False, seed=74), fn=s2, h="Chile vs Alemania", sub="Mundial de 1974"),
    dict(bg=bg_pitch(), fn=s3, h="Carlos Caszely", sub="Entrada... y respuesta"),
    dict(bg=bg_stadium(night=True, seed=11), fn=s4, h="¡Tarjeta roja!", sub="La primera de un Mundial"),
    dict(bg=bg_stadium(seed=69), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="La primera tarjeta roja de un Mundial",
    thumb="1974",
    description="Las tarjetas se estrenaron en México 1970, pero allí no hubo ninguna roja. El 14 de junio de 1974, "
                "en Berlín, el chileno Carlos Caszely respondió con una patada a una entrada y vio la primera tarjeta "
                "roja de la historia de los Mundiales. ¿A que no lo sabías? "
                "#shorts #futbol #curiosidades #mundial #chile",
    tags=["fútbol", "curiosidades", "Carlos Caszely", "tarjeta roja", "Mundial 1974", "Chile", "Alemania",
          "historia del fútbol", "Mundiales", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Las tarjetas amarilla y roja se usaron por primera vez en México 1970 y en ese Mundial no hubo ninguna roja",
     "History.com (G. Wakeman, 'yellow and red cards 1966 World Cup'); La Tercera ('A 50 años del día en que debutaron las tarjetas'); Billiken",
     "verificado"),
    ("14-06-1974, Olímpico de Berlín: Alemania Federal 1-0 Chile (Breitner); Chile jugaba contra el anfitrión",
     "Guinness WR 482316; RedGol (12-05-2020); Cooperativa.cl (25-05-2006)",
     "verificado"),
    ("Caszely responde con una patada a una entrada dura (de Vogts) y el árbitro Doğan Babacan le muestra la primera "
     "roja de la historia de los Mundiales (minuto 67/68/80 según fuente: omitido)",
     "Guinness WR 482316; La Tercera ('Penoso récord de Caszely'); FourFourTwo 'Players sent off at a World Cup'; Billiken",
     "verificado"),
]
