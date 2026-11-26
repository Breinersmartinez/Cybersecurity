# 04 - Protocolos: TCP y UDP

## ¿Qué es un protocolo?

Un **protocolo** es un conjunto de reglas que define cómo se comunican dos
equipos: el formato de los mensajes, el orden en que se envían y qué hacer si
algo sale mal. Es como un idioma común.

Ejemplos: IP, TCP, UDP, HTTP, DNS, DHCP, SSH.

En la **capa de transporte** hay dos protocolos principales: **TCP** y **UDP**.

## TCP (Transmission Control Protocol)

TCP es **confiable y ordenado**. Es como una llamada telefónica: primero se
establece la conexión y luego se habla.

- **Orientado a conexión:** antes de enviar datos hace el *three-way handshake*.
- **Garantiza la entrega:** si un paquete se pierde, lo reenvía.
- **Mantiene el orden:** numera los paquetes y los reordena al llegar.
- **Control de flujo:** ajusta la velocidad para no saturar al receptor.

### El three-way handshake

```text
Cliente                      Servidor
   | ---- SYN ------------->  |   "¿Hablamos?"
   | <--- SYN-ACK ----------  |   "Sí, hablemos"
   | ---- ACK ------------->  |   "Perfecto, empiezo"
   |   (conexión establecida) |
```

Para cerrar la conexión se usan los mensajes **FIN** y **ACK**.

**Se usa en:** web (HTTP/HTTPS), correo, SSH, transferencia de archivos.

## UDP (User Datagram Protocol)

UDP es **rápido pero no garantiza la entrega**. Es como enviar postales: las
mandas y no sabes si llegaron ni en qué orden.

- **Sin conexión:** envía directamente, sin handshake.
- **No reenvía** paquetes perdidos ni los ordena.
- **Menos sobrecarga**, por lo que tiene menor latencia.

**Se usa en:** DNS, DHCP, streaming de video, videollamadas, juegos en línea, VoIP.
En estos casos es mejor perder un paquete que esperar a que se reenvíe.

## Comparación

| Característica | TCP | UDP |
|---|---|---|
| Conexión | Sí (handshake) | No |
| Entrega garantizada | Sí | No |
| Orden | Sí | No |
| Velocidad | Más lento | Más rápido |
| Analogía | Llamada telefónica | Postal |
| Ejemplos | HTTP, HTTPS, SSH, FTP | DNS, DHCP, streaming, juegos |

## Relación con ciberseguridad

- **SYN flood:** el atacante envía muchos SYN sin completar el handshake para agotar los recursos del servidor (ataque DoS).
- **Escaneo SYN** (`nmap -sS`): aprovecha el handshake para saber si un puerto está abierto sin completar la conexión.
- **Ataques de amplificación por UDP:** como UDP no verifica el origen, se puede falsificar la IP de la víctima para que reciba respuestas enormes (por ejemplo, con DNS).

## Para practicar

```bash
# Ver conexiones TCP establecidas
ss -tn

# Capturar el three-way handshake al abrir una web
sudo tcpdump -i any -n 'tcp[tcpflags] & (tcp-syn|tcp-ack) != 0' and port 443
```

También puedes abrir **Wireshark** y filtrar por `tcp.flags.syn == 1`.

## Resumen

- Un protocolo es un conjunto de reglas para comunicarse.
- TCP es confiable y ordenado gracias al handshake y a los reenvíos.
- UDP es rápido y simple, y se usa cuando la velocidad importa más que la precisión.
