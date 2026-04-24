"""Ejercicios de pass y else en bucles."""


def validar_todas_positivas(numeros):
    """Valida que todos los números sean positivos usando for-else."""
    for numero in numeros:
        if numero <= 0:
            print(f"Valor no válido: {numero}")
            break
    else:
        print("Todos los valores son positivos.")


def procesar_solo_impares(numeros):
    """Usa pass para dejar explícito que se ignoran pares."""
    for numero in numeros:
        if numero % 2 == 0:
            pass
        else:
            print(f"Procesado impar: {numero}")


def main():
    """Ejecuta ejemplos de pass y else."""
    validar_todas_positivas([4, 9, 3, 1])
    validar_todas_positivas([4, -2, 3])
    procesar_solo_impares([1, 2, 3, 4, 5])


if __name__ == "__main__":
    main()
