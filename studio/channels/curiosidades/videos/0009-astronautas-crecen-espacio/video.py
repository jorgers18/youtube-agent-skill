"""CURIOSIDAD #9 — En el espacio los astronautas crecen hasta un 3 % (unos 5 cm): la columna se estira sin gravedad."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #9"

LINES = [
    "¡En el espacio, los astronautas crecen hasta cinco centímetros!",
    "En la Tierra, la gravedad aplasta un poco tu columna todo el día.",
    "Pero en órbita no hay peso, y los discos entre las vértebras se estiran.",
    "Así puedes ganar hasta un tres por ciento de altura, pero al volver, encoges otra vez.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_space(seed=1, top="#03045e", bottom="#000814", earth=True):
    """Espacio con estrellas y, opcionalmente, la Tierra abajo."""
    random.seed(seed)
    o = [f'<defs><linearGradient id="sp{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
         f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sp{seed})"/>']
    for _ in range(110):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1920)}" r="{random.choice([2, 2, 3, 4])}" '
                 f'fill="#fff" opacity="{random.uniform(.4, 1):.2f}"/>')
    if earth:
        o.append('<circle cx="540" cy="2500" r="900" fill="#0077b6"/>'
                 '<path d="M-100 1720 Q200 1640 380 1700 Q520 1760 700 1680 Q900 1620 1200 1700 L1200 1920 L-100 1920Z" fill="#2d6a4f" opacity=".85"/>'
                 '<circle cx="540" cy="2500" r="905" fill="none" stroke="#90e0ef" stroke-width="18" opacity=".6"/>')
    return "".join(o)


def bg_park(seed=2, sky="#bde0fe", grass="#80b918"):
    """Exterior en la Tierra: cielo, nubes y césped."""
    random.seed(seed)
    o = [f'<rect width="1080" height="1920" fill="{sky}"/>']
    for _ in range(5):
        x, y = random.randint(0, 1080), random.randint(150, 800)
        o.append(f'<g fill="#fff" opacity=".9"><ellipse cx="{x}" cy="{y}" rx="110" ry="45"/><ellipse cx="{x + 60}" cy="{y - 30}" rx="70" ry="45"/></g>')
    o.append(f'<rect y="1550" width="1080" height="370" fill="{grass}"/><rect y="1540" width="1080" height="20" fill="#55a630"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def astronaut(x, y, s=1.0, rot=0, wave=0.0, stretch=1.0):
    """Astronauta con traje blanco y casco; stretch alarga el torso (efecto 'crecer')."""
    a = 25 * math.sin(wave)
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<g transform="scale(1,{stretch:.3f})">'
            '<rect x="-90" y="-120" width="180" height="230" rx="60" fill="#f1f1f1" stroke="#333" stroke-width="8"/>'
            '<rect x="-50" y="-70" width="100" height="70" rx="12" fill="#adb5bd" stroke="#333" stroke-width="5"/>'
            '<circle cx="-25" cy="-35" r="10" fill="#e63946"/><circle cx="10" cy="-35" r="10" fill="#2a9d8f"/>'
            '<rect x="-80" y="100" width="65" height="150" rx="28" fill="#f1f1f1" stroke="#333" stroke-width="8"/>'
            '<rect x="15" y="100" width="65" height="150" rx="28" fill="#f1f1f1" stroke="#333" stroke-width="8"/>'
            '<rect x="-88" y="230" width="80" height="40" rx="16" fill="#6c757d"/><rect x="8" y="230" width="80" height="40" rx="16" fill="#6c757d"/>'
            '</g>'
            f'<g transform="translate(-90,{-90 * stretch:.0f}) rotate({40 + a:.0f})"><rect x="-30" y="0" width="56" height="150" rx="26" fill="#f1f1f1" stroke="#333" stroke-width="8"/></g>'
            f'<g transform="translate(90,{-90 * stretch:.0f}) rotate({-40 - a:.0f})"><rect x="-26" y="0" width="56" height="150" rx="26" fill="#f1f1f1" stroke="#333" stroke-width="8"/></g>'
            f'<g transform="translate(0,{-120 * stretch - 90:.0f})">'
            '<circle r="110" fill="#f1f1f1" stroke="#333" stroke-width="8"/>'
            '<ellipse cx="0" cy="5" rx="78" ry="64" fill="#1d3557"/>'
            '<ellipse cx="-28" cy="-18" rx="22" ry="12" fill="#a8dadc" opacity=".7"/></g>'
            '</g>')


def spine(x, y, gap=8, k=1.0, glow=0.0, n=9):
    """Columna: vértebras (beige) y discos (azules) cuyo grosor crece con gap."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">']
    h = 60
    total = n * h + (n - 1) * gap
    yy = -total / 2
    for i in range(n):
        o.append(f'<rect x="-75" y="{yy:.0f}" width="150" height="{h}" rx="18" fill="#f5ebe0" stroke="#7f5539" stroke-width="6"/>'
                 f'<rect x="70" y="{yy + 15:.0f}" width="45" height="28" rx="10" fill="#e3d5ca" stroke="#7f5539" stroke-width="4"/>')
        yy += h
        if i < n - 1:
            if glow > 0:
                o.append(f'<rect x="-82" y="{yy - 4:.0f}" width="164" height="{gap + 8:.0f}" rx="8" fill="#caf0f8" opacity="{.6 * glow:.2f}"/>')
            o.append(f'<rect x="-65" y="{yy:.0f}" width="130" height="{gap:.0f}" rx="6" fill="#4cc9f0" stroke="#0077b6" stroke-width="3"/>')
            yy += gap
    return "".join(o) + "</g>"


def ruler(x, y, k=1.0, mark=0.0):
    """Regla vertical con una marca roja que sube (mark en 0..1)."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         '<rect x="-45" y="-500" width="90" height="1000" rx="14" fill="#ffd60a" stroke="#6b4f00" stroke-width="8"/>']
    for i in range(21):
        w = 50 if i % 5 == 0 else 26
        o.append(f'<path d="M-45 {-500 + i * 50} h{w}" stroke="#6b4f00" stroke-width="6"/>')
    my = -200 - 160 * mark
    o.append(f'<path d="M-80 {my:.0f} h160" stroke="#e63946" stroke-width="14" stroke-linecap="round"/>')
    return "".join(o) + "</g>"


def arrows_down(x, y, t, k=1.0):
    """Flechas que bajan: la gravedad aprieta."""
    o = []
    for i, dx in enumerate((-140, 0, 140)):
        off = (t * 120 + i * 40) % 120
        o.append(f'<g transform="translate({x + dx},{y + off - 60}) scale({k:.2f})" opacity="{.9 - off / 200:.2f}">'
                 '<path d="M-22 -60 h44 v50 h30 L0 40 L-52 -10 h30Z" fill="#e63946" stroke="#111" stroke-width="5"/></g>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # astronauta flotando; con "crecen" se estira y sale "+5 cm"
    tc = wt(W, "crecen", D * 0.5)
    st = 1.0 if t < tc else 1.0 + 0.18 * ease((t - tc) / 0.6)
    out = astronaut(540, 1050 + 25 * math.sin(t * 2), 1.15, 8 * math.sin(t * 1.3), t * 3, st)
    if t >= tc:
        out += card(820, 1650, ease((t - tc) / 0.35), "+5 cm", "#ffd60a", "#111", 80, 300)
    return out


def s1(t, a, W, D):  # persona en la Tierra; flechas de gravedad; con "columna" aparece la columna apretada
    tg, tc = wt(W, "gravedad", D * 0.3), wt(W, "columna", D * 0.65)
    out = person(330, 1560, 0.85, skin="tan", hair="short", haircol="#3d2b1f", shirt="#ff7b00", pants="#22223b",
                 face="smile", mouth=a if a > 0.05 else None, hands=((-120, 40), (120, 40)))
    if t >= tg:
        out += arrows_down(330, 800, t, ease((t - tg) / 0.3))
    if t >= tc:
        out += spine(800, 1050, 4, ease((t - tc) / 0.35) * 0.9) + card(800, 1580, ease((t - tc) / 0.3), "aplastada", "#e63946", "#fff", 54, 360)
    return out


def s2(t, a, W, D):  # columna en el espacio: con "peso" sale 0 kg; con "estiran" los discos se hacen gruesos
    tp, te = wt(W, "peso", D * 0.3), wt(W, "estiran", D * 0.8)
    gap = 4 if t < te else 4 + 22 * ease((t - te) / 0.8)
    glow = 0 if t < te else 0.5 + 0.5 * math.sin(t * 6)
    out = spine(540, 1150, gap, 1.1, glow)
    if t >= tp:
        out += card(820, 1700, ease((t - tp) / 0.3), "0 kg", "#fff", "#111", 70, 240)
    if t >= te:
        out += card(400, 1700, ease((t - te) / 0.3), "discos estirados", "#4cc9f0", "#111", 46, 440)
    return out


def s3(t, a, W, D):  # regla: con "tres" sube la marca; con "volver" baja y aparece la Tierra
    tt, tv = wt(W, "tres", D * 0.35), wt(W, "volver", D * 0.7)
    m = 0.0 if t < tt else ease((t - tt) / 0.6)
    if t >= tv:
        m = 1 - ease((t - tv) / 0.8)
    out = ruler(240, 1250, 0.75, m)
    out += astronaut(680, 1200, 0.9, 0, t * 2, 1.0 + 0.18 * m)
    if t >= tt:
        out += card(680, 1600, ease((t - tt) / 0.3), "+3 %", "#ffd60a", "#111", 84, 260)
    if t >= tv:
        out += card(560, 1780, ease((t - tv) / 0.3), "¡y vuelves a encoger!", "#fff", "#e63946", 46, 540)
    return out


def s4(t, a, W, D):  # CTA
    out = confetti_fall(t, 29, 80)
    out += astronaut(190, 900 + 40 * math.sin(t * 2), 0.5, 15 * math.sin(t * 1.5), t * 4, 1.0)
    out += person(600, 1480 - abs(math.sin(t * 4)) * 70, 0.85, skin="light", hair="short", haircol="#6d4c41",
                  shirt="#4cc9f0", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_space(1), fn=s0, h="¡Crecen en el ESPACIO!", sub="hasta 5 centímetros"),
    dict(bg=bg_park(2), fn=s1, h="En la Tierra", sub="la gravedad te aprieta"),
    dict(bg=bg_space(3, "#240046", "#10002b", False), fn=s2, h="Sin gravedad", sub="la columna se estira"),
    dict(bg=bg_space(4, "#003049", "#000814"), fn=s3, h="Hasta un 3 % más alto", sub="pero no dura"),
    dict(bg=bg_park(5, "#ffcad4", "#57cc99"), fn=s4, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Los astronautas CRECEN en el espacio",
    thumb="¡+5 CM EN ÓRBITA!",
    description="Sin la gravedad que aplasta la columna, los discos entre las vértebras se relajan y se expanden, y los "
                "astronautas pueden ganar hasta un 3 % de altura (unos 5 cm en una persona de 1,80 m), según la NASA. "
                "Al volver a la Tierra, la gravedad los devuelve a su estatura. ¿A que no lo sabías? "
                "#shorts #curiosidades #espacio #astronautas #nasa #cuerpohumano #sabiasque",
    tags=["curiosidades", "astronautas", "espacio", "columna vertebral", "gravedad", "NASA", "cuerpo humano",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("En microgravedad los astronautas pueden crecer hasta un 3 % (unos 5 cm en una persona de 1,80 m)",
     "Space.com ('Strange But True: Astronauts Get Taller in Space', cita a científicos de la NASA); Scientific American (mismo artículo); Agencia Espacial Canadiense ('See why astronauts are taller in space')",
     "verificado 2026-12-11"),
    ("Se debe a que, sin la carga de la gravedad, la columna se descomprime y los discos intervertebrales se expanden",
     "Space.com; Agencia Espacial Canadiense; ESA Kids ('Growing in space')",
     "verificado 2026-12-11"),
    ("Al volver a la Tierra la estatura vuelve a la normal",
     "Space.com (vuelve a la normal en unos meses según el artículo); ESA Kids; Smithsonian Magazine (estudio de 6 astronautas, 2016)",
     "verificado 2026-12-11"),
]
