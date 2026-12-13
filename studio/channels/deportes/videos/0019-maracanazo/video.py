"""CURIOSIDAD #19 — Alcides Ghiggia y el Maracanazo (Mundial 1950, Río de Janeiro, 16-07-1950).

Hecho histórico cerrado. En el partido decisivo del cuadrangular final, a Brasil le bastaba el empate. Friaça marcó
el 1-0, Schiaffino empató y Ghiggia hizo el 1-2 (Uruguay campeón). Ghiggia decía que solo tres personas habían
callado el Maracaná: Frank Sinatra, el Papa y él. Murió en Montevideo el 16-07-2015, el día exacto del 65.º
aniversario del partido (último superviviente de aquel equipo).
Evitado en voz: asistencia exacta (173.850 oficial / ~200.000 estimados), llamar "final" al partido (era la última
jornada de una liguilla, de facto la final), minutos exactos de los goles y la causa de la muerte.
Fonética en LINES: "Guíya" (Ghiggia). Alias añadidos en channel.json.

Gancho (/yt-script hookscore, 2026-12-13, puntuador calibrado en inglés): "¡Este hombre dejó mudo a todo Brasil... y
murió el mismo día, sesenta y cinco años después!" = 34/100 (WEAK, sin fórmula). Alternativa "¿Quién calla a
doscientas mil personas y muere el mismo día, sesenta y cinco años después?" = 36 (descartada: cifra de público
discutida). Se queda la primera.
Título + portada (/yt-package title.py, 2026-12-13): "Murió el mismo día de su gol" + "MARACANAZO" = 94/100
(28 caracteres). Alternativa: "El hombre que calló al Maracaná" + "65 AÑOS DESPUÉS" = 80.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #19"

LINES = [
    "¡Este hombre dejó mudo a todo Brasil... y murió el mismo día, sesenta y cinco años después!",
    "Mundial de mil novecientos cincuenta, Maracaná lleno. A Brasil le valía el empate contra Uruguay.",
    "Brasil marca primero, pero Uruguay empata... y Alcides Guíya marca el dos a uno.",
    "Y él presumía: solo tres personas han callado al Maracaná... Sinatra, el Papa y yo.",
    "Murió el dieciséis de julio de dos mil quince... justo sesenta y cinco años después de su gol.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudo ni patrocinador): Uruguay celeste/negro, Brasil amarillo/azul.
URU = dict(shirt="#5cb8e6", shorts="#111111", numcol="#111111")
BRA = dict(shirt="#ffdf00", shirt2="#009c3b", shorts="#1f4ea8", numcol="#009c3b")
GHI = dict(skin="light", hair="slick", haircol="#1e1611", num="7", **URU)
GHI_OLD = dict(skin="light", hair="slick", haircol="#d9d9d9", num="7", **URU)
BRP = dict(skin="tan", hair="short", haircol="#1a120c", num="9", **BRA)
BRG = dict(skin="brown", hair="short", haircol="#111111", num="1", **BRA)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
SHH = ((-150, 240), (30, -30))   # finger to the lips (local coords)
DOWN = ((-118, 250), (118, 250))
UP = ((-185, -110), (185, -110))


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


def calendar(x, y, s, day, month, year, col="#d62828"):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-170" y="-200" width="340" height="380" rx="24" '
            f'fill="#fffbe6" stroke="#111" stroke-width="8"/><rect x="-170" y="-200" width="340" height="90" rx="24" fill="{col}"/>'
            f'<text x="0" y="-135" {FONT} font-size="54" fill="#fff">{month}</text>'
            f'<text x="0" y="40" {FONT} font-size="170" fill="#111">{day}</text>'
            f'<text x="0" y="140" {FONT} font-size="64" fill="#444">{year}</text></g>')


def s0(t, a, W, D):  # Ghiggia shushes the stadium on "mudo"; calendar pops on "murió"
    tm, td = wa(W, ["mudo"], D * 0.3), wa(W, ["murió"], D * 0.55)
    shh = tm <= t < td
    out = player(540, 1440, 0.66, face="smile", mouth=None if shh else m(a), hands=SHH if shh else None, **GHI)
    if shh:
        out += f'<text x="540" y="900" {FONT} font-size="110" fill="#ffffff" stroke="#111" stroke-width="4">¡SHHH!</text>'
    if t >= td:
        k = ease((t - td) / 0.35)
        out += calendar(270, 820, 0.4 + 0.3 * k, "16", "JULIO", "1950")
        if t >= td + 0.6:
            out += calendar(810, 820, 0.4 + 0.3 * ease((t - td - 0.6) / 0.35), "16", "JULIO", "2015", col="#111")
    return out


def s1(t, a, W, D):  # scoreboard 0-0; Brazil celebrates in advance; "EMPATE = CAMPEÓN" on "empate"
    te = wa(W, ["empate"], D * 0.7)
    out = bg_scoreboard("BRASIL", "URUGUAY", "0", "0", "#ffdf00", "#5cb8e6", "Mundial 1950 · Maracaná")
    out += player(330, 1460, 0.6, face="joy", mouth=m(a), hands=UP if t >= te else None, **BRP)
    out += player(760, 1460, 0.6, flip=True, face="shock" if t >= te else "smile", **GHI)
    if t >= te:
        out += board(540, 1060, "EMPATE = CAMPEÓN", 0.3 + 0.6 * ease((t - te) / 0.3), w=980, fs=90)
    return out


def s2(t, a, W, D):  # score 1-0 on "primero", 1-1 on "empata", Ghiggia shoots on "dos": 1-2
    tp, te = wa(W, ["primero"], D * 0.2), wa(W, ["empata"], D * 0.45)
    td = wa(W, ["dos", "2"], D * 0.8)
    b, u = (1 if t >= tp else 0), (1 if t >= te else 0) + (1 if t >= td else 0)
    col = "#5cb8e6" if t >= td else "#ffffff"
    out = board(540, 760, f"BRA {b} - {u} URU", 1.0, col=col, w=900, fs=110)
    out += player(300, 1480, 0.58, face="smile", mouth=m(a) if t < td else None,
                  hands=UP if t >= td + 0.5 else None, **GHI)
    out += player(800, 1480, 0.58, flip=True, face="shock" if t >= td else "smile", hands=DOWN if t >= td else None, **BRG)
    if t >= td:
        k = ease((t - td) / 0.5)
        out += ball_svg(380 + 520 * k, 1760 - 380 * k - 160 * math.sin(k * math.pi), 45, rot=t * 400)
        if t >= td + 0.5:
            out += f'<text x="540" y="1060" {FONT} font-size="110" fill="#5cb8e6" stroke="#111" stroke-width="4">¡GOL!</text>'
    else:
        out += ball_svg(400, 1820, 45)
    return out


def s3(t, a, W, D):  # silent stadium; three names pop on "Sinatra", "Papa", "yo"
    ts, tp = wa(W, ["sinatra"], D * 0.6), wa(W, ["papa"], D * 0.75)
    ty = wa(W, ["yo"], D * 0.9)
    if ty < tp:
        ty = D * 0.9
    out = player(540, 1470, 0.62, face="smile", mouth=m(a), hands=SHH if t >= ty else None, **GHI)
    out += f'<text x="540" y="660" {FONT} font-size="62" fill="#ffffff" stroke="#111" stroke-width="3">CALLARON EL MARACANÁ:</text>'
    for i, (ti, txt) in enumerate([(ts, "SINATRA"), (tp, "EL PAPA"), (ty, "YO")]):
        if t >= ti:
            out += board(540, 800 + 190 * i, txt, 0.3 + 0.45 * ease((t - ti) / 0.3),
                         col="#5cb8e6" if i == 2 else "#ffd60a", w=760, fs=110)
    return out


def s4(t, a, W, D):  # two calendars, same day; "65 AÑOS" on "sesenta"
    tj, ts = wa(W, ["julio"], D * 0.3), wa(W, ["sesenta", "65"], D * 0.6)
    out = ""
    if t >= tj:
        out += calendar(290, 820, 0.5 + 0.35 * ease((t - tj) / 0.35), "16", "JULIO", "1950")
        out += calendar(790, 820, 0.5 + 0.35 * ease((t - tj - 0.4) / 0.35) if t >= tj + 0.4 else 0.5, "16", "JULIO", "2015", col="#111") if t >= tj + 0.4 else ""
    if t >= ts:
        out += board(540, 1150, "65 AÑOS DESPUÉS", 0.3 + 0.6 * ease((t - ts) / 0.3), col="#5cb8e6", w=960, fs=80)
    out += player(540, 1500, 0.55, face="smile", mouth=None, **GHI_OLD)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=19), fn=s0, h="Dejó mudo a Brasil", sub="Y murió el mismo día"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1950", h="Brasil - Uruguay"),
    dict(bg=bg_pitch(), fn=s2, h="La remontada", sub="Alcides Ghiggia"),
    dict(bg=bg_stadium(night=False, seed=47), fn=s3, h="El silencio", sub="Maracaná, 1950"),
    dict(bg='<rect width="1080" height="1920" fill="#1b2a3a"/>', fn=s4, h="El mismo día", sub="65 años después"),
    dict(bg=bg_stadium(seed=63), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Murió el mismo día de su gol",
    thumb="MARACANAZO",
    description="16 de julio de 1950, Maracaná. A Brasil le valía el empate contra Uruguay para ser campeón del "
                "mundo. Brasil marcó primero, Schiaffino empató y Alcides Ghiggia hizo el 1-2. Él decía que solo tres "
                "personas habían callado el Maracaná: Frank Sinatra, el Papa y él. Murió el 16 de julio de 2015, "
                "65 años después. ¿A que no lo sabías? #shorts #futbol #curiosidades #maracanazo #uruguay #mundial",
    tags=["fútbol", "curiosidades", "Maracanazo", "Ghiggia", "Mundial 1950", "Uruguay", "Brasil", "Maracaná",
          "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Brasil 1-2 Uruguay, último partido del Mundial 1950 (Maracaná, 16-07-1950); a Brasil le bastaba el empate; "
     "Friaça marca el 1-0, Uruguay empata (Schiaffino) y Ghiggia hace el 1-2",
     "FIFA.com (Mundial 1950); El Litoral (2022); Prensa Libre; Sky Sports (17-07-2015)",
     "verificado"),
    ("Ghiggia: 'Solo tres personas han callado el Maracaná: Frank Sinatra, el Papa y yo'",
     "MedioTiempo ('Papa, Sinatra y yo silenciamos el Maracaná'); 442 Perfil (26-05-2014); Sky Sport Italia "
     "(16-07-2020); Scroll.in",
     "verificado"),
    ("Ghiggia murió en Montevideo el 16-07-2015, 65.º aniversario del Maracanazo, a los 88 años",
     "SCMP/Reuters (17-07-2015); Sports Illustrated/AP (16-07-2015); ESPN; Sky Sports; gub.uy (MEC Uruguay)",
     "verificado"),
]
