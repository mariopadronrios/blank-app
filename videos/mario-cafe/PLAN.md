# "Mario" — B6 · Animación meme (9:16)

Estado: **plan escrito, esperando claves de Gemini y ElevenLabs** (no se ha generado ninguna imagen ni voz).

## Decisiones confirmadas por el usuario

| Tema | Decisión |
|---|---|
| Estilo | B6 · Animación meme (referencia principal: Sample 1 portrait Eiffel V44) |
| Formato | Vertical 9:16 nativo (720×1280 preview; fondos a 2K 1536×2752) |
| Duración | ~20 s |
| Idioma | Español |
| Guion | Aprobado tal cual (ver abajo) |
| Voces | Dos voces: **Mario** (también dice las frases de "narrador" como pensamiento) y **barista** |
| Imágenes | Gemini (nano-banana), referencia de estilo `assets/b6/reference/approved-character-v21b.png` |
| Voz | ElevenLabs, modelo multilingüe, voces en español (por elegir y confirmar antes de generar) |
| Subtítulos | Perfil B6 Archivo Black (blanco, contorno #171319). Glifos españoles verificados (á é í ó ú ñ ¿ ¡ ü) |

## Guion (aprobado)

| # | t aprox. | Plano | Acción | Audio |
|---|---|---|---|---|
| 1 | 0.0–3.2 | General de la cafetería, 7:00. Barrido lateral de la puerta a la barra | Mario entra arrastrando los pies, ojeras, pelo revuelto. Vapor, cliente de fondo leyendo | Mario (pensamiento): "Siete de la mañana. Solo necesito un café." |
| 2 | 3.2–6.6 | Plano medio en la barra (dos personajes) | La barista levanta el rotulador y el vaso | Barista: "¿Nombre?" · Mario, despacio: "Ma-ri-o." |
| 3 | 6.6–8.8 | Inserto del vaso con la mano y el rotulador de la barista (dentro de la misma barra, empuje de cámara) | El rotulador escribe; chirrido | Mario (pensamiento): "Cinco letras. Imposible fallar." |
| 4 | 8.8–10.6 | Zona de recogida, latigazo de cámara hacia la barista | La barista grita y extiende el vaso | Barista: "¡¿MARLO?!" |
| 5 | 10.6–14.0 | Primer plano de Mario | Mira el vaso (MARLO) → giro lento a cámara, cara resignada. Golpe seco | Mario (pensamiento): "Llevo tres años viniendo aquí." |
| 6 | 14.0–15.8 | Montaje rápido de vasos en la barra | MARIYO · MAR10 · MAYO, uno tras otro (cada uno ≥0.5 s, motivado) | Tres "tic" de rotulador |
| 7 | 15.8–20.5 | Rótulo "AL DÍA SIGUIENTE" → barra | Mario: "…Marlo." La barista escribe y le da el vaso: **MARIO**. Mario mira a cámara | Mario: "…Marlo." Remate musical |

Notas de dirección:
- Los nombres de los vasos (MARLO, MARIYO, MAR10, MAYO, MARIO) y el rótulo "AL DÍA SIGUIENTE" se pintan **por código** sobre vasos en blanco, para evitar faltas de ortografía del generador de imágenes.
- Cámara: plano general abierto (~1.0x) → empujes rápidos (hasta ~2.2x) hacia el vaso y las caras dentro del mismo decorado, latigazo lateral a la barista con "swish". Nada de cortar a fotos macro sueltas.
- Cada información nueva (nombre en el vaso) se sostiene ~1 s para que se lea.

## Look (cafetería de barrio española, actual, por la mañana)

- **Mario**: ~30 años, oficinista recién levantado. Pelo negro revuelto con un mechón de punta, ojeras moradas, cara blanca asimétrica B6. Polo azul marino de manga corta (brazos de palo visibles), tira de bandolera marrón cruzada. Expresiones: dormido, esperanzado, seguro ("Ma-ri-o"), shock, resignado mirando a cámara, resignado-astuto (día siguiente).
- **Barista**: ~25 años, energética. Moño negro alto con un lápiz clavado, camiseta de rayas marineras de manga corta, delantal terracota con bolsillo, rotulador negro. Expresiones: sonrisa de servicio, concentrada escribiendo, gritando el nombre, orgullosa entregando.
- **Extras**: señor mayor con boina leyendo el periódico; chica con portátil. Capas separadas.
- **Cafetería**: barra de madera con frontal de azulejo verde, cafetera espresso cromada con vapor, pizarra de precios ("CAFÉ 1,40 €"), vitrina de cruasanes y tostadas, ventanal a la izquierda con luz dorada de mañana, puerta de cristal con cascabel, mesas de mármol, taburetes, zona de recogida a la derecha. Paleta: madera cálida, verde azulejo, crema, terracota.

## Lista de imágenes (≈18, Gemini)

| ID | Tipo | Tamaño | Fichero de prompt |
|---|---|---|---|
| stage-cafe | Decorado ancho vertical, sin personas | 2K 9:16 | prompts/stage-cafe.txt |
| stage-counter-close | Primer plano de la barra (fondo para insertos y montaje de vasos) | 2K 9:16 | prompts/stage-counter-close.txt |
| prop-cup | Vaso de cartón en blanco con funda | 1K recorte | prompts/prop-cup.txt |
| prop-marker | Rotulador negro | 1K recorte | prompts/prop-marker.txt |
| mario-body-front / -34 / -side | Torso cerrado sin brazos ni piernas | 1K recorte | prompts/mario-body.txt |
| mario-head-* (6 expresiones + 3/4 + perfil) | Cabezas | 1K recorte | prompts/mario-heads.txt |
| barista-body-front / -34 | Torso cerrado | 1K recorte | prompts/barista-body.txt |
| barista-head-* (4 expresiones + 3/4) | Cabezas | 1K recorte | prompts/barista-heads.txt |
| extra-abuelo, extra-portatil | Extras sentados | 1K recorte | prompts/extras.txt |

Brazos y piernas: trazo de tinta único animado por código (peso relativo de Sample 1).

## Sonido

Pista final mezclada antes del encode: voces (ElevenLabs) + ambiente de cafetería, cafetera/vapor, cascabel de puerta, chirrido de rotulador, "swish" del latigazo, golpe seco en el giro a cámara, tres "tic" en el montaje, música ligera de fondo y remate final. Fuentes de efectos/música: a decidir según licencia (ver `references/music-sourcing-and-license.md` de la skill).

## Pasos siguientes

1. Usuario añade claves en el entorno "blank-app" → Network secrets (`generativelanguage.googleapis.com` con cabecera `x-goog-api-key`; `api.elevenlabs.io` con cabecera `xi-api-key`).
2. Confirmar coste: ≈18 imágenes Gemini + 1 pista de voces ElevenLabs.
3. Generar Mario y barista de frente → revisar contra el estilo → resto de vistas y expresiones.
4. Voces → alinear subtítulos → animación → borrador a baja resolución → preview nativo → revisión → vídeo final.

## Restaurar el motor

`engine/` y `reference/` no se suben a Git (55 MB, copiados de la skill). Se regeneran con:

```bash
node ~/.claude/skills/directing-stickman-videos/scripts/autopilot.mjs init <carpeta-nueva> --style B6 --ratio 9:16
```

y copiando de ahí `engine/` y `reference/` a este proyecto.
