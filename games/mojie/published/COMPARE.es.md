# Crónica del Inframundo: el cuento de la bruja: original y port

[中文](COMPARE.md) · [Sobre el juego](INTRO.es.md) · [Controles](README.es.md)

Este es un port no oficial, sin relación con el desarrollador ni la distribuidora originales.

## Original y port

| Aspecto | Original | Port | Cambio |
|---|---|---|---|
| Plataformas | Teléfonos Java | Web, Windows, Linux (x64 y ARM64), macOS, Android. Las versiones de Windows, Linux y Android no se han probado en dispositivos reales | Nuevo |
| Imagen | Pixel art de 240×320 | La misma que el original de forma predeterminada. Panorámica (ves más mapa) y HD (vista panorámica, gráficos 4×, fuente vectorial) opcionales. Escalado y pantalla completa | Mejorado |
| Fluidez | 12 actualizaciones lógicas por segundo | La misma velocidad de juego. El movimiento suave («Smooth motion») está activado de forma predeterminada y dibuja fotogramas entre dos actualizaciones | Mejorado |
| Sonido | 1 pista de música y 1 sonido de golpe | Los mismos dos. El ordenador genera el sonido, así que suena distinto. Opción de SoundFont para la música. Volumen separado para música y efectos | Cambiado |
| Controles | Teclas del teléfono | Teclado, mando y control táctil. En un ordenador, también puedes jugar solo con el ratón. Cambio de teclas, disposición de los botones táctiles y tocar para caminar | Nuevo |
| Partidas guardadas | La partida guardada original. El guardado instantáneo costaba dinero | Se mantiene la opción original de continuar. Además, 3 ranuras manuales y 1 de autoguardado, con exportación, importación y borrado | Mejorado |
| Idioma | Chino simplificado | Chino simplificado y tradicional, inglés, japonés, francés, ruso y español. El port creó todo salvo el chino simplificado, sin revisión de hablantes nativos | Nuevo |
| Velocidad y ajustes | Sin aceleración | Velocidad de 1× a 4× y un modo lento a media velocidad. Una página de ajustes del port con categorías, una guía de controles y las licencias | Nuevo |
| Pagos | Mensajes de pago con precios | Todo gratis. Sin precios, sin números de teléfono, sin SMS | Eliminado |
| Dificultad | Reglas originales | Las mismas reglas de forma predeterminada. Puedes usar los antiguos objetos y funciones de pago una y otra vez sin pagar. Hay un paquete de contenido opcional de modo difícil | Cambiado |
| Errores originales | En algunas escenas de la historia, los monstruos bloquean el paso y la pantalla se detiene. Una partida guardada en un mapa no se puede cargar | Con «Let stuck cutscenes continue» activado, la escena continúa (desactivado de forma predeterminada). Esa partida se puede cargar | Corregido |
| Contenido nuevo | Ninguno | 4 paquetes de contenido desactivados de forma predeterminada, además de desafíos, un bestiario, logros y un resumen de la historia. Sin niveles ni mapas nuevos | Nuevo |
| Historia | Historia completa | Historia completa. El juego automatizado solo con teclas llegó al final. No hay registro de una partida completa jugada por una persona | Igual |

## Funciones añadidas

Esta versión no añade niveles ni mapas. Añade el contenido y las funciones siguientes. Los activas o los cambias en la página de ajustes del port. Pulsa F10 o usa «Settings» en un menú.

### Paquetes de contenido

Todos están desactivados de forma predeterminada. Un cambio se aplica desde la siguiente partida nueva. Nadie jugó este contenido por completo.

- Equipo y objetos adicionales: 9 piezas de equipo y 4 objetos de curación.
- Habilidades adicionales: 3 habilidades activas bajo el árbol de habilidades.
- Monstruos de élite: algunos monstruos salvajes pasan a ser élites más fuertes, con más recompensa.
- Modo difícil: los monstruos pegan más fuerte y consigues más experiencia y oro. No se puede revivir en el sitio.

### Desafíos y registros

- Revanchas contra jefes, sucesión de jefes y sucesión de jefes de la historia. Se desbloquean después de luchar contra esos jefes.
- Arena Oscura y desafíos por oleadas. Se desbloquean después del final.
- Puedes añadir una restricción: límite de tiempo, sin pociones o sin habilidades. Los desafíos no dan recompensa y no cambian tu partida guardada.
- Un bestiario, logros y un resumen de la historia.

### Funciones


- Imagen: clásica, panorámica y HD. La clásica es la predeterminada. La panorámica y la HD solo muestran más mapa en una ventana ancha.
- Los gráficos HD son los originales ampliados 4 veces. Los contornos son más suaves, sin detalle nuevo.
- Escalado, pantalla completa, movimiento suave, alto contraste y tamaño del texto de las páginas del port.
- 3 ranuras de guardado manual y 1 de autoguardado, con miniaturas. Puedes exportar, importar y borrar partidas.
- En un ordenador, puedes jugar solo con el ratón.
- Velocidad de juego de 1× a 4×. El modo lento es a media velocidad, desactivado de forma predeterminada.
- Ataque automático: toca el botón de ataque para empezar y vuelve a tocarlo para parar. Desactivado de forma predeterminada.
- Límite de fotogramas: el del dispositivo, 60 o 30.
- Cambio de teclas para teclado y mando. Posición, tamaño y opacidad de los botones táctiles.
- Tocar para caminar, repetición de teclas en los menús y varias teclas a la vez. Las tres están desactivadas de forma predeterminada.
- Opción de SoundFont para la música. Volumen separado para música y efectos.
- La versión web se pausa y guarda si la ventana pierde el foco.
- Seis idiomas más. En el primer inicio, el juego usa el idioma del sistema. Puedes cambiarlo en la página de ajustes.
- «More Games» en el menú de título abre la página web de este proyecto de portado.

## Errores del original corregidos

- En algunas escenas de la historia, el original se detiene si un monstruo bloquea el paso. De forma predeterminada, el port hace lo mismo. Activa «Let stuck cutscenes continue». Entonces la escena continúa al cabo de unos 10 segundos. La comprobación de esta publicación no llegó a una escena así.
- En uno de los mapas avanzados, el original no puede cargar una partida guardada allí. Se detiene en la pantalla de carga. El port puede cargarla. La comprobación de esta publicación no llegó a este mapa.
