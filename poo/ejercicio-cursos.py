# EJERCICIO: crear una clase "Curso", con el nombre,
# descripcion, num_plazas, listado_asistentes, fecha.
# Tiene que tener un método para inscribir a un
#  asistente (comprobar que el cupo no está completo)

class Curso:
    def __init__(self, titulo, descripcion, num_plazas,
                 fecha):
        self.titulo = titulo
        self.descripcion = descripcion
        self.num_plazas = num_plazas
        self.fecha = fecha
        self.listado_asistentes = []

    def add_asistente(self, nombre):
        if len(self.listado_asistentes) < self.num_plazas:
            self.listado_asistentes.append(nombre)

python = Curso("Python", "Un curso de Python", 4,
               "2025-11-20")

python.add_asistente("Paco")
python.add_asistente("Sara")
python.add_asistente("Luisa")
python.add_asistente("Charly")
python.add_asistente("Juan")
print(python.listado_asistentes)

# EJERCICIO: crear 3 tipos de cursos:
# - CursoEnlatado (plataforma, fecha_publicacion,
# duracion, visualizaciones)
# -- ver_videos(alumno, minutos_vistos)
# -- get_progreso_curso()

# - CursoPresencial (direccion, sesiones, asistencias)
# - CursoOnline (plataforma, sesiones, asistencias)
# Las sesiones son array de strings (las fechas de las clases)
# -- asistir_a_sesion(alumno, sesion)
# -- get_progreso_curso(alumno)

# asistencias -> es un dict donde las claves son los
# nombres de los asistentes y el valor una lista de las
# sesiones a las que han ido