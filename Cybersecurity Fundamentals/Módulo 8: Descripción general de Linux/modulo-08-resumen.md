# Módulo 8 — Descripción general de Linux

## Objetivo general de aprendizaje

Implementar la seguridad básica de Linux: entender el sistema operativo, usar el shell y los comandos básicos, administrar servicios y archivos de registro, interpretar permisos y sistemas de archivos, reconocer la GUI, y detectar malware y rootkits en un host Linux.

## Mapa de temas cubiertos

### 8.0 Introducción
- **8.0.1 ¿Por qué debo cursar este módulo?** — Linux es de código abierto, ligero y muy usado en ciberseguridad.
- **8.0.2 ¿Qué aprenderé en este módulo?** — Objetivos por tema.

### 8.1 Nociones básicas de Linux
- **8.1.1 ¿Qué es Linux?** — Creado en 1991; distribuciones (Debian, Red Hat, Ubuntu, CentOS, SUSE).
- **8.1.2 El valor de Linux** — Código abierto, CLI potente, control de root, control de la red.
- **8.1.3 Linux en el SOC** — Security Onion/Sguil y herramientas típicas de un SOC.
- **8.1.4 Herramientas de Linux** — Pruebas de penetración y Kali Linux.

### 8.2 Trabajando en el shell de Linux
- **8.2.1 El shell de Linux** — Emuladores de terminal (CLI frente a GUI).
- **8.2.2 Comandos básicos** — `man`, ruta, `ps`, `sudo`, `grep`, `chmod`, `apt-get`, etc.
- **8.2.3 Comandos de archivos y directorios** — `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm`, `cat`.
- **8.2.4 Trabajando con archivos de texto** — Editores de línea de comandos (nano) para trabajo remoto.
- **8.2.5 La importancia de los archivos de texto** — Todo es un archivo; archivos de configuración; `/etc/hosts`.
- **8.2.6 Lab — Archivos de texto en la CLI** — ⏳ **Pendiente**.
- **8.2.7 Lab — Familiarizar el uso de shell** — ⏳ **Pendiente**.

### 8.3 Servidores y clientes de Linux
- **8.3.1 Comunicaciones cliente-servidor** — Servidores ofrecen servicios por red.
- **8.3.2 Servidores, servicios y sus puertos** — Tabla de puertos conocidos (22 SSH, 53 DNS, 80 HTTP, 443 HTTPS…).
- **8.3.3 Clientes** — Navegadores y clientes FTP.
- **8.3.4 Vídeo de laboratorio: escáner de puertos** — ✅ Visto; transcripción guardada.
- **8.3.5 Lab — Escáner de puertos (Nmap)** — ⏳ **Pendiente**.
- **8.3.6 Lab — Servidores Linux** — ⏳ **Pendiente**.

### 8.4 Administración básica del servidor
- **8.4.1 Archivos de configuración de servicios** — Opciones habituales; reinicio tras cambios.
- **8.4.2 Fortalecimiento de dispositivos** — Lista de buenas prácticas (SSH sin root, servicios innecesarios, contraseñas).
- **8.4.3 Monitoreo de los registros de servicio** — `/var/log/messages`, `auth.log`, `secure`, `dmesg`, `cron`, etc.
- **8.4.4 Lab — Ubicar los archivos de registro** — ⏳ **Pendiente**.

### 8.5 El sistema de archivos Linux
- **8.5.1 Tipos de sistemas de archivos** — ext2/3/4, NFS, HFS+, APFS; montaje y punto de montaje.
- **8.5.2 Roles y permisos de archivo** — `ls -l`, notación octal, root puede anular permisos.
- **8.5.3 Enlaces rígidos y simbólicos** — `ln` y `ln -s`.
- **8.5.4 Lab — Sistema de archivos y permisos** — ⏳ **Pendiente**.

### 8.6 Trabajando con la GUI de Linux
- **8.6.1 Sistema X Window** — Servidor gráfico; gestores GNOME/KDE.
- **8.6.2 La GUI de Linux** — Componentes de Ubuntu (GNOME 3).

### 8.7 Trabajando en un host Linux
- **8.7.1 Instalación y ejecución de aplicaciones** — Administradores de paquetes (apt, pacman, dpkg).
- **8.7.2 Mantener el sistema actualizado** — Comparación de comandos pacman y apt.
- **8.7.3 Procesos y bifurcaciones** — `fork`; `ps`, `top`, `kill`.
- **8.7.4 Malware en un host Linux** — Vulnerabilidades en servicios; sondeo de puertos.
- **8.7.5 Comprobación de rootkit** — Detección y eliminación; `chkrootkit`.
- **8.7.6 Comandos piping** — Tuberías `|` para combinar comandos.
- **8.7.7 Vídeo — Aplicaciones, rootkits y piping** — ✅ Visto; transcripción guardada.
- **8.7.8 Lab — Seguridad en Windows y Linux** — ⏳ **Pendiente** (incluye UFW).

### 8.8 Resumen básico de Linux
- **8.8.1 ¿Qué aprendí en este módulo?** — Resumen por temas.
- **8.8.2 Prueba básica de Linux** — ✋ **Para el estudiante** (prueba del módulo).

## Conceptos clave

| Término | Definición breve |
| --- | --- |
| **Distribución** | Paquete del kernel de Linux con herramientas y software (Ubuntu, Debian…). |
| **SOC** | Centro de operaciones de seguridad; prefiere Linux por flexibilidad. |
| **Ruta (PATH)** | Lista de directorios donde el shell busca comandos. |
| **Puerto conocido** | Puerto predeterminado de un servicio (22 SSH, 80 HTTP…). |
| **Daemon** | Proceso en segundo plano sin interacción del usuario. |
| **Montaje / punto de montaje** | Asignar una partición a un directorio. |
| **Permisos rwx / octal** | Lectura, escritura y ejecución para usuario, grupo y otros (p. ej., 755, 644). |
| **Enlace rígido / simbólico** | Mismo inodo vs. ruta al original. |
| **Fork** | Creación de procesos hijos por bifurcación. |
| **Rootkit** | Malware que da privilegios y oculta la intrusión; difícil de detectar. |

## Comandos relevantes

```bash
man ls                       # documentación de un comando
sudo apt-get update          # actualiza la lista de paquetes
sudo apt-get upgrade         # actualiza los paquetes instalados
sudo pacman -Syu             # Arch: actualiza todo
ls -l                        # muestra permisos, propietario, tamaño
chmod 644 archivo.txt        # cambia permisos en octal
ln -s origen enlace          # enlace simbólico
ps aux | grep sshd           # tubería para filtrar procesos
sudo chkrootkit              # busca rootkits conocidos
nmap -sV localhost           # versiones de servicios en puertos abiertos
```

## Puntos clave para el examen

- ⚠️ **Root** puede anular permisos de archivo; por eso sus credenciales deben protegerse.
- ⚠️ **Puertos**: 22 SSH (cifrado), 23 Telnet (no cifrado), 80 HTTP, 443 HTTPS, 53 DNS.
- ⚠️ **Permisos** se leen en orden usuario, grupo, otros; `rwx` = 7.
- ⚠️ **Enlace simbólico** se rompe si se elimina el original; el rígido no.
- ⚠️ **Rootkit**: se detecta con arranque desde medios confiables y comparación de firmas; a menudo hay que reinstalar.
- ⚠️ **`ifconfig`** está en desuso: usar `ip address`.

## Notas del repositorio

- Labs pendientes: 8.2.6, 8.2.7, 8.3.5, 8.3.6, 8.4.4, 8.5.4, 8.7.8.
- Prueba 8.8.2: la responde el estudiante.
- Transcripciones guardadas: 8.3.4 (escáner de puertos) y 8.7.7 (aplicaciones, rootkits y piping).
