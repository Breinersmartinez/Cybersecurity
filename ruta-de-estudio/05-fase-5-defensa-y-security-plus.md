# 05 - Fase 5: seguridad defensiva y Security+

**Duración:** 8 a 10 semanas (6 de estudio + 2 a 4 de repaso y simulacros) · **Horas:** unas 80 · **Cert:** CompTIA Security+ SY0-801

Hasta aquí sabes de redes y de ataques web. Security+ pide además lo que ve el
**lado defensivo y de gestión**: riesgo, cumplimiento, respuesta a incidentes,
identidad, nube y criptografía. Gran parte ya la viste en el curso de Cisco de
`AP_Cybersecurity/`; esta fase lo ordena según el examen.

> Si empiezas la ruta en diciembre de 2026, llegarás a esta fase hacia
> septiembre u octubre de 2027. Para entonces SY0-701 ya estará retirado en
> inglés (11 de junio de 2027), así que **estudia directamente para SY0-801**.
> Detalles en [`09-certificaciones.md`](09-certificaciones.md).

## Dominios de SY0-801 y dónde los tienes

| Dominio (peso aprox.) | Ya lo tienes en | Qué te falta practicar |
|---|---|---|
| 1. Conceptos generales de seguridad (16%) | `AP_Cybersecurity/` Module 5, Module 6, Module 17; [`05-a04-fallos-criptograficos`](../seguridad-web/05-a04-fallos-criptograficos.md) | Controles por tipo y categoría, PKI, zero trust |
| 2. Amenazas, vulnerabilidades y ataques (24%) | [`seguridad-web/`](../seguridad-web/README.md) completo; Module 2, Module 10, Module 21 | Ingeniería social, malware, ataques a redes inalámbricas, riesgos de IA |
| 3. Arquitectura de seguridad (19%) | Fase 2 (VLAN, ACL, NAT); Module 22, Module 25 | Nube, contenedores, resiliencia, backups |
| 4. Operaciones de seguridad (27%) | Fase 3; Module 14, Module 15, Module 16, Module 3 | SIEM, respuesta a incidentes, gestión de vulnerabilidades, IAM |
| 5. Gestión y supervisión del programa (14%) | Module 4, Module 8 | Riesgo, políticas, auditoría, terceros, privacidad |

Los pesos son los publicados para V8 por fuentes secundarias; confírmalos en los
objetivos oficiales del examen en <https://www.comptia.org> antes de estudiar.

## Semana a semana

| Semana | Tema | Laboratorio |
|---|---|---|
| 1 | Descarga los objetivos oficiales SY0-801 y marca lo que ya sabes | TryHackMe *Pre Security* (repaso rápido) |
| 2 | Dominio 1: controles, CIA, AAA, criptografía y PKI | Crea una CA propia con `openssl` y firma un certificado para tu app |
| 3 | Dominio 2: amenazas y ataques | TryHackMe salas gratuitas de *phishing* y *malware* |
| 4 | Dominio 3: arquitectura, nube y contenedores | Escanea tus imágenes Docker con Trivy |
| 5 | Dominio 4: SIEM, logs, respuesta a incidentes | Home lab: Wazuh o el stack de logs de [`07-home-lab-con-docker`](07-home-lab-con-docker.md) |
| 6 | Dominio 5: riesgo, gobierno, cumplimiento | Escribe una política de contraseñas y una matriz de riesgo de tu propia API |
| 7 | Simulacro 1 y repaso de los dominios débiles | Preguntas basadas en desempeño (PBQ) |
| 8 | Simulacro 2 | Repaso de acrónimos (los objetivos traen la lista) |
| 9-10 | Margen por parciales y examen | Agenda el examen cuando saques 85% o más en dos simulacros seguidos |

## Ejercicios de defensa con tu stack

1. **Incidente simulado:** lanza 200 intentos de login fallidos contra tu API (reto 12 del lab). Encuéntralos en los logs, escribe una alerta y un informe de incidente de una página: qué pasó, cómo lo viste, qué cambiaste.
2. **Gestión de vulnerabilidades:** corre Trivy sobre la imagen de tu app y Dependency-Check sobre el `pom.xml`. Prioriza por CVSS y por si la librería está realmente expuesta.
3. **IAM en Postgres:** crea roles con mínimo privilegio (`app_lectura`, `app_escritura`, sin `SUPERUSER`) y prueba que la app funciona con ellos.
4. **Backups:** programa un `pg_dump` cifrado y restáuralo en otro contenedor. Un backup que no restauraste no existe.

## Recursos de estudio

- Objetivos oficiales del examen (gratis, en la web de CompTIA). Son tu checklist.
- Los cursos de Cisco que ya hiciste: repásalos por dominio, no en orden.
- Un banco de preguntas de práctica. Elige uno que diga explícitamente **SY0-801**; en los primeros meses de una versión nueva hay pocos.
- Ruta *SOC Level 1* de TryHackMe para la parte práctica de operaciones (requiere suscripción para la mayoría de salas).

## Criterio para cerrar la fase

- [ ] 85% o más en dos simulacros seguidos.
- [ ] Informe del incidente simulado escrito y en tu repo.
- [ ] Examen agendado o aprobado.

## Resumen

Security+ es amplia y poco profunda: la ventaja que te da la ruta es que la
mitad del temario ya la practicaste con tus manos. Lo que suele hacer perder el
examen es la parte de gestión y los acrónimos, así que dales tiempo.
