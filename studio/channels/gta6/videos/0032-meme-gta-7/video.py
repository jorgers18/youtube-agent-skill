"""EASTER EGG #32 — GTA 6 ya se ríe de GTA 7: los memes de "Race and Chase 7" en Snapmatic (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En Snapmatic, la red social tipo Instagram del móvil de Jason y
Lucia, hay publicaciones-meme que se ríen de lo que tarda "Race and Chase 7": una se queja de que salió antes un juego
de unos dibujos infantiles del universo del juego, otra de que se retrasa otro año. Race'n'Chase fue el nombre
provisional del primer Grand Theft Auto, así que la prensa lo lee como un guiño a GTA 7 y a los memes de "salió X
antes que GTA 6". Los jugadores lo vieron en los días de salida. Es una broma, no un anuncio: Rockstar no ha dicho
nada de GTA 7.
Prensa seria:
  - Kotaku ("Grand Theft Auto 6 includes a joke about GTA 7", kotaku.com/...-2000755921): post de Barnyard Blue
    antes que "Race and Chase 7", Race and Chase = nombre provisional del primer GTA, se ríe del meme "before GTA 6".
  - GameSpot ("The Best Snapmatic Posts And Users To Follow In GTA 6"): Race'n'Chase era el nombre original del
    primer GTA; meme "Race and Chase 7 delayed another year".
  - GamesRadar ("GTA 6's shockingly accurate Instagram memes make fun of Rockstar's delays and more...").
  - También Omelete, Critical Hits, Shazoo, PPE, FandomWire, TheClick.
Por resúmenes de búsqueda (gamespot.com, gamesradar.com no accesibles desde el entorno).
Fuera de la voz: nombre del dibujo (Barnyard Blue, solo Kotaku como seria), texto exacto de los posts (difiere),
cuenta que lo publica, número de "me gusta", año 1997, cualquier fecha o pista real de GTA 7.

Ganchos (CRECIMIENTO.md §1):
  1. "Ge te a seis ya se ríe de Ge te a siete."           <- ELEGIDO (contradicción, 8 palabras escritas)
  2. "Dentro de Ge te a seis hay un meme de Ge te a siete." (más largo)
  3. "¿Ge te a siete ya va con retraso?"                    (pregunta, puede sonar a rumor de GTA 7)
Bucle: la última frase acaba en "porque" y enlaza con "Ge te a seis ya se ríe de Ge te a siete."

Own art only: a generic smartphone with a made-up social feed, a generic game box with plain text and a calendar
with crossed-out pages, all drawn by us. No screenshot, no game character, no logo, no real person.
"""
import math
from art import person, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #32"

LINES = [
    # Fonética: "Ge te a seis/siete" = GTA 6/7; "Reis an Cheis" = Race and Chase; "Rocstar" = Rockstar.
    "Ge te a seis ya se ríe de Ge te a siete.",
    "En Snapmatic, la red social del móvil del juego, hay memes sobre un tal Reis an Cheis siete.",
    "Y no es casualidad: Reis an Cheis era el nombre provisional del primer Ge te a.",
    "Los memes se quejan de lo que tarda en salir, igual que hicimos todos con Ge te a seis.",
    "Lo vieron los jugadores al salir el juego. Es una broma: Rocstar no ha anunciado nada del siete.",
    "¿Cuántos años crees que tardará? Comenta y sígueme, porque",
]

GUY = dict(skin="tan", hair="buzz", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="brown", hair="curly", haircol="#2b1d14", shirt="#ff4fd8", pants="#3a0ca3")
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def post(y, kind, txt, k=1.0):
    """One made-up social post card inside the phone (local coords, width 400)."""
    if k <= 0:
        return ""
    pic = {"cry": f'<circle cx="0" cy="0" r="60" fill="{GOLD}" stroke="#111" stroke-width="5"/>'
                  f'<circle cx="-22" cy="-12" r="8" fill="#111"/><circle cx="22" cy="-12" r="8" fill="#111"/>'
                  f'<path d="M-25 30 q25 -25 50 0" stroke="#111" stroke-width="7" fill="none"/>'
                  f'<path d="M-22 -2 q-6 30 -2 50 M22 -2 q6 30 2 50" stroke="{CYAN}" stroke-width="10" fill="none"/>',
           "box": f'<rect x="-50" y="-65" width="100" height="130" rx="6" fill="{RED}" stroke="#111" stroke-width="5"/>'
                  f'<text y="-10" {FONT} font-size="30" text-anchor="middle" fill="#fff">RAC</text>'
                  f'<text y="40" {FONT} font-size="54" text-anchor="middle" fill="{GOLD}">7</text>',
           "cal": f'<rect x="-55" y="-55" width="110" height="110" rx="10" fill="#fff" stroke="#111" stroke-width="5"/>'
                  f'<rect x="-55" y="-55" width="110" height="30" fill="{RED}"/>'
                  f'<text y="40" {FONT} font-size="50" text-anchor="middle" fill="#111">+1</text>'}[kind]
    return (f'<g transform="translate(0,{y}) scale({k:.2f})" opacity="{min(1.0, k):.2f}">'
            f'<rect x="-200" y="-95" width="400" height="190" rx="22" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'<g transform="translate(-120,0)">{pic}</g>'
            f'<text x="-30" y="-20" {FONT} font-size="30" fill="#111">{txt[0]}</text>'
            f'<text x="-30" y="22" {FONT} font-size="30" fill="#111">{txt[1]}</text>'
            f'<text x="-30" y="66" {FONT} font-size="26" fill="{RED}">♥ ♥ ♥</text></g>')


def phone(x, y, s, t=0.0, k1=1.0, k2=1.0, k3=1.0, scroll=0.0):
    """Generic smartphone with a made-up social feed (our drawing)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({2 * math.sin(t * 2):.1f})">'
            f'<rect x="-250" y="-460" width="500" height="920" rx="60" fill="#111"/>'
            f'<rect x="-225" y="-420" width="450" height="840" rx="34" fill="#f1f3f5"/>'
            f'<rect x="-225" y="-420" width="450" height="90" rx="34" fill="{PINK}"/>'
            f'<text y="-360" {FONT} font-size="40" text-anchor="middle" fill="#fff">MEMES</text>'
            f'<g transform="translate(0,{-scroll:.0f})">'
            + post(-200, "box", ("¿Y el RAC7?", "¡otro año más!"), k1)
            + post(30, "cry", ("salió antes un", "juego de dibujos"), k2)
            + post(260, "cal", ("RAC7: retrasado", "otra vez"), k3)
            + '</g></g>')


def gamebox(x, y, s, label="RACE AND CHASE", num="7", t=0.0):
    """Generic game box with plain text (our drawing, no logo)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({3 * math.sin(t * 3):.1f})">'
            f'<rect x="-210" y="-290" width="420" height="580" rx="16" fill="{RED}" stroke="#111" stroke-width="10"/>'
            f'<rect x="-180" y="-260" width="360" height="520" rx="10" fill="#1d3557"/>'
            f'<text y="-150" {FONT} font-size="46" text-anchor="middle" fill="#fff">{label}</text>'
            f'<text y="110" {FONT} font-size="300" text-anchor="middle" fill="{GOLD}" stroke="#111" '
            f'stroke-width="8">{num}</text>'
            f'<rect x="-120" y="160" width="240" height="60" rx="10" fill="#fff"/>'
            f'<text y="203" {FONT} font-size="38" text-anchor="middle" fill="#111">¿CUÁNDO?</text></g>')


def oldbox(x, y, s):
    """Retro 90s style box with the working title (our drawing)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-4)">'
            f'<rect x="-200" y="-150" width="400" height="300" rx="10" fill="#e9d8a6" stroke="#111" stroke-width="10"/>'
            f'<rect x="-170" y="-120" width="340" height="140" fill="#3a5a40"/>'
            f'<rect x="-60" y="-80" width="44" height="80" fill="{RED}"/><rect x="30" y="-60" width="44" height="80" '
            f'fill="{CYAN}"/>'
            f'<text y="90" {FONT} font-size="44" text-anchor="middle" fill="#111">RACE\'N\'CHASE</text></g>')


def calendar_flip(x, y, s, t=0.0, n=0):
    """Stack of calendar years being crossed out (our drawing)."""
    if s <= 0:
        return ""
    years = ["2024", "2025", "2026", "2027", "????"]
    out = ""
    for i, yr in enumerate(years):
        cx, cy = (i - 2) * 190, (i % 2) * 40
        crossed = i < n
        out += (f'<g transform="translate({cx},{cy})"><rect x="-85" y="-100" width="170" height="200" rx="14" '
                f'fill="#fff" stroke="#111" stroke-width="6"/><rect x="-85" y="-100" width="170" height="50" rx="14" '
                f'fill="{RED}"/><text y="45" {FONT} font-size="44" text-anchor="middle" fill="#111">{yr}</text>'
                + (f'<path d="M-70 -40 L70 90 M70 -40 L-70 90" stroke="{RED}" stroke-width="12"/>' if crossed else "")
                + '</g>')
    return f'<g transform="translate({x},{y}) scale({s:.2f})">{out}</g>'


def s0(t, a, W, D):  # hook: phone with a meme about "7"
    k = ease((t - wt(W, "siete", D * 0.6)) / 0.4)
    return (phone(540, 1180, 0.85, t, k1=1.0, k2=0.0, k3=0.0)
            + badge(540, 1660, ease((t - wt(W, "ríe", D * 0.3)) / 0.4), "¿UN MEME DE GTA 7?", fill=GOLD, fs=56,
                    rot=-4)
            + person(880, 1700, 0.42, flip=True, face="joy" if k > 0.5 else "shock",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # Snapmatic feed scrolling, memes about "Race and Chase 7"
    k1 = ease((t - wt(W, "Snapmatic", 0.1)) / 0.4)
    k2 = ease((t - wt(W, "memes", D * 0.5)) / 0.4)
    k3 = ease((t - wt(W, "Cheis", D * 0.8)) / 0.4)
    return (phone(540, 1170, 0.95, t, k1=k1, k2=k2, k3=k3)
            + badge(540, 1700, k3, "«RACE AND CHASE 7»", fill=PINK, ink="#fff", fs=52, rot=3))


def s2(t, a, W, D):  # Race'n'Chase = working title of the first GTA
    k = ease((t - wt(W, "provisional", D * 0.55)) / 0.5)
    return (oldbox(540, 900, 0.9 + 0.1 * k)
            + f'<text x="540" y="1230" {FONT} font-size="120" text-anchor="middle" fill="{LIME}" stroke="#111" ' \
              f'stroke-width="5" opacity="{k:.2f}">=</text>'
            + badge(540, 1400, k, "EL PRIMER GTA", fill=GOLD, fs=64, rot=-3)
            + badge(540, 1620, ease((t - wt(W, "casualidad", D * 0.15)) / 0.4), "NO ES CASUALIDAD", fill="#fff",
                    fs=50, rot=2))


def s3(t, a, W, D):  # memes complain about the wait, like everyone did with GTA 6
    n = int(5 * ease((t - wt(W, "tarda", D * 0.3)) / (D * 0.6)))
    return (gamebox(540, 1000, 0.85, t=t)
            + calendar_flip(540, 1480, 0.9, t, n=n)
            + badge(540, 1760, ease((t - wt(W, "todos", D * 0.75)) / 0.4), "COMO CON GTA 6", fill=CYAN, fs=58,
                    rot=-3))


def s4(t, a, W, D):  # players spotted it at launch; it's a joke, no GTA 7 announced
    j = ease((t - wt(W, "broma", D * 0.55)) / 0.4)
    n = ease((t - wt(W, "Rocstar", D * 0.75)) / 0.4)
    return (phone(540, 1120, 0.75, t)
            + badge(540, 700, j, "ES UNA BROMA", fill=GOLD, fs=62, rot=-3)
            + badge(540, 1560, n, "GTA 7: NADA ANUNCIADO", fill=RED, ink="#fff", fs=46, rot=2)
            + person(540, 1740, 0.36, face="smile", mouth=a if a > 0.05 else None, **GUY))


def s5(t, a, W, D):  # CTA, loops back to the phone of the hook
    return (phone(540, 1060, 0.62, t, k1=1.0, k2=0.0, k3=0.0)
            + badge(540, 700, 1.0, "¿CUÁNTOS AÑOS TARDARÁ?", fs=48, rot=4 * math.sin(t * 2))
            + person(200, 1620, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(880, 1620, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(32), fn=s0, big="#32", h="¿Ya se ríe de GTA 7?", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="En Snapmatic", sub="La red social del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s2, h="Race'n'Chase", sub="Nombre provisional"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s3, h="Lo que tarda...", sub="Como con GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Anuncio?", sub="No: es una broma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Cuánto tardará?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 ya se burla de GTA 7: el meme escondido",
    thumb="#32 ¿Y EL 7?",
    description="GTA 6 ya se ríe de GTA 7: en Snapmatic, la red social del móvil de Grand Theft Auto VI, hay memes "
                "que se quejan de lo que tarda \"Race and Chase 7\", y Race'n'Chase era el nombre provisional del primer "
                "GTA. Es una broma, no un anuncio: Rockstar Games no ha dicho nada de GTA 7. Lo cuentan Kotaku, "
                "GameSpot y GamesRadar. Easter egg #32 de la serie. Sin spoilers. Arte propio, sin capturas ni "
                "personajes del juego.\n"
                "#shorts #gta6 #gta7 #eastereggs #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 7", "GTA 6 easter egg", "GTA 6 Snapmatic", "Race and Chase", "GTA 6 memes",
          "GTA 6 secretos", "easter eggs GTA 6", "Rockstar Games"],
    made_for_kids=False,
    pinned="¿Cuántos años crees que tardará GTA 7? Di un año y lo comprobamos. Mañana, el #33. Y si te gustan las "
           "pistas de Rockstar, mira el #30: la casa de GTA 6 que ya salía en 2021.",
    related="Easter egg #30: la casa de San Andreas (0030-casa-san-andreas), otro guiño de Rockstar a su siguiente juego",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0030", "consultado 2026-12-22"),
    ("En Snapmatic (red social del móvil del juego) hay memes que se ríen de lo que tarda 'Race and Chase 7'",
     "Kotaku (kotaku.com/grand-theft-auto-6-includes-a-joke-about-gta-7-2000755921); GameSpot "
     "(gamespot.com/articles/gta-6-best-snapmatic-posts-users/: 'Race and Chase 7 delayed another year'); GamesRadar "
     "(gamesradar.com/games/grand-theft-auto/gta-6s-shockingly-accurate-instagram-memes-make-fun-of-rockstars-delays-"
     "and-more-as-doomscrolling-becomes-one-of-the-best-new-activities-in-the-game/); también Omelete, Critical Hits",
     "consultado 2026-12-22 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("Race'n'Chase fue el nombre provisional del primer Grand Theft Auto",
     "Kotaku; GameSpot (por resúmenes)", "consultado 2026-12-22"),
    ("Se ve en los primeros días/capítulos; es una broma, no un anuncio; Rockstar no ha anunciado GTA 7",
     "Kotaku; TheClick, FandomWire, Omelete", "consultado 2026-12-22"),
    ("NO usados: nombre del dibujo (Barnyard Blue, solo Kotaku), texto exacto de cada post, cuenta, likes, 1997",
     "una sola fuente seria o difiere", "descartado"),
]
