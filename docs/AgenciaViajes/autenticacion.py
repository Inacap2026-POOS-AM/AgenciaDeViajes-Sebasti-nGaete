# Registro, búsqueda e inicio de sesión de usuarios
from modelos.base_datos import conectar
from modelos.seguridad import encriptar_dato, desencriptar_dato, hashear_contrasena
from modelos.cliente import Cliente
from modelos.administrador import Administrador
from modelos.validaciones import pedir_texto, pedir_correo, contrasena_valida
from getpass import getpass

MAX_INTENTOS = 3


def _crear_objeto(fila, correo):
    if fila["rol"] == "administrador":
        return Administrador(fila["id_usuario"], fila["nombre"], correo, fila["contrasena_hash"])
    return Cliente(fila["id_usuario"], fila["nombre"], correo, fila["contrasena_hash"])


def buscar_usuario(correo):
    # El correo está encriptado en la base de datos, por eso se desencripta para comparar
    conexion = conectar()
    filas = conexion.execute("SELECT * FROM usuario").fetchall()
    conexion.close()
    for fila in filas:
        if desencriptar_dato(fila["correo"]) == correo:
            return _crear_objeto(fila, correo)
    return None


def hay_administrador():
    conexion = conectar()
    fila = conexion.execute("SELECT COUNT(*) AS total FROM usuario WHERE rol = 'administrador'").fetchone()
    conexion.close()
    return fila["total"] > 0


def pedir_contrasena_nueva():
    while True:
        contrasena = getpass("Contraseña (mínimo 8 caracteres, con letras y números): ")
        if not contrasena_valida(contrasena):
            print("Error: la contraseña no cumple los requisitos.")
            continue
        if getpass("Repita la contraseña: ") != contrasena:
            print("Error: las contraseñas no coinciden.")
            continue
        return contrasena


def crear_administrador_inicial():
    # En la primera ejecución no hay administrador: se crea uno pidiendo sus datos (no hay clave fija en el código)
    print("=== Primera ejecución: creación del administrador ===")
    nombre = pedir_texto("Nombre: ")
    correo = pedir_correo("Correo: ")
    contrasena = pedir_contrasena_nueva()
    conexion = conectar()
    conexion.execute("INSERT INTO usuario (nombre, correo, contrasena_hash, rol) VALUES (?, ?, ?, 'administrador')", (nombre, encriptar_dato(correo), hashear_contrasena(contrasena)))
    conexion.commit()
    conexion.close()
    print("Administrador creado.")


def registrar_cliente():
    print("\n--- Registro de cliente ---")
    nombre = pedir_texto("Nombre: ")
    correo = pedir_correo("Correo: ")
    if buscar_usuario(correo) is not None:
        print("Error: ya existe un usuario con ese correo.")
        return
    contrasena = pedir_contrasena_nueva()
    cliente = Cliente(None, nombre, correo, "")
    cliente.registrar(contrasena)
    print("Registro exitoso. Ya puede iniciar sesión.")


def iniciar_sesion():
    print("\n--- Inicio de sesión ---")
    for intento in range(MAX_INTENTOS):
        correo = input("Correo: ").strip().lower()
        contrasena = getpass("Contraseña: ")
        usuario = buscar_usuario(correo)
        # Mismo mensaje si falla el correo o la contraseña, para no dar pistas
        if usuario is not None and usuario.iniciar_sesion(contrasena):
            print(f"Bienvenido/a, {usuario.nombre}.")
            return usuario
        print(f"Credenciales incorrectas. Intento {intento + 1} de {MAX_INTENTOS}.")
    print("Demasiados intentos fallidos.")
    return None
