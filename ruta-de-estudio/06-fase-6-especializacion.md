# 06 - Fase 6: especialización

**Duración:** continua, a partir del mes 11 · **Horas:** las que tengas

Con Security+ y un portafolio de laboratorios ya tienes un perfil
"desarrollador con base fuerte en seguridad". Ahora eliges **un** camino según
el trabajo que te interesaría como plan B. No hagas los tres a la vez.

## Camino A: AppSec / DevSecOps (el más natural para ti)

Te quedas cerca del código: revisión de seguridad, pipelines, nube.

| Qué | Cómo practicar |
|---|---|
| Seguridad en el CI/CD | GitHub Actions con Dependency-Check, Trivy, Semgrep y secret scanning en tus proyectos |
| Nube | Capa gratuita de AWS o GCP: IAM con mínimo privilegio, buckets privados, logs de auditoría |
| Revisión de código | Revisa un proyecto Spring abierto buscando las categorías del OWASP Top 10 |
| Ataque web avanzado | PortSwigger *Practitioner* completo; luego la cert BSCP de PortSwigger |
| Repo | [`seguridad-web/`](../seguridad-web/README.md) y el lab 15 como portafolio |

Certificaciones que suelen pedir: Security+ (ya la tienes), una de nube
(AWS o Azure, nivel asociado) y, si quieres demostrar ataque web, BSCP.

## Camino B: redes e infraestructura

Si en la fase 2 disfrutaste configurando más que programando.

| Qué | Cómo practicar |
|---|---|
| Routing y switching a fondo | Retoma Packet Tracer; luego GNS3 o Containerlab para equipos más reales |
| Automatización | Python o Ansible para configurar equipos; ahí tu perfil de dev es ventaja |
| Seguridad de red | Firewalls de zona (*Module 24* de `AP_Cybersecurity/`), VPN, segmentación |
| Repo | [`redes/`](../redes/fundamentos/README.md) y los `.pkt` de la fase 2 |

Certificación: **CCNA**. Desde el 3 de febrero de 2027 se rinde la versión 2.0
del examen 200-301 (ver [`09-certificaciones.md`](09-certificaciones.md)).

## Camino C: SOC y pentesting

Más alejado del desarrollo, con más competencia por puestos junior.

| Qué | Cómo practicar |
|---|---|
| Blue team (SOC) | TryHackMe *SOC Level 1*, CyberDefenders, análisis de pcaps |
| Red team (pentest) | Rutas 3 y 4 de [`pentest-lab/README.md`](../pentest-lab/README.md), Hack The Box, informes con `pentest-lab/11-reporting/` |
| Active Directory | `pentest-lab/08-active-directory/` en un lab propio |

Certificaciones prácticas de este camino: CompTIA CySA+ (blue team), eJPT o
PNPT (pentest de entrada) y OSCP a largo plazo. Verifica precios y versiones
cuando llegues aquí, porque cambian seguido.

## Cómo decidir

Hazte tres preguntas al terminar la fase 5:

1. ¿Qué disfruté más: arreglar mi API, configurar la red o atacar máquinas?
2. ¿Qué ofertas veo en Colombia y en remoto para mi nivel? Busca en LinkedIn y en portales de empleo "AppSec", "DevSecOps", "analista SOC", "ingeniero de redes" y compara cuántas piden Java o Spring.
3. ¿Qué camino reutiliza más lo que ya sé?

Para la mayoría de desarrolladores, la respuesta a la tercera es el camino A.

## Resumen

La especialización es lo que te diferencia de otros candidatos con Security+.
Elige un camino, constrúyele un portafolio en GitHub y vuelve a revisar la
decisión cada seis meses.
