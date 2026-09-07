# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Vista General > ¿Qué es Integración?
**Ruta original:** `Vista General/¿Qué es Integración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/overview/what-is-integration/

# ¿Qué es Integración?

La Arquitectura de Integración es un marco o estructura organizativa para interconectar los sistemas, aplicaciones, datos y procesos de una empresa de manera eficiente. Su objetivo principal es facilitar el flujo de información y permitir que las diferentes partes de una organización trabajen de forma conjunta, maximizando la operatividad y la capacidad de respuesta. Los beneficios claves de adoptarlo son: 

- Agilidad y rapidez: La empresa puede responder rápidamente a cambios en el mercado, integrar nuevos sistemas o adaptarse a nuevas regulaciones sin comprometer la operación actual. 
- Reducción de costos: Minimiza la duplicidad de datos y procesos, optimizando el uso de recursos tecnológicos y humanos. 
- Mejor toma de decisiones: Con la disponibilidad de datos en tiempo real y su unificación, los tomadores de decisiones cuentan con información confiable para evaluar y reaccionar con rapidez.
Escalabilidad: Permite que la empresa pueda crecer sin que la tecnología o los sistemas representen un obstáculo, ya que los nuevos componentes se integran sin interrumpir los servicios existentes. 
- Experiencia del cliente: Al integrar sistemas y datos, la empresa puede ofrecer una experiencia de usuario más coherente y personalizada, ya que dispone de una visión completa del cliente.

---

# SECCION: Documentación > Framework Genesis > Vista general
**Ruta original:** `Documentación/Framework Genesis/Vista general.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/overview/

# Vista general

Marco de trabajo orientado a la construcción de servicios bajo arquitectura de microservicios propio de Telefónica del Perú. El framework esta construido con Java como lenguaje de programación y Spring por la gran versatilidad de librerías 

## Componentes

- **Microservicios:** Componente de software desarrollado en Sprint Boot Webflux, encargado de ejecutar tareas de lógica de negocio, transformación de datos, homologación de mensajes, orquestación y coreografía de mensajes, basados en un contrato previamente definido, con atributos de entrada y salida. 

- **Serverless**: Son aplicaciones diseñadas que incorporan servicios de terceras partes "Backend as a Service" (BaaS), y/o que incluye código de ejecución administrado, en contenedores efímeros en una plataforma como "Functions as a Service" (FaaS). 

- **Auditoría:** Se refiere a un componente transversal que permite generar información relevante para la compañía y que podría ser utilizada para validar errores, generar alarmas, evaluar performance de la aplicación, etc. 

- **Logs:** Componente transversal que define un mecanismo estándar de trazabilidad en los microservicios, permitiendo tanto al desarrollador como al operador de la plataforma, obtener información del comportamiento interno del microservicio. 

- **OpenApi:** componente que encapsula el estándar del mercado Open Api 3, que permite homologar la documentación de las APIs de los microservicio, de forma que puede ser entendida por cualquier consumidor y sirva de referencia en otros componentes como el API Manager. 

- **Starters:** Componentes que encapsulan funcionalidades particulares y que aceleran el proceso de desarrollo, como conexiones a Base de Datos, consumos de servicios, conexiones a colas y consumo de cualquier otro componente legacy que requiera de alguna funcionalidad. 

- **Gestión de Errores:** Componente encargado de la homologación en la gestión de errores dentro del microservicio, estableciendo una estructura estándar para mostrar y registrar diferentes tipos de errores, de acuerdo con la necesidad a desarrollar. 

- **Validaciones:** Componente encargado de encapsular las validaciones requeridas en los request, response o cualquier atributo que debe ser considerado en cualquier microservicio (Por ejemplo, en los headers). 

![framework-genesis](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/documentation/framework-genesis.png) 

### Starters

- **Audit:** Gestiona la auditoría de los servicios contemplando, cabeceras, logs, etc. 

- **OpenApi:** Encapsula el modelo de trabajo de OpenAPI Specification. 

- **Error:** Componente encargado de gestión de errores dentro del microservicio. 

- **TokenOnPremise:** Obtiene tokens requerido para utilizar las APIs ubicadas en el API Management OnPremise. 

- **Web:** Gestiona validación de campos, formato de mensajes de error, carga de configuraciones (yml, properties). 

- **WebClient:** Manejo de múltiples filtros que se pueden agregar al cliente Web de Webflux (WebClient) para facilitar la trazabilidad de las peticiones 

### Support

- **Config Server:** Gestiona las configuraciones de los microservicios mediante externalización de propiedades almacenadas en repositorio git. 

- **Catalog Error:** Gobierna el catálogo de errores estandarizados de TdP, el cual es utilizado por los microservicios. 

- **Web Service:** Abstrae la configuración que se debe hacer cuando se desarrolla un cliente web service soap para desacoplando de la capa Business la lógica no funcional relacionada a la conexión y parseo de la comunicación web service SOAP 

## Herramientas

- **PMD:** Analizador de código listado en este lineamiento y en general nos permite detectar un amplio rango de bugs potencial, código no seguro o no optimizado, así como también código muerto, expresiones demasiado complicadas y código duplicado. 

- **SpotBugs:** Analizador de código que permite realizar búsqueda de bugs potenciales, esto se hace evaluando el bytecode que se genera luego de la compilación del proyecto y por lo tanto los casos que evalúa varían un poco de los encontrados por PMD. 

- **Checkstyle:** Analizador del código estático buscando que se cumpla un estándar de codificación según las reglas que establezca en la herramienta. 

- **Jacoco:** Validador del nivel de cobertura de las pruebas unitarias, el cual no solo permite medir el porcentaje de cobertura de las pruebas, sino que pone a nuestra disposición una variedad de métricas diferentes que permite una mejor valoración de los test que se han construido 

## Beneficios

- **Facilidad de uso:**
Con las herramientas que se han agregado al framework, el equipo de desarrollo puede construir microservicios de forma rápida y sencilla usando conocimientos básicos de desarrollo. Los conocimientos únicos que se deben tener como requisito son Java 17, Spring (Boot, Webflux, Core, Data) y experiencia con programación reactiva. 

- **Resilencia:** Gracias a la inclusión de mejores prácticas y patrones de diseño adecuados, los microservicios que se desarrollen usando el framework Génesis tienen respuestas eficientes ante los diferentes fallos que puedan ocurrir. 

- **Estandarización en la construcción:** El tiempo de vida de cada uno de los componentes que pertenecen a Genesis está definido y listo para que los desarrolladores piensen en resolver el problema puntual de negocio y se mantengan en una capa de abstracción mayor a nivel de configuración. 

- **Desacoplamiento:** Cada uno de nuestros componentes de Microservicios está pensado bajo una organización de gobierno y una colección de herramientas que nos permiten realizar microservicios con bajo grado de acoplamiento. 

- **Portabilidad:** Por el diseño que se realizó en la arquitectura, se simplifica la migración hacia diferentes proveedores de cloud. Casi todos los componentes de la arquitectura están desacoplados de un proveedor de nube específico.

---

# SECCION: Documentación > Framework Genesis > Versionamiento > v3.0.1
**Ruta original:** `Documentación/Framework Genesis/Versionamiento/v3.0.1.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-0-1/

# v3.0.1

## Nuevas funcionalidades

No se han liberado nuevas funcionalidades. 

## Corrección de bugs

- Se actualizó la configuración de imports de dependencias de `spring.factories` a  `org.springframework.boot.autoconfigure.AutoConfiguration.imports`. 

## Documentación

No se ha generado nueva documentación. 

## Nuevas dependencias

No se han añadido nuevas dependencias. 

## Actualización de dependencias

No se han actualizado nuevas dependencias

---

# SECCION: Documentación > Framework Genesis > Versionamiento > v3.0.2
**Ruta original:** `Documentación/Framework Genesis/Versionamiento/v3.0.2.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-0-2/

# v3.0.2

## Nuevas funcionalidades

- Generación de modulo Genesis Spring Cosmos DB Starter, permite la conexión y manejo de datos utilizando un Azure CosmosDB. 
- Generación de modulo Genesis Spring Open Telemetry Starter, permite generar datos por el uso de Open-Telemetry. 

## Corrección de bugs

No se han realizado correción de bugs. 

## Documentación

No se ha generado nueva documentación. 

## Nuevas dependencias

- Micrometer Tracing Bridge OTel - 1.0.3 
- OpenTelemetry Java - 1.19.0 
- Hamcrest Core - 2.2 
- Spring Data Core - 3.0.2 

## Actualización de dependencias

- Actualización de Spring Cloud Azure Starter Data Cosmos DB a 5.3.0

---

# SECCION: Documentación > Framework Genesis > Versionamiento > v3.1.0
**Ruta original:** `Documentación/Framework Genesis/Versionamiento/v3.1.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-1-0/

# v3.1.0

## Nuevas funcionalidades

- Uso de herramienta SCA para escanear el código fuente y/o componentes de terceros (dependencias) que se utilizan e identificar los posibles problemas que éstas puedan tener. 

## Corrección de bugs

No se han realizado correción de bugs. 

## Documentación

El proceso de uso de SCA se encuentra en el siguiente [link](https://backstage.genesiswebapps.net/docs/default/component/integration/security/guideline/softcompanalysis) 

## Nuevas dependencias

No se han añadido nuevas dependencias. 

## Actualización de dependencias

- Actualización de Commons Lang a 3.12.0 
- Actualización de Assertj Core a 3.24.2 
- Actualización de Jackson Core a 2.15.2 
- Actualización de Jackson Datatype a 2.15.2 
- Actualización de Squiggly Filter Jackson a 1.3.18 
- Actualización de Apache Commons BeanUtils a 1.9.4 
- Actualización de JUnit Jupiter a 5.9.3 
- Actualización de Lombok a 1.18.28 
- Actualización de Mockito a 5.3.1 
- Actualización de Ok Http 3 a 4.10.0 
- Actualización de Project Reactor a 3.5.7 
- Actualización de Project Reactor Netty a 1.1.8 
- Actualización de Retrofit2 a 2.9.0 
- Actualización de Resilience Circuitbreaker a 2.0.2 
- Actualización de Resilience Retrofit a 1.7.1 
- Actualización de Spotbugs a 4.7.3 
- Actualización de Spring Framework a 6.0.10 
- Actualización de Spring Boot a 3.1.1 
- Actualización de Spring Cloud a 4.0.4 
- Actualización de Spring Security a 6.1.1 
- Actualización de Spring Web Services a 4.0.5 
- Actualización de Swagger a 2.2.16 
- Actualización de Jakarta Annotation a 2.2.1 
- Actualización de Jakarta Validation a 3.0.2 
- Actualización de Jakarta XML  a 3.0.0 
- Actualización de Slf4j a 2.0.7 
- Actualización de SpringDoc OpenAPI Starter WebFlux UI a 2.2.0 
- Actualización de Beanio a 2.1.0 
- Actualización de Aspectj a 1.9.19 
- Actualización de Messaging Saaj a 3.0.2 
- Actualización de Guava a 32.0.0-jre 
- Actualización de JakeWharton Retrofit a 2.1.0 
- Actualización de Spring Cloud Azure Starter Data Cosmos DB a 4.5.0 
- Actualización de Spring Cloud Azure Starter Key Vault Secrets a 5.2.0 
- Actualización de Spring Data For Azure Cosmos DB SQL API a 2.3.1 
- Actualización de Microsoft Azure Storage Client SDK a 8.6.6 
- Actualización de Micrometer Tracing Bridge OTel a 1.1.2 
- Actualización de OpenTelemetry Java a 1.25.0

---

# SECCION: Documentación > Framework Genesis > Versionamiento > v3.2.0
**Ruta original:** `Documentación/Framework Genesis/Versionamiento/v3.2.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-2-0/

# v3.2.0

## Nuevas funcionalidades

- Retiro de modulos del framework:

  - Genesis Spring Cosmos DB Starter 
  - Genesis Spring Humio Starter 
  - Genesis Spring Humio Integracion Starter 
  - Genesis Spring Notification Starter 
  - Genesis Spring Oauth Starter 
  - Genesis Spring Open Telemetry Starter 
  - Genesis Spring Retrofit Starter 
  - Genesis Spring Table Storage Starter 
  - Genesis Spring Open API starter 

- Incorpora la comunicación con catálogo de errores mediante gRPC propio de cada mesa de manera local. 
- Incorpora filtros WebClient para propagar las cabeceras de los controladores. 
- Incorpora escaneo de librerías con OWASP, controlando que no se detecte ninguna vulnerabilidad. En caso se presenten, no permitirá compilar el proyecto. 

## Corrección de bugs

No se han realizao corrección de bugs durante la primera versión liberada 

## Documentación

El proceso de uso del **catálogo de errores** se encuentra en el siguiente [link](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/catalog-error/) 

## Nuevas dependencias

- gRPC API - 1.68.0 
- gRPC Netty Shaded - 1.68.0 
- gRPC Protobuf - 1.68.0 
- gRPC Stub - 1.68.0 
- gRPC XDS - 1.68.0 
- gRPC In Process - 1.68.0 
- gRPC Testing - 1.68.0 
- Git Commit ID Maven Plugin - 9.0.1 

## Actualización de dependencias

- Actualización de Commons Lang a 3.14.0 
- Actualización de Assertj Core a 3.25.3 
- Actualización de Jackson Core a 2.17.2 
- Actualización de Jackson Datatype a 2.17.2 
- Actualización de Squiggly Filter Jackson a 1.3.18 
- Actualización de Apache Commons BeanUtils a 1.9.4 
- Actualización de JUnit Jupiter a 5.10.3 
- Actualización de Lombok a 1.18.34 
- Actualización de Mockito a 5.11.0 
- Actualización de Ok Http a 4.12.0 
- Actualización de Project Reactor a 3.6.10 
- Actualización de Project Reactor Netty a 1.1.22 
- Actualización de Retrofit2 a 2.11.0 
- Actualización de Resilience Circuitbreaker a 2.2.0 
- Actualización de Spotbugs a 4.8.3 
- Actualización de Spring Framework a 6.1.11 
- Actualización de Spring Boot a 3.3.2 
- Actualización de Spring Cloud a 4.1.4 
- Actualización de Spring Security a 6.3.1 
- Actualización de Spring Web Services a 4.0.11 
- Actualización de Swagger a 2.2.22 
- Actualización de Jakarta Annotation a 2.2.1 
- Actualización de Jakarta Validation a 3.0.2 
- Actualización de Jakarta XML a 3.0.2 
- Actualización de Slf4j a 2.0.13 
- Actualización de SpringDoc OpenAPI Starter WebFlux UI a 2.6.0 
- Actualización de Beanio a 2.1.0 
- Actualización de Aspectj a 1.9.22.1 
- Actualización de Messaging Saaj a 3.0.4 
- Actualización de Guava a 33.3.0-jre 
- Actualización de Spring Cloud Azure Starter Data Cosmos DB a 4.5.0 
- Actualización de Spring Cloud Azure Starter Key Vault Secrets a 5.15.0 
- Actualización de Spring Cloud Azure Autoconfigure a 5.15.0

---

# SECCION: Documentación > Framework Genesis > Versionamiento > v3.3.0
**Ruta original:** `Documentación/Framework Genesis/Versionamiento/v3.3.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/

**** **** **** | Fecha | Descripción | Autor |
| --- | --- | --- |
| 06-02-2025 | Documento inicial | Hans Farro |
| 11-02-2025 | Agrando beneficios | Fabio Colan |

# Contenido

[1. Objetivo](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#obj) \
[2. Requisitos](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#req)\
[3. Nuevas Funcionalidades](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#newfun)\
[4. Corrección de bugs](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#bug)\
[5. Documentación de catálogo de errores](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#caterr)\
[6. Nuevas dependencias](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#newdep)\
[7. Actualización de dependencias](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#actdep)\
[8. Beneficios](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/#actdep) 

## 1. Objetivo

El objetivo del presente documento es comuniar e informar a los equipos de los cambios que tiene esta nueva versión del framework de genesis, aqui encontraras todo lo necesario para que puedas comenzar a utilizar esta nueva versión. 

## 2. Requisitos

- Tener instalado Java 21. 
- Tener configurado el archivo `~/.m2/settings.xml` con el repositorio de Artifactory: **genesis-mvn-prod** 
- Tener configurada la version 4.2 de MongoDB 

## 3. Nuevas Funcionalidades

- Retiro de dependencia del Framework Genesis: **genesis-spring-openapi-starter**. 
- Optional information to help a user be more successfulSe eliminan las anotaciones de OpenAPI de los códigos de error en el Genesis Exception. 
- 

[!Importante] Renombre de la dependencia de ***genesis-spring-audit*** por ***genesis-audit*** 
- Retiro de dependencias del Framework:

  - swagger-annotations 
  - retrofit 
  - jackson-annotations 
  - jackson-databind 
  - jackson-datatype-jdk8 
  - jackson-datatype-jsr310 
  - logging-interceptor 
  - mockwebserver 
  - okhttp 
  - converter-jackson 
  - saaj-impl 
  - resilience4j-circuitbreaker 
  - reactor-core 
  - reactor-test 
  - reactor-netty 
  - swagger-models 
  - jakarta.annotation-api 
  - jakarta.validation-api 
  - jakarta.xml.soap-api 
  - commons-lang3 
  - aspectjweaver 
  - assertj-core 
  - junit-jupiter-api 
  - spring-boot-starter 
  - spring-boot-starter-actuator 
  - spring-boot-devtools 

## 4. Corrección de bugs

No se han realizado corrección de bugs durante la versión liberada. 

## 5. Documentación de catálogo de errores

El proceso de uso del catálogo de errores se encuentra en el siguiente [link](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/catalog-error/) 

## 6. Nuevas dependencias

- beanio – 2.1.0 
- squiggly-filter-jackson - 1.3.18 

## 7. Actualización de dependencias

No se han realizado actualización sobre las dependencias que usa el framework durante la versión liberada. 

## 8. Beneficios

1. Retiro de starters sin uso.​ 
2. Actualización de librerías.​ 
3. Reducción de vulnerabilidades y tamaño de imagen de los microservicios.​ 
4. Comunicación catálogo de errores mediante gRPC​ 
5. Flexibilidad para la mesas en actualizar depencias​

---

# SECCION: Lineamiento > Tools > Generación de Token Artifactory
**Ruta original:** `Lineamiento/Tools/Generación de Token Artifactory.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/tools/generacion-de-credenciales-artifactory/

# Generación de Credenciales Artifactory

# 1. Configuración NPM (.npmrc)

Para poder instalar y descargar cualquier dependencias o librerias, primero es necesario realizar configuraciones en el archivo en el archivo .npmrc, en este paso se muestra como generar el token necesario para realizar la conexion, para configurar el archivo .npmrc se debe visualizar en los pasos **3 para Windows** o **4 para Linux** 

1. 

En el Artifactory (Jfrog) debemos buscar el repositorio que necesitamos tener acceso, lo seleccionaremos y en la parte superior derecha haremos click en "**Set me up**":
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_repo_artifactory_node.png) 
2. 

Al hacer click en "**Set me up**" debemos asegurarnos que el repositorio sea el que elegimos e introducimos nuestra contraseña de usuario, hacemos click en insert. 
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_config_npmrc_node.png) 
3. 

Al hacer click en Insert, bajamos un poco mas en la configuración y en la sección de "**Using basic authentication**" podemos visualizar el token en *_auth* que necesitaremos para configurar en los pasos posteriores.
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/download_settings_node.png) 

# 2. Configuración Maven (settings.xml)

Esta configuracion aplica para todos los nuevos equipos que trabajaran bajo los arquetipos basados en maven, para obtener el settings.xml. 

1. 

En el Artifactory (Jfrog) debemos buscar el repositorio que necesitamos tener acceso, lo seleccionaremos y en la parte superior derecha haremos click en "**Set me up**":
 ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_repo_artifactory.png) 
2. 

Al hacer click en "**Set me up**" debemos asegurarnos que el repositorio sea el que elegimos, introducimos nuestra contraseña de usuario, hacemos click en insert y luego hacemos click en Generate Settings, esto generará de manera automática el token para configurar en el archivo .npmrc
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/set_config_npmrc.png) 
3. 

Al generar los settings hacemos click en el boton de "**Download Snippet**" para descargar el archivo de settings.xml en el cual ya estara configurado con el usuario y la contraseña encriptada para poder acceder al artifactory.
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/download_settings.png) 
4. 

Archivo settings.xml al descargar el snippet:
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/tdp-cli/settings_xml.png) 

# 3. Windows

1. 

Ubicar la carpeta de usuario del ordenador:
  cd %userprofile% 
2. 

Crear el archivo ".npmrc":
  .-".npmrc" 
3. 

Modificar archivo ".npmrc":
  notepad ".npmrc" 
4. 

Agregar el siguiente valor y guardar los cambios en el archivo: 

```
1
2
3
4
```

```
//artifactory.genesiswebapps.net/artifactory/api/npm/{mesa}-npm-dev/:_auth="{token}"
always-auth=true
email=team.email@domain.com
registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/

```
|  |  |

- Recordar que las variables "{token}", "{mesa}" y "{[team-email@domain.com](mailto:team-email@domain.com)}" debe ser reemplazada por el valor proporcionado a la mesa para acceder a Artifactory. 

# 4. Linux

1. 

Ubicar la carpeta de usuario del ordenador:

  cd ~ 
2. 

Crear el archivo ".npmrc":

  touch ".npmrc" 
3. 

Modificar archivo ".npmrc":

  vim .npmrc 
4. 

Agregar el siguiente valor en el archivo: 

```
1
2
3
4
```

```
//artifactory.genesiswebapps.net/artifactory/api/npm/{mesa}-npm-dev/:_auth="{token}"
always-auth=true
email=team.email@domain.com
registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/

```
|  |  |

- Recordar que las variables "{token}", "{mesa}" y "{[team-email@domain.com](mailto:team-email@domain.com)}" debe ser reemplazada por el valor proporcionado a la mesa para acceder a Artifactory. 

1. Guardar el archivo presionando la tecla ESC y escribiendo ":wq". 
[Previous
              
              
                v3.3.0](https://backstage.genesiswebapps.net/docs/default/component/integration/documentation/genesis-framework/version-3-3-0/) [Next
              
              
                Lineamientos Generales](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/general-guid/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Lineamientos Generales
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Lineamientos Generales.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/general-guid/

# LINEAMIENTOS

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de los componentes de integración en los diferentes canales de Telefónica basados en una Arquitectura de Digital. Para ello se han desarrollado diferentes componentes cross o especializados, que permitan una mayor eficiencia en la ejecución de componentes como: auditoria, trazabilidad, errores, openapi, etc. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 2.0 | 22/05/2019 | Versión inicial | Jean Quero |
| 2.1 | 07/10/2019 | Manejo de Versiones | Arnoldo Gásperi |
| 2.2 | 23/01/2020 | Diagrama de componentes del framework y del generador cliente del arquetipo del framework. | Alejandro Condori, Alex Mancilla |
| 2.3 | 21/02/2020 | Se agrega nota de configuración para el CLI. | Arnoldo Gásperi |
| 2.4 | 03/03/2020 | Se agregó la sección de calidad de código | Alejandro Condor |
| 2.5 | 20/03/2020 | Se agregan los lineamientos del Config Server. Se agrega lineamientos para proyectos con gradle, agrega reportes de calidad de código con gradle. Se agrega lineamientos de auditoria y headers | Arnoldo Gásperi, Alex Mancilla, Alejandro Condori |
| 2.6 | 29/04/2020 | Se agregó servicio de KeyVault | Daniel Garay |
| 2.7 | 12/05/2020 | Se agregan escenarios de integración | Ernesto Laura |
| 2.8 | 27/05/2020 | Se agregó como configurar el uso del catálogo de errores | Alejandro Condori |
| 2.9 | 15/06/2020 | Se agregó detalle de la versión monorepo, actualización de datos del TDP CLI, Configuraciones del swagger | Alejandro Condori, Cesar Liroy, Paulo Farro |
| 2.11 | 17/09/2020 | Se agregaron nuevas funcionalidades al catálogo de errores | Alejandro Condori |
| 2.12 | 23/09/2020 | Lineamientos para Serverless | Arnoldo Gásperi |
| 2.13 | 16/11/2020 | Lineamiento de integración a Kafka OnPremise | Ernesto Laura |
| 2.14 | 14/12/2020 | Lineamientos Restful | Arnoldo Gásperi |
| 2.15 | 12/02/2021 | Gestión de tokens onPremise | Ernesto Laura |
| 2.16 | 27/05/2021 | Actualización a la versión del framework Génesis 1.4.1 | Arnoldo Gásperi |
| 2.17 | 04/06/2021 | Se reemplaza el capítulo 13 "Consideraciones de Arquitectura" por "Adecuaciones para DevOps" | Arnoldo Gásperi |
| 2.18 | 23/06//2021 | Se eliminan los capítulos para serverless y Azure Functions | Arnoldo Gásperi |
| 2.19 | 02/07/2021 | Se retira todo el lineamiento para la externalización de propiedades se unifica en este documento separado | Arnoldo Gásperi |
| 2.20 | 12/08/2021 | Se agrega integración con base de datos | Bryan Julca |
| 2.21 | 18/08/2021 | Se actualiza sección de integración con base de datos | Bryan Julca |
| 2.22 | 20/09//2021 | Se eliminan los capítulos representación de recursos y apis restful | Bryan Julca |
| 2.23 | 22/09/2021 | Se retira la sección del manejo del token OnPremise | Arnoldo Gásperi |
| 2.24 | 10/03/2022 | Se retira la sección de auditoría y se actualiza la sección del OpenApi | Arnoldo Gásperi |
| 2.24 | 25/08/2022 | Se añade configuración informativa sobre Hikari Connection Pool | Bryan Julca |
| 2.25 | 11/01/2023 | Se añade herramienta de detección de secretos | Bryan Julca |
| 2.26 | 15/03/2023 | Monitorireo de salud de los microservicios | Arnoldo Gásperi |

## 2. Propósito

El propósito de este documento es recopilar las diferentes reglas, lineamientos y descripción de activos de Arquitectura de Integración inmersos en la Arquitectura Digital. Este documento está dirigido a los arquitectos y demás personal técnico que requiera realizar diseños y construcción de soluciones sobre esta plataforma. 

## 3. Overview Arquitectura Backend

Esta arquitectura se orienta en la definición e implementación de herramientas que permitan implementar un modelo de integración modular, ligero, de fácil crecimiento, y con suficiente flexibilidad para incorporar nuevas tecnologías en el corto y mediano plazo. Para lograr esto, se utilizará una arquitectura orientada a microservicios y serverless, para lo cual se definirá un estándar base de componentes core que incorporan elementos básicos que deben tener estas plataformas, así como también, la nomenclatura y diferentes usos para su adopción. 

Esta arquitectura plantea los siguientes componentes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-1.PNG) *Figura 1: Componentes de la Arquitectura de Integración – Genesis* 

Este modelo de componente de Microservicios muestra una serie de capas básicas, teniendo en cuenta que los microservicios expondrán APIs, como principal mecanismo de comunicación y consumo con otros componentes, internos o externos a la arquitectura. Al utilizar microservicios, existen una serie de capacidades transversales que pueden ser abstraídas en paquetes o dependencias que permitan darle foco a la funcionalidad del negocio. 

El uso de APIs plantea la necesidad de definir mecanismos de control para su definición, nomenclatura y uso. 

## 4. Componentes de la Arquitectura

De acuerdo lo indicado en el overview, se detallan los siguientes componentes de la arquitectura: 

**Microservicios:** componente de software desarrollado en Sprint Boot Webflux, encargado de ejecutar tareas de lógica de negocio, transformación de datos, homologación de mensajes, orquestación y coreografía de mensajes, basados en un contrato previamente definido, con atributos de entrada y salida. 

**Serverless**: son aplicaciones diseñadas que incorporan servicios de terceras partes "Backend as a Service" (BaaS), y/o que incluye código de ejecución administrado, en contenedores efímeros en una plataforma como "Functions as a Service" (FaaS). 

**Auditoría:** se refiere a un componente transversal que permite generar información relevante para la compañía y que podría ser utilizada para validar errores, generar alarmas, evaluar performance de la aplicación, etc. 

**Logs:** componente transversal que define un mecanismo estándar de trazabilidad en los microservicios, permitiendo tanto al desarrollador como al operador de la plataforma, obtener información del comportamiento interno del microservicio. 

**OpenApi:** componente que encapsula el estándar del mercado Open Api 3, que permite homologar la documentación de las APIs de los microservicio, de forma que puede ser entendida por cualquier consumidor y sirva de referencia en otros componentes como el API Manager. 

**Seguridad:** componente que encapsula los mecanismos de seguridad que deberán gestionar los microservicio para encriptación de datos, autenticación, autorización gestión de keys, gestión de tokens, etc. 

**Starters:** componentes que encapsulan funcionalidades particulares y que aceleran el proceso de desarrollo, como conexiones a Base de Datos, consumos de servicios, conexiones a colas y consumo de cualquier otro componente legacy que requiera de alguna funcionalidad. 

**Gestión de Errores:** componente encargado de la homologación en la gestión de errores dentro del microservicio, estableciendo una estructura estándar para mostrar y registrar diferentes tipos de errores, de acuerdo con la necesidad a desarrollar. 

**Validaciones:** componente encargado de encapsular las validaciones requeridas en los request, response o cualquier atributo que debe ser considerado en cualquier microservicio (Por ejemplo, en los headers). 

*¿Por qué usar esta Arquitectura?* 

- Estandarización de los elementos de software y hardware que permiten garantizar su debido uso y con proyección de crecimiento. 
- Ofrece herramientas que abstraen a los equipos de desarrollo, de tareas y decisiones complejas para darle foco a las funcionalidades de negocio, ofreciendo valor lo más pronto posible. 
- En escenarios de crecimiento o decrecimiento, se requiere de un mínimo esfuerzo, por su carácter de flexibilidad. 
- Se adapta de forma simple al proceso de DevOps, mejorando la calidad y recurrencia del delivery de los servicios a ofrecer. 

## 5. Framework Genesis

El framework Genesis provee un marco para el desarrollo de microservicios en el entorno actual de Arquitectura Digital. En líneas generales utilizar esta herramienta ofrece: 

**Facilidad de Uso:** Con las herramientas que se han agregado al framework, el equipo de desarrollo puede construir microservicios de forma rápida y sencilla usando conocimientos básicos de desarrollo. Los conocimientos únicos que se deben tener como requisito son Java 8, Spring (Boot, Webflux, Core, Data) y algo de experiencia con programación reactiva. 

**Resilencia:** Gracias a la inclusión de mejores prácticas y patrones de diseño adecuados, los microservicios que se desarrollen usando el framework Génesis tienen respuestas eficientes ante los diferentes fallos que puedan ocurrir. 

**Estandarización en la construcción:** El tiempo de vida de cada uno de los componentes que pertenecen a Genesis está definido y listo para que los desarrolladores piensen en resolver el problema puntual de negocio y se mantengan en una capa de abstracción mayor a nivel de configuración.  

**Desacoplamiento:** Cada uno de nuestros componentes de Microservicios está pensado bajo una organización de gobierno y una colección de herramientas que nos permiten realizar microservicios con bajo grado de acoplamiento. 

**Portabilidad:** Por el diseño que se realizó en la arquitectura, se simplifica la migración hacia diferentes proveedores de cloud. Casi todos los componentes de la arquitectura están desacoplados de un proveedor de nube específico. 

## 6. Calidad de código

Los lineamientos incluyen reglas y análisis del código desarrollado por todos los proyectos alineados a Arquitectura Digital. El objetivo es fabricar software de calidad y para esto es vital generar código con mayor claridad, más eficientes y adaptados a una futura mejora. 

#### 6.1. Pruebas unitarias

Las pruebas unitarias son el cimiento que todo código de calidad debe cumplir, permite aislar partes del código y comprobar que funcionan a la perfección. Esto permitirá ahorra mucho tiempo en correcciones por software mal construido y también descubrir errores ante de que sean desplegados en producción.    

Por lineamientos todo proyecto debe cumplir con una cobertura de código mínima de 50% que será evaluado antes de ser desplegado en el ambiente correspondiente y bloqueándolo en caso no se cumpla la condición. 

###### 6.1.1. Jacoco

Para evaluar el nivel de cobertura de las pruebas unitarias se utilizará el plugin de Jacoco el cual no solo permite medir el porcentaje de cobertura de las pruebas sino que pone a nuestra disposición una variedad de métricas diferentes que permite una mejor valoración de los test que se han construido. Además, este reporte es posible integrarlo al SonarQube para tener una visión centralizada de la evolución de la cobertura de código. 

El desarrollador puede visualizar en su ambiente local visualizar el reporte de jacoco con un aspecto similar al siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-2.PNG) 

En este reporte es posible encontrar el porcentaje de cobertura de los test en las diferentes clases del proyecto. 

Si el proyecto es parte de Arquitectura Digital es posible aprovechar la integración del reporte de jacoco en el SonarQube y así poder visualizar con más detalle. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-3.PNG) 

#### 6.2. Herramientas de análisis de código estático

En el framework génesis se ha definido y configurado las siguientes herramientas de análisis de código que permitirán al desarrollador ejecutarlas y poder revisar los reportes para que realicen las mejoras y se logre obtener código de calidad. 

La ventaja de usar el framework es que el desarrollador ya no se debe preocupar en configurarlas en cada microservicio, solo debe preocuparse por cumplir las buenas prácticas de desarrollo de software. 

Para logra esto utilizaremos formateadores de estilo de código como CheckStyle, analizadores de código como PMD, analizadores de código en su ByteCode como SpotBugs, generador de reportes sobre cobertura de pruebas unitarias como Jacoco y utilizaremos SonarQube como herramienta centralizada para medir y visualizar los indicadores de calidad de código. 

###### 6.2.1 PMD

PMD es el primer analizador de código listado en este lineamiento y en general nos permite detectar un amplio rango de bugs potencial, código no seguro o no optimizado así como también código muerto, expresiones demasiado complicadas y código duplicado. Al momento de elaborar el presente documento las reglas de PMD para Java las podemos encontrar en el siguiente enlace: [https://pmd.github.io/pmd-6.20.0/pmd_rules_java.html](https://pmd.github.io/pmd-6.20.0/pmd_rules_java.html). 

La amplitud de las reglas que abarca PMD encontramos los siguientes temas: 

- Buenas prácticas: Reglas de codificación en Java que generalmente son aceptadas como de buenas prácticas. 
- Estilo de código. 
- Diseño: Reglas que ayudan a descubrir issues de diseño. 
- Documentación: Reglas relacionadas a la documentación de código. 
- Propensión al error: Reglas para detectar construcciones que están rotas, extremadamente confusas o propensas a errores en tiempo de ejecución. 
- Multithreading: Reglas que marcan problemas cuando se trabaja con múltiples hilos de ejecución. 
- Rendimiento: Reglas que marcan códigos suboptimizados. 
- Seguridad: Reglas que señalan posibles fallas de seguridad. 

El uso del PMD permite generar dos diferentes reportes: 

- CPD: Detección de código duplicado. 
- PMD: Verificación de las reglas de codificación. 

###### 6.2.2. SpotBug

El siguiente analizador de código a ser utilizado es el SpotBugs y aunque también hace una búsqueda de bugs potenciales esto se hace evaluando el bytecode que se genera luego de la compilación del proyecto y por lo tanto los casos que evalúa varían un poco de los encontrados por PMD. Para evaluar cuáles son las reglas que existen en SpotBubs podemos ir al siguiente enlace: [https://spotbugs.readthedocs.io/en/latest/bugDescriptions.html](https://spotbugs.readthedocs.io/en/latest/bugDescriptions.html). 

La amplitud de las reglas que abarca SpotBugs encontramos los siguientes temas: 

- Malas prácticas: Violaciones de recomendaciones y prácticas de código esenciales. 
- Exactitud: Error probable – un aparente error de codificación que resulta en un código que probablemente no era lo que el desarrollador pretendía. 
- Internacionalización: Fallas de código que tienen que ver con la internacionalización y la localización. 
- Vulnerabilidades ante código malicioso. 
- Exactitud multihilos: Fallas de código que involucran hilos, bloqueos y volátiles. 
- Rendimiento: Código que no es necesariamente incorrecta pero puede ser ineficiente. 
- Seguridad: Un uso de datas de entrada no confiable que pueden crear una vulnerabilidad de seguridad explotable de forma remota. 
- Código Dodgy: Código que es confuso, anómalo o escrito de una forma puede conllevar a errores. 

###### 6.2.3. CheckStyle

Este plugin permite realizar un análisis del código estatico buscando que se cumpla un estándar de codificación según las reglas que establesca en la herramienta. 

En la actualidad existe diferentes estilos de códigos para Java cada uno con sus particularidades y entre de ellos se destaca el estilo de Google para código Java la cual se puede encontrar en el siguiente enlace: [https://google.github.io/styleguide/javaguide.html](https://google.github.io/styleguide/javaguide.html) 

Este estándar abarca una gran variedad de tópicos, ellos son: 

- Archivos fuentes 

  - Nombre de los archivos 
  - Encoding de los archivos: UTF-8 
  - Caracteres especiales 

- Estructura de los archivos fuentes 

  - Licencias o información de copyright, si corresponde 
  - Sentencia Package 
  - Sentencia Import 
  - Declaración de Clases 

- Formato 

  - Llaves 
  - Indentación: +2 spacios 
  - Una sentencia por línea 
  - Límite de columnas en una línea: 100 
  - División de líneas 
  - Espacios en blanco 
  - Agrupación de paréntesis: recomendaciones 
  - Constructores específicos 

- Nombres 

  - Reglas communes para todos los identificadores 
  - Reglas por tipo de identificador: packages, clases, métodos, etc. 
  - Uso de mayúsculas 

- Prácticas de programación 

  - @Override: usar siempre 
  - Capturar excepciones: no ignorar 
  - Miembros estáticos: usar con su clase calificada 
  - Finalizers: no usar 

- Javadoc 

  - Formato 
  - El fragmento de resumen 
  - Dónde es usado el Javadoc 

Otro importante estilo de código java, y más antiguas, son las convenciones Sun y que pueden ser consultadas en el siguiente enlace: [https://checkstyle.org/styleguides/sun-code-conventions-19990420/CodeConvTOC.doc.html](https://checkstyle.org/styleguides/sun-code-conventions-19990420/CodeConvTOC.doc.html) 

En este estándar podremos encontrar otras reglas adicionales como las siguientes: 

- Comentarios 

  - Implementación de un formato de comentarios 

    - Bloques de comentarios  
    - Comentarios por línea  
    - Comentarios de finales de línea 
    - Comentarios de fin de línea 

- Declaraciones 

  - Números por línea 
  - Inicialización 
  - Asignación 
  - Declaración de clases e interfaces 

- Sentencias 

  - Sencillas  
  - Compuestas  
  - return 
  - if, if-else, if else-if else  
  - for 
  - while 
  - do-while 
  - switch 
  - try-catch 

Motivado a la gran aceptación y probada utilidad de ambos estándares para el estilo de codificación en Java es importante promover como lineamiento el uso de estos estándares y el uso de herramientas que garanticen su cumplimiento. 

La herramienta recomendada para garantizar el cumplimiento del estilo de código es CheckStyle ya que maneja ambos estándares y a su vez es altamente configurable y existen diferentes plugings tanto para Maven, Gradle así como para diferentes IDEs. 

Otra ventaja que se puede tener del uso de CheckStyle, tal como vimos en la sección 3.1,  es que el reporte que genera puede hacerse disponible para que herramientas como SonarQube permita el seguimiento de la aplicación del estilo entre los diferentes desarrollo. 

En el caso de los microservicios creados para Arquitectura Digital utilizando el CLI, se agregan nuevas reglas al Checkstyle con el uso del archivo `checkstyle.xml` o se suprimen reglas con el archivo `checkstyle-suppressions.xml` 

Un ejemplo de regla agregada es la que corresponde al namespace de la paquetería que debe comenzar con com.tdp.ms para los microservicios. Ej.: 

```
1
2
3
4
```

```
     name="PackageName"> 
       name="format" 
                value="com\.tdp\.ms\.*(\.[a-z][a-zA-Z0-9]+)*$"/> 
     

```
|  |  |

Y una de excepción de regla es no evaluar el código de los test: 

```
1
2
3
4
```

```
 
   checks="." 
            files="[\\/]test[\\/]"/> 
  

```
|  |  |

#### 6.3. Herramientas de detección de secretos y vulnerabilidades

Para la detección de anomalias dentro del código fuente se están empleando herramientas que permiten tener un mejor control sobre los entregables que se realizan. Se logrará mejorar tanto la calidad de los entregables como mantener buenas practicas con las siguientes herramientas: 

###### 6.3.1 Gitleaks

Herramienta para detectar y prevenir secretos como contraseñas, API keys y tokens en el código fuente. Esta herramienta se activirá de manera automatica durante cada commit que realicen, es fundamental que se tenga instalado Python y Go como se indica en la instalación del [TdP CLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-gitleaks-1.PNG) 

#### 6.4. Uso de herramientas

###### 6.4.1. Usando Maven como gestor de dependencias

Para poder ejecutar el análisis de código localmente debe ejecutar los siguientes comandos: 

```
1
```

```
    >> mvn compile test site 

```
|  |  |

Esto generará los siguientes reportes dentro de la carpeta target: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-4.PNG) *Figura 2: Reportes del análisis de código* 

Al abrir el index se podrán revisar todos los reportes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-5.PNG) *Figura 3: Revisión del reporte* 

###### 6.4.2. Usando Gradle como gestor de dependencias.

Para poder ejecutar el análisis de código localmente debe ejecutar los siguientes comandos: 

```
1
```

```
    >> gradle check 

```
|  |  |

Esto generará los siguientes reportes dentro de la carpeta build/reports: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-6.PNG) *Figura 4: Reportes en gradle* 

a- Reporte del checkstyle 

Los reportes se muestran seccionados por código fuente principal (main) y los test (test), asu vez según se puede visualizar en formato html o xml. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-7.PNG) 

b- Reporte del jacoco 

Los reportes se pueden visualizar en formato html (index.html) o xml (jacoco.xml). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-8.PNG) 

c- Reporte del pmd 

Los reportes se pueden visualizar en formato html y se muestran seccionados por código fuente principal (main) y los test (test). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-9.PNG) 

d- Reporte del spotbugs 

Los reportes se pueden visualizar en formato html y se muestran seccionados por código fuente principal (main) y los test (test). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-10.PNG) 

e- Reporte de la ejecución de Test 

Al abrir el index.html se podrán visualizar el resultado de la ejecución    del test unitario. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-11.PNG) 

## 7. Programación Funcional Reactiva

Más allá del concepto general que conseguimos en las diferentes fuentes de información, en Genesis nos parece más conveniente hablar de Programación Reactiva más como "Programación Funcional Reactiva". Esto se define de esta forma porque la programación reactiva puede hacerse sin programación funcional, pero se estaría incurriendo en casos muy complejos de programación con hilos. Con el escenario funcional a la mano y las operaciones Stream API (flatmap, zip, map, filter) que se pueden aplicar sobre streams de Java 8 podemos definir "Programación Funcional Reactiva" de la siguiente forma: "Una modalidad de programación asíncrona que trabaja sobre flujos de datos (Data Streams)". 

#### 7.1. Principales Consideraciones

Para hacer programación funcional reactiva estamos usando el patrón reactor. Con fines más específicos, estamos usando el framework Reactor en su versión 3.x. En este marco de trabajo se definen los siguientes componentes reactivos: 

**Flux:** es una secuencia asíncrona de cero o más elementos emitidos, que puede finalizar por una señal de finalización o un error. De esta forma, los valores posibles aceptados por esta componente son un valor, una señal de finalización o un error. Estos tres estados se reflejan en tres métodos: onNext, onComplete y onError.  

**Mono:** Este componente emite a lo sumo un elemento y termina con una señal onComplete u onError. 

Como lo mencionamos en la definición de programación funcional reactiva, usaremos el framework Reactive para implementar los microservicios. Adicional a esto, se utiliza Resilient como implementación del patron Circuit Breaker. 

#### 7.2. Estructura de Carpetas en el proyecto

Para los componentes de microservicio la paquetería recomendada está basada en las mejores prácticas que se manejan en el desarrollo de microservicios con Java. Los paquetes que definimos son los siguientes: 

**business:** Contiene las fuentes necesarias para proveer lógica de negocios. Aquí se podrán encontrar las interfaces de servicio y las implementaciones necesarias para el desarrollo de cada componente de microservicio. 

**config:** En este paquete se pueden encontrar las clases de configuración requeridas para el desarrollo del componente de microservicio en cuestión. 

**exception:** En caso de necesitar algún dominio particular de excepciones, las clases correspondientes deben ir en este paquete. 

**expose:** En este paquete se deben colocar las clases controladoras que sean requeridas para el manejo de peticiones y respuestas hacia los consumidores. 

**repository:** En este paquete se deben colocar las clases que representan operaciones con fuentes de datos externas. Se encuentran las interfaces asociadas y las implementaciones correspondientes. 

**model:** El paquete model contiene todas las clases de dominio necesarias para modelar los datos que se requieren para el negocio. 

## 8. Manejo de Excepciones y Respuestas de Error

En una arquitectura de microservicios es de vital importancia el proceso de definición del ciclo de vida de excepciones, ya que nos conviene que las excepciones viajen como objetos de error por razones de estandarización de protocolo de mensajería entre microservicios. Así mismo, si las excepciones se encuentran bien definidas es más probable que esquivemos problemas de tracking de fallas en nuestros distintos componentes.  

En el diagrama se puede observar claramente el manejo de excepciones en cada uno de los microservicios que pertenecen a la arquitectura Genesis. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-12.PNG) 

Cuando se dispara una excepción desde alguna de las capas de cada microservicio, se debe lanzar (throw) hacia la capa superior. Cuando esta excepción llega a la capa controlador es capturada por el ErrorControllerAdvice. Dentro de este, existen diferentes clases que implementan la interfaz ExceptionHandler, y cada uno de estas clases corresponde al tipo de excepción a capturar y cómo reaccionar ante este evento. Posterior a este paso, se debe consultar en el catálogo de errores según un código de excepción, si se encuentra se retorna el mensaje especifico. En caso contrario, se expone como un error genérico. 

#### 8.1. Tipos de Excepciones

Una buena práctica a la hora de modelar una arquitectura es segmentar las excepciones y darle el tratamiento adecuado. Por tal motivo dentro del framework Génesis se busca manejar una adecuada gama de excepciones con sus propios handlers. 

Las excepciones que actualmente tiene su propio handler en el framework son: 

- com.tdp.genesis.core.exception.GenesisCircuitBreakerException 
- com.tdp.genesis.core.exception.GenesisException 
- com.tdp.genesis.core.exception.impl.FieldValidationException 
- io.github.resilience4j.circuitbreaker.CallNotPermittedException 
- org.springframework.web.bind.support.WebExchangeBindException 
- org.springframework.web.server.ResponseStatusException. 
- org.springframework.web.server.ServerWebInputException 

De esta lista el uso de las excepciones GenesisCircuitBreakerException y CallNotPermittedException serán deprecadas ya que la implementación del patrón Circuit Braker será proporcionado por la plataforma. 

En caso que la excepción lanzada no corresponda a ninguna de estas excepciones, el framework implementa un handler genérico de forma que todas las excepciones tengan un tratamiento estándar y único dentro de los microservicios. 

#### 8.2. Estructura para las excepciones personalizadas

Con la finalidad de proporcionar un manejo estandarizado y simplificado para el manejo de excepciones personalizadas, el framework proporciona un modelo que se resume en el uso de una única clase de excepciones llamada GenesisException y una herramienta que facilite la creación de instancias de esta clase el cual recae en la clase GenesisExceptionBuilder. En el siguiente diagrama podemos ver la relación que existe entre las clases más importantes cuando queremos lanzar excepciones personalizadas. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-13.PNG) 

Los aspectos más relevantes a observar en este diagrama es el hecho que solo la clase GenesisException hereda de la clase RuntimeException, a su vez puede contener varios detalles para la excepción en instancias de GenesisExceptionDetail. 

Ahora bien, para poder personalizar nuestras excepciones contamos con el enumerado ErrorCategory el cual nos va a permitir asociar nuestra excepción a un código HTTP de error adecuado según el criterio aplicado, ya sean errores 400 o 500. 

Finalmente para contruir correctamente nuestras excepciones tenemos la clase GenesisExceptionBuilder y para los detalles la clase GenesisExceptionDetailBuilder. Estas clases nos ofrecen las operaciones con las cuales se pueden crear excepciones con toda la información y detalles necesarios para poder retornar un mensaje de error estandarizado según los lineamientos existentes en Telefónica del Perú. 

El detalle de estas clases pueden ser vista en el siguiente diagrama: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-14.PNG) 

Los aspectos más relevantes que se observan en el diagrama son: 

- El enumerado ErrorCategory define categorías de error para ser manejados con los estados http: 400, 401, 403, 404, 409, 412, 500, 501 y 503. 
- La clase GenesisException posee un método estático llamado builder para poder usar una instancia de la clase GenesisExceptionBuilder. 
- Es posible tomar una instancia de la clase Genesis Exception y retornarla como un Mono. 
- Se puede tener cero o más agregaciones de la clase GenesisExceptionDetail dentro de una instancia de GenesisException. 
- El diseño de las clases carecen de métodos getter y setter para sus propiedades. Esto motivado al uso de métodos de operación para facilitar su uso con la programación funcional. 
- La clase GenesisExceptionBuilder posee todas las operaciones necesarias para asignar los valores a una instancia de la clase GénesisException. 
- La clase GenesisExceptionDetailBuilder posee todas las operaciones necesarias para asignar los valores a una instancia de la clase GénesisExceptionDetail. 
- Para crear un detalle de excepción usamos el operador addDetail y para agregarla a la excepción se debe usar el operador push. 

Una instancia de GenesisExceptionBuilder retorna una instancia de GenesisException al invocar el método build(), y en caso de programación reactiva podemos usar los métodos buildAsMono() o buildAsFlux(). 

###### 8.2.1. Uso de excepciones personalizadas

A continuación se describe los pasos y elementos necesarios para poder utilizar el framework Génesis para manejar excepciones personalizadas con GenesisException y la respuesta de error estándar definida en el framework. 

Al momento de la elaboración del presente documento la versión del framework utilizada es la versión 1.4.1 y el microservicio de pruebas es el creado con el generador de código TDP-CLI en su versión 1.1.32 

Las dependencias relacionadas con el manejo de excepción y los mensajes de response de error son las siguientes: 

```
1
2
3
4
5
6
7
8
9
```

```
 
    com.tdp.genesis.core 
    genesis-core 
 

 
    com.tdp.genesis.starter.web 
    genesis-starter-web 
 

```
|  |  |

En el artefacto génesis-core vamos a encontrar la estructura de clases de excepciones que hemos visto en este documento y el génesis-starter-web encontramos el ErrorControllerAdvice y los diferentes elementos involucrados en el armado del response de error. 

Un uso completo de cómo lanzar una excepción del tipo GenesisException lo podemos ver en el siguiente ejemplo 1: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
```

```
// 1. Se crea una instancia de GenesisExceptionBuilder, 
// Que servirá para contruir adecuadamente nuestra excepción 

GenesisExceptionBuilder builder = GenesisException.builder(); 

// 2. Le asignamos el código del error  

throw builder.exceptionId(“$ERROR_CODE”) 

// 3. Se crea y retorna la excepción según lo definido previamente 
.build(); 

```
|  |  |

Ejemplo 2: Uso de wildcards 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
// 1. Se crea una instancia de GenesisExceptionBuilder, 
// Que servirá para contruir adecuadamente nuestra excepción 

GenesisExceptionBuilder builder = GenesisException.builder(); 

// 2. Le asignamos el código del error  

throw builder.exceptionId(“$ERROR_CODE”).wildcards(new String[]{“wildcard1”, “wildcard2”}) 

// 3. Se crea y retorna la excepción según lo definido previamente 
.build(); 

```
|  |  |

Un ejemplo del response de error utilizando el código anterior lo podemos ver en la siguiente imagen: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-15.PNG) 

De esta imagen podemos resaltar los siguientes aspectos: 

1. 

El estatus HTTP de respuesta es el 500 acorde al enumerado utilizado en la definición de la excepció. 
2. 

El json de respuesta tiene un formato estandarizado que es alimentado desde la fuente de datos del catálogo de errores y en caso sea un error no controlado es construido desde el mismo framework con los errores genéricos. 
3. 

En los headers se agregan los campos error-code y error-type que son tomados de las propiedades systemCode y errorType de la clase GenesisException. Adicionalmente podemos ver el header “HeaderException” y su valor “Exception value header” el cual agregamos en el código de error de ejemplo 

#### 8.3. Catálogo de errores

En el catálogo de errores se definen las directrices para diseñar, desarrollar y nutrir con información a una entidad centralizada con todos los errores que interactúan en la arquitectura, los cuales deben ser recopilados para luego ser utilizados por todos los elementos del sistema que lo requieran de manera de tener una organización de los errores posibles en la arquitectura y así facilitar la realización de las posibles soluciones de una manera más rápida y eficiente. 

Dentro de los elementos que abarca tenemos: 

- Nomenclatura del código de los errores. 

  - Prefijos 
  - Numeración 

- Tipos de errores. 
- Códigos de error. 
- Mensajes de error. 
- Estatus HTTP de respuesta. 

Dentro del framework, el artefacto genesis-starter-web  es el responsable de gestionar la llamada al componente de catálogo de errores y este a su vez es un microservicio que gestiona el catalogo desde una fuente externa que inicialmente será un Table Storage en Azure. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-16.PNG) 

## 8.3.1. Nomenclatura del código de los errores

En el catálogo de errores se definen las directrices para diseñar, desarrollar y nutrir con información a una entidad centralizada con todos los errores que interactúan en la arquitectura, los cuales deben ser recopilados para luego ser utilizados por todos los elementos del sistema que lo requieran, de esta manera poder tener una organización de los posibles errores en la arquitectura y así facilitar la realización de las soluciones de una manera más rápida y eficiente. 

Nomenclatura del código de los errores: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-17.PNG) 

Prefijo Tipo Error: Representa las abreviaturas para la clasificación de los tipos de error. Estos pueden ser: 

- POL: Politica 
- SVC: Cliente 
- SEC: Seguridad 
- SVR: Servidor. 

Numeración: Código numérico progresivo para identificar a los errores. 

**Ejemplo:** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-18.PNG) 

Prefijo Tipo Error: Error de Servidor. 

Numeración: Error número 001 de ese tipo. 

###### 8.3.2. Formato del mensaje de respuesta

Siguiendo el estándar TOpen-APIS de TdP el cuerpo del response body para reportar el Fault, o fallo durante la operación, con un microservicio deberá respetar el siguiente formato Json: 

- ExceptionType 

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| EXCEPTIONID | String | Sí | Identificador de la excepción. Es la concatenación de la clasificación del error del cliente más un valor entero que identifica de manera única el error dentro de cada categoría. |
| EXCEPTIONTEXT | String | Sí | Descripción del error asociado que puede incluir algunas variables específicas. |
| MOREINFO | String | No | Información adicional sobre el error y preferiblemente una URI donde se puede encontrar información más completa sobre el error. |
| USERMESSAGE | String | No | Mensaje destinado a ser mostrado al usuario de la aplicación que implementa la llamada del API. |
| HTTPSTATUS | Integer | SI | Código de respuesta http, devuelva en el response y también como status del request http. Importante: El código debe estar configurado en el catálogo de errores para que puede ser leído por el framework |

- ExceptionDetailsType 

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| COMPONENT | String | Sí | Componente en el que ocurre el error |
| DESCRIPTION | String | No | Descripción del detalle del error |

- Wildcard 

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| VALUE | String[] | No | Comodines proporcionados en el request, si no se envía en el builder de la excepción no será tomado en cuenta |

Un ejemplo del mensaje en Json es el siguiente: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
```

```
{ 
    "exceptionId": "SVR1003", 
    "userMessage": "There was a problem in the Service Providers network that prevented carry out the request", 
    "exceptionText": "Not Implemented Operation", 
    "moreInfo": "Sin descripcion configurada.", 
    "httpStatus": 405, 
    "exceptionDetails": [{ 
        "component": "testcatalogo" 
    }] 
}

```
|  |  |

###### 8.3.3. Tabla de errores

###### ## 8.3.3.1. Errores de Cliente

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SVC0001 | Generic Client Error | API Generic wildcard fault response | “Generic Client Error: %1”, %1 - additional info | 400 BAD REQUEST |
| SVC0003 | Invalid Input Value with a list of valid values | API Request with an element or attribute value not conforming to Swagger definitions or to a list of allowed Query Parameter values, because the element or attribute value belongs to an enumerated list of possible values. API Request with an element or attribute value not conforming to Swagger definitions or to a list of allowed Query Parameter values, because the element or attribute value belongs to an enumerated list of possible values. | “Invalid parameter value: %1. Possible values are: %2”, %1 Element/Attribute name, %2 - List of valid values | 400 BAD REQUEST |
| SVC0004 | Invalid Request URI | Requested API port or resource does not exist. | Invalid Request URI | 404 NOT FOUND |
| SVC0005 | Duplicated correlator | Correlator specified in a request message is invalid because it already exists. | “Correlator %1 specified in field %2 is a duplicate”, %1 Correlator, %2 - Field | 409 CONFLICT |
| SVC1000 | Missing Mandatory Parameter | API Request without mandatory field. | “Missing mandatory parameter: %1”, %1 Element/Attribute name | 400 BAD REQUEST |
| SVC1001 | Invalid Parameter | API Request with an element not conforming to Swagger definitions or to a list of allowed Query Parameters. | “Invalid parameter: %1”, %1 Element/Attribute name | 400 BAD REQUEST |
| SVC1003 | Invalid Requested Operation | Requested Operation does not exist | Requested HTTP Method Operation does not exist | 405 METHOD NOT ALLOWED |
| SVC1004 | Deprecated API version | API error response for requests over a deprecated version of the API. | “Requested version of API is deprecated. Use %1”, %1 - Supported versions of API | 400 BAD REQUEST |
| SVC1006 | Non Existent Resource ID | Reference to a resource identifier which does not exist in the collection/repository referred (e.g.: invalid Id) | “Resource %1 does not exist”, %1 Resource Identifier | 404 NOT FOUND |
| SVC1011 | Invalid parameter length | Request is indicating a parameter which overcomes length limit established by the service. | “Invalid %1 length. Length should be less than %2 characters”, %1 - Parameter %2 Parameter Maximum | 400 BAD REQUEST |
| SVC1013 | Non Allowed Operation | Operation syntax is right, but it does not fulfil the conditions (permissions,...) of the scenario or service. | “%1 Operation is not allowed: %2”, %1 Operation, %2 - Details | 403 FORBIDDEN |
| SVC1020 | Expected parameter missing | API error response for requests with the absence of some expected parameter. I.e.: a parameter that is needed in certain use case, even when the parameter is optional in Swagger | “Needed parameter was not found. %1”, %1 element/attribute name | 400 BAD REQUEST |
| SVC1021 | Wrong or unsupported parameter value | API Request with an element or attribute value in the body which is not valid in the body (not supported by the service logic, out of range, etc.). The value is valid according to Swagger but service logic does not support/allow it. | “Invalid parameter value: %1. Supported values are %2”, %1 Element/Attribute name, %2 - Supported values (inclusion of this information is optional) | 400 BAD REQUEST |
| SVC1023 | Content not well formed | The body of a REST request is not correctly formed, i.e.: the JSON body is not well formed | Parser Error: JSON content not well formed | 400 BAD REQUEST |
| SVC1024 | Repeated query parameter | API Request with a repeated query parameter | “Repeated query parameter: %1”, %1 name of the repeated query parameter | 400 BAD REQUEST |
| SVC3700 | Restart device request failed | The restart request failed and it was not possible to signal a restart command to the device | Restart device request failed when attempting it: %1.%1- additional info | 400 BAD REQUEST |
| SVC10653 | Unknown status in request | Indicated value for status in query parameter is not known for the application | “Status value set invalid %1. Possible values are: %2”, %1 status in query parameter %2 ? List of valid values | 400 BAD REQUEST |
| SVC10654 | Invalid date definition in request | Indicated value for endOrderDate and startOrderDate or endCompletionDate and startCompletionDate or other start/end date pairs is not valid (start must be prior to end) | Indicated combination for endDate and startDate is not valid | 400 BAD REQUEST |
| SVC10655 | Unknown substatus in request | Indicated value for substatus in query parameter is not known for the application | “subStatus value set invalid %1. Possible values are: %2”, %1 status in query parameter, %2 ? List of valid values | 400 BAD REQUEST |

###### 8.3.3.2. Errores de Servidor

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SVR1000 | Generic Server Fault | There was a problem in the Service Providers network that prevented to carry out the request. | 'Generic Server Error: %1', %1 - Details | 500 INTERNAL SERVER ERROR |
| SVR1003 | Not Implemented Operation | There was a problem in the Service Providers network that prevented to carry out the request. | 'Requested Operation is not implemented: %1', %1 - HTTP method | 501 NOT IMPLEMENTED |
| SVR1006 | Service Unavailable | There was a problem in Server side, unable to handle the request due to a temporary overloading or maintenance of the server. | Service temporarily unavailable: system overloaded | 503 SERVICE UNAVAILABLE |
| SVR1008 | Timeout processing request | There was a timeout in the server side while processing the request. | 'Timeout processing request[:%s]', [:%s] is optional %s - a string with more details about the timeout cause | 504 GATEWAY TIMEOUT |

###### 8.3.3.3. Errores de Seguridad

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SEC1001 | This response means "unauthenticated" | Although the HTTP standard specifies "unauthorized", semantically this response means "unauthenticated". That is, the client must authenticate itself to get the requested response. | The client must authenticate itself to get the requested response | 401 Unauthorized |
| SEC1008 | Invalid Security Header | Request has invalid security parameters present in message header. | “Invalid Security Header: %1”, %1- details | 401 Unauthorized |

###### 8.3.4. Manejo de los estatus HTTP

Para el manejo de los estatus HTTP que responden los microservicios, estos deberán respetar el estándar establecido por lo establecido por el IANA. En este documento haremos una breve descripción de los más relevantes para su uso en el manejo de errores y respuestas satisfactorias de parte de los microservicios. 

###### 8.3.5. Clases de estatus HTTP

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 2xx* | Success | Esta clase de código de estado indica que la solicitud del cliente fue recibida, entendida y aceptada satisfactoriamente. |
| 4xx* | Client Error | El código de estado de la clase 4xx está destinado a los casos en los que el cliente parece haber cometido un error. Estos códigos de estado son aplicables a cualquier método de solicitud. |
| 5xx* | Server Error | Los códigos de estado de respuesta que comienzan con el dígito "5" indican casos en los que el servidor sabe que se ha equivocado o que no puede realizar la solicitud. |

- xx se refiere a los números comprendidos del 1 al 99. 

###### 8.3.6. 2xx Success

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 200 | OK | Respuesta estándar para solicitudes HTTP exitosas. La respuesta real dependerá del método de solicitud utilizado. |
| 201 | Created | La solicitud se ha cumplido y dio como resultado la creación de un nuevo recurso. |
| 204 | No Content | El servidor procesó correctamente la solicitud, pero no devuelve ningún contenido. |

###### 8.3.7. 4xx Client errors

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 400 | Bad Request | La solicitud no pudo ser entendida por el servidor debido a una sintaxis mal formada. El cliente no debe repetir la solicitud sin modificaciones. |
| 401 | Unauthorized | Código de respuesta para un token de autenticación inválido o perdido. |
| 403 | Forbidden | La solicitud fue una solicitud legal, pero el servidor se niega a responder. Código de error para el usuario no autorizado para realizar la operación o el recurso no está disponible por algún motivo. |
| 404 | Not Found | El servidor no ha encontrado nada que coincida con el URI de solicitud. No se indica si la condición es temporal o permanente. Se usa cuando no se encuentra el recurso solicitado, si no existe o si hubo un 401 o un 403 que, por razones de seguridad, el servicio desea enmascarar. |
| 409 | Conflict | La solicitud no pudo completarse debido a un conflicto con el estado actual del recurso. Este código solo se permite en situaciones en las que se espera que el usuario pueda resolver el conflicto y volver a enviar la solicitud. |

###### 8.3.8. 5xx Server errors

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 500 | Internal Server Error | El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. |
| 503 | Service Unavailable | El servidor actualmente no puede manejar la solicitud debido a una sobrecarga temporal o mantenimiento del servidor. La implicación es que esta es una condición temporal que se aliviará después de un poco de retraso. |

#### 8.4. Configuración del microservicio

Todos los microservicios que deban usar el catálogo de errores deben hacer las siguientes configuraciones: 

#### 8.4.1. Properties

En el archivo `application.yml` se debe agregar las siguientes configuraciones: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-19.PNG) 

La cual indica: 

- url: Endpoint del api manager 
- suscription-key: Código de subscripción 
- connect timeout (opcional): Tiempo que espera el microservicio para la conexión (configurable). 
- read timeout (opcional): Tiempo que espera el microservicio para la lectura (configurable). 
- write timeout (opcional): Tiempo que espera el microservicio para la escritura (configurable) . 

#### 8.4.2. Dependencia

Para que el microservicio pueda usar el catálogo de errores se debe usar una versión 1.3.7  o superior del framework Génesis. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-20.PNG) 

## 9. Detallando la Arquitectura

#### 9.1. Gestión de Logs

En todo proyecto de desarrollo de software debe existir un componente que se encargue de recolectar los eventos que se van ejecutando en las distintas instancias de aplicación. Estos componentes se denominan logs (Bitácoras), y almacenan las trazas generadas por cada componente de arquitectura. 

Dentro del Framework Genesis es utilizada la librería SLF4J (The Simple Logging Facade for [4] Java) que permite utilizar otros frameworks como logback, log4j, etc). Por cuestiones de simplicidad de código se utilizará la anotación @slf4j provista por Lombok. 

#### 9.2. Persistencia de Logs

Con la finalidad de tener un manejo centralizado y debido a que los ambientes de ejecución de los microservicios son efímeros, el proceso de persistencia consistirá en mantener el estándar de salida de las trazas que es la consola y la plataforma mediante un agente de LogDNA serán enviados a este sistema centralizado de gestión de Logs. 

#### 9.3. Niveles de Severidad

Las herramientas de logging nos permiten segmentar los logs que se van a emitir con niveles de severidad predeterminados. En el caso de SLF4J provee 5 niveles determinados que son: ERROR, WARN, INFO y DEBUG. 

**ERROR:** Este nivel nos provee segmentación orientada a los errores que se disparan en cada componente de software. La audiencia principal de este nivel de severidad son los sistemas de monitoreo y los operadores de sistema. Los escenarios en los que se puede considerar esta segmentación son los siguientes: 

- Inconsistencia de algún estado interno que es incorregible. En estos casos se loguean este tipo de condiciones, se debe forzar la finalización del proceso en cuestión. 
  - Inconsistencia de un estado interno. En estos casos se escribe el evento y su contexto en el log, pero el proceso sigue su proceso de funcionamiento después de disparar alguna acción correctora. 
  - Errores a nivel de inconsistencia de datos sobre las peticiones que se realicen sobre un proceso determinado. 

**WARN:** Este nivel de severidad se usa para eventos que indican comportamientos irregulares de los que ya se tiene bien establecido un mecanismo de recuperación que no influye en el funcionamiento del sistema. La audiencia para estos eventos son sistemas automatizados, operadores y administradores de sistema. 

**INFO:** El nivel INFO es útil para eventos que constituyen cambios de estado frecuentes. Entre estos cambios se pueden mencionar: inicialización/finalización de estados, transformaciones a nivel de datos, entre otros. La audiencia para este tipo de severidad son sistemas de extracción de data, operadores y administradores de sistema. 

**DEBUG:** Este nivel de severidad se usa para tarea de depuración. Se presentan cambios de estado relevantes para el ciclo de desarrollo de la funcionalidad objetivo. Se pueden utilizar estas trazas en los siguientes casos: 

- A la hora de conseguir algún error en la aplicación, las tramas de debug pueden ser vitales ya que nos permiten visualizar los cambios de estado irregulares de nuestra aplicación. 
  - En el ciclo de desarrollo se deben colocar estas trazas en puntos donde los cambios de estado representan alta prioridad. De esta manera, es posible verificar que las transformaciones de estado se ejecutan de manera correcta. 
  - Para medir tiempos de respuesta en procesos determinados. Se puede colocar momento de inicio y finalización junto con el tiempo transcurrido. 
  - La audiencia para este tipo de severidad son desarrolladores que requieren hacer depuración de código o hacer mediciones de performance. 

#### 9.4. Headers

Los headers son parte importante de los request y response de una API, en tal sentido el framework génesis contempla los headers que han sido recomendados por el equipo de Arquitectura de TDP de acuerdo a su análisis del TOPEN API. 

###### 9.4.1. Request

- UNICA-ServiceId: 
    El valor de este elemento debe ser un identificador único de cada ejecución dentro del contexto de la aplicación consumidora. En cada petición la aplicación consumidora debe generar e informar este valor que deberá ser devuelto en la respuesta con el fin de correlacionar los mensajes de petición y respuesta. A diferencia del elemento PID, donde su valor puede ser compartido entre distintas ejecuciones, el valor de este elemento no pude ser compartido entre ejecuciones, aunque se trate de peticiones al mismo servicio. 
    Patrón: "[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}" 
    **Obligatorio** 
- UNICA-Application: 
    Identificación del sistema que origina la petición. 
    **Obligatorio** 
- UNICA-PID: 
    El valor de este elemento debe ser un identificador único del flujo de ejecución para cubrir funcionalmente las interacciones que se puedan necesitar para completar un proceso o subproceso de negocio, permitiendo al consumidor asociar ejecuciones a varios servicios dentro de la misma unidad funcional. El valor de este elemento deberá ser retornado en la respuesta con el fin de correlacionar los mensajes de petición y respuesta asociados a determinado nivel de agrupación. Por ejemplo, si para realizar alguna tramitación es necesario ejecutar varias operaciones, la aplicación consumidora generara un identificador único que mantendrá vivo en su contexto y que será común en las invocaciones a los servicios implicados. 
    Patrón: "[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}" 
    **Obligatorio** 
- UNICA-User: 
    Identificador del usuario del sistema y/o subsistema que inicia la petición. 
    **Obligatorio** 
- Content-type: 
    Esta cabecera es usada para indicar el "media type" original del recurso. En las peticiones (como POST, PUT o PATCH), se manejará contenido en formato JSON por lo tanto sus valores sería el siguiente:
    - application/json 

###### 9.4.2. Response

- UNICA-ServiceId: 
    El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes a nivel de ejecución. 
- UNICA-PID: 
    El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes. 

#### 9.5. Especificación OpenApi 3

En la Arquitectura Digital el uso de la especificación OpenApi 3 permite tener una documentación estándar de las APIs de los microservicios y facilitar la portabilidad entre APIs Management. De igual manera es una especificación abierta para definir API REST, definiendo una serie de reglas, especificaciones y herramientas que ayudan a documentar las APIs. Un documento OpenApi 3 es el equivalente de API REST de un documento WSDL para un servicio web basado en SOAP. 

Aunque existen otras plataformas que ofrecen frameworks diferentes, OpenApi 3 es la más utilizada y aceptada en el mercado dado que la documentación que genera puede utilizarse directamente para automatizar procesos dependientes de APIs, además que se puede encontrar integrado en las herramientas en los principales API Management del mercado. 

Es importante destacar que la definición de los atributos y valores, proviene de los acuerdos previos con Telefónica Global, o con el equipo interno de TI, los cuales van a generar el OpenApi 3 correspondiente para iniciar los desarrollos. 

Las rutas para obtener la información de la documentación y especificación de los servicios expuestos por las aplicaciones desarrolladas con el framework son las siguientes: 

- **Api-Swagger: CONTEXT_PATH/v3/api-docs**, muestra la información de las API-REST de la aplicación en formato JSON. Esta información se puede llevar a un editor para su mejor visualización (ejm: [https://editor.swagger.io/)](https://editor.swagger.io/)). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-21.PNG) 

- **Swagger UI: CONTEXT_PATH/swagger-ui/index.html**, muestra de forma visual e interactiva la información de las API-REST de la aplicación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-22.PNG) 

Para deshabilitar los endpoint del OpenApi se require utilizar una versión de Génesis 1.5.4 o superior con la finalidad de poder utilizar la propiedad springfox.documentation.enabled con el valor de false. 

## 10. Comunicación entre Microservicios

La comunicación entre microservicios tiene que ser eficiente y sólida. Con una gran cantidad de pequeños servicios interactuando para realizar una sola transacción. 

Existen dos patrones de mensajería básicos que los microservicios pueden usar para comunicarse entre ellos: 

- **Comunicación sincrónica.** En este patrón, un servicio llama a una API REST que otro servicio expone mediante un protocolo como HTTP/HTTPS. Esta opción es un patrón de mensajería sincrónico porque el autor de la llamada espera a la respuesta del receptor. 
- **Paso de mensajes asincrónicos.** En este patrón, un servicio envía el mensaje sin esperar por la respuesta, y uno o más servicios procesan el mensaje de forma asincrónica. 

Para el proyecto de Arquitectura Digital, se define que la comunicación dentro de la capa de contenedores se realiza de manera síncrona y reactiva con el uso del patrón Reactor, que permite manejar flujos de eventos de las operaciones realizadas entre los microservicios. Mientras que las conexiones entre los microservicios hacia la capa de legados y Core se realizará de manera síncrona.  

Para consumir microservicios se exponen APIs a través de un API Management con el protocolo HTTPS,y se considera el estándar REST para obtener datos y realizar operaciones sobre ellos sin estructuras de datos complejas.  

## 11. Activos de Arquitectura

Los activos de Arquitectura de Integración, están orientados a componentes de software que encapsulan funcionalidades Cross, que deben ser consideradas bajo una arquitectura de microservicios y que deben estar homologados para ofrecer el nivel de servicio adecuado. 

#### 11.1. Componente CORE del framework

Genesis es el framework backend el cual está basado en spring boot, la nueva versión del framework 1.4.x utiliza gradle como gestor de dependencias y está construido bajo una estructura monorepo. 

1. 

**fr-genesis-framework**: el framework se encuentra ubicado en [fr-genesis-framework](https://bitbucket.org/telefonica-peru/fr-genesis-framework) y  consta de los siguientes componentes 

1.1. **fr-genesis-core**:Componente core que posee las clases bases del proyecto TdP Framework Génesis; como excepciones, models, decorators, constants, annotations. El componente se encuentra ubicado en: [genesis-core](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-support) 

1.2. **fr-genesis-core-support**: Componente core que posee las clases bases del proyecto TdP Framework Génesis; como interceptors, audits, sender. El componente se encuentra ubicado en: [genesis-support](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-support) 

1.3. **fr-genesis-starters**: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
1.3.1. **genesis-starter-web:**: Starter medular del Framework TDP, posee los handler para validación de campos, formato de mensajes de error, estatus http, auditoría en la llamadas y respuestas de los endpoints para reportarlos a la herramienta de monitoreo, anotaciones para validación de campos, carga de configuraciones (yml, properties), realiza la ejecución del microservicio, utilitario para Excepciones y llamadas a HTTP, configuración de swagger. El componente se encuentra ubicado en: [genesis-starter-web](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-web)

1.3.2. **genesis-core-starter-ws**: Starter que permite, La abstracción de la configuración que se debe hacer cuando se desarrolla un cliente web service soap para desacoplando de la capa Business la lógica no funcional relacionada a la conexión y parseo de la comunicación web service SOAP. El componente se encuentra ubicado en: [genesis-starter-ws](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-ws)

1.3.3. **genesis-starter-tablestorage**: Stater que permite abstraer la lógica de inserción, actualizaciones, eliminaciones de información almacenada en el Table Storage de Azure. El componente se encuentra ubicado en: [genesis-starter-tablestorage](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-tablestorage)

1.3.4. **genesis-starter-cosmosdb**: Stater que permite la conexión y manejo de datos utilizando un Azure CosmosDB: [genesis-starter-cosmosdb](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-cosmosdb)

1.3.5. **genesis-starter-notification**: Stater que gestiona el envío de mensajes de forma asíncrona al proceso de notificación hacia APIs Externas: [genesis-starter-notification](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-notification)

1.3.6. **genesis-starter-tokenonpremise**: Stater que obtiene el access_token requerido para utilizar las APIs ubicadas en el API Management OnPremise: [genesis-starter-tokenonpremise](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-tokenonpremise)

1.3.7. **genesis-starter-webclient**: Stater con una variedad de filtros que se pueden agregar al cliente Web de Webflux (WebClient) para facilitar la trazabilidad de las peticiones: [genesis-starter-webclient](https://bitbucket.org/telefonica-peru/fr-genesis-framework/src/master/genesis-starters/genesis-starter-webclient)

```
|  |  |

2. 

**fr-genesis-dependencies:** Componente en maven, que gestiona las dependencias comunes para los proyectos de microservicios que usen el framework Génesis. El componente se encuentra ubicado en [https://bitbucket.org/telefonica-peru/fr-genesis-dependencies](https://bitbucket.org/telefonica-peru/fr-genesis-dependencies) 
3. **fr-genesis-dependencies-plugin:** Plugin en gradle, que gestiona las dependencias comunes para los proyectos de microservicios que usen el framework Génesis. El componente se encuentra ubicado en [https://bitbucket.org/telefonica-peru/fr-genesis-dependencies-plugin](https://bitbucket.org/telefonica-peru/fr-genesis-dependencies-plugin) 
4. **cfg-genesis-dependencies:** Contiene las diferentes versiones del archivo libraries.gradle, libraries-1.0.gradle, etc. Su ubicación se encuentra en [https://bitbucket.org/telefonica-peru/cfg-genesis-dependencies](https://bitbucket.org/telefonica-peru/cfg-genesis-dependencies) 
5. **cli-genesis-generico:** Arquetipo base, para generar un proyecto en microservicios utilizando el framework génesis se encuentra ubicado en [https://bitbucket.org/telefonica-peru/cli-genesis-generico](https://bitbucket.org/telefonica-peru/cli-genesis-generico) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-23.PNG) 

#### 11.1. Componentes de soporte del framework

a- **Auditoria**
    El componente de auditoria el cual es altamente desacoplado, embebido, asíncrono, seguro y de alto rendimiento usado para la gestión de auditoria. Este componente está principalmente administrado por la plataforma quien a través de un agente enviará las trazas generadas a una herramienta centralizada. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-24.PNG) 

b- **Catálogo de errores** 
    Elementos del framework ubicados en el genesis-starterweb, es el responsable de gestionar el componente de catálogo de errores, el cual a través de un microservicio gestiona el catalogo desde una fuente externa. Este componente está detallado extensamente en la sección correspondiente. 

c- **OpenApi 3**
    Componente que encapsula el estándar del mercado OpenApi3, que permite homologar la descripción del microservicio y su API. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-25.PNG) 

d- **Bean Validate**
    Componente encargado de encapsular las validaciones requeridas en los request, response o cualquier atributo que debe ser considerado en cualquier microservicio (Por ejemplo en los headers). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-27.PNG) 

e- **Gestor de dependencias Gradle**
    Componente encargado de encapsular las las dependencias del framework génesis y las librerías que necesita el framework, abstrae la configuración de dependencias, plugins de verificación de calidad de código y otras configuraciones generales. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-28.PNG) 

*Diagrama de componentes del gesto de dependencias génesis-dependencies-plugin.jar* 

#### 11.2. Arquetipos base del framework

Los activos de Arquitectura de Integración incluyen un proyecto desarrollado en node.js (nd-genesis-tdp-cli) para la creación de los arquetipos base para la creación de microservicios. A continuación se muestra el diagrama de componentes para la generación del arquetipo base de microservicios. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-29.PNG) 

*Diagrama de componentes generación del arquetipo base de microservicios* 

## 12. Uso de Componentes

#### 12.1. Uso de los componentes del framework

Para utilizar estas dependencias la configuración principal es en el archivo POM del microservicio, agregando: 

```
1
2
3
4
5
```

```
 
    com.tdp.genesis    
    {nombre_dependencia}    
    ${genesis.version}  

```
|  |  |

Para el escenario del microservicio GVS, se realizaron los siguientes ajustes (para mayor detalle este componente está ubicado en: [https://bitbucket.org/telefonica-peru/ms-genesis-gvs](https://bitbucket.org/telefonica-peru/ms-genesis-gvs)): 

Se debe incluir dentro de la configuración del contexto lo siguiente: 

a- Configuración del Bean: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-30.PNG) 

b- Valores de Configuración. Los atributos configurados deben ser los siguientes: 

| Atributo | Obligatorio | Descripción |
| --- | --- | --- |
| DefaultUri | Si | La Uri que corresponde al cliente Web Service. |
| Interceptors | No | En caso que el Web Service requiera autenticación a través de un usuario y contraseña. |
| Marshaller | Si | Nombre del paquete donde está el ObjectFactory de Jaxb. |
| UmMarshaller | Si | Nombre del paquete donde está el ObjectFactory de Jaxb. |

c- Trazabilidad.  En caso que se quiera visualizar el request y el response en el log de forma asincrónica se debe configurar la siguiente propiedad en el archivo logback_spring.xml: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-31.PNG) 

d- Invocación. El cliente provee dos métodos muy útiles: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-32.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-33.PNG) 

Este método es utilizado para hacer una llamada al webservice y obtener un objeto Single. Este método es equivalente al del mismo nombre del WebServiceTemplate. Ejemplo de Uso: 

La otra forma de invocarlo es a través de un **nonBlock**. 

Este método se puede usar para hacer una llamada usando otro método del WebServiceTemplate. Como el cliente provisto hereda de la clase WebServiceGatewaySupport, se puede obtener el template y entregarle al método una llamada bloqueante y éste la encapsularía en un Single. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-34.PNG) 

Este método se puede usar para hacer una llamada usando otro método del WebServiceTemplate. Como el cliente provisto hereda de la clase WebServiceGatewaySupport, se puede obtener el template y entregarle al método una llamada bloqueante y éste la encapsularía en un Single. 

#### 12.2. Uso de cliente generador del arquetipo del framework

Como paso previo a la instalación del CLI es importante que los archivos de configuración para Node ($HOME/.npmrc) adicionalmente en caso se seleccione el gestor de dependencia Maven ($HOME/.m2/settings.xml) tengan los parámetros establecidos en el documento de lineamientos de DevOps para ambas configuraciones.  

En caso se selecccione el gestor de depdencias gradle deberá comprobar antes estén activos los repositorios gradle necesarios para lo cual deberá coodinar con el grupo Devops. 

Para su primera instalación: 

```
1
```

```
    npm install -g @tdp/tdp-cli 

```
|  |  |

Para su actualización: 

```
1
```

```
    npm install -g @tdp/tdp-cli --force 

```
|  |  |

Para su desinstalación: 

```
1
```

```
    npm uninstall -g @tdp/tdp-cli 

```
|  |  |

Para la ejecución del TdP-CLI ejecutamos el siguiente comando: 

```
1
```

```
    tdp

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-35.PNG) 

```
1
```

```
    tdp microservice 

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-36.PNG) 

## 13. Adecuaciones para DevOps

En esta sección se detallan como ajustar los desarrollos de microservicios a lineamientos o definiciones que se tienen que cumplir para DevOps. 

#### 13.1. Restricción para el @RequestMapping

El basePath del endpoint a ser expuesto por el microservicio deberá estar presente exclusivamente en la anotación @RequestMapping de cada clase controladora con el mismo valor en todas ellas, de la siguiente manera: 

```
1
```

```
@RequestMapping("/basepath/to/endpoint")

```
|  |  |

Adicionalmente, la anotación no deberá dentro de ningún bloque de comentarios o estar en una línea comentada de ninguna clase controladora. Por ejemplo: 

```
1
```

```
// @RequestMapping("/basepath/to/endpoint")

```
|  |  |

ó 

```
1
2
3
```

```
/*
@RequestMapping("/basepath/to/endpoint")
*/

```
|  |  |

Es importante resaltar que el valor del path en la anotación @RequestMapping deberá tener el mismo valor en todas las clases controladoras del microservicio. El siguiente ejemplo es un caso a evitar: 

```
1
2
3
4
```

```
@RequestMapping("/basepath/v1/endpoint")
public class ControladorA {
...
}

```
|  |  |

```
1
2
3
4
```

```
@RequestMapping("/basepath/v2/endpoint")
public class ControladorB {
...
}

```
|  |  |

En este caso tenemos dos controladores que tienen una definición diferente de la ruta base, lo cual se debe evitar. 

De igual manera, tampoco se deberá definir el basePath como valor del property context-path en el archivo application.yml y conservar el valor que ya trae por defecto el microservicio cuando se genera con el TDP-CLI. Por ejemplo: 

```
1
2
3
```

```
server:
    servlet:
      context-path: /custom-path

```
|  |  |

- **Por recomendación se debe de manejar todo dentro de un solo Controller.** 

## 14. Capa de Negocio

- La información de negocio residen en los sistemas Onpremise. 
- De las aplicaciones frontend, su capa de backend (nube) debe de tener sólo lógicas de orquestación, comportamiento para el frontend (BFF). 
- El manejo del token (Oauth 2.0) de consumo de las APIs deberá ser gestionado por la capa de integración de microservicio para el acceso a las APIs de otras redes. 

## 15. Escenarios de integración

Se especifican las conexiones que hay entre los componentes en los diferentes entornos de la nube y OnPremise: 

- **RCO:** Red Corporativa 
- **RSE:** Red de servicios 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/escenarios_integracion.png) 

a- Desde RCO a RSE: 
    La conexión se pasará a través del Datapower interno del RCO hacia el ESB del RSE. 

b- Desde RSE a RCO: 
    La conexión de los componentes irá hacia el Datapower interno del RCO. 

Cuadro de decisiones para la integración de entornos: 

|  | Api Management (On Premise) | API Management (Azure) | API Connect (IBM Cloud) | Third Party Integration |
| --- | --- | --- | --- | --- |

| App Service (Azure) | No aplica No aplica | 1. Debe de manejar Token de sesión generada por Azure AD B2C para aplicaciones con autenticación o el APP token para aplicaciones sin autenticación.2. Consumo hacía MicroServicios AKS | No aplica | 1. Consumo usando el API Management de Azure.2. Se solicitará crear una red privada hacía los proveedores del servicio usando VPN de API Management.3. HTTP Headers |

| AKS (Azure) | 1. Debe de manejar Token de sesión de usuario interno/Aplicación (Oauth 2.0 + ClienteId+ SecretId)2. Consumos hacía T-Open, para realizar composiciones.3. Orientado a mensaje SID. | No Aplica | 1. Debe de manejar Token de aplicación generada por el API Connect (Oauth 2.0 + ClienteId+ SecretId)2. Consumo hacía servicios expuestos en cloud foundry, para realizar orquestaciones de información. | 1. Consumo usando el API Management de Azure.2. Se solicitará crear una red privada hacía los proveedores del servicio usando VPN de API Management.3. HTTP Headers |

| Cloud Foundry (IBM Cloud) | 1. Debe de manejar Token de sesión de usuario interno/Aplicación (Oauth 2.0 + ClienteId+ SecretId)2. Consumos hacía T-Open. | 1. Debe de manejar Token de aplicación generada por el API Management de Azure (Oauth 2.0 + ClienteId+ SecretId)2. Consumo para orquestas otros microservicios reutilizables (ejem. Ms utilitarios). | 1. Debe de manejar Token de aplicación generada por el API Connect (Oauth 2.0 + ClienteId+ SecretId)2. Consumo entre servicios expuestos en la nube de IBM. | 1. Consumo usando el API Connect de IBM Cloud.2. Se solicitará un bloqueo de volumetría en el proveedor de servicios.3. Se solicitará HTTP Headers. |

| Aplicación OnPremise (RCO) | No aplica | 1. A través del Data Power Externo con el componente de MPG.2. Se internalizará a través del BUS de RCO y será consumido desde ahí. | No aplica | 1. A través del Data Power Externo con el componente de MPG.2. Establecer una VPN con el proveedor de servicios.3. Se internalizará a través del BUS de RCO y será consumido desde ahí. |

| Aplicación OnPremise (RSE) | No aplica | No aplica | No aplica | 1. A través del Data Power Externo con el componente de MPG.2. Establecer una VPN con el proveedor de servicios.3. Se internalizará a través del BUS de RCO y será consumido desde ahí, usando el Data Power Interno. |

#### 15.1. Integración entre Azure y RCO para el uso de Kafka

###### 15.1.1 Publicador (Cloud) – Suscriptor (OnPremise)

En este escenario, el flujo de eventos se da desde la nube, y son procesados por componentes OnPremise. 

a- **Publicación de eventos:**  Se realiza invocando el API Management OnPremise que expone el servicio que realiza la función de enviar la trama al tópico de Kafka. Esta publicación se hará mediante un servicio con múltiples operaciones por cada tópico de Kafka. 

b- **Suscripción de eventos:** Se realiza suscribiendo de manera local al tópico correspondiente. Cada suscriptor tendrá un Group ID de suscripción independiente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/Cloud_OnPremise.png) 

###### 15.1.2 Publicador (OnPremise) – Suscriptor (Cloud)

En este escenario, el flujo de eventos se da desde onPremise, y son procesados por componentes en la nube. 

c- **Publicación de eventos:**  Se realiza enviando de manera local los eventos al tópico de Kafka. 

d- **Suscripción de eventos:** Se realiza suscribiendo los componentes de la nube al tópico de Kafka a través de una VPN. Cada suscriptor tendrá un Gropu ID de suscripción independiente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/OnPremise_Cloud.png) 

Para el consumo de los mensajes en tópicos de Kafka, se hará uso de las bibliotecas de Kafka de Spring. 

**Configuración de la conexión** 

La configuración de la conexión se hará a través de una clase KafkaConfig, la cual tendrá el objeto con los parámetros de conexión a los brokers y el GroupId del consumidor que se esté creando: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-43.PNG) 

También contendrá la implementación de métodos para la creación de los objetos de conexión: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-44.PNG) 

Los valores de los parámetros usados anteriormente se deben obtener del config-server, al cual se referenciarán desde una clase de Property: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-45.PNG) 

**Consumo de mensajes** 

El consumo de los mensajes se realizará implementando un método que tenga el tag @KafkaListener, el cual tendrá como parámetro el nombre del tópico a consumir. 

Este es un ejemplo del método que implementa el consumo del tópico mencionado anteriormente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/lineamientos-a-46.PNG) 

#### 15.2 Integración con base de datos relacionales

Para realizar la integración con base de datos se recomienda utilizar frameworks que están orientado a ello, por ejemplo, como etapa inicial se puede emplear Spring Data tanto para las integraciones a nivel Cloud como On Premise. 

**En los escenarios donde se integre con base de datos legadas y ya cuenten con Stored Procedure, se puede mantener el uso de los frameworks para hacer llamado a estos componentes.** 

Las integraciones nuevas que se realicen con base de datos deben de considerar los siguientes puntos:
* Patrones de microservicios: 
    * Base de datos por servicio:

     Se debe de mantener los datos persistentes de cada microservicio privados para ese servicio y accesibles solo a través de su API. 
      ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/general-guid/DBPerMS.PNG) 

```
1
2
```

```
 **En caso de que se necesite realizar un query complejo se recomienda utilizar el patrón "API Composition" a nivel de microservicios que no se encuentran bajo una arquitectura orientada a eventos.**
 

```
|  |  |

- Buenas prácticas de JPA: 
    * Definir clases JPA para almacenar los datos de la entidad.
    * Obtener solo los datos que se necesitan mediante paginación o columnas especificas.
    * Utilizar constantes para las consultas, parámetros y atributos. 

**Es importante tener en cuenta que para tener tiempo de respuesta bajos el DBA en conjunto con el responsable de la solución debe de optimizar la base de datos, por ejemplo: Manejo de indices** 

###### 15.2.1 Hikari Connection Pool

Al utilizar Spring Boot 2.x.x para la creación de aplicaciones se utiliza Hikari CP por defecto como gestor de pool de conexiones a las bases de datos. Las configuraciones que se utilizan son las siguientes: 

| Parametro | Valor por defecto | Descripción |
| --- | --- | --- |
| spring.datasource.hikari.minimumIdle | 10 | Número mínimo de conexiones inactivas que se puede mantener en el pool de conexiones. |
| spring.datasource.hikari.maximumPoolSize | 10 | Indica el tamaño máximo que vamos a tener en el pool de conexiones. |
| spring.datasource.hikari.connectionTimeout | 30000 | Indica el número máximo de milisegundos que el servicio puede esperar a obtener una conexión. |
| spring.datasource.hikari.idleTimeout | 600000 | Tiempo máximo que vamos a permitir que una conexión este inactiva en el grupo de conexiones. |
| spring.datasource.hikari.autoCommit | true | Establece confirmación automática de las conexiones que son devueltas al Pool de conexiones. |
| spring.datasource.hikari.maxLifetime | 1800000 | Tiempo en milisegundos de vida útil después que se cierra una conexión. No se debe de definir tiempos altos. |
| spring.datasource.hikari.keepaliveTime | 0 | Controla la frecuencia con la que se intentará mantener activa una conexión para evitar que la base de datos o la infraestructura de red agoten el tiempo de espera. Este valor debe ser menor que el valor maxLifetime y solo ocurrirá en una conexión inactiva. |

## 16. Monitorireo de salud de los microservicios

Con el motivo de facilitar el monitoreo de los microservicios se usa el patron Health Check utilizando la dependencia de Spring Boot Actuator. Si el microservicio fue construido con el TDP-CLI ya se encuentra incorporado en el pom.xml: 

```
1
2
3
4
```

```

    org.springframework.boot
    spring-boot-starter-actuator

```
|  |  |

Actuator define un modelo como plug and play y extensible sin depender de MVC para esto. Por lo tanto, se puede aprovechar tanto MVC y WebFlux como tecnología web subyacente. Además, en el futuro otras tecnologías se podrían agregar al actuator (como prometheus) implementando los adaptadores correctos. 

El uso del actuator viene definido según su valores por defecto y por lo tanto solo se exponen /actuator/info y /actuator/health. Para mayor información sobre la activación o restricción de algún endpoint o funcionalidad de Spring Boot Actuator por favor acudir a su [documentación](https://bit.ly/3diaTY3) 

## 17. Anexos

| Nombre | Ubicación |
| --- | --- |
[https://bit.ly/3diaTY3](https://bit.ly/3diaTY3) | Buenas prácticas Java |  |
[https://bit.ly/2SCmc5C](https://bit.ly/2SCmc5C) | Buenas prácticas Integración |  |

[Previous
              
              
                Generación de Token Artifactory](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/tools/generacion-de-credenciales-artifactory/) [Next
              
              
                Testing de GenesisException y Mock de Catálogo de Errores](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/genesis-exc-mock-catalog-error/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Testing de GenesisException y Mock de Catálogo de Errores
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Testing de GenesisException y Mock de Catálogo de Errores.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/genesis-exc-mock-catalog-error/

# Testing de GenesisException y Mock de Catálogo de Errores

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta al elaborar las pruebas unitarias de los controladores cuando se desea evaluar los escenarios de error que devuelven un GenesisException y su respectivo HTTP Status, así como también el mecanismo para hacer el mock al catálogo de errores. 

## 1. Control de versiones del documento

| Versión | Fecha | Descripción del cambio | Realizado por: |
| --- | --- | --- | --- |
| 1.0 | 02/06/2021 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |

## 2. Overview

Durante la construcción de los controladores de un microservicio con el framework Génesis puede la necesidad de crear pruebas unitarias en las que se tiene que retornar una valor HTTP Status específico o un contenido en el response de error definido previamente. Para lograrlo es importante tener en cuenta cómo el framework Génesis maneja los errores y el catálogo de errores, por lo tanto, para facilitar la adopción de framework y acelerar los desarrollos que tengan estos escenarios pruebas es que presentamos esta guía. 

## 3. Repositorios

Los fuentes involucrados en esta guía se pueden ubicar en los siguientes repositorios: 

- [Microservicio base con las pruebas del controlador](https://github.com/GenesisAD/ms-genesis-mavenbase/tree/feature/testing_genesisexception) 
- [Framework Génesis](https://github.com/GenesisAD/fr-genesis-framework) 

## 4. Framework Génesis

Antes de iniciar es importante describir algunas características del framework Génesis que necesitamos conocer para elaborar las pruebas. La primera de ellas es que, si durante los test queremos crear una instancia de GenesisException framework intenta obtener de los properties la información necesaria para completar los atributos de la excepción, para ello necesita tener una instancia válida del PropertyResolver, por lo tanto, va a ser necesario manejar un mock de esta clase. Ej. 

```
1
2
3
4
```

```
PropertyResolver resolver = Mockito.mock(PropertyResolver.class);
Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.userMessage"))
        .thenReturn(DEFAULT_DESCRIPTION);
PropertyUtils.setResolver(resolver);

```
|  |  |

Adicionalmente, es importante recordad que el framework Génesis siempre intenta llamar al API del catálogo de errores para completar la información definitiva que se va a agregar al response de error que no es más que un GenesisException. Como nuestro objetivo no es elaborar una prueba integral que abarque el uso del catálogo de errores sino una prueba unitaria, entonces procederemos a realizar un mock de la llamada al proceso que obtiene los datos del catálogo de errores. Este llamada se ubica en la clase ErrorControllerAdvice en el método privado getCatalog, el cual tiene el siguiente contenido al momento de elaborar esta guía (Génesis versión 1.4.1): 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
  private Mono<GenesisException> getCatalog(GenesisException genesisException) {
  return catalogClient.getCatalog(genesisException.getExceptionId() != null
      ?
      genesisException.getExceptionId()
      : ErrorCategory.UNEXPECTED.getExceptionId())
      .map(ge -> {
       GenesisExceptionBuilder builder = genesisException.mutate();
       if (ge != null) {
        builder.exceptionId(ge.getExceptionId());
        builder.userMessage(ge.getUserMessage());
        builder.exceptionText(ge.getExceptionText());
        builder.moreInfo(ge.getMoreInfo());
        builder.httpStatus(ge.getHttpStatus());
       }
       return builder.build();
      });
 }

```
|  |  |

Siendo la llamada al método `catalogClient.getCatalog`  el  proceso encargado de obtener la información del catálogo de errores y por lo tanto el método candidato para aplicarle un mock. 

Teniendo todo esto en cuenta, procedamos a elaborar nuestro test. 

## 5. Lanzar la Excepción

En nuestro caso lanzaremos el error desde la capa de servicio. 

```
1
2
3
4
5
6
7
8
9
```

```
@Service
public class MavenbaseServiceImpl implements MavenbaseService {
  @Override
  public MavenbaseResponse get() {
    throw GenesisException.builder()
        .exceptionId("SVR1006")
        .build();
  }
}

```
|  |  |

Y nuestro controlador sería: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
@RestController
@RequestMapping("/mavenbase/v1/greeting")
public class MavenbaseController {

  @Autowired
  private MavenbaseService mavenbaseService;

  @GetMapping
  public Mono<MavenbaseResponse> indexGet() {
    return Mono.justOrEmpty(this.mavenbaseService.get());
  }
}

```
|  |  |

*¡Importante!* Cuando se elaboran pruebas unitarias estas deben abarcar solo la capa que se desea probar, pero para efectos demostrativos usaremos un test integral. 

## 6. El Test

Ahora sí, procedamos a construir nuestro test. 

Para evitar repetirse a una mismo procedemos a crear unas constantes con la información que requeriremos en los test: 

```
1
2
3
4
5
6
7
```

```
  private static final String GENESIS = "genesis";
  private static final String UUID = "550e8400-e29b-41d4-a716-446655440000";
  private static final String DEFAULT_DESCRIPTION = "Sin descripcion configurada.";
  private static final String SVC1003 = "SVC1003";
  private static final String SVC1003_USERMESSAGE = "Invalid Requested Operation";
  private static final String SVC1003_EXCEPTIONTEXT = "Requested HTTP Method Operation does not exist";
  private static final String SVC1003_MOREINFO = "Requested Operation does not exist";

```
|  |  |

Creamos un MockBean para nuestra clase encargada de consultar el catálogo de errores: 

```
1
2
```

```
    @MockBean
    private CatalogSender catalogSender;

```
|  |  |

En nuestro método de inicialización de test creamos el mock del PropertyResolver e inicializamos nuestra clase PropertyUtils: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
```

```
    @BeforeAll
    public static void setUp() {
        PropertyResolver resolver = Mockito.mock(PropertyResolver.class);
        Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.userMessage"))
                .thenReturn(DEFAULT_DESCRIPTION);
        Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.exceptionText"))
                .thenReturn(DEFAULT_DESCRIPTION);
        Mockito.when(resolver.getProperty("application.genesis.error-code.unexpected.moreInfo"))
                .thenReturn(DEFAULT_DESCRIPTION);
        PropertyUtils.setResolver(resolver);

        mavenbaseResponseMap.put(SVC1003, GenesisException.builder()
                .exceptionId(SVC1003)
                .userMessage(SVC1003_USERMESSAGE)
                .exceptionText(SVC1003_EXCEPTIONTEXT)
                .moreInfo(SVC1003_MOREINFO)
                .httpStatus(HttpStatus.METHOD_NOT_ALLOWED.value())
                .addDetail(true)
                .setComponent("unknown")
                .push()
                .markAsResolved()
                .build());
    }

```
|  |  |

Es importante observar que el método markAsResolved() debe ser llamado después de agregar todos los detalles de la excepción. 

Ya con esto tenemos todo lo necesario para realizar el test: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
```

```
    @Test
    public void indexPostTest() {
        Mockito.when(catalogSender.getCatalog(SVC1003))
                .thenReturn(Mono.just(GenesisException.builder()
                        .exceptionId(SVC1003)
                        .userMessage(SVC1003_USERMESSAGE)
                        .exceptionText(SVC1003_EXCEPTIONTEXT)
                        .moreInfo(SVC1003_MOREINFO)
                        .httpStatus(HttpStatus.METHOD_NOT_ALLOWED.value())
                        .build()));
        this.webClient.post()
            .uri("/mavenbase/v1/greeting")
            .accept(MediaType.APPLICATION_JSON)
            .header(HttpHeadersKey.UNICA_SERVICE_ID,UUID)
            .header(HttpHeadersKey.UNICA_APPLICATION,GENESIS)
            .header(HttpHeadersKey.UNICA_PID,UUID)
            .header(HttpHeadersKey.UNICA_USER,GENESIS)
            .body(BodyInserters.fromValue(mavenbaseRequestMap.get(POST)))
            .exchange()
            .expectStatus().isEqualTo(HttpStatus.METHOD_NOT_ALLOWED)
            .expectBody(GenesisException.class)
            .isEqualTo(mavenbaseResponseMap.get(SVC1003));
        Mockito.verify(catalogSender, Mockito.times(1)).getCatalog(SVC1003);
    }

```
|  |  |

Lo primero que observamos en este test es que se crea el mock del método `catalogSender.getCatalog(SVC1003)` con el valor esperado y se retorna una instancia de GenesisException con los valores que deben estar configurados según se han definido en los lineamientos de integración (Ver. [Tabla de errores](https://ad-tdp.azurewebsites.net/lineamientos/integracion/lineamiento##8-3-3-tabla-de-errores)). 

En la sentencia de evaluación `.expectStatus().isEqualTo(HttpStatus.METHOD_NOT_ALLOWED)` ya podemos encontrar el valor HTTP Status esperado y no solo los valores por defecto: 400 (para errores de clientes) y 500 (para errores de servidor).  En aquellos casos que en los test solo se desee verificar el HTTP Status es posible evitar el proceso de crear el mock para el PropertyResolver. 

A continuación, si nuestro objetivo es evaluar todos los atributos devueltos en el GenesisException usaremos el método de evaluación `.isEqualTo(mavenbaseResponseMap.get(SVC1003))`, donde `mavenbaseResponseMap.get(SVC1003)` retorna una instancia GenesisException con los valores esperados a comparar. 

Finalmente, como revisión final se verifica que la llamada al método que realiza el proceso del catálogo de errores se ejecuta solo una vez (`Mockito.verify(catalogSender, Mockito.times(1)).getCatalog(SVC1003)`). 

## 7. Consideraciones finales

Aunque el proceso descrito corresponde a una prueba integral de un controlador reactivo con una petición GET, los mecanismos aquí expuestos pueden ser aplicados a otros tipos de peticiones como POST o PUT. También a controladores no reactivos, a pruebas unitarias de cualquier capa como servicio, controladora u otra. Incluso, puede limitar el test ya sea solo a evaluar el HTTP Status o solo GenesisException.

---

# SECCION: Lineamiento > Lineamientos Anteriores > Manejo de Push Messaging para soluciones Realtime
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Manejo de Push Messaging para soluciones Realtime.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/push-messaging-realtime-sol/

# Manejo de Push Messaging para soluciones Realtime

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta en el diseño de solucione con envío de mensajes en tiempo real desde la capa de integración utilizando Azure SignalR Service. 

## 1. Control de versiones del documento

| Versión | Fecha | Descripción del cambio | Realizado por: |
| --- | --- | --- | --- |
| 1.0 | 04/08/2021 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |

## 2. Inserción de datos desde el servidor al cliente en tiempo real

### 2.1 Escenarios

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

## 3 Azure SignalR Service

Es un servicio de Azure que permite la incorporación de comunicación en tiempo real para aplicaciones de internet escalables, en particular aplicaciones web. SignalR Service es un servicio totalmente administrado que facilita la incorporación de la funcionalidad de comunicación en tiempo real en sus aplicaciones. 

![managed-signalr-service](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/push-messaging-realtime-sol/managed-signalr-service.png) 

### 3.1 Técnicas de transporte

- WebSockets. 
- Server-Sent Events (SSE). 
- Long Polling. 

### 3.2 Compatibilidad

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

### 3.3 Patrones de mensajes

- A una conexión particular. 
- A todas o un subconjunto de conexiones de un usuario específico. 
- A todas o un subconjunto de conexiones de un grupo. 

### 3.4 Azure SignalR Service con Azure Functions

La lógica de la aplicación web puede aprovechar la informática sin servidor. Por ejemplo, quizás el código solo se hospede y ejecuta a petición con triggers de Azure Functions. Este escenario puede ser engañoso, porque el código solo se ejecuta a petición y no mantiene conexiones prolongadas con los clientes. Azure SignalR Service puede encargarse de esta situación, ya que el servicio ya administra las conexiones por usted. 

Dado que Azure SignalR Service y Azure Functions son servicios altamente escalables y totalmente administrados que le permiten concentrarse en crear aplicaciones en lugar de tener que administrar la infraestructura, es normal usar los dos servicios para proporcionar comunicaciones en tiempo real en un entorno sin servidores. 

Estos son algunos escenarios comunes de la mensajería sin servidor en tiempo real que puede implementar con Azure Functions y el servicio SignalR incluyen: 

- Visualizar la telemetría del dispositivo IoT en un panel o mapa en tiempo real. 
- Actualizar datos en una aplicación cuando se actualicen documentos en Cosmos DB. 
- Enviar notificaciones en aplicación cuando se creen nuevos pedidos en Salesforce. 

#### 3.4.5 Enlaces de SignalR Service para Azure Functions

Los enlaces de SignalR Service para Azure Functions permiten que una aplicación de Azure Functions publique mensajes en los clientes conectados a SignalR Service. Los clientes pueden conectarse al servicio mediante un SDK de cliente de SignalR que esté disponible en .NET, JavaScript y Java (se plantea la disponibilidad de más lenguajes en el futuro). 

El siguiente diagrama muestra una arquitectura típica que usa Azure SignalR Service con Azure Functions. 

![serverless-arch](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/push-messaging-realtime-sol/serverless-arch.png) 

- negotiate: función que devolverá la respuesta negociada y redirigirá a todos los clientes a Azure SignalR Service. 
- broadcast: función que llamará al REST API del Azure SignalR Service. Entonces SignalR Service difundirá los mensajes a todos los clientes conectados. 

En esta arquitectura los clientes mantienen una conexión persistente con Azure SignalR Service y como no existe un servidor de aplicaciones que administre el tráfico, todos los clientes están en modo LISTEN y solo podrán recibir mensajes. SignalR Service desconectará a cualquier cliente que le envíe un mensaje porque es una operación inválida. 

### 3.5 Escenario de ejemplo

Un ejemplo de cómo utilizar los enlaces de SignalR Service, es usar Azure Functions para integrarlo con Azure Cosmos DB y SignalR Service y así enviar mensajes en tiempo real cuando aparezcan nuevos eventos en una fuente de cambios de Cosmos DB. 

![signalr-cosmosdb-functions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/push-messaging-realtime-sol/signalr-cosmosdb-functions.png) 

1. Se realiza un cambio en una colección de Cosmos DB. 
2. El evento de cambio se propaga a la fuente de cambios de Cosmos DB. 
3. El evento de cambios desencadena una instancia de Azure Functions mediante el desencadenador de Cosmos DB. 
4. El enlace de salida de SignalR Service publica un mensaje en SignalR Service. 
5. SignalR Service publica el mensaje para todos los clientes conectados. 

### 3.6 Autenticación y usuarios

SignalR Service le permite difundir mensajes a todos los clientes o a un solo subconjunto de clientes, como los que pertenecen a un único usuario. Los enlaces de SignalR Service de Azure Functions se pueden combinar con la autenticación de App Service, y así poder autenticar a los usuarios que tengan proveedores como Azure Active Directory, Facebook y Twitter. Entonces podrá enviar mensajes directamente a estos usuarios autenticados. 

API 

Azure SignalR Service solo admite el uso de API REST para administrar clientes conectados mediante [ASP.NET](http://asp.net/) Core SignalR. 

#### 3.6.1 Usando API REST

*Autenticación vía Azure SignalR Service AccessKey* 

En cada solicitud HTTP, se requiere una cabecera de autorización con un JSON Web Token (JWT) para autenticar con Azure SignalR Service. 

*Autenticación vía Azure Active Directory Token (AAD Token)* 

Como en el caso anterior, un JSON Web Token (JWT) también es requerido pero en este escenario el Token JWT es generado por Azure Active Directory. 

*Implementar el endpoint Negotiate* 

Implementar la función negotiate que devuelve una respuesta de negociación de redireccionamiento de modo que el cliente pueda conectarse al servicio. 

API REST relacionada al usuario 

Para llamar a la API REST relacionada con el usuario, cada uno de los clientes se deben identificar en Azure SignalR Service. De lo contrario, el servicio de SignalR no podrá encontrar las conexiones de destino para un usuario con una identificación determinada. 

Esto se puede lograr al incluir una notificación nameid en el token JWT de cada cliente cuando se conectan al Azure SignalR Service. Entonces SignalR Service usará el valor de la notificación nameid como la identificación de usuario de cada conexión de cliente. 

## 4. Azure SignalR Service vs Firebase

A continuación una tabla comparativa entre ambas tecnologías, es importante tener en cuenta que estas herramientas mantienen una evolución continua por lo que se requiere mantener la información actualizada. 

|  | Azure SignaR Service | Firebase |
| --- | --- | --- |
**** | Características para tiempo real |  |  |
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
[Tamaño del mensaje](https://docs.microsoft.com/es-es/azure/azure-signalr/signalr-concept-messages-and-connections#message-size) [Límites estándar](https://firebase.google.com/docs/firestore/quotas#limits) | Límites conocidos y restricciones |  |  |
**** | Plataformas y lenguajes de desarrollo y protocolos |  |  |
| Plataformas de desarrollo y sistemas operativos | AndroidJava / JVMMono.NET.NET Core | AndroidJava / JVMiOSmacOSwatchOS.NET.NET Core |
[librerías](https://firebase.google.com/docs/libraries) | Lenguajes de Programación | JavaScriptTypeScriptJavaPythonFlutter | JavaScriptNode.jsTypeScriptJavaObjective-CSwiftGoPython |
| Open Protocols | WebSocketHTTP/RESTSSE | TTP/RESTWebhooks |
**** | Alcance global y confiabilidad del servicio |  |  |
| Red de mensajería perimetral con enrutamiento basado en latencia | Sí | LimitadoOptimizado para borde, las selección del centro de datos solo está disponible para el componente Cloud Firestore. |
| Replicación de datos en múltiples regiones | Sí | Sí |
| SLA de disponiblidad | 99,9% | 99,95% |
**** | Seguridad |  |  |
| Autenticación con API Key | Sí | Sí |
| Autenticación basada en Token | * Token efímero: Sí* JWT: Sí | * Token efímero: Sí* JWT: Sí |
| Reglas configurables y permisos | Sí | Sí |
| Encriptación de mensajes | * Encriptado en rest: Sí* Encriptado en tránsito: Sí* Encriptación de la carga del mensaje: No | * Encriptado en rest: Sí* Encriptado en tránsito: Sí* Encriptación de la carga del mensaje: No |
**** | Precios y soporte |  |  |
[pricing](https://azure.microsoft.com/en-us/pricing/details/signalr-service/) [pricing](https://firebase.google.com/pricing) | Paquete gratuito | Conexiones concurrentes por unidad: 20Mensajes por día: 20.000Máximo de unidades: 1 | Datos almacenados: 1 GiB en totalSalida de red: 10 GiB por mesOperaciones de escritura de documentos: 20,000/díaOperaciones de lectura de documentos: 50,000/díaOperaciones de eliminación de documentos: 20,000/día |
[Google Cloud pricing](https://cloud.google.com/firestore/pricing) | Modelo de pago | Conexiones concurrentes por unidad: 1.000Mensajes por día: ilimitado (gratis el primer millón de mensajes)Máximo de unidades: 100Precio por unidad por día: 1,61$Precio por mensajes: 1$ por millón de mensajes. | Incluye el uso del plan gratuitoDatos almacenados: 0,18$ por GiBSalida de red: Operaciones de escritura de documentos: 0,18$ por cada 100.000Operaciones de lectura de documentos: 0,06$ por cada 100.000Operaciones de eliminación de documentos: 0,02$ por cada 100.000 |
| Comunidad | Dispone de varios canales como StackOverflow, Gitter, Microsoft & ASP .NET foros o GitHub. Aunque la comunidad no parece ser muy grande. | Dispone de varios canales como StackOverflow, Slack, Firebase foros, Google Groups o YouTube. Con una comunidad muy activa con ejemplos, laboratorios, meetups y podcasts. |
[Support plans](https://azure.microsoft.com/en-us/support/plans/) [Calculadora - soporte premium](https://cloud.google.com/products/calculator#tab=premium-support)[Support plans](https://cloud.google.com/support) | Soporte | Según el plan de soporte elegido para Azure:Basic - Incluido para todos los clientes de Azure.Developer - 29$ mensualesStandard - 100$ mensualesProfessional Direct - 1.000$ mensuales | Según el plan de soporte elegido para Google Cloud:Basica - Incluido con todas las suscripciones de Google Cloud.Desarrollo - 100$ mensuales  por usuarioProducción - 250$ mensuales por usuarioPremium - |

## Enlaces

- [¿Qué es Azure SignalR Service? | Microsoft Docs](https://docs.microsoft.com/es-es/azure/azure-signalr/signalr-overview) 
- [REST API in Azure SignalR Service](https://github.com/Azure/azure-signalr/blob/dev/docs/rest-api.md) 
- [ably - Azure SignalR Service vs Firebase](https://ably.com/compare/azure-signalr-service-vs-firebase) 
- [Mensajes y conexiones de Azure SignalR Service](https://docs.microsoft.com/es-es/azure/azure-signalr/signalr-concept-messages-and-connections#message-size) 
- [Firebase - Uso y límites](https://firebase.google.com/docs/firestore/quotas)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Lineamientos para Arquitectura Serverless
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Lineamientos para Arquitectura Serverless.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/guide-serverless-arq/

# Lineamientos para Arquitectura Serverless

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de una Arquitectura Serveless orientada a los diferentes canales de Telefónica basados en Arquitectura de Digital. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/06/2021 | Versión inicial | Arnoldo Gásperi |

| 1.1 | 23/08/2021 | Se agrega los lineamientos para .Net Core.La versión de Java es 11.Se implementa el uso del tdp-cli para generar los functions con Java 11. | Arnoldo Gásperi |
| 1.2 | 06/09/2021 | Se retira la sección de Seguridad que ahora es tratado en documento separado | Arnoldo Gásperi |

## 2. Propósito

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de una Arquitectura Serveless orientada a los diferentes canales de Telefónica basados en Arquitectura de Digital. 

## 3. Arquitectura Serverless

La Arquitectura Serverless consiste en el diseño de aplicaciones que incorporan servicios de terceros como "Backend as a Sevice" (BaaS), y/o que incluya código personalizado que se ejecuta de forma administrada en contenedores efímeros en una plataforma "Function as a Service" (FaaS). 

Con una arquitectura Serverless con Arquitectura Digital las soluciones van a tener un diseño similar al siguiente diagrama: 

![Serverless Architecture](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/guide-serverless-arq/ArquitecturaServerless.PNG) 

En esta vista simplificada podremos identificar diferentes características de esta arquitectura: 

- Azure Functions con diferentes tipos de disparadores (HTTP, Time, BD, etc.) implementados con Java. 
- Publicación de funciones que responde a peticiones HTTP a través del API Manager de Azure. 
- Un Azure Function puede realizar peticiones HTTP a otra API y en el caso que sea un API en TdP construida con AD esta solicitud será a través del API Management. 
- Para la configuración de valores sensibles se deberá utilizar secretos almacenados en Azure Key Vault, y para este acceso se requiere tener disponible un Azure AD Managed Identities. 
- En el caso que se desee devolver una respuesta asíncrona o de tiempo real se puede usar un Azure Function que envíe el mensaje a través de un servicio como Azure SignalR. 

### 3.1. Consideraciones de diseño

Una de las principales características en la arquitectura con Serverless es que no existe un elemento centralizador o arbitro por lo que se debe dar preferencias a las coreografías en vez de las orquestaciones. Adicionalmente, las aplicaciones deberán orientarse al manejo de mensajes en procesos asíncronos. 

El diseño busca ofrecer las Funciones como Servicio, es decir: 

- Las ejecuciones en backend no requieren administración del sistema del servidor. 
- No se requiere la codificación con un framework o librería en específico. 
- El despliegue consiste en subir el código al proveedor del servicio FaaS. Con Azure Functions ya no se permite la edición de las aplicaciones por lo que la edición y generación del artefacto se desarrolla localmente y luego se despliega en Azure Functions. 
- El escalamiento horizontal deberá ser automático, elástico y administrado por el proveedor. 
- Las funciones en FaaS son típicamente disparadas por eventos definidos por el proveedor. En Azure Functions estos eventos son gestionados a través de disparadores (triggers) o uniones (bindings). 

## 4.  Azure Functions

Para las implementaciones Serverless en Arquitectura Digital se va a utilizar el proveedor conocido como Microsoft Azure Function, para los que se establecen las siguiente recomendaciones y lineamientos. 

![Azure functions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/azure_functions.jpg) 

### 4.1. Lenguajes de Programación

Inicialmente los Azure Function serán construido con Java o C# según las recomendaciones indicadas por el proveedor: 

- Java 11. 
- JDK 11 (En azure el JDK a utilizar para los Functions es OpenJDK) . 
- Apache Maven versión 3.8.0 o superior. 
- SDK de .NET Core 3.1 

### 4.2. Requerimientos

Como Azure Function no permite la edición de las aplicaciones desde el portal sus desarrollos se deben construir y probar localmente antes del respectivo despliegue en Azure, por lo tanto se necesitará disponer de algunos componentes de software que listamos a continuación 

- Azure CLI versión 2.4 o superior ([https://docs.microsoft.com/en-us/cli/azure/installineamientos-azure-cli?view=azure-cli-latest](https://docs.microsoft.com/en-us/cli/azure/installineamientos-azure-cli?view=azure-cli-latest)) 
- .NET Core 3.1 o superior 
- Node.JS 12 LTS con NPM, para la instalación de Azure Functions Core Tools: 

```
1
```

```
npm install -g azure-functions-core-tools@3 --unsafe-perm true

```
|  |  |

- Azure Function Core Tools ([https://docs.microsoft.com/en-us/azure/azure-functions/functions-run-local?tabs=windows%2Ccsharp%2Cbash#v2](https://docs.microsoft.com/en-us/azure/azure-functions/functions-run-local?tabs=windows%2Ccsharp%2Cbash#v2)) 

### 4.3. Arquetipo

#### 4.3.1. Estándares de configuración para el arquetipo

La creación de los proyectos para Azure Functions requieren de algunos valores de configuración que son necesarios estandarizar. Entre esos campos y valores tenemos: 

- GroupId: com.tdp.afn 
- ArtifacId: Nombre que inicia con una letra seguido de caracteres alfanuméricos o los caracteres `'_', '-' o '.'. Es decir, ajustado a la expresión regular [A-Za-z0-9_\-\.]+` 
- Version: 0.0.1-SNAPSHOT 
- package: com.tdp.afn 
- Sistema operativo: Linux 

#### 4.3.2. Creación del arquetipo

Para la creación del arquetipo para Java o C# están diferenciadas y a continuación se describe el proceso para ambos casos: 

##### 4.3.2.1. .NET Core con C

Compruebe los requisitos previos, que dependen de si usa la CLI de Azure o Azure PowerShell para crear recursos de Azure. Por los momentos con C# .Net Core no se tiene activos de parte de arquitectura digital para la generación de Azure Functions. 

###### 4.3.2.1.1. CLI de Azure

- En una ventana de terminal o de comandos, ejecute func --version para comprobar que la versión de Azure Functions Core Tools es la 3.x. 

- Ejecute az --version para comprobar que la versión de la CLI de Azure es la 2.4 o posterior. 

- Ejecute az login para iniciar sesión en Azure y comprobar una suscripción activa. 

- Ejecute dotnet --list-sdks para comprobar que SDK de .NET Core versión 3.1.x está instalado 

###### 4.3.2.1.2. Azure PowerShell

- En una ventana de terminal o de comandos, ejecute func --version para comprobar que la versión de Azure Functions Core Tools es la 3.x. 

- Ejecute (Get-Module -ListAvailable Az).Version y compruebe que es la versión 5.0 o posterior. 

- Ejecute Connect-AzAccount para iniciar sesión en Azure y comprobar una suscripción activa. 

- Ejecute dotnet --list-sdks para comprobar que SDK de .NET Core versión 3.1.x está instalado 

###### 4.3.2.1.3. Creación de un proyecto de función local

En esta sección, se crea un proyecto de función que contiene una sola función. 

Ejecute el comando func init para crear un proyecto de funciones en una carpeta con el nombre que defina. Ej.: 

```
1
```

```
func init LocalFunctionProj --dotnet

```
|  |  |

Vaya a la carpeta del proyecto. Ej.: 

```
1
```

```
cd LocalFunctionProj

```
|  |  |

Agregue una función al proyecto mediante el comando siguiente, donde el argumento --name es el nombre único de la función (HttpExample). 

```
1
```

```
func new --name HttpExample

```
|  |  |

Procedemos a seleccionar el tipo de trigger a desarrollar (Ej: HttpTrigger): 

![HttpTrigger](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/HttpTrigger.png) 

En el ejemplo con func new se ha creado un archivo de código HttpExample.cs. 

##### 4.3.2.2. Java 11

En Arquitectura digital ya se disponen de activos para la generación de Azure Functions con Java 11. 

##### 4.3.2.2.1. TDP-CLI

Para la generación del arquetipo base contamos con el TDP-CLI en sus versión 1.1.37 o superior. 

Primero verificamos que tenemos la versión más reciente del TDP-CLI: 

```
1
```

```
npm install -g @tdp/tdp-cli@latest

```
|  |  |

Ejecutamos el comando tdp pasando como parámetro la palabra function: 

```
1
```

```
tdp function

```
|  |  |

Seleccionamos la organización a la que pertenece nuestro proyecto: 

![tdp-cli-organizacion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/tdp-cli-organizacion.png) 

Escribimos el nombre de la organización o proyecto marco en la cual va estará desplegado el Azure Function: 

![tdp-cli-proyecto](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/tdp-cli-proyecto.png) 

Finalmente colocamos el nombre que le queremos dar a nuestra función: 

![tdp-cli-nombre](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/tdp-cli-nombre.png) 

###### 4.3.2.2.2. Otros Triggers

El proyecto inicialmente tiene una función del tipo Http Trigger y para agregar una nueva función se puede usar el siguiente comando: 

```
1
```

```
mvn azure-functions:add -Dfunctions.package=com.tdp.afn -Dfunctions.name=NewFunction

```
|  |  |

Durante la ejecución del comando se mostrarán las diferentes opciones de plantilla a elegir: 

![Triggers](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/triggers.png) 

Posteriormente y según el tipo de trigger seleccionado se realizará preguntas que deberán ser respondidas según las necesidad de configuración que requiera la plantilla. 

### 4.4. Visual Studio Code

El editor recomendado para el manejo de Azure Functions es Visual Studio Code. Pero para eso es importante instalar las extensiones necesarias para trabajar apropiadamente con él. Estas son:
- Primeramente se debe tener instalada la extensión para Azure Functions ([https://go.microsoft.com/fwlink/?linkid=2016800](https://go.microsoft.com/fwlink/?linkid=2016800)) 
- Una vez instalada la extensión, haga clic en el logotipo de Azure, en la barra de actividades. En Azure: Functions, haga clic en Iniciar sesión en Azure... y siga las instrucciones que aparecerán en pantalla. 
- Si queremos crear un C# .NET Core y usando la extensión se puede proceder a la creación del proyecto y a la primera función usando la plantilla correspondiente. 

### 4.5. Azure Function Maven Plugin Configuration

Para poder utilizar las herramientas de despliegues en Java, entre otras funcionalidades, se utiliza un plugin (azure-functions-maven-plugin) que debe estar correctamente configurado en el pom.xml, que deberán ajustarse al ambiente de despliegue al que se destinará el Function. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
 
    com.microsoft.azure 
    azure-functions-maven-plugin 
    ... 
     
    ... 
        java-functions-group 
        java-functions-app-service-plan 
        westus 
        ... 
         
        ... 
            windows 
        ... 
         
     
    ... 

```
|  |  |

### 4.6. Gestión de fuentes y versionamiento

Todos los proyectos Azure Functions deberán cumplir con los lineamientos ya establecidos por DevOps para la gestión de las versiones, repositorios, ramas y los archivos fuentes. 

Para identificar los repositorios con proyectos Azure Functions se requiere cumplir con la siguiente estructura en el nombre del repositorio: 

- afn-{mesa}-{nombre_funcion} 

  - afn -> Abreviatura de Azure Function 
  - {mesa} -> Nombre de la mesa, Ej. fesimple, wappe, stark 
  - {nombre_funcion} -> Un nombre de función que cumpla la siguente expresión regular: (^[a-z][a-z]+)$ 

### 4.7. Recursos auxiliares de Azure para la función

Antes de poder implementar el código de la función en Azure, debe se debe disponer de los recursos siguientes: 

- Un grupo de recursos, que es un contenedor lógico de recursos relacionados. 
- Una cuenta de almacenamiento, que se usa para mantener el estado y otra información sobre sus funciones. 

Estos recurso ya poseen activos de parte de Arquitectura Digital para su respectiva implementación bajo el proceso que se haya definido para ello. 

### 4.8 Implementación del proyecto de función en Azure

#### 4.8.1 Implementación con .NET Core

Crearemos una aplicación de funciones, que proporciona el entorno para ejecutar el código de función. Una aplicación de funciones se asigna al proyecto de funciones y le permite agrupar funciones como una unidad lógica para facilitar la administración, la implementación y el uso compartido de recursos. 

CLI de Azure 

```
1
```

```
az functionapp create --resource-group AzureFunctionsQuickstart-rg --consumption-plan-location westeurope --runtime dotnet --functions-version 3 --name  --storage-account 

```
|  |  |

Azure PowerShell 

```
1
```

```
New-AzFunctionApp -Name <APP_NAME> -ResourceGroupName AzureFunctionsQuickstart-rg -StorageAccount <STORAGE_NAME> -Runtime dotnet -FunctionsVersion 3 -Location 'West Europe'

```
|  |  |

En el ejemplo anterior, reemplace `` por el nombre del storage definido y reemplace `` por un nombre único global que le resulte adecuado. `` también es el dominio DNS predeterminado de la aplicación de función. 

Después de haber creado correctamente su aplicación de funciones en Azure, estará listo para implementar el proyecto de funciones local mediante el comando func azure functionapp publish. 

En el ejemplo siguiente, reemplace  por el nombre de su aplicación. 

```
1
```

```
func azure functionapp publish 

```
|  |  |

El comando de publicación muestra un resultado similar a lo que se muestra a continuación (se ha truncado para que resulte más simple): 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
```

```
...

Getting site publishing info...
Creating archive for current directory...
Performing remote build for functions project.

...

Deployment successful.
Remote build succeeded!
Syncing triggers...
Functions in msdocs-azurefunctions-qs:
    HttpExample - [httpTrigger]
        Invoke url: https://msdocs-azurefunctions-qs.azurewebsites.net/api/httpexample

```
|  |  |

#### 4.8.2 Implementación con Java

Para la correcta ejecución de los despliegues se debe cumplir las siguientes condiciones. 

- Los valores de configuración del plugin de Azure Functions en el pom.xml deben estar ajustados al ambiente en donde se espera realizar el despliegue. Estos parámetros son: 

  - resourceGroup 
  - appServicePlanName 
  - region 

- Se debe compilar el proyecto. 

```
1
```

```
mvn clean package

```
|  |  |

- El ejecutante del despliegue debe tener acceso a la subscripción de Azure para el ambiente requerido y previamente deberá haber iniciado sesión con el Azure CLI.

```
1
```

```
az login

```
|  |  |

- Una vez conectado con el Azure CLI se procede a ejecutar el despliegue con el siguiente comando. 

```
1
```

```
mvn azure-functions:deploy 

```
|  |  |

Es poco práctico desplegar manualmente un Azure Function desde comando o Visual Studio Code, debería automatizarse usando GitHub Actions o Azure Pipelines. En el futuro el equipo de arquitectura establecerá un proceso para facilitar este tipo de despliegue. 

![Build Pipeline](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/Build_Pipeline.png) 

En el diagrama podemos encontrar los paso generales a tener en cuenta para lograr nuestro despliegue con despliegue continuo. 

## 5. Patrones e implementaciones

### 5.1. Patrón Saga

Saga es un patrón adecuado para la gestión de transacciones distribuidas, comúnmente aplicado a servicios financieros o transaccionales. Este patrón permite operaciones en ambientes con aplicaciones y bases de datos distribuidas el cual requiere una nueva arquitectura y diseño de implementación que asegure la consistencia de las transacciones. 

El acercamiento tradicional a las transacciones con las propiedades ACID (*atomicity, consistency, isolation, y durability*) no se ajustan a este escenario. Es por ello que las operaciones y los datos se extienden en bases de datos aisladas. Guiándonos por un patrón saga para la coordinación del flujo a través de una secuencia guiada por mensajes de transacciones local se podrá asegurar la consistencia de los datos. 

![Saga Pattern with Serverless](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/guide-serverless-arq/orchestration-based-saga-serverless-arch.PNG) 

Existe una extensión de Azure Functions llamada Durable Functions el cual facilita un flujo de orquestamiento de funciones, pero que en la actualidad no soporta a Java como lenguaje. Por lo tanto, este escenario de orquestamiento con Durable Functions permanece fuera de los lineamientos de AD hasta la incorporación de Java o se manejen despliegues en AD con alguno de los lenguajes soportados. 

### 5.2. Dependency Injection

En el caso de Azure Functions ya existe soporte para el patrón de diseño de software Inyección de Dependencia. Este patrón es usado para crear código de módulos poco acoplados. 

![Dependency Injection Pattern](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/guide-serverless-arq/Dependency_Injection.png) 

Por ahora, con Java se puede usar Spring Cloud Function solo para solicitudes HTTP (no los bindings). Un ejemplo lo podemos encontrar en el siguiente enlace: 

[Hello Spring Function Azure](https://docs.microsoft.com/en-us/samples/azure-samples/hello-spring-function-azure/hello-spring-function-azure/) 

## 6. Practicas recomendadas con Azure Functions

Azure Functions posee una gran cantidad de ventajas pero que solo usándolo sabiamente se puede sacar provecho de estas ventajas. 

- Priorice siempre el uso de Bindings / Triggers sobre las peticiones HTTP. Una de las mejores características de Azure Functions es que es rica y extensa en Bindings y Triggers disponibles para su uso. 
- Mantenga la implementación de las funciones lo más pequeña posible. Así que básicamente dejaremos que una función haga solo un proceso. Si las responsabilidades de las funciones no están claramente definidas, incluso el despliegue será difícil. 
- Diseñe la función para ser re-ejecutable. Al implementar una función como una característica única, es más fácil lidiar con los reintentos porque hay menos en qué pensar. También facilita asegurar la idempotencia. Una de las implementaciones a evitar es el caso en el que una sola función escribe en varios dispositivos de almacenamiento. En tal caso, use Event Grid para Blobs para detectar escrituras guiadas por eventos en Blobs y realizar escrituras posteriores. 
- Escriba código para soportar Graceful shutdown. Para aplicaciones serverless como Azure Functions, Grateful shutdown es un proceso importante para mantener la integridad de la aplicación. 
- Separar el proyecto de Function App por feature. Para ser preciso, es correcto dividir los proyectos de Function App por las unidades de escalamiento y despliegue. Algunas veces se pueden implementar un gran número de funciones en un solo Function App, pero si la razón para agruparlos en una Function App es costosa, es mejor reconsiderarla. Es importante tener en cuenta que el escalamiento del App Service / Azure Functions solo puede ser ejecutado por App Service Plan. 
- Configura un pipeline de CI/CD desde el principio. 
[Previous
              
              
                Manejo de Push Messaging para soluciones Realtime](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/push-messaging-realtime-sol/) [Next
              
              
                Seguridad en Arquitectura Serverless](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/sec-serverless-arq/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Seguridad en Arquitectura Serverless
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Seguridad en Arquitectura Serverless.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/sec-serverless-arq/

# Seguridad en Arquitectura Serverless

En este documento se presenta los aspectos generales de seguridad a tener en cuenta en una arquitectura que implemente soluciones Serverless, y adicionalmente se presentan las herramientas que podemos usar para  Azure Functions no es menos. Y aunque muchos de estos elementos son implementados por otros equipos como (Infraestructura, plataforma, DevOps, Seguridad IT), es importante estar informado de las prácticas recomendadas por la industria o el proveedor. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 06/09/2021 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |

## 2. Propósito

En este documento se presenta los aspectos generales de seguridad a tener en cuenta en una arquitectura que implemente soluciones Serverless, y adicionalmente se presentan las herramientas que podemos usar para  Azure Functions no es menos. Y aunque muchos de estos elementos son implementados por otros equipos como (Infraestructura, plataforma, DevOps, Seguridad IT), es importante estar informado de las prácticas recomendadas por la industria o el proveedor. 

## 3. Riesgos

En esta arquitectura, no hay espacio para firewalls, herramientas IDS / IPS o cualquier tipo de agentes de instrumentación o métodos de protección basados en servidor. En lugar de centrarse en la inspección de la red y las listas de control de acceso, el modelo Serverless cambia el enfoque de la seguridad a los permisos, la protección del comportamiento y la fortaleza del código. 

Al desarrollar aplicaciones utilizando arquitecturas Serverless, los usuarios se liberan de la abrumadora tarea de aplicar continuamente parches de seguridad para el sistema operativo subyacente y los servidores de aplicaciones. En cambio, estas tareas ahora son responsabilidad del proveedor de arquitectura Serverless. En arquitecturas sin servidor, el proveedor Serverless es responsable de proteger el centro de datos, la red, los servidores, los sistemas operativos y sus configuraciones. Sin embargo, la lógica de la aplicación, el código, los datos y las configuraciones de la capa de aplicación aún deben ser sólidas y resistentes a los ataques. Éstos son responsabilidad de los propietarios de la aplicación. 

Si bien la comodidad y la elegancia de las arquitecturas sin servidor son atractivas, no están exentas de inconvenientes. De hecho, las arquitecturas sin servidor introducen un nuevo conjunto de problemas que deben tenerse en cuenta al proteger dichas aplicaciones, incluido el aumento de la superficie de ataque, la complejidad de la superficie de ataque, las pruebas de seguridad inadecuadas y las protecciones de seguridad tradicionales, como los firewalls. 

Las aplicaciones sin servidor también corren el riesgo de sufrir las diez principales vulnerabilidades de las aplicaciones de OWASP porque las funciones sin servidor, como Azure Functions, aún ejecutan código. Si el código está escrito de una manera que no sigue las mejores prácticas de seguridad, o si la función usa permisos excesivos, pueden ser vulnerables a una amplia gama de ataques de seguridad. 

Para ayudar a tener éxito en la construcción de aplicaciones robustas, seguras y confiables, el Capítulo de Israel de Cloud Security Alliance ha redactado los "12 riesgos más críticos para las aplicaciones sin servidor 2019". Este documento enumera los principales riesgos actuales y específicos de las arquitecturas sin servidor. 

Organizado en orden de factor de riesgo, siendo SAS-1 el más crítico, la lista se desglosa de la siguiente manera : 

- SAS-1: Inyección de datos por eventos en funciones. 
- SAS-2: Autenticación rota. 
- SAS-3: Configuración insegura en el despliegue de Serverless. 
- SAS-4: Sobreprivilegios en los permisos y roles de funciones. 
- SAS-5: Inadecuado monitoreo y registro de la función. 
- SAS-6: Dependencias de terceros inseguras. 
- SAS-7: Almacenamiento de secretos de aplicaciones inseguras. 
- SAS-8: Denegación de servicio y agotamiento de recursos financieros. 
- SAS-9: Manipulación de la lógica empresarial sin servidor. 
- SAS-10: Inapropiado manejo de excepciones y exceso de mensajes de error. 
- SAS-11: Funciones obsoletas, recursos en la nube y activadores de eventos. 
- SAS-12: Persistencia de datos de ejecución cruzada. 

En este documento describiremos algunos de estos riesgos. 

### 3.1 Inyección de datos por eventos

En un nivel alto, las fallas de inyección ocurren cuando una entrada que no es de confianza se pasa directamente a un intérprete antes de ser ejecutada o evaluada. Sin embargo, en el contexto de la arquitectura Serverless, las inyecciones de datos de eventos de funciones no se limitan estrictamente a la entrada directa del usuario (como la entrada de una llamada a la API web). La mayoría de las arquitecturas sin servidor proporcionan una multitud de fuentes de eventos que pueden desencadenar la ejecución de una función sin servidor. 

Algunos ejemplos de fuentes de eventos incluyen: 

- Eventos Cloud storage (e.g., AWS S3®, Azure Blob Storage, Google Cloud Storage) 
- Eventos de base de datos SQL NoSQL (Ej., AWS DynamoDB, Azure Cosmos DB®) 
- Eventos de base de datos SQL. 
- Eventos de procesamiento Stream (Ej., Amazon Kinesis®) 
- Cambios de código y commits en nuevos repositorios de código. 
- Llamadas  API HTTP API. 

Cada entrada de evento puede incluir diferentes formatos de mensaje, y varias partes de estos mensajes de evento pueden contener entradas peligrosas controladas por atacantes. Este rico conjunto de fuentes de eventos aumenta la superficie de ataque potencial e introduce complejidades al intentar proteger las funciones sin servidor contra las inyecciones de datos de eventos. Esto es especialmente cierto porque las arquitecturas Serverless no se entienden tan bien como los entornos web donde los desarrolladores saben qué partes del mensaje no deben ser confiables (por ejemplo, parámetros GET / POST, encabezados HTTP, etc.). 

![Data Injection](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/sec-serverless-arq/Data-Injection.png) 

### 3.2 Configuración insegura

Los proveedores de servicios en la nube ofrecen múltiples configuraciones y funciones. Las configuraciones incorrectas o las configuraciones que se dejan desatendidas pueden resultar en grandes amenazas a la seguridad. Puede actuar como un punto de entrada para ataques contra arquitecturas Serverless. 

### 3.3 Permisos de funciones con sobreprivilegios

El ecosistema sin servidor tiene muchas funciones independientes, y cada función tiene sus servicios y responsabilidades para una tarea en particular. Por lo tanto, debe asegurarse de que los usuarios no tengan el privilegio de acceder a más de lo que necesitan. Los permisos / derechos de las funciones deben configurarse correctamente. Puede crear una situación en la que las funciones se vuelvan sobreprivilegiadas, provocando así una posible amenaza a la seguridad. 

### 3.4 Inadecuado monitoreo y registro de la función

Dado que los sistemas sin servidor pueden no proporcionar las instalaciones de seguridad adecuadas en las aplicaciones de registro y monitoreo, se pueden pasar por alto las primeras señales de un ataque. 

### 3.5 Uso de dependencias de terceros inseguras

Las aplicaciones sin servidor se ocupan de integraciones de terceros de servicios de bases de datos, servicios de backend en la nube y otras dependencias. Si hay vulnerabilidades presentes en ellos, pueden allanar el camino para la explotación. 

Aunque la responsabilidad de proteger todos los componentes de la nube, como el centro de datos, la red, los servidores, los sistemas operativos y sus configuraciones, recae en el proveedor de servicios en la nube, no significa que el rol del desarrollador sea inexistente en la mejora de la seguridad. 

Desde el lado de la aplicación, el desarrollador de la aplicación sigue siendo responsable de la lógica de la aplicación, el código, los datos y las configuraciones de la capa de aplicación, por lo que es una responsabilidad de seguridad compartida. 

### 3.6 Inapropiado manejo de excepciones y exceso de mensajes de error

En el caso de una arquitectura sin servidor, los servicios de depuración línea por línea suelen ser limitados. Para facilitar las cosas, algunos desarrolladores pueden elegir mensajes de error detallados y habilitar el modo de depuración. 

Los desarrolladores también pueden olvidar limpiar el código mientras mueven las aplicaciones a producción, y los mensajes de error detallados permanecen como están. Esto puede resultar en revelar información sobre las funciones sin servidor y la lógica utilizada. 

## 4. Protegiendo Aplicaciones Serverless

La seguridad sin servidor eficaz se centra en garantizar la integridad del código, los permisos estrictos y el análisis del comportamiento. 

- Acceso y permisos: cifre todos los datos y utilice un almacenamiento seguro para las credenciales. Cifre todos los datos y utilice un almacenamiento seguro para las credenciales. Mantenga el acceso con privilegios mínimos para funciones sin servidor y otros servicios. Por ejemplo, si un Azure Function necesita acceder a una tabla de CosmosDB, asegúrese de que solo pueda realizar la acción específica que requiere la lógica empresarial. 
- Escaneo de vulnerabilidades: asegure la integridad del código y la integridad de las planillas de infraestructura como código mediante el escaneo regular en busca de dependencias de terceros vulnerables, errores de configuración y roles excesivamente permisivos. Se recomienda eliminar las dependencias innecesarias. Monitorear y actualizar continuamente las versiones del framework, las bibliotecas y otras dependencias junto con la creación de parches de seguridad para las versiones anteriores de las dependencias debe ser una prioridad. 
- Protección en tiempo de ejecución: utilice la protección en tiempo de ejecución para detectar entradas de eventos maliciosos y comportamientos anómalos de funciones, y limite según sea necesario la capacidad de cada función para acceder a archivos, hosts, Internet y generar procesos secundarios. 
- Integrar un plan de respuesta a incidentes: para detectar los primeros signos de un ataque es fundamental implementar un plan de respuesta a incidentes. Esto ayuda a identificar problemas antes y resolverlos en consecuencia. Esto mantiene la aplicación segura. 
- Implemente un registro de seguridad adecuado: el registro de seguridad y el monitoreo adecuados tienen un papel importante para mantener segura su aplicación. Los proveedores de la nube tienen sus propias recomendaciones para abordar este problema. 

## 5. Buenas prácticas de seguridad en aplicaciones Serverless

Se necesita abordar la naturaleza de las funciones de manera diferente. Porque las funciones sin servidor operan de manera diferente a las plataformas de aplicaciones tradicionales. Solo están vivos unos minutos, si no segundos. En el caso de las Azure Functions, la duración de timeout que puede ejecutar una función es de solo 5 minutos. Las funciones sin servidor se pueden activar desde varias fuentes. Pueden ser invocados por otra función, un evento o incluso por un simple mensaje SMS. Eso lo cambia todo. Para una aplicación monolítica tradicional típica, el único punto de entrada es a través de las API expuestas, por lo que la superficie de ataque es predecible. No ocurre lo mismo con las funciones sin servidor. 

Estas son algunas de las mejores prácticas para proteger sus funciones Serverless. 

### 5.1 La práctica de "Un rol por función"

Trate siempre de adoptar la práctica de un rol por función, ya que no debe dedicar un solo rol a múltiples funciones. Idealmente, una sola función debería tener una relación 1: 1 con un rol en el administrador de identidades. Al crear políticas de identidad, hágalo siempre de acuerdo con el principio de privilegio mínimo. Por ejemplo, si se supone que una función solo debe leer elementos en la tabla de CosmoDB, solo debería tener acceso de lectura y nada más. Los permisos excesivos son una de las configuraciones erróneas más críticas que un atacante podría aprovechar y aprovechar al máximo. 

### 5.2 Asegure sus credeciales privilegiadas

Intente siempre utilizar roles de ejecución para funciones para interactuar y acceder a otros servicios de Azure. Y NUNCA debe incrustar ninguna credencial privilegiada en el código fuente de su función en texto sin formato. Si realmente debe usar credenciales privilegiadas, como contraseñas para la base de datos o tokens de acceso de terceros, por ejemplo, deben asegurarse en tránsito o en reposo. Si realmente necesita incluir credenciales privilegiadas en el código fuente por cualquier motivo, utilice siempre Azure Key Vault. 

### 5.3 Siempre tenga en cuenta las dependencias que está utilizando

Porque las dependencias tienden a tener vulnerabilidades. De hecho, es uno de los problemas de seguridad más graves para las aplicaciones sin servidor según el informe de los 10 principales riesgos Serverless de OWASP. Las dependencias vulnerables pueden permitir que los atacantes aprovechen y utilicen su aplicación e infraestructura en la nube. El escaneo del código fuente y las dependencias en busca de vulnerabilidades debe realizarse en la etapa de desarrollo, así como en la etapa previa a la compilación o compilación en la canalización de CICD. Siempre debe automatizar la evaluación de vulnerabilidades cada vez que haya un cambio de código o dependencia en la función. 

### 5.4 Usar variables de ambientes para almacenar configuraciones

En determinadas situaciones, debe utilizar variables de entorno para almacenar configuraciones como nombres de host. Estos no solo serían fáciles de cambiar entre implementaciones sin cambiar el código fuente, sino que también minimizarían el riesgo de exposición de datos confidenciales en caso de que el código fuente de Azure Function se vea comprometido. Un caso de uso es si está desarrollando un bot Serverless que busca publicaciones en redes sociales con ciertos hashtags y los vuelve a publicar con pequeños cambios, y necesita almacenar los tokens de acceso necesarios para firmar solicitudes, considere almacenarlos en variables de entorno. 

### 5.5 Reforzar el control de acceso y las configuraciones

Debe evaluar las configuraciones de Azure Function y asegurarse que elementos como eventos y desencadenadores se definan correctamente de acuerdo con los requisitos. Si su función solo necesita ser invocada por un evento de publicación a un Blob Storage, considere eliminar los servicios innecesarios de la lista de activadores. Cuando se implementa en una VM, considere la posibilidad de emplear controles estrictos de acceso a la red mediante grupos de seguridad y ACL. Si la puerta de enlace de API se utiliza como fuente de eventos para sus funciones de Azure, utilice la autorización de API específica de la función siempre que pueda. La puerta de enlace API tiene la capacidad de proporcionar múltiples mecanismos de autenticación y autorización para los clientes API, por lo que definitivamente debería aprovecharlos. 

### 5.6 Automatice los chequeos de seguridad en pipelines de CICD

Piense en DevSecOps. Al desarrollar una aplicación Serverless en un pipeline de CICD, debe implementar actividades de mitigación de riesgos en todo el pipeline, incluido el cumplimiento y la gobernanza. Estas actividades deben incluir verificar el plano de control de las funciones de Azure en busca de configuraciones incorrectas, escanear el código fuente y las dependencias en busca de vulnerabilidades, buscar roles excesivos y evaluar la función con los marcos estándar de la industria (o las políticas específicas de su propia organización). La palabra clave aquí es "automatización". Porque no queremos que los procesos de DevOps se detengan para realizar un control de seguridad. 

### 5.7 Usar un producto para mejorar la protección de aplicaciones Serverless

Seguir las mejores prácticas definitivamente fortalecerá su seguridad en las aplicaciones Serverless. Pero nunca puede ser demasiado cuidadoso con sus aplicaciones nativas en la nube, especialmente cuando hay muchas amenazas nuevas en aumento. Por ejemplo, cuando la aplicación está en tiempo de ejecución y un atacante invoca la función utilizando cargas útiles maliciosas como la inyección de comandos, querrá que su aplicación rechace estos ataques. Por lo tanto, si desea dar un paso más para reforzar su seguridad nativa en la nube y agregar capas adicionales de mecanismo de defensa a su aplicación sin servidor, debe considerar implementar un producto de seguridad comercial. 

## 6. Seguridad simplificada para aplicaciones Serverless con Azure Functions.

En Azure existen herramientas de seguridad que reducen la cantidad de código que necesita para trabajar con identidades y secretos administrados. Éstos incluyen: 

- Referencias a Key Vault en las configuraciones de aplicaciones. 
- Identidades administradas asignadas por el usuario. 
- Datos de enlace de ClaimsPrincipal para Azure Functions. 

También se dispone de Azure Security Center como centro principal de seguridad en todos los recursos de Azure, ya que ofrece una buena manera para detectar y resolver vulnerabilidades de configuración, limitar su exposición a amenazas o detectar ataques para que pueda responder a ellos. 

### 6.1 Referencias a Key Vault en las configuraciones de aplicaciones

Azure Key Vault le ofrece una fuente confiable para los secretos, con control total sobre las políticas de acceso y el historial de auditoría. Si bien la característica de configuración de la aplicación existente de App Service y Azure Functions se considera segura con secretos cifrados en reposo, esto no proporciona estas capacidades de administración que puede necesitar. 

La función de referencias de Key Vault hace que su aplicación pueda funcionar como si estuviera usando la configuración de la aplicación, lo que significa que no se requieren cambios de código. 

Esta función requiere una identidad administrada asignada por el sistema para su aplicación. 

Luego, deberá configurar una política de acceso en su Key Vault que le otorgue a su aplicación el permiso GET para los secretos. 

Por último, establezca el valor de cualquier configuración de la aplicación en una referencia. Una referencia de Key Vault tiene el formato @Microsoft.KeyVault ({referenceString}), donde {referenceString} se reemplaza por una de las siguientes opciones: 

| String de Referencia | Descripción |
| --- | --- |
** ****```` | SecretUri=secretUri | SecretUri debe ser el URI de datos plano completo de un secreto en Key Vault, opcionalmente incluyendo una versión, por ejemplo, https://myvault.vault.azure.net/secrets/mysecret/ o https://myvault.vault.azure.net/secrets/mysecret/ec96f02080254f109c51a1f14cdb1931 |
****** ************ | VaultName=vaultName;SecretName=secretName;SecretVersion=secretVersion | El VaultName es obligatorio y debe ser el nombre de su recurso de Key Vault. SecretName es obligatorio y debe ser el nombre del secreto de destino. SecretVersion es opcional, pero si está presente indica la versión del secreto que se debe usar. |

Por ejemplo, una referencia completa se vería así: 

```
1
```

```
@Microsoft.KeyVault(SecretUri=https://myvault.vault.azure.net/secrets/mysecret/)

```
|  |  |

Alternativamente: 

```
1
```

```
@Microsoft.KeyVault(VaultName=myvault;SecretName=mysecret)

```
|  |  |

¡Eso es todo! ¡No se requieren cambios en el código! 

### 6.2 Identidades administradas asignadas por el usuario

La idea es que la plataforma cree la identidad para una aplicación específica y esté vinculada al ciclo de vida de la aplicación. Si elimina la aplicación, la identidad se elimina de Azure Active Directory inmediatamente. 

Las identidades asignadas por el usuario se crean como su propio recurso de Azure y luego se asignan a una aplicación determinada. Una identidad asignada por el usuario también se puede asignar a varias aplicaciones, y una aplicación puede tener varias identidades asignadas por el usuario. 

Una vez que haya creado la identidad, puede asignarla a su aplicación actualizando la configuración de su aplicación con un puntero a esa identidad. 

Consejo rápido: aunque puede usar una identidad para varios recursos, tenga cuidado de no compartir en exceso identidades y filtrar permisos a recursos que no los necesitan. Tenga siempre en cuenta el principio de privilegio mínimo y, de forma predeterminada, cree identidades independientes para cada componente de su aplicación. Comparta solo si es realmente necesario.ry. 

### 6.3 Datos de enlace ClaimsPrincipal para Azure Functions

Con Azure Functions también es posible utilizar la autenticación / autorización de App Service para limitar el acceso a sus aplicaciones de funciones y aprovechar las identidades entrantes de su código de función. 

Para .NET, esto se expone como un objeto ClaimsPrincipal, similar a lo que vería en ASP.NET. El objeto se inyectará automáticamente si agrega un objeto ClaimsPrincipal a la firma de su función, similar a cómo se inyecta ILogger. 

```
1
2
3
4
5
6
7
8
9
```

```
using System.Net;
using Microsoft.AspNetCore.Mvc;
using System.Security.Claims;

public static IActionResult Run(HttpRequest req, ClaimsPrincipal principal, ILogger log)
{
     // ...
     return new OkResult();
}

```
|  |  |

Otros lenguajes podrán acceder al mismo a través del objeto de contexto en una próximas actualizaciónes. Hasta entonces, esta es una opción solo de .NET. 

Esto limpia las funciones dependientes de la identidad. Esta función, en combinación con el enlace de token, elimina un buen fragmento de código que no es fundamental para la lógica de negocio.

---

# SECCION: Lineamiento > Lineamientos Anteriores > Token de Acceso OnPremise
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Token de Acceso OnPremise.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/token-access-onpremise/

# Token de Acceso OnPremise

En el presente documento se describirá el lineamientos para el manejo del Token OnPremise y los activos de arquitectura existentes o por crear para simplificar el manejo de este token en los microservicios cuando se invoca un API OnPremise. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/09/2021 | Versión inicial | Arnoldo Gásperi |
| 1.1 | 14/10/2021 | Se amplia la información de la tabla | Arnoldo Gásperi |
| 1.2 | 02/11/2021 | Se agrega el proceso de generación de usuario de servicio | Arnoldo Gásperi |
| 1.3 | 21/03/2022 | Correcciones menores del lineamiento | Arnoldo Gásperi |
|  |  |  |  |

## 2. Propósito

En el presente documento se describirá el lineamientos para el manejo del Token OnPremise y los activos de arquitectura existentes o por crear para simplificar el manejo de este token en los microservicios cuando se invoca un API OnPremise. 

## 3. Gestion de tokens de acceso OnPremise

El acceso a servicios OnPremise se hace mediante el API Management de la DMZ, y este tiene configurada la seguridad mediante Oauth 2.0 basada en el flujo “Resource Owner Password Credentials Grant”, por lo cual la aplicación deben gestionar el token para uso entre los diferentes microservicios que forman parte de la solución. 

### 3.1. Componentes

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/ComponentesTokenOnPremise.png) 

- **Microservice**: Capa de servicio que va a consumir las APIs OnPremise. 
- **genesis-starter-tokenonpremise**: Componente del framework Génesis que agrega un filtro que gestiona la lectura del access token para el consumo de las APIs OnPremise. 
- **Azure KeyVault**: Servicio para almacenar secretos con los valores de configuración sensibles. 
- **API Managemente OnPremise**: Punto de acceso de las APIs OnPremise a ser consumidas. 
- **API Security**: Agrupación de APIs que se utilizan para la autenticación y autorización usando Oauth2. 
- **Azure (TableStorage - TableCosmos)**: Es una tabla semiestruturada del tipo Key-Properties  en la que almacenamos los datos que requerimos persistir para el manejo del token.

  - Esta tabla puede estar en una "Table" ya sea en Azure Storage Account o en una Azure Cosmos DB, y su elección dependerá de la arquitectura y costo de la solución. Como recomendación inicial se puede usar el Table de Storage Account en aquellas soluciones que aún no usa Cosmos DB y usar un Table de Cosmos DB para soluciones que ya contempla el uso de esta tecnología. Adicionalmente se debe tener en cuenta la carga que podría presentar la tabla ya que un Table de Cosmo DB tiene mejor rendimiento y manejo de índices secundarios que un Table de Storage Account, aunque los costos son mayores. 
  - La forma de esta tabla semi-estructurada del tipo Key-Properties  se resume de la siguiente manera: 
  - Key (partitionKey y rowKey): corresponde al valor uuid del clientId utilizado para identificar cliente al que pertenece los tokens y se repite en ambos campos claves. 
  - Properties:  Las propiedades son AccessToken y RefreshToken cuyos valores se encriptan y se almacenan utilizando los Azure Function construidos para ello. 
  - El nombre del table corresponderá al equipo de diseño de la solución y deberá documentarse adecuadamente y aplicar los procedimientos de seguridad requeridos. 

- **LoginRefreshToken**: Un Azure Function de tipo Time Trigger que genera un refresh token y access token realizando un inicio de sesión con un usuario de servicio. Estos token son almacenado en la tabla en Azure. 
- **RefreshToken**: Un Azure Function de tipo Time Trigger que actualiza el refresh token y access token utilizando para ello el refresh token almacenado en la tabla de Azure. 
- **InitRefreshToken**: Un Azure Function de tipo HTTP Trigger que actualiza el refresh token y access token utilizando para ello un refresh token pasado por la petición HTTP. 

### 3.2. Flujo del proceso de generación de token con inicio de sesión

Este Azure Function se ejecutará periódicamente el cual consiste en iniciar sesión con un usuario de servicio de manera de obtener un nuevo access token y refresh token. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/LoginRefreshToken.png) 

1. Con los datos de sesión se invoca el API de seguridad para realizar una sesión y obtener un nuevo refresh token y access token. 
2. El nuevo refresh token y access token se persiste encriptado en la tabla en Azure. 

La creación del usuario de servicio deberá ser gestionado según lineamientos que se están revisando con el equipo de operaciones y seguridad. 

### 3.3. Flujo del proceso de refresco de token

Este proceso se ejecutará periódicamente para refrescar los tokens de acceso válidos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/RefreshToken.png) 

1. Se obtiene de la tabla el refresh token que estará encriptado en esta BD. 
2. Se invocal el API de Seguridad para renovar el refresh token y el access token. 
3. El nuevo refresh token y access token se persiste encriptado en la tabla en Azure. 

**IMPORTANTE**: La programación de Refresh Token y el Login Refresh Token se deben hacer en tiempos separados para evitar la concurrencia sobre los datos ya que la implementación actual no maneja ese escenario. 

### 3.4. Flujo del proceso de inicialización de token

Este proceso se invoca mendiante una petición HTTP para refrescar los tokens de acceso válidos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/InitRefreshTrigger.png) 

1. Con los datos del refresh token pasado en la petición HTTP se invoca el API de seguridad para renovar el refresh token y access token. 
2. El nuevo refresh token y access token se persiste encriptado en la tabla en Azure. 

### 3.5. Flujo del proceso de uso de token

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/UsoTokenOnPremise.png) 

1. El microservicio al usar el starter de Génesis para el Token On Premise, éste tiene un componente que funciona como programador (Scheduler) que se encarga de buscar periódicamente en la tabla el access_token por IdSecret. 
2. El valor obtenido de access_token luego se pasa a la instancia del filtro TokenHeaderExchange. 
3. La instancia de TokenHeaderExchange debe agregarse a los filtros de la instancia WebFilter que se utilizará para llamar al API OnPremise. 
4. Cuando la instancia de WebFilter hace la petición, este llama al filtro del TokenHeaderExchange para que agregue la cabecera de Authorization con el access_token que se obtuvo del Scheduler. 

## 4. Gestión de contraseñas

El proceso de encriptación de valores mediante funcionalidades del framework Genesis requiere de 2 valores autogenerados "password" y "salt", los cuales deben de mantener de manera obligatoria las siguientes caracteristicas: 

| Propiedad | Requisitos |
| --- | --- |
| Caracteres permitidos | - Caracteres en mayúsculas (A - Z) - Caracteres en minúsculas (a - z) - Números (0 - 9) - Símbolos: @ # $ % ^ & * - _ ! + = [ ] { } \|  : ' , . ? / ` ~ " ( ) ; <-> - Espacio en blanco |
| Caracteres no permitidos | Caracteres Unicode |
| Longitud de la contraseña | Las contraseñas requieren lo siguiente una longitud mínima de 8 caracteres o 256 caracteres como maximo. |
| Complejidad de la contraseña | Las contraseñas requieren tres de las cuatro categorías siguientes: - Caracteres en mayúsculas - Caracteres en minúsculas - Números - Símbolos |
| Contraseña no usada recientemente | Cuando se cambia o restablece los valores, no puede repetirse ni ser consecutivo al actual u otras usadas recientemente. |

- NOTA: Se recomienda que el password y salt cumpla como mínimo de 30 y 8 caracteres de longitud respectivamente. 

El Líder Técnico debe de garantizar que el proceso de generación de "password" y "salt" este debidamente documentado en el manual de instalación para que durante los pases a certificación y producción se ejecuten y almacenen como secretos en Azure Key Vault. A forma de ejemplo se planteará el siguiente comando para demostrar una de las maneras en las que se puede de generar los valores, en este caso con un shellscript para ambos datos que requerimos: 

**Password** 

```
1
2
```

```
foo@bar:~$ tr -cd "[:graph:]" < /dev/urandom | head -c 30 | xargs -0
oS%#j_2Rm:3$KJPC?C|TcRZO9uYs

```
|  |  |

**Salt**

```
1
2
```

```
foo@bar:~$ tr -cd "[:graph:]" < /dev/urandom | head -c 9 | xargs -0
R1.$cZdeA

```
|  |  |

-> NOTA: Estos comando son solo a forma de ejemplo, el Líder Técnico de la mesa debe de realizar un proceso según su propio criterio. 

## 5. Proceso de Generación de Usuario de Servicio

Como se explicó en la sección del flujo del proceso de generación de token con inicio de sesión se requiere de las credenciales para poder hacer login. La generación de este usuario lleva un proceso de cinco fases que se resume a continuación: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/gestion_usuario_servicio.png) 

Fase I. Llenar Formato Solicitud Creación usuario. 

- Responsable: Líder Técnico. 
- Llenar formato de confidencialidad (1 por usuario). [Formato.](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/Formato_Confidencialidad_Cuenta_Servicio.docx) 

- Firma de usuario solicitante y su gerente. 

Fase II. Crear ticket en Remedy. 

- Responsable: Líder Técnico. 

- Llenar formulario de requerimiento para el área de seguridad. [Generación Requerimiento Cloud Remedy.](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/Requerimiento_Remedy.pdf) 

- Adjuntar documento formato solicitud creación usuario. [Manual.](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-access-onpremise/Manual.pdf) 

- Un (1) requerimiento por usuario solicitado. 

Fase III. Ejecutar requerimiento y Crear usuario 

- Responsable: Seguridad. 
- Seguridad ejecuta el requerimiento según sus validaciones y flujo establecido. 
- Enviar correo al usuario solicitante con las credenciales. 

Fase IV. Validación de usuario - Generación token 

- Responsables: Líder Técnico y Operaciones Cloud. 
- El Líder Técnico genera el ticket de requerimiento a Operaciones Cloud. 
- Operaciones Cloud ejecuta y envía resultados de validaciones. 

Fase V. Implementar solución con Azure Functions 

- Responsable: Líder Técnico. 
- Utilizar usuario en el proceso de refresh token con Azure Functions. 
[Previous
              
              
                Seguridad en Arquitectura Serverless](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/sec-serverless-arq/) [Next
              
              
                Lineamientos para Auditoria](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/audit-guideline/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Lineamientos para Auditoria
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Lineamientos para Auditoria.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/audit-guideline/

# Lineamientos para Auditoría

Un desafío a afrontar las arquitecturas de microservicios es garantizar la visibilidad de las acciones de los usuarios y procesos. Para lograrlo el framework se espera implementar herramientas y lineamientos de auditorías para observar las actividades de interés en los sistemas de Telefónica. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 10/03/2022 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |
|  |  |  |  |

## 2. Propósito

Un desafío a afrontar las arquitecturas de microservicios es garantizar la visibilidad de las acciones de los usuarios y procesos. Para lograrlo el framework se espera implementar herramientas y lineamientos de auditorías para observar las actividades de interés en los sistemas de Telefónica. 

## 3. ¿Qué es la auditoría de microservicios?

En las arquitecturas de microservicios que pueden tener cientos de servicios distribuidos, es un desafío garantizar la visibilidad de las acciones de los usuarios en cada servicio y poder obtener una buena visión general de todos los servicios a nivel organizacional. Para ayudar a hacer cumplir las políticas de seguridad, es importante auditar tanto el acceso a los recursos como las actividades que conducen a cambios en el sistema. 

Los cambios deben ser rastreados en el nivel de servicio individual así como en todos los servicios que se ejecutan en el sistema más amplio. Por lo general, los cambios ocurren con frecuencia en las arquitecturas de microservicios, lo que hace que los cambios de auditoría sean aún más importantes. Esta sección examina los servicios y características clave que el framework Génesis pueden ayudarlo a auditar su arquitectura de microservicios. 

## 4. Arquitectura Génesis para auditoría

Dado que el Framework Génesis se utilizará en diversos procesos de negocio de Telefónica se debe contar con un proceso de auditoría que sea eficiente y legible para los diversos entes que lo puedan usar. Con el fin de soportar este proceso en la arquitectura de microservicios se ha diseñado un grupo de componentes incluidos en nuestro framework. En el siguiente diagrama podemos ver los elementos contruidos e incluídos en el Génesis: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/audit-guideline/GenesisAudit.png) 

- **genesis-starter-web**: actualmente se encarga de escribir todas las trazas de auditoria del response en las interacciones realizadas con el microservicio. Para lograrlo se genera y registra como log en el pod donde se ejecuta el microservicio. Estas implementaciones de auditoría se irán moviendo a los nuevos componentes de auditoría. 
- **genesis-audit**: nuevo módulo que centralizará el core para procesar y generar los elementos de auditoría así como la implementación para su envío a Humio para la recolección de auditoría. 
- **genesis-audit-humio**: starter para la configuración y envío de la metadata de auditoría a Humio según la estructura definida en el framework Génesis. 
- **genesis-audit-humio**: starter para la configuración y envío de la metadata de auditoría a Humio según la estructura definida en para el equipo de integración. 

## 5. Metadata para la Auditoria

Las clases de metadata para el proceso de auditoría contienen la información que se va a presentar en el destino específico. Recolectando información del equipo de TdP, se ha diseñado una estructura de datos que contiene información relevante de auditoria. 

Dado que dentro del Framework Génesis se utilizarán diversos procesos de negocio de Telefónica se debe contar con un proceso de auditoría que sea eficiente y legible para las diversas fuentes (Incluyendo la de un operador). Con el fin de soportar este proceso con nuestra arquitectura de microservicios, diseñamos un componente y lo incluimos en nuestro framework. Los campos que se añaden son los siguientes: 

- serviceId: Identificador UUID del aplicativo que interactua con el microservicio, dato enviado por el cliente en el header UNICA-ServiceId. 
- application: Nombre del aplicativo que interactua con el microservicio, dato enviado por el cliente en el header UNICA-Application. 
- pid: Identificador UUID generado por el cliente que consume el microservicio, dato enviado por el cliente en el header UNICA-PID. 
- user: Identificador del usuario, dato enviado por el cliente en el header UNICA-User. 
- datetime: Momento de tiempo de finalización de la transacción (Incluye finalización excepcional) en el formato YYYY/mm/dd HH![🇲🇲](https://cdnjs.cloudflare.com/ajax/libs/emojione/2.2.7/assets/svg/1f1f2-1f1f2.svg)ss UTC. 
- serviceName: Nombre del microservicio que registra la auditoria. 
- message: Mensaje a auditar. 
- operationName: Operación o verbo HTTP de la invocación del microservicio. 
- type: Tipo de mensaje de auditoria. 
- messageId: Identificador único de auditoria por invocación al microservicio. 
- domain: Plataforma en la que se ejecuta el microservicio. 
- additionaldata: Objeto genérico para el envío de información que no puede ser estructurada en los campos anteriores. 

#### 6. Metadata para la Auditoria de Integración

La recolección de los elementos de auditoría por parte de los microservicios de la mesa de integración requiere un manejo de campos de metadatas diferentes. El cual incluye los siguientes campos: 

- channel. 
- timestamp. 
- texec. 
- application. 
- serviceName. 
- operation. 
- eventType. 
- parentId. 
- transactionId. 

## 7. Implementación del envío de la auditoría a Humio

En aquellos microservicios en los cuales se van a desear trazar o enviar auditorías se puede seguir los siguientes pasos: 

Modificaciones en el pom.xml 

- Colocar la versión de Génesis 1.5.4 o superior 

```
1
```

```
1.5.4-SNAPSHOT

```
|  |  |

- Agregamos las dependencias para la auditoría 

```
1
2
3
4
5
6
7
8
9
```

```
        
            com.tdp.genesis.core.audit
            genesis-audit
        

        
            com.tdp.genesis.starter.audit.humio
            genesis-starter-humio
        

```
|  |  |

- Si se va a utilizar la metadata de la mesa de integración se reemplazará la librería genesis-starter-humio por la dependencia genesis-starter-humio-integracion 

```
1
2
3
4
5
```

```
        
            com.tdp.genesis.starter.audit.humio.integracion
            genesis-starter-humio-integracion
            1.5.4-SNAPSHOT
        

```
|  |  |

- Motivado a que será necesario hacer un mock de la clase Génesis PropertyResolver se agrega la dependencia de mockito. 

```
1
2
3
4
5
```

```
        
            org.mockito
            mockito-core
            test
        

```
|  |  |

En la clase de pruebas del contexto agregamos el mock de la clase PropertyResolver. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
```

```
    @BeforeAll
    public static void setUp() {
        preparePropertyResolverForPropertyUtils();
    }

     @Test
     public void contextLoads() {
     }
         HumioApplication.main(new String[] {});

    private static void preparePropertyResolverForPropertyUtils() {
        PropertyResolver resolver = mock(PropertyResolver.class);
        when(resolver.getProperty(eq("spring.application.name"))).thenReturn("applicationCode");
        PropertyUtils.setResolver(resolver);
    }

```
|  |  |

Agregamos los campos para la configuración de la auditoría, Ej.: 

application.yml

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
```

```
application:
  genesis:
    audit:
      enabled: true
      sender:
        channel: test
        connecttimeout: 4000
        enabled: true
        endpoint: https://cloud.community.humio.com:443/api/v1/ingest/hec
        readtimeout: 2000
        token: aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa

```
|  |  |

- application.genesis.audit.enabled: true o false para activar o desactivar las trazas de auditorías. 
- application.genesis.audit.sender.enabled: true o false para activar o desactivar el envío de las trazas de auditorías. 
- application.genesis.audit.sender.channel: nombre del canal o dominio al que pertenece el microservicio que genera la auditoría. 
- application.genesis.audit.sender.connecttimeout: tiempo en milisegundo para expirar la conexión por timeout. 
- application.genesis.audit.sender.readtimeout: tiempo en milisegundo para expirar la lectura por timeout. 
- application.genesis.audit.sender.endpoint: endpoint al que será enviada la auditoría. 
- application.genesis.audit.sender.token: token de seguridad para autorizar la ingesta de la auditoría.

---

# SECCION: Lineamiento > Lineamientos Anteriores > Creacion de estructura de archivos para pipeline de APIM
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Creacion de estructura de archivos para pipeline de APIM.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/creation-struc-file-apim/

# Creación de estructura de archivos para pipeline de APIM

El propósito de este documento es guiar en la creación de la estructura de archivos necesaria para el despliegue de un API utilizando el pipeline de APIM. 

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que necesite configurar su repositorio para hacer uso del pipeline de APIM 

## CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|02/05/2022|Versión inicial|Alex Paredes|
​ 

### 1. Propósito

El propósito de este documento es guiar en la creación de la estructura de archivos necesaria para el despliegue de un API utilizando el pipeline de APIM. 

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que necesite configurar su repositorio para hacer uso del pipeline de APIM 

### 2. Requisitos

- Repositorio en bitbucket con acceso para editar fuentes 
- OpenAPI Specification(Archivo de Especificación OpenAPI) 
- Politicas de operaciones de API Management - Opcional 
- Properties (Named Values) - Opcional 

### 3. Estructura de archivos y directorios

En el repositorio de archivos se deberia de definir la siguiente estructura de archivos. 

![Estructura de archivos para APIM](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/dir.png) 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
  ├── src
  │   ├── v1
  │   │   ├── contract
  │   │   │   ├── OAS-demodevops.yml
  │   │   ├── policies
  │   │   │   ├── Policy-allOperations.xml
  │   │   │   ├── Policy-specificOperation.xml
  │   │   ├── properties
  │   │   │   ├── Property-value.yml
  │   ├── main.yml
  ├── cfg
  │   ├── devops.properties
  └── .gitignore

```
|  |  |

- Nota: Los nombres de los directorios y archivos y prefijos de archivos ya se han establecido por convensión y no se deberian de alterar 

### Prefijo de archivos

- **OAS**: este prefijo se utiliza para los archivos de OpenAPI Specification seguido del nombre del API. 
- 

**Policy**: se utiliza para los archivos que contienen la definición de las politicas de API 

  - Todas las operaciones **allOperations.xml**: se definen las politicas que afectan a todas las operaciones del API.
![Politica para todas las operaciones](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/o1.png) 

  - Operaciones especificas **specificOperation.xml**: se definen las politicas que afectan a una sola operación, el nombre que va seguido del prefijo hace referencia al valor de la propiedad `operationId` de los metodos en los paths del archivo OAS.
![Politica para todas las operaciones](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/o2.png) 

- **Property**: se utiliza para archvos que definen secretos(Named Values) del servicio de Azure Api Management(APIM)
  ![Propiedades de APIM](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/p1.png) 

### Nombres de directorios

- **v1/**: directorio donde se ubican los archivos de la versión major del API por ejemplo v1 hace referencia a 1.x.x 
- **contract/**: directorio donde se ubica el archivo de especificación OpenAPI. 
- **policies/**: directorio donde se ubican los archivos de la definición de politicas de API. 
- **properties/**: directorio donde se ubican los archivos de definición de secretos(Named Values) 

### Nombres de archivos

- **main.yml**: archivo que define la versión actual y la versión de rollback que se publicará en el servicio de APIM de azure. 

![Archivo main de APIM](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/creation-struc-file-apim/m1.png) [Previous
              
              
                Lineamientos para Auditoria](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/audit-guideline/) [Next
              
              
                Generador de Token utilizando Basic Auth](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/token-gen-using-basic-aut/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Generador de Token utilizando Basic Auth
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Generador de Token utilizando Basic Auth.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/token-gen-using-basic-aut/

# Generador de Token utilizando Basic Auth

En este documento se presenta los aspectos generales de seguridad a tener en cuenta al invocar el API generador de token a travez de una autenticación "Basic Auth". 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 13/01/2022 | Versión inicial | Bryan Fabian Julca/Alex Mancilla |
|  |  |  |  |

# 2. Propósito

En este documento se presenta los aspectos generales de seguridad a tener en cuenta al momento de utilizar el client_id y el secret_id de una aplicacion invocando el generador de Token utilizando "Basic Auth". 

# 3. Encriptado secret_id

El estándar de cifrado avanzado (AES) es un algoritmo de cifrado simétrico, El motor AES requiere un texto sin formato y una clave secreta para el cifrado y la misma clave secreta se usa nuevamente para descifrarlo. 

## 3.1 Utilizar Secret Key y Initialization Vector previamente registrado en APIMNGR y cuyos valores estan resguardados en Azure Key Vault Encriptar el secret_id

Utilizando alguna pagina como [https://www.javainuse.com/aesgenerator](https://www.javainuse.com/aesgenerator) ingresando el valor  "Initialization Vector" y "Secret Key" utilizado en el APIMNGR se encriptara el secret_id, la cadena encriptada es el que se utilizara desde las aplicaciones. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-gen-using-basic-aut/AES_TOOLS_ENCRYPT.JPG) 

## 3.2 Invocar al Generador Token Usando Basic Auth

Los proveedores de servicios en la nube ofrecen múltiples configuraciones y funciones. Las configuraciones incorrectas o las configuraciones que se dejan desatendidas pueden resultar en grandes amenazas a la seguridad. Puede actuar como un punto de entrada para ataques contra arquitecturas Serverless. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-gen-using-basic-aut/AES_POSTMAN.JPG) 

## 3.3 El generador de token desencriptará el secret_id internamente

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/token-gen-using-basic-aut/AES_APIMNGR_POLICIES.JPG)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Seguridad en Java
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Seguridad en Java.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/java-security/

# Seguridad en Java

Este documento está destinado a ayudar a los desarrolladores a crear software seguro, para minimizar la probabilidad de vulnerabilidades de seguridad causadas por un error del programador, los desarrolladores de Java deben cumplir con las pautas de codificación recomendadas. Pero no se centran específicamente en el software que implementa características de seguridad. Por lo tanto, temas como la criptografía no se tratan en este documento. 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/05/2022 | Versión inicial | Arnoldo Gásperi |

# 2. Propósito

Este documento está destinado a ayudar a los desarrolladores a crear software seguro, para minimizar la probabilidad de vulnerabilidades de seguridad causadas por un error del programador, los desarrolladores de Java deben cumplir con las pautas de codificación recomendadas. Pero no se centran específicamente en el software que implementa características de seguridad. Por lo tanto, temas como la criptografía no se tratan en este documento. 

# 3. Introducción

La arquitectura y los componentes de Java incluyen mecanismos de seguridad que pueden ayudar a proteger contra códigos hostiles, comportamientos extraños o que no son seguros. Sin embargo, sigue siendo necesario seguir las mejores prácticas de codificación segura para evitar errores que podrían debilitar la seguridad e incluso abrir inadvertidamente los mismos agujeros contra los que las funciones de seguridad de Java estaban destinadas a proteger. Estos errores podrían usarse potencialmente para robar datos confidenciales de la máquina y la intranet, hacer un uso indebido de los recursos del sistema, evitar el funcionamiento útil de la máquina, ayudar a futuros ataques y muchas otras actividades maliciosas. 

Para minimizar la probabilidad de vulnerabilidades de seguridad causadas por un error del programador, los desarrolladores de Java deben cumplir con las pautas de codificación recomendadas. Estas pautas son de interés para todos los desarrolladores de Java, ya sea que creen aplicaciones confiables para el usuario final, implementen las partes internas de un componente de seguridad o desarrollen bibliotecas de clases de Java compartidas que realizan tareas de programación comunes. Cualquier error de implementación puede tener serias ramificaciones de seguridad y podría aparecer en cualquier capa tecnológica de la solución. 

Muchas de estas pautas también se pueden aplicar a interacciones con código de otras clases, paquetes, módulos o bibliotecas. Por ejemplo, puede ser necesario limitar la visibilidad de las clases o miembros al código externo por razones de seguridad, o para validar la entrada pasada por el código externo antes de usarla. Incluso si el código externo en sí es de confianza, puede interactuar con usuarios o datos que no sean de confianza, lo que podría hacer necesarias precauciones y validaciones adicionales. Los desarrolladores deben analizar las interacciones que ocurren a través de los límites de confianza de una aplicación e identificar los tipos de datos involucrados para determinar qué pautas son relevantes para su código. Realizar modelos de amenazas y establecer límites de confianza puede ayudar a lograr esto. 

Esta guía está destinada a ayudar a los desarrolladores a crear software seguro, pero no se centran específicamente en el software que implementa características de seguridad. Por lo tanto, temas como la criptografía no se tratan en este documento. 

# 4. Seguridad del lenguaje Java y verificación del Bytecode

El lenguaje Java está diseñado para ser de tipo seguro y fácil de usar. Proporciona administración de memoria automática, recolección de elementos no utilizados y verificación de rango en arreglos. Esto reduce la carga de programación general que recae sobre los desarrolladores, lo que genera menos errores de programación sutiles y un código más seguro y sólido. 

Un compilador traduce los programas Java a una representación de bytecode independiente de la máquina. Se invoca un verificador de código de bytes para garantizar que solo se ejecuten códigos de bytes legítimos en el tiempo de ejecución de Java. Comprueba que los códigos de bytes se ajusten a la especificación del lenguaje Java y no infrinjan las reglas del lenguaje Java ni las restricciones del espacio de nombres. El verificador también verifica las violaciones de la gestión de la memoria, los desbordamientos o subdesbordamientos de la pila y los tipos de datos ilegales. Una vez que se han verificado los bytecodes, el tiempo de ejecución de Java los prepara para su ejecución. 

Además, el lenguaje Java define diferentes modificadores de acceso que se pueden asignar a las clases, métodos y campos de Java, lo que permite a los desarrolladores restringir el acceso a las implementaciones de sus clases según corresponda. 

# 5. Fundamentos

Los siguientes principios generales se aplican en toda la seguridad de Java. 

- Preferir en no tener fallas obvias en lugar de no tener fallas obvias 

Crear un código seguro no es necesariamente fácil. A pesar de la naturaleza inusualmente robusta de Java, las fallas pueden pasar desapercibidas con sorprendente facilidad. Diseñe y escriba código que no requiera una lógica inteligente para asegurarse de que sea seguro. 

- Diseñar API para evitar problemas de seguridad 

Es mejor diseñar las API teniendo en cuenta la seguridad. Intentar adaptar la seguridad a una API existente es más difícil y propenso a errores. Por ejemplo, hacer que una clase sea final evita que una subclase malintencionada agregue finalizadores, clone y anule métodos aleatorios. 

- Evite la duplicación 

La duplicación de código y datos causa muchos problemas. Tanto el código como los datos tienden a no ser tratados de manera consistente cuando se duplican, por ejemplo, es posible que los cambios no se apliquen a todas las copias. 

- Restringir privilegios 

A pesar de los mejores esfuerzos, no se eliminarán todas las fallas de codificación, incluso en un código bien revisado. Sin embargo, si el código está operando con privilegios reducidos, es probable que se frustre la explotación de cualquier falla. La forma más extrema de esto se conoce como el principio de privilegio mínimo, donde el código se ejecuta con los privilegios mínimos necesarios para funcionar. 

- Establecer límites de confianza 

Los datos que cruzan estos límites deben sanitizarse y validarse antes de su uso. Los límites de confianza también son necesarios para permitir que las auditorías de seguridad se realicen de manera eficiente. El código que garantiza la integridad de los límites de confianza debe cargarse de tal manera que se asegure su propia integridad. 

- Minimice la cantidad de verificaciones de permisos 

Java es principalmente un lenguaje de capacidad de objetos. Realice controles de seguridad en algunos puntos definidos y devuelva un objeto (una capacidad) que el código del cliente retiene para que no se requieran más controles de permisos. 

- Encapsular 

Asigne comportamientos y proporcione interfaces sucintas. Los campos de los objetos deben ser privados y deben evitarse los accesores. La interfaz de un método, clase, paquete y módulo debe formar un conjunto coherente de comportamientos, y nada más. 

- Documente la información relacionada con la seguridad 

La documentación de la API debe cubrir la información relacionada con la seguridad, como los permisos requeridos, las excepciones relacionadas con la seguridad, llamadas sensibles y cualquier condición previa o posterior que sea relevante para la seguridad. 

- Código seguro de terceros 

Las bibliotecas, los frameworks y otro software de terceros pueden presentar vulnerabilidades y debilidades de seguridad, especialmente si no se mantienen actualizados. Las actualizaciones de seguridad publicadas por el autor pueden tardar en llegar a las aplicaciones empaquetadas, las bibliotecas dependientes o las actualizaciones de administración de paquetes del sistema operativo. Por lo tanto, es importante realizar un seguimiento de las actualizaciones de seguridad para cualquier código de terceros que se utilice y asegurarse de que las actualizaciones se apliquen de manera oportuna. Esto incluye frameworks y librerías utilizados por una aplicación, así como cualquier dependencia de esas bibliotecas/frameworks. 

# 6. Denegación de servicio

La entrada en un sistema debe verificarse para que no cause un consumo excesivo de recursos desproporcionado al utilizado para solicitar el servicio. Los recursos comúnmente afectados son los ciclos de CPU, la memoria, el espacio en disco y los descriptores de archivos. 

- DOS-1: cuidado con las actividades que pueden utilizar recursos desproporcionados 
- DOS-2: Liberar recursos en todos los casos 
- DOS-3: las comprobaciones de límite de recursos no deberían sufrir un desbordamiento de enteros 
- DOS-4: implementar un manejo sólido de errores/excepciones para servicios 

# 7. Información confidencial

- Los datos confidenciales deben ser legibles solo dentro de un contexto limitado. Los datos en los que se debe confiar no deben estar expuestos a la manipulación. El código privilegiado no debe ser ejecutable a través de las interfaces previstas. 
- CONFIDENTIAL-1: Purgar la información confidencial de las excepciones 
- CONFIDENTIAL-2: No registrar información altamente sensible 
- CONFIDENTIAL-3: considere eliminar la información altamente confidencial de la memoria después de su uso 

# 8. Inyección e Inclusión

Una forma muy común de ataque consiste en hacer que un programa en particular interprete datos elaborados de tal manera que provoque un cambio de control inesperado. Por lo general, pero no siempre, esto implica formatos de texto. 

- INJECT -1: Generar validaciones de formatos 
- INJECT-2: Evitar SQL dinámico 
- INJECT-3: La generación de XML y HTML requiere cuidado 
- INJECT-4: Evite cualquier dato no confiable en la línea de comando 
- INJECT-5: Restringir la inclusión de XML 
- INJECT-6: Cuidado con archivos BMP 
- INJECT-7: Deshabilitar la visualización de HTML en los componentes de Swing 
- INJECT-8: Tenga cuidado al interpretar el código que no es de confianza 
- INJECT-9: Evitar la inyección de valores excepcionales de punto flotante 

# 9. Accesibilidad y Extensibilidad

- EXTEND-1: Limita la accesibilidad de clases, interfaces, métodos y campos 
- EXTEND-2: Usar módulos para ocultar paquetes internos 
- EXTEND-3: Aislar código no relacionado 
- EXTEND-4: Limitar la exposición de las instancias de ClassLoader 
- EXTEND-5: Limitar la extensibilidad de clases y métodos 
- EXTEND-6: Comprender cómo una superclase puede afectar el comportamiento de la subclase 

# 10. Validación de entrada

Una característica de la cultura de Java es que se utiliza una verificación rigurosa de los parámetros del método para mejorar la solidez. En términos más generales, la validación de entradas externas es una parte importante de la seguridad. 

- INPUT-1: Validar entradas 
- INPUT-2: Validar la salida de objetos que no son de confianza como entrada 
- INPUT-3: Definir contenedores alrededor de métodos nativos 

# 11. Mutabilidad

La mutabilidad, aunque parece inocua, puede causar una sorprendente variedad de problemas de seguridad. 

- MUTABLE-1: Preferir inmutabilidad para tipos de valor 
- MUTABLE-2: Crear copias de valores de salida mutables 
- MUTABLE-3: Cree copias seguras de valores de entrada mutables y subclasificables 
- MUTABLE-4: Admite la funcionalidad de copia para una clase mutable 
- MUTABLE-5: No confíe en la igualdad de identidad cuando se sobreescriba en objetos de referencia de entrada 
- MUTABLE-6: Tratar la entrada de paso a un objeto que no es de confianza como salida 
- MUTABLE-7: Tratar la salida de un objeto que no es de confianza como entrada 
- MUTABLE-8: Definir métodos de contenedor en torno al estado interno modificable 
- MUTABLE-9: Hacer que los campos estáticos públicos sean final 
- MUTABLE-10: Asegúrese de que los valores de campo finales estáticos públicos sean constantes 
- MUTABLE-11: No exponer estáticos modificables 
- MUTABLE-12: No exponer colecciones modificables 

# 12. Construcción de objetos

- OBJECT-1: Evite exponer constructores de clases sensibles 
- OBJECT-2: Evitar la construcción no autorizada de clases sensibles 
- OBJECT-3: Defensa contra instancias parcialmente inicializadas de clases no finales 
- OBJECT-4: Impedir que los constructores llamen a métodos que se pueden sobreescribir 
- OBJECT-5: Defensa contra la clonación de clases no finales 

# 13. Serialización y deserialización

Java Serialization proporciona una interfaz para las clases que elude los mecanismos de control de acceso a campos del lenguaje Java. Como resultado, se debe tener cuidado al realizar la serialización y la deserialización. Además, la deserialización de datos que no son de confianza se debe evitar siempre que sea posible y se debe realizar con cuidado cuando no se pueda evitar. 

- SERIAL-1: Evite la serialización para clases sensibles a la seguridad 
- SERIAL-2: Protege los datos confidenciales durante la serialización 
- SERIAL-3: Ver la deserialización igual que la construcción de objetos 
- SERIAL-4: Duplicar las comprobaciones relacionadas con la seguridad realizadas en una clase durante la serialización y deserialización 
- SERIAL-5: Comprender los permisos de seguridad otorgados a la serialización y deserialización 
- SERIAL-6: Filtrar datos seriales no confiables 

# 14. Control de acceso

Aunque Java es en gran medida un lenguaje de capacidad de objetos, se utiliza un mecanismo de control de acceso basado en pilas para proporcionar API más convencionales de forma segura. 

- ACCESS-1: Comprender cómo se verifican los permisos 
- ACCESS-2: Cuidado con los métodos de devolución de llamada 
- ACCESS-3: invocar de forma segura java.security.AccessController.doPrivileged 
- ACCESS-4: Saber cómo restringir privilegios a través de doPrivileged 
- ACCESS-5: Tenga cuidado al almacenar en caché los resultados de operaciones potencialmente privilegiadas 
- ACCESS-6: Comprender cómo transferir contexto 
- ACCESS-7: Comprender cómo la construcción de subprocesos transfiere el contexto 
- ACCESS-8: Invoque de forma segura las API estándar que omiten las comprobaciones de SecurityManager según el cargador de clases de la persona que llama inmediatamente 
- ACCESS-9: Invoque de forma segura las API estándar que realizan tareas utilizando la instancia del cargador de clases de la persona que llama inmediatamente 
- ACCESS-10: Tenga en cuenta las API estándar que realizan comprobaciones de acceso al lenguaje Java con la llamada inmediata. 
- ACCESS-11: Tenga en cuenta que java.lang.reflect.Method.invoke se ignora para verificar la llamada inmediata 
- ACCESS-12: Evite el uso de nombres de métodos sensibles a las llamadas en las interfaces de clases. 
- ACCESS-13: Evite devolver los resultados de operaciones privilegiadas 
- ACCESS-14: Invoque de forma segura las API estándar que realizan tareas utilizando el módulo de llamada inmediata 
- ACCESS-15: Diseñe y use InvocationHandlers de forma conservadora 
- ACCESS-16: Limite la accesibilidad del paquete con package.access 

# 15. Uso de herramientas para intercambios de archivos y códigos seguros

## 15.1. Seguridad de códigos y documentos

Si envía electrónicamente a alguien un documento importante (o documentos), o un subprograma o una aplicación para ejecutar, el destinatario necesita una forma de verificar que el documento o código provino de usted y no fue modificado en tránsito (por ejemplo, por un usuario malintencionado interceptándolo). Las firmas digitales, los certificados y los almacenes de claves ayudan a garantizar la seguridad de los archivos que envía. 

## 15.2. Firmas digitales

La idea básica en el uso de firmas digitales es la siguiente. 

1. Usted "firma" el documento o el código usando una de sus claves privadas, que puede generar usando keytool o métodos API de seguridad. Es decir, generas una firma digital para el documento o código, utilizando la herramienta jarsigner o los métodos de la API de seguridad. 
2. Envías tu documento firmado a tu destinatario. 
3. También proporciona a su destinatario su clave pública. Esta clave pública corresponde a la clave privada que usó originalmente para generar la firma. 
4. Su destinatario usa su clave pública para verificar que su documento provino de usted y no se modificó antes de llegar a él / ella. 

Un destinatario debe asegurarse de que su clave pública sea auténtica antes de que pueda usarla para verificar que su firma es auténtica. Por lo tanto, normalmente proporcionará un certificado que contenga su clave pública junto con la clave de una autoridad de certificación que pueda garantizar la autenticidad de su clave. 

## 15.2. Certificados

Un certificado contiene: 

- Una clave pública. 
- La información del "nombre distinguido" de la entidad (persona, empresa, etc.) al que pertenece el certificado. Esta entidad se denomina sujeto del certificado o propietario. La información del nombre distinguido incluye los siguientes atributos (o un subconjunto): el nombre de la entidad, la unidad organizativa, la organización, la ciudad o localidad, el estado o provincia y el código de país. 
- Una firma digital. Un certificado está firmado por una entidad, el emisor, para garantizar el hecho de que la clave pública adjunta es la clave pública real de otra entidad, el propietario. 
- La información del nombre distinguido del firmante (emisor). 

Una forma de que un destinatario verifique si un certificado es válido es verificando su firma digital, utilizando la clave pública de su emisor (firmante). Esa clave puede almacenarse dentro de otro certificado cuya firma también puede verificarse utilizando la clave pública del emisor del siguiente certificado, y esa clave también puede almacenarse en otro certificado más, y así sucesivamente. Puede dejar de verificar cuando llegue a una clave pública en la que ya confía y usarla para verificar la firma en el certificado correspondiente. 

## 15.3. Keystore

Las claves privadas y sus certificados de clave pública asociados se almacenan en bases de datos protegidas con contraseña denominadas almacenes de claves. Un almacén de claves puede contener dos tipos de entradas: las entradas de certificados confiables que se analizaron anteriormente y las entradas de clave/certificado, cada una de las cuales contiene una clave privada y el certificado de clave pública correspondiente. Cada entrada en un almacén de claves se identifica mediante un alias. 

La herramienta keytool se puede utilizar para 

- Crear claves privadas y sus certificados de clave pública asociados 
- Emitir solicitudes de certificado, que se envían a la autoridad de certificación correspondiente 
- Importar las respuestas del certificado, obtenidas de la autoridad de certificación con la que se comunicó. 
- Importar certificados de clave pública pertenecientes a otras partes como certificados de confianza 
- Administrar su almacén de claves 

Los métodos API también se pueden utilizar para acceder y modificar un almacén de claves. 

# 16. Conclusión

La plataforma Java proporciona una base sólida para sistemas seguros a través de funciones como la seguridad de la memoria. Sin embargo, la plataforma por sí sola no puede evitar que se introduzcan fallas. Este documento detallo muchas de las trampas comunes. El enfoque más efectivo para minimizar las vulnerabilidades es no tener fallas obvias en lugar de no tener fallas obvias.

---

# SECCION: Lineamiento > Lineamientos Anteriores > Camel K
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Camel K.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/camelk/

# Camel K

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de microservicios o serverless utilizando Apache Camel K. Un framework destinado para la construcción de soluciones de integración ligeros con aplicaciones java que se ejecutan de forma nativa en Kubernetes. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 04/10/2022 | Versión inicial | Arnoldo Gásperi |
| 1.1 | 30/11/2022 | Se agrega el lineamiento para Kamelets | Arnoldo Gásperi |

## 2. Propósito

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de microservicios o serverless utilizando Apache Camel K. Un framework destinado para la construcción de soluciones de integración ligeros con aplicaciones java que se ejecutan de forma nativa en Kubernetes. 

## 3. Overview Camel K

Apache Camel K es un framework de integración ligera creado a partir de Apache Camel que se ejecuta de forma nativa en Kubernetes y está específicamente diseñado para arquitecturas serverless y microservicios. 

Los usuario pueden ejecutar directamente código de integración escrito en [Camel DSL](https://people.apache.org/~dkulp/camel/camel-dsl.html) en su ambiente de Kubernetes en la nube o los siguientes tipos de cluster: 

- Minikube 
- Red Hat CodeReady Containers (CRC) 
- Google Kubernetes Engine (GKE) 
- OpenShift 
- IBM Kubernetes Services (IKS) 
- K3s 
- Kind 

Los archivos fuentes pueden contener hooks de modelado que permiten personalizar la ruta de integración son ejecutados via línea de comandos. Por ejemplo: 

**Hello.java** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
```

```
// camel-k: dependency=mvn:org.my:application:1.0 (1)

import org.apache.camel.builder.RouteBuilder;

public class Hello extends RouteBuilder {
  @Override
  public void configure() throws Exception {

      from("timer:java?period=1000")
        .bean(org.my.BusinessLogic) (2)
        .log("${body}");

  }
}

```
|  |  |

* (1) El modelo importa la librería de maven.
* (2) Uso de una clase de lógica empresarial de la librería externa.

Los archivos fuentes pueden contener hooks de modelado usando Camel DSL que es un lenguaje que permite configurar el comportamiento del Camel Routing Engine. 

## 4. Arquetipo del proyecto Camel K

Para facilitar y acelerar la adaptación de soluciones con Camel K se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología. 

Esta arquitectura plantea los siguientes componentes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Arquetipo-CamelK.png) 

*Arquetipo básico para Camel K – Genesis* 

- (1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue.
    - config.properties: archivo para las propiedades de configuración a ser utilizada por el microservicio o el serverless.
    - devops.properties 

- (2) Carpeta con el código fuente de la aplicación 

- (3) Archivos de configuración del repositorio git y documentación del proyecto. 

#### 4.1 Configuración DevOps y despliegue

- devops.properties 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-devops-properties.png) 

En este archivo podemos visualizar que hasta el momento que para los tres ambientes el job solo tiene un solo Stage, llamado kamel. El cual consiste en ejecutar con el operador kamel el archivo fuente de la aplicación. 

Adicionalmente tenemos los siguiente campos disponibles para configuración por ambiente: 

```
1
2
3
4
5
6
```

```
* name: Nombre del servicio, por defecto este valor se establece con el TDP-CLI.
* property: Ruta del archivo de propiedades. Valor recomendado: cfg/config.properties
* env: Variable que identifica el ambiente de ejecución. Se recomienda no modificarlo.
* open-api: Ruta del archivo con la especificación del API con OpenApi. Valor recomendado: cfg/openapi.yaml
* label: Variable que identifica el equipo de ejecución. Se recomienda no modificarlo.
* annotation: No modificar.

```
|  |  |

#### 4.2 Lenguajes de programación

En Camel-K se admiten varios otros idiomas, como: 

- Soportados:
    * Java
    * XML
    * YAML 

- Experimentales
    * Groovy
    * kotlin
    * JavaScript
    * JShell 

En el arquetipo construido por el COE se está trabajando solo con los siguientes leguanjes: 

- Java 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-Java.png) 

- Groovy 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-Groovy.png) 

- YAML 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-Yaml.png) 

En la medida que la adopción de estos activos se vayan adoptando el soporte a los otros lenguajes se irán añadiendo. 

#### 4.3 Repositorio y documentación

Para la configuración del repositorio git encontraremos los archivos habituales: 

- .gitignore 
- .gitattributes 

En el caso de la documentación se tiene los siguientes archivos: 

- README.md 
- RELEASE.md 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-GitAndDocumentation.png) 

## 5. TDP-CLI

Para la creación de microservicios utilizando este arquetipo se dispone de la aplicación cónsola [TDP-CLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli). Para una descripción detallada de esta aplicación consultar el siguiente [enlace](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli). 

Esta opción está disponible a partir de la versión 1.1.61. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-tdp-version.png) 

Para crear nuestro proyecto, procedemos con los siguientes pasos: 

- `tdp microservices` 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-tdp-1.png) 

- Elegir la organización a la que pertenecerá el servicio. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-tdp-2.png) 

- Definimos el nombre del servicio. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-tdp-3.png) 

- Selecionar el lenguaje de programación a utilizar. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-tdp-4.png) 

- Y a esperar que se procese la creación del proyecto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-tdp-5.png) 

Una vez ejecutados estos pasos ya podemos contar con nuestro proyecto base para desarrollar con Camel K. 

## 6. Kamelets

Kamelets (**Kamel** route snipp**ets**) permite a las aplicaciones Camel conectarse a sistemas externos a través de una interfaz simplificada, ocultando todos los detalles de bajo nivel sobre cómo se implementan esas conexiones. En otras palabras los Kamelets son plantillas de rutas, por lo que pueden ser bastante complejas. 

Al estar construido en Camel DSL puro, los Kamelets pueden incorporar toda la lógica que permite consumir o alimentar datos de SaaS públicos o sistemas empresariales y solo exponer a los usuarios finales una interfaz limpia que describre los parámetros esperados, entrada y salida. como una especificación OpenAPI. 

Los Kamelets pueden ser instalados en un namespace de Kubernetes y una vez instalado puede ser usado por cualquier integración en ese namespace. 

#### 6.1 Arquetipo del proyecto Kamelet

Para facilitar la implementación de un Kamelet K se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología. 

Esta arquitectura plantea los siguientes componentes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Arquetipo-Kamelet.png) 

*Arquetipo básico para Camel K – Genesis* 

- (1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue.
    - devops.properties 

- (2) Carpeta con el código fuente de la ruta del Kamelet 

- (3) Archivos de configuración del repositorio git y documentación del proyecto. 

#### 6.2 Configuración DevOps

- devops.properties 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Kamelet-devops-properties.png) 

En este archivo podemos visualizar que hasta el momento que para los tres ambientes el job solo tiene un solo Stage, llamado delivery. El cual consiste en instalar el Kamelet como un objeto de Kubernetes. 

Adicionalmente tenemos los siguiente campos disponibles para configuración por ambiente: 

```
1
```

```
* env: Variable que identifica el ambiente de ejecución. Se recomienda no modificarlo.

```
|  |  |

#### 6.3 Lenguajes de programación

A diferencia de Camel-K los Kamelets solo pueden ser implementados con el lenguaje YAML. 

#### 6.4 Repositorio y documentación

Para la configuración del repositorio git encontraremos los archivos habituales: 

- .gitignore 
- .gitattributes 

En el caso de la documentación se tiene los siguientes archivos: 

- README.md 
- RELEASE.md 

#### 6.5 TDP-CLI

Para la creación de Kamelets también utilizaremos la aplicación cónsola [TDP-CLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli). 

Esta opción está disponible a partir de la versión 1.1.64. 

Para crear nuestro proyecto, procedemos con los siguientes pasos: 

- `tdp microservices` 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Kamelet-tdp-1.png) 

- Elegir la organización a la que pertenecerá el servicio. 

- Definimos el nombre del servicio. 

- Y a esperar que se procese la creación del proyecto. 

Una vez ejecutados estos pasos ya podemos contar con nuestro proyecto base para desarrollar nuestra ruta Kamelet. [Previous
              
              
                Vulnerabilidades en librerias de terceros](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/vul-lib-third/) [Next
              
              
                Generador de codigo mediante API](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/gen-code-api/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Generador de codigo mediante API
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Generador de codigo mediante API.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/gen-code-api/

# Generador de código mediante API

En el presente documento se indicarán los pasos a para generar código a partir de una API. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/02/2024 | Versión inicial | Bryan Julca |

## 2. Propósito

En el presente documento se indicarán los pasos a para generar código a partir de una API, con la que se reducirá el proceso de generación de clases y se enfocarán en la lógica del servicio. 

## 3. Pre-requisitos

1. Framework Genesis 3.1.1 
2. Java 17 
3. OpenAPI u API 

## 4. Configuración

#### 4.1. Maven

1. 

Ingresar al archivo ``pom.xml`` 
2. 

Crear una propiedad ``7.3.0`` 
3. 

Crear la carpeta ``oas` dentro de `/src/main/resources`` para cargar posteriormente los yaml del API de tipo "cliente" (servicios que consumimos como backend) o "servidor" (servicios que exponemos en el servidor) 
4. 

Según se necesite se debe crear la carpeta ``server` y/o `client`` dentro de la carpeta ``oas`` 
5. 

Añadir las siguientes dentro de la etiqueta "plugins" 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
```

```

    org.openapitools
    openapi-generator-maven-plugin
    ${openapi-generator.version}
    
        
        
            server-api
            
                generate
            
            
                
                ${project.basedir}/src/main/resources/oas/server/demo-api.yaml
                true
                
                spring
                spring-boottarget/generated-sources
                
                ${project.groupId}.${project.artifactId}.model.thirdparty.server
                
                ${project.groupId}.${project.artifactId}.model.thirdparty.server.api
                
                ${project.groupId}.${project.artifactId}.model.thirdparty.server.dto
                
                false
                false
                
                    
                    Dto
                    is
                    true
                    
                    java8
                    
                    true
                    
                    true
                    
                    true
                    
                    true
                    true
                    
                    true
                    
                    
                        @com.fasterxml.jackson.annotation.JsonInclude(com.fasterxml.jackson.annotation.JsonInclude.Include.NON_NULL)
                    
                
            
        
        
            client-api
            
                generate
            
            
                
                ${project.basedir}/src/main/resources/oas/client/bitbucket-api.yaml
                true
                
                java
                webclient
                
                ${project.groupId}.${project.artifactId}.model.thirdparty.client.${clientPackage}
                
                ${project.groupId}.${project.artifactId}.model.thirdparty.client.${clientPackage}.api
                
                ${project.groupId}.${project.artifactId}.model.thirdparty.client.${clientPackage}.dto
                
                false
                false
                false
                false
                
                    
                    true
                    
                    java8
                    
                    true
                    
                    
                        @com.fasterxml.jackson.annotation.JsonInclude(com.fasterxml.jackson.annotation.JsonInclude.Include.NON_NULL)
                        @lombok.AllArgsConstructor
                        @lombok.Builder
                    
                
            
        
    

```
|  |  |

1. Ejecutar el comando `mvn generate-sources` para que se autogeneren las clases 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/MavenOpenAPIGeneratorOutput.jpg) 

1. Revisar la carpeta `/target/generated-sources/openapi/src/main/java/com/tdp/ms/${project.artifactId}/model/thirdparty` 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/VSCOpenAPIGeneratorOutput.jpg) 

#### 4.2. Microservicio Servidor

1. Como se ha implemetado el uso de Interfaces y patrones de delegación para posteriormente su implementación se necesita ubicar las clases en la carpeta autogenerada 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/ServerAPIInterfaces.jpg) 

1. Se debe de implementar las interfaces dentro de la carpeta `/expose` manteniendo el estandar de microservicios. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/ServerAPIInterfacesImplementation.jpg) 

#### 4.3. Microservicio Cliente

1. Como se han generado Interfaces para posteriormente su implementación se necesita ubicar las clases en la carpeta autogenerada y el archivo `ApiClient.java` que permitirá asociar el cliente del servicio 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/ClientAPIInterfaces.jpg) 

1. Se debe de crear una clase de configuración en la carpeta `/client` 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
```

```
@Configuration
public class DemoClient {

    // Propiedad para obtener la url del servicio
    @Value("${application.client.url:http://localhost}")
    private String url;

   // Configuración de WebClient
    @Bean
    public WebClient webClient() {
        return WebClient.builder()
                .clientConnector(connector())
                .baseUrl(this.url)
                .build();
    }

    private ClientHttpConnector connector() {
        return new ReactorClientHttpConnector(httpClient());
    }

    private HttpClient httpClient() {
        return HttpClient.create(connectionProvider())
                .doOnConnected(conn -> conn.addHandlerFirst(new ReadTimeoutHandler(60000))
                        .addHandlerFirst(new WriteTimeoutHandler(60000)));
    }

    private ConnectionProvider connectionProvider() {
        return ConnectionProvider.builder("fixed")
                .maxConnections(500)
                .maxIdleTime(Duration.ofSeconds(20))
                .maxLifeTime(Duration.ofSeconds(60))
                .pendingAcquireTimeout(Duration.ofSeconds(60))
                .evictInBackground(Duration.ofSeconds(120)).build();
    }

   // Configuración de Cliente basado en clase ApiClient autogenerado del OpenAPI
    @Bean("branchingModelClient")
    public BranchingModelApi branchingModelClient() {
        return new BranchingModelApi(this.apiClient());
    }

    private ApiClient apiClient() {
        return new ApiClient(this.webClient());
    }

}

```
|  |  |

**NOTA: Los tiempos de las configuraciones para timeout y demás van de acorde a lo que la mesa requiera.**

1. En las clases de asociadas a la lógica de negocio ubicado en la carpeta `/business/impl/` se debe de hacer la referencia de la siguiente manera: 

```
1
2
```

```
@Qualifier("branchingModelClient") // Bean generado en la clase de configuración
private final BranchingModelApi branchingModelApi;

```
|  |  |

[Previous
              
              
                Camel K](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/camelk/) [Next
              
              
                Buenas practicas patrones de integración](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/good-pract-pattern-int/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Buenas practicas patrones de integración
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Buenas practicas patrones de integración.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/good-pract-pattern-int/

# Buenas Prácticas Patrones de Integración

El presente documento tiene por finalidad indicar ejemplos de Patrones de Integración a nivel general y como aplicar ciertos casos de muestra en las soluciones que son construidas bajo la nube de Azure. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/05/2022 | Versión inicial | Byan Julca |

## 2. Introducción

En el desarrollo de software, la integración de sistemas y aplicaciones es una tarea fundamental para asegurar que diferentes componentes puedan trabajar juntos de manera eficiente. Los patrones de integración de software proporcionan soluciones probadas para abordar los desafíos comunes de la integración. 

En la presente documentación se planteará los tipos principales de patrones de integración de software, sus definiciones, características, usos comunes y ejemplos. Por último se mostrará algunos casos de aplicación en Azure. 

## 3. Tipos de Patrones de Integración

#### 3.1 Patrón de Mensajería:

- Definición: El patrón de mensajería se basa en la comunicación asincrónica entre sistemas o componentes a través del intercambio de mensajes. Los sistemas pueden enviar y recibir mensajes a través de colas, canales o intermediarios. 

- Características: Desacoplamiento, escalabilidad, manejo de flujos de trabajo, comunicación a través de mensajes. 

- Usos más comunes: Integración de aplicaciones heterogéneas, implementación de sistemas de colas para procesamiento en segundo plano, comunicación entre microservicios. 

- Ejemplo: Apache Kafka es un ejemplo de tecnología de mensajería que permite la transmisión de datos en tiempo real entre aplicaciones y sistemas. 

###### 3.1.1 Caso de aplicación particular Colas/Mensajería (MQ)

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

#### 3.2 Patrón de Publicación/Suscripción:

- Definición: En este patrón, los sistemas se organizan en un modelo de publicación y suscripción. Los editores envían mensajes a canales o temas, y los suscriptores se registran para recibir mensajes específicos. 

- Características: Desacoplamiento, distribución de eventos, notificación a múltiples suscriptores. 

- Usos más comunes: Implementación de sistemas de notificación en tiempo real, transmisión de eventos en aplicaciones distribuidas, registro y monitoreo de eventos. 

- Ejemplo: MQTT (Message Queuing Telemetry Transport) es un protocolo de publicación/suscripción utilizado en aplicaciones IoT y sistemas de comunicación en tiempo real. 

#### 3.3 Patrón de Invocación Remota:

- Definición: Este patrón permite que un componente o sistema invoque métodos o funciones en otro componente o sistema que se ejecuta en una ubicación remota. 

- Características: Comunicación entre sistemas distribuidos, acceso a recursos remotos, interoperabilidad. 

- Usos más comunes: Implementación de servicios web, acceso a API de terceros, llamadas a procedimientos remotos (RPC) o implementaciones de servicios internos con gRPC. 

- Ejemplo: El protocolo HTTP se utiliza para realizar llamadas remotas a través de servicios web RESTful para obtener datos de un servidor web. 

#### 3.4 Patrón de Transformación de Datos:

- Definición: En este patrón, se transforman los datos de un formato a otro durante el proceso de integración. Puede ser necesario cuando dos sistemas utilizan representaciones de datos diferentes. 

- Características: Conversión de datos, mapeo de datos, adaptación de formatos. 

- Usos más comunes: Integración de datos de diferentes fuentes, normalización de datos, transformación de datos XML a JSON. 

- Ejemplo: XSLT (Extensible Stylesheet Language Transformations) se utiliza para transformar datos XML de un formato a otro. 

#### 3.5 Patrón de Paso de Mensajes:

- Definición: En este patrón, los sistemas o componentes pasan mensajes a través de una serie de etapas o intermediarios antes de llegar a su destino final. 

- Características: Procesamiento de flujos de mensajes, enriquecimiento de datos, validación de mensajes. 

- Usos más comunes: Procesamiento de flujos de eventos, enriquecimiento de datos en tiempo real, implementación de tuberías de datos. 

- Ejemplo: Apache Camel es un framework de integración de código abierto que permite el enrutamiento y procesamiento de mensajes en múltiples formatos y protocolos. 

#### 3.6 Patrón de Base de Datos Compartida:

- Definición: En este patrón, varios sistemas comparten una base de datos centralizada para acceder y almacenar datos compartidos. 

- Características: Compartición de datos, acceso centralizado, consistencia de datos. 

- Usos más comunes: Integración de sistemas heredados, sistemas monolíticos con acceso a datos compartidos. 

- Ejemplo: En un entorno empresarial, varios sistemas pueden compartir una base de datos de recursos humanos para gestionar la información de los empleados. 

#### 3.7 Patrón de Servicio Web:

- Definición: Los servicios web son una forma común de exponer funcionalidad a través de la web utilizando estándares como SOAP o REST. Los servicios web permiten la interoperabilidad entre sistemas construidos en diferentes tecnologías y plataformas. 

- Características: Comunicación a través de HTTP, interoperabilidad, estándares de comunicación. 

- Usos más comunes: Integración de aplicaciones empresariales, acceso a servicios de terceros, intercambio de datos entre sistemas heterogéneos. 

- Ejemplo: Amazon Web Services (AWS) proporciona una variedad de servicios web que permiten a las aplicaciones acceder a recursos en la nube de manera programática. 

#### 3.8 Patrón EAI (Enterprise Application Integration)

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

#### 3.9 Patrón ESB (Enterprise Service Bus)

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

## 4. Casos de Aplicación en Azure Integration Service:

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

## 5. Conclusiones

Cada uno de estos patrones de integración de software aborda desafíos específicos en el proceso de integración. Al comprender sus definiciones, características y usos, los desarrolladores pueden seleccionar y aplicar los patrones adecuados para garantizar una integración efectiva y eficiente de sistemas y aplicaciones en sus proyectos. Estos patrones son herramientas esenciales en el desarrollo de sistemas complejos y distribuidos, y contribuyen a la interoperabilidad y la escalabilidad de las soluciones de software modernas. 

En resumen, los patrones de integración desempeñan roles fundamentales en la comunicación y la integración de sistemas en una distintos entornos empresariales. Cada uno tiene sus propias características, usos y beneficios, lo que permite a las organizaciones seleccionar el enfoque más adecuado según sus necesidades específicas. La comprensión de estos patrones es esencial para diseñar sistemas eficientes y confiables en el mundo de la tecnología de la información y las comunicaciones. [Previous
              
              
                Generador de codigo mediante API](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/gen-code-api/) [Next
              
              
                Creacion de Config Server y configuración con Azure Key Vault & BitBucket](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/configserver-azkv-bb/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Creacion de Config Server y configuración con Azure Key Vault & BitBucket
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Creacion de Config Server y configuración con Azure Key Vault & BitBucket.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/configserver-azkv-bb/

# Creación de Config Server y configuración con Azure Key Vault & BitBucket

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para la externalización de configuraciones y creación del Spring Cloud Config Con el TDP-CLI, la configuración del repositorio de archivos en BitBucket y el manejo de valores sensibles en secretos en Azure Key Vault y Git. 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 9/06/2021 | Versión inicial | Bryan Julca |
| 1.1 | 23/06/2021 | Se agregó creación de repositorios para archivos de configuraciones GitHub y se retira la creación de PAT | Bryan Julca |
| 1.2 | 02/07/2021 | Todo el lineamiento para la externalización de propiedades se unifica en este documento. | Arnoldo Gásperi |
| 1.3 | 20/01/2022 | Se actualiza flujo de atención de actualización de archivos de propiedades por entorno | Bryan Julca |

# 2. Propósito

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para la externalización de configuraciones y creación del Spring Cloud Config Con el TDP-CLI, la configuración del repositorio de archivos en BitBucket y el manejo de valores sensibles en secretos en Azure Key Vault y Git. 

# 3. Pre-requisitos

Validar que esté configurado el cluster de Azure Kubernetes Services (AKS) y Azure Key Vault como se indica en el siguiente link:
- [KEYVAULT - Prerequisitos, Deployment y Configuracion (incluyendo AKS)](https://ad-tdp.azurewebsites.net/lineamientos/plataforma/keyvault). 

# 4. Componentes de la solución

Los componentes de la arquitectura: 

**Config Server:** Componente de software desarrollado en Sprint Cloud, encargado de centralizar, delegar y aprovisionar en un solo servicio las configuraciones de todas las aplicaciones en todos los entornos. 

**Git:** Sistema de control de versiones que permite gestionar y seguir el historial del código fuente de las aplicaciones, en este caso se utiliza **BitBucket**. 

**Azure Key Vault:** Servicio SAAS que ofrece almacenamiento y acceso seguro a certificados, cadenas de conexión y otros secretos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/configserver-azkv-bb/componentDiagram.PNG) 

# 5. Centralización de las configuraciones

El manejo centralizado de los datos de configuración es esencial para evitar colocar datos en duro en los fuentes, es decir, los valores para ajustar el comportamiento o parámetros según el ambiente quedan en repositorios externos a sus archivos de propiedades. Para lograrlo la herramienta a utilizar será Spring Cloud Config con BitBucket y Azure Key Vault. 

## 5.1 Spring Cloud Config

El mecanismo principal para la centralización de las configuración en Arquitectura Digital en TdP es implementar un microservicio de Spring Cloud Config cumpliendo los siguientes criterios. 

- Cada mesa o tribu implementará su propio Spring Cloud Config según los pasos que se establecen en este documento. 
- Cada microservicio deberá tener un nombre de servicio diferente, único e irrepetible. Este nombre deberá estar en el archivo bootstrap en la propiedad spring.application.name. 
- En el archivo bootstrap no se debe encontrar ninguna configuración para la conexión al config server ya que esta configuración también estará externalizada. 
- Para externalizar la configuración del Config Server se debe crear la variable de entorno SPRING_APPLICATION_JSON. Esta variable debe crearla el desarrollador en su ambiente local. En el caso de los ambientes (desarrollo, certificación y producción) la creación de esta variable lo debe atender Plataforma y DevOps. Un ejemplo del contenido de esta variable para el contenido local es: 

```
1
```

```
{"spring":{"cloud":{"config":{"profile":"local"}},"config": {"import":"optional:configserver:http://localhost:8888"}}}}

```
|  |  |

- Para los diferentes ambientes el valor de los perfiles válidos son los siguientes: 

  - Equipo del desarrollado: local 
  - Desarrollo: dev 
  - Certificación: cert 
  - Producción: prod 

- En las pruebas en los ambientes locales el desarrollador deberá usar el perfil: local. 
- El archivo bootstrap puede ser bootstrap.yml o bootstrap.properties, según sea la opción elegida por los equipos para manejar la configuración de los microservicios. 

# 6. Implementación

La configuración a realizar en los componentes de la solución es la siguiente: 

## 6.1. Gestión de los repositorios de configuración

Se deben de crear repositorios para cargar los archivos de configuraciones por entornos: 

1. El **líder técnico** debe de crear repositorios utilizando la siguiente nomenclatura **cfg-squad-env** 

| Entorno | Repositorio | Rama Default |
| --- | --- | --- |
| Desarrollo | cfg-genesis-dev | main |
| Certificación | cfg-genesis-cert | main |
| Producción | cfg-genesis-prod | main |

- **NOTA:** En el cuadró se usan de ejemplo el squad **genesis**, tener presente que la rama por defecto que debe crearse en estos repositorios debe ser **main**. 

1. Los responsables de actualizar los archivos de configuraciones de cada repositorio serán los siguientes: 

| Entorno | Responsable | Rol |
| --- | --- | --- |
| Desarrollo | Equipo de desarrollo | Writer |
| Certificación | Gestión de entornos | Admin |
| Producción | Operadores | Admin |

1. Los archivos de propiedades que cargarán en los repositorios respectivos deben ya no deben contar "-env", por ejemplo: 

| Entorno | Repositorio antiguo | Repositorio nuevo |
| --- | --- | --- |
| Desarrollo | integracion-dev.yml | integracion.yml |
| Certificación | integracion-cert.yml | integracion.yml |
| Producción | integracion-prod.yml | integracion.yml |

- **NOTA:** Los archivos tendrán este nombre debido a que los repositorios ya cuentan con el identificador por entorno. 

1. Los archivos se pueden actualizar utilizando el siguiente documento plantilla: [Plantilla base de actualización de archivo de propiedades](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/configserver-azkv-bb/Procedimiento_ActualizarArchivoPropiedades_v1.0.docx) 

## 6.2. Secretos para la conexión Spring Cloud Config con el Azure Key Vault

Se debe validar previamente lo estipulado en la sección 3 de **Pre-requisitos**. 

1. Los responsables de cada entorno deben validar que los secretos, tales como **AZURE-KEYVAULT-CLIENT-ID**, **AZURE-KEYVAULT-CLIENT-KEY**, **AZURE-KEYVAULT-TENANT-ID** y **AZURE-KEYVAULT-URI** ya se encuentren creados, en caso de no estarlo se debe solicitar al **ingeniero de plataforma** su creación teniendo en cuenta la siguiente tabla: 

| Secreto | Descripción |
| --- | --- |
| AZURE-KEYVAULT-CLIENT-ID | Client ID del Service Principal |
| AZURE-KEYVAULT-CLIENT-KEY | Secret del Service Principal |
| AZURE-KEYVAULT-TENANT-ID | Tenant ID |
| AZURE-KEYVAULT-URI | Key Vault URI |

1. 

Los secretos que deben de solicitar crearse son: **GIT-URI**, **GIT-USERNAME** y **GIT-TOKEN**. Solicitar al equipo de Arquitectura Digital los valores respectivos para asignarlo a los secretos respectivos. 
2. 

Una vez creado los secretos se debe de validar que el botón **Set activation date** este activado, en caso de no estarlo solicitar su activación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/configserver-azkv-bb/kv-1.PNG) 

## 6.3. Generación del Config Server

Se utilizará el TdP-CLI para la generación del servicio, por lo que se debe realizar lo siguiente: 

1. Se debe de contar con el TdP-CLI para la creación del config server: 

- Para su primera instalación: 

```
1
```

```
    npm install -g @tdp/tdp-cli 

```
|  |  |

- Para su actualización: 

```
1
```

```
    npm install -g @tdp/tdp-cli --force 

```
|  |  |

- Para la ejecución del TdP-CLI ejecutamos el siguiente comando: 

```
1
```

```
    tdp

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/configserver-azkv-bb/tdpcli-1.PNG) 

- **NOTA:** A partir de la versión **1.1.34** se podrá visualizar la opción de **configserver**. 

1. Ejecutar el siguiente comando para la creación del config server. 

```
1
```

```
    tdp configserver

```
|  |  |

1. Seleccionar la organización GitHub de la mesa que corresponda y asignar el marco del trabajo respectivo. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/configserver-azkv-bb/tdpcli-3.PNG) 

1. 

El TdP-CLI generará el proyecto listo para ser cargado en el repositorio de GitHub y posterior ejecución del Job en Jenkins. 
2. 

Para la ejecución del Job en Jenkins se debe configurar de la siguiente manera: 

| Parámetro | Descripción | Ejemplo |
| --- | --- | --- |
| ENV | Entorno donde se desplegará el microservicio | dev |
| TEAM | Mesa del proyecto | genesis |
| OBJDATA | Cadena de valores relacionados a los secretos de Azure Key Vault | AZURE-KEYVAULT-CLIENT-ID,AZURE-KEYVAULT-CLIENT-KEY,AZURE-KEYVAULT-TENANT-ID,AZURE-KEYVAULT-URI,GIT-URI,GIT-USERNAME,GIT-TOKEN |
| KEYVAULT | Habilita/deshabilita la comunicación con Azure Key Vault | true |
| USECFGSERVER | Habilita/deshabilita la comunicación con Config Server | false |
| CFGSERVERNAME | Nombre del Config Server | x |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/guideline/assets/guideline/guideline-ant/configserver-azkv-bb/jenkins.PNG) 

- **NOTA**: Los valores del parametro **OBJDATA** deben ser los mismo que el ejemplo mostrado cuando se ejecute el job del config server,  dado que están definidos como lineamientos. 

1. Tras la ejecución del Job se debe validar que todo termine de manera satisfactoria y proceder a revisar el AKS de su mesa el despliegue del correcto. 
[Previous
              
              
                Buenas practicas patrones de integración](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/good-pract-pattern-int/) [Next
              
              
                Especificacion de consumo APIs en API Management Azure](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/spec-consume-apis-on-apim/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Especificacion de consumo APIs en API Management Azure
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Especificacion de consumo APIs en API Management Azure.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/spec-consume-apis-on-apim/

# Especificación de consumo APIs en API Management Azure

El presente documento tiene como finalidad explicar sobre el proceso de autenticación que se tiene para consumir las APIs que están expuestas en API Management Azure utilizando el Token AD. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 20/06/2022 | Versión inicial | Bryan Julca |

## 2. Propósito

El presente documento tiene como finalidad explicar sobre el proceso de autenticación que se tiene para consumir las APIs que están expuestas en API Management Azure utilizando Token AD. Se puede revisar los flujos de autenticación al siguiente enlace [Flujos de autenticación API Management](https://ad-tdp.azurewebsites.net/lineamientos/integracion/flujos-oauth-apimanagement) 

## 3. Arquitectura

Para realizar una integración con los servicios expuestos en TdP se debe hacer llamado a las APIs expuestas en API Management de Azure. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/oauthArchitecture.png) 

## 4. Autenticación

#### 4.1. JWT

En Azure se emplea JSON Web Token (JWT) para la generación y validación de tokens hacia la capa de API Management el cual está vinculado con Azure Active Directory, el cual tendrá un rol significativo para validar los tokens que se envíen en las peticiones o consultas a las APIs de TdP. 

Para la elaboración del JWT en un entorno de desarrollo se debe de ingresar a la página [JWT Generator](https://www.javainuse.com/jwtgenerator). 

En la sección "JWT Payload", se requiere llenar los valores de los siguientes campos con información relevante para el token: 

| Campo | Descripción |
| --- | --- |
| Issuer | Identificada al servidor o sistema que emite el token |
| Issued At | Fecha y hora con la que se está emitiendo el token |
| Expiration | Fecha y hora asociada la caducidad del token |
| Audience | Identificada a los destinatarios a los que va dirigido el token. Está asociado al host del API Management del entorno que se requiera generar el token |
| Subject | Identificada al usuario que emite el token. Está asociado al correo corporativo de quien genera el token |
| client_id | Identificador público de la aplicación. Asociado al Service Principal en AAD |
| secret_id | Dato confidencial para validar la autenticidad de la aplicación. Asociado al Service Principal en AAD |
| tenant | Identificador de la organización. Asociado al Service Principal en AAD |

- Nota: Los valores como **client_id**, **client_secret** y **tenant** los proporciona el equipo de ingeniería. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/claims.png) 

En la sección "Create JSON Web Token Using Secret Key",  se debe utilizar el siguiente valor para el entorno de desarrollo: 

| Campo | Valor | Descripción |
| --- | --- | --- |
| Key |  | Llave para firmar el token. Solicitar al responsable de cada entorno |
| Algorithm | HS256 | Algoritmo que se necesita para firmar el token |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/signedJwt.png) 

**Para los entornos de Certificación y Producción los gestores de cada entorno deben de proporcionar el JWT que se ha generado manualmente en esta sección ya que los valores asociados al Service Principal son datos sensibles. En el entorno de Desarrollo el LT es el responsable de generar los JWT en caso se requiera para un proceso manual, en el escenario de despliegues automatizados el flujo para Frontend se realizará de manera automatica en base a una propiedad** 

- Nota: El JWT generado puede tener un tiempo de validez de hasta máximo 1 año. 

#### 4.2. OAuth

El flujo de autenticación empleado para consumir los servicios expuestos en API Management es "Client Credentials", el diagrama de flujo para comprender mejor la integración es el siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/oauthDiagramFlow.png) 

El primer paso para consumir los servicios expuesto en Azure es generar un "Access Token", para ello se requieren los siguientes datos: 

| Concepto | Valor | Descripción |
| --- | --- | --- |
| Método HTTP | POST | Método HTTP asociado al recurso a consumir |
[https://apimngr-genesis-dev.azure-api.net/auth](https://apimngr-genesis-dev.azure-api.net/auth) | Endpoint |  | URL para consumir el API de Oauth en API Management Azure |
| Cabecera - Authorización | Bearer | Dato asociado al token generado manualmente |
| Cabecera - Ocp-Apim-Subscription-Key | 675cd0dfe70e40c7aab70a2257f7542e | Dato asociado a cada entorno de API Management para validar los accesos |

Petición ejemplo para consumir el servicio 

```
1
2
3
```

```
curl --location --request POST 'https://apimngr-genesis-dev.azure-api.net/auth' \
--header 'Ocp-Apim-Subscription-Key: 675cd0dfe70e40c7aab70a2257f7542e' \
--header 'Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE2NTU3NjA2ODUsImV4cCI6MTY4NzI5NjY4NSwiYXVkIjoiaHR0cHM6Ly9hcGltbmdyLWdlbmVzaXMtZGV2LmF6dXJlLWFwaS5uZXQiLCJzdWIiOiJ4eHh4eHhAdGVsZWZvbmljYS5jb20iLCJjbGllbnRfaWQiOiIzZGNiZmJjMi01MGU0LTQyZjctYmFjNy0xYzdmOGQxMGMzNDAiLCJzZWNyZXRfaWQiOiI1U0Q4UX5KWWl6MX5xZ2NjYmVLT1VMeEtFdFhGTktnb3A2fmt6YS5VIiwidGVuYW50IjoiOTI5NjE2ZmYtODE4Yy00NTQxLWIwNzEtMmJkNmFiOTEyZTg4In0.ahL9vPSONnUOtJfJD2jF7y8p839uVg3ffJMyqn_a04M'

```
|  |  |

Al obtener respuesta del API Oauth, el valor asociado a "access_token" debe ser enviado en la petición hacia el Web API que la aplicación necesita consumir, el valor debe viajar a través de la cabecera "Authorization" de tipo "Bearer Token". 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/oauthResponse.png) 

De esta manera se deben de realizar las peticiones hacia la Web API 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/webApiRequest.png) [Previous
              
              
                Creacion de Config Server y configuración con Azure Key Vault & BitBucket](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/configserver-azkv-bb/) [Next
              
              
                Flujos de autenticacion API Management](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/flow-auth-apim/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Flujos de autenticacion API Management
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Flujos de autenticacion API Management.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/flow-auth-apim/

# Flujos de autenticación API Management

En el presente documento se explicarán la arquitectura y flujos asociados a los diferentes mecanismos de autenticación que se maneja para la autenticación de servicios expuestos en API Management Cloud y On Premise. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 08/03/2022 | Versión inicial | Bryan Julca |

## 2. Propósito

En el presente documento se explicarán la arquitectura y flujos asociados a los diferentes mecanismos de autenticación que se maneja para la autenticación de servicios expuestos en API Management Cloud y On Premise 

## 3. API Management Azure

La autenticación que se emplea para consumir los servicios expuestos en el API Management son Oauth 2.0 y existen casos excepcionales donde se utiliza Basic Authenticatión (no recomendable) con previa aprobación del equipo de Seguridad. Los flujos que están presentes en esta nube son: 

#### 3.1 API OAuth (Token AD)

La generación del token que permite interactuar con las API's expuesta en API Management se realiza a través de la herramienta Jenkins. En cada ejecución se generá un nuevo token que tiene tiempo de vida de 1 año. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/TokenAD.png) 

- Las aplicaciones móviles nativas e hibridas se encuentran fuera del alcance. 

###### 3.1.1 Diagramas de procesos

La generación del token asociado a las WebApp que son desplegadas en Blob Storage se realiza de la siguiente manera: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/JenkinsProcessFlowDiagram.png) 

Así mismo el proceso de interacción de las WebApps hacia API Management mediante este tipo de flujo es el siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/ConsumptionTokenADProcessFlowDiagram.png) 

#### 3.2 AD B2C

La generación del token que permite interactuar con las API's expuesta en API Management se realiza a través de la interacción de AD B2C que es un servicio de Azure, el cuál controla los accesos de las cuentas de usuarios internos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/TokenB2C.png) 

Existen 2 tipos de autenticaciónes las cuales son:
* Seguridad

Esta orientado a aplicaciones selfservice como web autogestion
* TI:

Esta orientado a aplicaciones internas como wappe 

###### 3.2.1 Diagramas de procesos

La generación del token asociado a este tipo de aplicaciones se realiza de la siguiente manera: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/OauthB2CProcessFlowDiagram.png) 

- Cuando el tiempo de vida del logeo expire o el token caduque se debe de realizar nuevamente el proceso de logeo. 

## 4. API MAnagement On Premise

La generación del token que permite interactuar con las API's expuesta en API Management se realiza a través de los componentes Functions y Table Storage (gestión de token on premise), los cuales permiten que los microservicios tengan activos los tokens de "access token" que tiene un tiempo de vida de 1 hora y "refresh token" que tiene un tiempo de vida de 30 días. 

- El tiempo que se utilice para ejecutar los functions de tipo "Timmer" deben de ser mejor a lo indicado previamente para no presentar problemas de que el token o refresh token han vencido. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/TokenOnPremise.png) 

###### 4.1 Diagramas de procesos

El diagrama de proceso para la generación de token es el siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/OauthOnPremiseProcessFlowDiagram.png) 

Así mismo el proceso de interacción de los microservicios hacia API Management On Premise mediante este tipo de flujo es el siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/ConsumptionTokenOnPremiseProcessFlowDiagram.png) [Previous
              
              
                Especificacion de consumo APIs en API Management Azure](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/spec-consume-apis-on-apim/) [Next
              
              
                Implementacion de microservicios con gRPC](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/imp-ms-grpc/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Implementacion de microservicios con gRPC
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Implementacion de microservicios con gRPC.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/imp-ms-grpc/

# Implementación de microservicios con gRPC

gRPC es una implementación de llamadas a procedimiento remoto (RPC) diseñado originalmente por Google, de ahí su nombre: g (Google) + RPC. Se emplea en comunicaciones cliente-servidor distribuidas por su eficiencia gracias a la ingeniería de procesos basada en RPC. Este mecanismo permite la comunicación de una forma tan sencilla como si se tratara de una comunicación local entre procesos de una misma máquina. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/05/2022 | Versión inicial | Byan Julca |

## 2. Introducción

En la presente documentación se planteará un ejemplo completo que sirva como base para entender los diferentes tipos de streaming con gRPC, cómo implementarlos en Java con Springboot y probarlos con Postman como Cliente gRPC. 

## 3. Tipos de Streaming con gRPC

De forma muy simplificada gRPC se basa en HTTP/2 y gracias a ello soporta la multiplexación, es decir, es posible enviar información en Streaming de diferentes formas: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_I.jpg) 

- Unaria (1:1): el cliente envía una única solicitud y el servidor devuelve una única respuesta. 
- Streaming del servidor (1:N): el cliente envía una única solicitud y el servidor puede retornar múltiples respuestas, es decir, un flujo de respuesta. 
- Streaming del cliente (N:1): donde el cliente envía múltiples peticiones y el servidor devuelve una única respuesta. 
- Streaming bidireccional (N:M): en la que tanto el cliente como el servidor envían mensajes entre sí de forma simultánea, es decir, sin esperar respuesta del otro lado. 

#### 3.1. Ejemplos del Streaming de datos

A continuación vamos a ejemplificar los diferentes tipos de streaming data con gRPC mediante los siguientes ejemplos de un e-commerce muy sencillo: 

Unaria (1:1) a través de un servicio que retorna un producto por su identificador. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_II.jpg) 

Streaming de servicios (1:N) con un servicio que retorna un stream de productos por nombre del artículo. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_III.jpg) 

Streaming del cliente (N:1) a través de un servicio que genera un pedido a través de un stream de productos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_IV.jpg) 

Streaming bidireccional (N:M) implementando un servicio que actualiza el stock de un producto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_V.jpg) 

## 4. Caso Práctico

Los pasos que vamos a seguir para su construcción son los siguientes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_VI.jpg) 

**1. Definición de los servicios (protobuf):** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_VII.jpg) 

El primer paso de la construcción de nuestros servicios es la definición del archivo descriptor siguiendo el formato [Protocol Buffers](https://developers.google.com/protocol-buffers/). Este archivo contiene tanto las operaciones disponibles como las estructuras de datos. En las estructuras de datos se establecen los nombres y tipos de campos y componentes los mensajes que se envían y se reciben en las llamadas a función remotas. 

En nuestro ejemplo indicamos los 4 servicios que hablamos anteriormente y la estructura de los mensajes. Es importante destacar que en dicha definición aparece la palabra stream del lado cliente o servidor del que queremos hacer la multiplexación. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
```

```
syntax = "proto3";

package store;

import "google/type/date.proto";

option java_multiple_files = true;
option java_package = "com.tdp.grpc.streaming";
option java_outer_classname = "StorProviderProto";
option objc_class_prefix = "RTG";

service StoreProvider {

  rpc unaryStreamingGetProductById(ProductById) returns (Product);

  rpc serverSideStreamingGetProductsByName(ProductsByName) returns (stream Product) {}

  rpc clientSideStreamingCreateOrder(stream Product) returns (Order) {}

  rpc bidirectionalStreamingUpdateStock(stream Stock) returns (stream StockByProduct) {}

}

message ProductById {
   string product_id = 1;
}

message ProductsByName {
   string product_name = 1;
}

message Product {
   string product_id = 1;
   string product_name = 2;
   string product_description = 3;
   double product_price = 4;
}

message Order {
   string order_id = 1;
   google.type.Date order_date = 2;
   string order_status = 3;
   int32 items_number = 4;
   double total_amount = 5;
}

message Stock {
   string product_id = 1;
   string stock_operation = 2;
   int32 items_number = 3;
}

message StockByProduct {
   string product_id = 1;
   string product_name = 2;
   string product_description = 3;
   double product_price = 4;
   int32 items_number = 5;
}

```
|  |  |

**2. Compilación y generación del código (grpc-maven-plugin):** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_VIII.jpg) 

Una vez escrita la definición del servicio hay que generar las clases que sirven como base para realizar la implementación, gRPC ofrece un plugin para maven sin necesidad de instalar ninguna herramienta adicional en el sistema. 

- Creamos nuestro arquetipo Backend en Spring Boot 
- Añadimos las dependencias al pom.xml 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
```

```
       
           io.grpc
           grpc-netty-shaded
           runtime
           ${io.grpc.version}
       
       
           io.grpc
           grpc-protobuf
           ${io.grpc.version}
       
       
           io.grpc
           grpc-stub
           ${io.grpc.version}
       
       
           io.grpc
           grpc-testing
           ${io.grpc.version}
           test
       

```
|  |  |

- Copiamos los ficheros .proto a la ruta /src/main/proto. 
- Por último, generamos las fuentes ejecutando mvn clean install. Esto nos creará los stubs y las funciones a utilizar por nuestro servicio en la carpeta target. 

**3. Implementación de los servicios (java):** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_IX.jpg) 

Una vez generados los artefactos, hay que realizar la implementación del servidor, donde vamos a crear la lógica de negocio de nuestro componente e-commerce. 

- Por una parte, la creación del servidor gRPC que indica el puerto y servicios a levantar. 
- Por otra parte, la implementación de nuestros servicios con la lógica necesaria. 

Es importante entender que en dicha implementación se utilizan las clases generadas en el paso anterior y la utilización de los métodos: 

- onNext() para concatenar mensajes en el stream correspondiente. 
- onComplete() para terminar la llamada HTTP. 

Por último, levantamos nuestro servidor ejecutando: 

`mvn exec:java -Dexec.mainClass=com.paradigma.grpc.streaming.StoreServer` 

## 4. Probando servicios con Postman

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_X.jpg) 

En este caso, en lugar de implementar un cliente que invoque a nuestros servicios vamos a hacer uso de Postman el cual  soporta gRPC y tiene previsto mejorar sus funcionalidades en las siguientes versiones. 

Si importamos en postman nuestro fichero .proto siguiendo el ejemplo podemos probar nuestros servicios: 

*** Unaria (1:1)** 

A través de un servicio que retorna un producto por su identificador. En este caso se envía un mensaje con el identificador de producto y se retorna un único mensaje con el producto, no hay streaming. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XI.png) 

***  Streaming del servidor (1:N)** 

En este ejemplo se busca un producto por su nombre y se retorna una única petición HTTP con 5 mensajes, esto lo determina la lógica de negocio que hemos implementado en nuestro servidor gRPC. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XII.png) 

*** Streaming del cliente (N:1)** 

A través de un servicio que genera un pedido a partir de un stream de productos. Para hacerlo en este caso desde Postman se inicia la petición HTTP a través del botón invoke: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XIII.png) 

Una vez iniciada la comunicación, se van incluyendo los mensajes de cada producto con el botón send, es análogo a lo que por nuestra parte en el servidor hacíamos con el método java onNext(). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XIV.png) 

Se envían la cantidad de productos que queramos enviando cada uno con el botón next y se termina de enviar la petición HTTP con el botón End Streaming, es análogo a lo que hacíamos en nuestro código del servidor con el método onComplete(). 

Siguiendo la lógica de negocio de nuestro servidor, se retorna un único mensaje con el importe total de los productos que se han enviado en los N mensajes de entrada, el total de artículos y la fecha. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XV.png) 

*** Streaming bidireccional (N:M)** 

Implementando un servicio que actualiza el stock de un producto. En nuestra implementación por cada mensaje de streaming de entrada se retorna un mensaje en el streaming de salida con el stock actualizado de un producto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/imp-ms-grpc/gRPC_XVI.png) 

## 5. URL Repositorio de ejemplo:

[URL Repositorio Bitbucket Implementación gRPC Base](https://bitbucket.org/telefonica-peru/ms-genesis-mavenbase-grpc/src/master/) 

## 6. Conclusiones

En el presente Lineamiento de ejemplo hemos visto cómo implementar servicios de streaming en gRPC a través de ejemplos de forma comprensible. 

El streaming es una potente característica que permite a clientes y servidores comunicarse enviando múltiples mensajes a través de una única conexión. Además, los mensajes se reciben en el mismo orden en que fueron enviados, pero cualquiera de las partes puede leer o escribir los mensajes en el orden que desee. [Previous
              
              
                Flujos de autenticacion API Management](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/flow-auth-apim/) [Next
              
              
                Limite de recursos con Kubernetes en OCP](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/limit-resource-aks-ocp/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Limite de recursos con Kubernetes en OCP
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Limite de recursos con Kubernetes en OCP.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/limit-resource-aks-ocp/

# Limite de recursos con Kubernetes en OCP

En el presente documento se tiene como finalidad indicar como limitar el consumo de recursos de las aplicaciones utilizando Kubernetes. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 15/09/2021 | Versión inicial | Bryan Julca |

## 2. Propósito

En el presente documento se tiene como finalidad indicar como limitar el consumo de recursos de las aplicaciones utilizando Kubernetes. 

## 3. Problemática

Kubernetes es un orquestador de aplicaciones. En su mayor parte, orquesta aplicaciones de microservicios. Por ello las aplicaciones que se despliegan en un cluster Kubernetes consumen memoría ram y cpu. 

El problema de no limitar el consumo de recursos radica en que las aplicaciones pueden utilizar más memoria de la que necesitan, es por ello que se utilizan los siguientes objetos de Kuberentes: 

- ResourceQuota 
- LimitRange 
- Deployment 

## 4. ResourceQuota

Proporciona restricciones que limitan el consumo agregado de recursos por namespace. Puede limitar la cantidad de objetos que pueden crearse en un namespace por tipo, así como la cantidad total de recursos de cálculo que pueden consumir los recursos. 

Las propiedades que se utilizan para limitar los recursos son las siguientes: 

| Propiedad | Descripción |
| --- | --- |
`` | persistentvolumeclaims | El número total de recursos de tipo PersistentVolumeClaims, que pueden existir a nivel de namespace. |
`` | configmaps | El número total de recursos de tipo ConfigMaps, que pueden existir a nivel de namespace. |
`` | secrets | El número total de recursos de tipo Secrets, que pueden existir a nivel de namespace. |
`` | services | El número total de recursos de tipo Services, que pueden existir a nivel de namespace. |
`````` | pods | El número total de recursos de tipo Pods, que pueden existir a nivel de namespace. Los pods pueden estar en estado Failed o Succeeded. |
| limits.cpu | La suma de los límites de CPU no puede exceder este valor. |
| limits.memory | La suma de los límites de memoria no puede exceder este valor. |
| requests.cpu | La suma de solicitudes de CPU no puede superar este valor. |
| requests.memory | La suma de solicitudes de memoria no puede exceder este valor. |

Existen más propiedades para realizar la configuración de límite de recursos, pero se han listado las más comunes. Este objeto se define de la siguiente manera: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
```

```
apiVersion: v1
kind: ResourceQuota
metadata:
  name: rq-kb-development
  namespace: development
spec:
  hard:
    persistentvolumeclaims: "10" 
    configmaps: "10" 
    secrets: "10" 
    services: "10"
    pods: "20"      
    limits.cpu: 2000m
    requests.cpu: 1000m         
    limits.memory: 4Gi
    requests.memory: 2Gi

```
|  |  |

## 4. LimitRange

Proporciona restricciones que limitan el consumo de recursos a nivel de `Pod` y `Container` dentro del namespace. Este objeto se define de la siguiente manera: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
```

```
apiVersion: v1
kind: LimitRange
metadata:
  name: lr-kb-development
  namespace: development
spec:
  limits:
  - type: Pod
    max:
      cpu: 1
      memory: 512Mi
    min:
      cpu: 100m
      memory: 256Mi 
  - type: Container
    max:
      cpu: 1 
      memory: 512Mi
    min:
      cpu: 100m
      memory: 256Mi

```
|  |  |

Se puede emplear propiedades por default para que los `Pods` puedan heredar de manera automática dicha configuración utilizando las propiedades `default` y `defaultRequest`, los cuales deben tener los valores de `cpu` y `memory` entre los valores asignados a las propiedades sus correlativos dentro de las propiedades `max` y `min`. 

## 5. Deployment

Una opción adicional es añadirlo a nivel del recurso `Deployment` con la finalidad de que cuando el `Pod` se genere tome estos valores en consideración. La estructura es siguiente manera: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
```

```
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ms-genesis-test
  namespace: test
spec:
  replicas: 1
  strategy:
    type: Recreate
  template:
    metadata:
      labels:
        app: ms-genesis-test
    spec:
      containers:
        - name: ms-genesis-test
          image: acrgenesis.azurecr.io/ms-genesis-test:latest
          imagePullPolicy: Always
          resources:
            limits:
              cpu: 1
              memory: 512Mi
            requests:
              cpu: 100m
              memory: 256Mi
          ports:
            - containerPort: 8080
      imagePullSecrets:
        - name: acr-registry

```
|  |  |

---

# SECCION: Lineamiento > Lineamientos Anteriores > Migracion herramienta de automatización de compilacion
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Migracion herramienta de automatización de compilacion.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/mig-tool-upd/

# Migración herramienta de automatización de compilación

En el presente documento se indicarán los pasos a realizar cuando se utilicen las herramientas de automatización de compilación en versiones iguales o superiores de Gradle 7.X y Maven 3.8.X. Este lineamiento es crucial para lograr descargar las depedendencias necesarias para trabajar con el Framework Genesis. 

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/07/2021 | Versión inicial | Bryan Julca |
| 1.1 | 22/02/2023 | Nueva configuración y conexión a Artifactory | Bryan Julca |

## 2. Propósito

En el presente documento se indicarán los pasos a realizar cuando se utilicen las herramientas de automatización de compilación en versiones iguales o superiores de Gradle 7.X y Maven 3.8.X. Este lineamiento es crucial para lograr descargar las depedendencias necesarias para trabajar con el Framework Genesis. 

## 3. Configuración

a- Gradle 

Para los microservicios que tengan versión superior a 0.1.37 no es necesario realizar alguna modificación debido a que el TdP CLI ya controla la nueva URL de artifactory. 

b- Maven 

1. 

Ingresar al archivo **settings.xml** que se ubica en la siguiente ruta **$HOME/.m2/settings.xml**. 
2. 

Reemplazar y/o adecuar la configuración que cuentan con la siguiente estructura: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
```

```

 xsi:schemaLocation="http://maven.apache.org/SETTINGS/1.1.0 http://maven.apache.org/xsd/settings-1.1.0.xsd" xmlns="http://maven.apache.org/SETTINGS/1.1.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    
        
            {artifactory-username}
            {artifactory-password}
            central
        
        
            {artifactory-username}
            {artifactory-password}
            snapshots
        
    
    
        
            
                
                    
                        false
                    
                    central
                    {artifactory-prod-repository}
                    {artifactory-repository-prod-url}
                
                
                    
                    snapshots
                    {artifactory-dev-repository}
                    {artifactory-repository-dev-url}
                
            
            artifactory
        
    
    
        artifactory
    

```
|  |  |

Detalle de cada propiedad:
* artifactory-username: Usuario para acceder al servidor de Artifactory.
* password-username: Contraseña para acceder al servidor de Artifactory.
* artifactory-prod-repository: Nombre del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: mvn-genesis-prod
* artifactory-repository-prod-url: URL del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: [https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-prod](https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-prod)
* artifactory-dev-repository: Nombre del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: mvn-genesis-dev
* artifactory-repository-dev-url: URL del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: [https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-dev](https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-dev)

1. Validar que se pueda realizar la descarga de las dependencias en el entorno local.

---

# SECCION: Lineamiento > Lineamientos Anteriores > Implementación de Functions App integrados con NewRelic
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Implementación de Functions App integrados con NewRelic.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/int-newrelic-functionapp/

# Implementación de Functions App integrados con NewRelic

New Relic proporciona a los clientes información sobre el rendimiento de su infraestructura, recursos en la nube, contenedores y aplicaciones mediante la incorporación de datos de telemetría en un solo lugar y la entrega de datos procesables a los clientes en tiempo real. 

# 1. Lineamientos para establecer Integración

Se requiere la adopción de New Relic en Functions como herramienta de observabilidad de rendimiento y monitoreo de los recursos utilizados en la implementación de componentes Backend. 

## 1.1. Function App TDP-CLI

Dentro del arquetipo de Function App generado por el TDP-CLI se deben incluir ciertas dependencias y modificaciones en el código fuente del template creado para integrar el Function con New Relic. 

## 1.2. Inclusión nuevas dependencias en archivo de configuración pom.xml (maven) para New Relic:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
    
        com.newrelic.agent.java
        newrelic-agent
        8.6.0
        compile
    

    
        com.newrelic.agent.java
        newrelic-api
        8.6.0
        compile
    

```
|  |  |

## 1.3. Importación de paquetes:

Se debe importar paquete “com.newrelic.api.agent.Trace” en la cabecera de la clase Function Principal. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/int-newrelic-functionapp/Import_Packages.jpg) 

## 1.3. Inclusión etiqueta @Trace en Clase Function Principal:

Se debe incluir Anotación @Trace en el método Principal de la clase Function. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/int-newrelic-functionapp/TraceTag_NewRelic.jpg) 

# 2. URL Proyecto Base Function Repositorio Bitbucket.

Para mayor detalle sobre la información especificada consultar la siguiente dirección del repositorio Base de Function asociado al proyecto "afn-genesis-javabase". 

[URL Proyecto Base Bitbucket branch "new-relic-integration"](https://bitbucket.org/telefonica-peru/afn-genesis-javabase/src/new-relic-integration/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Troubleshooting BdE
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Troubleshooting BdE.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/bde-troubleshooting/

# Troubleshooting BdE

## 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 15/10/2024 | Versión inicial | Alberto Rios |

## 2. Propósito

Este documento se ha realizado con la finalidad de poder encontrar las causas de error en algún paso de un flujo de bus de eventos o ver el estado general del flujo. Dicha búsqueda podríamos realizarlo como se muestra a continuación. 

## 3. Busqueda por New Relic

Con el numero de la transaccion podremos realizar la busqueda en New Relic para poder observar el estado de los pasos del flujo ejecutado ademas de los distintos parametros que viajan por los participantes. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen1.png) *Ejemplo de búsqueda por “tel.numTx”:”1023923”* 

## 4. Buscar por trx_id (id de transacción) en la BD

Por el “orchestrator” para poder visualizar el estado de los pasos del flujo ejecutado 

```
1
```

```
SELECT MSG_ID, MSG_HEADERS, MSG_PAYLOAD, COD_STATUS, TRX_ID, COD_EVENTFLOW, COD_STEPFLOW, FEC_PUBLISHMSG, FEC_INIPROCESSMSG, FEC_FINPROCESSMSG, FEC_REGIS, LOG_ERROR, NUM_RETRY FROM APP_JAZZIT.TEVENT_ORCHESTRATOR TQ WHERE TQ.TRX_ID = 'NUMERO DE TRANSACCION';

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen2.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen3.png) 

Por el “event receiver” para poder visualizar el estado general del flujo 

```
1
```

```
SELECT TRX_ID, TRX_PAYLOAD, COD_TYPEEVENTFLOW, COD_STATUS, FEC_INIPROCESS, FEC_FINPROCESS, FEC_REGIS, TRX_BUSINESSID, LOG_ERROR, DES_CAUSEERROR, TRX_ID_PARENT FROM APP_JAZZIT.TEVENT_RECEIVER TR WHERE TR.TRX_ID = '4446';

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen4.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen5.png) 

## 5. Buscar por tópicos kafka

Buscar en los tópicos los mensajes publicados por el orquestador o los participantes, donde se podrán realizar filtrados por el contenido del mensaje. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen6.png) 

## 6. Buscar en los mismos logs de cada microservicio

Por NUM_TX numero de la transacción 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen7.png) 

*Imagen de los logs de “eventorchestrator”* 

Por MSG_ID 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/bde-troubleshooting/Imagen8.png) 

*Imagen de los logs de “listenercreateorder”* [Previous
              
              
                Implementación de Functions App integrados con NewRelic](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/int-newrelic-functionapp/) [Next
              
              
                Catálogo de errores](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/catalog-error/)

---

# SECCION: Lineamiento > Lineamientos Anteriores > Catálogo de errores
**Ruta original:** `Lineamiento/Lineamientos Anteriores/Catálogo de errores.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/catalog-error/

# Catálogo de errores

## Alcance

El activo es solo para establecer la comunicación entre microservicios que han sido construidos con el framework Genesis. 

## Limitaciones

- Solo se podrá utilizar el activo si la versión del microservicios ha sido construido con la versión 3.2.0 o superior del framework Genesis por su integración nativa con el servicio de catálogo de errores mediante gRPC. 
- El despliegue del catálogo de errores está explicitamente habilitado para AKS (inicialmente). 

## Requisitos

Para que el proceso funcione de manera correcta se debe de mapear 

**Tareas a realizar por Area Ingenieria / Operaciones** 

1. 

El equipo o mesa solicitara la creación de un recurso User Assigned Managed Identity al area de **Operaciones** o **Ingenieria** segun sea el caso. Usar la nomenclatura `MI-$TEAM-storage-cross-$ENVIRONMENT`. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen1.png) 
2. 

Una vez creado el recurso, debe proporcionarse el clientId (del objeto creado) para los siguientes pasos. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen2.png) 
3. 

Ingresar al KeyVault de la mesa y crear un secreto con el nombre `MI-STORAGE-CROSS-CLIENT-ID`. 

*Por ejemplo:* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen4.png) 
4. 

Guardar el clientId del managed identity creado, como secreto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen5.png) 
5. 

Asignar el rol `Storage Table Data Reader` al recurso scgenesisdev, scgenesiscert, scgenesisprod (El ambiente se define de acuerdo a la necesidad de la mesa o equipo). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen6.png) 
6. 

Añadir el recurso creado (Managed Identity) al recurso VMSS de AKS en el grupo de recursos donde se administra. 

Para ello, ir al aks-nodepool, sección security, luego Identity y seleccionar la opción User assigned. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen7.png) 

Dar click en Add y añadir el Managed identity creado en el primer paso. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error/Imagen8.png) 
7. 

Verificar las asociaciones se encuentren correctas  con las siguientes vistas: 

- 

Role Assigments 

![managed-identity-role-assigment-overview](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/managed-identity-role-assigment-overview.png) 

- 

Associated Resources 

![managed-identity-associated-resources-overview](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/managed-identity-associated-resources-overview.png) 

**Tareas a realizar por Equipo o Mesa** 

1. El microservicio **config server** debe de tener habilitada la siguiente opción por entorno en el archivo **devops.properties** 

```
1
2
```

```
{ambiente}.stages.delivery.userManagedIdentity=true
{ambiente}.stages.delivery.managedIdentityRoles=storage-cross

```
|  |  |

2. Redesplegar a nivel del pipeline de Jenkins el microservicio **config-server**

## Arquitectura

Para un entendimiento correcto del activo de catálogo de errores se detallarán los componentes involucrados en la arquitectura: 

![catalog-error-architecture](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/catalog-error-architecture.png) 

- **Secrets Store Container Storage Interface (CSI) Driver:** Controlador CSI del almacén de secretos que se comunica con el proveedor (Azure) para recuperar el contenido secreto del almacén de secretos externo (Vaults) especificado en el recurso personalizado SecretProviderClass. Luego, el volumen se monta en el pod como tmpfs y el contenido secreto se escribe en el volumen. 
- **KeyVault:** Servicios de almacenamiento de datos sensibles, tales como secretos, certificados y llaves. 
- **API Management Azure:** Servicio que permite la integración de diversos sistemas además de añadir cada de seguridad y distribución de carga. Permite carga de certificados para comunicarse con servicios que requieren su envío, por ejemplo: Azure Kubernetes Services. 
- **Azure Kubernetes Services:** Servicio de Kubernetes administrado que permite implementar y administrar aplicaciones en contenedor 
- **Storage Account:** Servicio de almacenamiento de datos, pueden emplear blob, table, queue o files. 

Dentro del servicio de AKS rádica el microservicio catalogerror que está construido en Golang y expone las operaciones mediante el uso de gRPC, por lo que los servicios se comunicarán de manera interna para generar los errores funcionales, técnicos o de seguridad según sea el caso. Así mismo, se está adoptando el concepto de "Passwordless", el cúal consiste en utilizar roles para habilitar la comunicación entre servicios por lo que se usa Managed Identity. 

## Ejecución

### Gen CLI pipeline

Para habilitar la creación del pipeline de **catálogo de errores** y el despliegue del mismo, se deben de seguir estos pasos: 

![jenkins-gencli-golang](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/jenkins-gencli-golang.png) 

1. 

Ingresar a la carpeta **Tools** ubicada en Jenkins a nivel de cada carpeta de la carpeta por entorno. 
2. 

Ubicar el pipeline **pipeline_gencli** e ingresar, así mismo dar clic en el **Build with Parameters**. 
3. 

En la sección **Tipo** elegir **Backend**. 
4. 

Seleccionar la tecnología **Microservice Golan 1.22**. 
5. 

Ingresar el enlace del repositorio del catalogo de errores:
[https://bitbucket.org/telefonica-peru/ms-genesis-catalogerror.git](https://bitbucket.org/telefonica-peru/ms-genesis-catalogerror.git) 
6. 

Validar que el nombre del pipeline haya surgido cambio a nivel del nombre. Por ejemplo: Si me encuentro en trazabilidad debe de figurar "ms-trazabilidad-catalogerror". 
7. 

Ejecutar el pipeline. 
8. 

Ingresar a los logs del pipeline y ubicar las urls de los pipelines del **catálogo de errores** generado 

![jenkins-gencli-golang-log](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/jenkins-gencli-golang-log.png) 

Esto servirá para continuar con la sección 7.2 del documento 

### Catalog error pipeline

1. 

Ingresar a la ruta del pipeline generado en la sección 7.1 o en su defecto **team_env/Backend/ms-team-catalogerror**, así mismo dar clic en el **Build with Parameters**. 
2. 

Ejecutar el pipeline 

NOTA: No se requiere definir ningún parámetro debido a que el proyecto es una plantilla, en la cuál el equipo de Arquitectura Digital gobernará los cambios. En tal sentido, los únicos stages que tendrá el pipeline será **Checkout** y **Delivery** cuando las mesas lo ejecuten. 

![jenkins-catalog-error-app-pipeline](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/jenkins-catalog-error-app-pipeline.png) 

### Pruebas unitarias

Para realizar las pruebas unitarias del catálogo de errores en los microservicios de negocio, se debe de validar lo siguiente: 

1. Validar e incorporar las siguientes dependencias 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
```

```

    io.grpc
    grpc-inprocess

    io.grpc
    grpc-testing
    test

    io.grpc
    grpc-stub

    io.grpc
    grpc-api

```
|  |  |

1. A nivel del plugin **Maven analyzer**, incorporar lo siguiente en la etiqueta **ignoredNonTestScopedDependencies** 

```
1
2
3
```

```
com.tdp.genesis:genesis-spring-error-starter
io.grpc:grpc-api
io.grpc:grpc-stub

```
|  |  |

1. A nivel del código fuente del microservicio, crear la carpeta **config** dentro de la siguiente ruta  **/src/test/java/com/tdp/ms/microservice** o en su defecto la ruta de su preferencia del microservicio. 
2. Crear la clase **GrpcClientConfigurationTest.java** y colocar el siguiente contenido: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
```

```
package com.tdp.ms.microservice.config; // El paquete depende del nombre del microservicio

import static org.mockito.AdditionalAnswers.*;
import static org.mockito.Mockito.*;

import com.tdp.genesis.error.grpc.CatalogErrorGrpc;
import com.tdp.genesis.error.grpc.CatalogErrorGrpc.CatalogErrorBlockingStub;
import com.tdp.genesis.error.grpc.CatalogRequest;
import com.tdp.genesis.error.grpc.CatalogResponse;
import io.grpc.ManagedChannel;
import io.grpc.inprocess.InProcessChannelBuilder;
import io.grpc.inprocess.InProcessServerBuilder;
import io.grpc.stub.StreamObserver;
import io.grpc.testing.GrpcCleanupRule;
import org.junit.Rule;
import org.springframework.boot.test.context.TestConfiguration;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Primary;

@TestConfiguration
public class GrpcClientConfigurationTest {

  @Rule
  public final GrpcCleanupRule grpcCleanup = new GrpcCleanupRule();

  private final CatalogErrorGrpc.CatalogErrorImplBase serviceImpl = mock(CatalogErrorGrpc.CatalogErrorImplBase.class,
      delegatesTo(
          new CatalogErrorGrpc.CatalogErrorImplBase() {
            @Override
            public void getDetailError(CatalogRequest request, StreamObserver<CatalogResponse> responseObserver) {
              CatalogResponse response = null;
              if (request.getErrorCode().equalsIgnoreCase("SVR1000")) { // En esta condiicional añadir los errores que su microservicio necesita controlar
                response = CatalogResponse.newBuilder()
                    .setExceptionId("SVR1000")
                    .setUserMessage("Generic Server Fault")
                    .setExceptionText("Generic Server Error: %s")
                    .setMoreInfo(
                        "There was a problem in the Service Providers network that prevented to carry out the request.")
                    .setHttpStatus("500")
                    .build();
              } else {
                response = CatalogResponse.newBuilder()
                    .setExceptionId("SVC1006")
                    .setUserMessage("Non Existent Resource ID")
                    .setExceptionText("Resource %s does not exist")
                    .setMoreInfo(
                        "Reference to a resource identifier which does not exist in the collection/repository referred (e.g.: invalid Id)")
                    .setHttpStatus("404")
                    .build();
              }
              responseObserver.onNext(response);
              responseObserver.onCompleted();
            }
          }));

  @Bean
  @Primary
  public ManagedChannel createChannelTest() throws Exception {
    String serverName = InProcessServerBuilder.generateName();
    grpcCleanup
        .register(InProcessServerBuilder
            .forName(serverName)
            .directExecutor()
            .addService(serviceImpl)
            .build()
            .start());
    return grpcCleanup
        .register(InProcessChannelBuilder
            .forName(serverName)
            .directExecutor()
            .build());
  }

  @Bean
  @Primary
  public CatalogErrorBlockingStub catalogErrorBlockingStubTest(ManagedChannel createChannelTest) {
    return CatalogErrorGrpc.newBlockingStub(createChannelTest);
  }

}

```
|  |  |

1. En la clase controladora o controller añadir la siguiente anotación a nivel del nombre de la clase: 

```
1
```

```
@ContextConfiguration(classes = { GrpcClientConfigurationTest.class })

```
|  |  |

Esto permitirá que reconozca la configuración mockeada del servicio gRPC durante la ejecución de las pruebas unitarias. 

### Archivo configuración (cfg)

Para configurar correctamente los archivos de propiedades (yaml) en los repositorios cfg-{equipo}-{ambiente}: 

1. Ingresar al archivo de propiedades del microservicio 
2. Añadir las siguientes propiedades: 

```
1
2
3
4
5
6
7
8
```

```
genesis:
  catalog-error:
    url: dns:///ms-{equipo}-catalogerror-svc.genesis.svc.cluster.local:50051
    idle-timeout: 300
    keep-alive-time: 30
    keep-alive-timeout: 5
    max-retry-attemps: 3
    load-balancing-policy: round_robin

```
|  |  |

En caso se requiera cambiar las configuraciones por defecto, este es la descripción para cada propiedad: 

- **url:** Define la URL del servicio gRPC al cual se va a conectar el cliente, utiliza el esquema DNS para balanceo de carga entre múltiples instancias del catálogo de errores. 
- **idle-timeout:** Especifica el tiempo en segundos que una conexión gRPC puede permanecer inactiva (sin recibir ni enviar solicitudes) antes de cerrarse automáticamente. 
- **keep-alive-time:** Define el intervalo de tiempo en segundos que debe esperar el cliente gRPC antes de enviar un mensaje **keep-alive** en una conexión inactiva para verificar si el servidor sigue activo. 
- **keep-alive-timeout:** Establece el tiempo en segundos que el cliente gRPC esperará una respuesta al mensaje **keep-alive** 
- **max-retry-attemps:** Define el número máximo de intentos de reintento en caso de fallos temporales (como desconexiones o fallas transitorias en el servicio). 
- **load-balancing-policy:** Especifica la política de balanceo de carga que usará el cliente gRPC para distribuir las solicitudes entre las diferentes instancias del servidor disponibles. 

## Consideraciones

- La aplicación cuenta con una funionalidad de actualización de información del catálogo de errores cada 24 horas, esta sincronización se realiza mediante Managed Identity y obtener la información del Table Storage de Genesis. 
- Los microservicios que empleen este nuevo sistema asociado al framework Genesis 3.2.0 deberán de simular en su totalidad las pruebas unitarias para que funcione de manera correcta el servicio durante la instalación, de lo contrario el pipeline fallará. 
- Para levantar un microservicio de manera local que emple el framework 3.2.0, deben optar por hacer un `port-forward` del catálogo de errores del cluster o simular un servidor grpc para que no presenten problemas al iniciar el microservicio. 
[Previous
              
              
                Troubleshooting BdE](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/guideline-ant/bde-troubleshooting/) [Next
              
              
                Migración multiframework Genesis 3.3.0](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/migration-3.3.0/)

---

# SECCION: Lineamiento > Genesis Framework > Migración multiframework Genesis 3.3.0
**Ruta original:** `Lineamiento/Genesis Framework/Migración multiframework Genesis 3.3.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/migration-3.3.0/

# Migración multiframework Genesis 3.3.0

## Guía de migración del multiframework Genesis versión 3.1.0 o 3.2.0 a la 3.3.0

### Requisito

Tener instalada la nueva versión de TdP-cli que a la fecha de creación del presente documento es 1.2.0 

1. 

Abrir la consola y ejecutar el siguiente comando:
    

```
1
```

```
npm install -g @tdp/tdp-cli@latest

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_10.png)

2. 

Una vez instalado, se puede generar un arquetipo con la versión nueva del tdp-cli. 

2.1. Ejecutar el comando 
  

```
1
```

```
tdp

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_8.png)

2.2. Seleccionar según la opción que se requiera crear, para este caso seleccionamos tdp microservice. 

2.3. Seleccionar la arquitectura del microservicio, para el ejemplo se selecciona MVC. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_4.png) 

2.4. Seleccionar la organización del proyecto. Para el ejemplo se selecciona Genesis. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_1.png) 

2.5. Ingresar el nombre del servicio. Para el ejemplo ingresamos mavenbase: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_14.png) 

2.6. Se verifica la creación con éxito: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_12.png) 

2.7. Si el microservicio es nuevo no es necesario migrar ningún archivo, solo trabajar sobre el mismo creado. Caso contrario, seguir los siguientes pasos. 
3. 

Actualizar microservicio existente 

3.1. Luego de crear el proyecto en la versión 3.3.0, ingresar al repositorio del microservicio existente y crear una rama con la versión 3.3.0 

Por ejemplo, en nuestro microservicio de ejemplo tenemos la rama owasp que aun se mantiene con la version del multiframework genesis 3.1.0 y deseamos migrar a la version 3.3.0. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_9.png) 

3.2. Clonar la rama localmente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_5.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_2.png) 

3.3. Verificar el Branch sea el correcto 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_15.png) 

3.4. Copiar todos los archivos del arquetipo recién generado (en versión 3.3.0) a la carpeta en donde se encuentra el proyecto que se requiere actualizar. Corroborar la estructura de archivos sea correcta. 

3.5. Subir los cambios a la rama recién creada (En el ejemplo es feature/owasp-3.3.0) 

Comandos:
  

```
1
2
3
4
5
```

```
git add .

git commit -m “Actualizacion framework genesis 3.3.0”

git push

```
|  |  |

3.6. Verificar en el repositorio la carga se haya realizado correctamente 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_11.png) 

3.7. Ejecutar git status para verificar que archivos han cambiado: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_7.png) 

3.8. Crear un pull request para verificar los archivos que se han modificado. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_6.png) 

3.9. Seleccionar la opción “Merge commit” 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_3.png) 

3.10. Verificar todas las dependencias y actualizaciones. De ser necesario, actualizar manualmente las dependencias que se necesiten para ejecutar el microservicio. 

3.11. Verificar el merged sea correcto, asi como si es necesario brindar una aprobación adicional. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/migration-3.3.0/image_13.png) 
[Previous
              
              
                Catálogo de errores](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/catalog-error/) [Next
              
              
                Actualizacion de dependencias multiframework Genesis 3.3.0](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/update-dependencies-genesis3.3.0/)

---

# SECCION: Lineamiento > Genesis Framework > Actualizacion de dependencias multiframework Genesis 3.3.0
**Ruta original:** `Lineamiento/Genesis Framework/Actualizacion de dependencias multiframework Genesis 3.3.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/update-dependencies-genesis3.3.0/

# Actualizacion de dependencias multiframework Genesis 3.3.0

## Actualización de dependencias del multiframework Genesis 3.3.0

### 🎯 Objetivo:

- Eliminar vulnerabilidades reportadas en versiones anteriores. 
- Alinear el proyecto con Spring Boot 3.3.12, Java 21 y Maven 3.9.9. 

### BOM

[📦 Dependencias BOM](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-bom/) 

[🔧 Plugins y dependencias de Parent-Spring](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-parent-spring/) 

[🧱 Plugins del POM raíz](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-principal/) 

### Multiframework Genesis

[📦 Dependencias POM raiz](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-principal/) 

[☕ Dependencias Genesis Audit](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-audit/) 

[☕ Dependencias Genesis Core](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-core/) 

[☕ Dependencias Genesis Spring](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring/) 

- 

*Modulos Genesis Spring* 

  - [📁 Módulo: genesis-spring-configserver](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-configserver/) 

  - [📁 Módulo: genesis-spring-core](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-core/) 

  - [📁 Módulo: genesis-spring-starters](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-starters/) 

  - 

*Sub - Modulos Genesis Spring Starters* 

    - [🔎 Módulo: genesis-spring-audit-starter](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-audit-starter/) 

    - [❗ Módulo: genesis-spring-error-starter](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-error-starter/) 

    - [🔐 Módulo: genesis-spring-tokenonpremise-starter](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-tokenonpremise-starter/) 

    - [🌐 Módulo: genesis-spring-web-starter](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-web-starter/) 

    - [🔌 Módulo: genesis-spring-webclient-starter](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-webclient-starter/) 

- [📡 Módulo: genesis-spring-ws](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-spring-ws/) 

[📊 Jacoco Agregator](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-fr-genesis-jacoco-agregator/) 

### TdP: Cli-Genesis-Generico

[🛠️ Dependencias Cli-Genesis-Generico](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/dependencies-multiframework-genesis/dependencies-cli-genesis-generico/)

---

# SECCION: Lineamiento > Tdp Cli > Migración Functions a Java 21
**Ruta original:** `Lineamiento/Tdp Cli/Migración Functions a Java 21.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/tdp-cli/httptrigger-functions/migration-java21/

# Migración de Java 17 a Java 21 y Actualización de Dependencias en Proyecto Azure Functions

## Objetivo

Actualizar el entorno del proyecto `afn-genesis-javatest` para alinearse con las versiones más recientes y soportadas por **Azure Functions**, mejorar la compatibilidad, seguridad, rendimiento y mantenimiento del código base, así como eliminar alertas de vulnerabilidades en dependencias clave. 

## Cambios principales

### 1. Migración de Java 17 → Java 21

| Configuración | Antes | Ahora |
| --- | --- | --- |
`` |  | 17 | 21 |
`` `` | Azure Runtime | "~3" | "~4" |
| Maven Enforcer Java rule | 17 | 21 |

#### Justificación:

- **Java 21** es **LTS (Long-Term Support)** y recomendado por Microsoft para proyectos nuevos en Azure Functions. 
- Permite usar nuevas características del lenguaje (como records, pattern matching, virtual threads). 
- Compatible con el runtime `~4` de Azure Functions y herramientas actuales como Maven `3.9.x`. 

### 2. Actualización de dependencias clave

| Dependencia | Versión Anterior | Versión Nueva | Motivo |
| --- | --- | --- | --- |
`` | azure-functions-java-library | 2.0.1 | 3.1.0 | Última estable, mejora integración con Azure y reduce alertas |
`` | junit-jupiter | 5.8.0 | 5.12.2 | Soporte para Java 21, corrección de bugs |
`` | mockito-core | 4.8.0 | 5.17.0 | Mejoras en mockeo y compatibilidad |
`` | checkstyle | 8.45 | 10.23.1 | Mejoras en análisis estático de código |
`` | azure-functions-maven-plugin | 1.8.0 | 1.37.1 | Mejoras en build y deploy de Functions |
`` | maven-compiler-plugin | 3.8.1 | 3.14.0 | Soporte completo para Java 21 |
`` | maven-surefire-plugin | 3.0.0-M7 | 3.2.5 | Mejoras en ejecución de tests con JUnit 5 |
`` | maven-clean-plugin | 3.2.0 | 3.4.1 | Mantenimiento y mejoras internas |
`` | jacoco-maven-plugin | 0.8.8 | 0.8.13 | Reportes de cobertura más precisos y compatibles |
`` | spotbugs-maven-plugin | 4.7.3.0 | 4.9.3.0 | Análisis de bugs actualizado |
`` | maven-site-plugin | 3.12.0 | 3.13.0 | Soporte de nuevas propiedades |

### 3. Configuración de entorno `.vscode/settings.json`

| Clave | Valor Anterior | Valor Actual |
| --- | --- | --- |
`` `` `` | azureFunctions.projectRuntime | "~3" | "~4" |

#### Justificación:

- El runtime `~4` es requerido para el uso de Java 21 en Azure Functions. 
- Permite mejoras en ejecución, soporte a extension bundles nuevos y seguridad. 

### 4. Beneficios en seguridad y mantenibilidad

- Se redujeron alertas generadas por OWASP Dependency Check relacionadas con:

  - `azure-functions-java-core-library` 
  - versiones antiguas de `mockito`, `junit`, y `checkstyle`. 

- Se alinearon versiones de plugins Maven con lo recomendado por la [Apache Maven Plugin Portal](https://maven.apache.org/plugins/). 
- Mayor compatibilidad con entornos CI/CD modernos. 

### 5. Pasos para la migración

Se recomienda descargar un nuevo arquetipo y sobreescribir aqui las dependencias y recursos propios de la funcion, para ello 

- 

Ingresar al tdp-cli, mediante cmd. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen1.png) 

- 

Seleccionar la organización del proyecto (Para el ejemplo seleccionamos Genesis) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen2.png) 

- 

Indicar el nombre de la funcion (para el ejemplo testfn) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen3.png) 

- 

Verificar la creacion del arquetipo de la función 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen4.png) 

- 

Verificar se cuente con las versiones actualizadas de java y las demas dependencias. Añadir en el pom las dependencias y recursos necesarios  del propio proyecto 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen5.png) 

- 

Ejecutar el comando `mvn clean package` para limpiar el proyecto y compular el codigo fuente correctamente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen6.png) 

- 

Ejecutar el comando `mvn azure-functions:run` 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen7.png) 

- 

Verificar la ejecucion de la funcion. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/tdp-cli/httptrigger-functions/Imagen8.png) 

Cualquier consulta o soporte no dude en comunicarse con el area AD. Quedamos a disposición. 
[Previous
              
              
                Actualizacion de dependencias multiframework Genesis 3.3.0](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/genesis-framework/update-dependencies-genesis3.3.0/) [Next
              
              
                Guía para el uso de la herramienta Podman y como descargar imagenes desde un ACR](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/tools/how-to-use-podman/)

---

# SECCION: Herramientas > Guía para el uso de la herramienta Podman y como descargar imagenes desde un ACR
**Ruta original:** `Herramientas/Guía para el uso de la herramienta Podman y como descargar imagenes desde un ACR.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/tools/how-to-use-podman/

# Guía para el uso de la herramienta Podman y como descargar imagenes desde un ACR

## Requisitos

1. 

Instalar podman desde la ruta:
    [https://podman-desktop.io/downloads](https://podman-desktop.io/downloads) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen1.png) 
2. 

Instalar wsl:
    

```
1
```

```
wsl --install

```
|  |  |

3. 

Reiniciar la pc o laptop para tomar los cambios. 
4. 

Iniciar podman en cmd:
    

```
1
2
```

```
podman init
podman start

```
|  |  |

5. Loguearse correctamente con az login:
    

```
1
```

```
az login

```
|  |  |

### Pasos para descargar la imagen:

1. 

Seleccionar la suscripción de la cual se obtendrá la imagen. Para el ejemplo se selecciona Audiokeeper: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen2.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen3.png) 
2. 

🔍 Tomar los datos de la imagen a descargar (Para el ejemplo se tomara la imagen img-audiokeeper-masivo:v1): 

* **Registry**: `acraudiokeeperdev.azurecr.io` 

* **Imagen**: `img-audiokeeper-masivo` 

* **Tag**: `v1` 
3. 

Se debe obtener las credenciales del acr, para ello ejecutar el siguiente comando:
    

```
1
```

```
az acr credential show --name acraudiokeeperdev

```
|  |  |

4. 

Se obtiene un listado similar a: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen4.png) 
5. 

Loguearse al acr, según el password obtenido, para ello ejecutar el siguiente comando:
    

```
1
```

```
podman login acraudiokeeperdev.azurecr.io -u acraudiokeeperdev -p [aquí debe reemplazar el valor del password, obtenido líneas anteriores, sin las comillas]

```
|  |  |

6. 

Una vez logueado, realizar un pull de la imagen a descargar:
    

```
1
```

```
podman pull acraudiokeeperdev.azurecr.io/img-audiokeeper-masivo:v1

```
|  |  |

7. 

Guardar la imagen de manera local:
    

```
1
```

```
podman save --output img-audiokeeper.tar acraudiokeeperdev.azurecr.io/img-audiokeeper-masivo:v1

```
|  |  |

8. 

Extraer los archivos:
    

```
1
```

```
tar -xvf img-audiokeeper.tar

```
|  |  |

9. 

Buscar en la imagen el app.jar (Si se trata de una aplicación y se quieren verificar algunos archivos como el application.yaml, las clases entre otros)
    

```
1
```

```
dir /s app.jar

```
|  |  |

10. 

Si no arroja ningún resultado, buscar manualmente en las carpetas, tratando de ubicar una ruta application/app.jar: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen5.png) 

Para este ejemplo, se ubico en la ruta C:\Users\ldygo\AppData\Local\Temp\d4a15eaf-ab73-4143-aa1f-4c767418272c_aca-audiokeeper.tar.aca-audiokeeper.tar\3a1e0b2c0dd74ee7f2dc6103e545ad1fdbad88ff8a338639d7c6dd1149a5187b.tar\application 
11. 

Una vez ubicado el jar, extraerlo y pasarlo a formato zip (Solo cambiar la extensión de jar a zip): 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen6.png) 
12. 

Extraer el app.zip y ubicar lo requerido en la carpeta app. Para nuestro ejemplo, se buscaba el application.properties, que se ubico en la ruta ..\application\app\BOOT-INF\classes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/how-to-use-podman/Imagen7.png) 

*Cualquier consulta o informacion adicional, no dude en contactarse con el area de AD. Gracias!* 
[Previous
              
              
                Migración Functions a Java 21](https://backstage.genesiswebapps.net/docs/default/component/integration/guideline/tdp-cli/httptrigger-functions/migration-java21/) [Next
              
              
                Vista general](https://backstage.genesiswebapps.net/docs/default/component/integration/adrs/overview/)

---

# SECCION: Architecture Decision Records (ADRs) > Vista general
**Ruta original:** `Architecture Decision Records (ADRs)/Vista general.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration/adrs/overview/

# Vista general

son documentos breves y estructurados que registran decisiones arquitectónicas clave tomadas en un proyecto. Cada ADR detalla una decisión específica, sus razones, las opciones consideradas, los factores de contexto, y las implicaciones a futuro. Esto facilita el seguimiento de cómo y por qué se tomaron ciertas decisiones arquitectónicas, incluyendo las alternativas descartadas y el impacto de la elección. 

Es fundamental adoptarlo debido a que aportan lo siguiente: 

- Documentación clara y accesible: Facilita que todos los miembros del equipo, actuales y futuros, comprendan las decisiones arquitectónicas y sus fundamentos, sin necesidad de largos procesos de investigación. 
- Historial de decisiones: Proporciona un registro histórico que ayuda a entender el contexto y los motivos detrás de cada decisión, lo cual es útil cuando surgen problemas o es necesario evaluar si una decisión sigue siendo válida. 
- Colaboración y transparencia: Promueve la comunicación abierta y el consenso entre los equipos al documentar no solo la decisión, sino también las opciones discutidas. 
- Facilita cambios y mejoras: Al tener un registro estructurado, es más sencillo modificar o revertir decisiones de forma informada si cambian las circunstancias del proyecto.

---

# SECCION: Otros > TdP Backstage  integration
**Ruta original:** `Otros/TdP Backstage  integration.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/integration

# Integración

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a interconectar los sistemas, aplicaciones, datos y procesos de una empresa de manera eficiente. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión de arquitectura de integración y sus siguientes pasos. 

## Documentación

Brinda información sobre la evolución del framework core de los servicios así como su adopción a diversas arquitecturas de desarrollo de software. 

## Lineamiento

Definición de estándares y guías para cubrir la interconexión entre sistemas cloud y on premise.