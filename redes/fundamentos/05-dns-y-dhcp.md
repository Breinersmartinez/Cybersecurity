# 05 - DNS y DHCP

Son dos servicios que usas todos los días sin darte cuenta: uno traduce nombres
y el otro te da una IP al conectarte.

## DNS (Domain Name System)

El **DNS** traduce nombres fáciles de recordar, como `google.com`, a direcciones
IP, como `142.250.78.14`. Funciona como la **agenda de contactos** de tu
celular: buscas un nombre y obtienes el número.

- Usa el **puerto 53**, normalmente por UDP.

### ¿Cómo funciona una consulta DNS?

1. Escribes `www.ejemplo.com` en el navegador.
2. Tu equipo revisa su **caché**. Si ya conoce la IP, la usa.
3. Si no, pregunta al **resolver DNS** (el de tu router, tu ISP o uno público como `1.1.1.1` u `8.8.8.8`).
4. El resolver pregunta en cadena:
   - al **servidor raíz** (`.`): "¿quién maneja `.com`?"
   - al **servidor TLD** (`.com`): "¿quién maneja `ejemplo.com`?"
   - al **servidor autoritativo** de `ejemplo.com`: "¿cuál es la IP de `www`?"
5. La respuesta vuelve a tu equipo y se guarda en caché durante un tiempo (TTL).

### Registros DNS más comunes

| Registro | Qué indica |
|---|---|
| **A** | Nombre → dirección IPv4 |
| **AAAA** | Nombre → dirección IPv6 |
| **CNAME** | Un nombre es alias de otro |
| **MX** | Servidor de correo del dominio |
| **NS** | Servidores DNS autoritativos del dominio |
| **TXT** | Texto libre (verificaciones, SPF, DKIM) |
| **PTR** | IP → nombre (DNS inverso) |

## DHCP (Dynamic Host Configuration Protocol)

El **DHCP** le asigna automáticamente a cada equipo que se conecta:

- una **dirección IP**,
- la **máscara de subred**,
- la **puerta de enlace** (gateway),
- los **servidores DNS**.

Sin DHCP tendrías que configurar todo eso a mano en cada dispositivo. En casa,
el servidor DHCP suele ser el propio router.

- Usa los **puertos UDP 67** (servidor) y **68** (cliente).

### El proceso DORA

```text
Cliente                               Servidor DHCP
   | --- Discover (broadcast) ------->  |  "¿Hay algún servidor DHCP?"
   | <-- Offer -----------------------  |  "Te ofrezco 192.168.1.25"
   | --- Request -------------------->  |  "La quiero"
   | <-- Acknowledge -----------------  |  "Es tuya por 24 horas"
```

La IP se "presta" durante un tiempo (*lease*) y se renueva automáticamente.

## Relación con ciberseguridad

- **DNS spoofing / envenenamiento de caché:** el atacante hace que un nombre apunte a una IP falsa para llevarte a un sitio malicioso.
- **DNS tunneling:** se esconden datos dentro de consultas DNS para sacar información o controlar malware.
- **Rogue DHCP:** un servidor DHCP falso entrega su propia IP como gateway o DNS y así intercepta el tráfico.
- **DHCP starvation:** se piden todas las IP disponibles para que nadie más pueda conectarse.
- Defensas: DNSSEC, DNS sobre HTTPS/TLS, y **DHCP snooping** en los switches.

## Para practicar

```bash
# Consultas DNS
nslookup google.com
dig google.com A
dig google.com MX
dig -x 8.8.8.8          # DNS inverso

# Ver los DNS que tu equipo está usando
resolvectl status       # Linux con systemd
ipconfig /all           # Windows

# Ver datos de tu concesión DHCP (Windows)
ipconfig /all
```

## Resumen

- El DNS traduce nombres a IP, como una agenda telefónica.
- El DHCP entrega IP, máscara, gateway y DNS de forma automática (proceso DORA).
- Ambos son objetivos frecuentes de ataques, porque controlarlos permite redirigir el tráfico.
