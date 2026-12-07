"""CURIOSIDAD #3 — Un bebé nace con unos 300 huesos y un adulto tiene 206: muchos se sueldan al crecer."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #3"

LINES = [
    "¡Cuando naciste, tenías casi cien huesos más que ahora!",
    "Un bebé nace con unos trescientos huesos, y un adulto tiene doscientos seis.",
    "No se pierden: muchos se van soldando entre sí mientras creces.",
    "Por ejemplo, el cráneo de un bebé son varias piezas separadas, y así pasa mejor al nacer.",
    "Y algunos huesos no terminan de soldarse hasta pasados los veinte años.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]


# ---------------------------------------------------------------- dibujos propios
def bg_soft(seed=1, top="#ffafcc", bottom="#cdb4db", dots="#fff"):
    """Degradado suave con lunares y huesitos de fondo."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(22):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1920)}" r="{random.randint(10, 40)}" fill="{dots}" opacity=".18"/>')
    for _ in range(7):
        o.append(bone(random.randint(60, 1020), random.randint(80, 1850), 0.35, random.randint(0, 180), "#fff", op=0.22))
    return "".join(o)


def bg_xray(seed=5):
    """Negatoscopio de radiografías: azul oscuro con rejilla."""
    o = ['<rect width="1080" height="1920" fill="#0b1d33"/>']
    for i in range(0, 1080, 90):
        o.append(f'<path d="M{i} 0 V1920" stroke="#1d3d63" stroke-width="2"/>')
    for j in range(0, 1920, 90):
        o.append(f'<path d="M0 {j} H1080" stroke="#1d3d63" stroke-width="2"/>')
    o.append('<rect x="90" y="930" width="900" height="860" rx="30" fill="#132f50" stroke="#5fa8d3" stroke-width="6" opacity=".9"/>')
    return "".join(o)


def bone(x, y, s=1.0, rot=0, col="#fdf6e3", op=1.0, half=None):
    """Hueso de dibujo animado. half='l'/'r' dibuja solo una mitad (para piezas que se sueldan)."""
    left = ('<circle cx="-110" cy="-28" r="36"/><circle cx="-110" cy="28" r="36"/>'
            '<rect x="-115" y="-24" width="115" height="48"/>')
    right = ('<circle cx="110" cy="-28" r="36"/><circle cx="110" cy="28" r="36"/>'
             '<rect x="0" y="-24" width="115" height="48"/>')
    body = left if half == "l" else right if half == "r" else left + right
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" opacity="{op}">'
            f'<g fill="#3d2c1e" transform="scale(1.09)">{body}</g><g fill="{col}">{body}</g></g>')


def baby(x, y, s=1.0, t=0.0, face="smile", mouth=None, arms=0.0, tilt=0):
    """Bebé con pañal. arms 0..1 levanta los brazos."""
    sk, dk = "#f6c9a3", "#d99a74"
    o = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">',
         '<ellipse cx="0" cy="330" rx="150" ry="22" fill="rgba(0,0,0,.2)"/>']
    for sx in (-1, 1):  # piernas
        o.append(f'<ellipse cx="{sx * 60}" cy="270" rx="45" ry="60" fill="{sk}"/>')
    for sx in (-1, 1):  # brazos
        ang = math.radians(20 + 120 * arms + 10 * math.sin(t * 6 + sx))
        hx, hy = sx * (80 + 110 * math.cos(ang)), 90 - 110 * math.sin(ang) + 60
        o.append(f'<line x1="{sx * 75}" y1="110" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{sk}" stroke-width="46" stroke-linecap="round"/>'
                 f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="27" fill="{sk}"/>')
    o.append(f'<ellipse cx="0" cy="150" rx="105" ry="110" fill="{sk}"/>')
    o.append('<path d="M-105 170 Q0 150 105 170 Q100 270 0 270 Q-100 270 -105 170Z" fill="#fff" stroke="#bde0fe" stroke-width="8"/>')
    o.append(f'<circle cx="0" cy="-60" r="125" fill="{sk}"/><circle cx="-125" cy="-55" r="24" fill="{dk}"/><circle cx="125" cy="-55" r="24" fill="{dk}"/>')
    o.append('<path d="M-10 -185 q20 -30 0 -50" stroke="#6b4423" stroke-width="10" fill="none" stroke-linecap="round"/>')
    o.append('<circle cx="-70" cy="-20" r="20" fill="#ff8fab" opacity=".55"/><circle cx="70" cy="-20" r="20" fill="#ff8fab" opacity=".55"/>')
    if face == "joy":
        o.append('<path d="M-70 -60 q22 -26 44 0 M26 -60 q22 -26 44 0" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>')
    elif face == "shock":
        o.append('<circle cx="-48" cy="-62" r="24" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="48" cy="-62" r="24" fill="#fff" stroke="#222" stroke-width="5"/>'
                 '<circle cx="-48" cy="-62" r="9" fill="#222"/><circle cx="48" cy="-62" r="9" fill="#222"/>')
    else:
        o.append('<ellipse cx="-48" cy="-60" rx="15" ry="19" fill="#222"/><ellipse cx="48" cy="-60" rx="15" ry="19" fill="#222"/>'
                 '<circle cx="-43" cy="-67" r="5" fill="#fff"/><circle cx="53" cy="-67" r="5" fill="#fff"/>')
    if mouth is not None:
        h = 8 + 30 * mouth
        o.append(f'<ellipse cx="0" cy="{10 + h * 0.2:.0f}" rx="{18 + 5 * mouth:.0f}" ry="{h / 2:.0f}" fill="#7a2a2a"/>')
    elif face == "shock":
        o.append('<ellipse cx="0" cy="15" rx="14" ry="18" fill="#7a2a2a"/>')
    else:
        o.append('<path d="M-25 5 Q0 30 25 5" stroke="#222" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return "".join(o) + "</g>"


def counter(x, y, s, num, label, col):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-190" y="-110" width="380" height="220" rx="36" fill="{col}" stroke="#111" stroke-width="9"/>'
            f'<text x="0" y="35" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="4">{num}</text>'
            f'<text x="0" y="90" font-family="DejaVu Sans" font-weight="bold" font-size="38" text-anchor="middle" fill="#111">{label}</text></g>')


def skull(x, y, s, k):
    """Cráneo de bebé visto de frente-arriba: k=1 placas separadas por suturas blandas (fontanela rosa), k=0 soldado."""
    w = 4 + 30 * k
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<path d="M-150 60 Q-160 200 -70 240 L70 240 Q160 200 150 60Z" fill="#fdf6e3" stroke="#3d2c1e" stroke-width="9"/>',
         '<ellipse cx="0" cy="-60" rx="200" ry="210" fill="#fdf6e3" stroke="#3d2c1e" stroke-width="9"/>']
    if k > 0.03:  # suturas y fontanela blandas
        o.append(f'<path d="M0 -268 V40 M-196 -40 Q0 -10 196 -40" stroke="#ffb3c6" stroke-width="{w:.0f}" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M0 {-120 - 60 * k:.0f} L{55 * k:.0f} -60 L0 {-60 + 60 * k:.0f} L{-55 * k:.0f} -60Z" fill="#ff8fab" stroke="#c9184a" stroke-width="5"/>')
    else:
        o.append('<path d="M0 -268 V40 M-196 -40 Q0 -10 196 -40" stroke="#c8b89a" stroke-width="4" fill="none"/>')
    o.append('<ellipse cx="-70" cy="90" rx="45" ry="50" fill="#3d2c1e"/><ellipse cx="70" cy="90" rx="45" ry="50" fill="#3d2c1e"/>'
             '<path d="M0 140 l-18 40 h36z" fill="#3d2c1e"/>'
             '<path d="M-60 215 h120" stroke="#3d2c1e" stroke-width="6" stroke-dasharray="14 10"/>')
    return "".join(o) + "</g>"


def calendar(x, y, s, txt):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-130" y="-120" width="260" height="250" rx="26" fill="#fff" stroke="#111" stroke-width="9"/>'
            '<rect x="-130" y="-120" width="260" height="70" rx="26" fill="#e63946" stroke="#111" stroke-width="9"/>'
            '<rect x="-80" y="-145" width="20" height="50" rx="10" fill="#111"/><rect x="60" y="-145" width="20" height="50" rx="10" fill="#111"/>'
            f'<text x="0" y="70" font-family="DejaVu Sans" font-weight="bold" font-size="110" text-anchor="middle" fill="#111">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # el bebé suelta una lluvia de huesos; con "cien" salta el contador
    tc = wt(W, "cien", D * 0.4)
    out = ""
    random.seed(7)
    for i in range(18):
        x0 = random.randint(80, 1000); v = random.uniform(300, 520); r = random.randint(0, 360)
        y = (850 + v * t + random.randint(0, 900)) % 1050 + 850
        out += bone(x0, y, 0.45, r + 90 * t, op=0.95)
    out += baby(540, 1330 + 15 * math.sin(t * 3), 1.1, t, face="shock" if t >= tc else "smile",
                mouth=a if a > 0.05 and t < tc else None, arms=0.8 if t >= tc else 0.2)
    if t >= tc:
        k = ease((t - tc) / 0.3)
        out += counter(830, 1000, 0.8 * k, "300", "HUESOS", "#ffb703")
    return out


def s1(t, a, W, D):  # bebé con su contador 300 frente a un adulto con 206
    t3, t2 = wt(W, "trescientos", D * 0.35), wt(W, "doscientos", D * 0.75)
    out = baby(300, 1400, 0.75, t, face="joy" if t >= t3 else "smile", mouth=a if a > 0.05 and t < t2 else None,
               arms=0.6 if t >= t3 else 0.2)
    out += person(780, 1260, 0.75, skin="tan", hair="curly", shirt="#2a9d8f", face="smile",
                  mouth=a if a > 0.05 and t >= t2 else None, hands=((-150, 240), (150, 240)))
    if t >= t3:
        out += counter(300, 1000, 0.85 * ease((t - t3) / 0.3), "300", "BEBÉ", "#ef476f")
    if t >= t2:
        out += counter(780, 860, 0.85 * ease((t - t2) / 0.3), "206", "ADULTO", "#118ab2")
    return out


def s2(t, a, W, D):  # parejas de huesos que se acercan y se sueldan al decir "soldando"
    ts = wt(W, "soldando", D * 0.45)
    k = ease((t - ts) / 0.8) if t >= ts else 0
    out = ""
    for i, (y, rot) in enumerate(((1060, -8), (1330, 6), (1600, -4))):
        gap = 120 * (1 - k)
        wob = 6 * math.sin(t * 4 + i)
        out += bone(540 - gap, y + wob, 1.2, rot, half="l") + bone(540 + gap, y + wob, 1.2, rot, half="r")
        if 0.6 < k < 1 or (t >= ts and t - ts < 1.3):
            for j in range(6):  # chispas de soldadura
                ang = j * math.pi / 3 + t * 5
                r = 30 + 40 * ((t * 3 + j / 6) % 1)
                out += f'<circle cx="{540 + r * math.cos(ang):.0f}" cy="{y + r * math.sin(ang):.0f}" r="9" fill="#ffd166"/>'
    if t >= ts + 0.8:
        out += ('<g transform="translate(900,1800)"><circle r="60" fill="#06d6a0" stroke="#111" stroke-width="7"/>'
                '<path d="M-28 0 l20 22 l38 -42" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
    return out


def s3(t, a, W, D):  # cráneo por piezas (radiografía); con "nacer" las piezas se juntan
    tc, tn = wt(W, "cráneo", D * 0.2), wt(W, "nacer", D * 0.85)
    k = 1.0 if t < tn else 1 - ease((t - tn) / 0.6)
    sc = 1.25 * ease((t - tc) / 0.4) if t >= tc else 0.3
    out = skull(540, 1400 + 10 * math.sin(t * 2), max(0.3, sc), k)
    if t >= tc:
        lab = ease((t - tc - 0.3) / 0.3)
        out += (f'<g opacity="{lab:.2f}"><path d="M540 1250 L800 1000" stroke="#ffd166" stroke-width="6"/>'
                '<rect x="700" y="950" width="300" height="70" rx="16" fill="#ffd166"/>'
                '<text x="850" y="998" font-family="DejaVu Sans" font-weight="bold" font-size="36" text-anchor="middle" fill="#111">¡BLANDITO!</text></g>')
    return out


def s4(t, a, W, D):  # el adulto con un calendario que avanza hasta 20+
    tv = wt(W, "veinte", D * 0.7)
    yrs = int(min(20, 20 * ease(t / max(0.5, tv))))
    txt = "20+" if t >= tv else str(yrs)
    out = person(380, 1240, 0.85, skin="light", hair="short", shirt="#8338ec", face="shock" if t >= tv else "smile",
                 mouth=a if a > 0.05 else None, hands=((-150, 240), (170, -60)) if t >= tv else None)
    out += calendar(800, 1150 + 10 * math.sin(t * 3), 1.0 + (0.12 * max(0, math.sin((t - tv) * 9)) if t >= tv else 0), txt)
    out += bone(800, 1560, 0.9, -10 + 4 * math.sin(t * 5))
    return out


def s5(t, a, W, D):  # CTA: bebé feliz bailando entre confeti
    return (confetti_fall(t, 13, 80)
            + baby(540, 1330 - abs(math.sin(t * 4)) * 110, 1.1, t, face="joy", mouth=a if a > 0.05 else None,
                   arms=0.7 + 0.3 * math.sin(t * 6), tilt=6 * math.sin(t * 4))
            + bone(200, 1000 + 30 * math.sin(t * 3), 0.6, 30 * t) + bone(880, 1050 + 30 * math.cos(t * 3), 0.6, -30 * t))


SCENES = [
    dict(bg=bg_soft(1), fn=s0, big="+100", h="huesos al nacer", sub="que ahora"),
    dict(bg=bg_soft(2, "#bde0fe", "#a2d2ff"), fn=s1, h="300 vs 206", sub="bebé contra adulto"),
    dict(bg=bg_soft(3, "#ffd6a5", "#f4a261"), fn=s2, h="No se pierden...", sub="¡se sueldan al crecer!"),
    dict(bg=bg_xray(), fn=s3, h="Cráneo por piezas", sub="así pasa mejor al nacer"),
    dict(bg=bg_soft(4, "#caffbf", "#52b788"), fn=s4, h="Hasta pasados", sub="los 20 años"),
    dict(bg=bg_soft(9, "#ffc6ff", "#9b5de5"), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Al nacer tenías casi 100 huesos más que ahora",
    thumb="¡300 HUESOS!",
    description="Un bebé nace con unos 300 huesos (muchos aún en parte cartílago) y un adulto tiene 206. "
                "No se pierden: se van soldando entre sí al crecer, como las placas del cráneo, que al nacer están "
                "separadas para facilitar el parto. Y algunos no terminan de fusionarse hasta pasados los 20 años. "
                "¿A que no lo sabías? #shorts #curiosidades #cuerpohumano #huesos #ciencia #sabiasque",
    tags=["curiosidades", "huesos", "bebé", "cuerpo humano", "esqueleto", "ciencia", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Un recién nacido tiene unos 270-300 huesos (muchos en parte cartílago); un adulto tiene 206",
     "Cleveland Clinic ('How many bones does a baby have?'); Encyclopaedia Britannica ('What do babies have more of than adults?')",
     "verificado (fuentes consultadas 2026-12-07)"),
    ("La diferencia se debe a que muchos huesos se fusionan al crecer, no a que se pierdan",
     "Cleveland Clinic; Case Western Reserve University (D. Croft, 'why adults have nearly 100 fewer bones'); Healthline",
     "verificado (fuentes consultadas 2026-12-07)"),
    ("El cráneo del bebé está formado por placas separadas (fontanelas) que facilitan el paso por el canal del parto",
     "Cleveland Clinic; Britannica",
     "verificado (fuentes consultadas 2026-12-07)"),
    ("Algunas fusiones terminan pasados los 20 años (sacro 18-25 años; extremo interno de la clavícula hacia los 25-30)",
     "GVSU 'Introduction to Human Osteology' (pressbooks); Popular Science ('You'll never have as many bones as you did at birth')",
     "verificado con matiz: la edad exacta varía por persona (fuentes consultadas 2026-12-07)"),
]
