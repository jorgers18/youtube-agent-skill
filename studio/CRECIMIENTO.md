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

## 10. Lo que hace el dueño (lo único)
- Subir a la hora recomendada, fijar el comentario, poner el vídeo relacionado.
- Responder los primeros comentarios en la primera hora (puedo redactar las respuestas si me los pega).
- Cada semana: captura de YouTube Studio (visitas, retención, suscriptores) de cada canal para ajustar.

## Registro
- 18/12/2026: plan creado. Recopilaciones hechas: Mensaje de mañana completa, Planta 13 completa, 16 datos locos,
  24 curiosidades del fútbol, 10 Easter eggs de GTA 6.
