"""Ejercicios de estructuras iterativas con for y range()."""


def imprimir_tabla_multiplicar(numero, limite):
    """Imprime tabla de multiplicar de un número."""
    for i in range(1, limite + 1):
        print(f"{numero} x {i} = {numero * i}")


def sumar_primeros_n(n):
    """Retorna la suma de los primeros n números naturales."""
    acumulado = 0
    for i in range(1, n + 1):
        acumulado += i
    return acumulado


def listar_pares(hasta):
    """Devuelve números pares desde 0 hasta un límite."""
    return [numero for numero in range(hasta + 1) if numero % 2 == 0]


def main():
    """Ejecuta demostraciones con for."""
    imprimir_tabla_multiplicar(5, 5)
    print("Suma primeros 10:", sumar_primeros_n(10))
    print("Pares hasta 20:", listar_pares(20))


if __name__ == "__main__":
    main()
