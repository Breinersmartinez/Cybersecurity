# Módulo 01: Securing Networks

## Objetivo general de aprendizaje

Comprender por qué las redes son objetivos frecuentes, cómo se relacionan amenazas, vulnerabilidades, exploits y riesgos, y qué papel cumplen los actores de amenaza, la conciencia de ciberseguridad y el intercambio de indicadores en la defensa de redes.

## Mapa de temas cubiertos

- **Introducción al módulo:** Presenta la necesidad de estudiar seguridad de red porque las redes están bajo ataque constante.
- **Anatomía de un ataque:** Muestra cómo un incidente combina ingeniería social, malware, dispositivos no auditados, red plana y exfiltración.
- **Redes como objetivos:** Explica que los ataques son rutinarios y que herramientas como mapas de ciberamenazas ayudan a visualizar la actividad global.
- **Razones para la seguridad de red:** Relaciona la seguridad con continuidad del negocio, privacidad, ingresos, propiedad intelectual y seguridad pública.
- **Vectores de ataque:** Diferencia amenazas internas y externas y muestra cómo un vector permite acceder a servidores, hosts o redes.
- **Pérdida de datos:** Describe consecuencias de la exfiltración y vectores como correo, nube, medios removibles, copias físicas y controles de acceso deficientes.
- **Packet Tracer: panorama de amenazas:** Aplica conceptos en escenarios de mala configuración, phishing, ransomware, rogue access point, DHCP y DNS hijacking.
- **Amenaza, vulnerabilidad y riesgo:** Define activos, amenazas, vulnerabilidades, superficie de ataque, exploit, riesgo, contramedida e impacto.
- **Hacker vs. actor de amenaza:** Diferencia usos del término hacker y clasifica white hat, grey hat y black hat.
- **Evolución de actores de amenaza:** Recorre desde phreaking y war dialing hasta actores modernos como cybercriminals y state-sponsored.
- **Tareas de ciberseguridad:** Refuerza que la seguridad es responsabilidad compartida entre usuarios y organizaciones.
- **Indicadores de amenazas:** Distingue IOC e IOA para respuesta y defensa proactiva.
- **Intercambio y conciencia:** Presenta CISA, AIS, NCSA, NCASM y ENISA como iniciativas para compartir información y promover buenas prácticas.

## Conceptos clave

| Término técnico | Definición breve | Importancia para la certificación |
|---|---|---|
| **Asset** | Elemento de valor para una organización. | Permite entender qué se protege. |
| **Threat** | Amenaza que puede afectar un activo. | Base para analizar escenarios de ataque. |
| **Vulnerability** | Debilidad explotable. | Ayuda a identificar puntos de mitigación. |
| **Attack surface** | Conjunto de puntos expuestos a ataque. | Se evalúa al diseñar defensas. |
| **Exploit** | Técnica para aprovechar una vulnerabilidad. | Conecta fallas con ataques reales. |
| **Risk** | Posibilidad de impacto por una amenaza sobre una vulnerabilidad. | Fundamental para priorizar controles. |
| **Countermeasure** | Acción para mitigar amenaza o reducir riesgo. | Representa la respuesta defensiva. |
| **DoS** | Ataque que impide atender solicitudes legítimas. | Ejemplo común de ataque de disponibilidad. |
| **DLP** | Controles para prevenir pérdida o exfiltración de datos. | Protege el activo más valioso: la información. |
| **White hat** | Hacker ético y autorizado. | Diferencia actividad defensiva de actividad maliciosa. |
| **Grey hat** | Hacker con acciones no autorizadas o éticamente discutibles. | Suele aparecer en preguntas de clasificación. |
| **Black hat** | Atacante criminal o malicioso. | Representa amenazas con intención dañina o económica. |
| **IOC** | Evidencia de que ocurrió un ataque. | Se usa para detección y respuesta. |
| **IOA** | Indicador de estrategia o intención de ataque. | Apoya una defensa más proactiva. |
| **AIS** | Sistema de CISA para compartir indicadores. | Ejemplo de intercambio automatizado de inteligencia. |
| **Rogue access point** | Punto de acceso falso creado por un atacante. | Permite ataques man-in-the-middle y redirección. |
| **DNS hijacking** | Manipulación de resolución DNS para redirigir tráfico. | Explica cómo usuarios llegan a servidores maliciosos. |
| **Ransomware** | Malware que cifra archivos y exige pago. | Ejemplo de impacto operativo y económico. |

## Comandos y configuraciones relevantes

Probar conectividad hacia una webcam descubierta en la red:

~~~bash
ping 192.168.100.101
~~~

Consultar la configuración IP y detectar el gateway predeterminado:

~~~bash
ipconfig
~~~

Credenciales predeterminadas observadas en el router doméstico:

~~~text
Usuario: admin
Contraseña: admin
~~~

Ejemplo de URL usada en la simulación de phishing:

~~~text
pix.example.com
~~~

Ejemplo de sitio legítimo redirigido mediante DNS hijacking:

~~~text
friends.example.com -> 10.6.0.250
~~~

## Relación entre subtemas

El módulo comienza mostrando que las redes son atacadas de forma continua y que los activos tienen valor para la organización. Luego introduce vectores, amenazas internas y externas, pérdida de datos y continuidad del negocio. Con esa base, define amenaza, vulnerabilidad, exploit y riesgo, para después clasificar a los actores de amenaza. Finalmente, conecta la defensa con tareas de ciberseguridad, intercambio de indicadores, conciencia de usuarios y laboratorios donde malas configuraciones, phishing, DHCP y DNS permiten ransomware o acceso no autorizado.

~~~text
Activos -> Amenazas -> Vulnerabilidades -> Exploits -> Riesgo -> Contramedidas
        -> Indicadores (IOC/IOA) -> Conciencia y respuesta coordinada
~~~

## Puntos que probablemente se evalúen en el examen

- ⚠️ Diferenciar **threat**, **vulnerability**, **exploit** y **risk**.
- ⚠️ Identificar si un escenario describe **white hat**, **grey hat** o **black hat**.
- ⚠️ Reconocer que una amenaza interna puede causar más daño por acceso y conocimiento de la red.
- ⚠️ Entender que **DoS** afecta la disponibilidad para usuarios legítimos.
- ⚠️ Distinguir **IOC** como evidencia de ataque frente a **IOA** como estrategia o intención.
- ⚠️ Asociar **DLP** con prevención de pérdida o exfiltración de datos.
- ⚠️ Reconocer riesgos de redes Wi-Fi abiertas y puntos de acceso falsos.
- ⚠️ Comprender cómo **DHCP** puede entregar un DNS malicioso y habilitar **DNS hijacking**.
- ⚠️ No confundir herramientas de inteligencia como **Cisco Talos** o **CISA AIS** con controles locales de configuración.
- ⚠️ Recordar que la seguridad es responsabilidad compartida entre usuarios y organizaciones.

## Preguntas de autoevaluación

1. **Pregunta:** ¿Qué es un vector de ataque?
   **Respuesta:** Es la ruta por la que un actor de amenaza puede acceder a un servidor, host o red.

2. **Pregunta:** ¿Cuál es la diferencia entre IOC e IOA?
   **Respuesta:** Un IOC es evidencia de que ocurrió un ataque; un IOA se enfoca en la estrategia, motivación o medios usados por el atacante.

3. **Pregunta:** En el laboratorio, ¿por qué era riesgosa la red Guest?
   **Respuesta:** Estaba abierta, sin seguridad, y permitía acceso a otros dispositivos de la red local.

4. **Pregunta:** ¿Qué tipo de hacker realiza pruebas autorizadas para encontrar vulnerabilidades y reportarlas?
   **Respuesta:** Un **white hat hacker**.

5. **Pregunta:** ¿Cómo se produjo la redirección maliciosa hacia ransomware en el escenario Wi-Fi?
   **Respuesta:** El usuario se conectó a un rogue access point; el DHCP del atacante asignó un DNS malicioso que resolvió `friends.example.com` hacia el servidor malicioso `10.6.0.250`.

6. **Pregunta:** ¿Qué consecuencias puede causar la pérdida de datos?
   **Respuesta:** Daño reputacional, pérdida de clientes, pérdida de ingresos, pérdida de ventaja competitiva, litigios, multas y costos de recuperación.

7. **Pregunta:** ¿Qué organización estadounidense lidera el intercambio automatizado de indicadores mediante AIS?
   **Respuesta:** **CISA**.

8. **Pregunta:** ¿Por qué una red plana aumentó el impacto del ataque contra Aupticon?
   **Respuesta:** Porque facilitó que el atacante viera y accediera a recursos como archivos de RR. HH., documentos legales e I+D sin segmentación interna.
