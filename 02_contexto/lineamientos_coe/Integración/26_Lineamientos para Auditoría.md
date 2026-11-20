---
title: "Lineamientos para Auditoría"
module: "Integración"
source_html: "26.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamientos para Auditoría[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

Un desafío a afrontar las arquitecturas de microservicios es garantizar la visibilidad de las acciones de los usuarios y procesos. Para lograrlo el framework se espera implementar herramientas y lineamientos de auditorías para observar las actividades de interés en los sistemas de Telefónica.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 10/03/2022 | Versión inicial | Arnoldo Gásperi |
|  |  |  |  |
|  |  |  |  |

## 2. Propósito[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

Un desafío a afrontar las arquitecturas de microservicios es garantizar la visibilidad de las acciones de los usuarios y procesos. Para lograrlo el framework se espera implementar herramientas y lineamientos de auditorías para observar las actividades de interés en los sistemas de Telefónica.

## 3. ¿Qué es la auditoría de microservicios?[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

En las arquitecturas de microservicios que pueden tener cientos de servicios distribuidos, es un desafío garantizar la visibilidad de las acciones de los usuarios en cada servicio y poder obtener una buena visión general de todos los servicios a nivel organizacional. Para ayudar a hacer cumplir las políticas de seguridad, es importante auditar tanto el acceso a los recursos como las actividades que conducen a cambios en el sistema.

Los cambios deben ser rastreados en el nivel de servicio individual así como en todos los servicios que se ejecutan en el sistema más amplio. Por lo general, los cambios ocurren con frecuencia en las arquitecturas de microservicios, lo que hace que los cambios de auditoría sean aún más importantes. Esta sección examina los servicios y características clave que el framework Génesis pueden ayudarlo a auditar su arquitectura de microservicios.

## 4. Arquitectura Génesis para auditoría[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

Dado que el Framework Génesis se utilizará en diversos procesos de negocio de Telefónica se debe contar con un proceso de auditoría que sea eficiente y legible para los diversos entes que lo puedan usar. Con el fin de soportar este proceso en la arquitectura de microservicios se ha diseñado un grupo de componentes incluidos en nuestro framework. En el siguiente diagrama podemos ver los elementos contruidos e incluídos en el Génesis:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/audit-guideline/GenesisAudit.png)

- **genesis-starter-web**: actualmente se encarga de escribir todas las trazas de auditoria del response en las interacciones realizadas con el microservicio. Para lograrlo se genera y registra como log en el pod donde se ejecuta el microservicio. Estas implementaciones de auditoría se irán moviendo a los nuevos componentes de auditoría.
- **genesis-audit**: nuevo módulo que centralizará el core para procesar y generar los elementos de auditoría así como la implementación para su envío a Humio para la recolección de auditoría.
- **genesis-audit-humio**: starter para la configuración y envío de la metadata de auditoría a Humio según la estructura definida en el framework Génesis.
- **genesis-audit-humio**: starter para la configuración y envío de la metadata de auditoría a Humio según la estructura definida en para el equipo de integración.

## 5. Metadata para la Auditoria[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

Las clases de metadata para el proceso de auditoría contienen la información que se va a presentar en el destino específico. Recolectando información del equipo de TdP, se ha diseñado una estructura de datos que contiene información relevante de auditoria.

Dado que dentro del Framework Génesis se utilizarán diversos procesos de negocio de Telefónica se debe contar con un proceso de auditoría que sea eficiente y legible para las diversas fuentes (Incluyendo la de un operador). Con el fin de soportar este proceso con nuestra arquitectura de microservicios, diseñamos un componente y lo incluimos en nuestro framework. Los campos que se añaden son los siguientes:

- serviceId: Identificador UUID del aplicativo que interactua con el microservicio, dato enviado por el cliente en el header UNICA-ServiceId.
- application: Nombre del aplicativo que interactua con el microservicio, dato enviado por el cliente en el header UNICA-Application.
- pid: Identificador UUID generado por el cliente que consume el microservicio, dato enviado por el cliente en el header UNICA-PID.
- user: Identificador del usuario, dato enviado por el cliente en el header UNICA-User.
- datetime: Momento de tiempo de finalización de la transacción (Incluye finalización excepcional) en el formato YYYY/mm/dd HH

![🇲🇲](https://cdnjs.cloudflare.com/ajax/libs/emojione/2.2.7/assets/svg/1f1f2-1f1f2.svg)

ss UTC. 
- serviceName: Nombre del microservicio que registra la auditoria.
- message: Mensaje a auditar.
- operationName: Operación o verbo HTTP de la invocación del microservicio.
- type: Tipo de mensaje de auditoria.
- messageId: Identificador único de auditoria por invocación al microservicio.
- domain: Plataforma en la que se ejecuta el microservicio.
- additionaldata: Objeto genérico para el envío de información que no puede ser estructurada en los campos anteriores.

#### 6. Metadata para la Auditoria de Integración[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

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

## 7. Implementación del envío de la auditoría a Humio[](26_Lineamientos%20para%20Auditor%C3%ADa.md)

En aquellos microservicios en los cuales se van a desear trazar o enviar auditorías se puede seguir los siguientes pasos:

Modificaciones en el pom.xml

- Colocar la versión de Génesis 1.5.4 o superior

```
```

```
```

| 1 | <version>1.5.4-SNAPSHOT</version> |
| --- | --- |

- Agregamos las dependencias para la auditoría

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | <dependency>             <groupId>com.tdp.genesis.core.audit</groupId>             <artifactId>genesis-audit</artifactId>         </dependency>          <dependency>             <groupId>com.tdp.genesis.starter.audit.humio</groupId>             <artifactId>genesis-starter-humio</artifactId>         </dependency> |
| --- | --- |

- Si se va a utilizar la metadata de la mesa de integración se reemplazará la librería genesis-starter-humio por la dependencia genesis-starter-humio-integracion

```
```

```
```

| 1 2 3 4 5 | <dependency>             <groupId>com.tdp.genesis.starter.audit.humio.integracion</groupId>             <artifactId>genesis-starter-humio-integracion</artifactId>             <version>1.5.4-SNAPSHOT</version>         </dependency> |
| --- | --- |

- Motivado a que será necesario hacer un mock de la clase Génesis PropertyResolver se agrega la dependencia de mockito.

```
```

```
```

| 1 2 3 4 5 | <dependency>             <groupId>org.mockito</groupId>             <artifactId>mockito-core</artifactId>             <scope>test</scope>         </dependency> |
| --- | --- |

En la clase de pruebas del contexto agregamos el mock de la clase PropertyResolver.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | @BeforeAll     public static void setUp() {         preparePropertyResolverForPropertyUtils();     }       @Test      public void contextLoads() {      }          HumioApplication.main(new String[] {});      private static void preparePropertyResolverForPropertyUtils() {         PropertyResolver resolver = mock(PropertyResolver.class);         when(resolver.getProperty(eq("spring.application.name"))).thenReturn("applicationCode");         PropertyUtils.setResolver(resolver);     } |
| --- | --- |

Agregamos los campos para la configuración de la auditoría, Ej.:

application.yml

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | application:   genesis:     audit:       enabled: true       sender:         channel: test         connecttimeout: 4000         enabled: true         endpoint: https://cloud.community.humio.com:443/api/v1/ingest/hec         readtimeout: 2000         token: aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa |
| --- | --- |

- application.genesis.audit.enabled: true o false para activar o desactivar las trazas de auditorías.
- application.genesis.audit.sender.enabled: true o false para activar o desactivar el envío de las trazas de auditorías.
- application.genesis.audit.sender.channel: nombre del canal o dominio al que pertenece el microservicio que genera la auditoría.
- application.genesis.audit.sender.connecttimeout: tiempo en milisegundo para expirar la conexión por timeout.
- application.genesis.audit.sender.readtimeout: tiempo en milisegundo para expirar la lectura por timeout.
- application.genesis.audit.sender.endpoint: endpoint al que será enviada la auditoría.
- application.genesis.audit.sender.token: token de seguridad para autorizar la ingesta de la auditoría.
