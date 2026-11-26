# 04 - Subredes (subnetting)

## ¿Para qué dividir una red?

Una **subred** es un pedazo de una red más grande. Dividir sirve para:

- **Seguridad:** separar servidores, usuarios e invitados, y filtrar el tráfico entre ellos con un firewall (segmentación).
- **Orden:** cada área o servicio tiene su rango.
- **Rendimiento:** menos equipos recibiendo cada broadcast.

Repasa antes la máscara y las IP privadas en
[02 - Direcciones IP y MAC](../fundamentos/02-direcciones-ip-y-mac.md).

## La idea clave: parte de red y parte de host

Una IPv4 tiene 32 bits. La **máscara** dice cuántos son de **red** (fijos) y
cuántos de **host** (para los equipos). La notación **CIDR** `/26` significa
"26 bits de red".

```text
IP:       192.168.1.77   = 11000000.10101000.00000001.01 001101
Máscara:  /26            = 11111111.11111111.11111111.11 000000
                            └──────────── red (26) ──────┘└host(6)┘
```

## Las fórmulas

| Qué | Fórmula | Ejemplo con /26 |
|---|---|---|
| Bits de host | `32 - prefijo` | 32 - 26 = 6 |
| Direcciones por subred | `2^bits_host` | 2^6 = 64 |
| Hosts utilizables | `2^bits_host - 2` | 64 - 2 = 62 |
| Tamaño de bloque | `256 - último octeto de la máscara` | 256 - 192 = 64 |

Se restan 2 porque la **primera** dirección es la de **red** y la **última** es
la de **broadcast**; ninguna se asigna a un equipo.

## Tabla que conviene memorizar

| Prefijo | Máscara | Bloque | Hosts |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |
| /32 | 255.255.255.255 | 1 | 1 (un solo equipo) |

Para prefijos menores a /24 el bloque cae en el tercer octeto: /20 = 255.255.240.0,
bloque de 16 en el tercer octeto, 4094 hosts. /16 = 65 534 hosts.

## Método rápido en 4 pasos

Ejemplo: **192.168.1.77/26**

1. **Bloque:** 256 - 192 = **64**. Las subredes empiezan en 0, 64, 128, 192.
2. **Red:** el múltiplo de 64 más cercano por debajo de 77 → **192.168.1.64**.
3. **Broadcast:** la siguiente subred menos 1 → 128 - 1 = **192.168.1.127**.
4. **Rango de hosts:** de red + 1 a broadcast - 1 → **192.168.1.65 a 192.168.1.126** (62 hosts).

## ¿Dos equipos están en la misma subred?

Si tienen la misma dirección de red, sí, y se hablan directo (por ARP y switch).
Si no, el tráfico debe pasar por el **router/gateway**, y ahí un firewall puede
filtrarlo.

## VLSM: subredes de distinto tamaño

**VLSM** (máscara de longitud variable) consiste en dar a cada grupo solo lo que
necesita. Regla: **asigna primero la subred más grande** y sigue en orden
descendente, para no dejar huecos mal alineados.

## Relación con ciberseguridad

- La **segmentación** limita el movimiento lateral: si comprometen un PC de usuarios, no debería llegar directo a la base de datos.
- Las reglas de firewall, los grupos de seguridad de la nube (AWS, Azure) y `pg_hba.conf` de Postgres se escriben en CIDR. Un `0.0.0.0/0` significa "todo Internet".
- En un pentest, lo primero es saber en qué subred estás para no escanear fuera del alcance autorizado.

## Para practicar

```bash
ip a                    # Linux: tu IP y prefijo (ej. 192.168.1.25/24)
ipconfig                # Windows
ipcalc 192.168.1.77/26  # calcula red, broadcast y rango (apt install ipcalc)
docker network inspect bridge | grep Subnet   # la subred de Docker
```

Haz los ejercicios de [05 - Ejercicios de subredes](05-ejercicios-de-subredes.md)
a mano y verifica con `ipcalc`.

## Resumen

- La máscara separa red y host. Hosts = 2^bits_host - 2.
- Bloque = 256 - octeto de la máscara; red = múltiplo del bloque; broadcast = siguiente red - 1.
- Subredes = segmentación = menos superficie de ataque.
