# 06 - Wireshark: ver HTTP vs. HTTPS en tu propia app

## ¿Qué es Wireshark?

**Wireshark** es un analizador de tráfico: captura los paquetes que pasan por una
interfaz de red y los muestra capa por capa (Ethernet, IP, TCP, TLS, HTTP). Es
como poner un micrófono en el cable. → Las capas están en
[07 - Modelos OSI y TCP/IP](../fundamentos/07-modelos-osi-y-tcp-ip.md).

Versión de consola: `tshark`. Alternativa mínima: `tcpdump`.

> Captura solo tu propio tráfico o el de tu laboratorio. Capturar el tráfico de
> otras personas sin permiso es ilegal (ver la nota legal en [07 - nmap](07-nmap.md)).

## Instalación

```bash
sudo apt install wireshark          # Debian/Ubuntu: responde "Sí" a capturar sin root
sudo usermod -aG wireshark $USER    # cierra sesión y vuelve a entrar
```

En Windows, instala Wireshark con **Npcap** y marca "Support loopback traffic".

## Preparación: una app que manda una contraseña

Un controlador mínimo en tu proyecto Spring Boot:

```java
@RestController
class LoginController {
    record Login(String usuario, String clave) {}

    @PostMapping("/login")
    Map<String, String> login(@RequestBody Login l) {
        return Map.of("mensaje", "hola " + l.usuario());
    }
}
```

Arranca dos instancias: una con HTTP y otra con HTTPS (configurada como en
[03 - Certificados](03-certificados-y-https-en-spring-boot.md)).

```bash
./mvnw spring-boot:run -Dspring-boot.run.arguments="--server.port=8080 --server.ssl.enabled=false"
./mvnw spring-boot:run -Dspring-boot.run.arguments="--server.port=8443"
```

> Si tienes Spring Security con CSRF activo, el `POST` dará `403`. Para este
> laboratorio da igual: la petición viaja completa y la verás en la captura.

## Laboratorio 1: HTTP en texto plano

1. Abre Wireshark y elige la interfaz **Loopback: lo** (Windows: *Adapter for loopback traffic capture*).
2. En la barra de filtro escribe `tcp.port == 8080` y empieza a capturar.
3. Manda el login:
   ```bash
   curl -X POST http://localhost:8080/login \
     -H "Content-Type: application/json" -d '{"usuario":"brei","clave":"Secreta123"}'
   ```
4. Detén la captura. Verás:
   - Tres paquetes `SYN`, `SYN, ACK`, `ACK`: el three-way handshake.
   - Un paquete `POST /login HTTP/1.1`.
   - La respuesta `HTTP/1.1 200`.
5. Clic derecho en el `POST` → **Follow → TCP Stream**. Ahí está la contraseña `Secreta123` en texto plano.

## Laboratorio 2: lo mismo por HTTPS

1. Filtro `tcp.port == 8443`, captura de nuevo.
2. Manda el mismo login a `https://localhost:8443/login` (con `-k` si el certificado es autofirmado).
3. Ahora verás:
   - El mismo handshake TCP.
   - `Client Hello` y `Server Hello`: el handshake TLS. Abre el `Client Hello` y busca la extensión **server_name** (SNI) y las versiones soportadas.
   - Después, solo paquetes **Application Data**. Si haces *Follow → TCP Stream* verás bytes sin sentido.
4. Busca `Secreta123` con `Ctrl+F` → *String* → *Packet bytes*. No aparece.

## Laboratorio 3 (opcional): descifrar tu propio TLS

Si el cliente guarda las claves de sesión, Wireshark puede descifrar. Funciona con
`curl`, Firefox y Chrome mediante la variable `SSLKEYLOGFILE`:

```bash
export SSLKEYLOGFILE=$HOME/tls-keys.log
curl -k -X POST https://localhost:8443/login \
  -H "Content-Type: application/json" -d '{"usuario":"brei","clave":"Secreta123"}'
```

En Wireshark: **Edit → Preferences → Protocols → TLS → (Pre)-Master-Secret log
filename** → elige `tls-keys.log`. Ahora el `POST` se ve otra vez.

Lección: TLS protege el **viaje**, pero quien tenga las claves o controle un
extremo (malware, un proxy corporativo con su propia CA) puede leerlo todo.
Borra `tls-keys.log` al terminar.

## Filtros útiles

| Filtro | Qué muestra |
|---|---|
| `http` | Solo tráfico HTTP plano |
| `http.request.method == "POST"` | Solo los POST |
| `tls` | Todo lo que sea TLS |
| `tls.handshake.type == 1` | Solo los Client Hello |
| `tls.handshake.extensions_server_name` | Paquetes con SNI (a qué sitios te conectas) |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Inicios de conexión (útil para ver un escaneo) |
| `tcp.flags.reset == 1` | Conexiones rechazadas (puertos cerrados) |
| `dns` | Consultas DNS |
| `ip.addr == 192.168.1.10` | Todo lo de una IP |

## Captura desde consola

```bash
sudo tcpdump -i lo -w captura.pcap port 8080   # guarda y luego ábrelo en Wireshark
tshark -i lo -f "port 8080" -Y http            # captura y filtra en vivo
```

## Relación con ciberseguridad

- Es la prueba visual de por qué HTTP plano es inaceptable para logins, tokens o cookies.
- En un **SOC** o en análisis forense se revisan capturas `.pcap` para encontrar exfiltración, malware o escaneos.
- Con TLS, el análisis se basa en **metadatos**: IP, SNI, tamaños, tiempos.

## Ejercicios

1. En la captura HTTP, ¿qué puerto de origen usó `curl`? ¿En qué rango está? ([03 - Puertos](../fundamentos/03-puertos.md))
2. En el `Client Hello`, ¿qué versiones de TLS ofrece `curl`? ¿Cuál eligió el servidor en el `Server Hello`?
3. Captura mientras escaneas tu app con `nmap` ([07](07-nmap.md)) y filtra por `tcp.flags.reset == 1`. ¿Qué te dice eso de los puertos cerrados?
4. Captura con el filtro `dns` y abre una web en el navegador. ¿Qué nombres se ven aunque la web sea HTTPS?

## Resumen

- Wireshark captura y decodifica el tráfico capa por capa.
- Por HTTP la contraseña se ve completa; por HTTPS solo ves el handshake y datos cifrados.
- Con `SSLKEYLOGFILE` puedes descifrar tu propio tráfico para depurar.
