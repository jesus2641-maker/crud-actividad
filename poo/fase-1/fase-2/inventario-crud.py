

class Producto:
    

    def __init__(self, codigo, nombre, precio, cantidad, categoria):
        self.codigo    = codigo
        self.nombre    = nombre
        self.precio    = precio
        self.cantidad  = cantidad
        self.categoria = categoria

    def __str__(self):
        return (
            f"  Código    : {self.codigo}\n"
            f"  Nombre    : {self.nombre}\n"
            f"  Precio    : ${self.precio:,.2f}\n"
            f"  Cantidad  : {self.cantidad}\n"
            f"  Categoría : {self.categoria}"
        )


class SistemaInventario:
   

    def __init__(self):
        self._productos = []


    def _buscar_por_codigo(self, codigo):
        
        for p in self._productos:
            if p.codigo.lower() == codigo.lower():
                return p
        return None

    def _separador(self, titulo=""):
        linea = "─" * 50
        if titulo:
            print(f"\n{linea}\n  {titulo}\n{linea}")
        else:
            print(linea)

    def _validar_numero_positivo(self, mensaje):
        
        while True:
            valor = input(mensaje).strip()
            if not valor:
                print("   El campo no puede estar vacío.")
                continue
            try:
                numero = float(valor)
                if numero < 0:
                    print("   El valor no puede ser negativo.")
                    continue
                return numero
            except ValueError:
                print("   Ingrese un número válido.")

    def _validar_texto(self, mensaje):
    
        while True:
            valor = input(mensaje).strip()
            if valor:
                return valor
            print("   El campo no puede estar vacío.")

    

    def registrar_producto(self):
        self._separador("REGISTRAR PRODUCTO")

        codigo = self._validar_texto("  Código    : ")
        if self._buscar_por_codigo(codigo):
            print(f"    Ya existe un producto con el código '{codigo}'.")
            return

        nombre    = self._validar_texto("  Nombre    : ")
        precio    = self._validar_numero_positivo("  Precio    : $")
        cantidad  = int(self._validar_numero_positivo("  Cantidad  : "))
        categoria = self._validar_texto("  Categoría : ")

        producto = Producto(codigo, nombre, precio, cantidad, categoria)
        self._productos.append(producto)
        print(f"\n   Producto '{nombre}' registrado correctamente.")

    

    def mostrar_productos(self):
        self._separador("LISTADO DE PRODUCTOS")

        if not self._productos:
            print("  El inventario está vacío.")
            return

        for i, p in enumerate(self._productos, 1):
            print(f"\n  [{i}]")
            print(p)
        self._separador()
        print(f"  Total de productos registrados: {len(self._productos)}")

    

    def buscar_producto(self):
        self._separador("BUSCAR PRODUCTO")

        print("  1. Por código")
        print("  2. Por nombre")
        opcion = input("  Seleccione: ").strip()

        if opcion == "1":
            codigo = self._validar_texto("  Código: ")
            p = self._buscar_por_codigo(codigo)
            if p:
                print("\n  Producto encontrado:")
                print(p)
            else:
                print("   No se encontró ningún producto con ese código.")

        elif opcion == "2":
            nombre = self._validar_texto("  Nombre (o parte del nombre): ").lower()
            resultados = [p for p in self._productos if nombre in p.nombre.lower()]
            if resultados:
                print(f"\n  Se encontraron {len(resultados)} resultado(s):")
                for p in resultados:
                    print()
                    print(p)
            else:
                print("   No se encontraron productos con ese nombre.")
        else:
            print("   Opción inválida.")

    

    def actualizar_producto(self):
        self._separador("ACTUALIZAR PRODUCTO")

        codigo = self._validar_texto("  Código del producto a actualizar: ")
        p = self._buscar_por_codigo(codigo)

        if not p:
            print("   Producto no encontrado.")
            return

        print(f"\n   Producto actual:\n{p}\n")
        print("   ¿Qué desea modificar?")
        print("   1. Precio")
        print("   2. Cantidad")
        print("   3. Categoría")
        print("   4. Todos los campos anteriores")

        opcion = input("   Seleccione: ").strip()

        if opcion in ("1", "4"):
            p.precio = self._validar_numero_positivo("  Nuevo precio: $")
        if opcion in ("2", "4"):
            p.cantidad = int(self._validar_numero_positivo("  Nueva cantidad: "))
        if opcion in ("3", "4"):
            p.categoria = self._validar_texto("  Nueva categoría: ")

        if opcion in ("1", "2", "3", "4"):
            print(f"\n    Producto '{p.nombre}' actualizado correctamente.")
        else:
            print("    Opción inválida.")

    

    def eliminar_producto(self):
        self._separador("ELIMINAR PRODUCTO")

        codigo = self._validar_texto("  Código del producto a eliminar: ")
        p = self._buscar_por_codigo(codigo)

        if not p:
            print("   Producto no encontrado.")
            return

        print(f"\n   Producto a eliminar:\n{p}\n")
        confirmacion = input("   ¿Confirmar eliminación? (s/n): ").strip().lower()

        if confirmacion == "s":
            self._productos.remove(p)
            print(f"   Producto '{p.nombre}' eliminado del inventario.")
        else:
            print("   Operación cancelada.")

    

    def calcular_total_inventario(self):
        self._separador("VALOR TOTAL DEL INVENTARIO")

        if not self._productos:
            print("  El inventario está vacío.")
            return

        total = 0
        for p in self._productos:
            subtotal = p.precio * p.cantidad
            print(f"  {p.nombre:<25} ${p.precio:>10,.2f} x {p.cantidad:>4} = ${subtotal:>12,.2f}")
            total += subtotal

        self._separador()
        print(f"  {'TOTAL INVENTARIO':<25} {'':>10}   {'':>4}   ${total:>12,.2f}")



    def mostrar_agotados(self):
        self._separador("PRODUCTOS AGOTADOS (cantidad = 0)")

        agotados = [p for p in self._productos if p.cantidad == 0]

        if not agotados:
            print("  No hay productos agotados.")
            return

        for p in agotados:
            print()
            print(p)

        print(f"\n  Total de productos agotados: {len(agotados)}")



    def guardar_archivo(self):
        self._separador("GUARDAR INVENTARIO EN ARCHIVO")

        nombre_archivo = "inventario.txt"

        try:
            with open(nombre_archivo, "w", encoding="utf-8") as f:
                f.write("=" * 50 + "\n")
                f.write("       INVENTARIO DE PRODUCTOS\n")
                f.write("=" * 50 + "\n\n")

                if not self._productos:
                    f.write("  El inventario está vacío.\n")
                else:
                    for i, p in enumerate(self._productos, 1):
                        f.write(f"[{i}]\n")
                        f.write(f"  Código    : {p.codigo}\n")
                        f.write(f"  Nombre    : {p.nombre}\n")
                        f.write(f"  Precio    : ${p.precio:,.2f}\n")
                        f.write(f"  Cantidad  : {p.cantidad}\n")
                        f.write(f"  Categoría : {p.categoria}\n\n")

                    total = sum(p.precio * p.cantidad for p in self._productos)
                    f.write("─" * 50 + "\n")
                    f.write(f"  Total productos : {len(self._productos)}\n")
                    f.write(f"  Valor total     : ${total:,.2f}\n")
                    f.write("─" * 50 + "\n")

            print(f"   Inventario guardado en '{nombre_archivo}' correctamente.")

        except IOError as e:
            print(f"   Error al guardar el archivo: {e}")



def menu():
    sistema = SistemaInventario()

    opciones = {
        "1": ("Registrar producto",              sistema.registrar_producto),
        "2": ("Mostrar todos los productos",     sistema.mostrar_productos),
        "3": ("Buscar producto",                 sistema.buscar_producto),
        "4": ("Actualizar producto",             sistema.actualizar_producto),
        "5": ("Eliminar producto",               sistema.eliminar_producto),
        "6": ("Calcular valor total inventario", sistema.calcular_total_inventario),
        "7": ("Mostrar productos agotados",      sistema.mostrar_agotados),
        "8": ("Guardar inventario en archivo",   sistema.guardar_archivo),
        "0": ("Salir",                           None),
    }

    while True:
        print("\n" + "═" * 50)
        print("       SISTEMA DE INVENTARIO - BEER HOUSE")
        print("═" * 50)
        for clave, (descripcion, _) in opciones.items():
            print(f"  {clave}. {descripcion}")
        print("═" * 50)

        seleccion = input("  Seleccione una opción: ").strip()

        if seleccion == "0":
            print("\n  Hasta luego.\n")
            break
        elif seleccion in opciones:
            _, accion = opciones[seleccion]
            accion()
        else:
            print("   Opción inválida. Intente de nuevo.")




if __name__ == "__main__":
    menu()
        