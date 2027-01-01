"""HISTORIA COMPLETA — "Su reloj cuenta pasos cada noche… y él no se mueve". Ficción original de un solo Short
(CRECIMIENTO.md §12-17). Formato corto: 25-30 s, 6 frases, sin presentaciones, sin el Edificio en la voz.

Hugo se quita el reloj inteligente para dormir, pero cada mañana marca 4.000 pasos a las tres y el mapa dibuja a
alguien dando vueltas alrededor de su cama. Se hace el dormido y oye un tintineo. Giro: es Trufa, su cachorra, que
roba el reloj de la mesilla y lo pasea en la boca hasta su cesta.

Ganchos candidatos:
  1. "Su reloj cuenta pasos cada noche… y él no se mueve."  <- elegido (imposible, personal, aparato)
  2. "Cada noche, alguien da 4.000 pasos alrededor de su cama."
  3. "Se quita el reloj para dormir… y amanece con 4.000 pasos."
Bucle: acaba con el reloj brillando en la cesta de Trufa a las 3:00; empieza con el reloj en el dormitorio de noche.
"""
import math
from art import person, animal, toon
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra final

TAG = "HISTORIA COMPLETA"

LINES = [
    "Su reloj cuenta pasos cada noche… y él no se mueve.",
    "Hugo se lo quita para dormir, pero cada mañana marca cuatro mil pasos, a las tres.",
    "El mapa dibuja a alguien dando vueltas alrededor de su cama.",
    "Esa noche finge dormir… y oye un tintineo.",
    "Es Trufa, su cachorra: roba el reloj de la mesilla y lo pasea en la boca hasta su cesta.",
    "¿Qué te ha robado tu mascota? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
MONO = 'font-family="DejaVu Sans Mono" font-weight="bold"'
HUGO = dict(skin="tan", hair="curly", haircol="#1b1b1b", shirt="#2a9d8f", pants="#264653", shoes="#111")


def hugo(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**HUGO, **kw})  # y = suelo


# ---------------------------------------------------------------- helpers
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def end_bar(t, D, subs=None, goal=50):
    """Closing card (last ~2 s): bar SUBS/50 + 'Sígueme: cada día una historia nueva'."""
    subs = SUBS if subs is None else subs
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    return (f'<g opacity="{k:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#0b0b1a" opacity=".84"/>'
            '<rect x="140" y="890" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
            f'<rect x="150" y="900" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
            f'<text x="540" y="962" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke" '
            f'text-anchor="middle">{subs} / {goal}</text>'
            f'<text x="540" y="1160" {FONT} font-size="70" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
            'text-anchor="middle">Sígueme: cada día</text>'
            f'<text x="540" y="1260" {FONT} font-size="70" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
            'text-anchor="middle">una historia nueva</text></g>')


def dust(t, n=14, seed=3):
    """Floating dust specks in the moonlight (continuous motion)."""
    o = []
    for i in range(n):
        ph = (t * 0.08 + i * 0.137 + seed * 0.05) % 1.0
        x = (i * 173 + seed * 59) % 1080 + 30 * math.sin(t * 0.7 + i)
        y = 1700 - 1500 * ph
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 + i % 3}" fill="#dfe7fd" opacity="{0.5 * math.sin(ph * math.pi):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def watch(x, y, s, t, steps="4.000", glow=1.0, rot=0):
    """Smartwatch: gradient case, strap with holes, glowing face with step count and ring."""
    pul = 0.5 + 0.5 * math.sin(t * 5)
    arc = 2 * math.pi * 120 * 0.78
    g = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
         '<defs><linearGradient id="b44cs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6c757d"/>'
         '<stop offset="1" stop-color="#1b1e24"/></linearGradient>'
         '<linearGradient id="b44st" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e76f51"/>'
         '<stop offset="1" stop-color="#9c3d26"/></linearGradient>'
         '<radialGradient id="b44fc" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#1c2541"/>'
         '<stop offset="1" stop-color="#05070d"/></radialGradient></defs>'
         '<ellipse cx="0" cy="330" rx="200" ry="30" fill="rgba(0,0,0,.35)"/>'
         '<rect x="-110" y="-380" width="220" height="200" rx="30" fill="url(#b44st)"/>'
         '<rect x="-110" y="180" width="220" height="200" rx="30" fill="url(#b44st)"/>'
         + "".join(f'<circle cx="0" cy="{240 + i * 40}" r="10" fill="#5e2414"/>' for i in range(3))
         + '<rect x="-180" y="-200" width="360" height="400" rx="80" fill="url(#b44cs)"/>'
         '<rect x="-155" y="-175" width="310" height="350" rx="62" fill="url(#b44fc)"/>'
         '<rect x="180" y="-60" width="26" height="80" rx="10" fill="#495057"/>'
         f'<circle cx="0" cy="-10" r="120" fill="none" stroke="#1f3b2f" stroke-width="18"/>'
         f'<circle cx="0" cy="-10" r="120" fill="none" stroke="{GREEN}" stroke-width="18" stroke-linecap="round" '
         f'stroke-dasharray="{arc:.0f} 1000" transform="rotate(-90 0 -10)" opacity="{0.6 + 0.4 * pul * glow:.2f}"/>'
         f'<text x="0" y="10" {FONT} font-size="66" fill="#fff" text-anchor="middle">{steps}</text>'
         f'<text x="0" y="60" {FONT} font-size="30" fill="{GREEN}" text-anchor="middle">PASOS</text>'
         '<path d="M-140 -160 Q-60 -175 20 -165" stroke="#fff" stroke-width="10" fill="none" opacity=".18"/></g>')
    out = toon(g)
    if glow > 0:
        out += f'<circle cx="{x}" cy="{y}" r="{(230 + 30 * pul) * s:.0f}" fill="{GREEN}" opacity="{0.10 * glow:.2f}"/>'
    return out


def map_loop(t, k=1.0):
    """Top-down plan of the bedroom with the step route looping around the bed."""
    n = 60
    pts = []
    for i in range(int(n * k) + 1):
        a = 2 * math.pi * 2.2 * i / n
        pts.append(f'{540 + 300 * math.cos(a) + 20 * math.sin(a * 3):.0f},{1150 + 380 * math.sin(a):.0f}')
    path = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GREEN}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>' if len(pts) > 1 else ""
    hx, hy = (pts[-1].split(",") if pts else ("540", "1150"))
    return toon('<g>'
                '<defs><linearGradient id="b44mp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c2541"/>'
                '<stop offset="1" stop-color="#0b132b"/></linearGradient></defs>'
                '<rect x="120" y="640" width="840" height="1020" rx="40" fill="url(#b44mp)" stroke="#adb5bd" stroke-width="6"/>'
                + "".join(f'<line x1="{120 + i * 84}" y1="640" x2="{120 + i * 84}" y2="1660" stroke="#3a506b" stroke-width="2"/>' for i in range(1, 10))
                + '<rect x="400" y="950" width="280" height="400" rx="20" fill="#5a6fa8"/>'
                '<rect x="420" y="965" width="240" height="90" rx="16" fill="#e0e1dd"/>'
                f'<text x="540" y="1230" {FONT} font-size="44" fill="#fff" text-anchor="middle">CAMA</text>'
                '<rect x="700" y="960" width="110" height="110" rx="12" fill="#6b4f3a"/>'
                f'{path}'
                f'<circle cx="{hx}" cy="{hy}" r="26" fill="{RED}" stroke="#fff" stroke-width="6"/></g>')


def nightstand(x, y, s, t, with_watch=True):
    w = watch(x, y - 250 * s, 0.32 * s, t, "0", 0.6, rot=-70) if with_watch else ""
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<defs><linearGradient id="b44ns" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d6748"/>'
                '<stop offset="1" stop-color="#4a3220"/></linearGradient></defs>'
                '<rect x="-170" y="-220" width="340" height="300" rx="14" fill="url(#b44ns)"/>'
                '<rect x="-190" y="-240" width="380" height="36" rx="10" fill="#a47551"/>'
                '<rect x="-140" y="-160" width="280" height="90" rx="8" fill="#6b4f3a"/>'
                '<circle cx="0" cy="-115" r="12" fill="#e9c46a"/>'
                '<rect x="-150" y="80" width="24" height="60" fill="#4a3220"/><rect x="126" y="80" width="24" height="60" fill="#4a3220"/></g>') + w


def basket(x, y, s):
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<defs><linearGradient id="b44bs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4a373"/>'
                '<stop offset="1" stop-color="#8a5a2b"/></linearGradient></defs>'
                '<ellipse cx="0" cy="60" rx="330" ry="50" fill="rgba(0,0,0,.35)"/>'
                '<path d="M-310 -60 Q-320 80 0 90 Q320 80 310 -60 Z" fill="url(#b44bs)"/>'
                '<ellipse cx="0" cy="-60" rx="310" ry="70" fill="#a9744f"/>'
                '<ellipse cx="0" cy="-55" rx="260" ry="50" fill="#e63946" opacity=".75"/>'
                + "".join(f'<path d="M{-280 + i * 70} -30 q20 50 0 100" stroke="#7a4a22" stroke-width="6" fill="none"/>' for i in range(9))
                + '</g>')


def dog(x, y, s, t, watch_in_mouth=True, flip=False):
    """Trufa, chibi puppy (art.animal 'perro', already toon) + the watch dangling from her mouth."""
    o = animal(x, y, s, kind="perro", face="joy", tilt=4 * math.sin(t * 6), flip=flip)
    if watch_in_mouth:
        o += watch(x + (-10 if flip else 10) * s, y + 40 * s, 0.33 * s, t, "4.000", 1.0, rot=80 + 8 * math.sin(t * 6))
        o += (f'<text x="{x:.0f}" y="{y - 310 * s:.0f}" {FONT} font-size="{60 * s + 20:.0f}" fill="{GOLD}" '
              f'stroke="#111" stroke-width="6" paint-order="stroke" text-anchor="middle" '
              f'opacity="{0.5 + 0.5 * math.sin(t * 10):.2f}">TLIN TLIN</text>')
    return o


# ---------------------------------------------------------------- backgrounds (three planes + gradients)
def bg_bedroom(dark=True):
    wall = ("#10132a", "#262b52") if dark else ("#4f6d7a", "#86a5b0")
    return (f'<defs><linearGradient id="b44wl{int(dark)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall[0]}"/>'
            f'<stop offset="1" stop-color="{wall[1]}"/></linearGradient>'
            '<linearGradient id="b44fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c4033"/>'
            '<stop offset="1" stop-color="#2b1d14"/></linearGradient>'
            '<radialGradient id="b44mn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe1ff" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="#cfe1ff" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#b44wl{int(dark)})"/>'
            # far: window with moon and rooftops, picture frame
            '<rect x="120" y="260" width="400" height="520" fill="#0a1128" stroke="#495057" stroke-width="16"/>'
            '<circle cx="390" cy="380" r="50" fill="#fefae0"/><circle cx="390" cy="380" r="150" fill="url(#b44mn)"/>'
            + "".join(f'<rect x="{140 + i * 64}" y="{620 - (i * 41) % 110}" width="48" height="{160 + (i * 41) % 110}" fill="#141a33"/>'
                      for i in range(6))
            + '<rect x="314" y="260" width="12" height="520" fill="#495057"/>'
            '<rect x="700" y="420" width="200" height="150" fill="#e9c46a" stroke="#6b4f3a" stroke-width="12"/>'
            '<circle cx="760" cy="500" r="30" fill="#c89f6a"/>'
            # mid: floor boards + bed on the right
            '<rect x="0" y="1560" width="1080" height="360" fill="url(#b44fl)"/>'
            + "".join(f'<line x1="0" y1="{1600 + i * 80}" x2="1080" y2="{1600 + i * 80}" stroke="#3b2a20" stroke-width="4"/>' for i in range(4))
            + '<rect x="600" y="1080" width="500" height="170" rx="20" fill="#3d405b"/>'
            '<rect x="580" y="1240" width="520" height="200" rx="18" fill="#e0e1dd"/>'
            '<rect x="580" y="1300" width="520" height="170" rx="18" fill="#2a9d8f"/>'
            '<rect x="600" y="1460" width="30" height="120" fill="#2b2118"/>'
            # near: rug corner
            '<ellipse cx="120" cy="1880" rx="320" ry="90" fill="#9d0208" opacity=".6"/>')


def sleep_z(t, x, y):
    return "".join(text_pop("Z", x + 50 * i + 10 * math.sin(t * 2 + i), y - 90 * i - 20 * ((t * 0.8 + i * 0.3) % 1), 1,
                            size=70 - 12 * i, fill="#dfe7fd") for i in range(3))


def hugo_asleep(x, y, s, t, eye_open=False):
    """Hugo in bed: rotated body + blanket; eye_open = pretending to sleep (one eye peeking)."""
    br = 1 + 0.015 * math.sin(t * 2.2)
    body = hugo(x, y + 430 * s, s, tilt=90, face="shock" if eye_open else "joy", flip=True)
    blanket = toon(f'<g transform="translate({x},{y}) scale({-s},{s * br:.3f})">'
                   '<defs><linearGradient id="b44bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#52b69a"/>'
                   '<stop offset="1" stop-color="#1e6f5c"/></linearGradient></defs>'
                   '<path d="M-60 -150 Q200 -200 520 -140 L540 190 L-60 190 Z" fill="url(#b44bk)"/>'
                   '<path d="M-60 -150 Q200 -200 520 -140 L520 -100 Q200 -160 -60 -110 Z" fill="#e0e1dd"/>'
                   '<path d="M60 -40 q120 30 240 0 M120 60 q120 30 260 0" stroke="#1b4332" stroke-width="8" fill="none"/></g>')
    return body + blanket


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: big sign from frame 0 + glowing watch
    return (dust(t) + watch(540, 1380, 1.25 + 0.015 * math.sin(t * 2), t, "4.000")
            + banner("3:00", 470, 200, GREEN)
            + banner("¿QUIÉN CAMINA", 650, 104, GOLD) + banner("CON SU RELOJ?", 770, 104, GOLD))


def s1(t, a, W, D):  # takes it off to sleep; every morning 4,000 steps at 3:00
    tp = wt(W, "cuatro", D * 0.55)
    o = [dust(t, seed=5), hugo(330, 1880, 1.8, face="shock", tilt=1.5 * math.sin(t * 2)),
         watch(810, 1120, 0.55 + 0.01 * math.sin(t * 3), t, "4.000" if t >= tp else "0")]
    o.append(text_pop("SE LO QUITA", 540, 420, ease(t / 0.3), size=104, fill=GOLD))
    if t >= tp:
        o.append(text_pop("4.000 PASOS", 540, 560, ease((t - tp) / 0.3), size=96, fill=GREEN))
    return "".join(o)


def s2(t, a, W, D):  # the map: someone looping around his bed
    k = min(1.0, t / max(0.5, D * 0.8))
    return map_loop(t, k) + text_pop("VUELTAS A SU CAMA", 540, 440, ease(t / 0.3), size=84, fill=PINK)


def s3(t, a, W, D):  # pretends to sleep… a jingle approaches
    tj = wt(W, "tintineo", D * 0.6)
    o = [hugo_asleep(790, 1340, 0.75, t, eye_open=True), nightstand(230, 1640, 0.9, t, with_watch=t < tj + 0.6),
         text_pop("FINGE DORMIR", 540, 430, ease(t / 0.3), size=110, fill=GOLD)]
    if t >= tj:
        k = ease((t - tj) / 0.3)
        o.append(text_pop("TLIN… TLIN", 420, 1000, k, size=96, fill=CYAN))
    return "".join(o)


def s4(t, a, W, D):  # twist: Trufa the puppy carries the watch to her basket
    tr = wt(W, "Trufa", 0.3)
    tc = wt(W, "cesta", D * 0.75)
    x = 820 - 420 * min(1.0, t / max(1.0, D * 0.85))
    o = [basket(260, 1700, 1.0), dog(x, 1350, 1.35, t, flip=True)]
    if t >= tr:
        o.append(text_pop("¡TRUFA!", 540, 420, ease((t - tr) / 0.3), size=150, fill=GOLD))
        o.append(text_pop("SU CACHORRA", 540, 560, ease((t - tr - 0.4) / 0.3), size=84, fill="#fff"))
    if t >= tc:
        o.append(text_pop("A SU CESTA", 760, 1760, ease((t - tc) / 0.3), size=80, fill=GREEN))
    return "".join(o)


def s5(t, a, W, D):  # loop: watch glowing in the basket at 3:00 + question + follow, then bar
    o = [basket(540, 1720, 1.0), watch(540, 1600, 0.4, t, "4.000", rot=-15),
         animal(820, 1440, 0.8, kind="perro", face="joy", tilt=3 * math.sin(t * 3)),
         text_pop("¿QUÉ TE HA ROBADO", 540, 360, ease(t / 0.3), size=84, fill=GOLD),
         text_pop("TU MASCOTA?", 540, 480, ease(t / 0.3), size=100, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=110, fill="#fff")]
    o.append(end_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_bedroom(), fn=s0),
    dict(bg=bg_bedroom(dark=False), fn=s1),
    dict(bg=bg_bedroom(), fn=s2),
    dict(bg=bg_bedroom(), fn=s3),
    dict(bg=bg_bedroom(), fn=s4),
    dict(bg=bg_bedroom(), fn=s5),
]

META = dict(
    title="Su reloj cuenta pasos cada noche… y él no se mueve",
    thumb="4.000 PASOS FANTASMA",
    description="Hugo se quita el reloj para dormir. Pero cada mañana marca 4.000 pasos, todos a las tres, y el mapa "
                "dibuja a alguien dando vueltas alrededor de su cama. Esa noche se hace el dormido… Historia completa "
                "con giro final, en un solo vídeo. Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "reloj inteligente", "pasos de noche", "perro", "misterio inquietante", "historia de misterio",
          "historias cortas", "ficción", "shorts"],
    pinned="¿Qué te ha robado tu mascota? Te leo. Mañana, otra. Comenta y tienes buzón",
    related="Su altavoz obedece órdenes… mientras ella duerme",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Hugo y Trufa); sin personas ni casos reales", "—", "no requiere verificación"),
    ("Los relojes inteligentes cuentan pasos con el acelerómetro: el balanceo al llevarlo en la boca los sumaría", "—",
     "hecho general conocido; se usa como recurso de ficción"),
]
