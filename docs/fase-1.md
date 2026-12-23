# Guía de trabajo: cierre de Fase 0 y Fase 1

Acá hay objetivos, firmas y pistas; **no hay soluciones**. El código, los tests y las conclusiones son
tuyos. Las respuestas de investigación se anotan en [`cuaderno.md`](cuaderno.md).

## Antes de empezar (Fase 0)
- [ ] Ejercicio 0: `src/humo/geo.py` en verde.
- [ ] Obtener la [`MAP_KEY` de FIRMS](https://firms.modaps.eosdis.nasa.gov/api/map_key) y guardarla en `.env`.
- [ ] Cuaderno, bloque A.

## Misión 1. ¿El aeropuerto registra el humo? (decide el proyecto)
**Investigá primero** (cuaderno, bloque B). **Después programá** `src/humo/metar.py`.

Datos: un CSV por año en `https://noaa-global-hourly-pds.s3.amazonaws.com/{anio}/87480099999.csv`.
La columna `REM` trae el METAR crudo y `DATE` está en UTC.

Preparación: `uv add httpx pandas`

| Función | Qué hace |
|---|---|
| `descargar_anio(anio: int, destino: Path) -> Path` | Guarda el CSV; si ya existe, no lo vuelve a bajar |
| `extraer_metar(rem: str) -> str \| None` | Separa el METAR del prefijo; `None` si no hay |
| `tiene_humo(metar: str) -> bool` | ¿El reporte informa humo? |
| `contar_humo_por_dia(ruta: Path) -> dict[date, int]` | Cantidad de reportes con humo por día |

Casos para tus tests (METAR inventados):

| METAR | `tiene_humo` |
|---|---|
| `METAR SAAR 060000Z 09005KT 2000 FU NSC 15/08 Q1015=` | `True` |
| `METAR SAAR 060000Z 27010KT 9999 FEW030 20/10 Q1012=` | `False` |

Agregá al menos tres casos tramposos propios. Pregunta guía: ¿alcanza con `"FU" in metar`?

- [ ] Correr 2022 completo y mirar **a mano** los reportes del 6 al 17 de septiembre.
- [ ] Comparar con 2019. ¿La diferencia tiene sentido?
- [ ] Decidir y justificar en el cuaderno: ¿sirve como etiqueta? Sí / no / con condiciones.

**No sigas a la Misión 2 sin esa decisión.**

## Misión 2. Focos de calor: `src/humo/firms.py`
Investigación: cuaderno, bloque C.

| Función | Qué hace |
|---|---|
| `ventanas(inicio: date, fin: date, dias: int) -> list[tuple[date, int]]` | Parte un período en consultas cortas |
| `descargar_focos(inicio: date, dias: int, clave: str) -> str` | Una consulta a la API; devuelve CSV |
| `descargar_periodo(inicio: date, fin: date, destino: Path) -> None` | Recorre las ventanas y guarda en `data/raw/` |

Pistas: probá `ventanas` sin red (¿qué pasa si el período no es múltiplo de `dias`?). La clave se lee del
entorno, nunca va en el código. Pasá `--env-file .env` a `uv run`.

## Misión 3. Meteorología: `src/humo/meteo.py`
Investigación: cuaderno, bloque D.

| Función | Qué hace |
|---|---|
| `descargar_meteo(lat: float, lon: float, inicio: date, fin: date) -> dict` | JSON horario de Open-Meteo |
| `a_tabla(respuesta: dict) -> pd.DataFrame` | Una fila por hora, índice temporal en UTC |

Variables: viento a 10 m y 100 m, `boundary_layer_height`, humedad, precipitación.

## Misión 4. Un solo comando: `src/humo/ingesta.py`
`uv run python -m humo.ingesta --desde 2019-01-01 --hasta 2026-12-31` descarga todo y se puede repetir
sin duplicar ni volver a bajar lo que ya está.

## Listo cuando
- [ ] CI en verde, con tests propios que no dependen de internet.
- [ ] Decisión sobre la etiqueta escrita y justificada.
- [ ] Podés explicar cada línea. Si no, esa línea todavía no está terminada.
