# 02 - HTTPS y TLS: el canal cifrado

## ¿Qué es HTTPS?

**HTTPS = HTTP + TLS.** Es exactamente el mismo HTTP de la nota anterior, pero
metido dentro de un "túnel" cifrado por **TLS** (Transport Layer Security).

TLS da tres garantías:

| Garantía | Qué significa | Qué lo logra |
|---|---|---|
| **Confidencialidad** | Nadie en el camino puede leer los datos | Cifrado simétrico (AES-GCM, ChaCha20) |
| **Integridad** | Nadie puede modificarlos sin que se note | Cifrado autenticado (AEAD) |
| **Autenticidad** | Hablas con el servidor real, no con un impostor | Certificado + firma digital |

> SSL es el nombre viejo de TLS. SSL 2.0/3.0, TLS 1.0 y TLS 1.1 están obsoletos
> e inseguros. Hoy se usa **TLS 1.2** y, sobre todo, **TLS 1.3**.

## Cifrado simétrico vs. asimétrico (en dos líneas)

- **Simétrico:** la misma clave cifra y descifra. Muy rápido. Problema: ¿cómo compartes la clave sin que nadie la vea?
- **Asimétrico:** par de claves pública/privada. Lento, pero resuelve el problema anterior y permite **firmar**.

TLS usa los dos: lo asimétrico para **acordar una clave** y verificar al servidor,
y lo simétrico para cifrar los datos. → Más detalle en
[05 - Fallos criptográficos](../../seguridad-web/05-a04-fallos-criptograficos.md).

## El handshake de TLS 1.3

Ocurre **después** del three-way handshake de TCP y **antes** de enviar el primer
byte de HTTP.

```text
Cliente                                         Servidor
  |--- ClientHello ------------------------------->|  versiones, cifrados, key_share, SNI
  |<-- ServerHello --------------------------------|  cifrado elegido, key_share
  |<-- {Certificado, CertificateVerify, Finished} -|  (ya va cifrado)
  |--- {Finished} -------------------------------->|
  |=== {HTTP cifrado: Application Data} ==========>|
```

1. **ClientHello:** el cliente dice qué versiones y algoritmos soporta, manda su parte del intercambio de claves (Diffie-Hellman efímero) y el nombre del sitio (**SNI**).
2. **ServerHello:** el servidor elige algoritmo y manda su parte del intercambio. Con las dos partes, ambos calculan **la misma clave** sin haberla enviado nunca.
3. El servidor manda su **certificado** y una **firma** que prueba que tiene la clave privada. Todo esto ya va cifrado.
4. Ambos mandan **Finished** para confirmar que nadie alteró el handshake.
5. Empieza el HTTP cifrado.

TLS 1.3 necesita **1 ida y vuelta** (1-RTT); TLS 1.2 necesitaba 2.

## Forward secrecy

Como la clave de sesión sale de un Diffie-Hellman **efímero** (nuevo en cada
conexión), si mañana roban la clave privada del servidor **no pueden descifrar el
tráfico grabado hoy**. TLS 1.3 lo hace obligatorio.

## ¿Qué ve alguien que espía HTTPS?

| Ve | No ve |
|---|---|
| IP de origen y destino, puertos | La URL completa (ruta y parámetros) |
| El nombre del sitio (SNI) en el ClientHello | Cabeceras, cookies, tokens |
| Cuántos datos se envían y cuándo | El cuerpo (contraseñas, JSON) |
| La consulta DNS (si no usas DNS cifrado) | El certificado (en TLS 1.3 va cifrado) |

## Relación con ciberseguridad

- HTTPS no hace segura a tu aplicación: una inyección SQL funciona igual por HTTPS. Solo protege el **viaje**.
- Ataques clásicos contra TLS mal configurado: **downgrade** a versiones viejas, cifrados débiles, certificados vencidos o sin validar.
- **SSL stripping:** si el primer acceso es por HTTP, un atacante puede impedir el salto a HTTPS. La defensa es **HSTS**.
- En Java, desactivar la validación de certificados (`TrustManager` que acepta todo) "para que funcione" abre la puerta a *man-in-the-middle*.

## Para practicar

```bash
# Ver el handshake, la versión TLS, el cifrado y la cadena de certificados
openssl s_client -connect example.com:443 -servername example.com

# Ver solo la versión negociada con curl
curl -v https://example.com 2>&1 | grep -E "SSL connection|TLSv"

# Comprobar si un servidor acepta TLS 1.1 (debería fallar)
openssl s_client -connect example.com:443 -tls1_1
```

## Resumen

- HTTPS es HTTP dentro de TLS: confidencialidad, integridad y autenticidad.
- El handshake acuerda una clave con Diffie-Hellman y autentica al servidor con su certificado.
- Usa TLS 1.2 o 1.3, nunca versiones anteriores, y activa HSTS.
