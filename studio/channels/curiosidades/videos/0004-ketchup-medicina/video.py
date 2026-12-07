"""CURIOSIDAD #4 — En los años 1830, en EE. UU., el tomate (y el kétchup) se vendía como medicina, hasta en pastillas."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #4"

LINES = [
    "¡Hace casi doscientos años, el kétchup se vendía como medicina!",
    "En mil ochocientos treinta y cuatro, un médico de Estados Unidos dijo que el tomate curaba.",
    "Según él, servía para la diarrea, la indigestión y hasta los problemas de hígado.",
    "Pronto se vendieron pastillas de extracto de tomate, ¡y fueron un éxito enorme!",
    "Pero al analizarlas, algunas no llevaban ni rastro de tomate: eran simples laxantes.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]


# ---------------------------------------------------------------- dibujos propios
def bg_kitchen(seed=1, top="#ffe8d6", bottom="#ffb4a2", tiles="#fff"):
    """Degradado con azulejos y tomatitos de fondo."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="k{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#k{seed})"/>']
    for gx in range(0, 1080, 135):
        o.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="1920" stroke="{tiles}" stroke-width="4" opacity=".25"/>')
    for gy in range(0, 1920, 135):
        o.append(f'<line x1="0" y1="{gy}" x2="1080" y2="{gy}" stroke="{tiles}" stroke-width="4" opacity=".25"/>')
    for _ in range(8):
        o.append(f'<circle cx="{random.randint(40, 1040)}" cy="{random.randint(60, 1880)}" r="{random.randint(18, 34)}" fill="#e63946" opacity=".15"/>')
    o.append('<rect x="0" y="1740" width="1080" height="180" fill="#8d5524"/><rect x="0" y="1740" width="1080" height="24" fill="#a0673a"/>')
    return "".join(o)


def bg_pharmacy(seed=2, top="#caf0f8", bottom="#48cae4"):
    """Botica antigua: estanterías con frascos."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="p{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#p{seed})"/>']
    for sy in (1000, 1300):
        o.append(f'<rect x="0" y="{sy}" width="1080" height="22" fill="#6f4518"/>')
        x = 30
        while x < 1040:
            w = random.randint(50, 80); h = random.randint(70, 130); c = random.choice(["#90be6d", "#f9c74f", "#577590", "#f3722c", "#43aa8b"])
            o.append(f'<rect x="{x}" y="{sy - h}" width="{w}" height="{h}" rx="12" fill="{c}" opacity=".55"/>'
                     f'<rect x="{x + 8}" y="{sy - h - 16}" width="{w - 16}" height="18" rx="4" fill="#6f4518" opacity=".55"/>')
            x += w + random.randint(14, 40)
    o.append('<rect x="0" y="1740" width="1080" height="180" fill="#6f4518"/>')
    return "".join(o)


def tomato(x, y, s=1.0, face="smile", mouth=None, tilt=0, col="#e63946"):
    o = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">',
         f'<ellipse cx="0" cy="0" rx="150" ry="130" fill="{col}" stroke="#7a1020" stroke-width="8"/>',
         '<ellipse cx="-60" cy="-60" rx="34" ry="20" fill="#fff" opacity=".35"/>',
         '<path d="M0 -125 l-60 -30 l45 5 l15 -45 l15 45 l45 -5 z" fill="#2d6a4f" stroke="#1b4332" stroke-width="5"/>']
    if face == "shock":
        o.append('<circle cx="-50" cy="-10" r="26" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="50" cy="-10" r="26" fill="#fff" stroke="#222" stroke-width="5"/>'
                 '<circle cx="-50" cy="-10" r="10" fill="#222"/><circle cx="50" cy="-10" r="10" fill="#222"/>')
    elif face == "joy":
        o.append('<path d="M-75 -5 q25 -28 50 0 M25 -5 q25 -28 50 0" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>')
    else:
        o.append('<ellipse cx="-50" cy="-10" rx="16" ry="22" fill="#222"/><ellipse cx="50" cy="-10" rx="16" ry="22" fill="#222"/>'
                 '<circle cx="-44" cy="-18" r="6" fill="#fff"/><circle cx="56" cy="-18" r="6" fill="#fff"/>')
    if mouth is not None:
        h = 10 + 36 * mouth
        o.append(f'<ellipse cx="0" cy="{50 + h * 0.2:.0f}" rx="{20 + 6 * mouth:.0f}" ry="{h / 2:.0f}" fill="#5a0a14" stroke="#222" stroke-width="5"/>')
    elif face == "shock":
        o.append('<ellipse cx="0" cy="55" rx="16" ry="22" fill="#5a0a14"/>')
    else:
        o.append('<path d="M-28 45 Q0 72 28 45" stroke="#222" stroke-width="7" fill="none" stroke-linecap="round"/>')
    o.append('<ellipse cx="-95" cy="30" rx="20" ry="10" fill="rgba(255,255,255,.35)"/><ellipse cx="95" cy="30" rx="20" ry="10" fill="rgba(255,255,255,.35)"/>')
    return "".join(o) + "</g>"


def ketchup_bottle(x, y, s=1.0, tilt=0, cross=False):
    """Botella de kétchup genérica (sin marca); cross=True pone una cruz de medicina en la etiqueta."""
    o = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">',
         '<path d="M-110 260 Q-130 -40 -60 -120 L-45 -220 L45 -220 L60 -120 Q130 -40 110 260 Z" fill="#c1121f" stroke="#600" stroke-width="8"/>',
         '<rect x="-50" y="-290" width="100" height="80" rx="14" fill="#fff" stroke="#600" stroke-width="7"/>',
         '<rect x="-80" y="20" width="160" height="150" rx="20" fill="#fff8e7" stroke="#600" stroke-width="6"/>',
         '<ellipse cx="-60" cy="-40" rx="18" ry="60" fill="#fff" opacity=".25"/>']
    if cross:
        o.append('<rect x="-20" y="45" width="40" height="100" fill="#2a9d8f"/><rect x="-50" y="75" width="100" height="40" fill="#2a9d8f"/>')
    else:
        o.append('<circle cx="0" cy="95" r="45" fill="#e63946"/><path d="M0 52 l-18 -12 l18 4 l18 -4z" fill="#2d6a4f"/>')
    return "".join(o) + "</g>"


def pill(x, y, s=1.0, rot=0, c1="#e63946", c2="#fff"):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0 -26 H-40 A26 26 0 0 0 -40 26 H0Z" fill="{c1}" stroke="#222" stroke-width="5"/>'
            f'<path d="M0 -26 H40 A26 26 0 0 1 40 26 H0Z" fill="{c2}" stroke="#222" stroke-width="5"/></g>')


def pill_jar(x, y, s=1.0, label="TOMATE", col="#f4a261"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-150" width="240" height="300" rx="34" fill="{col}" stroke="#5c3d1e" stroke-width="8" opacity=".95"/>'
            '<rect x="-135" y="-200" width="270" height="60" rx="16" fill="#5c3d1e"/>'
            '<rect x="-95" y="-70" width="190" height="130" rx="14" fill="#fff8e7" stroke="#5c3d1e" stroke-width="5"/>'
            f'<text x="0" y="-15" font-family="DejaVu Serif" font-weight="bold" font-size="30" text-anchor="middle" fill="#5c3d1e">EXTRACTO</text>'
            f'<text x="0" y="30" font-family="DejaVu Serif" font-weight="bold" font-size="34" text-anchor="middle" fill="#c1121f">{label}</text></g>')


def bubble_word(x, y, s, txt, col="#fff", fg="#222"):
    w = 30 * len(txt) + 60
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="-50" width="{w}" height="100" rx="40" fill="{col}" stroke="#222" stroke-width="6"/>'
            f'<text x="0" y="16" font-family="DejaVu Sans" font-weight="bold" font-size="46" text-anchor="middle" fill="{fg}">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # la botella entra con "kétchup"; con "medicina" la etiqueta cambia a cruz y caen pastillas
    tk, tm = wt(W, "tchup", D * 0.35), wt(W, "medicina", D * 0.75)
    k = ease((t - tk) / 0.4) if t >= tk else 0
    med = t >= tm
    out = ketchup_bottle(540, 2200 - 900 * k, 1.25, tilt=6 * math.sin(t * 3), cross=med)
    out += tomato(220, 1560 + 12 * math.sin(t * 3), 0.6, face="shock" if med else "smile", mouth=a if a > 0.05 and not med else None)
    if med:
        random.seed(4)
        for i in range(10):
            px = random.randint(80, 1000); v = random.uniform(500, 800)
            py = 880 + ((t - tm) * v + i * 60) % 900
            out += pill(px, py, 0.9, rot=(t - tm) * 200 + i * 40)
    return out


def s1(t, a, W, D):  # el médico (genérico) señala al tomate al decir "tomate"; año al decir "treinta"
    tt = wt(W, "tomate", D * 0.75)
    pt = t >= tt
    out = person(330, 1300, 0.8, shirt="#f8f9fa", pants="#343a40", hair="short", haircol="#6c757d", glasses=True,
                 mouth=a if a > 0.05 else None, face="smile",
                 hands=((-150, 240), (230, -60)) if pt else ((-150, 240), (150, 240)))
    if pt:
        k = ease((t - tt) / 0.35)
        out += tomato(800, 1420 - 30 * abs(math.sin(t * 4)), 0.75 * k, face="joy")
        out += bubble_word(760, 1100, k, "¡CURA!", "#ffd166")
    return out


def s2(t, a, W, D):  # tres males aparecen tachados de uno en uno con cada palabra
    keys = [("diarrea", D * 0.3, "DIARREA"), ("indigest", D * 0.5, "INDIGESTIÓN"), ("gado", D * 0.85, "HÍGADO")]
    out = tomato(540, 1560 + 15 * math.sin(t * 3), 0.8, face="joy", mouth=a if a > 0.05 else None)
    for i, (kw, df, lab) in enumerate(keys):
        ti = wt(W, kw, df)
        if t >= ti:
            k = ease((t - ti) / 0.3); y = 940 + i * 140
            out += bubble_word(540, y, k, lab, "#fff")
            if t >= ti + 0.4:
                p = ease((t - ti - 0.4) / 0.25); w = (30 * len(lab) + 60) / 2
                out += f'<line x1="{540 - w:.0f}" y1="{y}" x2="{540 - w + 2 * w * p:.0f}" y2="{y}" stroke="#2a9d8f" stroke-width="12" stroke-linecap="round"/>'
    return out


def s3(t, a, W, D):  # en la botica aparece el bote de pastillas con "pastillas"; con "éxito" la gente celebra
    tp, te = wt(W, "pastillas", D * 0.2), wt(W, "xito", D * 0.75)
    out = ""
    if t >= tp:
        k = ease((t - tp) / 0.4)
        out += pill_jar(540, 1120, 1.1 * k)
    joy = t >= te
    for px, sh, fl in ((200, "#3a86ff", False), (880, "#8338ec", True)):
        hy = -110 - 30 * abs(math.sin(t * 6)) if joy else 240
        out += person(px, 1350, 0.65, shirt=sh, flip=fl, face="smile",
                      hands=((-185, hy), (185, hy)) if joy else None)
    if joy:
        out += confetti_fall(t - te, 7, 50)
        for i in range(5):
            out += pill(330 + i * 105, 1420 - 40 * abs(math.sin(t * 5 + i)), 0.8, rot=t * 90 + i * 30)
    return out


def s4(t, a, W, D):  # lupa sobre una pastilla: con "rastro" sale tomate tachado; con "laxantes" el tomate se asusta
    tr, tl = wt(W, "rastro", D * 0.5), wt(W, "laxantes", D * 0.85)
    lx = 540 + 60 * math.sin(t * 2)
    out = pill(540, 1150, 3.0, rot=0, c1="#e63946", c2="#ffe8d6")
    out += (f'<g transform="translate({lx:.0f},1150)"><circle r="190" fill="#fff" opacity=".25" stroke="#333" stroke-width="22"/>'
            '<line x1="135" y1="135" x2="300" y2="300" stroke="#5c3d1e" stroke-width="44" stroke-linecap="round"/></g>')
    if t >= tr:
        k = ease((t - tr) / 0.3)
        out += f'<g transform="translate(250,1500) scale({k:.2f})">' + tomato(0, 0, 0.6) + \
               '<line x1="-120" y1="-120" x2="120" y2="120" stroke="#d00000" stroke-width="22" stroke-linecap="round"/>' \
               '<line x1="120" y1="-120" x2="-120" y2="120" stroke="#d00000" stroke-width="22" stroke-linecap="round"/></g>'
    if t >= tl:
        k = ease((t - tl) / 0.3)
        out += bubble_word(760, 1500, k, "LAXANTE", "#ffd166")
    out += tomato(860, 1680, 0.4, face="shock" if t >= tl else "smile", mouth=a if a > 0.05 and t < tl else None)
    return out


def s5(t, a, W, D):  # CTA: tomate y botella bailan
    return (confetti_fall(t, 11, 80)
            + ketchup_bottle(330, 1350 - abs(math.sin(t * 4)) * 80, 0.9, tilt=10 * math.sin(t * 4))
            + tomato(760, 1450 - abs(math.sin(t * 4 + 1)) * 120, 0.85, face="joy", mouth=a if a > 0.05 else None,
                     tilt=8 * math.sin(t * 4)))


SCENES = [
    dict(bg=bg_kitchen(1), fn=s0, big="1834", h="Kétchup", sub="¡vendido como MEDICINA!"),
    dict(bg=bg_kitchen(2, "#e9f5db", "#b5c99a"), fn=s1, h="Un médico de EE.UU.", sub="«¡El tomate cura!»"),
    dict(bg=bg_kitchen(3, "#fff3b0", "#e09f3e"), fn=s2, h="Según él, curaba...", sub="diarrea, indigestión, hígado"),
    dict(bg=bg_pharmacy(2), fn=s3, h="Pastillas de tomate", sub="¡Un éxito en las boticas!"),
    dict(bg=bg_pharmacy(5, "#e0aaff", "#5a189a"), fn=s4, h="¿Y el tomate?", sub="Algunas eran solo laxantes"),
    dict(bg=bg_kitchen(9, "#ffcad4", "#f4acb7"), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El kétchup se vendía como medicina en 1834",
    thumb="¡KÉTCHUP MEDICINA!",
    description="En 1834, el médico estadounidense John Cook Bennett aseguró que el tomate curaba la diarrea, "
                "la indigestión y los problemas de hígado, y publicó recetas de kétchup como remedio. "
                "Poco después se vendieron 'pastillas de extracto de tomate' que arrasaron... pero algunas no llevaban "
                "tomate: eran laxantes. ¿A que no lo sabías? "
                "#shorts #curiosidades #ketchup #historia #comida #sabiasque",
    tags=["curiosidades", "kétchup", "ketchup", "tomate", "historia", "medicina", "comida", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("En 1834 el médico John Cook Bennett (Ohio, EE. UU.) afirmó que el tomate curaba diarrea, indigestión e ictericia "
     "(problemas de hígado) y promovió el kétchup/tomate como remedio",
     "JSTOR Daily ('When Tomatoes Were Medicine'); Atlas Obscura ('The tomato pill'); Mental Floss; base: A. F. Smith, "
     "'The Tomato in America' (1994)",
     "pendiente verificador (fuentes consultadas 2026-12-07)"),
    ("A partir de 1837 se vendieron pastillas de 'extracto de tomate' (Dr. Miles' Compound Extract of Tomato, y otras de "
     "Guy Phelps) con gran éxito comercial (la 'fiebre de las pastillas de tomate', hasta ~1850)",
     "JSTOR Daily; Atlas Obscura; Mental Floss",
     "pendiente verificador (fuentes consultadas 2026-12-07)"),
    ("Análisis de la época no hallaron tomate en algunas pastillas (las de Miles: aloe, pimienta, ruibarbo = laxantes)",
     "Atlas Obscura ('The tomato pill'); Mental Floss; JSTOR Daily",
     "pendiente verificador (fuentes consultadas 2026-12-07); el análisis lo encargó el bando rival (Phelps)"),
]
