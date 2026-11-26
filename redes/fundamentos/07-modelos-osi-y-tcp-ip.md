# 07 - Modelos por capas: OSI y TCP/IP

## ¿Por qué capas?

Comunicar dos equipos es un trabajo complejo, así que se divide en **capas**.
Cada capa resuelve una parte del problema y le da servicio a la capa de arriba.
Así, por ejemplo, el navegador no necesita saber si estás usando Wi‑Fi o cable.

## Modelo OSI (7 capas)

Es un modelo **teórico** que sirve para estudiar y para diagnosticar problemas.

| # | Capa | Qué hace | Ejemplos | Unidad de datos |
|---|---|---|---|---|
| 7 | **Aplicación** | Servicios que usa el usuario | HTTP, DNS, SMTP, SSH | Datos |
| 6 | **Presentación** | Formato, cifrado y compresión | TLS/SSL, JPEG, UTF‑8 | Datos |
| 5 | **Sesión** | Abre, mantiene y cierra sesiones | RPC, NetBIOS | Datos |
| 4 | **Transporte** | Entrega de extremo a extremo y puertos | TCP, UDP | Segmento / Datagrama |
| 3 | **Red** | Direccionamiento IP y enrutamiento | IP, ICMP, routers | Paquete |
| 2 | **Enlace de datos** | Entrega dentro de la red local con MAC | Ethernet, Wi‑Fi, ARP, switches | Trama |
| 1 | **Física** | Bits por el medio físico | Cables, fibra, ondas de radio | Bits |

> **Truco para recordarlas (de la 1 a la 7):** *"**F**ui **E**n **R**ed **T**odo el
> **S**ábado **P**ara **A**prender"* → Física, Enlace, Red, Transporte, Sesión,
> Presentación, Aplicación.

## Modelo TCP/IP (4 capas)

Es el modelo **práctico**, el que realmente usa Internet. Junta varias capas de OSI.

| Capa TCP/IP | Capas OSI que agrupa | Ejemplos |
|---|---|---|
| **Aplicación** | 7, 6 y 5 | HTTP, HTTPS, DNS, DHCP, SSH, FTP |
| **Transporte** | 4 | TCP, UDP |
| **Internet** | 3 | IP, ICMP |
| **Acceso a la red** | 2 y 1 | Ethernet, Wi‑Fi, ARP |

## Encapsulación

Cuando envías datos, cada capa le añade su propio **encabezado** (como meter una
carta en sobres cada vez más grandes):

```text
Aplicación:   [ Datos HTTP ]
Transporte:   [ TCP: puertos | Datos HTTP ]
Red:          [ IP: direcciones IP | TCP | Datos ]
Enlace:       [ Ethernet: MAC | IP | TCP | Datos | FCS ]
Física:       0101101001...
```

El receptor hace el proceso inverso (**desencapsulación**): quita cada sobre
hasta llegar a los datos.

## Relación con ciberseguridad

Cada capa tiene sus propios ataques y defensas:

| Capa | Ataque típico | Defensa |
|---|---|---|
| 7 - Aplicación | Inyección SQL, XSS, phishing | WAF, validación de entradas, formación |
| 4 - Transporte | SYN flood, escaneo de puertos | Firewall, rate limiting |
| 3 - Red | IP spoofing, ataques ICMP | ACL, filtrado anti-spoofing |
| 2 - Enlace | ARP spoofing, MAC flooding | DHCP snooping, port security |
| 1 - Física | Robo o conexión no autorizada de cables | Seguridad física, control de acceso |

Pensar por capas ayuda a diagnosticar: *"¿el cable está conectado? (1) ¿tengo
IP? (3) ¿el puerto responde? (4) ¿la aplicación funciona? (7)"*.

## Resumen

- OSI tiene 7 capas y es el modelo de estudio. TCP/IP tiene 4 y es el que se usa en la práctica.
- Cada capa añade un encabezado al enviar (encapsulación) y lo quita al recibir.
- Cada capa tiene ataques y defensas propios.
