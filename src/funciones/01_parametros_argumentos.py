"""Ejercicios de funciones: parámetros y argumentos."""


def calcular_precio_final(precio_base, impuesto=0.19):
    """Calcula el precio final aplicando impuesto."""
    return precio_base + (precio_base * impuesto)


def crear_usuario(nombre, apellido, edad, ciudad="Bogota"):
    """Construye un diccionario con datos básicos de usuario."""
    return {
        "nombre_completo": f"{nombre} {apellido}",
        "edad": edad,
        "ciudad": ciudad,
    }


def sumar(*numeros):
    """Suma una cantidad variable de números."""
    total = 0
    for numero in numeros:
        total += numero
    return total


def main():
    """Ejecuta ejemplos de parámetros posicionales, default y *args."""
    print("Precio final:", calcular_precio_final(100000))
    print("Usuario:", crear_usuario("Ana", "Lopez", 24))
    print("Suma variable:", sumar(1, 2, 3, 4, 5))


if __name__ == "__main__":
    main()
