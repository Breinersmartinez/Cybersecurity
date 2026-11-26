# 05 - A04: Cryptographic Failures (fallos criptográficos)

## ¿Qué es?

Datos sensibles (contraseñas, tarjetas, datos personales, tokens) que se guardan
o se envían **sin protección**, o con algoritmos débiles o mal usados.

## Tres conceptos que no hay que confundir

| Técnica | ¿Reversible? | Uso | Ejemplo |
|---|---|---|---|
| **Codificar** (encoding) | Sí, sin clave | Representar datos | Base64, URL encoding. **No es seguridad** |
| **Cifrar** (encryption) | Sí, con clave | Proteger datos que necesitas leer después | AES-GCM, TLS |
| **Hash** | No | Verificar sin guardar el original | SHA-256; para contraseñas, BCrypt o Argon2 |

## Contraseñas: siempre con hash lento y con sal

```java
// MAL: texto plano, MD5 o SHA-256 sin más
usuario.setPassword(req.password());
usuario.setPassword(DigestUtils.md5Hex(req.password()));
```

```java
// BIEN: BCrypt (incluye sal aleatoria y es lento a propósito)
@Bean
PasswordEncoder passwordEncoder() {
    return PasswordEncoderFactories.createDelegatingPasswordEncoder(); // usa bcrypt por defecto
}

// Al registrar
usuario.setPassword(passwordEncoder.encode(req.password()));

// Al comprobar (Spring Security lo hace solo en el login)
passwordEncoder.matches(passwordIntroducida, usuario.getPassword());
```

El hash queda así: `{bcrypt}$2a$10$N9qo8uLOickgx2ZMRZoMye...`. El prefijo
`{bcrypt}` permite cambiar de algoritmo en el futuro (por ejemplo a Argon2) sin
romper las contraseñas existentes.

**¿Por qué no SHA-256?** Porque es rápido: una GPU calcula miles de millones por
segundo. BCrypt y Argon2 están diseñados para ser lentos y frenar la fuerza bruta.

## Datos en tránsito: HTTPS siempre

- Todo el tráfico con TLS 1.2 o superior (mejor 1.3).
- Activar HSTS (ver nota 03).
- Si la conexión a Postgres sale de la máquina, también cifrada:

```properties
spring.datasource.url=jdbc:postgresql://db:5432/app?sslmode=verify-full
```

## Datos en reposo: cifrar campos sensibles

Para datos que sí necesitas leer (por ejemplo, un número de documento), cifra
con un algoritmo moderno y autenticado como **AES-GCM**:

```java
// Esquema simplificado: la clave viene de un gestor de secretos, nunca del código
Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
byte[] iv = new byte[12];
new SecureRandom().nextBytes(iv);           // IV nuevo en cada cifrado
cipher.init(Cipher.ENCRYPT_MODE, clave, new GCMParameterSpec(128, iv));
byte[] cifrado = cipher.doFinal(texto.getBytes(StandardCharsets.UTF_8));
// Guarda iv + cifrado juntos
```

Errores típicos: usar `AES/ECB` (revela patrones), reutilizar el IV, usar
`new Random()` en vez de `SecureRandom`, o escribir la clave en el código.

## Otros errores frecuentes

- Guardar tokens o secretos en `localStorage` o en logs.
- Generar tokens de recuperación de contraseña con `Random` o con el id del usuario.
- Devolver la contraseña (aunque sea el hash) en el JSON del usuario. Usa DTOs.
- Inventar tu propio algoritmo de cifrado.

## Para practicar

1. Genera el hash BCrypt de la misma contraseña dos veces y comprueba que salen distintos (por la sal), pero `matches` devuelve `true` en ambos.
2. Mide cuánto tarda `encode` con fuerza 10 y con fuerza 14: `new BCryptPasswordEncoder(14)`.
3. Busca en tus proyectos cualquier `MessageDigest.getInstance("MD5")` o `new Random()` usado para algo de seguridad.

## Resumen

- Codificar no es cifrar. Base64 no protege nada.
- Contraseñas con BCrypt o Argon2 vía `PasswordEncoder`; nunca MD5 ni SHA a secas.
- HTTPS en todo el tráfico, AES-GCM para datos en reposo y claves fuera del código.
