# Crónicas del alba de los Tang

[中文](README.md) · [Presentación y características](INTRO.es.md) · [Original y port](COMPARE.es.md)

Este es un port no oficial. No tiene relación con el desarrollador ni la distribuidora originales. Los derechos sobre el original pertenecen a sus titulares.

El título original es 初唐风云录. El título en español es el que el juego muestra en su interfaz en español.

Versión: 0.20.75

## Capturas de pantalla

![Pantalla de título](screenshots/en/1-title.png)
![Mapa](screenshots/en/2-map.png)
![Combate](screenshots/en/3-battle.png)
![Menú](screenshots/en/4-menu.png)

## Controles

| Acción | Teclado | Mando | Táctil |
|---|---|---|---|
| Moverse, seleccionar | Flechas, W A S D | Cruceta, stick | Cruceta izquierda |
| Confirmar, hablar | Intro, Espacio, Z | A, Start | OK |
| Atrás | Esc, X, Retroceso | B | Back |
| Menú del juego (en un mapa) | Esc, X, Retroceso | B | Back |
| Menú de pausa (en un mapa) | Intro, Espacio, Z | A, Start | OK |
| Acelerar | Tab | Botón superior derecho | » |
| Ajustes del port | F10 | — | — |
| Guardado rápido, carga rápida | F5, F9 | — | — |
| Lista de partidas | F6 | — | — |
| Modo de imagen, movimiento suave, pantalla completa | F1, F2, F11 | — | — |
| Revivir en combate | 7 | Asígnalo en los ajustes de teclas | Revive |
| Victoria instantánea en combate | 9 | Asígnalo en los ajustes de teclas | El sexto comando |

Puedes cambiar las teclas del teclado y los botones del mando en los ajustes. Los controles de mando y táctiles no se han probado en hardware real.

También puedes abrir los ajustes sin F10. Elige Settings en el menú de título o en el menú de pausa.

Puedes jugar todo el juego solo con el ratón:

- Caminar: mantén el botón izquierdo para caminar hacia el puntero. El héroe se detiene cuando el puntero está sobre él.
- Hablar o abrir el menú de pausa: haz clic en un personaje, haz clic derecho o haz clic en la esquina inferior izquierda.
- Abrir el menú del juego: haz clic en la esquina inferior derecha.
- Menús: haz clic en una fila para mover el cursor y vuelve a hacer clic para confirmar. El clic derecho vuelve atrás. La rueda mueve el cursor.
- En combate, si la resurrección gratuita está disponible, haz clic en un compañero caído para revivirlo.

En el primer inicio, el juego sigue el idioma del sistema. El juego tiene chino simplificado, chino tradicional, inglés, japonés, francés, ruso y español. Los demás idiomas muestran inglés. El idioma que elijas en los ajustes tiene prioridad.

La entrada More Games del menú de título abre la página web de este proyecto de portado.

## Descarga e instalación

Consigue los paquetes en la parte superior de la página web del juego o en la página de la publicación en GitHub. Esa página también tiene `SHA256SUMS.txt` para comprobar un archivo descargado.

### Navegador web

- Juega en el navegador. No instalas nada. El navegador debe admitir WebGL2. El sonido empieza después de tu primer clic.
- Las partidas se quedan solo en este navegador. Si borras los datos del navegador, las pierdes. Otro navegador u otro dispositivo no las tiene.
- Para hacer una copia de una partida, elige Export save file en la página de carga. Para recuperarla, elige Import save file.
- `chutang-0.20.75-web.zip` tiene los archivos de la versión web. Ponlos en un servidor web estático.
- Solo se comprobó en Chrome en un ordenador. No se ha probado en un teléfono real, en Safari ni en Firefox.

### Windows

1. Descarga `chutang-0.20.75-windows.zip` y descomprímelo.
2. Abre `chutang.exe`.
3. El programa no está firmado. Si SmartScreen lo bloquea, haz clic en More info y después en Run anyway.

Esta versión nunca se ejecutó en Windows.

### macOS

1. Descarga `chutang-0.20.75-macos.zip` y descomprímelo.
2. Abre la aplicación.
3. La aplicación no está firmada ni notarizada. Si macOS la bloquea, abre Ajustes del Sistema, después Privacidad y seguridad y elige «Abrir igualmente».

Funciona en Intel (macOS 10.13 o posterior) y en chips de Apple (macOS 11 o posterior). Se arrancó en un Mac cuando se creó el paquete. El primer inicio de una copia descargada no se ha probado.

### Linux

Elige el paquete para tu procesador.

1. Para x64 (Intel, AMD), descarga `chutang-0.20.75-linux.zip`. Para ARM64, descarga `chutang-0.20.75-linux_arm64.zip`.
2. Descomprímelo.
3. Ejecuta `./chutang.x86_64`. Para ARM64, ejecuta `./chutang.arm64`.
4. El programa no está firmado. Si no arranca, usa `chmod +x` para hacer ejecutable el archivo.

Nadie jugó esta versión en un escritorio Linux. La versión ARM64 nunca se ejecutó en un dispositivo ARM real.

### Android

1. Descarga `chutang-0.20.75-android.apk`.
2. Permite las aplicaciones de orígenes desconocidos cuando el sistema lo pida.
3. Instálalo.

Necesita Android 7.0 o posterior. El paquete está firmado con una clave de depuración. Si una versión posterior tiene una clave nueva, antes tendrás que desinstalar la anterior. Eso borra tus partidas, así que expórtalas antes.

Esta versión superó las pruebas automatizadas en un emulador de Android. No se ha probado en un dispositivo real.

## Problemas conocidos

- En la versión web, Import Original Save no puede seleccionar un archivo de tu ordenador. La ventana es más grande que la pantalla. Pulsa «Cancel» para cerrarla.
- En la versión web, la imagen se detiene después de elegir Quit Game. Recarga la página para volver a empezar.

## Registro de cambios

### 0.20.75 (2027-01-02)
- Textos de licencia y «Acerca de» reescritos: el código del port es MIT y los recursos originales son de sus titulares.

### 0.20.73 (2026-12-29)
- El juego añade japonés, francés, ruso, español y chino tradicional: ahora tiene siete idiomas.
- Una IA tradujo y revisó el japonés, francés, ruso y español. Un programa convirtió el chino tradicional. Ningún hablante nativo los comprobó.
- El proyecto de port no ejecutó todas sus comprobaciones esta vez.
- Compatibilidad de las partidas: sin confirmar

### 0.20.72 (2026-12-27)

- Puedes jugar todo el juego solo con el ratón. Puedes hacer clic en las marcas «✓» y «✕» de las páginas de menú. El clic derecho vuelve atrás en las páginas del port.
- Hay una sola entrada de ajustes: la opción de ajustes del menú original abre los ajustes del port. La esquina de la pantalla ya no tiene botón de ajustes.
- La página de ajustes tiene categorías.
- Una partida nueva muestra cómo moverse. La lista de teclas de Help tiene una tecla por línea.
- Los nombres de teclas en pantalla siguen el dispositivo de entrada que usas.
- Se han corregido las barras negras en una ventana de 800×500, los botones sobre la imagen en pantallas con muesca y los caracteres que faltaban en la página de paquetes de contenido.
- Un segundo modelo revisó el texto en inglés. Ningún hablante nativo lo comprobó.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.20.71 (2026-12-26)

- En el primer inicio, el juego sigue el idioma del sistema: chino en un sistema en chino, inglés en todos los demás. El idioma elegido tiene prioridad.
- En el menú de título en chino, la entrada de ajustes de sonido ahora se llama Ajustes.
- La entrada More Games del menú de título abre la página web de este proyecto de portado.
- Hay una nueva versión para Linux ARM64. La versión anterior de Linux es la versión x64.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.20.70 (2026-12-25)

- La página About muestra los textos completos de las licencias de terceros.
- En la versión web, los botones táctiles ya no se meten en la imagen.
- La página de ajustes de teclas ya no es más ancha que la pantalla.
- Un mando puede pulsar los botones de las páginas que añade el port. Esto no se ha probado con un mando real.
- En alta definición, el texto ya no se convierte de vez en cuando en bloques blancos.
- Compatibilidad de las partidas guardadas: sin confirmar

### 0.20.69 (2026-12-19)

- Si pulsas F11 dos veces rápidamente, la ventana ya no se queda en pantalla completa.
- Compatibilidad de las partidas guardadas: sin confirmar

## Licencias de terceros

El paquete usa el motor Godot (MIT) y sus componentes, las fuentes Fusion Pixel y LXGW WenKai (SIL OFL 1.1), el banco de sonidos GeneralUser GS y algunas bibliotecas de ejecución. Los textos completos están en el juego: elige About en el menú de título.
