# 11 - A09: Security Logging & Alerting Failures (fallos de registro y alertas)

## ¿Qué es?

Si la aplicación **no registra** los eventos de seguridad, o los registra pero
**nadie recibe una alerta**, un ataque puede durar meses sin que nadie se entere.
En 2025 la categoría cambió de nombre ("Monitoring" pasó a "Alerting") para
recalcar que registrar no basta: alguien tiene que enterarse.

## Qué registrar

| Evento | Ejemplo |
|---|---|
| Login correcto y fallido | Usuario, IP, hora, resultado |
| Bloqueo de cuenta | Tras N intentos fallidos |
| Accesos denegados (403) | Alguien probando rutas de admin o ids ajenos |
| Cambios sensibles | Cambio de contraseña, de email, de rol |
| Operaciones de valor | Pagos, transferencias, borrados |
| Errores de validación repetidos | Posible escaneo o fuzzing |

## Qué NO registrar

- Contraseñas, tokens JWT completos, números de tarjeta, datos de salud.
- El body completo de las peticiones de login o pago.

## Ejemplo: eventos de autenticación con Spring Security

```java
@Slf4j
@Component
public class AuditoriaSeguridad {

    @EventListener
    public void loginOk(AuthenticationSuccessEvent e) {
        log.info("evento=login_ok usuario={}", e.getAuthentication().getName());
    }

    @EventListener
    public void loginFallido(AbstractAuthenticationFailureEvent e) {
        log.warn("evento=login_fallido usuario={} motivo={}",
                limpiar(e.getAuthentication().getName()),
                e.getException().getClass().getSimpleName());
    }

    @EventListener
    public void accesoDenegado(AuthorizationDeniedEvent<?> e) {
        log.warn("evento=acceso_denegado usuario={}", e.getAuthentication().get().getName());
    }

    // Evita "log injection": un usuario llamado "ana\nevento=login_ok usuario=admin"
    private static String limpiar(String s) {
        return s == null ? null : s.replaceAll("[\r\n]", "_");
    }
}
```

`AuthorizationDeniedEvent` solo se publica si registras un `AuthorizationEventPublisher`:

```java
@Bean
AuthorizationEventPublisher authorizationEventPublisher(ApplicationEventPublisher publisher) {
    return new SpringAuthorizationEventPublisher(publisher);
}
```

## Log injection

Si escribes en el log un dato del usuario con saltos de línea, puede **falsificar
líneas** del log. Por eso se limpian `\r` y `\n`, o mejor, se usan **logs en
formato JSON** (cada campo escapado):

```properties
# Spring Boot 3.4+: logs estructurados en JSON
logging.structured.format.console=ecs
```

## Añadir contexto a cada línea con MDC

```java
@Component
public class CorrelationIdFilter extends OncePerRequestFilter {
    @Override
    protected void doFilterInternal(HttpServletRequest req, HttpServletResponse res, FilterChain chain)
            throws ServletException, IOException {
        MDC.put("requestId", UUID.randomUUID().toString());
        MDC.put("ip", req.getRemoteAddr());
        try {
            chain.doFilter(req, res);
        } finally {
            MDC.clear();
        }
    }
}
```

## De los logs a las alertas

1. Centraliza los logs (ELK/OpenSearch, Grafana Loki, Datadog...).
2. Define reglas: "más de 20 `login_fallido` desde la misma IP en 5 minutos", "un `acceso_denegado` a `/admin`".
3. Envía la alerta a alguien (correo, Slack, PagerDuty).
4. Protege los logs: solo lectura para la app, retención definida y copia fuera del servidor.

Las métricas de Actuator + Micrometer + Prometheus también sirven para alertar
(por ejemplo, un pico de respuestas 401 o 500).

## Para practicar

1. Añade el componente `AuditoriaSeguridad` a un proyecto y provoca 5 logins fallidos. Revisa el log.
2. Intenta registrar un usuario con un `\n` en el nombre y mira si puedes falsificar una línea. Activa los logs en JSON y compáralo.
3. Busca en tus logs actuales si aparece alguna contraseña o token: `grep -iE "password|bearer" app.log`.

## Resumen

- Registra los eventos de seguridad (logins, 403, cambios sensibles) con usuario, IP y hora.
- Nunca registres secretos y protege contra log injection (JSON o limpiar saltos de línea).
- Sin alertas, los logs no sirven: centraliza y define reglas que avisen a una persona.
