"""HISTORIA COMPLETA — "Compró una foto antigua… y sale él en ella". Ficción original de un solo Short
(CRECIMIENTO.md §12-17). Formato corto: 25-30 s, 6 frases, sin presentaciones, sin el Edificio en la voz.

Daniel compra en el rastro la foto de una boda de los años sesenta: al fondo, un chico con su cara y su mismo
lunar; detrás, a lápiz, «Daniel, no me olvides». Giro: es su abuelo (también Daniel), al que nunca conoció; la
única foto de la boda de su abuela, perdida en una mudanza hace sesenta años.

Ganchos candidatos:
  1. "Compró una foto antigua… y sale él en ella."  <- elegido (imposible, personal, objeto)
  2. "En una foto de hace sesenta años… sale su cara."
  3. "Alguien escribió su nombre detrás de una foto de 1962."
Bucle: acaba con la foto enmarcada en casa de la abuela; empieza con la foto en el puesto del rastro.
"""
import math
from art import person, toon
from core import ease, wt

SUBS = 27

TAG = "HISTORIA COMPLETA"

LINES = [
    "Compró una foto antigua… y sale él en ella.",
    "Una boda de los años sesenta, del rastro: al fondo, un chico con su cara y su mismo lunar.",
    "Detrás, a lápiz: «Daniel, no me olvides»… y él se llama Daniel.",
    "Se la enseña a su abuela, y ella se echa a llorar.",
    "Es su abuelo, al que nunca conoció: la única foto de su boda, perdida hace sesenta años.",
    "¿A quién te pareces tú? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
SEPIA = "#c9a66b"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
DANI = dict(skin="light", hair="slick", haircol="#3b2414", shirt="#e76f51", pants="#264653", shoes="#111")


def mole(x, y, s):
    """Dani's mole on the right cheek (the clue shared with the photo)."""
    return f'<circle cx="{x + 60 * s:.0f}" cy="{y - 48 * s:.0f}" r="{max(3, 9 * s):.0f}" fill="#3b2414"/>'


def dani(x, y, s=1.0, **kw):
    """y = floor. Protagonist wrapped in toon + his mole."""
    top = y - 430 * s
    return toon(person(x, top, s, **{**DANI, **kw})) + mole(x, top, s)


def grandma(x, y, s=1.0, face="sad", flip=False):
    top = y - 430 * s
    return toon(person(x, top, s, skin="light", hair="curly", haircol="#d9d9d9", shirt="#6a4c93", pants="#3d3d5c",
                       shoes="#222", face=face, glasses=True, flip=flip))


# ---------------------------------------------------------------- helpers
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def end_bar(t, D, subs=None, goal=50):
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


def dust(t, n=14, seed=3, col="#fff3d6"):
    o = []
    for i in range(n):
        ph = (t * 0.08 + i * 0.137 + seed * 0.05) % 1.0
        x = (i * 173 + seed * 59) % 1080 + 30 * math.sin(t * 0.7 + i)
        y = 1700 - 1500 * ph
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 + i % 3}" fill="{col}" opacity="{0.5 * math.sin(ph * math.pi):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def old_photo(x, y, s, t, rot=0, circle=0.0, back=False):
    """Sepia wedding photo 1962: couple in front, a boy with Dani's face (and mole) at the back.
    circle>0 draws a red ring around the boy. back=True shows the pencil inscription."""
    if back:
        inner = ('<rect x="-300" y="-380" width="600" height="760" rx="10" fill="url(#c45pb)"/>'
                 '<path d="M-260 -340 L260 -340" stroke="#b08d57" stroke-width="3"/>'
                 '<text x="0" y="-40" font-family="DejaVu Serif" font-style="italic" font-size="58" fill="#4a3b2a" '
                 'text-anchor="middle">Daniel,</text>'
                 '<text x="0" y="50" font-family="DejaVu Serif" font-style="italic" font-size="58" fill="#4a3b2a" '
                 'text-anchor="middle">no me olvides</text>'
                 '<text x="0" y="200" font-family="DejaVu Serif" font-size="40" fill="#6b5640" text-anchor="middle">1962</text>'
                 '<circle cx="200" cy="300" r="40" fill="#b08d57" opacity=".35"/>')
    else:
        boy = person(170, -200, 0.42, skin="light", hair="slick", haircol="#3b2414", shirt="#8a6e4b", pants="#5a4630",
                     face="smile")
        bride = person(-100, -70, 0.6, skin="light", hair="curly", haircol="#5a4630", shirt="#f4ecd8", pants="#f4ecd8",
                       face="joy")
        groom = person(40, -80, 0.62, skin="light", hair="short", haircol="#3b2414", shirt="#4a3b2a", pants="#3a2e20",
                       face="joy")
        inner = ('<rect x="-300" y="-380" width="600" height="760" rx="10" fill="#f4ecd8"/>'
                 '<rect x="-270" y="-350" width="540" height="620" fill="url(#c45ph)"/>'
                 '<path d="M-270 60 Q0 20 270 70 L270 270 L-270 270Z" fill="#a88a5f"/>'
                 '<rect x="-250" y="-330" width="90" height="300" fill="#b8996a"/><rect x="170" y="-330" width="80" height="260" fill="#b8996a"/>'
                 f'<g filter="url(#c45sp)">{boy}{mole(170, -200, 0.42)}{groom}{bride}</g>'
                 '<path d="M-40 -60 q-50 40 -20 90 q30 -30 20 -90z" fill="#fff" opacity=".7"/>'
                 '<rect x="-270" y="-350" width="540" height="620" fill="#704214" opacity=".18"/>'
                 '<path d="M220 -350 L270 -300 L270 -350Z" fill="#e0d2b4"/>'
                 '<text x="0" y="335" font-family="DejaVu Serif" font-style="italic" font-size="40" fill="#6b5640" '
                 'text-anchor="middle">1962</text>')
        if circle > 0:
            r = 80 + 6 * math.sin(t * 6)
            inner += (f'<circle cx="170" cy="-240" r="{r:.0f}" fill="none" stroke="{RED}" stroke-width="12" '
                      f'stroke-dasharray="{520 * circle:.0f} 600"/>')
    g = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
         '<defs><linearGradient id="c45ph" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8d7b0"/>'
         '<stop offset="1" stop-color="#b8996a"/></linearGradient>'
         '<linearGradient id="c45pb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1e4c3"/>'
         '<stop offset="1" stop-color="#cdb485"/></linearGradient>'
         '<filter id="c45sp"><feColorMatrix type="matrix" values=".39 .77 .19 0 0 .35 .69 .17 0 0 .27 .53 .13 0 0 0 0 0 1 0"/></filter></defs>'
         '<rect x="-290" y="-360" width="600" height="760" rx="10" fill="rgba(0,0,0,.4)" transform="translate(18,22)"/>'
         + inner + '</g>')
    return toon(g)


def stall(y=1500):
    """Flea-market stall: striped awning, table with boxes of old photos, a lamp and a vase."""
    return toon('<g>'
                '<defs><linearGradient id="c45tb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d6748"/>'
                '<stop offset="1" stop-color="#4a3220"/></linearGradient></defs>'
                + "".join(f'<path d="M{i * 135} 180 L{i * 135 + 135} 180 L{i * 135 + 120} 320 L{i * 135 + 15} 320Z" '
                          f'fill="{"#e63946" if i % 2 else "#f1faee"}"/>' for i in range(8))
                + f'<rect x="40" y="{y}" width="1000" height="60" rx="10" fill="url(#c45tb)"/>'
                f'<rect x="80" y="{y + 60}" width="40" height="360" fill="#4a3220"/><rect x="960" y="{y + 60}" width="40" height="360" fill="#4a3220"/>'
                f'<rect x="90" y="{y - 130}" width="220" height="130" rx="8" fill="#a47551"/>'
                + "".join(f'<rect x="{110 + i * 45}" y="{y - 170 + (i % 2) * 14}" width="40" height="60" fill="#e8d7b0" '
                          f'stroke="#6b5640" stroke-width="3" transform="rotate({-8 + i * 4} {130 + i * 45} {y - 140})"/>' for i in range(4))
                + f'<path d="M820 {y} L860 {y - 150} L900 {y}Z" fill="#2a9d8f"/><ellipse cx="860" cy="{y - 170}" rx="70" ry="40" fill="#e9c46a"/>'
                f'<path d="M700 {y} q-30 -80 0 -140 q30 60 0 140z" fill="#6d597a"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_market():
    return ('<defs><linearGradient id="c45sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb4a2"/>'
            '<stop offset="1" stop-color="#ffe5d9"/></linearGradient>'
            '<linearGradient id="c45gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b08968"/>'
            '<stop offset="1" stop-color="#6f4e37"/></linearGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#c45sk)"/>'
            '<circle cx="860" cy="420" r="110" fill="#fff1c1" opacity=".8"/>'
            + "".join(f'<rect x="{i * 180 - 20}" y="{700 - (i * 53) % 160}" width="170" height="{600 + (i * 53) % 160}" '
                      f'fill="{["#d4a373", "#ccd5ae", "#e9edc9", "#faedcd"][i % 4]}" opacity=".75"/>' for i in range(7))
            + "".join(f'<rect x="{i * 180 + 30}" y="{800 - (i * 53) % 160}" width="50" height="70" fill="#6b705c" opacity=".6"/>' for i in range(7))
            + '<rect x="0" y="1300" width="1080" height="620" fill="url(#c45gr)"/>'
            + "".join(f'<line x1="0" y1="{1350 + i * 110}" x2="1080" y2="{1340 + i * 110}" stroke="#5c4033" stroke-width="4"/>' for i in range(6)))


def bg_home(warm=True):
    c = ("#5e3a2e", "#a0695a") if warm else ("#1d1b2f", "#3b3558")
    return (f'<defs><linearGradient id="c45hm{int(warm)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c[0]}"/>'
            f'<stop offset="1" stop-color="{c[1]}"/></linearGradient>'
            '<radialGradient id="c45lp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd58a" stop-opacity=".6"/>'
            '<stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#c45hm{int(warm)})"/>'
            # far: wallpaper stripes, frames
            + "".join(f'<rect x="{i * 90}" y="0" width="30" height="1500" fill="#000" opacity=".06"/>' for i in range(12))
            + '<rect x="120" y="330" width="170" height="220" fill="#e8d7b0" stroke="#6b4f3a" stroke-width="14"/>'
            '<rect x="800" y="300" width="160" height="200" fill="#d4c29a" stroke="#6b4f3a" stroke-width="14"/>'
            '<circle cx="880" cy="390" r="40" fill="#a68a64"/>'
            # mid: lamp glow, sideboard
            '<circle cx="900" cy="900" r="300" fill="url(#c45lp)"/>'
            '<path d="M860 760 L940 760 L970 860 L830 860Z" fill="#e9c46a"/><rect x="893" y="860" width="14" height="300" fill="#6b4f3a"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#3e2a20"/>'
            + "".join(f'<line x1="0" y1="{1540 + i * 90}" x2="1080" y2="{1540 + i * 90}" stroke="#2b1d14" stroke-width="4"/>' for i in range(5))
            # near: rug
            + '<ellipse cx="540" cy="1860" rx="520" ry="90" fill="#9d0208" opacity=".55"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: big sign from frame 0 + the photo with the circled boy
    return (dust(t) + old_photo(540, 1300, 0.95 + 0.01 * math.sin(t * 2), t, rot=-3 + math.sin(t), circle=1.0)
            + banner("¿ES ÉL?", 470, 190, GOLD) + banner("FOTO DE 1962", 640, 100, "#fff"))


def s1(t, a, W, D):  # flea market: the boy with his face and his mole
    tl = wt(W, "lunar", D * 0.7)
    o = [stall(1380), dani(300, 1900, 1.5, face="shock", tilt=1.5 * math.sin(t * 2)),
         old_photo(790, 1060, 0.55, t, rot=6, circle=ease((t - tl) / 0.6) if t >= tl else 0)]
    o.append(text_pop("EL RASTRO", 540, 420, ease(t / 0.3), size=110, fill=GOLD))
    if t >= tl:
        o.append(text_pop("¡SU MISMO LUNAR!", 540, 560, ease((t - tl) / 0.3), size=88, fill=PINK))
    return "".join(o)


def s2(t, a, W, D):  # the back: "Daniel, no me olvides"
    td = wt(W, "llama", D * 0.7)
    o = [old_photo(540, 1180, 1.05 + 0.01 * math.sin(t * 2), t, rot=2 * math.sin(t * 0.8), back=True)]
    o.append(text_pop("DETRÁS, A LÁPIZ", 540, 380, ease(t / 0.3), size=92, fill=GOLD))
    if t >= td:
        o.append(text_pop("ÉL SE LLAMA DANIEL", 540, 1760, ease((t - td) / 0.3), size=78, fill=CYAN))
    return "".join(o)


def s3(t, a, W, D):  # shows it to his grandmother; she cries
    tc = wt(W, "llorar", D * 0.6)
    o = [dani(260, 1880, 1.25, face="smile"), grandma(790, 1880, 1.2, face="sad" if t >= tc else "smile", flip=True),
         old_photo(520, 1150, 0.32, t, rot=-8)]
    o.append(text_pop("SU ABUELA", 540, 420, ease(t / 0.3), size=120, fill=GOLD))
    if t >= tc:
        o.append(text_pop("…Y LLORA", 540, 560, ease((t - tc) / 0.3), size=96, fill=CYAN))
    return "".join(o)


def s4(t, a, W, D):  # twist: it's his grandfather
    tb = wt(W, "abuelo", 0.3)
    tp = wt(W, "perdida", D * 0.7)
    o = [old_photo(540, 1200, 1.0 + 0.02 * ease(t / D), t, rot=0, circle=1.0)]
    if t >= tb:
        o.append(text_pop("¡SU ABUELO!", 540, 420, ease((t - tb) / 0.3), size=140, fill=GOLD))
    if t >= tp:
        o.append(text_pop("PERDIDA 60 AÑOS", 540, 1790, ease((t - tp) / 0.3), size=84, fill=GREEN))
    return "".join(o)


def s5(t, a, W, D):  # loop: framed photo at grandma's + question + follow
    frame = toon('<g><rect x="330" y="880" width="420" height="520" rx="14" fill="#8d6748"/>'
                 '<rect x="345" y="895" width="390" height="490" fill="#5c4033"/></g>')
    o = [frame, old_photo(540, 1140, 0.58, t), grandma(880, 1900, 0.9, face="joy", flip=True),
         dani(200, 1900, 0.9, face="joy"),
         text_pop("¿A QUIÉN", 540, 360, ease(t / 0.3), size=100, fill=GOLD),
         text_pop("TE PARECES TÚ?", 540, 480, ease(t / 0.3), size=96, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=110, fill="#fff")]
    o.append(end_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_market(), fn=s0),
    dict(bg=bg_market(), fn=s1),
    dict(bg=bg_home(False), fn=s2),
    dict(bg=bg_home(), fn=s3),
    dict(bg=bg_home(False), fn=s4),
    dict(bg=bg_home(), fn=s5),
]

META = dict(
    title="Compró una foto antigua… y sale él en ella",
    thumb="SU CARA EN 1962",
    description="Daniel compra en el rastro la foto de una boda de los años sesenta. Al fondo, un chico con su cara y su "
                "mismo lunar. Detrás, a lápiz: «Daniel, no me olvides». Historia completa con giro final, en un solo "
                "vídeo. Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "foto antigua", "rastro", "abuelos", "parecido", "historia de misterio", "historias cortas",
          "historia emotiva", "ficción", "shorts"],
    pinned="¿A quién te pareces tú? Te leo. Esta noche, otra historia. Comenta y tu nombre puede salir en un buzón",
    related="Vive solo… y alguien le hace fotos mientras duerme",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Daniel, su abuela y su abuelo); sin personas ni casos reales", "—",
     "no requiere verificación"),
]
