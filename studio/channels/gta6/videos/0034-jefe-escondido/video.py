"""EASTER EGG #34 — GTA 6 esconde a su propio jefe: "Little Sam" (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En una misión de la historia aparece un personaje que el juego
llama "Little Sam" y que los jugadores ven clavado a Sam Houser, cofundador y presidente de Rockstar Games. La prensa
lo liga a Ge te a tres (2001), donde ya había un personaje llamado Sam que los fans siempre relacionaron con Houser.
Rockstar ni lo confirma ni lo niega.
Prensa seria (por resúmenes de búsqueda; kotaku.com y gamespot.com no accesibles desde el entorno):
  - GamesRadar, "It sure looks like Rockstar co-founder Sam Houser is hiding in GTA 6 as fans find 'Little Sam'
    Easter egg that calls back to GTA 3": aparece en una misión del capítulo 3; Sam de GTA 3 rumoreado como Houser.
  - Kotaku, "Rockstar Wouldn't Confirm Or Deny If That's Studio President Sam Houser In GTA 6" (2000758489):
    Rob Nelson (Rockstar) "no puedo confirmarlo ni desmentirlo"; Houser habría hecho un cameo de voz en GTA 3.
  - También Notebookcheck, Critical Hits, TheClick, Cut.pro.
Fuera de la voz: nombre y capítulo de la misión (con quién sale: personaje de la historia), crédito "Himself" en el
reparto (solo Kotaku), frase "no me sorprendería" (solo Kotaku), oficio del Sam de GTA 3 (tienda de armas: evitar),
camiseta con logotipo, cómo es físicamente Houser (persona real: nunca se dibuja ni se imita).

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis esconde a su propio jefe."                   <- ELEGIDO (imposible, 7 palabras, título en voz)
  2. "El jefe de Rocstar sale dentro de Ge te a seis."           (más largo, no empieza por GTA 6)
  3. "¿Quién es el misterioso Sam de Ge te a seis?"              (pregunta vaga en miniatura)
Bucle: la última frase acaba en "porque" y enlaza con "Ge te a seis esconde a su propio jefe."

Own art only: a black mystery silhouette with a question mark (never a likeness of a real person), a generic name
tag, an office chair, a retro TV with "2001" and generic cartoon people. No screenshot, no logo, no game character.
"""
import math
from art import person, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #34"

LINES = [
    # Fonética: "Ge te a seis/tres" = GTA 6/3; "Lítel Sam" = Little Sam; "Sam Jáuser" = Sam Houser; "Rocstar".
    "Ge te a seis esconde a su propio jefe.",
    "En una misión de la historia sale un tal Lítel Sam, y los jugadores lo ven igualito a Sam Jáuser, el presidente de Rocstar.",
    "Y tiene historia: en Ge te a tres ya había un Sam que los fans siempre relacionaron con él.",
    "Lo encontraron los jugadores, y Rocstar ni lo confirma ni lo niega.",
    "¿Tú lo habías visto? Comenta y sígueme, porque",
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


def mystery(x, y, s=1.0, t=0.0, tag=None, crown=False):
    """Black mystery silhouette with a big question mark (never a real person's likeness)."""
    if s <= 0:
        return ""
    bob = 8 * math.sin(t * 3)
    out = (f'<g transform="translate({x},{y + bob:.0f}) scale({s:.2f})">'
           f'<ellipse cx="0" cy="330" rx="200" ry="30" fill="rgba(0,0,0,.3)"/>'
           f'<path d="M-190 320 Q-200 80 0 60 Q200 80 190 320Z" fill="#111"/>'
           f'<circle cx="0" cy="-80" r="140" fill="#111"/>'
           f'<text y="-20" {FONT} font-size="220" text-anchor="middle" fill="{GOLD}">?</text>')
    if crown:
        out += (f'<path d="M-90 -200 L-90 -280 L-45 -235 L0 -300 L45 -235 L90 -280 L90 -200Z" fill="{GOLD}" '
                f'stroke="#111" stroke-width="6"/>')
    if tag:
        out += (f'<rect x="-170" y="150" width="340" height="90" rx="14" fill="#fff" stroke="{RED}" stroke-width="8"/>'
                f'<text y="212" {FONT} font-size="48" text-anchor="middle" fill="#111">{tag}</text>')
    return out + '</g>'


def chair(x, y, s=1.0):
    """Big boss office chair (our drawing)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-120" y="-260" width="240" height="280" rx="50" fill="#6a040f" stroke="#111" stroke-width="8"/>'
            f'<rect x="-150" y="0" width="300" height="70" rx="30" fill="#9d0208" stroke="#111" stroke-width="8"/>'
            f'<rect x="-12" y="70" width="24" height="90" fill="#333"/>'
            f'<path d="M-110 190 L0 160 L110 190" stroke="#333" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<rect x="-110" y="-200" width="220" height="60" rx="10" fill="{GOLD}"/>'
            f'<text y="-155" {FONT} font-size="40" text-anchor="middle" fill="#111">PRESIDENTE</text></g>')


def retro_tv(x, y, s=1.0, t=0.0, txt="SAM"):
    """Chunky 2001-style TV (our drawing)."""
    fl = 0.85 + 0.15 * math.sin(t * 25)
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-3)">'
            f'<rect x="-260" y="-210" width="520" height="400" rx="40" fill="#8d99ae" stroke="#111" stroke-width="10"/>'
            f'<rect x="-220" y="-170" width="380" height="300" rx="30" fill="#2b2d42" opacity="{fl:.2f}"/>'
            f'<text x="-30" y="20" {FONT} font-size="130" text-anchor="middle" fill="{LIME}">{txt}</text>'
            f'<circle cx="210" cy="-100" r="22" fill="#111"/><circle cx="210" cy="-30" r="22" fill="#111"/>'
            f'<rect x="-60" y="190" width="120" height="40" fill="#111"/>'
            f'<rect x="-200" y="-330" width="400" height="90" rx="20" fill="{GOLD}" stroke="#111" stroke-width="6"/>'
            f'<text y="-268" {FONT} font-size="56" text-anchor="middle" fill="#111">GTA 3 · 2001</text></g>')


def s0(t, a, W, D):  # hook: the hidden boss silhouette is there from frame 0
    return (mystery(540, 1260, 1.15, t, crown=True)
            + person(170, 1640, 0.42, face="shock", hands=((-160, -140), (160, -140)), **GIRL)
            + person(910, 1640, 0.42, flip=True, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-160, -140), (160, -140)), **GUY)
            + badge(540, 1820, ease((t - wt(W, "jefe", D * 0.7)) / 0.3), "¿EL JEFE?", fill=RED, ink="#fff",
                    fs=70, rot=-3))


def s1(t, a, W, D):  # "Little Sam" in a story mission, players say he's the Rockstar president
    k = ease((t - wt(W, "Lítel", D * 0.3)) / 0.4)
    p = ease((t - wt(W, "presidente", D * 0.8)) / 0.4)
    return (mystery(330, 1150, 0.85, t, tag="LITTLE SAM" if k > 0 else None)
            + f'<text x="640" y="1180" {FONT} font-size="140" text-anchor="middle" fill="{LIME}" stroke="#111" '
              f'stroke-width="5" opacity="{p:.2f}">=</text>'
            + (chair(860, 1180, 0.9 * p) if p > 0 else "")
            + badge(540, 1700, p, "¿EL PRESIDENTE?", fill=GOLD, fs=60, rot=3))


def s2(t, a, W, D):  # already a "Sam" back in GTA 3
    k = ease((t - wt(W, "Sam", D * 0.3)) / 0.4)
    f = ease((t - wt(W, "fans", D * 0.65)) / 0.4)
    return (retro_tv(540, 1080, 0.95, t, txt="SAM" if k > 0 else "...")
            + badge(540, 1560, f, "LOS FANS YA SOSPECHABAN", fill=CYAN, fs=44, rot=-2)
            + person(540, 1760, 0.3, face="joy", mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # players found it; Rockstar neither confirms nor denies
    k = ease((t - wt(W, "confirma", D * 0.6)) / 0.4)
    sh = 30 * math.sin(t * 6) * k
    return (mystery(540, 1080, 0.9, t)
            + badge(300, 1560, k, "¿SÍ?", fill=LIME, fs=70, rot=-6 + sh / 10)
            + badge(780, 1560, k, "¿NO?", fill=RED, ink="#fff", fs=70, rot=6 - sh / 10)
            + badge(540, 760, ease((t - wt(W, "jugadores", D * 0.2)) / 0.4), "LO VIERON LOS JUGADORES", fill="#fff",
                    fs=44, rot=2))


def s4(t, a, W, D):  # CTA, loops back to the silhouette of the hook
    return (mystery(540, 1080, 0.7, t, crown=True)
            + badge(540, 700, 1.0, "¿LO HABÍAS VISTO?", fs=56, rot=4 * math.sin(t * 2))
            + person(190, 1640, 0.55, hands=((-170, -60), (170, -60)), **GUY)
            + person(890, 1640, 0.55, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(34), fn=s0, big="¿EL JEFE?", h="GTA 6 esconde a su propio jefe", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="«Little Sam»", sub="Una misión de la historia"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s2, h="Ya en GTA 3...", sub="Otro Sam"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s3, h="¿Es él?", sub="Ni lo confirman ni lo niegan"),
    dict(bg=bg_beach_sunset(), fn=s4, h="¿Lo habías visto?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 esconde a su propio JEFE",
    thumb="#34 ¿EL JEFE?",
    description="GTA 6 esconde a su propio jefe: en una misión de la historia aparece \"Little Sam\", un personaje "
                "que los jugadores ven igualito a Sam Houser, presidente de Rockstar Games. Y ya en GTA 3 había un "
                "Sam que los fans relacionaban con él. Rockstar ni lo confirma ni lo niega. Lo cuentan GamesRadar y "
                "Kotaku. Easter egg #34 de la serie. Sin spoilers. Arte propio, sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #eastereggs #gtavi #gta3",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "Little Sam", "Sam Houser", "GTA 6 cameo", "GTA 3",
          "GTA 6 secretos", "easter eggs GTA 6", "Rockstar Games"],
    made_for_kids=False,
    pinned="¿Crees que es él? Sí o no en los comentarios. Mañana, el #35. Y si te gustan los guiños de Rockstar a sus "
           "propios juegos, mira el #30: la casa de GTA 6 que ya salía en 2021.",
    related="Easter egg #30: la casa de San Andreas (0030-casa-san-andreas), otro guiño de Rockstar escondido en sus juegos",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0032", "consultado 2026-12-23"),
    ("En una misión de la historia sale 'Little Sam', que los jugadores ven igual a Sam Houser (presidente de Rockstar)",
     "GamesRadar (gamesradar.com/games/grand-theft-auto/it-sure-looks-like-rockstar-co-founder-sam-houser-is-hiding-"
     "in-gta-6-as-fans-find-little-sam-easter-egg-that-calls-back-to-gta-3/); Kotaku "
     "(kotaku.com/rockstar-wouldnt-confirm-or-deny-if-thats-studio-president-sam-houser-in-gta-6-2000758489); "
     "también Notebookcheck, Critical Hits", "consultado 2026-12-23 por resúmenes de búsqueda (noviembre 2026)"),
    ("En GTA 3 ya había un personaje llamado Sam que los fans relacionaban con Houser",
     "GamesRadar ('calls back to GTA 3'); Kotaku (cameo de voz de Houser en GTA 3)", "consultado 2026-12-23"),
    ("Rockstar ni lo confirma ni lo niega",
     "Kotaku (titular; Rob Nelson: 'I can't confirm or deny it'); GamesRadar ('it sure looks like'), Notebookcheck "
     "('Rockstar is enjoying the mystery')", "consultado 2026-12-23"),
    ("NO usados: nombre/capítulo de la misión y con quién sale, crédito 'Himself' (solo Kotaku), oficio del Sam de "
     "GTA 3 (tienda de armas), camiseta con logotipo, aspecto físico de Houser (persona real)",
     "una sola fuente seria, tono o persona real", "descartado"),
]
