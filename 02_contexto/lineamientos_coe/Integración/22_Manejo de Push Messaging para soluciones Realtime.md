---
title: "Manejo de Push Messaging para soluciones Realtime"
module: "Integración"
source_html: "22.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Manejo de Push Messaging para soluciones Realtime[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta en el diseño de solucione con envío de mensajes en tiempo real desde la capa de integración utilizando Azure SignalR Service.

## 1. Control de versiones del documento[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

| Versión | Fecha | Descripción del cambio | Realizado por: |
| --- | --- | --- | --- |
| 1.0 | 04/08/2021 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |

## 2. Inserción de datos desde el servidor al cliente en tiempo real[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

### 2.1 Escenarios[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

A continuación se menciona algunas de las situaciones que pueden requerir el envío de mensajes a los sistemas clientes desde los sistemas de servidor con un comportamiento cercano a tiempo real o asíncronas:

- Actualizaciones de datos de alta frecuencia.
- Paneles y supervisión.
- Chat.
- Ubicación en tiempo real en un mapa.
- Anuncios con objetivo en tiempo real.
- Aplicaciones de colaboración.
- Notificaciones de inserción.
- Difusión en tiempo real.
- IoT y dispositivos conectados.
- Automatización.

## 3 Azure SignalR Service[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

Es un servicio de Azure que permite la incorporación de comunicación en tiempo real para aplicaciones de internet escalables, en particular aplicaciones web. SignalR Service es un servicio totalmente administrado que facilita la incorporación de la funcionalidad de comunicación en tiempo real en sus aplicaciones.

![managed-signalr-service](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/push-messaging-realtime-sol/managed-signalr-service.png)

### 3.1 Técnicas de transporte[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

- WebSockets.
- Server-Sent Events (SSE).
- Long Polling.

### 3.2 Compatibilidad[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

- Nativa

- 

  - [ASP.NET](http://asp.net/) Core.
  - [ASP.NET](http://asp.net/).

- Externas.

- 

  - SDK para JavaScripts.
  - SDK para Java.
  - Aplicaciones nativas de Android.
  - Azure Functions.
  - Event Grid.

### 3.3 Patrones de mensajes[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

- A una conexión particular.
- A todas o un subconjunto de conexiones de un usuario específico.
- A todas o un subconjunto de conexiones de un grupo.

### 3.4 Azure SignalR Service con Azure Functions[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

La lógica de la aplicación web puede aprovechar la informática sin servidor. Por ejemplo, quizás el código solo se hospede y ejecuta a petición con triggers de Azure Functions. Este escenario puede ser engañoso, porque el código solo se ejecuta a petición y no mantiene conexiones prolongadas con los clientes. Azure SignalR Service puede encargarse de esta situación, ya que el servicio ya administra las conexiones por usted.

Dado que Azure SignalR Service y Azure Functions son servicios altamente escalables y totalmente administrados que le permiten concentrarse en crear aplicaciones en lugar de tener que administrar la infraestructura, es normal usar los dos servicios para proporcionar comunicaciones en tiempo real en un entorno sin servidores.

Estos son algunos escenarios comunes de la mensajería sin servidor en tiempo real que puede implementar con Azure Functions y el servicio SignalR incluyen:

- Visualizar la telemetría del dispositivo IoT en un panel o mapa en tiempo real.
- Actualizar datos en una aplicación cuando se actualicen documentos en Cosmos DB.
- Enviar notificaciones en aplicación cuando se creen nuevos pedidos en Salesforce.

#### 3.4.5 Enlaces de SignalR Service para Azure Functions[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

Los enlaces de SignalR Service para Azure Functions permiten que una aplicación de Azure Functions publique mensajes en los clientes conectados a SignalR Service. Los clientes pueden conectarse al servicio mediante un SDK de cliente de SignalR que esté disponible en .NET, JavaScript y Java (se plantea la disponibilidad de más lenguajes en el futuro).

El siguiente diagrama muestra una arquitectura típica que usa Azure SignalR Service con Azure Functions.

![serverless-arch](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/push-messaging-realtime-sol/serverless-arch.png)

- negotiate: función que devolverá la respuesta negociada y redirigirá a todos los clientes a Azure SignalR Service.
- broadcast: función que llamará al REST API del Azure SignalR Service. Entonces SignalR Service difundirá los mensajes a todos los clientes conectados.

En esta arquitectura los clientes mantienen una conexión persistente con Azure SignalR Service y como no existe un servidor de aplicaciones que administre el tráfico, todos los clientes están en modo LISTEN y solo podrán recibir mensajes. SignalR Service desconectará a cualquier cliente que le envíe un mensaje porque es una operación inválida.

### 3.5 Escenario de ejemplo[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

Un ejemplo de cómo utilizar los enlaces de SignalR Service, es usar Azure Functions para integrarlo con Azure Cosmos DB y SignalR Service y así enviar mensajes en tiempo real cuando aparezcan nuevos eventos en una fuente de cambios de Cosmos DB.

![signalr-cosmosdb-functions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/push-messaging-realtime-sol/signalr-cosmosdb-functions.png)

1. Se realiza un cambio en una colección de Cosmos DB.
2. El evento de cambio se propaga a la fuente de cambios de Cosmos DB.
3. El evento de cambios desencadena una instancia de Azure Functions mediante el desencadenador de Cosmos DB.
4. El enlace de salida de SignalR Service publica un mensaje en SignalR Service.
5. SignalR Service publica el mensaje para todos los clientes conectados.

### 3.6 Autenticación y usuarios[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

SignalR Service le permite difundir mensajes a todos los clientes o a un solo subconjunto de clientes, como los que pertenecen a un único usuario. Los enlaces de SignalR Service de Azure Functions se pueden combinar con la autenticación de App Service, y así poder autenticar a los usuarios que tengan proveedores como Azure Active Directory, Facebook y Twitter. Entonces podrá enviar mensajes directamente a estos usuarios autenticados.

API

Azure SignalR Service solo admite el uso de API REST para administrar clientes conectados mediante [ASP.NET](http://asp.net/) Core SignalR.

#### 3.6.1 Usando API REST[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

*Autenticación vía Azure SignalR Service AccessKey*

En cada solicitud HTTP, se requiere una cabecera de autorización con un JSON Web Token (JWT) para autenticar con Azure SignalR Service.

*Autenticación vía Azure Active Directory Token (AAD Token)*

Como en el caso anterior, un JSON Web Token (JWT) también es requerido pero en este escenario el Token JWT es generado por Azure Active Directory.

*Implementar el endpoint Negotiate*

Implementar la función negotiate que devuelve una respuesta de negociación de redireccionamiento de modo que el cliente pueda conectarse al servicio.

API REST relacionada al usuario

Para llamar a la API REST relacionada con el usuario, cada uno de los clientes se deben identificar en Azure SignalR Service. De lo contrario, el servicio de SignalR no podrá encontrar las conexiones de destino para un usuario con una identificación determinada.

Esto se puede lograr al incluir una notificación nameid en el token JWT de cada cliente cuando se conectan al Azure SignalR Service. Entonces SignalR Service usará el valor de la notificación nameid como la identificación de usuario de cada conexión de cliente.

## 4. Azure SignalR Service vs Firebase[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

A continuación una tabla comparativa entre ambas tecnologías, es importante tener en cuenta que estas herramientas mantienen una evolución continua por lo que se requiere mantener la información actualizada.

|  | Azure SignaR Service | Firebase |
| --- | --- | --- |
| **Características para tiempo real** |  |  |
| Mensajes Publicador/Suscriptor | LimitadoRequiere la combinación con otros elementos como un Redis o Event Grid para soportar este modelo | Sí |
| Colas de mensaje | No | No |
| Presencia | Sí | Sí |
| Historia de mensajes | No | No |
| Recuperación del estado de conexión | Sí | Sí |
| Manejo de mensajes ordenados | No | No |
| Consumo único de mensaje | No | No |
| Compresión delta de mensajes | No | No |
| Notificaciones push nativas | No | Sí |
| Webhooks | LimitadoRequiere la combinación con Azure Functions. Sin embargo, puede consumir webhooks pero no puede enviar webhooks a otros sistemas. | Sí |
| Funciones serverless | LimitadoSolo puede usar disparadores de Azure Functions. | LimitadoSolo puede usar disparadores de Cloud Functions para Firebase. |
| Límites conocidos y restricciones | Tamaño del mensaje | Límites estándar |
| **Plataformas y lenguajes de desarrollo y protocolos** |  |  |
| Plataformas de desarrollo y sistemas operativos | AndroidJava / JVMMono.NET.NET Core | AndroidJava / JVMiOSmacOSwatchOS.NET.NET Core |
| Lenguajes de Programación | JavaScriptTypeScriptJavaPythonFlutter | JavaScriptNode.jsTypeScriptJavaObjective-CSwiftGoPythonlibrerías |
| Open Protocols | WebSocketHTTP/RESTSSE | TTP/RESTWebhooks |
| **Alcance global y confiabilidad del servicio** |  |  |
| Red de mensajería perimetral con enrutamiento basado en latencia | Sí | LimitadoOptimizado para borde, las selección del centro de datos solo está disponible para el componente Cloud Firestore. |
| Replicación de datos en múltiples regiones | Sí | Sí |
| SLA de disponiblidad | 99,9% | 99,95% |
| **Seguridad** |  |  |
| Autenticación con API Key | Sí | Sí |
| Autenticación basada en Token | * Token efímero: Sí* JWT: Sí | * Token efímero: Sí* JWT: Sí |
| Reglas configurables y permisos | Sí | Sí |
| Encriptación de mensajes | * Encriptado en rest: Sí* Encriptado en tránsito: Sí* Encriptación de la carga del mensaje: No | * Encriptado en rest: Sí* Encriptado en tránsito: Sí* Encriptación de la carga del mensaje: No |
| **Precios y soporte** |  |  |
| Paquete gratuito | Conexiones concurrentes por unidad: 20Mensajes por día: 20.000Máximo de unidades: 1pricing | Datos almacenados: 1 GiB en totalSalida de red: 10 GiB por mesOperaciones de escritura de documentos: 20,000/díaOperaciones de lectura de documentos: 50,000/díaOperaciones de eliminación de documentos: 20,000/díapricing |
| Modelo de pago | Conexiones concurrentes por unidad: 1.000Mensajes por día: ilimitado (gratis el primer millón de mensajes)Máximo de unidades: 100Precio por unidad por día: 1,61$Precio por mensajes: 1$ por millón de mensajes. | Incluye el uso del plan gratuitoDatos almacenados: 0,18$ por GiBSalida de red: Google Cloud pricingOperaciones de escritura de documentos: 0,18$ por cada 100.000Operaciones de lectura de documentos: 0,06$ por cada 100.000Operaciones de eliminación de documentos: 0,02$ por cada 100.000 |
| Comunidad | Dispone de varios canales como StackOverflow, Gitter, Microsoft & ASP .NET foros o GitHub. Aunque la comunidad no parece ser muy grande. | Dispone de varios canales como StackOverflow, Slack, Firebase foros, Google Groups o YouTube. Con una comunidad muy activa con ejemplos, laboratorios, meetups y podcasts. |
| Soporte | Según el plan de soporte elegido para Azure:Basic - Incluido para todos los clientes de Azure.Developer - 29$ mensualesStandard - 100$ mensualesProfessional Direct - 1.000$ mensualesSupport plans | Según el plan de soporte elegido para Google Cloud:Basica - Incluido con todas las suscripciones de Google Cloud.Desarrollo - 100$ mensuales  por usuarioProducción - 250$ mensuales por usuarioPremium - Calculadora - soporte premiumSupport plans |

## Enlaces[](22_Manejo%20de%20Push%20Messaging%20para%20soluciones%20Realtime.md)

- [¿Qué es Azure SignalR Service? | Microsoft Docs](https://docs.microsoft.com/es-es/azure/azure-signalr/signalr-overview)
- [REST API in Azure SignalR Service](https://github.com/Azure/azure-signalr/blob/dev/docs/rest-api.md)
- [ably - Azure SignalR Service vs Firebase](https://ably.com/compare/azure-signalr-service-vs-firebase)
- [Mensajes y conexiones de Azure SignalR Service](https://docs.microsoft.com/es-es/azure/azure-signalr/signalr-concept-messages-and-connections#message-size)
- [Firebase - Uso y límites](https://firebase.google.com/docs/firestore/quotas)
