# ==============================================================================
# UNAD - Fundamentos de Programación (Código: 213022)
# Evaluación Final POA - Fase 5
# Problema 1: Evaluación de nivel de compromiso de clientes
# ==============================================================================

def calcular_clasificacion_compromiso(duracion_segundos, numero_clics):
    """
    Función modular que determina el nivel de compromiso de una sesión.
    Lógica de negocio:
    - Alto: Si Duración > 180 segundos Y Clics > 8
    - Bajo: Si Duración < 60 segundos O Clics < 3
    - Medio: En cualquier otro caso
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_datos):
    """
    Función que recorre la matriz de sesiones e imprime el informe final.
    Formato de fila: [ID Cliente, Duración, Clics]
    """
    print("=" * 55)
    print("     INFORME DE EVALUACIÓN DE COMPROMISO DE CLIENTES")
    print("=" * 55)
    print(f"{'ID Cliente':<15} | {'Clasificación de Compromiso'}")
    print("-" * 55)

    # Cada fila debe tener el formato [ID Cliente, Duración, Clics].
    for numero_fila, fila in enumerate(matriz_datos, start=1):
        if len(fila) != 3:
            raise ValueError(
                f"La fila {numero_fila} debe contener ID, duración y clics."
            )

        id_cliente, duracion, clics = fila

        # Evaluación de compromiso usando el módulo
        clasificacion = calcular_clasificacion_compromiso(duracion, clics)

        # Muestra en pantalla
        print(f"{id_cliente:<15} | {clasificacion}")

    print("=" * 55)


def main():
    # Matriz con 5 sesiones de clientes (ID, Duración en seg, Número de clics)
    matriz_sesiones = [
        [1, 200, 10],  # Alto: >180 y >8
        [2, 45, 5],    # Bajo: <60
        [3, 120, 5],   # Medio: Caso intermedio
        [4, 100, 2],   # Bajo: <3 clics
        [5, 240, 12]   # Alto: >180 y >8
    ]

    # Ejecutar generación del informe
    generar_informe_compromiso(matriz_sesiones)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
