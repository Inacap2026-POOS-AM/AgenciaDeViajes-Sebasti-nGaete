# Clase Cliente: se registra, consulta paquetes, calcula costos y reserva
from modelos.usuario import Usuario
from modelos.base_datos import conectar
from modelos.seguridad import hashear_contrasena, encriptar_dato
from modelos.destino import Destino
from modelos.paquete import PaqueteTuristico
from modelos.reserva import Reserva
from modelos.validaciones import pedir_entero


class Cliente(Usuario):
    def registrar(self, contrasena):
        # El correo se guarda encriptado y la contraseña como hash bcrypt
        conexion = conectar()
        cursor = conexion.execute("INSERT INTO usuario (nombre, correo, contrasena_hash, rol) VALUES (?, ?, ?, 'cliente')", (self._nombre, encriptar_dato(self._correo), hashear_contrasena(contrasena)))
        self._id_usuario = cursor.lastrowid
        conexion.commit()
        conexion.close()
        return True

    def reservar(self, paquete):
        # Flujo del BPMN: calcular costo, aceptar, verificar cupos, confirmar y guardar
        print(f"El costo total del paquete es ${paquete.calcular_costo()}")
        acepta = input("¿Acepta el costo y desea reservar? (s/n): ").strip().lower()
        if acepta != "s":
            print("Reserva cancelada por el cliente.")
            return None
        reserva = Reserva(None, self._id_usuario, paquete)
        if not reserva.confirmar() or not reserva.guardar():
            print("No se pudo reservar: el paquete no tiene cupos disponibles.")
            return None
        print("Reserva confirmada.")
        print(reserva.obtener_resumen())
        return reserva

    def consultar_historial(self):
        # Solo trae las reservas del cliente que inició sesión
        conexion = conectar()
        filas = conexion.execute("SELECT r.id_reserva, p.nombre, p.fecha_inicio, p.fecha_termino, r.fecha_reserva, r.costo_total FROM reserva r JOIN paquete_turistico p ON r.id_paquete = p.id_paquete WHERE r.id_cliente = ? ORDER BY r.id_reserva", (self._id_usuario,)).fetchall()
        conexion.close()
        return filas

    def mostrar_menu(self):
        while True:
            print("\n=== MENÚ CLIENTE ===")
            print("1. Ver destinos")
            print("2. Consultar disponibilidad de paquetes")
            print("3. Calcular costo según destinos")
            print("4. Reservas")
            print("0. Cerrar sesión")
            opcion = input("Opción: ").strip()
            if opcion == "1":
                self._ver_destinos()
            elif opcion == "2":
                self._ver_paquetes()
            elif opcion == "3":
                self._calcular_costo_destinos()
            elif opcion == "4":
                self._menu_reservas()
            elif opcion == "0":
                print("Sesión cerrada.")
                return
            else:
                print("Opción no válida.")

    def _ver_destinos(self):
        destinos = Destino.listar()
        if len(destinos) == 0:
            print("No hay destinos registrados.")
        for destino in destinos:
            print(destino)

    def _ver_paquetes(self):
        paquetes = PaqueteTuristico.listar()
        if len(paquetes) == 0:
            print("No hay paquetes registrados.")
        for paquete in paquetes:
            print(paquete)

    def _calcular_costo_destinos(self):
        destinos = Destino.listar()
        if len(destinos) == 0:
            print("No hay destinos registrados.")
            return
        for destino in destinos:
            print(destino)
        elegidos = []
        print("Ingrese los ID de los destinos (0 para terminar).")
        while True:
            id_destino = pedir_entero("ID destino: ")
            if id_destino == 0:
                break
            destino = Destino.buscar(id_destino)
            if destino is None:
                print("Ese destino no existe.")
            elif destino in elegidos:
                print("Ese destino ya fue elegido.")
            else:
                elegidos.append(destino)
        if len(elegidos) == 0:
            print("Error: debe elegir al menos un destino.")
            return
        print(f"Costo total de los destinos elegidos: ${PaqueteTuristico.calcular_costo_destinos(elegidos)}")

    def _menu_reservas(self):
        while True:
            print("\n--- Reservas ---")
            print("1. Reservar un paquete")
            print("2. Ver mi historial de reservas")
            print("0. Volver")
            opcion = input("Opción: ").strip()
            if opcion == "1":
                self._ver_paquetes()
                id_paquete = pedir_entero("ID del paquete a reservar: ")
                paquete = PaqueteTuristico.buscar(id_paquete)
                if paquete is None:
                    print("Ese paquete no existe.")
                elif not paquete.hay_cupos():
                    print("El paquete no está disponible (sin cupos).")
                else:
                    self.reservar(paquete)
            elif opcion == "2":
                historial = self.consultar_historial()
                if len(historial) == 0:
                    print("Aún no tienes reservas.")
                for r in historial:
                    print(f"Reserva N°{r['id_reserva']} | {r['nombre']} | Viaje: {r['fecha_inicio']} a {r['fecha_termino']} | Reservado el {r['fecha_reserva']} | ${r['costo_total']}")
            elif opcion == "0":
                return
            else:
                print("Opción no válida.")
