class Persona:
    def __init__(self, nombre, ):
        self.__nombre = nombre

    def get_nombre(self): return self.__nombre

    def presentarse(self):
        return f"Hola, soy una persona llamada {self.__nombre}."

class Estudiante(Persona):
    def __init__(self, nombre, matricula, promedio):
        super().__init__(nombre)
        self.matricula = matricula
        self.promedio = promedio
        self.cursos = []

    def inscribirse(self, curso):
        self.cursos.append(curso)
        print(f"Éxito: Estudiante {self.get_nombre()} se ha inscrito en {curso}.")

    def calcular_promedio(self, *notas):
        if notas:
            self.promedio = sum(notas) / len(notas)
        return self.promedio

    def presentarse(self):
        return f"Soy el estudiante {self.get_nombre()} (Matrícula: {self.matricula})."

class Profesor(Persona):
    def __init__(self, nombre, especialidad, cod_prof):
        super().__init__(nombre)
        self.especialidad = especialidad
        self.cod_prof = cod_prof
        self.cursos = []

    def crear_curso(self, nombre):
        self.cursos.append(nombre)
        print(f"Profesor {self.get_nombre()} ha creado el curso: {nombre}")

    def registrar_nota(self, estudiante, nota):
        print(f"Registrando nota {nota} al alumno {estudiante.get_nombre()}...")
        estudiante.calcular_promedio(nota)

    def presentarse(self):
        return f"Soy el Prof. {self.get_nombre()}, especialista en {self.especialidad}."


if __name__ == "__main__":
    profesor_titular = Profesor("Carlos Ruiz", 45, "12345678-K")
    alumno_nuevo = Estudiante("Ana López", 21, "20555444-1")


    lista_personas = [profesor_titular, alumno_nuevo]
    for p in lista_personas:
        print(p.presentarse())

    print("-" * 30)

    profesor_titular.crear_curso("POO Avanzado")
    alumno_nuevo.inscribirse("POO Avanzado")
    
    profesor_titular.registrar_nota(alumno_nuevo, 6.8)
    
    print(f"Estado final: {alumno_nuevo.get_nombre()} tiene promedio de: {alumno_nuevo.promedio}")

