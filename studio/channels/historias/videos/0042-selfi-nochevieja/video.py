"""HISTORIA COMPLETA — "Se hizo un selfi solo… y detrás alguien brindaba". Ficción original de un solo Short
(CRECIMIENTO.md §12-16), para Nochevieja (31/12/2026). Formato corto: 25-30 s, 6 frases, sin el Edificio en la voz.

Pablo cena solo en Nochevieja y se hace un selfi con las uvas. En la foto, detrás de él, una mujer levanta una copa…
en su salón vacío. Amplía: está al otro lado del cristal. Giro: en el piso de enfrente, una señora que también cena
sola lleva tres Nocheviejas brindando con él desde su ventana, sin que él lo sepa. Inquietante y lógico.

Ganchos candidatos:
  1. "Se hizo un selfi solo… y detrás alguien brindaba."  <- elegido (imposible, personal, fecha del día)
  2. "Cenó solo en Nochevieja… y en la foto son dos."
  3. "En su selfi de Nochevieja sale una mujer que no estaba."
Bucle: acaba con las dos ventanas brindando a las 00:00; empieza con el mismo salón y la ventana oscura.
"""
import math
from art import person, toon
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra final

TAG = "HISTORIA COMPLETA"

LINES = [
    "Se hizo un selfi solo… y detrás alguien brindaba.",
    "Nochevieja. Pablo cena solo y se hace una foto con las uvas.",
    "En la foto, detrás de él, una mujer levanta una copa. En su salón vacío.",
    "Amplía la foto: está al otro lado del cristal.",
    "Se asoma. En el piso de enfrente, una señora sola le saluda: lleva tres Nocheviejas brindando con él sin que él lo sepa.",
    "¿Con quién brindarás esta noche? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
MONO = 'font-family="DejaVu Sans Mono" font-weight="bold"'
PABLO = dict(skin="tan", hair="curly", haircol="#2b1d14", shirt="#9d0208", pants="#22223b", shoes="#111")
SENORA = dict(skin="light", hair="curly", haircol="#d9d9d9", shirt="#7b2cbf", pants="#3c096c", shoes="#111")


def pablo(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**PABLO, **kw})  # y = suelo


def senora(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**SENORA, **kw})  # y = suelo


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
def fireworks(t, n=4, ytop=200, h=500):
    o = []
    for i in range(n):
        ph = (t * 0.5 + i / n) % 1.0
        cx, cy = 150 + (i * 271) % 800, ytop + (i * 137) % h
        r = 30 + 170 * ph
        col = (GOLD, PINK, CYAN, GREEN)[i % 4]
        o.append("".join(f'<line x1="{cx + r * 0.5 * math.cos(a):.0f}" y1="{cy + r * 0.5 * math.sin(a):.0f}" '
                         f'x2="{cx + r * math.cos(a):.0f}" y2="{cy + r * math.sin(a):.0f}" stroke="{col}" stroke-width="7" '
                         f'stroke-linecap="round" opacity="{1 - ph:.2f}"/>' for a in [k * math.pi / 6 for k in range(12)]))
    return "".join(o)


def glass(x, y, s, tilt=0):
    """Champagne flute with gradient, bubbles and shine."""
    return toon(f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">'
                '<defs><linearGradient id="b42cv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/>'
                '<stop offset="1" stop-color="#e09f3e"/></linearGradient></defs>'
                '<path d="M-40 -120 L40 -120 L30 10 Q0 30 -30 10 Z" fill="#e8f1f8" opacity=".55"/>'
                '<path d="M-34 -80 L34 -80 L28 6 Q0 24 -28 6 Z" fill="url(#b42cv)"/>'
                '<circle cx="-8" cy="-40" r="5" fill="#fff"/><circle cx="10" cy="-20" r="4" fill="#fff"/>'
                '<circle cx="2" cy="-60" r="3" fill="#fff"/>'
                '<rect x="-5" y="20" width="10" height="90" fill="#e8f1f8"/><ellipse cx="0" cy="112" rx="40" ry="10" fill="#e8f1f8"/>'
                '<path d="M-30 -110 L-22 0" stroke="#fff" stroke-width="5" opacity=".7"/></g>')


def grapes_bowl(x, y, s):
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<defs><radialGradient id="b42gr" cx=".35" cy=".3" r=".7"><stop offset="0" stop-color="#d8f3a0"/>'
                '<stop offset="1" stop-color="#6a994e"/></radialGradient></defs>'
                + "".join(f'<circle cx="{-60 + (i % 4) * 40 + (i // 4) * 20}" cy="{-20 - (i // 4) * 34}" r="22" fill="url(#b42gr)"/>'
                          for i in range(12))
                + '<path d="M-110 0 L110 0 Q100 80 0 90 Q-100 80 -110 0 Z" fill="#f8f9fa"/>'
                '<path d="M-110 0 L110 0" stroke="#ced4da" stroke-width="8"/>'
                '<path d="M-80 20 Q-60 60 -20 70" stroke="#fff" stroke-width="6" fill="none"/></g>')


def clock(x, y, s=1.0, txt="23:59"):
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<rect x="-200" y="-90" width="400" height="180" rx="24" fill="#0b0b0f" stroke="#495057" stroke-width="8"/>'
                f'<text x="0" y="45" {MONO} font-size="120" fill="{RED}" text-anchor="middle">{txt}</text></g>')


def selfie(x, y, s, t, ghost=1.0, zoom=False):
    """The selfie: Pablo big in front, dark window behind with a woman raising a glass (reflection-like)."""
    inner = ('<rect x="-330" y="-470" width="660" height="940" fill="#1b1b3a"/>'
             '<rect x="-280" y="-430" width="560" height="560" fill="#0a1128" stroke="#495057" stroke-width="12"/>'
             '<rect x="-8" y="-430" width="16" height="560" fill="#495057"/>'
             + "".join(f'<rect x="{-260 + i * 90}" y="{-250 + (i * 53) % 120}" width="60" height="80" fill="#ffd166" opacity=".35"/>'
                       for i in range(6))
             + f'<g opacity="{ghost * (0.75 + 0.1 * math.sin(t * 3)):.2f}">'
             '<ellipse cx="150" cy="-230" rx="46" ry="54" fill="#cdb4db"/><path d="M98 -240 Q150 -330 202 -240 L210 -150 L90 -150 Z" '
             'fill="#e5e5e5" opacity=".8"/><rect x="100" y="-170" width="100" height="160" rx="30" fill="#7b2cbf"/>'
             '<path d="M200 -150 L250 -260" stroke="#cdb4db" stroke-width="22" stroke-linecap="round"/>'
             '<path d="M236 -320 L270 -320 L262 -262 L244 -262 Z" fill="#ffd166"/></g>'
             '<ellipse cx="-90" cy="150" rx="150" ry="170" fill="#d9a066"/>'
             '<path d="M-240 120 Q-90 -90 60 120 Q-90 0 -240 120" fill="#2b1d14"/>'
             '<ellipse cx="-140" cy="150" rx="18" ry="22" fill="#fff"/><ellipse cx="-40" cy="150" rx="18" ry="22" fill="#fff"/>'
             '<circle cx="-136" cy="154" r="10" fill="#2b1d14"/><circle cx="-36" cy="154" r="10" fill="#2b1d14"/>'
             '<path d="M-140 220 Q-90 260 -40 220" stroke="#222" stroke-width="8" fill="none"/>'
             '<path d="M-330 470 Q-90 300 150 470 Z" fill="#9d0208"/>')
    frame = (f'<g transform="translate({x},{y}) scale({s})">'
             '<rect x="-350" y="-490" width="700" height="980" rx="20" fill="#fff"/>' + inner
             + (f'<circle cx="160" cy="-240" r="150" fill="none" stroke="{GOLD}" stroke-width="14"/>'
                f'<path d="M265 -135 L360 -40" stroke="{GOLD}" stroke-width="26" stroke-linecap="round"/>' if zoom else "")
             + '</g>')
    return toon(frame)


# ---------------------------------------------------------------- backgrounds (three planes + gradients)
def bg_salon(lights=True):
    garland = "".join(f'<circle cx="{40 + i * 80}" cy="{230 + 30 * math.sin(i)}" r="12" fill="{(GOLD, PINK, CYAN)[i % 3]}"/>'
                      for i in range(13)) if lights else ""
    return ('<defs><linearGradient id="b42wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1e3f"/>'
            '<stop offset="1" stop-color="#4a3060"/></linearGradient>'
            '<linearGradient id="b42fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c3d2e"/>'
            '<stop offset="1" stop-color="#2b1a12"/></linearGradient>'
            '<radialGradient id="b42lp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd166" stop-opacity=".35"/>'
            '<stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#b42wl)"/>'
            # far: big dark window with the building across
            '<rect x="560" y="320" width="440" height="700" fill="#0a1128" stroke="#6c757d" stroke-width="16"/>'
            '<rect x="600" y="420" width="360" height="600" fill="#161b33"/>'
            + "".join(f'<rect x="{620 + (i % 3) * 115}" y="{450 + (i // 3) * 140}" width="90" height="100" '
                      f'fill="{"#ffd166" if i in (4,) else "#232a4d"}" opacity="{.8 if i == 4 else 1}"/>' for i in range(12))
            + '<rect x="772" y="320" width="16" height="700" fill="#6c757d"/>'
            f'{garland}'
            # mid: table
            '<rect x="0" y="1580" width="1080" height="340" fill="url(#b42fl)"/>'
            '<circle cx="200" cy="700" r="320" fill="url(#b42lp)"/>'
            '<rect x="-20" y="1380" width="1120" height="60" rx="10" fill="#8d6748"/>'
            '<rect x="-20" y="1350" width="1120" height="40" fill="#f8f9fa"/>'
            '<path d="M-20 1390 q60 30 120 0 q60 30 120 0 q60 30 120 0 q60 30 120 0 q60 30 120 0 q60 30 120 0 q60 30 120 0 q60 30 120 0 q60 30 120 0 V1420 H-20z" fill="#e9ecef"/>'
            # near: blurred plant leaf in the corner
            '<path d="M1080 1920 Q900 1700 1080 1500 Z" fill="#1b4332" opacity=".9"/>')


def bg_street_night():
    """View from Pablo's window: narrow street, building across with one lit window, snow-free winter night."""
    return ('<defs><linearGradient id="b42sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
            '<stop offset="1" stop-color="#240046"/></linearGradient>'
            '<linearGradient id="b42bd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3d405b"/>'
            '<stop offset="1" stop-color="#22223b"/></linearGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#b42sk)"/>'
            '<rect x="60" y="300" width="960" height="1620" fill="url(#b42bd)"/>'
            + "".join(f'<rect x="{120 + (i % 3) * 310}" y="{360 + (i // 3) * 420}" width="220" height="300" fill="#141a33" '
                      f'stroke="#4a4e69" stroke-width="8"/>' for i in range(12) if i != 4)
            + '<rect x="250" y="700" width="580" height="620" fill="#ffd166" opacity=".22"/>'
            # near: Pablo's window frame
            '<rect x="0" y="0" width="1080" height="70" fill="#111"/><rect x="0" y="1850" width="1080" height="70" fill="#111"/>'
            '<rect x="0" y="0" width="60" height="1920" fill="#111"/><rect x="1020" y="0" width="60" height="1920" fill="#111"/>')


def window_lit(t):
    """The lit window across the street (mid plane) with frame, curtain and warm light."""
    return toon('<g><defs><radialGradient id="b42wn" cx=".5" cy=".55" r=".7"><stop offset="0" stop-color="#ffe8a3"/>'
                '<stop offset="1" stop-color="#e09f3e"/></radialGradient></defs>'
                '<rect x="250" y="700" width="580" height="760" fill="url(#b42wn)" stroke="#4a4e69" stroke-width="16"/>'
                f'<path d="M250 700 Q{330 + 10 * math.sin(t * 1.5):.0f} 1000 300 1460 L250 1460 Z" fill="#9d4edd" opacity=".85"/>'
                '<rect x="230" y="1450" width="620" height="30" fill="#6c757d"/></g>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: big sign from frame 0 + the selfie
    return (selfie(540, 1390, 0.85 + 0.01 * math.sin(t * 2), t)
            + banner("¿QUIÉN BRINDA", 450, 120, GOLD) + banner("DETRÁS?", 590, 140, GOLD))


def s1(t, a, W, D):  # Nochevieja, Pablo alone, selfie with the grapes
    tf = wt(W, "foto", D * 0.6)
    o = [pablo(420, 1900, 1.8, face="smile", tilt=1.5 * math.sin(t * 2)),
         grapes_bowl(860, 1330, 1.1), clock(780, 880, 0.8, "23:59"),
         text_pop("NOCHEVIEJA", 540, 450, ease(t / 0.3), size=120, fill=GOLD)]
    if tf <= t < tf + 0.4:
        o.append(f'<rect width="1080" height="1920" fill="#fff" opacity="{0.8 * (1 - (t - tf) / 0.4):.2f}"/>')
    return "".join(o)


def s2(t, a, W, D):  # in the photo, a woman behind him raising a glass
    tv = wt(W, "vacío", D * 0.8)
    o = [selfie(540, 1180, 1.05 + 0.01 * math.sin(t * 1.5), t, ghost=ease(t / 1.2))]
    if t >= tv:
        o.append(text_pop("SALÓN VACÍO", 540, 1800, ease((t - tv) / 0.3), size=110, fill=PINK))
    return "".join(o)


def s3(t, a, W, D):  # zoom: she is on the other side of the glass
    o = [selfie(540, 1100, 1.05 + 0.04 * ease(t / 1.5), t, zoom=True),
         text_pop("AL OTRO LADO", 540, 1700, ease((t - 0.3) / 0.3), size=104, fill=GOLD),
         text_pop("DEL CRISTAL", 540, 1820, ease((t - 0.6) / 0.3), size=104, fill=GOLD)]
    return "".join(o)


def s4(t, a, W, D):  # across the street: the lady waves, three New Year's Eves toasting with him
    tn = wt(W, "tres", D * 0.6)
    o = [fireworks(t, ytop=120, h=200), window_lit(t),
         senora(540, 1760, 1.3, face="joy", tilt=2 * math.sin(t * 2)),
         '<rect x="236" y="1462" width="608" height="460" fill="#2e3150"/>'
         '<rect x="230" y="1450" width="620" height="30" fill="#6c757d"/>',
         glass(770, 1120 + 15 * math.sin(t * 3), 1.3, tilt=15)]
    if t >= tn:
        o.append(text_pop("3 NOCHEVIEJAS", 540, 1640, ease((t - tn) / 0.3), size=104, fill=GOLD))
        o.append(text_pop("BRINDANDO CON ÉL", 540, 1770, ease((t - tn - 0.4) / 0.3), size=80, fill="#fff"))
    return "".join(o)


def s5(t, a, W, D):  # loop: both glasses at 00:00 + question + follow, then bar
    o = [fireworks(t, n=5, ytop=700, h=500), glass(380, 1450, 1.6, tilt=12 * math.sin(t * 2)),
         glass(700, 1450, 1.6, tilt=-12 * math.sin(t * 2)), clock(540, 1050, 0.9, "00:00"),
         text_pop("¿CON QUIÉN", 540, 360, ease(t / 0.3), size=104, fill=GOLD),
         text_pop("BRINDARÁS HOY?", 540, 480, ease(t / 0.3), size=96, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=110, fill="#fff")]
    o.append(end_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_salon(), fn=s0),
    dict(bg=bg_salon(), fn=s1),
    dict(bg=bg_salon(lights=False), fn=s2),
    dict(bg=bg_salon(lights=False), fn=s3),
    dict(bg=bg_street_night(), fn=s4),
    dict(bg=bg_salon(), fn=s5),
]

META = dict(
    title="Se hizo un selfi solo… y detrás alguien brindaba",
    thumb="NO ESTABA SOLO",
    description="Nochevieja. Pablo cena solo y se hace un selfi con las uvas. En la foto, detrás de él, una mujer "
                "levanta una copa… en su salón vacío. Historia completa con giro final, en un solo vídeo. "
                "Ficción original. ¡Feliz año! #shorts #misterio #historias #nochevieja #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado", "nochevieja",
          "uvas", "año nuevo", "selfi", "misterio inquietante", "historias cortas", "ficción", "shorts"],
    pinned="¿Con quién brindarás esta noche? Te leo. "
           "¡Feliz año! Mañana, otra. Comenta y tienes buzón",
    related="Vive solo… y alguien le hace fotos mientras duerme",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Pablo y la vecina de enfrente); sin personas ni casos reales", "—",
     "no requiere verificación"),
]
