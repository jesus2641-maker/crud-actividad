class Estudiante:
    
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
        
    def mostrar_infor(self):
        if self.nota >= 3:
            estado = "Aprobado"
        else:
            estado = "Reprobado"
        return f"nombre: {self.nombre}, nota: {self.nota}, estado: {estado}"

e1 = Estudiante ("Juan", 4.2)
print(e1.mostrar_infor())

e2 = Estudiante ("Ana", 3.8)
print(e2.mostrar_infor())