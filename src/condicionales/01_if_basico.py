"""Ejercicios de estructuras condicionales: uso basico de if."""


def validar_mayoria_edad(edad):
    """Imprime si una persona es mayor de edad."""
    if edad >= 18:
        print(f"Con {edad} anios: eres mayor de edad.")


def validar_temperatura(temperatura):
    """Imprime una alerta simple si hace calor."""
    if temperatura > 25:
        print(f"Con {temperatura} C: hace calor hoy.")


def saludo_por_hora(hora):
    """Muestra saludo matutino en un rango especifico."""
    if 6 <= hora < 12:
        print(f"Hora {hora}: buenos dias.")


def main():
    """Ejecuta los ejemplos basicos de if."""
    validar_mayoria_edad(20)
    validar_temperatura(30)
    saludo_por_hora(10)


if __name__ == "__main__":
    main()
