# Serie 3D de Chollesla: «Paco y su cuñado Ramón»

Biblia de la serie. Todo vídeo nuevo la sigue. El episodio 1 (`videos/short_frunk_luz_3d.mp4`, tira LED del maletero delantero) es la plantilla.

## Personajes (siempre los mismos, no se rediseñan)
- **Coches desde el ep16 (Vic, 02/12):** nada de imitar el Model 3/Y (no quedan logrados). Usar un coche normal y sencillo CON el símbolo de Tesla. Los vídeos ya hechos no se tocan.
| | Paco | Ramón (el cuñado) |
|---|---|---|
| Código | `new Muneco({ cuerpo: 0x1fb6a6, gorro: 0xffc43d })` | `new Muneco({ cuerpo: 0xf47b20, gorro: 0x33384a, bigote: true, ancho: 1.22 })` |
| Aspecto | cuerpo verde azulado, gorra amarilla, delgado | cuerpo naranja, gorra oscura, bigote, más ancho |
| Coche | rojo `D.coche(0xd6303f)` | azul `D.coche(0x2f62c9)` |
| Carácter | tranquilo, curioso, acierta con la idea pequeña y lista | fanfarrón, va a lo grande, se burla, pierde |
| Voz (Gemini TTS) | **Elio** | **Arlo** |

## Voces fijas (desde el episodio 2; Vic, 30/11/2026: naturales, castellano de España, nunca latino)
Google AI Studio (`aistudio.google.com/generate-speech`), modelo `Gemini 3.8 Flash TTS`, gratis. Usar SIEMPRE la misma voz y copiar el «Style» tal cual:

| Quién | Voz | Style |
|---|---|---|
| Narrador | Daro | Español de España, acento castellano, nunca latino. Narrador de cuentos cómico: natural, ágil, con intriga y ritmo de vídeo corto. |
| Ramón | Arlo | Español de España, acento castellano de Madrid, nunca latino. Cuñado fanfarrón de 45 años: voz grave, socarrona, natural y coloquial. |
| Paco | Elio | Español de España, acento castellano, nunca latino. Hombre de 35 años tranquilo y curioso: voz cercana, natural, con una sonrisa. |

El episodio 1 usó voces edge-tts (anuladas). No usar voces latinas ni alterar el tono. Personajes secundarios nuevos: permitidos, sin sustituir a estos dos.

## Estilo propio
- Mundo 3D de dibujos hecho solo con código (three.js), cabezas redondas, caras muy expresivas, cámaras dramáticas.
- **Logo + «chollesla.es» fijos arriba a la izquierda en todos los fotogramas** (`marca.js`; llamar `marca(cx, FUENTE)` al final de `window.fotograma`). Zona reservada x 32–470, y 150–242: ningún rótulo encima.
- **Nunca la palabra «PUBLICIDAD» dentro del vídeo.**
- Subtítulos de 2–3 palabras, blancos con borde negro, centrados hacia y=1300.
- Firma de la serie: el que pierde acaba preguntando bajito «Oye... ¿me pasas el enlace?».
- Música y efectos propios sintetizados (`musica.py`), sin archivos de terceros.

## Estructura de cada episodio (50–60 s, unas 160 palabras)
1. Gancho paradójico con acción en el primer segundo (primer plano).
2. Burla o reacción de Ramón.
3. «Verás: …» contexto y problema.
4. El plan «obvio y bestia» de Ramón y su pulla.
5. Apuesta entre los dos.
6. «Entonces… pasa algo raro»: el plan de Ramón falla de forma visual.
7. Paco gana con el producto.
8. «El truco:» explicación física sencilla y verdadera, con una demostración limpia.
9. Remate gracioso + «¿me pasas el enlace?».
10. Tarjeta final de 3,2 s.

Cambian la situación, el escenario y el producto (ideas: garaje, lavado, camping, lluvia, viaje, nieve, supermercado, Navidad).

## Producto y avisos (obligatorio)
- Artículo de Amazon de la lista de Vic (priorizar el que más convierte), preferencia 20–100 €. ASIN verificado en Amazon.es: existe, disponible, compatible con el modelo que se diga (mirar título y variantes, no fiarse de la traducción).
- No prometer lo que el anuncio no demuestre; sin reseñas ni notas inventadas. Compatibilidad «según el vendedor» si no está comprobada.
- Tarjeta final: nombre, precio final, «en Amazon · precio del dd/mm», modelos, «Enlace en la descripción», chollesla.es y «En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos.»
- Como el vídeo no lleva rótulo de publicidad, **siempre** se marca en la red: TikTok «Contenido de marca» (+ «Generado por IA»), YouTube «promoción de pago»; texto con `#publi` y el aviso de afiliado.
- Textos por red en `videos/<nombre>.txt` con el tag de cada canal (copiar el formato de `videos/short_frunk_luz_3d.txt`).

## Cómo se produce (vale para cualquier ordenador)
Primero, siempre: `py proyecto/video3d/preparar.py epN`. Crea la carpeta de trabajo fuera de Drive `%USERPROFILE%\proyectos\video3d_build_epN`, instala las librerías de Python y Node (versiones fijas en `requisitos.txt` y `package.json`), comprueba Chrome y copia las voces de Drive si ya existen. Necesita Python 3, Node 22 o posterior, Git y Chrome; si falta algo, lo dice con la orden para instalarlo. Las órdenes de abajo se ejecutan desde `proyecto/video3d`.

Voces: `py tomas.py` imprime el texto de cada toma. En AI Studio (Chrome con la cuenta de Google de Vic) generar una toma por personaje (todas sus frases seguidas, separadas por `<long pause>`), descargar el WAV, guardarlo como `<build>/gemini/{narra,ramon,paco}.wav` **y copiar los tres (más `cortes.json`, si se usa) a `proyecto/videos/voces_nuevas/epN/`** para que el episodio se pueda rehacer en otro PC. `voz.py` trocea por silencios (revisar que las letras/s que imprime sean parejas, 10–20), acelera un 12 % sin cambiar el tono y estima el tiempo de cada palabra. Si el volumen final queda por debajo de −15 LUFS: `-c:v copy -af "volume=1.4dB,alimiter=limit=0.84:level=false"`.

```
py voz.py <build>                          # trocea las voces -> web/timeline.json
py musica.py <build>                       # música y efectos -> audio.wav
node render.js <build> --fotos planos      # fotos de cada plano; hoja.py hace la hoja
py hoja.py <build>
node render.js <build> --salida <build>/video.mp4
py revisar.py <build>                      # control técnico + hojas a 1 foto/s
```

### Qué viaja entre ordenadores y qué no
- **Sí** (Drive; el código y los textos también en GitHub): esta carpeta `video3d/`, los vídeos y textos de `proyecto/videos/`, las voces descargadas (solo Drive).
- **No**: la carpeta de trabajo (la rehace `preparar.py`), las sesiones de Chrome (Google, Meta, TikTok, YouTube: Vic debe tenerlas iniciadas), el acceso a GitHub para subir (la primera vez puede abrir una ventana de inicio de sesión que completa Vic), las claves de la API de YouTube (`%USERPROFILE%\.chollesla`; sin ellas se sube por Chrome) y la tarea programada de YouTube (solo existe en el PC DESKTOP-5H9OKTF).

Piezas reutilizables: `personaje.js` (muñecos, poses, caras), `decorado.js` (coches, calle, ferretería, restaurante, laboratorio, objetos), `marca.js`, `render.js`, `hoja.py`, `revisar.py`.
`decorado3.js` (episodio 3: jardín, barbacoa, humo, mesa) y `decorado2.js` (episodio 2: habitáculo con pantalla dibujable, carretera, ovejas, caja, demostración de reflejos).
Propias de cada episodio (se reescriben): `escena.js` (planos), `GUION` de `voz.py`, `musica.py` (efectos sincronizados con las palabras). El episodio 1 tal como se publicó está en el repo `tesla-telegram`, commit `7bf2ba3`; si se reescriben, queda recuperable en el historial.

## Episodios
1. `videos/short_frunk_luz_3d.mp4` — tira LED del maletero delantero. Publicado 30/11.
2. `videos/short_pantalla_mate_3d.mp4` — protector mate LANTU 15,4″ (B0DSFDM7DH) y 16″ (B0H45CMGCG). Aprobado 30/11; programado 1/12 19:00. Código: commit `956d7e6`.
3. `videos/short_bulos_electrico_3d.mp4` — «Los bulos del cuñado» (batería, incendios, emisiones; fuentes en `videos/guion_ep3_bulos.md`). **Sin producto por decisión de Vic** (excepción a «Producto y avisos»: tarjeta final con fuentes, sin precio ni «promoción de pago»). Aprobado 01/12; programado 2/12 16:30.
4. `videos/short_bulos_nochebuena_3d.mp4` — «El cuñado en Nochebuena» (atasco con nieve, apagón, «microondas con ruedas»; fuentes en `videos/guion_ep4_cena.md`). Sin producto por decisión de Vic. Decorado `decorado4.js`. Aprobado 01/12; programado 2/12 21:30 (adelantado desde el 7/12). El código del episodio 3 queda en el historial del repo (versión anterior a este cambio).
5. `videos/short_encerrado_tesla_3d.mp4` — «El cuñado, encerrado en el Tesla» (sin batería de baja tensión: palanca manual delantera y cable trasero; fuentes en `videos/guion_ep5_sin_bateria.md`). Sin producto. Decorado `decorado5.js`; suegra como personaje secundario. Aprobado 01/12; programado 1/12 16:30. Guía en la web: `/guias/tesla-sin-bateria-como-salir`. Desde este episodio Paco lleva el logo de Tesla en la camiseta (`logo: true`, decisión de Vic).

Ritmo (Vic, 01/12; sustituye a «uno al día» del 30/11): DOS episodios de la serie al día en cada red; cada uno se manda para aprobar antes de programarlo.
Al reprogramar: YouTube, Meta y Pinterest permiten cambiar la fecha; TikTok no (hay que subir de nuevo y borrar la anterior, con OK de Vic). Pinterest: activar «modificado por IA».
Si `voz.py` corta mal una frase (letras/s muy dispares), fijar los cortes en `<build>/gemini/cortes.json`; comprobar con el reconocedor es-ES de Windows.

Revisión: mirar fotos, corregir, volver a renderizar hasta que no haya fallos (encuadres, caras tapadas, objetos fuera de las manos, zonas quemadas u oscuras, suelo que se cuela). Control: 1080×1920, 30 fps, −15 a −14 LUFS, sin negros ni congelados. Anotar cuántas rondas y qué se corrigió. Para subir por el navegador hace falta copia de menos de 10 MB:
`ffmpeg -i v.mp4 -c:v libx264 -preset slow -crf 23 -maxrate 1350k -bufsize 2700k -c:a aac -b:a 128k -movflags +faststart v_web.mp4`

Después de aprobar: publicar o programar según diga Vic, añadir el producto a `productos.json` + `precios.json` + `imagenes_ig.json` y su slug en `ULTIMOS` de `apps/web/src/app/enlaces/page.tsx` (repo teslachollos; antes de subir `npm run typecheck && npm test`).

## Formato 2D sobre fondo 3D (estilo APROBADO por Vic el 01/12)
- Idea de Vic: Paco y Ramón dibujados en 2D sobre el mundo 3D. Episodios previstos 6-9, todos con producto, 30-35 s; guiones propuestos en `videos/guiones_ep6_9.md`. Prueba: `videos/prueba_2d_sobre_3d.mp4`.
- `personaje2d.js`: `dibuja2d(cx, 'paco'|'ramon', {x, y, s, t, cara, habla, mira, ladea, estira, izq, der})`. Pies en (x,y), `s` = píxeles por unidad; manos `[x, y, 'puno'|'indice'|'abierta']` respecto a la cadera. Caras: feliz, risa, sorpresa, panico, chulo, enfado, triste, duda.
- `prueba2d.js` es la plantilla: pinta el decorado 3D (`decorado*.js`) desenfocado 3,5 px y encima los muñecos, anclados al suelo 3D con `actor()` (la escala sale de la cámara); `salto` para botes; rayas de cómic en los sustos. Subtítulos hacia y=1490, coloreados por voz. Logo fijo con `marca()`.
- Cada episodio: su propio `epN2d.js` (copiar la plantilla, `FIN = datos.dur`, tarjeta final con producto, precio y aviso de afiliado), renderizado con `node render.js <build> --escena epN2d.js`. Voces, `voz.py`, `musica.py` y revisión como arriba (`voz.py` y `musica.py` se reescriben por episodio).
- Rehacer la prueba en otro PC: `py preparar.py ep5`, `py voz.py <build>`, `py musica.py <build>`, `node render.js <build> --escena prueba2d.js --salida <build>/prueba2d.mp4`. Necesita `voz.py` y `musica.py` del episodio 5 (los actuales; versión del commit `ea5ddf9` del repo cuando se reescriban).

### Tanda 2D (episodios 6-9, producidos el 01/12; ~30 s; falta el OK de Vic a los vídeos)
- Motor común `motor2d.js` + objetos dibujados `objetos2d.js`; cada episodio es `epN.js`. Guiones y troceado de voces: `voz2d.py` (una toma por personaje con las 4 historias; WAV en `videos/voces_nuevas/tanda2d/`). Música: `musica2d.py`.
- Orden: `py preparar.py tanda2d` → `py voz2d.py <build>` → por episodio `py musica2d.py <build>/epN`, `node render.js <build>/epN --escena epN.js --salida <build>/epN/video.mp4`, `py revisar.py <build>/epN`.
- AI Studio: si el panel de modelo sale vacío, recargar en pestaña nueva al cabo de unos minutos. En ventana baja, el aviso de cookies tapa el botón de descarga: ocultarlo y comprobar que el WAV llegó a Descargas.
- Este PC no tiene reconocedor es-ES: revisar cortes por pausas y letras/s.
- 6 ganchos Spigen (B0GRDHLWH8, `short_ganchos_2d`) · 7 cargador retráctil (B0G5X7W6F6, `short_cargador_2d`) · 8 funda respaldo LANTU (B0DXTZRWZY, `short_respaldo_2d`) · 9 funda exterior Model Y (B0GD6R5CT8, `short_funda_2d`). Precios verificados en Amazon.es el 01/12.

## Lecciones del episodio 1
- TikTok: tras pulsar o durante la revisión automática, comprobar en la lista de publicaciones que quedó con reloj y fecha; el episodio 1 salió publicado sin querer (causa no identificada).
- YouTube tiene límite diario de subidas (`uploadLimitExceeded`).
- Meta Business Suite activa subtítulos automáticos: desmarcarlos.

## Tanda 3D completa (episodios 10-13, producidos el 02/12; 50-54 s; falta el OK de Vic)
- Guiones en `Fabrica Shorts/videos/guiones_ep10_13.md`. Piezas nuevas (no tocan lo de los episodios 1-9): `motor3d.js` (escena, cámaras, rótulos, tarjeta final), `tesla.js` (coches tipo Model 3 / Model Y sin logos, con frunk, portón, ruedas que se desinflan), `decorado10.js` (calle helada, gasolinera, garaje, supermercado, entrada de casa y objetos), `voz10.py` (timelines; voces en `videos/voces_nuevas/ep10-13/`), `musica10.py` (música + efectos propios por episodio), `prueba10.js` (plantilla), `ep10.js`…`ep13.js`.
- Paco: camiseta ROJA con el logo de Tesla en negro. En ep12 y ep13 Paco lleva un Model Y rojo, porque esos productos solo valen para Model Y Juniper.
- Orden: `py voz10.py <build>` → por episodio `py musica10.py <build>/epN`, `node render.js <build>/epN --escena epN.js --salida <build>/epN/video.mp4` (~13-15 min con la GeForce 210; no lanzar dos render.js a la vez: el segundo falla en render.js:57), `py revisar.py <build>/epN <build>/epN/final.mp4`.
- La mezcla sale a ~−15,6 LUFS: subir con `ffmpeg -i video.mp4 -c:v copy -af "volume=1.2dB,alimiter=limit=0.94:level=false" -c:a aac -b:a 192k final.mp4` (queda en −14,4/−14,6).
- 10 inflador AstroAI (B0C1YKQYQ9, 25,99 €, `short_rueda_inflador_3d`; ya salió antes en `videos/12_inflador`) · 11 soporte de pared Graft Tipo 2 (B09KGW2J62, 22,95 €, `short_cable_garaje_3d`) · 12 divisores de frunk Spigen, pack de 2 (B0FVJW98P7, 31,99 €, `short_frunk_botellas_3d`; solo Model Y Juniper Premium/Performance 2025-26) · 13 protector de umbral Spigen (B0FBHD7RVT, 39,99 €, `short_maleta_umbral_3d`; sustituye al 3W B0FG2725QX del guion, cuya ficha decía «No para Standard y Premium AWD»; solo Model Y Juniper Premium/Performance 2025-26). Precios verificados en Amazon.es el 02/12.
- Revisión: ep10 3 rondas (encuadres de la demo, cola, cartel tapado), ep11 3 (cámaras sobre el techo, Paco dentro del coche, plano del truco vacío partido en dos), ep12 3 (botellas de pie, isleta encima de los personajes, capó que tapaba la cámara 1 s), ep13 2 (raya escondida en el difusor y luego al revés).

## Tanda estilo Ricks Clips (episodios 14-15, producidos el 02/12; 37 s; falta el OK de Vic)
- Pedido de Vic: solo el fondo en 3D, con el estilo de @RicksClips3000. Análisis y reglas en `ESTILO_RICKCLIPS.md`:
  - el gancho en el segundo 0 con el desastre de Ramón;
  - un corte cada 1-2 s con un empuje lento de cámara;
  - subtítulos blancos de 1-2 palabras;
  - atrezo grande con carteles legibles.
- Piezas nuevas (no tocan los episodios 1-13):
  - `motor_rc.js`: `vista(nombre, monta)` monta la escena y la cámara. `fondo(nombre, k, {z, x, y, pan})` pinta la foto 3D, que se renderiza una vez a 1,3× y se guarda. `donde(nombre, [x,y,z], o, k)` da el punto 3D en pantalla. También tiene `pj()` (Paco con camiseta roja y logo negro), `cartel()`, `nube()` y `salpica()`, la tarjeta final y la marca.
  - `vozrc.py`: guiones y troceo; una toma por personaje con los dos episodios.
  - `ep14.js` y `ep15.js`.
- Música: `musica2d.py`, sin cambios.
- Orden:
  1. `py preparar.py ep14-15`
  2. `py vozrc.py <build>`
  3. Por episodio: `py musica2d.py <build>/epN`, luego `node render.js <build>/epN --escena epN.js --fotos planos` para revisar, luego `--salida <build>/epN/video.mp4`. Tarda ~2 min por episodio con la GeForce 210.
  4. Subir 1,9 dB con limitador (la mezcla sale a −15,9 LUFS).
- 14 guardabarros x4 SincigAG (B0H6S8FSY2, 27,99 €, `short_guardabarros_barro_rc`; según el vendedor, Model Y Juniper 2025-26, sin taladrar). Paco lleva un Model Y rojo.
- 15 filtro de habitáculo HEPA + carbón, pack de 2, CYBERBEANS (B0DS666HFL, 26,99 €, `short_filtro_hepa_rc`; Model 3 2017-26 con Highland y Model Y 2020-26 con Juniper).
- Revisión: 2 rondas de fotos por episodio.
  - ep14: barro que flotaba delante de las ruedas, bolsa enorme, chorro hacia el lado contrario, coche de atrás tapando al azul, cartel encima del subtítulo.
  - ep15: esquema de aire fuera de cuadro, bosque quemado, coches cortados en el plano de los dos.


## Episodios 16-17 (estilo Ricks Clips, producidos el 02/12; 40 s; programados el 09/12)
- 16 llavero tarjetero Spigen, pack de 2 (B0CJD762WD, 22,99 €, `short_tarjeta_llavero_rc`): Ramón pierde la tarjeta llave (calcetín → lavadora). 09/12 16:30.
- 17 soporte de móvil magnético MagSafe Spigen (B0FLRDQYV3, 28,99 €, `short_movil_soporte_rc`): chicle y goma elástica fallan. 09/12 tarde (TikTok 21:40).
- Código: `ep16.js`, `ep17.js`, `cochet.js` (coche normal con emblema T circular), `vozrc16.py` (guiones y troceado; `--tomas` imprime las tomas para AI Studio). Voces en `videos/voces_nuevas/ep16-17/` (con `cortes.json`, hecho a mano porque «Oye... ¿me pasas el enlace?» se parte).
- Sonido: la mezcla sale a −16 LUFS; subir con `-af "volume=1.9dB,alimiter=limit=0.94:level=false"` → −14,2. Copia web <10 MB: libx264 crf 23 maxrate 1350k.
- `palabra(id, word)` de `motor_rc.js` exige la palabra EXACTA en minúsculas o cae a la primera de la línea.

## ep22-25 (04/12/2026): fondos nítidos y fondos dibujados
- ep22-23: `motor_ric.js`+`ric_props.js` (estilo Ricks Clips, fondos de imagen). ep24-25: `motor_dib.js`+`fondos_dib.js`+`dib_props.js`, fondos DIBUJADOS en código (orden de Vic), voces con `vozrc24.py`.
- Publicar al momento: YouTube API `--privacidad public --promocion --ia`; Buffer `create_post mode:shareNow` (salta el límite 10/10), TikTok Studio «Ahora» + marca + IA, Pinterest `pin-creation-tool` con tablero + IA.

### ep26 y técnica «foto real del producto» (04/12/2026)
Sin decir compatibilidades por modelo. Para que se entienda el producto: foto real a pantalla completa (`fotoProd`) con `flecha` + `cartel` por característica; la ficha final también usa la foto. Foto en `<build>/epN/fondos/producto.jpg`.

### ep27 (04/12/2026)
Paco: camiseta roja + símbolo Tesla BLANCO (Vic). Decir siempre que el producto es para Tesla (sin modelo) y que no vale para cualquier coche.
