# Clase abstracta Usuario: de ella heredan Cliente y Administrador
from abc import ABC, abstractmethod
from modelos.seguridad import verificar_contrasena


class Usuario(ABC):
    def __init__(self, id_usuario, nombre, correo, contrasena_hash):
        self._id_usuario = id_usuario
        self._nombre = nombre
        self._correo = correo
        self.__contrasena_hash = contrasena_hash

    @property
    def id_usuario(self):
        return self._id_usuario

    @property
    def nombre(self):
        return self._nombre

    @property
    def correo(self):
        return self._correo

    def iniciar_sesion(self, contrasena):
        return verificar_contrasena(contrasena, self.__contrasena_hash)

    @abstractmethod
    def mostrar_menu(self):
        pass
