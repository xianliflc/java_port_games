# El martillo del dios de la guerra: las tinieblas renacen

[中文](README.md) · [Presentación y características](INTRO.es.md) · [Original y port](COMPARE.es.md)

Este es un port no oficial. No tiene relación con el desarrollador ni la distribuidora originales. Los derechos sobre el original pertenecen a sus titulares.

El juego tiene chino simplificado, chino tradicional, inglés, japonés, francés, ruso y español. El port creó todo el texto salvo el chino simplificado, y ningún hablante nativo lo comprobó.

Versión: 0.4.3

Estado del port: port completo (2027-01-02). La prueba final de juego y la revisión del port no están terminadas.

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
- `zhanshen-0.4.3-web.zip` contiene los archivos web. Ponlos en un servidor web estático.
- Solo lo comprobamos en Chrome en un ordenador. No se comprobó en un teléfono real, en Safari ni en Firefox.

### Windows

1. Descarga `zhanshen-0.4.3-windows.zip` y descomprímelo.
2. Ejecuta `zhanshen.exe`.
3. El programa no está firmado. Si aparece SmartScreen, haz clic en «More info» y después en «Run anyway».

No lo ejecutamos en un ordenador con Windows antes de esta publicación.

### macOS

1. Descarga `zhanshen-0.4.3-macos.zip` y descomprímelo.
2. Abre la aplicación.
3. La aplicación no está firmada ni notarizada. Si macOS la bloquea, abre «Ajustes del Sistema», después «Privacidad y seguridad» y haz clic en «Abrir igualmente».

Admite Intel (macOS 10.13 o posterior) y Apple silicon (macOS 11 o posterior). Arrancó en un Mac cuando se compiló. El primer arranque tras una descarga no se probó.

### Linux

Elige el paquete para tu procesador.

1. Para x64 (Intel, AMD), descarga `zhanshen-0.4.3-linux.zip`. Para ARM64, descarga `zhanshen-0.4.3-linux_arm64.zip`.
2. Descomprímelo.
3. Ejecuta `./zhanshen.x86_64`. Para ARM64, ejecuta `./zhanshen.arm64`.
4. El programa no está firmado. Si no arranca, añade el permiso de ejecución con `chmod +x`.

No lo jugamos en un escritorio Linux antes de esta publicación.

### Android

1. Descarga `zhanshen-0.4.3-android.apk`.
2. Cuando el sistema lo pida, permite las aplicaciones de orígenes desconocidos.
3. Instálalo.

Necesitas Android 7.0 o posterior. El paquete está firmado con una clave de depuración. Si la clave cambia más adelante, tendrás que quitar antes la versión anterior. Esto también borra las partidas, así que expórtalas antes.

Esta versión no se probó en un dispositivo real. No hay paquete para iOS.

## Controles

| Acción | Teclado | Mando | Táctil |
|---|---|---|---|
| Moverse | Flechas, W A S D, 2 4 6 8 | Cruceta, stick izquierdo | Cruceta |
| Atacar, hablar, confirmar | Espacio, Z, J, Intro, 5 | A (botón inferior) | «攻击» (atacar) |
| Abrir el menú del juego | M | Start | «菜单» (menú) |
| Volver, abrir o cerrar el menú, saltar un diálogo | Esc, X, Retroceso | B | «返回» (volver) |
| Cambiar de arma | L, 1 | X (botón izquierdo) | «武器» (arma) |
| Usar habilidad | K, 3 | Y (botón superior) | «技能» (habilidad) |
| Objeto rápido 7 | 7 | Botón superior izquierdo | «7» |
| Objeto rápido * | Q, * | Botón superior derecho | «*» |
| Objeto rápido 0 | 0 | Botón del stick izquierdo | «0» |
| Objeto rápido 9 | 9 | Botón del stick derecho | «9» |
| Objeto rápido # | E, # | Back / Select | «#» |
| Velocidad del juego (1× a 4×) | Tab | Gatillo derecho | Botón de avance rápido |
| Página de ajustes del port | F10 | Gatillo izquierdo | «游戏设置» en el menú |
| Ajustes de teclas | F2 | Desde la página de ajustes | Desde la página de ajustes |
| Lista de partidas | F6 | Desde la página de ajustes | Desde la página de ajustes |
| Guardado rápido | F5 | Ninguno | Ninguno |
| Carga rápida (pulsar dos veces) | F9 | Ninguno | Ninguno |
| Pantalla completa | F11 | Ninguno | Ninguno |

- En el menú del juego, pulsa izquierda o derecha para cambiar de página: estado, bolsa, mejora de equipo, misión, sistema.
- Al empezar, el juego pregunta si quieres música. La tecla de confirmar significa sí. La tecla de volver significa no. En una pantalla táctil, «攻击» significa sí y «返回» significa no.
- En las pantallas de logotipo, historia y pausa, pulsa cualquier tecla para continuar.
- «更多游戏» (más juegos), en el menú de título, muestra la dirección del sitio web de este proyecto de portado. Pulsa confirmar para abrirlo.
- Puedes cambiar las teclas, los botones del mando y los dos gatillos en la página de ajustes de teclas. La tabla muestra los valores predeterminados.
- Ratón: mantén el botón izquierdo para caminar hacia el puntero. Un clic derecho, o un clic en el héroe, ataca y habla. En un menú, un clic mueve el cursor y otro confirma. El clic derecho vuelve atrás. Pulsa la barra inferior para cambiar de arma, usar objetos y habilidades o abrir el menú. En la pregunta sobre la música, la esquina inferior izquierda es sí y la derecha es no.

## Página de ajustes del port

Pulsa F10, o elige «游戏设置» (ajustes del juego) en el menú de título o en la página de sistema del menú del juego. La primera página muestra los grupos: pantalla, sonido, controles, juego, partidas, y acerca de y licencias.

| Elemento | Contenido |
|---|---|
| Tamaño del texto | Texto de las páginas del port: estándar, grande, muy grande |
| Controles táctiles | Automático, activado, desactivado. Cuando están activados, la página de ajustes tiene además una entrada para las teclas virtuales: tamaño, opacidad, modo para zurdos y vibración |
| Velocidad del juego | 1× a 4× |
| Repetición de teclas en los menús | Desactivada de forma predeterminada |
| Correcciones del bloqueo en un cambio de mapa y de las salidas cerradas avanzado el juego | Activadas de forma predeterminada |
| Autoguardado al cambiar de mapa, autoguardado periódico | Desactivados de forma predeterminada |
| Alto contraste | Desactivado de forma predeterminada |
| Tocar para caminar | Desactivado de forma predeterminada. Cuando está activado, pulsa una dirección una vez y el héroe sigue caminando |
| Varias teclas a la vez | Activado de forma predeterminada |
| Ataque automático | Desactivado de forma predeterminada. Cuando está activado, pulsa confirmar una vez para atacar una y otra vez, y vuelve a pulsarlo para parar |
| Sonido | Silencio, volumen de la música |
| Pantalla | Escalado, pantalla completa, vista panorámica, texto nítido, texturas de alta definición |
| Partidas guardadas | Cargar y guardar. Puedes importar una partida del original. Puedes exportar e importar el archivo de guardado de este juego |
| Ajustes de teclas | Teclado y mando |
| Acerca de y licencias | Versión, desarrollador original y textos de las licencias |

La dificultad, el modo desafío y los registros están en la categoría del juego. El idioma se cambia en la primera página de ajustes.

## Partidas guardadas

- El punto de guardado del original sigue funcionando. Ve a la estatua de la primera aldea y pulsa la tecla de ataque. El juego guarda en la ranura 1 y reemplaza el progreso anterior que haya allí sin preguntar.
- El port te permite guardar en cualquier momento: pulsa F6 y elige una ranura. Para reemplazar una partida, pulsa una segunda vez para confirmar. Usa la ranura 2 o 3 para los guardados manuales.
- No puedes guardar en el prólogo, antes de algunos eventos de la historia ni mientras hay un jefe contra el que luchar. La página de guardado muestra el motivo.
- Para cargar, pulsa F6 en la pantalla de título y elige una ranura. Durante el juego, pulsa F6 y después elige «转到读取» (ir a cargar).
- Para importar una partida del original, elige «导入原版存档» (importar partida original) en la página de guardado. Elige una ranura. Después selecciona los tres archivos de registro a la vez. Sus nombres empiezan por cat2, HeroBag y fast.
- Guardado rápido: pulsa F5. Para cargarlo, pulsa F9 dos veces. En el navegador, F5 solo se probó en un Chrome sin interfaz. Si F5 recarga la página, guarda con F6.
- La versión de navegador conserva las partidas en este navegador. Si borras los datos del navegador, las pierdes.
- Para trasladar o copiar una partida, elige «导出存档文件» (exportar archivo de guardado) en la página de carga. El navegador descarga un archivo. En el otro sitio, elige «导入存档文件» (importar archivo de guardado).

## Problemas conocidos

- **La salida este de la aldea de Ross.** Ocurre antes de completar la misión. Si atacas hacia la salida y después sigues caminando, el héroe puede salirse del mapa. No puede volver andando. Carga una partida para volver.
- Los mandos, las pantallas táctiles y los navegadores de teléfono no se han probado en dispositivos reales.
- Nadie ha escuchado el sonido.

## Registro de cambios

### 0.4.3 (2027-01-02)
- Corregido: un recuadro translúcido sobre la parte superior del título y del menú con gráficos HD.
- Corregido: el texto de copyright deformado en la imagen del título con gráficos HD.
- Textos de licencia y «Acerca de» reescritos: el código del port es MIT y los recursos originales son de sus titulares.

### 0.4.2 (2027-01-02)
- Los gráficos HD usan un nuevo escalado. 9 ilustraciones y 13 retratos se rehicieron con IA.
- Nueva pantalla de inicio y política de privacidad en «Acerca de».
- Corregido: español y ruso con texto grande, y texto que no se oscurecía en los fundidos.
- Corregido: el icono de nivel que saltaba, y botones en pantalla sin respuesta o atascados.
- Nuevas descargas para Windows, macOS, Linux y Android.

### 0.4.0 (2027-01-01)
- El texto del juego también está en chino tradicional, inglés, japonés, francés, español y ruso. Se cambia en los ajustes.
- Dos niveles de dificultad más, Difícil y Extremo. El nivel original es el predeterminado.
- Modo desafío: revanchas de jefes, rondas seguidas, oleadas y límites.
- Páginas de bestiario, logros e historia.

### 0.3.0 (2026-12-29)
- En un ordenador puedes jugar solo con el ratón.
- Los nombres de las teclas en los mensajes siguen al teclado, al mando o a la pantalla táctil. La pregunta sobre la música indica qué tecla pulsar.
- Los ajustes se agrupan por categorías, con una página nueva de «acerca de y licencias».
- Los ajustes se abren desde «游戏设置» en el menú. El icono de la esquina de la imagen ya no está.
- Nuevo icono de la aplicación.
- Corregido: problemas al cargar, al arrastrar con dos dedos y con las teclas predeterminadas.
- Partidas compatibles: sin confirmar

### 0.2.1 (2026-12-26)
- En la página de carga, puedes exportar una partida a un archivo e importarla.
- F5 guarda rápidamente. F9 carga rápidamente, con dos pulsaciones.
- Nuevo ajuste: varias teclas a la vez. Activado de forma predeterminada.
- Nuevo ajuste: ataque automático. Desactivado de forma predeterminada.
- El texto grande y muy grande es más claro.
- Si falla un autoguardado, el juego muestra un mensaje.
- Corregido: si la ventana perdía el foco con la página de guardado abierta, un guardado podía fallar.
- Corregido: una partida guardada en la página de pausa mostraba la página de pausa como miniatura.
- Corregido: con tocar para caminar activado, el héroe seguía caminando después de soltar una tecla.
- Corregido: el stick del mando movía la selección mientras la página de ajustes de teclas esperaba una tecla.
- Corregido: en navegadores de teléfono y iPad, la imagen podía salirse de la pantalla, y los botones podían taparla o ser pequeños.
- En el navegador, «退出游戏» (salir) recarga la página. La última imagen no se queda.
- La versión de navegador ya no muestra un interruptor de lector de pantalla que no tenía efecto.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.2.0 (2026-12-26)
- «Más juegos» vuelve a estar en el menú de título. Abre el sitio web de este proyecto de portado.
- Cuando el almacenamiento está lleno, las partidas y los ajustes que tienes se quedan como están.
- Los botones son más grandes en la versión web en teléfonos.
- En algunas pantallas de teléfono, las flechas no llegaban al botón «predeterminado» de la página de ajustes de teclas. Está corregido.
- Nuevo paquete para Linux ARM64.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.14 (2026-12-25)
- Nuevos ajustes: alto contraste, tocar para caminar y lector de pantalla. Desactivados de forma predeterminada.
- Nuevo ajuste: corrección de las salidas cerradas avanzado el juego. Activado de forma predeterminada.
- Puedes cambiar los dos gatillos del mando.
- Web: ya no se pierde una partida al recargar o cerrar la página inmediatamente.
- Ya no puedes guardar mientras hay un jefe contra el que luchar. Así una carga no puede saltarse al jefe.
- Una carga ya no reemplaza el autoguardado inmediatamente. La página de ajustes se cierra después de cargar.
- En la página de ajustes de teclas, el botón «predeterminado» de una acción ya no quita la última tecla de otra acción.
- Táctil: los botones responden con más fiabilidad, también en una página recién abierta.
- En un navegador de teléfono y en un iPad, puedes volver a la página de ajustes después de desactivar los controles táctiles.
- En el modo para zurdos, las teclas numéricas de objetos mantienen su orden.
- El icono del engranaje ya no tapa la imagen del juego.
- Las teclas actúan sobre el texto de los diálogos igual que en el original.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.13 (2026-12-25)
- Nuevo ajuste: texturas de alta definición. Desactivado de forma predeterminada.
- Se ha corregido la posición de las teclas táctiles en la versión web.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.1.12 (2026-12-24)
- Nuevas vista panorámica y texto nítido.

### 0.1.11 (2026-12-24)
- Cualquier tecla cierra la página de pausa, la animación del logotipo y las páginas de la historia.
- La versión web se pausa cuando su ventana pierde el foco.

### 0.1.8 a 0.1.10 (2026-12-24)
- Las páginas de menú caben en la pantalla y funcionan con un mando.
- La sacudida de pantalla ahora coincide con la del original.
- La página de guardado muestra por qué no puedes guardar.
- La tecla que reanuda el juego ya no actúa además dentro del juego.

### 0.1.6 a 0.1.7 (2026-12-23 a 2026-12-24)
- La música se ha vuelto a generar con un banco de sonidos (SoundFont). Puedes silenciarla y ajustar su volumen. El juego no tiene efectos de sonido.
- El combate, los diálogos, la tienda y las pantallas superaron las comprobaciones del port.
- Puedes cambiar las teclas de teclado, mando y control táctil.
- Puedes importar una partida del juego original.
- Se ha corregido el orden de las ventanas emergentes de la tienda.

### 0.1.5 (2026-12-22)
- Una prueba automática jugó desde el título hasta el final.
- Se han corregido las diferencias entre la imagen y el original.
- Los paquetes incluyen el texto completo de las licencias de terceros.

### 0.1.0 a 0.1.4 (2026-12-21)
- Primeros paquetes. Primero llegó la versión web y después las demás plataformas y el icono de la aplicación.

## Licencias de terceros

Godot (MIT), las fuentes Fusion Pixel y LXGW WenKai (SIL Open Font License 1.1) y música generada con el banco de sonidos GeneralUser GS. Los archivos del juego incluyen los textos completos de las licencias.
