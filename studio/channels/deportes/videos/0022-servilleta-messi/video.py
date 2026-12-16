"""CURIOSIDAD #22 — El primer compromiso del FC Barcelona con Lionel Messi se firmó en una servilleta de papel
(14-12-2000, comida en el Club de Tenis Pompeia, Barcelona; Messi tenía 13 años).

Hecho histórico cerrado. Carles Rexach (secretario técnico / director deportivo del Barça) se reúne con los agentes
Josep Maria Minguella y Horacio Gaggioli; pide un papel y le dan una servilleta, en la que escribe que se compromete,
"bajo su única responsabilidad", a fichar a Messi si se mantienen las cantidades acordadas. Firman los tres. Después
llegó el contrato formal. En mayo de 2024 Bonhams la subastó (a nombre de Gaggioli) por 762.400 libras, casi un
millón de dólares (965.000-969.000 según el cambio).
Evitado en voz: nombre de Rexach (Kokoro leería mal la "x" catalana; va solo en pantalla), cifra exacta de la
subasta (las fuentes dan dólares y euros distintos: se dice "casi un millón de dólares"), el nombre del restaurante,
el tratamiento hormonal y el burofax de Minguella.

Gancho (/yt-script hookscore, 2026-12-16, puntuador calibrado en inglés): "¡El primer contrato de Messi con el Barça
se firmó... en una servilleta!" = 35/100 (WEAK, igual que los anteriores del canal). Alternativa "¿Sabías que Messi
fichó por el Barça... en una servilleta?" (misma especificidad; descartada, el CTA ya usa "¿a que no lo sabías?").
Título + portada (/yt-package title.py, 2026-12-16): "El contrato de Messi era una servilleta" + "13 AÑOS" = 94/100
(39 caracteres). Alternativa: "Messi fichó por el Barça en una servilleta" + "CASI 1 MILLÓN" = 80/100 (corte en móvil).
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_room, bg_trophyroom
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #22"

LINES = [
    "¡El primer contrato de Messi con el Barça se firmó... en una servilleta!",
    "Fue en diciembre del año dos mil, en Barcelona. Messi tenía solo trece años.",
    "En una comida, el director deportivo del Barça pidió un papel... y le dieron una servilleta.",
    "Allí escribió que se comprometía a fichar a Lionel Messi. Y la firmaron.",
    "En dos mil veinticuatro, esa servilleta se subastó por casi un millón de dólares.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Messi niño con camiseta genérica azulgrana a rayas (sin escudo ni patrocinador).
KID = dict(skin="light", hair="short", haircol="#5a3a1e", shirt="#a50044", shirt2="#004d98", stripes=True,
           shorts="#004d98", num="10", numcol="#ffd60a")
# Directivo genérico (traje), sin parecido buscado.
BOSS = dict(skin="light", hair="slick", haircol="#3b2a1e", shirt="#2b2d42", pants="#2b2d42")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
HAND = 'font-family="DejaVu Sans" font-style="italic" text-anchor="start" fill="#1d3c8f"'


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


def napkin(x, y, s=1.0, rot=0, lines=0.0, sign=0.0):
    """Paper napkin centred at (x, y). `lines` 0-1 reveals the handwriting, `sign` 0-1 draws the signatures."""
    edge = "".join(f"Q{-300 + i * 60 + 30} {-312 if i % 2 else -300} {-300 + (i + 1) * 60} -300 " for i in range(10))
    out = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})">'
           f'<path d="M-300 -300 {edge}V300 H-300 Z" fill="#fbfbf6" stroke="#d8d4c8" stroke-width="6"/>'
           f'<rect x="-270" y="-270" width="540" height="540" fill="none" stroke="#e6e1d3" stroke-width="4" stroke-dasharray="14 10"/>')
    txt = ["Me comprometo", "a fichar al", "jugador", "Lionel Messi..."]
    for i, row in enumerate(txt):
        k = max(0.0, min(1.0, lines * len(txt) - i))
        if k > 0:
            out += f'<text x="-235" y="{-170 + i * 80}" {HAND} font-size="54">{row[:max(1, int(len(row) * k))]}</text>'
    if sign > 0:
        L = 1400
        for j, (sx, sy) in enumerate([(-230, 200), (-40, 220), (130, 195)]):
            d = (f'M{sx} {sy} q20 -60 40 0 t40 0 q15 -50 30 -5 t35 10 l30 -20')
            k = max(0.0, min(1.0, sign * 3 - j))
            out += (f'<path d="{d}" fill="none" stroke="#1d3c8f" stroke-width="7" stroke-linecap="round" '
                    f'stroke-dasharray="{L}" stroke-dashoffset="{L * (1 - k):.0f}"/>')
    return out + '</g>'


def table(y=1500):
    return (f'<rect x="40" y="{y}" width="1000" height="40" rx="14" fill="#8d5a2b"/>'
            f'<rect x="110" y="{y + 40}" width="40" height="380" fill="#6b4220"/><rect x="930" y="{y + 40}" width="40" height="380" fill="#6b4220"/>')


def s0(t, a, W, D):  # kid Messi talks; the napkin flies in on "servilleta"
    ts = wa(W, ["servilleta"], D * 0.7)
    out = player(400, 1440, 0.55, face="smile", mouth=m(a), **KID)
    out += ball_svg(240, 1830, 46, rot=t * 120)
    if t >= ts:
        k = ease((t - ts) / 0.4)
        out += napkin(1200 - 420 * k, 1000, 0.15 + 0.45 * k, rot=-30 + 22 * k, lines=1, sign=1)
    return out


def s1(t, a, W, D):  # date board on "dos mil", "13 AÑOS" on "trece"
    td, tt = wa(W, ["dos", "2000", "mil"], D * 0.3), wa(W, ["trece", "13"], D * 0.75)
    out = ""
    if t >= td:
        out += board(540, 1000, "14-12-2000", 0.3 + 0.7 * ease((t - td) / 0.3), w=820)
    if t >= tt:
        out += board(780, 1290, "13 AÑOS", 0.3 + 0.55 * ease((t - tt) / 0.3), col="#ffffff", w=640, fs=110)
    out += player(300, 1500, 0.45, face="joy" if t >= tt else "smile", mouth=m(a),
                  hands=((-150, 240), (150, 240)), **KID)
    return out


def s2(t, a, W, D):  # restaurant: the director asks for paper, a hand slides a napkin on "servilleta"
    tp, ts = wa(W, ["papel"], D * 0.55), wa(W, ["servilleta"], D * 0.85)
    out = person(560, 1180, 0.55, face="shock" if t >= ts else "smile", mouth=m(a),
                 hands=((-150, -60), (150, 240)) if tp <= t < ts else None, **BOSS)
    out += table(1500)
    out += f'<rect x="210" y="1470" width="140" height="34" rx="12" fill="#ffffff"/><circle cx="830" cy="1470" r="38" fill="#e9c46a" stroke="#ffffff" stroke-width="8"/>'
    if t >= tp and t < ts:
        out += board(540, 560, "¿UN PAPEL?", 0.3 + 0.5 * ease((t - tp) / 0.3), col="#ffffff", w=760, fs=110)
    if t >= ts:
        k = ease((t - ts) / 0.4)
        out += napkin(1150 - 560 * k, 1440, 0.4, rot=10 - 10 * k)
    return out


def s3(t, a, W, D):  # big napkin: handwriting appears through the line, signatures drawn on "firmaron"
    tf = wa(W, ["firmaron"], D * 0.8)
    lines = min(1.0, t / max(0.5, tf - 0.2))
    sign = 0.0 if t < tf else min(1.0, (t - tf) / 0.9)
    out = napkin(540, 1180, 1.2, rot=-3, lines=lines, sign=sign)
    out += ball_svg(900, 1700, 40, rot=t * 90)
    return out


def s4(t, a, W, D):  # auction: framed napkin, hammer falls and price board on "millón"
    tm = wa(W, ["millón", "millon"], D * 0.75)
    out = f'<rect x="300" y="760" width="480" height="480" rx="10" fill="#5c3b0a" stroke="#ffd166" stroke-width="16"/>'
    out += napkin(540, 1000, 0.65, lines=1, sign=1)
    hit = 0.0 if t < tm else ease((t - tm) / 0.25)
    out += (f'<g transform="translate(860,1420) rotate({-40 + 40 * hit:.0f})">'
            f'<rect x="-14" y="-10" width="28" height="220" rx="10" fill="#8d5a2b"/>'
            f'<rect x="-80" y="-60" width="160" height="80" rx="18" fill="#6b4220"/></g>'
            f'<rect x="770" y="1470" width="180" height="30" rx="8" fill="#6b4220"/>')
    out += person(260, 1440, 0.45, face="shock" if t >= tm else "smile", mouth=m(a), **BOSS)
    if t >= tm:
        out += board(540, 560, "≈ 1.000.000 $", 0.3 + 0.6 * ease((t - tm) / 0.3), w=900, fs=110)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 46, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=22), fn=s0, h="Su primer contrato", sub="Una servilleta de papel"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="2000", h="Barcelona", sub="Messi tenía 13 años"),
    dict(bg=bg_room(wall="#f4e3c3", floor="#b07d4f"), fn=s2, h="¿No hay papel?", sub="Carles Rexach, director deportivo"),
    dict(bg=bg_room(wall="#d8e2ef", floor="#7d8fa6"), fn=s3, h="El compromiso", sub="Firmado en una servilleta"),
    dict(bg=bg_trophyroom(), fn=s4, h="Subasta en 2024", sub="Casi un millón de dólares"),
    dict(bg=bg_stadium(seed=69), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El contrato de Messi era una servilleta",
    thumb="13 AÑOS",
    description="Diciembre de 2000, Barcelona: en una comida, Carles Rexach, director deportivo del Barça, pide un "
                "papel y le dan una servilleta. Allí escribe que se compromete a fichar a Lionel Messi, que tenía 13 "
                "años, y la firman. En 2024 esa servilleta se subastó por casi un millón de dólares. "
                "¿A que no lo sabías? #shorts #futbol #curiosidades #messi #barcelona #servilleta",
    tags=["fútbol", "curiosidades", "Messi", "servilleta de Messi", "FC Barcelona", "Carles Rexach",
          "fichaje de Messi", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("14-12-2000, comida en Barcelona (Club de Tenis Pompeia): Rexach, Minguella y Gaggioli firman en una servilleta "
     "el compromiso de fichar a Messi; Rexach pidió un papel y le dieron una servilleta",
     "ESPN (subasta Bonhams, 2024); CNN Chile / CNN Español; NBC News; CBS Sports (firmantes)",
     "verificado"),
    ("Messi tenía 13 años (nacido el 24-06-1987)",
     "ESPN (\"a 13-year-old Messi\"); NPR (18-05-2024); NBC News",
     "verificado"),
    ("Texto: Rexach se compromete, bajo su responsabilidad, a fichar a Lionel Messi si se mantienen las cantidades "
     "acordadas; después llegó el contrato formal",
     "Canberra Times/AAP; CNN Chile; ESPN",
     "verificado"),
    ("Subastada por Bonhams en mayo de 2024 (cierre 17-05-2024) por 762.400 libras, casi un millón de dólares "
     "(965.000-969.000 $ según el cambio)",
     "ESPN; NBC News; CBS Sports; Soccerway ES (889.000 euros); NPR/OPB",
     "verificado"),
]
