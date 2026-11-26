# 05 - Ejercicios de subredes

Resuélvelos a mano primero, con el método de [04 - Subredes](04-subredes.md).
Las respuestas están al final. Luego compruébalas con `ipcalc`.

## Nivel 1: calcular red, broadcast y rango

Para cada dirección, encuentra: dirección de red, broadcast, rango de hosts y
número de hosts.

1. `192.168.10.25/24`
2. `192.168.10.77/26`
3. `10.0.5.200/27`
4. `172.16.45.10/20`
5. `192.168.1.14/30`

## Nivel 2: elegir la máscara

6. Necesitas una subred para **50** equipos. ¿Qué prefijo y máscara usas sin desperdiciar de más?
7. Necesitas una subred para **12** cámaras IP. ¿Qué prefijo usas?
8. Divide `192.168.1.0/24` en **4 subredes iguales**. Da el prefijo y la dirección de red de cada una.

## Nivel 3: misma subred o no

9. ¿`192.168.1.130` y `192.168.1.190` están en la misma subred con `/26`? ¿Y con `/27`?
10. Tu PC es `192.168.1.25/24` y tu servidor es `192.168.2.10/24`. ¿Se hablan directo o por el router?

## Nivel 4: VLSM (diseño de una red)

11. Tienes `192.168.50.0/24` y debes crear:
    - Usuarios: 100 equipos
    - Servidores: 50 equipos
    - Invitados (Wi‑Fi): 20 equipos
    - Enlace entre dos routers: 2 equipos

    Asigna cada subred (red, prefijo, rango y broadcast).

## Nivel 5: situaciones reales

12. Una regla de firewall dice `permitir 5432 desde 10.0.0.0/8`. ¿Cuántas direcciones pueden llegar a tu Postgres? ¿Cómo la harías más estricta si solo tu app está en `10.0.3.15`?
13. En `pg_hba.conf` ves `host all all 0.0.0.0/0 md5`. ¿Qué significa y por qué es un problema?

---

## Respuestas

| # | Red | Broadcast | Rango de hosts | Hosts |
|---|---|---|---|---|
| 1 | 192.168.10.0 | 192.168.10.255 | .1 – .254 | 254 |
| 2 | 192.168.10.64 | 192.168.10.127 | .65 – .126 | 62 |
| 3 | 10.0.5.192 | 10.0.5.223 | .193 – .222 | 30 |
| 4 | 172.16.32.0 | 172.16.47.255 | 172.16.32.1 – 172.16.47.254 | 4094 |
| 5 | 192.168.1.12 | 192.168.1.15 | .13 – .14 | 2 |

**Cómo salen las difíciles:**

- **3:** /27 → bloque 32. Múltiplos: 0, 32, …, 192, 224. 200 cae en 192. Broadcast 224 - 1 = 223.
- **4:** /20 → máscara 255.255.240.0, bloque 16 en el **tercer** octeto. Múltiplos: 0, 16, 32, 48. 45 cae en 32. Broadcast: 48 - 1 = 47 en el tercer octeto y 255 en el cuarto. Hosts: 2^12 - 2 = 4094.
- **5:** /30 → bloque 4. 14 cae en 12 (12, 13, 14, 15).

**6.** 2^6 - 2 = 62 ≥ 50 (2^5 - 2 = 30 no alcanza) → **/26**, `255.255.255.192`.

**7.** 2^4 - 2 = 14 ≥ 12 → **/28**, `255.255.255.240`.

**8.** 4 subredes = 2 bits más → **/26**: `192.168.1.0`, `192.168.1.64`, `192.168.1.128`, `192.168.1.192`, cada una con 62 hosts.

**9.** Con /26 (bloque 64) las dos caen en `192.168.1.128 – .191` → **sí**. Con /27 (bloque 32): 130 está en `.128 – .159` y 190 en `.160 – .191` → **no**.

**10.** Las redes son `192.168.1.0/24` y `192.168.2.0/24`, distintas → pasan **por el router**.

**11.** De mayor a menor:

| Subred | Necesita | Prefijo | Red | Rango | Broadcast |
|---|---|---|---|---|---|
| Usuarios | 100 | /25 (126) | 192.168.50.0 | .1 – .126 | .127 |
| Servidores | 50 | /26 (62) | 192.168.50.128 | .129 – .190 | .191 |
| Invitados | 20 | /27 (30) | 192.168.50.192 | .193 – .222 | .223 |
| Enlace | 2 | /30 (2) | 192.168.50.224 | .225 – .226 | .227 |

Quedan libres `192.168.50.228 – .255` para crecer.

**12.** /8 → 2^24 = **16 777 216** direcciones. Más estricta: `10.0.3.15/32` (solo esa IP).

**13.** Permite conectarse a **cualquier** base, con **cualquier** usuario, desde
**cualquier** IP de Internet, solo con contraseña. Si el puerto 5432 está
expuesto, queda abierto a fuerza bruta. Limítalo a la subred de la app y usa
`scram-sha-256` en lugar de `md5`.
