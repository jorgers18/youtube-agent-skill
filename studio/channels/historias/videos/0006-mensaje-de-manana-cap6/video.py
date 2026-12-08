"""MENSAJE DE MAÑANA · CAPÍTULO 6 — "El olvido".

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lucía le quita el móvil a su
madre: el contacto "Sin nombre" es el propio número de Elena, cientos de notas que se escribe a sí misma "para no
olvidar". La madre confiesa: cada diez años, mientras el faro está apagado, Punta Gris olvida a alguien. Hace diez años
fue Marcos, y al amanecer se cumplen otros diez. Cliffhanger: el nombre de Dani se está borrando de los contactos de
Lucía. Sin violencia: la amenaza es el olvido.

Continuity: Lucía, fonts, colours, phone void and rainy house from chapter 1; lighthouse, Marcos' look and the red
photo background from chapter 2; Dani from chapter 3; the dawn sun, text_pop and the pre-dawn cliff from chapter 4;
Elena, the album photo, the mother's phone and the dark kitchen from chapter 5 (all imported by path). New here: the
mother's self-chat, the kitchen with the lamp on, the town of Punta Gris at night, the ten-year timeline and Lucía's
contact list with Dani's name fading.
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
c3 = _load("0003-mensaje-de-manana-cap3", "mdm_cap3")
c4 = _load("0004-mensaje-de-manana-cap4", "mdm_cap4")
c5 = _load("0005-mensaje-de-manana-cap5", "mdm_cap5")
lucia, rain, wrap = c1.lucia, c1.rain, c1.wrap
PINK, VIOLET, CYAN, RED, GOLD, FONT = c1.PINK, c1.VIOLET, c1.CYAN, c1.RED, c1.GOLD, c1.FONT
lighthouse, MARCOS = c2.lighthouse, c2.MARCOS
dani = c3.dani
sun_rising, text_pop = c4.sun_rising, c4.text_pop
madre, album_photo, mum_phone = c5.madre, c5.album_photo, c5.mum_phone

TAG = "CAPÍTULO 6"

LINES = [
    "En el capítulo anterior, Lucía vio a su madre escribir a escondidas: ha empezado a recordar.",
    "Le quitó el móvil. El contacto sin nombre era el número de su propia madre.",
    "Cientos de mensajes a sí misma. Me escribo para no olvidar, confesó su madre.",
    "Cada diez años, mientras el faro está apagado, Punta Gris olvida a alguien.",
    "Hace diez años fue Marcos. Y esta noche, al amanecer, se cumplen otros diez.",
    "Lucía buscó a Dani para avisarle... pero su nombre se estaba borrando del móvil.",
    "Continuará... ¡Sígueme para no perderte el capítulo siete, el final!",
]

ORANGE = "#f4a261"
NOTES = ("Se llamaba Marcos.", "Tenía cinco años.", "Camiseta naranja.", "Le daba miedo el mar.",
         "No lo olvides.", "Hoy casi lo olvido.", "Ha empezado a recordar.")


# ---------------------------------------------------------------- new props
def self_chat(x, y, s=1.0, reveal=0.0, n=4, t=0.0, scroll=0.0):
    """The mother's phone, chat open: every bubble is outgoing (sent to herself). reveal 0..1 swaps the header from
    "Sin nombre" to her own name with "(tú)" and a red number chip."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         f'<ellipse cx="0" cy="0" rx="320" ry="410" fill="{CYAN}" opacity=".12"/>',
         '<rect x="-160" y="-300" width="320" height="600" rx="46" fill="#111" stroke="#3a3a4a" stroke-width="6"/>',
         '<rect x="-142" y="-280" width="284" height="560" rx="32" fill="#0d1b2a"/>',
         '<clipPath id="sc"><rect x="-142" y="-135" width="284" height="410"/></clipPath>',
         '<g clip-path="url(#sc)">']
    for i in range(n):  # sent bubbles, newest at the bottom; scroll pushes them up to suggest hundreds
        by = 200 - (n - 1 - i) * 82 - scroll % 82
        txt = NOTES[(i + int(scroll // 82)) % len(NOTES)]
        o.append(f'<rect x="-128" y="{by - 30:.0f}" width="256" height="62" rx="20" fill="{VIOLET}" opacity=".95"/>'
                 f'<text x="-112" y="{by + 10:.0f}" {FONT} font-size="20" fill="#fff">{txt}</text>')
    o.append('</g>')
    o.append(f'<text x="-118" y="-232" {FONT} font-size="26" fill="#fff">5:14</text>'
             '<rect x="-142" y="-215" width="284" height="80" fill="#1b263b"/>')
    if reveal < 0.5:
        o.append('<circle cx="-92" cy="-175" r="28" fill="#6c757d"/>'
                 f'<text x="-92" y="-164" {FONT} font-size="30" fill="#fff" text-anchor="middle">?</text>'
                 f'<text x="-50" y="-166" {FONT} font-size="28" fill="#fff">Sin nombre</text>')
    else:
        o.append('<circle cx="-92" cy="-175" r="28" fill="#6d597a"/>'
                 f'<text x="-92" y="-165" {FONT} font-size="26" fill="#fff" text-anchor="middle">E</text>'
                 f'<text x="-50" y="-166" {FONT} font-size="28" fill="#fff">Elena (tú)</text>')
    if reveal > 0:
        k = ease(reveal)
        o.append(f'<g opacity="{k:.2f}"><rect x="-150" y="-128" width="300" height="46" rx="23" fill="{RED}"/>'
                 f'<text x="0" y="-96" {FONT} font-size="24" fill="#fff" text-anchor="middle">SU PROPIO NÚMERO</text></g>')
    o.append('</g>')
    return "".join(o)


def contacts_phone(x, y, s=1.0, erase=0.0, t=0.0, glitch=0.0):
    """Lucía's phone, contact list. Dani's row loses letters as erase goes 0..1 and flickers out."""
    rows = (("Abuela", "#e9c46a"), ("Dani", "#52b788"), ("Mamá", "#6d597a"), ("Papá", "#457b9d"), ("Yo", PINK))
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         f'<ellipse cx="0" cy="0" rx="330" ry="420" fill="{CYAN}" opacity=".12"/>',
         '<rect x="-160" y="-300" width="320" height="600" rx="46" fill="#111" stroke="#3a3a4a" stroke-width="6"/>',
         '<rect x="-142" y="-280" width="284" height="560" rx="32" fill="#0d1b2a"/>',
         f'<text x="-118" y="-232" {FONT} font-size="26" fill="#fff">5:31</text>',
         f'<text x="-118" y="-170" {FONT} font-size="34" fill="#fff">Contactos</text>']
    for i, (name, col) in enumerate(rows):
        ry = -110 + i * 78
        op = 1.0
        if name == "Dani":
            keep = max(0, round(len(name) * (1 - erase)))
            name = name[:keep]
            op = max(0.15, 1 - 0.6 * erase) * (0.6 + 0.4 * abs(math.sin(t * 23))) if glitch else max(0.15, 1 - 0.6 * erase)
            o.append(f'<rect x="-138" y="{ry - 34}" width="276" height="70" fill="{RED}" opacity="{0.25 * glitch:.2f}"/>')
            init = "D" if keep else "?"
        else:
            init = name[0]
        o.append(f'<g opacity="{op:.2f}"><circle cx="-92" cy="{ry}" r="28" fill="{col}"/>'
                 f'<text x="-92" y="{ry + 10}" {FONT} font-size="26" fill="#fff" text-anchor="middle">{init}</text>'
                 f'<text x="-50" y="{ry + 10}" {FONT} font-size="30" fill="#fff">{name}</text></g>'
                 f'<line x1="-130" y1="{ry + 39}" x2="130" y2="{ry + 39}" stroke="#1b263b" stroke-width="3"/>')
        if rows[i][0] == "Dani" and 0 < erase < 1 and math.sin(t * 8) > 0:
            cx = -50 + 18 * len(name)
            o.append(f'<rect x="{cx}" y="{ry - 16}" width="4" height="34" fill="#fff"/>')
    o.append('</g>')
    return "".join(o)


def marcos_ghost(x, y, s=1.0, k=1.0, t=0.0):
    """Marcos at five, half-faded: the forgotten one."""
    f = 0.85 + 0.15 * math.sin(t * 11)
    return (f'<g opacity="{0.6 * k * f:.2f}"><ellipse cx="{x}" cy="{y - 140 * s:.0f}" rx="{260 * s:.0f}" '
            f'ry="{420 * s:.0f}" fill="{ORANGE}" opacity=".15"/>'
            + person(x, y, s, face="sad", hands=((-140, 170), (140, 170)), **MARCOS) + '</g>')


def silhouette(x, y, s=1.0, k=1.0, t=0.0):
    """A blank, pulsing silhouette with a question mark: the next one to be forgotten."""
    p = 0.75 + 0.25 * math.sin(t * 5)
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k * p:.2f}">'
            '<circle cx="0" cy="-260" r="95" fill="#1b1035" stroke="#c77dff" stroke-width="8" stroke-dasharray="18 12"/>'
            '<path d="M-130 80 Q-130 -140 0 -140 Q130 -140 130 80 Z" fill="#1b1035" stroke="#c77dff" stroke-width="8" '
            'stroke-dasharray="18 12"/>'
            f'<text x="0" y="-225" {FONT} font-size="110" fill="#c77dff" text-anchor="middle">?</text></g>')


# ---------------------------------------------------------------- new backgrounds
def bg_kitchen_lamp():
    """Chapter 5's kitchen, now with the small lamp over the table switched on (the confession)."""
    return c5.bg_kitchen_dark() + (
        '<circle cx="640" cy="1100" r="560" fill="#ffd166" opacity=".06"/>'
        '<circle cx="640" cy="1100" r="320" fill="#ffd166" opacity=".07"/>'
        '<line x1="640" y1="0" x2="640" y2="760" stroke="#22303f" stroke-width="6"/>'
        '<path d="M560 840 L600 760 L680 760 L720 840 Z" fill="#e9c46a"/>'
        '<path d="M560 840 L380 1400 L900 1400 L720 840 Z" fill="#ffd166" opacity=".08"/>')


def bg_punta_gris():
    """The town of Punta Gris at night: rows of houses with lit windows, the dark lighthouse on the point."""
    random.seed(66)
    o = ['<defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
         '<stop offset=".6" stop-color="#240046"/><stop offset="1" stop-color="#0b0f2e"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#pg)"/>']
    for _ in range(50):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 900)}" r="{random.choice((2, 3))}" fill="#fff" opacity=".5"/>')
    o.append('<path d="M760 1120 L900 1000 L1080 1010 L1080 1200 Z" fill="#1b1035"/>' + lighthouse(900, 1010, 0.75))
    o.append('<rect x="0" y="1180" width="1080" height="740" fill="#0b132b"/>')
    for k in range(5):
        y = 1200 + k * 50
        o.append(f'<path d="M0 {y} Q270 {y - 14} 540 {y} T1080 {y}" stroke="#4cc9f0" stroke-width="3" fill="none" opacity=".12"/>')
    return "".join(o)


TOWN = [(80 + i * 155, 1500 + (i % 2) * 70, 130, 210 + (i * 37) % 90) for i in range(7)]


def town(t, out=-1, k_out=0.0):
    """Houses in front of the sea; house `out` fades its window to dark (someone forgotten)."""
    o = []
    for i, (x, y, w, h) in enumerate(TOWN):
        o.append(f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h + 400}" fill="#1b1035" stroke="#2b2250" stroke-width="5"/>'
                 f'<path d="M{x - w / 2 - 12} {y - h} L{x} {y - h - 70} L{x + w / 2 + 12} {y - h} Z" fill="#2b2250"/>')
        lit = 1.0 - (k_out if i == out else 0.0)
        o.append(f'<rect x="{x - 25}" y="{y - h + 50}" width="50" height="60" fill="#ffd166" opacity="{0.15 + 0.75 * lit:.2f}"/>')
    return "".join(o)


def bg_timeline():
    """Violet void with a horizontal line of years over a faint dawn sea."""
    o = [c4.bg_dawn_sea(),
         '<rect width="1080" height="1100" fill="#10002b" opacity=".55"/>',
         '<line x1="80" y1="1010" x2="1000" y2="1010" stroke="#c77dff" stroke-width="6" opacity=".6"/>']
    for x, yr in ((200, "2006"), (540, "2016"), (880, "2026")):
        o.append(f'<circle cx="{x}" cy="1010" r="16" fill="#c77dff"/>'
                 f'<text x="{x}" y="1075" {FONT} font-size="44" fill="#fff" opacity=".8" text-anchor="middle">{yr}</text>')
    return "".join(o)


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: a cut-out photo and the mother's phone with "Ha empezado a recordar."
    tr = wt(W, "recordar", D * 0.8)
    o = [album_photo(300, 760, 1.2, rot=-6, hole=1.0, mark=0.6 + 0.4 * math.sin(t * 6), scene=0)]
    o.append(mum_phone(660, 1250, 0.95, typed="Ha empezado a recordar.", cursor=False, t=t))
    if t >= tr:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.3 - (t - tr) * 0.8):.2f}"/>')
    return "".join(o)


def s1(t, a, W, D):  # Lucía takes the phone; the header flips from "Sin nombre" to her mother's own number
    tq, tp = wt(W, "quitó", D * 0.15), wt(W, "propia", D * 0.85)
    grab = ease((t - tq) / 0.5) if t >= tq else 0
    rev = min(1.0, (t - tp) / 0.4) if t >= tp else 0
    o = [madre(820, 1780, 0.5, face="shock" if grab > 0.5 else "sad", flip=True, hands=((-120, 20), (130, 120)))]
    o.append(lucia(240, 1780, 0.5, face="shock" if rev > 0 else "sad", hands=((-120, 160), (170, 20))))
    o.append(self_chat(540, 950, 0.75 + 0.2 * grab, reveal=rev, n=4, t=t))
    return "".join(o)


def s2(t, a, W, D):  # hundreds of notes scroll by; the mother confesses (she speaks)
    tc, tn = wt(W, "Cientos", 0.1), wt(W, "olvidar", D * 0.6)
    scroll = 82 * 9 * min(1.0, max(0.0, t - tc) / max(0.5, tn - tc))
    o = [self_chat(330, 820, 0.85, reveal=1.0, n=5, t=t, scroll=scroll)]
    o.append(madre(800, 1750, 0.62, face="sad", flip=True, mouth=a, hands=((-120, 60), (140, 160))))
    if t >= tn:
        k = ease((t - tn) / 0.4)
        o.append(text_pop("«ME ESCRIBO", 540, 1460, k, size=78, fill="#fff")
                 + text_pop("PARA NO OLVIDAR»", 540, 1560, k, size=78, fill="#fff"))
    return "".join(o)


def s3(t, a, W, D):  # Punta Gris: "cada diez años" pops; on "olvida" one house's window goes dark
    td, tf, to = wt(W, "diez", D * 0.15), wt(W, "faro", D * 0.4), wt(W, "olvida", D * 0.8)
    o = [town(t, out=3, k_out=ease((t - to) / 0.8) if t >= to else 0)]
    if t >= tf:  # a faint pulse round the dead lantern
        o.append(f'<circle cx="900" cy="737" r="{70 + 10 * math.sin(t * 4):.0f}" fill="none" stroke="#8d99ae" '
                 f'stroke-width="4" opacity=".5"/>')
    if t >= td:
        o.append(text_pop("CADA 10 AÑOS", 400, 720, ease((t - td) / 0.4), size=84, fill=PINK))
    if t >= to:
        o.append(text_pop("ALGUIEN SE OLVIDA", 540, 1830, ease((t - to) / 0.4), size=72, fill="#fff"))
    return "".join(o)


def s4(t, a, W, D):  # timeline: Marcos fades in over 2016; on "otros" a blank figure pulses over 2026; sun creeping
    tm, tam, tot = wt(W, "Marcos", D * 0.25), wt(W, "amanecer", D * 0.6), wt(W, "otros", D * 0.8)
    o = [sun_rising(540, 1180, min(1.0, t / D) * 0.6, t)]
    o.append(silhouette(200, 800, 0.7, k=0.5, t=t * 0.7))
    if t >= tm:
        o.append(marcos_ghost(540, 800, 0.55, k=ease((t - tm) / 0.6), t=t))
        o.append(text_pop("MARCOS", 540, 560, ease((t - tm) / 0.4), size=110, fill=ORANGE))
    if t >= tam:
        o.append(f'<text x="540" y="1420" {FONT} font-size="54" fill="{ORANGE}" text-anchor="middle" '
                 f'opacity="{ease((t - tam) / 0.4):.2f}">AL AMANECER</text>')
    if t >= tot:
        o.append(silhouette(880, 800, 0.7, k=ease((t - tot) / 0.4), t=t))
        o.append(f'<circle cx="880" cy="1010" r="{30 + 8 * math.sin(t * 9):.0f}" fill="{RED}" opacity=".7"/>')
    return "".join(o)


def s5(t, a, W, D):  # cliffhanger: contact list; "Dani" loses letters; Dani himself flickers behind; red pulse
    tdn, tb = wt(W, "Dani", D * 0.2), wt(W, "borrando", D * 0.7)
    er = min(1.0, (t - tb) / 1.6) if t >= tb else 0
    o = []
    dk = (1 - 0.8 * er) * (0.5 + 0.5 * abs(math.sin(t * 19))) if er > 0 else 1.0
    o.append(f'<g opacity="{0.45 * dk:.2f}">' + dani(850, 1800, 0.48, face="smile", hands=((-140, 160), (150, 160)))
             + '</g>')
    o.append(lucia(200, 1820, 0.48, face="shock" if er > 0 else "sad", hands=((-120, 160), (170, -40))))
    o.append(contacts_phone(540, 900, 0.85 if t < tdn else 1.0, erase=er, t=t, glitch=1.0 if er > 0 else 0.0))
    if t >= tb:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.35 - (t - tb) * 0.6):.2f}"/>')
        o.append(text_pop("DANI", 540, 1520, ease((t - tb) / 0.4), size=120, fill=RED))
    return "".join(o)


def s6(t, a, W, D):  # CTA: the dark lighthouse before dawn; the lantern flickers once; "CONTINUARÁ..."
    k = ease(t / 0.5)
    lit = 0.9 < (t % 3.0) < 1.05
    return (lighthouse(760, 1200, 1.1, beam=1.0, lit=lit) + rain(t, 17, 60, 0.25)
            + text_pop("CONTINUARÁ...", 540, 1650, k, size=96, fill=PINK)
            + f'<text x="540" y="1760" {FONT} font-size="46" fill="#fff" opacity="{k:.2f}" text-anchor="middle">'
              'Próximo: EL FINAL</text>')


SCENES = [
    dict(bg=c2.bg_photo_red(), fn=s0, h="En el capítulo anterior...", sub="Ha empezado a recordar"),
    dict(bg=c5.bg_kitchen_dark(), fn=s1, h="El contacto sin nombre"),
    dict(bg=bg_kitchen_lamp(), fn=s2, h="La confesión"),
    dict(bg=bg_punta_gris(), fn=s3, h="Punta Gris olvida", sub="...cuando el faro está apagado"),
    dict(bg=bg_timeline(), fn=s4, h="Cada diez años"),
    dict(bg=c1.bg_phone_void(), fn=s5, h="Se está borrando"),
    dict(bg=c4.bg_cliff_predawn(), fn=s6, h="Mensaje de mañana", sub="Capítulo 7: el final"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 6: Mi pueblo olvida a alguien cada 10 años",
    thumb="ESTA NOCHE OLVIDARÁN A OTRO",
    description="Lucía le quita el móvil a su madre: el contacto «Sin nombre» es su propio número, con cientos de notas "
                "que se escribe para no olvidar. La madre confiesa el secreto de Punta Gris: cada diez años, mientras el "
                "faro está apagado, el pueblo olvida a alguien. Hace diez años fue Marcos… y al amanecer se cumplen otros "
                "diez. Entonces el nombre de Dani empieza a borrarse del móvil de Lucía. Capítulo 6 de «Mensaje de "
                "mañana», una historia original de misterio por entregas. El próximo es el final: ¿llegará a tiempo? "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 6", "mensaje de mañana",
          "olvido", "faro", "pueblo maldito", "secreto familiar", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
