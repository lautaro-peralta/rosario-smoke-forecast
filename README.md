# rosario-smoke-forecast

Pronóstico probabilístico de humo de quemas del Delta del Paraná en Rosario (Argentina).

- [PLAN.md](PLAN.md): objetivos y cronograma.
- [docs/fase-1.md](docs/fase-1.md): **qué hacer ahora**.
- [docs/cuaderno.md](docs/cuaderno.md): investigación y decisiones.
- [docs/fuentes.md](docs/fuentes.md) y [docs/contexto.md](docs/contexto.md): datos y bibliografía.

## Puesta en marcha

Requisito: [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
uv sync               # crea .venv con Python 3.13 e instala dependencias
uv run pytest         # corre los tests
uv run ruff check .   # linter
uv run ruff format .  # formateador
```

Copiar `.env.example` a `.env` y completar las claves de API (nunca commitear `.env`).

## Estructura

```
src/humo/        código del paquete
tests/           tests (pytest)
data/static/     datos fijos versionados (coordenadas, polígono del Delta)
data/raw/        descargas crudas (no versionado)
data/processed/  datos limpios (no versionado)
notebooks/       exploración
```
