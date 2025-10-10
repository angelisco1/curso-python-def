import json


MENSAJES = {
    200: "Ok",
    400: "Bad request",
    404: "Not found"
}


class HttpError(Exception):
    def __init__(self, codigo):
        super().__init__(f"{codigo}: {MENSAJES[codigo]}")
        self.codigo = codigo
        self.texto = MENSAJES[codigo]
        self.msg = f"{codigo}: {MENSAJES[codigo]}"


def dividir(n1, n2):
    raise HttpError(404)
    # raise ValueError("Un error")
    raise Exception("Un error")
    return n1 / n2

try:
    dividir(10, 0)
except ZeroDivisionError:
    print("Error porque no puedes dividir por 0")
except ArithmeticError:
    print("Error aritmético")
except HttpError as err:
    print(err.texto)
except Exception as err:
    print(err)
    print(type(err))
    print("Otro tipo de error")


with open("archivo_grande.txt", "r") as file:
    resto = ""
    while bloque := file.read(50):
        if resto:
            bloque = resto + bloque
        lineas = bloque.splitlines()
        print(lineas)
        for linea in lineas:
            try:
                l = json.loads(linea)
                print(l)
            except json.decoder.JSONDecodeError:
                resto = linea
