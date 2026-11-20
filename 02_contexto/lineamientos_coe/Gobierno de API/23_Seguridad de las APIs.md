---
title: "Seguridad de las APIs"
module: "Gobierno de API"
source_html: "23.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Seguridad de las APIs

Hoy en día el consumo de Application Programming Interfaces (APIs) son criticos para la estrategia de transformación digital, por ello es crucial que se cuenten con diseños seguros así como mecanismos que permitan a los usuarios, empleados, o aplicaciones (aplicativos web y movil o web apis) autenticarse para lograr consumir los servicios de la organización. 

La seguridad de las APIs en el proceso de proteger las API de los diferentes tipos ataques que existen, debido a que las APIs se usan con mucha frecuencia y permiten el acceso a datos y funciones de software confidenciales, se están convirtiendo en un objetivo principal para los atacantes, por consecuente al ser este proceso un componente clave de la seguridad de las aplicaciones web pueden tener vulnerabilidades como autenticación y autorización rotas, falta de limitación de velocidad e inyección de código. Por ello se deben realizar pruebas periodicamente para identificar vulnerabilidades y abordarlas utilizando las mejores prácticas de seguridad.

## OWASP[](23_Seguridad%20de%20las%20APIs.md)

El aumento de las amenazas de seguridad relacionadas con API en los últimos años ha llevado a la comunidad Open Web Application Security Project (OWASP) a publicar API Security Top 10, que ayuda a crear conciencia sobre los problemas de seguridad de API más graves que afectan a las organizaciones. Estos son:

### API 1:2019: Broken Object-Level Authorization (BOLA)[](23_Seguridad%20de%20las%20APIs.md)

Las APIs crean una amplia superficie de ataque potencial porque exponen con frecuencia endpoints que manejan identificadores de objetos. Normalmente implementada a nivel de código, la autorización a nivel de objeto es un mecanismo para controlar a qué objetos pueden acceder los usuarios y cómo pueden acceder a los objetos autorizados. En las aplicaciones modernas, los mecanismos de autorización y control de acceso son diversos y complejos. Los desarrolladores de software a menudo se olvidan de aplicar incluso las comprobaciones de autorización existentes que implementa una aplicación como parte de una infraestructura adecuada antes de acceder a un objeto.

Muchos endpoints de API son vulnerables a la autorización de nivel de BOLA. Los atacantes pueden explotar fácilmente estos puntos finales de API débiles mediante la manipulación de un ID de objeto dentro de una solicitud de API que se envía. El componente de servidor de las aplicaciones basadas en API no rastrea completamente el estado del cliente. Más bien, para elegir opciones de acceso a objetos, el componente del servidor generalmente se basa en ID de objetos y otros parámetros enviados por el cliente. Por lo tanto, estos tipos de vulnerabilidades son inherentemente comunes en las aplicaciones basadas en API.

Independientemente de la sensibilidad de los datos o de cómo se clasifiquen los datos, cualquier acceso no autorizado a los datos a través de este tipo de fallas de autorización es grave y difícil de detectar. Las verificaciones de autorización a nivel de objeto deben implementarse en cada extremo de API que recibe ID de objeto y realiza acciones en los objetos correspondientes. Para verificar que el usuario que inició sesión tiene acceso para realizar la acción solicitada en un objeto solicitado, estas comprobaciones deben realizarse continuamente durante una sesión.

Los ataques exitosos de BOLA pueden resultar en la adquisición total de la cuenta. Por ejemplo, un atacante no autorizado puede cambiar las credenciales de la cuenta al comprometer un flujo de restablecimiento de contraseña. La autorización incorrecta a nivel de objeto rota también puede resultar en la exfiltración, visualización, modificación o destrucción de datos no autorizados.

Muchos controles de seguridad tradicionales pasan por alto los ataques BOLA porque no logran establecer el uso normal de la API ni comprender el contexto de la API. Para prevenir con éxito estos ataques, las soluciones de seguridad de API web deben dominar la lógica comercial de una API para detectar cuándo los usuarios autenticados intentan obtener acceso no autorizado a los datos de otros usuarios. Para comprender qué tipo de uso es normal y profundizar la comprensión del contexto, es necesario analizar grandes cantidades de tráfico API.

### API 2:2019: Broken User Authentication[](23_Seguridad%20de%20las%20APIs.md)

La autenticación de la API es complicada y puede estar al borde de la confusión. Puede que no esté claro para los ingenieros de software y seguridad cómo se debe implementar correctamente la autenticación o dónde se encuentran los límites de la autenticación. Además, no siempre es posible en la comunicación API directa solicitar a las máquinas o a los usuarios factores de autenticación y credenciales adicionales. Además, especialmente si los mecanismos de autenticación son públicos o están totalmente expuestos, los atacantes consideran que los mecanismos de autenticación son objetivos fáciles.

Estos problemas hacen que la pieza de autenticación de la seguridad de la API sea potencialmente vulnerable a muchas vulnerabilidades y ataques de autenticación avanzados, incluidos el descifrado de credenciales, el relleno de credenciales y la fuerza bruta de autenticación.

Básicamente, hay dos razones por las que la autenticación en las API es un punto problemático. La primera es que los puntos finales de la API no son los mismos que los puntos finales estándar; son responsables de la autenticación y, por lo tanto, deben ser tratados de manera diferente, con capas adicionales de protección implementadas.

La segunda es que los mecanismos con frecuencia se implementan incorrectamente, ya sea en casos inapropiados o sin la debida consideración de los vectores de ataque. Un ejemplo de un mecanismo mal implementado podría ser un mecanismo de autenticación diseñado para una aplicación web para sitios de comercio electrónico que se usa para una aplicación implementada en dispositivos IoT.

Alguno factores técnicos que pueden causar una autenticación rota en las API son:

- Contraseña con bajo nivel de complejidad
- Umbrales de bloqueo de cuenta faltantes o excesivamente altos
- Falta el historial de contraseñas
- Duraciones excesivamente largas para las rotaciones de certificados y contraseñas
- No implementar correctamente la autenticación basada en certificados mediante el aprovisionamiento de certificados únicos por dispositivo
- Autenticación expuesta en solicitudes GET y URL
- Falta de validación de autenticación
- Aceptación de API Key (ClientId & ClientSecret) únicamente como medio de autenticación
- Uso de cifrados débiles.
- Uso de tamaños de clave pequeños en algoritmos de hash o cifrado
- Mala elección de algoritmos según el caso de uso

### API 3:2019: Excessive Data Exposure[](23_Seguridad%20de%20las%20APIs.md)

Las APIs suelen confiar en que los clientes filtren los datos y envíen más información de la necesaria en una respuesta de la API. Esto significa que es la aplicación cliente la que tiene que mostrar una vista a los usuarios. Por lo general, los atacantes realizan estas acciones dando seguimiento al tráfico, buscando datos sensibles como direcciones de correo electrónico, números de cuenta, tokens de acceso y números de teléfono que no deberían ser devueltos.

Los desarrolladores de software a veces intentan implementar APIs sin tener en cuenta la sensibilidad de los datos expuestos, ya que las APIs se utilizan como fuentes de datos. Las herramientas tradicionales de detección en tiempo de ejecución y de escaneo de seguridad a veces detectan este tipo de vulnerabilidad, pero carecen de la comprensión profunda del contexto de la API y del diseño de la aplicación para diferenciar entre los datos sensibles que no deberían ser devueltos y los datos legítimos que se devuelven desde la API.

Las herramientas de seguridad tradicionales suelen emplear el filtrado básico de mensajes y la concordancia de patrones para identificar patrones de expresiones regulares (regex), o qué tipos de datos son sensibles. Estos filtros son buenos para detectar tipos de datos sensibles, como los números de cuenta financiera o los campos que están bien definidos. Sin embargo, como no comprenden los flujos de la lógica empresarial ni el contexto de la API, producen demasiados falsos positivos, alertas y solicitudes bloqueadas, y pueden perjudicar el rendimiento. Los equipos suelen utilizar las pasarelas de la API para mediar y asegurar las llamadas a la API que contienen datos sensibles y hacer frente a este problema.

Una buena solución de seguridad para pasarelas de API debería ofrecer estas capacidades relacionadas con la exposición excesiva de datos

- Identificar la amplia gama de tipos de datos sensibles que pueden presentarse en las solicitudes y respuestas de la API
- Supervisar y rastrear los datos sensibles
- Proporcionar una línea de base y acceso a la API por punto final y por usuario
- Identificar el consumo excesivo de datos sensibles
- Ofrecer un contexto profundo de la API y un espectro de acciones de respuesta
- Reducir las alertas o las solicitudes bloqueadas de las transmisiones legítimas de datos sensibles.

### API 4:2019: Lack of Resources and Rate Limiting[](23_Seguridad%20de%20las%20APIs.md)

Las solicitudes de la API consumen recursos de CPU, memoria, red, almacenamiento y otros, pero cuántos se necesitan para satisfacer una solicitud depende en gran medida de la lógica empresarial del punto final y de la entrada del usuario. Cuando las API no restringen el número o el tamaño de los recursos que los usuarios o clientes pueden solicitar, esto puede afectar negativamente al rendimiento del servidor de la API, provocando una denegación de servicio (DoS). También aumenta la probabilidad de que se produzcan ataques de enumeración y de fuerza bruta -incluidos los ataques automatizados, como el descifrado de tokens y de credenciales- contra las API que proporcionan funciones de obtención de datos y de autenticación.

La falta de limitación de recursos permite a los atacantes lanzar ataques de denegación de servicio a nivel de aplicación, abrumando las aplicaciones con una sola llamada a la API en algunos casos, afectando a la capacidad de respuesta y al rendimiento de las aplicaciones o haciendo que no respondan. Estos ataques van más allá de afectar a la disponibilidad, exponiendo potencialmente la API, la aplicación o el sistema a una excesiva fuga de datos y a ataques de autenticación.

La falta de limitación de la velocidad permite a un atacante enviar grandes volúmenes de solicitudes de API para forzar las credenciales de inicio de sesión, exfiltrar grandes cantidades de datos, saturar los recursos del sistema o enumerar rápidamente a través de grandes conjuntos de datos.

Los controles de seguridad tradicionales suelen proporcionar una limitación de velocidad estática o básica. A escala, son difíciles de aplicar, sobre todo porque los equipos de seguridad pueden carecer del contexto de diseño de la aplicación que les permitiría frustrar a los atacantes aplicando límites sin perjudicar la funcionalidad del negocio. Muchas soluciones no analizan las solicitudes y respuestas salientes, o carecen del contexto necesario para entender cómo es un valor normal, y por lo tanto pasarán por alto los ataques de seguridad de la API centrados en abrumar la aplicación con un único valor de parámetro de la API manipulado.

El software de seguridad de la API eficaz y otras soluciones de seguridad de la API hacen frente a la falta de recursos y a los riesgos de limitación de la tasa mediante

- Identificando las alteraciones de los valores de los parámetros de la API y las llamadas a los puntos finales de la API que se salen del uso normal
- Analizando todo el tráfico de la API, incluido el tráfico de salida
- Creando una línea de base de comportamiento típico
- Identificando las desviaciones de la línea de base.

### API 5:2019: Broken Function-Level Authorization[](23_Seguridad%20de%20las%20APIs.md)

A menudo, los fallos de autorización son causados por una autorización mal configurada o mal implementada. La autorización a nivel de función rota (BFLA) y la BOLA son algo similares en el sentido de que ambas se crean al aumentar la complejidad de las funciones, aunque en la BOLA los atacantes se dirigen a los objetos con los que interactúan las API. En BFLA, los atacantes se dirigen a las funciones de la API, intentando explotar las vulnerabilidades para escalar privilegios vertical u horizontalmente.

Las llamadas a la API son predecibles y están bien estructuradas, lo que hace que los atacantes descubran fácilmente estos fallos en las API. Los atacantes pueden interceptar y manipular las solicitudes de la API que se originan en las aplicaciones de los clientes o enviar solicitudes legítimas de la API a un punto final de la API al que no deberían poder acceder para explotar las vulnerabilidades de autorización a nivel de función rotas. Esto les permite crear y eliminar cuentas, obtener acceso a recursos no autorizados, tomar el control de las cuentas de otros usuarios u obtener acceso administrativo escalando privilegios.

Las soluciones deben basarse en patrones de acceso HTTP típicos tanto por usuario como por punto final de la API de forma continua. Esto puede permitir la detección de métodos HTTP enviados a puntos finales de API específicos o llamadas con parámetros inesperados. Como resultado de las modernas prácticas de desarrollo y lanzamiento, las APIs pueden experimentar rápidos cambios, lo que hace que la línea de base continua sea crucial.

### API 6:2019: Mass Assignment[](23_Seguridad%20de%20las%20APIs.md)

Para ayudar a acelerar y simplificar el desarrollo dentro de los marcos de trabajo de las aplicaciones modernas, los desarrolladores suelen utilizar funciones que vinculan la entrada del cliente a objetos internos y variables de código de forma automática. Los atacantes pueden convertir esto en su ventaja sobrescribiendo o actualizando propiedades de objetos sensibles que deberían haber permanecido ocultas. Estas vulnerabilidades de asignación masiva también se denominan vulnerabilidades de inyección de objetos o autobinding.

Para explotar las vulnerabilidades de asignación masiva en las APIs es necesario un profundo conocimiento de la estructura de la API, de la lógica de negocio de la aplicación y de las relaciones entre los objetos. Por supuesto, las APIs exponen los nombres de las propiedades y la implementación subyacente por diseño. Sin embargo, los atacantes también pueden explorar otros puntos finales de la API, sondear la API para intuir las propiedades de los objetos, leer la documentación de la API, realizar ingeniería inversa del código del lado del cliente o provocar una respuesta informativa de la API proporcionando cargas útiles de solicitud con propiedades de objetos adicionales.

Hasta cierto punto, las APIs deben ser expuestas para facilitar el intercambio de datos y la funcionalidad. Esto hace que las APIs y las aplicaciones basadas en ellas estén más expuestas a las vulnerabilidades de asignación masiva. Los objetos de las aplicaciones contienen hoy en día numerosas propiedades. Muchas de estas variables, como el nombre de usuario o la dirección, pueden ser actualizadas directamente por el cliente, pero los derechos de acceso de los usuarios y otras propiedades sensibles no deberían estar en la misma categoría.

Si un punto final de la API convierte automáticamente los datos proporcionados por los clientes, como los pares de atributos-valores JSON, en propiedades internas de los objetos sin evaluar el nivel de exposición y la sensibilidad de las propiedades, es vulnerable. Normalmente, las vulnerabilidades de asignación masiva surgen al vincular los datos proporcionados por el cliente a los modelos de datos sin filtrar adecuadamente las propiedades de los datos basándose en una lista permitida.

El resultado de un aprovechamiento de las vulnerabilidades de asignación masiva es un atacante que puede actualizar las propiedades de los objetos para manipular los datos, escalar privilegios y eludir los mecanismos de seguridad. Por ejemplo, un atacante podría alterar una llamada a la API para actualizar su cuenta, saltándose el proceso de inicio de sesión único y seguro, y escalando sus privilegios y su rol a "admin".

Para hacer frente a las vulnerabilidades de asignación masiva, las soluciones de seguridad de la plataforma API deben ser capaces de

- Generar un perfil de comportamiento normal y de referencia de la API de forma continua
- Identificar a los atacantes durante la fase de reconocimiento, ya que exploran la API para conocer la lógica empresarial y la estructura de la API
- Identificar solicitudes de API manipuladas con parámetros no autorizados y otras actividades anómalas de la API
- Identificar las llamadas a la API que contienen parámetros atípicos adicionales y un comportamiento anómalo.

### API 7:2019: Security Misconfiguration[](23_Seguridad%20de%20las%20APIs.md)

Esta categoría incluye básicamente una amplia gama de desconfiguraciones de seguridad que a menudo introducen inadvertidamente vulnerabilidades y tienen un impacto negativo en la seguridad de la API en general. Entre los ejemplos de desconfiguraciones de seguridad se encuentran el almacenamiento abierto en la nube, las configuraciones ad hoc o incompletas, las configuraciones inseguras por defecto, las cabeceras HTTP mal configuradas, los recursos compartidos de origen cruzado (CORS) demasiado permisivos, los métodos HTTP innecesarios y los mensajes de error con muchas palabras.

Las desconfiguraciones de seguridad pueden proporcionar a los atacantes conocimientos sobre la aplicación y los componentes de la API durante la fase de reconocimiento. Los errores de rastreo de pila y otros errores detallados pueden exponer detalles sensibles del sistema y datos del usuario que pueden ayudar a un atacante a localizar tecnología potencialmente explotable, incluyendo servidores web y de aplicaciones mal configurados o anticuados. Los atacantes también pueden adaptar sus ataques contra el uso de APIs que explotan las desconfiguraciones.

Existen muchas herramientas automatizadas para detectar y explotar las desconfiguraciones conocidas y comunes. Sin embargo, las desconfiguraciones también pueden existir en las dependencias de terceros, en el código subyacente o en las integraciones con otra arquitectura empresarial.

Una solución de seguridad para APIs debe ser capaz de

- Identificar las brechas de seguridad y las desconfiguraciones de una API y su infraestructura de apoyo
- Sugerir soluciones cuando el servidor de aplicaciones no está configurado para enmascarar los datos sensibles en la respuesta o rechazar la solicitud y los intentos de manipulación
- Analizar toda la actividad de la API para evaluar la naturaleza de la actividad típica de la API y establecer una línea de base
- Ayudar a identificar los datos sensibles y el exceso de datos en los mensajes de error
- Ayudar a identificar el reconocimiento y otras actividades tempranas de los atacantes en relación con las desconfiguraciones de seguridad, la lógica empresarial y la estructura de la API.

### API 8:2019: Injection[](23_Seguridad%20de%20las%20APIs.md)

La inyección de lenguaje de consulta estructurado (SQL) es uno de los fallos de inyección más conocidos que afectan a las APIs de la web, pero otras variedades incluyen NoSQL, Lightweight Directory Access Protocol (LDAP), Extensible Markup Language (XML), comandos del sistema operativo (OS) y Object-Relational Mapping (ORM).

Los atacantes se aprovechan de estas vulnerabilidades enviando a la API datos maliciosos que luego serán analizados por el servidor de aplicaciones o procesados por un intérprete que es engañado para que ejecute los comandos no deseados. Pasan los datos maliciosos a un servicio integrado, como una base de datos como servicio (DbaaS) o un sistema de gestión de bases de datos (DBMS), ya sea porque esperan que los datos sean filtrados por otro código del lado del servidor, o porque simplemente carecen del filtrado directo.

La inyección puede provocar la pérdida de datos, la revelación de información y datos sensibles, la denegación de servicio (DoS) o la toma completa del host. Los atacantes pueden ser capaces de realizar la ejecución remota de código, liberar masas de información sensible, crear nuevas funcionalidades o saltarse la autenticación por completo.

Unos servicios de seguridad de API eficaces deben ser capaces de

- Analizar todo el tráfico de la API para establecer cómo es el comportamiento típico de la API y proporcionar una línea de base contextual
- Supervisar todos los vectores para identificar a los atacantes con datos potencialmente maliciosos, ya que los fallos de inyección pueden explotarse en varias ubicaciones de una solicitud, incluidas las cookies, las cabeceras, las variables del cuerpo del mensaje y los parámetros de consulta de la URL, dependiendo de la arquitectura de otros sistemas y componentes de la aplicación backend
- Utilizar la línea de base contextual para identificar los datos anómalos que son potencialmente maliciosos en las solicitudes de la API, sin necesidad de comparar patrones o firmas.
- Detecte incluso los fallos de inyección y los ataques más avanzados utilizando los métodos más recientes de forma temprana y con éxito.

### API 9:2019: Improper Asset Management[](23_Seguridad%20de%20las%20APIs.md)

Para evaluar con precisión y prepararse para el riesgo y la exposición potenciales, es fundamental mantener un inventario de APIs actualizado y completo con documentación precisa. Es más difícil identificar las versiones antiguas de las APIs que deberían ser objeto de desmantelamiento con un inventario incompleto o anticuado. La documentación inexacta, repleta de agujeros en la superficie de ataque de las APIs, dificulta la identificación de las vulnerabilidades que necesitan ser corregidas, y supone un riesgo de exposición desconocida de los datos sensibles.

Las herramientas de seguridad no suelen supervisar ni proteger las API desconocidas o en la sombra ni las API olvidadas o zombis. Algunos puntos finales de las APIs conocidas también pueden tener funcionalidades parcialmente indocumentadas o desconocidas, llamadas parámetros en la sombra, que están igualmente en riesgo. Estas APIs y su infraestructura de servicio son a menudo vulnerables a los ataques, permaneciendo sin parches, lo que permite a los atacantes obtener acceso no autorizado a los datos sensibles, o incluso el acceso completo al servidor.

Los sistemas de seguridad de las APIs deben ser capaces de

- Analizar continuamente todo el tráfico de las API y descubrirlas
- Identificar todos los puntos finales de la API, las direcciones de los hosts, los parámetros de la API, los métodos HTTP y sus tipos de datos
- Identificar y clasificar los datos sensibles
- Proporcionar un descubrimiento continuo
- Mantener una documentación precisa de la API y un catálogo actualizado del entorno de la API, incluso cuando se realicen actualizaciones de las API existentes y se introduzcan nuevas API.

### API 10:2019: Insufficient Logging and Monitoring[](23_Seguridad%20de%20las%20APIs.md)

La peligrosa combinación de un registro y una supervisión insuficientes y una integración inexistente o ineficaz con la respuesta a incidentes permite a los atacantes poner en peligro los sistemas, explotar o abusar de las API, realizar reconocimientos, avanzar en los ataques, mantener la persistencia y moverse por los entornos sin ser detectados. Existe una relación directa entre la cantidad de tiempo que un atacante está presente e invisible en el entorno de la API y la probabilidad de que el ataque cause un daño real.

Las soluciones de seguridad de la API deben ser capaces de

- Supervisar y analizar toda la actividad de la API
- Proporcionar eventos de seguridad procesables y otras capacidades de registro y respuesta a incidentes para la gestión de información y eventos de seguridad (SIEM) de la organización
- Diferenciar entre los comportamientos anormales que son benignos y los que son maliciosos
- Reducir las alertas de baja prioridad y los falsos positivos
- Proporcionar alertas consolidadas, una vista consolidada de la actividad de los atacantes y líneas de tiempo detalladas de los atacantes basadas en datos de eventos correlacionados para ayudar a la respuesta a incidentes y a las investigaciones.

## API Management[](23_Seguridad%20de%20las%20APIs.md)

Con respecto a la plataforma de API Management se debe de tener en consideración los siguientes puntos para cubrir los topicos de seguridad:
- La exposición de API en la plataforma de API Management Cloud u On Premise debe ser estrictamente por protocolo seguro (https).
- Se debe de añadir la capa de autenticación (Oauth 2.0) al consumir las APIs en esta plataforma.
- La plataforma de API Management donde se expongan las APIs debe de contar como minimo TLS 1.2.
- Se debe de exponer a través de [Security Headers](https://backstage.genesiswebapps.net/docs/default/component/security-ti/guideline/security-headers) en las APIs:
    - Strict-Transport-Security
    - Content-Security-Policy
    - X-Frame-Options
    - X-Content-Type-Options
    - Referrer-Policy
    - Permissions-Policy
- El consumo de los backends debe ser mediante protocolo seguro y/o añadiendole el certificado digital en caso de ser necesarios para ser consumido.
- Emplear el uso de rate-limit para controlar el consumo de las aplicaciones.
- Tener habilitado una herramienta de monitoreo para la detección de peticiones atipicas.
- Habilitar el registro de los logs en la configuración de las APIs.

Todo servicio que se quiera exponer hacia aplicaciones web, moviles, etc. Debe den ser expuestos a través de la plataforma de API Management sin excepción por el uso del buen patrón de API Gateway.
