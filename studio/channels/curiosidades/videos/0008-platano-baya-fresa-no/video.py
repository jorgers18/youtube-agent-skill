"""CURIOSIDAD #8 — Para la botánica, el plátano es una baya y la fresa no (sus 'semillas' son frutos)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #8"

LINES = [
    "¡El plátano es una baya, y la fresa, en cambio, no lo es!",
    "Para la botánica, una baya es un fruto carnoso con las semillas dentro.",
    "El plátano cumple: los puntitos negros de su centro son restos de semillas.",
    "Pero la fresa lleva fuera unos doscientos puntitos, y cada uno es un fruto.",
    "Y la parte roja que te comes es la base de la flor, que se hincha.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_kitchen(seed=1, wall="#ffe8d6", tile="#f4a261", counter="#8d5524"):
    """Cocina: pared con azulejos y encimera."""
    o = [f'<rect width="1080" height="1920" fill="{wall}"/>']
    for y in range(0, 1500, 120):
        for x in range(0 if (y // 120) % 2 == 0 else -60, 1080, 120):
            o.append(f'<rect x="{x + 4}" y="{y + 4}" width="112" height="112" rx="10" fill="{tile}" opacity=".18"/>')
    o.append(f'<rect y="1560" width="1080" height="360" fill="{counter}"/><rect y="1540" width="1080" height="34" fill="#5c3a1e"/>')
    return "".join(o)


def bg_lab(seed=2, top="#0b3d2e", bottom="#40916c"):
    """Fondo de laboratorio botánico: degradado verde con hojas."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="l{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#l{seed})"/>']
    for _ in range(16):
        x, y, r = random.randint(0, 1080), random.randint(0, 1920), random.randint(0, 360)
        o.append(f'<path d="M0 0 Q40 -50 0 -120 Q-40 -50 0 0Z" fill="#b7e4c7" opacity=".12" '
                 f'transform="translate({x},{y}) rotate({r}) scale(1.6)"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def banana(x, y, s=1.0, rot=0, peeled=False):
    """Plátano curvado (o cortado en rodaja si peeled)."""
    body = "M-230 -40 Q0 200 240 -60 Q250 -90 225 -85 Q0 120 -215 -75Z"
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.2f})">',
         f'<path d="{body}" fill="#ffd60a" stroke="#6b4f00" stroke-width="9" stroke-linejoin="round"/>',
         '<path d="M-200 -50 Q0 140 210 -65" stroke="#e9b200" stroke-width="10" fill="none" opacity=".7"/>',
         '<path d="M240 -60 l25 -30" stroke="#4a3500" stroke-width="16" stroke-linecap="round"/>',
         '<circle cx="-224" cy="-58" r="10" fill="#4a3500"/></g>']
    return "".join(o)


def banana_slice(x, y, r=170, k=1.0):
    """Rodaja de plátano con los puntitos (restos de semillas) en el centro."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         f'<circle r="{r}" fill="#fff3c4" stroke="#e9c46a" stroke-width="14"/>',
         f'<circle r="{r * .55:.0f}" fill="#fde9a8"/>']
    for i in range(3):
        a = math.radians(90 + i * 120)
        o.append(f'<path d="M0 0 L{r * .35 * math.cos(a):.0f} {r * .35 * math.sin(a):.0f}" stroke="#e9c46a" stroke-width="6"/>')
        for j in (0.18, 0.3):
            o.append(f'<circle cx="{r * j * math.cos(a + .35):.0f}" cy="{r * j * math.sin(a + .35):.0f}" r="9" fill="#3d2b1f"/>')
    return "".join(o) + "</g>"


def strawberry(x, y, s=1.0, dots_k=1.0, glow=0.0, rot=0):
    """Fresa con hojas; dots_k (0..1) = proporción de puntitos visibles; glow resalta los puntitos."""
    random.seed(7)
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.2f})">',
         '<path d="M0 260 C-170 180 -230 -20 -170 -110 C-110 -190 110 -190 170 -110 C230 -20 170 180 0 260Z" '
         'fill="#e63946" stroke="#7a1020" stroke-width="10"/>']
    pts = []
    for row in range(7):
        yy = -110 + row * 50
        half = 150 - abs(row - 2) * 18 - (row > 4) * (row - 4) * 30
        n = max(2, int(half / 40))
        for i in range(n):
            xx = -half + (i + .5) * (2 * half / n) + (row % 2) * 12
            pts.append((xx, yy))
    show = int(len(pts) * dots_k)
    for (xx, yy) in pts[:show]:
        if glow > 0:
            o.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{14 + 8 * glow:.0f}" fill="#fff3b0" opacity="{.5 * glow:.2f}"/>')
        o.append(f'<ellipse cx="{xx:.0f}" cy="{yy:.0f}" rx="7" ry="11" fill="#ffd166" stroke="#a06a00" stroke-width="2"/>')
    for i in range(5):
        a = -90 + (i - 2) * 38
        o.append(f'<path d="M0 -150 Q{90 * math.cos(math.radians(a)) * .6:.0f} {-150 + 90 * math.sin(math.radians(a)) * .6:.0f} '
                 f'{110 * math.cos(math.radians(a + 90)) :.0f} {-150 + 40 * math.sin(math.radians(a + 90)) - 10:.0f}" '
                 'fill="#2d6a4f" stroke="#1b4332" stroke-width="5"/>')
    o.append('<path d="M0 -160 l0 -60" stroke="#2d6a4f" stroke-width="16" stroke-linecap="round"/>')
    return "".join(o) + "</g>"


def strawberry_cut(x, y, k=1.0, hl=0.0):
    """Fresa cortada por la mitad: la carne es el receptáculo (base de la flor) y los aquenios van por fuera."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         '<path d="M0 260 C-170 180 -230 -20 -170 -110 C-110 -190 110 -190 170 -110 C230 -20 170 180 0 260Z" '
         'fill="#e63946" stroke="#7a1020" stroke-width="10"/>',
         f'<path d="M0 225 C-140 160 -190 -10 -140 -90 C-90 -155 90 -155 140 -90 C190 -10 140 160 0 225Z" fill="#ffb3c1" stroke="#ffd60a" stroke-width="{10 * hl:.0f}"/>',
         '<path d="M0 -130 C-30 -40 -20 120 0 200 C20 120 30 -40 0 -130Z" fill="#fff0f3"/>']
    for i in range(18):
        a = math.radians(-160 + i * 17)
        o.append(f'<ellipse cx="{205 * math.cos(a) * .9:.0f}" cy="{30 + 200 * math.sin(a) * 1.05:.0f}" rx="7" ry="10" fill="#ffd166" stroke="#a06a00" stroke-width="2"/>')
    return "".join(o) + "</g>"


def mark(x, y, k, ok=True):
    """Tic verde o cruz roja en círculo."""
    col = "#2a9d8f" if ok else "#e63946"
    sym = '<path d="M-45 0 L-12 35 L50 -35" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if ok else \
          '<path d="M-38 -38 L38 38 M38 -38 L-38 38" stroke="#fff" stroke-width="22" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({k:.2f})"><circle r="85" fill="{col}" stroke="#111" stroke-width="8"/>{sym}</g>'


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def lupa(x, y, s=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><path d="M95 95 L210 210" stroke="#5c3a1e" stroke-width="40" stroke-linecap="round"/>'
            '<circle r="130" fill="#caf0f8" opacity=".35" stroke="#333" stroke-width="22"/></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # con "plátano" aparece el plátano con tic; con "fresa" la fresa con cruz
    tp, tf = wt(W, "plátano", 0.3), wt(W, "fresa", D * 0.55)
    out = ""
    if t >= tp:
        k = ease((t - tp) / 0.35)
        out += banana(290, 980, 0.8 * k + 0.01, -10 + 6 * math.sin(t * 3)) + mark(290, 760, k, True)
    if t >= tf:
        k = ease((t - tf) / 0.35)
        out += strawberry(800, 1020, 0.62 * k + 0.01, 1, 0, 8 * math.sin(t * 3)) + mark(800, 760, k, False)
    out += person(540, 1560, 0.8, skin="light", hair="short", haircol="#6d4c41", shirt="#4cc9f0", pants="#22223b",
                  face="shock" if t >= tf else "smile", mouth=a if a > 0.05 else None,
                  hands=((-150, -80), (150, -80)) if t >= tf else None)
    return out


def s1(t, a, W, D):  # botánica con lupa; con "carnoso" sale la tarjeta, con "semillas dentro" otra
    tc, ts = wt(W, "carnoso", D * 0.6), wt(W, "semillas", D * 0.8)
    out = person(320, 1560, 0.8, skin="tan", hair="long", haircol="#111", shirt="#ffffff", pants="#2d3142",
                 face="smile", mouth=a if a > 0.05 else None, hands=((-120, 40), (150, -160)))
    out += lupa(560, 1080 + 10 * math.sin(t * 2), 0.8)
    out += card(750, 640, ease(t / 0.4), "BAYA =", "#ffd60a", "#111", 66, 300)
    if t >= tc:
        out += card(750, 790, ease((t - tc) / 0.3), "fruto carnoso", "#fff", "#111", 52, 420)
    if t >= ts:
        out += card(750, 940, ease((t - ts) / 0.3), "semillas dentro", "#2a9d8f", "#fff", 50, 440)
    return out


def s2(t, a, W, D):  # plátano entero; con "puntitos" aparece la rodaja; con "semillas" tic
    tp, ts = wt(W, "puntitos", D * 0.45), wt(W, "semillas", D * 0.85)
    out = banana(540, 700, 1.1, -5 + 4 * math.sin(t * 2))
    if t >= tp:
        out += banana_slice(540, 1250, 190, ease((t - tp) / 0.35)) + lupa(540, 1250, 0.0 + 1.6 * ease((t - tp) / 0.5))
    if t >= ts:
        out += mark(860, 1050, ease((t - ts) / 0.3), True) + card(540, 1580, ease((t - ts) / 0.3), "¡ES BAYA!", "#2a9d8f", "#fff", 64, 380)
    return out


def s3(t, a, W, D):  # fresa grande: con "doscientos" brillan los puntitos; con "fruto" salen etiquetas
    td, tf = wt(W, "doscientos", D * 0.45), wt(W, "fruto", D * 0.85)
    dk = 0.25 if t < td else min(1.0, 0.25 + (t - td) * 1.2)
    glow = 0 if t < tf else 0.6 + 0.4 * math.sin(t * 8)
    out = strawberry(540, 1120, 1.5, dk, glow)
    if t >= tf:
        out += card(540, 1640, ease((t - tf) / 0.3), "cada uno = 1 fruto", "#fff", "#e63946", 50, 520)
    return out


def s4(t, a, W, D):  # fresa cortada; con "roja" se resalta la carne; con "flor" sale la flor y la etiqueta
    tr, tf = wt(W, "roja", D * 0.3), wt(W, "flor", D * 0.75)
    hl = 0 if t < tr else 0.5 + 0.5 * math.sin(t * 6)
    out = strawberry_cut(560, 1000, 1.45, hl)
    if t >= tf:
        k = ease((t - tf) / 0.35)
        petals = "".join(f'<ellipse cx="0" cy="-55" rx="34" ry="55" fill="#fff" stroke="#999" stroke-width="3" transform="rotate({i * 72})"/>' for i in range(5))
        out += f'<g transform="translate(860,560) scale({k:.2f})">{petals}<circle r="30" fill="#ffd166"/></g>'
        out += card(540, 1620, k, "base de la flor", "#fff", "#111", 52, 460)
    return out


def s5(t, a, W, D):  # CTA: persona bota con plátano y fresa saltando a los lados
    out = confetti_fall(t, 28, 80)
    out += banana(170, 1100 - abs(math.sin(t * 4)) * 60, 0.4, -30)
    out += strawberry(910, 1100 - abs(math.sin(t * 4 + 1)) * 60, 0.35)
    out += person(540, 1480 - abs(math.sin(t * 4)) * 70, 0.85, skin="light", hair="short", haircol="#6d4c41",
                  shirt="#4cc9f0", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_kitchen(1), fn=s0, h="¿El plátano es una BAYA?", sub="y la fresa no"),
    dict(bg=bg_lab(2), fn=s1, h="¿Qué es una baya?", sub="según la botánica"),
    dict(bg=bg_kitchen(3, "#fff8dc", "#ffd60a", "#6f4518"), fn=s2, h="El plátano: SÍ", sub="semillas dentro"),
    dict(bg=bg_lab(4, "#590d22", "#c9184a"), fn=s3, big="200", h="La fresa: NO", sub="sus puntitos son frutos"),
    dict(bg=bg_lab(5, "#3c096c", "#9d4edd"), fn=s4, h="Lo rojo no es fruto", sub="es la base de la flor"),
    dict(bg=bg_kitchen(6, "#caf0f8", "#4cc9f0", "#023e8a"), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El plátano es una baya y la fresa NO",
    thumb="¿FRESA FALSA?",
    description="Para la botánica, una baya es un fruto carnoso que nace de un solo ovario y guarda las semillas dentro. "
                "El plátano cumple (sus puntitos negros son restos de semillas), igual que el tomate, el kiwi o la uva. "
                "La fresa no: es un fruto accesorio. Sus unos 200 puntitos (aquenios) son los verdaderos frutos, cada uno "
                "con su semilla, y la parte roja es el receptáculo de la flor hinchado. ¿A que no lo sabías? "
                "#shorts #curiosidades #platano #fresa #botanica #comida #sabiasque",
    tags=["curiosidades", "plátano", "fresa", "baya", "botánica", "frutas", "comida", "datos curiosos",
          "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Botánicamente, una baya es un fruto carnoso simple que se forma de un solo ovario y tiene las semillas dentro; el plátano lo es",
     "Live Science ('Why are bananas berries but strawberries aren't?', con la botánica Judy Jernstedt, UC Davis); Britannica ('berry': fruto carnoso simple con semillas); McGill Office for Science and Society",
     "verificado 2026-12-10"),
    ("Los puntitos negros del centro del plátano cultivado son restos de semillas (óvulos sin desarrollar; el plátano comercial es estéril)",
     "Live Science (misma pieza); MedicineNet ('Are bananas berries?'); Britannica ('banana': variedades cultivadas sin semillas viables)",
     "verificado 2026-12-10"),
    ("La fresa no es una baya sino un fruto accesorio (agregado); los 'puntitos' son aquenios, cada uno un fruto con una semilla; una fresa mediana tiene unos 200",
     "Britannica ('strawberry': fruto accesorio, aquenios); Live Science ('Why do strawberries have seeds on the outside?', ~200 aquenios); Science Notes",
     "verificado 2026-12-10"),
    ("La parte roja carnosa de la fresa es el receptáculo de la flor engrosado, no el ovario",
     "Britannica ('strawberry'); Live Science; ScienceABC ('Why is strawberry not a berry?')",
     "verificado 2026-12-10"),
]
