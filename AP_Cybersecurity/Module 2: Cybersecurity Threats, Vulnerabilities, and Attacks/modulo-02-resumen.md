# Módulo 02: Cybersecurity Threats, Vulnerabilities, and Attacks

## Objetivo general de aprendizaje

Identificar amenazas comunes, vulnerabilidades y ataques contra usuarios, dispositivos, redes, nubes, aplicaciones, correo, navegadores, Wi-Fi y dispositivos móviles; además, reconocer defensas básicas y fuentes de inteligencia de amenazas.

## Mapa de temas cubiertos

- **Dominios de amenaza:** Explica que los atacantes buscan vulnerabilidades en áreas de control como usuarios, dispositivos, LAN, nube, aplicaciones y seguridad física.
- **Tipos de amenazas:** Clasifica amenazas como ataques de software, errores de software, sabotaje, error humano, robo, fallas de hardware, interrupciones de servicios y desastres naturales.
- **Amenazas internas y externas:** Diferencia amenazas originadas dentro de la organización frente a atacantes externos que explotan vulnerabilidades o ingeniería social.
- **Usuarios y dispositivos:** Presenta riesgos por falta de conciencia, políticas débiles, descargas no autorizadas, medios removibles, VPN no autorizadas y hardware/software desactualizado.
- **LAN, nube privada y nube pública:** Revisa riesgos de acceso no autorizado, probing, port scanning, errores de configuración, credenciales comprometidas y violaciones de cumplimiento.
- **Aplicaciones:** Introduce vulnerabilidades de desarrollo, datos, servidores y aplicaciones web o cliente-servidor.
- **Inteligencia de amenazas:** Menciona CVE, MITRE, dark web, IOC, AIS, STIX, TAXII y OSINT como fuentes o mecanismos de intercambio.
- **Engaño e ingeniería social:** Cubre tácticas como autoridad, intimidación, consenso, escasez, familiaridad, urgencia, confianza y técnicas como shoulder surfing, dumpster diving, impersonation, hoaxes, piggybacking y tailgating.
- **Ataques cibernéticos:** Incluye logic bombs, ransomware, DoS, DDoS, DNS spoofing, domain hijacking, URL redirection, ataques de capa 2, MitM, MitMo, zero-day y keylogging.
- **Ataques inalámbricos y móviles:** Trata grayware, SMiShing, rogue access points, evil twin, RF jamming, Bluetooth, bluejacking, bluesnarfing y ataques contra WEP/WPA/WPA2.
- **Ataques de aplicación, correo y navegador:** Cubre XSS, code injection, buffer overflow, remote code execution, CSRF, data breaches, malware en navegador, spam, phishing, spear phishing, vishing, pharming y whaling.
- **Defensas:** Resume prácticas defensivas como validación de entradas, actualizaciones, autenticación, cifrado, detección de rogue AP, políticas de invitados, VPN, awareness y reporte de incidentes.

## Conceptos clave

| Término técnico | Definición breve | Por qué es importante para la certificación |
|---|---|---|
| **Threat domain** | Área de control, autoridad o protección que puede ser explotada. | Ayuda a clasificar dónde se originan los riesgos. |
| **User domain** | Personas con acceso al sistema de información. | Suele ser el eslabón más débil por errores o engaño. |
| **LAN** | Red local cableada o inalámbrica de una organización. | Contiene sistemas, aplicaciones y datos críticos. |
| **SaaS/PaaS/IaaS** | Modelos de servicio de nube pública. | Permiten entender responsabilidades y superficie de ataque. |
| **APT** | Ataque persistente y sofisticado, normalmente bien financiado. | Aparece como amenaza compleja contra objetivos de alto valor. |
| **Backdoor** | Programa que permite acceso no autorizado evitando autenticación normal. | Mantiene persistencia incluso tras corregir la falla inicial. |
| **Rootkit** | Malware que modifica el sistema operativo y oculta actividad. | Es difícil de detectar y puede requerir reinstalación completa. |
| **CVE** | Identificador estándar de vulnerabilidades y exposiciones conocidas. | Base para investigación y gestión de vulnerabilidades. |
| **IOC** | Evidencia de una brecha o ataque. | Apoya detección y respuesta. |
| **AIS/STIX/TAXII** | Intercambio automatizado y estructurado de indicadores. | Relaciona inteligencia con respuesta coordinada. |
| **Social engineering** | Manipulación psicológica para obtener acceso o información. | Explica muchos ataques no técnicos. |
| **Ransomware** | Malware que cifra datos y exige pago. | Ataque de alto impacto operativo. |
| **DoS/DDoS** | Ataques contra disponibilidad de servicios. | Tema recurrente para distinguir disponibilidad y botnets. |
| **DNS spoofing** | Inserción de datos falsos en caché DNS. | Permite redirigir tráfico a sistemas del atacante. |
| **Domain hijacking** | Toma indebida del control de información DNS de un dominio. | Compromete presencia y servicios públicos. |
| **Layer 2 attacks** | Ataques contra la capa de enlace, como MAC/ARP spoofing y MAC flooding. | Afectan redes locales y switching. |
| **MitM/MitMo** | Intercepción o manipulación de comunicaciones, incluso en móviles. | Permite robo de datos y suplantación. |
| **Zero-day** | Ataque contra vulnerabilidad desconocida o sin parche. | Difícil de prevenir con controles tradicionales. |
| **XSS** | Inyección de scripts en aplicaciones web. | Ataque clásico contra usuarios de aplicaciones. |
| **Code injection** | Inserción de código malicioso en una aplicación. | Puede alterar comportamiento y acceder a datos. |
| **Buffer overflow** | Escritura más allá del espacio de memoria previsto. | Puede provocar ejecución de código o fallos. |
| **Remote code execution** | Ejecución de código en un sistema remoto. | Alto impacto por control del objetivo. |
| **Phishing/Spear phishing** | Engaño masivo o dirigido para robar información o instalar malware. | Preguntas comunes de clasificación. |
| **Vishing/SMiShing/Whaling** | Variantes por voz, SMS o dirigidas a altos perfiles. | Requiere diferenciar canales y objetivos. |
| **Rogue AP/Evil twin** | Puntos de acceso no autorizados o falsos. | Riesgo central en seguridad inalámbrica. |
| **WEP/WPA/WPA2** | Protocolos de seguridad Wi-Fi. | Permite comparar debilidades y mejoras. |

## Comandos/configuraciones relevantes

No hay comandos CLI desarrollados en los apuntes del módulo. Sí aparecen configuraciones y prácticas defensivas relevantes:

~~~text
Cambiar configuraciones predeterminadas de autenticación y cifrado Wi-Fi.
Mantener sistemas operativos y aplicaciones actualizados.
Validar toda entrada externa como potencialmente hostil.
Usar herramientas WLAN, como NetStumbler, para detectar rogue access points.
Usar VPN de acceso remoto para conexiones WLAN de empleados.
Definir políticas de acceso invitado a la red Wi-Fi.
~~~

## Relación entre subtemas

El módulo parte de los dominios donde pueden existir vulnerabilidades. Luego clasifica amenazas por origen y tipo, mostrando que usuarios, dispositivos, LAN, nube y aplicaciones exponen superficies distintas. A partir de ahí introduce engaño, malware y ataques técnicos contra servicios como DNS, capa 2, Wi-Fi, Bluetooth, aplicaciones web y correo. Finalmente conecta esas amenazas con defensas: awareness, políticas, actualizaciones, validación de entradas, autenticación, cifrado, detección de puntos de acceso no autorizados e inteligencia compartida.

~~~text
Dominios -> Vulnerabilidades -> Amenazas -> Ataques -> Impacto -> Defensas
          -> Inteligencia de amenazas -> Prevención y respuesta
~~~

## Puntos que probablemente se evalúen en el examen

- ⚠️ Diferenciar amenaza interna y externa con ejemplos concretos.
- ⚠️ Asociar **DoS/DDoS** con disponibilidad y botnets.
- ⚠️ Distinguir **phishing**, **spear phishing**, **vishing**, **SMiShing**, **pharming** y **whaling**.
- ⚠️ Reconocer que **WEP** es débil por problemas de administración de claves e IV.
- ⚠️ Entender que un **evil twin** imita una red Wi-Fi legítima para capturar tráfico.
- ⚠️ Distinguir **MAC spoofing**, **ARP spoofing**, **IP spoofing** y **MAC flooding**.
- ⚠️ Identificar **rootkits** como malware difícil de detectar que modifica el sistema.
- ⚠️ Recordar que **CVE** estandariza vulnerabilidades conocidas.
- ⚠️ Asociar **XSS**, **code injection**, **buffer overflow** y **RCE** con ataques de aplicación.
- ⚠️ Recordar que la defensa empieza por awareness, políticas, actualizaciones, validación de entradas y configuración segura.

## Preguntas de autoevaluación

1. **Pregunta:** ¿Qué es un threat domain?
   **Respuesta:** Es un área de control, autoridad o protección que un atacante puede explotar para acceder a un sistema.

2. **Pregunta:** ¿Por qué una amenaza interna puede causar más daño que una externa?
   **Respuesta:** Porque empleados o socios tienen acceso directo a instalaciones, dispositivos, recursos, datos confidenciales y conocen controles existentes.

3. **Pregunta:** ¿Qué diferencia hay entre phishing y spear phishing?
   **Respuesta:** Phishing es un engaño general; spear phishing es dirigido y personalizado para una víctima concreta.

4. **Pregunta:** ¿Qué ataque aprovecha un punto de acceso falso que parece una mejor red Wi-Fi?
   **Respuesta:** Un ataque **evil twin**.

5. **Pregunta:** ¿Qué es DNS spoofing?
   **Respuesta:** Es introducir datos falsos en una caché o resolución DNS para redirigir tráfico hacia el atacante.

6. **Pregunta:** ¿Qué ataque de capa 2 vincula la MAC del atacante con la IP de un dispositivo autorizado?
   **Respuesta:** **ARP spoofing**.

7. **Pregunta:** ¿Qué tipo de malware cifra archivos y exige pago?
   **Respuesta:** **Ransomware**.

8. **Pregunta:** ¿Qué técnica usa Bluetooth para copiar información de un dispositivo objetivo?
   **Respuesta:** **Bluesnarfing**.

9. **Pregunta:** ¿Qué práctica de programación ayuda a defender aplicaciones?
   **Respuesta:** Tratar y validar toda entrada externa como hostil.

10. **Pregunta:** ¿Qué fuentes o mecanismos ayudan a compartir inteligencia de amenazas?
    **Respuesta:** **CVE**, **IOC**, **AIS**, **STIX**, **TAXII**, **OSINT** y monitoreo de la dark web.
