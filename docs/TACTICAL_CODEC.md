# Mother Base — Tactical CODEC

Actualización visual del 30-11-2026, basada en el boceto aprobado.

Esta edición acumulativa incorpora `lit-compact-memory-v4`. Ver
`docs/MEMORIA_V4.md` para el diagnóstico, equivalencia de resultados y nueva
medición de memoria. Sustituye el ZIP Tactical anterior; no instalar el anterior
encima de esta edición.

## Instalación desde GitHub

1. Descargar y descomprimir el ZIP.
2. Desde la raíz de `main`, cargar **el contenido**, conservando las carpetas
   `assets/`, `modules/`, `engines/`, `tests/`, `docs/` y `.streamlit/`.
   Los archivos `app.py`, `modelo_abasto.py` y `mother_base_theme.py` van en raíz.
3. No subir únicamente los Python: `assets/tactical/tactical.css` y
   `assets/tactical/outer_heaven.svg` son necesarios.
4. No crear un segundo `MOTHER_BASE-main` dentro del repositorio. No borrar
   los archivos restantes del proyecto ni modificar Secrets.
5. Hacer commit y, sin planeaciones en curso, reiniciar la app una vez para que
   Streamlit tome también el tema de `.streamlit/config.toml`.
6. Comprobar login, navegación, inputs, CODEC y descargas. Si el navegador
   conserva estilos antiguos, realizar una recarga completa.

El paquete es una actualización sobre la última copia compartida, no un
repositorio completo. Incluye el hotfix de memoria ya entregado para que la
versión de LIT y sus dependencias locales sean coherentes. No publica ni
modifica por sí solo la aplicación de producción.

## Cambios

- Paleta carbón/pino, verde oliva, hueso, salvia, lima y rojo óxido.
- Encabezado Outer Heaven con **SVG vectorial original**, local y estático:
  plataforma offshore, grúa, torre, soportes y curvas topográficas.
- Tipografía sans-serif normal para controles y explicaciones. Títulos pesados
  y etiquetas técnicas monoespaciadas en lugares puntuales.
- Bordes rectos y sombras duras; sin efectos de vidrio ni animaciones.
- Barra superior con perfil real; no inventa un estado de conexión de las bases.
- Navegación nativa entre Base, LIT, MSF y FOXHOUND, lateral en escritorio y en
  flujo normal en pantallas pequeñas. No se superponen enlaces falsos al UI.
- Resumen de CATALOGO, STOCK, SWA y PILOTO; todas las hojas y sus diagnósticos
  permanecen en un desplegable. Los problemas de otras hojas se anuncian afuera.
- Ajustes de controles, uploads, tarjetas y reportes; estados y textos permanecen.
- El tema compartido afecta la portada y los componentes compartidos de otros
  módulos; componentes propios de MSF/FOXHOUND pueden conservar detalles locales.

El boceto es una referencia de diseño, no una captura exacta de Streamlit.
Se conserva el orden operativo de inputs y engines; no se sustituyen los
widgets por imágenes. Los selectores CSS dependen del DOM de Streamlit 1.62.0.

## Lo que no cambia

En esta iteración no se cambia la lógica de `execute_planning`, cálculos SWA,
prioridad CODEC/Chedraui, PILOTO, restricciones, cantidades, fechas, owners,
conciliación Venom, límites de tareas ni formatos de los archivos de salida.

Los objetos de la base no se recargan por construir el resumen de salud: se usa
el resultado de validación que ya existe. El SVG y CSS se leen una sola vez por
proceso con una caché pequeña; no hacen consultas de red ni usan Plotly.
El gráfico no es un modelo 3D, un vídeo ni una animación.

La tipografía Archivo Black del tema anterior conserva su carga web existente;
si no está disponible, se usan fuentes del sistema. No se añaden dependencias
Python ni JavaScript. El SVG está integrado como fondo CSS para no requerir
configurar un servidor adicional de archivos estáticos.

## Validación

```bash
python -m unittest tests.test_tactical_theme -v
python -m compileall -q app.py mother_base_theme.py modules/tactical_theme.py
```

Se comprueba que los assets existen y son pequeños, que el SVG es válido y no
incluye scripts ni imágenes remotas, que el CSS se cachea, que los errores de
fuentes siguen visibles y que la navegación conserva la referencia al último
resultado. La plataforma se rasterizó para inspección visual.

Se compara también el AST de funciones de negocio contra el hotfix previo para
comprobar que sólo cambian los renderizadores de LIT. Se ejecutan regresiones de
memoria y Venom, incluyendo planeación completa con/sin Venom.

Resultado de esta entrega: 8 pruebas nuevas del tema y 24 regresiones de
memoria/Venom aprobadas. La comparación AST identificó cambios sólo en `render`
y `render_database_health` de LIT, más el helper visual nuevo. El núcleo y los
engines son idénticos a la optimización previa. Esto no significa que toda la
suite histórica esté verde: sus fallos preexistentes siguen documentados en el
hotfix de memoria.

**Límite de verificación:** este entorno no dispone del runtime Streamlit ni
de la ruta de navegador de preview soportada. No se certifica aquí un resultado
pixel a pixel ni se ha probado dentro del hosting productivo. Validar una
corrida controlada antes de usar los Bulks para operar.

## Precauciones

- Descargar o guardar la planeación antes de cambiar de módulo. Los widgets de
  carga pueden reinicializarse al dejar de renderizarse en Streamlit.
- Los checkpoints y archivos temporales no sobreviven necesariamente a reinicios.
- Si el repositorio actual tiene cambios posteriores al último ZIP compartido,
  revisar el diff antes de sustituir archivos completos.
- Para volver atrás, revertir el commit de esta actualización, incluyendo los
  archivos de tema/configuración. No es necesario tocar los datos ni Secrets.
