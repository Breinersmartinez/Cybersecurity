# Fundamentos de redes

Conceptos básicos de redes explicados de forma sencilla, con su relación con la
ciberseguridad y comandos para practicar. Es la base para entender los módulos
de `AP_Cybersecurity`, `Cybersecurity Fundamentals` y `pentest-lab`.

## Contenido

| Documento | De qué va |
|---|---|
| [`01-nodos-y-tipos-de-red.md`](01-nodos-y-tipos-de-red.md) | Qué es una red, nodos, LAN, WAN, Internet y topologías |
| [`02-direcciones-ip-y-mac.md`](02-direcciones-ip-y-mac.md) | IPv4, IPv6, IP pública y privada, máscara, gateway, MAC y ARP |
| [`03-puertos.md`](03-puertos.md) | Qué es un puerto, rangos, puertos comunes y estados |
| [`04-protocolos-tcp-udp.md`](04-protocolos-tcp-udp.md) | Qué es un protocolo, TCP, UDP y el three-way handshake |
| [`05-dns-y-dhcp.md`](05-dns-y-dhcp.md) | Cómo funciona el DNS, tipos de registros y el proceso DORA de DHCP |
| [`06-dispositivos-de-red.md`](06-dispositivos-de-red.md) | Switch, router, firewall, access point, IDS/IPS y más |
| [`07-modelos-osi-y-tcp-ip.md`](07-modelos-osi-y-tcp-ip.md) | Las 7 capas de OSI, las 4 de TCP/IP y la encapsulación |
| [`08-ejemplo-peticion-web.md`](08-ejemplo-peticion-web.md) | Paso a paso de lo que pasa al abrir una página web |

## Orden recomendado

Léelos en orden del 01 al 08. El último junta todos los conceptos en un solo ejemplo.

## Idea general en una frase

> Una red es un grupo de dispositivos conectados para compartir información.
> Funciona como un sistema de correo: cada paquete lleva una dirección de origen
> y otra de destino, y la red lo lleva de un lado al otro.

## Glosario rápido

| Término | Definición corta |
|---|---|
| **Nodo** | Cualquier equipo conectado a la red |
| **LAN / WAN** | Red local / red de larga distancia |
| **IP** | Dirección lógica de un equipo en la red |
| **MAC** | Identificador físico de la tarjeta de red |
| **Puerto** | Número que identifica un servicio dentro de un equipo |
| **Protocolo** | Reglas para comunicarse |
| **TCP** | Transporte confiable y ordenado |
| **UDP** | Transporte rápido sin garantía de entrega |
| **DNS** | Traduce nombres a direcciones IP |
| **DHCP** | Asigna IP automáticamente |
| **Switch** | Conecta equipos de la misma red (usa MAC) |
| **Router** | Conecta redes distintas (usa IP) |
| **Firewall** | Filtra el tráfico permitido y bloqueado |
| **NAT** | Traduce IP privadas a una IP pública |
| **ARP** | Encuentra la MAC a partir de una IP |

> Los comandos de escaneo (`nmap`, `tcpdump`) úsalos solo en tu propia red o en
> tu laboratorio, nunca en redes ajenas sin autorización.
