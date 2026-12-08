"""CURIOSIDAD #6 — El wómbat hace cacas con forma de cubo (se moldean en el intestino)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #6"

LINES = [
    "¡Hay un animal en Australia que hace cacas con forma de cubo!",
    "Es el wómbat, un marsupial que cada noche deja entre ochenta y cien cubitos.",
    "Y no, su trasero no es cuadrado: los cubos se forman dentro del intestino.",
    "Su intestino tiene zonas duras y zonas blandas que, al apretar, hacen las esquinas.",
    "Luego los deja encima de rocas y troncos para marcar su territorio.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]


# ---------------------------------------------------------------- fondos propios
def bg_bush(seed=1, top="#1b263b", bottom="#415a77", ground="#6b4f2a", night=True):
    """Monte australiano: cielo, eucaliptos en silueta y suelo de tierra."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="b{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#b{seed})"/>']
    if night:
        for _ in range(60):
            o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1100)}" r="{random.choice([2, 3, 4])}" fill="#fff" opacity="{random.uniform(.4, 1):.2f}"/>')
        o.append('<circle cx="850" cy="980" r="80" fill="#fefae0" opacity=".9"/>')
    else:
        o.append('<circle cx="200" cy="1000" r="95" fill="#fff3b0" opacity=".9"/>')
    for tx in (90, 980):  # eucaliptos a los lados
        o.append(f'<rect x="{tx - 22}" y="1050" width="44" height="500" fill="#3d2c1e" opacity=".8"/>')
        for dx, dy, r in ((-90, 1050, 110), (60, 1000, 120), (0, 930, 100)):
            o.append(f'<circle cx="{tx + dx}" cy="{dy}" r="{r}" fill="#52796f" opacity=".85"/>')
    o.append(f'<path d="M0 1540 Q300 1490 600 1530 T1080 1510 V1920 H0Z" fill="{ground}"/>')
    for _ in range(25):
        o.append(f'<ellipse cx="{random.randint(0, 1080)}" cy="{random.randint(1600, 1900)}" rx="{random.randint(8, 20)}" ry="6" fill="#4a3520" opacity=".6"/>')
    return "".join(o)


def bg_inside(seed=3):
    """Interior del cuerpo: rosa con burbujitas."""
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#ffb4a2"/>']
    for _ in range(40):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1920)}" r="{random.randint(10, 45)}" fill="#ffcdb2" opacity=".6"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def wombat(x, y, s=1.0, face="smile", mouth=None, flip=False, tilt=0, step=0.0):
    """Wómbat cartoon de perfil: cuerpo de barril, patas cortas, orejas pequeñas, hocico ancho."""
    t = f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    b, d, n = "#8d6e63", "#6d4c41", "#3e2723"
    sw = 12 * math.sin(step)
    o = [f'<g transform="{t}">', '<ellipse cx="0" cy="175" rx="260" ry="26" fill="rgba(0,0,0,.25)"/>']
    for lx, ph in ((-150, 1), (-80, -1), (90, 1), (160, -1)):  # patas
        o.append(f'<rect x="{lx - 30 + ph * sw:.0f}" y="70" width="62" height="100" rx="26" fill="{d}"/>'
                 f'<rect x="{lx - 36 + ph * sw:.0f}" y="150" width="74" height="26" rx="12" fill="{n}"/>')
    o.append(f'<ellipse cx="0" cy="40" rx="235" ry="150" fill="{b}"/>')          # cuerpo
    o.append(f'<ellipse cx="-20" cy="95" rx="170" ry="70" fill="#a1887f" opacity=".6"/>')
    o.append(f'<ellipse cx="200" cy="-40" rx="135" ry="120" fill="{b}"/>')       # cabeza
    o.append(f'<circle cx="150" cy="-150" r="34" fill="{d}"/><circle cx="150" cy="-150" r="16" fill="#d7a9a0"/>')  # oreja
    o.append(f'<ellipse cx="300" cy="-10" rx="62" ry="54" fill="{n}"/>')        # hocico
    o.append('<ellipse cx="318" cy="-30" rx="12" ry="9" fill="#111"/>')
    ey = -70
    if face == "joy":
        o.append(f'<path d="M205 {ey} q20 -24 40 0" stroke="#111" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif face == "shock":
        o.append(f'<circle cx="225" cy="{ey}" r="24" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="228" cy="{ey}" r="10" fill="#111"/>')
    else:
        o.append(f'<ellipse cx="225" cy="{ey}" rx="15" ry="19" fill="#111"/><circle cx="231" cy="{ey - 7}" r="5" fill="#fff"/>')
    if mouth is not None:
        hgt = 8 + 40 * mouth
        o.append(f'<ellipse cx="275" cy="{40 + hgt * 0.2:.1f}" rx="{20 + 6 * mouth:.1f}" ry="{hgt / 2:.1f}" fill="#7a2a2a" stroke="#111" stroke-width="4"/>')
    else:
        o.append('<path d="M250 35 Q275 55 300 35" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
    o.append('<ellipse cx="170" cy="-15" rx="20" ry="11" fill="rgba(255,100,120,.35)"/>')
    return "".join(o) + "</g>"


def cube(x, y, s=1.0, rot=0, col="#6d4c41"):
    """Cubito marrón en perspectiva."""
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.2f})">'
            f'<path d="M-40 -20 L0 -40 L40 -20 L0 0Z" fill="#8d6e63" stroke="#3e2723" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-40 -20 L0 0 L0 45 L-40 25Z" fill="{col}" stroke="#3e2723" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M40 -20 L0 0 L0 45 L40 25Z" fill="#4e342e" stroke="#3e2723" stroke-width="4" stroke-linejoin="round"/></g>')


def gut(y, k_sq, t, stiff=False):
    """Tramo final del intestino en corte: un tubo horizontal; la bola de dentro se va cuadrando (k_sq 0..1).
    Con stiff=True se ven las bandas duras (azules) y blandas (rosas) que aprietan."""
    o = [f'<rect x="40" y="{y - 170}" width="1000" height="340" rx="170" fill="#e5989b" stroke="#b5838d" stroke-width="12"/>',
         f'<rect x="80" y="{y - 120}" width="920" height="240" rx="120" fill="#ffcdb2"/>']
    if stiff:
        sq = 4 * math.sin(t * 6)
        o.append(f'<rect x="80" y="{y - 128 + sq:.0f}" width="920" height="26" rx="12" fill="#4361ee" opacity=".85"/>'
                 f'<rect x="80" y="{y + 102 - sq:.0f}" width="920" height="26" rx="12" fill="#4361ee" opacity=".85"/>')
    for i in range(3):
        cx = 260 + i * 280 + 30 * math.sin(t * 2 + i)
        r = 85 * (1 - 0.6 * k_sq)  # esquina redondeada: de círculo a cuadrado
        o.append(f'<rect x="{cx - 85:.0f}" y="{y - 85}" width="170" height="170" rx="{r:.0f}" fill="#6d4c41" stroke="#3e2723" stroke-width="6"/>')
    return "".join(o)


def rock(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220 0 Q-200 -150 -40 -170 Q140 -190 220 -40 L230 0Z" '
            'fill="#8d99ae" stroke="#4a4e69" stroke-width="8"/><path d="M-120 -110 q40 -20 90 -5" stroke="#edf2f4" stroke-width="10" fill="none" opacity=".6"/></g>')


def log(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-90" width="400" height="90" rx="45" fill="#7f5539" stroke="#432818" stroke-width="8"/>'
            '<ellipse cx="200" cy="-45" rx="40" ry="45" fill="#ddb892" stroke="#432818" stroke-width="8"/><circle cx="200" cy="-45" r="14" fill="none" stroke="#7f5539" stroke-width="5"/></g>')


def sign(x, y, k, txt="¡MÍO!"):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="-120" y="-60" width="240" height="100" rx="24" fill="#ffd60a" stroke="#111" stroke-width="6"/>'
            f'<text y="12" font-family="DejaVu Sans" font-weight="bold" font-size="52" text-anchor="middle" fill="#111">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # wómbat habla; con "cubo" cae un cubito delante
    tc = wt(W, "cubo", D * 0.8)
    out = wombat(470, 1460 + 6 * math.sin(t * 3), 1.1, face="shock" if t >= tc else "smile", mouth=a if a > 0.05 else None)
    if t >= tc:
        k = ease((t - tc) / 0.4)
        out += cube(860, 1200 + 380 * k, 1.6, rot=360 * (1 - k))
    return out


def s1(t, a, W, D):  # el wómbat camina y va dejando cubitos; con "ochenta" se llenan
    t8 = wt(W, "ochenta", D * 0.6)
    x = 1300 - 650 * ease(t / 1.2)
    out = ""
    n = int(max(0, (t - t8)) * 14) if t >= t8 else int(t * 2)
    random.seed(11)
    for i in range(min(n, 40)):
        out += cube(random.randint(60, 1020), random.randint(1600, 1880), 0.7, rot=random.randint(-15, 15))
    out += wombat(x, 1450, 0.85, step=t * 10 if t < 1.2 else 0, mouth=a if a > 0.05 else None,
                  face="joy" if t >= t8 else "smile")
    return out


def s2(t, a, W, D):  # científica con lupa: "no" = trasero no cuadrado (tachado); "intestino" = aparece el tubo
    ti = wt(W, "intestino", D * 0.75)
    out = person(250, 1360, 0.75, skin="light", hair="curly", haircol="#6d4c41", shirt="#ffffff", pants="#4361ee",
                 face="shock" if t < ti else "joy", mouth=a if a > 0.05 else None,
                 hands=((-150, 120), (160, -40)))
    k = ease((t - 0.3) / 0.4)
    # cuadrado tachado
    out += (f'<g transform="translate(780,1180) scale({k:.2f})"><rect x="-110" y="-110" width="220" height="220" fill="none" stroke="#fff" stroke-width="16"/>'
            '<path d="M-150 -150 L150 150 M150 -150 L-150 150" stroke="#e63946" stroke-width="24" stroke-linecap="round"/></g>')
    if t >= ti:
        kk = ease((t - ti) / 0.4)
        out += f'<g transform="translate(780,1520) scale({kk:.2f})"><circle r="120" fill="#e5989b" stroke="#b5838d" stroke-width="10"/>' \
               f'{cube(0, -5, 1.6)}</g>'
    return out


def s3(t, a, W, D):  # corte del intestino: con "duras" aparecen las bandas; con "esquinas" la bola se cuadra
    td, te = wt(W, "duras", D * 0.3), wt(W, "esquinas", D * 0.8)
    k = 0 if t < td else ease((t - td) / max(0.3, te - td + 0.3))
    out = gut(1300, k, t, stiff=t >= td)
    if t >= td:
        kk = ease((t - td) / 0.3)
        out += (f'<g opacity="{kk:.2f}"><text x="540" y="1080" font-family="DejaVu Sans" font-weight="bold" font-size="48" text-anchor="middle" fill="#4361ee" stroke="#fff" stroke-width="3">zona dura</text>'
                f'<text x="540" y="1560" font-family="DejaVu Sans" font-weight="bold" font-size="48" text-anchor="middle" fill="#7a2a2a" stroke="#fff" stroke-width="3">zona blanda</text></g>')
    if t >= te:  # destellos en las esquinas
        p = (t - te) * 3 % 1
        for cx in (260, 540, 820):
            out += f'<circle cx="{cx + 85}" cy="{1215}" r="{10 + 20 * p:.0f}" fill="#ffd60a" opacity="{1 - p:.2f}"/>'
    return out


def s4(t, a, W, D):  # roca y tronco; con "rocas" cubito en la roca, con "troncos" en el tronco, con "territorio" cartel
    tr, tt, tm = wt(W, "rocas", D * 0.3), wt(W, "troncos", D * 0.5), wt(W, "territorio", D * 0.8)
    out = rock(300, 1620, 1.1) + log(800, 1680, 0.9)
    if t >= tr:
        k = ease((t - tr) / 0.35); out += cube(300, 1300 + 100 * k, 1.3)
    if t >= tt:
        k = ease((t - tt) / 0.35); out += cube(800, 1480 + 70 * k, 1.1)
    out += wombat(560, 1300 + 6 * math.sin(t * 3), 0.6, face="joy" if t >= tm else "smile", mouth=a if a > 0.05 else None)
    if t >= tm:
        out += sign(560, 1010, ease((t - tm) / 0.35))
    return out


def s5(t, a, W, D):  # CTA: el wómbat bota entre confeti y cubitos
    out = confetti_fall(t, 17, 80)
    for i, cx in enumerate((150, 930)):
        out += cube(cx, 1700 - abs(math.sin(t * 4 + i)) * 60, 1.3)
    out += wombat(520, 1430 - abs(math.sin(t * 4)) * 90, 0.95, face="joy", mouth=a if a > 0.05 else None, tilt=5 * math.sin(t * 4))
    return out


SCENES = [
    dict(bg=bg_bush(1), fn=s0, h="¿Caca en CUBOS?", sub="un animal de Australia"),
    dict(bg=bg_bush(2, "#ffafcc", "#ffc8dd", "#a98467", night=False), fn=s1, big="80-100", h="El wómbat", sub="cubitos cada noche"),
    dict(bg=bg_inside(3), fn=s2, h="No es su trasero", sub="se forman en el intestino"),
    dict(bg=bg_inside(4) + '<rect width="1080" height="1920" fill="#3a0ca3" opacity=".25"/>', fn=s3, h="Zonas duras y blandas", sub="¡moldean las esquinas!"),
    dict(bg=bg_bush(5, "#f77f00", "#fcbf49", "#7f5539", night=False), fn=s4, h="Marca su territorio", sub="encima de rocas y troncos"),
    dict(bg=bg_bush(6, "#48cae4", "#90e0ef", "#a98467", night=False), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El animal que hace caca en forma de cubo: el wómbat",
    thumb="¿CACA CUADRADA?",
    description="El wómbat, un marsupial australiano, deja cada noche unos 80-100 excrementos con forma de cubo. "
                "No es por su ano: se moldean en el tramo final del intestino, que tiene zonas más rígidas y zonas más "
                "elásticas que, al contraerse, forman las esquinas. Luego los coloca en rocas y troncos para marcar su "
                "territorio. El estudio ganó el Ig Nobel de Física en 2019. ¿A que no lo sabías? "
                "#shorts #curiosidades #animales #wombat #australia #ciencia #sabiasque",
    tags=["curiosidades", "wómbat", "wombat", "caca en cubos", "animales", "australia", "ciencia",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("El wómbat común (Vombatus ursinus), marsupial de Australia, hace excrementos con forma de cubo",
     "Yang, Hu et al., 'Intestines of non-uniform stiffness mold the corners of wombat feces', Soft Matter 17 (2021) (RSC / Georgia Tech); University of Tasmania (noticia 28/01/2021); Smithsonian Magazine",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Deja unos 80-100 cubitos por noche (~2 cm de lado)",
     "The Conversation ('Why do wombats do cube-shaped poo?', S. Carver); Smithsonian Magazine ('hasta 100 cubos al día'); Wikipedia ('Wombat feces', ~2 cm)",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Los cubos se forman dentro del intestino (último ~17 % del intestino), no al salir: el ano no es cuadrado",
     "Soft Matter 2021 (Yang et al.); University of Tasmania 2021; Science News 2021",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("El intestino tiene dos zonas rígidas y dos más elásticas en su contorno; las contracciones (y el secado) forman las esquinas",
     "Soft Matter 2021; University of Tasmania 2021; Physics World ('Biophysicists strain to reveal why wombats have cube-shaped poo')",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Los colocan en puntos destacados (rocas, troncos) para comunicarse/marcar su área de campeo",
     "University of Tasmania 2021 (S. Carver); The Conversation (S. Carver)",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Solo descripción: Ig Nobel de Física 2019 a P. Yang, D. Hu et al. por estudiar cómo hace el wómbat caca en cubos",
     "Improbable Research (Ig Nobel 2019); Georgia Tech (Hu lab)",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
]
