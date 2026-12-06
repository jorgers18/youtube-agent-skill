"""MENSAJE DE MAÑANA · CAPÍTULO 1 — "El mensaje".

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lucía recibe a las 3:03 un
mensaje desde su propio número con fecha de mañana: "No abras la puerta cuando llamen tres veces". Llaman tres veces,
no abre... y llega otro: "Ya está dentro." Misterio sin violencia: nadie sale herido, nada se ve.

Own art only: Lucía (person() + long hair drawn here), a generic phone, night backgrounds defined in this file.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 1"

LINES = [
    "A las tres y tres de la madrugada, Lucía recibió un mensaje... desde su propio número.",
    "Lo había enviado ella misma. Pero la fecha del mensaje era de mañana.",
    "Solo decía: no abras la puerta cuando llamen tres veces.",
    "Pensó que era una broma y volvió a dormirse... hasta que llamaron a la puerta.",
    "Una vez. Dos veces. Tres veces. Lucía no se movió.",
    "Entonces el móvil vibró otra vez. Un mensaje nuevo: ya está dentro.",
    "Continuará... ¡Sígueme para no perderte el capítulo dos!",
]

PINK, VIOLET, CYAN, RED, GOLD = "#f72585", "#7b2cbf", "#4cc9f0", "#e63946", "#ffd166"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAIR = "#4a2c1d"
LUCIA = dict(skin="light", hair="short", haircol=HAIR, shirt=VIOLET, pants="#22223b", shoes="#111")


# ---------------------------------------------------------------- characters and props
def lucia(x, y, s=1.0, flip=False, tilt=0, **kw):
    """Lucía: the generic person rig with long hair drawn behind the head (series look, reuse in later chapters)."""
    tr = f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    back = f'<g transform="{tr}"><path d="M-128 -110 Q-150 60 -112 130 L112 130 Q150 60 128 -110 Z" fill="{HAIR}"/></g>'
    return back + person(x, y, s, flip=flip, tilt=tilt, **{**LUCIA, **kw})


def wrap(lines, x, y0, size, fill="#fff", lh=1.25, anchor="start"):
    return "".join(f'<text x="{x}" y="{y0 + i * size * lh:.0f}" {FONT} font-size="{size}" fill="{fill}" text-anchor="{anchor}">{ln}</text>'
                   for i, ln in enumerate(lines))


def phone(x, y, s=1.0, msg=(), date="", date_alert=False, glow=1.0, buzz=0.0, t=0.0, blink=True):
    """Generic smartphone (no brand): 3:03 clock, chat from "Yo" with a message bubble. buzz 0..1 shakes it."""
    dx = math.sin(t * 70) * 10 * buzz
    o = [f'<g transform="translate({x + dx:.1f},{y}) scale({s})">']
    o.append(f'<ellipse cx="0" cy="0" rx="330" ry="420" fill="{CYAN}" opacity="{0.12 * glow:.2f}"/>'
             f'<ellipse cx="0" cy="0" rx="250" ry="340" fill="{CYAN}" opacity="{0.12 * glow:.2f}"/>')
    if buzz > 0.05:
        for sd in (-1, 1):
            o.append(f'<path d="M{sd * 185} -120 q{sd * 25} 40 0 80 M{sd * 215} -150 q{sd * 35} 70 0 140" stroke="#fff" '
                     f'stroke-width="9" fill="none" stroke-linecap="round" opacity="{buzz:.2f}"/>')
    o.append('<rect x="-160" y="-300" width="320" height="600" rx="46" fill="#111" stroke="#3a3a4a" stroke-width="6"/>'
             '<rect x="-142" y="-280" width="284" height="560" rx="32" fill="#0d1b2a"/>'
             '<rect x="-40" y="-272" width="80" height="18" rx="9" fill="#111"/>')
    o.append(f'<text x="-118" y="-232" {FONT} font-size="26" fill="#fff">3:03</text>'
             '<rect x="78" y="-252" width="40" height="20" rx="5" fill="none" stroke="#fff" stroke-width="3"/>'
             '<rect x="82" y="-248" width="12" height="12" fill="#fff"/>')
    # chat header: contact "Yo"
    o.append(f'<rect x="-142" y="-215" width="284" height="80" fill="#1b263b"/><circle cx="-92" cy="-175" r="28" fill="{PINK}"/>'
             f'<text x="-92" y="-165" {FONT} font-size="24" fill="#fff" text-anchor="middle">YO</text>'
             f'<text x="-50" y="-166" {FONT} font-size="30" fill="#fff">Yo</text>')
    if date:
        on = (not blink) or (math.sin(t * 9) > -0.3)
        col = RED if date_alert else "#8d99ae"
        o.append(f'<rect x="-125" y="-118" width="250" height="40" rx="20" fill="{col}" opacity="{0.95 if on else 0.35}"/>'
                 f'<text x="0" y="-90" {FONT} font-size="24" fill="#fff" text-anchor="middle">{date}</text>')
    if msg:
        h = 34 + 34 * len(msg)
        o.append(f'<rect x="-128" y="-60" width="256" height="{h}" rx="24" fill="#2a9d8f"/>'
                 + wrap(msg, -112, -18, 26))
    o.append('</g>')
    return "".join(o)


def rain(t, seed=3, n=70, op=0.35):
    random.seed(seed); o = []
    for _ in range(n):
        x = random.randint(-100, 1180); y0 = random.randint(0, 2000); v = random.uniform(1300, 1900)
        y = (y0 + v * t) % 2100 - 100
        o.append(f'<line x1="{x - 0.18 * y:.0f}" y1="{y:.0f}" x2="{x - 0.18 * y - 12:.0f}" y2="{y + 60:.0f}" stroke="#bde0fe" '
                 f'stroke-width="4" opacity="{op}" stroke-linecap="round"/>')
    return "".join(o)


def toc(x, y, k, rot=0):
    """Knock burst: 'TOC' with impact lines, k = 0..1 pop."""
    sc = 0.4 + 0.8 * k
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc:.2f})" opacity="{min(1, 2.5 * k):.2f}">'
            '<path d="M-150 0 L-110 -40 L-80 -100 L-20 -70 L30 -130 L60 -60 L140 -80 L110 -10 L160 40 L80 60 L90 130 L20 90 L-40 140 L-60 70 L-140 80 L-100 30 Z" '
            f'fill="{GOLD}" stroke="#111" stroke-width="8"/>'
            f'<text x="5" y="22" {FONT} font-size="66" fill="#111" text-anchor="middle">TOC</text></g>')


# ---------------------------------------------------------------- backgrounds (one per scene, all night/mystery)
def bg_bedroom_night(seed=1, wall="#14213d", moon=True):
    random.seed(seed)
    o = [f'<rect width="1080" height="1920" fill="{wall}"/>']
    for i in range(0, 1080, 120):
        o.append(f'<rect x="{i}" y="0" width="60" height="1350" fill="#000" opacity=".12"/>')
    o.append('<rect x="620" y="560" width="360" height="420" rx="10" fill="#0b132b" stroke="#2b2d42" stroke-width="22"/>')
    if moon:
        o.append('<circle cx="860" cy="660" r="62" fill="#f1faee"/><circle cx="885" cy="645" r="54" fill="#0b132b"/>')
    for _ in range(14):
        o.append(f'<circle cx="{random.randint(640, 960)}" cy="{random.randint(580, 960)}" r="3" fill="#fff" opacity=".7"/>')
    o.append('<line x1="800" y1="560" x2="800" y2="980" stroke="#2b2d42" stroke-width="16"/>'
             '<line x1="620" y1="770" x2="980" y2="770" stroke="#2b2d42" stroke-width="16"/>')
    o.append('<path d="M620 980 L980 980 L1080 1350 L470 1350 Z" fill="#a8dadc" opacity=".07"/>')  # moonlight on floor
    o.append('<rect x="0" y="1350" width="1080" height="570" fill="#1d1b2e"/>')
    for i in range(0, 1300, 150):
        o.append(f'<line x1="{i}" y1="1350" x2="{i - 260}" y2="1920" stroke="#141224" stroke-width="6"/>')
    o.append('<rect x="60" y="1060" width="190" height="300" rx="10" fill="#2b2d42"/><rect x="80" y="1100" width="150" height="16" fill="#3d405b"/>'
             '<rect x="80" y="1200" width="150" height="16" fill="#3d405b"/><path d="M105 1060 l40 -90 l40 90 Z" fill="#3d405b"/>')
    return "".join(o)


def bg_phone_void():
    o = ['<defs><radialGradient id="pv" cx=".5" cy=".62" r=".7"><stop offset="0" stop-color="#3c096c"/>'
         '<stop offset=".55" stop-color="#10002b"/><stop offset="1" stop-color="#05000f"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#pv)"/>']
    for k in range(9):
        r = 260 + k * 110
        o.append(f'<circle cx="540" cy="1250" r="{r}" fill="none" stroke="{PINK}" stroke-width="3" opacity="{0.22 - k * 0.02:.2f}"/>')
    random.seed(7)
    for k in range(12):  # floating digits of the clock, on a loose grid so they never overlap
        x = 90 + (k % 3) * 400 + random.randint(-40, 40); y = 760 + (k // 3) * 300 + random.randint(-40, 40)
        o.append(f'<text x="{x}" y="{y}" {FONT} font-size="{random.randint(36, 60)}" fill="#c77dff" opacity=".16">3:03</text>')
    return "".join(o)


def bg_hallway(wall="#1b1f3b", lamp="#ffd166", door="#3a2618", light_under=True):
    o = [f'<rect width="1080" height="1920" fill="{wall}"/>',
         '<path d="M0 0 L380 700 L700 700 L1080 0 Z" fill="#000" opacity=".25"/>',
         '<path d="M0 1920 L380 1500 L700 1500 L1080 1920 Z" fill="#2a1f1a"/>',
         '<path d="M0 0 L380 700 L380 1500 L0 1920 Z" fill="#000" opacity=".18"/>',
         '<path d="M1080 0 L700 700 L700 1500 L1080 1920 Z" fill="#000" opacity=".3"/>',
         f'<rect x="440" y="900" width="200" height="600" rx="6" fill="{door}"/><circle cx="610" cy="1200" r="10" fill="{GOLD}"/>']
    if light_under:
        o.append(f'<rect x="440" y="1492" width="200" height="8" fill="{lamp}"/><path d="M440 1500 L640 1500 L700 1560 L380 1560 Z" fill="{lamp}" opacity=".18"/>')
    o.append(f'<circle cx="540" cy="760" r="26" fill="{lamp}" opacity=".9"/><circle cx="540" cy="760" r="80" fill="{lamp}" opacity=".12"/>')
    for i, (x1, x2) in enumerate(((0, 380), (1080, 700))):
        for k in range(4):
            y1 = 300 + k * 380; y2 = 760 + k * 190
            o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="5" opacity=".25"/>')
    o.append('<rect x="120" y="1000" width="140" height="190" fill="#2b2d42" stroke="#4a4e69" stroke-width="10" transform="skewY(25)"/>')
    return "".join(o)


def bg_front_wall():
    o = ['<defs><linearGradient id="fw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0c1e"/>'
         '<stop offset="1" stop-color="#22223b"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#fw)"/>']
    for y in range(0, 1560, 110):
        off = 0 if (y // 110) % 2 == 0 else 90
        for x in range(-off, 1080, 180):
            o.append(f'<rect x="{x + 4}" y="{y + 4}" width="172" height="102" rx="4" fill="#1a1b33" opacity=".7"/>')
    o.append('<rect x="0" y="1560" width="1080" height="360" fill="#3d2b1f"/><rect x="0" y="1560" width="1080" height="14" fill="#5c4033"/>')
    o.append('<rect x="790" y="1380" width="200" height="40" rx="8" fill="#5c4033"/><path d="M820 1380 q20 -60 40 0 M880 1380 q20 -50 40 0" stroke="#6c757d" stroke-width="8" fill="none"/>')
    return "".join(o)


def bg_red_hall():
    o = ['<defs><radialGradient id="rh" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#3d0a1e"/>'
         '<stop offset="1" stop-color="#0a0208"/></radialGradient></defs>', '<rect width="1080" height="1920" fill="url(#rh)"/>',
         '<path d="M0 1920 L330 1450 L750 1450 L1080 1920 Z" fill="#1a0610"/>',
         '<rect x="380" y="780" width="320" height="670" rx="8" fill="#14040b" stroke="#2b0a18" stroke-width="10"/>']
    for k in range(5):
        o.append(f'<line x1="{120 + k * 210}" y1="0" x2="{120 + k * 210}" y2="1450" stroke="#000" stroke-width="40" opacity=".18"/>')
    return "".join(o)


def bg_house_rain():
    random.seed(11)
    o = ['<defs><linearGradient id="hr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
         '<stop offset=".7" stop-color="#240046"/><stop offset="1" stop-color="#3c096c"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#hr)"/>']
    for _ in range(40):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 700)}" r="{random.choice((2, 3))}" fill="#fff" opacity=".6"/>')
    o.append('<path d="M0 1500 Q300 1440 540 1480 T1080 1450 V1920 H0 Z" fill="#10002b"/>')
    o.append('<path d="M240 1500 V1050 L540 800 L840 1050 V1500 Z" fill="#1b1035"/><path d="M200 1070 L540 770 L880 1070" stroke="#0d0620" stroke-width="40" fill="none"/>')
    o.append('<rect x="680" y="860" width="60" height="140" fill="#1b1035"/><rect x="480" y="1300" width="120" height="200" fill="#0d0620"/>')
    o.append('<rect x="300" y="1130" width="130" height="120" fill="#0d0620"/>')
    return "".join(o)


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # 3:03 — the phone lights up; Lucía's face goes to shock on "propio"
    tp = wt(W, "propio", D * 0.75)
    shock = t >= tp
    buzz = max(0, 1 - t / 0.8)
    return (lucia(330, 1390, 0.95, face="shock" if shock else "smile", hands=((-150, 240), (130, 30)), tilt=-3 if shock else 0)
            + phone(770, 1250, 0.95, msg=("Hola, Lucía.",), glow=0.6 + 0.4 * ease(t / 0.4), buzz=buzz, t=t))


def s1(t, a, W, D):  # phone close-up: sender is "Yo"; date flashes red "MAÑANA" on "mañana"
    tm = wt(W, "mañana", D * 0.8)
    alert = t >= tm
    sc = 1.15 + 0.08 * ease(t / D)
    return phone(540, 1320, sc, msg=("Hola, Lucía.",), date="MAÑANA · 7 DIC" if alert else "Enviado por: Yo",
                 date_alert=alert, t=t, blink=alert)


def s2(t, a, W, D):  # the message itself, typed word by word in the bubble
    full = ["No abras", "la puerta", "cuando llamen", "tres veces."]
    n = max(1, min(4, int(1 + 4 * (t / max(0.5, D * 0.9)))))
    return (phone(540, 1300, 1.25, msg=tuple(full[:n]), date="MAÑANA · 7 DIC", date_alert=True, t=t, blink=False)
            + f'<rect width="1080" height="1920" fill="#000" opacity="{0.15 + 0.1 * math.sin(t * 2):.2f}"/>')


def bed(t, awake):
    """Lucía asleep in bed; eyes snap open when awake."""
    o = ['<rect x="150" y="1380" width="780" height="200" rx="30" fill="#3d2b1f"/><rect x="130" y="1250" width="60" height="420" rx="20" fill="#5c4033"/>'
         '<rect x="890" y="1330" width="60" height="340" rx="20" fill="#5c4033"/>'
         '<rect x="190" y="1300" width="250" height="110" rx="50" fill="#e0e1dd"/>']
    hy = 1290 - (40 if awake else 0)
    o.append(f'<path d="M190 {hy + 10} Q200 {hy - 110} 320 {hy - 110} Q440 {hy - 110} 440 {hy + 30} Z" fill="{HAIR}"/>'
             f'<circle cx="315" cy="{hy}" r="95" fill="#F2C9A0"/>'
             f'<path d="M220 {hy - 20} Q260 {hy - 120} 380 {hy - 90} Q330 {hy - 70} 300 {hy - 40} Z" fill="{HAIR}"/>')
    if awake:
        o.append(f'<circle cx="285" cy="{hy + 5}" r="18" fill="#fff" stroke="#222" stroke-width="5"/><circle cx="355" cy="{hy + 5}" r="18" fill="#fff" stroke="#222" stroke-width="5"/>'
                 f'<circle cx="285" cy="{hy + 5}" r="7" fill="#222"/><circle cx="355" cy="{hy + 5}" r="7" fill="#222"/>'
                 f'<ellipse cx="320" cy="{hy + 55}" rx="14" ry="18" fill="#5a1a1a"/>')
    else:
        o.append(f'<path d="M265 {hy + 5} q20 14 40 0 M335 {hy + 5} q20 14 40 0" stroke="#222" stroke-width="7" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M330 {1380 - (25 if awake else 0)} Q600 {1290 + 10 * math.sin(t * 2)} 930 1360 L930 1590 L330 1590 Z" fill="{VIOLET}"/>'
             f'<path d="M330 {1380 - (25 if awake else 0)} Q600 {1290 + 10 * math.sin(t * 2)} 930 1360" stroke="#9d4edd" stroke-width="14" fill="none"/>')
    if not awake:
        for k in range(3):
            p = (t * 0.6 + k / 3) % 1
            o.append(f'<text x="{430 + 90 * p + 30 * k:.0f}" y="{1150 - 260 * p:.0f}" {FONT} font-size="{40 + 30 * k}" fill="#fff" opacity="{1 - p:.2f}">z</text>')
    return "".join(o)


def s3(t, a, W, D):  # asleep, zzz... then a knock on "llamaron": eyes open
    tl = wt(W, "llamaron", D * 0.8)
    awake = t >= tl
    out = bed(t, awake)
    if awake:
        out += toc(820, 1050, ease((t - tl) / 0.25), rot=-8)
    return out


def s4(t, a, W, D):  # the front door shakes on each knock: Una / Dos / Tres; counter in the corner
    ts = [wt(W, "una", D * 0.1), wt(W, "dos", D * 0.3), wt(W, "tres", D * 0.5)]
    n = sum(t >= x for x in ts)
    last = ts[n - 1] if n else -9
    shake = 9 * math.sin((t - last) * 60) * max(0, 1 - (t - last) / 0.35) if n else 0
    o = [f'<g transform="translate({shake:.1f},0)">',
         '<rect x="300" y="760" width="480" height="810" rx="12" fill="#5c3a21" stroke="#2b1a0e" stroke-width="16"/>',
         '<rect x="350" y="820" width="380" height="300" rx="8" fill="#4a2e19"/><rect x="350" y="1170" width="380" height="340" rx="8" fill="#4a2e19"/>',
         f'<circle cx="540" cy="900" r="18" fill="#111" stroke="{GOLD}" stroke-width="6"/>',
         f'<circle cx="720" cy="1180" r="22" fill="{GOLD}"/><rect x="700" y="1175" width="50" height="14" rx="7" fill="{GOLD}"/>',
         f'<rect x="300" y="1560" width="480" height="10" fill="{GOLD}" opacity="{0.6 + 0.3 * math.sin(t * 5):.2f}"/></g>']
    for k in range(n):
        o.append(toc(540 + (-200, 220, 0)[k], 980 + (0, 160, 340)[k], ease((t - ts[k]) / 0.2), rot=(-10, 12, -4)[k]))
    o.append(f'<circle cx="930" cy="1700" r="80" fill="#111" stroke="{PINK}" stroke-width="8"/>'
             f'<text x="930" y="1730" {FONT} font-size="90" fill="{PINK}" text-anchor="middle">{n}</text>')
    o.append(lucia(140, 1560, 0.6, face="shock", hands=((-90, 60), (90, 60))))
    return "".join(o)


def s5(t, a, W, D):  # the light under the door goes out; phone buzzes: "Ya está dentro."
    tv, td = wt(W, "vibró", D * 0.2), wt(W, "dentro", D * 0.8)
    show = t >= td
    o = [lucia(300, 1420, 0.95, face="shock", hands=((-150, 240), (150, 20)), tilt=2 * math.sin(t * 25) if show else 0)]
    o.append(phone(790, 1180, 0.9, msg=("Ya está", "dentro.") if show else ("...",), date="MAÑANA · 7 DIC", date_alert=True,
                   buzz=1.0 if tv <= t < tv + 1.0 or show else 0.0, t=t, blink=False))
    if show:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.35 - (t - td) * 0.8):.2f}"/>')
    return "".join(o)


def s6(t, a, W, D):  # CTA: rain on the house, one window lights at 3:03, "CONTINUARÁ..."
    on = math.sin(t * 3) > 0
    win = (f'<rect x="300" y="1130" width="130" height="120" fill="{GOLD if on else "#0d0620"}"/>'
           + (f'<rect x="300" y="1130" width="130" height="120" fill="{GOLD}" opacity=".25" transform="scale(1)"/>'
              f'<circle cx="365" cy="1190" r="140" fill="{GOLD}" opacity=".12"/>' if on else ""))
    sil = '<circle cx="365" cy="1180" r="22" fill="#0d0620"/><rect x="345" y="1200" width="40" height="50" rx="12" fill="#0d0620"/>' if on else ""
    k = ease(t / 0.5)
    txt = (f'<g transform="translate(540,1700) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
           f'<text x="0" y="0" {FONT} font-size="96" fill="{PINK}" stroke="#111" stroke-width="8" paint-order="stroke" text-anchor="middle">CONTINUARÁ...</text></g>')
    return win + sil + rain(t, 5, 90, 0.4) + txt


SCENES = [
    dict(bg=bg_bedroom_night(1), fn=s0, big="3:03", sub="Mensaje de: YO"),
    dict(bg=bg_phone_void(), fn=s1, h="Lo envió ella misma", sub="...con fecha de mañana"),
    dict(bg=bg_hallway(), fn=s2, h="El mensaje decía:"),
    dict(bg=bg_bedroom_night(2, wall="#0b1d33", moon=False), fn=s3, h="¿Una broma?"),
    dict(bg=bg_front_wall(), fn=s4, h="Llaman a la puerta"),
    dict(bg=bg_red_hall(), fn=s5, h="Un mensaje nuevo"),
    dict(bg=bg_house_rain(), fn=s6, h="Mensaje de mañana", sub="Capítulo 2, muy pronto"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 1: Un SMS de su propio número",
    thumb="ENVIADO MAÑANA",
    description="A las 3:03 de la madrugada, Lucía recibe un mensaje desde su propio número… con fecha de mañana. "
                "Solo dice: «No abras la puerta cuando llamen tres veces». Capítulo 1 de «Mensaje de mañana», "
                "una historia original de misterio por entregas. ¿Qué crees que está pasando? Te leo en comentarios. "
                "#shorts #misterio #historias #suspense #creepypasta #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 1", "mensaje de mañana",
          "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
