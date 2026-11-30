"""¡APRENDEMOS! #1 — ¿Cómo hacen los animales? (perro, gato, rana). For children 2-5.

Pattern for the kids channel: question -> pause -> answer with the sound, big sound word on screen, gentle moves.
"""
import math
from art import animal, bg_meadow, bg_room
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Jugamos a los sonidos de los animales?",
    "¿Cómo hace el perro? ¡Guau, guau!",
    "¿Cómo hace el gato? ¡Miau, miau!",
    "¿Cómo hace la rana? ¡Croac, croac!",
    "¡Qué bien! ¿Lo repetimos todos juntos?",
    "Perro, guau. Gato, miau. Rana, croac.",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]


def sound_word(txt, k, color="#ff6b6b"):
    """Big onomatopoeia that pops in (k 0..1)."""
    if k <= 0:
        return ""
    s = 0.4 + 0.6 * ease(k)
    return (f'<g transform="translate(540,1000) scale({s:.2f}) rotate(-6)"><text x="0" y="0" font-family="DejaVu Sans" font-weight="bold" '
            f'font-size="190" text-anchor="middle" fill="{color}" stroke="#fff" stroke-width="22" paint-order="stroke">{txt}</text></g>')


def ask_answer(kind, sound_key, label, color):
    """One animal: sways while the question is asked, jumps and shows the sound when it is said."""
    def fn(t, a, W, D):
        ts = wt(W, sound_key, D * 0.55)
        said = t >= ts
        hop = abs(math.sin((t - ts) * 6)) * 90 if said else 8 * abs(math.sin(t * 3))
        tilt = 0 if said else 6 * math.sin(t * 2.5)
        body = animal(540, 1380 - hop, 1.15, kind=kind, face="joy" if said else "smile",
                      mouth=a if (said and a > 0.05) else None, pose="celebrate" if said else "stand", tilt=tilt)
        return body + sound_word(label, (t - ts) / 0.35 if said else 0, color)
    return fn


def s0(t, a, W, D):  # three friends say hello
    w = 22 * math.sin(t * 8)
    return (animal(230, 1400, 0.7, kind="perro", face="joy", hands=((-150, 200), (165 + w, -60)))
            + animal(540, 1360, 0.75, kind="gato", face="smile", mouth=a if a > 0.05 else None)
            + animal(850, 1400, 0.7, kind="rana", face="joy", flip=True, hands=((-150, 200), (165 - w, -60))))


def s4(t, a, W, D):  # recap: each animal hops when its name is said
    out = ""
    for x, kind, key in ((230, "perro", "perro"), (540, "gato", "gato"), (850, "rana", "rana")):
        tk = wt(W, key, 99)
        hop = abs(math.sin((t - tk) * 6)) * 70 if tk <= t < tk + 1.0 else 0
        out += animal(x, 1400 - hop, 0.7, kind=kind, face="joy" if hop else "smile", flip=(x > 540))
    return out


def s5(t, a, W, D):  # goodbye with soft confetti
    w = 22 * math.sin(t * 8)
    return (confetti_fall(t, 3, 50)
            + animal(330, 1400, 0.8, kind="perro", face="joy", hands=((-150, 200), (165 + w, -60)))
            + animal(760, 1400, 0.8, kind="gato", face="joy", flip=True, mouth=a if a > 0.05 else None, hands=((-150, 200), (165 - w, -60))))


SCENES = [
    dict(bg=bg_meadow(1), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_meadow(2), fn=ask_answer("perro", "guau", "¡GUAU!", "#e76f51"), h="¿Cómo hace el perro?"),
    dict(bg=bg_room(), fn=ask_answer("gato", "miau", "¡MIAU!", "#f4a259"), h="¿Cómo hace el gato?"),
    dict(bg=bg_meadow(3), fn=ask_answer("rana", "croac", "¡CROAC!", "#2a9d8f"), h="¿Cómo hace la rana?"),
    dict(bg=bg_meadow(5), fn=s0, h="¿Lo repetimos juntos?"),
    dict(bg=bg_room("#e0fbfc", "#98c1d9"), fn=s4, h="¡Repasamos!"),
    dict(bg=bg_meadow(4), fn=s5, h="¡Muy bien, peques!"),
]

META = dict(
    title="¿Cómo hacen los animales? Perro, gato y rana",
    thumb="¡GUAU!",
    description="Aprende con los animalitos cómo hacen el perro, el gato y la rana. Vídeo para niños pequeños de 2 a 5 años. "
                "#niños #animales #aprender",
    tags=["sonidos de animales", "vídeos para niños", "aprender", "animales para bebés", "infantil"],
    made_for_kids=True,
)

facts = [
    ("Onomatopeyas en español: perro 'guau', gato 'miau', rana 'croac'", "RAE / uso común en libros infantiles", "pendiente"),
]
