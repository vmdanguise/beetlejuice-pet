# Bitelchus: mascota pixel art para Orca

Bitelchus es una mascota animada para Orca, como Claudino,
OpenCode o Gremlin. Es un fantasma bio-exorcista con pelo verde parado, cara pálida con ojeras
y traje a rayas blanco y negro. Se pasa el día peleándose con su compu CRT.

El dibujo es **original**, hecho píxel por píxel con código (Python + Pillow) e inspirado en
Beetlejuice. No usa imágenes, sprites ni material del personaje original.

![Bitelchus en acción](preview/idle.gif)

![Un cuadro de cada gag](preview/contact.png)

## Qué hace

Tipea en la compu y cada tanto, al azar, se manda uno de estos gags:

| Gag | Qué pasa |
|---|---|
| ⌨️ Tipear | Escribe código, parpadea y vuelve a tipear |
| 😡 Enojarse | La compu tira error, se pone rojo, larga puteadas `#@$%!` y le sale humo por las orejas |
| 💋 Besos | Le tira corazones a la compu, que le responde con un corazón en pantalla |
| 🦶 Patear | Se para, ¡POW!, la compu queda torcida, rota y humeando |
| 👻 Fantasma | Se vuelve transparente, flota con cola espectral y dice BOO |
| 💨 Humo | La CPU larga humo y él termina tosiendo con los ojos en cruz |
| 💧 Agua | Una nube le llueve encima y queda con el pelo mojado y un charco |
| 🍌 Tropezar | Se resbala con una banana, cae y le giran estrellitas |
| 🟦 Pantallazo azul | `:(` y se pone a golpear el teclado |
| 🪱 Gusano de arena | Un gusano a rayas sale de atrás del escritorio y se le paran los pelos |

## Instalar en Orca

Antes que nada: **Settings → Experimental → Pet** tiene que estar activado.

### Opción 1 (recomendada): WebP animado

Es el mismo formato que usan las mascotas que trae Orca: un solo WebP animado, sin JSON.

1. Descargá [`bitelchus.webp`](bitelchus.webp).
2. En la barra de estado de Orca, abrí el **menú de la mascota** y elegí **"Upload your own…"**.
3. Elegí `bitelchus.webp`.
4. Si pide reiniciar, cerrá Orca del todo y volvé a abrirlo. Recargar no alcanza.

Es un loop de unos 2,5 minutos con tipeos de duración al azar y los gags en orden aleatorio, sin
repetir uno seguido. Si no se anima, probá con [`bitelchus.gif`](bitelchus.gif), que es la
misma animación con los bordes de la transparencia más duros.

### Opción 2: bundle `.codex-pet` (reacciona al estado de tus agentes)

1. Cloná o descargá el repo.
2. En el **menú de la mascota** elegí **"Import .codex-pet bundle…"**.
3. Se abre un **selector de carpetas**. Elegí la carpeta **`beetlejuice.codex-pet`** y tocá
   **Seleccionar carpeta**.
   - No elijas la raíz del repo. Orca busca `pet.json` directamente dentro de la carpeta elegida
     y en la raíz no hay ninguno. Si aparece **"Bundle is missing pet.json"**, elegiste la carpeta
     equivocada.
   - Orca no lee zips. Si bajaste el repo como ZIP, descomprimilo primero.
4. Si pide reiniciar, cerrá Orca del todo y volvé a abrirlo.
5. En el menú de la mascota elegí **Bitelchus**.

En el bundle, cada fila del sprite es una animación que Orca elige según lo que hacen tus agentes:

| Estado de Orca | Cuándo | Qué hace Bitelchus |
|---|---|---|
| `idle` | nadie trabaja | loop de ~42 s con todos los gags |
| `running` | un agente trabaja | enojarse, humo, pantallazo azul, patada, gusano |
| `waiting` | un agente espera tu respuesta | besos, fantasma, agua, tropezón |
| `review` | un agente terminó | besos y tropezón |
| `jumping` | pasás el mouse por encima | se asusta y se hace fantasma |
| `running-left/right` | lo arrastrás | patalea en el aire |
| `failed` | — | pantallazo azul, enojo y patada (Orca 1.4.304 nunca la activa) |

## Qué está probado y qué no

| | Estado |
|---|---|
| Que los sprites y la animación se generen y se vean bien | ✅ revisado cuadro por cuadro |
| Que `bitelchus.webp` sea un WebP animado válido (256×256, transparente, loop infinito) | ✅ |
| Que el bundle cumpla las validaciones del importador de Orca 1.4.304 (sacadas de su código) | ✅ |
| Que Orca acepte una imagen propia con "Upload your own…" | ✅ lo probó el autor con un JPG estático |
| Cargar `bitelchus.webp` en Orca y verlo animado | ⚠️ sin probar todavía |
| Importar el bundle `.codex-pet` en Orca | ⚠️ sin probar todavía |

Si algo no anda, abrí un issue con el mensaje exacto de Orca y su versión.

## Preview sin Orca

Abrí [`preview/preview.html`](preview/preview.html) en el navegador (alcanza con doble clic). Ahí
la aleatoriedad es real y tenés botones para disparar cada gag.

## Regenerar o modificar

Requiere Python 3 y [Pillow](https://pypi.org/project/pillow/):

```
pip install pillow
python gen/build.py
```

Eso regenera todo: el bundle, `bitelchus.webp`, `bitelchus.gif` y `preview/`. Si cambiás algo y
usás el bundle, tenés que volver a importarlo en Orca, porque Orca guarda una copia.

## Estructura del repo

```
bitelchus.webp            mascota para "Upload your own…" (opción recomendada)
bitelchus.gif             la misma animación en GIF (respaldo)
beetlejuice.codex-pet/    bundle para "Import .codex-pet bundle…"
  pet.json                  manifest: frame 64x64 y una animación por estado de Orca
  spritesheet.png           una fila por animación
preview/
  preview.html              preview aleatorio en el navegador
  gags.js, gags.png         datos del preview (un gag por fila)
  idle.gif, contact.png     imágenes de este README
gen/
  pixel.py                  paleta, primitivas de dibujo y mini-bitmaps
  character.py              el personaje: pelo, cara, poses y versión fantasma
  scene.py                  silla, escritorio, compu CRT y efectos
  gags.py                   cada gag cuadro por cuadro, con duraciones
  build.py                  arma el bundle, el WebP, el GIF y el preview
```

## Aviso

Este es un **fan art no oficial**, sin fines comerciales. No tiene ninguna afiliación con los
dueños de *Beetlejuice* (Warner Bros., Geffen Company ni Tim Burton), ni con Stably AI, que hace
Orca. "Beetlejuice" es una marca de sus respectivos dueños. El personaje y los gráficos de este
repo son un dibujo propio, inspirado en el personaje.
