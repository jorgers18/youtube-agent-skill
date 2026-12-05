"""OFICIAL #8 — Los dos protagonistas de GTA 6 según Rockstar: Lucia aparece ya en el primer tráiler (5-12-2023);
con el segundo tráiler (6-5-2025) la web oficial da sus nombres completos, Jason Duval y Lucia Caminos, y los describe:
ella, recién salida de la cárcel; él, exsoldado del ejército que acaba trabajando para traficantes en Leonida Keys.

Own art only: the two protagonists are NEVER drawn. They appear as generic "file cards" with a grey "?" silhouette,
initials and our own wording, plus simple icons (cell bars, a star medal, a palm island). The narrators are the
channel's generic hosts (same as 0007). Generic TV, browser window, calendar and car. No logos, no screenshots.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6, "Yéison" = Jason, "Lucía" = Lucia, "Leonida Kis" = Leonida Keys.
    # En pantalla y META, bien escrito (Jason, Lucia, Leonida Keys).
    "¡Ge te a seis tiene dos protagonistas, y Rockstar ya contó quiénes son: Yéison y Lucía!",
    "Lucía salió primero, en el tráiler de diciembre de dos mil veintitrés, con ropa de presa.",
    "El seis de mayo de dos mil veinticinco, con el segundo tráiler, la web dio sus nombres completos.",
    "Ella es Lucía Caminos: acaba de salir de la cárcel y quiere cambiar su suerte.",
    "Él es Yéison Duval: exsoldado del ejército, acaba trabajando para traficantes de Leonida Kis.",
    "¿Con quién te quedas, Yéison o Lucía? Cuéntamelo en comentarios. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def card(x, y, s, initial, name, line, col=PINK, rot=0, reveal=1.0):
    """Generic file card: grey '?' silhouette (never the real character), big initial, name and one line."""
    if s <= 0:
        return ""
    sil = (f'<circle cx="0" cy="-150" r="70" fill="#5c5470"/>'
           f'<path d="M-120 -40 Q0 -110 120 -40 L120 10 L-120 10 Z" fill="#5c5470"/>'
           f'<text y="-120" {FONT} font-size="90" text-anchor="middle" fill="#d9d9d9">?</text>')
    out = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})">'
           f'<rect x="-200" y="-280" width="400" height="520" rx="30" fill="#14002b" stroke="{col}" stroke-width="12"/>'
           f'<rect x="-170" y="-250" width="340" height="270" rx="20" fill="#241046"/>' + sil +
           f'<circle cx="140" cy="-230" r="56" fill="{col}" stroke="#fff" stroke-width="8"/>'
           f'<text x="140" y="-205" {FONT} font-size="70" text-anchor="middle" fill="#fff">{initial}</text>')
    if reveal > 0:
        out += (f'<g opacity="{reveal:.2f}"><text y="100" {FONT} font-size="46" text-anchor="middle" fill="#fff">{name}</text>'
                f'<text y="170" {FONT} font-size="32" text-anchor="middle" fill="{col}">{line}</text></g>')
    return out + "</g>"


def screen(x, y, s, label, inner="", col=CYAN):
    """Generic TV / video player with our own label; `inner` is drawn inside (centred at 0,0)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-330" y="-210" width="660" height="400" rx="26" fill="#0b0b1e" stroke="{col}" stroke-width="12"/>'
            f'{inner}<rect x="-300" y="150" width="600" height="12" rx="6" fill="#333"/>'
            f'<text y="260" {FONT} font-size="54" text-anchor="middle" fill="#fff">{label}</text></g>')


def cal(x, y, s, top, big, bottom, col=RED):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate(-5) scale({s:.2f})">'
            f'<rect x="-150" y="-150" width="300" height="300" rx="26" fill="#fff" stroke="{CYAN}" stroke-width="10"/>'
            f'<rect x="-150" y="-150" width="300" height="84" rx="26" fill="{col}"/>'
            f'<text y="-92" {FONT} font-size="50" text-anchor="middle" fill="#fff">{top}</text>'
            f'<text y="55" {FONT} font-size="130" text-anchor="middle" fill="#14002b">{big}</text>'
            f'<text y="125" {FONT} font-size="46" text-anchor="middle" fill="#14002b">{bottom}</text></g>')


def s0(t, a, W, D):  # hosts react; two "?" cards drop in, then show J and L; "x2" badge
    k1 = ease((t - 0.2) / 0.4)
    k2 = ease((t - 0.5) / 0.4)
    r = ease((t - wt(W, "yéison", D * 0.6)) / 0.4)
    b = ease((t - wt(W, "dos", D * 0.25)) / 0.35)
    out = (card(300, 900 - 600 * (1 - k1), 0.9 * k1, "J", "JASON", "", CYAN, -6, r)
           + card(780, 900 - 600 * (1 - k2), 0.9 * k2, "L", "LUCIA", "", PINK, 6, r))
    if b > 0:
        out += (f'<g transform="translate(540,1330) scale({b:.2f})"><circle r="110" fill="{GOLD}" stroke="#fff" stroke-width="10"/>'
                f'<text y="52" {FONT} font-size="150" text-anchor="middle" fill="#14002b">2</text></g>')
    bob = 6 * math.sin(t * 5)
    return (out + person(280, 1660 + bob, 0.5, face="shock" if r > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(800, 1660 - bob, 0.5, flip=True, face="joy" if r > 0.5 else "smile", **GIRL))


def s1(t, a, W, D):  # trailer 1: generic TV with a striped "prison" shirt icon and a "?" card
    k = ease(t / 0.4)
    p = ease((t - wt(W, "presa", D * 0.7)) / 0.35)
    stripes = "".join(f'<rect x="-110" y="{-120 + i * 40}" width="220" height="20" fill="#fff"/>' for i in range(6))
    shirt = (f'<g transform="scale({0.6 + 0.4 * p:.2f})"><path d="M-110 -130 L-40 -150 Q0 -120 40 -150 L110 -130 L110 120 L-110 120 Z" fill="#f77f00"/>'
             f'{stripes}</g>' if p > 0 else
             f'<path d="M-50 -60 L60 0 L-50 60 Z" fill="{CYAN}"/>')
    return (screen(540, 960, k, "TRÁILER 1 · DIC 2023", shirt)
            + card(830, 1480, 0.55 * ease((t - 0.6) / 0.4), "L", "LUCIA", "", PINK, 8, 1)
            + person(220, 1700, 0.5, mouth=a if a > 0.05 else None, **GIRL))


def s2(t, a, W, D):  # 6 May 2025: calendar + browser window where both names type in
    c = ease(t / 0.4)
    w = ease((t - wt(W, "web", D * 0.5)) / 0.4)
    n = ease((t - wt(W, "nombres", D * 0.7)) / 0.4)
    names = ("JASON DUVAL", "LUCIA CAMINOS")
    shown = [nm[:int(len(nm) * n)] for nm in names]
    win = ""
    if w > 0:
        win = (f'<g transform="translate(540,1240) scale({w:.2f})">'
               f'<rect x="-420" y="-240" width="840" height="480" rx="24" fill="#fff" stroke="{PINK}" stroke-width="10"/>'
               f'<rect x="-420" y="-240" width="840" height="70" rx="24" fill="#ddd"/>'
               + "".join(f'<circle cx="{-380 + i * 40}" cy="-205" r="12" fill="{c_}"/>' for i, c_ in enumerate((RED, GOLD, GREEN)))
               + f'<text x="-360" y="-60" {FONT} font-size="44" fill="#555">WEB OFICIAL</text>'
               f'<text x="-360" y="40" {FONT} font-size="66" fill="#0b2545">{shown[0]}</text>'
               f'<text x="-360" y="140" {FONT} font-size="66" fill="#b5179e">{shown[1]}</text></g>')
    return (cal(270, 640, 0.9 * c, "MAYO", "6", "2025")
            + screen(760, 620, 0.55 * c, "TRÁILER 2", f'<path d="M-50 -60 L60 0 L-50 60 Z" fill="{CYAN}"/>')
            + win + person(900, 1760, 0.4, flip=True, mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # Lucia card + cell bars that swing open on "salir"
    k = ease(t / 0.4)
    o = ease((t - wt(W, "salir", D * 0.4)) / 0.5)
    bars = "".join(f'<rect x="{-150 + i * 60}" y="-200" width="18" height="400" rx="9" fill="#9a9a9a"/>' for i in range(6))
    door = (f'<g transform="translate(560,1060)"><rect x="-170" y="-220" width="340" height="440" rx="10" fill="none" '
            f'stroke="#666" stroke-width="16"/><g transform="translate(-170,0) scale({1 - 0.85 * o:.2f},1) translate(170,0)">'
            f'{bars}</g></g>')
    luck = ease((t - wt(W, "suerte", D * 0.75)) / 0.35)
    stars = "".join(f'<path d="M{x} {y - 30} l10 20 l20 10 l-20 10 l-10 20 l-10 -20 l-20 -10 l20 -10 Z" fill="{GOLD}" '
                    f'opacity="{luck * (0.4 + 0.6 * abs(math.sin(t * 4 + i))):.2f}"/>'
                    for i, (x, y) in enumerate(((400, 780), (760, 800), (820, 1300), (360, 1330))))
    return (door + stars + card(560, 1080 + 60 * (1 - o), 0.8 * k * (0.6 + 0.4 * o), "L", "LUCIA CAMINOS",
                                "Recién salida de la cárcel", PINK, 0, o)
            + person(170, 1740, 0.4, face="joy" if luck > 0.5 else "smile", mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # Jason card + a star medal (ex-soldier) + palm island (Leonida Keys)
    k = ease(t / 0.4)
    m = ease((t - wt(W, "ejército", D * 0.35)) / 0.35)
    isl = ease((t - wt(W, "kis", D * 0.75)) / 0.4)
    medal = (f'<g transform="translate(220,760) scale({m:.2f}) rotate({10 * math.sin(t * 3):.1f})">'
             f'<path d="M-40 -140 L0 -60 L40 -140" stroke="{RED}" stroke-width="30" fill="none"/>'
             f'<circle r="80" fill="{GOLD}" stroke="#fff" stroke-width="8"/>'
             f'<path d="M0 -50 L14 -16 L50 -14 L22 8 L32 44 L0 24 L-32 44 L-22 8 L-50 -14 L-14 -16 Z" fill="#fff"/></g>') if m > 0 else ""
    island = (f'<g transform="translate(860,760) scale({isl:.2f})"><ellipse cx="0" cy="60" rx="150" ry="36" fill="#f4d58d"/>'
              f'<path d="M0 60 Q-10 -20 10 -90" stroke="#7f5539" stroke-width="16" fill="none"/>'
              + "".join(f'<path d="M10 -90 q{dx} {dy} {dx * 2} {dy + 40}" stroke="{GREEN}" stroke-width="18" fill="none" stroke-linecap="round"/>'
                        for dx, dy in ((-50, -30), (50, -30), (-40, 10), (45, 10)))
              + f'<text y="150" {FONT} font-size="40" text-anchor="middle" fill="#fff">LEONIDA KEYS</text></g>') if isl > 0 else ""
    return (medal + island + card(540, 1150, 0.85 * k, "J", "JASON DUVAL", "Exsoldado del ejército", CYAN, 0, m)
            + car(-300 + 1700 * ((t * 0.3) % 1), 1820, 0.45, color=CYAN, wheel_rot=-t * 600)
            + person(910, 1700, 0.4, flip=True, mouth=a if a > 0.05 else None, **GUY))


def s5(t, a, W, D):  # beach poll: J vs L bars fill, hosts cheer, car drives past
    p = ease((t - 0.3) / 0.8)
    wob = 30 * math.sin(t * 2)
    bars = (f'<rect x="160" y="760" width="{(380 + wob) * p:.0f}" height="110" rx="20" fill="{CYAN}"/>'
            f'<text x="200" y="840" {FONT} font-size="70" fill="#14002b">J</text>'
            f'<rect x="{920 - (380 - wob) * p:.0f}" y="760" width="{(380 - wob) * p:.0f}" height="110" rx="20" fill="{PINK}"/>'
            f'<text x="830" y="840" {FONT} font-size="70" fill="#14002b">L</text>'
            f'<text x="540" y="840" {FONT} font-size="64" text-anchor="middle" fill="#fff">VS</text>')
    return (bars + car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + person(300, 1600, 0.75, hands=((-170, -60), (170, -60)), **GUY)
            + person(780, 1600, 0.75, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(23), fn=s0, big="x2", h="Protagonistas de GTA 6", sub="Lo que cuenta Rockstar"),
    dict(bg='<rect width="1080" height="1920" fill="#14002b"/>', fn=s1, h="Primer tráiler: dic. 2023", sub="Lucia aparece primero"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s2, h="6/5/2025: segundo tráiler", sub="La web oficial da los nombres"),
    dict(bg='<rect width="1080" height="1920" fill="#2b0a3d"/>', fn=s3, h="Lucia Caminos", sub="Recién salida de la cárcel"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s4, h="Jason Duval", sub="Exsoldado · Leonida Keys"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Jason o Lucia?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="Jason y Lucia: quiénes son los protagonistas de GTA 6",
    thumb="¿QUIÉNES SON?",
    description="Grand Theft Auto VI tiene dos protagonistas, y esto es lo que ha contado Rockstar Games de ellos. "
                "Lucia apareció primero, en el tráiler de diciembre de 2023, con ropa de presa. El 6 de mayo de 2025, "
                "con el segundo tráiler, la web oficial dio sus nombres completos: Lucia Caminos, recién salida de la "
                "cárcel y decidida a cambiar su suerte, y Jason Duval, exsoldado del ejército que acaba trabajando para "
                "traficantes en Leonida Keys. ¿Con quién te quedas? Solo información oficial; arte propio, sin capturas "
                "ni personajes del juego. "
                "#gta6 #gtavi #jasonylucia #leonida #curiosidadesgta6",
    tags=["GTA 6", "GTA VI", "Jason GTA 6", "Lucia GTA 6", "Jason Duval", "Lucia Caminos",
          "protagonistas GTA 6", "personajes GTA 6", "Rockstar Games", "Leonida", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("Primer tráiler (05-12-2023, adelantado un día por filtración): presenta a Lucia, con ropa de presidiaria",
     "Rockstar Games (tráiler 1) citado por GamesRadar (gamesradar.com/newly-revealed-gta-6-characters-showcase-the-"
     "series-first-ever-female-protagonist-and-her-bonnie-and-clyde-style-relationship), NME (nme.com/news/grand-theft-"
     "auto-6-reveals-release-window-in-new-trailer-3553245) y PinkNews (05-12-2023)",
     "verificado 2026-12-05 por resúmenes de búsqueda"),
    ("06-05-2025: segundo tráiler y actualización de la web oficial; nombres completos Jason Duval y Lucia Caminos",
     "Rockstar Games (rockstargames.com/VI, no accesible desde la red del estudio) citada por TechRadar (techradar.com/"
     "gaming/new-grand-theft-auto-6-trailer-shows-off-vice-city-and-the-games-partners-in-crime-jason-and-lucia-...), "
     "GamesRadar (gta-6-trailer-2-drops-out-of-nowhere...), Gematsu (06-05-2025), CBS News",
     "verificado 2026-12-05 por resúmenes de búsqueda (pcgamer.com y videogameschronicle.com no accesibles)"),
    ("Web oficial: Lucia, recién salida de la cárcel y decidida a cambiar su suerte ('changing her odds'); Jason, "
     "exsoldado del ejército que huye de su pasado y acaba en Leonida Keys trabajando para traficantes locales",
     "Rockstar Games (web oficial) citada por Tom's Guide (tomsguide.com/gaming/gta-6-trailer-just-dropped-and-we-just-"
     "learned-a-lot-about-the-main-characters), PC Gamer (gta6-characters), Red Bull Gaming, Express Tribune",
     "verificado 2026-12-05 por resúmenes de búsqueda"),
    ("NO usados: 'primera protagonista femenina de la saga' (GTA 1 y 2 ya dejaban elegir personajes femeninos), "
     "'su padre le enseñó a pelear' y el nombre 'Leonida Penitentiary' (una sola fuente), cárcel de Vice City "
     "(fuentes no coinciden), estreno/ventas del juego",
     "prensa", "descartado"),
]
