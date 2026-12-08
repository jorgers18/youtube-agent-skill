"""CURIOSIDAD #5 — Cleopatra vivió más cerca (en el tiempo) de la llegada a la Luna que de la construcción de la Gran Pirámide."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #5"

LINES = [
    "¡Cleopatra vivió más cerca de la llegada a la Luna que de las pirámides!",
    "La Gran Pirámide de Guiza se terminó hace más de cuatro mil quinientos años.",
    "Cleopatra nació casi dos mil quinientos años después, ¡y la pirámide ya era antiquísima!",
    "Y de Cleopatra al primer hombre en la Luna, en mil novecientos sesenta y nueve, hay unos dos mil años.",
    "O sea, para ella las pirámides eran más antiguas de lo que ella es para nosotros.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]


# ---------------------------------------------------------------- dibujos propios
def bg_desert(seed=1, top="#ffb703", bottom="#fb8500", sand="#e9c46a", night=False):
    random.seed(seed)
    o = [f'<defs><linearGradient id="sky{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sky{seed})"/>']
    if night:
        for _ in range(70):
            o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1300)}" r="{random.choice([2, 3, 4])}" fill="#fff" opacity="{random.uniform(.4, 1):.2f}"/>')
    else:
        o.append(f'<circle cx="{random.randint(150, 930)}" cy="1000" r="100" fill="#fff3b0" opacity=".85"/>')
    o.append(f'<path d="M0 1480 Q300 1400 600 1460 T1080 1430 V1920 H0Z" fill="{sand}" opacity=".75"/>')
    o.append(f'<path d="M0 1560 Q350 1500 700 1570 T1080 1540 V1920 H0Z" fill="{sand}"/>')
    return "".join(o)


def bg_space(seed=7):
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#0b0c2a"/>']
    for _ in range(110):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1920)}" r="{random.choice([2, 3, 4])}" fill="#fff" opacity="{random.uniform(.3, 1):.2f}"/>')
    o.append('<circle cx="900" cy="1060" r="110" fill="#2a9d8f" opacity=".9"/><path d="M830 1020 q50 -30 90 8 q25 40 -32 64z" fill="#52b788"/>')
    o.append('<path d="M0 1600 Q540 1480 1080 1600 V1920 H0Z" fill="#adb5bd"/>')
    for cx, cy, r in ((200, 1720, 50), (620, 1660, 35), (880, 1780, 60)):
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.4:.0f}" fill="#6c757d"/>')
    return "".join(o)


def pyramid(x, y, s=1.0, build=1.0, worn=False):
    """Pirámide escalonada vista de frente. build 0..1 la levanta por filas; worn la pone gastada."""
    rows = 9; shown = max(0, min(rows, int(round(rows * build))))
    col, dark = ("#c9a66b", "#9c7a45") if worn else ("#f4d58d", "#d4a373")
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    for i in range(shown):
        w = 600 - i * 64; yy = -i * 58
        o.append(f'<rect x="{-w / 2:.0f}" y="{yy - 58}" width="{w}" height="60" fill="{col}" stroke="{dark}" stroke-width="5"/>')
        o.append(f'<rect x="0" y="{yy - 58}" width="{w / 2:.0f}" height="60" fill="{dark}" opacity=".35"/>')
    if worn and shown == rows:
        o.append('<path d="M-150 -300 l40 25 l-30 30 M120 -180 l-35 20 l25 30" stroke="#6b4f2a" stroke-width="7" fill="none"/>')
    return "".join(o) + "</g>"


def cleopatra(x, y, s=1.0, face="smile", mouth=None, hands=None, pose="stand", tilt=0):
    """Reina egipcia cartoon: melena negra con flequillo, diadema de oro con cobra y collar ancho."""
    t = f'translate({x},{y}) rotate({tilt}) scale({s})'
    back = f'<g transform="{t}"><rect x="-150" y="-205" width="300" height="250" rx="40" fill="#111"/></g>'
    body = person(x, y, s, skin="tan", hair="none", shirt="#fefae0", pants="#fefae0", shoes="#d4a017",
                  face=face, mouth=mouth, hands=hands, pose=pose, tilt=tilt)
    front = (f'<g transform="{t}"><path d="M-125 -110 Q-125 -225 0 -222 Q125 -225 125 -110 L125 -150 Q0 -175 -125 -150Z" fill="#111"/>'
             '<rect x="-128" y="-165" width="256" height="20" rx="8" fill="#ffd60a" stroke="#b08900" stroke-width="4"/>'
             '<path d="M0 -165 q-18 -30 0 -55 q18 25 0 55z" fill="#ffd60a" stroke="#b08900" stroke-width="4"/>'
             '<path d="M-95 50 Q0 120 95 50 L95 80 Q0 150 -95 80Z" fill="#2a9d8f" stroke="#ffd60a" stroke-width="6"/></g>')
    return back + body + front


def astronaut(x, y, s=1.0, t=0.0, wave=0.0):
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    a = -40 - 70 * wave * (0.6 + 0.4 * math.sin(t * 8))
    o.append(f'<g transform="rotate({a:.0f} 80 40)"><rect x="70" y="20" width="150" height="56" rx="28" fill="#e9ecef" stroke="#495057" stroke-width="5"/></g>')
    o.append('<rect x="-220" y="20" width="150" height="56" rx="28" fill="#e9ecef" stroke="#495057" stroke-width="5" transform="rotate(30 -80 40)"/>')
    o.append('<rect x="-90" y="190" width="70" height="170" rx="30" fill="#e9ecef" stroke="#495057" stroke-width="5"/>'
             '<rect x="20" y="190" width="70" height="170" rx="30" fill="#e9ecef" stroke="#495057" stroke-width="5"/>')
    o.append('<rect x="-110" y="0" width="220" height="230" rx="60" fill="#f8f9fa" stroke="#495057" stroke-width="6"/>'
             '<rect x="-50" y="60" width="100" height="60" rx="10" fill="#adb5bd"/>')
    o.append('<circle cx="0" cy="-90" r="120" fill="#f8f9fa" stroke="#495057" stroke-width="6"/>'
             '<rect x="-85" y="-150" width="170" height="110" rx="50" fill="#1d3557"/><ellipse cx="-35" cy="-120" rx="28" ry="14" fill="#fff" opacity=".5"/>')
    return "".join(o) + "</g>"


def flag(x, y, s=1.0, k=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-6" y="-300" width="12" height="300" fill="#ced4da"/>'
            f'<rect x="6" y="-300" width="{180 * k:.0f}" height="110" fill="#fff" stroke="#495057" stroke-width="4"/></g>')


def timeline(y, p0, p1, p2, show, labels=True):
    """Línea del tiempo: pirámide (p0), Cleopatra (p1), Luna (p2), en x de 1080. show 0..3 marcas visibles."""
    o = [f'<line x1="70" y1="{y}" x2="1010" y2="{y}" stroke="#fff" stroke-width="12" stroke-linecap="round"/>']
    for i, (px, lab, col) in enumerate(((p0, "2560 a.C.", "#d4a373"), (p1, "69 a.C.", "#2a9d8f"), (p2, "1969", "#4361ee"))):
        if i < show:
            o.append(f'<circle cx="{px}" cy="{y}" r="28" fill="{col}" stroke="#fff" stroke-width="6"/>')
            if labels:
                o.append(f'<text x="{px}" y="{y + 85}" font-family="DejaVu Sans" font-weight="bold" font-size="46" text-anchor="middle" fill="#fff" stroke="#000" stroke-width="2">{lab}</text>')
    return "".join(o)


def bracket(x0, x1, y, txt, col, k):
    """Llave de distancia entre dos puntos de la línea, crece con k 0..1."""
    xm = (x0 + x1) / 2; half = (x1 - x0) / 2 * k
    return (f'<path d="M{xm - half:.0f} {y + 40} V{y} H{xm + half:.0f} V{y + 40}" stroke="{col}" stroke-width="10" fill="none"/>'
            f'<g transform="translate({xm:.0f},{y - 50}) scale({k:.2f})"><rect x="-160" y="-50" width="320" height="80" rx="20" fill="{col}"/>'
            f'<text y="12" font-family="DejaVu Sans" font-weight="bold" font-size="44" text-anchor="middle" fill="#fff">{txt}</text></g>')


def moon_icon(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="90" fill="#e9ecef" stroke="#adb5bd" stroke-width="6"/>'
            '<circle cx="-30" cy="-20" r="18" fill="#ced4da"/><circle cx="30" cy="30" r="24" fill="#ced4da"/></g>')


# ---------------------------------------------------------------- escenas
PX = (170, 590, 940)  # posiciones en la línea (escala aprox.: 2491 años frente a 2038)


def s0(t, a, W, D):  # Cleopatra en el centro; la Luna aparece con "Luna", la pirámide con "pirámides"
    tl, tp = wt(W, "luna", D * 0.45), wt(W, "pirámides", D * 0.8)
    out = cleopatra(540, 1380 + 10 * math.sin(t * 3), 0.95, face="shock" if t >= tp else "smile", mouth=a if a > 0.05 and t < tp else None)
    if t >= tl:
        k = ease((t - tl) / 0.35); out += moon_icon(860, 800 - 40 * k, 1.1 * k)
    if t >= tp:
        k = ease((t - tp) / 0.35); out += pyramid(220, 900, 0.42 * k)
    return out


def s1(t, a, W, D):  # la pirámide se levanta fila a fila; obrero mira al decir "terminó"
    tt = wt(W, "terminó", D * 0.45)
    b = min(1.0, t / max(0.1, tt)) if tt > 0 else 1.0
    out = pyramid(540, 1560, 1.15, build=b)
    out += person(170, 1530, 0.5, skin="tan", hair="buzz", shirt="#fefae0", pants="#fefae0", shoes="#8d6e63",
                  face="joy" if t >= tt else "smile", pose="celebrate" if t >= tt else "stand", mouth=a if a > 0.05 else None)
    return out


def s2(t, a, W, D):  # Cleopatra entra; la pirámide envejece con "ruina"
    tr = wt(W, "antiquísima", D * 0.7)
    x = 1250 - 400 * ease(t / 0.8)
    out = pyramid(330, 1560, 0.95, worn=t >= tr)
    if t >= tr:
        for i in range(8):  # polvo
            p = ((t - tr) * 0.7 + i / 8) % 1
            out += f'<circle cx="{200 + i * 35:.0f}" cy="{1500 - 300 * p:.0f}" r="{10 + 12 * p:.0f}" fill="#d6ccc2" opacity="{0.6 * (1 - p):.2f}"/>'
    out += cleopatra(x, 1400, 0.8, face="shock" if t >= tr else "smile", mouth=a if a > 0.05 and t < tr else None)
    return out


def s3(t, a, W, D):  # astronauta pone la bandera con "Luna" y saluda con "dos mil"
    tl, td = wt(W, "luna", D * 0.4), wt(W, "dos", D * 0.85)
    out = astronaut(540, 1300 + 12 * math.sin(t * 2), 0.95, t, wave=ease((t - td) / 0.3) if t >= td else 0)
    out += flag(850, 1620, 1.0, ease((t - tl) / 0.4) if t >= tl else 0)
    return out


def s4(t, a, W, D):  # línea del tiempo: marcas aparecen y dos llaves comparan distancias
    tc, tn = wt(W, "pirámides", D * 0.35), wt(W, "nosotros", D * 0.8)
    out = timeline(1100, *PX, 3)
    out += pyramid(PX[0] + 20, 1020, 0.28) + moon_icon(PX[2], 960, 0.6)
    out += cleopatra(PX[1], 1500, 0.55, mouth=a if a > 0.05 else None, face="joy" if t >= tn else "smile")
    if t >= tc:
        out += bracket(PX[0], PX[1], 830, "≈2500 años", "#e76f51", ease((t - tc) / 0.4))
    if t >= tn:
        out += bracket(PX[1], PX[2], 1250, "≈2000 años", "#4361ee", ease((t - tn) / 0.4))
    return out


def s5(t, a, W, D):  # CTA: Cleopatra y el astronauta celebran
    return (confetti_fall(t, 13, 80)
            + astronaut(780, 1280 - abs(math.sin(t * 3)) * 60, 0.6, t, wave=1)
            + cleopatra(320, 1420 - abs(math.sin(t * 4)) * 80, 0.75, face="joy", pose="celebrate", mouth=a if a > 0.05 else None,
                        tilt=5 * math.sin(t * 4)))


SCENES = [
    dict(bg=bg_desert(1, "#4361ee", "#ffb703", night=True), fn=s0, h="Cleopatra", sub="más cerca de la LUNA que de las pirámides"),
    dict(bg=bg_desert(2), fn=s1, big="2560 a.C.", h="Gran Pirámide", sub="hace más de 4.500 años"),
    dict(bg=bg_desert(3, "#ffd6a5", "#e76f51", "#d4a373"), fn=s2, big="69 a.C.", h="Nace Cleopatra", sub="¡la pirámide ya era antigua!"),
    dict(bg=bg_space(7), fn=s3, big="1969", h="Llegada a la Luna", sub="unos 2.000 años después"),
    dict(bg=bg_desert(4, "#3a0ca3", "#7209b7", "#5a189a", night=True), fn=s4, h="Más cerca de nosotros", sub="que de las pirámides"),
    dict(bg=bg_desert(5, "#48cae4", "#ffb703"), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Cleopatra vivió más cerca de la Luna que de las pirámides",
    thumb="¿MÁS CERCA DE LA LUNA?",
    description="La Gran Pirámide de Guiza se terminó hacia el año 2560 a. C. Cleopatra nació en el 69 a. C., casi 2.500 años "
                "después, y murió en el 30 a. C. El primer paseo por la Luna fue en 1969: unos 2.000 años después de ella. "
                "Para Cleopatra, las pirámides eran más antiguas de lo que ella es para nosotros. ¿A que no lo sabías? "
                "#shorts #curiosidades #historia #cleopatra #egipto #piramides #luna #sabiasque",
    tags=["curiosidades", "cleopatra", "pirámides", "egipto", "llegada a la luna", "apolo 11", "historia",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("La Gran Pirámide de Guiza (de Keops/Khufu, IV dinastía) se terminó hacia el 2560 a. C. (rango habitual 2580-2540 a. C.)",
     "Encyclopaedia Britannica ('Great Pyramid of Giza' / 'Pyramids of Giza'); World History Encyclopedia ('Great Pyramid of Giza', c. 2560 BCE); History.com",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Cleopatra VII nació en el 69 a. C. y murió en el 30 a. C.: unos 2.490 años después de la pirámide",
     "Encyclopaedia Britannica ('Cleopatra'); WorldAtlas ('Did Cleopatra really live closer in time to the first lunar landing than the Great Pyramids?')",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Apolo 11 llegó a la Luna en julio de 1969: unos 2.000-2.040 años después de Cleopatra; la comparación se cumple con su nacimiento o su muerte",
     "NASA ('Apollo 11 mission overview'); WorldAtlas; IFLScience ('Cleopatra lived closer in time to the Artemis II launch than to the construction of the pyramids')",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
    ("Remate: de la pirámide a Cleopatra (~2.490 años) hay más que de Cleopatra a hoy (2026: ~2.095 desde su nacimiento)",
     "Cálculo con las fechas anteriores (Britannica)",
     "pendiente verificador (fuentes consultadas 2026-12-08)"),
]
