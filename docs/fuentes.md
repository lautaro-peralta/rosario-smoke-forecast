# Verificación de fuentes de datos

Primera versión: 18 dic 2026. Revisada el 23 dic 2026 leyendo los archivos públicos en S3 de NOAA y
Open-Meteo. IEM, FIRMS y la API de Open-Meteo no son accesibles desde el entorno de Claude.

## Resumen

| Fuente | Estado | Conclusión |
|---|---|---|
| METAR de SAAR, NOAA Global Hourly | **Verificado con datos** | Más del 96 % de las horas entre 2018 y 2024; termina el 24 ago 2025 |
| METAR de SAAR, IEM | Pendiente | Necesario para el período posterior a agosto de 2025 |
| NASA FIRMS | Según documentación | Clave gratuita; 5000 transacciones cada 10 min; pocos días por consulta |
| Open-Meteo, calidad de aire (CAMS) | **Verificado en el archivo** | Global a 0,4°; PM2.5 y PM10 desde el 31 jul 2022 |
| Open-Meteo, ERA5 | **Verificado en el archivo** | Hay altura de capa límite y viento a 10 m y 100 m; **no hay 850 hPa** |
| PM2.5 medido en Rosario | Sin red continua | Campañas y sensores sueltos; red municipal en desarrollo |

## Detalle

### 1. METAR del aeropuerto de Rosario (SAAR)
- Estación NOAA `87480099999`. URL: `https://noaa-global-hourly-pds.s3.amazonaws.com/{anio}/87480099999.csv`
- Horas con al menos un reporte de cualquier tipo:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010–2014 | 2015–2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 91 % | 75 % | 59 % | **29 %** | 34 % | 94–97 % | 87–92 % | 99 % | 99,7 % | 99,7 % | 99 % | 99,6 % | 99 % | 96 % |

- 2008 está muy incompleto: no sirve para estudiar ese año con esta fuente.
- `REM` incluye el METAR crudo. Una misma hora puede tener varios reportes de distinto tipo.
- **Sin analizar a propósito**: si esos METAR informan humo. Es la Misión 1 de `docs/fase-1.md`.

### 2. NASA FIRMS
- Límite: 5000 transacciones cada 10 minutos por `MAP_KEY`; las consultas grandes cuentan como
  varias ([NASA, Q&A FIRMS 2025](https://appliedsciences.nasa.gov/sites/default/files/2025-05/Part%203%20FIRMS%202025%20Q&A%20Session.docx.pdf)).
- Endpoint: `/api/area/csv/[MAP_KEY]/[SOURCE]/[AREA]/[DAY_RANGE]/[FECHA]`, área como
  `oeste,sur,este,norte` ([FIRMS API](https://firms.modaps.eosdis.nasa.gov/api/),
  [conector de Microsoft](https://learn.microsoft.com/en-us/connectors/nasafirms)).
- `DAY_RANGE` tiene un máximo bajo (una spec de terceros dice 1–5 días, sin confirmar). Implica
  **descargar la historia en un bucle de ventanas cortas**, o usar la descarga de archivo
  (*archive download*) del sitio de FIRMS para años completos.
- Clave: [FIRMS map_key](https://firms.modaps.eosdis.nasa.gov/api/map_key).

### 3. Open-Meteo, calidad de aire (CAMS)
- Dominio `cams_global`: 0,4°, horario, pronóstico de ~4,5 días, actualizado cada 12 h
  ([open-meteo/open-data](https://github.com/open-meteo/open-data/blob/main/README.md)).
- **Historia**: el archivo público `openmeteo` en S3 tiene PM2.5 (sin bloques faltantes) y PM10 desde el
  31 jul 2022. Cubre el episodio de septiembre de 2022. Falta confirmar que la API sirva todo ese período.
- **Consecuencia**: como baseline sirve desde agosto de 2022. Para años anteriores existe el reanálisis
  **CAMS EAC4** (desde 2003), que requiere cuenta en Copernicus. Se decide en la Fase 4.
- Documentación: [Air Quality API](https://open-meteo.com/en/docs/air-quality-api).

### 4. PM2.5 medido en Rosario
- Un estudio de IFIR (CONICET-UNR) afirma que Rosario **no cuenta con monitoreo continuo** de calidad
  de aire; usaron sensores de bajo costo en 2024 ([SEDICI](https://sedici.unlp.edu.ar/bitstream/handle/10915/193876/Documento_completo.pdf?sequence=1)).
- La red municipal está "en implementación": cuatro prototipos en prueba (informe 2026,
  [rosario.gob.ar](https://www.rosario.gob.ar/inicio/sites/default/files/2026-05/MR_ficha_31_26.pdf)).
- Existe un sensor comunitario en zona sur ([ThingSpeak](https://thingspeak.mathworks.com/channels/566431)).
- No se encontró evidencia de estaciones de Rosario en OpenAQ.
- **Consecuencia**: OpenAQ pasa de "validación" a "opcional". La etiqueta METAR deja de ser una idea
  ingeniosa y pasa a ser **la única verdad de campo larga que encontramos**.

## Cambios al plan
1. OpenAQ deja de ser una cuenta necesaria.
2. NOAA pasa a ser la fuente principal de METAR; IEM queda para lo posterior a agosto de 2025.
3. Se reemplaza el viento a 850 hPa por el de 100 m, disponible en ERA5 vía Open-Meteo.
4. Las fechas con humo de estudios publicados validan las etiquetas METAR en la Fase 2.
5. Se corrigió el polígono del Delta: la primera versión incluía costa santafesina (Arroyo Seco) y
   Villa Constitución, zona industrial que podía aportar focos que no son quemas.
