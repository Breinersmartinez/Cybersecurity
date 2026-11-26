# 09 - A07: Authentication Failures (fallos de autenticación)

## ¿Qué es?

Fallos en la forma de comprobar **quién es el usuario** y de mantener su sesión.
Si un atacante puede iniciar sesión como otra persona, todo lo demás da igual.

Problemas típicos:

| Problema | Ataque que permite |
|---|---|
| Sin límite de intentos | **Fuerza bruta** y **credential stuffing** (probar listas de usuario y contraseña filtradas) |
| Contraseñas débiles permitidas (`123456`) | Adivinar contraseñas |
| Mensajes distintos para "usuario no existe" y "contraseña incorrecta" | **Enumeración de usuarios** |
| La sesión no cambia al hacer login | **Session fixation** |
| La sesión o el token no caducan, o el logout no los invalida | Robo de sesión duradero |
| Sin MFA en cuentas importantes | Una contraseña robada basta |
| Contraseñas guardadas sin hash fuerte | Ver nota [05](05-a04-fallos-criptograficos.md) |

## Ejemplo vulnerable: login hecho a mano

```java
@PostMapping("/login")
public ResponseEntity<String> login(@RequestBody LoginRequest req) {
    Usuario u = usuarioRepository.findByUsername(req.username()).orElse(null);
    if (u == null) {
        return ResponseEntity.status(401).body("El usuario no existe");      // enumeración
    }
    if (!u.getPassword().equals(req.password())) {                          // texto plano
        return ResponseEntity.status(401).body("Contraseña incorrecta");
    }
    return ResponseEntity.ok("Bienvenido");                                  // sin límite de intentos
}
```

## Versión segura: delegar en Spring Security

```java
@Service
@RequiredArgsConstructor
public class UsuarioDetailsService implements UserDetailsService {

    private final UsuarioRepository usuarioRepository;

    @Override
    public UserDetails loadUserByUsername(String username) {
        Usuario u = usuarioRepository.findByUsername(username)
                .orElseThrow(() -> new UsernameNotFoundException("Credenciales inválidas"));
        return User.withUsername(u.getUsername())
                .password(u.getPassword())          // hash BCrypt guardado
                .roles(u.getRol().name())
                .accountLocked(u.isBloqueado())
                .build();
    }
}
```

Spring Security, por defecto:

- Compara con `PasswordEncoder` (BCrypt) en tiempo constante.
- Devuelve el **mismo error** si el usuario no existe o la contraseña falla (`BadCredentialsException`).
- Cambia el id de sesión tras el login (protección contra session fixation).

La configuración completa está en la nota [13](13-spring-security-configuracion.md).

## Política de contraseñas razonable (según NIST SP 800-63B)

- Longitud mínima de **12** caracteres (8 como mínimo absoluto) y permitir hasta 64 o más.
- Permitir cualquier carácter, incluidos espacios (frases de contraseña).
- **Comprobar contra listas de contraseñas filtradas** (por ejemplo, la API de Have I Been Pwned con k-anonymity).
- No obligar a cambiarla cada 90 días sin motivo; sí cuando hay sospecha de filtración.

```java
public record RegistroRequest(
        @NotBlank @Size(max = 50) String username,
        @NotBlank @Size(min = 12, max = 128) String password) { }
```

## Bloqueo y limitación de intentos

- Limitar intentos por IP y por usuario (ver rate limiting en la nota [08](08-a06-diseno-inseguro.md)).
- Tras N fallos, bloqueo temporal o CAPTCHA. Cuidado: un bloqueo permanente permite a un atacante bloquear cuentas ajenas a propósito.

```java
@Component
@RequiredArgsConstructor
public class IntentosFallidosListener {

    private final IntentosService intentosService;

    @EventListener
    public void onFallo(AuthenticationFailureBadCredentialsEvent e) {
        intentosService.registrarFallo(e.getAuthentication().getName());
    }

    @EventListener
    public void onExito(AuthenticationSuccessEvent e) {
        intentosService.reiniciar(e.getAuthentication().getName());
    }
}
```

## Sesiones bien gestionadas

```properties
server.servlet.session.timeout=30m
server.servlet.session.cookie.http-only=true
server.servlet.session.cookie.secure=true
server.servlet.session.cookie.same-site=strict
```

- El logout debe invalidar la sesión en el servidor (Spring lo hace en `/logout`).
- Para JWT, ver los problemas de caducidad y revocación en la nota [14](14-jwt-autenticacion.md).

## MFA

Para cuentas de administración, añade un segundo factor (TOTP con apps como
Google Authenticator, o passkeys/WebAuthn). Spring Security 6.4+ incluye soporte
para **one-time tokens** y **passkeys**.

## Para practicar

1. Implementa el login vulnerable y comprueba la enumeración: ¿puedes saber si `admin` existe?
2. Escribe un bucle que pruebe 100 contraseñas contra tu login. Luego añade el límite de intentos y repite.
   ```bash
   for p in $(cat top100.txt); do
     curl -s -o /dev/null -w "%{http_code} $p\n" -u "ana:$p" http://localhost:8080/api/perfil
   done
   ```
3. Inicia sesión y mira en el navegador (F12, pestaña Application) si la cookie `JSESSIONID` cambia antes y después del login, y si tiene `HttpOnly`, `Secure` y `SameSite`.

## Resumen

- No hagas el login a mano: usa Spring Security con `UserDetailsService` y `PasswordEncoder`.
- Mismo mensaje para usuario y contraseña incorrectos; límite de intentos; contraseñas largas.
- Sesiones que caducan, cookies `HttpOnly`/`Secure`/`SameSite` y MFA para cuentas sensibles.
