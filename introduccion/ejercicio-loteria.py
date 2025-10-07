# EJERCICIO: crear una función que muestre el
# ticket de la loteria
# -- Primitiva --
# 23 - 26 - 31 - 38 - 40
# -- Euromillón --
# 2 - 23 - 26 - 31 - 38 - 40
import random


def show_ticket(sorteo, *args):
    nums_como_strings = [str(n) for n in args]
    print(f"""
    -- {sorteo} --
    {" - ".join(nums_como_strings)}
    """)


# EJERCICIO: Pedir al usuario si
# quiere generar el ticket automáticamente o
# prefiere dar el los números de la loteria.
# Tiene que elegir entre los sorteos disponibles:
# Primitiva: 5 nums
# Euromillón: 6 nums

def generar_numeros_automaticamente(num):
    lista_nums = []
    # for i in range(num):
    #     nuevo_num = random.randint(1, 50)
    #     lista_nums.append(nuevo_num)

    # while len(lista_nums) < num:
    #     nuevo_num = random.randint(1, 50)
    #     if nuevo_num not in lista_nums:
    #         lista_nums.append(nuevo_num)
    #
    # return lista_nums

    return random.sample(range(1, 50), num)

def get_numeros_de_usuario(num):
    lista_nums = []

    while len(lista_nums) < num:
        nuevo_num = int(input("Introduce el número:"))
        if nuevo_num not in lista_nums:
            lista_nums.append(nuevo_num)
            print(f"Has añadido el {nuevo_num}")
        else:
            print("Ese numero ya lo has seleccionado")

    return lista_nums

def get_numeros(sorteo, automatico):
    if sorteo == 1:
        # Generamos 5 numeros
        if automatico:
            return generar_numeros_automaticamente(5)
        else:
            # Pedimos los números al usuario
            return get_numeros_de_usuario(5)
    else:
        # Generamos 6 numeros
        if automatico:
            # De forma aleatoria
            return generar_numeros_automaticamente(6)
        else:
            # Pedimos los números al usuario
            return get_numeros_de_usuario(6)


def main():
    opcion = input("""
    Para que sorteo quieres el ticket?
    - 1. Primitiva
    - 2. Euromillón
    """)
    sorteo = int(opcion)

    automatico = input("""
    Quieres generar los números automáticamente?
    - s. Si
    - n. No
    """)

    numeros_loteria = get_numeros(sorteo, automatico == "s")
    numeros_loteria.sort()

    # if sorteo == 1:
    #     nombre_sorteo = "Primitiva"
    # else:
    #     nombre_sorteo = "Euromillón"
    nombre_sorteo = "Primitiva" if sorteo == 1 else "Euromillón"

    show_ticket(nombre_sorteo, *numeros_loteria)


if __name__ == "__main__":
    main()