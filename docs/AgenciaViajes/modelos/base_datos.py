# Conexión a la base de datos SQLite y creación de las tablas del modelo
import sqlite3

RUTA_BD = "agencia_viajes.db"


def conectar():
    conexion = sqlite3.connect(RUTA_BD)
    conexion.execute("PRAGMA foreign_keys = ON")
    conexion.row_factory = sqlite3.Row
    return conexion


def crear_tablas():
    conexion = conectar()
    conexion.execute("CREATE TABLE IF NOT EXISTS usuario (id_usuario INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, correo TEXT NOT NULL, contrasena_hash TEXT NOT NULL, rol TEXT NOT NULL CHECK (rol IN ('cliente', 'administrador')))")
    conexion.execute("CREATE TABLE IF NOT EXISTS destino (id_destino INTEGER PRIMARY KEY AUTOINCREMENT, id_administrador INTEGER NOT NULL, nombre TEXT NOT NULL, pais TEXT NOT NULL, descripcion TEXT NOT NULL, costo INTEGER NOT NULL CHECK (costo >= 0), FOREIGN KEY (id_administrador) REFERENCES usuario (id_usuario))")
    conexion.execute("CREATE TABLE IF NOT EXISTS paquete_turistico (id_paquete INTEGER PRIMARY KEY AUTOINCREMENT, id_administrador INTEGER NOT NULL, nombre TEXT NOT NULL, fecha_inicio TEXT NOT NULL, fecha_termino TEXT NOT NULL, costo_base INTEGER NOT NULL CHECK (costo_base >= 0), cupos INTEGER NOT NULL CHECK (cupos >= 0), FOREIGN KEY (id_administrador) REFERENCES usuario (id_usuario))")
    conexion.execute("CREATE TABLE IF NOT EXISTS paquete_destino (id_paquete INTEGER NOT NULL, id_destino INTEGER NOT NULL, PRIMARY KEY (id_paquete, id_destino), FOREIGN KEY (id_paquete) REFERENCES paquete_turistico (id_paquete), FOREIGN KEY (id_destino) REFERENCES destino (id_destino))")
    conexion.execute("CREATE TABLE IF NOT EXISTS reserva (id_reserva INTEGER PRIMARY KEY AUTOINCREMENT, id_cliente INTEGER NOT NULL, id_paquete INTEGER NOT NULL, fecha_reserva TEXT NOT NULL, costo_total INTEGER NOT NULL, FOREIGN KEY (id_cliente) REFERENCES usuario (id_usuario), FOREIGN KEY (id_paquete) REFERENCES paquete_turistico (id_paquete))")
    conexion.commit()
    conexion.close()
