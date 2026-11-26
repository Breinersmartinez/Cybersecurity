# 03 - Certificados y HTTPS en Spring Boot

## ¿Qué es un certificado?

Un **certificado X.509** es como una cédula digital del servidor. Contiene:

- El **nombre** del sitio (en el campo **SAN**, Subject Alternative Name, ej. `localhost`, `api.miapp.com`).
- La **clave pública** del servidor.
- Las fechas de **validez**.
- La **firma** de una Autoridad de Certificación (**CA**) que da fe de que todo es cierto.

## Cadena de confianza

```text
CA raíz (viene instalada en tu sistema / navegador / JDK)
  └── CA intermedia (firmada por la raíz)
        └── Certificado del servidor (firmado por la intermedia)
```

El cliente valida la cadena hasta una raíz en la que confía, revisa que el nombre
coincida y que no esté vencido. Si algo falla, el navegador muestra
"La conexión no es privada".

| Tipo | Quién lo firma | Uso |
|---|---|---|
| Autofirmado | El propio servidor | Pruebas rápidas (da advertencia) |
| CA local (`mkcert`) | Una CA que creas e instalas en tu equipo | Desarrollo local sin advertencias |
| CA pública (Let's Encrypt) | Una CA reconocida | Producción, gratis y automático |

## Opción A: certificado autofirmado con `keytool`

`keytool` viene con el JDK.

```bash
keytool -genkeypair -alias lab -keyalg RSA -keysize 2048 \
  -storetype PKCS12 -keystore src/main/resources/lab.p12 -validity 365 \
  -dname "CN=localhost" -ext "SAN=dns:localhost,ip:127.0.0.1"
```

`application.properties`:

```properties
server.port=8443
server.ssl.enabled=true
server.ssl.key-store=classpath:lab.p12
server.ssl.key-store-type=PKCS12
server.ssl.key-store-password=${KEYSTORE_PASSWORD}
server.ssl.key-alias=lab
# Solo versiones modernas
server.ssl.enabled-protocols=TLSv1.3,TLSv1.2
```

```bash
export KEYSTORE_PASSWORD='la-clave-que-pusiste'
./mvnw spring-boot:run
curl -vk https://localhost:8443/   # -k acepta el autofirmado (solo en pruebas)
```

## Opción B (recomendada): `mkcert` + SSL bundles

[`mkcert`](https://github.com/FiloSottile/mkcert) crea una CA local y la instala
en tu sistema, así el navegador confía sin advertencias.

```bash
mkcert -install
mkcert localhost 127.0.0.1 ::1     # genera localhost+2.pem y localhost+2-key.pem
```

Desde Spring Boot 3.1 se pueden usar **SSL bundles** con archivos PEM:

```properties
server.port=8443
spring.ssl.bundle.pem.lab.keystore.certificate=classpath:localhost+2.pem
spring.ssl.bundle.pem.lab.keystore.private-key=classpath:localhost+2-key.pem
server.ssl.bundle=lab
```

## Redirigir HTTP a HTTPS y activar HSTS

```java
@Bean
SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
    http
        .redirectToHttps(Customizer.withDefaults())   // Spring Security 6.5+ (antes: requiresChannel)
        .headers(h -> h.httpStrictTransportSecurity(hsts -> hsts
            .includeSubDomains(true)
            .maxAgeInSeconds(31536000)));
    // ... resto de tu configuración
    return http.build();
}
```

Spring Security solo envía HSTS en respuestas **HTTPS**, nunca en HTTP.

## Cuando tu app Java es el cliente

Si tu app llama a un servidor con un certificado de una CA privada, agrega esa CA
a un *truststore*, **nunca desactives la validación**:

```bash
keytool -importcert -alias ca-lab -file ca.pem -keystore truststore.p12 -storetype PKCS12
```

## Buenas prácticas

- **Nunca** subas a git el `.p12`, la clave privada ni la contraseña. Agrega `*.p12` y `*-key.pem` a `.gitignore`.
- En producción, el TLS suele terminarlo un proxy (Nginx, balanceador de la nube) con Let's Encrypt. Spring Boot recibe HTTP interno; configura `server.forward-headers-strategy=framework` para que sepa que la petición original era HTTPS.
- Renueva antes de que venzan (Let's Encrypt dura 90 días y se automatiza).

## Para practicar

```bash
# Inspeccionar el certificado de tu app
openssl s_client -connect localhost:8443 -servername localhost </dev/null \
  | openssl x509 -noout -subject -issuer -dates -ext subjectAltName

# Ver el contenido de tu keystore
keytool -list -v -keystore src/main/resources/lab.p12
```

1. Monta la opción A y abre `https://localhost:8443` en el navegador. Lee la advertencia.
2. Cambia a la opción B y comprueba que la advertencia desaparece.
3. Con `curl` sin `-k` contra la opción A: ¿qué error da y por qué?

## Resumen

- Un certificado une un nombre con una clave pública, firmado por una CA.
- En local: `keytool` (autofirmado) o `mkcert` (sin advertencias).
- En Spring Boot: `server.ssl.*` o SSL bundles, HTTPS obligatorio y HSTS.
