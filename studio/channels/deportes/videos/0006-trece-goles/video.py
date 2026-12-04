"""CURIOSIDAD #6 — Archie Thompson marca 13 goles en el Australia 31-0 Samoa Americana (11-04-2001).

Hecho histórico cerrado: los dos récords (mayor goleada entre selecciones absolutas y más goles de un jugador en
un partido absoluto) siguen vigentes según FIFA. Ojo: un juvenil (Nazriev, sub-17) marcó 14, por eso el guion
dice "selecciones absolutas".

Gancho (/yt-script hookscore, 2026-12-04): "¡Un delantero metió trece goles en un solo partido! Y era para ir al
Mundial." = 35/100 (WEAK; puntuador calibrado en inglés; las alternativas "¡Treinta y uno a cero!..." y
"¡Trece goles de un solo jugador...!" sacaron 34). Se queda el dato más raro primero, como pide la biblia.
Título + portada (/yt-package title.py, 2026-12-04): "Marcó 13 goles en un solo partido (y era oficial)" +
"31 A 0" = 98/100 (49 caracteres; aviso: en móvil se corta en "(y...").
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #6"

LINES = [
    "¡Un delantero metió trece goles en un solo partido! Y era para ir al Mundial.",
    "Año dos mil uno, clasificación para el Mundial: Australia contra Samoa Americana.",
    "Samoa llegó con un equipo improvisado: del equipo original, solo podía jugar el portero.",
    "¡Archie Thompson marcó trece! Nadie ha marcado más en un partido entre selecciones absolutas.",
    "El resultado: ¡treinta y uno a cero! La mayor goleada de la historia entre selecciones.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Colores de selección, sin escudos ni letras
AUS = dict(shirt="#ffcd00", shirt2="#00843d", shorts="#00843d", numcol="#00843d")   # oro y verde
ASA = dict(shirt="#1d3c8f", shirt2="#c8102e", shorts="#ffffff", numcol="#ffffff")   # azul, rojo y blanco
GK = dict(shirt="#2a9d8f", shorts="#111111", numcol="#ffffff")                       # portero
THOMPSON = dict(skin="light", hair="buzz", haircol="#2b1d14", num="9", **AUS)
ASAP = dict(skin="brown", hair="curly", haircol="#111", num="10", **ASA)
SALAPU = dict(skin="brown", hair="short", haircol="#111", num="1", **GK)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper writes numbers as digits, so pass both forms)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def ball_grid(t, t0, n, x0=170, y0=1480, dx=150, dy=150, cols=5, r=55):
    """Up to n balls pop in one by one from t0 (0.12 s apart)."""
    out = ""
    for i in range(n):
        ti = t0 + i * 0.12
        if t < ti:
            break
        k = ease((t - ti) / 0.25)
        x, y = x0 + (i % cols) * dx, y0 + (i // cols) * dy
        out += f'<g transform="translate({x},{y}) scale({0.3 + 0.7 * k:.2f})">{ball_svg(0, 0, r, rot=t * 90 + i * 30)}</g>'
    return out


def s0(t, a, W, D):  # Thompson talks on the left; 13 balls pop in on "trece"
    tt = wa(W, ["trece", "13"], D * 0.3)
    p = player(260, 1180 + 8 * math.sin(t * 5), 0.85, face="joy" if t >= tt else "smile",
               mouth=a if a > 0.05 else None, hands=((-150, 240), (170, -110)) if t >= tt else None, **THOMPSON)
    return p + ball_grid(t, tt, 13, x0=620, y0=1000, dx=115, dy=130, cols=4, r=48)


def s1(t, a, W, D):  # both walk in; each waves when its country is named
    tA, tS = wt(W, "australia", D * 0.6), wt(W, "samoa", D * 0.8)
    xa, xs = -250 + 520 * ease(t / 0.5), 1330 - 520 * ease(t / 0.5)
    wave = lambda on: ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if on else None
    ma = a if (t < tS and a > 0.05) else None
    ms = a if (t >= tS and a > 0.05) else None
    return (player(xa, 1330 + 8 * math.sin(t * 6), 0.95, face="smile", mouth=ma, hands=wave(tA <= t < tA + 1.2), **THOMPSON)
            + player(xs, 1330 + 8 * math.sin(t * 6 + 1.5), 0.95, flip=True, face="smile", mouth=ms, hands=wave(tS <= t < tS + 1.2), **ASAP))


def s2(t, a, W, D):  # empty shirts fade out on "original"; the goalkeeper alone, spotlit on "portero"
    to, tp = wt(W, "original", D * 0.45), wt(W, "portero", D * 0.8)
    out = ""
    fade = max(0.0, 1 - (t - to) / 0.6) if t >= to else 1.0
    for i, x in enumerate((180, 360, 720, 900)):
        if fade > 0:
            out += f'<g opacity="{0.8 * fade:.2f}">{player(x, 1450, 0.5, face="smile", num="", **{k: v for k, v in ASAP.items() if k != "num"})}</g>'
    if t >= tp:
        k = ease((t - tp) / 0.3)
        out += f'<ellipse cx="540" cy="1760" rx="{260 * k:.0f}" ry="{60 * k:.0f}" fill="#fffbe0" opacity=".45"/>'
        out += (f'<g transform="translate(830,1050) scale({0.4 + 0.6 * k:.2f})"><rect x="-120" y="-70" width="240" height="120" rx="24" '
                f'fill="#ffd60a" stroke="#111" stroke-width="8"/><text x="0" y="20" {FONT} font-size="70" fill="#111">1/20</text></g>')
    shake = 5 * math.sin(t * 18) if t >= tp else 0
    return out + player(540, 1330 + 6 * math.sin(t * 4), 0.9, face="shock" if t >= tp else "smile",
                        mouth=a if a > 0.05 else None, hands=((-185, -60), (185, -60)), tilt=shake, **SALAPU)


def s3(t, a, W, D):  # celebration; goal counter climbs to 13 by "trece"
    tt = wa(W, ["trece", "13"], D * 0.3)
    n = min(13, int(13 * ease(t / max(0.3, tt + 0.2))))
    ph = math.sin(t * 9)
    counter = (f'<g transform="translate(820,1080)"><circle r="120" fill="#fff" stroke="#00843d" stroke-width="18"/>'
               f'<text y="45" font-family="DejaVu Sans Mono" font-weight="bold" font-size="130" text-anchor="middle" fill="#00843d">{n}</text></g>')
    return (confetti_fall(t, 6) + counter
            + player(400, 1300 - abs(math.sin(t * 4.5)) * 110, 1.0, pose="celebrate", face="joy",
                     mouth=a if a > 0.05 else None, hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)),
                     tilt=5 * math.sin(t * 4.5), **THOMPSON))


def s4(t, a, W, D):  # scoreboard shows 31-0 on "treinta"; flash; both players react
    tr = wa(W, ["treinta", "31"], D * 0.3); show = t >= tr
    sb = bg_scoreboard("AUSTRALIA", "SAMOA AM.", "31" if show else "–", "0" if show else "–", "#00843d", "#1d3c8f",
                       "Clasificación Mundial 2002")
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.5 - (t - tr) * 1.5) if show else 0:.2f}"/>'
    return (sb + flash
            + player(270, 1560 - (abs(math.sin(t * 5)) * 50 if show else 0), 0.55, pose="celebrate" if show else "stand",
                     face="joy" if show else "smile", mouth=a if a > 0.05 else None, **THOMPSON)
            + player(810, 1560, 0.55, flip=True, pose="sad" if show else "stand", face="sad" if show else "smile", **SALAPU))


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 13, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=6), fn=s0, big="13", h="goles en un partido"),
    dict(bg=bg_stadium(seed=3), fn=s1, big="2001", h="Camino al Mundial", sub="Australia vs Samoa Americana"),
    dict(bg=bg_pitch(), fn=s2, h="Un equipo improvisado", sub="Del equipo original, solo el portero"),
    dict(bg=bg_stadium(seed=8), fn=s3, h="Archie Thompson", sub="Récord en selecciones absolutas"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s4, sub="La mayor goleada entre selecciones"),
    dict(bg=bg_stadium(seed=11), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Marcó 13 goles en un solo partido (y era oficial)",
    thumb="31 A 0",
    description="El 11 de abril de 2001, en la clasificación para el Mundial 2002, Australia ganó 31-0 a Samoa "
                "Americana y Archie Thompson marcó 13 goles: la mayor goleada entre selecciones y el récord de goles "
                "de un jugador en un partido internacional absoluto. ¿A que no lo sabías? "
                "#shorts #futbol #mundial #curiosidades #records",
    tags=["fútbol", "curiosidades", "récords", "Archie Thompson", "Australia", "Samoa Americana", "31-0",
          "mayor goleada", "Mundial 2002", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Australia 31-0 Samoa Americana, 11-04-2001, Coffs Harbour, clasificación de Oceanía para el Mundial 2002; "
     "mayor victoria de la historia entre selecciones absolutas",
     "FIFA 'The story behind an unlikely world record' (inside.fifa.com/en/news/the-story-behind-an-unlikely-world-record; "
     "ES: inside.fifa.com/es/news/31-0-la-intrahistoria-de-un-record-inverosimil); CBC Sports "
     "(cbc.ca/sports/soccer/australians-set-world-cup-soccer-scoring-record-1.254320); Socceroos.com.au "
     "('Watch: Australia 31-0 American Samoa, 20 years on')",
     "verificado 2026-12-04 (dato muy documentado: FIFA, CBC, FourFourTwo, Socceroos)"),
    ("Archie Thompson marcó 13 goles, récord de un jugador en un partido internacional absoluto (el marcador mostró "
     "32-0 y 14 goles; el recuento oficial dejó 31-0 y 13). Un sub-17 (Nazriev) marcó 14: por eso 'absolutas'",
     "FIFA (misma pieza); Wikipedia 'Australia 31–0 American Samoa' y 'Archie Thompson' (solo apoyo); "
     "FourFourTwo 'Australia 31-0 American Samoa: The loneliest game in history'",
     "verificado 2026-12-04"),
    ("Samoa Americana tuvo problemas de pasaportes: de los 20 del equipo original solo podía jugar el portero, "
     "Nicky Salapu (20 años); el resto fueron sustitutos improvisados",
     "FourFourTwo (misma pieza); FIFA (misma pieza); Wikipedia 'Nicky Salapu' (solo apoyo)",
     "verificado 2026-12-04"),
]
