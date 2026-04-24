"""Ejercicios de condicionales: estructura if-elif-else."""


def clasificar_numero(numero):
    """Clasifica un número como positivo, negativo o cero."""
    if numero > 0:
        return "El número es positivo."
    if numero < 0:
        return "El número es negativo."
    return "El número es cero."


def clasificar_nota(nota):
    """Asigna una categoría de calificación."""
    if nota >= 90:
        return "Calificación: Sobresaliente"
    if nota >= 80:
        return "Calificación: Notable"
    if nota >= 70:
        return "Calificación: Aprobado"
    return "Calificación: Suspenso"


def clasificar_edad(edad):
    """Clasifica a la persona según rango de edad."""
    if edad < 18:
        return "Eres menor de edad."
    if edad < 65:
        return "Eres adulto."
    return "Eres mayor de 65 años."


def identificar_color(color):
    """Reconoce algunos colores de ejemplo."""
    if color == "rojo":
        return "El color es rojo."
    if color == "verde":
        return "El color es verde."
    if color == "azul":
        return "El color es azul."
    return "Color no registrado."


def main():
    """Ejecuta pruebas básicas para if-elif-else."""
    print(clasificar_numero(0))
    print(clasificar_nota(87))
    print(clasificar_edad(45))
    print(identificar_color("azul"))


if __name__ == "__main__":
    main()
