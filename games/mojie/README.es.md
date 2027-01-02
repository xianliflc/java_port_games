# Crónica del Inframundo: el cuento de la bruja

[中文](README.md) · [Presentación y características](INTRO.es.md) · [Original y port](COMPARE.es.md)

Este es un port no oficial. No tiene relación con el desarrollador ni la distribuidora originales. Los derechos sobre el original pertenecen a sus titulares.

El juego tiene chino simplificado, chino tradicional, inglés, japonés, francés, ruso y español. El port creó todo el texto salvo el chino simplificado, y ningún hablante nativo lo comprobó. Los nombres de menú de abajo son los de la versión en inglés.

Versión: 0.1.24

Estado del port: port completo (2026-12-27). La ronda final de pruebas de juego aún no se ha hecho.

## Dónde jugar

Juega en el navegador o descarga la versión para Windows, macOS, Linux o Android.

- Ordenador: usa un teclado, un mando o solo el ratón.
- Teléfono y tableta: usa los botones de la pantalla. No necesitas teclado. Solo lo probamos en una simulación de teléfono en un ordenador.
- El navegador conserva tus partidas. Si borras los datos del navegador, las pierdes.
- En el primer inicio, el juego usa el idioma del navegador. Para cambiarlo, usa «Language» en la página de ajustes.

## Descarga e instalación

Descarga un paquete en la parte superior de la página del juego o en la página de la publicación en GitHub. Esa página también tiene `SHA256SUMS.txt` para comprobar tu descarga.

### Navegador

- Juega en el navegador sin instalar nada. El navegador debe admitir WebGL2.
- `mojie-0.1.24-web.zip` contiene los archivos web. Ponlos en un servidor web estático.
- Solo lo comprobamos en Chrome en un ordenador. No se comprobó en un teléfono real, en Safari ni en Firefox.

### Windows

1. Descarga `mojie-0.1.24-windows.zip` y descomprímelo.
2. Ejecuta `project-2.exe`.
3. El programa no está firmado. Si aparece SmartScreen, haz clic en «More info» y después en «Run anyway».

No lo ejecutamos en un ordenador con Windows antes de esta publicación.

### macOS

1. Descarga `mojie-0.1.24-macos.zip` y descomprímelo.
2. Abre la aplicación.
3. La aplicación no está firmada ni notarizada. Si macOS la bloquea, abre «Ajustes del Sistema», después «Privacidad y seguridad» y haz clic en «Abrir igualmente».

Admite Intel (macOS 10.13 o posterior) y Apple silicon (macOS 11 o posterior). Arrancó en un Mac cuando se compiló. El primer arranque tras una descarga no se probó.

### Linux

Elige el paquete para tu procesador.

1. Para x64 (Intel, AMD), descarga `mojie-0.1.24-linux.zip`. Para ARM64, descarga `mojie-0.1.24-linux_arm64.zip`.
2. Descomprímelo.
3. Ejecuta `./project-2.x86_64`. Para ARM64, ejecuta `./project-2.arm64`.
4. El programa no está firmado. Si no arranca, añade el permiso de ejecución con `chmod +x`.

No lo jugamos en un escritorio Linux antes de esta publicación.

### Android

1. Descarga `mojie-0.1.24-android.apk`.
2. Cuando el sistema lo pida, permite las aplicaciones de orígenes desconocidos.
3. Instálalo.

Necesitas Android 7.0 o posterior. El paquete está firmado con una clave de depuración. Si la clave cambia más adelante, tendrás que quitar antes la versión anterior. Esto también borra las partidas, así que expórtalas antes.

Esta versión no se probó en un dispositivo real. No hay paquete para iOS.

## Controles

| Acción | Teclado | Mando | Táctil |
|---|---|---|---|
| Moverse, mover el cursor | Flechas o W A S D | Cruceta o stick izquierdo | Cruceta |
| Atacar, confirmar | Espacio, Z, J | A | Botón grande |
| Abrir el menú del juego, confirmar | Intro, Intro del teclado numérico | Start | Botón de menú |
| Volver. En un mapa, abrir el menú de pago (gratis en esta versión) | Esc, X, Retroceso | B | Botón de volver |
| Habilidades 1, 3, 7, 9 | Teclas numéricas 1, 3, 7, 9 (también en el teclado numérico) | X, Y, botón superior izquierdo, botón superior derecho | Cuatro botones de habilidad |
| Objeto rápido 1 | Q, * | Presionar el stick izquierdo | Botón * |
| Objeto rápido 2 | E, # | Presionar el stick derecho | Botón # |
| Velocidad (1× a 4×) | Tab | Sin asignación predeterminada | Botón de velocidad |
| Página de ajustes del port | F10 | Gatillo izquierdo | «Settings» en el menú de título o en la pestaña «System» |
| Guardado rápido, página de partidas, carga rápida | F5, F6, F9 | «Saves» en la página de ajustes | «Settings» y después «Saves» |
| Pantalla completa | F11 | «Fullscreen» en «Display» | «Fullscreen» en «Display» |

Ratón (puedes jugar solo con el ratón):
- Mantén el botón izquierdo para caminar hacia el puntero. Haz doble clic para correr.
- Haz clic derecho, o haz clic en tu héroe, para atacar y hablar.
- Haz clic en una ranura de habilidad u objeto para usarla. Haz clic en el icono de abajo a la izquierda para abrir el menú.
- En menús y diálogos, clic izquierdo para elegir, rueda para moverte y clic derecho para volver. Las ranuras y las opciones de «System» necesitan dos clics.
Puedes cambiar las teclas del teclado y los botones del mando en «Key bindings...», en la página de ajustes. En un teléfono, esta opción solo aparece después de usar un teclado o un mando físico.
«How to play», en la página de ajustes, muestra las teclas actuales.
«Touch controls» está en «Auto» de forma predeterminada. Un ordenador sin pantalla táctil no muestra los botones táctiles. Para mostrarlos, ponlo en «On».
Los controles con mando no se probaron con un mando real.

## Imagen

«Display mode», en «Display» en la página de ajustes, tiene tres opciones:

- «Classic»: la imagen de 240×320 del original.
- «Widescreen»: una ventana más ancha muestra más mapa.
- «HD»: la misma vista que la panorámica, con gráficos 4× y una fuente vectorial.

En las escenas de la historia, la panorámica y la HD también muestran solo el tamaño de imagen original, con negro alrededor.

## Accesibilidad

Estos dos ajustes están desactivados de forma predeterminada. Actívalos en la página de ajustes.

- Ataque automático: toca una vez el botón de ataque para atacar sin parar. Cuando el héroe esté quieto, vuelve a tocarlo para parar.
- Modo lento: el juego va a media velocidad.

## Paquetes de contenido y desafíos

- «Content packs», en la página de ajustes, tiene 4 interruptores, todos desactivados de forma predeterminada: equipo y objetos adicionales, habilidades adicionales, monstruos de élite y modo difícil.
- Un cambio se aplica desde la siguiente partida nueva. Una partida cargada usa los paquetes que registró.
- «Challenges and records», en la página de ajustes, tiene las revanchas contra jefes, los desafíos, el bestiario, los logros y el resumen de la historia.
- El modo difícil no permite revivir en el sitio. Guarda a menudo.

## Partidas guardadas

- «Continue», en el menú de título, carga la partida original.
- Antes de usar por primera vez «Quick Save» en la pestaña «System», debes confirmarlo. Es gratis.
- El port también tiene 3 ranuras de guardado manual y 1 de autoguardado. F6 abre la página de partidas. Cada ranura muestra una miniatura, el nombre del mapa, el nivel y el tiempo de juego.
- F5 guarda en la ranura actual. F9 carga la ranura actual.
- Después de cargar, el héroe está en el lugar por donde entraste en el mapa actual.
- El port autoguarda al entrar en un mapa nuevo, a intervalos y cuando la ventana pierde el foco. Puedes desactivar «Autosave» en la página de ajustes.
- En la página de carga, puedes exportar, importar y borrar partidas. Pulsa confirmar una segunda vez para sobrescribir una partida en la página de guardado, para importar en una ranura usada o para borrar una partida.

## Problemas conocidos

- La última prueba de juego completa no está hecha.
- La pregunta sobre el sonido al inicio aparece en chino. Lo vimos en un navegador en japonés.
- Navegador de teléfono: es posible que el teclado del sistema no aparezca al poner nombre al héroe. Puedes mantener el nombre predeterminado. Esto no se probó en un teléfono real.
- No se probaron Safari, iPhone, iPad ni teléfonos reales.
- En el capítulo 31 debes llevar tres objetos de colección, y la bolsa puede quedarse pequeña. Abre «System» en el menú del juego, después «Game Cheats» y luego «Bigger Item Bag» (gratis en esta versión). El juego muestra un aviso cuando queda poco espacio.
- Una salida de la parte final del juego lleva a un mapa del que no puedes salir. El original también lo hace. El port no escribe autoguardado en ese mapa. Carga un autoguardado anterior o una ranura manual.
- En algunas escenas de la historia, la imagen se detiene si un monstruo bloquea el paso. El original también lo hace. Activa «Let stuck cutscenes continue» en la página de ajustes.

## Registro de cambios

### 0.1.24 (2027-01-02)
- Textos de licencia y «Acerca de» reescritos: el código del port es MIT y los recursos originales son de sus titulares.

### 0.1.23 (2026-12-29)
- Se han añadido chino tradicional, japonés, francés, ruso y español. El juego tiene ahora siete idiomas.
- Se ha vuelto a generar la música de fondo.
- Compatibilidad de partidas: no confirmada

### 0.1.22 (2026-12-28)
- La pantalla de título muestra el número de versión arriba a la derecha.
- El arranque ya no muestra el aviso sobre jugar con discreción.
- Los retratos y personajes del modo HD son nuevos.
- En la página de teclas se ven y se cambian los botones del mando. Un mando conectado abre su propia página.
- Se ha revisado el texto en inglés de la interfaz.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.21 (2026-12-27)
- El port está completo. A partir de esta versión, este sitio ofrece descargas para Windows, macOS, Linux y Android.
- Se añaden 4 paquetes de contenido desactivados de forma predeterminada: equipo y objetos adicionales, habilidades adicionales, monstruos de élite y modo difícil.
- Se añaden revanchas contra jefes, sucesión de jefes, sucesión de jefes de la historia, desafíos por oleadas y desafíos con restricciones.
- Se añaden un bestiario, logros y un resumen de la historia.
- En un ordenador, puedes jugar solo con el ratón.
- La pregunta sobre el sonido al inicio ahora indica qué tecla pulsar.
- La página de ajustes ahora tiene categorías. «Settings» en el menú de título y en la pestaña «System» la abre. La esquina de la pantalla ya no tiene botón.
- Con teclado y mando, las dos ranuras de objetos rápidos muestran los nombres de tecla del dispositivo.
- Se ha revisado otra vez el texto en inglés.
- La pantalla de título en inglés muestra ahora el título en inglés: «Netherworld Chronicle: The Witch's Tale».
- Se han corregido problemas con la música que vuelve a empezar tras detenerse, y con su volumen.
- Se ha corregido la escritura al poner nombre al héroe.
- Se ha corregido el cambio de idioma con una página abierta.
- Se ha corregido que el héroe siguiera caminando al soltar el botón del ratón.
- Compatibilidad de partidas: no confirmada

### 0.1.20 (2026-12-26)
- Nueva versión en inglés. En el primer inicio, el juego usa el idioma del sistema. Puedes cambiarlo en la página de ajustes.
- Nueva opción «More Games» en el menú de título. Abre la página web de este proyecto de portado.
- Nuevos ataque automático y modo lento, ambos desactivados de forma predeterminada.
- Nueva opción de límite de fotogramas.
- En la versión web, «Exit» ahora vuelve a cargar la página.
- En los navegadores de teléfono y tableta, los botones de la página de ajustes son más grandes.
- Corregido: en la versión web, los botones táctiles se salían de la pantalla al girar el teléfono o cambiar el tamaño de la ventana.
- Corregido: en la versión web en iPad, no podías abrir la página de ajustes después de desactivar los controles táctiles.
- Corregido: una muesca o la barra de gestos tapaba páginas del port.
- El port no escribe autoguardado en el mapa del que no puedes salir.
- El juego muestra un aviso cuando la bolsa es casi demasiado pequeña para los objetos de colección.
- Este sitio ofrece la versión de navegador a partir de esta versión.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.19 (2026-12-25)
- Corregido: en la versión de Android, una tecla de volumen, de silencio, de reproducción de los auriculares o de retroceso hacía aparecer el botón de ajustes de teclas en la página de ajustes.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.18 (2026-12-25)
- Nuevas imágenes panorámica y HD.
- Novedades: movimiento suave, alto contraste, borrado de partidas, una guía de controles y una página de licencias.
- Nueva opción «Let stuck cutscenes continue», desactivada de forma predeterminada.
- Volumen separado para música y efectos. Opción de SoundFont para la música.
- Solo con un mando, el gatillo izquierdo abre la página de ajustes y puedes pulsar los botones de las páginas.
- Corregido: en la versión web, se perdía una partida si recargabas la página demasiado pronto.
- Corregido: un guardado rápido justo después de cargar podía sobrescribir la partida cargada.
- Corregido: en la versión web a tamaños de teléfono, los botones táctiles estaban en un lugar equivocado.
- Corregido: los colores de algunos mapas grises.
- Las miniaturas de las partidas ya no incluyen el engranaje ni los mensajes.
- Los paquetes ahora contienen los textos completos de las licencias de terceros.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.17 (2026-12-23)
- El juego muestra todos los diálogos y textos, sin recuadros vacíos por caracteres que faltan.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.16 (2026-12-23)
- La velocidad del juego coincide con la del original.
- Las funciones de pago del original son gratis.
- Los guiones de eventos se compararon con el original.

### 0.1.14 a 0.1.15 (2026-12-23)
- Nueva página de partidas: 3 ranuras de guardado, 1 de autoguardado y una miniatura en cada ranura.
- Puedes exportar e importar archivos de guardado.
- El juego conserva una copia de seguridad de cada partida y la comprueba.
- Se han quitado la publicidad y el cobro por SMS del original.
- La versión web se pausa y autoguarda cuando su ventana pierde el foco.

### 0.1.12 a 0.1.13 (2026-12-22)
- Nuevas teclas táctiles, página de ajustes, página de asignación de teclas y página de disposición de las teclas táctiles.
- Nueva velocidad de juego de 1x a 4x.
- La versión web vuelve a reproducir música.

### 0.1.3 a 0.1.9 (2026-12-14 a 2026-12-15)
- El bucle de la música no tiene cortes. El sonido de golpe es más bajo.
- Algunas casillas del mapa ya no se muestran sobre una pantalla negra en una escena.

### 0.1.0 a 0.1.2 (2026-12-14)
- Primeros paquetes. Nuevo icono de la aplicación. La versión web arranca en un navegador.

## Licencias de terceros

Godot (MIT) y las partes de terceros del motor, las fuentes Fusion Pixel 12px y LXGW WenKai (SIL OFL 1.1), la SoundFont GeneralUser GS y bibliotecas de ejecución (Apache 2.0, MIT). El código escrito para el port está bajo la licencia MIT. El contenido original no. Los textos completos están en el juego. Consulta «About and licenses» en la página de ajustes.
