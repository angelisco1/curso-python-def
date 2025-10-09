nums = [1, 2, 3, 4]
nums_it = iter(nums)
print("Primer numero:", next(nums_it))

for i in nums:
    print(i)

for n in nums_it:
    print(n)

# next(nums_it)

for n in nums_it:
    print(n)

class Contador:
    def __init__(self):
        self.cuenta = -1

    def __iter__(self):
        self.cuenta = -1
        return self

    def __next__(self):
        if self.cuenta == 20:
            raise StopIteration
        self.cuenta += 1
        return self.cuenta

contador = Contador()
print(next(contador))
print(next(contador))

for i in contador:
    print(i)

# next(contador)

print(contador.cuenta)
c2 = iter(contador)
print(next(c2))

# ITERADOR (implementa el __iter__ y el __next__)
class Lista:
    def __init__(self, lista):
        self.lista = lista
        self.posicion = -1

    def __iter__(self):
        return self

    def __next__(self):
        self.posicion += 1
        if len(self.lista) - 1 < self.posicion:
            raise StopIteration
        return self.lista[self.posicion]

# ITERABLE: solo implementa el __iter__
class ListaIterable:
    def __init__(self, lista):
        self.lista = lista

    def __iter__(self):
        return Lista(self.lista)


lista_nums = Lista([10, 20, 30])
it_lista_nums = iter(lista_nums)
print(next(it_lista_nums))
print(next(it_lista_nums))
print(next(it_lista_nums))
# print(next(it_lista_nums))

l2 = ListaIterable(["a", "b", "c"])

letras_it = iter(l2)
letras_it2 = iter(l2)
print("Primera letra: ", next(letras_it), next(letras_it2))

for letra in l2.lista:
    print(letra)

for letra in letras_it:
    print(letra)

