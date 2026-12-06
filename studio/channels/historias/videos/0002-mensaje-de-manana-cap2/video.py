"""MENSAJE DE MAÑANA · CAPÍTULO 2 — "El sobre".

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lo que "está dentro" es un
sobre empapado que huele a mar: una llave antigua y una foto doblada de Lucía de niña ante un faro que no recuerda.
Al desdoblarla, de su mano va un niño al que no ha visto nunca (Marcos; aún no se dice su nombre). Sin violencia.

Continuity: Lucía, the phone, rain and the cap. 1 backgrounds are imported from the chapter 1 video.py (same design).
New art here: hallway envelope, wet envelope, antique key, folded photo, lighthouse on the cliff.
"""
import importlib.util
import math
import os
import random
from art import person
from core import ease, wt

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "0001-mensaje-de-manana-cap1", "video.py")
_spec = importlib.util.spec_from_file_location("mdm_cap1", _p)
c1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(c1)
lucia, phone, rain, wrap = c1.lucia, c1.phone, c1.rain, c1.wrap
PINK, VIOLET, CYAN, RED, GOLD, FONT, HAIR = c1.PINK, c1.VIOLET, c1.CYAN, c1.RED, c1.GOLD, c1.FONT, c1.HAIR

TAG = "CAPÍTULO 2"

LINES = [
    "En el capítulo anterior, Lucía recibió un mensaje desde su propio número: ya está dentro.",
    "Temblando, salió al pasillo. No había nadie... solo un sobre en el suelo.",
    "Estaba empapado. Y olía a mar.",
    "Dentro había una llave antigua, fría y llena de óxido.",
    "Y una foto doblada por la mitad. Era ella, de niña, delante de un faro que no recordaba.",
    "Al desdoblarla, se quedó helada. De su mano iba un niño... al que no había visto nunca.",
    "Continuará... ¡Sígueme para no perderte el capítulo tres!",
]

SEPIA = "#c9a46c"
MARCOS = dict(skin="light", hair="curly", haircol="#6b4226", shirt="#f4a261", pants="#264653", shoes="#111")


# ---------------------------------------------------------------- props (new in this chapter)
def drops(x, y, t, n=3, spread=120, fall=160, seed=0, col="#8ecae6"):
    """Water drops falling from a point (the envelope drips)."""
    o = []
    for k in range(n):
        p = (t * 0.9 + k / n + seed * 0.13) % 1
        dx = (k - (n - 1) / 2) * spread / max(1, n - 1)
        o.append(f'<path d="M{x + dx:.0f} {y + fall * p:.0f} q-10 18 0 26 q10 -8 0 -26z" fill="{col}" opacity="{1 - p:.2f}"/>')
    return "".join(o)


def envelope(x, y, s=1.0, rot=0, wet=1.0, open_=0.0, t=0.0):
    """Old paper envelope, darkened by water; open_ 0..1 lifts the flap."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         '<ellipse cx="0" cy="175" rx="260" ry="26" fill="#000" opacity=".3"/>',
         '<rect x="-240" y="-150" width="480" height="310" rx="14" fill="#e9d8a6" stroke="#8d6e48" stroke-width="6"/>',
         f'<path d="M-200 -110 Q-60 -40 -150 60 Q-40 120 80 90 Q200 140 210 20 Q120 -60 200 -120 Z" fill="#6c584c" opacity="{0.35 * wet:.2f}"/>',
         '<path d="M-240 160 L0 10 L240 160" fill="none" stroke="#b08f62" stroke-width="5"/>']
    tip = 75 * (1 - open_) - 260 * open_  # flap tip: down (closed) -> up (open)
    o.append(f'<path d="M-240 -150 L0 {tip:.0f} L240 -150 Z" fill="#dcc48f" stroke="#8d6e48" stroke-width="6" stroke-linejoin="round"/>')
    if open_ < 0.5:
        o.append(f'<circle cx="0" cy="{tip - 10:.0f}" r="30" fill="#9b2226"/><circle cx="0" cy="{tip - 10:.0f}" r="18" fill="none" stroke="#6a040f" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def key(x, y, s=1.0, rot=0, glint=0.0):
    """Antique rusty key (bow with holes, long shank, two bits)."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         '<circle cx="-210" cy="0" r="85" fill="#8c6a3f" stroke="#4a3520" stroke-width="10"/>',
         '<circle cx="-210" cy="0" r="38" fill="none" stroke="#4a3520" stroke-width="10"/>',
         '<circle cx="-255" cy="-45" r="14" fill="#4a3520"/><circle cx="-165" cy="45" r="14" fill="#4a3520"/>',
         '<rect x="-130" y="-20" width="360" height="40" rx="10" fill="#8c6a3f" stroke="#4a3520" stroke-width="8"/>',
         '<rect x="170" y="15" width="40" height="80" fill="#8c6a3f" stroke="#4a3520" stroke-width="8"/>',
         '<rect x="110" y="15" width="34" height="55" fill="#8c6a3f" stroke="#4a3520" stroke-width="8"/>',
         '<circle cx="-40" cy="-6" r="10" fill="#a0522d" opacity=".8"/><circle cx="60" cy="8" r="13" fill="#a0522d" opacity=".7"/>'
         '<circle cx="-230" cy="60" r="12" fill="#a0522d" opacity=".7"/><circle cx="140" cy="-8" r="8" fill="#a0522d" opacity=".8"/>']
    if glint > 0:
        o.append(f'<g transform="translate(-150,-60) scale({glint:.2f})"><path d="M0 -70 L14 -14 L70 0 L14 14 L0 70 L-14 14 L-70 0 L-14 -14 Z" fill="#fff"/></g>')
    o.append('</g>')
    return "".join(o)


def lighthouse(x, y, s=1.0, beam=0.0, lit=False):
    """Striped lighthouse; beam 0..1 draws a light cone (only when lit)."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    if lit and beam > 0:
        o.append(f'<path d="M0 -360 L-700 -480 L-700 -240 Z" fill="{GOLD}" opacity="{0.35 * beam:.2f}"/>'
                 f'<path d="M0 -360 L700 -480 L700 -240 Z" fill="{GOLD}" opacity="{0.35 * beam:.2f}"/>')
    o.append('<path d="M-90 0 L-55 -320 L55 -320 L90 0 Z" fill="#f1faee"/>'
             '<path d="M-81 -80 L-72 -160 L72 -160 L81 -80 Z" fill="#c1121f"/>'
             '<path d="M-66 -220 L-60 -280 L60 -280 L66 -220 Z" fill="#c1121f"/>'
             '<rect x="-70" y="-332" width="140" height="18" fill="#333"/>'
             f'<rect x="-42" y="-400" width="84" height="68" fill="{GOLD if lit else "#2b2d42"}" stroke="#333" stroke-width="8"/>'
             '<path d="M-55 -400 L0 -450 L55 -400 Z" fill="#333"/>'
             '<rect x="-20" y="-70" width="40" height="70" rx="18" fill="#333"/>')
    o.append('</g>')
    return "".join(o)


def kid_lucia(x, y, s):
    """Lucía as a little girl (same rig and hair as the teen design, smaller)."""
    return lucia(x, y, s, face="joy", hands=((-150, 200), (190, 170)))


def photo(x, y, s=1.0, dev=1.0, unfold=0.0, rot=0, reveal_glow=0.0):
    """Polaroid-style photo: little Lucía before a lighthouse. Right half is folded behind until unfold -> 1,
    revealing the boy holding her hand."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         '<rect x="-270" y="-320" width="540" height="640" rx="10" fill="#000" opacity=".35" transform="translate(14,18)"/>',
         '<rect x="-270" y="-320" width="540" height="640" rx="10" fill="#f8f4e3"/>',
         '<clipPath id="ph"><rect x="-240" y="-290" width="480" height="480"/></clipPath>',
         '<g clip-path="url(#ph)">',
         '<rect x="-240" y="-290" width="480" height="300" fill="#a8c5da"/>',
         '<rect x="-240" y="10" width="480" height="60" fill="#457b9d"/>',
         '<path d="M-240 60 Q-100 30 40 70 T240 50 V190 H-240 Z" fill="#d4a373"/>',
         lighthouse(-150, 70, 0.55),
         '<circle cx="170" cy="-220" r="34" fill="#fff3b0"/>',
         kid_lucia(-30, 70, 0.30),
         person(70, 92, 0.24, face="smile", hands=((-200, 170), (140, 210)), **MARCOS),
         f'<rect x="-240" y="-290" width="480" height="480" fill="{SEPIA}" opacity=".35"/>',
         f'<rect x="-240" y="-290" width="480" height="480" fill="#fff" opacity="{max(0, 1 - dev):.2f}"/>',
         '</g>',
         '<text x="0" y="262" font-family="DejaVu Sans" font-style="italic" font-size="34" fill="#555" text-anchor="middle">Punta Gris</text>']
    if reveal_glow > 0:
        o.append(f'<circle cx="70" cy="40" r="120" fill="none" stroke="{RED}" stroke-width="10" opacity="{reveal_glow:.2f}"/>')
    # folded right half: covers x in [fold, 270] with paper back, shrinking as it unfolds
    fold = 10
    w = (270 - fold) * (1 - ease(unfold))
    if w > 2:
        o.append(f'<rect x="{fold}" y="-320" width="{w:.0f}" height="640" fill="#e8dfc4" stroke="#bfb38f" stroke-width="4"/>'
                 f'<line x1="{fold}" y1="-320" x2="{fold}" y2="320" stroke="#9c8f6a" stroke-width="5"/>'
                 f'<rect x="{fold}" y="-320" width="{min(w, 40):.0f}" height="640" fill="#000" opacity=".12"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- new backgrounds
def bg_sea_fog():
    o = ['<defs><linearGradient id="sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2545"/>'
         '<stop offset=".6" stop-color="#13315c"/><stop offset="1" stop-color="#0b1d33"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#sf)"/>']
    for k in range(8):
        y = 1350 + k * 75
        o.append(f'<path d="M-40 {y} Q130 {y - 30} 270 {y} T540 {y} T810 {y} T1120 {y}" stroke="#8ecae6" stroke-width="6" fill="none" opacity="{0.12 + k * 0.03:.2f}"/>')
    for k, (cx, cy) in enumerate(((200, 500), (820, 700), (500, 1050))):
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="420" ry="90" fill="#fff" opacity=".05"/>')
    return "".join(o)


def bg_desk_lamp():
    o = ['<defs><radialGradient id="dl" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#5a3e1b"/>'
         '<stop offset=".6" stop-color="#2a1c0e"/><stop offset="1" stop-color="#0d0905"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#dl)"/>']
    for k in range(10):
        o.append(f'<line x1="0" y1="{800 + k * 120}" x2="1080" y2="{760 + k * 120}" stroke="#000" stroke-width="4" opacity=".18"/>')
    o.append('<path d="M880 0 L880 260 L780 420 L1080 420 L980 260 L980 0 Z" fill="#111" opacity=".6"/>')
    return "".join(o)


def bg_old_room():
    """Lucía's bedroom from chapter 1, but with the bedside lamp on (warm light)."""
    return c1.bg_bedroom_night(3, wall="#1d1640", moon=True) + (
        '<circle cx="155" cy="1010" r="220" fill="#ffd166" opacity=".08"/>'
        '<path d="M110 1060 L200 1060 L180 990 L130 990 Z" fill="#ffd166"/>')


def bg_photo_red():
    o = ['<defs><radialGradient id="pr" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#4a0d24"/>'
         '<stop offset=".6" stop-color="#1a0610"/><stop offset="1" stop-color="#050104"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#pr)"/>']
    for k in range(10):
        r = 300 + k * 120
        o.append(f'<circle cx="540" cy="1150" r="{r}" fill="none" stroke="{RED}" stroke-width="3" opacity="{0.18 - k * 0.015:.2f}"/>')
    return "".join(o)


def bg_cliff_night():
    random.seed(21)
    o = ['<defs><linearGradient id="cn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
         '<stop offset=".65" stop-color="#240046"/><stop offset="1" stop-color="#10002b"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#cn)"/>']
    for _ in range(45):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 800)}" r="{random.choice((2, 3))}" fill="#fff" opacity=".6"/>')
    o.append('<rect x="0" y="1420" width="1080" height="500" fill="#0b132b"/>')
    for k in range(6):
        y = 1460 + k * 70
        o.append(f'<path d="M0 {y} Q270 {y - 20} 540 {y} T1080 {y}" stroke="#4cc9f0" stroke-width="4" fill="none" opacity=".15"/>')
    o.append('<path d="M420 1460 L520 1180 L760 1120 L1080 1150 L1080 1500 Z" fill="#1b1035"/>')
    return "".join(o)


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: the phone from chapter 1 with "Ya está dentro."
    k = ease(t / 0.5)
    return (lucia(300, 1430, 0.9, face="shock", hands=((-150, 240), (150, 20)))
            + phone(790, 1200, 0.85 + 0.05 * k, msg=("Ya está", "dentro."), date="MAÑANA · 7 DIC", date_alert=True,
                    buzz=max(0, 1 - t / 0.8), t=t, blink=False))


def s1(t, a, W, D):  # Lucía peeks into the hallway; the envelope appears on "sobre"
    ts = wt(W, "sobre", D * 0.75)
    walk = ease(t / (D * 0.6))
    o = []
    if t >= ts:
        k = ease((t - ts) / 0.4)
        o.append(f'<ellipse cx="540" cy="1640" rx="{220 * k:.0f}" ry="{60 * k:.0f}" fill="{CYAN}" opacity=".18"/>')
        o.append(envelope(540, 1630, 0.42 * (0.6 + 0.4 * k), rot=-8))
    o.append(lucia(160 + 90 * walk, 1560, 0.62, face="shock" if t >= ts else "smile", hands=((-120, 120), (150, 40)),
                   flip=True))
    return "".join(o)


def s2(t, a, W, D):  # close-up: dripping envelope, sea waves and fog ("olía a mar")
    tm = wt(W, "mar", D * 0.7)
    bob = 12 * math.sin(t * 2.2)
    o = [envelope(540, 1180 + bob, 1.2, rot=-6, t=t), drops(540, 1380 + bob, t, n=5, spread=380, fall=220)]
    if t >= tm:
        k = ease((t - tm) / 0.6)
        for i in range(3):
            o.append(f'<path d="M{200 + i * 50} {1000 - i * 90} q60 -50 120 0 t120 0 t120 0 t120 0" stroke="#bde0fe" stroke-width="8" '
                     f'fill="none" stroke-linecap="round" opacity="{0.5 * k:.2f}" transform="translate({30 * math.sin(t * 2 + i):.0f},0)"/>')
    return "".join(o)


def s3(t, a, W, D):  # the envelope opens and the antique key slides out, with a glint on "fría"
    tf = wt(W, "fría", D * 0.55)
    op = ease(t / 0.6)
    slide = ease((t - 0.4) / 0.9)
    gl = max(0, 1 - abs(t - tf - 0.3) / 0.4) if t >= tf else 0
    return (envelope(540, 1500, 0.9, open_=op)
            + key(540, 1350 - 330 * slide, 1.1 * (0.6 + 0.4 * slide), rot=-12 + 12 * slide, glint=gl))


def s4(t, a, W, D):  # the folded photo develops: little Lucía and a lighthouse; teen Lucía looks on
    tf = wt(W, "faro", D * 0.7)
    dev = ease(t / (D * 0.5))
    glow = 0.6 * max(0, math.sin((t - tf) * 4)) if t >= tf else 0
    o = [photo(600, 1170, 1.05, dev=dev, unfold=0.0, rot=4)]
    if glow:
        o.append(f'<circle cx="{600 - 145:.0f}" cy="1200" r="110" fill="none" stroke="{GOLD}" stroke-width="10" opacity="{glow:.2f}"/>')
    o.append(lucia(150, 1640, 0.55, face="smile" if t < tf else "shock", hands=((-100, 100), (150, 60))))
    return "".join(o)


def s5(t, a, W, D):  # unfold: the boy holding her hand appears; red pulse on "nunca"
    tm, tn = wt(W, "mano", D * 0.45), wt(W, "nunca", D * 0.85)
    unfold = ease(t / (D * 0.35))
    sc = 1.15 + (0.25 * ease((t - tm) / 1.2) if t >= tm else 0)
    cx = 540 - (110 * ease((t - tm) / 1.2) if t >= tm else 0)
    glow = (0.6 + 0.4 * math.sin(t * 6)) if t >= tm else 0
    o = [photo(cx, 1180, sc, dev=1.0, unfold=unfold, rot=0, reveal_glow=glow)]
    if t >= tn:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.35 - (t - tn) * 0.8):.2f}"/>')
    return "".join(o)


def s6(t, a, W, D):  # CTA: the dark lighthouse of Punta Gris in the rain; it blinks once
    blink = 1.0 if 1.2 < (t % 4) < 1.45 else 0.0
    k = ease(t / 0.5)
    txt = (f'<g transform="translate(540,1730) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
           f'<text x="0" y="0" {FONT} font-size="96" fill="{PINK}" stroke="#111" stroke-width="8" paint-order="stroke" text-anchor="middle">CONTINUARÁ...</text></g>')
    return lighthouse(760, 1150, 1.0, beam=blink, lit=blink > 0) + rain(t, 9, 90, 0.4) + txt


SCENES = [
    dict(bg=c1.bg_red_hall(), fn=s0, h="En el capítulo anterior...", sub="Mensaje de: YO"),
    dict(bg=c1.bg_hallway(light_under=False), fn=s1, h="En el pasillo..."),
    dict(bg=bg_sea_fog(), fn=s2, h="Un sobre empapado", sub="...y olía a mar"),
    dict(bg=bg_desk_lamp(), fn=s3, h="Una llave antigua"),
    dict(bg=bg_old_room(), fn=s4, h="Una foto doblada", sub="Un faro que no recuerda"),
    dict(bg=bg_photo_red(), fn=s5, h="¿Quién es ese niño?"),
    dict(bg=bg_cliff_night(), fn=s6, h="Mensaje de mañana", sub="Capítulo 3, muy pronto"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 2: El niño de la foto",
    thumb="¿QUIÉN ES ESE NIÑO?",
    description="«Ya está dentro». Lo que Lucía encuentra en el pasillo es un sobre empapado que huele a mar: una llave "
                "antigua y una foto suya de niña ante un faro que no recuerda… y de su mano, un niño al que no ha visto "
                "nunca. Capítulo 2 de «Mensaje de mañana», una historia original de misterio por entregas. "
                "¿Quién crees que es el niño? Te leo en comentarios. "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 2", "mensaje de mañana",
          "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
