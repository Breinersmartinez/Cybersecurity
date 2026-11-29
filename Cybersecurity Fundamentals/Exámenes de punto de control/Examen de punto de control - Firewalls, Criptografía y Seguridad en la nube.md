# Examen de punto de control: Firewalls, Criptografía y Seguridad en la nube

25 preguntas, mínimo 70 %. **Resultado: 96 % — aprobado (28-nov-2026).** ✅ = respuesta correcta. En Q8 mi respuesta fue incorrecta; se anota la correcta según el curso.

**1.** (Ilustración) ACL que permite 172.16.0.0; al agregar `deny` del host 172.16.0.1 da error. ¿Qué hacer para bloquear el host y permitir el resto?
- deny con número de secuencia 15
- segunda lista de acceso en la misma interfaz
- ✅ deny manual con número de secuencia de 5 (menor que 10)
- agregar `deny any any` a access-list 1

**2.** ¿Qué ACL única coincide con 192.168.16.0, .17.0, .18.0 y .19.0?
- permit 192.168.16.0 0.0.0.255
- permit 192.168.16.0 0.0.15.255
- permit 192.168.0.0 0.0.15.255
- ✅ permit 192.168.16.0 0.0.3.255

**3.** (Ilustración) ACL estándar en salida de S0/0/0: ¿qué pasa con el tráfico que no coincide?
- se enruta por S0/0/1
- depende de la IP de destino
- ✅ El tráfico se cae (denegación implícita)
- depende de IP destino y puerto

**4.** (Ilustración) ACL IPv6 LIMITED_ACCESS (permit tcp 80 y 443 a PC1; deny ipv6 any a la red de PC1) entrante en S0/0/0. ¿Qué descarta?
- ✅ Los paquetes ICMPv6 destinados a la PC1
- Los anuncios de vecinos del router ISP (permitidos implícitamente)
- Los paquetes HTTPS para la PC1
- Los paquetes destinados a la PC1 en el puerto 80

**5.** (Ilustración) Resultado de agregar `established` al final de la ACE.
- ✅ Cualquier tráfico TCP puede alcanzar la red 192.168.254.0/23 si es respuesta a una solicitud originada.
- Cualquier tráfico IP puede llegar siempre que sea respuesta
- El tráfico 192.168.254.0/23 puede llegar a cualquier red
- Cualquier tráfico puede llegar a esa red

**6.** ¿Qué firewall es parte de un firewall de router y filtra por capa 3/4?
- Firewall proxy
- firewall activo
- ✅ firewall sin estado (stateless)
- firewall del gateway de aplicaciones

**7.** ¿Limitación de un firewall stateful?
- no puede filtrar el tráfico innecesario
- autenticación de usuario débil
- información de registro escasa
- ✅ No es tan efectivo con el tráfico basado en UDP o ICMP

**8.** ¿Cómo maneja un firewall el tráfico de la red privada hacia la DMZ?
- ✅ El tráfico se permite normalmente con pocas o ninguna restricción.
- El tráfico es normalmente bloqueado.
- El tráfico se permite e inspecciona selectivamente. (mi respuesta; incorrecta)
- El tráfico se rechaza selectivamente según los requisitos de servicio.

**9.** ¿Cómo maneja un firewall el tráfico de la red pública hacia la DMZ?
- se reenvía sin inspección
- es bloqueado
- se permite con poca o ninguna restricción
- ✅ se permite de manera selectiva y se inspecciona

**10.** Dos características de un firewall stateful (elegir dos).
- ✅ analiza el tráfico en las capas 3, 4 y 5 del modelo OSI
- evita los ataques de capa 7
- ✅ utiliza la información de conexión mantenida en una tabla de estado
- utiliza ACL complejas difíciles de configurar
- utiliza técnicas estáticas de filtrado de paquetes

**11.** ¿Primer paso para configurar ZPF de Cisco IOS por CLI?
- ✅ Crear zonas.
- Definir las clases de tráfico
- Asignar las interfaces a las zonas
- Asignar mapas de políticas a pares de zonas
- Definir las políticas de firewall

**12.** Dos afirmaciones sobre los modelos de configuración de firewalls Cisco IOS (elegir dos).
- IOS Classic Firewall debe estar habilitado antes de ZPF.
- ✅ IOS Classic Firewall y ZPF se pueden habilitar en un router simultáneamente.
- ✅ IOS Classic Firewall y ZPF no se pueden combinar en una sola interfaz.
- ZPF debe estar habilitado antes de un IOS Classic Firewall.
- Ambos requieren ACL.

**13.** En ZPF, ¿dónde se aplica la política de inspección?
- a una zona
- a una política de servicio global
- a una interfaz
- ✅ a un par de zonas

**14.** Tres acciones aplicables a una clase de tráfico en ZPF (elegir tres).
- ✅ "terminal multipuerto" (mala traducción de *drop*)
- ✅ inspeccionar
- forma
- cola
- redirigido
- ✅ pasar

**15.** ¿Qué zona definida por el sistema se aplica al tráfico destinado/originado en el router?
- zona local
- zona exterior
- zona del sistema
- ✅ zona propia (self zone)
- zona interior

**16.** Relacionar amenazas de computación en nube (emparejar).
- ✅ Recurso mal configurado y vulnerable → Mala configuración de la nube
- ✅ Responsabilidades compartidas mal implementadas → Mala estrategia de arquitectura de seguridad en la nube
- ✅ Cuentas o privilegios mal protegidos y secuestrados → Credenciales de cuenta comprometidas
- ✅ Empleado/contratista/socio compromete el servicio → Amenaza interna
- ✅ Sin plena visibilidad del servicio → Visibilidad limitada del uso de la nube

**17.** Proliferación de máquinas virtuales.
- proceso sale de la VM e interactúa con el SO host
- VM distribuidas en un área geográfica demasiado grande
- ✅ Hay más máquinas virtuales que las que se pueden administrar de manera eficaz.
- demanda mayor que capacidad de crearlas

**18.** ¿Algoritmo de cifrado simétrico para confidencialidad?
- ✅ AES
- ECC
- MD5
- RSA

**19.** ¿En qué fase del desarrollo se verifica que el software corra con la configuración de seguridad requerida?
- Aprovisionamiento
- desarrollo
- ✅ preparación (staging)
- prueba

**20.** Técnica con topologías de red virtual para redes más pequeñas y aisladas sin más hardware.
- TI en las sombras
- Computación en la niebla
- Computación perimetral
- ✅ microsegmentación

**21.** ¿Método que prueba todas las contraseñas posibles hasta hallar una coincidencia?
- ✅ Fuerza bruta
- cumpleaños
- tablas de arcoíris
- criptografía
- diccionario
- nube

**22.** Relacionar (emparejar).
- ✅ descubrir información oculta en un archivo gráfico → esteganálisis
- ✅ mensaje que dice una cosa pero significa otra para un público específico → esteganografía social
- ✅ ocultar datos en un archivo de audio → esteganografía
- ✅ mensaje confuso, más difícil de entender → ofuscación

**23.** Dos propiedades de una función hash criptográfica (elegir dos).
- ✅ La función hash es unidireccional e irreversible.
- Pueden duplicarse con fines de autenticación.
- ✅ La salida tiene una longitud fija.
- Entradas complejas producen hashes complejos.
- La entrada debe tener tamaño fijo.

**24.** Monitoreo de seguridad eficaz frente a tráfico cifrado con SSL.
- ✅ Implementar un Cisco SSL Appliance.
- Requerir conexiones por IPsec VPN.
- Implementar un Cisco ASA.
- Usar un servidor Syslog.

**25.** ¿Tecnología que usa terceros de confianza para emitir credenciales aceptadas como identidad autorizada?
- Firmas digitales
- ✅ Certificados de PKI
- Algoritmos de hash
- Claves simétricas
