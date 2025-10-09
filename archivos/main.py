# - files
#   -- hola_mundo.txt
import csv

file = open("files/hola_mundo.txt", "r")
contenido = file.read()
print(contenido)
file.close()

class Open:
    def __init__(self, ruta):
        self.file = None
        self.ruta = ruta

    def __enter__(self):
        self.file = open(self.ruta, "r")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Saliendo del bloque with")
        self.file.close()


with Open("files/hola_mundo.txt") as file:
    print(file.read())

with open("files/hola_mundo.txt", "r") as file:
    print(file.read())

productos = [
    { "id": 1, "nombre": "martillo", "precio": 11.98,
      "stock": 289 },
    { "id": 2, "nombre": "taladro", "precio": 99.99,
      "stock": 410 },
    { "id": 3, "nombre": "alicates", "precio": 8.50,
      "stock": 119 },
]

with open("files/productos.csv", "w") as file:
    cabeceras = productos[0].keys()
    fila_cabeceras = ",".join(cabeceras)

    contenido_csv = fila_cabeceras + "\n"

    for producto in productos:
        producto_str = [
            str(prop) for prop in producto.values()
        ]
        contenido_csv += ",".join(producto_str) + "\n"

    file.write(contenido_csv)


with open("files/productos.csv", "r") as file:
    cabeceras = file.readline()
    print(cabeceras)

    while linea := file.readline():
        print(linea)

    file.seek(0)
    for linea in file.readlines():
        print("Pasa por el for")
        print(linea)


with open("files/productos.csv", "a") as file:
    file.write("4,grapadora,20.50,267\n")


with open("files/productos.csv", "r") as file:
    csv_reader = csv.DictReader(file)
    for linea in csv_reader:
        print(linea)

    # csv_reader = csv.reader(file)
    # for linea in csv_reader:
    #     print(linea)

with (open("files/productos.csv", "a", newline="",
           encoding="utf-8") as
      file):
    csv_writer = csv.DictWriter(file, fieldnames=["id",
      "nombre", "precio", "stock"])
    csv_writer.writerows([
        {"id": 5, "nombre": "destornillador", "precio":
            4.30, "stock": 815},
        {"id": 6, "nombre": "lijadora", "precio": 108.50,
         "stock": 122},
    ])

    # csv_writer.writerows([
    #     (5, "destornillador", 4.30, 815),
    #     {"id": 6, "nombre": "lijadora", "precio": 108.50,
    #      "stock": 122},
    # ])


    # csv_reader = csv.reader(file)
    # for linea in csv_reader:
    #     print(linea)