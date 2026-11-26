# 09 - Certificaciones: cuáles, cuándo y en qué orden

Datos revisados el **26 de noviembre de 2026**. Precios en dólares (USD), precio
de lista sin impuestos. Las certificaciones cambian de versión cada 3 años más o
menos: **confirma siempre en la web oficial antes de pagar**. Al final están las
fuentes; donde un dato viene solo de una fuente no oficial, lo indico.

## Comparación rápida

| | **CompTIA Security+** | **CompTIA Network+** | **Cisco CCNA** | **ISC2 CC** |
|---|---|---|---|---|
| Versión vigente | **SY0-801** (V8), lanzada el 17 nov 2026. SY0-701 sigue hasta el 11 jun 2027 en inglés y el 13 ago 2027 en español | **N10-009**, desde jun 2024. Se espera su retiro en 2027, sin fecha publicada | **200-301 v1.1** hasta el 2 feb 2027; **v2.0** desde el 3 feb 2027 (mismo código) | Temario nuevo desde el 1 sep 2026 |
| Precio | **439 USD** | **399 USD** | **300 USD** | **199 USD** + 50 USD al año de mantenimiento |
| Formato | Hasta 90 preguntas (opción múltiple y prácticas), 90 min | Hasta 90 preguntas (opción múltiple y prácticas), 90 min | 120 min; Cisco no publica el número de preguntas | 100 a 125 preguntas adaptativas, 2 h |
| Para aprobar | 750 / 900 | 720 / 900 | Cisco no lo publica | 700 / 1000 |
| Idioma | V8 solo en inglés al lanzamiento; V7 también en español | Inglés, español y otros | Inglés y japonés | Inglés, español y otros |
| Vigencia | 3 años; renovar con 50 CEU | 3 años | 3 años; renovar con examen o 30 créditos CE | 3 años; 45 CPE más la cuota anual |
| Reintento | Sin reintento gratis; se compra otro voucher | Igual que Security+ | Esperar 5 días; se paga de nuevo | Se paga de nuevo |
| Qué demuestra | Base amplia de seguridad: amenazas, arquitectura, operaciones y gestión | Base de redes neutral de fabricante | Configurar y diagnosticar redes (mucho Cisco IOS) | Conceptos de entrada en seguridad |
| Peso en ofertas | Muy alto; es la más pedida en ofertas junior de seguridad | Medio; útil para soporte y redes | Alto en redes e infraestructura | Bajo; sirve como primer paso |

## Lo que cambia en las versiones nuevas

- **Security+ SY0-801:** mismos 5 dominios con pesos distintos (más peso a conceptos generales y amenazas, menos a gestión del programa) y un objetivo nuevo sobre riesgos de la IA. Al principio hay pocos libros y simulacros para V8.
- **CCNA v2.0:** pasa de 6 a 5 dominios y suma un dominio de IA y operaciones de red (10%). Estos detalles vienen de sitios de preparación que citan el blog de Cisco; la página oficial que revisé solo nombra la v1.1.
- **ISC2 CC:** el programa que la regalaba (*One Million Certified in Cybersecurity*) cerró inscripciones el 20 de mayo de 2026. Quien ya tenga un código gratis debe presentar el examen antes del 31 de diciembre de 2026.

## Recomendación para tu caso (desarrollador primero)

```text
Mes 10-11   Security+ SY0-801        <- la única que te recomiendo sí o sí
Mes 12+     según el camino de la fase 6:
              A. AppSec/DevSecOps -> una de nube (AWS/Azure asociado) y luego BSCP
              B. Redes            -> CCNA 200-301 v2.0
              C. SOC/pentest      -> CySA+ o eJPT
```

Por qué este orden:

1. **Security+ primero.** Es la que más aparece en ofertas de seguridad junior y cubre lo que un dev no ve en su día a día (riesgo, incidentes, IAM). Con las fases 1 a 5 ya tienes la preparación. Como llegarás al examen después de junio de 2027, presentarás SY0-801.
2. **Network+ no es necesaria.** Las fases 1 a 3 cubren su temario y Security+ repite buena parte. Pagar 399 USD por ella solo tiene sentido si una oferta concreta la pide, o si quieres un certificado temprano para trabajar en soporte mientras estudias.
3. **CCNA solo si eliges redes.** Es más difícil y práctica que Network+, cuesta menos (300 USD) y pesa más en empleos de infraestructura. Si la presentas, será la v2.0.
4. **ISC2 CC ya no compensa.** Dejó de ser gratis y la cuota anual se suma. Con lo que cuesta y lo que mantienes, mejor ahorra para Security+.

## Cómo pagar menos

- **Pregunta en tu universidad.** Si tu facultad es parte de Cisco Networking Academy, los cursos de CCNA suelen dar acceso a descuentos en el voucher. Verifícalo con el instructor.
- **Descuentos académicos de CompTIA.** CompTIA tiene una tienda para estudiantes con precios menores; revisa si aplica en Colombia con tu correo institucional.
- **Desconfía de los vouchers muy baratos** en sitios no autorizados: pueden ser falsos o revendidos y CompTIA los anula.
- **No compres el paquete con reintento** hasta saber si lo necesitas; si sacas 85% en simulacros, rara vez hace falta.
- El pago es en dólares con tarjeta internacional; calcula el valor en pesos con la tasa del día e incluye el recargo del banco.

## Resumen

Una sola certificación bien elegida y un repo con laboratorios valen más que tres
certificados sin práctica. Para ti, esa certificación es **Security+ SY0-801**;
la segunda la decide el camino que elijas en la fase 6.

## Fuentes

- Cisco, página oficial de CCNA (precio, duración, vigencia, reintentos): <https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html>
- Fechas y dominios de CCNA v2.0 (fuente secundaria): <https://certiguard.io/certifications/cisco-ccna/> y <https://smenode-labs.com/blog/ccna-exam-cost-2026/>
- Security+ V8, fechas, formato y dominios (fuente secundaria): <https://cyberexperts.com/2026-11-17-security-plus-v8-sy0-801-which-version/>
- Precio, reintento y renovación de Security+ (partner de CompTIA): <https://totalsem.com/comptia-security-plus-exam-cost/>
- Aumento de precios de CompTIA en 2026 (partner de CompTIA): <https://crucialexams.com/posts/blog/comptia-voucher-price-increase-2026>
- Network+ N10-009, precio y formato (partner de CompTIA): <https://totalsem.com/comptia-network-plus-exam-cost/>
- Network+ N10-009, dominios y retiro estimado (fuente secundaria): <https://cyberexperts.com/network-plus-exam/>
- ISC2 CC, fin del programa gratuito, precio y cuota anual (fuentes secundarias): <https://cursosdeciberseguridad.com/en/isc2-cc-still-free/> y <https://cyberexperts.com/isc2-cc-exam/>
- Página de CompTIA sobre el costo de Security+: <https://www.comptia.org/en-us/blog/how-much-does-the-comptia-security-certification-cost/>
