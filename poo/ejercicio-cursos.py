# EJERCICIO: crear una clase "Curso", con el nombre,
# descripcion, num_plazas, listado_asistentes.
# Tiene que tener un método para inscribir a un
#  asistente (comprobar que el cupo no está completo)


class EstrategiaInscripciones:
    def add_asistente(self, alumno, curso):
        if self.puede_inscribirse(alumno, curso):
            curso.listado_asistentes.append(alumno)

class InscripcionesIlimitadas(EstrategiaInscripciones):
    def puede_inscribirse(self, alumno, curso):
        return alumno not in curso.listado_asistentes

class InscripcionesLimitadas(EstrategiaInscripciones):
    def __init__(self, num_plazas):
        self.num_plazas = num_plazas

    def puede_inscribirse(self, alumno, curso):
        return (alumno not in curso.listado_asistentes
                and (len(curso.listado_asistentes) <
                 self.num_plazas))


class Curso:
    def __init__(self, titulo, descripcion, estrategia):
        print(estrategia)
        self.titulo = titulo
        self.descripcion = descripcion
        self.listado_asistentes = []
        self.estrategia_insc = estrategia

    def add_asistente(self, nombre):
        # if len(self.listado_asistentes) < self.num_plazas:
        #     self.listado_asistentes.append(nombre)
        self.estrategia_insc.add_asistente(nombre, self)

python = Curso("Python", "Un curso de Python",
               InscripcionesIlimitadas())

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

class CursoEnlatado(Curso):
    def __init__(self, titulo, descripcion,
                 plataforma, fecha, duracion):
        super().__init__(titulo, descripcion,
                         InscripcionesIlimitadas())
        self.plataforma = plataforma
        self.fecha = fecha
        self.duracion = duracion
        self.visualizaciones = {}

    def ver_videos(self, alumno, minutos):
        if alumno not in self.listado_asistentes:
            print(f"El alumno {alumno} no está apuntado "
                  f"al curso")
            return

        if alumno in self.visualizaciones.keys():
            if (self.visualizaciones[alumno] + minutos >
                    self.duracion):
                print("No quedan tantos minutos por ver")
                return

            self.visualizaciones[alumno] += minutos
            print(f"""
{alumno} ha visto {minutos} de video.
Lleva visualizados {self.visualizaciones[alumno]} minutos.
            """)
        else:
            if minutos > self.duracion:
                print("No quedan tantos minutos por ver")
                return
            self.visualizaciones[alumno] = minutos
            print(f"{alumno} ha visto {minutos} de video.")

    def get_progreso_curso(self, alumno):
        if alumno not in self.listado_asistentes:
            print(f"El alumno {alumno} no está apuntado "
                  f"al curso")
            return

        if alumno not in self.visualizaciones:
            print(f"{alumno} no ha empezado a ver el curso")
            return 0

        progreso = int((self.visualizaciones[
            alumno] / self.duracion) * 100)
        print(f"{alumno} lleva el {progreso}% del curso "
              f"visto")
        return progreso

cursoEnlatado1 = CursoEnlatado("Python", "Un curso de "
                                         "Python",
               "udemy", "2020-10-10", 100)
cursoEnlatado1.add_asistente("Paco")
cursoEnlatado1.get_progreso_curso("Paco")
cursoEnlatado1.ver_videos("Paco", 105)
cursoEnlatado1.ver_videos("Paco", 40)
cursoEnlatado1.ver_videos("Paco", 10)

print(cursoEnlatado1.get_progreso_curso("Paco"))

# - CursoPresencial (direccion, sesiones, asistencias)
# - CursoOnline (plataforma, sesiones, asistencias)
# Las sesiones son array de strings (las fechas de las clases)
# -- asistir_a_sesion(alumno, sesion)
# -- get_progreso_curso(alumno)

# asistencias -> es un dict donde las claves son los
# nombres de los asistentes y el valor una lista de las
# sesiones a las que han ido

class CursoPresencial(Curso):
    def __init__(self, titulo, descripcion, num_plazas,
                 direccion, sesiones):
        super().__init__(titulo, descripcion,
                         InscripcionesLimitadas(num_plazas))
        self.direccion = direccion
        self.sesiones = sesiones
        self.asistencias = {}

    def asistir_a_sesion(self, alumno, sesion):
        # TODO: Habría que comprobar que el alumno está
# inscrito
        # TODO: La sesión está en el listado de sesiones

        if alumno in self.asistencias.keys():
            if sesion in self.asistencias[alumno]:
                print(f"Ya estás apuntado en la lista")
                return
            self.asistencias[alumno].append(sesion)
        else:
            self.asistencias[alumno] = [sesion]
        print(f"Asistencia confirmada: {alumno} - {sesion}")

    def get_progreso_curso(self, alumno):
        # TODO: comprobar que el alumno está apuntado

        if alumno not in self.asistencias:
            print(f"{alumno} no ha asistido a ninguna "
                  f"sesión todavía")
            return 0

        progreso = int(
            (
                len(self.asistencias[alumno]) / len(self.sesiones)
            ) * 100)
        print(f"{alumno} ha asistido al {progreso}% del "
              f"curso")
        return progreso


cursoPresencial1 = CursoPresencial("Python", "Un curso de Python", 4,
               "C/ ...", ["2025-10-08", "2025-10-09"])
cursoPresencial1.add_asistente("Paco")
cursoPresencial1.asistir_a_sesion("Paco", "2025-10-08")
cursoPresencial1.asistir_a_sesion("Paco", "2025-10-08")
cursoPresencial1.get_progreso_curso("Paco")

