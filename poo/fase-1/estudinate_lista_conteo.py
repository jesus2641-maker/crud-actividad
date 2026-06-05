class estudinate:
    contadoraprobados = 0
    contadorreprobados = 0
    
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
        
        if self.nota >= 3:
            estudinate.contadoraprobados += 1       
        else:
            estudinate.contadorreprobados += 1
            
            
            
            
    def mostrar_infor(self):
        if self.nota >= 3:
            estado = "Aprobado"
        else:
            estado = "Reprobado"
        return f"nombre: {self.nombre}, nota: {self.nota}, estado: {estado}"
    
student = []
    
for i in range(3):
    print(f"\n registro del estudiante {i+1}")
    nombre = input("nombre: ")
    
    while True:
        nota = float(input("ingrese nota: "))
        if 0 <= nota <= 5:
            break
        else:
            print("nota invalida, por favor ingrese una nota entre 0 y 5")
    e = estudinate(nombre, nota)
    
    student.append(e)        
    
print("\nlista de estudiante:")
for est in student:
    print(est.mostrar_infor())  
    
print("\n--resumen--")
print("estudinates aprobados:", estudinate.contadoraprobados )
print("estudinates reprobados:", estudinate.contadorreprobados )