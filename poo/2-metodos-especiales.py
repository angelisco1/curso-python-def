class Persona:
    def __init__(self, nombre, apellidos, edad, dni):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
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

    def __gt__(self, other):
        return self.edad > other.edad

    def __lt__(self, other):
        return self.edad < other.edad

    def __ge__(self, other):
        return self.edad >= other.edad

    def __le__(self, other):
        return self.edad <= other.edad

    def __eq__(self, other):
        return self.__dni == other.__dni

    def __ne__(self, other):
        return self.__dni != other.__dni

    def __repr__(self):
        return self.__str__()

    def __bool__(self):
        # return self.__dni and self.__dni != ""
        return bool(self.__dni) and self.__dni != ""
        return self.__dni is not None and self.__dni != ""

charly = Persona("Charly", "Falco", 48, "00000000T")
mike = Persona("Mike", "Kozinski", 53, "00000001U")
tomy = Persona("Tomy", "Smith", 49, "00000000T")
pedro = charly

print(charly > mike)
print(charly == tomy)
print(charly == pedro)
print(charly != mike)

if charly:
    print("Existe")
else:
    print("No existe")

lista_personas = [
    charly,
    mike,
    tomy
]
nums = [1, 2, 3]
print(nums)
print(lista_personas)