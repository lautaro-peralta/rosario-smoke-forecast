# Verificación de fuentes de datos (18 dic 2026)

Verificado con búsquedas web y documentación pública. Desde el entorno de Claude no se pudieron
abrir directamente IEM, Open-Meteo, OpenAQ ni rosario.gob.ar (red restringida), así que lo
marcado como **pendiente** se confirma con el primer script de la Fase 1.

## Resumen

| Fuente | Estado | Conclusión |
|---|---|---|
| METAR SAAR (Iowa Environmental Mesonet) | **Pendiente** | IEM tiene un archivo METAR mundial y sin cuenta; no se pudo confirmar que incluya SAAR ni desde cuándo |
| NASA FIRMS | Confirmado | Clave gratuita; 5000 transacciones cada 10 min; ventana de días por consulta limitada |
| Open-Meteo, calidad de aire (CAMS) | Confirmado con matices | Global a 0,4° (~44 km), pronóstico de ~4,5–5 días; **historia solo desde 2022–2023** |
| Open-Meteo, meteorología (ERA5) | Pendiente de detalle | Uso estándar; confirmar `boundary_layer_height` y viento en 850 hPa |
| PM2.5 medido en Rosario | **No existe red continua** | Solo campañas y sensores sueltos; la red municipal está en desarrollo |

## Detalle

### 1. METAR del aeropuerto de Rosario (SAAR)
- IEM mantiene un archivo METAR de larga duración, accesible sin cuenta
  ([METplus: METAR Data](https://metplus.readthedocs.io/en/latest/Verification_Datasets/datasets/metar_isu.html),
  [IEM: lista de datasets](https://mesonet.agron.iastate.edu/info/datasets/metar.html)).
  La cobertura de cada estación varía; no se encontró una página que confirme SAAR.
- SAAR emite METAR horarios activos (ejemplo actual en [metar.cloud](https://metar.cloud/airport/SAAR)).
- **Plan B** si IEM no tiene SAAR o tiene huecos: NOAA NCEI *Integrated Surface Database*
  (ISD / Global Hourly), que incluye estaciones internacionales con código de tiempo presente.
- **Primera tarea de la Fase 1**: descargar 3 días de agosto de 2022 de SAAR desde IEM y contar
  cuántos reportes traen `FU` o `HZ`.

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
- **Historia corta**: según una fuente, desde el 15 dic 2023; otra reporta datos desde agosto de 2022
  ([issue en GitHub](https://github.com/cyanheads/open-meteo-mcp-server/issues/128)).
  Hay que confirmarlo con una consulta real.
- **Consecuencia**: CAMS vía Open-Meteo sirve como baseline solo en 2022/2023 en adelante. Para comparar
  en años anteriores existe la reanálisis **CAMS EAC4** (desde 2003) en el Atmosphere Data Store de
  Copernicus, que requiere cuenta. Se decide en la Fase 4.
- Documentación: [Air Quality API](https://open-meteo.com/en/docs/air-quality-api).

### 4. PM2.5 medido en Rosario
- Un estudio de IFIR (CONICET-UNR) afirma que Rosario **no cuenta con monitoreo continuo** de calidad
  de aire; usaron sensores de bajo costo en 2024 ([SEDICI](https://sedici.unlp.edu.ar/bitstream/handle/10915/193876/Documento_completo.pdf?sequence=1)).
- La red municipal está "en implementación": cuatro prototipos en prueba (informe 2026,
  [rosario.gob.ar](https://www.rosario.gob.ar/inicio/sites/default/files/2026-05/MR_ficha_31_26.pdf)).
- Existe un sensor comunitario en zona sur ([ThingSpeak](https://thingspeak.mathworks.com/channels/566431)).
- No se encontró evidencia de estaciones de Rosario en OpenAQ.
- **Consecuencia**: OpenAQ pasa de "validación" a "opcional". La etiqueta METAR deja de ser una idea
  ingeniosa y pasa a ser **la única verdad de campo larga disponible**.

## Cambios al plan
1. OpenAQ deja de ser una cuenta necesaria en la Fase 0.
2. La Fase 1 arranca con un script de prueba de cobertura de SAAR antes de descargar todo.
3. Las fechas con humo que citan estudios publicados (ver `docs/contexto.md`) se usan para
   **validar las etiquetas METAR** en la Fase 2.
4. Baseline CAMS: Open-Meteo para 2022/2023 en adelante; EAC4 se evalúa en la Fase 4.
