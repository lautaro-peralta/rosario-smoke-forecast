# Cuaderno de investigación

Lo completa el autor. Por cada respuesta: **qué dice, dónde lo leí (página o sección) y cuánto le creo**.
Preferir el artículo o manual original a la nota de prensa.

## A. El problema (Fase 0)
Lectura: [Binet et al. 2025](https://repositorio.uca.edu.ar/handle/123456789/20819).
1. ¿Qué midieron, dónde y con qué instrumentos?
2. ¿Cómo separan el humo del Delta de la contaminación industrial?
3. ¿Qué viento había en los peores días? ¿Coincide con nuestro modelo conceptual?
4. ¿Qué limitación reconocen, y cuál les faltó reconocer?

## B. METAR (Misión 1)
Lectura: [formato ISD de NOAA](https://www.ncei.noaa.gov/data/global-hourly/doc/isd-format-document.pdf) y un manual METAR.
1. ¿Qué diferencia hay entre `FU`, `HZ` y `BR`?
2. ¿Hay un umbral de visibilidad para informar `FU`? ¿Qué humo quedaría sin registrar?
3. ¿Quién o qué genera el reporte a las 3 de la mañana?
4. `REPORT_TYPE` puede ser `FM-12`, `FM-15` o `FM-16`. ¿Qué es cada uno? ¿Se duplican horas?
5. ¿Qué guardan las columnas `MW1`…`MW3`? ¿Sirven para controlar lo que dice `REM`?
6. El aeropuerto está al oeste de la ciudad. ¿Qué error puede introducir?

## C. Focos satelitales (Misión 2)
1. ¿Qué es un "foco"? ¿Es lo mismo que un incendio?
2. VIIRS o MODIS: resolución, horas de paso y confianza. ¿Cuál elegís y por qué?
3. ¿Qué pasa con un incendio debajo de una nube?
4. ¿Cuál es el `DAY_RANGE` máximo según la documentación oficial?
5. ¿Qué fuentes de calor que no son quemas hay cerca del polígono?

## D. Meteorología (Misión 3)
1. ¿Qué es ERA5: medición, modelo o ambas?
2. ¿Qué es la capa límite y cómo cambia entre las 15 h y las 5 h?
3. Si entrenamos con reanálisis y pronosticamos con pronósticos, ¿qué problema aparece?

## Decisiones
| Fecha | Decisión | Evidencia | Qué me haría cambiar de idea |
|---|---|---|---|
| | ¿`FU` sirve como etiqueta? | | |

## Diario de errores
| Fecha | Qué esperaba | Qué pasó | Qué aprendí |
|---|---|---|---|
| | | | |
