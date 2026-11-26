# Seguridad web y OWASP Top 10 (con Spring Boot)

Notas de seguridad de aplicaciones web basadas en el **OWASP Top 10:2025**
(edición vigente, publicada en noviembre de 2025), con ejemplos de código
vulnerable y seguro en **Spring Boot 3.x / 4.x**, Spring Security y Postgres.
Continúa a [`redes/fundamentos/`](../redes/fundamentos/README.md): allí está cómo
viaja una petición HTTP; aquí, cómo se ataca y se protege la aplicación que la recibe.

Fuente oficial: <https://owasp.org/Top10/2025/>

## Contenido

| Documento | De qué va |
|---|---|
| [`01-introduccion-owasp-top-10.md`](01-introduccion-owasp-top-10.md) | Qué es OWASP, la lista 2025, cambios respecto a 2021 y conceptos base |
| [`02-a01-control-de-acceso-roto.md`](02-a01-control-de-acceso-roto.md) | A01: IDOR, `@PreAuthorize`, mass assignment y SSRF |
| [`03-a02-configuracion-insegura.md`](03-a02-configuracion-insegura.md) | A02: Actuator, perfiles, secretos, CORS y cabeceras de seguridad |
| [`04-a03-cadena-de-suministro.md`](04-a03-cadena-de-suministro.md) | A03: dependencias vulnerables, Log4Shell, Dependency-Check y SBOM |
| [`05-a04-fallos-criptograficos.md`](05-a04-fallos-criptograficos.md) | A04: hash vs cifrado, BCrypt, TLS y AES-GCM |
| [`06-a05-inyeccion-sql.md`](06-a05-inyeccion-sql.md) | A05: inyección SQL con JDBC, JdbcTemplate, JPA, `ORDER BY` y Specifications |
| [`07-a05-xss.md`](07-a05-xss.md) | A05: XSS almacenado, reflejado y DOM; Thymeleaf, sanitizado y CSP |
| [`08-a06-diseno-inseguro.md`](08-a06-diseno-inseguro.md) | A06: lógica de negocio, race conditions, rate limiting y STRIDE |
| [`09-a07-fallos-de-autenticacion.md`](09-a07-fallos-de-autenticacion.md) | A07: fuerza bruta, enumeración, sesiones y política de contraseñas |
| [`10-a08-fallos-de-integridad.md`](10-a08-fallos-de-integridad.md) | A08: deserialización insegura, datos firmados y SRI |
| [`11-a09-registro-y-alertas.md`](11-a09-registro-y-alertas.md) | A09: qué registrar, log injection, MDC y alertas |
| [`12-a10-condiciones-excepcionales.md`](12-a10-condiciones-excepcionales.md) | A10: fail open vs fail closed, `ProblemDetail`, transacciones y límites |
| [`13-spring-security-configuracion.md`](13-spring-security-configuracion.md) | A fondo: `SecurityFilterChain`, sesión vs API, CSRF, errores comunes y tests |
| [`14-jwt-autenticacion.md`](14-jwt-autenticacion.md) | A fondo: JWT con `JwtEncoder`/`JwtDecoder` y sus 9 trampas |
| [`15-laboratorio-practico.md`](15-laboratorio-practico.md) | 18 retos de "rompe y arregla" en tu propia API |

## Orden recomendado

1. Lee la **01** para tener el mapa.
2. Del **02 al 12** siguen el orden del OWASP Top 10:2025. Cada nota tiene ejemplo vulnerable, versión segura y ejercicios.
3. La **13** y la **14** profundizan en Spring Security y JWT; léelas después de la 09.
4. Termina con el laboratorio de la **15**.

## Idea general en una frase

> Nunca confíes en lo que llega del cliente: valida y autoriza en el servidor,
> separa el código de los datos y, cuando algo falle, deniega.

## Glosario rápido

| Término | Definición corta |
|---|---|
| **OWASP** | Fundación que publica guías y el Top 10 de riesgos web |
| **CVE** | Identificador público de una vulnerabilidad conocida |
| **Autenticación** | Comprobar quién eres |
| **Autorización** | Comprobar qué puedes hacer |
| **IDOR** | Acceder a un objeto ajeno cambiando su id |
| **SSRF** | Hacer que el servidor pida URLs internas por ti |
| **SQLi** | Inyección SQL: el dato se ejecuta como SQL |
| **XSS** | El navegador ejecuta JavaScript inyectado |
| **CSRF** | Otra web envía peticiones con las cookies de la víctima |
| **CSP** | Cabecera que limita de dónde se cargan scripts |
| **BCrypt** | Algoritmo de hash lento para contraseñas |
| **JWT** | Token firmado (no cifrado) con datos del usuario |
| **Fail closed** | Ante un error, denegar |
| **Mínimo privilegio** | Dar solo los permisos necesarios |

> Practica solo contra tus propias aplicaciones, laboratorios o plataformas
> creadas para ello (PortSwigger Academy, Juice Shop, WebGoat). Atacar sistemas
> ajenos sin autorización es delito.
