"""CURIOSIDAD #15 — Bert Trautmann: ganó la final de la FA Cup de 1956 con el cuello roto.

Hecho histórico cerrado. Final de la FA Cup, 05-05-1956, Wembley: Manchester City 3-1 Birmingham City. El portero
alemán del City, Bert Trautmann, chocó con Peter Murphy (rodilla contra el cuello) a falta de unos 16-17 minutos y
quedó inconsciente; como no había cambios, siguió jugando y el City ganó. Días después (tres, según varias fuentes)
una radiografía mostró que tenía el cuello roto (vértebras desplazadas, una partida en dos).
Evitado en voz: el minuto exacto (73 o 75 según la fuente) y los minutos jugados (16 o 17): solo "menos de veinte
minutos"; el número exacto de vértebras; el nombre de Murphy (solo "un rival"); su pasado como prisionero de guerra
(no se leyó fuente primaria completa).

Gancho (/yt-script hookscore, 2026-12-09, puntuador calibrado en inglés): "¡Ganó una final con el cuello roto... y
no lo sabía!" = 34/100 (WEAK). Alternativas "Jugó una final con el cuello roto. Y la ganó." = 34; "¿Jugarías una final
con el cuello roto? Este portero lo hizo." = 34.
Título + portada (/yt-package title.py, 2026-12-09): "Ganó la final de 1956 con el cuello roto" + "SIN CAMBIOS" =
100/100 (40 caracteres). Alternativas "Jugó una final con el cuello roto" + "Y GANÓ" = 94; "El portero que ganó la
final con el cuello roto" + "SIN CAMBIOS" = 80.
"""
import math
from art import player, person, ball_svg, trophy, bg_stadium, bg_pitch, bg_scoreboard, bg_room
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #15"

LINES = [
    "¡Ganó una final con el cuello roto... y no lo sabía!",
    "Wembley, mil novecientos cincuenta y seis. Final de la Copa inglesa: Manchester City contra Birmingham.",
    "Quedaban menos de veinte minutos cuando el portero del City, el alemán Bert Trautmann, chocó con un rival y quedó inconsciente.",
    "Entonces no había cambios, así que siguió jugando... ¡y el City ganó tres a uno!",
    "Días después, una radiografía lo confirmó: tenía el cuello roto.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudos ni patrocinadores)
CITY = dict(shirt="#7ec8f0", shirt2="#ffffff", shorts="#ffffff", numcol="#ffffff")
BIR = dict(shirt="#1d3f9a", shirt2="#ffffff", shorts="#ffffff", numcol="#ffffff")
TRAUT = dict(skin="light", hair="slick", haircol="#d9b36c", num="1", shirt="#5b6470", shirt2="#2f343c",
             shorts="#2f343c", numcol="#ffffff")
RIVAL = dict(skin="light", hair="short", haircol="#3a2a1f", num="9", **BIR)
CITYP = dict(skin="light", hair="buzz", haircol="#5a3d26", num="7", **CITY)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
NECK = ((-70, 30), (70, 30))  # hands holding the neck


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


def crack(x, y, s=1.0, op=1.0):
    """Red zigzag 'pain' mark."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})" opacity="{op:.2f}"><path d="M-60 -20 L-25 10 L-5 -25 L20 15 L40 -15 L65 20" '
            f'stroke="#ff2d2d" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')


def stars(x, y, t, r=150):
    o = ""
    for i in range(4):
        ang = t * 4 + i * math.pi / 2
        sx, sy = x + r * math.cos(ang), y + 0.35 * r * math.sin(ang)
        o += f'<text x="{sx:.0f}" y="{sy:.0f}" {FONT} font-size="64" fill="#ffd60a" stroke="#111" stroke-width="3">★</text>'
    return o


def s0(t, a, W, D):  # Trautmann with trophy; crack at neck on "cuello"/"roto"; shrug on "sabía"
    tc, ts = wa(W, ["cuello", "roto"], D * 0.45), wa(W, ["sabía", "sabia"], D * 0.85)
    hurt = t >= tc
    shrug = t >= ts
    out = trophy(830, 1720, 0.55, label="1956")
    hands = ((-200, -60), (200, -60)) if shrug else (NECK if hurt else None)
    out += player(480, 1330 + 6 * math.sin(t * 6), 0.85, face="joy" if not hurt else ("smile" if shrug else "shock"),
                  mouth=m(a), hands=hands, **TRAUT)
    if hurt:
        k = ease((t - tc) / 0.3)
        out += crack(480, 1372, 0.5 + 0.4 * k, 0.6 + 0.4 * abs(math.sin(t * 8)))
        out += board(540, 820, "¡CUELLO ROTO!", 0.3 + 0.6 * k, col="#ff4d4d", w=900, fs=104)
    if shrug:
        out += f'<text x="760" y="1080" {FONT} font-size="120" fill="#ffd60a" stroke="#111" stroke-width="4">?</text>'
    return out


def s1(t, a, W, D):  # scoreboard with names; players face off; "COPA" flashes on "copa"
    tco = wa(W, ["copa"], D * 0.55)
    out = bg_scoreboard("MAN. CITY", "BIRMINGHAM", "–", "–", "#3a9bd5", "#1d3f9a", "5 de mayo · Wembley")
    if t >= tco:
        out += f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.35 - (t - tco) * 1.5):.2f}"/>'
        out += trophy(540, 700, 0.2 + 0.25 * ease((t - tco) / 0.4))
    out += player(290, 1500 + 6 * math.sin(t * 6), 0.55, face="smile", mouth=m(a), **TRAUT)
    out += player(790, 1500 + 6 * math.sin(t * 6 + 1), 0.55, flip=True, face="smile", **RIVAL)
    return out


def s2(t, a, W, D):  # rival runs in on "chocó"; keeper falls with stars on "inconsciente"
    tc, ti = wa(W, ["chocó", "choco"], D * 0.65), wa(W, ["inconsciente"], D * 0.85)
    out = ""
    if t < tc:
        k = ease(t / max(0.1, tc))
        rx = 1000 - 360 * k
        out += player(380, 1300, 0.7, face="smile", mouth=m(a), hands=((-160, 80), (160, 80)), **TRAUT)
        out += ball_svg(560, 1500, 40, rot=t * 300)
        out += player(rx, 1330, 0.7, flip=True, face="smile", **RIVAL)
    else:
        k = ease((t - tc) / 0.4)
        out += (f'<g opacity="{max(0, 1 - (t - tc) * 2):.2f}"><circle cx="500" cy="1150" r="{60 + 200 * k:.0f}" fill="none" '
                f'stroke="#fff" stroke-width="14"/><text x="500" y="1000" {FONT} font-size="110" fill="#fff" stroke="#111" '
                f'stroke-width="4">¡PUM!</text></g>')
        out += player(380, 1300 + 230 * k, 0.7, tilt=-80 * k, face="shock", mouth=m(a), hands=NECK, **TRAUT)
        out += player(800, 1330, 0.7, flip=True, face="shock", tilt=10, **RIVAL)
        out += ball_svg(900 + 60 * k, 1700, 40, rot=t * 200)
        if t >= ti:
            out += stars(270, 1430, t)
    return out


def s3(t, a, W, D):  # "SIN CAMBIOS" on "cambios"; keeper back up holding his neck; 3-1 + confetti on "ganó"
    tca, tg = wa(W, ["cambios"], D * 0.2), wa(W, ["ganó", "gano"], D * 0.7)
    win = t >= tg
    out = confetti_fall(t, 23) if win else ""
    if tca <= t < tg:
        out += board(540, 780, "SIN CAMBIOS", 0.3 + 0.6 * ease((t - tca) / 0.3), col="#ffffff", w=860, fs=100)
    if win:
        out += board(540, 780, "3 - 1", 0.3 + 0.7 * ease((t - tg) / 0.3), w=560, fs=140)
    ph = math.sin(t * 9)
    out += player(380, 1380 - (abs(math.sin(t * 5)) * 60 if win else 0), 0.7, face="joy" if win else "sad",
                  mouth=m(a), hands=((-150, 240), (185, -110 + 40 * ph)) if win else NECK, tilt=0 if win else 6, **TRAUT)
    if not win:
        out += crack(380, 1412, 0.6, 0.5 + 0.5 * abs(math.sin(t * 8)))
    else:
        out += player(800, 1420 - abs(math.sin(t * 5 + 1)) * 70, 0.62, flip=True, pose="celebrate", face="joy",
                      hands=((-185, -110 + 40 * ph), (185, -110 - 40 * ph)), **CITYP)
    return out


def xray(x, y, s, broken, t):
    """Light box with a cartoon neck X-ray; the crack appears when `broken`."""
    o = [f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-230" y="-300" width="460" height="560" rx="24" fill="#0b1a2a" stroke="#cfd8e3" stroke-width="12"/>',
         '<circle cx="0" cy="-170" r="95" fill="none" stroke="#e6f1ff" stroke-width="10" opacity=".8"/>']
    for i in range(6):
        vy = -60 + i * 50
        o.append(f'<rect x="-36" y="{vy}" width="72" height="38" rx="10" fill="#e6f1ff" opacity=".9"/>')
    if broken:
        o.append(f'<path d="M-50 30 L-10 48 L10 28 L50 50" stroke="#ff2d2d" stroke-width="10" fill="none" opacity="{0.6 + 0.4 * abs(math.sin(t * 8)):.2f}"/>')
        o.append('<circle cx="0" cy="40" r="80" fill="none" stroke="#ff2d2d" stroke-width="8" stroke-dasharray="20 12"/>')
    o.append('</g>')
    return "".join(o)


def s4(t, a, W, D):  # doctor shows the X-ray; crack lights up on "roto"; keeper shocked
    tr, tro = wa(W, ["radiografía", "radiografia"], D * 0.35), wa(W, ["roto", "cuello"], D * 0.8)
    out = ""
    if t >= tr:
        out += xray(540, 900, 0.3 + 0.6 * ease((t - tr) / 0.4), t >= tro, t)
    out += person(250, 1480, 0.6, skin="tan", hair="buzz", haircol="#6b6b6b", shirt="#ffffff", pants="#4a5568",
                  face="smile", mouth=m(a), hands=((-150, 240), (190, -120)), glasses=True)
    br = t >= tro
    out += player(800, 1480, 0.6, flip=True, face="shock" if br else "smile", hands=NECK if br else None, **TRAUT)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=15), fn=s0, h="Una final con el cuello roto", sub="¡y no lo sabía!"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1956", h="Final de la FA Cup"),
    dict(bg=bg_pitch(), fn=s2, h="Bert Trautmann", sub="Portero del Manchester City"),
    dict(bg=bg_stadium(seed=27), fn=s3, h="Siguió jugando", sub="No había cambios"),
    dict(bg=bg_room(wall="#dfe9f2", floor="#9aa3c0"), fn=s4, h="La radiografía", sub="Tenía el cuello roto"),
    dict(bg=bg_stadium(seed=36), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Ganó la final de 1956 con el cuello roto",
    thumb="SIN CAMBIOS",
    description="5 de mayo de 1956, Wembley. Final de la FA Cup entre el Manchester City y el Birmingham City. A falta "
                "de menos de veinte minutos, el portero alemán del City, Bert Trautmann, choca con un rival y queda "
                "inconsciente. Como entonces no había cambios, sigue jugando y el City gana 3-1. Días después, una "
                "radiografía lo confirma: tenía el cuello roto. ¿A que no lo sabías? #shorts #futbol #curiosidades "
                "#manchestercity #facup #trautmann",
    tags=["fútbol", "curiosidades", "Bert Trautmann", "Manchester City", "FA Cup", "FA Cup 1956", "Wembley",
          "porteros", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Final de la FA Cup 1956: 05-05-1956, Wembley, Manchester City 3-1 Birmingham City",
     "Wikipedia '1956 FA Cup final' (punto de partida); mancity.com 'FA Cup legends: Bert Trautmann' (2013); "
     "History UK 'This day in history 05 May: Bert Trautmann breaks neck during FA Cup Final'",
     "verificado"),
    ("Bert Trautmann, portero alemán del City, chocó con Peter Murphy (rodilla contra el cuello) a falta de 16-17 "
     "minutos (min. 73 o 75 según la fuente) y quedó inconsciente",
     "Flashscore 'FA Cup Flashback: the incredible story of Trautmann's broken neck'; Irish Times 'Manchester City "
     "goalkeeping icon Bert Trautmann dies' (2013); RNZ 'Death of FA Cup hero who played with broken neck' (20-07-2013)",
     "verificado"),
    ("No se permitían sustituciones, así que siguió jugando hasta el final y el City ganó",
     "Flashscore (misma pieza); NBC Sports 'The life of Bert Trautmann: broken neck, prisoner of war, Man City legend'; "
     "SBS/AAP 'FA Cup hero Trautmann dies aged 89'",
     "verificado"),
    ("Días después (tres, según varias fuentes) una radiografía mostró el cuello roto (vértebras desplazadas, una "
     "partida en dos)",
     "Flashscore (misma pieza); History UK (misma pieza); Medium/What a Howler 'When Bert Trautmann won the FA Cup "
     "with a broken neck'",
     "verificado"),
]
