# 04 - Fase 4: seguridad web para desarrolladores

**Duración:** 8 a 10 semanas · **Horas:** unas 80 · **Cert relacionada:** Security+ (amenazas y arquitectura); a futuro BSCP de PortSwigger

Esta es la fase donde un desarrollador tiene ventaja. Tus notas de
[`seguridad-web/`](../seguridad-web/README.md) ya cubren el OWASP Top 10:2025 con
ejemplos en Spring Boot. Aquí las combinas con dos tipos de práctica:

- **Atacar** en plataformas hechas para eso: PortSwigger Web Security Academy (gratis) y tu `pentest-lab` con DVWA y Juice Shop.
- **Defender** en tu propio código: los 18 retos de [`15-laboratorio-practico`](../seguridad-web/15-laboratorio-practico.md).

## Semana a semana

| Semana | Lee | Ataca (PortSwigger / lab) | Defiende (tu API) |
|---|---|---|---|
| 1 | [`01-introduccion-owasp-top-10`](../seguridad-web/01-introduccion-owasp-top-10.md), [`01-http`](../redes/aplicadas/01-http.md) | Configura Burp Suite Community; temas *Access control* (apprentice) | Monta el proyecto del lab 15 |
| 2 | [`02-a01-control-de-acceso-roto`](../seguridad-web/02-a01-control-de-acceso-roto.md) | *Access control*, *IDOR* | Retos 1 y 2 |
| 3 | [`03-a02-configuracion-insegura`](../seguridad-web/03-a02-configuracion-insegura.md), [`04-a03-cadena-de-suministro`](../seguridad-web/04-a03-cadena-de-suministro.md) | *Information disclosure* | Retos 3 y 4 |
| 4 | [`05-a04-fallos-criptograficos`](../seguridad-web/05-a04-fallos-criptograficos.md), [`02-https-y-tls`](../redes/aplicadas/02-https-y-tls.md) | Juice Shop: retos de criptografía | Reto 5 |
| 5 | [`06-a05-inyeccion-sql`](../seguridad-web/06-a05-inyeccion-sql.md) | *SQL injection* (todos los apprentice) y DVWA SQLi | Retos 6 y 7 |
| 6 | [`07-a05-xss`](../seguridad-web/07-a05-xss.md) | *Cross-site scripting* (apprentice) y DVWA XSS | Reto 8 |
| 7 | [`08-a06-diseno-inseguro`](../seguridad-web/08-a06-diseno-inseguro.md) | *Business logic vulnerabilities*, *Race conditions* | Retos 9 y 10 |
| 8 | [`09-a07-fallos-de-autenticacion`](../seguridad-web/09-a07-fallos-de-autenticacion.md), [`13-spring-security-configuracion`](../seguridad-web/13-spring-security-configuracion.md) | *Authentication*, *CSRF* | Retos 11, 12 y 16 |
| 9 | [`14-jwt-autenticacion`](../seguridad-web/14-jwt-autenticacion.md), [`10-a08-fallos-de-integridad`](../seguridad-web/10-a08-fallos-de-integridad.md) | *JWT attacks*, *Insecure deserialization* | Retos 13, 17 y 18 |
| 10 | [`11-a09-registro-y-alertas`](../seguridad-web/11-a09-registro-y-alertas.md), [`12-a10-condiciones-excepcionales`](../seguridad-web/12-a10-condiciones-excepcionales.md) | *SSRF*, *API testing* | Retos 14 y 15 |

Ruta de ataque equivalente en tu repo: la **Ruta 2 - Web** de
[`pentest-lab/README.md`](../pentest-lab/README.md), con las notas de
`pentest-lab/03-web-vulns/`.

PortSwigger organiza cada tema en niveles *Apprentice*, *Practitioner* y
*Expert*. En esta fase basta con todos los *Apprentice* y algunos
*Practitioner* de SQLi, control de acceso y autenticación.

## Ejercicios extra con tu stack

1. Agrega OWASP Dependency-Check o `mvn dependency-check:check` al build y deja el reporte en el CI de tu repo.
2. Corre OWASP ZAP en modo *baseline* contra tu API local y clasifica cada hallazgo: real, falso positivo o "aceptado".
3. Agrega a tu API cabeceras de seguridad y comprueba el resultado con `curl -I`.
4. Escribe un test de integración por cada vulnerabilidad arreglada, para que no vuelva (regresión de seguridad).

## Criterio para pasar a la fase 5

- [ ] Todos los labs *Apprentice* de PortSwigger de SQLi, XSS, control de acceso y autenticación resueltos.
- [ ] Al menos 14 de los 18 retos del laboratorio de seguridad web con su test.
- [ ] Puedes explicar en una entrevista cómo evitas IDOR, SQLi y XSS en Spring Boot.

## Resumen

Atacar en PortSwigger te enseña cómo piensa el atacante; arreglar tu propia API
te enseña lo que pide un trabajo de AppSec o DevSecOps. Esta fase es la que más
peso tiene en tu portafolio.
