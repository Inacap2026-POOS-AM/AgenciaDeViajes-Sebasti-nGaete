# Funciones de seguridad: hash de contraseñas (bcrypt) y encriptación de datos sensibles (Fernet)
import os
import bcrypt
from cryptography.fernet import Fernet

RUTA_CLAVE = "clave.key"


def hashear_contrasena(contrasena):
    # bcrypt agrega un "salt" aleatorio, por eso dos hashes de la misma clave son distintos
    return bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verificar_contrasena(contrasena, contrasena_hash):
    try:
        return bcrypt.checkpw(contrasena.encode("utf-8"), contrasena_hash.encode("utf-8"))
    except ValueError:
        return False


def _cargar_clave():
    # La clave se crea una sola vez y se guarda en un archivo aparte de la base de datos
    if not os.path.exists(RUTA_CLAVE):
        with open(RUTA_CLAVE, "wb") as archivo:
            archivo.write(Fernet.generate_key())
    with open(RUTA_CLAVE, "rb") as archivo:
        return archivo.read()


def encriptar_dato(texto):
    return Fernet(_cargar_clave()).encrypt(texto.encode("utf-8")).decode("utf-8")


def desencriptar_dato(texto_encriptado):
    return Fernet(_cargar_clave()).decrypt(texto_encriptado.encode("utf-8")).decode("utf-8")
