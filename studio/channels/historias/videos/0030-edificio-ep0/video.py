"""EL EDIFICIO DE LOS MISTERIOS — Episodio 0: se abre el portal.

Serie de comunidad del canal (studio/COMUNIDAD.md; estado en channels/historias/EDIFICIO.md). Un edificio que gana
plantas con los suscriptores; quien comenta sale con su @ en un buzón del portal; en cada episodio se vota qué historia
pasa en el siguiente piso (dos títulos). A los 10.000 se abre la planta 13 (guiño a "Su edificio tiene 12 plantas… y el
ascensor marcó la 13", el mayor éxito del canal).
25/12/2026: 23 suscriptores → solo la planta baja: un portal con buzones vacíos; arriba, en la niebla, la planta 13
con una luz encendida. Metas: 50 portal + buzones · 100 planta 1 · 250 planta 2 · 500 azotea · 1.000 placa con el
nombre votado · 2.500 sótano · 5.000 ascensor · 10.000 planta 13. Primera votación: el nombre del edificio.
Nada de terror: noche cálida, farolas, tono de juego.

Estructura copiada de deportes/0034-estadio-ep0 (5 frases, ~20-23 s, cartel desde el fotograma 0).
Ganchos:
  1. "Vamos a construir un edificio de misterios... con vosotros."   <- ELEGIDO: mete al espectador desde la primera
     palabra y cierra en bucle con "...porque" -> "Vamos a construir...".
  2. "Este edificio solo tiene portal... y la planta trece."  (intriga, pero no explica la serie)
  3. "¿Y si cada suscriptor sube una planta de este edificio?"   (pregunta débil)
"""
import math
import random
from art import person
from core import ease, wt

TAG = "EL EDIFICIO · EP. 0"

LINES = [
    "Vamos a construir un edificio de misterios... con vosotros.",
    "Hoy solo hay un portal con los buzones vacíos... y somos veintitrés.",
    "Cada suscriptor sube el edificio, y en cada piso pasa la historia que elijáis entre dos.",
    "Si comentas, tu arroba sale en un buzón. Y a los diez mil... se abre la planta trece.",
    "¿Cómo se llama el edificio? Comenta tu nombre y suscríbete, porque...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
PINK, GOLD, CYAN, GREEN = "#f72585", "#ffd166", "#4cc9f0", "#80ed99"
GROUND = 1560
PORTERO = dict(skin="tan", hair="buzz", haircol="#e9ecef", shirt="#1d3557", pants="#22223b", cap="#1d3557")
VECINA = dict(skin="brown", hair="curly", haircol="#1b1b1b", shirt=PINK, pants="#3d405b")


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


# ------------------------------------------------------------------ HUD
MILESTONES = [("50", "BUZONES"), ("100", "PLANTA 1"), ("250", "PLANTA 2"), ("500", "AZOTEA"), ("10.000", "PLANTA 13")]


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


def edificio_bar(t, D, subs=23, goal=50):
    """Closing card shared by every Short of the channel (last ~2 s)."""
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
            f'<text x="540" y="1240" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke">'
            '¡Comenta y tu nombre</text>'
            f'<text x="540" y="1330" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke">'
            'sale en un buzón!</text></g>')


def portero(t, a, talk=True, wave=True):
    hy = -40 + 30 * math.sin(t * 6)
    return person(250, 1760, 0.36, face="joy", mouth=m(a) if talk else None,
                  hands=((-150, 240), (190, hy)) if wave else None, **PORTERO)


# ------------------------------------------------------------------ scenes
def s0(t, a, W, D):  # hook sign from frame 0 + building with only the portal + floor 13 in the fog
    return fog_floor13(t, 0.6) + fog_bands(t) + portal(t) + portero(t, a)


def s1(t, a, W, D):  # empty mailboxes; "23" big
    tb = wa(W, ["buzones"], D * 0.45)
    tn = wa(W, ["veintitrés", "23"], D * 0.75)
    o = portal(t, big=True)
    if t >= tb:
        o += card(540, 1360, 520, 110, [("VACÍOS", 22, 64, "#ffffff")], ease((t - tb) / 0.3), col=GOLD)
    if t >= tn:
        s = 0.3 + 0.7 * ease((t - tn) / 0.3)
        o += card(540, 600, 560, 300, [("SOMOS", -40, 60, "#ffffff"), ("23", 110, 170, GOLD)], s)
    o += portero(t, a)
    return o


def s2(t, a, W, D):  # bar 23/50 + milestones (floors) + vote of two titles
    tv = wa(W, ["elijáis", "dos"], D * 0.75)
    k = ease(t / 1.2)
    o = fog_floor13(t, 0.4) + portal(t)
    o += bar(90, 520, 900, 23, 50, k)
    o += (f'<text x="540" y="670" {FONT} font-size="48" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">'
          f'¡FALTAN {50 - round(23 * k)} PARA LOS BUZONES!</text>')
    o += '<rect x="40" y="710" width="1000" height="170" rx="26" fill="#0d0f16" opacity=".88"/>'
    for i, (n, lab) in enumerate(MILESTONES):
        x = 140 + i * 200
        col = GOLD if i < 4 else PINK
        o += f'<text x="{x}" y="785" {FONT} font-size="44" fill="{col}">{n}</text>'
        o += f'<text x="{x}" y="840" {FONT} font-size="26" fill="#ffffff">{lab}</text>'
    if t >= tv:
        p = ease((t - tv) / 0.3)
        o += card(540, 1020, 820, 200, [("PISO 1: ¿QUÉ HISTORIA?", -30, 50, "#ffffff"),
                                       ("A  o  B", 55, 64, GOLD)], 0.5 + 0.5 * p)
    o += portero(t, a, wave=False)
    return o


def s3(t, a, W, D):  # your @ on a mailbox + floor 13 at 10,000
    ta = wa(W, ["arroba", "buzón"], D * 0.3)
    t13 = wa(W, ["trece"], D * 0.85)
    if t < t13:
        tags = ("@tú", "@ana_09", "@tu_nombre", "@misterio", "@pepe") if t >= ta else ()
        o = portal(t, tags=tags, hi=len(tags), big=True)
        o += person(820, 1760, 0.36, face="joy", flip=True, pose="celebrate" if t >= ta else "stand", **VECINA)
        o += portero(t, a, wave=False)
        return o
    p = ease((t - t13) / 0.4)
    o = fog_floor13(t, 1.0) + portal(t)
    o += card(540, 820, 760, 210, [("10.000", -10, 90, GOLD), ("SE ABRE LA PLANTA 13", 70, 46, "#ffffff")], 0.5 + 0.5 * p)
    return o + portero(t, a, wave=False)


def s4(t, a, W, D):  # vote: building name + loop to hook image; final 2 s building bar
    o = fog_floor13(t, 0.6) + fog_bands(t) + portal(t) + portero(t, a)
    tc = wa(W, ["Comenta"], D * 0.45)
    k = ease(t / 0.3)
    cur = "_" if int(t * 3) % 2 else " "
    lines = [("¿CÓMO SE LLAMA", -60, 56, "#ffffff"), ("EL EDIFICIO?", 10, 56, "#ffffff")]
    if t >= tc:
        lines += [(f"EDIFICIO {cur}______", 90, 50, GOLD)]
    o += card(540, 1050 - 120, 860, 250, lines, 0.4 + 0.6 * k)
    return o + edificio_bar(t, D)


SCENES = [
    dict(bg=bg_night(0) + hook_sign(), fn=s0),
    dict(bg=bg_night(1), fn=s1, h="Hoy: el portal", sub="y los buzones vacíos"),
    dict(bg=bg_night(2), fn=s2, h="Cada suscriptor = +edificio"),
    dict(bg=bg_night(3), fn=s3, h="¿Comentas? Tu @ en un buzón", sub="episodio 1"),
    dict(bg=bg_night(0), fn=s4),
]

META = dict(
    title="Un edificio que sube con cada suscriptor",
    thumb="23/50",
    description="Empieza EL EDIFICIO DE LOS MISTERIOS: un edificio que construimos entre todos. Hoy solo hay un portal "
                "con los buzones vacíos y somos 23. Arriba, en la niebla, ya se ve la planta 13…\n\nREGLAS:\n"
                "1) Cada suscriptor sube el edificio. Metas: 50 portal y buzones · 100 planta 1 · 250 planta 2 · "
                "500 azotea · 1.000 placa con el nombre que elijáis · 2.500 sótano · 5.000 ascensor · 10.000 se abre "
                "la planta 13.\n"
                "2) Si comentas, tu @ sale en un buzón del portal en el próximo episodio (solo el @, nada de nombres reales).\n"
                "3) En cada episodio votáis qué historia pasa en el siguiente piso: dos títulos, gana el más votado.\n"
                "4) A los 10.000 suscriptores se abre la planta 13.\n"
                "Primera votación: ¿cómo se llama el edificio? Deja tu nombre en los comentarios.\n\n"
                "#shorts #historias #misterio #eledificiodelosmisterios #planta13",
    tags=["El Edificio de los Misterios", "construir un edificio", "edificio suscriptores", "planta 13",
          "historias de misterio", "historias cortas", "comenta y sales", "shorts historias"],
    pinned="Comenta cómo llamarías al edificio. Los que comentéis tendréis vuestro buzón en el episodio 1",
    related="Recibe cartas para un hombre que murió en 1960 (0029-cartas-1960)",
    made_for_kids=False,
)

facts = [
    ("'El Edificio de los Misterios' es una serie propia del canal: un edificio animado que crece con los "
     "suscriptores; 23 suscriptores a 25/12/2026 (episodio 0)",
     "studio/COMUNIDAD.md y channels/historias/EDIFICIO.md; recuento dado por el estudio (25/12/2026)",
     "no aplica (serie propia, sin datos externos)"),
]
