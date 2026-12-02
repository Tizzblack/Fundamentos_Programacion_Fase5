"""
Curso: Fundamentos de Programación (Código: 213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas Trabajadas y Jornada Laboral (Matrices y Funciones)

Descripción: Programa que registra las horas trabajadas por un equipo durante
la semana mediante una matriz bidimensional
[Nombre, Lunes, Martes, Miércoles, Jueves, Viernes], calcula el total de
horas semanales por recurso y clasifica la jornada laboral en 'Sobretiempo'
(más de 40 horas) o 'Horario estándar' (40 horas o menos).
"""

# Matriz de datos de ejemplo (4 recursos con registro de horas de Lunes a Viernes)
MATRIZ_HORAS = [
    ["Ana García", 8, 8, 9, 8, 8],    # Total: 41.0 hrs -> Sobretiempo
    ["Luis Pérez", 8, 7, 8, 8, 7],    # Total: 38.0 hrs -> Horario estándar
    ["Marta López", 9, 9, 8, 9, 8],   # Total: 43.0 hrs -> Sobretiempo
    ["Carlos Ruiz", 8, 8, 8, 8, 8]    # Total: 40.0 hrs -> Horario estándar
]

# Umbral estándar de jornada semanal (40 horas)
UMBRAL_SOBRETIEMPO = 40.0


def calcular_total_horas(dias_laborados):
    """Calcula la suma total de horas semanales a partir de una lista de valores diarios.

    Args:
        dias_laborados (list): Lista con las horas trabajadas de Lunes a Viernes.

    Returns:
        float: Suma total de horas trabajadas en la semana.
    """
    return float(sum(dias_laborados))


def clasificar_jornada(total_horas):
    """Clasifica la jornada laboral según el total de horas acumuladas en la semana.

    Args:
        total_horas (float): Total de horas trabajadas en la semana.

    Returns:
        str: 'Sobretiempo' si excede las 40 horas, 'Horario estándar' en caso contrario.
    """
    if total_horas > UMBRAL_SOBRETIEMPO:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_jornada_laboral(matriz_recursos):
    """Procesa la matriz de recursos, calcula totales, clasifica jornadas
    e imprime un informe formateado en consola.

    Args:
        matriz_recursos (list[list]): Matriz bidimensional con los datos de cada recurso.
    """
    print("\n======================================================================")
    print("     INFORME DE JORNADA LABORAL Y HORAS TRABAJADAS (SEMANAL)     ")
    print("======================================================================")
    print(f"{'Recurso':<15}{'Lun':>6}{'Mar':>6}{'Mié':>6}{'Jue':>6}{'Vie':>6}{'Total (h)':>12}{'Clasificación':>20}")
    print("-" * 73)

    total_equipo = 0.0

    for fila in matriz_recursos:
        nombre = fila[0]
        horas_dias = fila[1:]  # Extrae las horas de Lunes a Viernes

        total_horas = calcular_total_horas(horas_dias)
        clasificacion = clasificar_jornada(total_horas)

        total_equipo += total_horas

        lun, mar, mie, jue, vie = horas_dias

        print(f"{nombre:<15}{lun:>6.1f}{mar:>6.1f}{mie:>6.1f}{jue:>6.1f}{vie:>6.1f}{total_horas:>12.1f}{clasificacion:>20}")

    print("-" * 73)
    print(f"{'TOTAL EQUIPO':<15}{'':>30}{total_equipo:>12.1f}{'':>20}")
    print("======================================================================\n")


if __name__ == "__main__":
    procesar_jornada_laboral(MATRIZ_HORAS)