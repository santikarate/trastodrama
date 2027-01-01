# Trastodrama: cómo hacer y publicar un capítulo

Todo en **castellano de España**. Estilo visual tipo película de animación 3D familiar. Lee también `BIBLIA.md` (tramas, personajes) y `estado.json` (qué toca).

## Estrategia desde el 27-12-2026 (manda sobre lo demás)
- **Microseries**, la base del canal: de 3 a 6 capítulos y con final de verdad. Cada capítulo se entiende aunque sea el primero que ves: una frase al principio sitúa quién es quién y qué pasa. Dentro pasa una cosa completa, con su giro, y el final deja abierta la pregunta grande.
- **Final con voto**: salvo en el último capítulo, `cartela.pregunta` plantea dos opciones claras y las dos `etiquetas` son "A: ..." y "B: ...". El texto de la publicación pide comentar A o B. El capítulo siguiente sigue lo que diga `votos` en `estado.json` (lo escribe el dueño o quien él pida). Si no hay voto apuntado, elige la mejor opción para la historia y **no digas que la ha elegido el público**.
- **Sueltos extra: 3 o 4 por semana desde el 3-1-2027 (aprobado por el dueño, 30-12-2026)**, además del capítulo de las 18:00, siempre a otra hora (13:00; los dos antiguos, a las 10:00). Empiezan y acaban en sí mismos, sin "Continuará". Los hace el hilo de los sueltos, no la tarea diaria: **la tarea diaria solo hace el capítulo de las 18:00** y ya no usa la regla de «un suelto por semana». Raromundi: uno al día como mucho.
- **La hora de un vídeo ya subido a YouTube no se puede cambiar desde aquí**: el permiso de Google solo deja subir vídeos (error 403 el 31-12-2026). La cambia el dueño en YouTube Studio. Decide la hora antes de añadirlo a `publicaciones.json`.
- El 31-12 y el 1-1, por encargo del dueño: suelto a las 16:00 y capítulo a las 18:30. **El 1-1 ya tiene su capítulo (18:30): no añadas otro a las 18:00.**
- **Reparto de TikTok**: las publicaciones de Metricool (20 al mes) se guardan para los capítulos de las 18:00. El TikTok de los sueltos también va por Metricool y lo programa el hilo que los hace (decisión del dueño, 31-12-2026); la tarea diaria no los toca. Ya puestos: *La quinta vez* (31-12), *El táper* (1-1), *El cargador* (4-1), *La vergüenza* (6-1) y *La vela celosa* (11-1). Cuenta siempre las 20 del mes antes de añadir.
- **Cola de Buffer**: 10 publicaciones programadas por canal. Antes de llenarla con sueltos, deja siempre un hueco libre para el capítulo del día siguiente.
- **Tono de los sueltos: drama absurdo de telenovela con objetos cotidianos.** Una situación que todo el mundo conoce, frases que se contestan y un giro final que haga reír. Nada sentimental, ni ensucrado, ni personajes que explican lo que sienten: el dueño lo rechazó. Ejemplos: `suelto_yogur.json`, `suelto_cargador.json`, `suelto_vela_celosa.json`.
- Suelto en el JSON: `"bajo_gancho"` (línea pequeña bajo el gancho) y `"cartela": {"sobre": true, "texto": "FIN", "pregunta": "Mándaselo a quien...", "musica": "suave", "dura": 2}`. El final va encima de la última escena; `\n` parte la pregunta en dos líneas.
- **Redes, sueltos y capítulos (decisión del dueño, 27-12-2026: Metricool, lo mínimo)**: Instagram por Buffer, YouTube por `publicaciones.json` y en Metricool **solo TikTok**. No pongas nunca `youtube` ni `instagram` en Metricool: saldría dos veces.

## El gancho (encargo del dueño, 27-12-2026: un toque de *El despertador* más lo que ha funcionado en los demás)
No es una plantilla única: es una mezcla. Los vídeos que más gente retienen (*El calcetín perdido* 1, *El despertador*, *El infiltrado* 1) comparten esto, y es lo que no puede faltar:
1. **Algo que le pasa a todo el mundo**, llevado al drama: el calcetín que se pierde, si el tomate es fruta, «cinco minutitos más».
2. **En la primera frase ya hay algo que no cuadra**, y se entiende sin haber visto nada antes. Quién, qué ha pasado y qué es lo raro.
3. **Una sola pregunta grande** queda en el aire y tira hasta el final.
4. **Enseguida, dos personajes enfrentados** que se contestan con chistes cortos («Este año han desaparecido veintitrés.» «Veinticuatro, con tu hermano.»). Un golpe cada 5 segundos.

**Dos maneras de abrir.** Escoge la que mejor le vaya a la historia y no uses la misma en más de dos vídeos seguidos:
- **Lo cuenta un narrador** (*El despertador*): «Un despertador salvó a su dueño trescientas veces. A la siguiente, lo tiró por la ventana.» Mejor para historias que ocupan días o años, y para sueltos. Una o dos frases y paso a los personajes; el narrador vuelve solo si hace falta.
- **Lo suelta el personaje, metido ya en el lío** (*El calcetín* 1): «Anoche entramos dos calcetines en la lavadora. Esta mañana solo he salido yo.» O una acusación: «Entre nosotros hay una fruta.» Mejor para microseries, que viven del diálogo.

En las dos: en el segundo 0 la acción ya ha empezado y se ve al protagonista con los ojos abiertos. En pantalla, de 2 a 5 palabras: una pregunta concreta de la historia («¿Dónde está mi hermano?») o la contradicción («SOLO HA SALIDO UNO»). Nunca el título de la serie: el único vídeo que empezó así falló en todas partes.
No valen: promesas («No te vas a creer esto»), presentaciones («Hoy os cuento...»), frases que solo describen («Había una vez un calcetín») ni empezar por algo que solo entiende quien vio el capítulo anterior («Ha llegado la prueba del postre»).
Prueba: con el primer golpe solo, alguien que no conoce el canal tiene que saber quién, qué pasó y qué es lo raro. Escribe cinco, de las dos maneras, y quédate con el mejor. No estropees el giro final.

### Estilo de todos los capítulos nuevos (encargo del dueño, 30-12-2026)
Vale para las series nuevas y también para lo que queda de las que ya estaban en marcha (*El calcetín perdido*, *Amor Maduro*). Trama, personajes y diseño no cambian; cambia cómo se cuenta. Modelo: `motor/episodios/mando_01.json`.
1. **Cada chiste se ve**, no solo se dice: un golpe, una caída, alguien que aparece o desaparece, un objeto que llega. Si dos personajes hablan más de 8 segundos quietos en el mismo decorado, falta un gag.
2. **La voz cambia de ritmo en cada frase.** Nunca el mismo `"vel"` en todo el capítulo. En cada línea: `"vel"` 1.15 a 1.3 cuando alguien grita, se exalta o enumera; 0.8 a 0.95 en el giro y en el remate; `"espera"` 0.3 a 0.9 antes de la frase graciosa, para que haya silencio de verdad. Un plano mudo de reacción también vale.
3. **Final abierto que enganche**: una pregunta de la historia (quién, por qué, de quién es), no «¿qué pasará mañana?». El último capítulo cierra con un remate gracioso, nunca con una explicación.
4. Planos cortos: cambia de plano en cada réplica importante.
5. **Primero que se entienda, después el ritmo** (el dueño, 31-12-2026: «es muy rápido y no se entiende nada»; el vídeo repetía la misma acción «y no sabemos de qué va»). Una sola idea por vídeo. La premisa, quién es quién y qué quiere cada uno, queda clara en las dos primeras frases. Una acción cada vez y una pausa después de cada dato o chiste. Cada escena aporta algo nuevo: no se repite el mismo gag. Si para entender la gracia hay que deducir algo que no se ha dicho ni visto, se dice, se enseña o se quita.
6. **Los personajes viven como personas y les pasan cosas de personas** (el dueño, 31-12-2026, al descartar el suelto *Harina*). Modelo: *Amor Maduro*, la primera serie, que nació de su encargo «frutas humanas en una situación de novela». Bodas, familia, trabajo, dinero, herencias, secretos, mentiras. El conflicto tiene que entenderse igual si los personajes fueran actores de carne y hueso; que sean frutas u objetos solo añade algún chiste. No sirve una historia que trate de ser un huevo, un mando o una croqueta. Vale para series y sueltos nuevos; no cambia la trama de las series ya empezadas.
Útil en `trasto.py`: `rotulo_desde` retrasa un rótulo, `rotulo_col` le da color, `hasta` y `entra` cambian un personaje por otra versión suya (por ejemplo `mando` por `mando_s`) en mitad del plano.

### Dónde se va la gente (curvas de YouTube de nueve vídeos, 1-1-2027)
Cuatro cambios para todo vídeo nuevo, también los de Raromundi. Los ya programados se adaptan también (encargo del dueño del 1-1-2027, «a partir de mañana»); lo hace el hilo de los sueltos, no la tarea diaria. El segundo en que se van es un dato; el motivo es una lectura nuestra, así que se revisará con los vídeos nuevos.
1. **El primer segundo es un conflicto entre personas que se entiende solo.** Entre 35 y 53 de cada 100 pasan de largo. Los que más gente se queda a ver: «Doctora, necesito saber quién es el padre» (66 %) y «Una madre compró un hijo en el súper» (62 %). De los que menos: «Alguien está llamando a esa puerta» (47 %), que pide haber visto el capítulo 1.
2. **Después del gancho, adelante.** Ni vuelta atrás, ni presentación, ni logo antes de que la historia avance. *El despertador* saltaba a «Cada mañana, a las siete...» y perdía un 22 % entre los segundos 6 y 9, el doble que los demás. Si hace falta un dato del pasado, lo dice un personaje en una frase.
3. **En el medio, algo que se ve cada 4 o 5 segundos**: entra alguien, aparece un objeto, cambia el sitio o el plano. *Amor Maduro* 4 perdía un tercio entre los segundos 11 y 21, con dos personajes hablando casi en el mismo plano. Sigue valiendo lo primero: que se entienda, y una acción cada vez.
4. **Pantalla final de 2 segundos como mucho**: `"dura": 2` en `cartela`, en capítulos y en sueltos. Con 4 segundos casi quietos se iba entre el 20 y el 45 % de los que quedaban. La pregunta del voto la dice antes un personaje, dentro de la última escena, y las etiquetas A y B llevan 3 palabras o menos. El motor adelanta solo los textos y la música.

**Duración:** 35 a 43 s en las microseries y 30 a 40 s en los sueltos. *El despertador* (52 s) se ve menos entero que los de 38 a 43: si algo se puede quitar, se quita.
**Lo que se queda de *El despertador*:** cámara que se mueve, planos generales para situar y primeros planos para reaccionar, subtítulos cortos y, en los sueltos, una frase que toque la vida del que mira y una última imagen que enlace con la primera. En las microseries manda el voto final.
**Para aprender:** apunta en `estado.json`, en cada vídeo nuevo, `"apertura": "narrador"` o `"personaje"`. Con pocos vídeos esto son pistas, no reglas demostradas.
Las series ya empezadas conservan personajes, diseño y motor. Lo programado desde el 2 de enero de 2027 se está sustituyendo por versiones adaptadas (archivos terminados en `_r`); eso lo hace el hilo «analizar cuentas», no la tarea diaria.

**Qué motor:** todo con `motor/trasto.py` y su estilo de caras grandes, también los sueltos nuevos (el dueño rechazó el 30-12-2026 dos vídeos hechos con `motor3d`). Modelo de suelto: `suelto_nevera.json`, `suelto_croqueta.json` y `suelto_taper.json`, de 34 a 38 s, generados con `motor/episodios/sueltos3.py`.

## 1. Preparar
```
pip install --break-system-packages -q sherpa-onnx opencv-python-headless pillow numpy
which ffmpeg || (apt-get update && apt-get install -y ffmpeg)
```
Los modelos de voz se descargan solos la primera vez (GitHub, ~770 MB) en `~/modelos`.

## 2. Escribir el guion: `motor/episodios/<serie>_<NN>.json`
Copia la estructura de `motor/episodios/amor_maduro_02.json`. Claves:
- `serie`, `titulo` ("Capítulo 3: ..."), `escenas` (8 a 11), `cartela` (final con dos etiquetas para que la gente elija).
- Escena: `fondo`, `bx` (0 a 1, qué parte del decorado se ve), `blur` (14 por defecto; 2 en plano general con `bz` 1.0 y `by` .5), `flores` (solo altar), `encimera` (y en px, mesa que tapa los pies), `tinte` [B,G,R], `camara` (acerca, aleja, golpe), `sacude`, `rotulo`, `flash`, `funde`, `musica`, `efectos` [[nombre, segundo, duración]], `antes`, `despues`, `min`.
- Actor: `id`, `x`, `y`, `escala`, `mira` (izq, der), `pose`, `gestos` [[segundo, pose]], `boca` (X, A, E, O, W), `ojos`:"lado", `desde` (x de entrada andando), `tiembla`, `salta`, `delante`.
- Línea: `quien`, `texto`, `sub` (si el subtítulo ha de ser distinto), `vel`, `espera`, `pausa`.
- Acciones: `vuelo` [inicio, dura, x final, y final, altura, escala final], `embiste` [segundo, píxeles], `remolino` y `remolino_fin`, `suelo` (y del suelo, dibuja sombra). `entra` y `hasta` (segundos en que aparece y desaparece un actor, útil para cambiar un objeto cerrado por uno abierto). De escena: `tablero` (y desde donde empieza una mesa detrás de los personajes), `apagon` (segundo).
- Objetos: `bol` y `bol_d` (parte delantera, va después de lo que esté dentro), `cuchara_l` (limpia), `cuchara` (llena), `salero`, `guinda`, `eco`, `eco_on`, `eco_big` (ecografía apagada, con semilla, con bigote). `ticket`, `ticket_d` (doblado), `caja` y `caja_on` (registradora). Decorados: consulta, calcetilandia, tambor2 (puerta abierta), super (con cartel de Devoluciones).
- Sueltos: personajes `yogurt`, `yogurt_f` (contento), `leche`, `huevo`, `phone`, `cargador`, `cargador_f`, `bateria`, `tablet`, `nina`, `nina_f`, `vela2`, `vela2c` (celosa), `vela2p` (pícara), `bombilla`; objetos `mano`, `fusible`, `mesilla`, `manta`, `llama` (va `pegado` a la vela: [id,22,-833]); decorado `nevera`. De escena: `ambiente` (1 normal, .4 noche) y `brillo` [[x,y,radio,fuerza,desde,hasta],...]. Actor con `ojos`:"cerrados". Efectos: trueno, lluvia, cajon.
- Sueltos de enero: personajes `croqueta`, `croqueta_s` (susto), `croqueta_m` (partida), `aceituna`, `taper`, `taper_s`, `tapaz` (enfadada), `tapa_n` (triste), `tapa_r` (tapa roja, va `pegado` al táper), `film`, `pizza`; objeto `plato`; decorado `armario`. Dibujos: `motor/personajes/sueltos2.py`.
- Movimiento libre: `mueve` [[segundo,x,y,escala],...] (con `anda` camina), `giro` [[segundo,grados],...], `bocas` [[segundo,boca],...], `pegado` [id,dx,dy] (objeto sujeto a un personaje), `sal` de escena [inicio,fin,x,y arriba,y abajo]. Con `encimera`, pon `delante` solo en el primer objeto de encima de la mesa.
- `motor/episodios/guiones.py` genera cinco capítulos con atajos: es la forma más rápida de escribir otros.
- Poses: empuja, cristal, dedo_d, reposo, jarra, habla1, habla2, abre, susto, barriga, senala_d, senala_i, tu_d, tu_i, mano_pecho, plan, arriba, cara, pregunta, nervios.
- Música: boda, tension, misterio, noche, comica, triste, accion. Efectos: golpe, golpe_alto, golpe_mas, triple, portazo, suspiro, batidora, boton, plof, patada, barrido, vuelo, tapa, apagon, toc, glup, magia, timbre.
- Primer plano: escala .86, y 1040 a 1090. Dos personajes: escala .65, x 262 y 812. General: escala .55 con `encimera` 1530.

Reglas de guion:
- 35 a 43 segundos. Gancho en la primera frase (apartado "El gancho"), un chiste o giro cada 5 segundos y final a medias (salvo el último capítulo de una serie, que cierra de verdad: `cartela.texto` = "FIN").
- Frases cortas, menos de 12 palabras. Humor blanco y absurdo; nada de violencia explícita, sexo, insultos, política, religión, marcas ni personas reales. Personajes propios, nunca de otras películas o series.
- Continúa exactamente donde acabó el anterior y respeta lo que ya se sabe.
- **Misma historia, mismos personajes y mismo diseño, siempre.**

### Coherencia: lo más importante (petición expresa del dueño del canal)
Nadie va a revisar el vídeo antes de que salga, así que tiene que entenderse solo. Antes de renderizar, escribe el guion como una conversación seguida y comprueba, uno a uno:
1. **Cada frase responde a la anterior** o a algo que se acaba de ver. Si se puede quitar una frase sin que se note, quítala. Nada de chistes que no vienen a cuento.
2. **La acción se ve entera**: causa, gesto y resultado. Si alguien acaba dentro de un sitio, se ve cómo entra; si algo se enciende, se ve quién aprieta el botón. No basta con contarlo.
3. **Los objetos son coherentes**: vacíos antes de llenarse, mismo tamaño y sitio de un plano a otro. Si el decorado cambia, se dice dónde y cuándo ("Hace tres años...").
4. **Se explica lo que el espectador va a preguntarse**: por qué lo hizo, cómo se salvó, quién es ese.
5. **Encaja con los capítulos anteriores** (relee BIBLIA.md) y con la pregunta con la que acabó el último.
6. Prueba final: cuenta el capítulo en tres frases a alguien que no lo ha visto. Si no se entiende, reescribe.
Ejemplo a seguir: `amor_maduro_02.json` (empujón, vuelo, tapa, botón, apagón).

**Inicio (los 2 primeros segundos deciden si la gente se queda):** la primera línea de la primera escena es la del gancho. Si la dice el personaje, es un actor normal. Si la cuenta el narrador, `"quien": "narradora"` (o `"narradora2"` si sale La Lavadora, que comparte voz con la primera); esa voz no necesita actor en la escena. Pon también `"gancho"` con la pregunta concreta o la contradicción en 2 a 5 palabras, `"antes": 0.1` y un gesto desde 0.15; si la frase dura más de 4 s, cambia de escena a mitad o mueve a los personajes. Mira la foto del segundo 0: ojos abiertos, texto visible y algo pasando.

**Final:** la cartela añade sola la frase «Síguenos para saber más» (por decisión del dueño). No la quites; solo se cambia con `"seguir"` dentro de `cartela`. Déjale sitio: escala de los personajes 0.6-0.76, sin tapar ojos.

## 3. Revisar (obligatorio antes de publicar)
```
cd motor
python3 trasto.py episodios/X.json --fotos          # mira /tmp/fotos.jpg entero
python3 trasto.py episodios/X.json ../videos/X.mp4
```
- Cada voz se transcribe sola: el número de delante ha de ser 0.90 o más. Si no, reescribe la frase.
- Saca fotos seguidas (cada 0,3 s) de las escenas de acción y mira que se entienda sin sonido.
- Mira las fotos: caras sin tapar por subtítulos, manos o etiquetas; nadie flotando ni cortado; ortografía y tildes.
- El vídeo ha de ser 1080x1920, con sonido y de 25 a 48 s.
- Si algo falla y no se arregla en dos intentos, **no publiques**: avisa y explica qué pasa.

## 4. Subir y programar
1. `git add -A && git commit && git push` a main. Comprueba que `https://raw.githubusercontent.com/santikarate/trastodrama/main/videos/X.mp4` responde 200.
2. Metricool, marca (blogId) **9203958**, zona Europe/Madrid. Antes mira `getScheduledPosts`: no dupliques un capítulo ni dejes dos el mismo día.
3. `createScheduledPost` con autoPublish true, para el día siguiente a las 18:00, solo en tiktok (`providers`: [{"network":"tiktok"}]). Campos como estos:
   - instagramData {type REEL, showReelOnFeed true, isAiGenerated true}
   - tiktokData {privacyOption PUBLIC_TO_EVERYONE, title "Serie, capítulo N", isAigc false}
   - youtubeData {title con gancho + serie y capítulo (menos de 90 caracteres), type short, privacy public, category FILM_ANIMATION, madeForKids false, isAiGeneratedContent false, tags}
   - text: gancho, pregunta para comentar, "Serie, capítulo N: título. Continuará..." y 5 hashtags (#Trastodrama #microserie #animacion #humor + la serie).
   - Etiqueta de IA: en Instagram siempre (las voces son sintéticas y lo pide). En TikTok y YouTube no, por decisión del dueño: son dibujos claramente irreales y no es obligatoria. Si un capítulo tuviera imágenes realistas o imitara a una persona real, márcalo en las tres. Nunca digas que no se ha usado IA.
4. Límite del plan gratuito de Metricool: 20 publicaciones al mes contando cada red. Solo con TikTok son 20 vídeos al mes. No lo superes.
5. Actualiza `estado.json` y `BIBLIA.md` (qué ha pasado y qué queda abierto) y vuelve a subir.

## Personajes nuevos
Solo cuando empiece una serie nueva y no haya dibujos en `motor/assets`. Se modelan con Blender (`pip install bpy`) siguiendo `motor/personajes/ren2.py`: cabeza-cuerpo con 5 bocas, parpadeo y mirada, y brazos sueltos (`_upper`, `_fore`). Se exportan a webp en `motor/assets` y se añaden a `motor/personajes.json`. Tarda unos 5 minutos por personaje.

## Publicación propia (YouTube e Instagram por API, varios canales)
En Trastodrama solo se usa si `estado.json` tiene `"publicacion": "mixta"`; si no lo tiene, todo sigue por Metricool como arriba. En Raromundi se usa siempre para los vídeos nuevos, cuando sus claves estén puestas.
- **TikTok** no pasa por aquí. En Trastodrama, Metricool (una sola red por capítulo, máximo 20 publicaciones al mes). En Raromundi, Buffer (decisión del dueño, 31-12-2026).
- **YouTube**: se sube en cuanto entra en la cola y YouTube lo publica a su hora (máximo 5 subidas por canal cada 24 h; visto el 27-12-2026: si ya van 5, el vídeo no sale a su hora y se queda en cola, así que cuenta antes las de `publicado.json`).
- **Instagram**: su API no programa; la acción de GitHub `publicar.yml` que arranque dentro de las 5 horas anteriores se queda esperando y publica a la hora. GitHub se salta o retrasa horas muchas vueltas (visto el 24-12-2026), así que aún puede salir tarde. Si cambias o quitas un vídeo mientras espera, lo detecta y no lo publica.
- No programes el mismo vídeo también en Metricool, YouTube Studio o Meta Business Suite: saldría dos veces.

Estado (27-12-2026): YouTube conectado y comprobado en los dos canales, que cuelgan de la misma cuenta de Google. Instagram de Raromundi, Instagram de Trastodrama y TikTok de Raromundi (@raromundi4) van por Buffer (conector de Claude, plan gratuito: 3 canales, ya ocupados, y 10 vídeos en cola por canal), no por este publicador: no pongas `instagram` en `publicaciones.json`. En Instagram y TikTok se usa la versión "Sígueme"; en YouTube, la "Suscríbete". Reel automático, compartido en el feed, a la misma hora que YouTube. Hasta el 5-1-2027 ya está programado en Meta Business Suite: no lo repitas en Buffer. TikTok de Trastodrama no cabe en Buffer (plan gratuito): va por Metricool y funciona. Los cambios de hora de un vídeo ya subido a YouTube se hacen en YouTube Studio, y hay que volver a abrir el vídeo para confirmar que se han guardado. Para comprobarlo sin publicar: Actions > Publicar en YouTube e Instagram > Run workflow, con la casilla de comprobar marcada.

Los canales están en `publicador/canales.json`. Para añadir uno: su id de YouTube, su usuario de Instagram, los nombres de sus secrets, y esos mismos secrets en el `env` de `publicar.yml`.

Formato de cada entrada de `publicaciones.json` (fecha en hora de Madrid; sin `canal` es trastodrama):
`{"id": "raro_ejemplo", "canal": "raromundi", "fecha": "2027-01-10T18:00", "youtube": {"archivo": "cola/ejemplo_yt.mp4", "titulo": "...", "descripcion": "... #shorts", "etiquetas": ["..."]}, "instagram": {"archivo": "cola/ejemplo.mp4", "texto": "..."}}`
Si las dos redes usan el mismo vídeo, basta un `"archivo"` común fuera de ellas.

Dónde va el vídeo: `videos/...` está en main. `cola/...` está en la rama `cola-videos`, que se rehace entera cada vez (un solo commit, sin historial) para que el repositorio no crezca. Al rehacerla deja dentro todos los vídeos que aún no hayan salido. Sube primero los vídeos y después `publicaciones.json`: ese cambio es el que pone en marcha la publicación.

Vídeos largos: GitHub no admite ficheros de más de 100 MB. Se parten con `split -b 90M -d -a 2 video.mp4 video.mp4.p` y se suben los trozos (`video.mp4.p00`, `video.mp4.p01`...) a `cola-videos`; en `publicaciones.json` se pone el nombre sin trozo y `"bytes"` con el tamaño exacto, y el publicador los junta. `"miniatura": "miniaturas/x.jpg"` (en main, menos de 2 MB) pone la miniatura; YouTube solo lo permite si el canal está verificado por teléfono (youtube.com/verify), y mientras no lo esté se reintenta en cada vuelta.

Fallo visto el 27-12-2026: Metricool no subió El infiltrado 2 a YouTube ("Quota exceeded... Video Uploads per minute", límite de Metricool, no del vídeo); en TikTok sí salió. Se subió con este publicador (`infiltrado_02`). Después de cada hora de publicación mira el estado de YouTube en `getScheduledPosts`; si pone ERROR y no está en el canal, ponlo en `publicaciones.json` con el mismo título.

Antes de cada vídeo nuevo mira en `publicado.json` que el anterior salió en las dos redes, y avisa al dueño si no, o si `caduca` de Instagram queda a menos de 14 días. Las claves están en los secrets de GitHub: no las pidas ni las escribas en ningún archivo.

## Raromundi en 2D (motor3d/episodios/suecia2d, cobaya, hans y esposa)
Estilo aprobado por el dueño el 30-12-2026 (*Suecia*): recortes de papel en 2D, un personaje que vive el dato, un chiste que se ve en cada plano y un remate final. Se hace desde `motor3d/` con `python3 hacer.py cobaya voces|fotos|video SALIDA`; copia la carpeta de un episodio para empezar otro. En `guion.json`, `trozos` = [[texto, velocidad, pausa], ...] da el ritmo variable. `fin.jpg` es la tarjeta «Sígueme»; en YouTube se usa la «Suscríbete» (`fin_yt.jpg`, en `cobaya`).
