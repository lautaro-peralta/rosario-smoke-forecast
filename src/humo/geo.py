"""Geometría básica sobre la esfera terrestre.

EJERCICIO 0 (Fase 0). Implementá las cuatro funciones reemplazando cada
`raise NotImplementedError`. Las especificaciones están en `tests/test_geo.py`:
cuando `uv run pytest` pase en verde, el ejercicio está terminado.

Pistas generales:
- El módulo `math` trabaja en radianes: `math.radians()` y `math.degrees()`.
- No uses librerías externas; todo sale con `math`.
"""

RADIO_TIERRA_KM = 6371.0


def distancia_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Distancia de gran círculo entre dos puntos, en kilómetros.

    Pista: buscá la "fórmula del haversine".
    """
    raise NotImplementedError


def rumbo_grados(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Rumbo inicial desde el punto 1 hacia el punto 2, en grados [0, 360).

    0 = Norte, 90 = Este, 180 = Sur, 270 = Oeste.
    Pista: `math.atan2` devuelve valores en (-180, 180]; normalizá con `%`.
    """
    raise NotImplementedError


def diferencia_angular(a: float, b: float) -> float:
    """Menor diferencia entre dos ángulos, en grados [0, 180].

    Ejemplo clave: entre 350 y 10 hay 20 grados, no 340.
    """
    raise NotImplementedError


def viento_desde_delta(
    direccion_viento: float, rumbo_al_delta: float, tolerancia: float = 45.0
) -> bool:
    """¿El viento sopla desde el Delta hacia la ciudad?

    Convención meteorológica: `direccion_viento` indica DE DÓNDE viene el viento
    (viento de 90 = viento del Este, que sopla hacia el Oeste).
    Devuelve True si esa dirección está a `tolerancia` grados o menos del rumbo
    que va desde la ciudad hacia el Delta.
    """
    raise NotImplementedError
