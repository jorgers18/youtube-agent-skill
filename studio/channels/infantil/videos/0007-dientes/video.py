"""¡APRENDEMOS! #6 — Nos lavamos los dientes (hábito). For children 2-5.

Same pattern as 0006-cuerpo: question -> answer, big word on screen, gentle moves.
Simple and true: we use a toothbrush, only a little toothpaste, brush top and bottom teeth,
in the morning and at night. Everything happens in a bathroom drawn here with mid-tone tiles so the
light animals (white bunny, cream bellies) stand out clearly.
"""
import math
from art import animal, ANIMALS
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Nos lavamos los dientes?",
    "¿Qué usamos? ¡El cepillo de dientes!",
    "¿Cuánta pasta ponemos? ¡Solo un poquito!",
    "¿Cómo cepillamos? ¡Arriba y abajo, así!",
    "¿Cuándo nos lavamos? ¡Por la mañana y por la noche!",
    "Repasamos: cepillo, pasta, ¡arriba y abajo!",
    "¿Cómo quedan los dientes? ¡Limpios y brillantes!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

# brush handle colour per animal (strong colours, readable over the tiles)
BRUSH = {"oso": "#ef476f", "gato": "#8338ec", "conejo": "#ff8800", "perro": "#06d6a0"}
# word colours: (fill, dark outline)
WCOL = {"cepillo": ("#ffd93d", "#8a5a00"), "pasta": ("#ff8fab", "#b8336a"), "arriba": ("#ffffff", "#1d4fa8"),
        "mañana": ("#ffd93d", "#8a5a00"), "noche": ("#c7d2ff", "#2b2d7c"), "limpios": ("#ffffff", "#03805f")}


# ------------------------------------------------------------------ background
def bg_bath(wall="#4ea8de", line="#3b8fc4", floor="#2a6f97"):
    """Friendly bathroom: mid-tone tiles (not pale, so white/cream animals keep their contrast) and a rug."""
    o = [f'<rect width="1080" height="1920" fill="{wall}"/>']
    for x in range(0, 1081, 120):
        o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="1420" stroke="{line}" stroke-width="6"/>')
    for y in range(0, 1421, 120):
        o.append(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="{line}" stroke-width="6"/>')
    o.append(f'<rect x="0" y="1420" width="1080" height="500" fill="{floor}"/>')
    for x in range(-200, 1200, 160):
        o.append(f'<line x1="{x}" y1="1420" x2="{x - 120}" y2="1920" stroke="#245f82" stroke-width="5"/>')
    o.append('<ellipse cx="540" cy="1690" rx="420" ry="100" fill="#ffb4a2" opacity=".9"/>')
    return "".join(o)


# ------------------------------------------------------------------ props
def brush(x, y, ang, sc, col, paste=0.0):
    """Toothbrush centred on its head at (x, y), handle to the right at angle ang. paste 0..1 = tiny blob."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({sc:.2f})">',
         f'<rect x="20" y="-11" width="170" height="22" rx="11" fill="{col}" stroke="#222" stroke-width="4"/>',
         f'<rect x="-45" y="-14" width="75" height="28" rx="12" fill="{col}" stroke="#222" stroke-width="4"/>',
         '<rect x="-40" y="-40" width="62" height="28" rx="6" fill="#fff" stroke="#222" stroke-width="4"/>',
         '<path d="M-28 -38 v24 M-16 -38 v24 M-4 -38 v24 M8 -38 v24" stroke="#9ad0ec" stroke-width="3"/>']
    if paste > 0:
        p = ease(min(1, paste))
        o.append(f'<g transform="translate(-9,-46) scale({p:.2f})"><ellipse rx="14" ry="10" fill="#e6fbff" '
                 f'stroke="#2a9dc4" stroke-width="3"/><path d="M-8 -2 q8 -6 16 0" stroke="#4cc9f0" stroke-width="4" '
                 f'fill="none"/></g>')
    o.append('</g>')
    return "".join(o)


def tube(x, y, ang, sc, squeeze=0.0):
    """Toothpaste tube (generic, no brand), nozzle on the left."""
    k = 1 - 0.12 * ease(min(1, squeeze))
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({sc:.2f},{sc * k:.2f})">'
            '<path d="M-60 -34 L120 -46 L120 46 L-60 34Z" fill="#fff" stroke="#222" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-10" y="-30" width="90" height="60" rx="10" fill="#4cc9f0"/>'
            '<path d="M10 0 h50" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
            '<rect x="118" y="-50" width="18" height="100" rx="5" fill="#bbb" stroke="#222" stroke-width="4"/>'
            '<rect x="-92" y="-20" width="34" height="40" rx="8" fill="#ef476f" stroke="#222" stroke-width="5"/></g>')


def grin(ax, ay, s, shine=0.0, t=0.0):
    """Open happy smile showing white teeth (drawn over the animal's muzzle)."""
    o = [f'<g transform="translate({ax:.0f},{ay:.0f}) scale({s:.3f})">',
         '<path d="M-50 -38 Q0 -34 50 -38 Q46 22 0 24 Q-46 22 -50 -38Z" fill="#7a2a2a" stroke="#222" stroke-width="5" stroke-linejoin="round"/>',
         '<ellipse cx="0" cy="10" rx="24" ry="9" fill="#ff7a8a"/>',
         '<path d="M-45 -36 Q0 -32 45 -36 L42 -16 Q0 -11 -42 -16Z" fill="#fff"/>',
         '<path d="M-22 -35 v19 M0 -34 v21 M22 -35 v19" stroke="#cfd8dc" stroke-width="3"/>']
    if shine > 0:
        a = min(1, shine)
        for j, (sx, sy) in enumerate(((-62, -60), (60, -66), (8, -78))):
            r = 11 * (0.8 + 0.35 * math.sin(t * 6 + j * 2))
            o.append(f'<path d="M{sx} {sy - 2 * r:.0f} L{sx + r * .45:.0f} {sy - r * .45:.0f} L{sx + 2 * r:.0f} {sy} '
                     f'L{sx + r * .45:.0f} {sy + r * .45:.0f} L{sx} {sy + 2 * r:.0f} L{sx - r * .45:.0f} {sy + r * .45:.0f} '
                     f'L{sx - 2 * r:.0f} {sy} L{sx - r * .45:.0f} {sy - r * .45:.0f}Z" fill="#fff" stroke="#ffd93d" '
                     f'stroke-width="3" opacity="{a:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def brushing(ax, ay, s, kind, t, paste=1.0):
    """Paw in front of the face holding the brush on the teeth, gently moving up and down."""
    a = ANIMALS[kind]
    dy = 16 * math.sin(t * 6.5)
    hx, hy = ax + 150 * s, ay + (-14 + dy) * s
    out = grin(ax, ay, s)
    out += brush(ax - 4 * s, ay + (-22 + dy) * s, 0, s * 0.8, BRUSH[kind], paste)
    out += (f'<line x1="{ax + 165 * s:.0f}" y1="{ay + 40 * s:.0f}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{a["body"]}" '
            f'stroke-width="{50 * s:.0f}" stroke-linecap="round"/>'
            f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="{30 * s:.0f}" fill="{a["belly"]}" stroke="{a["body"]}" '
            f'stroke-width="{6 * s:.0f}"/>')
    return out


def updown(x, y, t, k=1.0, sc=1.0):
    """Two soft arrows (up and down) that pulse in turn."""
    if k <= 0:
        return ""
    a = min(1, k)
    up = 1 + 0.15 * max(0, math.sin(t * 6.5))
    dn = 1 + 0.15 * max(0, -math.sin(t * 6.5))
    arr = ('<path d="M0 -60 L46 0 L18 0 L18 50 L-18 50 L-18 0 L-46 0Z" fill="#ffd93d" stroke="#222" '
           'stroke-width="7" stroke-linejoin="round"/>')
    return (f'<g opacity="{a:.2f}" transform="translate({x},{y}) scale({sc})">'
            f'<g transform="translate(0,-70) scale({up:.2f})">{arr}</g>'
            f'<g transform="translate(0,70) rotate(180) scale({dn:.2f})">{arr}</g></g>')


def sun(x, y, k, t):
    if k <= 0:
        return ""
    s = 0.3 + 0.7 * ease(min(1, k))
    rays = "".join(f'<line x1="{80 * math.cos(math.radians(a)):.0f}" y1="{80 * math.sin(math.radians(a)):.0f}" '
                   f'x2="{112 * math.cos(math.radians(a)):.0f}" y2="{112 * math.sin(math.radians(a)):.0f}" '
                   f'stroke="#ffb703" stroke-width="14" stroke-linecap="round"/>' for a in range(0, 360, 45))
    return (f'<g transform="translate({x},{y + 8 * math.sin(t * 3):.0f}) rotate({10 * t:.0f}) scale({s:.2f})">{rays}'
            '<circle r="66" fill="#ffd93d" stroke="#e09f00" stroke-width="7"/></g>'
            f'<g transform="translate({x},{y + 8 * math.sin(t * 3):.0f}) scale({s:.2f})">'
            '<circle cx="-22" cy="-10" r="8" fill="#222"/><circle cx="22" cy="-10" r="8" fill="#222"/>'
            '<path d="M-24 14 Q0 36 24 14" stroke="#222" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def moon(x, y, k, t):
    if k <= 0:
        return ""
    s = 0.3 + 0.7 * ease(min(1, k))
    return (f'<g transform="translate({x},{y + 8 * math.sin(t * 3 + 1):.0f}) scale({s:.2f})">'
            '<circle r="100" fill="#2b2d7c" stroke="#fff" stroke-width="8"/>'
            '<path d="M18 -62 A64 64 0 1 0 18 62 A50 50 0 1 1 18 -62Z" fill="#fff3b0" stroke="#e0c050" stroke-width="5"/>'
            '<path d="M-30 -6 q8 -8 16 0" stroke="#222" stroke-width="6" fill="none" stroke-linecap="round"/>'
            '<path d="M-34 20 Q-22 30 -10 20" stroke="#222" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<circle cx="50" cy="-40" r="7" fill="#fff"/><circle cx="62" cy="34" r="5" fill="#fff"/></g>')


def word(txt, key, k, y=640, x=540, fs=None):
    """Big word that pops in (k 0..1)."""
    if k <= 0:
        return ""
    fill, dark = WCOL[key]
    s = 0.4 + 0.6 * ease(min(1, k))
    fs = fs or min(160, int(900 / (0.72 * len(txt))))
    base = f'font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{fill}"'
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-4)">'
            f'<text {base} stroke="{dark}" stroke-width="{fs * 0.2:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base} stroke="#fff" stroke-width="{fs * 0.07:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base}>{txt}</text></g>')


def qmark(t, x, y, k=1.0):
    if k <= 0:
        return ""
    yy = y + 14 * math.sin(t * 3)
    return (f'<g transform="translate({x},{yy:.0f}) rotate({8 * math.sin(t * 2):.1f})" opacity="{min(1, k):.2f}">'
            f'<circle r="78" fill="#fff" stroke="#c77dff" stroke-width="10"/>'
            f'<text y="42" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" '
            f'fill="#c77dff">?</text></g>')


def hop_y(t, ts, said):
    return abs(math.sin((t - ts) * 5)) * 40 if said and t < ts + 1.2 else 6 * abs(math.sin(t * 3))


# ------------------------------------------------------------------ scenes
def s0(t, a, W, D):  # hello: the bear waves, little brush on the shelf area
    w = 22 * math.sin(t * 6)
    return animal(540, 1300, 1.15, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                  hands=((-150, 200), (170 + w, -80)))


def s1(t, a, W, D):  # what do we use? the toothbrush appears in the raised paw
    ts = wt(W, "cepill", D * 0.4); said = t >= ts
    ax, ay, s = 540, 1300, 1.15
    y = ay - hop_y(t, ts, said)
    if said:
        hx, hy = 175, -110
        out = animal(ax, y, s, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                     hands=((-150, 200), (hx, hy)))
        k = (t - ts) / 0.35
        out += brush(ax + hx * s + 10, y + hy * s - 70 * ease(min(1, k)), -70, 1.1 * (0.5 + 0.5 * ease(min(1, k))),
                     BRUSH["oso"])
        out += word("¡CEPILLO!", "cepillo", k)
    else:
        out = animal(ax, y, s, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                     hands=((-175, 60), (175, 60)))
        out += qmark(t, 840, 760)
    return out


def s2(t, a, W, D):  # how much paste? only a little bit (pea-sized blob)
    ts = wt(W, "solo", D * 0.5); said = t >= ts
    k = (t - ts) / 0.5 if said else 0
    out = brush(470, 930, 0, 1.5, BRUSH["perro"], paste=k)
    out += tube(300, 780, 205 - 6 * ease(min(1, k)), 1.2, squeeze=k)
    y = 1330 - hop_y(t, ts, said)
    out += animal(540, y, 1.1, kind="perro", face="joy" if said and t < ts + 0.6 else "smile",
                  mouth=a if a > 0.05 else None, hands=((-160, 180), (160, 180)))
    if said:
        out += word("¡UN POQUITO!", "pasta", (t - ts) / 0.35, y=600)
    else:
        out += qmark(t, 860, 1010)
    return out


def s3(t, a, W, D):  # how do we brush? up and down
    ts = wt(W, "arriba", D * 0.4); said = t >= ts
    ax, s = 540, 1.2
    y = 1300 - (6 * abs(math.sin(t * 3)) if said else hop_y(t, ts, False))
    if said:
        out = animal(ax, y, s, kind="gato", face="smile", hands=((-150, 200), (165, 40)))
        out += brushing(ax, y, s, "gato", t)
        out += updown(870, 1020, t, (t - ts) / 0.3)
        out += word("¡ARRIBA Y ABAJO!", "arriba", (t - ts) / 0.35, y=650)
    else:
        out = animal(ax, y, s, kind="gato", face="smile", mouth=a if a > 0.05 else None,
                     hands=((-150, 200), (175, -60)))
        out += brush(ax + 175 * s + 10, y - 60 * s - 60, -70, 1.0, BRUSH["gato"], paste=1)
        out += qmark(t, 250, 780)
    return out


def s4(t, a, W, D):  # when? in the morning and at night
    tm = wt(W, "mañana", D * 0.35); tn = wt(W, "noche", D * 0.8)
    ax, s = 540, 1.05
    y = 1340 - 6 * abs(math.sin(t * 3))
    out = sun(230, 720, (t - tm) / 0.4, t) + moon(850, 720, (t - tn) / 0.4, t)
    if t >= tm:
        out += word("MAÑANA", "mañana", (t - tm) / 0.35, y=900, x=230, fs=72)
    if t >= tn:
        out += word("NOCHE", "noche", (t - tn) / 0.35, y=900, x=850, fs=72)
    if t >= tm:
        out += animal(ax, y, s, kind="conejo", face="smile", hands=((-150, 200), (165, 40)))
        out += brushing(ax, y, s, "conejo", t)
    else:
        out += animal(ax, y, s, kind="conejo", face="smile", mouth=a if a > 0.05 else None,
                      hands=((-175, 60), (175, 60)))
        out += qmark(t, 540, 760)
    return out


TRIO = ((200, "oso"), (540, "gato"), (880, "conejo"))


def s5(t, a, W, D):  # recap: brush, paste, up and down
    tc, tp, ta = (wt(W, "cepill", D * 0.15), wt(W, "pasta", D * 0.35), wt(W, "arriba", D * 0.55))
    out = ""
    for i, (x, kind) in enumerate(TRIO):
        hot = (tc, tp, ta)[i]
        on = t >= hot
        hop = abs(math.sin((t - hot) * 6)) * 35 if hot <= t < hot + 1.2 else 5 * abs(math.sin(t * 3 + i))
        y, s = 1340 - hop, 0.62
        if i == 2 and on:
            out += animal(x, y, s, kind=kind, face="smile", hands=((-150, 200), (165, 40)))
            out += brushing(x, y, s, kind, t)
        elif on:  # shows the brush (with paste for the cat)
            out += animal(x, y, s, kind=kind, face="smile", hands=((-150, 200), (175, -110)))
            out += brush(x + 175 * s + 6, y - 110 * s - 40, -70, 0.75, BRUSH[kind], paste=1 if i == 1 else 0)
        else:
            out += animal(x, y, s, kind=kind, face="smile", hands=((-150, 200), (165 + 15 * math.sin(t * 3 + i), -70)))
    k = lambda h: (t - h) / 0.3 if t >= h else 0
    out += word("CEPILLO", "cepillo", k(tc), y=880, x=200, fs=62)
    out += word("PASTA", "pasta", k(tp), y=880, x=540, fs=62)
    out += word("ARRIBA", "arriba", k(ta), y=830, x=880, fs=54) + word("Y ABAJO", "arriba", k(ta), y=900, x=880, fs=54)
    return out


def s6(t, a, W, D):  # clean, shiny teeth
    ts = wt(W, "limpi", D * 0.55); said = t >= ts
    ax, s = 540, 1.2
    y = 1300 - hop_y(t, ts, said)
    if said:
        out = animal(ax, y, s, kind="perro", face="joy", hands=((-175, -60), (175, -60)))
        out += grin(ax, y, s, shine=(t - ts) / 0.3, t=t)
        out += word("¡LIMPIOS!", "limpios", (t - ts) / 0.35, y=650)
    else:
        out = animal(ax, y, s, kind="perro", face="smile", mouth=a if a > 0.05 else None,
                     hands=((-175, 60), (175, 60)))
        out += qmark(t, 850, 780)
    return out


def s7(t, a, W, D):  # goodbye: everyone smiles with clean teeth, soft confetti
    out = confetti_fall(t, 3, 50)
    for i, (x, kind) in enumerate(TRIO):
        y, s = 1340 - 5 * abs(math.sin(t * 3 + i)), 0.62
        out += animal(x, y, s, kind=kind, face="joy", hands=((-150, 200), (165 + 15 * math.sin(t * 3 + i), -70)))
        out += grin(x, y, s, shine=1, t=t + i)
    return out


SCENES = [
    dict(bg=bg_bath(), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_bath("#5fbf8f", "#4aa679", "#2d7a55"), fn=s1, h="¿Qué usamos?"),
    dict(bg=bg_bath("#9b8cf0", "#8574dd", "#4b3fa0"), fn=s2, h="¿Cuánta pasta?"),
    dict(bg=bg_bath(), fn=s3, h="¿Cómo cepillamos?"),
    dict(bg=bg_bath("#f28482", "#de6e6c", "#a8474a"), fn=s4, h="¿Cuándo?"),
    dict(bg=bg_bath("#5fbf8f", "#4aa679", "#2d7a55"), fn=s5, h="¡Repasamos!"),
    dict(bg=bg_bath("#9b8cf0", "#8574dd", "#4b3fa0"), fn=s6, h="¿Cómo quedan?"),
    dict(bg=bg_bath(), fn=s7, h="¡Muy bien, peques!"),
]

META = dict(
    title="Lavarse los dientes para niños: cepillo y pasta",
    thumb="¡A CEPILLAR!",
    description="¿Qué usamos para lavarnos los dientes? ¿Cuánta pasta ponemos? ¿Cuándo nos los lavamos? "
                "Aprendemos a lavarnos los dientes con animalitos: el cepillo, solo un poquito de pasta, "
                "arriba y abajo, por la mañana y por la noche. "
                "Vídeo para niños pequeños de 2 a 5 años, con preguntas y respuestas. "
                "#niños #lavarselosdientes #hábitos",
    tags=["lavarse los dientes niños", "cepillarse los dientes", "hábitos para niños", "dientes limpios",
          "vídeos para niños", "infantil", "aprender jugando", "rutina de la noche"],
    made_for_kids=True,
)

facts = [
    ("Los niños se lavan los dientes al menos por la mañana y por la noche, con poca pasta (un granito de arroz "
     "por debajo de 3 años, un guisante a partir de 3)",
     "Recomendación pediátrica habitual (AEP / Consejo General de Dentistas de España)", "verificado 2026-12-04 (granito de arroz <3 años, guisante 3-6; AEP, ADA/AAP)"),
]
