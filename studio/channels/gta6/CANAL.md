# Leonida al Día — biblia del canal

Nombre provisional: cámbialo en `channel.json` y aquí cuando tengas el definitivo. **No uses "GTA", "Rockstar"
ni sus logotipos en el nombre o la imagen del canal**: son marcas registradas y el canal podría ser retirado por
suplantación. En títulos y descripciones sí se puede nombrar el juego (uso informativo).

## Público y promesa
Jugadores de 14 a 35 años en España y Latinoamérica. **Noticias, curiosidades y detalles de GTA 6 y su mapa,
explicados en 25-35 segundos, siempre diciendo qué es oficial y qué es rumor.**

## Formato (fijo)
- Short vertical, 25-35 s, 5-6 escenas.
- Estructura: gancho (el detalle más llamativo) → contexto (de dónde sale: tráiler, web oficial, entrevista) →
  el detalle → por qué importa → pregunta al público → CTA ("Sígueme para más de Leonida.").
- Chip: `OFICIAL` cuando todo viene de Rockstar; `RUMOR` si no; nunca mezclar ambos sin decirlo en voz.
- Arte 100 % propio: `bg_neon_city`, `bg_beach_sunset`, `art.person()`, `art.car()`. **Prohibido** usar capturas,
  vídeos, música, logotipos o personajes del juego, ni dibujar a los protagonistas parecidos al original:
  personajes genéricos con estética de playa y neón.

## Voz
**Voz FIJADA (dueño, 30/11/2026): la misma que deportes (masculina castellana natural tipo 'Santa Rivas'). No cambiarla sin orden del dueño.**
Castellana, grave y entretenida (referencia `ref_grave.wav`, decisión del dueño 30/11/2026), con gancho de locutor (expresividad 0,75, ritmo +8 %, tratamiento de radio: compresión,
graves y presencia; ver `fx` en `channel.json`). Decisión del dueño, 30/11/2026: "más atractiva".
- En `LINES` escribe las marcas como se pronuncian: "Ge te a seis" (GTA 6), "Vais Síti" (Vice City). Con "GTA" y
  "Vice City" la voz dice "cara" y "Bisse City" (piloto 0001, 30/11/2026). En pantalla y en `META`, bien escritas.
- Apunta a 25-35 s: con 6 frases cortas el piloto se quedó en 19,8 s; usa frases de 60-90 caracteres.

## Reglas
- **Fuente primaria siempre**: web oficial y redes de Rockstar Games, notas de prensa de Take-Two, entrevistas
  publicadas. Prensa de videojuegos seria como segunda fuente. Filtraciones y "insiders" solo con chip RUMOR y
  diciéndolo en voz.
- Fechas, precios y plataformas cambian: comprobar el día de la grabación y apuntar la fecha en `facts`.
- Nada de enlaces a descargas, mods piratas, trucos que pidan datos de la cuenta ni "GTA 6 gratis".
- Público adolescente: el juego es para adultos (PEGI 18); hablar del juego, no recrear su violencia.
