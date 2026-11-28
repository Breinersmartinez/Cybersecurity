# Ruta de estudio: redes y ciberseguridad para un desarrollador

Ruta de 10 a 12 meses para alguien que estudia ingeniería de sistemas y trabaja
sobre todo con **Java, Spring Boot y Postgres**. La meta no es dejar el
desarrollo, sino tener una base sólida de redes y seguridad que sirva como
**plan B laboral** (AppSec, DevSecOps, analista SOC junior, soporte de redes) y
que de paso te haga mejor backend.

Esta carpeta **no repite teoría**: cada fase enlaza a las notas que ya tienes en
[`redes/fundamentos/`](../redes/fundamentos/README.md),
[`redes/aplicadas/`](../redes/aplicadas/README.md),
[`seguridad-web/`](../seguridad-web/README.md),
[`pentest-lab/`](../pentest-lab/README.md) y a los cursos de Cisco en
`AP_Cybersecurity/` y `Cybersecurity Fundamentals/`. Aquí está el **orden**, los
**ejercicios**, los **laboratorios** y las **certificaciones**.

## Supuestos de tiempo

- **8 a 10 horas por semana** (por ejemplo, 1 hora entre semana y 3 a 4 el fin de semana).
- Semestres con parciales: cuenta con 2 o 3 semanas "muertas" por semestre. Las duraciones ya las incluyen.
- Si tienes más tiempo en vacaciones, adelanta la fase en curso, no saltes a la siguiente.

## Contenido

| Documento | De qué va | Duración |
|---|---|---|
| [`01-fase-1-fundamentos-de-redes.md`](01-fase-1-fundamentos-de-redes.md) | Repasar y practicar tus notas de fundamentos y subredes | 5 a 6 semanas |
| [`02-fase-2-redes-con-packet-tracer.md`](02-fase-2-redes-con-packet-tracer.md) | VLAN, routing, ACL y NAT con Packet Tracer (nivel CCNA básico) | 6 a 8 semanas |
| [`03-fase-3-linux-y-herramientas.md`](03-fase-3-linux-y-herramientas.md) | Linux, Bash, Wireshark y nmap en tu propio entorno | 4 a 5 semanas |
| [`04-fase-4-seguridad-web-para-devs.md`](04-fase-4-seguridad-web-para-devs.md) | OWASP Top 10:2025 en Spring Boot y PortSwigger Academy | 8 a 10 semanas |
| [`05-fase-5-defensa-y-security-plus.md`](05-fase-5-defensa-y-security-plus.md) | Seguridad defensiva, logs, SOC básico y preparación de Security+ | 8 a 10 semanas |
| [`06-fase-6-especializacion.md`](06-fase-6-especializacion.md) | Elegir camino: AppSec/DevSecOps, redes o pentesting | continuo |
| [`07-home-lab-con-docker.md`](07-home-lab-con-docker.md) | Laboratorio en casa con Docker: red segmentada, app Spring, logs | se arma en la fase 3 |
| [`08-plataformas-de-practica.md`](08-plataformas-de-practica.md) | TryHackMe, PortSwigger, Packet Tracer, OverTheWire y más | referencia |
| [`09-certificaciones.md`](09-certificaciones.md) | Security+, Network+, CCNA, ISC2 CC: versiones, costos y en qué orden | referencia |
| [`10-seguimiento-semanal.md`](10-seguimiento-semanal.md) | Plantilla semanal, checklist de hitos y cómo documentar en GitHub | referencia |
| [`11-plan-ccna-3-meses.md`](11-plan-ccna-3-meses.md) | Plan intensivo de 13 semanas para la CCNA, 4 labs en GitHub y búsqueda de empleo en soporte/NOC | 3 meses (dic 2026 - feb 2027) |

## Mapa general

```text
Mes:   1    2    3    4    5    6    7    8    9    10   11   12
       [F1 redes ][F2 Packet Tracer ][F3 Linux]
                                     [home lab ...........................]
                                               [F4 seguridad web    ]
                                                                [F5 defensa + Sec+ ]
                                                                         examen Sec+ ^
                                                                      [F6 especialización ->
```

## Orden recomendado

1. **F1 → F3** te dan la base de redes y de sistemas. Sin esto, la seguridad son recetas.
2. **F4** es tu ventaja: eres desarrollador. Aquí aprendes más rápido que alguien que viene de soporte.
3. **F5** cierra los huecos (defensa, gestión de riesgo, logs) y termina con **Security+**.
4. **F6** depende de qué trabajo quieras como plan B. Ver [`09-certificaciones.md`](09-certificaciones.md).

> **Plan actual (dic 2026 - feb 2027):** se adelanta el camino de redes con el
> [plan de 3 meses para la CCNA](11-plan-ccna-3-meses.md). Absorbe la fase 2,
> usa Wireshark y nmap de la fase 3 y pausa las fases 4 y 5 hasta el examen.

## Idea general en una frase

> Aprende redes lo suficiente para entender por dónde viaja un ataque, y
> seguridad web lo suficiente para que tu propio código no sea el problema; la
> certificación es la prueba para el reclutador, los laboratorios son la prueba
> para ti.

## Reglas del laboratorio

> Todo lo que escanees, captures o ataques debe ser tuyo, un laboratorio creado
> para eso (TryHackMe, PortSwigger, Hack The Box) o algo con autorización por
> escrito. En Colombia el acceso abusivo a un sistema informático es delito
> (Ley 1273 de 2009). Lee [`pentest-lab/00-fundamentals/00-scope-and-authorization.md`](../pentest-lab/00-fundamentals/00-scope-and-authorization.md)
> antes de la fase 3.
