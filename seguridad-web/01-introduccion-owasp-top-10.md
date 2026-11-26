# 01 - Introducción a la seguridad web y al OWASP Top 10

## ¿Qué es OWASP?

**OWASP** (Open Worldwide Application Security Project) es una fundación sin
ánimo de lucro que publica guías, herramientas y estándares gratuitos para
desarrollar software seguro.

Su documento más conocido es el **OWASP Top 10**: la lista de los 10 riesgos más
importantes en aplicaciones web. No es una lista de "bugs exactos", sino de
**categorías** de problemas, cada una agrupa muchas debilidades (CWE).

## Edición vigente: OWASP Top 10:2025

La edición actual es la **2025** (publicada en noviembre de 2025, sustituye a la
de 2021). Fuente oficial: <https://owasp.org/Top10/2025/>

| # | Categoría (2025) | En una frase |
|---|---|---|
| A01 | Broken Access Control | El usuario puede hacer o ver cosas que no le tocan (incluye SSRF) |
| A02 | Security Misconfiguration | Configuraciones por defecto, debug activo, cabeceras ausentes |
| A03 | Software Supply Chain Failures | Dependencias, librerías o pipeline comprometidos o vulnerables |
| A04 | Cryptographic Failures | Datos sensibles sin cifrar o con criptografía débil |
| A05 | Injection | Datos del usuario interpretados como código (SQL, XSS, comandos) |
| A06 | Insecure Design | El fallo está en el diseño, no en el código |
| A07 | Authentication Failures | Login, contraseñas y sesiones mal gestionados |
| A08 | Software or Data Integrity Failures | Confiar en datos o código sin verificar su integridad |
| A09 | Security Logging & Alerting Failures | No registrar ni avisar cuando hay un ataque |
| A10 | Mishandling of Exceptional Conditions | Errores y excepciones mal manejados (fallar "abierto") |

### Cambios respecto a 2021

- **Nuevas:** A03 Software Supply Chain Failures (amplía la antigua "Vulnerable and Outdated Components") y A10 Mishandling of Exceptional Conditions.
- **SSRF** deja de ser categoría propia y pasa a formar parte de A01.
- **Security Misconfiguration** sube del puesto 5 al 2.
- **Injection** baja del 3 al 5, y XSS sigue dentro de ella.

## Conceptos base que vas a ver en todas las notas

| Concepto | Qué significa |
|---|---|
| **Vulnerabilidad** | Debilidad que un atacante puede aprovechar |
| **Exploit** | La técnica o el código que la aprovecha |
| **Superficie de ataque** | Todo lo que un atacante puede tocar: endpoints, formularios, cabeceras |
| **Autenticación** | Comprobar *quién eres* (login) |
| **Autorización** | Comprobar *qué puedes hacer* (roles, permisos) |
| **Mínimo privilegio** | Dar solo los permisos estrictamente necesarios |
| **Defensa en profundidad** | Varias capas de protección; si una falla, queda otra |
| **Nunca confíes en el cliente** | Todo lo que llega en la petición (body, cabeceras, cookies, parámetros) puede estar manipulado |

## Relación con lo que ya sabes de redes

- HTTP viaja sobre TCP (puerto 80) y HTTPS sobre TLS (puerto 443). Ver [`../redes/fundamentos/08-ejemplo-peticion-web.md`](../redes/fundamentos/08-ejemplo-peticion-web.md).
- El firewall de red protege **puertos**, pero el 443 está abierto para todos: los ataques del OWASP Top 10 entran por ese puerto, dentro de peticiones HTTP "normales". Por eso la seguridad de la aplicación es responsabilidad del desarrollador.

## Herramientas que conviene tener

| Herramienta | Para qué |
|---|---|
| **Burp Suite Community** u **OWASP ZAP** | Proxy para interceptar y modificar peticiones HTTP |
| **curl** o **Postman** | Mandar peticiones a mano |
| **OWASP Juice Shop** | Aplicación vulnerable a propósito para practicar |
| **OWASP Dependency-Check** | Detectar librerías con vulnerabilidades conocidas |

## Para practicar

```bash
# Levantar OWASP Juice Shop en tu equipo (aplicación vulnerable para practicar)
docker run --rm -p 3000:3000 bkimminich/juice-shop
# Abre http://localhost:3000
```

1. Instala ZAP o Burp y configura el navegador para pasar por el proxy.
2. Navega por Juice Shop y mira en el proxy las peticiones que hace el frontend a la API.

> Practica solo contra tus propias aplicaciones o laboratorios. Atacar sistemas
> ajenos sin autorización es delito.

## Resumen

- El OWASP Top 10 es la referencia de riesgos web; la edición vigente es la 2025.
- Autenticación = quién eres; autorización = qué puedes hacer.
- Todo lo que envía el cliente puede estar manipulado: valida siempre en el servidor.
