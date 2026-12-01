class Persona:
    def (__init__self, nombre, documento):
        self.nombre = nombre
        self.documento = documento
    def pressentarse(self):
        return f"(self.nombre) (ID: (self.documento))"

class Estudiante(Persona):
    def __init__(self, nombre, documento, codigo_estudiantil, carrera, creditos)
        super(). __init__(nombre, documento)
        self.codigo_estudiantil = codigo_estudiantil
        self.carrera = carrera
        self.creditos_maximos = self.creditos_maximos
        self.materias_inscritas = []
    def calcular_creditos_actuales(self):
        return sum(materia.creditos for materia in self.materias_inscritas)
    def inscribir_materia(self, materia):
        if materia in self.materias_inscritas:
            print("Error: Ya tienes inscrita la materia '(materia.nombre)'.")
            return
        creditos_proyectados = self.calcular_creditos_actuales() + materia.creditos
        if creditos_proyectados > self.creditos_maximos:
            print(f"X cupo excedido: '(materia.nombre)' ({materia})")