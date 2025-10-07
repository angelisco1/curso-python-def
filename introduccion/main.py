print("Hola mundo")

# Tipos de datos
nombre = "Charly"
num = 27
precio = 68.90
complejo = 1 + 2j
habilitado = True
nulo = None
print(nombre)

snake_case = "un texto"

PI = 3.14
PI = PI + 2
print(PI)

nombre, apellido = "Charly", "Falco"
x, y = 2, 3
y, x = x, y
print(x)
print(y)
# temp = x
# x = y
# y = temp

direccion = "C/ Norte, 24, Madrid"

#num1 = input("Introduce el num 1: ")
#num2 = input("Introduce el num 2: ")
#suma = int(num1) + int(num2)
#suma = float(num1) + float(num2)
#print(suma)


print(10/7)
print(10//7)

print("Me llamo " + nombre + " " + apellido +
      "y  tengo " + str(num) + " años")
print("Me llamo %s %s" % (nombre, apellido))
print("Me llamo {} {}".format(nombre, apellido))

print("Me llamo {0} {1} {0}".format(nombre,
                                    apellido))

# f-strings
print(f"Me llamo {nombre} {apellido}")

# EJERCICIO: Pedir al usuario el nombre y
# el apellido y después mostrar el nombre
# completo.

# nombre = input("Nombre: ")
# apellido = input("Apellido: ")
print(f"{nombre} {apellido}")
# a.villalba@empresa.com
print(nombre.lower())
print(nombre[0])
print(f"{nombre[0].lower()}"
      f".{apellido.lower()}@empresa.com")

producto_csv = ("Teclado de aliexpress,3.50,10,"
               "china")
lista_datos_producto = producto_csv.split(",")
print(lista_datos_producto)

precio = float(lista_datos_producto[1])
cantidad = float(lista_datos_producto[2])
print(f"Precio total: {precio * cantidad}€")

descripcion = "       Hola mundo  "
print(descripcion)
print(descripcion.strip())

precio1 = 23.89
precio2 = 291.6298
precio3 = 0.15
print(f"{precio1:10.2f}")
print(f"{precio2:10.2f}")
print(f"{precio3:10.2f}")


cantidad = 20
stock = 25
habilitado = True
print(habilitado and cantidad < stock)

# Array
una_lista = [1, 2, "un mensaje", True]
lista_vacia = list()
lista_vacia = []

letras = list("hola")
print(letras)

letras[1] = "0"
print(letras)

lista_vacia.append("Ratón Dell")
lista_vacia.extend(["Teclado Dell", "Monitor Dell"])
print(lista_vacia)

monitor = lista_vacia.pop()
print(lista_vacia)
fila_producto = [monitor, str(precio1),
                 str(cantidad), "china"]
monitor_csv = ",".join(fila_producto)
print(monitor_csv)

print(len(lista_vacia))

color_seleccionado = "gris"
if ("amarillo" == color_seleccionado or
        "naranja" == color_seleccionado):
    print("El color es válido")

colores_disponibles = ["negro", "gris", "blanco"]
if color_seleccionado in colores_disponibles:
    print("El color es válido")

lista_vacia.remove("Ratón Dell")
print(lista_vacia)
lista_vacia.clear()
print(lista_vacia)

# Bucles
for i in range(4):
    print(i)

for i in enumerate(colores_disponibles):
    print(i)
    print(f"{i[0] + 1}: {i[1]}")

for i, color in enumerate(colores_disponibles):
    print(f"{i + 1}: {color}")

i = -1
while i < 8:
    i += 1
    # if i == 2 or i == 5:
    #     continue
    # if i == 6:
    #     break
    print(i)
else:
    print("Pasa por el else")


# List comprehensions
colores_mayusculas = []
for color in colores_disponibles:
    colores_mayusculas.append(color.upper())
print(colores_mayusculas)

colores_mayusculas = [color.upper() for color in (
        colores_disponibles)]
print(colores_mayusculas)

# [1, 2, 3, 4] -> [2, 4, 6, 8]
nums = [1, 2, 3, 4]
nums_dobles = [num * 2 for num in nums]
print(nums_dobles)

nums_pares = []
for num in nums:
    if num % 2 == 0:
        nums_pares.append(num)

nums_pares = [num for num in nums if num % 2 ==
              0]

# EJERCICIO
nombres = ["Charly", "Mike", "Octavia", "Larry"]
apellidos = ["Falco", "Kozinski", "Blake",
             "Smith"]
emails_vulnerados = [
    "m.kozinski@empresa.com",
    "l.smith@empresa.com"
]

# Obtener nombre y apellido de los trabajadores
# que tienen que cambiar las contraseñas

# ["Charly", "Mike", "Octavia", "Larry"]
# ["Falco", "Kozinski", "Blake", "Smith"]
# [
#   ("Charly", "Falco"),
#   ('Mike', 'Kozinski'),
#   ('Octavia', 'Blake'),
#   ('Larry', 'Smith')
# ]
for nombre, apellido in zip(nombres, apellidos):
    email = f"{nombre[0]}.{apellido}@empresa.com".lower()
    if email in emails_vulnerados:
        print(f"{nombre} {apellido}")

trabajadores = [
    f"{nombre} {apellido}"
    for nombre, apellido in zip(
        nombres,
        apellidos
    )
    if (f"{nombre[0]}.{apellido}@empresa.com")
       .lower() in emails_vulnerados
]
print(trabajadores)


