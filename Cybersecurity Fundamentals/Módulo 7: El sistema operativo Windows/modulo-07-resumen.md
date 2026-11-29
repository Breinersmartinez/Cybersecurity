# Módulo 7 — El sistema operativo Windows

## Objetivo general de aprendizaje

Utilizar las herramientas administrativas de Windows: comprender su historia y arquitectura (HAL, modo kernel y modo usuario, sistema de archivos NTFS, arranque y Registro), configurar y monitorear el sistema (usuarios, CLI/PowerShell, WMI, `net`, Administrador de tareas, Monitor de recursos, redes y recursos compartidos) y aplicar las herramientas de seguridad de Windows (netstat, Visor de eventos, actualizaciones, directiva de seguridad local, Windows Defender y firewall).

## Mapa de temas cubiertos

### 7.0 Introducción
- **7.0.1 ¿Por qué debería tomar este módulo?** — Evolución de Windows desde 1985 hasta Windows 10 y Windows Server 2019.
- **7.0.2 ¿Qué aprenderé en este módulo?** — Objetivos y temas del módulo.

### 7.1 Historia de Windows
- **7.1.1 Sistema operativo de disco** — DOS y MS-DOS como sistema de archivos y CLI.
- **7.1.2 Versiones de Windows** — Cronología de versiones (figuras).
- **7.1.3 GUI de Windows** — Escritorio, barra de tareas y menús contextuales.
- **7.1.4 Vulnerabilidades del sistema operativo** — Recomendaciones de protección.

### 7.2 Arquitectura y operaciones de Windows
- **7.2.1 Capa de abstracción de hardware** — HAL entre hardware y kernel.
- **7.2.2 Modo de usuario y modo de kernel** — Aislamiento de procesos frente a acceso ilimitado al hardware.
- **7.2.3 Sistema de archivos de Windows** — exFAT/FAT32, HFS+, EXT y NTFS; MFT, sector de arranque, MACE y borrado seguro.
- **7.2.4 Flujo de datos alternativo (ADS)** — Ocultamiento en `archivo:stream`; detección con `dir /r`.
- **7.2.5 Proceso de arranque de Windows** — BIOS/UEFI, POST, MBR/ESP, Bootmgr, BCD, Winload, Ntoskrnl, SMSS.
- **7.2.6 Inicio de Windows** — Claves de inicio en HKLM/HKCU; Msconfig.
- **7.2.7 Apagado de Windows** — Cierre ordenado, apagar/reiniciar/hibernar.
- **7.2.8 Procesos, subprocesos y servicios** — Espacios de direcciones y servicios en segundo plano.
- **7.2.9 Asignación de memoria y controladores** — Direcciones virtuales (4 GB / 8 TB), RAMMap.
- **7.2.10 El Registro de Windows** — Subárboles, claves, valores y riesgos.
- **7.2.11 Lab — Explorar procesos, subprocesos, controles y el registro** — ⏳ **Pendiente** (laboratorio).
- **7.2.12 Verifique su comprensión — Colmenas del registro** — 5 preguntas (respondidas en el curso).

### 7.3 Configuración y monitoreo de Windows
- **7.3.1 Ejecutar como administrador** — Explorador de archivos y símbolo del sistema elevado.
- **7.3.2 Usuarios y dominios locales** — Cuentas admin/invitado deshabilitadas, grupos, `lusrmgr.msc`, controladores de dominio.
- **7.3.3 CLI y PowerShell** — Reglas de la CLI, cmdlets, scripts `.ps1` y ayuda de PowerShell.
- **7.3.4 Instrumentación de la administración (WMI)** — Control WMI y riesgos de uso por atacantes.
- **7.3.5 El comando net** — `net help`, `net use`, `net share`, `net session`, etc.
- **7.3.6 Administrador de tareas y Monitor de recursos** — Fichas y uso para investigar problemas.
- **7.3.7 Redes** — Centro de redes y recursos compartidos, TCP/IPv4, `nslookup`, `netstat`.
- **7.3.8 Accediendo a recursos de red** — SMB, UNC, recursos administrativos (`C$`, `admin$`) y RDP.
- **7.3.9 Windows Server** — Roles y servicios de servidor.
- **7.3.10 Lab — Crear cuentas de usuario** — ⏳ **Pendiente**.
- **7.3.11 Lab — Utilizando el PowerShell de Windows** — ⏳ **Pendiente**.
- **7.3.12 Lab — Administrador de tareas de Windows** — ⏳ **Pendiente**.
- **7.3.13 Lab — Monitorear y administrar recursos del sistema** — ⏳ **Pendiente**.

### 7.4 Seguridad de Windows
- **7.4.1 El comando netstat** — `netstat -abno` para vincular conexiones con procesos (PID).
- **7.4.2 Visor de eventos** — Registros de Windows y de aplicaciones/servicios; niveles; vista *Eventos administrativos*.
- **7.4.3 Administración de actualizaciones de Windows** — Parches, paquetes de servicio y día cero.
- **7.4.4 Política de seguridad local** — Directivas de contraseña, bloqueo de cuenta y exportación.
- **7.4.5 Windows Defender** — Tipos de protección antimalware y uso de análisis y actualizaciones.
- **7.4.6 Firewall de Windows Defender** — Políticas restrictiva y permisiva; configuración avanzada.
- **7.4.7 Comprobar su comprensión — Identificar la herramienta** — 8 preguntas (respondidas en el curso, 8/8).

### 7.5 Resumen del Sistema Operativo Windows
- **7.5.1 ¿Qué aprendí en este módulo?** — Resumen por temas (historia, arquitectura, configuración, seguridad).
- **7.5.2 El sistema operativo Windows — Quiz** — ✋ **No realizado aquí:** la evaluación del módulo la completa el estudiante.

## Conceptos clave

| Término | Definición breve | Por qué importa |
| --- | --- | --- |
| **HAL** | Capa que maneja la comunicación entre hardware y kernel. | Aísla al sistema de las diferencias de hardware. |
| **Modo kernel / modo usuario** | Acceso ilimitado al hardware frente a espacio aislado por proceso. | Un fallo en kernel detiene el equipo; en usuario, solo afecta a la aplicación. |
| **NTFS / MFT** | Sistema de archivos estándar de Windows y su tabla maestra de archivos. | Base de la seguridad de archivos (descriptores) y de los ADS. |
| **ADS** | Flujo de datos alternativo oculto en un archivo NTFS (`archivo:stream`). | Técnica de ocultamiento de malware; se detecta con `dir /r`. |
| **BIOS / UEFI / POST / MBR / ESP** | Firmware, prueba de arranque, registro de arranque y partición EFI. | Describen el arranque y dónde se almacena el código de carga. |
| **Registro (HKLM, HKCU, HKU, HKCR, HKCC)** | Base de datos jerárquica de configuración del sistema y del usuario. | Objetivo de malware (claves de inicio) y fuente forense. |
| **Administrador de tareas / Monitor de recursos** | Control de procesos y servicios / detalle de CPU, memoria, disco y red. | Investigan rendimiento y procesos sospechosos. |
| **net / netstat / nslookup** | Administración del sistema / conexiones y puertos / prueba de DNS. | Herramientas básicas de diagnóstico y de investigación. |
| **Visor de eventos** | Registro de sucesos de sistema, aplicación y seguridad, con IDs de evento. | Permite reconstruir qué pasó y cuándo (p. ej., inicios de sesión). |
| **Windows Defender** | Antimalware integrado y activado por defecto. | Primera línea de defensa del punto final. |
| **Firewall de Windows Defender** | Filtra el tráfico por reglas de entrada y salida. | Aplica políticas restrictivas al equipo. |

## Comandos relevantes

```batch
C:\> net help
C:\> net use \\servidor\recurso          :: conecta un recurso compartido remoto
C:\> nslookup cisco.com                  :: prueba la resolución DNS
C:\> netstat -abno                       :: conexiones, ejecutables y PID (como administrador)
C:\> dir /r                              :: muestra los flujos ADS de los archivos
C:\> cd\                                 :: cambia al directorio raíz
```

## Puntos clave para el examen

- ⚠️ **HAL** = traduce entre hardware y kernel; **kernel** = controla toda la computadora.
- ⚠️ **Modo kernel**: un error detiene el equipo. **Modo usuario**: un error afecta solo a la aplicación.
- ⚠️ **NTFS** es el sistema de archivos estándar; los ADS se ven solo con `dir /r`.
- ⚠️ **UEFI** reemplaza al BIOS y carga archivos `.efi` desde la ESP.
- ⚠️ Las claves de **inicio automático** están en HKLM y HKCU; Msconfig es la vía segura para revisarlas.
- ⚠️ **HKCR**: OLE; **HKU**: todas las cuentas; **HKCU**: usuario actual; **HKLM**: sistema; **HKCC**: perfil de hardware.
- ⚠️ La cuenta de **administrador** e **invitado** deben estar deshabilitadas; no dar privilegios administrativos a usuarios estándar.
- ⚠️ **netstat -abno** requiere privilegios de administrador para ver el proceso asociado.
- ⚠️ **Visor de eventos**: niveles información/advertencia/error/crítico; vista *Eventos administrativos*.
- ⚠️ **Windows Defender** y el **Firewall** vienen activados por defecto.
- ⚠️ Formatear no borra todos los datos; para reutilizar un disco, **borrado seguro**.

## Notas del repositorio

- Los laboratorios 7.2.11 y 7.3.10–7.3.13 están **pendientes** (requieren el entorno del curso).
- El quiz 7.5.2 queda **para el estudiante**.
- Se corrigió la nota previa que indicaba que 7.2.5 estaba vacío: el contenido de la fuente sí existe y ya está documentado.
- Los vídeos no aplican en este módulo, por lo que no hay transcripciones.
- Las figuras del material original no se reproducen; se describen en el texto.
