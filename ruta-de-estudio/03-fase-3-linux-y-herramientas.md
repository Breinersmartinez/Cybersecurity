# 03 - Fase 3: Linux y herramientas de red

**Duración:** 4 a 5 semanas · **Horas:** unas 40 · **Cert relacionada:** Security+ (dominio de operaciones) y base para todo lo demás

Casi todo en seguridad corre en Linux: servidores, contenedores, Kali, los SIEM.
Como dev ya usas la terminal; aquí la usas **como administrador y como analista**.
En esta fase también arrancas el [home lab](07-home-lab-con-docker.md), que te
acompaña el resto de la ruta.

Base teórica: *Module 19: Linux Overview* de `AP_Cybersecurity/` (o *Módulo 8*
en `Cybersecurity Fundamentals/`), [`06-wireshark`](../redes/aplicadas/06-wireshark.md),
[`07-nmap`](../redes/aplicadas/07-nmap.md) y
[`pentest-lab/00-fundamentals/01-setup-kali-ubuntu.md`](../pentest-lab/00-fundamentals/01-setup-kali-ubuntu.md).

## Semana a semana

| Semana | Tema | Práctica |
|---|---|---|
| 1 | Archivos, permisos, usuarios, `sudo`, procesos, `systemd` | OverTheWire Bandit, niveles 0 a 10 |
| 2 | Redes en Linux: `ip`, `ss`, `dig`, `curl`, `tcpdump`, `ufw`/`nftables` | Ejercicios 1 a 4 |
| 3 | Wireshark con tu app | [`06-wireshark`](../redes/aplicadas/06-wireshark.md) completo |
| 4 | nmap contra tu laboratorio | [`07-nmap`](../redes/aplicadas/07-nmap.md) completo y ejercicio 5 |
| 5 | Bash para automatizar y logs del sistema | Ejercicios 6 y 7, Bandit hasta el nivel 20 |

## Ejercicios

1. Crea un usuario `app` sin shell de login y haz que tu `.jar` de Spring Boot corra como un servicio `systemd` con ese usuario. ¿Por qué no como `root`?
2. Configura `ufw` para permitir solo SSH y `8080`. Comprueba desde otra máquina tuya con `nmap` qué ve abierto.
3. Con `tcpdump -i any port 5432 -w pg.pcap` captura el tráfico entre tu app y Postgres sin TLS. Ábrelo en Wireshark y busca la consulta SQL en texto plano. Luego activa `sslmode=require` y repite.
4. Usa `curl -v` para ver el handshake TLS contra tu app con el certificado de [`03-certificados-y-https-en-spring-boot`](../redes/aplicadas/03-certificados-y-https-en-spring-boot.md).
5. Escanea el contenedor de Postgres de tu home lab con `nmap -sV -p 5432`. ¿Qué versión detecta? ¿Qué le dirías a un equipo que expone esto a Internet?
6. Escribe `revisar-puertos.sh`: lista los puertos en escucha y alerta si aparece uno que no está en una lista permitida.
7. Mira los intentos de login por SSH en `journalctl -u ssh` (o `/var/log/auth.log`). Con `grep`, `awk` y `sort | uniq -c` saca el top de IP que fallaron.

## Criterio para pasar a la fase 4

- [ ] Llegas al nivel 20 de Bandit.
- [ ] Sabes encontrar qué proceso usa un puerto y cerrarlo.
- [ ] Filtras en Wireshark por IP, puerto y protocolo, y sigues un flujo TCP.
- [ ] Tu home lab arranca con un solo `docker compose up -d`.

## Resumen

Linux, Wireshark y nmap son las herramientas que vas a usar en cualquier puesto
de seguridad. La meta no es memorizar opciones, sino saber qué pregunta responde
cada una: qué está corriendo, qué se está enviando y qué ve un atacante desde fuera.
