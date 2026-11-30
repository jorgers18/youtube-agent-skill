"""¿SABÍAS QUE…? #1 — Las ranas no beben con la boca: absorben el agua por la piel.

Pilot for the kids channel: soft moves, one idea per line, made_for_kids=True.
"""
import math
from art import animal, bg_meadow, bg_room
from core import ease, wt, confetti_fall

TAG = "¿SABÍAS QUE…?"

LINES = [
    "¿Sabías que las ranas no beben agua con la boca?",
    "¡Hola, amiguitos! Soy Rita, la rana.",
    "Las ranas beben agua a través de su piel.",
    "Cuando se meten en un charco, su barriguita absorbe el agua, como una esponja.",
    "¡Así, sin abrir la boca, ya no tienen sed!",
    "¡Hasta la próxima, amiguitos!",
]


def pond(cx, cy, rx, ry, ripple=0.0):
    o = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#4cc9f0" stroke="#3a86ff" stroke-width="10"/>'
    for k in range(2):
        r = (ripple + k * 0.5) % 1.0
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * (0.3 + 0.7 * r):.0f}" ry="{ry * (0.3 + 0.7 * r):.0f}" fill="none" stroke="#fff" stroke-width="5" opacity="{1 - r:.2f}"/>'
    return o


def drops(t, cx, cy, n=6):
    o = ""
    for k in range(n):
        p = (t * 0.8 + k / n) % 1.0
        x = cx + 200 * math.cos(k * 1.3); y = cy + 120 + 120 * (1 - p)
        o += f'<path d="M{x:.0f} {y - 30:.0f} q18 26 0 40 q-18 -14 0 -40z" fill="#4cc9f0" opacity="{1 - p:.2f}" transform="translate(0,0)"/>'
    return o


def s0(t, a, W, D):  # frog peeks, shakes head on "no"
    tn = wt(W, "no", D * 0.3); shake = 10 * math.sin(t * 18) if tn <= t < tn + 0.8 else 0
    return animal(540, 1350 - 20 * abs(math.sin(t * 3)), 1.1, kind="rana", face="smile", mouth=a if a > 0.05 else None, tilt=shake)


def s1(t, a, W, D):  # Rita hops in and waves on "Hola"
    x = -200 + 740 * ease(t / 0.7); hop = abs(math.sin(t * 6)) * 80 if t < 0.7 else 0
    th = wt(W, "hola", 0.0); waving = th <= t < th + 1.5
    hands = ((-150, 200), (165 + 25 * math.sin(t * 12), -60)) if waving else None
    return animal(x, 1350 - hop, 1.1, kind="rana", face="joy" if waving else "smile", mouth=a if a > 0.05 else None, hands=hands)


def s2(t, a, W, D):  # skin glows on "piel"
    tp = wt(W, "piel", D * 0.6); glow = max(0, min(1, (t - tp) / 0.3)) if t >= tp else 0
    halo = f'<ellipse cx="540" cy="1300" rx="{260 + 30 * math.sin(t * 6):.0f}" ry="{330 + 30 * math.sin(t * 6):.0f}" fill="#bdf2ff" opacity="{0.6 * glow:.2f}"/>'
    return halo + animal(540, 1350, 1.1, kind="rana", face="smile", mouth=a if a > 0.05 else None)


def s3(t, a, W, D):  # jumps into the puddle on "charco", drops flow into its belly on "absorbe"
    tc, ta_ = wt(W, "charco", D * 0.3), wt(W, "absorbe", D * 0.6)
    y = 1250 if t < tc else 1250 + 200 * ease((t - tc) / 0.5) - 160 * math.sin(min(1, (t - tc) / 0.5) * math.pi)
    out = pond(540, 1650, 380, 110, ripple=t if t >= tc else 0)
    out += animal(540, y, 1.0, kind="rana", face="joy" if t >= ta_ else "smile", mouth=a if a > 0.05 else None)
    if t >= ta_:
        out += drops(t, 540, 1380)
    return out


def s4(t, a, W, D):  # happy, mouth closed (no mouth animation: "sin abrir la boca"), arms up
    return confetti_fall(t, 7, 60) + animal(540, 1350 - abs(math.sin(t * 4)) * 70, 1.1, kind="rana", face="joy", pose="celebrate")


def s5(t, a, W, D):  # frog and bunny wave goodbye
    w = 20 * math.sin(t * 10)
    return (animal(330, 1350, 0.9, kind="rana", face="joy", mouth=a if a > 0.05 else None, hands=((-150, 200), (165 + w, -60)))
            + animal(760, 1400, 0.85, kind="conejo", face="joy", flip=True, hands=((-150, 200), (165 - w, -60))))


SCENES = [
    dict(bg=bg_meadow(1), fn=s0, h="¿Las ranas beben con la boca?"),
    dict(bg=bg_meadow(2), fn=s1, h="¡Hola! Soy Rita"),
    dict(bg=bg_room("#e0fbfc", "#98c1d9"), fn=s2, h="Beben con la piel", sub="¡De verdad!"),
    dict(bg=bg_meadow(3), fn=s3, h="Como una esponja", sub="La barriguita absorbe el agua"),
    dict(bg=bg_meadow(4), fn=s4, h="¡Sin abrir la boca!"),
    dict(bg=bg_meadow(5), fn=s5, h="¡Hasta la próxima!"),
]

META = dict(
    title="¿Las ranas beben agua con la boca?",
    thumb="¡CON LA PIEL!",
    description="Rita la rana nos cuenta un secreto: las ranas beben agua a través de su piel. "
                "Curiosidades de animales para niños. #animales #niños #curiosidades",
    tags=["animales para niños", "ranas", "curiosidades de animales", "vídeos infantiles", "aprender"],
    made_for_kids=True,
)

facts = [
    ("Las ranas no beben por la boca: absorben agua a través de la piel, sobre todo por una zona de la barriga y los muslos ('parche de bebida')",
     "Live Science 'How do frogs breathe and drink through their skin?' (livescience.com/animals/frogs/how-do-frogs-breathe-and-drink-through-their-skin, cita a un herpetólogo de museo); "
     "American Physiological Society vía ScienceDaily (sciencedaily.com/releases/2002/08/020827062602.htm: 'most terrestrial amphibians acquire water by absorption across their skin rather than by oral drinking')",
     "verificado 2026-11-30 (simplificación válida para niños: es lo general en ranas adultas)"),
]
