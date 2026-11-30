# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 5: Cálculo de horas semanales

# Declaración de la constante
LIMITE_HORAS = 40

# Matriz de trabajadores
# Nombre, lunes, martes, miércoles, jueves, viernes

trabajadores = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 8],
    ["Laura", 7, 8, 7, 8, 7],
    ["Andres", 8, 9, 9, 8, 9]
]

# Función para calcular y clasificar la jornada laboral

def calcular_jornada(horas):
    total_horas = sum(horas)

    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion

# Encabezado del informe

print("=" * 65)
print("       INFORME DE HORAS SEMANALES TRABAJADAS")
print("=" * 65)

print(f"{'Trabajador':<20}{'Total horas':<20}{'Clasificación'}")
print("-" * 65)


# Recorrido de la matriz de trabajadores

for trabajador in trabajadores:

    nombre = trabajador[0]
    horas = trabajador[1:]

    total_horas, clasificacion = calcular_jornada(horas)

    # Presentación de los resultados

    print(f"{nombre:<20}{total_horas:<20}{clasificacion}")

print("-" * 65)
print("Fin del informe")