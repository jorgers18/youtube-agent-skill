"""MENSAJE DE MAÑANA · CAPÍTULO 7 — "La luz" (FINAL).

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lucía corre al faro: fuera
amanece, pero dentro todos los móviles siguen en las 3:03, la hora en que se apagó (el faro vive parado en esa hora).
Gira la vieja llave en la linterna y el faro se enciende: vuelven los recuerdos, Dani reaparece en sus contactos y los
huecos recortados de las fotos se llenan con Marcos. A la noche siguiente ("mañana"), a las 3:03, llaman tres veces:
esta vez abre y es Marcos. Lucía entiende el bucle y se envía a sí misma el mensaje del capítulo 1. Final cerrado con un
último gancho: en el álbum queda un hueco sin llenar, de 2006. Sin violencia: la amenaza era el olvido.

Continuity: Lucía, phone, rain, hallway and bedroom from chapter 1; lighthouse, key and Marcos' look from chapter 2;
lighthouse interior and old phones from chapter 3; text_pop, sun_rising, dawn sea and cliff from chapter 4; album photo
from chapter 5; contact list and Punta Gris from chapter 6 (all imported by path). New here: the lantern room with the
lock, the frozen-clock split (outside vs inside), photos refilling with Marcos, the opening front door and the 2006
photo.
"""
import importlib.util
import math
import os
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
c6 = _load("0006-mensaje-de-manana-cap6", "mdm_cap6")
lucia, rain, phone, toc = c1.lucia, c1.rain, c1.phone, c1.toc
PINK, VIOLET, CYAN, RED, GOLD, FONT = c1.PINK, c1.VIOLET, c1.CYAN, c1.RED, c1.GOLD, c1.FONT
lighthouse, key, MARCOS = c2.lighthouse, c2.key, c2.MARCOS
old_phone, flashlight = c3.old_phone, c3.flashlight
sun_rising, text_pop = c4.sun_rising, c4.text_pop
album_photo = c5.album_photo
contacts_phone = c6.contacts_phone

TAG = "CAPÍTULO 7"

LINES = [
    "En el capítulo anterior, el nombre de Dani se borraba... y quedaba muy poco para el amanecer.",
    "Lucía corrió al faro. Fuera amanecía, pero dentro todos los móviles seguían en las tres y tres: la hora en que se apagó.",
    "Subió a la linterna, giró la vieja llave... y el faro de Punta Gris volvió a encenderse.",
    "Los recuerdos volvieron de golpe. Dani reapareció en su móvil, y los huecos de las fotos se llenaron.",
    "A la noche siguiente, a las tres y tres, llamaron tres veces a la puerta. Esta vez, abrió. Era Marcos.",
    "Entonces lo entendió. Escribió a su propio número: no abras la puerta cuando llamen tres veces. Y pulsó enviar.",
    "Fin. Aunque en el álbum quedó un hueco sin llenar... de 2006. ¡Sígueme: mañana empieza una historia nueva!",
]

ORANGE = "#f4a261"


# ---------------------------------------------------------------- new props
def clock_chip(x, y, label, hour, col, k=1.0, s=1.0):
    """Rounded label with a big hour under it (the outside/inside split)."""
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">'
            f'<rect x="-190" y="-110" width="380" height="200" rx="30" fill="#0d1b2a" stroke="{col}" stroke-width="6"/>'
            f'<text x="0" y="-55" {FONT} font-size="34" fill="#fff" text-anchor="middle">{label}</text>'
            f'<text x="0" y="50" {FONT} font-size="92" fill="{col}" text-anchor="middle">{hour}</text></g>')


def lock(x, y, s=1.0, glow=0.0):
    """The brass lock of the lantern mechanism, keyhole lighting up gold."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    if glow > 0:
        o.append(f'<circle cx="0" cy="0" r="{180 + 40 * glow:.0f}" fill="{GOLD}" opacity="{0.25 * glow:.2f}"/>')
    o.append('<rect x="-120" y="-150" width="240" height="300" rx="30" fill="#8c6a3f" stroke="#4a3520" stroke-width="10"/>'
             '<circle cx="0" cy="-30" r="34" fill="#1a120b"/><path d="M-16 -10 L16 -10 L24 80 L-24 80 Z" fill="#1a120b"/>'
             '<circle cx="-85" cy="-115" r="10" fill="#4a3520"/><circle cx="85" cy="-115" r="10" fill="#4a3520"/>'
             '<circle cx="-85" cy="115" r="10" fill="#4a3520"/><circle cx="85" cy="115" r="10" fill="#4a3520"/></g>')
    return "".join(o)


def filled_photo(x, y, s=1.0, rot=0, fill=0.0, scene=0, glow=0.0):
    """Chapter 5's album photo; fill 0..1 fades the cut-out hole away and Marcos (orange shirt) into it."""
    o = [album_photo(x, y, s, rot=rot, hole=1.0 - fill, scene=scene)]
    if fill > 0:
        o.append(f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" opacity="{fill:.2f}">'
                 + person(32, 70, 0.17, face="joy", hands=((-150, 200), (-190, 120)), **MARCOS) + '</g>')
    if glow > 0:
        o.append(f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
                 f'<rect x="-160" y="-135" width="320" height="270" fill="none" stroke="{GOLD}" stroke-width="10" '
                 f'opacity="{glow:.2f}"/></g>')
    return "".join(o)


def photo_2006(x, y, s=1.0, rot=0, mark=0.0):
    """An older, yellowed photo of the lighthouse with a cut-out of an adult and '2006' written under it."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         '<rect x="-160" y="-150" width="320" height="300" fill="#e9dcb5"/>',
         '<rect x="-140" y="-130" width="280" height="200" fill="#c9b38a"/>',
         '<rect x="-140" y="30" width="280" height="40" fill="#a8895c"/>',
         lighthouse(80, 45, 0.3),
         '<rect x="-80" y="-95" width="90" height="160" rx="34" fill="#0d0a14" stroke="#fff" stroke-width="6" '
         'stroke-dasharray="10 6"/>',
         f'<text x="0" y="120" {FONT} font-size="40" fill="#5a3e1b" text-anchor="middle">2006</text>',
         '<rect x="-160" y="-150" width="320" height="300" fill="#8a6a2c" opacity=".18"/>']
    if mark > 0:
        o.append(f'<rect x="-96" y="-111" width="122" height="192" rx="42" fill="none" stroke="{RED}" stroke-width="8" '
                 f'opacity="{mark:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def front_door(open_=0.0, t=0.0):
    """Chapter 1's hallway door (440..640 x 900..1500) swinging open onto warm light."""
    k = ease(open_)
    o = []
    if k > 0:
        o.append(f'<rect x="440" y="900" width="200" height="600" fill="#ffe8b0" opacity="{0.9 * k:.2f}"/>'
                 f'<path d="M440 1500 L640 1500 L900 1920 L180 1920 Z" fill="#ffd166" opacity="{0.22 * k:.2f}"/>')
    w = 200 * (1 - 0.85 * k)
    o.append(f'<rect x="440" y="900" width="{w:.0f}" height="600" rx="6" fill="#3a2618" stroke="#1a120b" stroke-width="6"/>')
    return "".join(o)


def sent_chip(x, y, k):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-190" y="-40" width="380" height="80" rx="40" fill="#2a9d8f"/>'
            f'<text x="0" y="14" {FONT} font-size="40" fill="#fff" text-anchor="middle">ENVIADO ✓</text></g>')


# ---------------------------------------------------------------- new backgrounds
def bg_lantern_room():
    """Inside the lantern: glass panes, brass frame, the dark lens in the middle, pre-dawn sky outside."""
    o = ['<defs><linearGradient id="lr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0f2e"/>'
         '<stop offset=".6" stop-color="#3c096c"/><stop offset="1" stop-color="#b5523b"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#lr)"/>']
    for x in (0, 270, 540, 810, 1080):
        o.append(f'<rect x="{x - 14}" y="0" width="28" height="1500" fill="#5a3e1b"/>')
    o.append('<rect x="0" y="380" width="1080" height="24" fill="#5a3e1b"/>'
             '<rect x="0" y="1480" width="1080" height="440" fill="#2b2340"/>'
             '<rect x="0" y="1480" width="1080" height="20" fill="#5a3e1b"/>'
             '<ellipse cx="540" cy="900" rx="220" ry="300" fill="#1b263b" stroke="#8c6a3f" stroke-width="14"/>')
    for k in range(5):
        o.append(f'<ellipse cx="540" cy="900" rx="{200 - k * 38}" ry="{280 - k * 52}" fill="none" stroke="#4cc9f0" '
                 'stroke-width="4" opacity=".18"/>')
    return "".join(o)


def bg_lit_night():
    """Punta Gris seen from the cliff with the lighthouse finally lit (warm sky glow)."""
    return (c4.bg_cliff_predawn() + '<circle cx="760" cy="840" r="520" fill="#ffd166" opacity=".08"/>'
            '<circle cx="760" cy="840" r="260" fill="#ffd166" opacity=".08"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: Dani's contact almost gone, the sun climbing
    o = [sun_rising(540, 1720, 0.35 + 0.15 * min(1, t / D), t)]
    o.append(contacts_phone(540, 900, 0.95, erase=0.75, t=t, glitch=1.0))
    ta = wt(W, "amanecer", D * 0.8)
    if t >= ta:
        o.append(text_pop("¡EL AMANECER!", 540, 1520, ease((t - ta) / 0.4), size=90, fill=ORANGE))
    return "".join(o)


def s1(t, a, W, D):  # inside the lighthouse: shelves of old phones; outside clock ticks, inside stays 3:03
    tf, tt = wt(W, "Fuera", D * 0.25), wt(W, "tres", D * 0.6)
    o = []
    for i, y in enumerate((1060, 1320, 1580)):  # chapter 3 shelves
        for c in range(8):
            o.append(old_phone(140 + c * 115, y - 135, 0.55, lit=t >= tt, dust=True, rot=(c * 7 + i * 3) % 5 - 2))
    o.append(lucia(200, 1800, 0.42, face="shock" if t >= tt else "sad", hands=((-120, 160), (170, -20))))
    o.append(flashlight(330, 1640, 0.6, ang=-35))
    if t >= tf:
        mins = 40 + min(9, int((t - tf) * 3))
        o.append(clock_chip(290, 700, "FUERA", f"5:{mins}", ORANGE, ease((t - tf) / 0.4), 0.95))
    if t >= tt:
        o.append(clock_chip(790, 700, "DENTRO", "3:03", CYAN, ease((t - tt) / 0.4), 0.95))
    return "".join(o)


def s2(t, a, W, D):  # the key turns in the lantern lock; on "encenderse" a white flash and the lit lighthouse
    tg, te = wt(W, "giró", D * 0.3), wt(W, "encenderse", D * 0.75)
    if t < te:
        turn = ease((t - tg) / 0.8) if t >= tg else 0
        return (lock(540, 1150, 1.1, glow=turn) + key(560 + 380 * (1 - min(1, t / 0.8)), 1120, 0.9, rot=90 * turn,
                                                       glint=turn)
                + lucia(860, 1800, 0.4, face="sad", flip=True, hands=((-120, 160), (170, -30))))
    k = ease((t - te) / 0.5)
    o = [f'<rect width="1080" height="1920" fill="#10002b" opacity="{0.6 * k:.2f}"/>',
         lighthouse(540, 1600, 1.5, beam=k, lit=True),
         f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.9 - (t - te) * 1.5):.2f}"/>']
    o.append(text_pop("LA LUZ", 540, 640, k, size=130, fill=GOLD))
    return "".join(o)


def s3(t, a, W, D):  # memories back: Dani's name rewrites itself, the photo holes fill with Marcos
    td, th = wt(W, "Dani", D * 0.3), wt(W, "huecos", D * 0.6)
    back = 1 - min(1.0, (t - td) / 1.0) if t >= td else 1.0
    fill = min(1.0, (t - th) / 1.2) if t >= th else 0.0
    o = [contacts_phone(270, 760, 0.72, erase=back, t=t, glitch=0.0)]
    if t >= td:
        o.append(f'<g opacity="{ease((t - td) / 0.6):.2f}">' + c3.dani(270, 1790, 0.36, face="joy",
                                                                        hands=((-140, -60), (150, 160))) + '</g>')
    for i, (px, py, r) in enumerate(((790, 660, -4), (800, 1040, 3), (780, 1420, -2))):
        fk = max(0.0, min(1.0, fill * 3 - i))
        o.append(filled_photo(px, py, 1.05, rot=r, fill=fk, scene=i, glow=fk * (0.5 + 0.5 * math.sin(t * 5))))
    if fill >= 1:
        o.append(text_pop("MARCOS", 760, 1760, ease((t - th - 1.2) / 0.4), size=96, fill=ORANGE))
    return "".join(o)


def s4(t, a, W, D):  # next night, 3:03: three knocks; she opens; warm light; it's Marcos
    tl, tab, tm = wt(W, "llamaron", D * 0.3), wt(W, "abrió", D * 0.7), wt(W, "Marcos", D * 0.85)
    o = [text_pop("3:03", 540, 640, ease(t / 0.4), size=110, fill=CYAN)]
    op = min(1.0, (t - tab) / 0.7) if t >= tab else 0.0
    o.append(front_door(op, t))
    if tl <= t < tab:
        for i, (x, y, r) in enumerate(((330, 1000, -12), (760, 1150, 10), (360, 1330, -6))):
            if t >= tl + i * 0.45:
                o.append(toc(x, y, min(1.0, (t - tl - i * 0.45) / 0.25), rot=r))
    if t >= tm:
        k = ease((t - tm) / 0.5)
        o.append(f'<g opacity="{k:.2f}">' + person(540, 1500, 0.42, face="joy", hands=((-150, 120), (150, -60)), **MARCOS)
                 + '</g>')
        o.append(text_pop("ERA MARCOS", 540, 1250, k, size=96, fill=ORANGE))
    o.append(lucia(170, 1800, 0.5, face="joy" if t >= tm else "shock", hands=((-120, 160), (170, -60))))
    return "".join(o)


def s5(t, a, W, D):  # she types the chapter-1 message to her own number and sends it: the loop closes
    tw, te = wt(W, "Escribió", D * 0.2), wt(W, "enviar", D * 0.85)
    msg = ("No abras la", "puerta cuando", "llamen tres", "veces.")
    n = 0 if t < tw else min(len(msg), 1 + int((t - tw) / 0.55))
    o = [phone(600, 900, 1.15, msg=msg[:n], date="" if t < te else "Enviado a: Yo · AYER", glow=1.0, t=t, blink=False)]
    o.append(lucia(200, 1800, 0.45, face="sad", hands=((-120, 160), (170, -60))))
    if t >= te:
        o.append(sent_chip(600, 1480, ease((t - te) / 0.35)))
        o.append(text_pop("EL BUCLE SE CIERRA", 540, 1680, ease((t - te) / 0.4), size=72, fill=PINK))
    return "".join(o)


def s6(t, a, W, D):  # final: lit lighthouse, the 2006 photo with a hole still empty; FIN + next series tomorrow
    th, tn = wt(W, "hueco", D * 0.2), wt(W, "Sígueme", D * 0.6)
    lit = not (2.2 < (t % 3.03) < 2.4)  # the lighthouse blinks once every 3.03 s (the wink)
    o = [lighthouse(760, 1200, 1.1, beam=1.0, lit=lit), rain(t, 21, 40, 0.18)]
    o.append(text_pop("FIN", 540, 640, ease(t / 0.4), size=150, fill=GOLD))
    if t >= th:
        o.append(photo_2006(300, 1000, 1.15, rot=-5, mark=0.6 + 0.4 * math.sin(t * 6)))
    if t >= tn:
        k = ease((t - tn) / 0.4)
        o.append(text_pop("MAÑANA:", 540, 1600, k, size=80, fill="#fff")
                 + text_pop("NUEVA HISTORIA", 540, 1710, k, size=92, fill=PINK))
    return "".join(o)


SCENES = [
    dict(bg=c1.bg_phone_void(), fn=s0, h="En el capítulo anterior...", sub="Dani se está borrando"),
    dict(bg=c3.bg_lighthouse_inside(), fn=s1, h="El faro parado"),
    dict(bg=bg_lantern_room(), fn=s2, h="La llave"),
    dict(bg=c4.bg_dawn_sea(), fn=s3, h="Los recuerdos vuelven"),
    dict(bg=c1.bg_hallway(), fn=s4, h="Tres veces"),
    dict(bg=c1.bg_bedroom_night(), fn=s5, h="El mensaje"),
    dict(bg=bg_lit_night(), fn=s6, h="Mensaje de mañana", sub="Fin de la serie"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 7 (FINAL): Llamaron tres veces… y esta vez abrí",
    thumb="ESTA VEZ ABRIÓ LA PUERTA",
    description="El final de «Mensaje de mañana». Con el nombre de Dani borrándose y el amanecer encima, Lucía corre al "
                "faro de Punta Gris: fuera amanece, pero dentro todos los móviles siguen parados en las 3:03. Gira la "
                "vieja llave y el faro vuelve a encenderse… A la noche siguiente llaman tres veces a la puerta. Esta vez "
                "abre. Y por fin entiende quién le mandó aquel primer mensaje. Capítulo 7 y último de esta historia "
                "original de misterio por entregas. Mañana empieza una serie nueva: ¡sígueme para no perdértela! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 7", "final",
          "mensaje de mañana", "faro", "bucle temporal", "hermano olvidado", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
