# Redes aplicadas

Segunda parte de las notas de redes. Aquí se usan los conceptos de
[`../fundamentos`](../fundamentos/README.md) en situaciones reales: la web
(HTTP, HTTPS, TLS), el diseño de redes (subredes) y dos herramientas básicas de
cualquier analista o pentester (Wireshark y nmap). Los laboratorios usan tu
propio stack: una app Spring Boot y Postgres en local.

## Contenido

| Documento | De qué va |
|---|---|
| [`01-http.md`](01-http.md) | Peticiones, respuestas, métodos, códigos, cabeceras de seguridad y versiones de HTTP |
| [`02-https-y-tls.md`](02-https-y-tls.md) | Qué protege TLS, el handshake de TLS 1.3, forward secrecy y qué ve un espía |
| [`03-certificados-y-https-en-spring-boot.md`](03-certificados-y-https-en-spring-boot.md) | Certificados y CA, `keytool`, `mkcert`, SSL bundles, HSTS y redirección a HTTPS |
| [`04-subredes.md`](04-subredes.md) | Máscara, CIDR, fórmulas, método rápido y VLSM |
| [`05-ejercicios-de-subredes.md`](05-ejercicios-de-subredes.md) | 13 ejercicios por niveles, con respuestas explicadas |
| [`06-wireshark.md`](06-wireshark.md) | Capturar tu login por HTTP y por HTTPS, filtros y descifrar tu propio TLS |
| [`07-nmap.md`](07-nmap.md) | Uso legal, tipos de escaneo y laboratorio contra tu entorno de desarrollo |

## Orden recomendado

1. **01 → 03:** la web segura, de HTTP a HTTPS en tu app.
2. **04 → 05:** subredes; haz los ejercicios a mano.
3. **06 → 07:** herramientas. Wireshark usa la app HTTPS de la nota 03, y nmap usa las subredes de la 04.

## Requisitos para los laboratorios

- JDK 17+ y un proyecto Spring Boot 3.x (o el del [laboratorio de seguridad web](../../seguridad-web/15-laboratorio-practico.md)).
- Docker (para Postgres).
- `curl`, `openssl`, `wireshark`, `nmap` y opcionalmente `mkcert` e `ipcalc`.
- Una VM o un segundo equipo **tuyo** para el escaneo desde la red (opcional).

## Glosario rápido

| Término | Definición corta |
|---|---|
| **HTTP** | Protocolo de petición y respuesta de la web, en texto plano |
| **HTTPS** | HTTP dentro de un canal cifrado con TLS |
| **TLS** | Protocolo que cifra, protege la integridad y autentica al servidor |
| **Handshake TLS** | Negociación inicial de versión, algoritmos y clave de sesión |
| **SNI** | Nombre del sitio que el cliente envía en el Client Hello |
| **Certificado X.509** | Documento que une un nombre con una clave pública, firmado por una CA |
| **CA** | Autoridad de Certificación: entidad en la que confían los clientes |
| **HSTS** | Cabecera que obliga al navegador a usar siempre HTTPS |
| **Forward secrecy** | Robar la clave privada no permite descifrar sesiones pasadas |
| **CIDR** | Notación `/n` que indica cuántos bits son de red |
| **Broadcast** | Última dirección de una subred; llega a todos sus equipos |
| **VLSM** | Subredes de distinto tamaño dentro de una misma red |
| **pcap** | Formato de archivo de una captura de tráfico |
| **Escaneo SYN** | Escaneo de puertos que no completa el handshake TCP |
| **NSE** | Motor de scripts de nmap |

> Wireshark y nmap úsalos solo en tu propio equipo, tu red o tu laboratorio, o
> con autorización por escrito. Ver la nota legal en [`07-nmap.md`](07-nmap.md).
