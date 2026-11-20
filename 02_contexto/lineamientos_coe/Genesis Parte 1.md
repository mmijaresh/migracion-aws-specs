# Transcripción: genesis p1

> Generado automáticamente el 2026-11-18 21:53

---

**[00:01:12]** Bueno, si más de mora empezamos, bueno, este es una sesión en programa cada cierto tiempo.

**[00:01:20]** Bueno, por favor, y hasta... Ah, lo puedo grabar.

**[00:01:26]** Muy, muy, muy, muy, muy, muy, muy, muy, muy, muy, muy, muy, muy muy.

**[00:01:28]** No, por el último de cada uno de los que no me sale, sino que tiene que dejarle con parte.

**[00:01:36]** Ya, sí, sí.

**[00:01:41]** Hola, buenas tardes.

**[00:01:43]** Que en persona es gelado.

**[00:01:44]** Cada cierto tiempo programamos esta sesión que una vez cada mes, una jada dos meses,

**[00:01:49]** poder mostrar los antigos que van a ver en un sacándolo de la presentación del agua de

**[00:01:56]** vacan lo que es un great importante para que es el free virgino existe esa manaja, se ha

**[00:02:04]** trabajado en una serie de dependencias, una serie de actualizaaciones, sobre el free

**[00:02:11]** el primer que constantemente se trabaja en los equipos de desarrollo como los son visor,

**[00:02:18]** guapé, hito, disney, en los rossos.

**[00:02:26]** En bebiendo que otorgamos, se están mitigando la vulnerabilidad, es que incluye

**[00:02:47]** un almomación a la fecha, ¿no?

**[00:02:49]** Esta vulnerabilidad es para un aumentando de un segundo segundo estuve ando y en el proceso

**[00:02:55]** también de nuestro labor, vamos actualizando y sin día y cada, cada mesa como mitigar las

**[00:03:01]** vulnerabilidades. Estos se puede visualizar en la ejecución del Pavelan de Jenkins,

**[00:03:06]** hay una sección donde se puede visualizar secretos, vulnerabilidades del

**[00:03:11]** cumplirado y vulnerabilidades de la imagen que se genera en la imagen. Bueno, la actualización

**[00:03:20]** más importante por la que se tomó la decisión de tomar a ser una nueva versión es porque

**[00:03:25]** estamos migrando hacia lo que es AWS y gente no es también tiene un estácte dedicado

**[00:03:33]** para Azure por lo que este estácte tiene que hacerse agnostio. Entonces, gente insisten

**[00:03:38]** si se está volviendo agnostico para Azure y para AWS, todas nuestras maquetas, todos

**[00:03:44]** los recibirías van a tienen una capa pensado en ambos en ambos nubes. También

**[00:03:51]** de los problemas estamos incluyendo el rebrande de todas nuestras maquetas donde se

**[00:03:57]** llamaba la empresa de la Pondigo Algourú y con la SIGLSDP ahora se vuelve

**[00:04:02]** a Internet Algourú y nuestra herramienta que era TDP clic ahora es pasal llamarse y

**[00:04:08]** TDP clic. También se estamosificando la librería, toque en un premis, esta librería

**[00:04:14]** la vez es bien conocida, debido a que nos brinda el acceso, nos brinda el token para

**[00:04:19]** poder acceder a lo que es a piste IBM, a pico en el verías y se está volviendo

**[00:04:27]** a los nocticos para poder encapsular tokens tanto de Azure y AWS haciendo el manejo de

**[00:04:34]** las distintas tablas en el caso de Azure sigue manteniendo el table storage, en AWS

**[00:04:43]** que va a tener una tabla de cada equipo que es un daín número de vintimí.

**[00:04:50]** Estaba deprecando la librería recientemente presentada, me parece que fue el mes pasado.

**[00:04:55]** Debido que estaba pensado únicamente en Azure,

**[00:04:59]** hicieron un proceso bastante largo y se está actualizando esta librería,

**[00:05:04]** haciendo, haciendo diagnóstico, permitiendo la comunicación desde AWS.

**[00:05:12]** Eca es la capa de modificación, es que añar de AWS y a Kubernetes,

**[00:05:19]** no desde Kubernetes, se va a poder ir hacia la SAP C3 scale, hacia la SAP Azure,

**[00:05:24]** y desde Azure, se va a poder ir hacia la SAP C3 scale,

**[00:05:28]** con la misma librería, también se delcazo en la vez que desde en mi público,

**[00:05:32]** servicio va a poder ir hacia una API C3 scale o una API Azure,

**[00:05:37]** con una única librería.

**[00:05:40]** Si está volviendo añadir lo que es una maquete exagonal,

**[00:05:43]** recordamos en las últimas personas solamente deceníamos maquetas en visi.

**[00:05:47]** Después voy a añadir la maquete exagonal, esto queda criterio de cada equipo

**[00:05:52]** y como desarrolla.

**[00:05:55]** Señeada de una maqueta que va a hacer las veces de la assuredfunción que entregábamos,

**[00:06:01]** pero en este caso tiene adaptadores,

**[00:06:04]** por lo que se va a poder desligar tanto en a assuredfunción como en lándas.

**[00:06:09]** a cada maqueta se está añadiendo lo que son estils y jubes para que puedan usar

**[00:06:17]** agentes del gentes a decisión de cada mesa y el microservicio con fixerro también se está haciendo

**[00:06:25]** agnóstico para que pueda conectarse tanto a surequivo como a secret manager de AWS.

**[00:06:32]** Aquí dentro de la prestación vamos en un retocomentación completa que están backstage, pero

**[00:06:40]** vamos a ir para allá.

**[00:06:42]** ¿Ara todas estas autorizaciones?

**[00:06:44]** Vamos a explorar las aquí.

**[00:06:47]** El alcance de DNAsis.

**[00:06:50]** Y, según...

**[00:06:51]** Nosotros damos todas las maquetas

**[00:06:57]** desde la herramienta de PECLIM.

**[00:07:00]** Y en este caso ya es PECLIM.

**[00:07:02]** Entonces, desde de herramientas,

**[00:07:04]** se puede descargar las maquetas

**[00:07:06]** y se genera una maqueta propia

**[00:07:08]** por cada equipo.

**[00:07:10]** Entonces, cada equipo crea su maqueta

**[00:07:12]** que esta le da su propio nombre y le aumenta su capa de personalización o su loquita

**[00:07:17]** en negocio. Este, desde aquí, se genera un pipeline Jenkins, pensado en cada equipo y también

**[00:07:28]** apuntando a los recursos de cada equipo. Y del mismo modo, estos maquetas se vuelven dentro de

**[00:07:36]** su ejecución, se vuelven micro services. Micro services que pueden ser en visivo exagonal y también

**[00:07:42]** en estas mujomacetas se genera el config server y se despriega tal cual. Luego también está

**[00:07:49]** el cataló que deero que ya conocemos que se libera la versión raccompt 2, que no se vuelve

**[00:07:55]** una maqueta si no que es desde el mismo paila se ejecuta es código nuestro.

**[00:07:59]** El charalde library señal de lo que son los pailas correspondientes a la versión de

**[00:08:06]** y es spring, está deprecando lo que son las funciones anterior que era para la comunicación

**[00:08:16]** Machine 2 Machine, de Azure y también el generador de marquetas para Azure Function,

**[00:08:30]** en su lugar de desremblazando por un generador de marquetas server,

**[00:08:34]** va a hacer que va a servir tanto para Azure como para AWS

**[00:08:38]** a 3 de adaptadores y sirviendo ese de la herramienta de GameX.

**[00:08:42]** A este nivel nosotros para dar el multi-framework

**[00:08:48]** mantenemos dos proyectos propios que es el de bom y el multi-framework.

**[00:08:53]** En el bom se establece todo el paréntate del versionado

**[00:08:58]** de las librerías que estamos y hay un lotifra en Google

**[00:09:01]** que estamos librerías propias luego de distribuir

**[00:09:05]** de distribuyentes, según las declaraciones en el pón de las maquetas.

**[00:09:10]** Pues vamos a Azure. Azure se mantiene al tal cual.

**[00:09:16]** Los microservicios, lo que tal lo que arruzo solamente están suciendiendo

**[00:09:19]** de las modificaciones de la actualización de las versiones,

**[00:09:22]** señal de la Azure Function, era pensada en Azure Function, ahora es server

**[00:09:29]** las, entonces este mismo server, el SteamName, lo podemos encontrar en AWS.

**[00:09:34]** Entonces, los equipos que aún mantienen sus desarrollos en Azure y realizan

**[00:09:42]** los servicios en Azure, cuando ha dado un Switch con una propia parte, van a poder

**[00:09:48]** desplegar las mismas functions sin cambiar en ninguna lógica, en AWS.

**[00:09:54]** La conexión es son identicas para poder obtener el token para pideas en un caso

**[00:10:03]** se usa el table de store en el otro caso se va a usar el dinamodivis. Esto a través de

**[00:10:08]** configuraciones porque todo el alógic al el tiene abstractidad lo que es la librería.

**[00:10:13]** Toque en un premis. Luego está también la otra librería que es el toque en Machin

**[00:10:20]** to Machin que en un siguiente ya postió vamos a explorar. Con fixar, en este caso

**[00:10:26]** sigue manteniendo su comunicación con el keyboard y el nuevo config server que es la

**[00:10:32]** misma maqueta, pero ahora se va a conectar en AWS a un secret manager.

**[00:10:38]** El mismo modo el catálogo de Arrollo, que es el que este recurso de catálogo no

**[00:10:44]** es propio de la mesa, sino que es nuestro como actitud digital. En el caso de Ashure

**[00:10:52]** era una historia en un table de storage. En el caso de AWS va a ser un daño de un

**[00:10:58]** ¿Dónde el catalo de errores se mantiene tal cual?

**[00:11:02]** Voy a brasa de explicar esta sección de aquí, de cómo se gestiona a bomb y multi-framework.

**[00:11:12]** Y todo.

**[00:11:15]** De acuerdo.

**[00:11:22]** Cuando bomb y multi-framework subando de versión,

**[00:11:26]** esto se desplea en la patra vez de Jenkins,

**[00:11:29]** y no se instancia en un recurso de acho,

**[00:11:31]** lo va a bela de la bolsa,

**[00:11:32]** sino que se instancia en como un pa' cash,

**[00:11:37]** dentro de otra herramienta llamada Artifactor.

**[00:11:41]** A Cartifactor y también van todos los llars de todos los equipos,

**[00:11:45]** sino que en este caso va al Pax de Genesis.

**[00:11:49]** Y el Pax de Genesis, en el boom, se generan dos proyectos,

**[00:11:55]** que es bomio en multifrengo que están relacionados en presencia.

**[00:11:59]** El boom mantiene el paren del Java,

**[00:12:02]** su propio versionamiento de sus librerías,

**[00:12:05]** muy diferente porque estamos agregando a adaptadores para lo que hace el

**[00:12:09]** Secret Manager y el Azure Equipo para darle la capacidad

**[00:12:13]** tecnológica con fixer, y luego lo que se está añadiendo es la

**[00:12:23]** librería de talking Machin to Machin, y la es está dando la posibilidad

**[00:12:27]** a tocar un premista de funcionar en AWS. Bueno, la librería que se

**[00:12:36]** está deprecando es esta, su funcionamiento requería de un

**[00:12:41]** está con figuras y componentes externos y propios de ayer,

**[00:12:47]** por lo que para poder hacer una migración hacia AWS

**[00:12:51]** requería de buscar adecuivalentes y duplicado de código.

**[00:12:57]** Entonces, este librería se está deprecando,

**[00:13:01]** sin embargo todavía se puede usar y se está colisando

**[00:13:05]** hacia esta librería, es la toque un marketing exchange.

**[00:13:09]** que tiene dos secciones y dos formas de uso. Deas de asur y a AWS, esta librería

**[00:13:17]** se vuelve a que no esticando depende en ninguna librería de propia de Azure AWS.

**[00:13:22]** Si no quiere depende de la misma capacidad de cubar tonetes, se puede heredar tokens de tipo

**[00:13:31]** clienta search, entonces, a través de services a com que también son las propiedades de cubar

**[00:13:38]** una testera de un token, el equilibri, y este token lo comparte al proveedor y en

**[00:13:44]** el día en este caso para un premis, es Kiclo. Kiclo, que su vez va a configurar una

**[00:13:56]** federación con Kubernetes, esta propiedad de conversada con el genería, lo va a estar

**[00:14:03]** agulitando en el entorno de desarrollo a mediados de diciembre y va a estar también

**[00:14:09]** pasando la producción según su opinión,

**[00:14:12]** va a habilitar esta configuración

**[00:14:16]** con de federación como ir a esa.

**[00:14:19]** Y a esta es una relación de confianza y a la realidad

**[00:14:23]** el toque en que yo le comparto me va a brindar

**[00:14:26]** un access toque.

**[00:14:28]** Esta access toque se mantiene en memoria.

**[00:14:31]** Esta toque en se mantiene en memoria.

**[00:14:37]** Y el microservicio solamente va a generar su cliente

**[00:14:40]** para llamar a las apis de Fiskail, el al mismo librería lo que hace es

**[00:14:45]** interceptar el llamado, para empezar el toque en de autorización y

**[00:14:50]** propábarlo.

**[00:14:52]** A P3K, la está federado con Kicklock, va a validar el accesso

**[00:14:57]** que lo estamos pasando y va a permitir acceso al recurso.

**[00:15:01]** El mismo modo, el al mismo librería, para esto solamente para AWS,

**[00:15:06]** no fue a permitir conectarnos desde el plaza hacia la pin de a short con el mismo mecanismo,

**[00:15:17]** solo que en este caso tienen particularidad de configuraciones en el mismo en Raidie.

**[00:15:22]** En el caso izquierdo, usa como robedor y el día de aquí y sea que usa como robedor y

**[00:15:27]** entidad a la entidad.

**[00:15:29]** Después de combinar estas librerías,

**[00:15:32]** se puede usar la misma librería de la aparada de este mismo mismo mismo mismo mismo,

**[00:15:34]** y de lo que lo serví,

**[00:15:35]** se ve a pedir que el día pí en Ashwood.

**[00:15:39]** Y ese mismo también se puede ir a si a pí con existir

**[00:15:44]** que se tiene esa habilidad,

**[00:15:45]** o esa posibilidad,

**[00:15:47]** agregando la librería de toque en premis.

**[00:15:51]** El yuría de toque en un premis funciona esta forma.

**[00:15:54]** Estos llamas que nada en un refresc,

**[00:15:57]** porque ayer ya viene funcionando bastante años.

**[00:16:00]** En esta sección, señal de lo que son unas funciones

**[00:16:07]** o en el caso de haberleces el día 1 de las grandes,

**[00:16:12]** lo que hacen es lo que hace es lo que hace

**[00:16:13]** y refrescar el lo que o un toque en de autorización

**[00:16:19]** hacia un activo director y externo que está dentro de un premio.

**[00:16:24]** Esto es una app que expone la picone,

**[00:16:27]** en el almacenador de secretos,

**[00:16:30]** ya sea un asurec,

**[00:16:31]** que igual, un secret manager,

**[00:16:33]** se almacen a lo que es el user name,

**[00:16:35]** y un password que son proprietarios cada una de las aplicaciones.

**[00:16:39]** Y un sal de un key,

**[00:16:41]** que es una llave de incrementamiento

**[00:16:42]** para poder inquietar y de sin quitar.

**[00:16:45]** Entonces, cuando tienen un access toque en la función,

**[00:16:49]** lo va a encryptar y lo va a almacenar en el table storage.

**[00:16:53]** a tu lugar, la librería de toque en un premis para Azure y para AWS,

**[00:17:01]** en este caso vas a un until y un listo en el segundo item de vida.

**[00:17:04]** A lo que va a hacer es ir a ser el table,

**[00:17:08]** o sea la tabla,

**[00:17:09]** va a conseguir el access toque,

**[00:17:11]** va a ir a el...

**[00:17:13]** Estores secretos va a conseguir el Sarpielki,

**[00:17:15]** para desincriptarlo, lo desincripta,

**[00:17:18]** y al repetición, hace lo mismo que hace la otra librería de...

**[00:17:22]** interceptar la petición,

**[00:17:24]** remplazar la autorización y mandarlo hacia la P.

**[00:17:31]** En este caso,

**[00:17:32]** hay una diferencia entre las dos

**[00:17:36]** de ideas,

**[00:17:37]** dado que esta libería

**[00:17:39]** manejado un toque no paco,

**[00:17:40]** que nos otorga de la P.

**[00:17:42]** Cone,

**[00:17:43]** mientras que la libería

**[00:17:44]** toca en un machín de machín

**[00:17:45]** manejado una del lito,

**[00:17:47]** un toque en el tipo de botó de botó,

**[00:17:49]** que en el cual se puede

**[00:17:51]** aumentar por mí,

**[00:17:52]** y se puede

**[00:17:53]** validar escobes.

**[00:17:56]** un la configuración que añade cada equipo ya.

**[00:18:00]** En segundo,

**[00:18:27]** ese es el que me sentimos terminando.

**[00:18:41]** Un poquito.

**[00:18:43]** No me la quede.

**[00:18:44]** Sí, sí, sí, sí.

**[00:18:49]** Ya, eso sería, vamos a ahora,

**[00:18:51]** revisar lo que es la documentación,

**[00:18:53]** que en este caso hemos explicado

**[00:18:57]** al...

**[00:18:58]** a un alto nivel cada todo era el cáncer.

**[00:19:01]** Y yo, mayor,

**[00:19:03]** a un nivel muy trumado a cual vamos a poder encontrar en los Pesbartsage.

**[00:19:07]** Abartsage, como todos sabemos, su puede acceder con el login de iran.

**[00:19:16]** Si todos los usuarios presentes tienen acceso a la estrella.

**[00:19:28]** Son a este caso se ha trabajado el equipo presente con mi persona

**[00:19:34]** y en best Ortiz, es parte del equipo de arquitecturiquita.

**[00:19:39]** Este es la línea base de los componentes.

**[00:19:44]** Acá una apotación se ha trabajado con Jackson 3,

**[00:19:48]** haciendo una migración.

**[00:19:51]** Es bastante heridosa, es de Jackson 2.

**[00:19:55]** Bueno, esto es la requisita para convilación

**[00:20:00]** porque es el jota de cá,

**[00:20:01]** la documentación de donde se almactan.

**[00:20:06]** La instalación del IPC,

**[00:20:12]** que también se ha documentado

**[00:20:14]** y su funcionamiento

**[00:20:24]** las funciones de lida, es bueno, pueden encontrar las dependencias anteriores o

**[00:20:29]** las librillas anteriores y las nuevas versiones, te retirando

**[00:20:38]** Quick, Quickly Fistar y las incompatibilidades encontradas.

**[00:20:47]** Esos son las maquetros que se pasaron a escondar, es la

**[00:20:59]** nueva visita, el microservicio exavonal, la Funcion serverless y el

**[00:21:04]** config server, el clienta que le explíguate o que le provee

**[00:21:10]** de todas las maquetas.

**[00:21:14]** Esería por el lado de el framework.

**[00:21:19]** Vamos a ir a la detalle.

**[00:21:21]** Vícar a una de las botetas.

**[00:21:27]** Un sonido por el conservador.

**[00:21:44]** Como por la no-serba, al estar de la herramienta,

**[00:21:47]** ahora, de ese cemento como hit a pecli.

**[00:21:50]** La presenta como hit a pecli,

**[00:21:52]** la funcionalidad decide indicar como posinaban.

**[00:21:54]** Solo se romplas entre PEMY Procervis,

**[00:21:56]** por hit de PEMY Procervis,

**[00:21:59]** o las distintas funciones que se tienen presentas.

**[00:22:07]** esto en este documento explica la funcionalidad y la forma de uso del conflict server

**[00:22:12]** sin clu conflict es la base de todo y solamente lo que se está añadiendo es lo que es

**[00:22:27]** dos adaptadores que están enviéndose dentro del multi-pring work para que el mismo

**[00:22:33]** también es una que tendríamos contenga ambos adaptadores y no que el que tiene el multi-pring work

**[00:22:40]** y según la tengo un flag, se podría decir, se puede activar tanto para asho como para

**[00:22:47]** habloles. Y se va a cumplir de tan modo que contenga la dependencia de asho de equipo,

**[00:22:54]** o tenga la dependencia de secret man, a la forma de carrer una maqueta, aquí se da

**[00:23:05]** a te ir de becon fixar, va a seleccionar el equipo y a seleccionar el maquet. Ahí es

**[00:23:11]** es un íbamente la configuración, no el file en que está presente,

**[00:23:20]** aquí estará resolución de secretos,

**[00:23:24]** la configuración que con de si se requiere utilizar para

**[00:23:27]** a surecíbul, si se requiere utilizar para si

**[00:23:31]** grandman, a la configuración está dentro de la aplicación

**[00:23:34]** llamales, pero de que un pequeño hecho list para que

**[00:23:41]** él él te pueda verificar que ha hecho todos los pasos.

**[00:23:50]** El cataló, terror.

**[00:23:52]** El catálogo de errores es un herramienta y activa desde que han de si trejo un todo,

**[00:24:00]** me parece lo que hace es brindarte un catálogo de errores,

**[00:24:05]** a cada uno de los microservicios, un protocolo jarpesa,

**[00:24:09]** y a través de un idea de que te haces management.

**[00:24:14]** En este caso se usa una oama para acho y para AWS,

**[00:24:19]** se va a utilizar ya en la situación más funcional.

**[00:24:26]** El conflict server, la ejecución y los parámetros de entrada.

**[00:24:41]** Las maquetas se se abonan y en visitos son similares, solamente variante en lo que es la arquitectura

**[00:24:53]** de sus componentes, de sus paquetas.

**[00:25:03]** Según estas acá puedo explicarlo la maqueta realizadas.

**[00:25:08]** Entonces escucha el deshacer.

**[00:25:25]** Es la mejor.

**[00:25:27]** ¿Ahora, señora?

**[00:25:29]** Patti, sí. ¿Vo el endres?

**[00:25:31]** No me da.

**[00:25:32]** Muy bien, Dios, y todos.

**[00:25:36]** Bueno, aquí, buenas tardes por a todos.

**[00:25:40]** Esta la maqueta, esta le fue la documentación

**[00:25:43]** de la estructura que se haáis que se hizo en el arquativo

**[00:25:47]** para que se servíse a desagornar.

**[00:25:50]** Y sí, hemos la actualización de esta arquitecto,

**[00:25:53]** allá de 25, y el consumo de GNCs,

**[00:25:59]** con 4.0, ya que estaba consumiendo de 21,

**[00:26:03]** y GNCs con que por ejemplo, es 0.1.

**[00:26:06]** En esta maqueta,

**[00:26:08]** se tal es una estructura,

**[00:26:10]** con ese es un hombre segunal, o de portugia de altadores.

**[00:26:14]** La maqueta se sola una migración de las personas ya mencionadas y esto decidió

**[00:26:24]** con el sitio de trabajar de la misma forma, aunque con esta maquración como se trabaja es

**[00:26:34]** es mucho, no es muy tejosos, es más fácil de entender de tomar

**[00:26:40]** y creación a las noas tecnologías, cierto.

**[00:26:43]** ¿Qué ha gustado es compartir lo que es tu pantalla para que puedas ir

**[00:26:49]** bajando en la documentación de BACS de Y?

**[00:26:54]** Porque ahí está un momento, un momento ahí está

**[00:27:18]** viendo mi planteación de Cymado.

**[00:27:20]** y aquí nosotros podemos tener en ayudar con lo que se,

**[00:27:24]** todo el equipo presente es un equipo técnico,

**[00:27:26]** entonces nos podemos ayudar con lo que es la misma maquetana.

**[00:27:31]** Sí, es exactamente.

**[00:27:33]** Bueno, aquí tengo esta,

**[00:27:36]** no nos he hecho, pero creo que también,

**[00:27:39]** como les contaba,

**[00:27:40]** este,

**[00:27:41]** la que dependiendo de la documentación que ya está,

**[00:27:43]** la encráncia que tiene,

**[00:27:45]** como mi personal,

**[00:27:45]** el vídeo se ha ganado de 25.

**[00:27:48]** En el,

**[00:27:48]** el, la que te postan dar es un club de productos en donde se consume un app.

**[00:27:53]** ¿Qué es esto? Y es, eh, muestra ciertos productos.

**[00:27:58]** Si también maneja el catálogo de error y un catalor interno cuando un

**[00:28:04]** producto no está, o no está disponible o no es cierto.

**[00:28:08]** Ya no es compatible con 3.4.0 y se yo utilizando

**[00:28:15]** webflus sin server, el rastor sigue siendo neti, que es compatible con una nueva versión

**[00:28:22]** que viene de boot que viene con 4.1. Aquí tenemos las limitaciones en donde el

**[00:28:29]** arquativo ya usaya 25 y en el boot están los despugativos, ya no se usa el escape antes

**[00:28:37]** de esquipaba, ya os ha habido, si se está utilizando, el boom ya ahora le ha de arte

**[00:28:44]** Artifantori hizo un tentecata de el electrificio en punto de medos.

**[00:28:51]** Entonces son los requisitos para poder utilizar la maqueta y poder también

**[00:28:56]** desplegar con su milos.

**[00:28:58]** Los satios de Artifantori también.

**[00:30:00]** Entonces, se aplica la total de funcionalidad de utilizar la dole USB o que eso ha hecho esto se cambia en un comentario

**[00:30:10]** dentro de la activa de 2.4A en donde se comenta una de las 2 no es o y la otra es comenta.

**[00:30:20]** este es el jota de cá, el meíbe que se totalizan ahora y tiene la grigamos unos git

**[00:30:28]** hooks en donde se aprueba un cobrech con jacoco y este es mi tiene que pasar

**[00:30:34]** mínimo en 90% tienen que ser el mínimo 90% para que pueda ser aceptado antes de subir

**[00:30:42]** Plot Pylang, pues es una ayuda para que no estén esperando por la ejecución de

**[00:30:48]** Pylang y mirar el zona antes de subir, entonces se corriga antes de subirlo y ya en

**[00:30:53]** el zona tiene que tener que hay más del 90% para que el proyecto se aprobó a

**[00:31:00]** hacer. Aquí tenemos como el lolimiamento, ya que también cuenta con unos 1

**[00:31:09]** que no es un asesquil, tanto las maquetas,

**[00:31:13]** es algo un ál, en el caso de Visi,

**[00:31:16]** y serverless, voy a entrar en un asesquil para que una trajente,

**[00:31:20]** se puede anguiar de lo que ya está hecho,

**[00:31:22]** y no se pongan crear de control que yo de más que no queremos hacer.

**[00:31:28]** Tenemos también una descripción de cómo usar la maqueta,

**[00:31:38]** en este caso, para solamente ver cuando os ejecutemos con a lluro, con conado a la

**[00:31:47]** luego de ese, aquí, lo enamoró la, aquí está por hit, hit Pekley, micro-serbiz, seleccionamos

**[00:31:57]** la no-vén, creo que en este caso es promis y bueno, le colocamos un nombre, seleccionamos

**[00:32:05]** el team y luego lo colocamos un nombre a nuestra proyecto, cierto. Aquí está la

**[00:32:10]** estructura de segundo al donde es perfecto y adaptador en explicación a los autadores

**[00:32:15]** de puedes del producto, pero caso de uso, una carpeta llamado implemento

**[00:32:22]** contratos y homelocis y te acatele a la monta de pector de presidencia y que va

**[00:32:28]** con la información de la que dos ojibianic, en este caso de ese cuel

**[00:32:34]** para que consuma los productos que son declarados en este caso tan quemados

**[00:32:39]** y otra de la tabula de desalida.

**[00:32:43]** De una regla de oro,

**[00:32:46]** en ningún dato cludo entra en el caso de uso.

**[00:32:50]** Lo es consumible a través de los cuartes de altoador,

**[00:32:54]** que ha prohibido del responsito de aplicación domine,

**[00:32:57]** recibir, recuerds, deseos, circuitos,

**[00:33:00]** en application domine,

**[00:33:02]** crear service en infraestructura,

**[00:33:05]** entonces, como esto, como ya se estableció algo en infraestructura de segonal.

**[00:33:11]** Entonces esto que está aquí que ha prohibido.

**[00:33:14]** Y gracias a nuestra esquil.

**[00:33:17]** Si vamos a utilizar a gente de ella,

**[00:33:20]** ¿verdad?

**[00:33:21]** A gente de ella, ellos van a seguir esta...

**[00:33:24]** Esto va a tener en cuenta esto y no va a crear entidades

**[00:33:27]** dentro de el bloqueillon, ¿verdad?

**[00:33:29]** Ya, sí, socialmente.

**[00:33:32]** Aquí la estructura de los paquete, ¿verdad?

**[00:33:35]** ¿verdad?

**[00:33:36]** Ahora, vamos a entrar a esa lida,

**[00:33:37]** daga que tenemos recués.

**[00:33:38]** Esto como para entender lo que está acá.

**[00:33:41]** El esa uno, parte que no se toca, pues que no se va a tocar, pero no es donde no se va a tocar,

**[00:33:46]** directamente, si no solamente atrabes de los a todos el cuarto o y, por dentro, es al día.

**[00:33:53]** Eh, bueno, y más tenemos por aquí, que hace que no hace, cada una es su parte, el contorno, el recués, el MIPER,

**[00:34:05]** el Uscase, el Uscase, el Uscase, import, depositorios, y demás.

**[00:34:11]** cada uno tiene lo que hace lo que no hace ya que están rescindidos

**[00:34:14]** para solamente para que nos ha señalas estructuras de sagona y pues nos haya que irlo

**[00:34:18]** tanto cuando el proyecto se ha escalado, es que ha lea muy alto

**[00:34:27]** aquí pues se representa el cableado de cómo están conectados

**[00:34:32]** el caso de vosotan el service pues pues se van a atraer de la del service

**[00:34:38]** los atadores de repositores, la data trae de jota de repositores, tenemos un flujo,

**[00:34:49]** pues un tipo chéslic pero está dentro como si fuera código, en donde también tiene que

**[00:34:55]** pues seguir el la estructura para crear más a bien este caso, chertón. Y de manera ordenada para

**[00:35:07]** que pues la estructura no se vaya a caer cuando el proyecto es calo demasiado.

**[00:35:12]** Tenemos el prueba, el prepus que le hablé a la parte de arriba, en donde el

**[00:35:20]** cubres cuando es, haces todo más del 90% que hay que utilizar a través del

**[00:35:25]** comanto, Cliam Verifey y el no muestra en porcentaje, cuándo ya hemos del

**[00:35:33]** del proyecto para que se aceptaba por persona,

**[00:35:35]** nada más, en las entras,

**[00:35:39]** vinieron y notación que estamos utilizando,

**[00:35:47]** la que no lo aprendan a la tecnología de Spring Boot,

**[00:35:54]** para 3.1, los contratos,

**[00:36:00]** vamos a la parte del controller,

**[00:36:01]** aplicamos a parte del controller,

**[00:36:03]** como se declara,

**[00:36:05]** y que ellos son botas cuando hay un bode,

**[00:36:11]** valida, mapea y ya en parte del puerto. Mapea nuevamente y responde con un

**[00:36:22]** establecido con un manera de establecido, ya sea 2121 o de él bueno, aquí nuevamente el

**[00:36:33]** contrato, cada uno responde haciendo, depende de pendido que estamos llamando.

**[00:36:39]** las olapis que se crearon, pez tander, pecado en el fondo, de los estatus.

**[00:36:46]** Además, tenemos por aquí errores, mal errores que se manejas, de culpa en ahí,

**[00:37:06]** mal errores que le mencioné y tenemos unos en un ejemplo de flucos.

**[00:37:15]** Cuando se había una precisión o se había un producto a arrojar el nombre, el precio,

**[00:37:20]** lo ha hecho con su una tras de jotapea, ya se establecieron en la maquete como quedaron en

**[00:37:29]** poi y en formación de los test, todo hecho como quito y tal acá pa detés, que en

**[00:37:47]** ese domín y en este caso si esprendeadate con hache dos, tenemos el contrato con

**[00:38:01]** que hasta luego errore en memoria y la quidaditora se dona.

**[00:38:06]** Y bien prepos, andagamos pues va a lanzar el guidjo con el prepos y nos valen

**[00:38:14]** saber el cobre también de que tiene que pasar el 90%.

**[00:38:18]** Si no pasa el 90%, no va a ser puy a la repositorio en este caso.

**[00:38:31]** esta forma se crea, se arranca el proyecto, es la en install y luego rongo.

**[00:38:45]** Pilla por esto es despello aquí todo el año para cuando se utilizado el USB.

**[00:38:52]** Debo property, como la parte de Río, ya sea que se seleccione a Euro o a AWS,

**[00:39:01]** de comentar y se comenta la que no la que no es la nueva que no vamos a utilizar.

**[00:39:06]** Hay una guía para gente, lo que es que le mencioné también.

**[00:39:12]** Partida en tres partes guías, la hier, y en samples.

**[00:39:18]** En este caso, los ejemplos son de las de cómo tener una pí.

**[00:39:25]** Ya, en así termina, la documentación de la exagonal y la del NPC es similar.

**[00:39:34]** similar, ya similar la documentación más no en la estructura con la que se construyó la maqueta,

**[00:39:42]** ya que hemos de lo que está controlado.

**[00:39:47]** Aquí, aquí hay que tocar solo lo que es la estructura de carpetas para ver la

**[00:39:53]** diferenciación y luego vamos a hacer un demo desde D.P.C. para crear las maquetas y

**[00:39:58]** cambio para llegarlo en Azure y en AWS.

**[00:40:04]** Ok, está bien. Aquí ya fue la tutura que apeta con una visión diferente.

**[00:40:12]** Certo, tan modelo, es una repositora y control.

**[00:40:15]** Bueno, vamos a hacer la demostración.

**[00:40:19]** Ya que pues es, es prácticamente lo mismo que el segona, solo que cambia la estructura

**[00:40:25]** capetas. Contrato igual y lo que es el serba el deshaz. Esa es una vez que es un poco

**[00:40:37]** ya que es la y para entre, ya hemos que termo un cor en donde hay dos proyectos que

**[00:40:44]** consumen en este caso la data y los proyectos sería uno de Azure y otro AWS con

**[00:40:54]** anda y en un cuerpo en cierto este estar que tipo tiene un cuerpo en donde una de las

**[00:41:03]** dos ya sea aillos por la que se les sione o a dos luego de ese consume el cuerpo y la

**[00:41:10]** tabia a través de ello y yo yo muestra un muestra lo que el cuerpo estamandando al

**[00:41:19]** alguna de las dos no, bueno, en este caso funciona. Vamos a... yo estoy comprender

**[00:41:28]** la pantalla completa solamente la entana, a ver, a la mente lo que, de mi yo voy

**[00:41:32]** a compartir, a ver, a ver, a la he visto. Aquí tenemos que tenermos lo que es el

**[00:42:12]** IP ante Pdpc.

**[00:42:16]** Si vamos a plonar un microservice,

**[00:42:20]** esto hay clove,

**[00:42:33]** en visi y otra cago,

**[00:42:36]** una cago,

**[00:42:38]** vamos a estudar geneses como prueba

**[00:42:42]** y colocamos un nombre en

**[00:42:44]** te caso,

**[00:42:45]** vamos a decirle que estés

**[00:42:50]** procesando en los repositorios

**[00:42:52]** y se ha criado.

**[00:42:53]** Para aquí vamos a abrir

**[00:42:59]** en donde se ha criado

**[00:43:03]** hasta un nuevo repositorio, es este,

**[00:43:09]** incluso si el video se oje en el sistema y vamos a lo colocó en el sistema de este y oculto.

**[00:43:17]** Y tenemos visual,

**[00:43:20]** y tenemos la fructura de carpetas,

**[00:43:24]** ahí en Java,

**[00:43:25]** aprenqué elión de Maya's Rector y tenemos los puertos,

**[00:43:30]** el modelo,

**[00:43:31]** el Amazon UI y el infraestructurano de molos adaptadores de entrada y salida.

**[00:43:41]** Y la parte

**[00:43:43]** se veje

**[00:43:45]** en donde tenemos el de 2 properties

**[00:43:49]** todo lo que es la parte

**[00:43:51]** esto es lo que va a ejecutar el pael a este caso

**[00:43:54]** es el exceonamos

**[00:43:56]** vivo en la parte de

**[00:43:58]** de peloven

**[00:43:59]** aquí tenemos comentarios

**[00:44:02]** lo que es a hecho

**[00:44:03]** el AWS y a ello

**[00:44:04]** si necesitamos utilizar el AWS y comentamos

**[00:44:09]** y descomentamos a AWS

**[00:44:17]** tanto así para la parte del omen como en certificación

**[00:44:23]** y documentado de lo que es a yo.

**[00:44:29]** También la parte de producción también igual.

**[00:44:34]** Así es la forma que utilizamos lo que es a su o a lo que es a lo que es a la que es a la

**[00:44:40]** tenemos acá la GidCogs, es en el Compos, en este, aquí, donde le,

**[00:44:47]** es un manifesto, en donde,

**[00:44:52]** vemos si nuestro código va a pasar antes de subirlo a sonar,

**[00:44:57]** etcétera, si no pasa más del 90, no se va a hacer push.

**[00:45:01]** Tenemos por aquí,

**[00:45:03]** ceramos,

**[00:45:09]** entonces aquí, aquí están las esquillas,

**[00:45:20]** con las que nuestros agentes se van a guiar para que no va a ganar, pues a crear algo

**[00:45:31]** demás que no caramos, pues en la hires, el eice importante, cuál es el porcelo salida de entrada,

**[00:45:39]** esta la estructura del... en la troproilleto el sagon, y se queda así que no has

**[00:45:51]** para que nosotros entro tengan en cuenta.

**[00:45:55]** Además de modo de nuestro,

**[00:45:57]** aquí está este le dice ello por donde

**[00:45:59]** que primero de tocar o cuál es de dentro de tocar.

**[00:46:04]** Aquí te reponso elidades, el flujo de nuestra

**[00:46:09]** este barquetipo, sea,

**[00:46:11]** estructura, la arquitectura, con la que lo creamos.

**[00:46:14]** Y unos ejemplos para que la que sea,

**[00:46:16]** se empació hace.

**[00:46:17]** Teiglas, hablamos de doker,

**[00:46:20]** Londés de cuenta que está motor utilizando la versión 25.

**[00:46:29]** A ver, vamos a que un lado otro.

**[00:46:32]** Este día.

**[00:46:36]** ¿Retir de la este?

**[00:46:37]** Sí, creo que tiene una...

**[00:46:39]** No se ha gustado.

**[00:46:41]** Una consulta del dominio que están contentes de que está.

**[00:46:45]** En este caso, tenemos que ser solo microservicios.

**[00:46:49]** Para dominio, si está estableciendo la...

**[00:46:52]** de lo que es la regulaciones a nivel de que

**[00:46:55]** es los Ecaes y van a ser privados solamente van a estar

**[00:46:59]** a estos dos de el mismo afimanas.

**[00:47:03]** Es no es el agarcaza de canasis.

**[00:47:05]** Pero no, no, no, no, no, no.

**[00:47:06]** No, no, no, no, no, no, no.

**[00:47:07]** No, no, no.

**[00:47:09]** Tenemos varios de los Ecaes, no, no.

**[00:47:14]** De esta persona de todo a hacer un al que

**[00:47:18]** en clases en un niño, tenemos.

**[00:47:21]** La paquetería es el E1 picareo.

**[00:47:26]** ¿Qué tiene?

**[00:47:34]** ¿Qué pasa?

**[00:47:36]** ¿Qué pasa?

**[00:47:42]** En el Mai.

**[00:47:44]** En el Mai.

**[00:47:51]** En el Mai.

**[00:47:53]** En el Mai.

**[00:47:57]** Está.

**[00:48:01]** Para hacerles escucho, ¿eh?

**[00:48:04]** En el Mai.

**[00:48:06]** ¿Cómo está por aquí?

**[00:48:07]** Empecé a un por acá el doviño.

**[00:48:10]** ¿Qué viene el doviño?

**[00:48:18]** La protección.

**[00:48:21]** OK.

**[00:48:22]** Daniel de código la protección de dominio se establez por los cuertos, ya,

**[00:48:31]** prezole información y entra por los cuertos, en este caso,

**[00:48:36]** tenemos aquí la aplicación que se deuso y por acá,

**[00:48:43]** aunque el domano como un puerconado de una adonada de la doca,

**[00:48:47]** hasta este puerto, que hace la positora y para un repositor en este caso,

**[00:48:52]** tenemos que donde se pide actualización hacia la extracción y el del

**[00:49:02]** del lido de un producto, el control del dos a todos es la recibe, ya

**[00:49:14]** evidente lo que los freciendas son la el a todos de entrada de salida,

**[00:49:18]** porque va directamente a lo que toca de Jalcán en otra vez.

**[00:49:24]** Sí, concomdad. Sí, a nivel dominio, pero ¿qué me dice?

**[00:49:29]** ¿Tas un condado que tengo un número que define que es un valor de dinero?

**[00:49:37]** ¿Qué me dice que, totalmente, dinero?

**[00:49:40]** Y no es simplemente un entero, ¿no?

**[00:49:44]** ¿Cómo ha definido eso, Daniela de Dominio?

**[00:49:51]** a mi olio, dominió como la definición número real o...

**[00:49:57]** No lo definió como si fuera una clase de dinero, como tal, de la salud.

**[00:50:04]** A nivel de disculología, ¿no?

**[00:50:09]** Que lo que me está entrando en el opinión es un número y no es de...

**[00:50:15]** No otro tipo.

**[00:50:16]** Esa es que es el río.

**[00:50:19]** Sí, porque el nuevo inésculo se su se lo le va a ver, no que nos lo le le le.

**[00:50:28]** que hay en el bueno, en ese caso,

**[00:50:31]** pues para establecer una clase de un

**[00:50:35]** necesario que proteja ese ese número

**[00:50:39]** que lo que lo que lo que lo

**[00:50:40]** me quiero, no tenemos, pues,

**[00:50:42]** algo que me ha implementado por

**[00:50:43]** protección, son arquitectivos,

**[00:50:45]** en donde, pues, que es más que

**[00:50:49]** todos identifica por la

**[00:50:50]** estructura de carpetas, pero no

**[00:50:52]** se está definiendo una

**[00:50:57]** una protección en sí, hace una clase específica, porque la idea es que los adeptores,

**[00:51:03]** ciertos los puertos, no es lo que ya tiene definido del dominio, no se ha

**[00:51:11]** tocado por otra, y yo, porque por otra, digamos, totalmente de hacer,

**[00:51:17]** de hacer todo.

**[00:51:18]** Ya, el dominio no lo muedefica, nada de internamente, sólo va a recibir y dar información

**[00:51:25]** a través de los adaptadores.

**[00:51:27]** Pero ahí lo que es una es algo funcional.

**[00:51:35]** Entonces, la maqueta es solamente

**[00:51:36]** de dar el prototipo para que tú puedas desarrollar sobre

**[00:51:40]** una noteda lógica de negocio.

**[00:51:44]** En el que hay negocio, que tú quieras implementar,

**[00:51:47]** tú tienes que añadir esa capa de negocio.

**[00:51:49]** Es ese segundo de regalimiento de tu prideliación

**[00:51:53]** de la historia que viene trabajando.

**[00:51:55]** y eso es, para todas las meses y todos los desarrolladores

**[00:51:59]** le envial al cual.

**[00:52:04]** Exacto.

**[00:52:05]** ¿Sos que en el domínio no veo datos,

**[00:52:07]** pero no se impoludos, que estén utilizados.

**[00:52:12]** No, no.

**[00:52:13]** No, pero en el que...

**[00:52:15]** No, no, no se, pues, esa lección de algo,

**[00:52:18]** bien específico.

**[00:52:20]** Entonces...

**[00:52:21]** Claro, no, no, no, no, no, no.

**[00:52:23]** No, no, no, no, no, no, no.

**[00:52:24]** Seña de muchas capas, porque no es el objetivo de todas las meses

**[00:52:29]** hacer esta variación es una maqueta que es de

**[00:52:33]** que es de uso como general.

**[00:52:37]** El que es de acuerdo.

**[00:52:42]** La idea de contar con una estructura de encarpeta,

**[00:52:47]** que a la apariencia en proyecto,

**[00:52:49]** de sonar indica a los fees dentro de esta,

**[00:52:52]** este nivel,

**[00:52:54]** o la pa,

**[00:52:55]** que hayan ustedes a la regal,

**[00:52:57]** lo que sí,

**[00:52:58]** respetar la estructura de niveles y capas, no que es el hecho de presentar.

**[00:53:04]** Dentro de ahí usted pueda agregar el pengeto de la rey, la de negocio que tenga

**[00:53:10]** un teléfono, el paso de uso, puede ir a agregar la estructura o el modelo que está

**[00:53:17]** presentando, eso se tiene que agregar.

**[00:53:20]** Estoy aquí en una agregada, algo adicional que está fuera de la estructura, nos

**[00:53:26]** comentan, nos nos sustentan el porqué y nos tole de daré, nos él visto bueno,

**[00:53:33]** o le inticaré, nos no he visto de ahí por este lado, pero este de estructura que se

**[00:53:39]** deía manejar, que interés sobre la estanda para todas las aplicaciones.

**[00:53:44]** No, nada, nada, como está dando un poco de exáxia.

**[00:53:49]** No, no, no, no, no.

**[00:53:50]** Vígamos, no, no.

**[00:53:51]** Vígamos, no, no, no, no.

**[00:53:53]** Sí, es una carpeta que está fuera de este perfunidad.

**[00:53:58]** Pero es el sal del Eurempisposición.

**[00:54:01]** Si está andando de la estructura no sé, no, que nemos,

**[00:54:04]** que no en que sea, no sea a la característica de mi pipito.

**[00:54:08]** Entre el binio, dentro de un adaptador,

**[00:54:12]** voy a ir a ir. No, no, no le da muy nombre, pero está muy personal.

**[00:54:16]** Entendiendo que se imprempir su alliendo que esta carpeta no iba a estar

**[00:54:21]** a Chico, no, es parte de un domino, entonces lo creo dentro de lo mismo.

**[00:54:24]** Todo es un ataque, lo creo dentro de una, una capa de acerata, un otro

**[00:54:30]** que pueda tener, y voy a enfrentar. ¿Por qué no falle?

**[00:54:33]** No, no sé, no sé, no sé, no sé, no sé, no sé, no sé, no sé, no sé, no sé,

**[00:54:38]** païla en solo valida la estructura del pom de lo que son los la debería de la

**[00:54:43]** historia.

**[00:54:44]** Y ahora hay tenía una de otras preguntas, pero que abajo yo estoy en la

**[00:54:50]** manito.

**[00:54:54]** Sí, estamos en un plero.

**[00:54:57]** Bueno, eso es AM.

**[00:55:02]** Bueno, para continuar pues las torturas,

**[00:55:07]** en este caso, pues ya la de su musolanda de ella, domano y el resto de tu...

**[00:55:14]** Y como la maqueta estaba perdón como está el opinión de la cometación en el

**[00:55:20]** backstage, hay atabores y participaciones, entra esa lida por un día en el

**[00:55:25]** información, sin tocar domano, solamente tocar domano, hasta el de puerto.

**[00:55:33]** y en caso de Józco.

**[00:55:36]** Entonces, el futuro de toda esta...

**[00:55:38]** La crevederia que tenemos está definida,

**[00:55:41]** está dentro de las cils que tenemos.

**[00:55:44]** Sí, la mostró en hace mucho y está aquí en los momentos.

**[00:55:55]** Porque las layers está definido

**[00:55:59]** y está en un practicador aplicativo.

**[00:56:02]** Aquí tenemos 2Main.

**[00:56:06]** Y en facto, altura que lo más grande,

**[00:56:09]** que va a tocar solamente en el grisario salir de la lata, sin es ir a modificar lo que está en el

**[00:56:17]** niño en el caso de uso. Y tampoco es la gente de uso. Ya, el transporte de salida, el

**[00:56:27]** jandel que es el control de errores y se está consumiendo la pieronor y el autor de salida. En

**[00:56:38]** en el caso el persisterate, el mapa que me había la información,

**[00:56:44]** en este caso, si pronto hay un espacio que no es aceptado,

**[00:56:49]** pero va a eliminar, o lo va a poner, va a simbolizar con otros cartateras.

**[00:56:57]** Entonces, esto son Eta e King,

**[00:57:00]** pero la interpreta de otras naturales,

**[00:57:03]** y va a crear cada juego de lo que ya está establecido.

**[00:57:09]** Esto.

**[00:57:12]** Pusico que entra cosa.

**[00:57:15]** Maraquí saló en la Gidgox,

**[00:57:17]** entiendelo que se suede y

**[00:57:21]** de acuerdo a lo que se construyan de acuerdo

**[00:57:25]** que construyan en la maqueta de pasar

**[00:57:28]** ciertos test y esos test

**[00:57:31]** le van a decir

**[00:57:34]** si su proyecto o lo que implementaron

**[00:57:38]** pasa el cobrez de sonas cierto, tienen que ser maternamente por ciento.

**[00:57:43]** Ya está el poco donde se consumen el genesis y demás de vendencias que

**[00:57:53]** estamos utilizando.

**[00:57:56]** Ahí, andrés, con la primera quinta, se hay en vergonosa una quincita de

**[00:58:00]** ¿Cuánto es el domo? ¿Sicó en las tardes? Andrés tengo una consulta en la carpeta del

**[00:58:12]** SRC en lo que se apliquechó en mi domé, si la puedes abrir por favor, es que veo que en

**[00:58:18]** la estructura estás o bueno, se está aplicando el por, porque se ve esta duplicación y

**[00:58:26]** porque no dejar un solo por en el domen y adentro el por y lo que es dejar lo que

**[00:58:37]** es esto input, el opput y el interactor que es donde vienen como los

**[00:58:44]** las interfaz de los controladores, de los casos de uso y repositores. Entonces,

**[00:58:55]** Esa es nuda que se debe dos por ahí.

**[00:58:59]** Ok, la idea de que estoy en prelaqueatura de Segona, que se parar, tarea,

**[00:59:04]** ¿serto?

**[00:59:05]** Que uno no se toque con otro para que no salte nada.

**[00:59:09]** O para que cuando quiere hacer una modificación,

**[00:59:13]** que no afecte a la mayoría del proyecto.

**[00:59:16]** Entonces, es por solamente el por es el,

**[00:59:21]** en este caso, el caso de su real y tiene un implemento.

**[00:59:24]** este implemento es el contrato. Para través de este contrato se comunica este caso

**[00:59:32]** digamos, el controller, cierto. Y hace que este contrato no se modifique o no altere

**[00:59:42]** información que estas recidas en lo que eso te buso. Si tú quieres agregar digamos que

**[00:59:50]** otra clase

**[00:59:55]** ¿Cómo he dit?

**[00:59:56]** Ya mude similar

**[00:59:57]** ¿Cómo he dit establecido?

**[00:59:58]** Tás de notar que ver con...

**[01:00:00]** ...le ha dit de esta clase, entiende. Entonces, ¿qué hace por qué tener el port? El port nos ayuda a que solamente se maneque la data a través de los contratos.

**[01:00:17]** Si se fican, a ver, momento, por ejemplo, el contrato está aquí, tenemos un puño aquí en el fin.

**[01:00:29]** Entonces, la idea es que se separar,

**[01:00:35]** como se trabaja en esta carpeta,

**[01:00:40]** ya para que no haya para cuando el producto sea el proyecto sea escalable,

**[01:00:46]** cierto, no se altera de manera fácil o no se reatrocar,

**[01:00:50]** como digamos que el nombre de una clase,

**[01:00:53]** como un procono trae, con una clase que ya está definida.

**[01:00:56]** ¿Entienden?

**[01:00:57]** Bien, mío, ¿sá es cierto?

**[01:01:01]** Sí, yo entiendo que la carpeta por adentroan los contratos de sus interfaces.

**[01:01:11]** Si no que pues, yo no tan, pues no tan no es como crear dos carpetas por,

**[01:01:20]** en sí, sino que dentro del domain se puede crear la carpeta pon y adentro las subcarpetas,

**[01:01:27]** una para los casos de uso, una para los controladores y otra para el repositorio.

**[01:01:33]** Sí, para hablarlo de este por más ordenada.

**[01:01:36]** Estoy por si hay ahí.

**[01:01:40]** Estoy ya, estoy ya, estoy ya también tiene lógica.

**[01:01:43]** También es perfecta.

**[01:01:45]** Y bueno, en ese caso,

**[01:01:47]** es ese día, habría que mirar,

**[01:01:50]** es sigo o te más,

**[01:01:52]** pero son también se nos acuerdos porque

**[01:01:54]** es ese día.

**[01:01:55]** En res,

**[01:01:56]** es la maqueta que estamos dando nosotros

**[01:01:58]** y, igual, cada equipo,

**[01:01:59]** puede revisar y ver que es

**[01:02:02]** su estructura, nosotros desde los pyren, validamos lo que son el pom, es el

**[01:02:10]** la rol de dependencias y lo que es el de vos propósito.

**[01:02:14]** Luego, la estructura que estamos dando es una estructura estándat,

**[01:02:17]** pensado en lo que es el escalamiento.

**[01:02:20]** Si el equipo decide trabajar en modelo más significado, más acorde a la alcance de su aplicación,

**[01:02:27]** es ello.

**[01:02:30]** no me los no daro a dar una capa personalidad.

**[01:02:35]** ¿Ahora no sea el sato?

**[01:02:38]** El Racer yo lo púman y encardeca equipo,

**[01:02:41]** o sea yo lo púman y encaramil manera.

**[01:02:43]** Pero obviamente respetando la arquitectura diagonal.

**[01:02:46]** Es también barreloso.

**[01:02:48]** Alisto, alisto.

**[01:02:50]** Es lo que es.

**[01:02:52]** Yo me gustó.

**[01:02:57]** Ok, alguien me da a otra movida.

**[01:03:01]** Así está bien.

**[01:03:03]** por el hexagonal, veamos un poco de lo que es una vez que es un

**[01:03:08]** arrego más sencillo y luego nos puedo realizar los que es en el país que es

**[01:03:12]** le interés como un par de todos, porque lo seguimos desarrollando en Ashurt y cuando

**[01:03:18]** ya en mi gran lo no puedo de reingirarte la manera transparente.

**[01:03:23]** Esto me quiero a mente e declarando con el GTP,

**[01:03:28]** en este caso, en Bc,

**[01:03:32]** pues vamos a ver cómo.

**[01:03:37]** Venga, vamos bien de G9,

**[01:03:39]** y la emoción de nombre,

**[01:03:40]** con el GTP, también,

**[01:03:43]** en Bc,

**[01:03:54]** al que esto.

**[01:04:18]** Bueno, aquí tenemos el...

**[01:04:20]** No perdente algún momento.

**[01:04:49]** Esto continuamos.

**[01:04:51]** Bueno, la estructural del MBC,

**[01:04:53]** tenemos

**[01:04:54]** Vesnes, control el mode y repositorio.

**[01:05:02]** Ya es la chova principal que escucha.

**[01:05:07]** Y llama Resin.

**[01:05:08]** Dentro del NPC tenemos lo que es Disney,

**[01:05:12]** también lo mismo como similar al port,

**[01:05:16]** una interface que también no toca lo que va en el modelo,

**[01:05:22]** modelo, cierto, aquí en el modelo tenemos unos y ser tío manejo de errores,

**[01:05:34]** aquí está el caso la entidad y tenemos en el control de los ditipos,

**[01:05:43]** el rol también, a pie que van a perder, llevando el que a través de el poder rores,

**[01:05:50]** también maneca los errores, los recuerdos, los responsibles, el más peo que le hace al

**[01:06:01]** alapio, cuando ya sepan los envío a mi formación, una satiria a mi formación, en

**[01:06:06]** este caso más peo a nombre y de de crees, las estructuras de esta, es cierto, un

**[01:06:15]** el horro positivo y muy chumadas fácil, menos no tan confio a cómo el el exágono,

**[01:06:21]** pero la idea es la misma de que la información, cierto, el nuevo y lo que se establezca,

**[01:06:27]** las clases que se establecan, se maneja a través de interface o de contratos,

**[01:06:32]** para que no haya una buena habilidad por mediante de las apps.

**[01:06:40]** Ya, ese tiene una una, si tiene cierta parte de seguridad ahí.

**[01:06:46]** Por acá tenemos también el CFG de Bob ProPiertes,

**[01:06:49]** en donde igualmente seleccionamos la no de colacamos a trabajar, les comentando y comentando

**[01:06:56]** en ella y ya en las partes ya se adeló, certifica ello y producí. Aquí lo mismo

**[01:07:02]** docks para las esquels, para nuestros agentes, tenga un poco de ayuda o sepan entender

**[01:07:10]** que lo que queremos hacer si alterar la tripuquía de establecida.

**[01:07:16]** Entonces, aquí está lo que es que el Corech,

**[01:07:20]** la mencioné también en la parte de de resagunad,

**[01:07:26]** entonces, se está todo hacer lo mismo,

**[01:07:30]** pero las torturas la única que cambia.

**[01:07:33]** La tortura es la única que cambia.

**[01:07:36]** Por acá tenemos el maque,

**[01:07:39]** aunque los agentes vende un principio.

**[01:07:45]** Y en el pongo, donde se está consumiendo,

**[01:07:47]** que en ese 4.0, en este caso aquí tenemos las dependencias.

**[01:07:57]** A ver, en dependencias hay algunas personas llamadas,

**[01:08:05]** directamente, otras se consumen de genes y cuando directamente

**[01:08:13]** tomó un Unity, Unity, Monquito, Pp, G, RPC,

**[01:08:23]** y bueno, demás, que también se aconso con el tema de Unity framework.

**[01:08:27]** aquí estamos importando, pues a debajo a Naguval, Jason también, a te que

**[01:08:36]** soy 3, etcétera. Bueno, por este lado, ahora vamos para el

**[01:08:45]** Coff, el serverless, aquí lo llamamos con interpe serverless.

**[01:08:53]** Serverless es el arquético que va a remplazar a lo que era la generación de

**[01:09:02]** funciones, que está pensado especialmente para aslu y utilizado lo que es el

**[01:09:08]** de librería de aslu para poder hacer el acto de petránico.

**[01:09:14]** Este caso vamos a utilizar maquetas arriba a las todas, hay que guardar el

**[01:09:19]** endres.

**[01:09:38]** como bueno, aquí tenemos la acronación del serverless.

**[01:09:43]** Y en vez leo, tiene la balandá, ¿no?

**[01:09:48]** Sí, sí, sí, sí.

**[01:09:49]** Eguén que tal, entre cómo estamos cambiando de azorfun,

**[01:09:55]** hacer las azorfun, que entiendo que son los lambdas.

**[01:09:58]** En azorfun, ya entendíamos ahí el bien distintas configuraciones

**[01:10:04]** para temas del director,

**[01:10:07]** temas de, por ejemplo,

**[01:10:10]** TIG, CASCA.

**[01:10:12]** Hay una solución que están poniendo así para eso,

**[01:10:15]** porque si teníamos en las partes de los funciones,

**[01:10:18]** aquí no se, porque ahí cuando explicaste,

**[01:10:22]** lo delando, es en los diagramas no vi esos disparadores.

**[01:10:27]** En realidad, es una maqueta básica.

**[01:10:30]** El de Ashure Functions está detecando,

**[01:10:32]** más no se están en plazando, se está el he estado o un costado lo que quieran aún

**[01:10:38]** utilizar a Shere Function para un celía exclusivas, el diferente de Aschu todavía está disponible.

**[01:10:47]** Entonces vamos a poder seguir creando a su función, por ejemplo, para Kafka, a Java y servicios

**[01:10:53]** así.

**[01:10:55]** Sí, sí pueden crearlos y pueden desotterarlo.

**[01:11:01]** este está pensado en una pronta a mi en

**[01:11:03]** pues ya de las es decir, es que el pronto

**[01:11:05]** vayan a mirar hacia a velobles o también su

**[01:11:10]** distanciación en a velobles.

**[01:11:12]** Ok, mi oles,

**[01:11:14]** yo soy un poco.

**[01:11:19]** Bueno, para aplicarle lo que como

**[01:11:25]** funciona, el que te puede

**[01:11:27]** serverles,

**[01:11:27]** como les den mencioné la

**[01:11:31]** documentación, el que no

**[01:11:32]** cuerto principal en este caso

**[01:11:34]** el cor, model.

**[01:11:35]** Aquí en este tenemos que

**[01:11:40]** un responso, ser de un recuest, y esta madran con un respondero y cuando se hagan

**[01:11:47]** llamado por un llamado mediante las, de la dirección establecida, la establecida,

**[01:11:55]** para ello tenemos que, en el ento y hay hecho, podramos el cliente esparcer,

**[01:12:06]** para que se va a hacer un número de documentos,

**[01:12:10]** cada uno de ellos tiene un pón que consume

**[01:12:15]** la actualizada a dos agentes y también videos a 4.0.0

**[01:12:19]** este es el pón del cuerpo, el pón para ello

**[01:12:29]** 4.0, entonces, aquí te vamos a hacer asio funciones

**[01:12:33]** al bull y parado bluese, también con 4.0

**[01:12:42]** lo que es el Andal y Acor

**[01:12:47]** rentos y ya para los dos.

**[01:12:50]** Que hace cada uno de estas estas clases.

**[01:12:58]** El cor emite para que tenemos una estructura de un parseo,

**[01:13:06]** para primer ese parseo, le un diállio,

**[01:13:10]** el diállio, si fae,

**[01:13:13]** que hay cosas de este código.

**[01:13:20]** ¿Qué?

**[01:13:23]** Es muy grande.

**[01:13:26]** ¿Sí?

**[01:13:28]** No, no, no, no, no, no.

**[01:13:30]** Ok, bueno, tenemos aquí el que este parcer es parcer link,

**[01:13:35]** que le estamos dando, dependiendo la información que le estamos dando en el

**[01:13:42]** traen nuestro link y aquí está mostrando que rur, dependiendo

**[01:13:51]** el link, ya sea este caso consultando clientes cierto, que rur de mostrar si

**[01:14:00]** momento de ingresar un nombre que resulta un cliente de tema. Entonces, ¿qué pasa? Este cuerpo

**[01:14:06]** envía cierta información a través de Azure o AWS. Entonces, y viceversa ya sea Azure,

**[01:14:18]** dependen que en ejecute y ya sea Azure o AWS van a ir al cuerpo y vamos a la información que se trae

**[01:14:25]** por ese lado, esa es la estructura de carpeta, se trata de que separamos la carpeta de

**[01:14:39]** ter, separa lo que es todo lo que es todo lo que es, en este caso lo funciona andar,

**[01:14:44]** como manicomo la manija, tenemos lo que es el server, este es este es el cuerpo,

**[01:14:53]** y para asun de esta fórmula.

**[01:15:06]** Este es uno de los adentadores que consumen el cuerpo.

**[01:15:13]** Y por aquí, tenemos un aumento de la skill para que nuestros agentes

**[01:15:22]** entiendan cómo está construido esta parte, esta estructura para asurilando.

**[01:15:29]** vamos a ver cómo están con los test, aquí se la te falta de llore, en este caso

**[01:15:36]** de cada uno, son los altadores para el local, para AWS, se crea un punto de

**[01:15:47]** llar, a través de este, pues es un podcast, un punto de llar y ese llar se

**[01:15:54]** se es punto con esto, creciendo la la la la la la la, y en el deo

**[01:16:02]** a partir de los propartistas.

**[01:16:09]** También utilizamos, ya sea, lo lo es, o sea,

**[01:16:16]** lo flas funcion, lo es el funcion, lo lo es el ando.

**[01:16:20]** Acaje, se llama un poco diferente.

**[01:16:22]** En los esquites, tenemos lo que he de coptambienes,

**[01:16:27]** por ahí, que el plazó de los propogas,

**[01:16:32]** y acá está el agenda, me también que por la estructura,

**[01:16:36]** definiendo en el telecritetura como se maneja los poder, el poder del get, los errores y si

**[01:16:42]** hay que popularar con nuevo, como se maneja lo que me vi en aillud y lo es, yo, el real me,

**[01:16:53]** me cerraré un humano, como se maneja de esta función, ya, que tenemos, aérr, si no soy mal, acá no le

**[01:17:12]** de nuestra misma desorabilidad.

**[01:17:14]** Aquí estamos en la derecha de protección de cómo

**[01:17:19]** es esta maqueta trabajación.

**[01:17:23]** Aquí te en el cor que lo que le mostré,

**[01:17:31]** verte acá,

**[01:17:32]** esta parte del cor que es el modelo de la modelo de la construcción.

**[01:17:36]** Tenemos el cuerpo del preento,

**[01:17:38]** entonces, cuando decutamos ya sea,

**[01:17:40]** yo, os escuchamos a ULEOS,

**[01:17:42]** este hace la peticillo,

**[01:17:44]** el cuerpo, el cuerpo responde.

**[01:17:48]** Esa es la maestra, es lo que te le hacemos tan no para poder utilizar.

**[01:17:53]** Oayo, oayo, perdón, oayo, roado, oayo, oado, oayo, oado, oayo,

**[01:17:56]** dentro de este repudo, este proyecto en la que la hago en la misma que te eso,

**[01:18:05]** lo que está prohibido, las que doctora de paquete, el carpeta,

**[01:18:09]** que tenemos, el expliquio ahorita, el cor,

**[01:18:15]** cada uno de los adatres consumiendo el cor que tiene el cor y cada uno es

**[01:18:26]** accesible y seleccionando uno de las noves en el trabajo propio. Ya ya se que no

**[01:18:36]** hace cada uno de las notas su evento también utilizada con Java, le aprendo 4.1,

**[01:18:42]** en sailer la salida, vamos a ser mal y aison,

**[01:18:47]** la separa de coesos,

**[01:18:50]** respons, ya como responde como rega,

**[01:18:55]** aunque después en Azure o en cada lo es,

**[01:18:58]** vamos a mostrar lo que al cuerpo el cuerpo es en lo caldo,

**[01:19:05]** entonces esta forma,

**[01:19:07]** es como funciona otra baja, esta maqueta de ser perfecto,

**[01:19:12]** algo no tiene algo no pregúntica o si te quedas lo claro

**[01:19:16]** este caso tenemos que ver

**[01:19:24]** si hay alguna última pregunta nos quedan un par de los dos de la sesión

**[01:19:35]** eso sería en realidad el stack que estamos liberando las herramientas tan disponibles

**[01:19:40]** desde IPK

**[01:19:42]** de esta la instalación está disponible también en Bugs Edge

**[01:19:46]** es identico como si se salaba IPK

**[01:19:50]** En el mercado, una de las maquetas están disponibles ya desde ya,

**[01:19:55]** y se pueden descargar y delizar.

**[01:19:57]** A mi por compicer, la maquetas que han sido presentadas,

**[01:20:00]** a mi le ha de ser los labolas y los el loti free in world

**[01:20:06]** que está también disponibles de el pacto y por lo que van a poder ejecutar

**[01:20:11]** y al mar su jarff.

**[01:20:13]** El mismo modo en Jenkins, está disponible la ejecución de la creación

**[01:20:17]** y en la opción de mis de estos microservicios para poder llegar en sus dispospompidios de clasdas.

**[01:20:25]** Y, entonces, sería.

**[01:20:29]** Entonces, una pregunta de...

**[01:20:33]** ¿Cuzce Walter?

**[01:20:35]** Sí.

**[01:20:36]** Hola, ¿qué tal?

**[01:20:38]** Una cosa, respecto a nivel de expligen, en este caso, como este bueno,

**[01:20:44]** aquí me mostró lo que es para a Chur, que es la doble atención, ¿no?

**[01:20:48]** y a nivel de pí va a continuar en dos pañas o un solo en pañas para lo que es,

**[01:20:54]** bueno, más que todos quiero saber que si va a continuar, va a continuar dos pañas

**[01:20:59]** lo que es para la gachura y a doblecer o como se va a manejar ahí a nivel de bien

**[01:21:05]** quiso.

**[01:21:06]** El equipo o el proyecto que se que concreta su migración hacia AWS va a

**[01:21:13]** o tener un espacio de trabajo en Jenkins para que pueda desplegar bajo su repuso generados.

**[01:21:19]** A esto me refiero al Eca, ese secret mal, el del barrio pueda abundar y generar sus

**[01:21:26]** sus ataques.

**[01:21:27]** Ahí está el momento, a cumplir un poco, o sea, de acá los índipasos, este es el primer paso.

**[01:21:37]** la entrega de este

**[01:21:41]** este activo

**[01:21:44]** es para vivir en un poco de inicia

**[01:21:47]** ya su desarrollo

**[01:21:48]** y en próximos pasos que se viene

**[01:21:50]** y a la integración a nivel de

**[01:21:53]** voz

**[01:21:54]** que ya la trabaja en el equipo de

**[01:21:57]** de debo

**[01:21:58]** trabaja en el nivel de

**[01:22:00]** desarrollo de los pailan

**[01:22:02]** o a lo hacer la estrategia

**[01:22:04]** cómo se vea a trabajar si se

**[01:22:06]** a mantener bajo el no-pai la que ya existe o hacer no-pai la eso lo son los siguientes

**[01:22:12]** pasos que se van a estar trabajando. Y igual se le va a comunicar cuando ya se libere,

**[01:22:19]** hasta que usted puede hacer de fieguer correspondiente en su ambiente de de de avedoleso

**[01:22:27]** o de a hacer un caso que continuen. Por eso sería el chico, muchísimas gracias a los

**[01:22:36]** de una presencia y por su atención, muchas gracias a mi especial, es un trabajo

**[01:22:43]** de un deshado amplio y la serie por hoy, esperamos el jueves a mi tiempo.

**[01:22:51]** Aquí es un cajal cinco. El jueves a la cinco para ver para seguir viendo la diversidad

**[01:22:56]** de pios. Gracias. Gracias a todos, politea.

**[01:23:01]** Muchas gracias, tal vez.

**[01:23:05]** Gracias.

