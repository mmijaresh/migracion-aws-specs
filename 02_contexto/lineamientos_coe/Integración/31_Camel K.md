---
title: "Camel K"
module: "Integración"
source_html: "31.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Camel K[](31_Camel%20K.md)

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de microservicios o serverless utilizando Apache Camel K. Un framework destinado para la construcción de soluciones de integración ligeros con aplicaciones java que se ejecutan de forma nativa en Kubernetes.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](31_Camel%20K.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 04/10/2022 | Versión inicial | Arnoldo Gásperi |
| 1.1 | 30/11/2022 | Se agrega el lineamiento para Kamelets | Arnoldo Gásperi |

## 2. Propósito[](31_Camel%20K.md)

En el presente documento se describirán los diferentes lineamientos y activos de arquitectura para el desarrollo de microservicios o serverless utilizando Apache Camel K. Un framework destinado para la construcción de soluciones de integración ligeros con aplicaciones java que se ejecutan de forma nativa en Kubernetes.

## 3. Overview Camel K[](31_Camel%20K.md)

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
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | // camel-k: dependency=mvn:org.my:application:1.0 (1)  import org.apache.camel.builder.RouteBuilder;  public class Hello extends RouteBuilder {   @Override   public void configure() throws Exception {        from("timer:java?period=1000")         .bean(org.my.BusinessLogic) (2)         .log("${body}");    } } |
| --- | --- |

* (1) El modelo importa la librería de maven.
* (2) Uso de una clase de lógica empresarial de la librería externa.

Los archivos fuentes pueden contener hooks de modelado usando Camel DSL que es un lenguaje que permite configurar el comportamiento del Camel Routing Engine.

## 4. Arquetipo del proyecto Camel K[](31_Camel%20K.md)

Para facilitar y acelerar la adaptación de soluciones con Camel K se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología.

Esta arquitectura plantea los siguientes componentes:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Arquetipo-CamelK.png)

*Arquetipo básico para Camel K – Genesis*

- (1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue.
    - config.properties: archivo para las propiedades de configuración a ser utilizada por el microservicio o el serverless.
    - devops.properties

- (2) Carpeta con el código fuente de la aplicación

- (3) Archivos de configuración del repositorio git y documentación del proyecto.

#### 4.1 Configuración DevOps y despliegue[](31_Camel%20K.md)

- devops.properties

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-devops-properties.png)

En este archivo podemos visualizar que hasta el momento que para los tres ambientes el job solo tiene un solo Stage, llamado kamel. El cual consiste en ejecutar con el operador kamel el archivo fuente de la aplicación.

Adicionalmente tenemos los siguiente campos disponibles para configuración por ambiente:

```
```

```
```

| 1 2 3 4 5 6 | * name: Nombre del servicio, por defecto este valor se establece con el TDP-CLI. * property: Ruta del archivo de propiedades. Valor recomendado: cfg/config.properties * env: Variable que identifica el ambiente de ejecución. Se recomienda no modificarlo. * open-api: Ruta del archivo con la especificación del API con OpenApi. Valor recomendado: cfg/openapi.yaml * label: Variable que identifica el equipo de ejecución. Se recomienda no modificarlo. * annotation: No modificar. |
| --- | --- |

#### 4.2 Lenguajes de programación[](31_Camel%20K.md)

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

#### 4.3 Repositorio y documentación[](31_Camel%20K.md)

Para la configuración del repositorio git encontraremos los archivos habituales:

- .gitignore
- .gitattributes

En el caso de la documentación se tiene los siguientes archivos:

- README.md
- RELEASE.md

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/CamelK-GitAndDocumentation.png)

## 5. TDP-CLI[](31_Camel%20K.md)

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

## 6. Kamelets[](31_Camel%20K.md)

Kamelets (**Kamel** route snipp**ets**) permite a las aplicaciones Camel conectarse a sistemas externos a través de una interfaz simplificada, ocultando todos los detalles de bajo nivel sobre cómo se implementan esas conexiones. En otras palabras los Kamelets son plantillas de rutas, por lo que pueden ser bastante complejas.

Al estar construido en Camel DSL puro, los Kamelets pueden incorporar toda la lógica que permite consumir o alimentar datos de SaaS públicos o sistemas empresariales y solo exponer a los usuarios finales una interfaz limpia que describre los parámetros esperados, entrada y salida. como una especificación OpenAPI.

Los Kamelets pueden ser instalados en un namespace de Kubernetes y una vez instalado puede ser usado por cualquier integración en ese namespace.

#### 6.1 Arquetipo del proyecto Kamelet[](31_Camel%20K.md)

Para facilitar la implementación de un Kamelet K se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología.

Esta arquitectura plantea los siguientes componentes:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Arquetipo-Kamelet.png)

*Arquetipo básico para Camel K – Genesis*

- (1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue.
    - devops.properties

- (2) Carpeta con el código fuente de la ruta del Kamelet

- (3) Archivos de configuración del repositorio git y documentación del proyecto.

#### 6.2 Configuración DevOps[](31_Camel%20K.md)

- devops.properties

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Kamelet-devops-properties.png)

En este archivo podemos visualizar que hasta el momento que para los tres ambientes el job solo tiene un solo Stage, llamado delivery. El cual consiste en instalar el Kamelet como un objeto de Kubernetes.

Adicionalmente tenemos los siguiente campos disponibles para configuración por ambiente:

```
```

```
```

| 1 | * env: Variable que identifica el ambiente de ejecución. Se recomienda no modificarlo. |
| --- | --- |

#### 6.3 Lenguajes de programación[](31_Camel%20K.md)

A diferencia de Camel-K los Kamelets solo pueden ser implementados con el lenguaje YAML.

#### 6.4 Repositorio y documentación[](31_Camel%20K.md)

Para la configuración del repositorio git encontraremos los archivos habituales:

- .gitignore
- .gitattributes

En el caso de la documentación se tiene los siguientes archivos:

- README.md
- RELEASE.md

#### 6.5 TDP-CLI[](31_Camel%20K.md)

Para la creación de Kamelets también utilizaremos la aplicación cónsola [TDP-CLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli).

Esta opción está disponible a partir de la versión 1.1.64.

Para crear nuestro proyecto, procedemos con los siguientes pasos:

- `tdp microservices`

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/camelk/Kamelet-tdp-1.png)

- Elegir la organización a la que pertenecerá el servicio.

- Definimos el nombre del servicio.

- Y a esperar que se procese la creación del proyecto.

Una vez ejecutados estos pasos ya podemos contar con nuestro proyecto base para desarrollar nuestra ruta Kamelet.
