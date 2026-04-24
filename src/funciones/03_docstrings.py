"""Ejercicios de funciones: documentación con docstrings."""


def convertir_celsius_a_fahrenheit(celsius):
    """
    Convierte una temperatura de grados Celsius a Fahrenheit.

    Args:
        celsius (float): Temperatura en grados Celsius.

    Returns:
        float: Temperatura convertida a grados Fahrenheit.
    """
    return (celsius * 9 / 5) + 32


def calcular_descuento(precio, porcentaje):
    """
    Calcula el precio final después de aplicar un descuento.

    Args:
        precio (float): Precio original del producto.
        porcentaje (float): Porcentaje de descuento entre 0 y 100.

    Returns:
        float: Precio final con descuento aplicado.
    """
    return precio - (precio * porcentaje / 100)


def main():
    """Demuestra funciones documentadas con docstrings."""
    print("25 C en F:", convertir_celsius_a_fahrenheit(25))
    print("Precio con 15%:", calcular_descuento(200000, 15))


if __name__ == "__main__":
    main()
