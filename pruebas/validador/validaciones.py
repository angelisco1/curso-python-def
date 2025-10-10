import re

MENSAJES = {
    "LEN": "La contraseña tiene que tener al menos 8 "
         "caracteres",
    "LOWER": "La contraseña no tiene mayúsculas",
    "UPPER": "La contraseña no tiene minúsculas",
    "SIMBOLOS": "La contraseña tiene que tener al menos "
                "un símbolo: _-#",
    "OK": "Contraseña válida",
}

def validar_password(password):
    if len(password) < 8:
        return MENSAJES["LEN"]

    if password.lower() == password:
        return MENSAJES["LOWER"]

    if password.upper() == password:
        return MENSAJES["UPPER"]

    if not re.search(r"[-_#]+", password):
        return MENSAJES["SIMBOLOS"]

    return MENSAJES["OK"]

