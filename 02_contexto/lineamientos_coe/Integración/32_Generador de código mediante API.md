---
title: "Generador de código mediante API"
module: "Integración"
source_html: "32.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Generador de código mediante API[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

En el presente documento se indicarán los pasos a para generar código a partir de una API.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/02/2024 | Versión inicial | Bryan Julca |

## 2. Propósito[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

En el presente documento se indicarán los pasos a para generar código a partir de una API, con la que se reducirá el proceso de generación de clases y se enfocarán en la lógica del servicio.

## 3. Pre-requisitos[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

1. Framework Genesis 3.1.1
2. Java 17
3. OpenAPI u API

## 4. Configuración[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

#### 4.1. Maven[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

1. 

Ingresar al archivo `<code>pom.xml</code>`

2. 

Crear una propiedad `<code><openapi-generator.version>7.3.0</openapi-generator.version></code>`

3. 

Crear la carpeta `<code>oas</code> dentro de <code>/src/main/resources</code>` para cargar posteriormente los yaml del API de tipo "cliente" (servicios que consumimos como backend) o "servidor" (servicios que exponemos en el servidor)

4. 

Según se necesite se debe crear la carpeta `<code>server</code> y/o <code>client</code>` dentro de la carpeta `<code>oas</code>`

5. 

Añadir las siguientes dentro de la etiqueta "plugins"

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 | <plugin>     <groupId>org.openapitools</groupId>     <artifactId>openapi-generator-maven-plugin</artifactId>     <version>${openapi-generator.version}</version>     <executions>         <!-- Sección donde se cargarán todas las configuraciones del API tipo servidor -->         <execution>             <id>server-api</id>             <goals>                 <goal>generate</goal>             </goals>             <configuration>                 <!-- Referecia al archivo OAS -->                 <inputSpec>${project.basedir}/src/main/resources/oas/server/demo-api.yaml</inputSpec>                 <skipIfSpecIsUnchanged>true</skipIfSpecIsUnchanged>                 <!-- Configuración del generador basado en Spring -->                 <generatorName>spring</generatorName>                 <library>spring-boot</library>target/generated-sources                 <!-- Paquete donde se alojarán las clases y sub-paquetes del código autogenerado -->                 <packageName>${project.groupId}.${project.artifactId}.model.thirdparty.server</packageName>                 <!-- Paquete donde se alojará las clases relacionadas a los recursos y/o operaciones que contiene la API-->                 <apiPackage>${project.groupId}.${project.artifactId}.model.thirdparty.server.api</apiPackage>                 <!-- Paquete donde se alojará las clases relacionados a los parámetros de entrada/salida del servicio -->                 <modelPackage>${project.groupId}.${project.artifactId}.model.thirdparty.server.dto</modelPackage>                 <!-- Configuración para generar pruebas de apis y modelos -->                 <generateApiTests>false</generateApiTests>                 <generateModelTests>false</generateModelTests>                 <configOptions>                     <!-- Patrones para la generación de modelos y/o operaciones -->                     <modelNameSuffix>Dto</modelNameSuffix>                     <booleanGetterPrefix>is</booleanGetterPrefix>                     <removeOperationIdPrefix>true</removeOperationIdPrefix>                     <!-- Uso de  java8 date/time -->                     <dateLibrary>java8</dateLibrary>                     <!-- Habilitar las validaciones utilizando Jakarta -->                     <performBeanValidation>true</performBeanValidation>                     <!-- Generar solo interfaces para su posterior implementación -->                     <interfaceOnly>true</interfaceOnly>                     <!-- Habilitar el uso del patrón de delegación para su implementación de manera independiente  -->                     <delegatePattern>true</delegatePattern>                     <!-- Uso de reactividad con Spring Boot 3-->                     <reactive>true</reactive>                     <useSpringBoot3>true</useSpringBoot3>                     <!-- Habilitar el uso de tags para agrupar las clases -->                     <useTags>true</useTags>                     <!-- Añadir anotaciones adicionales en los modelos en caso se requiera, se requiere colocar la anotación con todo y paquete -->                     <additionalModelTypeAnnotations>                         @com.fasterxml.jackson.annotation.JsonInclude(com.fasterxml.jackson.annotation.JsonInclude.Include.NON_NULL)                     </additionalModelTypeAnnotations>                 </configOptions>             </configuration>         </execution>         <execution>             <id>client-api</id>             <goals>                 <goal>generate</goal>             </goals>             <configuration>                 <!-- Referecia al archivo OAS -->                 <inputSpec>${project.basedir}/src/main/resources/oas/client/bitbucket-api.yaml</inputSpec>                 <skipIfSpecIsUnchanged>true</skipIfSpecIsUnchanged>                 <!-- Configuración del generador basado en Web Client Spring Boot -->                 <generatorName>java</generatorName>                 <library>webclient</library>                 <!-- Paquete donde se alojarán las clases y sub-paquetes del código autogenerado -->                 <packageName>${project.groupId}.${project.artifactId}.model.thirdparty.client.${clientPackage}</packageName>                 <!-- Paquete donde se alojará las clases relacionadas a los recursos y/o operaciones que contiene la API-->                 <apiPackage>${project.groupId}.${project.artifactId}.model.thirdparty.client.${clientPackage}.api</apiPackage>                 <!-- Paquete donde se alojará las clases relacionados a los parámetros de entrada/salida del servicio -->                 <modelPackage>${project.groupId}.${project.artifactId}.model.thirdparty.client.${clientPackage}.dto</modelPackage>                 <!-- Configuración para generar pruebas de apis, modelos y documentación-->                 <generateApiDocumentation>false</generateApiDocumentation>                 <generateModelDocumentation>false</generateModelDocumentation>                 <generateApiTests>false</generateApiTests>                 <generateModelTests>false</generateModelTests>                 <configOptions>                     <!-- Habilitar Jakarta -->                     <useJakartaEe>true</useJakartaEe>                     <!-- Uso de  java8 date/time -->                     <dateLibrary>java8</dateLibrary>                     <!-- Habilita la serialización del modelo -->                     <serializableModel>true</serializableModel>                     <!-- Añadir anotaciones adicionales en los modelos en caso se requiera, se requiere colocar la anotación con todo y paquete -->                     <additionalModelTypeAnnotations>                         @com.fasterxml.jackson.annotation.JsonInclude(com.fasterxml.jackson.annotation.JsonInclude.Include.NON_NULL)                         @lombok.AllArgsConstructor                         @lombok.Builder                     </additionalModelTypeAnnotations>                 </configOptions>             </configuration>         </execution>     </executions> </plugin> |
| --- | --- |

1. Ejecutar el comando `mvn generate-sources` para que se autogeneren las clases

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/MavenOpenAPIGeneratorOutput.jpg)

1. Revisar la carpeta `/target/generated-sources/openapi/src/main/java/com/tdp/ms/${project.artifactId}/model/thirdparty`

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/VSCOpenAPIGeneratorOutput.jpg)

#### 4.2. Microservicio Servidor[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

1. Como se ha implemetado el uso de Interfaces y patrones de delegación para posteriormente su implementación se necesita ubicar las clases en la carpeta autogenerada

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/ServerAPIInterfaces.jpg)

1. Se debe de implementar las interfaces dentro de la carpeta `/expose` manteniendo el estandar de microservicios.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/ServerAPIInterfacesImplementation.jpg)

#### 4.3. Microservicio Cliente[](32_Generador%20de%20c%C3%B3digo%20mediante%20API.md)

1. Como se han generado Interfaces para posteriormente su implementación se necesita ubicar las clases en la carpeta autogenerada y el archivo `ApiClient.java` que permitirá asociar el cliente del servicio

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/gen-code-api/ClientAPIInterfaces.jpg)

1. Se debe de crear una clase de configuración en la carpeta `/client`

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 | @Configuration public class DemoClient {      // Propiedad para obtener la url del servicio     @Value("${application.client.url:http://localhost}")     private String url;     // Configuración de WebClient     @Bean     public WebClient webClient() {         return WebClient.builder()                 .clientConnector(connector())                 .baseUrl(this.url)                 .build();     }      private ClientHttpConnector connector() {         return new ReactorClientHttpConnector(httpClient());     }      private HttpClient httpClient() {         return HttpClient.create(connectionProvider())                 .doOnConnected(conn -> conn.addHandlerFirst(new ReadTimeoutHandler(60000))                         .addHandlerFirst(new WriteTimeoutHandler(60000)));     }      private ConnectionProvider connectionProvider() {         return ConnectionProvider.builder("fixed")                 .maxConnections(500)                 .maxIdleTime(Duration.ofSeconds(20))                 .maxLifeTime(Duration.ofSeconds(60))                 .pendingAcquireTimeout(Duration.ofSeconds(60))                 .evictInBackground(Duration.ofSeconds(120)).build();     }     // Configuración de Cliente basado en clase ApiClient autogenerado del OpenAPI     @Bean("branchingModelClient")     public BranchingModelApi branchingModelClient() {         return new BranchingModelApi(this.apiClient());     }      private ApiClient apiClient() {         return new ApiClient(this.webClient());     }  } |
| --- | --- |

**NOTA: Los tiempos de las configuraciones para timeout y demás van de acorde a lo que la mesa requiera.**

1. En las clases de asociadas a la lógica de negocio ubicado en la carpeta `/business/impl/` se debe de hacer la referencia de la siguiente manera:

```
```

```
```

| 1 2 | @Qualifier("branchingModelClient") // Bean generado en la clase de configuración private final BranchingModelApi branchingModelApi; |
| --- | --- |
