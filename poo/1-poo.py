class Persona:
    def __init__(self, nombre, apellidos, edad, dni):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        # name mangling -> __dni -> _Persona__dni
        self.__dni = dni

    @property
    def dni(self):
        print("Esto es el getter")
        return self.__dni

    @dni.setter
    def dni(self, nuevo_dni):
        print("Esto es el setter")
        self.__dni = nuevo_dni

    def cumplir_anyos(self):
        self.edad += 1

    def __str__(self):
        # print(self.__dict__)
        return (f"Persona(nombre={self.nombre}, apellidos="
                f"{self.apellidos}, edad={self.edad})")

charly = Persona("Charly", "Falco", 48, "00000000T")
print(charly.nombre)
charly.cumplir_anyos()
print(charly.edad)

mike = Persona("Mike", "Kozinski", 53, "00000001U")
mike.cumplir_anyos()
print(mike.edad)
# mike.__dni
print(mike._Persona__dni)

print(mike.dni)
mike.dni += "88888888P"
# mike.dni = mike.dni + "88888888P"

print(mike)

# Persona.cumplir_anyos(mike)
# print(mike)

class Calculadora:
    @staticmethod
    def sumar(n1, n2):
        return n1 + n2

    @staticmethod
    def restar(n1, n2):
        return n1 - n2

Calculadora.sumar(1, 2)

