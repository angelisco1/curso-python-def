
# Diccionarios
charly = {
    "nombre": "Charly",
    "apellido": "Falco",
    "edad": 48,
    "direccion": {
        "tipo": "Calle",
        "nombre": "Norte",
        "numero": 26
    }
}

print(f"{charly["nombre"]} {charly["apellido"]}")
charly["edad"] += 1
print(charly["edad"])

json = {
    "nombre": "JSON",
    "apellido": "Statham",
    "edad": 55
}

yaml = json
yaml["nombre"] = "YAML"

print(yaml)
print(json)

toml = {
    **json,
    "edad": 47,
    "telefono": "+34 666777888",
}

toml["nombre"] = "TOML"
print(toml)
print(yaml)

sugus = {
    "azul": "piña",
    "naranja": "naranja",
    "amarillo": "limón",
    "rojo": "fresa",
}

# (azul, naranja, amarillo, rojo)
for i in sugus:
    print(f"{i}: {sugus[i]}")


# (piña, naranja, limón, fresa)
for sabor in sugus.values():
    print(sabor)

# ((azul, piña), (naranja, naranja), (amarillo, limón),
# (rojo, fresa))
for color, sabor in sugus.items():
    print(f"El sugus {color} es de {sabor}")


# Dict comprehensions
sugus2 = {color: sabor.title() for color, sabor in sugus.items()}
print(sugus2)

sugus_al_reves = {sabor: color for color, sabor in
          sugus.items()}
print(sugus_al_reves)

print(sugus.get("negro", "Desconocido"))


# Tuplas
telefono = ("+34", 666777888)
print(telefono[0])
prefijo, numero = telefono
print(numero)
# telefono[0] = "+35"

telefono = (1, 2)
print(telefono)
print(type(telefono))
a = (1,)
print(type(a))


# Conjuntos
conjunto1 = {1, 2, 3, 3, 3, 3, 4, 5, 5}

print(conjunto1)
for i in conjunto1:
    print(i)

conjunto2 = { 3, 4, 6, 7, 8 }

print(conjunto1.intersection(conjunto2))
print(conjunto1.difference(conjunto2))
print(conjunto1.symmetric_difference(conjunto2))
print(conjunto1.union(conjunto2))

nums_sin_repetir = conjunto1.union(conjunto2)
lista_nums = list(nums_sin_repetir)

# Slicing
print(lista_nums[0:3])
print(lista_nums[:3])
print(lista_nums[5:])
print(lista_nums[::2])
print(lista_nums[::-1])

copia_lista = lista_nums[:]
copia_lista.append(23)
print(copia_lista)
print(lista_nums)