"""MENSAJE DE MAÑANA · CAPÍTULO 4 — "La voz".

Serie original de ficción (ficha: studio/channels/historias/series/mensaje-de-manana.md). Lucía contesta el móvil que
sonaba en el faro y oye su propia voz, más mayor: la llama desde ese mismo faro, pero desde mañana. "Tienes hasta el
amanecer para encontrar a Marcos. A tu hermano." Cliffhanger: Lucía no tiene hermanos... o eso creía. Sin violencia:
solo misterio.

Continuity: Lucía, fonts and colours from chapter 1; photo and lighthouse from chapter 2; Dani, old phones, the ringing
close-up, torches and the lighthouse interior from chapter 3 (imported by path). New here: the future Lucía (ghostly,
older), the voice waveform, static, the dawn countdown and the "call ended" screen.
"""
import importlib.util
import math
import os
import random
from core import ease, wt

_here = os.path.dirname(os.path.abspath(__file__))


def _load(folder, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_here, "..", folder, "video.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


c1 = _load("0001-mensaje-de-manana-cap1", "mdm_cap1")
c2 = _load("0002-mensaje-de-manana-cap2", "mdm_cap2")
c3 = _load("0003-mensaje-de-manana-cap3", "mdm_cap3")
lucia, rain = c1.lucia, c1.rain
PINK, VIOLET, CYAN, RED, GOLD, FONT = c1.PINK, c1.VIOLET, c1.CYAN, c1.RED, c1.GOLD, c1.FONT
photo, lighthouse = c2.photo, c2.lighthouse
dani, old_phone, big_caller, flashlight, dust_motes = c3.dani, c3.old_phone, c3.big_caller, c3.flashlight, c3.dust_motes

TAG = "CAPÍTULO 4"

LINES = [
    "En el capítulo anterior, en el faro abandonado, un móvil viejo empezó a sonar... con el número de Lucía.",
    "Lucía contestó. Al otro lado, entre interferencias, solo se oía el mar.",
    "Luego, una voz. Era su propia voz... pero más mayor. Más cansada.",
    "Soy tú, le dijo. Te llamo desde este mismo faro... pero desde mañana.",
    "Tienes hasta el amanecer para encontrar a Marcos. A tu hermano. Y la llamada se cortó.",
    "Pero Lucía no tiene hermanos... o eso creía.",
    "Continuará... ¡Sígueme para no perderte el capítulo cinco!",
]

ORANGE = "#f4a261"


# ---------------------------------------------------------------- new props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def static(t, x0=0, y0=0, w=1080, h=1920, n=90, op=0.35, seed=0):
    """TV-like interference: short flickering dashes that change a few times per second."""
    random.seed(seed + int(t * 12))
    o = []
    for _ in range(n):
        x, y = random.randint(x0, x0 + w), random.randint(y0, y0 + h)
        o.append(f'<rect x="{x}" y="{y}" width="{random.randint(8, 50)}" height="4" fill="#fff" opacity="{random.uniform(0.2, 1) * op:.2f}"/>')
    return "".join(o)


def waveform(cx, cy, t, amp=1.0, width=900, col=CYAN, bars=31):
    """Voice waveform: symmetric bars; amp 0 = flat line."""
    o = []
    step = width / bars
    for i in range(bars):
        x = cx - width / 2 + i * step
        env = math.sin(math.pi * (i + 0.5) / bars)
        h = 10 + amp * env * (60 + 110 * abs(math.sin(t * 9 + i * 0.7) * math.cos(t * 4 + i * 0.3)))
        o.append(f'<rect x="{x:.0f}" y="{cy - h:.0f}" width="{step * 0.6:.0f}" height="{2 * h:.0f}" rx="8" fill="{col}" opacity=".85"/>')
    return "".join(o)


def future_lucia(x, y, s=1.0, k=1.0, t=0.0, **kw):
    """The Lucía of tomorrow: same design, darker hoodie and a lighter streak in the hair, ghostly and cyan-tinted."""
    tr = f'translate({x},{y}) scale({-s if kw.get("flip") else s},{s})'
    streak = (f'<g transform="{tr}"><path d="M30 -205 Q90 -190 112 -120 L96 -112 Q78 -170 24 -188 Z" fill="#d9d4cf"/>'
              f'<path d="M-60 -60 q12 6 24 0 M36 -60 q12 6 24 0" stroke="#7a5c4a" stroke-width="5" fill="none"/></g>')
    flick = 0.85 + 0.15 * math.sin(t * 17)
    return (f'<g opacity="{0.55 * k * flick:.2f}">'
            f'<ellipse cx="{x}" cy="{y - 150 * s:.0f}" rx="{330 * s:.0f}" ry="{520 * s:.0f}" fill="{CYAN}" opacity=".18"/>'
            + lucia(x, y, s, shirt="#3c096c", pants="#14142b", **kw) + streak
            + f'<rect x="{x - 260 * s:.0f}" y="{y - 420 * s:.0f}" width="{520 * s:.0f}" height="{880 * s:.0f}" fill="{CYAN}" opacity=".12"/>'
            '</g>')


def ear_phone(x, y, s=1.0, t=0.0):
    """Small old phone held at the ear (screen lit red: call from "Yo")."""
    return old_phone(x, y, s, lit=True, caller=True, dust=True, rot=-20, t=t)


def call_ended(x, y, s=1.0, k=1.0):
    """Close-up of the old phone screen: LLAMADA FINALIZADA, timer frozen."""
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">'
            '<rect x="-150" y="-340" width="300" height="640" rx="44" fill="#2b2d42" stroke="#111" stroke-width="8"/>'
            '<rect x="-115" y="-290" width="230" height="230" rx="12" fill="#0d1b2a"/>'
            f'<text x="0" y="-215" {FONT} font-size="26" fill="#8d99ae" text-anchor="middle">LLAMADA</text>'
            f'<text x="0" y="-180" {FONT} font-size="26" fill="#8d99ae" text-anchor="middle">FINALIZADA</text>'
            f'<text x="0" y="-105" {FONT} font-size="46" fill="{CYAN}" text-anchor="middle">3:03</text>'
            + "".join(f'<rect x="{-90 + c * 66}" y="{-20 + r * 70}" width="48" height="44" rx="10" fill="#8d99ae"/>'
                      for r in range(4) for c in range(3))
            + '</g>')


def sun_rising(x, y, k, t):
    """Sun peeking over the horizon: k 0..1 how far it has risen (the deadline)."""
    r = 150
    cy = y + r - 2 * r * 0.35 * k
    return (f'<clipPath id="hz"><rect x="0" y="0" width="1080" height="{y}"/></clipPath>'
            f'<g clip-path="url(#hz)"><circle cx="{x}" cy="{cy:.0f}" r="{r + 90 + 10 * math.sin(t * 3):.0f}" fill="{ORANGE}" opacity=".18"/>'
            f'<circle cx="{x}" cy="{cy:.0f}" r="{r}" fill="{ORANGE}"/></g>')


# ---------------------------------------------------------------- new backgrounds
def bg_interference():
    """Deep blue-black with horizontal scan lines (the line is open, only the sea)."""
    o = ['<defs><radialGradient id="it" cx=".5" cy=".55" r=".7"><stop offset="0" stop-color="#0f3057"/>'
         '<stop offset=".6" stop-color="#061629"/><stop offset="1" stop-color="#02060d"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#it)"/>']
    for k in range(0, 1920, 24):
        o.append(f'<rect x="0" y="{k}" width="1080" height="3" fill="#4cc9f0" opacity=".05"/>')
    return "".join(o)


def bg_mirror():
    """Violet void split by a faint vertical seam: here / tomorrow."""
    o = ['<defs><linearGradient id="mr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#240046"/>'
         '<stop offset=".5" stop-color="#10002b"/><stop offset="1" stop-color="#03304a"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#mr)"/>',
         f'<rect x="537" y="300" width="6" height="1500" fill="{CYAN}" opacity=".25"/>']
    random.seed(44)
    for _ in range(40):
        o.append(f'<circle cx="{random.randint(560, 1080)}" cy="{random.randint(300, 1800)}" r="3" fill="{CYAN}" opacity=".3"/>')
    return "".join(o)


def bg_lantern_tomorrow():
    """The top of the lighthouse seen from outside, under a sky that is already turning into tomorrow."""
    random.seed(52)
    o = ['<defs><linearGradient id="lt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
         '<stop offset=".7" stop-color="#3c096c"/><stop offset="1" stop-color="#7b2cbf"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#lt)"/>']
    for _ in range(50):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1200)}" r="{random.choice((2, 3))}" fill="#fff" opacity=".55"/>')
    return "".join(o)


def bg_dawn_sea():
    """Night sea with the first orange line on the horizon."""
    o = ['<defs><linearGradient id="ds" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0f2e"/>'
         '<stop offset=".45" stop-color="#3a1d4a"/><stop offset=".56" stop-color="#b5523b"/>'
         '<stop offset=".57" stop-color="#0b2545"/><stop offset="1" stop-color="#050a1a"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#ds)"/>']
    for k in range(9):
        y = 1130 + k * 85
        o.append(f'<path d="M0 {y} Q270 {y - 18} 540 {y} T1080 {y}" stroke="{ORANGE}" stroke-width="4" fill="none" opacity="{0.2 - k * 0.02:.2f}"/>')
    return "".join(o)


def bg_cliff_predawn():
    """Chapter 2's cliff, but with a thin band of dawn behind the sea."""
    return c2.bg_cliff_night() + (
        '<defs><linearGradient id="pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4a261" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#f4a261" stop-opacity=".35"/></linearGradient></defs>'
        '<rect x="0" y="1150" width="1080" height="270" fill="url(#pd)"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: the ringing phone "Yo" from chapter 3
    ring = 0.6 + 0.4 * math.sin(t * 8)
    k = ease(t / 0.6)
    return (big_caller(540, 1080, 0.9 + 0.1 * k, ring=ring, t=t)
            + lucia(200, 1760, 0.38, face="shock", hands=((-140, 120), (150, 20)))
            + dani(880, 1760, 0.38, face="shock", flip=True, hands=((-130, 140), (170, 30))))


def s1(t, a, W, D):  # she answers: phone to the ear; static and sea waves on "mar"
    tc, tm = wt(W, "contestó", D * 0.15), wt(W, "mar", D * 0.85)
    up = ease((t - tc) / 0.5) if t >= tc else 0
    sea = ease((t - tm) / 0.5) if t >= tm else 0
    o = [static(t, 0, 300, 1080, 900, n=70, op=0.3 + 0.2 * up, seed=3)]
    for k in range(4):  # sea "sound" waves coming out of the phone
        y = 760 + k * 70
        o.append(f'<path d="M140 {y} Q340 {y - 40 * sea} 540 {y} T940 {y}" stroke="{CYAN}" stroke-width="10" fill="none" '
                 f'stroke-linecap="round" opacity="{(0.15 + 0.6 * sea) * (1 - k * 0.18):.2f}" '
                 f'transform="translate({-60 * math.sin(t * 2 + k):.0f},0)"/>')
    hx, hy = int(170 - 40 * up), int(60 - 230 * up)
    o.append(dani(800, 1680, 0.55, face="smile" if up < 1 else "shock", flip=True, hands=((-130, 150), (150, 40))))
    o.append(flashlight(900, 1650, 0.8, ang=-120, flick=0.7 + 0.3 * math.sin(t * 11)))
    o.append(lucia(380, 1640, 0.62, face="shock", hands=((-140, 160), (hx, hy))))
    o.append(ear_phone(380 + 0.62 * hx, 1640 + 0.62 * hy + 30, 0.42 + 0.1 * (1 - up), t=t))
    return "".join(o)


def s2(t, a, W, D):  # "una voz": the waveform wakes up; the ghostly older Lucía appears on "mayor"
    tv, tp, tm = wt(W, "voz", D * 0.1), wt(W, "propia", D * 0.35), wt(W, "mayor", D * 0.65)
    amp = ease((t - tv) / 0.4) if t >= tv else 0
    fk = ease((t - tm) / 0.8) if t >= tm else 0
    o = [waveform(540, 520, t, amp=amp, width=880)]
    o.append(lucia(290, 1580, 0.6, face="shock" if t >= tp else "sad", hands=((-140, 160), (150, 40))))
    if fk:
        o.append(future_lucia(790, 1580, 0.6, k=fk, t=t, face="sad", flip=True, hands=((-140, 160), (150, 160))))
    else:
        o.append(f'<text x="790" y="1300" {FONT} font-size="220" fill="{CYAN}" opacity="{0.25 + 0.15 * math.sin(t * 5):.2f}" text-anchor="middle">?</text>')
    return "".join(o)


def s3(t, a, W, D):  # "Soy tú" pops; the dark lighthouse; a date chip flips to MAÑANA on "mañana"
    ty, tf, tm = wt(W, "Soy", D * 0.05), wt(W, "faro", D * 0.5), wt(W, "mañana", D * 0.85)
    o = [lighthouse(540, 1820, 1.9)]
    # voice rings radiating from the lantern room
    if t >= tf:
        for k in range(4):
            ph = ((t - tf) * 0.8 + k / 4) % 1
            o.append(f'<circle cx="540" cy="1060" r="{60 + 420 * ph:.0f}" fill="none" stroke="{CYAN}" stroke-width="8" opacity="{0.5 * (1 - ph):.2f}"/>')
    if t >= ty:
        o.append(text_pop("«SOY TÚ»", 540, 620, ease((t - ty) / 0.4), size=130, fill=CYAN))
    if t >= tm:
        k = ease((t - tm) / 0.4)
        on = math.sin(t * 9) > -0.3
        o.append(f'<g transform="translate(540,820) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
                 f'<rect x="-230" y="-55" width="460" height="90" rx="45" fill="{RED}" opacity="{0.95 if on else 0.4}"/>'
                 f'<text x="0" y="12" {FONT} font-size="50" fill="#fff" text-anchor="middle">DESDE MAÑANA</text></g>')
    return "".join(o)


def s4(t, a, W, D):  # dawn deadline: sun creeping up; MARCOS appears; "HERMANO"; the call ends on "cortó"
    tma, th, tc = wt(W, "Marcos", D * 0.4), wt(W, "hermano", D * 0.6), wt(W, "cortó", D * 0.88)
    o = [sun_rising(540, 1090, min(1, t / D), t)]
    if t < tc:
        o.append(f'<text x="540" y="1000" {FONT} font-size="44" fill="#fff" opacity=".8" text-anchor="middle">HASTA EL AMANECER</text>')
        if t >= tma:
            o.append(text_pop("MARCOS", 540, 620, ease((t - tma) / 0.4), size=170, fill=ORANGE))
        if t >= th:
            o.append(text_pop("TU HERMANO", 540, 790, ease((t - th) / 0.4), size=90, fill="#fff"))
        o.append(waveform(540, 1500, t, amp=0.8, width=760, col=CYAN, bars=25))
    else:
        k = ease((t - tc) / 0.3)
        o.append(waveform(540, 1500, t, amp=0, width=760, col="#8d99ae", bars=25))
        o.append(call_ended(540, 1250, 0.8, k))
    return "".join(o)


def s5(t, a, W, D):  # cliffhanger: Lucía holds the photo; the boy glows; red pulse on "creía"
    tn, tc = wt(W, "no", D * 0.2), wt(W, "creía", D * 0.8)
    glow = (0.6 + 0.4 * math.sin(t * 6)) if t >= tc else 0.0
    k = ease((t - tn) / 0.8) if t >= tn else 0
    o = [photo(560, 960, 0.85 + 0.12 * k, dev=1.0, unfold=1.0, rot=4, reveal_glow=glow),
         lucia(540, 1880, 0.55, face="sad" if t < tc else "shock", hands=((-160, -40), (160, -40)))]
    if t >= tc:
        o.append(f'<rect width="1080" height="1920" fill="{RED}" opacity="{max(0, 0.35 - (t - tc) * 0.8):.2f}"/>')
        o.append(text_pop("¿HERMANO?", 540, 430, ease((t - tc) / 0.4), size=120, fill=PINK))
    return "".join(o)


def s6(t, a, W, D):  # CTA: the dark lighthouse before dawn; "CONTINUARÁ..."
    k = ease(t / 0.5)
    txt = text_pop("CONTINUARÁ...", 540, 1730, k, size=96, fill=PINK)
    pulse = 0.5 + 0.5 * math.sin(t * 8)
    win = (f'<circle cx="760" cy="1000" r="{40 + 20 * pulse:.0f}" fill="{CYAN}" opacity="{0.2 + 0.25 * pulse:.2f}"/>'
           f'<rect x="748" y="985" width="24" height="34" rx="6" fill="{CYAN}"/>')
    return lighthouse(760, 1150, 1.0) + win + rain(t, 13, 70, 0.3) + txt


SCENES = [
    dict(bg=c3.bg_silence(), fn=s0, h="En el capítulo anterior...", sub="Llamada de: YO"),
    dict(bg=bg_interference(), fn=s1, h="Lucía contesta", sub="...solo se oye el mar"),
    dict(bg=bg_mirror(), fn=s2, h="Su propia voz", sub="...pero más mayor"),
    dict(bg=bg_lantern_tomorrow(), fn=s3, h="«Soy tú»"),
    dict(bg=bg_dawn_sea(), fn=s4, h="Hasta el amanecer"),
    dict(bg=c2.bg_photo_red(), fn=s5, h="Lucía no tiene hermanos...", sub="...¿o sí?"),
    dict(bg=bg_cliff_predawn(), fn=s6, h="Mensaje de mañana", sub="Capítulo 5, muy pronto"),
]

META = dict(
    title="Mensaje de mañana · Capítulo 4: Me llamé a mí misma",
    thumb="ERA MI VOZ... DE MAÑANA",
    description="Lucía contesta el móvil que sonaba en el faro de Punta Gris y oye su propia voz, más mayor: la llama "
                "desde ese mismo faro, pero desde mañana. Le da un plazo, hasta el amanecer, para encontrar a Marcos, "
                "su hermano. El problema: Lucía no tiene hermanos… o eso creía. Capítulo 4 de «Mensaje de mañana», una "
                "historia original de misterio por entregas. ¿Quién es Marcos? Te leo en comentarios. "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 4", "mensaje de mañana",
          "faro", "viaje en el tiempo", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugar (Punta Gris) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
