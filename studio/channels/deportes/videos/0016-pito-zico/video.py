"""CURIOSIDAD #16 — Clive Thomas pita el final con el balón en el aire y anula el gol de Zico (Mundial 1978).

Hecho histórico cerrado. Mundial de Argentina, 03-06-1978, Mar del Plata (fase de grupos): Brasil 1-1 Suecia.
En el descuento, córner para Brasil; el árbitro galés Clive Thomas pitó el final con el balón en el aire y Zico lo
remató de cabeza a la red después del silbato. Gol anulado; acabó 1-1.
Evitado en voz: los segundos exactos del descuento (las fuentes discrepan) y las consecuencias en la clasificación
del grupo; los nombres de los goleadores (Sjöberg y Reinaldo).

Gancho (/yt-script hookscore, 2026-12-10, puntuador calibrado en inglés): "¡Marcó el gol del triunfo en un
Mundial... y no valió!" = 34/100 (WEAK). Alternativas "¿Un gol anulado porque el árbitro pitó el final con el balón
en el aire?" = 36; "El balón entró... pero el árbitro ya había pitado el final." = 34.
Título + portada (/yt-package title.py, 2026-12-10): "El árbitro pitó con el balón en el aire" + "ZICO SIN GOL" =
94/100 (39 caracteres; aviso: sin número en el título, el nombre va en la portada). Alternativas "Gol en el último
segundo... y no valió" + "BRASIL 1978" = 94; "El gol de Zico que el árbitro anuló en el aire" + "PITÓ EL FINAL" = 62.
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall
from kits import BRA

TAG = "CURIOSIDAD #16"

LINES = [
    "¡Marcó el gol de la victoria en un Mundial... y no valió!",
    "Argentina, mil novecientos setenta y ocho. Brasil y Suecia empataban a uno en el descuento.",
    "Córner para Brasil. El balón vuela hacia el área... y el árbitro galés Clive Thomas pita el final.",
    "Zico remata de cabeza y la mete... ¡pero el silbato había sonado con el balón en el aire!",
    "Gol anulado, y el partido acabó uno a uno.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudos ni patrocinadores). Suecia en azul para distinguirla de Brasil.
SWE2 = dict(shirt="#1d5fbf", shirt2="#fecc00", shorts="#fecc00", numcol="#fecc00")
ZICO = dict(skin="light", hair="curly", haircol="#2b1d14", num="10", **BRA)
SUE = dict(skin="light", hair="short", haircol="#e0c27a", num="4", **SWE2)
REF = dict(skin="light", hair="buzz", haircol="#3a2a1f", shirt="#111111", pants="#111111")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
WHISTLE = ((-60, -70), (60, 60))  # right hand at the mouth (whistle), left down


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def board(x, y, txt, s=1.0, col="#ffd60a", w=700, fs=124):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-{w // 2}" y="-100" width="{w}" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="45" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def goal(x, y, s=1.0):
    """Simple goal frame with net, seen from the front."""
    o = [f'<g transform="translate({x},{y}) scale({s:.2f})">']
    for i in range(11):
        o.append(f'<line x1="{-300 + i * 60}" y1="-260" x2="{-300 + i * 60}" y2="0" stroke="#ffffff" stroke-width="3" opacity=".45"/>')
    for j in range(5):
        o.append(f'<line x1="-300" y1="{-260 + j * 60}" x2="300" y2="{-260 + j * 60}" stroke="#ffffff" stroke-width="3" opacity=".45"/>')
    o.append('<path d="M-300 0 L-300 -260 L300 -260 L300 0" fill="none" stroke="#ffffff" stroke-width="16"/></g>')
    return "".join(o)


def whistle_fx(x, y, t, t0):
    """Sound waves + 'PIII' when the whistle blows at t0."""
    if t < t0:
        return ""
    k = (t - t0) * 3 % 1
    o = ""
    for i in range(3):
        r = 40 + 60 * ((k + i / 3) % 1)
        o += f'<path d="M{x + r:.0f} {y - r:.0f} A{r:.0f} {r:.0f} 0 0 1 {x + r:.0f} {y + r:.0f}" fill="none" stroke="#ffd60a" stroke-width="8" opacity="{1 - (k + i / 3) % 1:.2f}"/>'
    o += f'<text x="{x + 150}" y="{y - 70}" {FONT} font-size="80" fill="#ffd60a" stroke="#111" stroke-width="3">¡PIII!</text>'
    return o


def s0(t, a, W, D):  # Zico celebrates under the goal; "NO VALE" stamp on "valió"
    tv = wa(W, ["valió", "valio"], D * 0.8)
    no = t >= tv
    out = goal(540, 1150, 1.0)
    out += ball_svg(640, 1000, 45)
    out += player(480, 1380 + (0 if no else -abs(math.sin(t * 5)) * 50), 0.8, face="sad" if no else "joy", mouth=m(a),
                  hands=((-150, 200), (150, 200)) if no else ((-185, -120), (185, -120)), **ZICO)
    if no:
        out += board(540, 760, "NO VALE", 0.3 + 0.7 * ease((t - tv) / 0.3), col="#ff4d4d", w=700, fs=130)
    return out


def s1(t, a, W, D):  # scoreboard 1-1; "DESCUENTO" flashes on "descuento"
    td = wa(W, ["descuento"], D * 0.8)
    out = bg_scoreboard("BRASIL", "SUECIA", "1", "1", "#12924a", "#1d5fbf", "3 de junio · Mar del Plata")
    if t >= td:
        on = int((t - td) * 4) % 2 == 0
        out += board(540, 1000, "90+", 0.9, col="#ffd60a" if on else "#ffffff", w=420, fs=130)
    out += player(290, 1500 + 6 * math.sin(t * 6), 0.55, face="smile", mouth=m(a), **ZICO)
    out += player(790, 1500 + 6 * math.sin(t * 6 + 1), 0.55, flip=True, face="smile", **SUE)
    return out


def s2(t, a, W, D):  # corner kick: ball arcs from the left on "vuela"; referee whistles on "pita"
    tvu, tp = wa(W, ["vuela"], D * 0.4), wa(W, ["pita"], D * 0.85)
    out = ""
    k = ease(min(1, max(0, (t - tvu) / max(0.4, tp - tvu)))) if t >= tvu else 0
    bx, by = 120 + 520 * k, 1250 - 600 * math.sin(math.pi * k * 0.85)
    out += person(800, 1450, 0.62, flip=True, face="shock" if t >= tp else "smile", mouth=m(a),
                  hands=WHISTLE if t >= tp else None, **REF)
    out += ball_svg(bx, by, 40, rot=t * 400)
    out += whistle_fx(760, 1310, t, tp)
    if t >= tp:
        out += board(540, 560, "¡FINAL!", 0.3 + 0.6 * ease((t - tp) / 0.3), col="#ffffff", w=600, fs=120)
    return out


def s3(t, a, W, D):  # Zico jumps and heads it in on "cabeza"/"mete"; whistle reminder on "silbato"
    tc, tm, ts = wa(W, ["cabeza"], D * 0.25), wa(W, ["mete"], D * 0.4), wa(W, ["silbato"], D * 0.7)
    out = goal(540, 1120, 0.95)
    jump = -150 * math.sin(math.pi * min(1, max(0, (t - tc + 0.3) / 0.8))) if t >= tc - 0.3 else 0
    out += player(400, 1450 + jump, 0.7, face=("shock" if t >= ts else "joy") if t >= tm else "smile", mouth=m(a),
                  hands=((-185, -120), (185, -120)) if t >= tm else None, **ZICO)
    out += player(820, 1470, 0.62, flip=True, face="shock" if t >= tm else "smile", **SUE)
    if t < tm:
        k = ease(min(1, t / max(0.1, tm)))
        out += ball_svg(150 + 300 * k, 700 + 450 * k * k, 38, rot=t * 400)
    else:
        out += ball_svg(620, 1000, 38)
        out += f'<text x="540" y="760" {FONT} font-size="150" fill="#ffd60a" stroke="#111" stroke-width="5">¡GOL!</text>' if t < ts else ""
    if t >= ts:
        out += board(540, 700, "YA HABÍA PITADO", 0.3 + 0.6 * ease((t - ts) / 0.3), col="#ff4d4d", w=980, fs=96)
    return out


def s4(t, a, W, D):  # "GOL ANULADO" stamp on "anulado"; Zico protests, referee waves it off; 1-1 on "uno"
    tan, tu = wa(W, ["anulado"], D * 0.2), wa(W, ["uno"], D * 0.75)
    out = ""
    if t >= tu:
        out += board(540, 720, "1 - 1", 0.3 + 0.7 * ease((t - tu) / 0.3), w=520, fs=140)
    elif t >= tan:
        out += board(540, 720, "GOL ANULADO", 0.3 + 0.6 * ease((t - tan) / 0.3), col="#ff4d4d", w=920, fs=104)
    ph = math.sin(t * 9)
    out += player(300, 1450, 0.62, face="sad", mouth=m(a), hands=((-190, -100 + 50 * ph), (190, -100 - 50 * ph)), **ZICO)
    out += person(780, 1450, 0.62, flip=True, face="smile", hands=((-200, 20 + 40 * ph), (200, 20 - 40 * ph)), **REF)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=16), fn=s0, h="Un gol que no valió", sub="Mundial de 1978"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1978", h="Brasil - Suecia"),
    dict(bg=bg_pitch(), fn=s2, h="Clive Thomas", sub="Árbitro galés"),
    dict(bg=bg_stadium(seed=28), fn=s3, h="Zico, de cabeza", sub="Después del pitido"),
    dict(bg=bg_stadium(night=False, seed=33), fn=s4, h="Gol anulado", sub="Final: 1-1"),
    dict(bg=bg_stadium(seed=37), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El árbitro pitó con el balón en el aire",
    thumb="ZICO SIN GOL",
    description="3 de junio de 1978, Mundial de Argentina. Brasil y Suecia empatan a uno en el descuento. Córner para "
                "Brasil: el balón vuela hacia el área y el árbitro galés Clive Thomas pita el final. Zico remata de "
                "cabeza y la mete... pero el silbato ya había sonado. Gol anulado y 1-1. ¿A que no lo sabías? #shorts "
                "#futbol #curiosidades #mundial #zico #brasil",
    tags=["fútbol", "curiosidades", "Zico", "Clive Thomas", "Mundial 1978", "Brasil", "Suecia", "árbitros",
          "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Brasil 1-1 Suecia, 03-06-1978, Mundial de Argentina, Mar del Plata (fase de grupos)",
     "DFB Datencenter 'FIFA World Cup 1978 in Argentina, Group 3'; Irish Times 'World Cup moments: Clive Thomas calls "
     "time on Zico and Brazil'; La Capital (Mar del Plata) 'Un gol que llegó décimas de segundo tarde'",
     "verificado"),
    ("Con 1-1 y en el descuento, córner para Brasil; el árbitro galés Clive Thomas pitó el final con el balón en el aire",
     "Irish Times (misma pieza); FourFourTwo '10 World Cup scandals that shocked planet football'; La Capital (misma pieza)",
     "verificado"),
    ("Zico remató de cabeza a la red después del pitido; el gol fue anulado y el partido acabó 1-1",
     "Irish Times (misma pieza); FourFourTwo (misma pieza); DFB Datencenter (misma pieza)",
     "verificado"),
]
