# Clase Administrador: gestiona destinos, paquetes y el sistema
from modelos.usuario import Usuario
from modelos.base_datos import conectar
from modelos.seguridad import desencriptar_dato
from modelos.destino import Destino
from modelos.paquete import PaqueteTuristico
from modelos.validaciones import pedir_texto, pedir_entero, pedir_fecha


class Administrador(Usuario):
    def mostrar_menu(self):
        while True:
            print("\n=== MENÚ ADMINISTRADOR ===")
            print("1. Gestionar destinos")
            print("2. Gestionar paquetes")
            print("3. Administrar sistema")
            print("0. Cerrar sesión")
            opcion = input("Opción: ").strip()
            if opcion == "1":
                self.gestionar_destinos()
            elif opcion == "2":
                self.gestionar_paquetes()
            elif opcion == "3":
                self.administrar_sistema()
            elif opcion == "0":
                print("Sesión cerrada.")
                return
            else:
                print("Opción no válida.")

    def gestionar_destinos(self):
        while True:
            print("\n--- Destinos ---")
            print("1. Registrar destino")
            print("2. Modificar destino")
            print("3. Eliminar destino")
            print("4. Listar destinos")
            print("0. Volver")
            opcion = input("Opción: ").strip()
            if opcion == "1":
                nombre = pedir_texto("Nombre: ")
                pais = pedir_texto("País: ")
                descripcion = pedir_texto("Descripción: ")
                costo = pedir_entero("Costo: ")
                destino = Destino(None, nombre, pais, descripcion, costo, self._id_usuario)
                destino.registrar()
                print("Destino registrado correctamente.")
            elif opcion == "2":
                destino = self._elegir_destino()
                if destino is not None:
                    destino.nombre = pedir_texto(f"Nombre ({destino.nombre}): ")
                    destino.pais = pedir_texto(f"País ({destino.pais}): ")
                    destino.descripcion = pedir_texto(f"Descripción ({destino.descripcion}): ")
                    destino.costo = pedir_entero(f"Costo ({destino.costo}): ")
                    destino.modificar()
                    print("Destino modificado correctamente.")
            elif opcion == "3":
                destino = self._elegir_destino()
                if destino is not None:
                    confirmar = input(f"¿Seguro que desea eliminar '{destino.nombre}'? (s/n): ").strip().lower()
                    if confirmar != "s":
                        print("Eliminación cancelada.")
                    elif destino.eliminar():
                        print("Destino eliminado correctamente.")
                    else:
                        print("No se pudo eliminar: el destino pertenece a un paquete.")
            elif opcion == "4":
                destinos = Destino.listar()
                if len(destinos) == 0:
                    print("No hay destinos registrados.")
                for d in destinos:
                    print(d)
            elif opcion == "0":
                return
            else:
                print("Opción no válida.")

    def _elegir_destino(self):
        destinos = Destino.listar()
        if len(destinos) == 0:
            print("No hay destinos registrados.")
            return None
        for d in destinos:
            print(d)
        destino = Destino.buscar(pedir_entero("ID del destino: "))
        if destino is None:
            print("Error: el destino no existe.")
        return destino

    def gestionar_paquetes(self):
        while True:
            print("\n--- Paquetes ---")
            print("1. Crear paquete")
            print("2. Listar paquetes")
            print("0. Volver")
            opcion = input("Opción: ").strip()
            if opcion == "1":
                self._crear_paquete()
            elif opcion == "2":
                paquetes = PaqueteTuristico.listar()
                if len(paquetes) == 0:
                    print("No hay paquetes registrados.")
                for p in paquetes:
                    print(p)
            elif opcion == "0":
                return
            else:
                print("Opción no válida.")

    def _crear_paquete(self):
        destinos = Destino.listar()
        if len(destinos) < 2:
            print("Se necesitan al menos 2 destinos registrados para crear un paquete.")
            return
        nombre = pedir_texto("Nombre del paquete: ")
        fecha_inicio = pedir_fecha("Fecha de inicio (AAAA-MM-DD): ")
        fecha_termino = pedir_fecha("Fecha de término (AAAA-MM-DD): ")
        while fecha_termino < fecha_inicio:
            print("Error: la fecha de término no puede ser anterior a la de inicio.")
            fecha_termino = pedir_fecha("Fecha de término (AAAA-MM-DD): ")
        costo_base = pedir_entero("Costo base del paquete: ")
        cupos = pedir_entero("Cupos disponibles: ")
        paquete = PaqueteTuristico(None, nombre, fecha_inicio, fecha_termino, costo_base, cupos, self._id_usuario)
        for d in destinos:
            print(d)
        print("Ingrese los ID de los destinos del paquete (0 para terminar).")
        while True:
            id_destino = pedir_entero("ID destino: ")
            if id_destino == 0:
                break
            destino = Destino.buscar(id_destino)
            if destino is None:
                print("Ese destino no existe.")
            elif any(d.id_destino == id_destino for d in paquete.destinos):
                print("Ese destino ya fue agregado.")
            else:
                paquete.agregar_destino(destino)
        if paquete.crear():
            print("Paquete creado correctamente.")
            print(paquete)
        else:
            print("Error: un paquete necesita 2 o más destinos. No se guardó.")

    def administrar_sistema(self):
        while True:
            print("\n--- Administración del sistema ---")
            print("1. Ver usuarios registrados")
            print("2. Ver todas las reservas")
            print("3. Ver resumen del sistema")
            print("0. Volver")
            opcion = input("Opción: ").strip()
            conexion = conectar()
            if opcion == "1":
                for u in conexion.execute("SELECT id_usuario, nombre, correo, rol FROM usuario ORDER BY id_usuario").fetchall():
                    print(f"[{u['id_usuario']}] {u['nombre']} | {desencriptar_dato(u['correo'])} | {u['rol']}")
            elif opcion == "2":
                filas = conexion.execute("SELECT r.id_reserva, u.nombre AS cliente, p.nombre AS paquete, r.fecha_reserva, r.costo_total FROM reserva r JOIN usuario u ON r.id_cliente = u.id_usuario JOIN paquete_turistico p ON r.id_paquete = p.id_paquete ORDER BY r.id_reserva").fetchall()
                if len(filas) == 0:
                    print("No hay reservas registradas.")
                for r in filas:
                    print(f"Reserva N°{r['id_reserva']} | {r['cliente']} | {r['paquete']} | {r['fecha_reserva']} | ${r['costo_total']}")
            elif opcion == "3":
                for tabla, etiqueta in [("usuario", "Usuarios"), ("destino", "Destinos"), ("paquete_turistico", "Paquetes"), ("reserva", "Reservas")]:
                    total = conexion.execute(f"SELECT COUNT(*) AS total FROM {tabla}").fetchone()["total"]
                    print(f"{etiqueta}: {total}")
            elif opcion == "0":
                conexion.close()
                return
            else:
                print("Opción no válida.")
            conexion.close()
