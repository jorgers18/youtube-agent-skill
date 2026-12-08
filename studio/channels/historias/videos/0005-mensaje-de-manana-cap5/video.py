"""MENSAJE DE MAÑANA · CAPÍTULO 5 — "El hueco".

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lucía vuelve a casa antes del
amanecer y sube al desván: dibujos de niño firmados "Marcos" y un álbum familiar en el que cada foto tiene un hueco
recortado junto a ella. Sus padres dicen no saber nada. Cliffhanger: Lucía ve a su madre escribir a escondidas en el
móvil: "Ha empezado a recordar." Sin violencia: solo misterio.

Continuity: Lucía, fonts, colours, hallway and rainy house from chapter 1; lighthouse and Marcos' look from chapter 2;
flashlight and dust from chapter 3; the future Lucía, the dawn sun and the mirror background from chapter 4 (imported by
path). New here: the parents (Elena and the father), the attic, children's drawings, the album with cut-out holes, the
dark kitchen and the mother's phone.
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
lucia, rain, wrap = c1.lucia, c1.rain, c1.wrap
PINK, VIOLET, CYAN, RED, GOLD, FONT = c1.PINK, c1.VIOLET, c1.CYAN, c1.RED, c1.GOLD, c1.FONT
lighthouse, MARCOS, SEPIA = c2.lighthouse, c2.MARCOS, c2.SEPIA
flashlight, dust_motes = c3.flashlight, c3.dust_motes
future_lucia, sun_rising, text_pop = c4.future_lucia, c4.sun_rising, c4.text_pop

TAG = "CAPÍTULO 5"

LINES = [
    "En el capítulo anterior, su propia voz del futuro le dio hasta el amanecer para encontrar a Marcos, su hermano.",
    "Lucía volvió a casa de madrugada y subió al desván, donde nadie entraba desde hacía años.",
    "Detrás de unas cajas encontró dibujos de niño. Un faro, una casa, dos hermanos. Todos firmados: Marcos.",
    "Y en el álbum familiar, cada foto tenía un hueco recortado. Siempre del mismo tamaño. Siempre junto a ella.",
    "Despertó a sus padres. Miraron los dibujos... y dijeron que no sabían de quién eran.",
    "Pero al volver a su cuarto vio a su madre en la cocina, escribiendo a escondidas: ha empezado a recordar.",
    "Continuará... ¡Sígueme para no perderte el capítulo seis!",
]

ORANGE = "#f4a261"
CRAYON = ("#e63946", "#f4a261", "#2a9d8f", "#3a86ff", "#ffb703")
MUM_HAIR = "#2b1d14"
ELENA = dict(skin="light", hair="short", haircol=MUM_HAIR, shirt="#6d597a", pants="#3d405b", shoes="#111")
PADRE = dict(skin="light", hair="short", haircol="#5c4033", shirt="#457b9d", pants="#22223b", shoes="#111")


# ---------------------------------------------------------------- characters (new in this chapter)
def madre(x, y, s=1.0, flip=False, tilt=0, **kw):
    """Elena, Lucía's mother: same rig as Lucía, dark hair to the shoulders, mauve jumper (reuse in chapter 6)."""
    tr = f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    back = f'<g transform="{tr}"><path d="M-126 -110 Q-140 20 -110 70 L110 70 Q140 20 126 -110 Z" fill="{MUM_HAIR}"/></g>'
    return back + person(x, y, s, flip=flip, tilt=tilt, **{**ELENA, **kw})


def padre(x, y, s=1.0, **kw):
    """Lucía's father: short brown hair, blue shirt."""
    return person(x, y, s, **{**PADRE, **kw})


# ---------------------------------------------------------------- new props
def drawing(x, y, s=1.0, rot=0, kind="faro", k=1.0, sign_glow=0.0):
    """A child's crayon drawing on a sheet of paper, signed "Marcos" in the corner."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s * (0.7 + 0.3 * k):.2f})" opacity="{k:.2f}">',
         '<rect x="-190" y="-150" width="380" height="300" fill="#000" opacity=".3" transform="translate(10,12)"/>',
         '<rect x="-190" y="-150" width="380" height="300" fill="#fdfaf0"/>']
    st = 'stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    if kind == "faro":
        o.append(f'<path d="M-40 90 L-20 -80 L20 -80 L40 90 Z" stroke="{CRAYON[0]}" {st}/>'
                 f'<path d="M-33 30 L33 30 M-27 -25 L27 -25" stroke="{CRAYON[0]}" {st}/>'
                 f'<path d="M-25 -80 L0 -115 L25 -80" stroke="{CRAYON[4]}" {st}/>'
                 f'<path d="M30 -95 L150 -130 M30 -90 L150 -60" stroke="{CRAYON[4]}" {st}/>'
                 f'<path d="M-170 100 Q-120 80 -70 100 T30 100 T130 100" stroke="{CRAYON[3]}" {st}/>')
    elif kind == "casa":
        o.append(f'<path d="M-100 90 L-100 -20 L100 -20 L100 90 Z" stroke="{CRAYON[1]}" {st}/>'
                 f'<path d="M-125 -15 L0 -110 L125 -15" stroke="{CRAYON[0]}" {st}/>'
                 f'<path d="M-20 90 L-20 30 L20 30 L20 90 M45 0 h35 v30 h-35 Z" stroke="{CRAYON[2]}" {st}/>'
                 f'<circle cx="130" cy="-100" r="26" stroke="{CRAYON[4]}" {st}/>')
    else:  # "hermanos": two stick children holding hands, the big one with long hair
        for cx, h, col in ((-55, 1.0, VIOLET), (55, 0.8, CRAYON[1])):
            o.append(f'<circle cx="{cx}" cy="{-60 * h:.0f}" r="{28 * h:.0f}" stroke="#333" {st}/>'
                     f'<path d="M{cx} {-32 * h:.0f} L{cx} {50 * h:.0f} M{cx} {50 * h:.0f} L{cx - 22} {100} '
                     f'M{cx} {50 * h:.0f} L{cx + 22} 100" stroke="{col}" {st}/>')
        o.append(f'<path d="M-55 -10 L55 -2" stroke="#333" {st}/>'
                 f'<path d="M-85 -60 Q-90 0 -75 20 M-25 -60 Q-20 0 -35 20" stroke="#6b3e26" {st}/>'
                 f'<path d="M-10 -130 q10 -14 20 0 q10 -14 20 0 l-20 22 Z" fill="{RED}"/>')
    if sign_glow > 0:
        o.append(f'<ellipse cx="105" cy="122" rx="95" ry="34" fill="{GOLD}" opacity="{0.45 * sign_glow:.2f}"/>')
    o.append(f'<text x="105" y="134" font-family="DejaVu Sans" font-style="italic" font-weight="bold" font-size="34" '
             f'fill="{CRAYON[3]}" text-anchor="middle">Marcos</text></g>')
    return "".join(o)


def album_photo(x, y, s=1.0, rot=0, hole=1.0, mark=0.0, scene=0):
    """Small family photo: little Lucía, and beside her a cut-out hole (where Marcos was). hole 0..1 shows the cut."""
    skies = ("#a8c5da", "#cdb4db", "#bde0fe", "#ffd6a5")
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         '<rect x="-150" y="-125" width="300" height="250" fill="#f8f4e3"/>',
         f'<rect x="-132" y="-108" width="264" height="190" fill="{skies[scene % 4]}"/>',
         '<rect x="-132" y="30" width="264" height="52" fill="#d4a373"/>']
    if scene == 0:
        o.append(lighthouse(95, 40, 0.25))
    elif scene == 1:
        o.append('<path d="M60 40 V-20 L95 -50 L130 -20 V40 Z" fill="#b5838d"/>')
    elif scene == 2:
        o.append('<circle cx="100" cy="-70" r="22" fill="#fff3b0"/>')
    else:
        o.append('<rect x="70" y="-60" width="16" height="100" fill="#6b4226"/><circle cx="78" cy="-70" r="40" fill="#52b788"/>')
    o.append(c2.kid_lucia(-60, 30, 0.17))
    o.append(f'<rect x="-132" y="-108" width="264" height="190" fill="{SEPIA}" opacity=".3"/>')
    if hole > 0:  # the cut-out: a dark rounded hole with a jagged white edge, always the same size
        o.append(f'<g opacity="{hole:.2f}"><rect x="-8" y="-70" width="80" height="140" rx="30" fill="#0d0a14" '
                 'stroke="#fff" stroke-width="6" stroke-dasharray="10 6"/></g>')
    if mark > 0:
        o.append(f'<rect x="-22" y="-84" width="108" height="168" rx="38" fill="none" stroke="{RED}" stroke-width="8" '
                 f'opacity="{mark:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def album(x, y, s=1.0, hole=1.0, mark=0.0, t=0.0):
    """Open family album, two photos per page, every one with the same hole next to Lucía."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-470" y="-400" width="940" height="800" rx="24" fill="#000" opacity=".35" transform="translate(16,20)"/>',
         '<rect x="-470" y="-400" width="940" height="800" rx="24" fill="#5a2a1b"/>',
         '<rect x="-445" y="-375" width="430" height="750" rx="10" fill="#f1e3c8"/>',
         '<rect x="15" y="-375" width="430" height="750" rx="10" fill="#efe0c2"/>',
         '<rect x="-15" y="-380" width="30" height="760" fill="#3d1c12"/>']
    pos = ((-230, -185, -3), (-230, 185, 2), (230, -185, 3), (230, 185, -2))
    for i, (px, py, r) in enumerate(pos):
        hk = max(0.0, min(1.0, hole * 4 - i))
        o.append(album_photo(px, py, 1.15, rot=r, hole=hk, mark=mark * (0.7 + 0.3 * math.sin(t * 6 + i)), scene=i))
    o.append('</g>')
    return "".join(o)


def mum_phone(x, y, s=1.0, typed="", cursor=True, t=0.0, glow=1.0):
    """The mother's phone seen over her shoulder: chat with an unknown contact, a message being typed."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         f'<ellipse cx="0" cy="0" rx="320" ry="410" fill="{CYAN}" opacity="{0.12 * glow:.2f}"/>',
         '<rect x="-160" y="-300" width="320" height="600" rx="46" fill="#111" stroke="#3a3a4a" stroke-width="6"/>',
         '<rect x="-142" y="-280" width="284" height="560" rx="32" fill="#0d1b2a"/>',
         f'<text x="-118" y="-232" {FONT} font-size="26" fill="#fff">5:12</text>',
         '<rect x="-142" y="-215" width="284" height="80" fill="#1b263b"/><circle cx="-92" cy="-175" r="28" fill="#6c757d"/>',
         f'<text x="-92" y="-164" {FONT} font-size="30" fill="#fff" text-anchor="middle">?</text>',
         f'<text x="-50" y="-166" {FONT} font-size="28" fill="#fff">Sin nombre</text>']
    if typed:
        words = typed.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) > 11 and cur:
                lines.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        if cursor and math.sin(t * 8) > 0:
            lines[-1] += "|"
        h = 40 + 40 * len(lines)
        o.append(f'<rect x="-128" y="-80" width="256" height="{h}" rx="24" fill="{VIOLET}"/>' + wrap(lines, -108, -32, 32))
    o.append('<rect x="-130" y="200" width="200" height="50" rx="25" fill="#1b263b"/>'
             f'<circle cx="105" cy="225" r="26" fill="{PINK}"/><path d="M95 213 L120 225 L95 237 Z" fill="#fff"/></g>')
    return "".join(o)


def ladder(x, y, s=1.0):
    """Folding attic ladder."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-110" y="-560" width="22" height="600" fill="#7f5539" transform="skewX(-8)"/>',
         '<rect x="88" y="-560" width="22" height="600" fill="#7f5539" transform="skewX(-8)"/>']
    for k in range(7):
        o.append(f'<rect x="-100" y="{-520 + k * 85}" width="200" height="16" fill="#9c6644" transform="skewX(-8)"/>')
    o.append('</g>')
    return "".join(o)


def box(x, y, w=220, h=170, col="#a47148", label=""):
    o = (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{col}" stroke="#5e3b1f" stroke-width="5"/>'
         f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="28" fill="#000" opacity=".15"/>'
         f'<rect x="{x - 18}" y="{y - h}" width="36" height="{h}" fill="#d9b88f" opacity=".6"/>')
    if label:
        o += f'<text x="{x}" y="{y - h / 2 + 12}" {FONT} font-size="26" fill="#3b2412" text-anchor="middle">{label}</text>'
    return o


# ---------------------------------------------------------------- new backgrounds
def bg_attic():
    """The attic: sloping roof beams, a round window with the moon, boxes under the eaves."""
    random.seed(57)
    o = ['<defs><radialGradient id="at" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#3a2a3f"/>'
         '<stop offset=".7" stop-color="#160f1c"/><stop offset="1" stop-color="#07050a"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#at)"/>',
         '<path d="M0 1150 L540 420 L1080 1150 L1080 0 L0 0 Z" fill="#0a070d"/>']
    for k in range(6):  # roof planks
        o.append(f'<line x1="{540 - k * 95}" y1="{420 + k * 128}" x2="{540 + k * 95}" y2="{420 + k * 128}" stroke="#4a3426" stroke-width="10" opacity=".55"/>')
    o.append('<path d="M0 1150 L540 420 L1080 1150" stroke="#5e3b1f" stroke-width="34" fill="none"/>')
    o.append('<circle cx="540" cy="760" r="95" fill="#0b132b" stroke="#5e3b1f" stroke-width="18"/>'
             '<circle cx="565" cy="735" r="34" fill="#f1faee"/><circle cx="580" cy="728" r="30" fill="#0b132b"/>'
             '<line x1="540" y1="665" x2="540" y2="855" stroke="#5e3b1f" stroke-width="10"/>'
             '<line x1="445" y1="760" x2="635" y2="760" stroke="#5e3b1f" stroke-width="10"/>')
    o.append('<path d="M470 850 L610 850 L780 1700 L300 1700 Z" fill="#a8dadc" opacity=".05"/>')
    o.append('<rect x="0" y="1650" width="1080" height="270" fill="#2a1d14"/>')
    for i in range(0, 1080, 135):
        o.append(f'<line x1="{i}" y1="1650" x2="{i}" y2="1920" stroke="#1a110b" stroke-width="5"/>')
    o.append(box(130, 1660, 200, 190) + box(150, 1475, 160, 120, "#8b5e34") + box(950, 1660, 220, 210, "#8b5e34"))
    for _ in range(18):  # cobwebs dust specks
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(1150, 1640)}" r="2" fill="#fff" opacity=".2"/>')
    return "".join(o)


def bg_attic_floor():
    """Close-up of the attic floor under the torch: warm circle of light over the boards."""
    o = ['<defs><radialGradient id="af" cx=".5" cy=".58" r=".55"><stop offset="0" stop-color="#7a5230"/>'
         '<stop offset=".55" stop-color="#3a2614"/><stop offset="1" stop-color="#0c0804"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#af)"/>']
    for k in range(13):
        o.append(f'<line x1="0" y1="{560 + k * 110}" x2="1080" y2="{540 + k * 110}" stroke="#000" stroke-width="5" opacity=".22"/>')
    for k in range(6):
        o.append(f'<circle cx="{150 + k * 160}" cy="{620 + (k * 271) % 1200}" r="6" fill="#000" opacity=".25"/>')
    return "".join(o)


def bg_parents_door():
    """Chapter 1's hallway, with the parents' door open and a warm lamp on."""
    return c1.bg_hallway(wall="#20183a", lamp="#ffd166", door="#4a3020", light_under=False) + (
        '<rect x="440" y="900" width="200" height="600" fill="#ffd166" opacity=".22"/>'
        '<circle cx="540" cy="1250" r="420" fill="#ffd166" opacity=".05"/>')


def bg_kitchen_dark():
    """Dark kitchen seen from the corridor: door frame on the left, worktop, a window still at night."""
    o = ['<defs><radialGradient id="kd" cx=".62" cy=".55" r=".6"><stop offset="0" stop-color="#18324a"/>'
         '<stop offset=".7" stop-color="#070d17"/><stop offset="1" stop-color="#020408"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#kd)"/>',
         '<rect x="560" y="560" width="360" height="300" rx="8" fill="#0b132b" stroke="#22303f" stroke-width="18"/>',
         '<line x1="740" y1="560" x2="740" y2="860" stroke="#22303f" stroke-width="12"/>']
    for k in range(6):
        o.append(f'<rect x="{240 + k * 140}" y="980" width="120" height="130" rx="6" fill="#0f1a26" stroke="#1d2a38" stroke-width="5"/>')
    o.append('<rect x="200" y="1420" width="880" height="40" fill="#24313f"/>'
             '<rect x="200" y="1460" width="880" height="460" fill="#0e1720"/>')
    for k in range(5):
        o.append(f'<rect x="{230 + k * 170}" y="1500" width="150" height="380" rx="6" fill="none" stroke="#1d2a38" stroke-width="5"/>')
    o.append('<rect x="0" y="0" width="200" height="1920" fill="#050608"/><rect x="185" y="0" width="30" height="1920" fill="#2b2238"/>')
    return "".join(o)


def bg_house_attic_rain():
    """Chapter 1's rainy house, with the little attic window lit."""
    return c1.bg_house_rain() + (
        '<circle cx="540" cy="960" r="70" fill="#ffd166" opacity=".15"/>'
        '<circle cx="540" cy="960" r="30" fill="#ffd166" opacity=".85"/>'
        '<line x1="540" y1="930" x2="540" y2="990" stroke="#1b1035" stroke-width="6"/>'
        '<line x1="510" y1="960" x2="570" y2="960" stroke="#1b1035" stroke-width="6"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: the future Lucía, the rising sun and MARCOS
    tm = wt(W, "Marcos", D * 0.75)
    o = [sun_rising(540, 1750, min(1.0, t / D), t)]
    o.append(f'<rect x="0" y="1750" width="1080" height="170" fill="#0b2545"/>')
    o.append(future_lucia(540, 1500, 0.65, k=ease(t / 0.8), t=t, face="sad", hands=((-140, 160), (150, 160))))
    o.append(f'<text x="540" y="700" {FONT} font-size="48" fill="#fff" opacity=".85" text-anchor="middle">HASTA EL AMANECER</text>')
    if t >= tm:
        o.append(text_pop("MARCOS", 540, 860, ease((t - tm) / 0.4), size=160, fill=ORANGE))
    return "".join(o)


def s1(t, a, W, D):  # the attic: Lucía climbs the ladder with the torch; dust everywhere
    td = wt(W, "desván", D * 0.5)
    up = ease((t - td) / 0.9) if t >= td else 0
    o = [ladder(540, 1700, 1.0)]
    o.append(lucia(540, int(1900 - 340 * up), 0.62, face="shock" if up > 0.6 else "sad",
                   hands=((-150, 140), (170, -40))))
    o.append(flashlight(540 + int(0.62 * 170), int(1900 - 340 * up + 0.62 * -40), 0.9, ang=-70,
                        flick=0.75 + 0.25 * math.sin(t * 13)))
    o.append(dust_motes(t, seed=9, n=50))
    return "".join(o)


def s2(t, a, W, D):  # the drawings appear one by one (faro / casa / hermanos); the signature glows on "Marcos"
    tf, tc, th, tm = (wt(W, "faro", D * 0.35), wt(W, "casa", D * 0.48), wt(W, "hermanos", D * 0.6),
                      wt(W, "Marcos", D * 0.88))
    sg = (0.6 + 0.4 * math.sin(t * 7)) if t >= tm else 0.0
    o = []
    for (x, y, r, kind, ts) in ((300, 820, -8, "faro", tf), (780, 1080, 6, "casa", tc), (420, 1380, -3, "hermanos", th)):
        if t >= ts:
            o.append(drawing(x, y, 1.05, rot=r, kind=kind, k=ease((t - ts) / 0.4), sign_glow=sg))
    o.append(box(880, 1650, 260, 200) + box(150, 1700, 220, 160, "#8b5e34"))
    if t >= tm:
        o.append(text_pop("MARCOS", 540, 1640, ease((t - tm) / 0.4), size=130, fill=ORANGE))
    return "".join(o)


def s3(t, a, W, D):  # the album: holes cut out one by one on "hueco"; red marks on "junto"
    th, tj = wt(W, "hueco", D * 0.35), wt(W, "junto", D * 0.85)
    hole = min(1.0, (t - th) / 1.2) if t >= th else 0
    mark = ease((t - tj) / 0.4) if t >= tj else 0
    o = [album(540, 1180, 1.0, hole=hole, mark=mark, t=t)]
    if t >= tj:
        o.append(text_pop("SIEMPRE JUNTO A ELLA", 540, 1700, mark, size=70, fill=PINK))
    return "".join(o)


def s4(t, a, W, D):  # the parents in the doorway look at the drawing and shake their heads; mum glances away
    tn = wt(W, "sabían", D * 0.75)
    shake = 8 * math.sin(t * 9) if t >= tn else 0
    o = [padre(390, 1650, 0.6, face="sad" if t >= tn else "shock", tilt=shake, hands=((-150, 170), (150, 170))),
         madre(690, 1650, 0.6, face="sad", flip=True, tilt=-shake, hands=((-140, 60), (150, 170)))]
    if t >= tn:  # a tiny nervous drop on the mother
        o.append(f'<path d="M790 1500 q14 24 0 34 q-14 -10 0 -34 Z" fill="{CYAN}" opacity="{ease((t - tn) / 0.4):.2f}"/>')
    o.append(lucia(160, 1820, 0.5, face="sad", hands=((-120, 160), (170, -60))))
    o.append(drawing(270, 1370, 0.42, rot=-10, kind="hermanos"))
    if t >= tn:
        o.append(text_pop("«NO SABEMOS NADA»", 540, 820, ease((t - tn) / 0.4), size=80, fill="#fff"))
    return "".join(o)


def s5(t, a, W, D):  # cliffhanger: Lucía peeks from the corridor; mum types in the dark; red pulse on "recordar"
    te, tr = wt(W, "escondidas", D * 0.6), wt(W, "recordar", D * 0.92)
    msg = "Ha empezado a recordar."
    if t < te:
        typed = ""
    elif t < tr:
        typed = msg[:max(1, int(len(msg) * 0.6 * (t - te) / max(0.3, tr - te)))]
    else:
        typed = msg[:min(len(msg), int(len(msg) * 0.6) + int((t - tr) * 30))]
    o = [madre(720, 1700, 0.6, face="sad", flip=True, hands=((-120, 20), (130, 20)))]
    o.append(f'<circle cx="720" cy="1520" r="150" fill="{CYAN}" opacity="{0.10 + 0.04 * math.sin(t * 3):.2f}"/>')
    o.append(lucia(170, 1780, 0.5, face="shock" if t >= tr else "sad", hands=((-120, 160), (140, 160))))
    o.append(mum_phone(640, 920, 0.95 if t >= te else 0.75, typed=typed, cursor=t < tr + 1.2, t=t))
    if t >= tr:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.35 - (t - tr) * 0.8):.2f}"/>')
    return "".join(o)


def s6(t, a, W, D):  # CTA: the house in the rain; the attic window glows; "CONTINUARÁ..."
    k = ease(t / 0.5)
    return rain(t, 15, 70, 0.3) + text_pop("CONTINUARÁ...", 540, 1730, k, size=96, fill=PINK)


SCENES = [
    dict(bg=c4.bg_dawn_sea(), fn=s0, h="En el capítulo anterior...", sub="Encuentra a Marcos"),
    dict(bg=bg_attic(), fn=s1, h="El desván", sub="...nadie subía desde hacía años"),
    dict(bg=bg_attic_floor(), fn=s2, h="Dibujos de niño"),
    dict(bg=c2.bg_photo_red(), fn=s3, h="El álbum familiar", sub="Siempre falta alguien"),
    dict(bg=bg_parents_door(), fn=s4, h="Sus padres no saben nada...", sub="...¿o sí?"),
    dict(bg=bg_kitchen_dark(), fn=s5, h="A escondidas"),
    dict(bg=bg_house_attic_rain(), fn=s6, h="Mensaje de mañana", sub="Capítulo 6, muy pronto"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 5: Alguien recortó a mi hermano",
    thumb="ALGUIEN LO RECORTÓ DE TODAS LAS FOTOS",
    description="Con el plazo del amanecer encima, Lucía sube al desván de su casa y encuentra dibujos de niño firmados "
                "«Marcos» y un álbum familiar en el que cada foto tiene un hueco recortado, siempre junto a ella. Sus "
                "padres dicen no saber nada… pero de madrugada Lucía ve a su madre escribir a escondidas: «Ha empezado a "
                "recordar». Capítulo 5 de «Mensaje de mañana», una historia original de misterio por entregas. ¿A quién "
                "le escribe la madre? Te leo en comentarios. "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 5", "mensaje de mañana",
          "desván", "fotos familiares", "secreto familiar", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
