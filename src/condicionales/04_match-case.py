"""Ejercicios de condicionales: match-case (Python 3.10+)."""


def clasificar_fruta(fruta):
    """Clasifica una fruta por nombre."""
    match fruta:
        case "manzana":
            return "La fruta es una manzana."
        case "naranja":
            return "La fruta es una naranja."
        case "platano":
            return "La fruta es un plátano."
        case _:
            return "Fruta desconocida."


def clasificar_punto(punto):
    """Clasifica coordenadas cartesianas simples."""
    match punto:
        case (0, 0):
            return "El punto está en el origen."
        case (0, y):
            return f"El punto está en el eje Y en y={y}."
        case (x, 0):
            return f"El punto está en el eje X en x={x}."
        case (x, y):
            return f"El punto está en coordenadas x={x}, y={y}."


def clasificar_rol(usuario):
    """Clasifica el rol de un usuario usando patrones de diccionario."""
    match usuario:
        case {"nombre": nombre, "rol": "admin"}:
            return f"{nombre} tiene permisos de administrador."
        case {"nombre": nombre, "rol": "moderador"}:
            return f"{nombre} puede moderar contenidos."
        case {"nombre": nombre, "rol": "usuario"}:
            return f"{nombre} es un usuario regular."
        case {"nombre": nombre}:
            return f"Rol de {nombre} desconocido."
        case _:
            return "Estructura de usuario no válida."


def main():
    """Ejecuta ejemplos de match-case."""
    print(clasificar_fruta("manzana"))
    print(clasificar_punto((0, 7)))

    usuarios = [
        {"nombre": "Ana", "rol": "admin"},
        {"nombre": "Luis", "rol": "usuario"},
        {"nombre": "Marta", "rol": "moderador"},
    ]
    for usuario in usuarios:
        print(clasificar_rol(usuario))


if __name__ == "__main__":
    main()
