# Módulo 1 — Amenazas, vulnerabilidades y ataques a la ciberseguridad

## Objetivo general de aprendizaje

Identificar y clasificar las amenazas, vulnerabilidades y ataques cibernéticos más comunes, y explicar cómo se relacionan entre sí: qué es un ataque, qué lo hace posible (una vulnerabilidad), qué dominios de una organización se ven afectados, qué tipo de actor lo ejecuta (interno o externo) y qué técnicas de engaño, malware, wireless y de aplicación se emplean. El módulo cierra con las defensas correspondientes a cada vector.

## Mapa de temas cubiertos

### 1.0 Introducción

- **1.0.1 ¿Por qué debería realizar este curso?** — El profesional debe poder distinguir **amenaza** (posibilidad de un ataque), **vulnerabilidad** (lo que hace susceptible al objetivo) y **tipos de ataque**.
- **1.0.2 ¿Qué aprenderé en este módulo?** — Diagrama de objetivos (solo imagen).

### 1.1 Amenazas comunes (19 temas)

- **1.1.1 Dominios de amenazas** — Un *dominio de amenazas* es un área de control, autoridad o protección que el atacante puede aprovechar; enumera los 8 vectores de acceso (acceso físico, inalámbrico, Bluetooth/NFC, adjuntos maliciosos, cadena de abastecimiento, cuentas de redes sociales, medios extraíbles, apps en la nube).
- **1.1.2 Tipos de amenazas cibernéticas** — 8 categorías con ejemplos: ataques de software, errores de software, sabotaje, error humano, robo, fallas de hardware, interrupción de servicios, desastres naturales.
- **1.1.3 Avatar** — El repertorio de los ciberdelincuentes es vasto y está en constante evolución: pueden **combinar dos o más tácticas** para aumentar sus posibilidades; depende de los profesionales de ciberseguridad crear conciencia y educar a la organización.
- **1.1.4 Amenazas internas vs. externas** — Quién ejecuta el ataque: empleados, personal de contrato y socios de confianza (internas) frente a hacktivistas, terroristas, patrocinado por el estado, hackers (negros, grises, blancos) y aficionados (externas).
- **1.1.6 Conocer la diferencia** — Actividad para clasificar amenazas de @Apollo en internas o externas.
- **1.1.7 Avatar** — Las ciberamenazas se propagan por usuarios, dispositivos conectados o servicios en nube pública o privada; no hay que olvidar la **amenaza de un ataque físico** si no se aplican las medidas de seguridad adecuadas.
- **1.1.8 Vulnerabilidades comunes a los usuarios** — El usuario es el eslabón más débil: falta de conocimiento, políticas mal aplicadas, robo de datos, descargas no autorizadas, VPN no autorizadas, sitios no autorizados, destrucción de sistemas.
- **1.1.9 Amenazas a los dispositivos** — Dispositivos desatendidos, descargas de fuentes no confiables, vulnerabilidades del software instalado, USB/CD/DVD no autorizados, hardware desactualizado.
- **1.1.10 Amenazas a la LAN** — Acceso no autorizado a centros de datos, ataques a datos en tránsito, escaneo de puertos, firewall mal configurado.
- **1.1.11 Amenazas a la nube privada** — Escaneo de puertos, acceso no autorizado a recursos, software vulnerable en dispositivos de red, error de configuración de router/firewall, usuarios remotos que descargan datos.
- **1.1.12 Amenazas a la nube pública** — Los tres modelos **SaaS**, **PaaS**, **IaaS** y qué significa que el proveedor no es responsable de los datos del cliente.
- **1.1.13 Avatar** — Aunque el proveedor de nube pública implemente controles de seguridad, la organización es responsable de proteger sus propios recursos: amenazas típicas son violaciones de datos, pérdida o robo de propiedad intelectual, credenciales comprometidas o secuestro de cuenta, ingeniería social y violación del cumplimiento.
- **1.1.14 ¿Qué piensa?** — Amenazas físicas al dominio de instalaciones físicas (clima, acceso no autorizado, interrupciones eléctricas, robo, centro de datos desbloqueado, falta de vigilancia).
- **1.1.15 Amenazas a las aplicaciones** — Sistemas críticos en la nube pública: tiempo de inactividad, pérdida de datos, vulnerabilidades de desarrollo web.
- **1.1.16 Comprobador de dominios** — Actividad de associate cada elemento (@Apollo) a su dominio de amenaza: usuario, instalaciones físicas, dispositivo, LAN, SaaS, nube pública.
- **1.1.17 Complejidad de las amenazas** — **APT** (amenaza persistente avanzada, espionaje sofisticado y a largo plazo) y **ataques de algoritmos** (datos contaminados que alteran modelos matemáticos).
- **1.1.18 Avatar** — La inteligencia de amenazas Helps a comprender el riesgo general: parte es de código cerrado y de pago, y parte es **OSINT** (código abierto); compartir estos datos entre gobiernos, universidades, salud y empresas privadas es cada vez más popular.
- **1.1.19 Puertas traseras y rootkits** — Netbus, Back Orificio, **RAT**; los **rootkits** ocultan malware, escalan privilegios y obligan a borrar y reinstalar el equipo.
- **1.1.20 Inteligencia de amenazas y fuentes** — **CVE** de US-CERT, la **red oscura**, **IoC** y **AIS** de CISA con **STIX**/**TAXII**.

### 1.2 Engaño (13 temas)

- **1.2.1 Ingeniería social** — Manipula a la persona, no la tecnología: **pretexto**, **quid pro quo** y **fraude de identidad**.
- **1.2.2 Tácticas de ingeniería social** — Las 7 palancas: **autoridad**, **intimidación**, **consenso (prueba social)**, **escasez**, **urgencia**, **familiaridad** y **confianza**.
- **1.2.3 Avatar** — Recordatorio de 1.1.3: el repertorio de los ciberdelincuentes es vasto y en constante evolución, por lo que pueden combinar dos o más tácticas; depende de los profesionales de ciberseguridad crear conciencia y educar a la organización.
- **1.2.4 ¡Cuidado!** — Caso de pretexting: correo de una persona de confianza (Guru) para que el empleado descargue una VPN.
- **1.2.5 Avatar** — La mayoría de los ataques cibernéticos implican algún tipo de engaño.
- **1.2.6 Shoulder surfing y dumpster diving** — Mirar por encima del hombro (PIN, ATM) y revisar la basura; exige triturar documentos.
- **1.2.7 Suplantación de identidad y engaños** — **Impersonación** (fingir ser el IRS) y **engaño** (falsa amenaza de virus), que siembra miedo irracional.
- **1.2.8 Piggybacking y tailgating** — Seguir a alguien autorizado; contramedida: **mantrap** (dos puertas).
- **1.2.9 Otros métodos de engaño** — Estafa de facturas, **ataque a un abrevadero**, **error tipográfico**, etiqueta externa eliminada, **campañas de influencia**.
- **1.2.10 Detecte el ataque** — Identificar simulación de identidad, tailgating y error tipográfico.
- **1.2.11 Defensa contra el engaño** — 6 consejos: nunca dar datos a desconocidos, resisting a los clics, cuidar las descargas, educar, asumir responsabilidad, no presionarse.
- **1.2.12 / 1.2.13 Lab** — Laboratorio: explorar técnicas de ingeniería social y crear un póster de concientización.

### 1.3 Ataques cibernéticos (15 temas)

- **1.3.1 ¿Cuál es la diferencia?** — **Virus** (necesita anfitrión y usuario), **gusano** (se autocpropaga), **troyano** (se disfraza y usa los privilegios del usuario). Ejemplos: Melissa (1999, USD 1.200 millones), Code Red (2001, 300.000 servidores en 19 horas).
- **1.3.2 Bombas lógicas** — Código latente a la espera de un activador (fecha o entrada en la base de datos); algunas destruyen hardware (ventiladores, CPU, discos, fuentes).
- **1.3.3 Ransomware** — Cifra los datos y exige rescate; muchas víctimas no recuperan nada aunque paguen; llega por phishing o vulnerabilidades.
- **1.3.4 Ataques de denegación de servicio** — **DoS** por cantidad abrumadora de tráfico o por paquetes maliciosos formateados.
- **1.3.5 Avatar** — **DDoS**: **botnet** de zombis coordinados por sistemas de manejo.
- **1.3.6 Sistema de nombres de dominio** — **Reputación de dominio**, **falsificación/envenenamiento de caché DNS**, **secuestro de dominio** (vía WHOIS) y redirección de **URL**.
- **1.3.7 Ataques de capa 2** — **ARP**, **direcciones MAC**; suplantación de MAC/ARP/IP, **inundación de MAC** y compromiso del switch.
- **1.3.8 Detecte el ataque** — Rendimiento degradado y anuncios emergentes = botnet infectada (*zombies*).
- **1.3.9 Man-in-the-Middle y Man-in-the-Mobile** — **MitM** intercepta, manipula y transmite información falsa; **MitMo** infecta el móvil y roba **SMS de verificación en dos pasos** (ejemplo: **ZeUS**).
- **1.3.10 Avatar** — **Ataque de repetición**: se captura y retransmite un mensaje para eludir la autenticación.
- **1.3.11 Ataques de día cero** — Vulnerabilidad explotada antes de que el proveedor la divulgue; ventana de riesgo entre la detección y el parche.
- **1.3.12 Registro de teclado** — **Keylogging** por software o hardware: captura usuarios, contraseñas y sitios visitados; el antispaware lo detecta.
- **1.3.13 Avatar** — El software de registro de teclas puede ser legítimo: muchos padres lo utilizan para controlar el comportamiento de sus hijos en Internet.
- **1.3.14 Confirme sus datos** — Phishing interno de RR. HH.; señales: dominio del remitente, URL, lenguaje, gráficos.
- **1.3.15 Defensa contra ataques** — Filtrar paquetes con origen interno en el firewall, mantener parches, distribuir carga, bloquear **ICMP** externo contra DoS/DDoS.

### 1.4 Ataques a dispositivos inalámbricos y móviles (9 temas)

- **1.4.1 Avatar** — El uso generalizado de Internet y de los dispositivos móviles permite comunicarnos y trabajar sin cables, pero también genera más oportunidades para que los ciberdelincuentes accedan a la información confidencial que buscan.
- **1.4.2 Grayware y SMiShing** — **Grayware** molesto sin malware reconocible (rastreo de ubicación, publicidad no deseada); **SMiShing** usa SMS para llevar a sitios o números fraudulentos.
- **1.4.3 Puntos de acceso no autorizados** — Instalación por ingeniería social, **suplantación de MAC** para capturar el login, y **ataque gemelo maligno** (*evil twin*).
- **1.4.4 Bloqueo de radiofrecuencia** — Interferencia **EMI**/**RFI** y bloqueo por coincidencia de frecuencia, modulación y potencia.
- **1.4.5 Avatar** — **Bluetooth**: protocolo de corto alcance y baja potencia en una **PAN**, con emparejamiento.
- **1.4.6 Bluejacking y bluesnarfing** — Enviar mensajes/imágenes (bluejacking) frente a copiar correos y contactos (bluesnarfing).
- **1.4.7 Ataques contra protocolos de Wi-Fi** — **WEP**: clave compartida, sin administración de claves, **IV** estático; **WPA/WPA2** lo reemplazan, pero el sniffer sigue siendo útil.
- **1.4.8 Negocios riesgosos** — Caso de *evil twin* en un café; defensa: **VPN** en redes públicas.
- **1.4.9 Wi-Fi y defensa móvil** — Cambiar autenticación y cifrado, **DMZ** para puntos de acceso, escáneres como **NetStumbler**, política de usuarios temporales, **VPN** de acceso remoto.

### 1.5 Ataques a las aplicaciones (18 temas)

- **1.5.1 Avatar** — Los ataques a través de aplicaciones web son cada vez más comunes: los ciberdelincuentes aprovechan las vulnerabilidades en la codificación de una aplicación web para obtener acceso a una base de datos o a un servidor.
- **1.5.2 Secuencias de comandos entre sitios** — **XSS**: script inyectado roba cookies, tokens de sesión y suplanta al usuario.
- **1.5.3 Inyección de código** — **Inyección XML**, **SQL**, **DLL** y **LDAP**: validación de entrada insuficiente.
- **1.5.4 Desbordamiento de búfer** — Datos fuera de los límites de un búfer en memoria: puede bloquear el sistema, comprometer datos o producir escalamiento de privilegios.
- **1.5.5 Avatar** — Dato de la Universidad Carnegie Mellon: casi la mitad de todas las vulnerabilidades de los programas informáticos se derivan de algún tipo de **desbordamiento del búfer**.
- **1.5.6 Ejecuciones remotas de código** — Control del sistema con los privilegios del usuario; **escalamiento de privilegios** por error o configuración. **Metasploit Framework** y **Meterpreter** (cámara web, ejecución en memoria, evasión de antivirus).
- **1.5.7 Otros ataques a aplicaciones** — **CSRF**, **condición de carrera (TOCTOU/TOU)**, manejo de entrada incorrecto, gestión de errores, **API**, **ataques de repetición**, **recorrido de directorio**, agotamiento de recursos.
- **1.5.8 ¿Qué opina?** — Inundar la memoria en una llamada de voz = desbordamiento de búfer.
- **1.5.9 Defensa contra ataques de aplicaciones** — Código sólido, validar entradas como hostiles, mantener todo el software actualizado.
- **1.5.10 Avatar** — El correo electrónico lo utilizan miles de millones de personas en el mundo y, por eso, se ha convertido en una vulnerabilidad importante para usuarios y organizaciones; introduce los ataques comunes de correo electrónico y navegador.
- **1.5.11 Spam** — Correo no deseado; indicadores: sin asunto, pide actualizar la cuenta, mala ortografía, enlaces crípticos, pide abrir adjuntos con urgencia. **En caso de duda, informe siempre.**
- **1.5.12 Suplantación de identidad (phishing)** — **Phishing** genérico y **phishing focalizado** (personalizado con información de la víctima).
- **1.5.13 Vishing, pharming y whaling** — **Vishing** por voz/VoIP, **pharming** (sitio falso por DNS) y **whaling** contra ejecutivos.
- **1.5.14 Suplantación de identidad** — phishing, vishing y smishing en escenarios de @Apollo.
- **1.5.15 Defensa contra correo y navegador** — Filtrado del ISP, antivirus, educación, no abrir adjuntos, **APWG**, parches al día.
- **1.5.16 Avatar** — ¡Uf! Eso es mucho que aprender: los ciberdelincuentes emplean una variedad de tácticas para obtener la información que desean, y aún no hemos terminado.
- **1.5.17 Hay más** — **Ataques físicos** (USB, cables, tarjetas clonadas), **IA adversaria** (datos contaminados), **cadena de abastecimiento** (**EOL**), **ataques en la nube**.

## Conceptos clave

| Término técnico | Definición breve | Por qué es importante para la certificación |
| --- | --- | --- |
| **Dominio de amenazas** | Área de control, autoridad o protección que el atacante puede aprovechar para obtener acceso. | El módulo lo usa como eje para clasificar amenazas (usuario, dispositivo, LAN, nube, instalaciones, aplicación). |
| **Amenaza vs. vulnerabilidad** | La amenaza es el ataque posible; la vulnerabilidad es lo que lo hace susceptible. | El examen pide distinguir los dos conceptos constantemente. |
| **Ingeniería social** | Ataque que explota la naturaleza humana en vez de una falla técnica. | Es el eje de la sección 1.2 y la causa #1 de incidentes en organizaciones. |
| **Pretexto / quid pro quo** | Mentir para obtener acceso con privilegios, o pedir datos a cambio de algo. | Dos de los tres tipos de ataque de la sección 1.2.1 que hay que diferenciar. |
| **Simulación de identidad vs. engaño** | Fingir ser una persona real frente a inventar una amenaza falsa. | El módulo insiste en la diferencia; aparece en actividades de evaluación. |
| **Virus / gusano / troyano** | Virus necesita anfitrión y usuario; gusano se autocpropaga; troyano se disfraza y usa los privilegios del usuario. | La comparación virus/gusano/troyano es el ejemplo clásico de pregunta de examen. |
| **Ransomware** | Malware que cifra los datos y exige rescate. | Ataque de moda en incidentes reales; se propaga por phishing. |
| **Bomba lógica** | Malware latente que espera un activador (fecha o entrada en BD). | Suele confundirse con virus; se diferencia por su condición de espera. |
| **DoS vs. DDoS** | Denegación de servicio simple frente a distribuida mediante **botnet** de **zombis**. | Distinción clásica: DoS de una fuente, DDoS de fuentes coordinadas. |
| **APT** | Amenaza persistente avanzada: espionaje elaborado, de larga duración, contra gobiernos. | Nivel de sofisticación máximo; se contrasta con las amenazas simples. |
| **Ataque de día cero** | Vulnerabilidad explotada antes de ser divulgada o parchada. | Explica por qué la defensa requiere una visión holística, no solo parches. |
| **Keylogging** | Registro de cada tecla presionada para robar credenciales. | Puede ser legítimo (control parental); el examen pide reconocer el doble uso. |
| **Ataque de repetición** | Capturar la comunicación entre dos hosts y retransmitir el mensaje al destinatario. | Engaña al destinatario para que actúe como si el atacante hubiera superado cualquier mecanismo de autenticación. |
| **Phishing / vishing / smishing / whaling** | Suplantación por correo, por voz, por SMS y dirigida a ejecutivos. | Familia de ataques que el técnico debe poder identificar por su canal. |
| **WEP vs. WPA2** | WEP comparte clave y usa **IV** estático; WPA2 es el reemplazo seguro. | Comparativa clásica de protocolos wireless. |
| **Bluejacking vs. bluesnarfing** | Enviar mensajes/imágenes frente a copiar datos del dispositivo. | Par de términos que suele aparecer emparejado en el examen. |
| **CVE / IoC / OSINT / AIS** | Identificadores de vulnerabilidad, indicadores de compromiso, inteligencia abierta e intercambio automatizado de indicadores. | Fuentes de inteligencia de amenazas que el técnico debe saber consultar. |
| **SaaS / PaaS / IaaS** | Software, plataforma e infraestructura como servicio en nube pública. | El modelo de nube determina quién es responsable de la seguridad. |
| **XSS, SQLi, DLL, LDAP, CSRF** | Inyecciones que explotan la falta de validación de entradas. | Se evalúan juntos como ataques de aplicación. |
| **NTFS y ADS** | NTFS almacena flujos de datos alternativos; se esconden ahí datos maliciosos. | Enlaza el módulo 1 con el módulo 7 (sistema de archivos). |

## Comandos/configuraciones relevantes

El módulo es conceptual: no incluye comandos de CLI. Los elementos técnicos concretos son **protocolos, puertos y herramientas** que deben saberse identificar:

```text
WHOIS
# Consulta pública del registro de un dominio: dominio de administración
# de correo, que sirve para el secuestro de dominio.

ICMP
# Protocolo de mensajes de control de Internet: los dispositivos de red lo usan
# para enviar mensajes de error y control. Las organizaciones bloquean los
# paquetes ICMP externos con sus firewalls para evitar DoS y DDoS.

ARP / MAC
# El protocolo de resolución de direcciones (ARP) resuelve direcciones IP en
# direcciones MAC. Su falsificación y la inundación de MAC atacan la capa 2.
```

## Relación entre subtemas

La **sección 1.1** construye el marco: qué es un dominio de amenazas y qué vectores existen. Sobre ese marco actúan los dos grandes vectores de ataque: **1.2 Engaño** y **1.5 Ataques a las aplicaciones** — el primero ataca al usuario, el segundo al software. Mientras tanto, **1.3** describe el malware de propósito general (virus, gusanos, troyanos, ransomware, DoS), **1.4** especializa el ataque cuando el medio es inalámbrico o móvil, y **1.5.17** amplía a ataques físicos, IA, cadena de suministro y nube. Todo ello converge en el mismo flujo lógico del curso: **1.1** clasifica el escenario (dominio + interno/externo) → **1.2** identifica el método de engaño → **1.3-1.5** identifican el malware o payload (red, wireless o aplicación) → cada subsección termina con su defensa (**1.2.11, 1.3.15, 1.4.9, 1.5.9, 1.5.15**). La defensa contra aplicaciones (1.5) se apoya en los principios de validación de entradas y actualizaciones que también se aplican a los sistemas operativos del **Módulo 7**, y la técnica de **NTFS/ADS** del módulo 7 da soporte al malware oculto descrito en 1.3.

## Puntos que probablemente se evalúen en el examen

- ⚠️ **Dominios de amenazas** (usuario, dispositivo, LAN, nube privada, nube pública, aplicaciones, instalaciones físicas) y su relación con la actividad interactiva de 1.1.16.
- ⚠️ **Amenaza ≠ vulnerabilidad**: la amenaza es el ataque, la vulnerabilidad es la debilidad que lo permite.
- ⚠️ Las **7 tácticas de ingeniería social**: autoridad, intimidación, consenso, escasez, urgencia, familiaridad y confianza.
- ⚠️ **Simulación de identidad** (hacerse pasar por el IRS) frente a **engaño** (falsa amenaza de virus) — diferencia clave de 1.2.7.
- ⚠️ **Virus vs. gusano vs. troyano**: el virus requiere programa anfitrión y al menos interacción del usuario; el gusano se propaga solo; el troyano no se autorreplica.
- ⚠️ **Bomba lógica vs. ransomware**: la bomba espera un activador; el ransomware cifra datos y pide rescate.
- ⚠️ **DoS** (una fuente) vs. **DDoS** (botnet de zombis coordinados).
- ⚠️ **WEP vs. WPA2**: WEP usa una sola clave compartida sin administración de claves y un **IV** estático y legible; WPA2 no permite recuperar la clave observando el tráfico.
- ⚠️ **Bluejacking** (enviar) vs. **bluesnarfing** (copiar datos).
- ⚠️ **Phishing, vishing, smishing y whaling** según el canal (correo, voz, SMS y dirigidos a ejecutivos) — el escenario de 1.5.14.
- ⚠️ **Day zero**: la ventana de riesgo va desde la detección ("cero horas") hasta el parche del proveedor.
- ⚠️ **NTFS/ADS** como técnica de ocultamiento de malware, y su relación con los rootkits.
- ⚠️ **Inyección de SQL** y **XSS** como ataques que dependen de la falta de validación de entradas.

## Preguntas de autoevaluación

1. **¿Qué diferencia hay entre una amenaza y una vulnerabilidad?**
   *Respuesta:* La **amenaza** es la posibilidad de un ataque cibernético. La **vulnerabilidad** es lo que hace que un objetivo sea susceptible a ese ataque (un error de programación, una falla de protocolo o una configuración errónea). El profesional debe reconocer la amenaza, identificar la vulnerabilidad y comprender el tipo de ataque.

2. **Un empleado recibe un correo que parece de un proveedor y le pide hacer clic para obtener un descuento. ¿Qué tipo de ataque es y cómo se reconoce?**
   *Respuesta:* **Phishing** (suplantación de identidad por correo): alguien se hace pasar por una organización legítima para obtener información o instalar malware. Se reconoce por el dominio del remitente, la URL larga o críptica, el lenguaje urgente y el pedido de hacer clic en un enlace.

3. **Explique por qué WEP se considera inseguro frente a WPA2.**
   *Respuesta:* WEP usa una sola clave de cifrado para toda la red y no tiene administración de claves, por lo que muchas personas comparten la misma clave; además su vector de inicialización (IV) es demasiado pequeño, legible y estático, lo que permite descifrar el tráfico. WPA2 impide recuperar la clave observando el tráfico, aunque un atacante aún puede analizar paquetes con un sniffer.

4. **¿Cuál es la diferencia entre un ataque DoS y uno DDoS, y qué infraestructura usa el segundo?**
   *Respuesta:* El **DoS** proviene de una sola fuente y usa principalmente dos técnicas: cantidad abrumadora de tráfico o paquetes maliciosos formateados. El **DDoS** proviene de múltiples fuentes coordinadas mediante una **botnet** de hosts infectados (**zombis**) controlados por sistemas de manejo, que inundan la red de tráfico.

5. **Enumere las 7 tácticas de ingeniería social vistas en el módulo y dé un ejemplo de cada una.**
   *Respuesta:* **Autoridad** (un ejecutivo abre un PDF infectado), **intimidación** (llamada que presiona a la secretaria con amenaza de despido), **consenso o prueba social** (docenas de cuentas que validan en comentarios una oportunidad de negocios), **escasez** (oferta de artículo de lujo "por muy poco, solo hay pocos"), **urgencia** (oferta de envío por tiempo limitado), **familiaridad** (perfil de redes sociales clonado) y **confianza** (falso experto que detecta un error grave y ofrece la solución).
