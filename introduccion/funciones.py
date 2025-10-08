import random

def sumar(n1, n2, **kwargs):
    print(n1)
    print(kwargs)
    return n1 + n2

print(sumar(n2=23, n1=2, a=63))

print(sumar(2, 8))

def saludar(nombre: str = "mundo"):
    print(f"Hola {nombre}")

saludar("Ángel")
saludar()

def add_to_list(elem, lista = None):
    if not lista:
        lista = []
    lista.append(elem)
    return lista

lista1 = add_to_list(1)
lista2 = add_to_list(2)
lista3 = add_to_list(3, [9])
print(lista1)
print(lista2)
print(lista3)


# def sumatorio(n1, n2, n3, n4, n5, n6):
#     return n1 + n2 + n3 + n4 + n5 + n6
def sumatorio(inicial, *args):
    print(args)
    # total = 0
    # for n in args:
    #     total += n
    # return total
    return inicial + sum(args)

print(sumatorio(100, 2, 3))
print(sumatorio(1, 2, 3, 4, 5, 6))

# print(f"{2.3324234:.2f}")
# n = 2.233984
# print(round(n, 2))

# EJERCICIO: crear una función que devuelva el
# ticket de la loteria

# -- Primitiva --
# 23 - 26 - 31 - 38 - 40

# -- Euromillón --
# 2 - 23 - 26 - 31 - 38 - 40

def get_ticket(sorteo, *args):
    nums_como_strings = [str(n) for n in args]
    print(f"""
    -- {sorteo} --
    {" - ".join(nums_como_strings)}
    """)
lista_nums = [23, 26, 3,  31, 38, 40]
get_ticket("Primitiva", *lista_nums)
get_ticket("Euromillón", 2, 23, 26, 31, 38, 40)


print(random.randint(1, 50))
lista_nums.sort(reverse=True)
print(lista_nums)

lista_usuarios = [
    {
        "nombre": "Charly",
        "apellido": "Falco",
        "edad": 48
    },
    {
        "nombre": "JSON",
        "apellido": "Statham",
        "edad": 55,
    },
    {
        "nombre": "Jason",
        "apellido": "Falco",
        "edad": 48
    },
]


# filtros = {edad: 55, contains: "ta"}
# filtrar_usuarios(lista_usuarios, filtros)
def filtrar_usuarios(usuarios, **kwargs):
    usuarios_filtrados = []

    num_filtros_que_cumplir = len(kwargs)

    for usuario in usuarios:
        num_filtros_cumplidos = 0

        for filtro, valor in kwargs.items():

            if (filtro == "edad" and
                usuario["edad"] == valor):
                num_filtros_cumplidos += 1

            if (filtro == "contiene" and
                (valor in usuario["nombre"] or
                valor in usuario["apellido"])):
                num_filtros_cumplidos += 1

            if (filtro == "tiene_telf"):
                print("Añadimos si tiene telf")
                num_filtros_cumplidos += 1

        if num_filtros_que_cumplir == num_filtros_cumplidos:
            usuarios_filtrados.append(usuario)

    return usuarios_filtrados

usuarios_filtrados = filtrar_usuarios(lista_usuarios,
                            contiene="at", edad=55)
print(usuarios_filtrados)


usuarios_filtrados = filtrar_usuarios(lista_usuarios,
                                      edad=48)
print(usuarios_filtrados)