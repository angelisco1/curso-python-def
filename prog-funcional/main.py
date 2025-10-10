from functools import reduce

def fn():
    print("Hola")

hola = fn
hola()


def log(fn):
    def wrapper():
        print("Se va a ejecutar una función")
        fn()
        print("Ya se ha ejecutado la función")

    return wrapper

hola = log(hola)
hola()

@log
def adios():
    print("Adios")

adios()

def doble(n):
    return n * 2

doble_nums = list(map(doble, [1, 2, 3, 4]))
print(doble_nums)

triple_nums = list(map(lambda x: x * 3, [1, 2, 3, 4]))
print(triple_nums)

pares = list(filter(lambda x: x % 2 == 0, triple_nums))
print(pares)

suma_pares = reduce(lambda acc, n: acc + n, pares, 10)
print(suma_pares)

# closure
def sumar_por(n1):
    def sumar(n2):
        return n1 + n2
    return sumar

sumar_por3 = sumar_por(3)
print(sumar_por3(2))
