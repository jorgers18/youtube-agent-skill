# Plan de crecimiento (orden del dueño, 18/12/2026: "haz todo lo posible para pegar el subidón")

Obligatorio para TODOS los vídeos de todos los canales desde la tanda del 19/12/2026.

## 1. Gancho (primer segundo)
- Escribe 3 ganchos y quédate con el más fuerte (formato: contradicción, número imposible, "esto no debería existir",
  pregunta directa con conflicto). Apunta los 3 en un comentario del `video.py`.
- Primera frase de `LINES` ≤ 9 palabras, con la promesa entera. Nada de presentaciones ni "hoy os cuento".
- La escena 1 tiene que enseñar YA lo raro (no un fondo vacío); texto grande con la promesa.

## 2. Duración y ritmo
- Fútbol, GTA, curiosidades: 20-32 s. Historias: 30-45 s. Cortar todo relleno.
- Un cambio visual (escena, zoom, cartel) cada 2-3 s.

## 3. Bucle
- La última frase debe enlazar con la primera para que la repetición parezca continua (p. ej. acabar con
  "…y por eso" y que el vídeo empiece con el dato). Si no encaja, la última frase repite la imagen del gancho.

## 4. Final: comentario + suscripción
- Sustituir el "¿Lo sabías?" genérico por una pregunta que se conteste en comentarios
  ("¿Tú le habrías sacado roja? Comenta") + "Sígueme para el siguiente".
- Historias: "Continuará… sígueme para el capítulo N+1" (se mantiene).

## 5. Series numeradas (generan suscriptores)
- Fútbol: "Historias de los Mundiales" y "Locuras del fútbol" — número en la portada (#25, #26…).
- GTA 6: "Easter eggs de GTA 6 #N" (chip EASTER EGG + número). Priorizar los temas que más rinden en el nicho:
  conexiones con Red Dead, objetos/coches de películas, sitios "terroríficos" sin violencia, secretos con recompensa.
- Curiosidades: "Dato loco #N".
- Historias: capítulos (ya lo hace).

## 6. Título y portada
- Título ≤ 55 caracteres, la palabra clave buscable al principio (GTA 6, Mundial, nombre del jugador), un hueco de
  curiosidad, 1-2 palabras en MAYÚSCULAS como mucho, un adjetivo fuerte ("terrorífico", "imposible", "prohibido").
- Portada: 2-4 palabras, distintas al título (no repetir).
- Descripción: 1ª línea con la palabra clave; 3-5 hashtags (el 1º #shorts).

## 7. Temas del momento
- Aprovechar fechas: Navidad/Reyes hasta el 6/1, partidos grandes de la semana, efemérides del día, parches de GTA 6.
- Antes de elegir tema, mirar con yt-dlp qué Shorts del nicho están rindiendo:
  `yt-dlp --flat-playlist --print "%(view_count)s | %(title)s" "ytsearch25:<nicho> #shorts"`.

## 8. Paquete de subida (`upload.md`)
- `META["pinned"]`: comentario fijado con pregunta + aviso del siguiente vídeo/capítulo.
- `META["related"]`: vídeo relacionado al que enlazar desde el Short (capítulo anterior, recopilación).
- Volumen: 2 Shorts al día por canal desde el 19/12/2026 (A y B).
- Hora recomendada de subida (Madrid), A / B: fútbol 18:00 / 21:00, GTA 6 18:30 / 21:30, curiosidades 19:00 / 22:00,
  historias 20:00 / 22:30
  (pillan España por la tarde y Latinoamérica a mediodía). Revisar con los datos de YouTube Studio.

## 9. Vídeos largos (recopilaciones)
- Cada serie terminada → "historia completa" en un solo vídeo. Cada ~10-15 Shorts → recopilación
  ("24 curiosidades del fútbol que no sabías"). Script: `studio/engine/recopilacion.sh salida.mp4 carpetas…`.
- Se entregan en `zips/entregas/recopilaciones/`. Los largos suman tiempo de visualización y suscriptores.

## 11. Fórmula viral con datos reales (22/12/2026, canal de fútbol: 32 suscriptores, ~1.200 visitas por Short)
Los tres que más rinden: "Perdieron 149-0 a propósito" (2,9 mil), "La primera final del Mundial se jugó con 2 balones"
(2,7 mil), "Tres amarillas al mismo jugador" (2,1 mil). Los formatos "Jugador año: …" y "Historias de…" no destacan.
Reglas desde el 23/12 (todos los canales, adaptado a cada nicho):
- TEMA: una cifra absurda o una situación imposible que se entienda sin saber nada (149-0, 2 balones, 3 amarillas).
  Antes que la anécdota famosa, la rareza que nadie conoce. Prohibido elegir tema si no cabe en 6 palabras chocantes.
- TÍTULO: ≤ 45 caracteres, empieza por la cifra o la acción imposible; sin "Nombre año:" delante; sin el nombre de la
  serie (la serie va en el chip/portada). Ej.: "Metió un gol en propia… a propósito".
- PRIMER FOTOGRAMA = miniatura del feed: la cifra/imposible en grande (≥ 140 px) desde el fotograma 0, sin fundidos.
- DURACIÓN: fútbol, GTA y curiosidades 18-25 s (antes salían 26-31 s). 5 frases máximo. Historias 30-40 s.
- PRIMERA FRASE = el título dicho en voz (refuerza lo que el espectador acaba de leer y evita que pase de largo).
- Cierre del canal de fútbol: barra del estadio + "comenta y sales en la grada" (ver channels/deportes/ESTADIO.md).
- Revisar cada lunes las visitas de los Shorts del canal (curl a /@canal/shorts) y apuntar aquí qué ha funcionado.

## 12. Datos de los otros canales (22/12/2026)
- Enlaces: GTA https://www.youtube.com/@leonidaaaldiaa (28 subs) · Dato Loco https://www.youtube.com/@eldatolocooo (20) ·
  Historias https://www.youtube.com/@elproximocapituloo (20) · Fútbol https://www.youtube.com/@futbolen30segundoos (32).
- Todos los canales chocan con el mismo techo: ~1.000-1.300 visitas por Short (la prueba inicial del feed) y casi nadie
  pasa de ahí → la retención no basta para que YouTube los empuje más. Prioridad: vídeos más cortos y gancho visual.
- GTA: mejor "GTA 6 se retrasó DOS veces" (1,6 mil). Plano en el resto.
- Dato Loco: mejores "¿Por qué el HIMNO DE ESPAÑA no tiene LETRA?" (1,9 mil) y "Al nacer tenías casi 100 huesos más
  que ahora" (1,5 mil): temas de España y del cuerpo del espectador ("tú", "tu cuerpo") → priorizarlos.
- HISTORIAS, problema grave: solo el capítulo 1 de cada serie recibe visitas (Planta 13: 1,2 mil → 1 mil → 336 → 96;
  Radio Somonte: cap. 1 860, caps. 2-6 CERO). En Shorts los capítulos sueltos no funcionan: quien no vio el anterior
  pasa de largo y YouTube deja de mostrarlos.
  DECISIÓN (22/12): desde el 24/12 el canal hace historias COMPLETAS de un solo Short (35-45 s) con giro final
  sorpresa; el gancho es la situación imposible ("Su edificio tiene 12 plantas… y el ascensor marcó la 13", el título
  que mejor ha funcionado). Sin "Capítulo N" en el título. Las series largas solo como vídeo largo (recopilación).
  "El último tren de Nochebuena" se cierra el 23/12 con un único capítulo final que se entienda solo, y su
  recopilación completa se entrega el 24/12.

## 10. Lo que hace el dueño (lo único)
- Subir a la hora recomendada, fijar el comentario, poner el vídeo relacionado.
- Responder los primeros comentarios en la primera hora (puedo redactar las respuestas si me los pega).
- Cada semana: captura de YouTube Studio (visitas, retención, suscriptores) de cada canal para ajustar.

## Registro
- 18/12/2026: plan creado. Recopilaciones hechas: Mensaje de mañana completa, Planta 13 completa, 16 datos locos,
  24 curiosidades del fútbol, 10 Easter eggs de GTA 6.

## 13. Auditoría + análisis viral (27/12/2026, con yt-audit y yt-viral)
Datos propios: casi todos los Shorts de los 4 canales se paran en ~1.000-1.300 visitas (es la tanda de prueba de YouTube y casi nada la supera). Los que la superaron: "Perdieron 149-0" 2,9k, "2 balones" 2,7k, "Tres amarillas" 2,1k, "Himno sin letra" 1,9k, "GTA 6 se retrasó DOS veces" 1,6k. Los suscriptores llegan con las series de comunidad (fútbol 32→67 en 5 días).

**ARREGLO PRINCIPAL: GTA 6.** Es el canal que más baja: los guiños que solo entiende el fan (remasters 281, Messi 292, jefe 398, anuncio 323) se quedan en ~300; los que sí funcionan llevan algo que todo el mundo reconoce (Jurassic Park, Fast & Furious, Red Dead: ~1,2k) o una cifra o noticia grande (retraso 1,6k; 99 en Metacritic 924; 3.790 M 474 en pocas horas). En el nicho, lo que multiplica x10-x22 es **lo útil**: "coche GRATIS de la Ultimate Edition" (x12), "glitch de dinero" (x22, NO lo hacemos: exploits), "resuelto el misterio más grande" (x11).
→ GTA desde el 28/12: un vídeo al día "útil", del tipo "cómo conseguir X gratis", "el coche más rápido", "dónde está lo más caro", "lo que nadie sabe hacer" (verificado en dos medios; sí se pueden usar guías de medios serios para DÓNDE está algo, pero el dato principal necesita dos medios). El otro, de franquicia reconocible o cifra oficial. Nada de guiños oscuros.

**Fútbol** (lo que funciona en el nicho: guncris5, x5-x15): selecciones pequeñas o "la peor de la historia", la cenicienta que tumba al grande, el equipo que pasó con 0 puntos, conexión con el Mundial 2026. Encaja con la cifra absurda → meter 2-3 por semana de "selección pequeña / la peor / la que eliminó al gigante".
**Dato Loco** (Cocóptero Datos x18, CuriosoBen x12, Planeta Total x5): geografía visual (mapas, formas de países, cómo reconocer idiomas, pueblos aislados) y animales con imagen potente. Llívia e isla de los Faisanes ya van en esa línea → 2-3 por semana de mapas o geografía visual.
**Historias**: los canales pequeños de ficción del nicho tienen una mediana de ~13 visitas; nosotros, ~1k. Lo que más destaca en el nicho es lo emotivo-cotidiano con objeto imposible (caja de música que suena sola, ventana encendida). Seguir con historias completas emotivas + el Edificio.

**Lo que ya funciona (no romperlo):** cifra o imposible desde el fotograma 0; series de comunidad con @ (generan comentarios y suscriptores); historias completas (Radio Somonte por capítulos tenía 0-2 visitas; ahora cada historia arranca con 300-1.000).
**Lo que NO hacer todavía:** cambiar las voces o el estilo de arte; subir más de 2 al día por canal; vídeos largos fuera de las recopilaciones; glitches o exploits en GTA.
**Pendiente:** retención de YouTube Studio (el dueño debe mandar captura) para afinar los primeros 3 s.

## 14. Ajuste historias (30/12/2026)
Las historias emotivas o tiernas (carta de niño 86, ascensor 133, llave 135, caja de música 277) rinden mucho peor que las de misterio inquietante con algo imposible y personal (ventana del 9º 1,1k, propio número 961, plano con 4 cuartos 725, abuela sin móvil 651). Desde el 30/12, las historias vuelven a ese tono: gancho imposible y concreto (tu número, tu ventana, tu foto, tu voz), tensión, y un giro final sorprendente y lógico. Sin terror gráfico.

## 15. Calidad de imagen v3 (31/12/2026, orden del dueño "haz eso")
El motor ya pone a todos los vídeos: fondo con profundidad (algo desenfocado y con más contraste), sombra bajo los dibujos, viñeta y luz arriba, música, efectos, transiciones y PORTADA en el fotograma 0 (el texto `thumb` del META en grande; se salta si repite el titular de la escena 1).
Los productores, además, al dibujar:
- **Personajes y objetos grandes** (que el protagonista ocupe 40-60 % del ancho, nunca diminuto ni cortado por abajo).
- **Sombreado:** cada forma importante con un degradado (`linearGradient`/`radialGradient`) o una segunda capa más oscura abajo, y un brillo arriba; sombra elíptica en el suelo.
- **Tres planos:** fondo (lejos), medio y primer plano, con algún elemento delante que dé profundidad.
- **Detalle:** 2-3 detalles por objeto (tornillos, costuras, reflejos, texturas), en vez de formas planas.
- **Movimiento continuo:** nada quieto; un leve balanceo, parpadeo, partículas o luz en cada escena.
- `META["thumb"]`: 2-4 palabras con gancho (es la portada del fotograma 0), distinto del titular de la escena 1.

## 16. Calidad v4: fondos y personajes (31/12/2026, orden del dueño)
- **Personajes** (`art.player`, `art.person`, `art.animal`, `art.car`): acabado cartoon automático con `art.toon()`: contorno oscuro, sombra en el lado inferior derecho y brillo arriba a la izquierda. Además, cara con blanco de ojos, cejas y brillo, cabeza con degradado y camiseta con sombreado. Los productores pueden envolver cualquier dibujo propio con `art.toon(svg)` para el mismo acabado.
- **Fondos:** el estadio es nuevo (techo, tres gradas con filas y público, focos con haz de luz, neblina, vallas de publicidad y césped en perspectiva). La ciudad neón lleva reflejos en el asfalto y brillo del sol, y la playa nubes, olas y arena mojada. Todos los fondos llevan un grano fino de textura.
- **Regla:** en los dibujos propios de cada vídeo, usa `art.toon()` en el protagonista y los objetos principales.

## 17. Historias cortas (31/12/2026)
Las historias de 49-55 s se hundieron (26-46 visitas). Desde el 31/12: 25-30 s, 6 frases, sin nombrar el Edificio en la voz (solo la barra al final). Dato Loco: "pruébalo ahora" sobre tu cuerpo es lo que más funciona (cosquillas 1,5k).
