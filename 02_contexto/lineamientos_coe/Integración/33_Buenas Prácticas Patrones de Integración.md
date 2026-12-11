---
title: "Buenas Prácticas Patrones de Integración"
module: "Integración"
source_html: "33.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Buenas Prácticas Patrones de Integración[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

El presente documento tiene por finalidad indicar ejemplos de Patrones de Integración a nivel general y como aplicar ciertos casos de muestra en las soluciones que son construidas bajo la nube de Azure.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/05/2022 | Versión inicial | Byan Julca |

## 2. Introducción[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

En el desarrollo de software, la integración de sistemas y aplicaciones es una tarea fundamental para asegurar que diferentes componentes puedan trabajar juntos de manera eficiente. Los patrones de integración de software proporcionan soluciones probadas para abordar los desafíos comunes de la integración.

En la presente documentación se planteará los tipos principales de patrones de integración de software, sus definiciones, características, usos comunes y ejemplos. Por último se mostrará algunos casos de aplicación en Azure.

## 3. Tipos de Patrones de Integración[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

#### 3.1 Patrón de Mensajería:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: El patrón de mensajería se basa en la comunicación asincrónica entre sistemas o componentes a través del intercambio de mensajes. Los sistemas pueden enviar y recibir mensajes a través de colas, canales o intermediarios.

- Características: Desacoplamiento, escalabilidad, manejo de flujos de trabajo, comunicación a través de mensajes.

- Usos más comunes: Integración de aplicaciones heterogéneas, implementación de sistemas de colas para procesamiento en segundo plano, comunicación entre microservicios.

- Ejemplo: Apache Kafka es un ejemplo de tecnología de mensajería que permite la transmisión de datos en tiempo real entre aplicaciones y sistemas.

###### 3.1.1 Caso de aplicación particular Colas/Mensajería (MQ)[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: Las colas de mensajería son sistemas que permiten la comunicación asíncrona entre aplicaciones mediante el envío y recepción de mensajes.

**Características:**

- Los mensajes se envían a una cola y se entregan a los destinatarios en orden.

- Proporciona una comunicación asíncrona y confiable.

- Puede manejar grandes volúmenes de mensajes.

- Usabilidad: Las colas de mensajería se utilizan para facilitar la comunicación asíncrona y la integración entre aplicaciones distribuidas.

- Funcionamiento: Los mensajes se envían a una cola y se entregan a los consumidores cuando están listos para procesarlos.

**Beneficios:**

- Asegura la entrega de mensajes incluso en situaciones de falla.

- Permite la escalabilidad y la tolerancia a fallos.

**Ventajas:**

- Facilita la integración de sistemas distribuidos.

- Mejora la confiabilidad y el rendimiento.

**Desventajas:**

- Puede agregar complejidad a la arquitectura y requerir administración de colas.

- Ejemplo: Un sistema de comercio en línea utiliza colas de mensajería para procesar pedidos en tiempo real, garantizando que los pedidos se registren y procesen en orden.

#### 3.2 Patrón de Publicación/Suscripción:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: En este patrón, los sistemas se organizan en un modelo de publicación y suscripción. Los editores envían mensajes a canales o temas, y los suscriptores se registran para recibir mensajes específicos.

- Características: Desacoplamiento, distribución de eventos, notificación a múltiples suscriptores.

- Usos más comunes: Implementación de sistemas de notificación en tiempo real, transmisión de eventos en aplicaciones distribuidas, registro y monitoreo de eventos.

- Ejemplo: MQTT (Message Queuing Telemetry Transport) es un protocolo de publicación/suscripción utilizado en aplicaciones IoT y sistemas de comunicación en tiempo real.

#### 3.3 Patrón de Invocación Remota:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: Este patrón permite que un componente o sistema invoque métodos o funciones en otro componente o sistema que se ejecuta en una ubicación remota.

- Características: Comunicación entre sistemas distribuidos, acceso a recursos remotos, interoperabilidad.

- Usos más comunes: Implementación de servicios web, acceso a API de terceros, llamadas a procedimientos remotos (RPC) o implementaciones de servicios internos con gRPC.

- Ejemplo: El protocolo HTTP se utiliza para realizar llamadas remotas a través de servicios web RESTful para obtener datos de un servidor web.

#### 3.4 Patrón de Transformación de Datos:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: En este patrón, se transforman los datos de un formato a otro durante el proceso de integración. Puede ser necesario cuando dos sistemas utilizan representaciones de datos diferentes.

- Características: Conversión de datos, mapeo de datos, adaptación de formatos.

- Usos más comunes: Integración de datos de diferentes fuentes, normalización de datos, transformación de datos XML a JSON.

- Ejemplo: XSLT (Extensible Stylesheet Language Transformations) se utiliza para transformar datos XML de un formato a otro.

#### 3.5 Patrón de Paso de Mensajes:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: En este patrón, los sistemas o componentes pasan mensajes a través de una serie de etapas o intermediarios antes de llegar a su destino final.

- Características: Procesamiento de flujos de mensajes, enriquecimiento de datos, validación de mensajes.

- Usos más comunes: Procesamiento de flujos de eventos, enriquecimiento de datos en tiempo real, implementación de tuberías de datos.

- Ejemplo: Apache Camel es un framework de integración de código abierto que permite el enrutamiento y procesamiento de mensajes en múltiples formatos y protocolos.

#### 3.6 Patrón de Base de Datos Compartida:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: En este patrón, varios sistemas comparten una base de datos centralizada para acceder y almacenar datos compartidos.

- Características: Compartición de datos, acceso centralizado, consistencia de datos.

- Usos más comunes: Integración de sistemas heredados, sistemas monolíticos con acceso a datos compartidos.

- Ejemplo: En un entorno empresarial, varios sistemas pueden compartir una base de datos de recursos humanos para gestionar la información de los empleados.

#### 3.7 Patrón de Servicio Web:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: Los servicios web son una forma común de exponer funcionalidad a través de la web utilizando estándares como SOAP o REST. Los servicios web permiten la interoperabilidad entre sistemas construidos en diferentes tecnologías y plataformas.

- Características: Comunicación a través de HTTP, interoperabilidad, estándares de comunicación.

- Usos más comunes: Integración de aplicaciones empresariales, acceso a servicios de terceros, intercambio de datos entre sistemas heterogéneos.

- Ejemplo: Amazon Web Services (AWS) proporciona una variedad de servicios web que permiten a las aplicaciones acceder a recursos en la nube de manera programática.

#### 3.8 Patrón EAI (Enterprise Application Integration)[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: EAI se refiere a la práctica de conectar y habilitar la comunicación entre aplicaciones y sistemas empresariales heterogéneos.

**Características:**

- Proporciona una vista unificada de los datos y procesos empresariales.

- Facilita la automatización de flujos de trabajo y procesos empresariales complejos.

- Utiliza adaptadores para conectarse a sistemas y aplicaciones dispares.

- Usabilidad: EAI se utiliza para lograr la interoperabilidad entre aplicaciones empresariales, mejorando la eficiencia y reduciendo la duplicación de datos.

- Funcionamiento: EAI utiliza adaptadores y middleware para traducir y transferir datos entre aplicaciones de manera transparente.

**Beneficios:**

- Mayor eficiencia operativa.

- Reducción de errores humanos.

- Mejora en la toma de decisiones basada en datos precisos y actualizados.

**Ventajas:** 

- Facilita la adaptación a cambios tecnológicos.

- Permite la reutilización de servicios.

**Desventajas:**

- Es costoso de implementar.

- Puede requerir tiempo para integrar sistemas heredados.

- Ejemplo: Una empresa de fabricación utiliza EAI para conectar su sistema de gestión de inventario con su sistema de gestión de ventas, asegurando que las existencias se actualicen en tiempo real cuando se realizan ventas.

#### 3.9 Patrón ESB (Enterprise Service Bus)[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

- Definición: ESB es una arquitectura que proporciona una capa de intermediación para facilitar la comunicación y la integración entre aplicaciones.

**Características:**

- Facilita la integración entre aplicaciones de manera centralizada.

- Proporciona transformación y enrutamiento de mensajes.

- Promueve la reutilización de servicios.

- Usabilidad: ESB se utiliza para simplificar la comunicación entre aplicaciones y sistemas, lo que reduce la complejidad de la integración.

- Funcionamiento: Los componentes ESB actúan como intermediarios entre aplicaciones, transformando y enrutando mensajes según sea necesario.

**Beneficios:**

- Facilita la interoperabilidad entre aplicaciones heterogéneas.

- Mejora la escalabilidad y la flexibilidad.

- Reduce la complejidad de la integración.

**Ventajas:**

- Promueve la reutilización de servicios.

- Permite el monitoreo centralizado de la comunicación entre aplicaciones.

**Desventajas:**

- Puede requerir una inversión inicial significativa.

- El rendimiento puede verse afectado si no se diseña y configura adecuadamente.

- Ejemplo: Una compañía de seguros utiliza un ESB para conectar su sistema de cotizaciones con su sistema de gestión de pólizas, asegurando que los datos se compartan de manera eficiente.

## 4. Casos de Aplicación en Azure Integration Service:[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

Azure Integration Services es una solución iPaaS basada en un conjunto de servicios en la nube, servicios para la integración empresarial dentro de un entorno de objetivo crítico. Para lograr este objetivo, estos servicios proporcionan cuatro
tecnologías centrales necesarias para la integración basada en la nube.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_I.jpg)

Los cuatro principales servicios en Cloud necesarios para la integración actual son:

- Una forma de publicar y gestionar APIs. Este servicio premite a servicios de software accesibles a otro software, ya sea que esos servicios se ejecuten en Cloud u On-Premise.

- Una forma sencilla de crear y ejecutar lógica de integración. Por ejemplo, es posible que se necesite implementar un proceso de negocio que se basa en varias aplicaciones diferentes diferentes entre sí, a las que se accede a todas a través de APIs. Para crear este tipo de flujo de trabajo, una iPaaS proporciona orquestación, generalmente con una herramienta gráfica para
definir la lógica del flujo de trabajo.

- Alguna forma para que las aplicaciones y las tecnologías de integración se comuniquen de forma poco acoplada es a través de mensajería. Este servicio proporciona colas que retienen mensajes hasta que puedan ser leídos por el receptor. Esto permite que las aplicaciones y el software de integración se comuniquen de forma asincrónica, incluso en diversas plataformas tecnológicas, algo que a menudo se requiere en escenarios de integración.

- Una tecnología que apoya la comunicación a través de eventos. En lugar de sondear una cola en un servicio de mensajería, por ejemplo, a veces es más sencillo y eficiente conocer los cambios al recibir un evento.

Los cuatro componentes de Azure Integration Services más comúne son:

- API Management, que proporciona un servicio APIs.
- Logic Apps, que respaldan la orquestación de procesos comerciales, workflows y más.
- Service Bus, que proporciona mensajería empresarial confiable.
- Event Grid, que permite levantar y entrega de eventos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_II.jpg)

Escenarios más comúnes de uso:

- Conexión de aplicaciones dentro de la organización. Las aplicaciones pueden ejecutarse en su propio centro de datos local, en la nube o una combinación de ambos. Este tipo de integración de aplicaciones empresariales (EAI) ha sido importante durante décadas; ahora se está adaptando a un mundo híbrido.

- Conectar aplicaciones de su organización con un partner de negocios. Comúnmente conocido al igual que la integración de empresa a empresa (B2B), esto a menudo se basa en formatos estándar como un Intercambio de Datos Electrónicos (EDI). Como se describe más adelante, Azure Integration Services admite estos métodos ampliamente utilizados estándares.

- Conexión de aplicaciones dentro de su organización a aplicaciones de software como servicio (SaaS). Como las aplicaciones empresariales que se adquieren continúan migrando a SaaS, la integración de aplicaciones requiere conectarse con estos servicios en la nube. Por ejemplo, un proceso de negocio en un entorno híbrido. Es posible que se necesite acceder tanto a un sistema SAP On-Premise como a una solución SaaS CRM, como Salesforce.

- Integración de aplicaciones con dispositivos de Internet de las Cosas (IoT). La popularidad cada vez mayor del IoT plantea una variedad de nuevos desafíos de integración. Una solución basada en la nube (una iPaaS) es únicamente adecuada para abordar estos componentes, ya que se puede acceder a él mediante dispositivos que se ejecutan en cualquier lugar.

**Azure API Management:**

- ¿Cuándo usarlo?

Cuando se quiere abstraer y proteger la implementación de un servicio subyacente en Azure Logic Apps de usuarios finales y consumidores.

- ¿Por qué?

1. 

Proporciona una plataforma de gestión híbrida de multi-cloud para APIs en todos los entornos.

2. 

Ofrece la capacidad de reutilizar servicios centrales de forma segura, brindando a la organización más gobernanza y control sobre quién puede llamar a los servicios empresariales y cómo llamarlos. Posteriormente, se pueden llamar a estas APIs desde Azure Logic Apps después una vez la organización las registre en el catálogo del Azure API Management.

3. 

Exposición de servicios Backend desde API Management para diferentes clientes

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_III.jpg)

Publicadores de APIs y Usuarios de APIs:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_IV.jpg)

**Azure Logic Apps**:

- ¿Cuándo usarlo?

1. Cuando se tienen procesos de negocio para orquestar en múltiples sistemas donde entiende claramente sus estructuras.

- ¿Por qué?

1. 

Proporciona una mayor productividad a los desarrolladores a través del diseñador de workflow low-code.

2. 

Destaca al conectar llamadas de APIs rápidamente utilizando conectores prediseñados y listos para su uso.

3. 

Admite procesamiento síncrono y asíncrono.

4. 

Ofrece un amplio historial de depuración para workflows con estado (stateful).

5. 

Admite workflows sin estado (stateless) para requisitos de baja latencia.

6. 

Admite la creación de APIs y conectores personalizados, que le permiten empaquetar las APIs REST o APIs SOAP existentes para acceder a servicios donde actualmente no existe un conector prediseñado. (Solo workflows de consumo)

7. 

Admite la creación de conectores integrados personalizados basados en un proveedor de servicios. (Solo workflows estándar)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_V.jpg)

Logis Apps Designer permite a los desarrolladores crear logic apps sin código:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_VI.jpg)

**Azure Functions:**

- ¿Cuándo usarlo?

1. 

Cuando se necesita ejecutar una lógica empresarial compleja que se implemente mejor como código que como expresiones de workflow.

2. 

Cuando se debe crear una función de utilidad centralizada a la que pueda acceder desde otros componentes de la plataforma de integración, como Azure Logic Apps.

3. 

Cuando se tienen requisitos únicos de transformación de datos.

- ¿Por qué?

1. Proporciona una experiencia de computación bajo demanda impulsada por eventos para los desarrolladores que necesitan ampliar la plataforma de aplicaciones de Azure mediante la implementación de código activado por eventos en Azure u otros servicios y sistemas On-Premise.

**Azure Service Bus:**

- ¿Cuándo usarlo?

1. Cuando se necesita un sistema de mensajería que admita el modelo publish-subscribe, entrega ordenada, detección de duplicados, programación de mensajes y escenarios de expiración de mensajes.

- ¿Por qué?

a. Proporciona un broker de mensajes empresariales totalmente administrado con colas de mensajes y tópicos de publicación y suscripción.

b. Al desacoplar aplicaciones y servicios entre sí, este servicio proporciona los siguientes beneficios:

1. Balanceo de carga entre workers que compiten.
2. Enrutamiento seguro de mensajes, transferencia de datos y control a través de los límites de servicios y aplicaciones.
3. Trabajo o Tareas transaccionales de forma coordinada que requieren un alto grado de confiabilidad.

c. Complementa a Azure Logic Apps y admite escenarios en los que desea utilizar SDK, no conectores, para interactuar con entidades de Service Bus.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_VII.jpg)

Esquema de Comunicación con tópicos:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_VIII.jpg)

**Azure Event Grid:**

- ¿Cuándo usarlo?

1. Necesita una arquitectura de suscripción a eventos para mantenerse actualizado sobre los cambios de estado en una o más aplicaciones y sistemas porque las soluciones de integración dependen en gran medida de los eventos para comunicar dichos cambios y realizar cambios en los datos relacionados.

- ¿Por qué?

1. 

Proporciona un broker de eventos sin servidor (serverless) altamente escalable para integrar aplicaciones que utilizan eventos. Event Grid entrega eventos a destinos de suscriptores, como aplicaciones, servicios de Azure o cualquier endpoint donde Event Grid tenga acceso a la red. Los orígenes de eventos pueden incluir aplicaciones, servicios SaaS y servicios de Azure.

2. 

Aumenta la eficiencia al evitar polling constante para determinar cambios de estado. A medida que más servicios subyacentes emiten eventos, la arquitectura de suscripción aumenta en popularidad.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_IX.jpg)

**Azure Data Factory:**

- ¿Cuándo usarlo?

1. Cuando se necesita la capacidad de transformar y mover grandes conjuntos de datos entre varias fuentes de datos, como sistemas de archivos, bases de datos, SAP, Azure Blob Storage, Azure Data Explorer, Oracle, DB2, Amazon RDS y más.

- ¿Por qué?

1. 

Proporciona un servicio ETL sin servidor basado en la nube para escalamiento horizontal, integración de conjuntos de datos y transformación de datos. Se puede manejar grandes requerimientos de procesamiento de mensajes y datos.

2. 

Ofrece una interfaz de usuario sin código para una creación intuitiva y una supervisión y gestión desde un solo panel.

3. 

Admite la elevación y cambio de paquetes existentes de SQL Server Integration Services (SSIS) a Azure y su ejecución con total compatibilidad en Azure Data Factory. SSIS Integration Runtime ofrece un servicio totalmente administrado, por lo que no tiene que preocuparse por la administración de la infraestructura.

Ejemplo de una solución de integración en Azure:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/good-pract-pattern-int/Azure_X.jpg)

## 5. Conclusiones[](33_Buenas%20Pr%C3%A1cticas%20Patrones%20de%20Integraci%C3%B3n.md)

Cada uno de estos patrones de integración de software aborda desafíos específicos en el proceso de integración. Al comprender sus definiciones, características y usos, los desarrolladores pueden seleccionar y aplicar los patrones adecuados para garantizar una integración efectiva y eficiente de sistemas y aplicaciones en sus proyectos. Estos patrones son herramientas esenciales en el desarrollo de sistemas complejos y distribuidos, y contribuyen a la interoperabilidad y la escalabilidad de las soluciones de software modernas.

En resumen, los patrones de integración desempeñan roles fundamentales en la comunicación y la integración de sistemas en una distintos entornos empresariales. Cada uno tiene sus propias características, usos y beneficios, lo que permite a las organizaciones seleccionar el enfoque más adecuado según sus necesidades específicas. La comprensión de estos patrones es esencial para diseñar sistemas eficientes y confiables en el mundo de la tecnología de la información y las comunicaciones.
