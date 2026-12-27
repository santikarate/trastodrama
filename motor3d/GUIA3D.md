# Vídeos 3D con cámara móvil

Es el motor de *El despertador*. Úsalo para los sueltos nuevos. Antes lee en `GUIA.md` el apartado "El gancho" y "Coherencia".

## Archivos
- `hacer.py`: voces, tiempos, fotos, vídeo y mezcla. `rend.mjs`: dibuja con Chromium. No hace falta tocarlos.
- `kit.js`: piezas (`M` material, `me` malla, `G` grupo, `sph box cyl caps tor`), curvas (`mix ease eout back kf`) y personajes: `despertador()`, `movil()`, `persona({...})` y **`conCara(dibuja, {...})`**, que pone cara y brazos a cualquier objeto.
- `base.js`: decorados (fachada, dormitorio, oficina), luces, cámara, corazones, hojas, subtítulos y «Síguenos para saber más», que sale solo al final.
- `episodios/plantilla`: ejemplo mínimo con un objeto nuevo y los tres tipos de sitio. **Copia esta carpeta para empezar.** No se publica.
- `episodios/despertador`: ejemplo completo y nivel de calidad que se busca.

## Pasos
```
cd motor3d
cp -r episodios/plantilla episodios/NOMBRE     # escribe guion.json y planos.js
python3 hacer.py NOMBRE voces                  # voces, transcripción y duración de cada plano
python3 hacer.py NOMBRE fotos                  # 2 fotos por plano en /tmp/fotos3d.jpg
python3 hacer.py NOMBRE fotos 0 0.3 0.6 0.9    # segundos concretos
python3 hacer.py NOMBRE video ../videos/suelto_NOMBRE.mp4
```
- La primera vez instala lo que falta (`npm ci`). Necesita también lo de "1. Preparar" de `GUIA.md`.
- El vídeo de 50 s tarda unos 9 minutos. Dibuja a trozos y se para solo a los 7 u 8 minutos: si dice FALTAN, repite la misma orden y sigue donde estaba. Dale 10 minutos de margen a la orden.
- Si cambias algo de la imagen, vuelve a dibujarlo entero; si solo cambias música o efectos, reutiliza la imagen.

## guion.json
- `voces`: una letra por personaje, con `sid` (0 a 9), `vel` y `tono`. La `n` es el narrador. La primera letra del `id` de cada línea dice quién habla.
- `planos`, en orden: `n` (nombre, igual que en `planos.js`), `sitio` (`ciudad`, `habitacion`, `oficina` o `propio`, que es un espacio vacío para tu decorado), `suby` (altura del subtítulo, 1395 si no se pone; baja a 1500-1690 si tapa una boca), `lineas` (`id`, `espera` en segundos antes de hablar, `texto`, `sub` si se ha de leer distinto), `cola` (segundos después de hablar).
- `musica`: nombre o `[nombre, desde, hasta]` en segundos del plano. `efectos`: `[nombre, cuándo, ...]`, donde cuándo es un segundo del plano o una línea (`"n5+1.9"`, `"j1-.1"`). Los nombres están en `GUIA.md`; aquí hay además `alarma`, `caida`, `ding`, `motor`, `tictac` y `arpegio`.

## planos.js
- Cada plano es una función `(u, t, d)`: segundo del plano, segundo del vídeo y duración. En cada fotograma coloca luz (`luz('alba'|'dia'|...)`, mira `LUZ` en `base.js`), personajes (`pon(obj,x,y,z,escala,rx,ry,rz)` y `obj.set({...})`) y cámara (`camara(posición, a dónde mira, ángulo)`). Los personajes de `actores(...)` se ocultan solos en cada plano si no llamas a `pon`; el decorado propio se enseña o esconde en `antes`.
- Cara: `amp: voz('id',t)` mueve la boca, `smile` de -1 a 1, `lid` 0 abierto y 1 cerrado, `brow` cejas arriba, `ang` **positivo enfadado, negativo preocupado**, `look`, `wide`. Brazos: `arms` u `hands` con [x, y, z] de cada mano.
- Todo sale de `u` y `t`, sin azar ni memoria: los trozos se dibujan por separado y tienen que coincidir. Para variar, `rnd(i)`.

## Comprobar antes de dar el vídeo por bueno
1. Segundo 0: la acción ya ha empezado y se ve la cara del protagonista.
2. La cámara se mueve en todos los planos, y hay planos generales además de caras.
3. Fotos cada 0,3 s de lo que vuela, cae o se rompe: se entiende sin sonido, nada atraviesa nada ni flota.
4. Ni subtítulos ni manos tapan ojos o bocas. Bocas abiertas solo cuando hablan.
5. Las voces, 0.90 o más (un número leído con cifras puede bajar: míralo).
6. El último fotograma se parece al primero.
7. `hacer.py` acaba con `ok` y los fotogramas esperados.
