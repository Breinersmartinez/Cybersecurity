# 08 - A06: Insecure Design (diseño inseguro)

## ¿Qué es?

El problema no es un bug en una línea de código, sino que **la funcionalidad se
pensó sin tener en cuenta al atacante**. Aunque el código esté perfecto, el
diseño permite el abuso. Esto no se arregla con un parche: hay que rediseñar.

Ejemplos:

- Un login sin límite de intentos permite probar millones de contraseñas.
- Un cupón de descuento que se puede aplicar varias veces al mismo pedido.
- Un flujo de compra donde el **precio lo manda el cliente**.
- Recuperar contraseña con "pregunta secreta" (la respuesta se encuentra en redes sociales).
- Un endpoint de transferencia sin control de concurrencia (dos peticiones a la vez duplican el saldo).

## Ejemplo: el precio viene del cliente

```java
// MAL DISEÑO: el servidor confía en el total que manda el frontend
public record CompraRequest(Long productoId, int cantidad, BigDecimal total) { }

@PostMapping("/api/compras")
public void comprar(@RequestBody CompraRequest req) {
    pagoService.cobrar(req.total()); // el atacante manda total = 0.01
}
```

```java
// BUEN DISEÑO: el servidor calcula todo lo que importa
public record CompraRequest(
        @NotNull Long productoId,
        @Min(1) @Max(10) int cantidad) { }

@PostMapping("/api/compras")
public void comprar(@Valid @RequestBody CompraRequest req, Authentication auth) {
    Producto p = productoRepository.findById(req.productoId()).orElseThrow();
    BigDecimal total = p.getPrecio().multiply(BigDecimal.valueOf(req.cantidad()));
    pagoService.cobrar(auth.getName(), total);
}
```

## Ejemplo: condiciones de carrera (race conditions)

```java
// MAL: dos peticiones simultáneas leen el mismo saldo y ambas pasan la validación
@Transactional
public void retirar(Long cuentaId, BigDecimal monto) {
    Cuenta c = cuentaRepository.findById(cuentaId).orElseThrow();
    if (c.getSaldo().compareTo(monto) < 0) throw new SaldoInsuficienteException();
    c.setSaldo(c.getSaldo().subtract(monto));
}
```

Soluciones: bloqueo optimista con `@Version` en la entidad, bloqueo pesimista
(`@Lock(LockModeType.PESSIMISTIC_WRITE)`), o una actualización atómica en SQL:

```java
@Modifying
@Query("UPDATE Cuenta c SET c.saldo = c.saldo - :monto WHERE c.id = :id AND c.saldo >= :monto")
int retirar(@Param("id") Long id, @Param("monto") BigDecimal monto); // devuelve 0 si no alcanza
```

## Ejemplo: limitar intentos (rate limiting)

Con la librería **Bucket4j** (o en el API gateway / Nginx):

```java
private final Map<String, Bucket> buckets = new ConcurrentHashMap<>();

private Bucket bucketPara(String ip) {
    return buckets.computeIfAbsent(ip, k -> Bucket.builder()
            .addLimit(Bandwidth.builder().capacity(5).refillGreedy(5, Duration.ofMinutes(1)).build())
            .build());
}

@PostMapping("/login")
public ResponseEntity<?> login(@RequestBody LoginRequest req, HttpServletRequest http) {
    if (!bucketPara(http.getRemoteAddr()).tryConsume(1)) {
        return ResponseEntity.status(HttpStatus.TOO_MANY_REQUESTS).build();
    }
    ...
}
```

En producción, guarda los contadores en Redis para que funcione con varias instancias.

## Herramientas de diseño seguro

- **Modelado de amenazas** antes de programar: para cada funcionalidad, pregúntate "¿cómo abusaría yo de esto?". El método **STRIDE** ayuda a no olvidar nada:

| Letra | Amenaza | Pregunta |
|---|---|---|
| S | Spoofing | ¿Alguien puede hacerse pasar por otro? |
| T | Tampering | ¿Puede modificar datos que no debe? |
| R | Repudiation | ¿Puede negar que hizo algo? (faltan logs) |
| I | Information disclosure | ¿Puede ver datos ajenos? |
| D | Denial of service | ¿Puede tumbar el servicio? |
| E | Elevation of privilege | ¿Puede conseguir más permisos? |

- **Historias de abuso** junto a las historias de usuario: "Como atacante, quiero aplicar el cupón 100 veces...".
- Límites de negocio: máximos por pedido, por día, por usuario.

## Para practicar

1. Toma un proyecto tuyo (por ejemplo, una tienda o un CRUD) y haz una tabla STRIDE de tres funcionalidades.
2. Implementa el endpoint de retirar saldo vulnerable y lánzale 20 peticiones en paralelo:
   ```bash
   seq 20 | xargs -P 20 -I{} curl -s -X POST "http://localhost:8080/api/cuentas/1/retirar?monto=100"
   ```
   Mira el saldo final. Corrígelo con la consulta atómica y repite.
3. Añade rate limiting al login y prueba con un bucle de `curl`.

## Resumen

- El diseño inseguro no se arregla con un parche: hay que pensar en el abuso desde el principio.
- El servidor calcula lo importante (precios, permisos, saldos); el cliente solo pide.
- Modelado de amenazas (STRIDE), límites de negocio, rate limiting y control de concurrencia.
