# Casos de uso

## Actores

| Actor | Qué viene a hacer |
|-------|-------------------|
| Administrador | Gestiona los destinos y los paquetes turísticos, y administra el sistema |
| Cliente | Se registra, ingresa al sistema, consulta paquetes, calcula costos, reserva y revisa su historial de reservas |

## Diagrama

![Diagrama de casos de uso](img/casos_de_uso.png)

## Trazabilidad

| Caso de uso | Actor | RF que cubre |
|-------------|-------|--------------|
| CU-01 Registrar destino | Administrador | RF-01, RF-02 |
| CU-02 Modificar destino | Administrador | RF-01, RF-03 |
| CU-03 Eliminar destino | Administrador | RF-01, RF-04 |
| CU-04 Listar destinos | Administrador, Cliente | RF-05 |
| CU-05 Crear paquete | Administrador | RF-06, RF-07, RF-08, RF-09 |
| CU-06 Consultar disponibilidad de paquetes | Cliente | RF-10 |
| CU-07 Calcular costo de paquete | Cliente | RF-11 |
| CU-08 Registrarse | Cliente | RF-13 |
| CU-09 Iniciar sesión | Cliente, Administrador | RF-14 |
| CU-10 Reservar paquete | Cliente | RF-12, RF-15, RF-16 |
| CU-11 Consultar historial de reservas | Cliente | RF-12, RF-17 |
| CU-12 Administrar sistema | Administrador | RF-18 |