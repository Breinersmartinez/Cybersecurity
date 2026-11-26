# 03 - A02: Security Misconfiguration (configuración de seguridad incorrecta)

## ¿Qué es?

La aplicación tiene un código correcto, pero está **mal configurada**: opciones
por defecto, funciones de depuración encendidas, endpoints internos expuestos o
cabeceras de seguridad ausentes. En 2025 subió al puesto 2.

## Errores típicos en Spring Boot

| Error | Riesgo |
|---|---|
| `management.endpoints.web.exposure.include=*` en producción | `/actuator/env`, `/actuator/heapdump` exponen variables y memoria (contraseñas incluidas) |
| `server.error.include-stacktrace=always` | El atacante ve clases, versiones y rutas internas |
| Consola H2 activa (`spring.h2.console.enabled=true`) | Acceso directo a la base de datos |
| CORS con `allowedOrigins("*")` y credenciales | Cualquier web puede llamar a tu API como el usuario |
| Contraseñas en `application.properties` subido a Git | Fuga de credenciales |
| `spring.jpa.show-sql=true` y logs en DEBUG en producción | Datos sensibles en los logs |
| Swagger UI público en producción | Mapa completo de la API para el atacante |

## Ejemplo vulnerable

```properties
# application.properties (MAL en producción)
management.endpoints.web.exposure.include=*
server.error.include-stacktrace=always
server.error.include-message=always
spring.datasource.password=postgres123
```

## Versión segura con perfiles

```properties
# application-prod.properties
management.endpoints.web.exposure.include=health,info
management.endpoint.health.show-details=never
server.error.include-stacktrace=never
server.error.include-message=never
spring.datasource.password=${DB_PASSWORD}   # viene de una variable de entorno
springdoc.swagger-ui.enabled=false
```

Arranca con `--spring.profiles.active=prod`. Los secretos van en variables de
entorno o en un gestor de secretos (Vault, AWS Secrets Manager), nunca en Git.

## CORS bien configurado

```java
@Bean
CorsConfigurationSource corsConfigurationSource() {
    CorsConfiguration config = new CorsConfiguration();
    config.setAllowedOrigins(List.of("https://mi-frontend.com")); // nunca "*" con credenciales
    config.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE"));
    config.setAllowedHeaders(List.of("Authorization", "Content-Type"));
    config.setAllowCredentials(true);

    UrlBasedCorsConfigurationSource source = new UrlBasedCorsConfigurationSource();
    source.registerCorsConfiguration("/api/**", config);
    return source;
}
// y en el SecurityFilterChain: http.cors(Customizer.withDefaults())
```

## Cabeceras de seguridad

Spring Security ya añade varias por defecto (`X-Content-Type-Options`,
`X-Frame-Options`, `Cache-Control`, `Strict-Transport-Security` en HTTPS). Puedes
reforzarlas:

```java
http.headers(headers -> headers
    .contentSecurityPolicy(csp -> csp.policyDirectives("default-src 'self'; frame-ancestors 'none'"))
    .referrerPolicy(ref -> ref.policy(ReferrerPolicyHeaderWriter.ReferrerPolicy.NO_REFERRER))
    .httpStrictTransportSecurity(hsts -> hsts.includeSubDomains(true).maxAgeInSeconds(31536000))
);
```

| Cabecera | Para qué |
|---|---|
| `Strict-Transport-Security` | Obliga a usar HTTPS |
| `Content-Security-Policy` | Limita de dónde se cargan scripts (freno a XSS) |
| `X-Frame-Options` / `frame-ancestors` | Evita que te metan en un iframe (clickjacking) |
| `X-Content-Type-Options: nosniff` | El navegador no "adivina" el tipo de archivo |

## Para practicar

1. Activa `include=*` en un proyecto de prueba y abre `/actuator/env` y `/actuator/beans`. Observa qué información se ve.
2. Revisa las cabeceras de tu app: `curl -I http://localhost:8080/`. Compáralas con las de un sitio grande.
3. Pasa tu proyecto por `git log -p | grep -i password` y comprueba que no hay secretos en el historial.

## Resumen

- Configuración distinta por entorno: lo de desarrollo no va a producción.
- Actuator solo `health` e `info`; sin stacktraces en las respuestas.
- Secretos fuera del código; CORS con orígenes concretos; cabeceras de seguridad activas.
