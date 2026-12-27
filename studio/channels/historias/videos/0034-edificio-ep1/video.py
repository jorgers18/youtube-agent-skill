"""EL EDIFICIO DE LOS MISTERIOS — Episodio 1: el primer buzón ya tiene dueño.

Serie de comunidad del canal (studio/COMUNIDAD.md; estado en channels/historias/EDIFICIO.md). Estilo y piezas copiadas
de 0030-edificio-ep0 (portal, buzones, niebla con la planta 13, portero, barra).
27/12/2026, DATOS REALES: 27 suscriptores (en el Ep. 0 eran 23). Primer comentario del Ep. 0 = primer BUZÓN con dueño:
@jimenagarcia6990 (su @ legible en un buzón grande). Propuso llamar al edificio «A Renzo» -> primera propuesta de nombre;
se piden más. Repaso: ya han pasado historias en los pisos 1, 2 y 3. Votación del próximo piso (A/B), el ganador se hace
en un próximo vídeo. Nada de terror.

Ganchos:
  1. "El primer buzón de mi edificio ya tiene dueño."   <- ELEGIDO: novedad concreta + curiosidad por el quién;
     bucle: el final ("…episodio dos") enlaza con el buzón del principio.
  2. "Alguien ya vive en mi edificio… y tiene nombre."   (más misterio, pero confuso)
  3. "Hace dos días este edificio estaba vacío."   (débil sin imagen)
Votación (dos ganchos nuevos para el piso 5):
  A. "Encontró una llave en su buzón… de un piso que no existe"
  B. "El ascensor para cada noche en su piso… y nadie lo llama"
"""
import math
import random
from art import person
from core import ease, wt

SUBS = 27        # suscriptores del canal (dato real del 27/12/2026)
SUBS_EP0 = 23    # suscriptores en el Ep. 0 (25/12/2026)
BUZON = "@jimenagarcia6990"
NOMBRE = "A RENZO"
VOTO_A = ("UNA LLAVE EN SU BUZÓN", "…de un piso que no existe")
VOTO_B = ("EL ASCENSOR PARA SOLO", "…y nadie lo llama")

TAG = "EL EDIFICIO · EP. 1"

LINES = [
    "El primer buzón de mi edificio ya tiene dueño.",
    "Es de nuestra primera vecina, que propone llamarlo: A Renzo. ¿Tienes otro nombre?",
    "Ya somos veintisiete, y ya han pasado historias en los pisos uno, dos y tres.",
    "Próximo piso, vota: A, una llave de un piso que no existe. O B, un ascensor que para solo.",
    "Comenta y tu nombre sale en un buzón en el episodio dos.",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
PINK, GOLD, CYAN, GREEN = "#f72585", "#ffd166", "#4cc9f0", "#80ed99"
GROUND = 1560
PORTERO = dict(skin="tan", hair="buzz", haircol="#e9ecef", shirt="#1d3557", pants="#22223b", cap="#1d3557")
VECINA = dict(skin="brown", hair="curly", haircol="#1b1b1b", shirt=PINK, pants="#3d405b")


# ------------------------------------------------------------------ building (copied from 0030-edificio-ep0)
def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


# ------------------------------------------------------------------ building
def mailboxes(x, y, tags=(), hi=-1, t=0.0):
    """Grid 5x2 of brass mailboxes; `tags` fill name plates in order; `hi` blinks one empty box."""
    o = [f'<g transform="translate({x},{y})"><rect x="-300" y="-150" width="600" height="300" rx="14" fill="#5e3023" '
         'stroke="#2b1408" stroke-width="8"/>']
    for r in range(2):
        for c in range(5):
            i = r * 5 + c
            bx, by = -280 + c * 112, -130 + r * 140
            o.append(f'<rect x="{bx}" y="{by}" width="100" height="120" rx="8" fill="#b08968" stroke="#2b1408" stroke-width="5"/>'
                     f'<rect x="{bx + 14}" y="{by + 16}" width="72" height="12" rx="4" fill="#2b1408"/>')
            if i < len(tags):
                o.append(f'<rect x="{bx + 4}" y="{by + 50}" width="92" height="34" rx="4" fill="#fefae0"/>'
                         f'<text x="{bx + 50}" y="{by + 75}" {FONT} font-size="17" fill="#111">{tags[i]}</text>')
            elif i == hi:
                p = 0.5 + 0.5 * math.sin(t * 8)
                o.append(f'<rect x="{bx}" y="{by}" width="100" height="120" rx="8" fill="{GOLD}" opacity="{0.35 + 0.5 * p:.2f}"/>'
                         f'<text x="{bx + 50}" y="{by + 78}" {FONT} font-size="30" fill="#111">¿TÚ?</text>')
    o.append('</g>')
    return "".join(o)


def portal(t=0.0, tags=(), hi=-1, big=False):
    """Ground floor only: façade, glass door, lamp, mailboxes inside (big=True zooms to the mailboxes)."""
    if big:
        return mailboxes(540, 1100, tags, hi, t)
    o = ['<rect x="120" y="1000" width="840" height="560" fill="#c9ada7" stroke="#4a4e69" stroke-width="10"/>',
         '<rect x="100" y="980" width="880" height="40" fill="#4a4e69"/>',
         '<rect x="430" y="1170" width="220" height="390" rx="10" fill="#ffe8a3" stroke="#4a4e69" stroke-width="10"/>',
         '<line x1="540" y1="1170" x2="540" y2="1560" stroke="#4a4e69" stroke-width="8"/>',
         f'<text x="540" y="1110" {FONT} font-size="52" fill="#4a4e69">PORTAL</text>',
         '<rect x="170" y="1180" width="200" height="160" fill="#ffd166" opacity=".8" stroke="#4a4e69" stroke-width="8"/>',
         '<rect x="710" y="1180" width="200" height="160" fill="#ffd166" opacity=".8" stroke="#4a4e69" stroke-width="8"/>']
    # mini mailboxes visible through left window
    for c in range(4):
        for r in range(2):
            o.append(f'<rect x="{185 + c * 46}" y="{1210 + r * 60}" width="38" height="48" fill="#b08968" stroke="#5e3023" stroke-width="3"/>')
    # lamp
    o.append('<line x1="1010" y1="1560" x2="1010" y2="1150" stroke="#222" stroke-width="12"/>'
             f'<circle cx="1010" cy="1140" r="30" fill="{GOLD}"/><circle cx="1010" cy="1140" r="90" fill="{GOLD}" opacity=".15"/>')
    return "".join(o)


def fog_floor13(t, strong=1.0):
    """Faint floor 13 floating in the fog with one warm window lit."""
    fl = 0.8 + 0.2 * math.sin(t * 2.5)
    o = [f'<g opacity="{0.55 * strong:.2f}"><rect x="300" y="300" width="480" height="200" fill="#8d99ae" opacity=".55"/>'
         '<rect x="290" y="285" width="500" height="22" fill="#8d99ae" opacity=".6"/>']
    for i in range(4):
        lit = i == 2
        o.append(f'<rect x="{330 + i * 112}" y="350" width="80" height="100" fill="{GOLD if lit else "#5c677d"}" '
                 f'opacity="{fl if lit else 0.6:.2f}"/>')
    o.append(f'<text x="540" y="270" {FONT} font-size="64" fill="#e0e1dd">13</text></g>')
    o.append(f'<circle cx="638" cy="400" r="{90 + 10 * math.sin(t * 2.5):.0f}" fill="{GOLD}" opacity="{0.2 * strong:.2f}"/>')
    # dotted "missing floors" between ground and 13
    o.append('<g stroke="#e0e1dd" stroke-width="4" stroke-dasharray="14 14" fill="none" opacity=".35">'
             '<rect x="160" y="560" width="760" height="400"/><line x1="160" y1="760" x2="920" y2="760"/></g>')
    return "".join(o)


def fog_bands(t):
    o = []
    for i in range(4):
        x = (t * (30 + i * 12) + i * 300) % 1600 - 400
        o.append(f'<ellipse cx="{x:.0f}" cy="{420 + i * 140}" rx="520" ry="70" fill="#e0e1dd" opacity=".16"/>')
    return "".join(o)


def bg_night(seed=0):
    random.seed(seed)
    o = [f'<defs><linearGradient id="n{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1f3b"/>'
         f'<stop offset="1" stop-color="#4a4e69"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#n{seed})"/>']
    for _ in range(40):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 900)}" r="{random.choice((2, 3))}" fill="#fff" opacity=".6"/>')
    o.append(f'<rect x="0" y="{GROUND}" width="1080" height="{1920 - GROUND}" fill="#6c757d"/>'
             f'<rect x="0" y="{GROUND}" width="1080" height="20" fill="#adb5bd"/>')
    return "".join(o)


def hook_sign():
    return (f'<g transform="translate(540,780)"><rect x="-470" y="-190" width="940" height="380" rx="34" fill="#0d0f16" '
            f'stroke="{PINK}" stroke-width="12"/>'
            f'<text x="0" y="-80" {FONT} font-size="64" fill="#ffffff">VAMOS A CONSTRUIR</text>'
            f'<text x="0" y="40" {FONT} font-size="92" fill="{GOLD}">EL EDIFICIO</text>'
            f'<text x="0" y="140" {FONT} font-size="70" fill="#ffffff">…CON VOSOTROS</text></g>')


def bar(x, y, w, val, total, k):
    fw = (w - 16) * (val / total) * k
    return (f'<rect x="{x}" y="{y}" width="{w}" height="90" rx="45" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="{x + w / 2}" y="{y + 64}" {FONT} font-size="54" fill="#ffffff" stroke="#111" stroke-width="3" '
            f'paint-order="stroke">{round(val * k)} / {total}</text>')


def card(x, y, w, h, lines, s=1.0, col=PINK):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="28" '
         f'fill="#0d0f16" stroke="{col}" stroke-width="10"/>')
    for txt, dy, fs, c in lines:
        o += f'<text x="0" y="{dy}" {FONT} font-size="{fs}" fill="{c}">{txt}</text>'
    return o + '</g>'


def portero(t, a, talk=True, wave=True):
    hy = -40 + 30 * math.sin(t * 6)
    return person(250, 1760, 0.36, face="joy", mouth=m(a) if talk else None,
                  hands=((-150, 240), (190, hy)) if wave else None, **PORTERO)


def hero_mailbox(x, y, s=1.0, tag=BUZON, k=1.0, t=0.0):
    """One big brass mailbox with the commenter's @ fully readable on its plate (k = plate pop)."""
    k = max(0.0, min(1.0, k))
    sh = 0.5 + 0.5 * math.sin(t * 5)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-330" y="-270" width="660" height="540" rx="26" fill="{GOLD}" opacity="{0.18 + 0.15 * sh:.2f}"/>'
            '<rect x="-300" y="-240" width="600" height="480" rx="22" fill="#b08968" stroke="#2b1408" stroke-width="12"/>'
            '<rect x="-220" y="-180" width="440" height="34" rx="10" fill="#2b1408"/>'
            '<text x="0" y="-60" ' + FONT + ' font-size="44" fill="#2b1408">BUZÓN N.º 1</text>'
            f'<g transform="scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            '<rect x="-300" y="0" width="600" height="110" rx="10" fill="#fefae0" stroke="#2b1408" stroke-width="6"/>'
            f'<text x="0" y="72" {FONT} font-size="50" fill="#111">{tag}</text></g>'
            '<circle cx="230" cy="180" r="16" fill="#2b1408"/></g>')


def name_plate(x, y, k, cur):
    """Brass plaque over the door: first name proposal + empty slot for more."""
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.5 + 0.5 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-430" y="-150" width="860" height="300" rx="28" fill="#0d0f16" stroke="{GOLD}" stroke-width="10"/>'
            f'<text x="0" y="-80" {FONT} font-size="40" fill="#ffffff">1.ª PROPUESTA DE NOMBRE</text>'
            f'<text x="0" y="20" {FONT} font-size="96" fill="{GOLD}">EDIFICIO {NOMBRE}</text>'
            f'<text x="0" y="105" {FONT} font-size="44" fill="{CYAN}">¿Y TÚ? EDIFICIO {cur}_____</text></g>')


def floors123(t, k):
    """Three floor cards: stories already told in pisos 1, 2 and 3."""
    items = (("PISO 1", "Cartas de 1960"), ("PISO 2", "El libro con su nombre"), ("PISO 3", "El cuarto del plano"))
    o = []
    for i, (p, st) in enumerate(items):
        kk = ease((k * 3) - i)
        if kk <= 0:
            continue
        y = 1300 - i * 190
        o.append(f'<g opacity="{kk:.2f}" transform="translate({540 + (1 - kk) * 300:.0f},{y})">'
                 '<rect x="-420" y="-75" width="840" height="150" rx="20" fill="#0d0f16" stroke="#ffffff" stroke-width="6"/>'
                 f'<rect x="-420" y="-75" width="220" height="150" rx="20" fill="{PINK}"/>'
                 f'<text x="-310" y="18" {FONT} font-size="46" fill="#ffffff">{p}</text>'
                 f'<text x="100" y="16" {FONT} font-size="44" fill="{GOLD}">{st}</text>'
                 f'<text x="370" y="20" {FONT} font-size="54" fill="{GREEN}">✓</text></g>')
    return "".join(o)


def vote_card(x, y, letter, title, sub, k, col, pulse=0.0):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.5 + 0.5 * k + 0.03 * pulse:.2f})" opacity="{k:.2f}">'
            f'<rect x="-460" y="-120" width="920" height="240" rx="28" fill="#0d0f16" stroke="{col}" stroke-width="10"/>'
            f'<circle cx="-370" cy="0" r="66" fill="{col}"/>'
            f'<text x="-370" y="28" {FONT} font-size="80" fill="#111">{letter}</text>'
            f'<text x="60" y="-10" {FONT} font-size="50" fill="#ffffff">{title}</text>'
            f'<text x="60" y="62" {FONT} font-size="42" fill="{col}">{sub}</text></g>')


def edificio_bar(t, D, subs=None, goal=50):
    """Closing card (last ~2 s): building bar SUBS/50 + 'Comenta y tu nombre sale en un buzón en el episodio 2'."""
    subs = SUBS if subs is None else subs
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    return (f'<g opacity="{k:.2f}"><rect width="1080" height="1920" fill="#0b0b1a" opacity=".82"/>'
            f'<text x="540" y="920" {FONT} font-size="54" fill="#fff">EL EDIFICIO DE LOS MISTERIOS</text>'
            '<rect x="140" y="990" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
            f'<rect x="150" y="1000" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
            f'<text x="540" y="1062" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{subs} / {goal}</text>'
            f'<text x="540" y="1240" {FONT} font-size="60" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke">'
            '¡Comenta y tu nombre sale</text>'
            f'<text x="540" y="1325" {FONT} font-size="60" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke">'
            'en un buzón en el episodio 2!</text></g>')


def hook_sign():
    return (f'<g transform="translate(540,560)"><rect x="-470" y="-150" width="940" height="300" rx="34" fill="#0d0f16" '
            f'stroke="{PINK}" stroke-width="12"/>'
            f'<text x="0" y="-50" {FONT} font-size="64" fill="#ffffff">EL PRIMER BUZÓN</text>'
            f'<text x="0" y="75" {FONT} font-size="88" fill="{GOLD}">YA TIENE DUEÑO</text></g>')


# ------------------------------------------------------------------ scenes
def s0(t, a, W, D):  # hook sign from frame 0 + the first mailbox with its @
    return hero_mailbox(540, 1120, 1.0, k=1.0, t=t) + portero(t, a)


def s1(t, a, W, D):  # it's @jimenagarcia6990's; proposes "A Renzo"; ask for more names
    tn = wa(W, ["Renzo", "llamarlo"], D * 0.45)
    if t < tn:
        o = hero_mailbox(540, 1000, 1.0, k=1.0, t=t)
        o += person(820, 1760, 0.36, face="joy", flip=True, pose="celebrate", **VECINA)
        return o + portero(t, a, wave=False)
    cur = "_" if int(t * 3) % 2 else " "
    o = fog_floor13(t, 0.5) + portal(t)
    o += name_plate(540, 720, ease((t - tn) / 0.35), cur)
    return o + portero(t, a, wave=False)


def s2(t, a, W, D):  # 23 -> 27 + pisos 1, 2 and 3 already told
    k = ease(t / 0.8)
    val = SUBS_EP0 + (SUBS - SUBS_EP0) * k
    tp = wa(W, ["pisos", "historias"], D * 0.4)
    o = fog_floor13(t, 0.3)
    o += bar(90, 560, 900, val, 50, 1.0)
    o += (f'<text x="540" y="720" {FONT} font-size="46" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'EP. 0: {SUBS_EP0}  →  HOY: {SUBS}</text>')
    if t >= tp:
        o += floors123(t, ease((t - tp) / 1.4))
    return o + portero(t, a, wave=False)


def s3(t, a, W, D):  # vote A / B for the next floor
    tb = wa(W, ["B"], D * 0.55)
    pulse = math.sin(t * 6)
    o = card(540, 560, 760, 130, [("PRÓXIMO PISO: VOTA", 20, 56, "#ffffff")], ease(t / 0.3), col=GOLD)
    o += vote_card(540, 860, "A", VOTO_A[0], VOTO_A[1], ease((t - 0.3) / 0.3), CYAN, pulse if t < tb else 0)
    if t >= tb:
        o += vote_card(540, 1160, "B", VOTO_B[0], VOTO_B[1], ease((t - tb) / 0.3), PINK, pulse)
    return o + portero(t, a, wave=False)


def s4(t, a, W, D):  # CTA: your name in a mailbox in episode 2; loop to the hook image; final 2 s bar
    o = mailboxes(540, 1050, ("@jimena…",), hi=1, t=t)  # box 1 taken, box 2 blinks "¿TÚ?"
    o += card(540, 620, 880, 220, [("COMENTA Y TU @", -20, 64, "#ffffff"), ("SALE EN EL EP. 2", 70, 64, GOLD)],
              ease(t / 0.3))
    o += portero(t, a)
    return o + edificio_bar(t, D)


SCENES = [
    dict(bg=bg_night(0) + hook_sign(), fn=s0),
    dict(bg=bg_night(1), fn=s1, h="Buzón n.º 1", sub="con su @"),
    dict(bg=bg_night(2), fn=s2, h="Somos 27"),
    dict(bg=bg_night(3), fn=s3),
    dict(bg=bg_night(0), fn=s4),
]

META = dict(
    title="El primer buzón de mi edificio ya tiene dueño",
    thumb="1.er BUZÓN",
    description="EL EDIFICIO DE LOS MISTERIOS · Episodio 1. ¡El primer buzón ya tiene dueño: @jimenagarcia6990! "
                "Gracias por ser la primera en comentar. Además propone llamar al edificio «A Renzo»: es la primera "
                "propuesta de nombre. ¿Tienes otra? Déjala en comentarios.\n\n"
                "Ya somos 27 (en el episodio 0 éramos 23) y ya han pasado historias en los pisos 1, 2 y 3.\n\n"
                "VOTA EL PRÓXIMO PISO (gana el más votado en comentarios y se hace en un próximo vídeo):\n"
                "A) Encontró una llave en su buzón… de un piso que no existe\n"
                "B) El ascensor para cada noche en su piso… y nadie lo llama\n\n"
                "REGLAS:\n"
                "1) Cada suscriptor sube el edificio.\n"
                "2) Si comentas, tu @ sale en un buzón del portal en el próximo episodio (solo el @).\n"
                "3) En cada episodio votáis qué historia pasa en el siguiente piso: dos títulos.\n"
                "4) A los 10.000 suscriptores se abre la planta 13.\n"
                "METAS: 50 portal y buzones · 100 planta 1 · 250 planta 2 · 500 azotea · 1.000 placa con el nombre "
                "votado · 2.500 sótano · 5.000 ascensor · 10.000 planta 13.\n\n"
                "#shorts #historias #misterio #eledificiodelosmisterios #planta13",
    tags=["El Edificio de los Misterios", "episodio 1", "buzón", "edificio suscriptores", "planta 13",
          "historias de misterio", "historias cortas", "comenta y sales", "votación", "shorts historias"],
    pinned="Vota el próximo piso: A) Encontró una llave en su buzón… de un piso que no existe · "
           "B) El ascensor para cada noche en su piso… y nadie lo llama. Comenta y tienes buzón en el episodio 2",
    related="Un edificio que sube con cada suscriptor",
    made_for_kids=False,
)

facts = [
    ("27 suscriptores del canal a 27/12/2026 (23 en el episodio 0, 25/12/2026)",
     "recuento dado por el estudio (27/12/2026) y EDIFICIO.md", "verificado"),
    ("Primer comentario del Ep. 0: @jimenagarcia6990, que propuso llamar al edificio «A Renzo»",
     "comentarios del Ep. 0 (dato del estudio, 27/12/2026)", "verificado"),
    ("Historias ya publicadas en los pisos 1, 2 y 3 (0029, 0031, 0032)", "channels/historias/EDIFICIO.md", "verificado"),
]
