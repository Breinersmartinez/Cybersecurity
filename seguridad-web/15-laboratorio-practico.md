# 15 - Laboratorio práctico: rompe y arregla tu propia API

La mejor forma de aprender seguridad web es **escribir el código vulnerable,
atacarlo y corregirlo**. Este laboratorio junta todo en un solo proyecto con tu
stack: Java, Spring Boot y Postgres.

## Preparación

```bash
# Postgres en Docker
docker run -d --name lab-db -p 5432:5432 \
  -e POSTGRES_DB=lab -e POSTGRES_USER=lab -e POSTGRES_PASSWORD=lab postgres:17
```

Genera el proyecto en <https://start.spring.io> con: Spring Web, Spring Security,
Spring Data JPA, PostgreSQL Driver, Validation, Thymeleaf, OAuth2 Resource Server
y Spring Boot Actuator.

Organiza el código en dos paquetes: `vulnerable` y `seguro`, con los mismos
endpoints en `/vuln/...` y `/api/...`. Así puedes comparar.

> Este proyecto es solo para tu equipo. No lo despliegues en Internet.

## Retos

Marca cada uno cuando tengas la versión vulnerable, el ataque que funciona y la
corrección con un test que lo demuestre.

| # | Reto | Categoría | Nota |
|---|---|---|---|
| 1 | Ver las notas de otro usuario cambiando el id | A01 | [02](02-a01-control-de-acceso-roto.md) |
| 2 | Registrarse como ADMIN mandando `"rol":"ADMIN"` | A01 | [02](02-a01-control-de-acceso-roto.md) |
| 3 | Leer variables de entorno en `/actuator/env` | A02 | [03](03-a02-configuracion-insegura.md) |
| 4 | Encontrar una CVE alta con Dependency-Check en una versión vieja de Spring Boot | A03 | [04](04-a03-cadena-de-suministro.md) |
| 5 | Guardar contraseñas en MD5 y romperlas con un diccionario | A04 | [05](05-a04-fallos-criptograficos.md) |
| 6 | Sacar todos los usuarios con `' OR '1'='1` en una búsqueda | A05 | [06](06-a05-inyeccion-sql.md) |
| 7 | Inyección por el parámetro `sort` | A05 | [06](06-a05-inyeccion-sql.md) |
| 8 | XSS almacenado en comentarios con `th:utext` | A05 | [07](07-a05-xss.md) |
| 9 | Comprar con el precio que manda el cliente | A06 | [08](08-a06-diseno-inseguro.md) |
| 10 | Duplicar saldo con peticiones en paralelo | A06 | [08](08-a06-diseno-inseguro.md) |
| 11 | Enumerar usuarios por el mensaje de error del login | A07 | [09](09-a07-fallos-de-autenticacion.md) |
| 12 | Fuerza bruta sin límite de intentos | A07 | [09](09-a07-fallos-de-autenticacion.md) |
| 13 | Ser admin editando una cookie `rol` | A08 | [10](10-a08-fallos-de-integridad.md) |
| 14 | Falsificar una línea del log con `\n` en el usuario | A09 | [11](11-a09-registro-y-alertas.md) |
| 15 | Ver un stack trace con la consulta SQL en la respuesta | A10 | [12](12-a10-condiciones-excepcionales.md) |
| 16 | CSRF: cambiar el email de la víctima desde otra web | Spring Security | [13](13-spring-security-configuracion.md) |
| 17 | Suplantar a otro usuario leyendo el JWT sin verificar la firma | JWT | [14](14-jwt-autenticacion.md) |
| 18 | Romper un JWT firmado con el secreto `secret` | JWT | [14](14-jwt-autenticacion.md) |

## Herramientas para atacar tu laboratorio

| Herramienta | Uso en estos retos |
|---|---|
| `curl` | Todos: mandar peticiones modificadas |
| Burp Suite / OWASP ZAP | Interceptar y repetir peticiones (retos 1, 2, 9, 13) |
| `sqlmap` | Reto 6 |
| `hashcat` / `john` | Retos 5 y 18 |
| `jwt_tool` | Retos 17 y 18 |
| OWASP Dependency-Check | Reto 4 |
| ZAP "Automated Scan" | Pasada general al final: ¿qué encuentra en `/vuln` y qué en `/api`? |

## Para seguir practicando fuera de tu código

- **PortSwigger Web Security Academy** (gratis): los mejores laboratorios de SQLi, XSS, CSRF, JWT y control de acceso.
- **OWASP Juice Shop**: aplicación con más de 100 retos.
- **OWASP WebGoat**: aplicación vulnerable hecha en Java y Spring, con lecciones.

## Cómo te sirve para tu carrera

- Para un puesto de **desarrollador backend**, saber explicar y prevenir estas 10 categorías en Spring es un diferencial claro en entrevistas.
- Para un puesto de **AppSec / pentesting web**, este laboratorio es un buen proyecto de portafolio: súbelo a GitHub con un README que explique cada vulnerabilidad y su corrección.
- Certificaciones relacionadas para más adelante: **eWPT**, **Burp Suite Certified Practitioner** o **OSWE** (avanzada, revisión de código).

## Resumen

- Escribe el fallo, explótalo, corrígelo y deja un test que lo pruebe.
- Un proyecto `vulnerable` vs `seguro` con tu stack es un buen proyecto de portafolio.
- Sigue con PortSwigger Academy, Juice Shop y WebGoat.
