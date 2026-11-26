# 10 - A08: Software or Data Integrity Failures (fallos de integridad)

## ¿Qué es?

La aplicación **confía en datos o código sin comprobar que no han sido
modificados**. Si el atacante puede alterarlos por el camino o en el origen, la
app los acepta como buenos.

Ejemplos:

- **Deserialización insegura**: recibir un objeto Java serializado y reconstruirlo con `ObjectInputStream`.
- Datos importantes guardados en el cliente (cookie, campo oculto, JWT sin firma) que el servidor cree sin verificar.
- Cargar un script de un CDN sin comprobar su integridad.
- Actualizaciones automáticas o artefactos de CI sin firma.

## Deserialización insegura en Java

```java
// MUY PELIGROSO: deserializar bytes que vienen del usuario
@PostMapping("/importar")
public void importar(@RequestBody byte[] datos) throws Exception {
    try (ObjectInputStream in = new ObjectInputStream(new ByteArrayInputStream(datos))) {
        Object obj = in.readObject(); // puede ejecutar código antes de llegar aquí
    }
}
```

Con librerías comunes en el classpath (ciertas versiones de Commons Collections,
por ejemplo), herramientas como `ysoserial` generan bytes que **ejecutan comandos**
en el servidor al deserializarse.

### Qué hacer

- No usar serialización nativa de Java con datos externos. Usa **JSON con DTOs**:

```java
@PostMapping("/importar")
public void importar(@Valid @RequestBody ImportacionDto dto) { ... } // Jackson -> record concreto
```

- Si es inevitable, usa un filtro de deserialización (JEP 290) con lista blanca:

```java
ObjectInputFilter filtro = ObjectInputFilter.Config.createFilter(
        "com.miapp.dto.*;java.base/*;!*");
in.setObjectInputFilter(filtro);
```

- En Jackson, **no actives** el tipado polimórfico global (`activateDefaultTyping`) ni uses `@JsonTypeInfo(use = Id.CLASS)` con datos externos: permite que el JSON elija qué clase instanciar.

## Datos firmados: no confíes en lo que guarda el cliente

```java
// MAL: el rol viaja en una cookie que el usuario puede editar
@GetMapping("/admin")
public String admin(@CookieValue("rol") String rol) {
    if (!rol.equals("ADMIN")) throw new AccessDeniedException("No");
    ...
}
```

Lo correcto es que el rol salga de la sesión del servidor o de un token **firmado**
y verificado (JWT con firma comprobada, ver nota [14](14-jwt-autenticacion.md)).
Si necesitas que un dato viaje por el cliente, fírmalo con HMAC y verifica la
firma al recibirlo.

## Scripts de terceros: Subresource Integrity (SRI)

```html
<script src="https://cdn.ejemplo.com/lib.min.js"
        integrity="sha384-oqVuAfXRKap7fdgcCY5uykM6+R9GqQ8K/uxy9rx7HNQlGYl1kPzQho1wx4JwY8wC"
        crossorigin="anonymous"></script>
```

Si el CDN es comprometido y el archivo cambia, el hash no coincide y el navegador
no lo ejecuta.

## Integridad del pipeline (relación con A03)

- Firmar artefactos y verificar la firma antes de desplegar (Sigstore/cosign para imágenes Docker).
- Proteger la rama principal: revisiones obligatorias y nada de pushes directos.
- No ejecutar en CI código de pull requests externos con acceso a secretos.

## Para practicar

1. Crea un endpoint que deserialice con `ObjectInputStream` y añade el filtro `ObjectInputFilter` con lista blanca. Comprueba que rechaza una clase no permitida (por ejemplo, un `java.util.HashMap` si no está en la lista).
2. Haz un endpoint que lea el rol de una cookie, cámbiala en el navegador (F12, Application, Cookies) y entra como admin. Luego corrígelo leyendo el rol de `Authentication`.
3. Calcula un hash SRI de un archivo:
   ```bash
   cat lib.min.js | openssl dgst -sha384 -binary | openssl base64 -A
   ```

## Resumen

- Nunca deserialices objetos Java que vengan de fuera; usa JSON con DTOs concretos.
- Lo que guarda el cliente puede ser modificado: fírmalo o guárdalo en el servidor.
- SRI para scripts externos y firma de artefactos en el pipeline.
