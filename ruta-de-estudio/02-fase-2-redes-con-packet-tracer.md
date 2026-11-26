# 02 - Fase 2: redes con Packet Tracer

**Duración:** 6 a 8 semanas · **Horas:** unas 60 · **Cert relacionada:** CCNA (y la parte práctica de Network+)

Aquí pasas de "entiendo la teoría" a **configurar una red**. Packet Tracer es el
simulador gratuito de Cisco: solo necesitas una cuenta de Networking Academy
(<https://www.netacad.com>). Funciona en Windows, macOS y Linux.

Base teórica: tus notas de [`06-dispositivos-de-red`](../redes/fundamentos/06-dispositivos-de-red.md)
y [`04-subredes`](../redes/aplicadas/04-subredes.md), y los módulos de ACL y
firewalls de `AP_Cybersecurity/` (*Module 12: Firewall Technologies*,
*Module 13: Access Control Lists*) o su versión en español en
`Cybersecurity Fundamentals/` (módulos 14 y 15).

## Semana a semana

| Semana | Tema | Laboratorio en Packet Tracer |
|---|---|---|
| 1 | CLI de Cisco, modos, `show`, guardar configuración | Lab 1 |
| 2 | Switching, VLAN, trunks 802.1Q | Lab 2 |
| 3 | Routing entre VLAN (router-on-a-stick) | Lab 3 |
| 4 | Rutas estáticas y OSPF de área única | Lab 4 |
| 5 | DHCP y DNS en el router o en un servidor | Lab 5 |
| 6 | ACL estándar y extendidas | Lab 6 |
| 7 | NAT/PAT y seguridad de switch (port security, SSH en lugar de Telnet) | Lab 7 |
| 8 | Proyecto de la fase | Lab 8 |

Curso complementario gratuito con la misma secuencia: **CCNA: Introduction to
Networks** y **Switching, Routing and Wireless Essentials** en Networking
Academy (algunas instituciones los ofrecen como parte del pénsum; pregunta en tu
universidad).

## Laboratorios

1. **Primer switch:** pon nombre, contraseña de `enable` cifrada (`enable secret`), banner y guarda con `copy running-config startup-config`.
2. **VLAN:** un switch con VLAN 10 (`DESARROLLO`), 20 (`BASES-DE-DATOS`) y 99 (gestión). Comprueba que un PC de la 10 no hace `ping` a uno de la 20.
3. **Router-on-a-stick:** ahora sí deben comunicarse, pasando por el router. Usa `show ip route` y explica cada línea.
4. **Dos sedes:** dos routers unidos por un enlace `/30`. Primero con rutas estáticas, luego bórralas y usa OSPF. Compara las tablas.
5. **DHCP:** el router reparte IP en cada VLAN. Excluye las primeras 10 direcciones para servidores.
6. **ACL:** la VLAN de desarrollo solo puede llegar al servidor de base de datos por el puerto `5432`; todo lo demás, denegado. Verifica con `show access-lists` cuántos paquetes coinciden.
7. **NAT y endurecimiento:** PAT hacia una "Internet" simulada, SSH con usuario local, `port-security` con máximo 2 MAC en los puertos de acceso.
8. **Proyecto:** ver abajo.

## Proyecto de la fase: la red de una pequeña empresa de software

Diseña y configura en un solo archivo `.pkt`:

- Red `10.20.0.0/22` dividida con VLSM en: desarrollo (50 hosts), QA (20), servidores (10), invitados (30), gestión (5).
- Un servidor "app" (tu Spring Boot imaginario) y uno "db" (Postgres).
- Invitados solo salen a Internet; nunca ven la red interna.
- QA llega a la app por `8080`, pero no a la base de datos.
- Gestión es la única que entra por SSH a los equipos de red.

Entrega: el `.pkt`, una tabla de direccionamiento y un diagrama, todo en tu repo.

## Criterio para pasar a la fase 3

- [ ] Configuras VLAN, trunk y routing entre VLAN sin tutorial.
- [ ] Escribes una ACL extendida que permite un puerto y niega lo demás, y la aplicas en la interfaz y dirección correctas.
- [ ] Sabes diagnosticar con `ping`, `traceroute`, `show ip interface brief` y `show ip route`.

## Resumen

Packet Tracer convierte las notas de dispositivos y subredes en algo que puedes
romper y arreglar. Si después de esta fase te gusta más la parte de red que la
de seguridad, CCNA es una buena opción (ver [`09-certificaciones.md`](09-certificaciones.md)).
