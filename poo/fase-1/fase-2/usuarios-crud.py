

import re

ROLES_VALIDOS = ["Administrador", "Aprendiz", "Instructor"]


class Usuario:
    

    def __init__(self, documento, nombre, correo, rol, estado="Activo"):
        self.documento = documento
        self.nombre    = nombre
        self.correo    = correo
        self.rol       = rol
        self.estado    = estado

    def __str__(self):
        return (
            f"  Documento : {self.documento}\n"
            f"  Nombre    : {self.nombre}\n"
            f"  Correo    : {self.correo}\n"
            f"  Rol       : {self.rol}\n"
            f"  Estado    : {self.estado}"
        )



class SistemaUsuarios:
    

    def __init__(self):
        self._usuarios = []


    def _buscar_por_documento(self, documento):
        for u in self._usuarios:
            if u.documento.lower() == documento.lower():
                return u
        return None

    def _separador(self, titulo=""):
        linea = "─" * 52
        if titulo:
            print(f"\n{linea}\n  {titulo}\n{linea}")
        else:
            print(linea)

    def _validar_texto(self, mensaje):
        while True:
            valor = input(mensaje).strip()
            if valor:
                return valor
            print("   El campo no puede estar vacío.")

    def _validar_correo(self, mensaje):
        patron = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
        while True:
            correo = input(mensaje).strip()
            if not correo:
                print("   El campo no puede estar vacío.")
            elif not re.match(patron, correo):
                print("   Correo inválido. Ejemplo: usuario@dominio.com")
            else:
                return correo

    def _validar_rol(self, mensaje):
        while True:
            print(f"  Roles disponibles: {', '.join(ROLES_VALIDOS)}")
            rol = input(mensaje).strip().capitalize()
            if not rol:
                print("   El campo no puede estar vacío.")
            elif rol not in ROLES_VALIDOS:
                print(f"   Rol inválido. Debe ser uno de: {', '.join(ROLES_VALIDOS)}")
            else:
                return rol

    def _validar_estado(self, mensaje):
        while True:
            print("  Estados disponibles: Activo, Inactivo")
            estado = input(mensaje).strip().capitalize()
            if estado in ("Activo", "Inactivo"):
                return estado
            print("   Estado inválido. Ingrese 'Activo' o 'Inactivo'.")


    def registrar_usuario(self):
        self._separador("REGISTRAR USUARIO")

        documento = self._validar_texto("  Documento : ")
        if self._buscar_por_documento(documento):
            print(f"   Ya existe un usuario con el documento '{documento}'.")
            return

        nombre    = self._validar_texto("  Nombre    : ")
        correo    = self._validar_correo("  Correo    : ")

        # verificar correo único
        if any(u.correo.lower() == correo.lower() for u in self._usuarios):
            print(f"   El correo '{correo}' ya está registrado.")
            return

        rol    = self._validar_rol("  Rol       : ")
        estado = self._validar_estado("  Estado    : ")

        usuario = Usuario(documento, nombre, correo, rol, estado)
        self._usuarios.append(usuario)
        print(f"\n   Usuario '{nombre}' registrado correctamente.")


    def mostrar_usuarios(self):
        self._separador("LISTADO DE USUARIOS")

        if not self._usuarios:
            print("  No hay usuarios registrados.")
            return

        for i, u in enumerate(self._usuarios, 1):
            print(f"\n  [{i}]")
            print(u)
        self._separador()
        print(f"  Total de usuarios registrados: {len(self._usuarios)}")


    def buscar_usuario(self):
        self._separador("BUSCAR USUARIO")

        print("  1. Por documento")
        print("  2. Por correo")
        opcion = input("  Seleccione: ").strip()

        if opcion == "1":
            documento = self._validar_texto("  Documento: ")
            u = self._buscar_por_documento(documento)
            if u:
                print("\n  Usuario encontrado:")
                print(u)
            else:
                print("  No se encontró ningún usuario con ese documento.")

        elif opcion == "2":
            correo = self._validar_texto("  Correo: ").lower()
            resultados = [u for u in self._usuarios if correo in u.correo.lower()]
            if resultados:
                print(f"\n  Se encontraron {len(resultados)} resultado(s):")
                for u in resultados:
                    print()
                    print(u)
            else:
                print("  No se encontraron usuarios con ese correo.")
        else:
            print("  Opción inválida.")


    def actualizar_usuario(self):
        self._separador("ACTUALIZAR USUARIO")

        documento = self._validar_texto("  Documento del usuario a actualizar: ")
        u = self._buscar_por_documento(documento)

        if not u:
            print("   Usuario no encontrado.")
            return

        print(f"\n   Usuario actual:\n{u}\n")
        print("   ¿Qué desea modificar?")
        print("   1. Nombre")
        print("   2. Correo")
        print("   3. Rol")
        print("   4. Estado")
        print("   5. Todos los campos anteriores")

        opcion = input("   Seleccione: ").strip()

        if opcion in ("1", "5"):
            u.nombre = self._validar_texto("   Nuevo nombre: ")
        if opcion in ("2", "5"):
            nuevo_correo = self._validar_correo("   Nuevo correo: ")
            if any(x.correo.lower() == nuevo_correo.lower() and x is not u
                   for x in self._usuarios):
                print("   Ese correo ya está en uso por otro usuario.")
                return
            u.correo = nuevo_correo
        if opcion in ("3", "5"):
            u.rol = self._validar_rol("  Nuevo rol: ")
        if opcion in ("4", "5"):
            u.estado = self._validar_estado("  Nuevo estado: ")

        if opcion in ("1", "2", "3", "4", "5"):
            print(f"\n   Usuario '{u.nombre}' actualizado correctamente.")
        else:
            print("   Opción inválida.")


    def eliminar_usuario(self):
        self._separador("ELIMINAR USUARIO")

        documento = self._validar_texto("  Documento del usuario a eliminar: ")
        u = self._buscar_por_documento(documento)

        if not u:
            print("   Usuario no encontrado.")
            return

        print(f"\n   Usuario a eliminar:\n{u}\n")
        confirmacion = input("   ¿Confirmar eliminación? (s/n): ").strip().lower()

        if confirmacion == "s":
            self._usuarios.remove(u)
            print(f"   Usuario '{u.nombre}' eliminado del sistema.")
        else:
            print("   Opción inválida.")

    def mostrar_activos(self):
        self._separador("USUARIOS ACTIVOS")

        activos = [u for u in self._usuarios if u.estado == "Activo"]

        if not activos:
            print("   No hay usuarios activos.")
            return

        for i, u in enumerate(activos, 1):
            print(f"\n   [{i}]")
            print(u)

        self._separador()
        print(f"   Total de usuarios activos: {len(activos)}")


    def contar_roles(self):
        self._separador("USUARIOS POR ROL")

        if not self._usuarios:
            print("   No hay usuarios registrados.")
            return

        conteo = {rol: 0 for rol in ROLES_VALIDOS}

        for u in self._usuarios:
            if u.rol in conteo:
                conteo[u.rol] += 1

        total = len(self._usuarios)
        print()
        for rol, cantidad in conteo.items():
            porcentaje = (cantidad / total * 100) if total > 0 else 0
            barra = "█" * cantidad
            print(f"   {rol:<15}: {cantidad:>3} usuario(s)  {barra}  ({porcentaje:.1f}%)")

        self._separador()
        print(f"   Total general: {total} usuario(s)")


    def guardar_archivo(self):
        self._separador("EXPORTAR USUARIOS A ARCHIVO")

        nombre_archivo = "usuarios.txt"

        try:
            with open(nombre_archivo, "w", encoding="utf-8") as f:
                f.write("=" * 52 + "\n")
                f.write("        SISTEMA DE USUARIOS - REGISTRO\n")
                f.write("=" * 52 + "\n\n")

                if not self._usuarios:
                    f.write("  No hay usuarios registrados.\n")
                else:
                    for i, u in enumerate(self._usuarios, 1):
                        f.write(f"[{i}]\n")
                        f.write(f"  Documento : {u.documento}\n")
                        f.write(f"  Nombre    : {u.nombre}\n")
                        f.write(f"  Correo    : {u.correo}\n")
                        f.write(f"  Rol       : {u.rol}\n")
                        f.write(f"  Estado    : {u.estado}\n\n")

                    f.write("─" * 52 + "\n")
                    f.write(f"   Total registrados : {len(self._usuarios)}\n")

                    activos = sum(1 for u in self._usuarios if u.estado == "Activo")
                    f.write(f"   Activos           : {activos}\n")
                    f.write(f"   Inactivos         : {len(self._usuarios) - activos}\n\n")

                    f.write("   Conteo por rol:\n")
                    conteo = {rol: 0 for rol in ROLES_VALIDOS}
                    for u in self._usuarios:
                        if u.rol in conteo:
                            conteo[u.rol] += 1
                    for rol, cantidad in conteo.items():
                        f.write(f"    {rol:<15}: {cantidad}\n")

                    f.write("─" * 52 + "\n")

            print(f"   Usuarios exportados a '{nombre_archivo}' correctamente.")

        except IOError as e:
            print(f"   Error al guardar el archivo: {e}")


def menu():
    sistema = SistemaUsuarios()

    opciones = {
        "1": ("Registrar usuario",            sistema.registrar_usuario),
        "2": ("Mostrar todos los usuarios",   sistema.mostrar_usuarios),
        "3": ("Buscar usuario",               sistema.buscar_usuario),
        "4": ("Actualizar usuario",           sistema.actualizar_usuario),
        "5": ("Eliminar usuario",             sistema.eliminar_usuario),
        "6": ("Mostrar usuarios activos",     sistema.mostrar_activos),
        "7": ("Contar usuarios por rol",      sistema.contar_roles),
        "8": ("Exportar usuarios a archivo",  sistema.guardar_archivo),
        "0": ("Salir",                        None),
    }

    while True:
        print("\n" + "═" * 52)
        print("         SISTEMA DE GESTIÓN DE USUARIOS")
        print("═" * 52)
        for clave, (descripcion, _) in opciones.items():
            print(f"  {clave}. {descripcion}")
        print("═" * 52)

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