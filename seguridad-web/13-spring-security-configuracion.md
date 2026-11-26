# 13 - Spring Security a fondo: configuración

Esta nota junta lo visto en A01, A02 y A07 en una configuración real. El código
es para **Spring Boot 3.x / 4.x** (Spring Security 6.x / 7.x), que usa
`SecurityFilterChain` y el estilo con lambdas. `WebSecurityConfigurerAdapter`
ya no existe: si lo ves en un tutorial, es antiguo.

## Cómo funciona por dentro

Cada petición HTTP pasa por una **cadena de filtros** antes de llegar a tu
controlador:

```
Petición -> [CorsFilter] -> [CsrfFilter] -> [Filtro de autenticación]
         -> [ExceptionTranslationFilter] -> [AuthorizationFilter] -> Controlador
```

| Pieza | Qué hace |
|---|---|
| `SecurityFilterChain` | Tu configuración: qué rutas son públicas, cómo se autentica, etc. |
| `AuthenticationManager` | Recibe usuario y contraseña (o token) y decide si son válidos |
| `UserDetailsService` | Carga el usuario desde tu base de datos |
| `PasswordEncoder` | Compara contraseñas con su hash (BCrypt) |
| `SecurityContextHolder` | Guarda el usuario autenticado de la petición actual |

Si añades `spring-boot-starter-security` sin configurar nada, **todo** queda
protegido con un usuario `user` y una contraseña aleatoria que sale en el log.

## Configuración 1: aplicación web con sesión (Thymeleaf)

```java
@Configuration
@EnableWebSecurity
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    SecurityFilterChain web(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/", "/login", "/registro", "/css/**", "/js/**").permitAll()
                .requestMatchers("/admin/**").hasRole("ADMIN")
                .anyRequest().authenticated()          // denegar por defecto
            )
            .formLogin(form -> form
                .loginPage("/login")
                .defaultSuccessUrl("/inicio", true)
                .permitAll()
            )
            .logout(logout -> logout
                .logoutUrl("/logout")
                .deleteCookies("JSESSIONID")
            )
            .sessionManagement(s -> s
                .sessionFixation(f -> f.changeSessionId())
                .maximumSessions(1)                    // una sesión por usuario
            )
            .headers(h -> h
                .contentSecurityPolicy(csp -> csp.policyDirectives("default-src 'self'"))
            );
        // CSRF queda ACTIVADO por defecto: es lo correcto con sesiones y cookies
        return http.build();
    }

    @Bean
    PasswordEncoder passwordEncoder() {
        return PasswordEncoderFactories.createDelegatingPasswordEncoder();
    }
}
```

Con el `UserDetailsService` de la nota [09](09-a07-fallos-de-autenticacion.md)
como bean, Spring lo usa automáticamente en el login.

## CSRF: cuándo activarlo y cuándo no

**CSRF** (Cross-Site Request Forgery): una web maliciosa hace que el navegador de
la víctima envíe una petición a tu app. Como el navegador **adjunta las cookies
solo**, la petición llega autenticada.

| Tipo de app | ¿CSRF? |
|---|---|
| Sesión con cookie (`JSESSIONID`), formularios | **Sí, activado** (por defecto). Thymeleaf añade el token solo en `th:action` |
| API REST con JWT en la cabecera `Authorization` | Se puede desactivar: el navegador no añade esa cabecera solo |
| SPA que guarda el JWT **en una cookie** | **Sí, activado**: vuelve a ser una cookie. Usa `CookieCsrfTokenRepository` |

Desactivar CSRF "porque da error 403" en una app con sesión es un fallo de
seguridad, no una solución.

## Configuración 2: API REST sin estado con JWT

```java
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    http
        .securityMatcher("/api/**")
        .csrf(csrf -> csrf.disable())                  // solo porque el token va en la cabecera
        .cors(Customizer.withDefaults())
        .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers(HttpMethod.POST, "/api/auth/login").permitAll()
            .requestMatchers("/api/admin/**").hasRole("ADMIN")
            .anyRequest().authenticated()
        )
        .oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()))   // valida el JWT
        .exceptionHandling(e -> e
            .authenticationEntryPoint(new BearerTokenAuthenticationEntryPoint())   // 401
            .accessDeniedHandler(new BearerTokenAccessDeniedHandler())            // 403
        );
    return http.build();
}
```

El detalle de cómo se emite y valida el JWT está en la nota [14](14-jwt-autenticacion.md).

## Varias cadenas en la misma app

Puedes tener la API y la web en la misma aplicación con dos `SecurityFilterChain`.
La que tiene `securityMatcher` va primero:

```java
@Bean @Order(1) SecurityFilterChain api(HttpSecurity http) { ... .securityMatcher("/api/**") ... }
@Bean @Order(2) SecurityFilterChain web(HttpSecurity http) { ... }
```

## Errores comunes de configuración

| Error | Consecuencia |
|---|---|
| `.anyRequest().permitAll()` al final | Todo lo que olvidaste proteger queda abierto |
| Poner una regla general antes de una específica | Las reglas se evalúan **en orden**: `/admin/**` debe ir antes de `anyRequest()` |
| `hasRole("ROLE_ADMIN")` | `hasRole` ya añade `ROLE_`; queda `ROLE_ROLE_ADMIN` y nadie entra |
| `web.ignoring()` para rutas de la API | Esas rutas se saltan **todos** los filtros, incluidas las cabeceras de seguridad |
| `csrf.disable()` con sesiones | Abre la puerta a CSRF |
| Olvidar `@EnableMethodSecurity` | Los `@PreAuthorize` no hacen nada, en silencio |

## Obtener el usuario actual

```java
@GetMapping("/api/perfil")
public PerfilDto perfil(@AuthenticationPrincipal Jwt jwt) {           // con JWT
    return perfilService.de(jwt.getSubject());
}

@GetMapping("/perfil")
public String perfil(@AuthenticationPrincipal UserDetails user, Model model) {   // con sesión
    model.addAttribute("nombre", user.getUsername());
    return "perfil";
}
```

## Tests de seguridad

```java
@WebMvcTest(AdminController.class)
@Import(SecurityConfig.class)
class AdminControllerTest {

    @Autowired MockMvc mockMvc;
    @MockitoBean JwtDecoder jwtDecoder;   // la cadena de la API lo necesita para arrancar

    @Test
    void sinLoginDa401() throws Exception {
        mockMvc.perform(get("/api/admin/usuarios")).andExpect(status().isUnauthorized());
    }

    @Test
    void usuarioNormalDa403() throws Exception {
        mockMvc.perform(get("/api/admin/usuarios").with(jwt()))
               .andExpect(status().isForbidden());
    }

    @Test
    void adminDa200() throws Exception {
        mockMvc.perform(get("/api/admin/usuarios")
                .with(jwt().authorities(new SimpleGrantedAuthority("ROLE_ADMIN"))))
               .andExpect(status().isOk());
    }
}
```

(`jwt()` viene de `SecurityMockMvcRequestPostProcessors`, en `spring-security-test`).

## Para practicar

1. Crea un proyecto con `web`, `security`, `data-jpa`, `postgresql` y `validation`. Arráncalo sin configurar nada y entra con el usuario `user` y la contraseña del log.
2. Implementa la configuración 1 con usuarios en Postgres (`UserDetailsService` + BCrypt) y dos roles.
3. Desactiva CSRF, crea un HTML en otro puerto con un formulario que haga `POST` a tu app y comprueba que la acción se ejecuta estando logueado. Vuelve a activarlo.
4. Escribe los tres tests (401, 403, 200) para una ruta de administración.
5. Activa `logging.level.org.springframework.security=TRACE` y lee por qué filtros pasa una petición.

## Resumen

- `SecurityFilterChain` con lambdas, denegar por defecto y reglas de lo específico a lo general.
- CSRF activado con sesiones y cookies; se puede desactivar solo si el token va en `Authorization`.
- `@EnableMethodSecurity` para `@PreAuthorize`, y tests que comprueben 401, 403 y 200.
