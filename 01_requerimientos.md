# Requerimientos — Agencia de viajes

## Requerimientos funcionales

| ID | Módulo | Descripción | Prioridad | Criterio de aceptación |
|----|--------|-------------|-----------|------------------------|
| RF-01 | Destinos | El sistema debe permitir gestionar los destinos | Alta | Que el sistema permite gestionar los destinos a los usuarios |
| RF-02 | Destinos | El sistema debe permitir registrar nuevos destinos turísticos | Alta | El sistema permite agregar destinos turísticos |
| RF-03 | Destinos | El sistema debe permitir modificar información de destinos | Media | El sistema permite modificar la información de los destinos turísticos |
| RF-04 | Destinos | El sistema debe permitir eliminar destinos existentes | Media | El sistema permite eliminar destinos turísticos existentes |
| RF-05 | Destinos | El sistema debe permitir listar destinos disponibles | Alta | El sistema permite lista los destinos turísticos permitidos |
| RF-06 | Paquetes | El sistema debe permitir gestión de paquetes turísticos | Alta | El sistema permite gestionar los paquetes turísticos |
| RF-07 | Paquetes | El sistema debe permitir crear paquetes combinando múltiples destinos | Alta | El sistema permite la creación de paquetes combinando múltiples destinos turísticos |
| RF-08 | Paquetes | El sistema debe permitir definir fechas | Alta | El sistema permite definir las fechas de los paquetes |
| RF-09 | Paquetes | El sistema debe permitir definir costos asociados | Alta | El sistema permite definir los costos asociados a cada paquete |
| RF-10 | Paquetes | El sistema debe permitir consultar disponibilidad de paquetes | Alta | El sistema permite consultar la disponibilidad de los paquetes |
| RF-11 | Paquetes | El sistema debe permitir calcular costos en base a destinos seleccionados | Alta | El sistema permite calcular los costos en a base a los destinos seleccionados |
| RF-12 | Reservas | El sistema debe permitir gestión de reservas | Alta | El sistema permite gestionar las reservas |
| RF-13 | Reservas | El sistema debe permitir a usuarios registrarse | Alta | El sistema permite registrar usuarios |
| RF-14 | Reservas | El sistema debe permitir a usuarios auntentificarse | Alta | El sistema permite autentificar usuarios |
| RF-15 | Reservas | El sistema debe permitir realizar reservas de paquetes turísticos | Alta | El sistema permite realizar reservas de paquetes turísticos |
| RF-16 | Reservas | El sistema debe permitir almacenar reservas en base de datos | Alta | El sistema permite almacenar reservas en la base de datos |
| RF-17 | Reservas | El sistema debe permitir consultar historial de reservas | Media | El sistema permite consultar el historial de las reservasa |
| RF-18 | Sistema | El sistema debe permitir gestión de sistema | Media | El sistema permite gestionar el sistema |

## Requerimientos no funcionales

| ID | Atributo | Especificación | Prioridad | Cómo se verifica |
|----|----------|----------------|-----------|------------------|
| RNF-01 | Seguridad | El sistema debe autentificar el usuario al momento de ingresar | Alta | Que el sistema permita correctamente auntentificar a los usuarios cuando ingresen |
| RNF-02 | Persistencia | El sistema debe validar datos ingresados por el usuario | Alta | Que el sistema valide los datos que ingresan los usuarios para que esten en el sistema |
| RNF-03 | Seguridad | El sistema debe proteger credenciales | Alta | Que las credenciales esten encriptadas o protegidas de alguna otra forma |
| RNF-04 | Seguridad | El sistema debe proteger datos sensibles | Alta | Que los datos sensibles esten protegidos con encriptación por ejemplo |