# 01 - HTTP: cómo hablan el navegador y tu API

## ¿Qué es HTTP?

**HTTP** (HyperText Transfer Protocol) es el protocolo de la capa de aplicación
que usan la web y las APIs REST. Funciona como una conversación de **pregunta y
respuesta**: el cliente manda una **petición** y el servidor devuelve una
**respuesta**.

- Va sobre **TCP**, normalmente al puerto **80** (HTTP) o **443** (HTTPS). → Ver [04 - TCP y UDP](../fundamentos/04-protocolos-tcp-udp.md).
- Es **sin estado** (*stateless*): cada petición es independiente. Para "recordar" a un usuario se usan cookies o tokens.
- En HTTP plano **todo viaja en texto legible**: URL, cabeceras, cookies y cuerpo.

## Anatomía de una petición

```http
POST /api/login HTTP/1.1            ← método, ruta, versión
Host: localhost:8080                ← cabeceras
Content-Type: application/json
Cookie: JSESSIONID=8F3A...

{"usuario":"brei","clave":"123"}    ← cuerpo
```

## Anatomía de una respuesta

```http
HTTP/1.1 200 OK                     ← versión, código, texto
Content-Type: application/json
Set-Cookie: JSESSIONID=9B1C...; HttpOnly; Secure; SameSite=Lax

{"mensaje":"bienvenido"}
```

## Métodos más usados

| Método | Uso típico en una API REST | ¿Tiene cuerpo? |
|---|---|---|
| `GET` | Leer un recurso | No |
| `POST` | Crear o ejecutar una acción | Sí |
| `PUT` | Reemplazar un recurso completo | Sí |
| `PATCH` | Modificar parte de un recurso | Sí |
| `DELETE` | Borrar un recurso | Normalmente no |
| `OPTIONS` | Preguntar qué se permite (lo usa CORS) | No |

> Nunca mandes datos sensibles en la URL de un `GET` (`/login?clave=123`): las
> URL quedan en logs, historial y proxies.

## Códigos de estado

| Rango | Significado | Ejemplos |
|---|---|---|
| 1xx | Información | `101 Switching Protocols` |
| 2xx | Éxito | `200 OK`, `201 Created`, `204 No Content` |
| 3xx | Redirección | `301 Moved Permanently`, `302 Found` |
| 4xx | Error del cliente | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `429 Too Many Requests` |
| 5xx | Error del servidor | `500 Internal Server Error`, `503 Service Unavailable` |

`401` = "no sé quién eres" (falta autenticar). `403` = "sé quién eres, pero no
tienes permiso".

## Cabeceras de seguridad importantes

| Cabecera | Para qué sirve |
|---|---|
| `Strict-Transport-Security` (HSTS) | Obliga al navegador a usar siempre HTTPS |
| `Content-Security-Policy` | Limita de dónde se cargan scripts (frena XSS) |
| `X-Content-Type-Options: nosniff` | Evita que el navegador "adivine" el tipo de archivo |
| `X-Frame-Options` / `frame-ancestors` | Evita que te metan en un iframe (clickjacking) |
| `Set-Cookie` con `HttpOnly; Secure; SameSite` | Cookie inaccesible desde JS, solo por HTTPS y sin envío entre sitios |

Spring Security agrega varias de estas por defecto. → Ver
[13 - Spring Security](../../seguridad-web/13-spring-security-configuracion.md).

## Versiones de HTTP

| Versión | Transporte | Idea clave |
|---|---|---|
| HTTP/1.1 | TCP | Texto, una petición a la vez por conexión |
| HTTP/2 | TCP + TLS | Binario, muchas peticiones en paralelo por una conexión |
| HTTP/3 | **UDP** (QUIC) | Cifrado incluido, menos latencia al conectar |

## Relación con ciberseguridad

- Con HTTP plano, cualquiera en la misma red (Wi‑Fi pública, red de la universidad) puede **leer y modificar** el tráfico: es un ataque *man-in-the-middle*. Lo verás tú mismo en [06 - Wireshark](06-wireshark.md).
- Casi todos los ataques del OWASP Top 10 se hacen **modificando peticiones HTTP**. Entender su formato es la base para usar Burp Suite o ZAP.
- Los códigos y mensajes de error no deben revelar información interna (stack traces, versiones).

## Para practicar

```bash
# Ver la petición y la respuesta completas (-v = verbose)
curl -v http://localhost:8080/

# Solo las cabeceras de respuesta
curl -I https://example.com

# Mandar un POST con JSON a tu API
curl -v -X POST http://localhost:8080/api/login \
  -H "Content-Type: application/json" \
  -d '{"usuario":"brei","clave":"123"}'
```

En el navegador: `F12` → pestaña **Red** (Network) → clic en una petición para
ver sus cabeceras.

## Resumen

- HTTP es petición y respuesta, sin estado, sobre TCP.
- Método + ruta + cabeceras + cuerpo; la respuesta trae código + cabeceras + cuerpo.
- Sin TLS todo viaja en texto plano. Por eso existe HTTPS.
