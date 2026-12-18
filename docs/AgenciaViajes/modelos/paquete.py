# Clase PaqueteTuristico: un paquete incluye 2 o más destinos
from datetime import date
from modelos.base_datos import conectar
from modelos.destino import Destino


class PaqueteTuristico:
    def __init__(self, id_paquete, nombre, fecha_inicio, fecha_termino, costo_base, cupos, id_administrador=None):
        self.id_paquete = id_paquete
        self.nombre = nombre
        self.fecha_inicio = fecha_inicio
        self.fecha_termino = fecha_termino
        self.costo_base = costo_base
        self.cupos = cupos
        self.id_administrador = id_administrador
        self.destinos = []

    def agregar_destino(self, destino):
        self.destinos.append(destino)

    def crear(self):
        # Reglas: mínimo 2 destinos, fecha de término posterior al inicio, costo y cupos no negativos
        if len(self.destinos) < 2:
            return False
        if self.fecha_termino < self.fecha_inicio:
            return False
        if self.costo_base < 0 or self.cupos < 0:
            return False
        conexion = conectar()
        cursor = conexion.execute("INSERT INTO paquete_turistico (id_administrador, nombre, fecha_inicio, fecha_termino, costo_base, cupos) VALUES (?, ?, ?, ?, ?, ?)", (self.id_administrador, self.nombre, self.fecha_inicio.isoformat(), self.fecha_termino.isoformat(), self.costo_base, self.cupos))
        self.id_paquete = cursor.lastrowid
        for destino in self.destinos:
            conexion.execute("INSERT INTO paquete_destino (id_paquete, id_destino) VALUES (?, ?)", (self.id_paquete, destino.id_destino))
        conexion.commit()
        conexion.close()
        return True

    def hay_cupos(self):
        return self.cupos > 0

    def descontar_cupo(self, conexion=None):
        # Si recibe una conexión, no hace commit: lo hace quien la creó (así la reserva queda en una sola transacción)
        propia = conexion is None
        if propia:
            conexion = conectar()
        cursor = conexion.execute("UPDATE paquete_turistico SET cupos = cupos - 1 WHERE id_paquete = ? AND cupos > 0", (self.id_paquete,))
        if propia:
            conexion.commit()
            conexion.close()
        if cursor.rowcount > 0:
            self.cupos -= 1
            return True
        return False

    def calcular_costo(self):
        return self.costo_base + sum(d.costo for d in self.destinos)

    @staticmethod
    def calcular_costo_destinos(destinos):
        return sum(d.costo for d in destinos)

    @staticmethod
    def _desde_fila(f):
        paquete = PaqueteTuristico(f["id_paquete"], f["nombre"], date.fromisoformat(f["fecha_inicio"]), date.fromisoformat(f["fecha_termino"]), f["costo_base"], f["cupos"], f["id_administrador"])
        conexion = conectar()
        ids = conexion.execute("SELECT id_destino FROM paquete_destino WHERE id_paquete = ?", (paquete.id_paquete,)).fetchall()
        conexion.close()
        for fila in ids:
            paquete.agregar_destino(Destino.buscar(fila["id_destino"]))
        return paquete

    @staticmethod
    def listar():
        conexion = conectar()
        filas = conexion.execute("SELECT * FROM paquete_turistico ORDER BY id_paquete").fetchall()
        conexion.close()
        return [PaqueteTuristico._desde_fila(f) for f in filas]

    @staticmethod
    def buscar(id_paquete):
        conexion = conectar()
        f = conexion.execute("SELECT * FROM paquete_turistico WHERE id_paquete = ?", (id_paquete,)).fetchone()
        conexion.close()
        if f is None:
            return None
        return PaqueteTuristico._desde_fila(f)

    def __str__(self):
        nombres = ", ".join(d.nombre for d in self.destinos)
        estado = f"{self.cupos} cupos" if self.hay_cupos() else "NO DISPONIBLE"
        return f"[{self.id_paquete}] {self.nombre} | {self.fecha_inicio} a {self.fecha_termino} | Destinos: {nombres} | Costo: ${self.calcular_costo()} | {estado}"
