"""MENSAJE DE MAÑANA · CAPÍTULO 3 — "El faro".

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lucía se lo cuenta a Dani y
los dos entran con la llave en el faro de Punta Gris, apagado desde hace diez años. Dentro hay decenas de móviles
viejos, todos parados en las 3:03. Cliffhanger: uno empieza a sonar y en la pantalla sale el número de Lucía. Sin
violencia: solo misterio.

Continuity: Lucía, rain, fonts and colours come from the chapter 1 video.py; the photo, key and lighthouse from the
chapter 2 video.py (same designs, imported by path). New here: Dani, flashlights, the lighthouse door, old phones and
the lighthouse interior.
"""
import importlib.util
import math
import os
import random
from art import person
from core import ease, wt

_here = os.path.dirname(os.path.abspath(__file__))


def _load(folder, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_here, "..", folder, "video.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


c1 = _load("0001-mensaje-de-manana-cap1", "mdm_cap1")
c2 = _load("0002-mensaje-de-manana-cap2", "mdm_cap2")
lucia, rain = c1.lucia, c1.rain
PINK, VIOLET, CYAN, RED, GOLD, FONT = c1.PINK, c1.VIOLET, c1.CYAN, c1.RED, c1.GOLD, c1.FONT
photo, key, lighthouse = c2.photo, c2.key, c2.lighthouse

TAG = "CAPÍTULO 3"

LINES = [
    "En el capítulo anterior, Lucía encontró una llave antigua y una foto suya de niña... de la mano de un niño desconocido.",
    "Esa noche se lo contó a Dani, su mejor amigo. Él lo tuvo claro: había que ir al faro de Punta Gris.",
    "El faro llevaba diez años apagado. Aun así, la llave encajó a la primera.",
    "Dentro, a la luz de las linternas, había decenas de móviles viejos cubiertos de polvo.",
    "Dani encendió uno. Luego otro. Todos marcaban la misma hora: las tres y tres.",
    "Entonces, en el silencio, uno empezó a sonar. En la pantalla aparecía un número... el de Lucía.",
    "Continuará... ¡Sígueme para no perderte el capítulo cuatro!",
]

GREEN = "#52b788"
DANI = dict(skin="tan", hair="curly", haircol="#2b1d14", shirt=GREEN, pants="#1d3557", shoes="#111")


# ---------------------------------------------------------------- characters & props (new in this chapter)
def dani(x, y, s=1.0, **kw):
    """Dani: Lucía's best friend. Curly hair, glasses, green hoodie (series look, reuse in later chapters)."""
    kw = {**DANI, **kw}
    tr = f'translate({x},{y}) rotate({kw.get("tilt", 0)}) scale({-s if kw.get("flip") else s},{s})'
    specs = (f'<g transform="{tr}" fill="#fff" fill-opacity=".12" stroke="#111" stroke-width="9">'
             '<rect x="-84" y="-122" width="70" height="48" rx="12"/><rect x="14" y="-122" width="70" height="48" rx="12"/>'
             '<path d="M-14 -102 Q0 -112 14 -102" fill="none"/></g>')
    return person(x, y, s, **kw) + specs


def flashlight(x, y, s=1.0, ang=0, on=True, flick=1.0):
    """Small torch held at (x, y); the beam points along `ang` degrees (0 = right)."""
    o = [f'<g transform="translate({x},{y}) rotate({ang}) scale({s})">']
    if on:
        o.append(f'<path d="M40 -18 L900 -230 L900 230 L40 18 Z" fill="#fff3b0" opacity="{0.16 * flick:.2f}"/>'
                 f'<path d="M40 -12 L700 -110 L700 110 L40 12 Z" fill="#fff3b0" opacity="{0.14 * flick:.2f}"/>')
    o.append('<rect x="-50" y="-16" width="80" height="32" rx="8" fill="#333"/>'
             f'<rect x="28" y="-22" width="18" height="44" rx="4" fill="{"#fff3b0" if on else "#555"}"/>'
             '</g>')
    return "".join(o)


def old_phone(x, y, s=1.0, lit=False, ring=0.0, t=0.0, caller=False, dust=True, rot=0):
    """Old keypad mobile (no brand). lit: screen on showing 3:03. caller: incoming call from "Yo". ring 0..1 shakes it."""
    dx = math.sin(t * 60) * 8 * ring
    o = [f'<g transform="translate({x + dx:.1f},{y}) rotate({rot}) scale({s})">']
    if lit:
        o.append(f'<ellipse cx="0" cy="-40" rx="150" ry="170" fill="{RED if caller else CYAN}" opacity="{0.25 if caller else 0.15}"/>')
    if ring > 0.05:
        for sd in (-1, 1):
            o.append(f'<path d="M{sd * 85} -90 q{sd * 20} 35 0 70 M{sd * 110} -115 q{sd * 30} 60 0 120" stroke="#fff" '
                     f'stroke-width="8" fill="none" stroke-linecap="round" opacity="{ring:.2f}"/>')
    o.append('<rect x="-62" y="-150" width="124" height="290" rx="22" fill="#2b2d42" stroke="#111" stroke-width="5"/>'
             f'<rect x="-46" y="-126" width="92" height="96" rx="6" fill="{("#0d1b2a" if not caller else "#3a0d14") if lit else "#4a4e69"}"/>')
    if lit and not caller:
        o.append(f'<text x="0" y="-66" {FONT} font-size="32" fill="{CYAN}" text-anchor="middle">3:03</text>')
    if lit and caller:
        o.append(f'<text x="0" y="-92" {FONT} font-size="17" fill="#fff" text-anchor="middle">LLAMADA</text>'
                 f'<text x="0" y="-52" {FONT} font-size="36" fill="{PINK}" text-anchor="middle">Yo</text>')
    for r in range(4):
        for c in range(3):
            o.append(f'<rect x="{-40 + c * 30}" y="{-10 + r * 32}" width="22" height="20" rx="5" fill="#8d99ae"/>')
    if dust:
        o.append('<rect x="-62" y="-150" width="124" height="290" rx="22" fill="#c9b79c" opacity=".22"/>')
    o.append('</g>')
    return "".join(o)


def big_caller(x, y, s=1.0, ring=0.0, t=0.0):
    """Close-up of the ringing phone: incoming call from "Yo" with a masked number."""
    dx = math.sin(t * 60) * 10 * ring
    o = [f'<g transform="translate({x + dx:.1f},{y}) scale({s})">',
         f'<ellipse cx="0" cy="-30" rx="330" ry="380" fill="{RED}" opacity=".14"/>']
    for sd in (-1, 1):
        o.append(f'<path d="M{sd * 200} -170 q{sd * 35} 70 0 140 M{sd * 245} -210 q{sd * 50} 110 0 220" stroke="#fff" '
                 f'stroke-width="12" fill="none" stroke-linecap="round" opacity="{ring:.2f}"/>')
    o.append('<rect x="-150" y="-340" width="300" height="640" rx="44" fill="#2b2d42" stroke="#111" stroke-width="8"/>'
             '<rect x="-115" y="-290" width="230" height="230" rx="12" fill="#3a0d14"/>'
             f'<text x="0" y="-240" {FONT} font-size="26" fill="#fff" text-anchor="middle">LLAMADA</text>'
             f'<circle cx="0" cy="-170" r="40" fill="{PINK}"/><text x="0" y="-158" {FONT} font-size="30" fill="#fff" text-anchor="middle">YO</text>'
             f'<text x="0" y="-90" {FONT} font-size="30" fill="#fff" text-anchor="middle">6•• ••• •••</text>')
    for r in range(4):
        for c in range(3):
            o.append(f'<rect x="{-90 + c * 66}" y="{-20 + r * 70}" width="48" height="44" rx="10" fill="#8d99ae"/>')
    o.append('<rect x="-90" y="-20" width="48" height="44" rx="10" fill="#2a9d8f"/>'
             '<rect x="42" y="-20" width="48" height="44" rx="10" fill="#e63946"/></g>')
    return "".join(o)


def door(x, y, s=1.0, open_=0.0, key_turn=0.0):
    """Arched iron door at the lighthouse base; open_ 0..1 swings it, letting a blue glow out."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<path d="M-200 0 V-420 Q0 -560 200 -420 V0 Z" fill="#05050f"/>']
    if open_ > 0:
        o.append(f'<path d="M-200 0 V-420 Q0 -560 200 -420 V0 Z" fill="{CYAN}" opacity="{0.25 * open_:.2f}"/>')
    w = 400 * (1 - 0.8 * ease(open_))
    o.append(f'<g transform="translate(-200,0) scale({w / 400:.3f},1)">'
             '<path d="M0 0 V-420 Q200 -560 400 -420 V0 Z" fill="#3d2b1f" stroke="#1a120b" stroke-width="10"/>'
             '<rect x="40" y="-380" width="320" height="16" fill="#1a120b"/><rect x="40" y="-120" width="320" height="16" fill="#1a120b"/>'
             '<circle cx="330" cy="-240" r="26" fill="#6c584c" stroke="#1a120b" stroke-width="6"/>'
             '<rect x="322" y="-232" width="16" height="34" rx="4" fill="#111"/>'
             '</g>')
    o.append('</g>')
    return "".join(o)


def dust_motes(t, seed=7, n=40):
    random.seed(seed)
    o = []
    for _ in range(n):
        x0, y0, sp = random.randint(0, 1080), random.randint(300, 1800), random.uniform(10, 30)
        y = (y0 - t * sp) % 1600 + 250
        o.append(f'<circle cx="{x0 + 15 * math.sin(t + y0):.0f}" cy="{y:.0f}" r="{random.choice((3, 4, 5))}" fill="#fff3b0" opacity=".25"/>')
    return "".join(o)


# ---------------------------------------------------------------- new backgrounds
def bg_promenade():
    """Punta Gris seafront at night: railing, street lamp, the dark lighthouse far away on the cape."""
    random.seed(33)
    o = ['<defs><linearGradient id="pm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0f2e"/>'
         '<stop offset=".55" stop-color="#1b1b4b"/><stop offset="1" stop-color="#0a0a1f"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#pm)"/>']
    for _ in range(35):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 700)}" r="2" fill="#fff" opacity=".55"/>')
    o.append('<rect x="0" y="900" width="1080" height="380" fill="#0f2a4a"/>')
    for k in range(5):
        y = 940 + k * 65
        o.append(f'<path d="M0 {y} Q270 {y - 15} 540 {y} T1080 {y}" stroke="#4cc9f0" stroke-width="3" fill="none" opacity=".15"/>')
    o.append('<path d="M700 905 L760 820 L900 800 L1080 830 L1080 905 Z" fill="#14112b"/>')
    o.append(lighthouse(860, 815, 0.35))
    o.append('<rect x="0" y="1280" width="1080" height="640" fill="#2a2438"/>'
             '<rect x="0" y="1270" width="1080" height="16" fill="#555"/>')
    for k in range(12):
        o.append(f'<rect x="{k * 95 + 20}" y="1180" width="10" height="95" fill="#555"/>')
    o.append('<rect x="0" y="1180" width="1080" height="12" fill="#666"/>'
             '<rect x="120" y="600" width="16" height="680" fill="#333"/><rect x="100" y="590" width="80" height="30" rx="8" fill="#333"/>'
             f'<circle cx="160" cy="640" r="160" fill="{GOLD}" opacity=".09"/><circle cx="160" cy="628" r="20" fill="{GOLD}"/>')
    return "".join(o)


def bg_lighthouse_base():
    """Stone wall at the foot of the lighthouse, sea mist and wet rocks."""
    random.seed(41)
    o = ['<defs><linearGradient id="lb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e1b3a"/>'
         '<stop offset="1" stop-color="#0c0a1a"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#lb)"/>',
         '<path d="M90 0 L990 0 L1040 1920 L40 1920 Z" fill="#e9e4dc" opacity=".12"/>']
    for r in range(16):
        off = 60 if r % 2 else 0
        for c in range(7):
            o.append(f'<rect x="{c * 170 - off + 40}" y="{r * 110 + 40}" width="160" height="100" rx="10" fill="#3a3550" opacity=".55"/>')
    o.append('<rect x="0" y="1650" width="1080" height="270" fill="#0b132b"/>')
    for _ in range(14):
        cx = random.randint(0, 1080)
        o.append(f'<ellipse cx="{cx}" cy="{random.randint(1660, 1900)}" rx="{random.randint(40, 110)}" ry="35" fill="#1c2541"/>')
    o.append('<ellipse cx="540" cy="1650" rx="700" ry="80" fill="#fff" opacity=".05"/>')
    return "".join(o)


def bg_lighthouse_inside(seed=5):
    """Inside the lighthouse: curved stone wall, spiral stair, wooden shelves."""
    random.seed(seed)
    o = ['<defs><radialGradient id="li" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#2b2340"/>'
         '<stop offset="1" stop-color="#07060d"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#li)"/>']
    for r in range(18):
        off = 50 if r % 2 else 0
        for c in range(8):
            o.append(f'<rect x="{c * 150 - off}" y="{r * 105}" width="140" height="95" rx="8" fill="#3d3456" opacity=".35"/>')
    for k in range(9):  # spiral stair going up
        y = 900 - k * 95
        x = 540 + 380 * math.sin(k * 0.8)
        o.append(f'<rect x="{x - 90:.0f}" y="{y}" width="180" height="26" rx="6" fill="#4a3b2a" opacity="{0.8 - k * 0.07:.2f}"/>')
    for y in (1060, 1320, 1580):  # shelves
        o.append(f'<rect x="60" y="{y}" width="960" height="24" rx="6" fill="#5a3e1b"/>'
                 f'<rect x="60" y="{y + 24}" width="960" height="10" fill="#000" opacity=".3"/>')
    o.append('<rect x="0" y="1760" width="1080" height="160" fill="#120f1c"/>')
    return "".join(o)


def bg_silence():
    """Pitch dark room, only a faint red halo (for the call)."""
    o = ['<defs><radialGradient id="sl" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#3b0a1a"/>'
         '<stop offset=".7" stop-color="#0d0208"/><stop offset="1" stop-color="#000"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#sl)"/>']
    for k in range(8):
        o.append(f'<circle cx="540" cy="1050" r="{260 + k * 110}" fill="none" stroke="{RED}" stroke-width="3" opacity="{0.16 - k * 0.018:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- scenes
SHELF_PHONES = [(140 + c * 115, y - 135, (c * 7 + i * 3) % 5 - 2) for i, y in enumerate((1060, 1320, 1580)) for c in range(8)]


def s0(t, a, W, D):  # recap: the photo from chapter 2 (boy revealed) and the key
    k = ease(t / 0.6)
    glow = 0.6 + 0.4 * math.sin(t * 6)
    return (photo(560, 1100, 1.0 + 0.05 * k, dev=1.0, unfold=1.0, rot=-3, reveal_glow=glow)
            + key(540, 1650, 0.55, rot=-10, glint=max(0, 1 - abs(t - 1.0) / 0.4)))


def s1(t, a, W, D):  # seafront at night: Lucía tells Dani; he points to the lighthouse on "faro"
    tf = wt(W, "faro", D * 0.7)
    point = ease((t - tf) / 0.4) if t >= tf else 0
    rh = (int(150 + 70 * point), int(170 - 260 * point))
    o = [lucia(330, 1500, 0.7, face="sad" if t < tf else "shock", hands=((-140, 160), (170, 40)))]
    o.append(dani(720, 1500, 0.7, face="smile" if t < tf else "joy", flip=True, hands=((-150, 190), rh)))
    if point:
        o.append(f'<circle cx="860" cy="760" r="{60 + 15 * math.sin(t * 6):.0f}" fill="none" stroke="{GOLD}" stroke-width="8" opacity="{0.8 * point:.2f}"/>')
    return "".join(o)


def s2(t, a, W, D):  # the iron door; the key goes in on "llave" and turns, the door opens on "primera"
    tl, tp = wt(W, "llave", D * 0.55), wt(W, "primera", D * 0.8)
    ins = ease((t - tl) / 0.5) if t >= tl else 0
    turn = ease((t - tl - 0.5) / 0.4) if t >= tl + 0.5 else 0
    op = ease((t - tp) / 0.8) if t >= tp else 0
    o = [door(540, 1650, 1.6, open_=op)]
    if op < 0.3:
        o.append(key(540 + 270 + 120 * (1 - ins), 1270, 0.45, rot=180 + 90 * turn))
    o.append(rain(t, 12, 40, 0.25))
    o.append(flashlight(180, 1700, 1.3, ang=-50, flick=0.8 + 0.2 * math.sin(t * 13)))
    return "".join(o)


def s3(t, a, W, D):  # inside: torch beams sweep the shelves full of dusty old phones
    tm = wt(W, "móviles", D * 0.6)
    sweep = math.sin(t * 1.3)
    o = []
    for i, (x, y, r) in enumerate(SHELF_PHONES):
        show = max(0.35, ease((t - tm - i * 0.03) / 0.3)) if t >= tm else 0.35
        if show:
            o.append(f'<g opacity="{show:.2f}">{old_phone(x, y, 0.62, rot=r)}</g>')
    o.append(dust_motes(t))
    o.append(flashlight(260, 1840, 1.2, ang=-70 + 18 * sweep))
    o.append(flashlight(820, 1840, 1.2, ang=-110 - 15 * sweep))
    return "".join(o)


def s4(t, a, W, D):  # Dani switches them on: one, another... all show 3:03; Lucía watches
    tu, to, tt = wt(W, "uno", D * 0.15), wt(W, "otro", D * 0.35), wt(W, "tres", D * 0.75)
    o = []
    for i, (x, y, r) in enumerate(SHELF_PHONES[8:]):
        if i == 3:
            lit = t >= tu
        elif i == 12:
            lit = t >= to
        else:
            lit = t >= tt + (i % 7) * 0.08
        o.append(old_phone(x, y - 200, 0.62, lit=lit, rot=r))
    o.append(dani(760, 1640, 0.5, face="smile" if t < tt else "shock", flip=True, hands=((-120, 160), (180, -60))))
    o.append(lucia(300, 1640, 0.5, face="smile" if t < tt else "shock", hands=((-140, 160), (150, 60))))
    if t >= tt:
        k = ease((t - tt) / 0.4)
        o.append(f'<g transform="translate(540,640) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
                 f'<text x="0" y="0" {FONT} font-size="150" fill="{CYAN}" stroke="#111" stroke-width="10" paint-order="stroke" text-anchor="middle">3:03</text></g>')
    return "".join(o)


def s5(t, a, W, D):  # silence... one rings: incoming call from "Yo" (Lucía's number); red pulse on "Lucía"
    ts, tl = wt(W, "sonar", D * 0.35), wt(W, "Lucía", D * 0.85)
    ring = (0.6 + 0.4 * math.sin(t * 8)) if t >= ts else 0
    zoom = ease((t - ts) / 0.8) if t >= ts else 0
    o = [lucia(230, 1700, 0.42, face="shock" if t >= ts else "sad", hands=((-140, 120), (150, 20))),
         dani(850, 1700, 0.42, face="shock" if t >= ts else "smile", flip=True, hands=((-130, 140), (170, 30)))]
    o.append(big_caller(540, 1030, 0.75 + 0.35 * zoom, ring=ring, t=t) if t >= ts else old_phone(540, 1100, 1.4, lit=True))
    if t >= tl:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.35 - (t - tl) * 0.8):.2f}"/>')
    return "".join(o)


def s6(t, a, W, D):  # CTA: the dark lighthouse; one small window glows red, ringing
    k = ease(t / 0.5)
    pulse = 0.5 + 0.5 * math.sin(t * 8)
    txt = (f'<g transform="translate(540,1730) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
           f'<text x="0" y="0" {FONT} font-size="96" fill="{PINK}" stroke="#111" stroke-width="8" paint-order="stroke" text-anchor="middle">CONTINUARÁ...</text></g>')
    win = (f'<circle cx="760" cy="1000" r="{40 + 20 * pulse:.0f}" fill="{RED}" opacity="{0.25 + 0.3 * pulse:.2f}"/>'
           f'<rect x="748" y="985" width="24" height="34" rx="6" fill="{RED}"/>')
    return lighthouse(760, 1150, 1.0) + win + rain(t, 9, 90, 0.4) + txt


SCENES = [
    dict(bg=c2.bg_photo_red(), fn=s0, h="En el capítulo anterior...", sub="¿Quién es ese niño?"),
    dict(bg=bg_promenade(), fn=s1, h="Lucía y Dani", sub="Rumbo al faro de Punta Gris"),
    dict(bg=bg_lighthouse_base(), fn=s2, h="Diez años apagado", sub="...y la llave encaja"),
    dict(bg=bg_lighthouse_inside(), fn=s3, h="Decenas de móviles"),
    dict(bg=bg_lighthouse_inside(seed=9), fn=s4, h="Todos a la misma hora"),
    dict(bg=bg_silence(), fn=s5, h="Uno empieza a sonar...", sub="Llamada de: YO"),
    dict(bg=c2.bg_cliff_night(), fn=s6, h="Mensaje de mañana", sub="Capítulo 4, muy pronto"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 3: La llamada desde el faro",
    thumb="ME LLAMA... MI NÚMERO",
    description="Con la llave del sobre, Lucía y su mejor amigo Dani entran en el faro de Punta Gris, apagado desde hace "
                "diez años. Dentro hay decenas de móviles viejos, todos parados a la misma hora… y uno empieza a sonar "
                "con el número de Lucía. Capítulo 3 de «Mensaje de mañana», una historia original de misterio por "
                "entregas. ¿Quién crees que llama? Te leo en comentarios. "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 3", "mensaje de mañana",
          "faro", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
