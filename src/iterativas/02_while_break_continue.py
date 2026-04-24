"""Ejercicios de while, break y continue."""


def contar_hasta_limite(limite):
    """Cuenta con while desde 1 hasta un límite."""
    contador = 1
    while contador <= limite:
        print(f"Conteo: {contador}")
        contador += 1


def buscar_numero(objetivo, datos):
    """Busca un número en una lista y detiene con break."""
    for numero in datos:
        if numero == objetivo:
            print(f"Encontrado {objetivo}.")
            break
    else:
        print(f"No se encontró {objetivo}.")


def imprimir_impares(hasta):
    """Imprime impares usando continue para omitir pares."""
    for numero in range(1, hasta + 1):
        if numero % 2 == 0:
            continue
        print(f"Impar: {numero}")


def main():
    """Ejecuta ejemplos de while, break y continue."""
    contar_hasta_limite(5)
    buscar_numero(7, [2, 4, 6, 7, 8])
    imprimir_impares(10)


if __name__ == "__main__":
    main()
