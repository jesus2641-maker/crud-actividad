class persona:
    
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        
p1 = persona ("Juan", 42)
print(f"nombre: {p1.nombre}, edad: {p1.edad}")
p2 = persona ("Ana", 38)
print(f"nombre: {p2.nombre}, edad: {p2.edad}")