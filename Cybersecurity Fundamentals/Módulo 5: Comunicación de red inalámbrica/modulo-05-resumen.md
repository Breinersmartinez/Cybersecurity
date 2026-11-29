# Módulo 5 — Comunicación de red inalámbrica

## Objetivo general de aprendizaje

Comprender cómo funcionan las **LAN inalámbricas (WLAN)** (estándar 802.11, acceso al medio con CSMA/CA y proceso de asociación cliente–AP), qué **amenazas** las afectan (DoS, AP no autorizados, ataques de intermediario) y cómo **asegurarlas** con autenticación y cifrado adecuados (WPA2/WPA3, RADIUS/802.1X).

## Mapa de temas cubiertos

### 5.0 Introducción

- **5.0.1 ¿Por qué debería tomar este módulo?** — Las conexiones inalámbricas funcionan mejor en situaciones particulares, requieren dispositivos específicos y son propensas a ciertos ataques; el módulo da la base para entender, usar y proteger las WLAN.
- **5.0.2 ¿Qué aprenderé en este módulo?** — 3 videos, 2 actividades de Packet Tracer, 4 actividades de *Verifique su comprensión* y 1 prueba del módulo. Objetivo: resolver problemas de redes empresariales.

### 5.1 Comunicaciones inalámbricas

- **5.1.1 Video – Operación de WLAN** — Video introductorio (sin transcripción en el material).
- **5.1.2 LAN inalámbricas frente a redes cableadas** — 802.11 (RF, CSMA/CA, interferencia, regulación por país) frente a 802.3 (cable, CSMA/CD); AP/router inalámbrico en lugar de switch; mayores riesgos de privacidad.
- **5.1.3 Estructura de trama 802.11** — Encabezado (control de trama, duración, direcciones 1–4, control de secuencia), carga útil y FCS.
- **5.1.4 CSMA / CA** — Escuchar canal → RTS → CTS → transmitir → ACK; si no hay CTS, espera aleatoria.
- **5.1.5 Cliente Inalámbrico y Asociación al AP** — Descubrir, autenticar, asociar; parámetros a acordar: SSID, contraseña, modo de red, modo de seguridad y canal.
- **5.1.6 Modo de descubrimiento Pasivo y Activo** — Pasivo: beacons del AP. Activo: *probe request* del cliente y *probe response* del AP.
- **5.1.7 Verifique su conocimiento — Pasos en el proceso de cliente y AP** — Cuestionario de 3 preguntas.
- **5.1.8 Dispositivos inalámbricos - AP, LWAP y WLC** — Router inalámbrico integrado; AP autónomos frente a LWAP gestionados por una WLC.
- **5.1.9 Verifique su conocimiento - Identificar el dispositivo LAN** — Cuestionario de 3 preguntas.

### 5.2 Amenazas a la WLAN

- **5.2.1 Video - Amenazas en la WLAN** — Video (sin transcripción en el material).
- **5.2.2 Resumen de Seguridad Inalámbrica** — Interceptación de datos, intrusos, DoS y AP no autorizados.
- **5.2.3 Ataques DoS** — Por mala configuración, interferencia maliciosa o accidental (2.4 GHz vs 5 GHz) y su mitigación.
- **5.2.4 Puntos de Acceso No Autorizados** — Qué es un rogue AP, qué puede hacer el atacante y cómo detectarlo (políticas en la WLC y monitoreo del espectro).
- **5.2.5 Ataque de intermediario** — **Evil twin**: AP falso con el mismo SSID, típico de Wi-Fi gratis con autenticación abierta.
- **5.2.6 Verifique su Comprensión - Componentes de WLAN** — Cuestionario de 3 preguntas.

### 5.3 WLAN seguras

- **5.3.1 Video – WLAN seguras** — Video (sin transcripción en el material).
- **5.3.2 Encubrimiento SSID y filtrado de direcciones MAC** — Medidas tempranas que disuaden al usuario común pero no a un intruso astuto.
- **5.3.3 Métodos de autenticación original 802.11** — Autenticación **abierta** frente a **clave compartida**.
- **5.3.4 Métodos de Autenticación de Clave Compartida** — WEP (RC4, obsoleto), WPA (TKIP), WPA2 (AES), WPA3.
- **5.3.5 Autenticación de un usuario doméstico** — WPA2 **Personal (PSK)** frente a **Enterprise** (RADIUS, 802.1X, EAP).
- **5.3.6 Métodos de Encriptación** — TKIP (WPA) y AES con CCMP (WPA2).
- **5.3.7 Autenticación en la Empresa** — Servidor RADIUS: IP, puertos UDP 1812/1813 y clave compartida solo en el AP.
- **5.3.8 WPA3** — SAE, suite de 192 bits (CNSA), OWE para redes abiertas y DPP para IoT.
- **5.3.9 Verifique su Comprensión - WLAN Seguras** — Cuestionario de 5 preguntas.
- **5.3.10 Packet Tracer: configurar la seguridad inalámbrica básica** — Configurar WPA2 Personal en un router inalámbrico. *(Instrucciones incluidas en el archivo del tema.)*
- **5.3.11 Packet Tracer: solución de problemas de una conexión inalámbrica** — Actividad tutelada (PTTA).

### 5.4 Resumen de Dispositivos de comunicación de Red

- **5.4.1 ¿Qué Aprendí en este Módulo?** — Resumen de las tres secciones anteriores.
- **5.4.2 Evaluación de Comunicación de Red Inalámbrica** — **Examen del módulo: no se incluye en el repo** (lo realiza el estudiante directamente en NetAcad).

## Conceptos clave

| Término técnico | Definición breve | Por qué es importante para la certificación |
| --- | --- | --- |
| **WLAN / 802.11** | LAN que usa radiofrecuencia en lugar de cables; estándar IEEE 802.11. | Base de todo el módulo; difiere de Ethernet 802.3 en medio, acceso al medio y formato de trama. |
| **CSMA/CA** | Acceso múltiple con detección de portadora y **evitación** de colisiones (RTS/CTS/ACK). | En Wi-Fi no se pueden detectar colisiones (half-duplex), por eso se evitan en lugar de detectarse. |
| **AP / LWAP / WLC** | Punto de acceso autónomo, AP ligero y controladora que centraliza la administración. | Distingue redes pequeñas (AP autónomo) de empresariales (WLC). |
| **SSID** | Nombre de la red inalámbrica. | Ocultarlo (*cloaking*) no es una medida de seguridad real. |
| **Beacon / Probe** | Tramas de descubrimiento: modo pasivo (beacon) y activo (probe request/response). | Pregunta típica sobre el proceso de asociación (descubrir → autenticar → asociar). |
| **Rogue AP** | AP conectado a la red sin autorización. | Vector de captura de tráfico y de ataques MITM; se mitiga con políticas en la WLC y monitoreo. |
| **Evil twin** | AP falso con el mismo SSID que uno legítimo (ataque MITM). | Ejemplo clásico de MITM inalámbrico en Wi-Fi público. |
| **WEP / WPA / WPA2 / WPA3** | Estándares de clave compartida: RC4 estático → TKIP → AES → SAE. | WEP nunca debe usarse; WPA2 es el mínimo recomendado y WPA3 el estándar recomendado. |
| **TKIP / AES (CCMP)** | Métodos de cifrado de WPA y WPA2, respectivamente. | AES/CCMP es el preferido por ser más fuerte y detectar alteraciones. |
| **RADIUS / 802.1X / EAP** | Servidor AAA, autenticación basada en puertos y marco de autenticación extensible. | Núcleo de WPA2/WPA3 **Enterprise**; el AP necesita la clave compartida con el RADIUS, el cliente no. |
| **SAE / OWE / DPP** | Mejoras de WPA3: autenticación simultánea de iguales, cifrado oportunista y aprovisionamiento por QR. | Explican cómo WPA3 frustra la fuerza bruta de PSK, cifra redes abiertas y reemplaza a WPS. |

## Notas del repositorio

- Las figuras (capturas de routers/WLC) y los archivos de Packet Tracer (`.pka`, `.pksz`) no se pudieron copiar; en cada tema se deja una descripción de la figura.
- Los 3 videos no incluyen transcripción en el material del módulo.
- Los cuestionarios *Verifique su comprensión* marcan con `[x]` las respuestas correctas.
