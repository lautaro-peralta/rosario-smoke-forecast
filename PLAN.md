# Plan del proyecto: pronóstico de humo del Delta del Paraná en Rosario

> Documento vivo. Se actualiza al cierre de cada fase.
> Inicio: 18 dic 2026 · Objetivo operativo: **antes del pico de quemas de 2027 (julio–septiembre)**.

## 1. Pregunta que responde el sistema

> *"¿Habrá humo de quemas del Delta en Rosario en las próximas 24/48 h, y con qué probabilidad?"*

Se formula como **clasificación probabilística** (evento sí/no por franja horaria), no como regresión de PM2.5: los datos de calidad de aire en Rosario son escasos y la verdad de campo más robusta y larga que existe es categórica.

### Modelo conceptual (lo que el código debe capturar)

```
humo en Rosario ≈ fuente activa  ×  transporte hacia la ciudad  ×  poca dispersión
                  (focos + FRP     (viento del sector E/NE/SE,    (capa límite baja,
                   en el Delta)     trayectoria que cruza el río)   inversión nocturna)
```

- **Fuente**: focos de calor y su potencia radiativa (FRP) en un polígono del Delta frente a Rosario/Victoria.
- **Transporte**: dirección y velocidad del viento a 10 m y 100 m; el Delta está al este, así que el sector E es el crítico.
- **Dispersión**: altura de la capa límite planetaria (PBL), humedad, hora del día.
- **Condición de fondo**: nivel del río Paraná (bajante ⇒ más superficie combustible).

## 2. Fuentes de datos

| Dato | Fuente | Acceso | Rol |
|---|---|---|---|
| Focos de calor + FRP | NASA FIRMS (VIIRS S-NPP/NOAA-20/21, MODIS) | API REST, `MAP_KEY` gratuita | Variable de fuente |
| Meteorología histórica y pronóstico | Open-Meteo (archivo ERA5 + modelos de pronóstico) | API REST, sin clave | Transporte y dispersión |
| Calidad de aire modelada (PM2.5, PM10) | Open-Meteo Air Quality (CAMS global, 0,4°) | API REST, sin clave; historia desde agosto de 2022 | **Baseline a superar** (años previos: reanálisis CAMS EAC4, a evaluar) |
| Etiqueta "hubo humo" | METAR del aeropuerto de Rosario (SAAR): código `FU` (humo), `HZ`, visibilidad | NOAA Global Hourly (**cobertura verificada** hasta ago 2025); IEM para lo posterior, pendiente | Verdad de campo |
| PM2.5 medido | Rosario **no tiene red continua**; sensores sueltos y red municipal en desarrollo | Variable | Opcional |
| Fechas con humo publicadas | Estudios 2020–2022 (ver `docs/contexto.md`) | Papers | Validar las etiquetas METAR |
| Nivel del río | INA / Prefectura (altura en puerto Rosario) | Descarga / scraping | Variable de fondo |
| Aerosoles satelitales (opcional) | Sentinel-5P (índice de aerosoles), GOES-16 | Copernicus / NOAA | Etiquetado complementario |

La idea original del proyecto es **usar METAR `FU` como etiqueta**: es un registro horario, oficial y de décadas, que nadie diseñó para esto pero sirve perfectamente. Como Rosario no tiene monitoreo continuo de PM2.5, además es la única verdad de campo larga disponible. Detalle de la verificación en `docs/fuentes.md`.

## 3. Herramientas

### Entorno
- **Python 3.13** (estable y con soporte amplio de librerías científicas).
- **uv** para gestionar Python, entorno virtual y dependencias (`pyproject.toml` + `uv.lock`).
- **VS Code** + extensiones *Python* y *Jupyter*.
- **git + GitHub** (ramas por fase, PRs para revisión de código).
- **ruff** (linter + formateador) y **pytest** (tests).

### Librerías, incorporadas de forma progresiva
| Fase | Librería | Para qué |
|---|---|---|
| 1 | `httpx` (o `requests`), `pandas` | Descargar y tabular datos |
| 2 | `matplotlib`, `geopandas`, `shapely`, `folium` | Gráficos y mapas |
| 3 | `numpy` | Geometría de viento y trayectorias |
| 4 | `scikit-learn` | Modelos y validación |
| 5 | GitHub Actions | Ejecución diaria automática |

Regla: **no se agrega una librería hasta que la fase la necesite**.

### Cuentas a crear
- NASA Earthdata + FIRMS `MAP_KEY`.
- (Opcional) OpenAQ, solo si aparecen sensores de Rosario.
- (Opcional) Copernicus Climate Data Store.

## 4. Cronograma

Supuesto: **~6–8 h semanales**. Se ajusta tras la Fase 1 según el ritmo real.

| Fase | Fechas | Objetivo técnico | Python que se aprende | Entregable |
|---|---|---|---|---|
| 0 · Setup | 18 dic – 4 ene | Entorno, repo, cuentas, lectura de contexto | Sintaxis, tipos, funciones, módulos, `uv` | Script "hola Delta" que lee coordenadas y calcula distancias |
| 1 · Ingesta | 5 ene – 1 feb | Primero: ¿SAAR registra `FU` en días con humo conocido? Después: descargar FIRMS, Open-Meteo y METAR 2019–2026 | HTTP, JSON, `pathlib`, manejo de errores, `pandas` básico | `data/raw/` reproducible con un comando |
| 2 · Exploración y etiquetas | 2 feb – 1 mar | Definir "evento de humo"; mapas de focos; rosa de vientos en días con humo | `groupby`, fechas y zonas horarias, `matplotlib`, `geopandas` | Notebook de EDA + dataset etiquetado |
| 3 · Baseline físico | 2 mar – 5 abr | Regla: focos activos ∧ viento del sector Delta ∧ PBL baja; luego trayectorias simples | `numpy`, vectorización, tests con `pytest` | Baseline con métricas |
| 4 · Modelo estadístico | 6 abr – 10 may | Regresión logística → gradient boosting; validación temporal; comparar contra CAMS | `scikit-learn`, pipelines, métricas (Brier, AUC-PR) | Modelo que supera a baseline y a CAMS (o informe de por qué no) |
| 5 · Operación | 11 may – 14 jun | Pipeline diario: pronóstico + focos del día → probabilidad | CLI, configuración, CI/CD | Corrida diaria automática + salida pública (web estática o bot) |
| 6 · Temporada en vivo | 15 jun – 30 sep | Verificación en tiempo real y ajuste | Logging, monitoreo | Informe de desempeño 2027 |

**Hito crítico: 14 de junio de 2027.** Si el sistema no corre antes de julio, se pierde la temporada para validarlo en vivo.

## 5. Métricas de éxito

- **Brier score** y **curva de confiabilidad** (las probabilidades deben significar lo que dicen).
- **Precisión/recall** del evento, priorizando no perder episodios fuertes.
- **Skill** contra dos referencias: persistencia ("mañana igual que hoy") y CAMS.
- Validación **estrictamente temporal** (entrenar en años previos, evaluar en el siguiente). Mezclar fechas al azar filtra información y produce métricas infladas.

## 6. Reparto de trabajo

| Lo escribe el autor | Lo hace Claude |
|---|---|
| Toda la lógica en Python: descarga, limpieza, features, modelos | Andamiaje: `pyproject.toml`, `.gitignore`, config de ruff/pytest, workflows de CI |
| Tests de sus funciones | Datos estáticos repetitivos (polígono GeoJSON del Delta, catálogos de estaciones) |
| Decisiones de modelado e **investigación**: leer papers y manuales, revisar casos a mano (`docs/cuaderno.md`) | Revisión de código, explicación de errores, propuesta de ejercicios con pistas |
| | Guías por fase, documentación, verificación técnica de fuentes y actualización de este plan |

Dinámica por tarea: **Claude propone el objetivo y la firma de la función → el autor implementa → Claude revisa** (sin reescribir salvo pedido explícito). La guía vigente es `docs/fase-1.md`.

## 7. Recursos de aprendizaje

- *The Python Tutorial* (docs.python.org) — capítulos 3 a 9 en la Fase 0.
- *Python for Data Analysis*, 3.ª ed., Wes McKinney (gratis en línea) — pandas, Fases 1–2.
- *Earth Data Science* (Earth Lab, CU Boulder) — datos geoespaciales y APIs.
- *Project Pythia* — `xarray` y datos atmosféricos (si se usan grillas en la Fase 3).
- Guía de usuario de *scikit-learn*, en especial *Cross-validation* y *Probability calibration* — Fase 4.
- Documentación de FIRMS (diferencias MODIS vs VIIRS, confianza de detección, FRP).

## 8. Riesgos

| Riesgo | Mitigación |
|---|---|
| METAR de SAAR con huecos o `FU` subreportado | Cruzar con CAMS, visibilidad y AOD satelital |
| Pocos eventos positivos (clases desbalanceadas) | Métricas adecuadas (AUC-PR, Brier), no *accuracy* |
| Focos en el Delta que no son quemas de pastizal | Filtrar por polígono y confianza; revisar casos a mano |
| Ritmo de aprendizaje menor al previsto | Fase 3 (trayectorias) es recortable; el baseline por reglas alcanza |
| Una API cambia o cae | Cachear todo lo crudo en `data/raw/` con fecha de descarga |
