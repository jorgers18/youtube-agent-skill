"""DATO LOCO #24 — Los flamencos nacen grises: el rosa viene de los carotenoides de lo que comen.

Ganchos candidatos (CRECIMIENTO.md):
  1. "Los flamencos no son rosas. Se vuelven rosas."         (contradicción)  <- ELEGIDO
  2. "Un flamenco recién nacido es gris."                      (esto no debería existir)
  3. "¿Y si te digo que el flamenco es rosa por comer?"        (pregunta directa)
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
"""
import math, random
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #24"

LINES = [
    "Los flamencos no son rosas. Se vuelven rosas.",
    "Sus polluelos nacen grises o blancos, cubiertos de plumón.",
    "El color sale de lo que comen: algas y pequeños crustáceos llenos de carotenoides.",
    "Son de la misma familia de pigmentos que pone naranja a la zanahoria.",
    "Tardan unos tres años en ponerse rosas, y si cambian de dieta, se van quedando pálidos.",
    "¿De qué color serías tú por lo que comes? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_lagoon(c1, c2, seed=1, water="#48cae4", sun=False):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    if sun:
        o.append('<circle cx="840" cy="420" r="120" fill="#ffd166" opacity=".9"/>')
    o.append(f'<rect x="0" y="1500" width="1080" height="420" fill="{water}"/>')
    for _ in range(10):
        x, y = random.randint(0, 1000), random.randint(1540, 1880)
        o.append(f'<path d="M{x} {y} q30 -14 60 0 t60 0" stroke="#fff" stroke-width="6" fill="none" opacity=".5"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def mix(c1, c2, p):
    p = max(0.0, min(1.0, p))
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * p):02x}" for x, y in zip(a, b))


def flamingo(x, y, s, col="#ff70a6", t=0.0, flip=False, one_leg=True):
    """Flamenco de pie (y = nivel de los pies). col = color del plumaje."""
    sg = -1 if flip else 1
    dark = mix(col, "#000000", 0.25)
    neck = 30 * math.sin(t * 2)
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({sg * s:.2f},{s:.2f})" stroke="#111" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">']
    # patas
    o.append('<line x1="0" y1="-560" x2="0" y2="0" stroke="#e76f51" stroke-width="16"/>')
    if one_leg:
        o.append('<path d="M10 -560 L60 -430 L5 -380" fill="none" stroke="#e76f51" stroke-width="16"/>')
    else:
        o.append('<line x1="30" y1="-560" x2="40" y2="0" stroke="#e76f51" stroke-width="16"/>')
    o.append('<path d="M-40 0 L40 0" stroke="#e76f51" stroke-width="16"/>')
    # cuerpo
    o.append(f'<ellipse cx="0" cy="-640" rx="190" ry="120" fill="{col}"/>')
    o.append(f'<path d="M-60 -660 Q-180 -620 -230 -560 Q-120 -580 -40 -600 Z" fill="{dark}"/>')
    # cuello en S
    o.append(f'<path d="M140 -680 C{260 + neck:.0f} -800 {40 + neck:.0f} -900 {150 + neck:.0f} -1040" fill="none" stroke="#111" stroke-width="58"/>')
    o.append(f'<path d="M140 -680 C{260 + neck:.0f} -800 {40 + neck:.0f} -900 {150 + neck:.0f} -1040" fill="none" stroke="{col}" stroke-width="42"/>')
    # cabeza y pico
    hx, hy = 150 + neck, -1060
    o.append(f'<circle cx="{hx:.0f}" cy="{hy}" r="55" fill="{col}"/>')
    o.append(f'<path d="M{hx + 40:.0f} {hy - 20} L{hx + 140:.0f} {hy + 10} L{hx + 120:.0f} {hy + 70} L{hx + 40:.0f} {hy + 25} Z" fill="#fff"/>')
    o.append(f'<path d="M{hx + 100:.0f} {hy} L{hx + 140:.0f} {hy + 10} L{hx + 120:.0f} {hy + 70} L{hx + 95:.0f} {hy + 45} Z" fill="#111"/>')
    o.append(f'<circle cx="{hx + 10:.0f}" cy="{hy - 12}" r="10" fill="#111" stroke="none"/>')
    o.append('</g>')
    return "".join(o)


def chick(x, y, s, t=0.0):
    """Polluelo de flamenco: bola gris de plumón, pico recto."""
    b = 8 * abs(math.sin(t * 5))
    return (f'<g transform="translate({x:.0f},{y - b:.0f}) scale({s:.2f})" stroke="#111" stroke-width="8">'
            '<line x1="-30" y1="-60" x2="-35" y2="0" stroke="#6c757d" stroke-width="14"/><line x1="30" y1="-60" x2="35" y2="0" stroke="#6c757d" stroke-width="14"/>'
            '<ellipse cx="0" cy="-150" rx="120" ry="100" fill="#ced4da"/>'
            '<circle cx="70" cy="-270" r="70" fill="#dee2e6"/>'
            '<path d="M130 -280 L200 -265 L130 -245 Z" fill="#495057"/>'
            '<circle cx="85" cy="-285" r="10" fill="#111" stroke="none"/>'
            '<path d="M-90 -200 q-20 -30 0 -40 M-60 -230 q-10 -30 10 -36" fill="none" stroke="#adb5bd" stroke-width="8"/></g>')


def egg_shell(x, y, s):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" stroke="#111" stroke-width="8">'
            '<path d="M-110 0 Q-120 -80 -90 -110 L-60 -80 L-30 -120 L0 -85 L30 -120 L60 -80 L90 -110 Q120 -80 110 0 Q0 60 -110 0 Z" fill="#fff"/></g>')


def shrimp(x, y, s, t=0.0, i=0):
    w = 10 * math.sin(t * 6 + i)
    return (f'<g transform="translate({x:.0f},{y + w:.0f}) scale({s:.2f}) rotate({15 * math.sin(t * 3 + i):.0f})" stroke="#111" stroke-width="6" stroke-linecap="round">'
            '<path d="M-60 0 Q-40 -60 30 -50 Q80 -40 70 10 Q60 40 20 30 Q-20 20 -40 40 Z" fill="#ff7b54"/>'
            '<path d="M-10 -55 L0 30 M20 -50 L25 30 M45 -40 L45 25" stroke-width="4"/>'
            '<path d="M70 -20 q40 -40 70 -30 M65 -10 q50 -20 80 0" fill="none" stroke-width="4"/>'
            '<circle cx="55" cy="-15" r="6" fill="#111"/></g>')


def alga(x, y, s, t=0.0):
    sw = 20 * math.sin(t * 2 + x)
    return (f'<path d="M{x} {y} q{sw:.0f} -{60 * s:.0f} 0 -{120 * s:.0f} t0 -{120 * s:.0f}" fill="none" stroke="#2a9d8f" '
            f'stroke-width="{18 * s:.0f}" stroke-linecap="round"/>')


def carrot(x, y, k, t=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({8 * math.sin(t * 2):.1f})" stroke="#111" stroke-width="10" stroke-linejoin="round">'
            '<path d="M-20 -220 Q-60 -300 -40 -360 M0 -220 Q0 -320 10 -380 M20 -220 Q60 -300 70 -350" stroke="#2d6a4f" stroke-width="28" fill="none" stroke-linecap="round"/>'
            '<path d="M-110 -230 Q0 -270 110 -230 Q60 100 0 320 Q-60 100 -110 -230 Z" fill="#f77f00"/>'
            '<path d="M-60 -120 h40 M30 -40 h40 M-40 60 h35" stroke-width="8"/></g>')


def molecule(x, y, k, t, col="#f77f00"):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({10 * math.sin(t):.1f})" stroke="#111" stroke-width="8">']
    pts = [(-300 + i * 75, -30 if i % 2 else 30) for i in range(9)]
    o.append('<polyline points="' + " ".join(f"{px},{py}" for px, py in pts) + '" fill="none" stroke-width="12"/>')
    for i, (px, py) in enumerate(pts):
        o.append(f'<circle cx="{px}" cy="{py}" r="{22 + 4 * math.sin(t * 4 + i):.0f}" fill="{col}"/>')
    o.append('</g>')
    return "".join(o)


def calendar(x, y, k, n):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">'
            '<rect x="-140" y="-150" width="280" height="300" rx="24" fill="#fff"/><rect x="-140" y="-150" width="280" height="80" rx="24" fill="#d62828"/>'
            f'<text y="80" {FONT} font-size="140" text-anchor="middle" fill="#111" stroke="none">{n}</text>'
            f'<text y="-92" {FONT} font-size="42" text-anchor="middle" fill="#fff" stroke="none">AÑOS</text></g>')


# ---------------------------------------------------------------- escenas
GREY, PINK = "#ced4da", "#ff70a6"


def s0(t, a, W, D):  # gancho: flamenco que pasa de gris a rosa
    tv = wt(W, "vuelven", D * 0.6)
    p = ease((t - tv) / 0.8) if t >= tv else 0
    out = flamingo(470, 1700, 0.75, mix(GREY, PINK, p), t)
    if t < tv:
        out += card(540, 1780, ease(t / 0.3), "NO SON ROSAS", "#fff", "#111", 70, 600)
    else:
        out += card(540, 1780, ease((t - tv) / 0.3), "¡SE VUELVEN ROSAS!", PINK, "#111", 56, 720)
    return out


def s1(t, a, W, D):  # polluelos grises
    tg = wt(W, "grises", D * 0.4)
    out = egg_shell(300, 1560, 0.9) + chick(560, 1560, 1.2, t)
    out += flamingo(880, 1620, 0.7, PINK, t, flip=True)
    if t >= tg:
        out += card(540, 720, ease((t - tg) / 0.3), "NACEN GRISES", GREY, "#111", 66, 600)
    return out


def s2(t, a, W, D):  # lo que comen: algas y crustáceos con carotenoides
    ta, tc = wt(W, "algas", D * 0.35), wt(W, "carotenoides", D * 0.85)
    out = ""
    for i in range(6):
        out += alga(110 + i * 170, 1880, 1.3, t)
    for i, (px, py) in enumerate(((260, 1200), (620, 1080), (820, 1340), (420, 1420), (700, 1560))):
        out += shrimp(px, py, 1.3, t, i)
    out += card(540, 700, ease(t / 0.3), "ES POR LO QUE COMEN", "#fff", "#111", 52, 780)
    if t >= ta:
        out += card(540, 860, ease((t - ta) / 0.3), "ALGAS + GAMBITAS", "#2a9d8f", "#fff", 50, 640)
    if t >= tc:
        out += card(540, 1780, ease((t - tc) / 0.3), "CAROTENOIDES", "#f77f00", "#fff", 62, 600)
    return out


def s3(t, a, W, D):  # mismo tipo de pigmento que la zanahoria
    tz = wt(W, "zanahoria", D * 0.8)
    out = molecule(540, 820, 1.0, t)
    out += card(540, 1060, ease(t / 0.3), "PIGMENTO", "#fff", "#f77f00", 60, 460)
    if t >= tz:
        k = ease((t - tz) / 0.3)
        out += carrot(340, 1480, k, t) + flamingo(800, 1840, 0.55, PINK, t)
        out += f'<text x="560" y="1500" {FONT} font-size="120" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" opacity="{k:.2f}">=</text>'
    return out


def s4(t, a, W, D):  # 3 años; si cambian de dieta, palidecen
    tt, tp = wt(W, "tres", D * 0.25), wt(W, "pálidos", D * 0.85)
    grow = ease(min(1, t / max(0.5, D * 0.55)))
    fade = ease((t - (tp - 0.6)) / 0.9) if t >= tp - 0.6 else 0
    col = mix(mix(GREY, PINK, grow), "#f8f9fa", fade)
    out = flamingo(380, 1660, 0.85, col, t)
    if t >= tt:
        out += calendar(820, 980, ease((t - tt) / 0.3), "3")
    if t >= tp:
        out += card(540, 1790, ease((t - tp) / 0.3), "SIN ESA DIETA: PÁLIDOS", "#fff", "#111", 48, 820)
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelve el flamenco gris -> rosa)
    p = 0.5 + 0.5 * math.sin(t * 2)
    out = confetti_fall(t, 24, 40) + flamingo(470, 1720, 0.8, mix(GREY, PINK, p), t)
    out += card(540, 720, ease(t / 0.4), "¿DE QUÉ COLOR SERÍAS TÚ?", "#fff", "#111", 50, 900)
    return out


SCENES = [
    dict(bg=bg_lagoon("#90e0ef", "#caf0f8", 1, sun=True), fn=s0, big="#24", h="¿Rosas?", sub="no de nacimiento"),
    dict(bg=bg_lagoon("#ffe5ec", "#fff1e6", 2, water="#a8dadc"), fn=s1, h="Recién nacidos", sub="grises y peludos"),
    dict(bg=bg_lagoon("#023e8a", "#0077b6", 3, water="#03045e"), fn=s2, h="El secreto", sub="está en el plato"),
    dict(bg=bg_lagoon("#ffb703", "#fb8500", 4, water="#e76f51"), fn=s3, h="Como la zanahoria", sub="mismo tipo de color"),
    dict(bg=bg_lagoon("#cdb4db", "#ffc8dd", 5, water="#bde0fe"), fn=s4, h="Tres años", sub="para ponerse rosas"),
    dict(bg=bg_lagoon("#90e0ef", "#caf0f8", 6, sun=True), fn=s5, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="Flamencos: por qué son ROSAS (y no nacen así)",
    thumb="DATO LOCO #24: ¡NACEN GRISES!",
    description="Flamencos rosas: nacen grises o blancos y el rosa lo sacan de su comida, algas y pequeños crustáceos "
                "con carotenoides (la misma familia de pigmentos que la zanahoria). Tardan unos tres años en tener el "
                "color adulto y, sin esa dieta, palidecen. ¿De qué color serías tú por lo que comes? "
                "#shorts #flamencos #animales #curiosidades #datoscuriosos",
    tags=["flamencos", "por qué los flamencos son rosas", "animales", "curiosidades de animales", "carotenoides",
          "aves", "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Qué otro animal crees que cambia de color por lo que come? 🦩 El primero que acierte se lleva un corazón. "
           "Mañana, Dato loco #25. ¡Sígueme para no perdértelo!",
    related="Dato loco #17: Los renos tienen los ojos azules solo en invierno (0017-renos-ojos-azules)",
)

facts = [
    ("Los polluelos de flamenco nacen con plumón gris o blanquecino, no rosa",
     "Smithsonian Magazine ('For Some Species, You Really Are What You Eat'); Live Science ('Why Are Flamingos Pink?'); "
     "BBC Discover Wildlife ('Why are flamingos pink?') — consultadas el 22/12/2026",
     "verificado"),
    ("El rosa procede de carotenoides de la dieta (algas, artemias y otros pequeños crustáceos); las aves no pueden fabricarlos",
     "Live Science; Smithsonian Magazine; Discover Wildlife — 22/12/2026",
     "verificado"),
    ("Los carotenoides son la familia de pigmentos que da color naranja a la zanahoria (betacaroteno)",
     "Discover Wildlife; Live Science — 22/12/2026",
     "verificado (los flamencos usan sobre todo cantaxantina y otros carotenoides, de ahí 'misma familia')"),
    ("Tardan unos 2-3 años en alcanzar el color adulto; sin carotenoides en la dieta se vuelven pálidos/blanquecinos "
     "(en zoos se añaden a la comida)",
     "Live Science; Smithsonian Magazine; WorldAtlas — 22/12/2026",
     "verificado (el vídeo dice 'unos tres años')"),
]
