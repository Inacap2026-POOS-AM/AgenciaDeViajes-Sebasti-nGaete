# Funciones para pedir y validar los datos que ingresa el usuario (RNF-02)
import re
from datetime import datetime


def correo_valido(correo):
    return re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", correo) is not None


def contrasena_valida(contrasena):
    # Mínimo 8 caracteres (bcrypt solo lee hasta 72 bytes), con al menos una letra y un número
    if len(contrasena) < 8 or len(contrasena.encode("utf-8")) > 72:
        return False
    tiene_letra = any(c.isalpha() for c in contrasena)
    tiene_numero = any(c.isdigit() for c in contrasena)
    return tiene_letra and tiene_numero


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Error: este dato no puede estar vacío.")


def pedir_entero(mensaje, minimo=0):
    while True:
        valor = input(mensaje).strip()
        try:
            numero = int(valor)
        except ValueError:
            print("Error: debe ingresar un número entero.")
            continue
        if numero < minimo:
            print(f"Error: el número no puede ser menor a {minimo}.")
            continue
        return numero


def pedir_fecha(mensaje):
    while True:
        valor = input(mensaje).strip()
        try:
            return datetime.strptime(valor, "%Y-%m-%d").date()
        except ValueError:
            print("Error: la fecha debe tener el formato AAAA-MM-DD.")


def pedir_correo(mensaje):
    while True:
        correo = input(mensaje).strip().lower()
        if correo_valido(correo):
            return correo
        print("Error: el correo no es válido.")
