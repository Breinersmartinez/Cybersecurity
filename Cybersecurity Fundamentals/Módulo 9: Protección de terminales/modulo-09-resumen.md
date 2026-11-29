# Módulo 9: Protección de terminales - Resumen

**Objetivo:** evaluar la protección de terminales y los impactos del malware.

| Sección | Contenido principal |
| --- | --- |
| 9.0 Introducción | Qué es un terminal y por qué protegerlos |
| 9.1 Defensa de sistemas y dispositivos | Línea de base, antimalware, parches, cifrado, integridad de arranque, Apple, amenazas y protección física |
| 9.2 Protección antimalware | Amenazas de terminales, protección basada en host y en red (AMP, ESA, WSA, NAC) |
| 9.3 Prevención de intrusiones basada en host | Firewalls basados en host (Windows, iptables, nftables, TCP Wrappers), HIDS (firmas, anomalías, OSSEC) |
| 9.4 Seguridad de las aplicaciones | Superficie de ataque, listas negras/blancas, sandboxing (Cuckoo, VirusTotal, ANY.RUN) |
| 9.5 Resumen | Repaso; el cuestionario del módulo lo realiza el usuario |

## Puntos clave
- Un **terminal** es cualquier host que se comunica en la red, incluidos dispositivos IoT.
- La **gestión de parches** es proactiva; la **línea de base** guía la configuración segura.
- **BitLocker** usa **TPM** para FDE; **BitLocker To Go** cifra unidades extraíbles.
- **Arranque seguro** y **arranque medido** verifican la integridad del arranque.
- Las **firmas** detectan malware conocido; las **anomalías** detectan lo que las firmas no ven.
- **Superficie de ataque** = suma de vulnerabilidades accesibles por un atacante.

## Pendientes
- Laboratorios: 9.1.14 (Lynis), 9.1.16 (John the Ripper), 9.3.6, 9.4.5.
- Vídeos con transcripción: 9.1.13, 9.1.15, 9.4.4.
- Usuario: 9.5.2 (prueba del módulo).
