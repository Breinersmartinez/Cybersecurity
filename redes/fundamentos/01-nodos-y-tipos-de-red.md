# 01 - Nodos y tipos de red

## ¿Qué es una red?

Una **red** es un grupo de dispositivos conectados para compartir información y
recursos (archivos, impresoras, acceso a Internet).

Funciona como un **sistema de correo**: cada mensaje se divide en paquetes, cada
paquete lleva una dirección de **origen** y otra de **destino**, y la red se
encarga de llevarlo de un lado al otro.

## Nodos

Un **nodo** es cualquier equipo conectado a la red que puede enviar, recibir o
reenviar datos.

| Tipo de nodo | Ejemplos |
|---|---|
| Dispositivos finales (hosts) | PC, laptop, celular, servidor, impresora, cámara IP |
| Dispositivos intermedios | Switch, router, access point, firewall |

- Los **dispositivos finales** son el origen o el destino de la información.
- Los **dispositivos intermedios** mueven la información entre ellos.

## Tipos de red según su tamaño

| Tipo | Nombre | Alcance | Ejemplo |
|---|---|---|---|
| **PAN** | Personal Area Network | Unos pocos metros | Celular + audífonos Bluetooth |
| **LAN** | Local Area Network | Casa, oficina, edificio | El Wi‑Fi y los cables de tu casa |
| **WLAN** | Wireless LAN | Igual que una LAN, pero sin cables | Red Wi‑Fi de una cafetería |
| **MAN** | Metropolitan Area Network | Una ciudad | Red que une sedes de una universidad |
| **WAN** | Wide Area Network | Países o continentes | La red de un banco con sucursales |

> **Internet** es la WAN más grande: una red de redes que conecta millones de
> LAN en todo el mundo.

## Topologías (cómo se conectan los nodos)

- **Estrella:** todos se conectan a un punto central (un switch). Es la más común en LAN.
- **Bus:** todos comparten un mismo cable. Hoy casi no se usa.
- **Anillo:** cada nodo se conecta al siguiente formando un círculo.
- **Malla:** muchos nodos conectados entre sí con varias rutas posibles. Es típica de Internet y de redes que necesitan alta disponibilidad.

## Relación con ciberseguridad

- Conocer qué nodos hay en una red es el primer paso para protegerla: **no se puede proteger lo que no se conoce** (inventario de activos).
- Una **red plana** (todos los equipos en la misma LAN sin separación) facilita que un atacante se mueva de un equipo a otro.

## Para practicar

```bash
# Ver tus interfaces de red y tu IP local
ip a            # Linux
ipconfig        # Windows

# Descubrir qué nodos hay en tu red local (solo en tu propia red)
nmap -sn 192.168.1.0/24
```

## Resumen

- Una red conecta dispositivos para compartir información.
- Los nodos pueden ser finales (PC, celular) o intermedios (switch, router).
- LAN es local, WAN es de larga distancia, e Internet es la WAN más grande.
