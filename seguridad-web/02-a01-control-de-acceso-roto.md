# 02 - A01: Broken Access Control (control de acceso roto)

## ¿Qué es?

El usuario está autenticado (sabemos quién es), pero la aplicación **no comprueba
si tiene permiso** para lo que pide. Es el riesgo número 1 del OWASP Top 10:2025.

Ejemplos típicos:

- **IDOR** (Insecure Direct Object Reference): cambiar `/api/pedidos/15` por `/api/pedidos/16` y ver el pedido de otra persona.
- Un usuario normal que entra a `/admin` porque solo se ocultó el botón en el frontend.
- Cambiar `"rol": "USER"` por `"rol": "ADMIN"` en el body de un registro.
- **SSRF** (Server-Side Request Forgery): la app descarga una URL que manda el usuario y el atacante le pasa `http://169.254.169.254/` (metadatos de la nube) o `http://localhost:8080/actuator`.

## Ejemplo vulnerable: IDOR

```java
@GetMapping("/api/pedidos/{id}")
public Pedido verPedido(@PathVariable Long id) {
    // Cualquiera autenticado puede ver cualquier pedido
    return pedidoRepository.findById(id).orElseThrow();
}
```

## Versión segura

```java
@GetMapping("/api/pedidos/{id}")
public PedidoDto verPedido(@PathVariable Long id, Authentication auth) {
    // Se busca el pedido por id Y por dueño: si no es suyo, no existe para él
    Pedido pedido = pedidoRepository
            .findByIdAndUsuarioUsername(id, auth.getName())
            .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
    return PedidoDto.from(pedido);
}
```

```java
public interface PedidoRepository extends JpaRepository<Pedido, Long> {
    Optional<Pedido> findByIdAndUsuarioUsername(Long id, String username);
}
```

Se responde **404** y no 403 para no confirmar que el pedido existe.

## Autorización por método con Spring Security

```java
@Configuration
@EnableMethodSecurity   // activa @PreAuthorize
public class MethodSecurityConfig { }
```

```java
@Service
public class UsuarioService {

    @PreAuthorize("hasRole('ADMIN')")
    public void borrarUsuario(Long id) { ... }

    // Solo el propio usuario o un admin
    @PreAuthorize("#username == authentication.name or hasRole('ADMIN')")
    public PerfilDto verPerfil(String username) { ... }
}
```

## Mass assignment: no uses la entidad como body

```java
// MAL: el cliente puede mandar {"username":"x","rol":"ADMIN"}
@PostMapping("/registro")
public Usuario registrar(@RequestBody Usuario usuario) {
    return usuarioRepository.save(usuario);
}

// BIEN: un DTO con solo los campos permitidos
public record RegistroRequest(
        @NotBlank @Size(max = 50) String username,
        @NotBlank @Size(min = 12, max = 128) String password) { }

@PostMapping("/registro")
public UsuarioDto registrar(@Valid @RequestBody RegistroRequest req) {
    return usuarioService.registrar(req); // el rol lo pone el servidor: USER
}
```

## SSRF en pocas líneas

```java
// MAL: el servidor pide cualquier URL que mande el usuario
restClient.get().uri(urlDelUsuario).retrieve().body(String.class);
```

Defensa: lista blanca de dominios permitidos, solo `https`, resolver el host y
rechazar IP privadas o de loopback (`10.x`, `192.168.x`, `127.x`, `169.254.x`), y
no devolver la respuesta cruda al usuario.

## Buenas prácticas

- **Denegar por defecto**: todo endpoint requiere autenticación salvo los que declares públicos.
- Comprobar la propiedad del recurso **en el servidor**, en cada petición.
- No confiar en datos que manda el cliente para decidir permisos (rol, userId en el body).
- Usar DTOs de entrada, nunca la entidad JPA directamente.
- Escribir tests de autorización (ver abajo).

## Para practicar

1. Crea un endpoint `GET /api/notas/{id}` vulnerable a IDOR con dos usuarios. Comprueba con `curl` que el usuario A ve las notas de B. Corrígelo.
2. Escribe un test que lo verifique:

```java
@Test
@WithMockUser(username = "ana")
void noPuedeVerNotaDeOtro() throws Exception {
    mockMvc.perform(get("/api/notas/{id}", idNotaDeLuis))
           .andExpect(status().isNotFound());
}
```

3. En Juice Shop, intenta ver la cesta de otro usuario cambiando el id en la petición.

## Resumen

- Autenticado no significa autorizado: verifica el permiso en cada acceso.
- Filtra siempre por dueño (`findByIdAndUsuario...`) y usa `@PreAuthorize`.
- DTOs de entrada para evitar mass assignment; lista blanca para evitar SSRF.
