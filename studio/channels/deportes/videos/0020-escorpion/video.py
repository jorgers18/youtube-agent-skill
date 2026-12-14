"""CURIOSIDAD #20 — El escorpión de René Higuita (Inglaterra 0-0 Colombia, amistoso, Wembley, 06-09-1995).

Hecho histórico cerrado. Jamie Redknapp (debutante con Inglaterra) manda un centro/disparo bombeado que va hacia la
portería; Higuita, en vez de atraparlo, se lanza hacia delante y lo despeja con los talones por encima de la cabeza:
el "escorpión". Partido 0-0. La jugada ya estaba invalidada por fuera de juego (según unas fuentes el asistente había
levantado la bandera; según Higuita el árbitro ya había pitado): en voz solo "había fuera de juego".
Evitado en voz: público (16.000-21.000 según fuente), minuto, si fue centro o disparo, y la etapa en prisión de 1993.
Algunas fuentes fechan el partido el 7-09 (hora de Colombia); se usa el 6-09 (FIFA, theScore, Sports Mole).
"Higuita" se lee bien en español (h muda, "gui"): sin alias.

Gancho (/yt-script hookscore, 2026-12-14, puntuador calibrado en inglés): "¡Este portero paró un balón tirándose de
cabeza... y lo despejó con los talones!" = 34/100 (WEAK, sin fórmula). Alternativa "¿Qué portero para un balón cabeza
abajo y con los talones... en Wembley?" = 36 (The Question; descartada, menos natural en voz). Se queda la primera.
Título + portada (/yt-package title.py, 2026-12-14): "Lo paró con los talones" + "EL ESCORPIÓN" = 94/100
(23 caracteres). Alternativa: "El portero que voló en Wembley" + "CON LOS TALONES".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #20"

LINES = [
    "¡Este portero paró un balón tirándose de cabeza... y lo despejó con los talones!",
    "Wembley, seis de septiembre de mil novecientos noventa y cinco. Inglaterra contra Colombia, un amistoso.",
    "Un inglés manda un balón bombeado hacia la portería de René Higuita.",
    "Y en vez de atraparlo, se lanza hacia delante y lo despeja con los talones... como un escorpión.",
    "Y lo más loco: la jugada ni siquiera contaba... había fuera de juego.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudo ni patrocinador): portero en naranja/azul, Inglaterra blanco/azul marino.
HIG = dict(skin="tan", hair="curly", haircol="#1a120c", shirt="#f77f00", shirt2="#1d3557", shorts="#1d3557",
           num="1", numcol="#1d3557")
ENG = dict(skin="light", hair="short", haircol="#8a5a2b", shirt="#ffffff", shorts="#14213d", num="8", numcol="#14213d")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
UP = ((-185, -110), (185, -110))
DOWN = ((-118, 250), (118, 250))
WIDE = ((-200, 120), (200, 120))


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


def goal(x, y, s=1.0):
    """Simple white goal frame with net, base centred at (x, y)."""
    net = "".join(f'<line x1="{-300 + i * 50}" y1="-300" x2="{-300 + i * 50}" y2="0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/>'
                  for i in range(1, 12))
    net += "".join(f'<line x1="-300" y1="{-300 + j * 50}" x2="300" y2="{-300 + j * 50}" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/>'
                   for j in range(1, 6))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{net}'
            f'<path d="M-300 0 V-300 H300 V0" fill="none" stroke="#ffffff" stroke-width="18" stroke-linejoin="round"/></g>')


def flag(x, y, s=1.0, up=True):
    ang = 0 if up else 150
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({ang})"><line x1="0" y1="0" x2="0" y2="-260" stroke="#333" stroke-width="12"/>'
            f'<rect x="0" y="-260" width="120" height="80" fill="#ffd60a"/><rect x="60" y="-260" width="60" height="40" fill="#e63946"/>'
            f'<rect x="0" y="-220" width="60" height="40" fill="#e63946"/></g>')


def scorpion(x, y, s, t):
    """Higuita flying forward, upside down, heels up over his head."""
    return player(x, y, s, face="joy", hands=((-170, 260), (170, 260)), tilt=165 + 6 * math.sin(t * 6), **HIG)


def s0(t, a, W, D):  # Higuita talks; on "talones" he flips into the scorpion and the ball flies off his heels
    tt = wa(W, ["talones"], D * 0.75)
    if t < tt:
        return player(540, 1450, 0.66, face="smile", mouth=m(a), **HIG) + ball_svg(830, 820, 50, rot=t * 200)
    k = ease((t - tt) / 0.4)
    out = scorpion(540, 1250, 0.62, t)
    out += ball_svg(540 + 380 * k, 980 - 300 * k, 50, rot=t * 600)
    out += f'<text x="540" y="1840" {FONT} font-size="96" fill="#ffd60a" stroke="#111" stroke-width="4">¡CON LOS TALONES!</text>'
    return out


def s1(t, a, W, D):  # date board on "septiembre", ENG vs COL boards on "Inglaterra"
    ts, ti = wa(W, ["septiembre"], D * 0.3), wa(W, ["inglaterra"], D * 0.65)
    out = ""
    if t >= ts:
        out += board(540, 1000, "6-9-1995", 0.3 + 0.7 * ease((t - ts) / 0.3), w=760)
    if t >= ti:
        k = ease((t - ti) / 0.3)
        out += board(540, 1200, "ING 0 - 0 COL", 0.3 + 0.6 * k, col="#ffffff", w=900, fs=110)
    out += player(300, 1480, 0.55, face="smile", mouth=m(a), **ENG)
    out += player(780, 1480, 0.55, flip=True, face="smile", **HIG)
    return out


def s2(t, a, W, D):  # the Englishman lofts a high ball towards Higuita's goal on "bombeado"
    tb = wa(W, ["bombeado"], D * 0.45)
    out = goal(780, 1500, 0.7)
    out += player(780, 1380, 0.5, flip=True, face="shock" if t >= tb + 0.6 else "smile", **HIG)
    out += player(250, 1480, 0.5, face="smile", mouth=m(a), hands=((-160, 240), (180, 40)) if t >= tb else None, **ENG)
    if t >= tb:
        k = min(1.0, (t - tb) / 1.4)
        out += ball_svg(320 + 420 * k, 1650 - 900 * math.sin(k * math.pi * 0.85), 40, rot=t * 300)
    else:
        out += ball_svg(320, 1650, 40)
    return out


def s3(t, a, W, D):  # Higuita dives forward on "lanza", heels kick the ball on "talones", "ESCORPIÓN" on "escorpión"
    tl, tt = wa(W, ["lanza"], D * 0.35), wa(W, ["talones"], D * 0.65)
    te = wa(W, ["escorpión", "escorpion"], D * 0.85)
    out = goal(540, 1700, 1.2)
    if t < tl:
        out += player(540, 1450, 0.6, face="smile", mouth=m(a), **HIG)
        out += ball_svg(540, 700 + 80 * math.sin(t * 2), 48, rot=t * 200)
    elif t < tt:
        k = ease((t - tl) / max(0.3, tt - tl))
        out += player(540 - 60 * k, 1450 - 150 * k, 0.6, face="joy", tilt=165 * k,
                      hands=((-170, 260), (170, 260)) if k > 0.5 else None, **HIG)
        out += ball_svg(540, 820 + 260 * k, 48, rot=t * 200)
    else:
        k = ease((t - tt) / 0.5)
        out += scorpion(480, 1300, 0.6, t)
        out += ball_svg(540 + 300 * k, 1080 - 600 * k, 48, rot=t * 700)
    if t >= te:
        out += board(540, 560, "EL ESCORPIÓN", 0.3 + 0.6 * ease((t - te) / 0.3), w=900, fs=110)
    return out


def s4(t, a, W, D):  # linesman flag goes up on "fuera"
    tf = wa(W, ["fuera"], D * 0.7)
    out = player(380, 1470, 0.58, face="shock" if t >= tf else "smile", mouth=m(a), **HIG)
    out += flag(760, 1300, 1.0, up=t >= tf)
    if t >= tf:
        out += board(540, 960, "¡FUERA DE JUEGO!", 0.3 + 0.6 * ease((t - tf) / 0.3), col="#e63946", w=980, fs=96)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=20), fn=s0, h="Lo paró con los talones", sub="Y cabeza abajo"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1995", h="Wembley", sub="Inglaterra - Colombia"),
    dict(bg=bg_pitch(), fn=s2, h="El balón bombeado", sub="René Higuita, portero"),
    dict(bg=bg_stadium(night=False, seed=51), fn=s3, h="El escorpión"),
    dict(bg='<rect width="1080" height="1920" fill="#1b2a3a"/>', fn=s4, h="Ni siquiera contaba", sub="Fuera de juego"),
    dict(bg=bg_stadium(seed=67), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Lo paró con los talones",
    thumb="EL ESCORPIÓN",
    description="Wembley, 6 de septiembre de 1995. Inglaterra-Colombia, un amistoso que acabó 0-0. Jamie Redknapp "
                "manda un balón bombeado hacia la portería y René Higuita, en vez de atraparlo, se lanza hacia delante "
                "y lo despeja con los talones: el escorpión. Y la jugada ni contaba: había fuera de juego. "
                "¿A que no lo sabías? #shorts #futbol #curiosidades #higuita #escorpion #colombia #wembley",
    tags=["fútbol", "curiosidades", "René Higuita", "escorpión", "Wembley", "Colombia", "Inglaterra",
          "porteros", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Inglaterra 0-0 Colombia, amistoso en Wembley el 06-09-1995",
     "FIFA.com ('Colombia's Scorpion King 25 years on', 2020); theScore (2015); Sports Mole (On this day); Infobae (07-09-2023)",
     "verificado"),
    ("Higuita despeja con los talones, lanzándose hacia delante, un balón bombeado de Jamie Redknapp: el 'escorpión'",
     "FIFA.com (EN y ES, 'El rey escorpión de Colombia 25 años después'); theScore; City AM (entrevista a Higuita); "
     "Infobae; El Tiempo",
     "verificado"),
    ("La jugada ya estaba invalidada por fuera de juego (bandera del asistente / pitido, según fuente)",
     "theScore (2015); City AM (Higuita: 'el árbitro había pitado fuera de juego'); ver FIFA.com",
     "verificado"),
]
