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
            
e1 = estudiante("karen", 4.3)
print(e1.get_nota())


e2 = estudiante("luis", 3.8)
print(e2.get_nota())

e1.set_nota(2)
 