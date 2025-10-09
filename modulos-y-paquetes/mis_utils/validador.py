# EJERCICIO: crear una función para validar contraseñas
# - mas de 8 carácteres
# - tiene que tener mayúsculas y minúsculas
# - al menos un símbolo de los siguientes: _#-
# Validar un par de contraseñas aquí, y en el main
import re


def validar_password(password):
    if len(password) < 8:
        return ("La contraseña tiene que tener al menos 8 "
                "caracteres")

    if password.lower() == password:
        return "La contraseña no tiene mayúsculas"

    if password.upper() == password:
        return "La contraseña no tiene minúsculas"

    if not re.search(r"[-_#]+", password):
        return "La contraseña tiene que tener al menos un símbolo: -_#"

    return "Contraseña válida"

if __name__ == "__main__":
    print(validar_password("abC1234-"))
    print(validar_password("abC1234U"))