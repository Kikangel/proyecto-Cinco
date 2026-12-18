#Proyecto 5

#Analisis de Datos 

import statistics 

def calcular_promedio(datos):
    """Recibe una lista de números y devuelve el promedio."""
    return sum(datos) / len(datos)

def obtener_extremos(datos):
    """Recibe una lista y devuelve el valor máximo y mínimo."""
    return max(datos), min(datos)

def calcular_desviacion(datos):
    """Calcula la desviación estándar usando la librería statistics."""
    if len(datos) < 2:
        return 0.0
    return statistics.stdev(datos)

def clasificar_rendimiento(promedio):
    """Evalúa el promedio con estructura selectiva."""
    if promedio >= 90:
        return "Excelente"
    elif promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"