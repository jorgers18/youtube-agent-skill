"""HISTORIA COMPLETA — "Llamó a su casa vacía… y contestó su propia voz". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12-13). Vuelta al misterio inquietante (lo que mejor funciona: algo imposible
y personal). Pasa en "el piso 9" del Edificio de los Misterios.

Marta acaba de comprarse el piso 9. Desde el trabajo llama al fijo viejo de la casa vacía y salta un contestador con SU
voz: «Hola, soy Marta. Ahora no estoy». Ella no grabó nada. La cinta dice: «grabado el 3 de marzo de 1994». Marta nació
en 1996. Se lo pone a su madre, que se queda callada: «Esa soy yo. Con tu edad. Ese era mi piso». La madre también se
llama Marta, vivió allí hasta que nació su hija y nadie borró la cinta en treinta años. Último mensaje guardado, de
1996: su abuela, «Marta, llámame cuando llegues del hospital con la niña». Inquietante, lógico, sin terror.

Ganchos candidatos:
  1. "Llamó a su casa vacía… y contestó su propia voz."  <- elegido (imposible, concreto, personal: tu voz, tu casa)
  2. "El contestador de su piso nuevo… tiene su voz."
  3. "Nunca grabó un mensaje… y el contestador dice su nombre."
Bucle: acaba con el contestador pitando; empieza con el mismo contestador diciendo «Hola, soy Marta».
Cartel desde el fotograma 0 (sin fundido): "«HOLA, SOY MARTA»" / "¿Y ELLA NO GRABÓ NADA?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0038).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Llamó a su casa vacía… y contestó su propia voz.",
    "Marta acaba de comprar el piso nueve del Edificio de los Misterios. Desde el trabajo, llama al teléfono fijo para probarlo.",
    "Salta el contestador: «Hola, soy Marta. Ahora no estoy». Es su voz. Su risa. Y ella nunca ha grabado nada.",
    "Vuelve a llamar. Al final, una voz de máquina: «Mensaje grabado el tres de marzo de mil novecientos noventa y cuatro».",
    "Marta nació en mil novecientos noventa y seis.",
    "Esa noche se lo pone a su madre. Silencio. Y luego: «Esa soy yo. Con tu edad. Ese era mi piso».",
    "Su madre también se llama Marta. Vivió allí hasta que nació ella, y nadie borró la cinta en treinta años. Queda un último mensaje guardado: «Marta, soy mamá. Llámame cuando llegues del hospital con la niña».",
    "¿A quién de tu familia te pareces tanto que os confunden? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
AMBER = "#ffb703"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
MONO = 'font-family="DejaVu Sans Mono" font-weight="bold"'
MARTA = dict(skin="light", hair="curly", haircol="#5e3023", shirt="#2a9d8f", pants="#22223b", shoes="#fff")
MADRE = dict(skin="light", hair="curly", haircol="#adb5bd", shirt="#9d4edd", pants="#3c096c", shoes="#111")
MADRE94 = dict(skin="light", hair="curly", haircol="#5e3023", shirt="#ff8fab", pants="#3a86ff", shoes="#fff")


def marta(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**MARTA, **kw})  # y = suelo


def madre(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**MADRE, **kw})  # y = suelo


def madre94(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**MADRE94, **kw})  # y = suelo


# ---------------------------------------------------------------- helpers (barra del edificio copiada de 0032)
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def edificio_bar(t, D, subs=None, goal=50):
    """Closing card of the community series (last ~2 s): building bar SUBS/50 + comment CTA (copied from 0029)."""
    subs = SUBS if subs is None else subs
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    o = [f'<g opacity="{k:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#0b0b1a" opacity=".82"/>'
         # tiny building icon
         '<g transform="translate(540,640)"><rect x="-150" y="-60" width="300" height="200" fill="#4a4e69" stroke="#fff" stroke-width="6"/>'
         '<rect x="-40" y="40" width="80" height="100" fill="#ffd166"/>'
         + "".join(f'<rect x="{-130 + i * 55}" y="-40" width="40" height="30" fill="#b08968"/>' for i in range(5))
         + '<rect x="-60" y="-330" width="120" height="90" fill="none" stroke="#ffd166" stroke-width="5" stroke-dasharray="12 10"/>'
         '<text x="0" y="-270" ' + FONT + ' font-size="44" fill="#ffd166" text-anchor="middle">13</text></g>'
         f'<text x="540" y="920" {FONT} font-size="54" fill="#fff" text-anchor="middle">EL EDIFICIO DE LOS MISTERIOS</text>'
         '<rect x="140" y="990" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
         f'<rect x="150" y="1000" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
         f'<text x="540" y="1062" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke" '
         f'text-anchor="middle">{subs} / {goal}</text>'
         f'<text x="540" y="1240" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
         'text-anchor="middle">¡Comenta y tu nombre</text>'
         f'<text x="540" y="1330" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
         'text-anchor="middle">sale en un buzón!</text></g>']
    return "".join(o)


def bubble(x, y, txt, k, size=54, fill="#fff"):
    k = max(0.0, min(1.0, k))
    w = len(txt) * size * 0.55 + 80
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="{-w / 2:.0f}" y="-60" width="{w:.0f}" height="110" rx="40" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text x="0" y="14" {HAND} font-size="{size}" fill="#111" text-anchor="middle">{txt}</text></g>')


# ---------------------------------------------------------------- props
def answering_machine(x, y, s=1.0, blink=True, txt="1994", reel=0.0):
    """Old landline + answering machine with a mini cassette and red blinking light."""
    a = reel * 360
    led = RED if blink else "#5a1a1a"
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-330" y="-120" width="660" height="260" rx="30" fill="#2b2d42" stroke="#111" stroke-width="8"/>'
            '<rect x="-290" y="-80" width="300" height="170" rx="12" fill="#8d99ae" stroke="#111" stroke-width="5"/>'
            + "".join(f'<g transform="translate({cx},5) rotate({a:.0f})"><circle r="42" fill="#edf2f4" stroke="#111" '
                      'stroke-width="5"/><path d="M-30 0 H30 M0 -30 V30" stroke="#111" stroke-width="7"/></g>'
                      for cx in (-215, -65))
            + f'<circle cx="90" cy="-50" r="24" fill="{led}" stroke="#111" stroke-width="4"/>'
            f'<rect x="60" y="0" width="230" height="80" rx="10" fill="#0b0b0f"/>'
            f'<text x="175" y="60" {MONO} font-size="58" fill="{AMBER}" text-anchor="middle">{txt}</text>'
            # receiver on top
            '<path d="M-300 -130 Q-300 -230 -200 -230 H200 Q300 -230 300 -130 L230 -130 Q230 -170 190 -170 H-190 '
            'Q-230 -170 -230 -130 Z" fill="#edf2f4" stroke="#111" stroke-width="7"/></g>')


def mobile(x, y, s, name="Casa", sub="llamando…"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-280" width="300" height="560" rx="40" fill="#111" stroke="#adb5bd" stroke-width="6"/>'
            '<rect x="-130" y="-240" width="260" height="480" rx="14" fill="#264653"/>'
            f'<text x="0" y="-120" {FONT} font-size="56" fill="#fff" text-anchor="middle">{name}</text>'
            f'<text x="0" y="-60" {FONT} font-size="30" fill="{GREEN}" text-anchor="middle">{sub}</text>'
            '<circle cx="0" cy="150" r="45" fill="#e63946"/></g>')


def waves(x, y, k, col=CYAN):
    o = []
    for i in range(3):
        r = 60 + i * 50 + 20 * math.sin(k * 6 + i)
        o.append(f'<path d="M{x + r * 0.5:.0f} {y - r:.0f} Q{x + r * 1.1:.0f} {y} {x + r * 0.5:.0f} {y + r:.0f}" '
                 f'stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round" opacity="{0.9 - i * 0.25:.2f}"/>')
    return "".join(o)


def calendar(x, y, s, year="1994", sub="3 MARZO"):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-3)">'
            '<rect x="-170" y="-150" width="340" height="300" fill="#fff" stroke="#111" stroke-width="7"/>'
            f'<rect x="-170" y="-150" width="340" height="80" fill="{RED}" stroke="#111" stroke-width="7"/>'
            f'<text x="0" y="-92" {FONT} font-size="46" fill="#fff" text-anchor="middle">{sub}</text>'
            f'<text x="0" y="70" {FONT} font-size="120" fill="#111" text-anchor="middle">{year}</text></g>')


def baby(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<ellipse cx="0" cy="40" rx="110" ry="70" fill="#ffc8dd" stroke="#111" stroke-width="6"/>'
            '<circle cx="0" cy="-50" r="70" fill="#f1c7a0" stroke="#111" stroke-width="6"/>'
            '<path d="M-28 -55 q10 -10 20 0 M8 -55 q10 -10 20 0" stroke="#222" stroke-width="6" fill="none"/>'
            '<path d="M-15 -20 q15 12 30 0" stroke="#222" stroke-width="6" fill="none"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_empty_flat():
    """Empty living room of piso 9 at dusk: bare walls, boxes, window with city lights."""
    return ('<rect width="1080" height="1920" fill="#2b2d42"/>'
            '<rect x="0" y="1600" width="1080" height="320" fill="#6d4c41"/>'
            + "".join(f'<rect x="0" y="{1600 + i * 64}" width="1080" height="4" fill="#5d4037"/>' for i in range(5))
            + '<rect x="620" y="260" width="360" height="520" fill="#14213d" stroke="#adb5bd" stroke-width="14"/>'
            '<line x1="800" y1="260" x2="800" y2="780" stroke="#adb5bd" stroke-width="10"/>'
            + "".join(f'<rect x="{650 + (i * 53) % 300}" y="{420 + (i * 97) % 330}" width="20" height="26" fill="{GOLD}" '
                      'opacity=".7"/>' for i in range(9))
            + '<rect x="80" y="1440" width="240" height="180" fill="#bc8a5f" stroke="#111" stroke-width="6"/>'
            '<rect x="80" y="1515" width="240" height="20" fill="#d4a373"/>')


def bg_office():
    return ('<rect width="1080" height="1920" fill="#caf0f8"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#90a4ae"/>'
            '<rect x="0" y="1460" width="1080" height="60" fill="#795548"/>')


def bg_home_mother():
    return ('<rect width="1080" height="1920" fill="#3d2c2e"/>'
            '<circle cx="540" cy="1000" r="600" fill="#ffd166" opacity=".08"/>'
            '<rect x="0" y="1640" width="1080" height="280" fill="#6b4f4f"/>')


def bg_memory():
    return ('<rect width="1080" height="1920" fill="#e9d8a6"/>'
            '<rect x="0" y="1640" width="1080" height="280" fill="#bb9457"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#7f5539" stroke-width="14" opacity=".4"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: machine blinking in the dark + big sign from frame 0
    return (answering_machine(540, 1500, 1.15, blink=int(t * 3) % 2 == 0, txt="1 MSJ", reel=t)
            + banner("«HOLA,", 560, 160, "#fff") + banner("SOY MARTA»", 730, 160, "#fff")
            + banner("¿Y ELLA NO", 1000, 120, GOLD) + banner("GRABÓ NADA?", 1130, 120, GOLD))


def s1(t, a, W, D):  # Marta, new owner of piso 9, calls from work
    tl = wt(W, "llama", D * 0.6)
    o = [marta(330, 1780, 0.6, face="smile")]
    if t >= tl:
        k = ease((t - tl) / 0.3)
        o.append(f'<g opacity="{k:.2f}">' + mobile(780, 1200, 0.8, "Casa (fijo)") + '</g>')
    return "".join(o)


def s2(t, a, W, D):  # the machine answers with HER voice
    ts = wt(W, "voz", D * 0.5)
    o = [answering_machine(540, 1450, 1.0, blink=int(t * 3) % 2 == 0, txt="0:04", reel=t),
         waves(870, 1400, t),
         bubble(540, 520, "«Hola, soy Marta…»", ease(t / 0.3), size=62),
         bubble(540, 700, "«Ahora no estoy»", ease((t - 0.8) / 0.3), size=62)]
    if t >= ts:
        o.append(text_pop("ES SU VOZ", 540, 1000, ease((t - ts) / 0.3), size=150, fill=PINK))
    return "".join(o)


def s3(t, a, W, D):  # second call: recorded 3 March 1994
    tf = wt(W, "marzo", D * 0.5)
    o = [marta(260, 1800, 0.55, face="shock"), mobile(260, 820, 0.6, "Casa (fijo)", "rellamando…")]
    if t >= tf:
        o.append(calendar(720, 1050, 1.3 * (0.6 + 0.4 * ease((t - tf) / 0.3))))
    o.append(text_pop("GRABADO EN…", 540, 420, ease(t / 0.3), size=100, fill="#fff"))
    return "".join(o)


def s4(t, a, W, D):  # she was born in 1996
    return (marta(540, 1800, 0.62, face="shock")
            + text_pop("ELLA NACIÓ", 540, 520, ease(t / 0.3), size=120, fill="#fff")
            + text_pop("EN 1996", 540, 700, ease((t - 0.4) / 0.3), size=170, fill=RED))


def s5(t, a, W, D):  # her mother listens: «Esa soy yo»
    ty = wt(W, "Esa", D * 0.5)
    o = [marta(300, 1800, 0.5, face="shock"), madre(780, 1800, 0.5, flip=True, face="sad" if t < ty else "smile"),
         mobile(540, 1050, 0.45, "Grabación", "0:04")]
    if t >= ty:
        o.append(bubble(700, 560, "«Esa soy yo»", ease((t - ty) / 0.3), size=64))
        o.append(bubble(700, 740, "«Ese era mi piso»", ease((t - ty - 1.4) / 0.3), size=60))
    return "".join(o)


def s6(t, a, W, D):  # twist: mother also Marta, 1994 in piso 9; last saved message from grandma 1996
    tm = wt(W, "último", D * 0.55)
    if t < tm:
        k = ease(t / 0.4)
        return (madre94(380, 1800, 0.55, face="joy") + marta(780, 1800, 0.55, flip=True, face="shock")
                + text_pop("MARTA", 380, 1150, k, size=90, fill=GOLD) + text_pop("MARTA", 780, 1150, k, size=90, fill=GOLD)
                + text_pop("1994", 380, 1250, k, size=70, fill="#fff") + text_pop("HOY", 780, 1250, k, size=70, fill="#fff")
                + text_pop("MISMA VOZ", 540, 520, ease((t - 0.6) / 0.3), size=130, fill=PINK)
                + text_pop("30 AÑOS EN LA CINTA", 540, 680, ease((t - 1.5) / 0.3), size=72, fill="#fff"))
    k = ease((t - tm) / 0.3)
    return (answering_machine(540, 1500, 0.9, blink=True, txt="1996", reel=t)
            + text_pop("ÚLTIMO MENSAJE", 540, 400, k, size=100, fill=GOLD)
            + bubble(540, 650, "«Llámame cuando llegues»", ease((t - tm - 0.8) / 0.3), size=54)
            + bubble(540, 820, "«del hospital con la niña»", ease((t - tm - 1.8) / 0.3), size=54)
            + f'<g opacity="{ease((t - tm - 1.8) / 0.4):.2f}">' + baby(540, 1080, 0.9) + '</g>')


def s7(t, a, W, D):  # loop: machine blinking + question + follow, then building bar (~2 s)
    o = [answering_machine(540, 1450, 1.0, blink=int(t * 3) % 2 == 0, txt="1 MSJ", reel=t),
         text_pop("¿A QUIÉN TE PARECES", 540, 340, ease(t / 0.3), size=74, fill=GOLD),
         text_pop("TANTO QUE OS CONFUNDEN?", 540, 440, ease(t / 0.3), size=66, fill=GOLD),
         text_pop("COMENTA", 540, 800, ease((t - 0.4) / 0.3), size=110, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1800, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_empty_flat(), fn=s0),
    dict(bg=bg_office(), fn=s1, h="Piso 9", sub="El Edificio de los Misterios"),
    dict(bg=bg_empty_flat(), fn=s2),
    dict(bg=bg_office(), fn=s3),
    dict(bg=bg_office(), fn=s4),
    dict(bg=bg_home_mother(), fn=s5, h="Esa noche"),
    dict(bg=bg_memory(), fn=s6, h="1994"),
    dict(bg=bg_empty_flat(), fn=s7),
]

META = dict(
    title="Llamó a su casa vacía… y contestó su propia voz",
    thumb="«HOLA, SOY MARTA»",
    description="Marta llama al fijo de su piso nuevo, vacío, y salta un contestador con su propia voz: «Hola, soy "
                "Marta». Ella nunca grabó nada. La cinta es de 1994… y ella nació en 1996. Historia completa con giro "
                "final, en un solo vídeo. Pasa en el piso 9 de El Edificio de los Misterios. Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "contestador", "su propia voz", "misterio inquietante", "historia de misterio", "madre e hija",
          "el edificio de los misterios", "historias cortas", "ficción", "historias que dan escalofríos", "shorts"],
    pinned="¿A quién de tu familia te pareces tanto que os confunden? Te leo. "
           "Esta noche, el piso 10. Y comenta: tu nombre puede salir en un buzón",
    related="Vive en un 9º piso… y le escriben en la ventana",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Marta, su madre Marta y su abuela); sin personas ni casos reales",
     "—", "no requiere verificación de datos"),
]
