import re

class Empleado:
    def __init__(self, id, nombre, salario):
        self.id = id
        self.nombre = nombre
        self.salario = salario

    def get_salario_total(self):
        return self.salario

class EmpleadoDesarrollador(Empleado):
    def __init__(self, id, nombre, salario):
        super().__init__(id, nombre, salario)

class EmpleadoVentas(Empleado):
    def __init__(self, id, nombre, salario, num_ventas=0):
        super().__init__(id, nombre, salario)
        self.num_ventas = num_ventas

    def get_salario_total(self):
        bono = 200
        return super().get_salario_total() + (self.num_ventas * bono)

desarrolladorPython = EmpleadoDesarrollador(1, "Marco",
                                            25000)
ventas1 = EmpleadoVentas(2, "Jaime", 21000, 2)
print(desarrolladorPython.get_salario_total())
print(ventas1.get_salario_total())

class StrSinEspacio(str):
    def __new__(self, valor):
        return super().__new__(self, re.sub(r"\s+", " ", valor).strip())

str1 = StrSinEspacio("    asdasd asd   asd    asdas ")
print(str1)


# Herencia múltiple
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

class Ave(Animal):
    def __init__(self, nombre):
        super().__init__(nombre)

class Pato(Ave):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.skills = {
            "volador": AnimalVolador(),
            "nadador": AnimalNadador()
        }


class AnimalVolador:
    def volar(self):
        print("Puedo volar...")

class AnimalNadador:
    def nadar(self):
        print("Puedo nadar...")


willix = Pato("Willix")
willix.skills["volador"].volar()




