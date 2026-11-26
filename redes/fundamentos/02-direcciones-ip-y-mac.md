# 02 - Direcciones IP y MAC

Cada equipo en una red tiene dos "identificaciones" principales: la **IP** y la
**MAC**. Se parecen a la dirección de tu casa y a tu número de cédula.

## Dirección IP

La **dirección IP** es la "dirección postal" de un equipo dentro de la red. Sirve
para saber **a dónde** enviar los paquetes. Puede cambiar si el equipo se mueve
a otra red.

### IPv4

- Formato: 4 números del 0 al 255 separados por puntos. Ejemplo: `192.168.1.10`.
- Son 32 bits, lo que da unos 4.300 millones de direcciones. Ya no alcanzan para todos.

### IPv6

- Formato: 8 bloques hexadecimales separados por `:`. Ejemplo: `2001:db8::1`.
- Son 128 bits, una cantidad prácticamente ilimitada de direcciones.

### IP pública y privada

| Tipo | Para qué sirve | Rangos IPv4 |
|---|---|---|
| **Privada** | Uso dentro de una LAN. No sale directamente a Internet. | `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` |
| **Pública** | Identifica tu red en Internet. La asigna tu proveedor (ISP). | El resto, salvo rangos reservados |

El router usa **NAT** (Network Address Translation) para que muchos equipos con IP
privada salgan a Internet usando una sola IP pública.

### Máscara de subred y gateway

- **Máscara de subred** (ej. `255.255.255.0` o `/24`): indica qué parte de la IP es la red y qué parte es el equipo. Con `/24`, todos los equipos `192.168.1.x` están en la misma red.
- **Puerta de enlace (gateway):** la IP del router. Es a donde el equipo envía todo lo que va fuera de su red.

### Direcciones especiales

- `127.0.0.1` (localhost): el propio equipo.
- `0.0.0.0`: "cualquier dirección" o "sin dirección".
- `x.x.x.255` en una red `/24`: dirección de broadcast (a todos los equipos de la red).

## Dirección MAC

La **dirección MAC** es el identificador físico de la tarjeta de red. Viene
grabada de fábrica y sirve para entregar datos **dentro de la misma red local**.

- Formato: 6 pares hexadecimales. Ejemplo: `3C:52:82:1A:9F:04`.
- Los primeros 3 pares (OUI) identifican al fabricante.
- Se puede cambiar por software (*MAC spoofing*), así que no es una prueba fuerte de identidad.

## IP vs. MAC

| | IP | MAC |
|---|---|---|
| Capa (OSI) | 3 - Red | 2 - Enlace |
| Alcance | Entre redes (hasta Internet) | Solo dentro de la red local |
| ¿Cambia? | Sí, según la red | Normalmente no |
| Analogía | Dirección de la casa | Número de cédula |

## ARP: el puente entre IP y MAC

Cuando tu PC quiere hablar con `192.168.1.20` en su misma red, necesita su MAC.
Usa **ARP** (Address Resolution Protocol): pregunta a todos "¿quién tiene
192.168.1.20?" y el dueño responde con su MAC.

## Relación con ciberseguridad

- **ARP spoofing:** un atacante responde con su propia MAC para interceptar el tráfico (ataque *man-in-the-middle*).
- **MAC filtering** en Wi‑Fi es una defensa débil porque la MAC se puede falsificar.
- Las IP aparecen en todos los logs: son clave para rastrear de dónde viene un ataque.

## Para practicar

```bash
ip a                 # Ver tu IP y tu MAC (Linux)
ip route             # Ver tu gateway
ip neigh             # Ver la tabla ARP (IP ↔ MAC)
curl ifconfig.me     # Ver tu IP pública
```

## Resumen

- La IP dice **a dónde** va un paquete. La MAC dice **a qué tarjeta** se entrega en la red local.
- Las IP privadas se usan dentro de la LAN y salen a Internet gracias a NAT.
- ARP traduce IP a MAC.
