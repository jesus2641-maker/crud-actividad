class Estudiante:
    def __init__(self, codigo, nombre, nota):
        self.codigo = codigo
        self.nombre = nombre
        self.nota = nota

    def estado(self):
        if self.nota >= 3.0:
            return "Aprobado"
        else:
            return "Reprobado"


    def mostrar_info(self):
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Nota: {self.nota}, Estado: {self.estado()}"
    
class SistemaEstudiantes:
    def __init__(self):
        self.estudiantes = []

    def registrar_estudiante(self):
        codigo = input("Ingrese el código del estudiante: ")
        nombre = input("Ingrese el nombre del estudiante: ")

        for estudiante in self.estudiantes:
            if estudiante.codigo == codigo:
                print("Error: El código ya existe.")
                return
                
        while True:
            try:
                nota = float(input("nota (0-5): "))
                if 0 <= nota <= 5:
                    break
                print("Nota inválida.")
            except ValueError:
                print("Entrada inválida.")
        print("entre")
        nuevo_estudiante = Estudiante(codigo, nombre, nota)
        self.estudiantes.append(nuevo_estudiante)            

    def mostrar_estudiantes(self):
        if len(self.estudiantes) == 0:
            print("No hay estudiantes registrados.")
            
        else:
            print("\nLista de estudiantes:")
            for estudiante in self.estudiantes:
                print(estudiante.mostrar_info())
                
                
    def buscar_estudiante(self):
        codigo = input("Ingrese el código a buscar: ")
        for estudiante in self.estudiantes:
            
            if estudiante.codigo == codigo:
                
                print("\nEstudiante encontrado:")
                print(estudiante.mostrar_info())
                return
        print("Estudiante no encontrado.")
        
        
    def eliminar_estudiante(self):
        codigo = input("Ingrese el código del estudiante a eliminar: ")
        for estudiante in self.estudiantes:
            if estudiante.codigo == codigo:
                self.estudiantes.remove(estudiante)
                print("Estudiante eliminado.")
                return
        print("Estudiante no encontrado.")   
        
        
    def actualizar_nota(self):
        codigo_buscar = input("Ingrese el código del estudiante.:")
        
        for est in self.estudiantes:
            if est.codigo == codigo_buscar:
                while True:
                    try:
                        nueva_nota = float(input("Ingrese la nueva nota (0-5): "))
                        if 0 <= nueva_nota <= 5:
                            est.nota = nueva_nota
                            print("Nota actualizada correctamente.")
                            return
                        else:
                            print("Nota inválida.")
                    except ValueError:
                        print("Entrada inválida.") 
                        
    def calcular_promedio(self):
        if len(self.estudiantes) == 0:
            print("No hay estudiantes registrados.")
            return
        
        suma = 0
        for est in self.estudiantes:
            suma += est.nota
        promedio = suma / len(self.estudiantes)
        print(f"Promedio de notas: {promedio:.2f}")
        
    def guardar_archivo(self):
        with open("estudiantes.txt", "w") as archivo:
            for est in self.estudiantes:
                archivo.write(est.mostrar_info() + "\n")
            
            print("Datos guardados en estudiantes.txt")
            
    def estadisticas(self):
        
        aprobados = 0
        reprobados = 0
        
        for est in self.estudiantes:
            if est.nota >= 3.0:
                aprobados += 1 
            else:
                reprobados += 1
        print(f"Estudiantes aprobados: {aprobados}")
        print(f"Estudiantes reprobados: {reprobados}")

    def menu(self):
        while True: 
            print(""" menu:
            1. Registrar estudiante
            2. Mostrar estudiantes
            3. Buscar estudiante por código
            4. Eliminar estudiante por código
            5. Actualizar nota de estudiante
            6. Calcular promedio de notas
            7. Guardar datos en archivo
            8. Estadísticas de estudiantes
            9. Salir""")
            
            opcion = input("Seleccione una opción: ")
            if opcion == "1":
                self.registrar_estudiante()
            elif opcion == "2":
                self.mostrar_estudiantes()
            elif opcion == "3":
                self.buscar_estudiante()
            elif opcion == "4":
                self.eliminar_estudiante()
            elif opcion == "5":
                self.actualizar_nota()
            elif opcion == "6":
                self.calcular_promedio()
            elif opcion == "7":
                self.guardar_archivo()
            elif opcion == "8":
                self.estadisticas()
            elif opcion == "9":
                print("Saliendo del programa.")
                break
            else:
                print("Opción inválida. Por favor, seleccione una opción válida.")
                
sistema = SistemaEstudiantes()
sistema.menu()