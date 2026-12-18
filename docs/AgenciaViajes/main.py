# Sistema de Agencia de Viajes "Viajes Aventura"
from modelos.base_datos import crear_tablas
from autenticacion import hay_administrador, crear_administrador_inicial, registrar_cliente, iniciar_sesion


def main():
    crear_tablas()
    if not hay_administrador():
        crear_administrador_inicial()
    while True:
        print("\n=== VIAJES AVENTURA ===")
        print("1. Iniciar sesión")
        print("2. Registrarse como cliente")
        print("0. Salir")
        opcion = input("Opción: ").strip()
        if opcion == "1":
            usuario = iniciar_sesion()
            if usuario is not None:
                usuario.mostrar_menu()
        elif opcion == "2":
            registrar_cliente()
        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
