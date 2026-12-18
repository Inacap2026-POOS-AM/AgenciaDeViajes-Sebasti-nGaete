# Clase Reserva: une a un cliente con un paquete y se guarda en la base de datos
from datetime import date
from modelos.base_datos import conectar


class Reserva:
    def __init__(self, id_reserva, id_cliente, paquete, fecha_reserva=None, costo_total=None):
        self.id_reserva = id_reserva
        self.id_cliente = id_cliente
        self.paquete = paquete
        self.fecha_reserva = fecha_reserva if fecha_reserva else date.today()
        self.costo_total = costo_total if costo_total is not None else paquete.calcular_costo()

    def confirmar(self):
        # Solo se confirma si el paquete todavía tiene cupos
        return self.paquete.hay_cupos()

    def guardar(self):
        # La reserva y el descuento del cupo se hacen en una sola transacción
        conexion = conectar()
        try:
            if not self.paquete.descontar_cupo(conexion):
                conexion.rollback()
                return False
            cursor = conexion.execute("INSERT INTO reserva (id_cliente, id_paquete, fecha_reserva, costo_total) VALUES (?, ?, ?, ?)", (self.id_cliente, self.paquete.id_paquete, self.fecha_reserva.isoformat(), self.costo_total))
            self.id_reserva = cursor.lastrowid
            conexion.commit()
            return True
        except Exception:
            conexion.rollback()
            return False
        finally:
            conexion.close()

    def obtener_resumen(self):
        return f"Reserva N°{self.id_reserva} | Paquete: {self.paquete.nombre} | Viaje: {self.paquete.fecha_inicio} a {self.paquete.fecha_termino} | Fecha de reserva: {self.fecha_reserva} | Total: ${self.costo_total}"
