"""CURIOSIDAD #12 — El país con más husos horarios del mundo es Francia (12), no Rusia (11)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #12"

LINES = [
    "¡El país con más husos horarios del mundo no es Rusia, es Francia!",
    "Francia tiene doce husos horarios distintos, más que ningún otro país.",
    "¿Cómo es posible? Por sus territorios de ultramar, repartidos por todo el planeta.",
    "Desde la Polinesia Francesa, en el Pacífico, hasta la isla de la Reunión, en el Índico.",
    "Y Rusia, el país más grande del mundo, se queda en once.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_space(c1="#0b132b", c2="#3a506b", seed=1):
    random.seed(seed)
    o = [f'<defs><linearGradient id="sp{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sp{seed})"/>']
    for _ in range(70):
        x, y, r = random.randint(0, 1080), random.randint(300, 1900), random.choice((2, 3, 4))
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".7"/>')
    return "".join(o)


def bg_sea(top="#8ecae6", bottom="#023047", seed=2):
    random.seed(seed)
    o = [f'<defs><linearGradient id="se{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#se{seed})"/>']
    for _ in range(16):
        x, y = random.randint(0, 1000), random.randint(500, 1850)
        o.append(f'<path d="M{x} {y} q20 -16 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".35"/>')
    return "".join(o)


def bg_snow(sky="#bde0fe", ground="#f8f9fa", seed=3):
    random.seed(seed)
    o = [f'<rect width="1080" height="1920" fill="{sky}"/>',
         '<path d="M0 1250 L200 1000 L380 1180 L600 920 L820 1160 L1080 980 V1920 H0Z" fill="#a2d2ff"/>',
         f'<rect y="1450" width="1080" height="470" fill="{ground}"/>']
    for _ in range(40):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(300, 1900)}" r="{random.randint(4, 9)}" fill="#fff" opacity=".85"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def globe(x, y, r=300, t=0.0, spin=0.0):
    """Planeta Tierra de dibujos con meridianos (husos) que giran con spin."""
    o = [f'<g transform="translate({x:.0f},{y:.0f})">',
         f'<defs><clipPath id="gc{int(r)}"><circle r="{r}"/></clipPath></defs>',
         f'<circle r="{r}" fill="#4cc9f0" stroke="#111" stroke-width="10"/>',
         f'<g clip-path="url(#gc{int(r)})">']
    off = (spin * 120) % (2 * r)
    for i, (dx, dy, rx, ry) in enumerate(((-0.4, -0.3, 0.32, 0.22), (0.3, -0.1, 0.25, 0.35), (-0.1, 0.45, 0.3, 0.15), (0.55, 0.5, 0.15, 0.1))):
        cx = (dx * r + off) % (2.4 * r) - 1.2 * r
        o.append(f'<ellipse cx="{cx:.0f}" cy="{dy * r:.0f}" rx="{rx * r:.0f}" ry="{ry * r:.0f}" fill="#80b918" stroke="#111" stroke-width="6"/>')
    for k in range(6):  # meridianos = husos
        ph = (k / 6 + spin * 0.05) % 1
        rx = abs(r * math.cos(ph * math.pi))
        o.append(f'<ellipse rx="{rx:.0f}" ry="{r}" fill="none" stroke="#fff" stroke-width="4" opacity=".55"/>')
    o.append('</g></g>')
    return "".join(o)


def clock(x, y, k=1.0, t=0.0, speed=1.0, face="#fff", label=""):
    """Reloj redondo de pared con agujas que giran."""
    hh = (t * 30 * speed) % 360
    mm = (t * 360 * speed) % 360
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         f'<circle r="100" fill="{face}" stroke="#111" stroke-width="12"/>']
    for i in range(12):
        a = i * 30
        o.append(f'<rect x="-4" y="-88" width="8" height="18" fill="#111" transform="rotate({a})"/>')
    o.append(f'<rect x="-7" y="-55" width="14" height="60" rx="7" fill="#111" transform="rotate({hh:.0f})"/>'
             f'<rect x="-5" y="-80" width="10" height="85" rx="5" fill="#e63946" transform="rotate({mm:.0f})"/>'
             '<circle r="10" fill="#111"/>')
    if label:
        o.append(f'<text y="160" {FONT} font-size="48" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="3">{label}</text>')
    return "".join(o) + "</g>"


def flag_fr(x, y, k=1.0, t=0.0):
    """Bandera tricolor ondeando."""
    w = 8 * math.sin(t * 5)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
            '<rect x="-10" y="-20" width="18" height="460" fill="#6c584c" stroke="#111" stroke-width="5"/>'
            f'<path d="M8 0 L108 {w:.0f} L108 {200 + w:.0f} L8 200Z" fill="#0055a4"/>'
            f'<path d="M108 {w:.0f} L208 0 L208 200 L108 {200 + w:.0f}Z" fill="#fff"/>'
            f'<path d="M208 0 L308 {-w:.0f} L308 {200 - w:.0f} L208 200Z" fill="#ef4135"/>'
            f'<path d="M8 0 L108 {w:.0f} L208 0 L308 {-w:.0f} L308 {200 - w:.0f} L208 200 L108 {200 + w:.0f} L8 200Z" fill="none" stroke="#111" stroke-width="7"/>'
            '</g>')


def island(x, y, k=1.0, t=0.0, palm=True):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         '<ellipse cx="0" cy="0" rx="190" ry="55" fill="#f4d58d" stroke="#111" stroke-width="8"/>']
    if palm:
        s = 6 * math.sin(t * 2)
        o.append(f'<g transform="rotate({s:.1f},0,-10)"><path d="M-10 -10 Q0 -150 30 -260" fill="none" stroke="#7f5539" stroke-width="22" stroke-linecap="round"/>')
        for ang in (-60, -20, 20, 60, 100):
            o.append(f'<g transform="translate(30,-260) rotate({ang})"><ellipse cx="0" cy="-60" rx="26" ry="75" fill="#2a9d8f" stroke="#111" stroke-width="6"/></g>')
        o.append('</g>')
    return "".join(o) + "</g>"


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def big_num(x, y, k, txt, col="#ffd60a"):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><text y="0" {FONT} font-size="320" text-anchor="middle" '
            f'fill="{col}" stroke="#111" stroke-width="12">{txt}</text></g>')


def cross(x, y, k):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})" stroke="#e63946" stroke-width="34" stroke-linecap="round">'
            '<path d="M-120 -120 L120 120 M120 -120 L-120 120"/></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # globo girando; "Rusia" tachado, con "Francia" sale la bandera
    tr, tf = wt(W, "Rusia", D * 0.5), wt(W, "Francia", D * 0.8)
    out = globe(540, 1050, 320, t, spin=t)
    if t >= tr:
        out += card(300, 1520, ease((t - tr) / 0.3), "RUSIA", "#fff", "#111", 64, 330)
        out += cross(300, 1510, ease((t - tr - 0.25) / 0.3) * 0.8)
    if t >= tf:
        e = ease((t - tf) / 0.4)
        out += flag_fr(640, 1400 + 200 * (1 - e), 0.9 * e + 0.01, t)
    return out


def s1(t, a, W, D):  # gran "12" y relojes que van apareciendo, cada uno a una hora
    td = wt(W, "doce", D * 0.3)
    out = ""
    if t >= td:
        out += big_num(540, 900, ease((t - td) / 0.4), "12")
    for i in range(12):
        ti = td + 0.12 * i
        if t >= ti:
            cx = 140 + (i % 4) * 267
            cy = 1150 + (i // 4) * 240
            out += clock(cx, cy, ease((t - ti) / 0.3) * 0.85, t + i * 0.9, 0.6 + 0.1 * i)
    return out


def s2(t, a, W, D):  # globo con islas-marcador que aparecen por todo el planeta
    tu, tp = wt(W, "ultramar", D * 0.4), wt(W, "planeta", D * 0.8)
    out = globe(540, 1150, 360, t, spin=t * 0.4)
    pins = ((330, 900), (760, 980), (420, 1300), (850, 1250), (560, 1450), (250, 1150), (690, 820))
    for i, (px, py) in enumerate(pins):
        ti = tu + 0.15 * i
        if t >= ti:
            e = ease((t - ti) / 0.3)
            out += (f'<g transform="translate({px},{py - 30 * (1 - e):.0f}) scale({e:.2f})">'
                    '<path d="M0 0 C-40 -50 -40 -100 0 -100 C40 -100 40 -50 0 0Z" fill="#ef4135" stroke="#111" stroke-width="6"/>'
                    '<circle cy="-68" r="14" fill="#fff"/></g>')
    if t >= tp:
        out += card(540, 1680, ease((t - tp) / 0.3), "¡por todo el mundo!", "#ffd60a", "#111", 54, 600)
    return out


def s3(t, a, W, D):  # dos islas con reloj: Pacífico (izq) e Índico (der)
    tp, ti = wt(W, "Pacífico", D * 0.35), wt(W, "Índico", D * 0.8)
    out = ""
    if t >= tp * 0.6:
        e = ease((t - tp * 0.6) / 0.4)
        out += island(280, 1500, 0.9 * e + 0.01, t)
        out += clock(280, 950, e * 0.95, t, 1.2)
        out += card(280, 1700, e, "Pacífico", "#fff", "#023047", 50, 330)
    if t >= ti * 0.85:
        e = ease((t - ti * 0.85) / 0.4)
        out += island(800, 1500, 0.9 * e + 0.01, t + 1)
        out += clock(800, 950, e * 0.95, t + 5, 1.2, face="#ffe5ec")
        out += card(800, 1700, e, "Índico", "#fff", "#023047", 50, 330)
    if t >= ti:
        out += card(540, 1220, ease((t - ti) / 0.3), "¡14 horas de diferencia!", "#ffd60a", "#111", 46, 620)
    return out


def s4(t, a, W, D):  # Rusia nevada: gran "11" frente al "12"
    tg, to = wt(W, "grande", D * 0.4), wt(W, "once", D * 0.8)
    out = person(540, 1560, 0.8, skin="light", hair="short", haircol="#6c584c", shirt="#457b9d",
                 pants="#22223b", face="sad" if t >= to else "smile", mouth=a if a > 0.05 else None, cap="#e63946")
    if t >= tg:
        out += card(540, 760, ease((t - tg) / 0.3), "RUSIA", "#fff", "#e63946", 64, 330)
    if t >= to:
        e = ease((t - to) / 0.4)
        out += big_num(360, 1150, e, "11", "#a2d2ff")
        out += big_num(760, 1150, e * 0.9, "12", "#ffd60a")
        out += card(760, 1230, e, "FRANCIA", "#0055a4", "#fff", 44, 280)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 42, 80)
    out += clock(300, 880 + 30 * math.sin(t * 2), 0.9, t, 2.0)
    out += person(680, 1520 - abs(math.sin(t * 4)) * 70, 0.85, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#0055a4", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_space(), fn=s0, h="¿El país con más husos horarios?", sub="no es Rusia..."),
    dict(bg=bg_space("#3a0ca3", "#4361ee", 2), fn=s1, h="¡Francia: 12 husos!", sub="récord mundial"),
    dict(bg=bg_space("#023047", "#219ebc", 3), fn=s2, h="Territorios de ultramar", sub="repartidos por el planeta"),
    dict(bg=bg_sea(), fn=s3, h="Del Pacífico al Índico", sub="Polinesia Francesa y la Reunión"),
    dict(bg=bg_snow(), fn=s4, h="Rusia: solo 11", sub="aunque sea el país más grande"),
    dict(bg=bg_sea("#caf0f8", "#0077b6", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El país con MÁS HUSOS HORARIOS no es Rusia… ¡es FRANCIA!",
    thumb="¡12 HUSOS HORARIOS!",
    description="Francia tiene 12 husos horarios, más que ningún otro país del mundo, gracias a sus territorios de "
                "ultramar: de la Polinesia Francesa (Pacífico) a la isla de la Reunión (Índico), pasando por el "
                "Caribe o Nueva Caledonia. Rusia, el país más grande del mundo, tiene 11. ¿A que no lo sabías? "
                "#shorts #curiosidades #geografia #francia #husoshorarios #sabiasque #datoscuriosos",
    tags=["curiosidades", "geografía", "Francia", "husos horarios", "Rusia", "récords", "mapas",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Francia es el país con más husos horarios: 12 (13 si se cuenta su reclamación en la Antártida, Tierra Adelia)",
     "Guinness World Records ('Country with the most time zones'); timeanddate.com ('Which Country Has the Most Time Zones?') — consultadas el 14/12/2026",
     "verificado"),
    ("Los husos se deben a sus territorios de ultramar (Polinesia Francesa UTC-10/-9:30/-9, Guadalupe/Martinica UTC-4, Reunión UTC+4, Nueva Caledonia UTC+11, etc.); la Francia metropolitana usa solo uno",
     "timeanddate.com; Guinness World Records — 14/12/2026",
     "verificado"),
    ("Rusia, el país más grande del mundo, tiene 11 husos horarios (UTC+2 Kaliningrado a UTC+12 Kamchatka)",
     "timeanddate.com; Guinness World Records — 14/12/2026",
     "verificado (EE. UU. también llega a 11 contando territorios; no se menciona)"),
    ("Entre la Polinesia Francesa (UTC-10, Tahití) y la Reunión (UTC+4) hay 14 horas de diferencia",
     "timeanddate.com (husos de Papeete y Saint-Denis) — 14/12/2026",
     "verificado (cálculo directo; sin horario de verano en ninguno)"),
]
