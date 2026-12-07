"""CURIOSIDAD #12 — Rogério Ceni, el portero que marcó más de cien goles (São Paulo, 1997-2015).

Hecho histórico cerrado (Ceni se retiró en 2015). Portero del São Paulo FC, marcó su primer gol de falta el
15-02-1997 (União São João 0-2 São Paulo, Paulista) y siguió marcando, de falta y de penalti, hasta 2015.
Guinness le reconoce el récord de goles de un portero en su carrera.
En voz se evita la cifra exacta porque las fuentes discrepan: 131 (cuenta del club, la que usa el propio Ceni),
129 (Guinness e IFFHS) o 132 (These Football Times). Por eso "más de cien". Tampoco se cita el "gol 100" ante el
Corinthians (27-03-2011), porque FIFA no lo contó como el centésimo.
Fonética: "Rogerio Ceni" y "Sao Paulo" en LINES; en pantalla "Rogério Ceni" y "São Paulo".

Gancho (/yt-script hookscore, 2026-12-07): "¡Este portero marcó más de cien goles! ¿Cómo es posible?" ~ 42/100 con
cifras ("Un portero con más de 100 goles. ¿Cómo es posible?" = 42, WEAK; puntuador calibrado en inglés).
Alternativas "Este portero marcó más de 100 goles. Y no es una broma." = 39; "Este portero metió más goles que
muchos delanteros: más de 100." = 39.
Título + portada (/yt-package title.py, 2026-12-07): "El portero que marcó más de 100 goles" + "NO ES DELANTERO"
= 100/100 (37 caracteres). Alternativas "Un portero con más de 100 goles" + "RÉCORD GUINNESS" = 100;
"Rogério Ceni: el portero goleador" + "+100 GOLES" = 94 (sin número en el título).
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_trophyroom, trophy
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #12"

LINES = [
    "¡Este portero marcó más de cien goles! ¿Cómo es posible?",
    "Brasil, mil novecientos noventa y siete. Rogerio Ceni, portero del Sao Paulo, se atreve a tirar una falta.",
    "¡Y es gol! El primero de muchos: no paró de marcar hasta dos mil quince.",
    "Faltas y penaltis: ¡más de cien goles, todos con la camiseta del Sao Paulo!",
    "Ningún portero en la historia ha marcado más. Es récord Guinness.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipación genérica de portero (sin escudos ni colores oficiales)
GK = dict(shirt="#f77f00", shirt2="#111111", shorts="#111111", numcol="#111111")
CENI = dict(skin="light", hair="short", haircol="#5a3d26", num="1", **GK)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def board(x, y, txt, s=1.0, col="#ffd60a"):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-330" y="-100" width="660" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="50" {FONT} font-size="124" fill="{col}">{txt}</text></g>')


def goal(x, y, s=1.0):
    """Simple goal frame with net, seen from the front."""
    net = "".join(f'<line x1="{i}" y1="-300" x2="{i}" y2="0" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>' for i in range(-260, 261, 40))
    net += "".join(f'<line x1="-260" y1="{j}" x2="260" y2="{j}" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>' for j in range(-300, 1, 40))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-260" y="-300" width="520" height="300" fill="rgba(0,0,0,.25)"/>{net}'
            '<path d="M-270 0 V-310 H270 V0" stroke="#fff" stroke-width="22" fill="none" stroke-linejoin="round"/></g>')


def stamp(x, y, k, txt, col="#e63946", w=720):
    return (f'<g transform="translate({x},{y}) rotate(-8) scale({1.6 - 0.6 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-{w // 2}" y="-75" width="{w}" height="130" rx="18" fill="none" stroke="{col}" stroke-width="14"/>'
            f'<text x="0" y="28" {FONT} font-size="76" fill="{col}">{txt}</text></g>')


def s0(t, a, W, D):  # "+100" board slams in on "cien"; keeper juggles; shock face on "posible"
    tc, tp = wa(W, ["cien", "100"], D * 0.35), wa(W, ["posible"], D * 0.75)
    k = ease((t - tc) / 0.3) if t >= tc else 0
    out = (board(540, 800, "+100", 0.3 + 0.7 * k) + f'<text x="540" y="950" {FONT} font-size="52" fill="#fff" opacity="{k:.2f}">GOLES</text>') if t >= tc else ""
    shock = t >= tp
    out += player(540, 1300 + 8 * math.sin(t * 6), 1.0, face="shock" if shock else "smile",
                  mouth=None if shock else (a if a > 0.05 else None),
                  hands=((-190, -60), (190, -60)) if shock else None, **CENI)
    out += ball_svg(820, 1720 - abs(math.sin(t * 5)) * 220, 60, rot=t * 260)
    return out


def s1(t, a, W, D):  # keeper walks in, waves on "Ceni", sets the ball down on "falta"
    tn, tf = wa(W, ["ceni", "seni"], D * 0.45), wa(W, ["falta"], D * 0.85)
    x = -250 + 600 * ease(t / 0.6)
    wave = ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if tn <= t < tn + 1 else None
    out = player(x, 1300 + 8 * math.sin(t * 6), 0.95, face="smile", mouth=a if a > 0.05 else None, hands=wave, **CENI)
    if t >= tf:
        out += ball_svg(760, 1720 - 160 * max(0, 1 - (t - tf) / 0.4), 60)
    return out


def s2(t, a, W, D):  # free kick: on "gol" the ball flies into the top corner; keeper celebrates
    tg = wa(W, ["gol"], D * 0.1)
    out = goal(540, 1000, 1.0)
    if t < tg:
        bx, by, r = 540, 1720, 60
    else:
        k = ease((t - tg) / 0.6); bx, by, r = 540 + 170 * k, 1720 - 1020 * k + 100 * k + 200 * math.sin(k * math.pi), 60 - 25 * k
    out += ball_svg(bx, by, r, rot=t * 400)
    cel = t >= tg + 0.5
    ph = math.sin(t * 9)
    out += player(250, 1330 - (abs(math.sin(t * 5)) * 60 if cel else 0), 0.8, pose="celebrate" if cel else "stand",
                  face="joy" if cel else "smile", mouth=a if a > 0.05 else None,
                  hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if cel else None, **CENI)
    return out


def s3(t, a, W, D):  # goal counter climbs to +100 on "cien"; keeper points at it
    tc = wa(W, ["cien", "100"], D * 0.45)
    n = 0 if t < tc else min(100, int(100 * ease((t - tc) / 1.4)))
    txt = f"+{n}" if n >= 100 else f"{n}"
    out = board(540, 860, txt, 1.0 + (0.05 * math.sin(t * 30) if tc <= t < tc + 1.4 else 0))
    out += f'<text x="540" y="1010" {FONT} font-size="44" fill="#fff">GOLES DE PORTERO</text>'
    out += player(540, 1330 + 8 * math.sin(t * 6), 0.95, face="joy" if n >= 100 else "smile", mouth=a if a > 0.05 else None,
                  hands=((-150, 240), (170, -150 + 20 * math.sin(t * 10))), **CENI)
    out += ball_svg(170, 1700 - abs(math.sin(t * 4)) * 120, 55, rot=t * 200) + ball_svg(910, 1700 - abs(math.sin(t * 4 + 1)) * 120, 55, rot=-t * 200)
    return out


def s4(t, a, W, D):  # trophy pops on "récord"; RÉCORD GUINNESS stamp
    tr = wa(W, ["récord", "record"], D * 0.6)
    k = ease((t - tr) / 0.35) if t >= tr else 0
    out = trophy(540, 1330, 0.4 + 1.0 * k, label="PORTERO")
    if t >= tr:
        out += stamp(540, 830, ease((t - tr - 0.3) / 0.25), "¡RÉCORD GUINNESS!", w=820)
    out += player(860, 1560 - abs(math.sin(t * 5)) * 30, 0.55, face="joy", mouth=a if a > 0.05 else None, flip=True, **CENI)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 41, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=5), fn=s0, h="Un portero goleador", sub="¿CÓMO ES POSIBLE?"),
    dict(bg=bg_stadium(seed=17), fn=s1, big="1997", h="Rogério Ceni", sub="Portero del São Paulo"),
    dict(bg=bg_pitch(), fn=s2, h="¡Gol de falta!", sub="Y no paró hasta 2015"),
    dict(bg=bg_stadium(seed=29), fn=s3, h="Faltas y penaltis", sub="Todos con el São Paulo"),
    dict(bg=bg_trophyroom(), fn=s4, h="Ningún portero marcó más", sub="Récord Guinness"),
    dict(bg=bg_stadium(seed=33), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El portero que marcó más de 100 goles",
    thumb="NO ES DELANTERO",
    description="Rogério Ceni, portero del São Paulo, marcó su primer gol de falta en 1997 y no paró hasta 2015: "
                "más de cien goles, de falta y de penalti, todos con el mismo club. Ningún portero ha marcado más: "
                "es récord Guinness. ¿A que no lo sabías? #shorts #futbol #curiosidades #porteros #rogerioceni #record",
    tags=["fútbol", "curiosidades", "Rogério Ceni", "São Paulo", "portero goleador", "portero con más goles",
          "récord Guinness", "goles de falta", "fútbol brasileño", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Rogério Ceni, portero del São Paulo FC, marcó su primer gol de falta el 15-02-1997 (União São João 0-2 São Paulo, "
     "Campeonato Paulista)",
     "Gazeta Esportiva 'Primeiro gol de falta de Rogério Ceni completa 25 anos' (gazetaesportiva.com/fotos/fotos-destaque/"
     "primeiro-gol-de-falta-de-rogerio-ceni-completa-25-anos/); Guinness World Records 'Most goals scored by a goalkeeper "
     "(career)' (desde el 15-02-1997); Wikipedia 'List of goals scored by Rogério Ceni' (solo punto de partida)",
     "verificado 2026-12-07"),
    ("Marcó goles hasta 2015, todos con el São Paulo, de falta y de penalti; más de cien en total (131 según el club, "
     "129 según Guinness/IFFHS: por eso en voz solo 'más de cien')",
     "Guinness World Records 'Most goals scored by a goalkeeper (career)' (129, del 15-02-1997 al 26-08-2015); "
     "futdados.com 'Raio-X de todos os gols de Rogério Ceni' (131: 69 de penalti, 61 de falta, 1 en juego); "
     "CONMEBOL 'Farewell Rogério Ceni' (131)",
     "verificado 2026-12-07"),
    ("Es el portero con más goles de la historia, récord reconocido por Guinness (2014)",
     "Guinness World Records (misma ficha); Placar 'Os recordes do Rogério Ceni que são impensáveis'; "
     "These Football Times (13-10-2016)",
     "verificado 2026-12-07"),
]
