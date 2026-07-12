# Taller Colaborativo – GitHub con Fork, Pull Request y GitHub Actions

## Descripcion
Sistema de Gestion Academica desarrollado en **Python** como practica del taller colaborativo de DevOps.  
Implementa flujo colaborativo usando **Branches, Pull Requests, Merge, Conflictos y GitHub Actions**.

## Integrantes
| Rol | Estudiante | GitHub | Rama | Funcionalidad |
|-----|-----------|--------|------|--------------|
| Estudiante A (dueno) | Fernando Cajias | [@Fernando-Cajias](https://github.com/Fernando-Cajias) | `feature-fernando` | Clase `Curso` |
| Estudiante B (colaborador) | F. Cajias | [@fcajias](https://github.com/fcajias) | `feature-fcajias` | Clase `Estudiante` |

## Estructura del Proyecto
```
taller3/
├── .github/
│   └── workflows/
│       └── build.yml       # GitHub Actions CI
├── src/
│   ├── estudiante.py       # Clase Estudiante (fcajias)
│   └── curso.py            # Clase Curso (Fernando-Cajias)
├── tests/
│   ├── test_estudiante.py  # Tests unitarios Estudiante
│   └── test_curso.py       # Tests unitarios Curso
├── main.py                 # Punto de entrada
├── requirements.txt        # Dependencias
└── README.md
```

## Ejecucion Local
```bash
pip install -r requirements.txt
python main.py
python -m pytest tests/ -v
```

## GitHub Actions
El workflow CI Build se ejecuta en cada push y pull request:
- Checkout del repositorio
- Configura Python 3.11
- Instala dependencias
- Ejecuta tests con pytest
- Muestra estado exitoso
