# Memoria del estudio (lo importante, para no depender del historial del chat)

## Dueño y normas
- Normas en `CLAUDE.md`: respuestas cortas en español; cuando pide un vídeo, mandarlo sin explicar el proceso.
- Nunca publicar en YouTube ni pedir contraseñas. El dueño sube los vídeos.

## Canales (YouTube)
| Canal | Carpeta | Handle | Voz fijada |
|---|---|---|---|
| Fútbol en 30 segundos | `studio/channels/deportes` | @Fútbolen30segundoos | Kokoro `em_santa` |
| Animalitos Curiosos (2-5 años, contenido para niños) | `studio/channels/infantil` | @AnimalitoosCuriosoos | Kokoro `ef_dora` +tono |
| Leonida al Día (GTA 6) | `studio/channels/gta6` | @LeonidaaalDíaa | Kokoro `em_santa` |
- Avatares y banners en `studio/branding/`.
- GTA 6: solo datos oficiales (Rockstar/Take-Two), arte propio, sin logos; fonética en LINES ("Ge te a seis", "Vais Síti").
- Fútbol: CTA "¿A que no lo sabías? Sígueme…" (Kokoro dice mal "¿Lo sabías?").

## Entregas diarias
- **Desde el 19/12/2026: 8 vídeos al día (2 por canal, A y B)**, misma tanda única de las 15:00, tarea a las 13:23 Madrid (orden del dueño 18/12: "tú decides en todo, no hace falta que me preguntes" → decidir y hacer, sin preguntar).
- Antes: **desde el 9/12/2026: UNA sola tanda al día** (la antigua de las 17:00), entregada a las **15:00** hora de Madrid, 4 vídeos (uno por canal activo).
- Tarea programada que dispara en ESTA sesión: `trig_01UJ9RQWvtD8f4aydzh9TfQD` (arranca 13:53). La de las 8:00 (`trig_01MGnUD6SWjgi3Mcnk9triEn`) está DESACTIVADA. Siguen `studio/RUTINA_DIARIA.md`.
- Entregas: `zips/entregas/AAAA-MM-DD_15h_<Canal>.mp4`.
- Cada entrega: los 3 vídeos + por vídeo título, descripción para copiar, etiquetas y si es "contenido para niños".
- Calendario en `studio/CALENDARIO.md`; estado en `studio/ESTADO.md`; ideas en `channels/*/ideas.md`.

## Técnica
- Motor: `studio/engine/make.py` (preview / tts / render / check / kit / all). Instalación: `bash studio/setup.sh`.
- En esta sesión: `STUDIO_HOME=/tmp/claude-0/-home-user-youtube-agent-skill/3ac80fe9-ff66-5a6f-819c-0a5a2c08f731/scratchpad/studiohome`.
- Entregas con nombre `zips/entregas/AAAA-MM-DD_HHh_Canal.mp4` (Futbol, Infantil, GTA6), nunca "video.mp4".
- Producir de uno en uno (solo CPU). Guiones: los agentes `productor-*` escriben y hacen preview; luego producción en cola.
- Rama de trabajo: `claude/youtube-agent-skill-plugin-wkqwx6` (commit + push tras cada cambio). Vídeos `.mp4` no se versionan; copias en `zips/`.
- Entorno cloud: `youtube-agent-skill` (hosts permitidos: youtube, huggingface, cdn hf, speechma).

## Pendientes / avisos al dueño
- Datos del Mundial 2026 (Mbappé/Messi superan a Klose) y cifras de GTA 6 vienen de prensa, sin fuente primaria leída.
- GTA 6: desde el 5/12/2026 los vídeos son sobre **Easter eggs o temas con potencial viral** (elige el productor) (ver `channels/gta6/CANAL.md`).
- **8/12/2026**: GTA 6 = solo Easter eggs DENTRO DEL JUEGO, nada sobre tráileres (ver `channels/gta6/CANAL.md`).
- **6/12/2026**: canal infantil PARADO. Canales nuevos (voz em_santa): `curiosidades` (curiosidad real por vídeo) e `historias` (ficción por capítulos con cliffhanger; fichas en `channels/historias/series/`). Agentes `productor-curiosidades` y `productor-historias`. Nombres: "El Dato Loco" (curiosidades) y "Continuará..." (historias). En las tandas diarias desde el 6/12 17:00: 4 vídeos por tanda (fútbol, GTA 6, curiosidades, historias).

## Crecimiento (18/12/2026)
- Orden del dueño: "tú mandas, haz todo lo posible para pegar el subidón". Reglas en `studio/CRECIMIENTO.md`, obligatorias para todos los vídeos desde el 19/12. Agentes productores y tarea programada actualizados.
- `upload.md` ahora incluye comentario fijado (META pinned), vídeo relacionado (META related) y hora recomendada.
- Recopilaciones largas: `studio/engine/recopilacion.sh`; última hecha el 18/12 (historias 0001-0014, curiosidades 0001-0016, fútbol 0001-0024, GTA 0015-0024).
- Recopilaciones: títulos/descripciones en `studio/RECOPILACIONES.md`.
- 21/12: recopilación Radio Somonte completa (historias 0015-0021). Próximas: historias al acabar El último tren (24/12); deportes desde 0025 (toca al llegar a 0034); gta6 desde 0025 (0034); curiosidades desde 0017 (0026).
- 22/12: canal fútbol https://www.youtube.com/@futbolen30segundoos (32 suscriptores). Serie del estadio en `channels/deportes/ESTADIO.md`; episodio 0 el 23/12 (vídeo B).
- 22/12: enlaces de los 4 canales en CRECIMIENTO.md §12. Historias pasa a historias completas de un Short desde el 24/12 (los capítulos 2+ tenían 0 visitas).
- 23/12: fútbol 44 suscriptores (de 32 el 22/12, tras el episodio 0 del estadio). Si el 24/12 hay ≥50, el B es el episodio 1 (césped).
- 24/12: recopilaciones fútbol 0025-0033+0035, GTA 0025-0034, curiosidades 0017-0026, historias El último tren (0022-0025). Próximas: fútbol desde 0037, GTA desde 0035, curiosidades desde 0027, historias cada 10 historias completas (desde 0026).
- 25/12: series de comunidad en GTA (Garaje), Dato Loco (Museo) e Historias (Edificio); ep. 0 el 25/12 como B. Ver studio/COMUNIDAD.md. Desde entonces todos los Shorts cierran con su barra.
- 25/12 noche: el dueño dice que las series de comunidad funcionan muy bien en todos los canales (más seguidores que en todo lo anterior). Subs: fútbol 55 (cruzó 50 → estadio ep. 2 CÉSPED el 26/12), GTA 31, Dato Loco 38, Historias 26. Prioridad: mantener los episodios de comunidad.
- 25/12: ya puedo leer los comentarios yo mismo con studio/engine/comentarios.py (no hace falta captura del dueño).
- 28/12: auditoría yt-audit + yt-viral (CRECIMIENTO §13): GTA pasa a vídeos "útiles". Estadio ep3: gana SANTIAGO (3-2-1-0); nueva votación de color de camiseta. Museo: comentarios nuevos @Racin131 (oso polar piel negra → Short "Dato de @Racin131") y @ManuelSánchez-f1d2b ("el globo tiene helio"), añadidos en pantalla a 0035-0036.
- 29/12: entregados 0047-0048 fútbol, 0045-0046 GTA (moto Alvino: GamesRadar+GameSpot; Scarface: VGC+GIGA), 0037-0038 curiosidades (primer «Dato de @usuario»: @Racin131), 0037-0038 historias (votación ep.1 cerrada). Entrega ahora con texto completo en bloques (orden del dueño 28/12).
- 30/12: estadio ep4 (gana rojo, vota escudo). Historias vuelven a misterio inquietante (CRECIMIENTO §14). GTA jet: título sin «GRATIS» por cuota de la cadena.
- 31/12: CALIDAD v2 en el motor: música de fondo generada (sin derechos, por canal: energy fútbol/GTA, warm Dato Loco, mystery historias) que baja sola cuando habla la voz, efectos (golpe al inicio, whoosh en cada corte), transición con zoom + destello en cada escena, vídeo más nítido (crf 18). Subtítulos palabra a palabra probados y DESCARTADOS (tapan el dibujo; ya hay titular por escena). Se activa/desactiva por canal en channel.json → style (music, sfx, punch, mood, captions). Contenedor nuevo: STUDIO_HOME=/root/.studio.
- 31/12 (2): CALIDAD v3: profundidad global (fondo desenfocado, sombra en dibujos, viñeta), PORTADA en el fotograma 0 con META thumb, y reglas de dibujo para productores (CRECIMIENTO §15).
- 31/12 (3): CALIDAD v4: art.toon() en personajes/coches/animales, caras mejoradas, estadio nuevo, ciudad neón y playa mejoradas, grano en todos los fondos (CRECIMIENTO §16).
- 31/12: runq.sh usaba el STUDIO_HOME viejo → arreglado (por defecto /root/.studio). Historias pasan a 25-30 s (§17).
- 01/01: Dato Loco llega a 50 → Museo ep2 (sala 1, votación de tema). Estadio ep5: escudo = balón con corona; votación mascota. Historias cortas suben (274 vistas vs 26-46).
- 02/01: tanda entregada. Los episodios estadio ep5 y museo ep2 aún sin subir por el dueño (no aparecen en el canal).
