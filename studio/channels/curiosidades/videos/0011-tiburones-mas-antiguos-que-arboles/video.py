"""CURIOSIDAD #11 — Los tiburones existen desde antes que los árboles (más de 400 millones de años frente a ~385)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #11"

LINES = [
    "¡Los tiburones son más antiguos que los árboles!",
    "Hace más de cuatrocientos millones de años, ya nadaban tiburones por los mares.",
    "Mientras, en tierra firme solo había musgos y plantitas de pocos centímetros.",
    "Los primeros árboles no aparecieron hasta decenas de millones de años después.",
    "¡Y los tiburones también son mucho más antiguos que los dinosaurios!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_ocean(top="#48cae4", bottom="#03045e", seed=1):
    random.seed(seed)
    o = [f'<defs><linearGradient id="oc{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#oc{seed})"/>']
    for i in range(7):  # rayos de luz
        x = 80 + i * 160
        o.append(f'<path d="M{x} 300 L{x + 60} 300 L{x + 180} 1500 L{x + 60} 1500Z" fill="#fff" opacity=".06"/>')
    for _ in range(26):
        x, y, r = random.randint(20, 1060), random.randint(350, 1600), random.randint(6, 18)
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="3" opacity=".35"/>')
    o.append('<path d="M0 1700 Q270 1640 540 1700 T1080 1690 V1920 H0Z" fill="#e9c46a"/>')
    for _ in range(8):
        x = random.randint(40, 1040)
        o.append(f'<path d="M{x} 1700 q-20 -80 0 -160 q20 -60 0 -120" fill="none" stroke="#2a9d8f" stroke-width="14" stroke-linecap="round"/>')
    return "".join(o)


def bg_barren(sky="#f4a261", ground="#6c584c", seed=2):
    """Tierra primitiva: cielo anaranjado, roca pelada y alguna charca."""
    random.seed(seed)
    o = [f'<rect width="1080" height="1920" fill="{sky}"/>',
         '<circle cx="820" cy="560" r="110" fill="#ffd166" opacity=".9"/>',
         '<path d="M0 1150 L180 900 L340 1100 L520 820 L720 1080 L900 880 L1080 1060 V1920 H0Z" fill="#9c6644" opacity=".7"/>',
         f'<rect y="1350" width="1080" height="570" fill="{ground}"/>',
         '<ellipse cx="760" cy="1750" rx="220" ry="40" fill="#4895ef" opacity=".7"/>']
    for _ in range(18):
        x, y = random.randint(20, 1060), random.randint(1380, 1880)
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{random.randint(14, 40)}" ry="8" fill="#5c4033" opacity=".6"/>')
    return "".join(o)


def bg_timeline(c1="#1b263b", c2="#415a77", seed=3):
    return (f'<defs><linearGradient id="tl{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#tl{seed})"/>'
            '<rect y="1640" width="1080" height="280" fill="#588157"/>')


# ---------------------------------------------------------------- dibujos propios
def shark(x, y, k=1.0, t=0.0, flip=False, mouth=0.0):
    """Tiburón de dibujos de perfil; la cola se agita con t y mouth 0..1 abre la boca."""
    sx = -k if flip else k
    wag = 14 * math.sin(t * 7)
    m = 10 + 40 * mouth
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({sx:.2f},{k:.2f})">',
         f'<path d="M-300 0 L-430 {-110 + wag:.0f} L-390 0 L-430 {100 + wag:.0f}Z" fill="#5c7c99" stroke="#111" stroke-width="10" stroke-linejoin="round"/>',
         '<path d="M-40 -110 L30 -260 L90 -105Z" fill="#5c7c99" stroke="#111" stroke-width="10" stroke-linejoin="round"/>',
         '<path d="M-330 0 Q-150 -150 120 -110 Q300 -80 330 0 Q300 90 120 100 Q-150 130 -330 0Z" fill="#6c8eae" stroke="#111" stroke-width="10"/>',
         '<path d="M-300 10 Q-120 100 120 90 Q280 75 320 20 Q200 60 0 60 Q-160 60 -300 10Z" fill="#e9ecef"/>',
         '<path d="M-20 60 L40 170 L90 70Z" fill="#5c7c99" stroke="#111" stroke-width="8" stroke-linejoin="round"/>',
         '<circle cx="200" cy="-30" r="24" fill="#fff" stroke="#111" stroke-width="6"/><circle cx="208" cy="-30" r="12" fill="#111"/>',
         '<path d="M90 -40 q-12 30 0 60 M60 -40 q-12 30 0 60 M30 -40 q-12 30 0 60" fill="none" stroke="#3d5a73" stroke-width="7"/>',
         f'<path d="M180 40 Q250 {40 + m:.0f} 318 22 L318 34 Q250 {48 + m:.0f} 180 50Z" fill="#7a0b0b" stroke="#111" stroke-width="6"/>']
    for i in range(5):
        tx = 200 + i * 23
        o.append(f'<path d="M{tx} 42 l10 16 l10 -14Z" fill="#fff"/>')
    return "".join(o) + "</g>"


def tree(x, y, k=1.0, grow=1.0, sway=0.0):
    """Árbol primitivo (tronco alto y copa de frondas); grow 0..1 lo hace crecer desde el suelo."""
    g = max(0.01, grow)
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k * (0.4 + 0.6 * g):.2f},{k * g:.2f}) rotate({sway:.1f})">',
         '<path d="M-40 0 Q-30 -300 -22 -520 L22 -520 Q30 -300 40 0Z" fill="#7f5539" stroke="#111" stroke-width="9"/>']
    for ang in (-70, -40, -12, 15, 45, 72):
        o.append(f'<g transform="translate(0,-520) rotate({ang})"><ellipse cx="0" cy="-130" rx="60" ry="150" fill="#52b788" stroke="#111" stroke-width="8"/></g>')
    o.append('<circle cx="0" cy="-540" r="70" fill="#40916c" stroke="#111" stroke-width="8"/>')
    return "".join(o) + "</g>"


def moss(x, y, k=1.0, t=0.0):
    """Matita de musgo / planta diminuta."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         '<ellipse cx="0" cy="0" rx="70" ry="26" fill="#2d6a4f" stroke="#111" stroke-width="6"/>']
    for i in range(5):
        dx = -48 + i * 24
        h = 40 + 12 * math.sin(t * 3 + i)
        o.append(f'<path d="M{dx} -10 q6 {-h / 2:.0f} 0 {-h:.0f}" fill="none" stroke="#74c69d" stroke-width="9" stroke-linecap="round"/>'
                 f'<circle cx="{dx}" cy="{-10 - h:.0f}" r="9" fill="#95d5b2"/>')
    return "".join(o) + "</g>"


def dino(x, y, k=1.0, t=0.0):
    """Dinosaurio de cuello largo de dibujos."""
    st = 8 * math.sin(t * 5)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
            '<path d="M-260 -80 Q-420 -60 -470 30 Q-380 -20 -250 0Z" fill="#8ac926" stroke="#111" stroke-width="9"/>'
            f'<rect x="-190" y="-20" width="60" height="130" rx="20" fill="#7cb518" stroke="#111" stroke-width="8" transform="rotate({st:.0f},-160,-20)"/>'
            f'<rect x="100" y="-20" width="60" height="130" rx="20" fill="#7cb518" stroke="#111" stroke-width="8" transform="rotate({-st:.0f},130,-20)"/>'
            '<ellipse cx="-20" cy="-80" rx="260" ry="130" fill="#8ac926" stroke="#111" stroke-width="10"/>'
            '<path d="M170 -140 Q240 -380 280 -470 L350 -450 Q290 -330 240 -90Z" fill="#8ac926" stroke="#111" stroke-width="10"/>'
            '<ellipse cx="330" cy="-480" rx="80" ry="50" fill="#8ac926" stroke="#111" stroke-width="10"/>'
            '<circle cx="345" cy="-495" r="12" fill="#111"/><path d="M365 -462 q20 6 36 -6" fill="none" stroke="#111" stroke-width="6"/>'
            '</g>')


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def cross(x, y, k):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})" stroke="#e63946" stroke-width="40" stroke-linecap="round">'
            '<path d="M-150 -150 L150 150 M150 -150 L-150 150"/></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # tiburón nadando; con "árboles" aparece un árbol pequeño a su lado
    tb = wt(W, "árboles", D * 0.7)
    out = shark(540 + 60 * math.sin(t * 1.5), 1000 + 20 * math.sin(t * 3), 1.15, t, mouth=a)
    if t >= tb:
        out += tree(820, 1690, 0.55, ease((t - tb) / 0.5), 4 * math.sin(t * 2))
        out += card(820, 1790, ease((t - tb) / 0.3), "más joven", "#52b788", "#fff", 50, 320)
    return out


def s1(t, a, W, D):  # tiburones cruzando el mar antiguo; cartel +400 millones
    tm, tn = wt(W, "millones", D * 0.3), wt(W, "nadaban", D * 0.6)
    out = shark(1300 - ((t * 260) % 1700), 1250, 0.6, t, flip=True)
    out += shark(-200 + ((t * 320) % 1500), 1500, 0.8, t, mouth=a)
    if t >= tm:
        out += card(540, 820, ease((t - tm) / 0.3), "+400 millones de años", "#ffd166", "#111", 50, 760)
    if t >= tn:
        out += card(540, 960, ease((t - tn) / 0.3), "ya había tiburones", "#fff", "#03045e", 52, 560)
    return out


def s2(t, a, W, D):  # tierra pelada con musgos; con "centímetros" cartel y regla
    tg, tc = wt(W, "musgos", D * 0.35), wt(W, "centímetros", D * 0.8)
    out = ""
    for i, (mx, my) in enumerate(((220, 1500), (520, 1620), (860, 1480), (380, 1800), (700, 1830))):
        if t >= tg + i * 0.12:
            out += moss(mx, my, ease((t - tg - i * 0.12) / 0.4) * 1.2, t)
    out += cross(540, 1000, ease((t - 0.2) / 0.4) * 0.6)
    out += card(540, 760, ease((t - 0.2) / 0.3), "¿árboles? ninguno", "#fff", "#e63946", 50, 620)
    if t >= tc:
        out += card(540, 1250, ease((t - tc) / 0.3), "pocos cm", "#2d6a4f", "#fff", 70, 340)
    return out


def s3(t, a, W, D):  # línea de tiempo: tiburón primero, después crece el árbol
    ta, td = wt(W, "árboles", D * 0.3), wt(W, "después", D * 0.75)
    out = ('<path d="M100 1500 H980" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
           '<path d="M980 1500 l-50 -35 v70Z" fill="#fff"/>')
    out += shark(260, 1250, 0.4, t, mouth=a)
    out += card(260, 1600, 1, "PRIMERO", "#5c7c99", "#fff", 48, 270)
    if t >= ta:
        out += tree(800, 1490, 0.75, ease((t - ta) / 0.9), 3 * math.sin(t * 2))
    if t >= td:
        out += card(800, 1600, ease((t - td) / 0.3), "DESPUÉS", "#52b788", "#fff", 48, 270)
    return out


def s4(t, a, W, D):  # tiburón y dinosaurio; con "dinosaurios" entra el dino y el tiburón presume
    tdn = wt(W, "dinosaurios", D * 0.7)
    out = shark(540, 820 + 20 * math.sin(t * 3), 0.7, t, mouth=a)
    out += card(540, 1080, ease((t - 0.3) / 0.3), "MÁS ANTIGUO", "#ffd166", "#111", 50, 460)
    if t >= tdn:
        e = ease((t - tdn) / 0.6)
        out += dino(1300 - 760 * e, 1600, 0.85, t)
        out += card(540, 1780, ease((t - tdn) / 0.3), "dinosaurios: después", "#8ac926", "#111", 48, 560)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 41, 80)
    out += shark(300, 860 + 30 * math.sin(t * 2), 0.45, t)
    out += person(640, 1520 - abs(math.sin(t * 4)) * 70, 0.85, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#00b4d8", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_ocean(), fn=s0, h="¡Más antiguos que los ÁRBOLES!", sub="los tiburones"),
    dict(bg=bg_ocean("#0096c7", "#023e8a", 2), fn=s1, h="+400 millones de años", sub="ya nadaban por el mar"),
    dict(bg=bg_barren(), fn=s2, h="En tierra: sin árboles", sub="solo musgos diminutos"),
    dict(bg=bg_timeline(), fn=s3, h="Los árboles llegaron después", sub="decenas de millones de años más tarde"),
    dict(bg=bg_ocean("#90e0ef", "#0077b6", 5), fn=s4, h="¡Y que los dinosaurios!", sub="mucho más antiguos"),
    dict(bg=bg_ocean("#caf0f8", "#00b4d8", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Los TIBURONES son más antiguos que los ÁRBOLES",
    thumb="¡ANTES QUE LOS ÁRBOLES!",
    description="Los tiburones llevan más de 400 millones de años en los océanos. Los primeros árboles aparecieron "
                "hace unos 385-390 millones de años: hasta entonces, en tierra solo había musgos y plantas diminutas. "
                "Y los dinosaurios llegaron mucho más tarde, hace unos 230 millones de años. ¿A que no lo sabías? "
                "#shorts #curiosidades #tiburones #oceano #animales #ciencia #sabiasque",
    tags=["curiosidades", "tiburones", "océano", "árboles", "prehistoria", "dinosaurios", "evolución",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Los tiburones existen desde hace más de 400 millones de años (escamas indiscutibles de ~420 Ma, Silúrico; posibles de ~450 Ma, Ordovícico)",
     "Live Science ('Are sharks really older than trees?'); Smithsonian Magazine ('Respect: Sharks are older than trees'); BBC Discover Wildlife ('What was the first ever shark?') — consultadas el 13/12/2026",
     "verificado (se dice 'más de cuatrocientos' para no depender de las escamas dudosas de 450 Ma)"),
    ("Los primeros árboles aparecieron hace unos 385-390 millones de años (Archaeopteris / bosque fósil de Cairo, Nueva York; Calamophyton, Somerset, ~390 Ma)",
     "Live Science; EarthDate ('EarthDate 377'); BBC Discover Wildlife ('Are sharks older than trees?') — 13/12/2026",
     "verificado"),
    ("Antes de los árboles, en tierra solo había plantas pequeñas (musgos, hepáticas, plantas vasculares primitivas de pocos cm)",
     "Live Science; BBC Discover Wildlife — 13/12/2026",
     "verificado"),
    ("Los dinosaurios aparecieron hace unos 230-245 millones de años, mucho después que los tiburones",
     "Natural History Museum de Londres; Encyclopaedia Britannica ('dinosaur')",
     "verificado (dato de manual)"),
]
