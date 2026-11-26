# 01 - Fase 1: fundamentos de redes

**Duración:** 5 a 6 semanas · **Horas:** unas 45 · **Cert relacionada:** base de Network+, CCNA y Security+

El objetivo es que puedas explicar con tus palabras, sin mirar, qué pasa desde
que escribes una URL hasta que Spring Boot responde. Ya tienes la teoría; esta
fase es para **practicarla** hasta que salga sola.

## Semana a semana

| Semana | Lee | Practica |
|---|---|---|
| 1 | [`01-nodos-y-tipos-de-red`](../redes/fundamentos/01-nodos-y-tipos-de-red.md), [`02-direcciones-ip-y-mac`](../redes/fundamentos/02-direcciones-ip-y-mac.md) | Ejercicios 1 a 3 de abajo |
| 2 | [`03-puertos`](../redes/fundamentos/03-puertos.md), [`04-protocolos-tcp-udp`](../redes/fundamentos/04-protocolos-tcp-udp.md) | Ejercicios 4 y 5 |
| 3 | [`05-dns-y-dhcp`](../redes/fundamentos/05-dns-y-dhcp.md), [`06-dispositivos-de-red`](../redes/fundamentos/06-dispositivos-de-red.md) | Ejercicios 6 y 7 |
| 4 | [`07-modelos-osi-y-tcp-ip`](../redes/fundamentos/07-modelos-osi-y-tcp-ip.md), [`08-ejemplo-peticion-web`](../redes/fundamentos/08-ejemplo-peticion-web.md) | Ejercicio 8 |
| 5 | [`04-subredes`](../redes/aplicadas/04-subredes.md) | [`05-ejercicios-de-subredes`](../redes/aplicadas/05-ejercicios-de-subredes.md) completos, a mano |
| 6 | Repaso | Ejercicio 9 y el reto de la fase |

Complemento gratuito: el curso **Networking Basics** de Cisco Networking Academy
(<https://www.netacad.com>) sigue el mismo temario y trae laboratorios de Packet Tracer.

## Ejercicios

1. Dibuja tu red de casa en papel: router, equipos, celulares. Anota la IP privada, la máscara y el gateway de cada uno (`ip a` / `ipconfig`).
2. Con `ip neigh` (o `arp -a`) mira la tabla ARP. Haz `ping` a otro equipo tuyo y vuelve a mirarla. ¿Qué cambió y por qué?
3. Convierte a binario y de vuelta: `192.168.1.130`, `10.0.0.255`, `172.16.31.4`. Sin calculadora.
4. Arranca tu app Spring Boot y Postgres. Con `ss -tlnp` identifica qué proceso escucha en `8080` y en `5432`. ¿Cuál escucha en `0.0.0.0` y cuál en `127.0.0.1`? ¿Qué implica para la seguridad?
5. Explica con un diagrama el three-way handshake y qué pasa con UDP en una consulta DNS.
6. Con `dig` consulta los registros `A`, `AAAA`, `MX`, `TXT` y `NS` de un dominio público. Luego `dig +trace` y anota cada salto.
7. Libera y renueva tu IP (`sudo dhclient -r && sudo dhclient` o `ipconfig /release` y `/renew`) mientras capturas con Wireshark el filtro `dhcp`. Identifica las 4 fases de DORA.
8. Escribe una página (en tus palabras) de qué pasa al hacer `curl http://localhost:8080/api/usuarios`, capa por capa.
9. Haz 20 subredes al azar en <https://subnettingpractice.com> o con `ipcalc` como corrector. Meta: menos de 1 minuto cada una.

## Reto de la fase

Sin mirar las notas, responde en un archivo `respuestas-fase-1.md`:

- Diferencia entre switch y router, y en qué capa trabaja cada uno.
- Por qué `192.168.1.0/26` tiene 62 hosts útiles.
- Qué protocolo y puerto usa: SSH, DNS, HTTPS, Postgres, RDP.
- Qué es NAT y por qué tu PC no tiene IP pública.

Si fallas más de dos, repite la semana del tema.

## Criterio para pasar a la fase 2

- [ ] Resuelves una subred /27 o /28 en menos de un minuto.
- [ ] Explicas DNS, DHCP y ARP sin mirar.
- [ ] Sabes qué hace cada capa de TCP/IP y das un protocolo de ejemplo por capa.

## Resumen

Esta fase no tiene herramientas nuevas: es repetir con tus propias notas hasta
que los conceptos sean automáticos. Las subredes son lo que más se olvida;
practícalas un poco cada semana durante toda la ruta.
