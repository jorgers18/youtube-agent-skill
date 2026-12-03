# Fútbol en 30 segundos — biblia del canal

Nombre provisional: cámbialo en `channel.json` y aquí cuando tengas el definitivo.

## Público y promesa
Aficionados al fútbol de 14 a 40 años en España y Latinoamérica. **Una curiosidad real de fútbol por vídeo,
contada en menos de 35 segundos, que puedas soltar en el grupo de WhatsApp.**

## Formato (fijo)
- Short vertical, 25-35 s, 5-6 escenas, una frase por escena.
- Estructura: **gancho con el dato más raro** → contexto (año, partido) → el giro → el dato clave → remate → CTA
  ("¿A que no lo sabías? Sígueme para una curiosidad de fútbol cada día.").
- Chip: `CURIOSIDAD #N` (numeración correlativa del canal).
- Personajes en dibujo con los colores de su selección o club, sin escudos, patrocinadores ni caras reales.
- Cada escena tiene un fondo distinto y los muñecos reaccionan a las palabras clave (ver `PROCESO.md`).

## Voz
**Voz FIJADA (dueño, 2/12/2026): Kokoro `em_santa` (gratuita, Apache-2.0), ver `voice` en `channel.json`. No cambiarla sin orden del dueño.**
Castellana, grave y entretenida, que retenga hasta el final (referencia `ref_grave.wav`, expresividad 0,75,
ritmo +6 %, tratamiento de locutor). Decisión del dueño, 30/11/2026. Exclamaciones solo en el gancho, el dato clave y el CTA.

## Temas que funcionan (ver `/yt-viral`)
Récords de Mundiales, finales raras, reglas que ya no existen, goles imposibles, rachas, primeras veces.
El análisis del 30/11/2026 mostró que los formatos de reto (adivina, la última es imposible) superan 9-55x
la mediana de su canal; alternar curiosidad pura con un "¿sabrías decir…?" de vez en cuando.

## Reglas
- **Cada dato con dos fuentes fiables** apuntadas en `facts` del `video.py` (FIFA, UEFA, prensa deportiva seria,
  Wikipedia solo como punto de partida). Nada de "el más rápido de la historia" sin comprobar si se ha batido.
- Nada de clips, fotos, escudos, himnos ni música con derechos.
- Nombres de jugadores sí (uso informativo); caricaturas genéricas, nunca retratos realistas.
- No inventar cifras. Si un dato no se puede verificar, se cambia de tema.
