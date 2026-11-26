# 12 - A10: Mishandling of Exceptional Conditions (manejo incorrecto de condiciones excepcionales)

## ¿Qué es?

Categoría **nueva en 2025**. Trata de lo que pasa cuando algo sale mal: una
excepción, un timeout, una entrada inesperada, un servicio externo caído. Los
problemas típicos son:

- **Fallar abierto (fail open)**: ante un error, la app *permite* en vez de *denegar*.
- **Filtrar información** en los mensajes de error (stack traces, consultas SQL, rutas).
- **Dejar estados a medias**: una operación falla a la mitad y el sistema queda inconsistente.
- No limitar recursos: una entrada enorme o maliciosa agota memoria o CPU.

## Fallar abierto vs fallar cerrado

```java
// MAL: si el servicio de permisos falla, se deja pasar
public boolean puedeAcceder(String usuario, Long recursoId) {
    try {
        return permisosClient.tienePermiso(usuario, recursoId);
    } catch (Exception e) {
        log.error("Error consultando permisos", e);
        return true;   // FAIL OPEN
    }
}
```

```java
// BIEN: ante la duda, se deniega
public boolean puedeAcceder(String usuario, Long recursoId) {
    try {
        return permisosClient.tienePermiso(usuario, recursoId);
    } catch (Exception e) {
        log.error("evento=error_permisos usuario={} recurso={}", usuario, recursoId, e);
        return false;  // FAIL CLOSED
    }
}
```

Lo mismo con un token: si al verificarlo salta una excepción inesperada, el
resultado debe ser "no autenticado", nunca seguir adelante.

## No filtrar detalles: manejador global de errores

```java
// MAL: la respuesta incluye el mensaje interno
@ExceptionHandler(Exception.class)
public ResponseEntity<String> error(Exception e) {
    return ResponseEntity.status(500).body(e.toString()); // "PSQLException: column usuarios.pass..."
}
```

```java
// BIEN: mensaje genérico al cliente, detalle solo en el log
@RestControllerAdvice
@Slf4j
public class ManejadorErrores {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ProblemDetail validacion(MethodArgumentNotValidException e) {
        ProblemDetail pd = ProblemDetail.forStatus(HttpStatus.BAD_REQUEST);
        pd.setTitle("Datos inválidos");
        pd.setProperty("campos", e.getBindingResult().getFieldErrors().stream()
                .map(FieldError::getField).toList());
        return pd;
    }

    @ExceptionHandler(Exception.class)
    public ProblemDetail inesperado(Exception e) {
        String id = UUID.randomUUID().toString();
        log.error("errorId={}", id, e);              // stack trace solo en el servidor
        ProblemDetail pd = ProblemDetail.forStatus(HttpStatus.INTERNAL_SERVER_ERROR);
        pd.setTitle("Error interno");
        pd.setProperty("errorId", id);               // para que soporte lo encuentre en el log
        return pd;
    }
}
```

`ProblemDetail` sigue el estándar RFC 9457 (antes 7807) y viene en Spring 6.

## Transacciones: no dejar estados a medias

```java
@Transactional   // si algo falla, se revierte todo
public void transferir(Long origen, Long destino, BigDecimal monto) {
    cuentaService.retirar(origen, monto);
    cuentaService.depositar(destino, monto);
}
```

Recuerda: por defecto `@Transactional` solo revierte con excepciones **no
comprobadas** (`RuntimeException`). Para las comprobadas usa
`@Transactional(rollbackFor = Exception.class)`. Y no "tragues" la excepción con
un `catch` vacío dentro del método, porque entonces no se revierte nada.

## Limitar recursos

```properties
# Tamaño máximo de subida de archivos
spring.servlet.multipart.max-file-size=5MB
spring.servlet.multipart.max-request-size=5MB
# Tamaño máximo de cabeceras
server.max-http-request-header-size=16KB
```

- Timeouts en todas las llamadas a servicios externos (`RestClient`, `WebClient`, JDBC).
- Paginación obligatoria en listados (`Pageable` con tamaño máximo).
- Cuidado con expresiones regulares sobre entradas del usuario (**ReDoS**): un patrón como `(a+)+$` puede tardar minutos con ciertas cadenas.

## Para practicar

1. Fuerza un error SQL en un endpoint (por ejemplo, una columna que no existe) y mira qué devuelve la API. Añade el `@RestControllerAdvice` y compara.
2. Escribe un método de autorización que haga *fail open* y un test que demuestre que deja pasar cuando el servicio externo lanza una excepción. Corrígelo.
3. Sube un archivo de 50 MB a un endpoint sin límite y luego con el límite configurado.
4. Crea un método `@Transactional` que lance una `IOException` (comprobada) a la mitad y verifica en la base de datos si se revirtió.

## Resumen

- Ante un error, deniega (fail closed).
- Mensajes genéricos al cliente, detalle en el log con un id de error.
- Transacciones para no dejar estados a medias; límites de tamaño, timeouts y paginación.
