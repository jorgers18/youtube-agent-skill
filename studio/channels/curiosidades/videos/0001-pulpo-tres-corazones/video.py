"""CURIOSIDAD #1 — El pulpo tiene tres corazones y sangre azul (y el principal se para cuando nada)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #1"

LINES = [
    "¡Este animal tiene tres corazones! Y además, su sangre es azul.",
    "Hablamos del pulpo, el animal de los ocho brazos.",
    "Dos corazones mandan la sangre a las branquias, y el tercero, al resto del cuerpo.",
    "Su sangre es azul porque lleva cobre, y no hierro como la nuestra.",
    "Y lo más loco: cuando nada, su corazón principal se para unos instantes.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]


# ---------------------------------------------------------------- dibujos propios
def bg_sea(seed=1, top="#0a6c9e", bottom="#03203a", sand=True):
    random.seed(seed)
    o = [f'<defs><linearGradient id="sea{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sea{seed})"/>']
    for i in range(6):  # rayos de luz
        x = random.randint(-100, 1000)
        o.append(f'<path d="M{x} 0 L{x + 120} 0 L{x + 320} 1500 L{x + 160} 1500Z" fill="#fff" opacity=".05"/>')
    for _ in range(25):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1700)}" r="{random.randint(4, 14)}" '
                 'fill="none" stroke="#bde0fe" stroke-width="3" opacity=".45"/>')
    if sand:
        o.append('<path d="M0 1720 Q270 1660 540 1710 T1080 1690 V1920 H0Z" fill="#d9b779"/>')
        for _ in range(5):
            x = random.randint(40, 1040); h = random.randint(120, 260); c = random.choice(["#2a9d8f", "#52b788", "#e76f51"])
            o.append(f'<path d="M{x} 1730 q-30 -{h // 2} 0 -{h} q30 -{h // 2} 0 -{h}" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round" opacity=".85"/>')
    return "".join(o)


def bubbles(t, seed=3, n=14):
    random.seed(seed); o = []
    for _ in range(n):
        x = random.randint(60, 1020); v = random.uniform(120, 260); y = (1900 - v * t - random.randint(0, 1900)) % 1950
        o.append(f'<circle cx="{x + 15 * math.sin(t * 2 + x):.0f}" cy="{y:.0f}" r="{random.randint(8, 18)}" fill="#fff" opacity=".25"/>')
    return "".join(o)


def octopus(x, y, s=1.0, t=0.0, col="#e56b6f", face="smile", mouth=None, tilt=0, arms_up=0.0, swim=0.0):
    """Pulpo cartoon con 8 brazos ondulantes. arms_up 0..1 levanta brazos; swim 0..1 brazos juntos hacia abajo."""
    dark = "#b5485d"
    o = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">']
    for i in range(8):
        base = -105 + i * 30
        ang = math.radians(90 + (base * (1 - 0.8 * swim)) * 0.9)
        L = 300; pts = []
        for k in range(6):
            r = 60 + L * k / 5
            wob = 0.35 * math.sin(t * 4 + i * 0.9 + k * 0.8) * (k / 5)
            a = ang + wob - arms_up * (0.9 if i < 4 else -0.9) * (k / 5) * (1 if base < 0 else 1)
            pts.append((r * math.cos(a), 40 + r * math.sin(a)))
        d = "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts)
        o.append(f'<path d="{d}" stroke="{col}" stroke-width="{48 - i % 2 * 4}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        for px, py in pts[2:5]:
            o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="8" fill="#ffd6dc"/>')
    o.append(f'<ellipse cx="0" cy="-90" rx="170" ry="200" fill="{col}"/><ellipse cx="-60" cy="-190" rx="45" ry="60" fill="#fff" opacity=".18"/>')
    o.append(f'<ellipse cx="70" cy="-150" rx="22" ry="14" fill="{dark}"/><ellipse cx="-80" cy="-30" rx="16" ry="10" fill="{dark}"/>')
    if face == "shock":
        o.append('<circle cx="-60" cy="0" r="34" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="60" cy="0" r="34" fill="#fff" stroke="#222" stroke-width="5"/>'
                 '<circle cx="-60" cy="0" r="12" fill="#222"/><circle cx="60" cy="0" r="12" fill="#222"/>')
    elif face == "joy":
        o.append('<path d="M-88 5 q28 -32 56 0 M32 5 q28 -32 56 0" stroke="#222" stroke-width="10" fill="none" stroke-linecap="round"/>')
    else:
        o.append('<ellipse cx="-60" cy="0" rx="22" ry="28" fill="#222"/><ellipse cx="60" cy="0" rx="22" ry="28" fill="#222"/>'
                 '<circle cx="-52" cy="-10" r="8" fill="#fff"/><circle cx="68" cy="-10" r="8" fill="#fff"/>')
    if mouth is not None:
        h = 10 + 40 * mouth; o.append(f'<ellipse cx="0" cy="{60 + h * 0.2:.0f}" rx="{22 + 6 * mouth:.0f}" ry="{h / 2:.0f}" fill="#7a2a2a" stroke="#222" stroke-width="5"/>')
    elif face == "shock":
        o.append('<ellipse cx="0" cy="70" rx="18" ry="24" fill="#7a2a2a"/>')
    else:
        o.append('<path d="M-30 55 Q0 85 30 55" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append('<ellipse cx="-110" cy="45" rx="24" ry="12" fill="rgba(255,255,255,.3)"/><ellipse cx="110" cy="45" rx="24" ry="12" fill="rgba(255,255,255,.3)"/>')
    return "".join(o) + "</g>"


def heart(x, y, s=1.0, col="#2f7de1", label=""):
    o = (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 60 C-110 -20 -80 -110 0 -60 C80 -110 110 -20 0 60Z" '
         f'fill="{col}" stroke="#0b2545" stroke-width="8"/><ellipse cx="-35" cy="-45" rx="16" ry="10" fill="#fff" opacity=".5"/>')
    if label:
        o += f'<text x="0" y="5" font-family="DejaVu Sans" font-weight="bold" font-size="54" text-anchor="middle" fill="#fff">{label}</text>'
    return o + "</g>"


def drop(x, y, s, col):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -110 C40 -50 80 -10 80 30 A80 80 0 0 1 -80 30 C-80 -10 -40 -50 0 -110Z" '
            f'fill="{col}" stroke="#111" stroke-width="7"/><ellipse cx="-28" cy="20" rx="14" ry="22" fill="#fff" opacity=".45"/></g>')


def element(x, y, s, sym, name, col):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-95" y="-95" width="190" height="190" rx="22" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<text x="0" y="25" font-family="DejaVu Sans" font-weight="bold" font-size="96" text-anchor="middle" fill="#fff">{sym}</text>'
            f'<text x="0" y="75" font-family="DejaVu Sans" font-weight="bold" font-size="30" text-anchor="middle" fill="#fff">{name}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # tres corazones laten uno a uno al decir "tres"; con "azul" el pulpo se vuelve azulado
    tt, ta = wt(W, "tres", D * 0.25), wt(W, "azul", D * 0.8)
    out = bubbles(t, 1)
    out += octopus(540, 1350 + 20 * math.sin(t * 2.5), 1.05, t, col="#5e60ce" if t >= ta else "#e56b6f",
                   face="shock" if t >= ta else "smile", mouth=a if a > 0.05 and t < ta else None)
    for i, hx in enumerate((300, 540, 780)):
        ti = tt + 0.2 * i
        if t >= ti:
            k = ease((t - ti) / 0.3); beat = 1 + 0.12 * max(0, math.sin((t - ti) * 9))
            out += heart(hx, 860, 0.9 * k * beat)
    return out


def s1(t, a, W, D):  # el pulpo entra nadando y saluda con los brazos al decir "ocho"
    to = wt(W, "ocho", D * 0.7)
    x = 1300 - 760 * ease(t / 0.7)
    up = ease((t - to) / 0.3) * (0.6 + 0.2 * math.sin(t * 8)) if t >= to else 0
    out = bubbles(t, 2) + octopus(x, 1250 + 25 * math.sin(t * 3), 1.0, t * 1.5, face="joy" if t >= to else "smile",
                                  mouth=a if a > 0.05 else None, arms_up=up)
    if t >= to:
        k = ease((t - to) / 0.3)
        out += (f'<g transform="translate(860,900) scale({k:.2f})"><circle r="95" fill="#ffd166" stroke="#111" stroke-width="8"/>'
                '<text y="45" font-family="DejaVu Sans" font-weight="bold" font-size="130" text-anchor="middle" fill="#111">8</text></g>')
    return out


def s2(t, a, W, D):  # corte "por dentro": dos corazones de branquias se encienden con "dos", el central con "tercero"
    td, tb, tt = wt(W, "dos", D * 0.1), wt(W, "branquias", D * 0.4), wt(W, "tercero", D * 0.65)
    out = ('<g transform="translate(540,1250)"><ellipse rx="330" ry="420" fill="#ffccd5" stroke="#b5485d" stroke-width="12"/>'
           '<ellipse cx="-200" cy="80" rx="70" ry="140" fill="#f4978e" opacity=".8"/><ellipse cx="200" cy="80" rx="70" ry="140" fill="#f4978e" opacity=".8"/></g>')
    if t >= tb:  # flujo hacia branquias
        for sx in (-1, 1):
            for j in range(4):
                p = ((t - tb) * 0.9 + j / 4) % 1
                out += f'<circle cx="{540 + sx * (110 + 90 * p):.0f}" cy="{1180 + 150 * p:.0f}" r="14" fill="#2f7de1"/>'
    if t >= tt:  # flujo al cuerpo
        for j in range(6):
            p = ((t - tt) * 0.8 + j / 6) % 1; ang = j * math.pi / 3
            out += f'<circle cx="{540 + 260 * p * math.cos(ang):.0f}" cy="{1120 + 300 * p * math.sin(ang):.0f}" r="14" fill="#5e60ce"/>'
    for hx, hy, ti, lab in ((430, 1130, td, "1"), (650, 1130, td + 0.15, "2"), (540, 1000, tt, "3")):
        if t >= ti:
            beat = 1 + 0.12 * max(0, math.sin((t - ti) * 9))
            out += heart(hx, hy, (0.75 if lab != "3" else 1.0) * ease((t - ti) / 0.3) * beat, "#c1121f" if lab == "3" else "#e85d75", lab)
        else:
            out += heart(hx, hy, 0.75 if lab != "3" else 1.0, "#ccc", lab)
    return out


def s3(t, a, W, D):  # gota roja (hierro) contra gota azul (cobre); el cobre aparece con "cobre", el hierro con "hierro"
    tc, th = wt(W, "cobre", D * 0.45), wt(W, "hierro", D * 0.75)
    bob = 15 * math.sin(t * 3)
    out = drop(320, 1150 + bob, 1.4, "#2f7de1") + octopus(320, 1620, 0.42, t, mouth=a if a > 0.05 else None)
    out += drop(760, 1150 - bob, 1.4 * (0.6 + 0.4 * ease((t - th) / 0.3)) if t >= th else 0.84, "#d62828" if t >= th else "#888")
    out += person(760, 1620, 0.45, face="smile", shirt="#ffb703")
    if t >= tc:
        out += element(320, 880, 0.85 * ease((t - tc) / 0.3), "Cu", "COBRE", "#c8743b")
    if t >= th:
        out += element(760, 880, 0.85 * ease((t - th) / 0.3), "Fe", "HIERRO", "#6c757d")
    return out


def s4(t, a, W, D):  # el pulpo sale disparado nadando con "nada"; el corazón central se apaga con "para"
    tn, td = wt(W, "nada", D * 0.4), wt(W, "para", D * 0.7)
    sw = ease((t - tn) / 0.3) if t >= tn else 0
    y = 1350 - (420 * ease((t - tn) / 1.2) if t >= tn else 0) + 20 * math.sin(t * 3)
    out = bubbles(t * 2, 4, 24 if t >= tn else 10)
    out += octopus(540, y, 0.9, t * (3 if t >= tn else 1), face="shock" if t >= td else "smile", swim=sw,
                   mouth=a if a > 0.05 and t < td else None)
    stopped = t >= td
    beat = 1 if stopped else 1 + 0.15 * max(0, math.sin(t * 9))
    out += heart(860, 1600, 0.9 * beat, "#777" if stopped else "#c1121f")
    if stopped:  # línea plana de pulso
        out += '<path d="M700 1720 h320" stroke="#ffd166" stroke-width="8"/>'
    else:
        out += '<path d="M700 1720 h80 l20 -50 l25 90 l20 -40 h175" stroke="#ffd166" stroke-width="8" fill="none"/>'
    return out


def s5(t, a, W, D):  # CTA: el pulpo baila feliz
    return (confetti_fall(t, 11, 80) + bubbles(t, 6)
            + octopus(540, 1300 - abs(math.sin(t * 4)) * 120, 1.0, t * 2, face="joy", mouth=a if a > 0.05 else None,
                      arms_up=0.5 + 0.3 * math.sin(t * 6), tilt=6 * math.sin(t * 4)))


SCENES = [
    dict(bg=bg_sea(1), fn=s0, big="3", h="corazones", sub="y sangre AZUL"),
    dict(bg=bg_sea(2, "#1b8fb8", "#05385a"), fn=s1, h="El pulpo", sub="8 brazos, 3 corazones"),
    dict(bg=bg_sea(3, "#264653", "#0b1d26", sand=False), fn=s2, h="2 para las branquias", sub="1 para todo el cuerpo"),
    dict(bg=bg_sea(4, "#3a0ca3", "#10002b", sand=False), fn=s3, h="Sangre azul", sub="Cobre en vez de hierro"),
    dict(bg=bg_sea(5, "#0077b6", "#001d3d"), fn=s4, h="Si nada...", sub="su corazón principal se para un momento"),
    dict(bg=bg_sea(9, "#48cae4", "#023e8a"), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El animal con 3 corazones y sangre azul",
    thumb="¡3 CORAZONES!",
    description="El pulpo tiene tres corazones: dos bombean la sangre a las branquias y uno al resto del cuerpo. "
                "Su sangre es azul porque usa hemocianina, una proteína con cobre, en vez de hemoglobina con hierro. "
                "Y cuando nada a chorro, su corazón principal se para unos instantes. ¿A que no lo sabías? "
                "#shorts #curiosidades #pulpo #animales #ciencia #sabiasque",
    tags=["curiosidades", "pulpo", "tres corazones", "sangre azul", "animales", "ciencia", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("El pulpo tiene tres corazones: dos branquiales (bombean a las branquias) y uno sistémico (resto del cuerpo)",
     "Smithsonian Magazine ('Ten wild facts about octopuses'); Live Science ('How many hearts does an octopus have?')",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
    ("Sangre azul por la hemocianina, proteína con cobre, frente a la hemoglobina con hierro de los humanos",
     "Smithsonian Magazine; Scientific American ('Octopuses survive sub-zero temps thanks to specialized blue blood')",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
    ("El corazón sistémico se detiene unos instantes cuando el pulpo nada a chorro (por eso suele preferir reptar)",
     "Smithsonian Magazine; Wells et al. 1987, Journal of Experimental Biology (Octopus vulgaris); K. Onthank (Walla Walla Univ.) en Smithsonian",
     "pendiente verificador (fuentes consultadas 2026-12-06)"),
]
