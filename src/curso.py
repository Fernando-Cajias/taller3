"""
curso.py - Módulo de gestión de cursos
Taller Colaborativo - Estudiante A: Fernando-Cajias
"""

from typing import List
from src.estudiante import Estudiante


class Curso:
    """Representa un curso académico con sus estudiantes."""

    def __init__(self, id: int, nombre: str, codigo: str, creditos: int = 3):
        """
        Inicializa un nuevo curso.

        Args:
            id (int): Identificador único del curso.
            nombre (str): Nombre completo del curso.
            codigo (str): Código del curso (ej: 'DEV-101').
            creditos (int): Número de créditos del curso.
        """
        if creditos <= 0:
            raise ValueError("Los créditos deben ser mayores a 0.")
        self.id = id
        self.nombre = nombre
        self.codigo = codigo
        self.creditos = creditos
        self.max_estudiantes = 30
        self._estudiantes: List[Estudiante] = []

    def matricular_estudiante(self, estudiante: Estudiante) -> None:
        """
        Matricula un estudiante en el curso.

        Args:
            estudiante (Estudiante): Estudiante a matricular.

        Raises:
            ValueError: Si el estudiante ya está matriculado.
        """
        for e in self._estudiantes:
            if e.id == estudiante.id:
                raise ValueError(
                    f"El estudiante '{estudiante.nombre}' ya está matriculado."
                )
        self._estudiantes.append(estudiante)

    def obtener_estudiantes(self) -> List[Estudiante]:
        """Retorna la lista de estudiantes matriculados."""
        return list(self._estudiantes)

    def calcular_promedio_curso(self) -> float:
        """
        Calcula el promedio general del curso.

        Returns:
            float: Promedio de todos los estudiantes. 0.0 si no hay estudiantes.
        """
        if not self._estudiantes:
            return 0.0
        promedios = [e.calcular_promedio() for e in self._estudiantes]
        return round(sum(promedios) / len(promedios), 2)

    def obtener_aprobados(self) -> List[Estudiante]:
        """Retorna la lista de estudiantes aprobados."""
        return [e for e in self._estudiantes if e.esta_aprobado()]

    def obtener_reprobados(self) -> List[Estudiante]:
        """Retorna la lista de estudiantes reprobados."""
        return [e for e in self._estudiantes if not e.esta_aprobado()]

    def to_dict(self) -> dict:
        """Serializa el curso a un diccionario."""
        return {
            "id": self.id,
            "nombre": self.nombre,
            "codigo": self.codigo,
            "creditos": self.creditos,
            "total_estudiantes": len(self._estudiantes),
            "promedio_curso": self.calcular_promedio_curso()
        }

    def __str__(self) -> str:
        return (
            f"Curso(id={self.id}, nombre='{self.nombre}', "
            f"codigo='{self.codigo}', estudiantes={len(self._estudiantes)})"
        )

    def get_estadisticas(self) -> dict:
        """Retorna estadísticas completas del curso."""
        return {
            "total": len(self._estudiantes),
            "aprobados": len(self.obtener_aprobados()),
            "reprobados": len(self.obtener_reprobados()),
            "promedio": self.calcular_promedio_curso(),
            "tasa_aprobacion": round(
                len(self.obtener_aprobados()) / len(self._estudiantes) * 100, 1
            ) if self._estudiantes else 0.0
        }

    def __repr__(self) -> str:
        return self.__str__()
