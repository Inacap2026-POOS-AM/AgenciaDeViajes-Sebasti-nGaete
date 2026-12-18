# Implementación — Pasos 4 y 5

## Cómo ejecutar

```
pip install -r requirements.txt
python main.py
```

En la primera ejecución el sistema pide crear al administrador (no hay contraseña fija en el código). La base de datos `agencia_viajes.db` y la clave `clave.key` se crean solas.

## Estructura

| Archivo | Contenido |
|---|---|
| main.py | Menú principal (iniciar sesión, registrarse, salir) |
| autenticacion.py | Registro, búsqueda de usuario e inicio de sesión (3 intentos) |
| modelos/usuario.py | Clase abstracta Usuario |
| modelos/cliente.py, administrador.py | Subclases con sus menús |
| modelos/destino.py, paquete.py, reserva.py | Clases del dominio con su acceso a la base de datos |
| modelos/base_datos.py | Conexión SQLite y creación de las 5 tablas |
| modelos/seguridad.py | bcrypt (contraseñas) y Fernet (datos sensibles) |
| modelos/validaciones.py | Validación de lo que ingresa el usuario |

## Paso 4 — Trazabilidad con el modelo UML

| Clase UML | Implementación | Diferencia con el UML |
|---|---|---|
| Usuario (abstracta) | `iniciar_sesion(contrasena)`, `mostrar_menu()` abstracto | Ninguna |
| Cliente | `registrar`, `reservar`, `consultar_historial`, `mostrar_menu` | `registrar(contrasena)` recibe la contraseña en texto para hashearla |
| Administrador | `gestionar_destinos`, `gestionar_paquetes`, `administrar_sistema`, `mostrar_menu` | Ninguna |
| Destino | `registrar`, `modificar`, `eliminar`, `listar` | `listar` es método estático |
| PaqueteTuristico | `crear`, `agregar_destino`, `hay_cupos`, `descontar_cupo`, `calcular_costo` | `descontar_cupo` acepta una conexión opcional para ir dentro de la transacción de la reserva |
| Reserva | `confirmar`, `guardar`, `obtener_resumen` | Ninguna |

Pilares de POO usados: herencia (Usuario → Cliente/Administrador), abstracción (`@abstractmethod`), encapsulamiento (`_atributos` protegidos y `__contrasena_hash` privado) y polimorfismo (`mostrar_menu` distinto en cada subclase).

## Paso 4 — Requerimientos cubiertos

| RF | Dónde se implementa |
|---|---|
| RF-01 a RF-05 (destinos) | `Destino` + `Administrador.gestionar_destinos` + `Cliente._ver_destinos` |
| RF-06 a RF-09 (crear paquete, destinos, fechas, costos) | `PaqueteTuristico.crear` + `Administrador._crear_paquete` |
| RF-10 (disponibilidad) | `Cliente._ver_paquetes` (muestra cupos o "NO DISPONIBLE") |
| RF-11 (calcular costo) | `calcular_costo` y `calcular_costo_destinos` |
| RF-12, RF-15, RF-16 (reservas) | `Cliente.reservar` + `Reserva.guardar` (guarda en BD) |
| RF-17 (historial) | `Cliente.consultar_historial` (solo reservas del cliente con sesión) |
| RF-18 (sistema) | `Administrador.administrar_sistema` (usuarios, reservas, resumen) |

## Paso 5 — Seguridad

| RNF | Mecanismo |
|---|---|
| RNF-01 Autenticar | `Usuario.iniciar_sesion` con `bcrypt.checkpw`; máximo 3 intentos; mismo mensaje si falla correo o contraseña |
| RNF-02 Validar datos | `validaciones.py`: correo con formato, contraseña mínimo 8 con letra y número, fechas `AAAA-MM-DD`, números no negativos, textos no vacíos |
| RNF-03 Proteger credenciales | La contraseña se guarda como hash bcrypt con salt (`$2b$12$...`) |
| RNF-04 Proteger datos sensibles | El correo se guarda encriptado con Fernet (librería `cryptography`); la clave está en `clave.key`, fuera de la BD |

Otras medidas: consultas SQL parametrizadas (`?`) contra inyección SQL, claves foráneas activadas, restricciones `CHECK` en la BD, el administrador se crea en la primera ejecución sin contraseña escrita en el código, y el cliente no tiene acceso a las opciones de administrador porque cada rol tiene su propio menú.

Librerías: `bcrypt` y `cryptography`, instaladas desde PyPI (repositorio oficial).

## imagen de QR que no tiene nada que ver

![imagenQR](modelos/imagengen.png)