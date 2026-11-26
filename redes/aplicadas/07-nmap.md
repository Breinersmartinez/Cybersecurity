# 07 - nmap: escanear tu propia máquina y tu laboratorio

## Antes de nada: uso legal

Escanear equipos o redes **sin autorización** puede ser delito, aunque "solo
mires". En muchos países el acceso o la interferencia no autorizada en sistemas
informáticos está penada (por ejemplo, la Ley 1273 de 2009 en Colombia o la CFAA
en Estados Unidos), y aunque no llegue a juicio puede costarte la expulsión de la
universidad o el trabajo.

Regla práctica:

- **Sí:** tu propio PC (`localhost`), tus VMs y contenedores, la red de tu casa si es tuya, `scanme.nmap.org` (el proyecto Nmap lo permite expresamente, con moderación), y plataformas de práctica como Hack The Box o TryHackMe dentro de sus reglas.
- **No:** la red de la universidad, del trabajo, del vecino, de una cafetería, ni cualquier IP de Internet que no sea tuya.
- En un trabajo real de pentest, **siempre** con autorización por escrito y un alcance definido (qué IP, qué fechas, qué técnicas).

## ¿Qué es nmap?

**nmap** (Network Mapper) envía paquetes a un equipo y, según cómo responde,
deduce qué **puertos** están abiertos, qué **servicios** y versiones hay detrás,
e incluso qué sistema operativo usa. → Repasa los estados de puertos en
[03 - Puertos](../fundamentos/03-puertos.md).

```bash
sudo apt install nmap     # Windows: instalador en nmap.org
```

## Tipos de escaneo principales

| Opción | Nombre | Cómo funciona | ¿Root? |
|---|---|---|---|
| `-sT` | TCP connect | Hace el handshake completo (SYN, SYN‑ACK, ACK) | No |
| `-sS` | SYN ("half-open") | Manda SYN; si recibe SYN‑ACK responde RST sin terminar | Sí |
| `-sU` | UDP | Manda datagramas UDP; es lento | Sí |
| `-sn` | Ping scan | Solo descubre qué equipos están vivos, sin puertos | No |

Cómo interpreta las respuestas un escaneo TCP:

| Respuesta | Estado |
|---|---|
| `SYN-ACK` | **open** |
| `RST` | **closed** |
| Nada o error ICMP | **filtered** (hay un firewall) |

## Opciones que más vas a usar

| Opción | Qué hace |
|---|---|
| `-p 22,80,443` / `-p 1-1000` / `-p-` | Puertos concretos / rango / los 65 535 |
| `-sV` | Detecta servicio y versión |
| `-O` | Intenta adivinar el sistema operativo (root) |
| `-A` | Agresivo: `-sV -O`, scripts por defecto y traceroute |
| `--script <nombre>` | Ejecuta scripts NSE |
| `-T0` … `-T5` | Velocidad (T3 por defecto; T4 en laboratorio) |
| `-oN archivo.txt` | Guarda el resultado |

## Laboratorio: escanea tu propio entorno de desarrollo

Levanta lo que usas normalmente:

```bash
docker run -d --name lab-db -p 5432:5432 -e POSTGRES_PASSWORD=lab postgres:17
./mvnw spring-boot:run          # tu app en 8080 (y/o 8443 con HTTPS)
```

1. **¿Qué está abierto en mi PC?**
   ```bash
   nmap localhost
   ```
   Por defecto revisa los 1000 puertos más comunes. Compáralo con `ss -tulpn`.

2. **Todos los puertos y versiones:**
   ```bash
   nmap -sV -p- localhost
   ```
   Deberías ver `5432/tcp open postgresql` y `8080/tcp open http` (quizá como `http-proxy`). ¿Qué versión detecta de cada uno?

3. **Revisar el TLS de tu app:**
   ```bash
   nmap --script ssl-enum-ciphers -p 8443 localhost
   nmap --script ssl-cert -p 8443 localhost
   ```
   Confirma que solo aparecen TLS 1.2 y 1.3 (lo configuraste en [03](03-certificados-y-https-en-spring-boot.md)).

4. **Cabeceras y métodos HTTP:**
   ```bash
   nmap --script http-headers,http-methods -p 8080 localhost
   ```

5. **Lo que ve otro equipo de tu red.** Desde una VM o un segundo PC tuyo, escanea la IP de tu PC (ej. `192.168.1.25`):
   ```bash
   nmap -sV -p 5432,8080 192.168.1.25
   ```
   Si ves el 5432 abierto, **tu base de datos está expuesta a toda la red local**. Corrígelo publicando el puerto solo en loopback y vuelve a escanear:
   ```bash
   docker rm -f lab-db
   docker run -d --name lab-db -p 127.0.0.1:5432:5432 -e POSTGRES_PASSWORD=lab postgres:17
   ```
   Haz lo mismo con Spring Boot: `server.address=127.0.0.1`.

6. **Descubrir equipos de tu propia red** (solo si la red es tuya):
   ```bash
   nmap -sn 192.168.1.0/24
   ```
   El `/24` es una subred como las de [04](04-subredes.md).

## Relación con ciberseguridad

- El escaneo es la fase de **reconocimiento**: el atacante busca servicios expuestos y versiones con vulnerabilidades conocidas (CVE).
- Como desarrollador, escanear tu propio servidor antes de publicarlo te muestra lo que verá un atacante.
- Ojo con Docker: `-p 5432:5432` publica en **todas** las interfaces y en Linux puede **saltarse las reglas de `ufw`**. Usa `127.0.0.1:` cuando no necesites acceso externo.
- Un IDS detecta escaneos fácilmente. En Wireshark se ven como muchos `SYN` a puertos distintos ([06](06-wireshark.md)).

## Resumen

- nmap descubre equipos, puertos abiertos, servicios y versiones.
- `-sT`/`-sS` para TCP, `-sV` para versiones, `-p-` para todos los puertos, `--script` para revisiones extra.
- Solo contra lo que es tuyo o tienes permiso por escrito.
