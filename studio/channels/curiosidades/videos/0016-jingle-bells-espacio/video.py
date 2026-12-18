"""CURIOSIDAD #16 — La primera canción que sonó en el espacio fue «Jingle Bells» (Gemini 6A, diciembre de 1965)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #16"

LINES = [
    "¡La primera canción que sonó en el espacio fue un villancico!",
    "En diciembre de mil novecientos sesenta y cinco, dos astronautas avisaron por radio de que veían algo raro: un objeto con un señor vestido de rojo.",
    "Era una broma: habían subido a escondidas una armónica pequeñita y unos cascabeles.",
    "Y desde la nave tocaron «Yíngel Bels» en directo para el control de la misión.",
    "Hoy esa armónica y esos cascabeles se guardan en un museo de Uóshinton.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_space(c1, c2, seed=1, earth=True):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(70):
        x, y, r = random.randint(0, 1080), random.randint(280, 1920), random.choice((2, 3, 4, 5))
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{random.uniform(.4, .95):.2f}"/>')
    if earth:
        o.append('<circle cx="540" cy="2500" r="900" fill="#1d4e89" stroke="#90e0ef" stroke-width="14"/>'
                 '<path d="M80 1820 Q250 1700 420 1760 Q520 1800 600 1700 Q760 1660 900 1780 L960 1920 L60 1920 Z" fill="#2a9d8f" opacity=".9"/>')
    return "".join(o)


def bg_plain(c1, c2, seed=1):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(16):  # copos
        x, y = random.randint(30, 1050), random.randint(300, 1850)
        o.append(f'<text x="{x}" y="{y}" font-size="{random.randint(40, 80)}" fill="#fff" opacity=".18">*</text>')
    o.append('<rect y="1800" width="1080" height="120" fill="#3d405b"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def capsule(x, y, k=1.0, t=0.0, rot=0):
    """Cápsula espacial de dos plazas (cono) con ventanillas."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round">',
         '<path d="M-90 -260 L90 -260 L230 200 L-230 200 Z" fill="#343a40"/>',
         '<rect x="-80" y="-330" width="160" height="80" rx="14" fill="#495057"/>',
         '<rect x="-250" y="200" width="500" height="70" rx="20" fill="#adb5bd"/>']
    for i, sx in enumerate((-70, 70)):
        o.append(f'<path d="M{sx - 45} -120 L{sx + 45} -120 L{sx + 55} 0 L{sx - 55} 0 Z" fill="#90e0ef"/>')
        o.append(f'<circle cx="{sx}" cy="-60" r="24" fill="#ffddb3" stroke-width="5"/>')
    for i in range(5):
        lit = math.sin(t * 5 + i) > 0
        o.append(f'<circle cx="{-120 + i * 60}" cy="120" r="14" fill="{"#06d6a0" if lit else "#6c757d"}" stroke-width="4"/>')
    o.append(f'<text y="70" {FONT} font-size="44" text-anchor="middle" fill="#fff" stroke="none">GEMINI 6</text>')
    return "".join(o) + '</g>'


def sleigh(x, y, k=1.0, t=0.0):
    """Silueta misteriosa: trineo con un señor de rojo (sin cara, de lejos)."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">',
         '<path d="M-160 0 Q-170 60 -100 60 L150 60 Q200 60 200 20" fill="none" stroke-width="10"/>',
         '<path d="M-150 -90 L120 -90 L140 30 L-140 30 Z" fill="#9d0208"/>',
         '<circle cx="-20" cy="-150" r="60" fill="#e63946"/>',
         '<path d="M-60 -190 Q-20 -270 40 -220 L60 -180 Z" fill="#e63946"/>',
         '<circle cx="62" cy="-176" r="16" fill="#fff"/>',
         '<path d="M-60 -150 Q-20 -60 20 -150 Z" fill="#fff"/>']
    for i in range(2):  # renos esquemáticos
        rx = 260 + i * 150
        o.append(f'<ellipse cx="{rx}" cy="-20" rx="60" ry="32" fill="#7f5539"/>'
                 f'<circle cx="{rx + 55}" cy="-60" r="24" fill="#7f5539"/>'
                 f'<path d="M{rx + 50} -80 l-12 -40 m12 40 l18 -38" fill="none" stroke-width="5"/>'
                 f'<line x1="{rx - 30}" y1="0" x2="{rx - 30}" y2="45" stroke-width="7"/><line x1="{rx + 30}" y1="0" x2="{rx + 30}" y2="45" stroke-width="7"/>')
    o.append('<line x1="140" y1="-30" x2="205" y2="-20" stroke-width="4"/>')
    return "".join(o) + '</g>'


def harmonica(x, y, k=1.0, rot=0):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">',
         '<rect x="-170" y="-50" width="340" height="100" rx="18" fill="#ced4da"/>',
         '<rect x="-150" y="-10" width="300" height="40" fill="#6c757d"/>']
    for i in range(8):
        o.append(f'<rect x="{-140 + i * 36}" y="-4" width="24" height="28" rx="4" fill="#212529" stroke-width="3"/>')
    o.append('<rect x="-170" y="-50" width="340" height="34" rx="16" fill="#e9ecef"/>')
    return "".join(o) + '</g>'


def bells(x, y, k=1.0, t=0.0):
    sw = 12 * math.sin(t * 14)
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({sw:.1f}) scale({k:.2f})" stroke="#111" stroke-width="7">',
         '<path d="M-120 -120 Q0 -190 120 -120" fill="none" stroke="#e63946" stroke-width="16"/>']
    for bx, by in ((-90, -40), (0, -10), (90, -40)):
        o.append(f'<circle cx="{bx}" cy="{by}" r="52" fill="#ffd60a"/>'
                 f'<line x1="{bx - 36}" y1="{by}" x2="{bx + 36}" y2="{by}" stroke-width="6"/>'
                 f'<circle cx="{bx}" cy="{by + 22}" r="9" fill="#111"/>')
    return "".join(o) + '</g>'


def notes(t, cx, cy, n=6, spread=380):
    o = []
    for i in range(n):
        p = (t * 0.6 + i / n) % 1
        x = cx + math.sin(i * 2.1 + t * 2) * spread * (0.4 + p)
        y = cy - p * 700
        op = 1 - p
        o.append(f'<text x="{x:.0f}" y="{y:.0f}" {FONT} font-size="{90 + 20 * (i % 2)}" fill="#ffd60a" stroke="#111" stroke-width="4" opacity="{op:.2f}">{"♪♫"[i % 2]}</text>')
    return "".join(o)


def museum(x, y, k):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">',
         '<path d="M-420 -180 L0 -380 L420 -180 Z" fill="#f8f9fa"/>',
         '<rect x="-400" y="-180" width="800" height="50" fill="#e9ecef"/>']
    for i in range(6):
        o.append(f'<rect x="{-360 + i * 136}" y="-130" width="60" height="420" fill="#f8f9fa"/>')
    o.append('<rect x="-440" y="290" width="880" height="60" fill="#dee2e6"/>')
    o.append(f'<text y="-220" {FONT} font-size="54" text-anchor="middle" fill="#111" stroke="none">MUSEO</text>')
    return "".join(o) + '</g>'


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # cápsula en órbita soltando notas
    tv = wt(W, "villancico", D * 0.75)
    out = capsule(540, 1150 + 20 * math.sin(t * 2), 1.0, t, rot=6 * math.sin(t * 1.2))
    out += notes(t, 540, 850)
    if t >= tv:
        out += card(540, 1660, ease((t - tv) / 0.3), "¡UN VILLANCICO!", "#e63946", "#fff", 66, 560)
    return out


def s1(t, a, W, D):  # aviso por radio: objeto raro... trineo
    tr, to = wt(W, "radio", D * 0.3), wt(W, "rojo", D * 0.8)
    out = capsule(260, 1350, 0.6, t, rot=-8)
    if t >= tr:
        k = ease((t - tr) / 0.3)
        out += card(380, 980, k, "RADIO: ¡objeto raro!", "#fff", "#023047", 46, 560)
    if t >= to:
        k = ease((t - to) / 0.5)
        out += sleigh(1200 - 500 * k, 700, 0.75 + 0.05 * math.sin(t * 3))
    out += card(540, 1740, ease(t / 0.4), "DICIEMBRE 1965", "#ffd60a", "#111", 56, 520)
    return out


def s2(t, a, W, D):  # sacan armónica y cascabeles
    th, tc = wt(W, "armónica", D * 0.5), wt(W, "cascabeles", D * 0.8)
    out = person(540, 1700, 0.85, skin="light", hair="short", haircol="#3d2b1f", shirt="#e9ecef", pants="#adb5bd",
                 face="joy" if t >= th else "smile", mouth=a if a > 0.05 else None,
                 hands=((-170, -230), (170, -230)))
    if t >= th:
        out += harmonica(330, 1060, ease((t - th) / 0.35) * 0.9, rot=-10)
    if t >= tc:
        out += bells(760, 1080, ease((t - tc) / 0.35) * 0.9, t)
    out += card(540, 700, ease(t / 0.4), "¡BROMA!", "#06d6a0", "#111", 64, 340)
    return out


def s3(t, a, W, D):  # concierto desde la nave hacia la Tierra
    tj = wt(W, "Bels", D * 0.4)
    out = capsule(540, 900, 0.75, t, rot=4 * math.sin(t * 2))
    out += harmonica(330, 1260, 0.55, rot=-15 + 8 * math.sin(t * 6))
    out += bells(760, 1270, 0.55, t)
    out += notes(t, 540, 1350, n=8)
    if t >= tj:
        out += card(540, 1660, ease((t - tj) / 0.3), "♪ Jingle Bells ♪", "#ffd60a", "#111", 62, 580)
    return out


def s4(t, a, W, D):  # museo
    tm = wt(W, "museo", D * 0.7)
    out = museum(540, 1180, 1.0)
    out += harmonica(410, 1250, 0.6 + 0.02 * math.sin(t * 2))
    out += bells(690, 1290, 0.6, t * 0.3)
    if t >= tm:
        out += card(540, 1690, ease((t - tm) / 0.3), "Smithsonian (EE. UU.)", "#ffd60a", "#111", 50, 620)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 46, 70)
    out += bells(300, 1150 - abs(math.sin(t * 3)) * 50, 0.9, t)
    out += person(760, 1560 - abs(math.sin(t * 4)) * 60, 0.8, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#e63946", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_space("#03045e", "#000814", 1), fn=s0, h="La primera canción", sub="en el espacio fue un villancico"),
    dict(bg=bg_space("#10002b", "#240046", 2), fn=s1, big="1965", h="«Vemos algo raro»", sub="¿un señor vestido de rojo?"),
    dict(bg=bg_plain("#2a9d8f", "#264653", 3), fn=s2, h="Era una broma", sub="armónica y cascabeles a escondidas"),
    dict(bg=bg_space("#023047", "#000814", 4), fn=s3, h="Concierto en directo", sub="desde la nave"),
    dict(bg=bg_plain("#90e0ef", "#0077b6", 5), fn=s4, h="Hoy están en un museo", sub="en Washington"),
    dict(bg=bg_plain("#d00000", "#6a040f", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="La primera canción en el ESPACIO fue un VILLANCICO",
    thumb="¡JINGLE BELLS EN EL ESPACIO!",
    description="En diciembre de 1965, durante la misión Gemini 6A, los astronautas Wally Schirra y Tom Stafford "
                "avisaron por radio de que veían un objeto extraño con alguien vestido de rojo... y acto seguido "
                "tocaron \"Jingle Bells\" con una armónica de 8 notas y unos cascabeles que habían subido a escondidas. "
                "Fueron los primeros instrumentos musicales tocados en el espacio y hoy se conservan en el Museo "
                "Nacional del Aire y el Espacio del Smithsonian, en Washington. ¿A que no lo sabías? "
                "#shorts #curiosidades #navidad #espacio #nasa #sabiasque #datoscuriosos",
    tags=["curiosidades", "jingle bells", "navidad", "villancico", "espacio", "Gemini 6", "NASA", "astronautas",
          "armónica", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("En la misión Gemini 6A (diciembre de 1965) Wally Schirra y Tom Stafford tocaron 'Jingle Bells' con una armónica y cascabeles: primera canción / primeros instrumentos en el espacio",
     "Smithsonian National Air and Space Museum ('Tom Stafford's Jingle Bells and Wally Schirra's Harmonica', airandspace.si.edu); Guinness World Records ('First song played in space') — consultadas el 18/12/2026",
     "verificado"),
    ("Antes, por radio, dijeron ver un objeto (satélite) con un piloto 'con traje rojo' en órbita polar: era una broma navideña",
     "Smithsonian Magazine ('Sixty Years Ago... It Was Jingle Bells All the Way'); NASM — 18/12/2026",
     "verificado"),
    ("La armónica (Hohner 'Little Lady', 8 notas) y los cascabeles se subieron sin avisar y hoy están en el Smithsonian NASM (Washington D. C.)",
     "Smithsonian NASM (objetos A19670148000 y A19670148001); Smithsonian Music ('Harmonica used aboard Gemini 6') — 18/12/2026",
     "verificado"),
    ("Fecha: Guinness da el 16/12/1965; otras fuentes el 15. Por eso el guion dice solo 'diciembre de 1965'",
     "Guinness World Records; Mental Floss — 18/12/2026",
     "matiz"),
]
