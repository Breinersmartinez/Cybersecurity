# 07 - Home lab con Docker

Un laboratorio en tu propio equipo, aislado de tu red, que crece con la ruta. Ya
tienes una parte: [`pentest-lab/01-lab-environment/`](../pentest-lab/01-lab-environment/README.md)
levanta DVWA, Juice Shop y otros objetivos publicados solo en `127.0.0.1`. Esta
nota agrega **lo que falta para practicar redes y defensa con tu stack**.

## Requisitos

- 16 GB de RAM recomendados (8 GB alcanzan sin el stack de logs).
- Docker y Docker Compose.
- Opcional: VirtualBox o VMware con una VM de Kali o Ubuntu para atacar "desde fuera".

## Arquitectura

```text
                 [ tu PC: 127.0.0.1 ]
                          |
                   puerto 8080 publicado
                          |
  red "dmz"     --->  [ nginx (proxy) ]
                          |
  red "app"     --->  [ api Spring Boot ]
                          |
  red "datos"   --->  [ postgres ]        (sin puertos publicados)

  red "atacante" ->  [ kali / herramientas ]  solo ve la red dmz
```

La idea es repetir la segmentación de la fase 2, pero con redes de Docker: el
atacante solo llega al proxy, el proxy solo a la API y la API solo a la base de datos.

## `docker-compose.yml` de partida

Guárdalo como `ruta-de-estudio/home-lab/docker-compose.yml` cuando lo armes.

```yaml
services:
  proxy:
    image: nginx:1.27-alpine
    ports:
      - "127.0.0.1:8080:80"
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
    networks: [dmz, app]

  api:
    build: ./api   # carpeta con el Dockerfile de tu proyecto del laboratorio 15
    environment:
      SPRING_DATASOURCE_URL: jdbc:postgresql://db:5432/lab
      SPRING_DATASOURCE_USERNAME: app_escritura
      SPRING_DATASOURCE_PASSWORD: ${DB_PASSWORD}
    networks: [app, datos]

  db:
    image: postgres:17
    environment:
      POSTGRES_DB: lab
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    networks: [datos]

  atacante:
    image: kalilinux/kali-rolling
    command: sleep infinity
    networks: [dmz]

networks:
  dmz:
  app:
    internal: true
  datos:
    internal: true
```

`internal: true` impide que esas redes salgan a Internet. Pon la contraseña en
un archivo `.env` y agrégalo a `.gitignore`.

## Laboratorios que puedes hacer aquí

| Fase | Laboratorio |
|---|---|
| 3 | Desde `atacante`, `nmap` a la red `dmz`. ¿Ves la base de datos? No deberías. Luego conecta `atacante` a `datos` y repite |
| 3 | `tcpdump` dentro del contenedor `api` para ver el tráfico hacia Postgres |
| 4 | Ataca `/vuln/...` a través del proxy con Burp desde tu PC |
| 4 | Agrega cabeceras de seguridad y rate limiting en `nginx.conf` |
| 5 | Agrega un stack de logs (Loki y Grafana, o Wazuh si tienes RAM) y crea una alerta por fuerza bruta |
| 5 | Escanea las imágenes con `trivy image` y corrige lo crítico |
| 6 | Mueve el lab a una VM en la nube con reglas de firewall equivalentes |

## Buenas prácticas

- Nunca publiques puertos en `0.0.0.0`; usa siempre `127.0.0.1:` delante.
- Apaga el lab cuando no lo uses: `docker compose down`.
- Fija versiones de las imágenes (como `postgres:17`) para que el lab sea reproducible.
- Las imágenes vulnerables (DVWA, Juice Shop) no deben salir de tu equipo.

## Resumen

El home lab es donde se juntan redes, Linux, seguridad web y defensa con tu
propio stack. Empieza pequeño en la fase 3 y agrégale una pieza por fase.
