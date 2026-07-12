"""Tests para la clase Curso."""
import pytest
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.estudiante import Estudiante
from src.curso import Curso


def crear_estudiante(id, nombre, notas=[]):
    e = Estudiante(id, nombre, f"{nombre.lower().replace(' ','')}@email.com", "Sistemas")
    for n in notas:
        e.agregar_nota(n)
    return e

def test_crear_curso():
    c = Curso(1, "DevOps", "DEV-101", 3)
    assert c.nombre == "DevOps"
    assert c.codigo == "DEV-101"

def test_creditos_invalidos():
    with pytest.raises(ValueError):
        Curso(1, "DevOps", "DEV-101", 0)

def test_matricular_estudiante():
    c = Curso(1, "DevOps", "DEV-101")
    e = crear_estudiante(1, "Ana")
    c.matricular_estudiante(e)
    assert len(c.obtener_estudiantes()) == 1

def test_matricular_duplicado():
    c = Curso(1, "DevOps", "DEV-101")
    e = crear_estudiante(1, "Ana")
    c.matricular_estudiante(e)
    with pytest.raises(ValueError):
        c.matricular_estudiante(e)

def test_promedio_curso():
    c = Curso(1, "DevOps", "DEV-101")
    e1 = crear_estudiante(1, "Ana", [8.0, 9.0])
    e2 = crear_estudiante(2, "Luis", [6.0, 7.0])
    c.matricular_estudiante(e1)
    c.matricular_estudiante(e2)
    assert c.calcular_promedio_curso() == 7.5

def test_promedio_curso_vacio():
    c = Curso(1, "DevOps", "DEV-101")
    assert c.calcular_promedio_curso() == 0.0

def test_obtener_aprobados():
    c = Curso(1, "DevOps", "DEV-101")
    e1 = crear_estudiante(1, "Ana", [9.0])
    e2 = crear_estudiante(2, "Luis", [5.0])
    c.matricular_estudiante(e1)
    c.matricular_estudiante(e2)
    assert len(c.obtener_aprobados()) == 1

def test_obtener_reprobados():
    c = Curso(1, "DevOps", "DEV-101")
    e1 = crear_estudiante(1, "Ana", [9.0])
    e2 = crear_estudiante(2, "Luis", [4.0])
    c.matricular_estudiante(e1)
    c.matricular_estudiante(e2)
    assert len(c.obtener_reprobados()) == 1

def test_to_dict_curso():
    c = Curso(1, "DevOps", "DEV-101", 4)
    d = c.to_dict()
    assert d["codigo"] == "DEV-101"
    assert d["creditos"] == 4


def test_get_estadisticas():
    c = Curso(1, "DevOps", "DEV-101")
    e1 = crear_estudiante(1, "Ana", [9.0])
    e2 = crear_estudiante(2, "Luis", [5.0])
    c.matricular_estudiante(e1)
    c.matricular_estudiante(e2)
    stats = c.get_estadisticas()
    assert stats["total"] == 2
    assert stats["aprobados"] == 1
    assert stats["reprobados"] == 1
    assert stats["tasa_aprobacion"] == 50.0


def test_max_estudiantes_por_defecto():
    c = Curso(1, "DevOps", "DEV-101")
    assert c.max_estudiantes == 30

