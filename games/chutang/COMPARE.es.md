# Crónicas del alba de los Tang: original y port

[中文](COMPARE.md) · [Sobre el juego](INTRO.es.md) · [Controles](README.es.md)

Este es un port no oficial, sin relación con el desarrollador ni la distribuidora originales.

## Original y port

| Aspecto | Original | Port | Cambio |
|---|---|---|---|
| Plataformas | Teléfonos Java | Web, Windows, Linux (x64 y ARM64), macOS, Android. Las versiones de Windows, Linux y Android no se han probado en dispositivos reales | Nuevo |
| Modos de imagen | 240×320, vertical | Clásico, panorámico y alta definición. Pantalla completa y escalado | Mejorado |
| Gráficos | Pixel art de baja resolución | En alta definición, un algoritmo amplía a 4× los personajes, los retratos y los mapas. El texto es más nítido | Mejorado |
| Fluidez | Movimiento a ritmo fijo | El héroe y la cámara se mueven con más suavidad | Mejorado |
| Sonido | Música MIDI, sin efectos de sonido | Las mismas melodías con varios bancos de sonidos a elegir. Efectos de sonido nuevos y volúmenes separados | Mejorado |
| Controles | Teclas del teléfono | Teclado, mando y control táctil. También puedes jugar todo el juego solo con el ratón. Puedes cambiar las teclas y mover los botones táctiles | Nuevo |
| Partidas guardadas | 3 ranuras | Además, autoguardado, miniaturas, guardado rápido, exportación e importación | Mejorado |
| Idioma | Chino simplificado | Siete idiomas: chino simplificado, chino tradicional, inglés, japonés, francés, ruso y español. El primer inicio sigue el idioma del sistema. Una IA tradujo y revisó el inglés, japonés, francés, ruso y español, un programa convirtió el chino tradicional, y ningún hablante nativo lo comprobó. Los carteles y banderas de las escenas siguen en chino | Nuevo |
| Ajustes de velocidad y pantalla | Sin aceleración | Velocidad de hasta 4×. Ajustes de tamaño del texto y contraste | Nuevo |
| Pagos y publicidad | Objetos de pago por SMS, un límite de prueba, páginas de publicidad al iniciar | El contenido de pago es gratis. Se han quitado el límite de prueba, las páginas de publicidad y el enlace publicitario. La entrada More Games del menú de título abre ahora la página web del proyecto de portado | Eliminado |
| Dificultad | Revivir y la victoria instantánea cuestan dinero | Los valores base no cambian. Puedes elegir revivir, victoria instantánea, subidas de nivel, oro y un nivel máximo más alto sin pagar | Cambiado |
| Errores originales | Varios errores | Corregidos, ver la lista de abajo | Corregido |
| Contenido nuevo | Ninguno | 12 paquetes de contenido, todos desactivados de forma predeterminada | Nuevo |
| Historia | Historia completa | Historia completa sin ninguna parte de pago. De la versión 0.20.73 no hay registro de una partida completa | Igual |

## Contenido añadido

Esta versión tiene 12 paquetes de contenido. Todos están desactivados de forma predeterminada.

| Paquete de contenido | Qué añade |
|---|---|
| Monstruos de élite (精英怪) | 22 monstruos salvajes más fuertes |
| Monstruos campeones (统领怪) | 22 monstruos salvajes más fuertes que los de élite |
| Bestias raras (异兽) | 8 monstruos nuevos: 烈风狼, 迷雾术士, 毒刀客, 赤焰狐, 金甲卫, 夜行刺客, 雷法师, 狂刀兵 |
| Equipo refinado (精制装备) | 28 armas, piezas de armadura y botas |
| Accesorios refinados (精制饰品) | 8 accesorios |
| Medicinas refinadas (精制药品) | 8 medicinas |
| Reliquias (传说装备) | 11 objetos más fuertes que los mejores del original |
| Píldoras refinadas (精制丹药) | 7 píldoras y píldoras para revivir |
| Amuletos refinados (精制符丸) | 6 píldoras y amuletos que aumentan el ataque o la defensa en combate |
| Habilidades nuevas (新技能) | 6 habilidades de ataque más fuertes |
| Habilidades de apoyo nuevas (新辅助技能) | 6 habilidades de curación más fuertes |
| Habilidades tácticas (战法技能) | 6 habilidades: aumento de ataque y defensa, parálisis y veneno |

Para activar un paquete de contenido:

1. Pulsa F10. También puedes elegir Settings en el menú de título o en el menú de pausa.
2. Abre la categoría de paquetes de contenido y activa el paquete.
3. Empieza una partida nueva.

Antes de usar los paquetes de contenido:

- Los héroes aprenden las 18 habilidades nuevas a partir del nivel 30. El nivel máximo original es 20. Activa antes Level cap en el Mall.
- No puedes activar New skills y New support skills a la vez.
- Si Elite monsters y Fine gear están activados, los monstruos de élite sueltan equipo refinado.
- Si Champion monsters y Relics están activados, los monstruos campeones sueltan reliquias.
- Los paquetes no añaden mapas, misiones ni historia. Las imágenes de los monstruos nuevos son las originales con otros colores.
- Nadie ha probado jugando la dificultad de los paquetes.

## Errores originales corregidos

- Las medicinas y las habilidades de curación no se gastan en un personaje con la salud completa.
- Las habilidades del héroe que aumentan el ataque y la defensa ahora tienen efecto.
- 状态恢复 y 解除异常状态 nunca funcionaban antes. Ahora funcionan.
- Los efectos de 强效利矛 y 坚盾符 ahora coinciden con sus nombres.
- La página de botín muestra la cantidad correcta.
- Los fundidos cubren toda la pantalla. A lo largo de una pared, la cámara se mueve en la dirección correcta.
- Se han corregido dos casos que detenían o rompían un combate.
- Se han corregido algunos erratas en los diálogos.
- El juego vuelve a preguntar antes de reemplazar una partida guardada.
