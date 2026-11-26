# 14 - JWT a fondo: autenticación y sus trampas

## ¿Qué es un JWT?

Un **JSON Web Token** es un texto firmado que el servidor entrega al usuario tras
el login. En cada petición el cliente lo envía en la cabecera:

```
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJhbmEiLCJleHAiOjE3...Sfl2...
```

Tiene **tres partes** separadas por puntos, cada una en Base64URL:

```
HEADER   {"alg":"HS256","typ":"JWT"}
PAYLOAD  {"sub":"ana","roles":["USER"],"iss":"mi-app","iat":1764200000,"exp":1764200900}
FIRMA    HMACSHA256(base64(header) + "." + base64(payload), clave_secreta)
```

**Importante:** el payload **no está cifrado**, solo codificado. Cualquiera puede
leerlo en <https://jwt.io> o con `base64 -d`. La firma solo garantiza que **no fue
modificado**. Nunca metas contraseñas ni datos sensibles en el payload.

## Claims habituales

| Claim | Significado |
|---|---|
| `sub` | Sujeto: el usuario |
| `iss` | Quién emitió el token |
| `aud` | Para quién es el token (qué API) |
| `exp` | Fecha de caducidad (segundos desde 1970) |
| `iat` | Cuándo se emitió |
| `jti` | Id único del token (útil para revocarlo) |

## Firma simétrica vs asimétrica

| Algoritmo | Clave | Cuándo |
|---|---|---|
| **HS256** (HMAC) | Una clave secreta compartida para firmar y verificar | Un solo servicio emite y valida |
| **RS256 / ES256** | Privada para firmar, pública para verificar | Varios servicios validan; o usas un proveedor (Keycloak, Auth0, Cognito) |

## Implementación recomendada en Spring Boot

Usa `spring-boot-starter-oauth2-resource-server`: valida firma, `exp` y `nbf` por
ti, y trae `JwtEncoder` para emitir tokens. No hace falta escribir un filtro a mano.

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-oauth2-resource-server</artifactId>
</dependency>
```

```properties
# Secreto de al menos 256 bits, en Base64, desde una variable de entorno
app.jwt.secret=${JWT_SECRET}
# Generarlo: openssl rand -base64 32
```

### Configuración de claves, encoder y decoder

```java
@Configuration
public class JwtConfig {

    private final SecretKey key;

    public JwtConfig(@Value("${app.jwt.secret}") String secret) {
        this.key = new SecretKeySpec(Base64.getDecoder().decode(secret), "HmacSHA256");
    }

    @Bean
    JwtEncoder jwtEncoder() {
        return new NimbusJwtEncoder(new ImmutableSecret<>(key));
    }

    @Bean
    JwtDecoder jwtDecoder() {
        NimbusJwtDecoder decoder = NimbusJwtDecoder.withSecretKey(key)
                .macAlgorithm(MacAlgorithm.HS256)      // solo acepta HS256
                .build();
        // Además de exp/nbf, exigir el emisor correcto
        decoder.setJwtValidator(JwtValidators.createDefaultWithIssuer("mi-app"));
        return decoder;
    }

    // Leer el claim "roles" como ROLE_xxx para poder usar hasRole("ADMIN")
    @Bean
    JwtAuthenticationConverter jwtAuthenticationConverter() {
        JwtGrantedAuthoritiesConverter roles = new JwtGrantedAuthoritiesConverter();
        roles.setAuthoritiesClaimName("roles");
        roles.setAuthorityPrefix("ROLE_");
        JwtAuthenticationConverter conv = new JwtAuthenticationConverter();
        conv.setJwtGrantedAuthoritiesConverter(roles);
        return conv;
    }

    @Bean
    AuthenticationManager authenticationManager(UserDetailsService uds, PasswordEncoder pe) {
        DaoAuthenticationProvider provider = new DaoAuthenticationProvider(uds);
        provider.setPasswordEncoder(pe);
        return new ProviderManager(provider);
    }
}
```

### Emitir el token en el login

```java
@RestController
@RequestMapping("/api/auth")
@RequiredArgsConstructor
public class AuthController {

    private final AuthenticationManager authManager;
    private final JwtEncoder jwtEncoder;

    public record LoginRequest(@NotBlank String username, @NotBlank String password) { }
    public record TokenResponse(String accessToken, long expiresIn) { }

    @PostMapping("/login")
    public TokenResponse login(@Valid @RequestBody LoginRequest req) {
        // Lanza BadCredentialsException (401) si no es válido
        Authentication auth = authManager.authenticate(
                UsernamePasswordAuthenticationToken.unauthenticated(req.username(), req.password()));

        Instant ahora = Instant.now();
        List<String> roles = auth.getAuthorities().stream()
                .map(GrantedAuthority::getAuthority)
                .map(a -> a.replaceFirst("^ROLE_", ""))
                .toList();

        JwtClaimsSet claims = JwtClaimsSet.builder()
                .issuer("mi-app")
                .subject(auth.getName())
                .issuedAt(ahora)
                .expiresAt(ahora.plus(15, ChronoUnit.MINUTES))   // vida corta
                .id(UUID.randomUUID().toString())                // jti
                .claim("roles", roles)
                .build();

        JwsHeader header = JwsHeader.with(MacAlgorithm.HS256).build();
        String token = jwtEncoder.encode(JwtEncoderParameters.from(header, claims)).getTokenValue();
        return new TokenResponse(token, 900);
    }
}
```

La validación en cada petición la hace `.oauth2ResourceServer(o -> o.jwt(...))`
de la configuración 2 de la nota [13](13-spring-security-configuracion.md).

```bash
TOKEN=$(curl -s -X POST localhost:8080/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"username":"ana","password":"una-clave-larga-123"}' | jq -r .accessToken)

curl -H "Authorization: Bearer $TOKEN" localhost:8080/api/perfil
```

## Las trampas de JWT (lo que más se pregunta en entrevistas)

### 1. Leer el token sin verificar la firma

```java
// VULNERABLE: decodifica el payload y se lo cree
String payload = new String(Base64.getUrlDecoder().decode(token.split("\\.")[1]));
String usuario = new ObjectMapper().readTree(payload).get("sub").asText();
```

El atacante cambia `"sub":"ana"` por `"sub":"admin"` y listo. **Siempre** hay que
verificar la firma con `JwtDecoder` o, si usas la librería JJWT (0.12+):

```java
Claims claims = Jwts.parser()
        .verifyWith(key)            // verifica la firma
        .requireIssuer("mi-app")
        .build()
        .parseSignedClaims(token)   // lanza excepción si la firma o exp no son válidos
        .getPayload();
```

### 2. `alg: none`

Un atacante quita la firma y pone `{"alg":"none"}` en el header. Librerías mal
configuradas lo aceptaban como válido. Defensa: **fijar el algoritmo esperado** en
el servidor (como `macAlgorithm(MacAlgorithm.HS256)`) y no fiarse del `alg` del
token.

### 3. Confusión de algoritmo (RS256 a HS256)

Si el servidor verifica con RS256 y la clave pública es conocida, el atacante
firma un token con **HS256 usando la clave pública como secreto**. Si la librería
elige el algoritmo según el header, lo acepta. Misma defensa: algoritmo fijo.

### 4. Secreto débil

Un HS256 firmado con `"secret"` o `"mi-clave"` se rompe por fuerza bruta en
segundos (`hashcat -m 16500 token.txt diccionario.txt`). Usa al menos **256 bits
aleatorios** (`openssl rand -base64 32`) y guárdalo fuera del código.

### 5. No validar `exp`, `iss` y `aud`

Un token sin caducidad o que no comprueba el emisor sirve para siempre o se
puede reutilizar entre aplicaciones. El decoder de Spring valida `exp` y `nbf`
por defecto; añade `iss` (y `aud` si tienes varias APIs).

### 6. No se puede "cerrar sesión" fácilmente

Un JWT es válido hasta que caduca, aunque el usuario haga logout o le quites
el rol. Soluciones:

- **Access token corto** (5 a 15 minutos).
- **Refresh token** largo, guardado en el servidor (Postgres o Redis), que se **rota** en cada uso y se puede revocar.
- Lista de revocación por `jti` para casos urgentes (cuenta robada).

### 7. Dónde guardarlo en el navegador

| Lugar | Riesgo |
|---|---|
| `localStorage` | Cualquier XSS lo lee y lo roba |
| Cookie `HttpOnly; Secure; SameSite=Strict` | JavaScript no lo lee; hay que **activar CSRF** |
| Memoria (variable JS) + refresh token en cookie `HttpOnly` | Buen equilibrio para SPAs |

### 8. Headers peligrosos: `kid`, `jku`, `x5u`

Si el servidor usa el `kid` del header para buscar la clave (en un archivo o en
la base de datos) sin validarlo, puede haber path traversal o inyección SQL. Si
descarga la clave pública desde `jku` sin lista blanca, el atacante apunta a su
propia clave. Con `NimbusJwtDecoder` y una clave fija o un `jwk-set-uri`
configurado por ti, no pasa.

### 9. Datos sensibles o desactualizados en el payload

El payload es público, y los roles que contiene se congelan hasta que caduca.
Mete lo mínimo (`sub`, `roles`) y, para decisiones críticas, consulta la base de
datos.

## ¿JWT o sesión?

| | Sesión con cookie | JWT |
|---|---|---|
| Estado | En el servidor | En el token (sin estado) |
| Logout / revocar | Inmediato | Difícil (ver trampa 6) |
| Escalar con varias instancias | Necesita sesión compartida (Spring Session + Redis) | Fácil |
| Apps móviles / varios servicios | Más incómodo | Natural |

Para una app web clásica con Thymeleaf, **la sesión es más simple y segura**.
JWT tiene sentido en APIs consumidas por SPAs, móviles o microservicios.

## Para practicar

1. Implementa el login con `JwtEncoder` y protege `/api/perfil`. Pega el token en <https://jwt.io> y lee el payload.
2. Modifica a mano el payload (cambia `sub`) sin rehacer la firma y comprueba que Spring responde 401.
3. Crea un endpoint *vulnerable* que lea el `sub` decodificando Base64 sin verificar, y demuestra que puedes suplantar a otro usuario.
4. Firma un token de prueba con el secreto `secret` y rómpelo con hashcat o con `jwt_tool` (en tu laboratorio).
5. Implementa un refresh token guardado en Postgres con rotación: cada vez que se usa, se borra y se emite uno nuevo.
6. En PortSwigger Web Security Academy, haz los laboratorios gratuitos de "JWT attacks".

## Resumen

- El JWT está firmado, no cifrado: no metas secretos en el payload.
- Verifica siempre la firma con algoritmo fijo, y valida `exp`, `iss` y `aud`.
- Secreto largo y aleatorio, access token corto, refresh token revocable y cuidado con `localStorage`.
