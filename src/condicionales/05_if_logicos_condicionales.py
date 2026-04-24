"""Ejercicios de condicionales: operadores lógicos y cortocircuito."""


def validar_credito(edad, ingresos):
    """Evalúa elegibilidad básica para crédito con and."""
    return edad >= 18 and ingresos >= 20000


def es_fin_de_semana(dia):
    """Evalúa fin de semana con or."""
    return dia in ("sabado", "domingo")


def puede_salir(llueve):
    """Evalúa condición negada con not."""
    return not llueve


def licencia_con_permiso(edad, permiso_parental):
    """Combina operadores lógicos para una regla de licencia."""
    return edad >= 18 or (edad >= 16 and permiso_parental)


def primer_elemento_es_python(lista):
    """Demuestra cortocircuito evitando IndexError en lista vacía."""
    return bool(lista and lista[0] == "Python")


def division_segura_mayor_a_uno(dividendo, divisor):
    """Usa cortocircuito para evitar división por cero."""
    return divisor != 0 and (dividendo / divisor) > 1


def main():
    """Ejecuta ejemplos de operadores lógicos."""
    print("Elegible crédito:", validar_credito(25, 30000))
    print("Fin de semana:", es_fin_de_semana("sabado"))
    print("Puede salir:", puede_salir(False))
    print("Licencia:", licencia_con_permiso(17, True))
    print("Lista inicia con Python:", primer_elemento_es_python([]))
    print("División segura > 1:", division_segura_mayor_a_uno(10, 0))


if __name__ == "__main__":
    main()
