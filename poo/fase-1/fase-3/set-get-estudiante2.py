class estudiante:
    def __init__(self, nombre, nota):
        self.__nombre = nombre
        self.__nota = nota

    def get_nota(self):
        return self.__nota
    
    
    def set_nota(self, nueva_nota):
        if nueva_nota >= 0 and nueva_nota <= 5:
            self.__nota = nueva_nota
        else:
            print("error: nota invalida")
            
            
estudiante = []

for i in range(3):
    print(f"registro estudiante {i + 1}")
    
    nombre = input("nombre: ")
    
    while True:
        nota = float(input("ingrese la nota: "))
        
        if 0 <= nota <= 5:
            break
        else:
            print("nota invalida")
            
    e = estudiante(nombre, nota)
    estudiante.append(e)
    
    
print("\n--- lista estudinates----")

for est in estudiante:
    print("nombre: ", est.nombre)
    print("nota: ", est.get.nota(),"\n")