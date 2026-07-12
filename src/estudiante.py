"""
estudiante.py - Módulo de gestión de estudiantes
Taller Colaborativo - Estudiante B: fcajias
"""


class Estudiante:
    """Representa un estudiante en el sistema académico."""

    def __init__(self, id: int, nombre: str, email: str, carrera: str):
        """
        Inicializa un nuevo estudiante.

        Args:
            id (int): Identificador único del estudiante.
            nombre (str): Nombre completo del estudiante.
            email (str): Correo institucional del estudiante.
            carrera (str): Carrera a la que pertenece el estudiante.
        """
        if "@" not in email:
            raise ValueError("El email no es válido.")
        self.id = id
        self.nombre = nombre
        self.email = email
        self.carrera = carrera
        self._notas: list = []

    def agregar_nota(self, nota: float) -> None:
        """
        Agrega una nota al historial del estudiante.

        Args:
            nota (float): Calificación entre 0 y 10.

        Raises:
            ValueError: Si la nota está fuera del rango válido.
        """
        if not isinstance(nota, (int, float)):
            raise TypeError("La nota debe ser un número.")
        if not (0 <= nota <= 10):
            raise ValueError("La nota debe estar entre 0 y 10.")
        self._notas.append(round(float(nota), 2))

    def calcular_promedio(self) -> float:
        """
        Calcula el promedio de notas del estudiante.

        Returns:
            float: Promedio de todas las notas. 0.0 si no hay notas.
        """
        if not self._notas:
            return 0.0
        return round(sum(self._notas) / len(self._notas), 2)

    def esta_aprobado(self) -> bool:
        """Retorna True si el promedio es mayor o igual a 7.0."""
        return self.calcular_promedio() >= 7.0

    def to_dict(self) -> dict:
        """Serializa el estudiante a un diccionario."""
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "carrera": self.carrera,
            "promedio": self.calcular_promedio(),
            "aprobado": self.esta_aprobado()
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Estudiante":
        """Crea un Estudiante desde un diccionario."""
        return cls(
            id=data["id"],
            nombre=data["nombre"],
            email=data["email"],
            carrera=data["carrera"]
        )

    def __str__(self) -> str:
        return (
            f"Estudiante(id={self.id}, nombre='{self.nombre}', "
            f"carrera='{self.carrera}', promedio={self.calcular_promedio()})"
        )

    def get_resumen(self) -> str:
        """Retorna un resumen del estado académico del estudiante."""
        estado = "APROBADO" if self.esta_aprobado() else "REPROBADO"
        return f"{self.nombre} | Promedio: {self.calcular_promedio()} | {estado}"

    def __repr__(self) -> str:
        return self.__str__()
