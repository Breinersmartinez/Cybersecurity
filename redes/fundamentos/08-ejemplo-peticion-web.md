# 08 - Ejemplo completo: ¿qué pasa cuando abres una página web?

Este ejemplo junta todos los conceptos anteriores. Imagina que escribes
`https://www.ejemplo.com` en el navegador.

## Paso a paso

### 0. Tu equipo ya está en la red (DHCP)

Al conectarte al Wi‑Fi, el **DHCP** del router te asignó una IP (ej.
`192.168.1.25`), una máscara, el gateway (`192.168.1.1`) y los servidores DNS.
→ Ver [05 - DNS y DHCP](05-dns-y-dhcp.md).

### 1. Se busca la IP del sitio (DNS)

El navegador no sabe qué es `www.ejemplo.com`, así que pregunta al **DNS**, que
responde con la IP del servidor, por ejemplo `93.184.216.34`.

### 2. Se busca la MAC del router (ARP)

El servidor está en otra red, así que el paquete debe ir primero al **gateway**.
Tu equipo usa **ARP** para conocer la MAC del router.
→ Ver [02 - Direcciones IP y MAC](02-direcciones-ip-y-mac.md).

### 3. Se abre una conexión TCP al puerto 443 (handshake)

Tu equipo elige un puerto de origen efímero (ej. `51432`) y hace el
**three-way handshake** (SYN, SYN‑ACK, ACK) con `93.184.216.34:443`.
→ Ver [03 - Puertos](03-puertos.md) y [04 - TCP y UDP](04-protocolos-tcp-udp.md).

### 4. Se cifra la comunicación (TLS)

Como es **HTTPS**, el navegador y el servidor negocian una conexión cifrada con
**TLS**. El servidor presenta su **certificado** para demostrar que es quien dice ser.

### 5. Se envía la petición HTTP

Por el canal cifrado, el navegador envía algo como:

```http
GET / HTTP/1.1
Host: www.ejemplo.com
```

### 6. Los paquetes viajan por Internet (routers)

El **router** de tu casa hace **NAT** (cambia tu IP privada por la pública) y
envía los paquetes al proveedor. Desde ahí, muchos **routers** los van
reenviando hasta llegar al servidor. En el camino pueden pasar por
**firewalls** que deciden si el tráfico está permitido.
→ Ver [06 - Dispositivos de red](06-dispositivos-de-red.md).

### 7. El servidor responde

El servidor procesa la petición y devuelve la página (`HTTP/1.1 200 OK` + HTML).
La respuesta recorre el camino inverso hasta tu equipo.

### 8. El navegador muestra la página

El navegador interpreta el HTML, pide las imágenes, el CSS y el JavaScript
(repitiendo muchos de estos pasos) y te muestra la página.

## Vista por capas

| Paso | Capa TCP/IP | Protocolo / concepto |
|---|---|---|
| Petición de la página | Aplicación | HTTP, TLS, DNS |
| Conexión y puertos | Transporte | TCP, puerto 443 |
| Enrutamiento por Internet | Internet | IP, routers, NAT |
| Entrega al router | Acceso a la red | Ethernet / Wi‑Fi, ARP, MAC |

→ Ver [07 - Modelos OSI y TCP/IP](07-modelos-osi-y-tcp-ip.md).

## ¿Dónde puede atacar alguien?

- **DNS falso:** te lleva a un sitio de phishing aunque escribas bien el nombre.
- **ARP spoofing** en la red local: alguien se pone en medio de tu tráfico.
- **Sin HTTPS:** cualquiera en el camino podría leer lo que envías.
- **Certificado inválido:** si el navegador avisa, puede ser un ataque *man-in-the-middle*.

## Para practicar

```bash
# Ver todo el proceso desde la terminal
dig www.ejemplo.com                  # Paso 1: DNS
curl -v https://www.ejemplo.com      # Pasos 3 a 7: TCP, TLS, petición y respuesta
traceroute www.ejemplo.com           # Paso 6: routers del camino
```

O abre **Wireshark**, carga una página y busca en orden: DNS → TCP SYN → TLS
Client Hello → datos cifrados.

## Resumen

Abrir una web usa **todo** lo visto: DHCP te da red, DNS encuentra la IP, ARP
encuentra el router, TCP abre la conexión en el puerto 443, TLS la cifra, los
routers llevan los paquetes y el servidor responde.
