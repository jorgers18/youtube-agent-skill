"""CURIOSIDAD #17 — Arnór y Eiður Gudjohnsen: el hijo sustituyó al padre en la selección de Islandia (1996).

Hecho histórico cerrado. Amistoso Estonia-Islandia, Tallin, 24-04-1996. Arnór Gudjohnsen (34 años) fue titular y su
hijo Eiður (17) entró en la segunda parte sustituyéndole: padre e hijo jugaron el mismo partido internacional, pero
nunca coincidieron en el campo. Iban a jugar juntos en un partido posterior, pero Eiður se lesionó y no llegó a pasar.
Evitado en voz: el marcador (3-0 o 3-2 según fuente), el tipo de lesión (tobillo o pierna) y su fecha exacta, el
récord Guinness (su redacción dice "played together", que choca con el dato del cambio).

Gancho (/yt-script hookscore, 2026-12-11, puntuador calibrado en inglés): "¡Un padre y su hijo jugaron el mismo
partido con su selección... y nunca coincidieron!" = 34/100 (WEAK). Alternativas "¿Un hijo que sustituye a su padre
en la selección?" = 36; "El hijo salió al campo... para reemplazar a su propio padre." = 34. Se queda la primera
(contiene el giro completo).
Título + portada (/yt-package title.py, 2026-12-11): "El hijo que sustituyó a su padre" + "ISLANDIA 1996" = 94/100
(32 caracteres). Alternativas: mismo título + "34 AÑOS vs 17" = 80; + "PADRE → HIJO" = 76;
"Padre e hijo en el mismo partido... sin coincidir" + "ISLANDIA 1996" = 80.
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #17"

LINES = [
    "¡Un padre y su hijo jugaron el mismo partido con su selección... y nunca coincidieron!",
    "Islandia, mil novecientos noventa y seis. Amistoso en Estonia: Arnór Gudjohnsen, de treinta y cuatro años, es titular.",
    "En la segunda parte, el seleccionador hace un cambio... y al campo sale su hijo Eidur, de diecisiete años.",
    "¡El hijo sustituyó a su propio padre, y nunca estuvieron juntos sobre el césped!",
    "Iban a jugar juntos en otro partido, pero Eidur se lesionó... y ese día nunca llegó.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipación genérica de Islandia (azul, ribete rojo, sin escudo ni patrocinador) y de Estonia (azul claro/negro).
ISL = dict(shirt="#0048a0", shirt2="#d62828", shorts="#0048a0", numcol="#ffffff")
EST = dict(shirt="#4891d9", shirt2="#111111", shorts="#111111", numcol="#ffffff")
PADRE = dict(skin="light", hair="short", haircol="#5a4632", num="10", **ISL)
HIJO = dict(skin="light", hair="slick", haircol="#3a2a1f", num="22", **ISL)
RIVAL = dict(skin="light", hair="buzz", haircol="#d9c07a", num="5", **EST)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
UP = ((-185, -120), (185, -120))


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


def sub_board(x, y, out_n, in_n, s=1.0, t=0.0):
    """Fourth-official substitution board: red number out (top), green number in (bottom)."""
    glow = 0.6 + 0.4 * abs(math.sin(t * 6))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-170" y="-230" width="340" height="400" rx="22" fill="#111"/>'
            f'<rect x="-170" y="-260" width="340" height="40" rx="10" fill="#333"/>'
            f'<text x="0" y="-60" {FONT} font-size="150" fill="#ff3b30" opacity="{glow:.2f}">{out_n}</text>'
            f'<text x="0" y="130" {FONT} font-size="150" fill="#34c759" opacity="{glow:.2f}">{in_n}</text>'
            f'<rect x="-30" y="170" width="60" height="160" fill="#555"/></g>')


def s0(t, a, W, D):  # father and son side by side, separated by a wall that slams down on "nunca"
    tn = wa(W, ["nunca"], D * 0.75)
    out = player(290, 1420, 0.62, face="smile", mouth=m(a), hands=((-150, 240), (150, -60)), **PADRE)
    out += player(790, 1420, 0.62, flip=True, face="smile", hands=((-150, 240), (150, -60)), **HIJO)
    out += f'<text x="290" y="1130" {FONT} font-size="64" fill="#ffffff" stroke="#111" stroke-width="3">PADRE</text>'
    out += f'<text x="790" y="1130" {FONT} font-size="64" fill="#ffffff" stroke="#111" stroke-width="3">HIJO</text>'
    if t >= tn:
        k = ease((t - tn) / 0.3)
        out += f'<rect x="520" y="{1060 - 200 * (1 - k):.0f}" width="40" height="{760 * k:.0f}" rx="10" fill="#ff4d4d"/>'
        out += board(540, 820, "NUNCA JUNTOS", 0.3 + 0.6 * ease((t - tn) / 0.3), col="#ff4d4d", w=900, fs=104)
    return out


def s1(t, a, W, D):  # scoreboard Estonia-Iceland; father walks on as starter on "titular"
    tt = wa(W, ["titular"], D * 0.8)
    t34 = wa(W, ["treinta", "34"], D * 0.6)
    out = bg_scoreboard("ESTONIA", "ISLANDIA", "0", "0", "#4891d9", "#0048a0", "Amistoso · Tallin")
    out += player(540, 1450 + 6 * math.sin(t * 6), 0.66, face="joy" if t >= tt else "smile", mouth=m(a),
                  hands=UP if t >= tt else None, **PADRE)
    if t >= t34:
        out += board(540, 1000, "34 AÑOS", 0.3 + 0.6 * ease((t - t34) / 0.3), w=560, fs=120)
    if t >= tt:
        out += f'<text x="540" y="1220" {FONT} font-size="80" fill="#34c759" stroke="#111" stroke-width="3">TITULAR</text>'
    return out


def s2(t, a, W, D):  # substitution board lifts on "cambio"; son jogs in on "hijo"; "17 AÑOS" on "diecisiete"
    tc, th, t17 = wa(W, ["cambio"], D * 0.35), wa(W, ["hijo"], D * 0.6), wa(W, ["diecisiete", "17"], D * 0.85)
    out = ""
    if t >= tc:
        out += sub_board(200, 1250 - 150 * ease((t - tc) / 0.4), "10", "22", 0.8, t)
        out += person(200, 1520, 0.5, face="smile", hands=((-100, -160), (120, 240)), shirt="#111111", pants="#111111")
    hx = 1300 - 430 * ease((t - th) / 0.9) if t >= th else 1300
    bob = -abs(math.sin(t * 8)) * 25 if th <= t < th + 0.9 else 0
    out += player(hx, 1440 + bob, 0.62, flip=True, face="joy", mouth=m(a), **HIJO)
    if t >= t17:
        out += board(760, 760, "17 AÑOS", 0.3 + 0.6 * ease((t - t17) / 0.3), w=560, fs=120)
    return out


def s3(t, a, W, D):  # handshake on the touchline: father out (left), son in (right); stamp on "nunca"
    tn = wa(W, ["nunca"], D * 0.55)
    k = ease(min(1, t / 0.8))
    out = player(330 - 200 * ease((t - tn) / 1.0) if t >= tn else 330, 1450, 0.62, face="smile", mouth=None,
                 hands=((-150, 240), (170, 60)), **PADRE)
    out += player(750, 1450, 0.62, flip=True, face="joy", mouth=m(a), hands=((-150, 240), (170, 60)), **HIJO)
    if t < tn:
        out += f'<text x="540" y="1110" {FONT} font-size="90" fill="#ffd60a" stroke="#111" stroke-width="3" opacity="{k:.2f}">10 ⇄ 22</text>'
    else:
        out += board(540, 760, "NUNCA JUNTOS", 0.3 + 0.6 * ease((t - tn) / 0.3), col="#ff4d4d", w=900, fs=104)
    return out


def s4(t, a, W, D):  # son on crutches-like sad pose (no medical detail), father consoles; "NUNCA LLEGÓ" on "llegó"
    tl, tll = wa(W, ["lesionó", "lesiono"], D * 0.45), wa(W, ["llegó", "llego"], D * 0.85)
    out = player(330, 1450, 0.62, face="sad" if t >= tl else "smile", hands=((-150, 240), (200, 40)), **PADRE)
    out += player(760, 1450 + (20 if t >= tl else 0), 0.62, flip=True, face="sad" if t >= tl else "joy", mouth=m(a),
                  hands=((-118, 250), (118, 250)) if t >= tl else UP, tilt=-6 if t >= tl else 0, **HIJO)
    if t >= tl:
        out += f'<text x="760" y="1080" {FONT} font-size="110" fill="#ff4d4d" stroke="#111" stroke-width="4">¡AY!</text>'
    if t >= tll:
        out += board(540, 760, "NUNCA LLEGÓ", 0.3 + 0.6 * ease((t - tll) / 0.3), col="#ff4d4d", w=860, fs=110)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=17), fn=s0, h="Padre e hijo", sub="Misma selección, mismo partido"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1996", h="Arnór Gudjohnsen"),
    dict(bg=bg_pitch(), fn=s2, h="El cambio", sub="Sale el padre, entra el hijo"),
    dict(bg=bg_stadium(night=False, seed=41), fn=s3, h="Eidur por Arnór", sub="Islandia, 1996"),
    dict(bg=bg_stadium(seed=53), fn=s4, h="El partido que faltó", sub="Juntos, nunca"),
    dict(bg=bg_stadium(seed=61), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El hijo que sustituyó a su padre",
    thumb="ISLANDIA 1996",
    description="24 de abril de 1996, amistoso Estonia-Islandia en Tallin. Arnór Gudjohnsen, de 34 años, sale de "
                "titular. En la segunda parte le sustituye... su hijo Eidur, de 17. Padre e hijo jugaron el mismo "
                "partido con su selección, pero nunca coincidieron en el campo, y el partido en el que iban a jugar "
                "juntos nunca llegó. ¿A que no lo sabías? #shorts #futbol #curiosidades #gudjohnsen #islandia",
    tags=["fútbol", "curiosidades", "Gudjohnsen", "Eidur Gudjohnsen", "Arnór Gudjohnsen", "Islandia",
          "padre e hijo", "selección", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Amistoso Estonia-Islandia en Tallin, 24-04-1996; Arnór Gudjohnsen (34 años) titular con Islandia",
     "Flashscore/Soccerway 'Flashback: The story of the Gudjohnsen family' (EN y ES); UEFA.com 'Gudjohnsen calls time "
     "on Iceland career'; 11v11 'Iceland youngest players 1996' (solo vía buscador)",
     "verificado"),
    ("Su hijo Eiður (17 años) entró en la segunda parte sustituyéndole: mismo partido, nunca juntos en el campo",
     "Flashscore/Soccerway (misma pieza); Guinness World Records 'First father and son to play for their national "
     "football team in the same match' (n.º 477909); The42.ie (solo vía buscador)",
     "verificado"),
    ("Iban a jugar juntos en un partido posterior, pero Eiður se lesionó y nunca llegaron a coincidir",
     "Soccerway (misma pieza: 'due to start the following international game together... broke his ankle'); "
     "Newstalk (entrevista a Arnór sobre su hijo, solo vía buscador)",
     "verificado"),
]
