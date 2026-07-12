"""Tests para la clase Estudiante."""
import pytest
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.estudiante import Estudiante


def test_crear_estudiante():
    e = Estudiante(1, "Ana López", "ana@yavirac.edu.ec", "Desarrollo de Software")
    assert e.id == 1
    assert e.nombre == "Ana López"

def test_email_invalido():
    with pytest.raises(ValueError):
        Estudiante(1, "Ana", "emailinvalido", "Sistemas")

def test_agregar_nota_valida():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    e.agregar_nota(8.5)
    assert e.calcular_promedio() == 8.5

def test_nota_fuera_de_rango():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    with pytest.raises(ValueError):
        e.agregar_nota(11.0)

def test_calcular_promedio_sin_notas():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    assert e.calcular_promedio() == 0.0

def test_esta_aprobado():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    e.agregar_nota(8.0)
    e.agregar_nota(9.0)
    assert e.esta_aprobado() is True

def test_esta_reprobado():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    e.agregar_nota(5.0)
    e.agregar_nota(6.0)
    assert e.esta_aprobado() is False

def test_to_dict():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    e.agregar_nota(8.0)
    d = e.to_dict()
    assert d["nombre"] == "Ana"
    assert d["promedio"] == 8.0

def test_from_dict():
    data = {"id": 2, "nombre": "Luis", "email": "luis@email.com", "carrera": "DevOps"}
    e = Estudiante.from_dict(data)
    assert e.nombre == "Luis"
    assert e.carrera == "DevOps"


def test_get_resumen_aprobado():
    e = Estudiante(1, "Ana", "ana@email.com", "Sistemas")
    e.agregar_nota(9.0)
    resumen = e.get_resumen()
    assert "APROBADO" in resumen
    assert "Ana" in resumen


def test_get_resumen_reprobado():
    e = Estudiante(1, "Pedro", "pedro@email.com", "Sistemas")
    e.agregar_nota(4.0)
    resumen = e.get_resumen()
    assert "REPROBADO" in resumen

