# 06 - A05: Injection (inyección), con foco en inyección SQL

## ¿Qué es la inyección?

Ocurre cuando un dato que manda el usuario se **mezcla con código** y el
intérprete lo ejecuta como parte de ese código. El intérprete puede ser:

| Tipo | Intérprete |
|---|---|
| **SQL injection** | La base de datos (Postgres, MySQL) |
| **XSS** | El navegador (JavaScript). Ver nota [`07-a05-xss.md`](07-a05-xss.md) |
| **Command injection** | El sistema operativo (`Runtime.exec`) |
| **LDAP, JPQL/HQL, expresiones SpEL** | Otros motores de consulta o de expresiones |

La regla de oro: **separar el código de los datos**.

## Inyección SQL: cómo funciona

```java
// VULNERABLE: concatenar el dato en la consulta
String sql = "SELECT * FROM usuarios WHERE username = '" + username + "'";
```

Si el atacante envía `' OR '1'='1`, la consulta queda:

```sql
SELECT * FROM usuarios WHERE username = '' OR '1'='1'
```

y devuelve **todos** los usuarios. Con `'; DROP TABLE usuarios; --` podría
borrar la tabla, y con `' UNION SELECT username, password FROM usuarios --`
leer otras tablas.

## La solución: consultas parametrizadas

Con parámetros, la consulta se envía a Postgres **por separado** de los datos.
El valor nunca se interpreta como SQL, aunque contenga comillas.

### JDBC puro: `PreparedStatement`

```java
String sql = "SELECT id, username FROM usuarios WHERE username = ?";
try (PreparedStatement ps = connection.prepareStatement(sql)) {
    ps.setString(1, username);
    try (ResultSet rs = ps.executeQuery()) { ... }
}
```

### Spring `JdbcTemplate`

```java
// MAL
jdbcTemplate.queryForList("SELECT * FROM productos WHERE nombre = '" + nombre + "'");

// BIEN
jdbcTemplate.query("SELECT * FROM productos WHERE nombre = ?", productoRowMapper, nombre);

// BIEN, con nombres
namedJdbcTemplate.query(
    "SELECT * FROM productos WHERE nombre = :nombre",
    Map.of("nombre", nombre), productoRowMapper);
```

### Spring Data JPA

Los métodos derivados ya son seguros:

```java
Optional<Usuario> findByUsername(String username);    // seguro
List<Producto> findByNombreContainingIgnoreCase(String texto); // seguro
```

`@Query` es seguro **si usas parámetros**:

```java
// BIEN (JPQL con parámetro)
@Query("SELECT u FROM Usuario u WHERE u.email = :email")
Optional<Usuario> buscarPorEmail(@Param("email") String email);

// BIEN (SQL nativo con parámetro)
@Query(value = "SELECT * FROM usuarios WHERE email = :email", nativeQuery = true)
Optional<Usuario> buscarPorEmailNativo(@Param("email") String email);
```

### Ojo: JPA también se puede inyectar

Usar JPA **no te protege** si concatenas al construir la consulta:

```java
// VULNERABLE: inyección JPQL
String jpql = "SELECT u FROM Usuario u WHERE u.username = '" + username + "'";
entityManager.createQuery(jpql, Usuario.class).getResultList();

// SEGURO
entityManager.createQuery("SELECT u FROM Usuario u WHERE u.username = :u", Usuario.class)
             .setParameter("u", username)
             .getResultList();
```

## El caso difícil: `ORDER BY` y nombres de columna

Los parámetros `?` solo sirven para **valores**, no para nombres de columna ni
para `ASC/DESC`. Si ordenas por un campo que elige el usuario, usa una **lista
blanca**:

```java
private static final Set<String> COLUMNAS_PERMITIDAS = Set.of("nombre", "precio", "fecha");

public List<Producto> listar(String orden) {
    if (!COLUMNAS_PERMITIDAS.contains(orden)) {
        throw new IllegalArgumentException("Orden no permitido");
    }
    return productoRepository.findAll(Sort.by(orden));
}
```

## Búsquedas con filtros dinámicos

Para filtros opcionales, no armes el `WHERE` con `+`. Usa **Specifications** o
**Criteria API**, que generan consultas parametrizadas:

```java
public static Specification<Producto> nombreContiene(String texto) {
    return (root, query, cb) -> texto == null ? null
        : cb.like(cb.lower(root.get("nombre")), "%" + texto.toLowerCase() + "%");
}
// productoRepository.findAll(nombreContiene(q).and(precioMenorQue(max)));
// el repositorio debe extender JpaSpecificationExecutor<Producto>
```

## Defensa en profundidad en Postgres

- El usuario de la aplicación **no debe ser superusuario** ni dueño del esquema.
- Dale solo `SELECT, INSERT, UPDATE, DELETE` en sus tablas.
- Validar entradas (`@Size`, `@Pattern`) ayuda, pero **no sustituye** a los parámetros.

```sql
CREATE ROLE app_user LOGIN PASSWORD '...';
GRANT CONNECT ON DATABASE tienda TO app_user;
GRANT USAGE ON SCHEMA public TO app_user;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO app_user;
```

## Command injection (breve)

```java
// MAL: la cadena pasa por la shell
Runtime.getRuntime().exec("ping -c 1 " + host);   // host = "8.8.8.8; rm -rf /"

// MEJOR: argumentos separados, sin shell, y validación del host
new ProcessBuilder("ping", "-c", "1", host).start();
```

Lo ideal es no llamar al sistema operativo y usar una librería Java.

## Para practicar

1. Crea un endpoint `GET /api/usuarios/buscar?nombre=` con `JdbcTemplate` y concatenación. Prueba:
   ```bash
   curl "http://localhost:8080/api/usuarios/buscar?nombre=x'%20OR%20'1'='1"
   ```
   Corrígelo con `?` y repite la prueba.
2. Prueba lo mismo con `entityManager.createQuery` concatenado.
3. Haz un endpoint con `?sort=` y comprueba qué pasa si mandas `sort=nombre;DROP TABLE x`. Añade la lista blanca.
4. En un laboratorio propio (nunca en sistemas ajenos), prueba `sqlmap` contra tu endpoint vulnerable:
   ```bash
   sqlmap -u "http://localhost:8080/api/usuarios/buscar?nombre=x" --batch
   ```

## Resumen

- Nunca concatenes datos del usuario en SQL, JPQL ni comandos.
- `PreparedStatement`, `JdbcTemplate` con `?`, `@Query` con `:param` y Specifications son seguros.
- Para nombres de columna y orden, lista blanca. Usuario de base de datos con mínimo privilegio.
