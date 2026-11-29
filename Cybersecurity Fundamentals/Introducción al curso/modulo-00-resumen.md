# Módulo 0 — Introducción al curso

## Objetivo general de aprendizaje

Presentar el curso **Fundamentos de la Ciberseguridad**, su estructura, los requisitos previos recomendados y las habilidades que se desarrollan al completarlo, además de familiarizarse con **Cisco Packet Tracer**, la herramienta de simulación de redes que se usa en las prácticas del curso.

## Mapa de temas cubiertos

- **Primera vez en este curso** — Presenta el curso, sus tres requisitos previos (Introducción a la ciberseguridad, Conceptos básicos de redes, Dispositivos de red y configuración inicial) y el perfil de salida: técnico de ciberseguridad, analista de ciberseguridad o soporte de nivel 1.
- **Descargar e instalar Packet Tracer** — Procedimiento para obtener Cisco Packet Tracer desde NetAcad.
- **Vídeo - Introducción a Cisco Packet Tracer** — Los tres menús principales de la herramienta y los dos comandos especiales (**Open Samples**, **Salir y cerrar sesión**).
- **Packet Tracer - Exploración de modo lógico y físico** — Actividad guiada (PTTA) de 6 partes: barra de herramientas, armario de cableado, conexión de dispositivos, router de respaldo, nombre de host y exploración de la red.

## Conceptos clave

| Término técnico | Definición breve | Por qué es importante para la certificación |
| --- | --- | --- |
| **Cisco Packet Tracer** | Herramienta de simulación de redes reales: permite agregar y conectar dispositivos, inspeccionar componentes y administrar redes lógicas y físicas. | Es el entorno de práctica de todo el curso; el examen puede reconocer su terminología. |
| **Terminal (endpoint)** | Dispositivo utilizado en la red: computadora, servidor, teléfono móvil o tableta. | Es uno de los tres activos (red, sistemas operativos, terminales) que el técnico debe proteger. |
| **Defensa en profundidad** | Estrategia de seguridad por capas en la que múltiples herramientas de supervisión y defensa trabajan juntas. | Concepto nuclear del curso: ningún control aislado es suficiente. |
| **Control de acceso, firewall, criptografía** | Herramientas y técnicas de protección de red enumeradas en los objetivos del curso. | Nombres de controles que hay que reconocer y asociar a su función. |
| **Gobernanza y cumplimiento** | Marco de políticas, estándares de ética y marcos legales y regulatorios. | Separa el trabajo técnico de las políticas de la organización. |
| **Administración de riesgos** | Proceso de evaluar la vulnerabilidad y crear un plan de gestión de riesgos. | Base de la toma de decisiones de seguridad. |
| **Respuesta posterior al incidente** | Investigación forense, métodos de recuperación y planificación de la respuesta. | Última fase de la postura de seguridad de una organización. |
| **CCST** (Cisco Certified Support Technician) | Certificación de nivel de entrada en ciberseguridad para la que prepara el curso. | Define el nivel de profundidad de los temas del examen. |
| **PTTA** (Packet Tracer Teaching Activity) | Actividad guiada de Packet Tracer con niveles de sugerencia configurables. | Formato de las prácticas que se entregan en el curso. |

## Comandos/configuraciones relevantes

No se documentan comandos de CLI en este módulo. El único recurso de configuración es el enlace de descarga:

```text
https://www.netacad.com/resources/lab-downloads
# Descarga e instalación de Cisco Packet Tracer desde NetAcad.
```

## Relación entre subtemas

Primero se presenta el **marco del curso** (Primera vez en este curso), que define el alcance: proteger red, sistemas operativos y terminales mediante defensa en profundidad. Sobre ese marco se instala la **herramienta** (Descargar e instalar Packet Tracer) y se aprende a manejarla (Vídeo - Introducción y comandos especiales), porque Packet Tracer es el laboratorio donde se pone a prueba todo lo aprendido en los módulos siguientes. La exploración de modo lógico y físico es el primer ejercicio práctico, que conecta la teoría con la topología de una red.

## Puntos que probablemente se evalúen en el examen

- ⚠️ **Defensa en profundidad por capas**: no es una sola herramienta, es la combinación de varias.
- ⚠️ Los tres requisitos previos: **Introducción a la ciberseguridad**, **Conceptos básicos de redes**, **Dispositivos de red y configuración inicial**.
- ⚠️ **Confidencialidad, integridad y disponibilidad (CIA)** son los objetivos de seguridad de la red y sus datos.
- ⚠️ La certificación de salida es **CCST en Ciberseguridad**, de nivel de entrada; los puestos de salida son técnico de ciberseguridad, analista de ciberseguridad o soporte de nivel 1.
- ⚠️ Las tres acciones del rol: **evaluar** la vulnerabilidad, **aplicar** protecciones y **responder** ante incidentes.
- ⚠️ **Control de acceso**, **firewalls**, **seguridad en la nube** y **criptografía** como herramientas de defensa.
- ⚠️ **Gobernanza, cumplimiento, ética y marcos legales y regulatorios** dentro del rol del técnico.
- ⚠️ Los tres menús principales de Packet Tracer: agregar y conectar dispositivos, seleccionar/eliminar/inspeccionar/etiquetar/agrupar, y administrar (abrir, guardar, perfil de usuario).
- ⚠️ **Open Samples** muestra ejemplos preconstruidos; **Salir y cerrar sesión** limpia el registro de la copia local y obliga a iniciar sesión de nuevo.
- ⚠️ Una red consta de **software, hardware y medios**; los sistemas operativos permiten usar el hardware.

## Preguntas de autoevaluación

1. **¿Cuáles son los tres requisitos previos recomendados del curso?**
   *Respuesta:* Introducción a la ciberseguridad, Conceptos básicos de redes y Dispositivos de red y configuración inicial. Son necesarios porque el técnico debe saber evaluar vulnerabilidades y aplicar protecciones básicas entendiendo previamente cómo funciona una red.

2. **¿Qué significa "defensa en profundidad" y por qué no basta una sola herramienta?**
   *Respuesta:* Es una estrategia de seguridad en la que varias capas trabajan juntas (control de acceso, firewalls, seguridad en la nube, criptografía, herramientas de monitoreo). Ninguna medida aislada es suficiente, por eso se habla de defensa "por capas".

3. **¿Qué dos comandos de Packet Tracer tienen un comportamiento particular frente a los demás del menú Archivo?**
   *Respuesta:* **Open Samples**, que muestra el directorio de ejemplos preconstruidos de dispositivos de red e Internet de las cosas incluidos en Packet Tracer, y **Salir y cerrar sesión**, que elimina la información de registro de esa copia y obliga al siguiente usuario a iniciar sesión de nuevo.

4. **¿Qué tres elementos forman una red y qué tres activos debe proteger el técnico?**
   *Respuesta:* La red consta de **software, hardware y medios**. El técnico debe proteger la **red**, los **sistemas operativos** y los **terminales** (computadoras, servidores, teléfonos móviles y tabletas), manteniendo la integridad, la confidencialidad y la disponibilidad de la red y sus datos.

5. **Enumere las tres líneas de trabajo que el técnico debe poder ejecutar según el objetivo del curso.**
   *Respuesta:* (1) Evaluar la vulnerabilidad y aplicar protecciones básicas a red, sistemas operativos y terminales, incluye monitorear y evaluar alertas. (2) Crear políticas de gobernanza y cumplimiento y un plan de administración de riesgos. (3) Responder a incidentes: investigación forense, métodos de recuperación y planificación de la respuesta.
