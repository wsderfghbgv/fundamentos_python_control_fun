"""Ejercicios de funciones: uso de return."""


def es_par(numero):
    """Retorna True si el número es par."""
    return numero % 2 == 0


def dividir_seguro(dividendo, divisor):
    """Retorna el resultado de la división o None si divisor es cero."""
    if divisor == 0:
        return None
    return dividendo / divisor


def estadisticas_basicas(numeros):
    """Retorna suma, promedio, mínimo y máximo como una tupla."""
    total = sum(numeros)
    promedio = total / len(numeros)
    return total, promedio, min(numeros), max(numeros)


def main():
    """Ejecuta ejemplos con valores de retorno."""
    print("¿8 es par?:", es_par(8))
    print("División segura 10/2:", dividir_seguro(10, 2))
    print("División segura 10/0:", dividir_seguro(10, 0))
    print("Estadísticas:", estadisticas_basicas([2, 4, 6, 8]))


if __name__ == "__main__":
    main()
