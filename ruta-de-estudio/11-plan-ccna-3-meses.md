# 11 - Plan de 3 meses: CCNA y primer trabajo en redes

**Duración:** 13 semanas (30 nov 2026 al 28 feb 2027) · **Horas:** 12 a 15 por semana, unas 180 en total · **Meta:** CCNA 200-301 presentada a inicios de marzo de 2027 y postulaciones a soporte/NOC en curso desde la semana 9

Este plan **adelanta el camino B** de la [fase 6](06-fase-6-especializacion.md)
(redes e infraestructura) y lo convierte en la prioridad de los próximos tres
meses. Mientras dure, la ruta general queda así:

- La [fase 1](01-fase-1-fundamentos-de-redes.md) se repasa rápido en las semanas 1 y 2.
- La [fase 2](02-fase-2-redes-con-packet-tracer.md) queda absorbida: sus 8 labs y su proyecto son los labs de este plan.
- De la [fase 3](03-fase-3-linux-y-herramientas.md) solo se usan Wireshark y nmap.
- Las fases 4 y 5 (seguridad web, Security+) se pausan y se retoman después del examen.

No repite teoría: cada semana enlaza a tus notas de
[`redes/fundamentos/`](../redes/fundamentos/README.md) y
[`redes/aplicadas/`](../redes/aplicadas/README.md).

## Antes de empezar: qué versión del examen vas a presentar

Según [`09-certificaciones.md`](09-certificaciones.md), la CCNA **200-301 v1.1**
se puede presentar hasta el **2 de febrero de 2027** y la **v2.0** empieza el
**3 de febrero de 2027**, con el mismo código. Con 13 semanas de estudio llegas
al examen después de esa fecha, así que **vas a presentar la v2.0**.

- El material actual (cursos y libros de la v1.1) cubre casi todo el temario: lo nuevo de la v2.0 es sobre todo un dominio de IA y operaciones de red, que es donde tu perfil de dev ayuda.
- En la semana 1 descarga los **temas oficiales del examen v2.0** desde la página de Cisco (<https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html>) y márcalos contra este plan. Si algo del temario oficial no aparece aquí, súmalo a la semana 11.
- Precio de lista: **300 USD**, 120 minutos. Si tu universidad es parte de Networking Academy, pregunta por el descuento del voucher antes de pagar.

## Horario semanal sugerido (12 a 15 h)

| Día | Qué | Horas |
|---|---|---|
| Lunes a jueves | 1 video o capítulo + 10 tarjetas de Anki + 5 subredes | 1.5 h al día |
| Viernes | Lab de la semana (primera parte) | 1.5 h |
| Sábado | Lab de la semana completo + documentarlo en GitHub | 3 a 4 h |
| Domingo | Repaso, preguntas de práctica y [plantilla semanal](10-seguimiento-semanal.md) | 1 a 2 h |

Si una semana de parciales solo das 5 horas, no avances de tema: haz el lab y
las tarjetas, y recupera en vacaciones (diciembre y enero son tu ventaja).

## Recursos

Elige **un curso principal** y no lo cambies a mitad de camino.

| Recurso | Para qué | Costo |
|---|---|---|
| **Jeremy's IT Lab**, curso CCNA en YouTube | Curso principal: videos cortos, cada uno con lab de Packet Tracer y tarjetas de Anki | Gratis |
| **Cisco Networking Academy**: *Introduction to Networks*, *Switching, Routing and Wireless Essentials*, *Enterprise Networking, Security and Automation* (<https://www.netacad.com>) | Alternativa o complemento oficial, en español; trae Packet Tracer | Gratis con cuenta (o por tu universidad) |
| **Cisco Packet Tracer** | Todos los labs de este plan | Gratis |
| **Libro oficial de Wendell Odom** (*CCNA Official Cert Guide*, volúmenes 1 y 2) | Consulta cuando un tema no te quede claro; busca la edición de la v2.0 si ya salió | De pago |
| **Anki** (<https://apps.ankiweb.net>) | Repetición espaciada de comandos, puertos y conceptos, 10 a 20 min diarios | Gratis |
| **Simulacros tipo examen** (por ejemplo Boson ExSim) | Semanas 11 a 13; compra uno solo y que sea de la v2.0 si existe | De pago |
| **subnettingpractice.com** | 5 subredes diarias durante todo el plan | Gratis |

## Semana a semana

| Sem. | Fechas | Tema | Lee o repasa | Lab |
|---|---|---|---|---|
| 1 | 30 nov - 6 dic | OSI, TCP/IP, cableado, Ethernet, CLI de Cisco | [`07-modelos-osi-y-tcp-ip`](../redes/fundamentos/07-modelos-osi-y-tcp-ip.md), [`06-dispositivos-de-red`](../redes/fundamentos/06-dispositivos-de-red.md) | Fase 2, lab 1 (primer switch) |
| 2 | 7 - 13 dic | IPv4, subnetting y VLSM a velocidad de examen | [`04-subredes`](../redes/aplicadas/04-subredes.md), [`05-ejercicios-de-subredes`](../redes/aplicadas/05-ejercicios-de-subredes.md) | Direccionar una red con VLSM en Packet Tracer |
| 3 | 14 - 20 dic | Switching, tabla MAC, VLAN, trunks 802.1Q, DTP, VTP | [`02-direcciones-ip-y-mac`](../redes/fundamentos/02-direcciones-ip-y-mac.md) | Fase 2, lab 2 (VLAN) |
| 4 | 21 - 27 dic | Routing entre VLAN, switch de capa 3, CDP/LLDP | (semana de Navidad: meta reducida a 8 h) | Fase 2, lab 3 (router-on-a-stick) y SVI en switch L3 |
| 5 | 28 dic - 3 ene | STP, RSTP, EtherChannel (LACP) | Curso principal | Lab 9: STP y EtherChannel (abajo) |
| 6 | 4 - 10 ene | Rutas estáticas, ruta por defecto, tabla de enrutamiento, IPv6 | Curso principal | Fase 2, lab 4 (parte estática) y lab 10: IPv6 |
| 7 | 11 - 17 ene | OSPFv2 de área única, FHRP (HSRP) | Curso principal | Fase 2, lab 4 (parte OSPF) |
| 8 | 18 - 24 ene | DHCP, DNS, NAT/PAT, NTP, SNMP, Syslog, ARP | [`05-dns-y-dhcp`](../redes/fundamentos/05-dns-y-dhcp.md) | Fase 2, labs 5 y 7 (NAT) |
| 9 | 25 - 31 ene | Seguridad: ACL, port security, DHCP snooping, DAI, SSH, AAA | Módulos 13 de `AP_Cybersecurity/` o 15 de `Cybersecurity Fundamentals/` | Fase 2, labs 6 y 7 (endurecimiento) |
| 10 | 1 - 7 feb | Wi-Fi (WLC, WPA2/WPA3), WAN, VPN, QoS básico | Curso principal | Lab 11: WLC con dos SSID |
| 11 | 8 - 14 feb | Automatización: REST, JSON, YAML, SDN, Ansible, Python; temas nuevos de la v2.0 | [`01-http`](../redes/aplicadas/01-http.md) | Lab 12: Python con Netmiko |
| 12 | 15 - 21 feb | Proyecto integrador y primer simulacro completo | Tus propios apuntes de errores | Proyecto de la fase 2 (empresa de software) |
| 13 | 22 - 28 feb | Repaso de puntos débiles, 2 simulacros más, agendar el examen | Tarjetas de Anki con más fallos | Repetir sin guía los labs donde más fallaste |

**Examen:** agéndalo en la semana 12 para la primera o segunda semana de marzo
de 2027, cuando saques **85% o más** en dos simulacros seguidos. Si no llegas,
mueve la fecha dos semanas; no la muevas más de una vez.

## Labs nuevos (los 1 a 8 están en la fase 2)

9. **STP y EtherChannel:** tres switches en triángulo. Identifica el root bridge con `show spanning-tree`, luego fuerza otro con `spanning-tree vlan 10 priority 4096`. Agrupa dos enlaces con LACP y verifica con `show etherchannel summary`. Desconecta un cable y mira cuánto tarda en converger con STP y con RSTP.
10. **IPv6:** dos routers con direcciones globales y link-local, SLAAC para los PC y una ruta estática IPv6. Comprueba con `show ipv6 route` y `ping` de extremo a extremo.
11. **Wi-Fi con WLC:** un controlador, dos AP ligeros y dos SSID: `EMPRESA` (WPA2/WPA3 personal en la VLAN de usuarios) e `INVITADOS` (en su propia VLAN, sin acceso a la red interna).
12. **Automatización con Python:** sobre una red de GNS3, Containerlab o el sandbox gratuito de **Cisco DevNet** (<https://developer.cisco.com/site/sandbox/>), usa `netmiko` para conectarte por SSH a varios equipos, sacar `show ip interface brief` y guardarlo en un CSV. Versión 2: el mismo cambio (un banner o una VLAN) con un playbook de **Ansible** y el módulo `cisco.ios`. Packet Tracer no sirve para este lab porque no tiene SSH real desde tu PC.

Para todos: después de cada lab haz **troubleshooting a propósito**. Pide a
alguien (o hazlo tú una semana después) que rompa una cosa (una VLAN mal
asignada, una máscara errónea, una ACL al revés) y encuéntrala solo con
comandos `show`, `ping` y `traceroute`.

## Comandos que tienes que saber sin mirar

| Para | Comando |
|---|---|
| Ver estado de interfaces | `show ip interface brief`, `show interfaces status` |
| Ver la tabla de enrutamiento | `show ip route`, `show ipv6 route` |
| VLAN y trunks | `show vlan brief`, `show interfaces trunk` |
| STP | `show spanning-tree` |
| OSPF | `show ip ospf neighbor`, `show ip protocols` |
| Vecinos | `show cdp neighbors detail`, `show lldp neighbors` |
| ACL y NAT | `show access-lists`, `show ip nat translations` |
| Configuración | `show running-config`, `copy running-config startup-config` |
| Desde un PC | `ping`, `tracert`/`traceroute`, `ipconfig /all`, `arp -a`, `nslookup` |

## Wireshark y nmap: el puente con lo que ya sabes

Dos ejercicios cortos que te dan de qué hablar en una entrevista de NOC:

- En la semana 8, con [`06-wireshark`](../redes/aplicadas/06-wireshark.md), captura en tu PC un DHCP (DORA), una consulta DNS y un ARP, y explica cada paquete con lo que estudiaste para la CCNA.
- En la semana 9, con [`07-nmap`](../redes/aplicadas/07-nmap.md), escanea **tu propio** equipo antes y después de activar el firewall, y relaciónalo con las ACL del lab 6. Lee la nota legal de esa nota antes.

## Portafolio en GitHub: 4 labs publicados

Crea un repo público aparte, por ejemplo `ccna-labs`, y publica **4 labs**,
uno cada 3 semanas para no dejarlo todo al final:

| Semana | Lab publicado |
|---|---|
| 4 | VLAN y routing entre VLAN (labs 2 y 3) |
| 7 | Dos sedes con OSPF y HSRP (lab 4 ampliado) |
| 10 | Seguridad: ACL extendida, port security y SSH (labs 6 y 7) |
| 12 | Proyecto integrador + script de Python/Ansible (proyecto de la fase 2 y lab 12) |

Cada lab con: el `.pkt`, un diagrama (draw.io o una captura de la topología), la
tabla de direccionamiento, las configuraciones finales (`show running-config`
sin contraseñas), las pruebas que hiciste y **un problema que encontraste y
cómo lo resolviste**. Esa última sección es la que más miran los reclutadores
técnicos. Las reglas de [`10-seguimiento-semanal.md`](10-seguimiento-semanal.md)
sobre secretos aplican aquí también.

## Búsqueda de empleo (desde la semana 9)

No esperes a tener la certificación para postular: los puestos de entrada
valoran ver que la estás preparando y que tienes labs.

**Puestos a buscar:** soporte técnico N1/N2, mesa de ayuda (*service desk*),
técnico de redes, operador o analista NOC junior, soporte de infraestructura.
En Colombia los contratan sobre todo ISP y operadores, integradores de
soluciones Cisco, empresas de servicios gestionados y centros de soporte que
atienden clientes de otros países (ahí el inglés pesa mucho).

**Dónde:** LinkedIn, Computrabajo, elempleo.com y Magneto. Activa alertas con
"NOC", "soporte de redes", "técnico de redes", "CCNA" y "mesa de ayuda".

### Checklist

- [ ] **Semana 8:** hoja de vida de una página, enfocada en redes. Arriba: "En preparación para CCNA 200-301 (examen marzo 2027)". Pon el enlace al repo de labs.
- [ ] **Semana 8:** perfil de LinkedIn con el mismo titular, los labs como proyectos y la insignia de cada curso de Networking Academy que termines.
- [ ] **Semana 9:** destaca tu experiencia de dev como ventaja: Java, Linux, Git, scripts, APIs REST. En la sección de habilidades: "Automatización de redes con Python (Netmiko) y Ansible".
- [ ] **Semana 9:** empieza a postular a **5 ofertas por semana**. Lleva una tabla con empresa, puesto, fecha y estado.
- [ ] **Semana 10:** prepara tus respuestas para preguntas típicas de entrevista técnica:
  - Qué pasa cuando escribes una URL en el navegador (tienes [`08-ejemplo-peticion-web`](../redes/fundamentos/08-ejemplo-peticion-web.md)).
  - Diferencia entre switch y router, TCP y UDP, VLAN y subred.
  - Un usuario no tiene Internet: ¿cómo lo diagnosticas? (de capa 1 hacia arriba: cable, IP, gateway, DNS).
  - Calcula una subred en el tablero.
  - Cuéntame un lab donde algo falló y cómo lo arreglaste.
- [ ] **Semana 11:** practica la entrevista en voz alta, en español y en inglés básico.
- [ ] **Semana 13:** si ya tienes fecha de examen, actualiza la hoja de vida con ella.
- [ ] **Después del examen:** agrega la insignia de Credly a LinkedIn y vuelve a escribir a las empresas donde postulaste.

## Hitos

| Semana | Hito | Hecho |
|---|---|---|
| 2 | Subred /27 o /28 en menos de 1 minuto | [ ] |
| 4 | Primer lab publicado en GitHub | [ ] |
| 7 | OSPF entre dos sedes configurado sin tutorial | [ ] |
| 9 | Hoja de vida y LinkedIn listos; primeras postulaciones | [ ] |
| 11 | Script de Python que se conecta a un equipo de red | [ ] |
| 12 | 4 labs publicados y examen agendado | [ ] |
| 13 | 85% en dos simulacros seguidos | [ ] |
| Mar 2027 | CCNA aprobada | [ ] |

## Después de la CCNA

- Vuelve a la ruta general en la [fase 4](04-fase-4-seguridad-web-para-devs.md) o sigue con seguridad de red (firewalls, VPN) del camino B de la [fase 6](06-fase-6-especializacion.md).
- Si consigues trabajo en NOC, Security+ sigue siendo el siguiente paso natural para pasar a seguridad (ver [`09-certificaciones.md`](09-certificaciones.md)).

## Resumen

Tres meses alcanzan para la CCNA si estudias 12 a 15 horas por semana, haces un
lab cada semana y practicas subredes todos los días. La certificación abre la
puerta; los 4 labs en GitHub y tu perfil de dev que automatiza son lo que te
diferencia de otros candidatos de soporte.
