# 03 - Puertos

## ¿Qué es un puerto?

Si la IP es la dirección de un edificio, el **puerto** es el número del
apartamento. Un mismo equipo puede ofrecer varios servicios a la vez (web,
correo, SSH), y cada uno "escucha" en un puerto distinto.

- Un puerto es un número del **0 al 65535**.
- La combinación **IP + puerto** (ej. `192.168.1.10:443`) se llama **socket** e identifica un servicio concreto.

## Rangos de puertos

| Rango | Nombre | Uso |
|---|---|---|
| 0 - 1023 | Puertos bien conocidos | Servicios estándar (HTTP, SSH, DNS...) |
| 1024 - 49151 | Puertos registrados | Aplicaciones específicas (bases de datos, juegos...) |
| 49152 - 65535 | Puertos dinámicos o efímeros | Los usa tu equipo como origen temporal al conectarse |

## Puertos más comunes

| Puerto | Protocolo | Servicio |
|---|---|---|
| 20 / 21 | TCP | FTP (transferencia de archivos) |
| 22 | TCP | SSH (acceso remoto seguro) |
| 23 | TCP | Telnet (acceso remoto **sin cifrar**) |
| 25 | TCP | SMTP (envío de correo) |
| 53 | UDP / TCP | DNS |
| 67 / 68 | UDP | DHCP |
| 80 | TCP | HTTP (web sin cifrar) |
| 110 | TCP | POP3 (correo) |
| 143 | TCP | IMAP (correo) |
| 443 | TCP | HTTPS (web cifrada) |
| 445 | TCP | SMB (archivos compartidos en Windows) |
| 3306 | TCP | MySQL |
| 3389 | TCP | RDP (escritorio remoto de Windows) |

## Estados de un puerto

- **Abierto:** hay un servicio escuchando y acepta conexiones.
- **Cerrado:** no hay ningún servicio, el equipo rechaza la conexión.
- **Filtrado:** un firewall bloquea el acceso y no se sabe si hay algo detrás.

## Relación con ciberseguridad

- Cada puerto abierto es una posible **puerta de entrada**. Cuantos menos puertos abiertos, menor es la superficie de ataque.
- El **escaneo de puertos** (con `nmap`) es uno de los primeros pasos de un atacante, y también de un pentester o un administrador.
- Servicios como Telnet o FTP envían contraseñas en texto plano. Lo correcto es usar SSH o SFTP.

## Para practicar

```bash
# Ver qué puertos están escuchando en tu propio equipo
ss -tulpn          # Linux
netstat -ano       # Windows

# Escanear los puertos de un equipo de tu laboratorio (solo con autorización)
nmap -sV 192.168.1.10
```

## Resumen

- Un puerto identifica un servicio dentro de un equipo.
- 80 = HTTP, 443 = HTTPS, 22 = SSH y 53 = DNS son los que más verás.
- Cerrar los puertos que no se usan es una regla básica de seguridad.
