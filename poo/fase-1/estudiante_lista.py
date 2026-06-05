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
    
student = []

for i in range(3):
    print(f"\n registro del estudiante {i+1}")
    nombre = input("nombre del estudiante: ")
    nota = float(input("nota: "))
    
    e = Estudiante(nombre, nota)       
    student.append(e)
    
print("\nlista de estudiante:")
for est in student:
    print(est.mostrar_infor())