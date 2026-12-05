"""CURIOSIDAD #8 — Pickles, el perro que encontró la Copa del Mundo robada (Londres, 1966).

Hecho histórico cerrado. El 20-03-1966 robaron el trofeo Jules Rimet de una exposición filatélica en el Central Hall
de Westminster (Londres), meses antes del Mundial de Inglaterra. Días después (27-03-1966) Pickles, un perro mestizo
tipo collie, lo olfateó envuelto en papel de periódico bajo un seto en Upper Norwood (sur de Londres) mientras
paseaba con su dueño, David Corbett. Inglaterra ganó el Mundial (4-2 a Alemania Occidental) y Pickles fue invitado
al banquete de celebración. En voz se evita el número exacto de días, la edad del perro (las fuentes discrepan) y
el lugar exacto (seto/entrada). Pickles se escribe "Píkels" en LINES para la voz; en pantalla, "Pickles".

Gancho (/yt-script hookscore, 2026-12-05): "¡Robaron la Copa del Mundo... y la encontró un perro!" = 35/100 (WEAK;
puntuador calibrado en inglés; "¡Un perro encontró la Copa del Mundo que habían robado!" = 35, "¡Este perro salvó
el Mundial de mil novecientos sesenta y seis!" < 35). Se queda el de giro (robo -> perro).
Título + portada (/yt-package title.py, 2026-12-05): "Un perro encontró la Copa del Mundo robada (1966)" +
"DETECTIVE PICKLES" = 98/100 (49 caracteres; aviso: en móvil se corta en "...Copa del Mundo"). "Robaron la Copa
del Mundo y la encontró un perro" + "PERRO HÉROE" = 62 (sin número, portada repetía "perro").
"""
import math
from art import player, ball_svg, trophy, animal, person, bg_stadium, bg_room, bg_meadow, bg_trophyroom
from core import ease, wt, confetti_fall
from kits import ENG

TAG = "CURIOSIDAD #8"

LINES = [
    "¡Robaron la Copa del Mundo... y la encontró un perro!",
    "Londres, mil novecientos sesenta y seis. Meses antes del Mundial, roban el trofeo de una exposición.",
    "Días después, un perro llamado Píkels olfatea un paquete escondido bajo un seto.",
    "¡Dentro, envuelto en papel de periódico, estaba el trofeo del Mundial!",
    "Inglaterra ganó aquel Mundial, ¡y Píkels fue invitado a la fiesta de los campeones!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

DOG = dict(kind="perro")
OWNER = dict(skin="light", hair="short", haircol="#3a2a1f", shirt="#6b705c", pants="#22223b")
GUARD = dict(skin="light", hair="buzz", haircol="#111", shirt="#1d3557", pants="#1d3557", cap="#1d3557")
MOORE = dict(skin="light", hair="short", haircol="#d8b26e", num="6", **ENG)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write 'Pickles' or numbers as digits)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def parcel(x, y, s, k_open=0.0):
    """Newspaper parcel; k_open 0..1 folds the paper down."""
    lines = "".join(f'<line x1="-100" y1="{-50 + i * 22}" x2="100" y2="{-50 + i * 22}" stroke="#777" stroke-width="5"/>' for i in range(5))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<g transform="translate(0,{140 * k_open:.0f}) scale(1,{1 - 0.7 * k_open:.2f})">'
            f'<rect x="-130" y="-80" width="260" height="160" rx="14" fill="#efe9dc" stroke="#555" stroke-width="6"/>{lines}'
            f'<rect x="-120" y="-72" width="90" height="50" fill="#bbb"/></g></g>')


def s0(t, a, W, D):  # empty pedestal + "ROBADA" stamp on "robaron"; dog pops in with trophy on "perro"
    tr, tp = wt(W, "robaron", 0.2), wt(W, "perro", D * 0.75)
    out = '<rect x="390" y="1080" width="300" height="60" rx="10" fill="#5a3d1e"/><rect x="420" y="1140" width="240" height="300" fill="#3e2a14"/>'
    if t >= tr and t < tp:
        k = ease((t - tr) / 0.25)
        out += (f'<g transform="translate(540,880) rotate(-10) scale({1.6 - 0.6 * k:.2f})" opacity="{k:.2f}">'
                f'<rect x="-230" y="-60" width="460" height="110" rx="18" fill="none" stroke="#e63946" stroke-width="12"/>'
                f'<text x="0" y="18" {FONT} font-size="56" fill="#e63946">¡ROBADA!</text></g>')
    if t >= tp:
        k = ease((t - tp) / 0.4)
        out += confetti_fall(t, 8) + trophy(540, 1080, 0.9 * k + 0.01)
        out += animal(-200 + 470 * k, 1420 + 10 * math.sin(t * 8), 0.8, face="joy", mouth=a if a > 0.05 else None,
                      hands=((-150, 200), (175, -60 - 30 * math.sin(t * 10))), **DOG)
    return out


def s1(t, a, W, D):  # trophy in a glass case; it vanishes on "roban", guard is shocked
    tr = wt(W, "roban", D * 0.6)
    gone = t >= tr
    case = ('<rect x="560" y="1500" width="380" height="80" fill="#5a3d1e"/>'
            '<rect x="580" y="980" width="340" height="520" fill="#bde0fe" opacity=".25" stroke="#fff" stroke-width="8"/>')
    tro = "" if gone else trophy(750, 1380, 0.9)
    q = (f'<text x="750" y="1300" {FONT} font-size="220" fill="#e63946" opacity="{ease((t - tr) / 0.3):.2f}">?</text>') if gone else ""
    return case + tro + q + person(270, 1300 + 6 * math.sin(t * 5), 0.9, face="shock" if gone else "smile",
                                   mouth=a if (a > 0.05 and not gone) else None,
                                   hands=((-170, -100), (170, -100)) if gone else None,
                                   tilt=4 * math.sin(t * 20) if gone and t < tr + 0.6 else 0, **GUARD)


def hedge():
    return "".join(f'<circle cx="{x}" cy="{1420 + (x % 3) * 15}" r="110" fill="#2d6a4f"/>' for x in range(560, 1180, 110)) + \
        '<rect x="520" y="1440" width="600" height="120" fill="#2d6a4f"/>'


def s2(t, a, W, D):  # owner + dog walk; dog sniffs the hedge on "olfatea" and the parcel shows
    ts = wt(W, "olfat", D * 0.6)
    k = ease(t / 0.6)
    sniff = t >= ts
    out = hedge()
    if sniff:
        out += parcel(760, 1560, 0.8 * ease((t - ts) / 0.3) + 0.01)
    dog_x = -150 + 650 * k
    return (out + person(dog_x - 250, 1240 + 8 * math.sin(t * 6), 0.8, face="smile", **OWNER)
            + animal(dog_x, 1450 + (10 * math.sin(t * 25) if sniff else 8 * math.sin(t * 6)), 0.65,
                     face="shock" if sniff else "smile", mouth=a if a > 0.05 else None, tilt=-12 if sniff else 0, **DOG))


def s3(t, a, W, D):  # parcel opens on "periódico"; trophy rises with a flash on "trofeo"
    tn, tt = wt(W, "peri", D * 0.4), wt(W, "trofeo", D * 0.75)
    ko = ease((t - tn) / 0.6) if t >= tn else 0
    out = '<ellipse cx="540" cy="1100" rx="420" ry="560" fill="#ffd166" opacity=".08"/>'
    if t >= tt:
        k = ease((t - tt) / 0.4)
        out += (f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.5 - (t - tt) * 1.5):.2f}"/>'
                + trophy(540, 1250 - 160 * k, 0.6 + 0.5 * k))
    out += parcel(540, 1500, 1.1, ko)
    return (out + person(190, 1380, 0.65, face="joy" if t >= tt else "shock", mouth=a if a > 0.05 else None,
                         hands=((-160, -110), (160, -110)) if t >= tt else None, **OWNER)
            + animal(890, 1500 - (abs(math.sin(t * 6)) * 60 if t >= tt else 0), 0.55, flip=True,
                     face="joy" if t >= tt else "smile", **DOG))


def s4(t, a, W, D):  # England player lifts the trophy on "ganó"; dog joins the party on "Pickles"
    tg = wa(W, ["ganó", "gano"], D * 0.3)
    tp = wa(W, ["píkels", "pikels", "pickles", "invitado"], D * 0.6)
    won = t >= tg
    ph = math.sin(t * 9)
    out = confetti_fall(t, 4) if won else ""
    out += player(330, 1300 - (abs(math.sin(t * 4.5)) * 80 if won else 0), 0.85, pose="celebrate" if won else "stand",
                  face="joy" if won else "smile", mouth=a if (a > 0.05 and t < tp) else None,
                  hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if won else None, **MOORE)
    if won:
        out += trophy(330, 820, 0.5)
    if t >= tp:
        k = ease((t - tp) / 0.4)
        out += animal(1300 - 520 * k, 1480 - abs(math.sin(t * 6)) * 70, 0.6, flip=True, face="joy",
                      mouth=a if a > 0.05 else None, hands=((-175, -60), (175, -60)), **DOG)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 18, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_trophyroom(), fn=s0, h="La Copa del Mundo, robada", sub="DETECTIVE PICKLES"),
    dict(bg=bg_room(wall="#d8e2dc", floor="#9c6644"), fn=s1, big="1966", h="Londres", sub="Roban el trofeo de una exposición"),
    dict(bg=bg_meadow(seed=3), fn=s2, h="Días después...", sub="Pickles olfatea un paquete"),
    dict(bg='<rect width="1080" height="1920" fill="#14110f"/>', fn=s3, h="Envuelto en periódico", sub="¡El trofeo del Mundial!"),
    dict(bg=bg_stadium(seed=6), fn=s4, h="Inglaterra, campeona", sub="Y Pickles, invitado a la fiesta"),
    dict(bg=bg_stadium(seed=13), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Un perro encontró la Copa del Mundo robada (1966)",
    thumb="DETECTIVE PICKLES",
    description="En marzo de 1966, meses antes del Mundial de Inglaterra, robaron el trofeo Jules Rimet de una "
                "exposición en Londres. Días después, un perro llamado Pickles lo encontró envuelto en papel de periódico "
                "bajo un seto mientras paseaba con su dueño. Inglaterra ganó el Mundial y Pickles fue invitado a la "
                "fiesta de los campeones. ¿A que no lo sabías? #shorts #futbol #mundial #curiosidades #inglaterra",
    tags=["fútbol", "curiosidades", "mundial", "Mundial 1966", "Copa Jules Rimet", "Pickles", "Inglaterra",
          "trofeo robado", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("El 20-03-1966 robaron el trofeo Jules Rimet de una exposición (Central Hall de Westminster, Londres), "
     "meses antes del Mundial de Inglaterra",
     "Washington Post 'When the World Cup trophy was stolen—and found by a dog named Pickles' (20-11-2022, "
     "washingtonpost.com/history/2022/11/20/world-cup-trophy-heist-pickles/); CNN 'Dog who saved the World Cup for "
     "England' (18-06-2010, edition.cnn.com/2010/LIVING/06/18/mf.pickles.world.cup.trophy/); FIFA.com 'The story of "
     "the FIFA World Cup trophy'; Wikipedia '1966 theft of the Jules Rimet Trophy' (solo apoyo)",
     "pendiente (fuentes consultadas 2026-12-05)"),
    ("Días después (27-03-1966) el perro Pickles lo encontró envuelto en papel de periódico bajo un seto en el sur "
     "de Londres (Upper Norwood), paseando con su dueño David Corbett",
     "Washington Post (misma pieza); CNN (misma pieza); Bloomberg 20-03-2026 (dice 'entrada', no seto: en voz se "
     "dice 'seto' como WaPo/CNN)",
     "pendiente (fuentes consultadas 2026-12-05)"),
    ("Inglaterra ganó el Mundial de 1966 (4-2 a Alemania Occidental) y Pickles fue invitado al banquete de celebración",
     "Washington Post (misma pieza); CNN (misma pieza); FIFA.com (resultado de la final)",
     "pendiente (fuentes consultadas 2026-12-05)"),
]
