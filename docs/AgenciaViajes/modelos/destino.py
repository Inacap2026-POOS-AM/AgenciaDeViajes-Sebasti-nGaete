# Clase Destino: operaciones CRUD sobre la tabla destino
import sqlite3
from modelos.base_datos import conectar


class Destino:
    def __init__(self, id_destino, nombre, pais, descripcion, costo, id_administrador=None):
        self.id_destino = id_destino
        self.nombre = nombre
        self.pais = pais
        self.descripcion = descripcion
        self.costo = costo
        self.id_administrador = id_administrador

    def registrar(self):
        conexion = conectar()
        cursor = conexion.execute("INSERT INTO destino (id_administrador, nombre, pais, descripcion, costo) VALUES (?, ?, ?, ?, ?)", (self.id_administrador, self.nombre, self.pais, self.descripcion, self.costo))
        self.id_destino = cursor.lastrowid
        conexion.commit()
        conexion.close()
        return True

    def modificar(self):
        conexion = conectar()
        cursor = conexion.execute("UPDATE destino SET nombre = ?, pais = ?, descripcion = ?, costo = ? WHERE id_destino = ?", (self.nombre, self.pais, self.descripcion, self.costo, self.id_destino))
        conexion.commit()
        conexion.close()
        return cursor.rowcount > 0

    def eliminar(self):
        # Si el destino está en algún paquete, la base de datos no deja eliminarlo (clave foránea)
        conexion = conectar()
        try:
            cursor = conexion.execute("DELETE FROM destino WHERE id_destino = ?", (self.id_destino,))
            conexion.commit()
            return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            return False
        finally:
            conexion.close()

    @staticmethod
    def listar():
        conexion = conectar()
        filas = conexion.execute("SELECT * FROM destino ORDER BY id_destino").fetchall()
        conexion.close()
        return [Destino(f["id_destino"], f["nombre"], f["pais"], f["descripcion"], f["costo"], f["id_administrador"]) for f in filas]

    @staticmethod
    def buscar(id_destino):
        conexion = conectar()
        f = conexion.execute("SELECT * FROM destino WHERE id_destino = ?", (id_destino,)).fetchone()
        conexion.close()
        if f is None:
            return None
        return Destino(f["id_destino"], f["nombre"], f["pais"], f["descripcion"], f["costo"], f["id_administrador"])

    @staticmethod
    def esta_en_paquete(id_destino):
        conexion = conectar()
        f = conexion.execute("SELECT COUNT(*) AS total FROM paquete_destino WHERE id_destino = ?", (id_destino,)).fetchone()
        conexion.close()
        return f["total"] > 0

    def __str__(self):
        return f"[{self.id_destino}] {self.nombre} ({self.pais}) - ${self.costo} - {self.descripcion}"
