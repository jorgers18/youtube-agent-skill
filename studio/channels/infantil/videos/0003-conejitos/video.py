"""¡APRENDEMOS! #2 — Contamos hasta 5 con conejitos. For children 2-5.

Same pattern as 0002-sonidos: question -> answer, big number on screen, gentle hops.
Bunnies arrive one by one; every number is said while the bunnies jump and the digit pops in.
"""
import math
from art import animal, bg_meadow, bg_room
from core import ease, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Contamos conejitos hasta cinco?",
    "Mira, un conejito. ¿Cuántos hay? ¡Uno!",
    "Llega otro conejito. ¿Cuántos hay? ¡Dos!",
    "Llega otro más. ¿Cuántos hay? ¡Tres!",
    "¡Y llegan dos más! Uno, dos, tres, cuatro, cinco.",
    "¿Cuántos conejitos hay? ¡Cinco!",
    "¡Otra vez, todos juntos! Uno, dos, tres, cuatro, cinco.",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

NUM = {1: ("uno", "1"), 2: ("dos", "2"), 3: ("tres", "3"), 4: ("cuatro", "4"), 5: ("cinco", "5")}
COLS = {1: "#ff6b6b", 2: "#4d96ff", 3: "#6bcb77", 4: "#c77dff", 5: "#ff9f1c"}


def _clean(w):
    return "".join(c for c in w.lower() if c.isalnum())


def times(W, n):
    """Every time number n is spoken (Whisper may write it as a word or as a digit)."""
    word, dig = NUM[n]
    return [s for w, s, e in W if _clean(w) in (word, dig)]


def tlast(W, n, default):
    ts = times(W, n)
    return ts[-1] if ts else default


def big_num(n, k, y=820):
    if k <= 0:
        return ""
    s = 0.4 + 0.6 * ease(k)
    return (f'<g transform="translate(540,{y}) scale({s:.2f}) rotate(-4)"><text x="0" y="0" font-family="DejaVu Sans" font-weight="bold" '
            f'font-size="300" text-anchor="middle" fill="{COLS[n]}" stroke="#fff" stroke-width="26" paint-order="stroke">{n}</text></g>')


def small_num(x, y, n, k):
    if k <= 0:
        return ""
    s = 0.4 + 0.6 * ease(k)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})"><circle r="62" fill="{COLS[n]}" stroke="#fff" stroke-width="10"/>'
            f'<text y="34" font-family="DejaVu Sans" font-weight="bold" font-size="96" text-anchor="middle" fill="#fff">{n}</text></g>')


def layout(n):
    sc = {1: 1.0, 2: 0.8, 3: 0.62, 4: 0.48, 5: 0.42}[n]
    sp = {1: 0, 2: 380, 3: 320, 4: 240, 5: 205}[n]
    return [540 + (i - (n - 1) / 2) * sp for i in range(n)], sc


def bunnies(t, n, new=0, y=1420, jump_at=None, talk=None, a=0.0):
    """n bunnies in a row; the last `new` ones hop in from the right; all jump after jump_at."""
    xs, sc = layout(n); out = ""
    for i, x in enumerate(xs):
        if i >= n - new:
            p = ease((t - 0.15 * (i - (n - new))) / 0.9)
            x = x + (1250 - x) * (1 - p)
            hop = abs(math.sin(t * 7)) * 60 * sc if p < 1 else 0
        else:
            hop = 6 * abs(math.sin(t * 3 + i))
        joy = jump_at is not None and t >= jump_at
        if joy:
            hop = abs(math.sin((t - jump_at) * 6 + i * 0.6)) * 90 * sc
        out += animal(x, y - hop, sc, kind="conejo", face="joy" if joy else "smile",
                      mouth=a if (talk == i and a > 0.05) else None, pose="celebrate" if joy else "stand",
                      flip=(x > 540))
    return out


def s0(t, a, W, D):  # hello: a bunny waves, two friends peek
    w = 22 * math.sin(t * 8)
    return (animal(230, 1420, 0.65, kind="conejo", face="joy")
            + animal(540, 1380, 0.8, kind="conejo", face="smile", mouth=a if a > 0.05 else None, hands=((-150, 200), (165 + w, -60)))
            + animal(850, 1420, 0.65, kind="conejo", face="joy", flip=True))


def count_scene(n, new):
    def fn(t, a, W, D):
        tn = tlast(W, n, D * 0.8)
        said = t >= tn
        return bunnies(t, n, new=new, jump_at=tn) + big_num(n, (t - tn) / 0.35 if said else 0)
    return fn


def s4(t, a, W, D):  # two more arrive, then each bunny gets its number as it is counted
    xs, sc = layout(5); out = bunnies(t, 5, new=2)
    for n in range(1, 6):
        ts = times(W, n)
        tn = ts[-1] if ts else D * (0.35 + 0.12 * n)
        if t >= tn:
            out += small_num(xs[n - 1], 1420 - 470 * sc - 70, n, (t - tn) / 0.3)
    return out


def s5(t, a, W, D):
    tn = tlast(W, 5, D * 0.8)
    return bunnies(t, 5, jump_at=tn) + big_num(5, (t - tn) / 0.35 if t >= tn else 0)


def s_repaso(t, a, W, D):  # recap: each bunny hops and shows its number when it is said
    xs, sc = layout(5); out = ""
    for n in range(1, 6):
        ts = times(W, n); tn = ts[-1] if ts else D * (0.3 + 0.13 * n)
        hop = abs(math.sin((t - tn) * 6)) * 60 if tn <= t < tn + 0.55 else 4 * abs(math.sin(t * 3 + n))
        out += animal(xs[n - 1], 1420 - hop, sc, kind="conejo", face="joy" if t >= tn else "smile", flip=(xs[n - 1] > 540))
        if t >= tn:
            out += small_num(xs[n - 1], 1420 - 470 * sc - 70, n, (t - tn) / 0.3)
    return out


def s6(t, a, W, D):  # goodbye with soft confetti
    w = 22 * math.sin(t * 8)
    xs, sc = layout(5); out = confetti_fall(t, 3, 50)
    for i, x in enumerate(xs):
        out += animal(x, 1420 - 6 * abs(math.sin(t * 3 + i)), sc, kind="conejo", face="joy", flip=(x > 540),
                      hands=((-150, 200), (165 + w, -60)) if i in (0, 4) else None)
    return out


SCENES = [
    dict(bg=bg_meadow(1), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_meadow(2), fn=count_scene(1, 1), h="¿Cuántos hay?"),
    dict(bg=bg_room(), fn=count_scene(2, 1), h="¿Cuántos hay?"),
    dict(bg=bg_meadow(3), fn=count_scene(3, 1), h="¿Cuántos hay?"),
    dict(bg=bg_meadow(5), fn=s4, h="¡Contamos!"),
    dict(bg=bg_room("#e0fbfc", "#98c1d9"), fn=s5, h="¿Cuántos conejitos?"),
    dict(bg=bg_room("#fff3b0", "#ffb4a2"), fn=s_repaso, h="¡Otra vez!"),
    dict(bg=bg_meadow(4), fn=s6, h="¡Muy bien, peques!"),
]

META = dict(
    title="Contamos hasta 5 con conejitos",
    thumb="¡1, 2, 3!",
    description="Contamos del 1 al 5 con los conejitos: uno, dos, tres, cuatro y cinco. Vídeo para niños pequeños de 2 a 5 años. "
                "#niños #números #aprender",
    tags=["contar hasta 5", "números para niños", "vídeos para niños", "aprender a contar", "conejitos", "infantil"],
    made_for_kids=True,
)

facts = [
    ("Los números del 1 al 5 en orden: uno, dos, tres, cuatro, cinco; en cada escena se ven tantos conejitos como el número que se dice",
     "RAE (numerales cardinales); comprobación visual en out/preview.png", "pendiente"),
]
