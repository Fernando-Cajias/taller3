"""
main.py - Sistema de Gestión Académica
Taller Colaborativo GitHub - DevOps
"""
from src.estudiante import Estudiante
from src.curso import Curso


def main():
    print("=== Sistema de Gestion Academica - Taller Colaborativo ===\n")

    # Crear curso (Estudiante A - Fernando-Cajias)
    curso = Curso(1, "DevOps y Control de Versiones", "DEV-515", 4)
    print(f"Curso creado: {curso}")

    # Crear estudiantes (Estudiante B - fcajias)
    e1 = Estudiante(1, "Ana Garcia", "ana@yavirac.edu.ec", "Desarrollo de Software")
    e2 = Estudiante(2, "Luis Perez", "luis@yavirac.edu.ec", "Desarrollo de Software")
    e3 = Estudiante(3, "Maria Torres", "maria@yavirac.edu.ec", "Desarrollo de Software")

    # Agregar notas
    e1.agregar_nota(9.0); e1.agregar_nota(8.5); e1.agregar_nota(9.5)
    e2.agregar_nota(7.0); e2.agregar_nota(6.5); e2.agregar_nota(8.0)
    e3.agregar_nota(5.0); e3.agregar_nota(6.0); e3.agregar_nota(5.5)

    # Matricular en el curso
    for e in [e1, e2, e3]:
        curso.matricular_estudiante(e)
        print(f"  Matriculado: {e.nombre} | Promedio: {e.calcular_promedio()}")

    print(f"\nPromedio del curso: {curso.calcular_promedio_curso()}")
    print(f"Aprobados: {len(curso.obtener_aprobados())}")
    print(f"Reprobados: {len(curso.obtener_reprobados())}")
    print("\nSistema funcionando correctamente!")


if __name__ == "__main__":
    main()
