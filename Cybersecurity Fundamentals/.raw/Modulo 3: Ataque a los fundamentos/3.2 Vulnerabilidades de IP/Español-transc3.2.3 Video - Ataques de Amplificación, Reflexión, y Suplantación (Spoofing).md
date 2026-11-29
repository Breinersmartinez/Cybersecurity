[00:03] - [Presentador]Pasemos a
ataques de amplificación y reflejo.

[00:07] Los ataques de reflejo
y amplificación, son realmente

[00:09] un proceso de ataque combinado.

[00:11] Nuestros agentes de amenaza usarán

[00:13] ambas, la amplificación y el reflejo

[00:15] para crear una denegación de servicio.

[00:17] Con la amplificación, los agentes de amenaza

[00:19] reenviarán un mensaje de solicitud "echo" ICMP

[00:21] a muchos hosts en masa.

[00:24] Estos mensajes que reenviamos
a estos hosts,

[00:26] incluirán

[00:28] una dirección fuente IP falsificada

[00:30] y esa dirección IP
es de la víctima

[00:32] que queremos alcanzar.

[00:34] Entonces enviamos mensajes a todas estas máquinas,

[00:37] y todos estos mensajes tiene una fuente IP falsificada

[00:38] del objetivo que

[00:40] queremos alcanzar con nuestro tráfico.

[00:42] Ahora bien, el reflejo es la
segunda parte de este ataque

[00:44] en donde todos esos hosts que mensajeamos

[00:46] responden de vuelta a la fuente.

[00:48] Esa fuente la cual es la pobre víctima con

[00:50] la dirección IP que nosotros

[00:52] pusimos en el mensaje que enviamos.

[00:54] Y como se ve, es así.

[00:55] La amplificación sale.

[00:57] Nuestro mensaje podría ser de multidifusión

[00:59] o de difusión hacia un
grupo de máquinas que son el blanco.

[01:02] Ese mensaje incluye
las direcciones IP falsificadas.

[01:05] El reflejo, todos esos usuarios
que fueron el blanco alcanzado,

[01:08] están respondiendo de vuelta
con la fuente IP propia.

[01:13] Pero ahora el IP destino de
las direcciones falsificadas

[01:16] que hemos originado,
y esa pobre víctima

[01:19] que no tuvo
nada que ver con este tráfico del todo,

[01:21] está siendo alcanzada por ese reflejo.

[01:24] Un buen ejemplo de esto sería el uso

[01:25] de una herramienta conocida como Smurf Six,

[01:27] la cual fue creada y ejecutada usando Python.

[01:30] Y usando Python pueden ver
aquí dentro del código

[01:33] microsegundos con la interface modificada de la IP
de la víctima,

[01:37] la dirección red de multidifusión.

[01:39] Podemos ver el código Python en vivo

[01:42] siendo usado en una variedad de

[01:44] nuestros ataques de red actualmente.

[01:47] Por último, tenemos los
propios ataques de suplantación.

[01:50] Aquí es donde con calma podemos observar la suplantación non-blind

[01:52] y blind.

[01:53] Y suplantación blind es la
más fácil de explicar

[01:55] porque es aquí donde un
agente de amenaza no puede ver

[01:57] el tráfico que está siendo enviado entre
un dispositivo host y un blanco.

[02:01] Y en la suplantación blind tenemos a nuestro agente de
amenaza por acá

[02:03] tratando de manipular y
usar direcciones Mac

[02:07] para sus propias intenciones DOS.

[02:09] Con la suplantación non-blind, es donde

[02:11] encontramos al agente de amenaza intentado

[02:13] apropiarse de una sesión.

[02:14] Ellos revisan el paquete de respuesta de una víctima que
.

[02:18] Ellos intentan determinar
el estado del cortafuegos

[02:20] y el número de secuencia
siendo usado en el momento

[02:22] y luego tratan, de literalmente,

[02:23] tomar control y convertirse en un
cliente con medios poco éticos.

[02:29] Ahora, a lo que se resume aquí en cuanto a

[02:30] nuestro agente de amenaza es que están conectados

[02:31] a un switch en el puerto 2.

[02:33] Ellos ven las direcciones MAC en el servidor

[02:35] que existe en el puerto 1.

[02:37] El switch entiende que

[02:39] que el servidor reside en Port 1.

[02:41] Pero si un agente de amenaza falsifica las

[02:43] direcciones de MAC del servidor en un intento

[02:45] para convertirse en el servidor y
luego se comunican

[02:46] al switch, y el switch aprenderá

[02:49] que las direcciones de MAC AABBCC, que es usted

[02:52] como la dirección MAC del servidor,
esta dirección MAC ahora es entrante.

[02:56] Está entrando en la entrada de Port 2.

[02:59] Y este switch dice,

[03:00] "Bueno, entiendo que ese AABBCC",

[03:03] esa máquina se ha movido y
ahora existe fuera del puerto 2,

[03:07] entonces cuando yo (el switch) debo
enviar tráfico al servidor,

[03:10] claro que lo mandaré desde
el puerto 2" 2..

[03:14] Y entonces tenemos nuestros usuarios
que pueden ser legítimos.

[03:17] Tenemos nuestros agentes de amenaza que pueden hacer

[03:19] cosas poco éticas
usando el mismo dispositivo de

[03:22] red de la infraestructura
de red que nuestro

[03:24] tráfico ejecuta a diario.