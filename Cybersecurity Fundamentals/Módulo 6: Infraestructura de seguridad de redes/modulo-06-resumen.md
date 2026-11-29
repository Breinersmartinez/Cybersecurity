# Módulo 6 — Infraestructura de seguridad de redes

## Objetivo general de aprendizaje

Explicar cómo se emplean los **dispositivos** (firewalls, IDS/IPS y dispositivos especializados de Cisco) y los **servicios** (ACL, SNMP, NetFlow, reflejo de puertos, syslog, NTP, AAA y VPN) para reforzar la seguridad de las redes.

## Mapa de temas cubiertos

### 6.0 Introducción

- **6.0.1 ¿Por qué debería tomar este módulo?** — Una infraestructura de seguridad de red define cómo se conectan los dispositivos para lograr comunicaciones seguras; el módulo cubre dispositivos y servicios de seguridad.
- **6.0.2 ¿Qué aprenderé en este módulo?** — 2 videos, 1 actividad de Packet Tracer, 3 actividades de *Verifique su comprensión* y 1 prueba; tabla de objetivos por tema.

### 6.1 Dispositivos de seguridad

- **6.1.1 Vídeo - Dispositivos de seguridad** — Red de ejemplo con seguridad por capas (+ transcripción).
- **6.1.2 Firewalls** — Qué es un firewall, propiedades comunes, ventajas y limitaciones.
- **6.1.3 Arquitecturas de seguridad comunes** — Privado/público, **DMZ** y firewall de políticas basadas en zonas (**ZPF**, zona autónoma del router).
- **6.1.4 Descripciones de tipos de firewall** — Filtrado de paquetes (sin estado), con estado, gateway de aplicaciones (proxy), **NGFW**; basado en host, transparente e híbrido.
- **6.1.5 Verifique su conocimiento - Identifique los tipos de firewall** — 5 preguntas.
- **6.1.6 Dispositivos de detección y prevención de intrusiones** — **IDS** e **IPS**: sensores y firmas (atómicas y compuestas).
- **6.1.7 Ventajas y desventajas de IDS e IPS** — Modo sin conexión (IDS) frente a en línea (IPS); consideraciones de implementación.
- **6.1.8 Tipos de IPS** — **HIPS** (basado en host) e IPS con base en la red.
- **6.1.9 Dispositivos de seguridad especializados** — Cisco **AMP**, **WSA/CWS**, **ESA** y la inteligencia de **Talos**.
- **6.1.10 Verifique su comprensión: compare las características de IDS e IPS** — Ejercicio de relacionar (10 enunciados).

### 6.2 Servicios de seguridad

- **6.2.1 Vídeo - Dispositivos de seguridad** — Demostración de servicios: SPAN/IDS, Syslog, AAA/RADIUS, NetFlow y SNMP (+ transcripción).
- **6.2.2 Control de tráfico con ACL** y **6.2.3 ACL: características importantes** — ACL estándar y extendidas; numeradas y con nombre; registro; ACK/RST.
- **6.2.4 Packet Tracer: Demostración de ACL** — Instrucciones incluidas; **actividad pendiente** (ver notas).
- **6.2.5 SNMP**, **6.2.6 NetFlow**, **6.2.7 Puertos reflejados**, **6.2.8 Servidores Syslog**, **6.2.9 NTP**, **6.2.10 Servidores AAA**, **6.2.11 VPN**.
- **6.2.12 Verifique su comprensión - Infraestructura de seguridad de la red** — 8 preguntas.

### 6.3 Resumen de Infraestructura de seguridad de red

- **6.3.1 ¿Qué aprendí en este módulo?** — Resumen de dispositivos y servicios.
- **6.3.2 Infraestructura de seguridad de redes - Quiz** — **Examen del módulo: no se incluye en el repo** (lo realiza el estudiante directamente en NetAcad).

## Conceptos clave

| Término técnico | Definición breve | Por qué es importante para la certificación |
| --- | --- | --- |
| **Firewall** | Sistema que impone una política de control de acceso entre redes. | Base de la defensa perimetral; un mal diseño lo convierte en punto único de falla. |
| **DMZ** | Zona intermedia (interfaz propia del firewall) para servidores accesibles desde Internet. | Tráfico público→DMZ selectivo; DMZ→privada bloqueado; público→privada bloqueado. |
| **ZPF (zone-based policy firewall)** | Firewall que agrupa interfaces en zonas; entre zonas se bloquea todo por defecto. | Excepción: la zona autónoma (*self*) del router. |
| **Filtrado de paquetes / con estado / proxy / NGFW** | Sin estado (capas 3-4), tabla de estados (3-5), gateway de aplicación (3, 4, 5 y 7) y firewall de nueva generación. | Pregunta típica: qué capas OSI filtra cada tipo. |
| **IDS vs. IPS** | IDS: sin conexión, solo detecta y alerta; IPS: en línea, puede detener el paquete. | IPS puede introducir latencia/jitter; IDS es más vulnerable a la evasión. |
| **HIPS / NIPS** | IPS basado en host frente a IPS con base en la red. | HIPS protege el SO local pero debe instalarse en cada host. |
| **Firma (atómica / compuesta)** | Conjunto de reglas para detectar actividad maliciosa en un paquete o en varios. | Mecanismo central de detección de IDS/IPS. |
| **AMP / WSA / CWS / ESA / Talos** | Protección contra malware, gateway web, seguridad web en la nube, seguridad de correo e inteligencia de amenazas de Cisco. | Dispositivos especializados citados en el resumen del módulo. |
| **ACL (estándar / extendida)** | Reglas que reenvían o descartan paquetes según su encabezado; la estándar filtra solo por IP de origen. | Se aplican en una interfaz y dirección (`in`/`out`). |
| **SNMP** | Protocolo de administración con administrador, agentes y MIB; acciones `get`, `set` y `trap`. | Monitoreo y gestión centralizada de dispositivos. |
| **NetFlow** | Estadísticas de flujos IP identificados por 7 campos; se envían a un colector. | Análisis de tráfico, cuellos de botella y facturación. |
| **Reflejo de puertos (SPAN)** | El switch copia el tráfico de uno o más puertos a un puerto de monitoreo. | Permite que sniffers e IDS vean tráfico en redes conmutadas. |
| **Syslog** | Protocolo para enviar mensajes de sistema a un servidor de registros. | Base del análisis forense y de la solución de problemas. |
| **NTP / estratos** | Sincronización horaria jerárquica: estrato 0 (fuente), 1 directo, hasta 15; 16 = no sincronizado. | Sin hora consistente no se puede ordenar el registro de eventos. |
| **AAA / RADIUS / TACACS+** | Autenticación, autorización y auditoría; TACACS+ (TCP, cifra todo el paquete) frente a RADIUS (UDP, cifra solo la contraseña). | Comparación clásica del examen. |
| **VPN / IPsec / GRE** | Red privada sobre una red pública; IPsec aporta autenticación, integridad, control de acceso y confidencialidad. | VPN de sitio a sitio frente a acceso remoto. |

## Comandos/configuraciones relevantes

La actividad 6.2.4 muestra comandos de Cisco IOS para inspeccionar y quitar una ACL:

```
R1# show access-lists
Standard IP access list 11
    10 deny 192.168.10.0 0.0.0.255
    20 permit any

R1(config)# int se0/0/0
R1(config-if)# no ip access-group 11 out
R1(config)# no access-list 11
```

## Notas del repositorio

- Las figuras y el archivo de Packet Tracer no se pudieron copiar; en cada tema se deja una descripción de la figura.
- Los 2 videos tienen su transcripción (`Español-transcript Video - ….txt`): son traducción automática guardada tal cual, con errores de traducción propios del curso.
- Los cuestionarios *Verifique su conocimiento/comprensión* marcan con `[x]` las respuestas correctas.
- La **actividad de Packet Tracer 6.2.4** (y su página «Packet Tracer: demostración de listas de control de acceso») está **pendiente**: requiere abrir el archivo en Packet Tracer.
- El **quiz 6.3.2** no está incluido ni respondido.
- Erratas del curso corregidas: «Proteccin», «(WSA)» usado para ESA, el rótulo «Vídeo - Dispositivos de seguridad» repetido en 6.2.1, y la figura de SNMP reutilizada en 6.2.6.
