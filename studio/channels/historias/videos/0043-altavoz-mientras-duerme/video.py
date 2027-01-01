"""HISTORIA COMPLETA — "Su altavoz obedece órdenes… mientras ella duerme". Ficción original de un solo Short
(CRECIMIENTO.md §12-17). Formato corto: 25-30 s, 6 frases, sin presentaciones, sin el Edificio en la voz.

Lara vive sola. Cada mañana la app del altavoz dice "Apagar luces · 3:12". Abre el historial de voz y pulsa
reproducir. Giro: es su propia voz, dormida, repitiendo en sueños lo que su madre le decía cada noche.

Ganchos candidatos:
  1. "Su altavoz obedece órdenes… mientras ella duerme."  <- elegido (imposible, personal, aparato de casa)
  2. "Cada noche, a las 3:12, alguien le apaga la luz."
  3. "Vive sola… y su altavoz habla con alguien."
Bucle: acaba con el altavoz encendiendo su anillo a las 3:12 en el dormitorio; empieza en el mismo dormitorio.
"""
import math
from art import person, toon
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra final

TAG = "HISTORIA COMPLETA"

LINES = [
    "Su altavoz obedece órdenes… mientras ella duerme.",
    "Cada mañana, Lara ve en la aplicación lo mismo: «Apagar luces, tres y doce».",
    "Vive sola, y a esa hora no hay nadie despierto en su casa.",
    "Abre el historial de voz, sube el volumen y pulsa reproducir.",
    "Es su propia voz, dormida, repitiendo en sueños lo que su madre le decía cada noche: «Apaga la luz, que ya es tarde».",
    "¿Hablas en sueños? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
MONO = 'font-family="DejaVu Sans Mono" font-weight="bold"'
LARA = dict(skin="light", hair="slick", haircol="#6b3e26", shirt="#9d4edd", pants="#2b2d42", shoes="#111")


def lara(x, y, s=1.0, flip=False, tilt=0, **kw):
    """Lara = person() + long hair behind the head (y = suelo)."""
    oy = y - 430 * s
    back = (f'<g transform="translate({x},{oy:.0f}) rotate({tilt}) scale({-s if flip else s},{s})">'
            f'<path d="M-128 -110 Q-150 40 -110 90 L110 90 Q150 40 128 -110 Q0 -180 -128 -110z" fill="{LARA["haircol"]}"/>'
            '<path d="M-118 -60 Q-130 30 -100 80" stroke="#8a5535" stroke-width="8" fill="none"/></g>')
    return toon(back) + person(x, oy, s, flip=flip, tilt=tilt, **{**LARA, **kw})


def lara_asleep(x, y, s, t):
    """Lara lying in bed: body rotated, blanket over it, breathing."""
    br = 1 + 0.015 * math.sin(t * 2.2)
    body = lara(x, y + 430 * s, s, tilt=-90, face="joy")
    blanket = toon(f'<g transform="translate({x},{y}) scale({s},{s * br:.3f})">'
                   '<defs><linearGradient id="a43bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b57edc"/>'
                   '<stop offset="1" stop-color="#6a2c9c"/></linearGradient></defs>'
                   '<path d="M-60 -150 Q200 -200 520 -140 L540 190 L-60 190 Z" fill="url(#a43bk)"/>'
                   '<path d="M-60 -150 Q200 -200 520 -140 L520 -100 Q200 -160 -60 -110 Z" fill="#e0e1dd"/>'
                   '<path d="M60 -40 q120 30 240 0 M120 60 q120 30 260 0" stroke="#5a189a" stroke-width="8" fill="none"/></g>')
    return body + blanket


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
def speaker(x, y, s, t, on=0.0):
    """Smart speaker: gradient fabric cylinder, top light ring (cyan pulse when on), buttons, shadow."""
    pul = 0.5 + 0.5 * math.sin(t * 6)
    ring = f'<ellipse cx="0" cy="-300" rx="150" ry="34" fill="none" stroke="{CYAN}" stroke-width="{14 + 6 * pul * on:.1f}" opacity="{0.25 + 0.75 * on:.2f}"/>'
    g = (f'<g transform="translate({x},{y}) scale({s})">'
         '<defs><linearGradient id="a43sp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f2430"/>'
         '<stop offset=".45" stop-color="#4a5163"/><stop offset="1" stop-color="#151821"/></linearGradient>'
         '<linearGradient id="a43tp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d3240"/>'
         '<stop offset="1" stop-color="#0e1016"/></linearGradient></defs>'
         '<ellipse cx="0" cy="20" rx="230" ry="44" fill="rgba(0,0,0,.45)"/>'
         '<path d="M-170 -300 L-170 -10 Q0 40 170 -10 L170 -300 Z" fill="url(#a43sp)"/>'
         + "".join(f'<path d="M-170 {-260 + i * 40} Q0 {-225 + i * 40} 170 {-260 + i * 40}" stroke="#000" stroke-width="3" '
                   f'fill="none" opacity=".25"/>' for i in range(7))
         + '<ellipse cx="0" cy="-300" rx="170" ry="42" fill="url(#a43tp)"/>'
         f'{ring}'
         '<circle cx="-50" cy="-300" r="9" fill="#8d99ae"/><circle cx="50" cy="-300" r="9" fill="#8d99ae"/>'
         '<path d="M-130 -250 L-130 -40" stroke="#fff" stroke-width="12" opacity=".12"/></g>')
    out = toon(g)
    if on > 0:
        out += (f'<ellipse cx="{x}" cy="{y - 300 * s:.0f}" rx="{(180 + 60 * pul) * s:.0f}" ry="{(60 + 20 * pul) * s:.0f}" '
                f'fill="{CYAN}" opacity="{0.18 * on:.2f}"/>')
    return out


def phone(x, y, s, t, screen=""):
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<defs><linearGradient id="a43ph" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3f4b"/>'
                '<stop offset="1" stop-color="#0d0f14"/></linearGradient>'
                '<linearGradient id="a43sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f3f8"/>'
                '<stop offset="1" stop-color="#d9dde8"/></linearGradient></defs>'
                '<rect x="-190" y="-360" width="380" height="720" rx="50" fill="url(#a43ph)"/>'
                '<rect x="-168" y="-330" width="336" height="660" rx="26" fill="url(#a43sc)"/>'
                '<rect x="-40" y="-322" width="80" height="18" rx="9" fill="#000"/>'
                f'{screen}'
                '<path d="M-150 -300 L-60 -300 L-150 -160 Z" fill="#fff" opacity=".2"/></g>')


def app_log(t, blink=True):
    c = RED if (not blink or int(t * 2) % 2 == 0) else "#111"
    return (f'<text x="0" y="-250" {FONT} font-size="34" fill="#495057" text-anchor="middle">HISTORIAL</text>'
            '<rect x="-150" y="-210" width="300" height="120" rx="20" fill="#fff" stroke="#adb5bd" stroke-width="3"/>'
            '<circle cx="-100" cy="-150" r="30" fill="#ffd166"/><path d="M-112 -160 h24 v14 h-24z" fill="#6c757d"/>'
            f'<text x="30" y="-160" {FONT} font-size="30" fill="#111" text-anchor="middle">Apagar luces</text>'
            f'<text x="30" y="-118" {MONO} font-size="36" fill="{c}" text-anchor="middle">03:12</text>'
            '<rect x="-150" y="-70" width="300" height="100" rx="20" fill="#fff" stroke="#dee2e6" stroke-width="3" opacity=".7"/>'
            f'<text x="0" y="-8" {MONO} font-size="30" fill="#868e96" text-anchor="middle">ayer 03:12</text>'
            '<rect x="-150" y="50" width="300" height="100" rx="20" fill="#fff" stroke="#dee2e6" stroke-width="3" opacity=".5"/>'
            f'<text x="0" y="112" {MONO} font-size="30" fill="#adb5bd" text-anchor="middle">lunes 03:12</text>')


def waveform(t, k=1.0):
    bars = "".join(f'<rect x="{-140 + i * 20}" y="{-abs(70 * math.sin(t * 9 + i * 0.8)) * k - 6:.0f}" width="12" '
                   f'height="{2 * abs(70 * math.sin(t * 9 + i * 0.8)) * k + 12:.0f}" rx="6" fill="{PINK}"/>' for i in range(15))
    return (f'<g transform="translate(0,20)">{bars}</g>'
            f'<circle cx="0" cy="200" r="60" fill="{PINK}"/><path d="M-18 170 L28 200 L-18 230 Z" fill="#fff"/>'
            f'<text x="0" y="-180" {FONT} font-size="34" fill="#111" text-anchor="middle">Grabación · 03:12</text>')


def lamp(x, y, s, on=True):
    glow = f'<circle cx="0" cy="-160" r="260" fill="#ffd166" opacity=".16"/>' if on else ""
    return glow.replace('cx="0"', f'cx="{x}"').replace('cy="-160"', f'cy="{y - 160 * s:.0f}"') + toon(
        f'<g transform="translate({x},{y}) scale({s})">'
        '<defs><linearGradient id="a43lp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe8a3"/>'
        '<stop offset="1" stop-color="#e0a940"/></linearGradient></defs>'
        f'<path d="M-90 -120 L90 -120 L60 -230 L-60 -230 Z" fill="{"url(#a43lp)" if on else "#5c5470"}"/>'
        '<rect x="-8" y="-120" width="16" height="110" fill="#6c757d"/>'
        '<ellipse cx="0" cy="-5" rx="70" ry="18" fill="#495057"/></g>')


# ---------------------------------------------------------------- backgrounds (three planes + gradients)
def bg_bedroom(dark=True):
    wall = ("#10132a", "#262b52") if dark else ("#5b6b9a", "#8d9ac4")
    return (f'<defs><linearGradient id="a43wl{int(dark)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall[0]}"/>'
            f'<stop offset="1" stop-color="{wall[1]}"/></linearGradient>'
            '<linearGradient id="a43fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2e3f"/>'
            '<stop offset="1" stop-color="#1a1420"/></linearGradient>'
            '<radialGradient id="a43mn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe1ff" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="#cfe1ff" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#a43wl{int(dark)})"/>'
            # far: window with moon, rooftops and curtains
            '<rect x="560" y="240" width="400" height="540" fill="#0a1128" stroke="#495057" stroke-width="16"/>'
            '<circle cx="830" cy="360" r="50" fill="#fefae0"/><circle cx="830" cy="360" r="150" fill="url(#a43mn)"/>'
            + "".join(f'<rect x="{580 + i * 64}" y="{620 - (i * 41) % 110}" width="48" height="{160 + (i * 41) % 110}" fill="#141a33"/>'
                      for i in range(6))
            + '<path d="M540 230 q40 300 0 570 h60 q-30 -280 0 -570z" fill="#6a4c93"/>'
            '<path d="M980 230 q-40 300 0 570 h-60 q30 -280 0 -570z" fill="#6a4c93"/>'
            # mid: bed + headboard
            '<rect x="0" y="1560" width="1080" height="360" fill="url(#a43fl)"/>'
            '<rect x="0" y="1060" width="560" height="180" rx="20" fill="#4a3b5c"/>'
            '<rect x="-20" y="1230" width="600" height="210" rx="18" fill="#e0e1dd"/>'
            '<rect x="-20" y="1300" width="600" height="170" rx="18" fill="#9d4edd"/>'
            '<path d="M0 1340 q130 -30 260 0 q130 30 300 0" stroke="#7b2cbf" stroke-width="10" fill="none"/>'
            # near: nightstand on the right edge
            '<rect x="900" y="1500" width="220" height="420" rx="16" fill="#1a1420" opacity=".92"/>'
            '<rect x="920" y="1540" width="180" height="20" fill="#3a2e3f"/>')


def bg_dark():
    return ('<defs><radialGradient id="a43dk" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#2a2f55"/>'
            '<stop offset="1" stop-color="#07080f"/></radialGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#a43dk)"/>'
            '<rect x="0" y="1600" width="1080" height="320" fill="#1a1420"/>'
            '<path d="M0 1600 L1080 1600" stroke="#3a2e3f" stroke-width="6"/>')


def sleep_z(t, x, y):
    return "".join(text_pop("Z", x + 50 * i + 10 * math.sin(t * 2 + i), y - 90 * i - 20 * ((t * 0.8 + i * 0.3) % 1), 1,
                            size=70 - 12 * i, fill="#dfe7fd") for i in range(3))


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: big sign from frame 0 + speaker ring glowing at night
    return (dust(t) + lamp(960, 1500, 0.9, on=False) + speaker(540, 1620, 1.6, t, on=1.0)
            + banner("3:12", 470, 200, CYAN)
            + banner("¿QUIÉN LE DA", 650, 104, GOLD) + banner("LAS ÓRDENES?", 770, 104, GOLD))


def s1(t, a, W, D):  # morning: Lara looks at the app
    tp = wt(W, "tres", D * 0.7)
    o = [dust(t, seed=5), lara(320, 1880, 1.8, face="shock", tilt=1.5 * math.sin(t * 2)),
         phone(800, 1150, 0.62 + 0.01 * math.sin(t * 2), t, app_log(t))]
    o.append(text_pop("CADA MAÑANA", 540, 420, ease(t / 0.3), size=104, fill=GOLD))
    if t >= tp:
        o.append(text_pop("03:12", 800, 640, ease((t - tp) / 0.3), size=120, fill=RED))
    return "".join(o)


def s2(t, a, W, D):  # lives alone; nobody awake at that hour
    o = [lara_asleep(340, 1330, 0.75, t), sleep_z(t, 250, 1080),
         speaker(930, 1700, 0.65, t, on=0.6 + 0.4 * math.sin(t * 3)),
         text_pop("VIVE SOLA", 540, 430, ease(t / 0.3), size=120, fill=PINK),
         text_pop("NADIE DESPIERTO", 540, 570, ease((t - 0.5) / 0.3), size=84, fill="#fff")]
    return "".join(o)


def s3(t, a, W, D):  # opens voice history, presses play
    tp = wt(W, "reproducir", D * 0.75)
    o = [lara(300, 1890, 1.6, face="sad", tilt=1.2 * math.sin(t * 1.8)),
         phone(720, 1120, 0.78 + 0.01 * math.sin(t * 1.5), t, waveform(t, 1.0 if t >= tp else 0.08))]
    o.append(text_pop("HISTORIAL DE VOZ", 540, 400, ease(t / 0.3), size=92, fill=GOLD))
    if t >= tp:
        o.append(text_pop("▶", 720, 1620, ease((t - tp) / 0.3), size=130, fill=PINK))
    return "".join(o)


def s4(t, a, W, D):  # twist: her own voice, asleep, repeating her mother's phrase
    tv = wt(W, "voz", 0.3)
    tm = wt(W, "madre", D * 0.5)
    tl = wt(W, "Apaga", D * 0.75)
    o = [lara_asleep(330, 1340, 1.0, t), sleep_z(t, 230, 1010),
         speaker(950, 1800, 0.55, t, on=1.0 if t >= tl else 0.3)]
    if t >= tv:
        o.append(text_pop("¡SU PROPIA VOZ!", 540, 380, ease((t - tv) / 0.3), size=100, fill=CYAN))
        o.append(text_pop("DORMIDA", 540, 500, ease((t - tv - 0.4) / 0.3), size=84, fill="#fff"))
    if t >= tm:
        k = ease((t - tm) / 0.3)
        o.append(f'<g opacity="{k:.2f}"><rect x="90" y="600" width="900" height="200" rx="50" fill="#fff" stroke="#111" stroke-width="8"/>'
                 '<path d="M300 790 L260 960 L420 795 Z" fill="#fff" stroke="#111" stroke-width="8"/>'
                 f'<text x="540" y="690" {FONT} font-size="56" fill="#111" text-anchor="middle">«Apaga la luz,</text>'
                 f'<text x="540" y="765" {FONT} font-size="56" fill="#111" text-anchor="middle">que ya es tarde»</text></g>')
    return "".join(o)


def s5(t, a, W, D):  # loop: speaker ring at 3:12 + question + follow, then bar
    o = [speaker(540, 1650, 1.2, t, on=0.6 + 0.4 * math.sin(t * 4)),
         text_pop("¿HABLAS", 540, 360, ease(t / 0.3), size=110, fill=GOLD),
         text_pop("EN SUEÑOS?", 540, 490, ease(t / 0.3), size=110, fill=GOLD),
         text_pop("COMENTA", 540, 720, ease((t - 0.4) / 0.3), size=110, fill="#fff")]
    o.append(end_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_bedroom(), fn=s0),
    dict(bg=bg_bedroom(dark=False), fn=s1),
    dict(bg=bg_bedroom(), fn=s2),
    dict(bg=bg_bedroom(dark=False), fn=s3),
    dict(bg=bg_bedroom(), fn=s4),
    dict(bg=bg_bedroom(), fn=s5),
]

META = dict(
    title="Su altavoz obedece órdenes… mientras ella duerme",
    thumb="VOZ A LAS 3:12",
    description="Lara vive sola. Pero cada mañana la aplicación de su altavoz dice lo mismo: «Apagar luces, 3:12». "
                "A esa hora no hay nadie despierto en su casa. Abre el historial de voz y pulsa reproducir… "
                "Historia completa con giro final, en un solo vídeo. Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "altavoz inteligente", "hablar en sueños", "misterio inquietante", "historia de misterio",
          "historias cortas", "ficción", "historias que dan escalofríos", "shorts"],
    pinned="¿Hablas en sueños? ¿Qué dices? Te leo. "
           "Esta noche, otra historia. Comenta y tu nombre puede salir en un buzón",
    related="Vive solo… y alguien le hace fotos mientras duerme",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personaje inventado (Lara); sin personas ni casos reales", "—", "no requiere verificación"),
    ("Los altavoces inteligentes guardan un historial de órdenes de voz que se puede escuchar en su aplicación", "—",
     "hecho general conocido; se usa como recurso de ficción"),
]
