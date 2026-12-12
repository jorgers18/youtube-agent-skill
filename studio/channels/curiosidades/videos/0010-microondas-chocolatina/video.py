"""CURIOSIDAD #10 — El microondas se inventó gracias a una chocolatina que se derritió en un bolsillo (años 40)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #10"

LINES = [
    "¡El microondas se inventó gracias a una chocolatina derretida!",
    "En los años cuarenta, un ingeniero trabajaba junto a un aparato de radar.",
    "De repente notó que la chocolatina de su bolsillo se había derretido sola.",
    "Probó con maíz, ¡y saltaron palomitas! Eran las ondas del radar calentando la comida.",
    "El primer microondas medía casi dos metros y pesaba más de trescientos kilos.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_kitchen(wall="#ffe8d6", floor="#cb997e", seed=1):
    random.seed(seed)
    o = [f'<rect width="1080" height="1920" fill="{wall}"/>']
    for i in range(0, 1080, 120):
        for j in range(300, 1300, 120):
            o.append(f'<rect x="{i + 6}" y="{j + 6}" width="108" height="108" rx="10" fill="#fff" opacity=".35"/>')
    o.append(f'<rect y="1500" width="1080" height="420" fill="{floor}"/><rect y="1480" width="1080" height="40" fill="#6b705c"/>')
    return "".join(o)


def bg_lab(top="#1b263b", bottom="#0d1b2a", seed=2):
    random.seed(seed)
    o = [f'<defs><linearGradient id="lb{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#lb{seed})"/>']
    for k in range(6):  # tuberías y paneles
        y = 380 + k * 140
        o.append(f'<rect x="0" y="{y}" width="1080" height="14" fill="#415a77" opacity=".5"/>')
    for _ in range(14):
        x, y = random.randint(40, 1040), random.randint(380, 1100)
        o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{random.choice(["#06d6a0", "#ef476f", "#ffd166"])}" opacity=".8"/>')
    o.append('<rect y="1560" width="1080" height="360" fill="#344e41"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def microwave(x, y, k=1.0, on=False, t=0.0, big=False):
    """Microondas: caja, puerta con cristal, panel de botones; con on brilla por dentro."""
    w, h = (420, 600) if big else (560, 340)
    glow = '#ffd166' if on else '#264653'
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="30" fill="#adb5bd" stroke="#111" stroke-width="10"/>',
         f'<rect x="{-w / 2 + 30}" y="{-h / 2 + 30}" width="{w * 0.62}" height="{h - 60}" rx="18" fill="{glow}" stroke="#111" stroke-width="8"/>']
    if on:
        o.append(f'<rect x="{-w / 2 + 30}" y="{-h / 2 + 30}" width="{w * 0.62}" height="{h - 60}" rx="18" fill="#fff" opacity="{.25 + .2 * math.sin(t * 8):.2f}"/>')
    px = -w / 2 + 30 + w * 0.62 + 20
    pw = w / 2 - px - 25
    o.append(f'<rect x="{px:.0f}" y="{-h / 2 + 40}" width="{pw:.0f}" height="60" rx="8" fill="#111"/>'
             f'<text x="{px + pw / 2:.0f}" y="{-h / 2 + 85}" {FONT} font-size="38" text-anchor="middle" fill="#06d6a0">{"0:30" if on else "--"}</text>')
    for i in range(3):
        o.append(f'<circle cx="{px + pw / 2:.0f}" cy="{-h / 2 + 150 + i * 60}" r="20" fill="#6c757d" stroke="#111" stroke-width="5"/>')
    return "".join(o) + "</g>"


def chocolate(x, y, k=1.0, melt=0.0, rot=0):
    """Tableta de chocolate con envoltorio; melt 0..1 la deforma y gotea."""
    sy = 1 - 0.45 * melt
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({k:.2f})">',
         f'<g transform="scale({1 + 0.25 * melt:.2f},{sy:.2f})">',
         '<rect x="-150" y="-80" width="300" height="160" rx="16" fill="#6f4518" stroke="#3b1f0b" stroke-width="8"/>']
    for i in range(3):
        for j in range(2):
            o.append(f'<rect x="{-130 + i * 90}" y="{-62 + j * 72}" width="76" height="58" rx="8" fill="#8b5e34" opacity="{1 - melt:.2f}"/>')
    o.append('<rect x="-155" y="-10" width="140" height="100" rx="8" fill="#e63946" stroke="#111" stroke-width="6"/></g>')
    if melt > 0:
        for dx, L in ((-90, 90), (10, 140), (100, 70)):
            o.append(f'<path d="M{dx - 18} {80 * sy - 10:.0f} Q{dx} {80 * sy + L * melt:.0f} {dx + 18} {80 * sy - 10:.0f}Z" fill="#6f4518"/>')
    return "".join(o) + "</g>"


def radar(x, y, k=1.0, t=0.0, waves=True):
    """Aparato de radar: caja con antena parabólica que emite ondas."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         '<rect x="-170" y="0" width="340" height="360" rx="20" fill="#588157" stroke="#111" stroke-width="10"/>',
         '<rect x="-120" y="50" width="240" height="140" rx="14" fill="#081c15" stroke="#111" stroke-width="6"/>',
         f'<path d="M-100 120 h200" stroke="#06d6a0" stroke-width="5"/><circle cx="{-90 + (t * 120) % 180:.0f}" cy="120" r="12" fill="#06d6a0"/>',
         '<rect x="-12" y="-120" width="24" height="120" fill="#333"/>',
         '<path d="M-150 -150 Q0 -40 150 -150" fill="#dee2e6" stroke="#111" stroke-width="10"/>']
    if waves:
        for i in range(4):
            r = 60 + ((t * 160 + i * 70) % 280)
            o.append(f'<path d="M{r * 0.95:.0f} {-150 - r * 0.3:.0f} A{r:.0f} {r:.0f} 0 0 1 {r * 0.95:.0f} {-150 + r * 0.3:.0f}" '
                     f'fill="none" stroke="#ffd166" stroke-width="10" opacity="{max(0, 1 - r / 340):.2f}" transform="translate(150,0)"/>')
    return "".join(o) + "</g>"


def popcorn(t, t0, n=26, seed=7):
    """Palomitas que saltan desde un punto a partir de t0."""
    random.seed(seed)
    o = []
    for i in range(n):
        d = random.uniform(0, 1.5)
        if t < t0 + d:
            continue
        tt = t - t0 - d
        vx, vy = random.uniform(-380, 380), random.uniform(-1100, -700)
        px = 700 + vx * tt
        py = min(1650, 1620 + vy * tt + 900 * tt * tt)
        o.append(f'<g transform="translate({px:.0f},{py:.0f}) rotate({tt * 300 + i * 40:.0f})">'
                 '<circle r="30" fill="#fff8dc" stroke="#d4a373" stroke-width="5"/><circle cx="24" cy="-14" r="22" fill="#fff8dc" stroke="#d4a373" stroke-width="5"/>'
                 '<circle cx="-20" cy="-20" r="20" fill="#fff8dc" stroke="#d4a373" stroke-width="5"/></g>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


ENG = dict(skin="light", hair="short", haircol="#6d4c41", shirt="#f8f9fa", pants="#495057")


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # microondas encendido; con "chocolatina" aparece la tableta y se derrite
    tc = wt(W, "chocolatina", D * 0.55)
    out = microwave(540, 1050 + 10 * math.sin(t * 3), 1.3, True, t)
    if t >= tc:
        m = ease((t - tc) / 1.0)
        out += chocolate(540, 1520, ease((t - tc) / 0.3) * 1.1, m, 6 * math.sin(t * 4))
    return out


def s1(t, a, W, D):  # ingeniero junto al radar; con "radar" salen las ondas
    tr = wt(W, "radar", D * 0.75)
    out = radar(780, 1150, 1.0, t, t >= tr)
    out += person(300, 1500, 0.85, face="smile", mouth=a if a > 0.05 else None,
                  hands=((-120, 40), (150, -40)), **ENG)
    if t >= tr:
        out += card(780, 1700, ease((t - tr) / 0.3), "RADAR", "#ffd166", "#111", 64, 300)
    return out


def s2(t, a, W, D):  # sorpresa: saca la chocolatina derretida del bolsillo
    tn, td = wt(W, "notó", D * 0.2), wt(W, "derretido", D * 0.7)
    shock = t >= tn
    out = radar(880, 1250, 0.6, t, True)
    out += person(430, 1500, 0.9, face="shock" if shock else "smile", mouth=None if shock else (a if a > 0.05 else None),
                  hands=((-170, -90), (170, -90)) if shock else None, tilt=3 * math.sin(t * 15) if shock and t < tn + 0.6 else 0, **ENG)
    if t >= tn:
        m = 0.3 if t < td else 0.3 + 0.7 * ease((t - td) / 0.8)
        out += chocolate(560, 760, ease((t - tn) / 0.35) * 0.9, m)
    if t >= td:
        out += card(560, 980, ease((t - td) / 0.3), "¡derretida!", "#6f4518", "#fff", 56, 380)
    return out


def s3(t, a, W, D):  # maíz junto al radar; con "palomitas" saltan; con "ondas" flash
    tp, to = wt(W, "palomitas", D * 0.35), wt(W, "ondas", D * 0.65)
    out = radar(280, 1100, 0.7, t, True)
    out += '<ellipse cx="700" cy="1660" rx="200" ry="40" fill="#e9c46a" stroke="#111" stroke-width="6"/>'
    out += popcorn(t, tp)
    if t >= to:
        out += card(540, 1810, ease((t - to) / 0.3), "ondas = calor", "#ef476f", "#fff", 58, 470)
    return out


def s4(t, a, W, D):  # el primer microondas gigante junto a una persona; carteles 1,8 m y 340 kg
    tm, tk = wt(W, "metros", D * 0.4), wt(W, "kilos", D * 0.85)
    out = microwave(700, 1150 + 0 * t, 1.6, True, t, big=True)
    out += person(230, 1560, 0.7, face="shock", mouth=a if a > 0.05 else None, hands=((-110, -60), (140, -160)),
                  skin="tan", hair="long", haircol="#3d2b1f", shirt="#ff7b00", pants="#22223b")
    if t >= tm:
        out += card(230, 1000, ease((t - tm) / 0.3), "1,8 m", "#ffd166", "#111", 80, 280)
    if t >= tk:
        out += card(700, 1720, ease((t - tk) / 0.3), "+300 kg", "#e63946", "#fff", 80, 340)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 31, 80)
    out += microwave(230, 880 + 30 * math.sin(t * 2), 0.5, True, t)
    out += person(620, 1480 - abs(math.sin(t * 4)) * 70, 0.85, skin="light", hair="short", haircol="#6d4c41",
                  shirt="#06d6a0", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_kitchen(), fn=s0, h="¡Por una CHOCOLATINA!", sub="así nació el microondas"),
    dict(bg=bg_lab(), fn=s1, h="Años 40", sub="trabajando con un radar"),
    dict(bg=bg_lab("#3c096c", "#10002b", 3), fn=s2, h="¡Se derritió sola!", sub="en su bolsillo"),
    dict(bg=bg_lab("#7f4f24", "#3a2410", 4), fn=s3, h="¡Palomitas!", sub="las ondas calientan la comida"),
    dict(bg=bg_kitchen("#caf0f8", "#90a955", 5), fn=s4, h="El primer microondas", sub="¡enorme!"),
    dict(bg=bg_kitchen("#ffcad4", "#57cc99", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El microondas nació por una CHOCOLATINA derretida",
    thumb="¡SE DERRITIÓ SOLA!",
    description="En los años cuarenta, un ingeniero estadounidense que trabajaba con magnetrones de radar notó que la "
                "chocolatina de su bolsillo se había derretido. Probó con maíz y saltaron palomitas: las microondas "
                "calentaban la comida. La patente se pidió en 1945 y el primer microondas comercial medía unos 1,8 m y "
                "pesaba unos 340 kg. ¿A que no lo sabías? "
                "#shorts #curiosidades #inventos #microondas #historia #ciencia #sabiasque",
    tags=["curiosidades", "microondas", "inventos", "historia de los inventos", "radar", "chocolatina", "palomitas",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Un ingeniero (Percy Spencer) que trabajaba con magnetrones de radar notó que una chocolatina de su bolsillo se derritió, y eso llevó al horno microondas (años 40)",
     "Lemelson-MIT ('Percy Spencer'); APS News ('October 8, 1945: Percy Spencer Files First Patent for Microwave Oven', 2015); IEEE Spectrum ('A History of the Microwave Oven')",
     "verificado"),
    ("Después probó con granos de maíz y saltaron palomitas",
     "Lemelson-MIT; History.com ('The Microwave Oven Was Invented by Accident')",
     "verificado"),
    ("Patente solicitada el 8/10/1945 (US 2 495 429, concedida en 1950)",
     "APS News (2015); Wikipedia 'Percy Spencer' (cita la patente US2495429)",
     "verificado"),
    ("El primer microondas comercial (1946-47) medía unos 1,8 m (6 pies) y pesaba unos 340 kg (750 libras)",
     "History.com; IEEE Spectrum",
     "verificado"),
]
