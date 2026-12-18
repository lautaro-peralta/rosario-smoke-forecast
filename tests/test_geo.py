"""Especificación del Ejercicio 0. No hace falta modificar este archivo."""

import pytest

from humo.geo import diferencia_angular, distancia_km, rumbo_grados, viento_desde_delta

ROSARIO = (-32.9468, -60.6393)
VICTORIA = (-32.6184, -60.1548)


# --- distancia_km -----------------------------------------------------------
def test_distancia_a_si_mismo_es_cero():
    assert distancia_km(*ROSARIO, *ROSARIO) == pytest.approx(0.0)


def test_distancia_rosario_victoria():
    assert distancia_km(*ROSARIO, *VICTORIA) == pytest.approx(57.8, abs=0.5)


def test_distancia_es_simetrica():
    assert distancia_km(*ROSARIO, *VICTORIA) == pytest.approx(distancia_km(*VICTORIA, *ROSARIO))


def test_un_grado_de_latitud_mide_unos_111_km():
    assert distancia_km(0, 0, 1, 0) == pytest.approx(111.19, abs=0.1)


# --- rumbo_grados -----------------------------------------------------------
@pytest.mark.parametrize(
    ("destino", "esperado"),
    [((1, 0), 0.0), ((0, 1), 90.0), ((-1, 0), 180.0), ((0, -1), 270.0)],
)
def test_rumbos_cardinales(destino, esperado):
    assert rumbo_grados(0, 0, *destino) == pytest.approx(esperado)


def test_victoria_esta_al_noreste_de_rosario():
    assert rumbo_grados(*ROSARIO, *VICTORIA) == pytest.approx(51.4, abs=1.0)


def test_rumbo_siempre_en_rango():
    r = rumbo_grados(*VICTORIA, *ROSARIO)
    assert 0 <= r < 360


# --- diferencia_angular -----------------------------------------------------
@pytest.mark.parametrize(
    ("a", "b", "esperado"),
    [(10, 20, 10), (350, 10, 20), (10, 350, 20), (0, 180, 180), (90, 90, 0), (0, 360, 0)],
)
def test_diferencia_angular(a, b, esperado):
    assert diferencia_angular(a, b) == pytest.approx(esperado)


# --- viento_desde_delta -----------------------------------------------------
def test_viento_del_este_trae_humo_si_el_delta_esta_al_este():
    assert viento_desde_delta(direccion_viento=90, rumbo_al_delta=80) is True


def test_viento_del_oeste_no_trae_humo():
    assert viento_desde_delta(direccion_viento=270, rumbo_al_delta=80) is False


def test_borde_de_tolerancia_incluido():
    assert viento_desde_delta(direccion_viento=125, rumbo_al_delta=80, tolerancia=45) is True


def test_cruce_por_el_norte():
    assert viento_desde_delta(direccion_viento=355, rumbo_al_delta=20, tolerancia=30) is True
