# 06 - Dispositivos de red

Los dispositivos intermedios son los que mueven, dirigen y filtran el tráfico
entre los equipos finales.

## Switch

Conecta equipos **dentro de la misma red local**.

- Trabaja en la **capa 2 (enlace)** y usa direcciones **MAC**.
- Aprende qué MAC está conectada en cada puerto (tabla MAC o CAM) y envía cada trama solo al puerto correcto.
- Los switches gestionables permiten crear **VLAN**: redes lógicas separadas dentro del mismo switch.

> Antes se usaban **hubs**, que reenviaban todo a todos los puertos. Eran
> lentos e inseguros, y el switch los reemplazó.

## Router

Conecta **redes distintas** y decide por dónde viajan los paquetes.

- Trabaja en la **capa 3 (red)** y usa direcciones **IP**.
- Tiene una **tabla de enrutamiento** que indica hacia dónde enviar cada red de destino.
- En casa, el router también hace **NAT**, **DHCP** y, a veces, de **access point** Wi‑Fi y firewall básico.

## Firewall

**Filtra el tráfico** y bloquea lo que no está permitido según unas reglas.

- Las reglas suelen basarse en IP de origen y destino, puerto y protocolo.
- Tipos principales:
  - **Filtrado de paquetes (sin estado):** revisa cada paquete de forma aislada.
  - **Stateful (con estado):** recuerda las conexiones abiertas y permite las respuestas legítimas.
  - **NGFW (nueva generación):** también inspecciona aplicaciones y contenido.
- Puede ser un equipo físico o software (`ufw`, `iptables`, el firewall de Windows).

## Otros dispositivos que verás

| Dispositivo | Función |
|---|---|
| **Access Point (AP)** | Conecta dispositivos inalámbricos (Wi‑Fi) a la red cableada |
| **Módem** | Convierte la señal del proveedor (fibra, cable, DSL) en datos para tu red |
| **IDS / IPS** | Detecta (IDS) o detecta y bloquea (IPS) tráfico malicioso |
| **Proxy** | Intermediario entre los usuarios e Internet; puede filtrar y registrar el tráfico |
| **Balanceador de carga** | Reparte las peticiones entre varios servidores |

## Resumen por capa

| Dispositivo | Capa OSI | Usa |
|---|---|---|
| Hub | 1 - Física | Señales eléctricas |
| Switch | 2 - Enlace | Direcciones MAC |
| Router | 3 - Red | Direcciones IP |
| Firewall | 3 a 7 | IP, puertos y aplicaciones |

## Relación con ciberseguridad

- **Segmentar** la red con VLAN y firewalls limita lo que un atacante puede alcanzar si compromete un equipo.
- Los routers y switches con **contraseñas por defecto** son un objetivo muy común.
- Ataques típicos a switches: **MAC flooding** (llenar la tabla MAC) y **VLAN hopping**.
- El firewall aplica el principio de **denegar por defecto**: todo bloqueado salvo lo necesario.

## Para practicar

```bash
ip route                 # Tabla de enrutamiento de tu equipo
traceroute google.com    # Ver los routers por los que pasa tu tráfico (tracert en Windows)
sudo ufw status verbose  # Estado del firewall en Ubuntu
```

## Resumen

- El **switch** conecta equipos de la misma red usando MAC.
- El **router** conecta redes distintas usando IP.
- El **firewall** decide qué tráfico pasa y cuál se bloquea.
