"""Ejercicios de condicionales: estructura if-else."""


def validar_voto(edad):
    """Determina si una persona puede votar."""
    if edad >= 18:
        return "Puedes votar en las elecciones."
    return "Aún no tienes edad para votar."


def validar_acceso(contrasena):
    """Valida una contraseña simple de ejemplo."""
    if contrasena == "secreta123":
        return "Acceso concedido."
    return "Contraseña incorrecta. Acceso denegado."


def validar_paridad(numero):
    """Indica si un número es par o impar."""
    if numero % 2 == 0:
        return "El número es par."
    return "El número es impar."


def validar_retiro(saldo, retiro):
    """Simula un retiro bancario básico."""
    if saldo >= retiro:
        saldo -= retiro
        return f"Retiro exitoso. Nuevo saldo: {saldo}"
    return f"Fondos insuficientes. Saldo actual: {saldo}"


def main():
    """Ejecuta escenarios de ejemplo sin solicitar input."""
    print(validar_voto(17))
    print(validar_acceso("clave_incorrecta"))
    print(validar_paridad(15))
    print(validar_retiro(300, 500))


if __name__ == "__main__":
    main()
