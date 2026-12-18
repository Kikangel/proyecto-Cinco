#Proyecto 5 H2

from utilidades import (
    calcular_promedio,
    obtener_extremos,
    calcular_desviacion,
    clasificar_rendimiento,
)

def pedir_datos():
    """Pide calificaciones al usuario y valida errores con try-except."""
    calificaciones = []  #  Lista 
    print("\n--- INGRESO DE CALIFICACIONES ---")
    print("Escribe -1 para terminar de ingresar datos.")

    while True:  # Estructura iterativa 
        entrada = input("Ingresa una calificación (0 a 100): ")
        try:  # Manejo de errores 
            valor = float(entrada)
            if valor == -1:
                break
            elif 0 <= valor <= 100:
                calificaciones.append(valor)
            else:
                print("Error: El número debe estar entre 0 y 100.")
        except ValueError:
            print("Error: Debes ingresar un número válido (no letras).")

    return calificaciones

def main():
    datos = []
    while True:
        print("\n=== SISTEMA DE ANÁLISIS DE CALIFICACIONES ===")
        print("1. Ingresar calificaciones")
        print("2. Generar reporte estadístico")
        print("3. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            datos = pedir_datos()
            print(f"Se guardaron {len(datos)} calificaciones correctamente.")
        elif opcion == "2":
            if len(datos) == 0:
                print("Primero debes ingresar calificaciones (Opción 1).")
            else:
                prom = calcular_promedio(datos)
                maximo, minimo = obtener_extremos(datos)
                desv = calcular_desviacion(datos)
                estado = clasificar_rendimiento(prom)

                print("\n--- REPORTE DE RESULTADOS ---")
                print(f"Total de datos: {len(datos)}")
                print(f"Promedio general: {prom:.2f} ({estado})")
                print(f"Calificación más alta: {maximo}")
                print(f"Calificación más baja: {minimo}")
                print(f"Desviación estándar: {desv:.2f}")
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Elige 1, 2 o 3.")


if __name__ == "__main__": #hace que main() solo arranque cuando ejecutas main.py directamente y evita que se dispare solo si otro archivo lo importa.
    main()
