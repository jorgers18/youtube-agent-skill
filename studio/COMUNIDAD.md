# Series de comunidad (como El Estadio de la Afición) — desde 25/12/2026

Misma mecánica en los 4 canales:
- Algo que crece con cada meta de suscriptores.
- Quien comenta sale con su @ (solo el @, filtrado: nada ofensivo ni nombres reales completos).
- Votaciones.
- Todos los Shorts del canal cierran con ~2 s de la barra de la serie.

Reglas de los episodios:
- Ep. 0 = presentación.
- Después, un episodio cada 2-3 días y siempre que se cruce una meta (el B del día).
- Suscriptores con el curl de ESTADIO.md.
- El dueño manda captura de los comentarios.

## GTA 6 · "El Garaje de Leonida" (30 subs el 25/12)
- Garaje propio en una ciudad de neón inventada (arte propio: nada de logos, coches ni personajes de Rockstar).
- Cada comentarista = un coche aparcado con su @ en la matrícula.
- Metas: 50 portón + primer coche · 100 taller · 250 segunda planta · 500 helipuerto · 1.000 cartel de neón con el nombre votado · 2.500 yate · 5.000 mansión · 10.000 isla privada.
- Votaciones: nombre del garaje, color del neón, primer coche (escúter como guiño al meme).
- Cierre de todos los Shorts: "Comenta y tu coche entra en el garaje".

## Dato Loco · "El Museo del Dato Loco" (24 subs el 25/12)
- Un museo vacío que se llena.
- Cada comentarista = una placa en la pared con su @.
- Si un comentarista propone un dato y es verdad, sale en un Short con "Dato de @usuario" y su vitrina en el museo (mayor incentivo a comentar).
- Metas: 50 primera sala (cuerpo humano) · 100 sala de animales · 250 sala del espacio · 500 sala de España · 1.000 cartel con el nombre votado · 2.500 planetario · 5.000 esqueleto de dinosaurio · 10.000 museo lleno.
- Cierre: "Comenta un dato y lo pongo en el museo".

## Historias · "El Edificio de los Misterios" (23 subs el 25/12)
- Un edificio que gana una planta por meta. Enlaza con el éxito del canal "Su edificio tiene 12 plantas… y el ascensor marcó la 13".
- Cada comentarista = un buzón del portal con su @.
- Las historias completas pasan "en el piso X"; los @ pueden salir de fondo (buzones, timbres), nunca como personajes malos.
- Metas: 50 portal + buzones · 100 planta 1 · 250 planta 2 · 500 azotea · 1.000 placa con el nombre votado · 2.500 sótano · 5.000 ascensor · 10.000 planta 13.
- Votación: qué historia pasa en el próximo piso (el público elige entre 2 títulos).
- Cierre: "Comenta y tu nombre aparece en un buzón".

## Leer comentarios (desde 25/12, sin captura del dueño)
`python3 studio/engine/comentarios.py @handle 8` → comentarios públicos de los 8 últimos Shorts (reintenta si YouTube redirige).
Handles: @futbolen30segundoos, @leonidaaaldiaa, @eldatolocooo, @elproximocapituloo.
Filtrar: fuera los comentarios del propio canal, los insultos y los @ ofensivos. Cuenta votos solo si nombran una opción.

## Comprobación final (orden del dueño, 25/12): JUSTO ANTES de mandar la tanda
1. Volver a leer los suscriptores (curl) y los comentarios (comentarios.py) de los 4 canales.
2. Si los suscriptores han cambiado: actualizar SUBS/la barra en los video.py del día y volver a ejecutar solo `make.py render` (no cambia la voz y es rápido). Si cambia también lo que se dice en voz, `make.py all`.
3. Si hay comentaristas nuevos en el último episodio y hoy toca episodio: añadir sus @ a la grada, placas, coches o buzones y volver a ejecutar render.
4. En el mensaje al dueño, una línea con los suscriptores actuales y los comentarios nuevos.
