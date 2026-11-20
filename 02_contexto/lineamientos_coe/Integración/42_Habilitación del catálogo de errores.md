---
title: "Habilitación del catálogo de errores"
module: "Integración"
source_html: "42.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Habilitación del catálogo de errores[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

Este procedimiento corresponde a la integración gRPC documentada para Genesis 3.2.0 o superior en AKS. La guía histórica de Genesis 1.4.1 utiliza clases y mecanismos anteriores y no debe aplicarse a estas versiones sin validar la API consumida.

La arquitectura en ejecución, sincronización, contrato, fallos, seguridad y gobierno de datos se detallan en [Operación y gobierno del catálogo de errores](43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md).

## Alcance[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

El activo establece la comunicación entre microservicios construidos con el framework Genesis y el servicio corporativo de catálogo de errores.

## Limitaciones[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

- Solo se podrá utilizar el activo si la versión del microservicios ha sido construido con la versión 3.2.0 o superior del framework Genesis por su integración nativa con el servicio de catálogo de errores mediante gRPC.
- El despliegue del catálogo de errores está explicitamente habilitado para AKS (inicialmente).

## Requisitos[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

Para que el proceso funcione de manera correcta se debe de mapear

1. 

Solicitar la creación de un Managed Identity, se le debe de proporcionar al solicitante el ClientId para completar los siguientes pasos.

2. 

Crear un secreto con el nombre de `MI-STORAGE-CROSS-CLIENT-ID` y asignar en el valor el ClientId de la identidad.

3. 

Asignar el rol `Storage Table Data Reader` en el recurso `scgenesisprod` a la identidad. 

![catalog-error-iam-storage-account.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/catalog-error-iam-storage-account.png)

1. Añadir la identidad creada en el paso 1 al recurso VMSS de AKS en el grupo de recursos donde se administra. 

![catalog-error-iam-vmss](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/catalog-error-iam-vmss.png)

Se tendrá un vista resumen como las siguientes:

- Role Assigments

![managed-identity-role-assigment-overview](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/managed-identity-role-assigment-overview.png)

- Associated Resources

![managed-identity-associated-resources-overview](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/managed-identity-associated-resources-overview.png)

1. El microservicio **config server** debe de tener habilitada la siguiente opción por entorno en el archivo **devops.properties**

```
```

```
```

| 1 2 | {ambiente}.stages.delivery.userManagedIdentity=true {ambiente}.stages.delivery.managedIdentityRoles=storage-cross |
| --- | --- |

5. Redesplegar a nivel del pipeline de Jenkins el microservicio **config-server**

## Arquitectura[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

Para un entendimiento correcto del activo de catálogo de errores se detallarán los componentes involucrados en la arquitectura:

![catalog-error-architecture](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/catalog-error-architecture.png)

- **Secrets Store Container Storage Interface (CSI) Driver:** Controlador CSI del almacén de secretos que se comunica con el proveedor (Azure) para recuperar el contenido secreto del almacén de secretos externo (Vaults) especificado en el recurso personalizado SecretProviderClass. Luego, el volumen se monta en el pod como tmpfs y el contenido secreto se escribe en el volumen.
- **KeyVault:** Servicios de almacenamiento de datos sensibles, tales como secretos, certificados y llaves.
- **API Management Azure:** Servicio que permite la integración de diversos sistemas además de añadir cada de seguridad y distribución de carga. Permite carga de certificados para comunicarse con servicios que requieren su envío, por ejemplo: Azure Kubernetes Services.
- **Azure Kubernetes Services:** Servicio de Kubernetes administrado que permite implementar y administrar aplicaciones en contenedor
- **Storage Account:** Servicio de almacenamiento de datos, pueden emplear blob, table, queue o files.

Dentro del servicio de AKS rádica el microservicio catalogerror que está construido en Golang y expone las operaciones mediante el uso de gRPC, por lo que los servicios se comunicarán de manera interna para generar los errores funcionales, técnicos o de seguridad según sea el caso. Así mismo, se está adoptando el concepto de "Passwordless", el cúal consiste en utilizar roles para habilitar la comunicación entre servicios por lo que se usa Managed Identity.

## Ejecución[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

### Gen CLI pipeline[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

Para habilitar la creación del pipeline de **catálogo de errores** y el despliegue del mismo, se deben de seguir estos pasos:

![jenkins-gencli-golang](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/jenkins-gencli-golang.png)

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

![jenkins-gencli-golang-log](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/jenkins-gencli-golang-log.png)

Esto servirá para continuar con la sección 7.2 del documento

### Catalog error pipeline[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

1. 

Ingresar a la ruta del pipeline generado en la sección 7.1 o en su defecto **team_env/Backend/ms-team-catalogerror**, así mismo dar clic en el **Build with Parameters**.

2. 

Ejecutar el pipeline

NOTA: No se requiere definir ningún parámetro debido a que el proyecto es una plantilla, en la cuál el equipo de Arquitectura Digital gobernará los cambios. En tal sentido, los únicos stages que tendrá el pipeline será **Checkout** y **Delivery** cuando las mesas lo ejecuten.

![jenkins-catalog-error-app-pipeline](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/catalog-error/jenkins-catalog-error-app-pipeline.png)

### Pruebas unitarias[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

Para realizar las pruebas unitarias del catálogo de errores en los microservicios de negocio, se debe de validar lo siguiente:

1. Validar e incorporar las siguientes dependencias

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 | <!-- gRPC --> <dependency>     <groupId>io.grpc</groupId>     <artifactId>grpc-inprocess</artifactId> </dependency>  <dependency>     <groupId>io.grpc</groupId>     <artifactId>grpc-testing</artifactId>     <scope>test</scope> </dependency>  <dependency>     <groupId>io.grpc</groupId>     <artifactId>grpc-stub</artifactId> </dependency>  <dependency>     <groupId>io.grpc</groupId>     <artifactId>grpc-api</artifactId> </dependency> |
| --- | --- |

1. A nivel del plugin **Maven analyzer**, incorporar lo siguiente en la etiqueta **ignoredNonTestScopedDependencies**

```
```

```
```

| 1 2 3 | <ignoredNonTestScopedDependency>com.tdp.genesis:genesis-spring-error-starter</ignoredNonTestScopedDependency> <ignoredNonTestScopedDependency>io.grpc:grpc-api</ignoredNonTestScopedDependency> <ignoredNonTestScopedDependency>io.grpc:grpc-stub</ignoredNonTestScopedDependency> |
| --- | --- |

1. A nivel del código fuente del microservicio, crear la carpeta **config** dentro de la siguiente ruta  **/src/test/java/com/tdp/ms/microservice** o en su defecto la ruta de su preferencia del microservicio.
2. Crear la clase **GrpcClientConfigurationTest.java** y colocar el siguiente contenido:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 | package com.tdp.ms.microservice.config; // El paquete depende del nombre del microservicio  import static org.mockito.AdditionalAnswers.*; import static org.mockito.Mockito.*;  import com.tdp.genesis.error.grpc.CatalogErrorGrpc; import com.tdp.genesis.error.grpc.CatalogErrorGrpc.CatalogErrorBlockingStub; import com.tdp.genesis.error.grpc.CatalogRequest; import com.tdp.genesis.error.grpc.CatalogResponse; import io.grpc.ManagedChannel; import io.grpc.inprocess.InProcessChannelBuilder; import io.grpc.inprocess.InProcessServerBuilder; import io.grpc.stub.StreamObserver; import io.grpc.testing.GrpcCleanupRule; import org.junit.Rule; import org.springframework.boot.test.context.TestConfiguration; import org.springframework.context.annotation.Bean; import org.springframework.context.annotation.Primary;  @TestConfiguration public class GrpcClientConfigurationTest {    @Rule   public final GrpcCleanupRule grpcCleanup = new GrpcCleanupRule();    private final CatalogErrorGrpc.CatalogErrorImplBase serviceImpl = mock(CatalogErrorGrpc.CatalogErrorImplBase.class,       delegatesTo(           new CatalogErrorGrpc.CatalogErrorImplBase() {             @Override             public void getDetailError(CatalogRequest request, StreamObserver<CatalogResponse> responseObserver) {               CatalogResponse response = null;               if (request.getErrorCode().equalsIgnoreCase("SVR1000")) { // En esta condiicional añadir los errores que su microservicio necesita controlar                 response = CatalogResponse.newBuilder()                     .setExceptionId("SVR1000")                     .setUserMessage("Generic Server Fault")                     .setExceptionText("Generic Server Error: %s")                     .setMoreInfo(                         "There was a problem in the Service Providers network that prevented to carry out the request.")                     .setHttpStatus("500")                     .build();               } else {                 response = CatalogResponse.newBuilder()                     .setExceptionId("SVC1006")                     .setUserMessage("Non Existent Resource ID")                     .setExceptionText("Resource %s does not exist")                     .setMoreInfo(                         "Reference to a resource identifier which does not exist in the collection/repository referred (e.g.: invalid Id)")                     .setHttpStatus("404")                     .build();               }               responseObserver.onNext(response);               responseObserver.onCompleted();             }           }));    @Bean   @Primary   public ManagedChannel createChannelTest() throws Exception {     String serverName = InProcessServerBuilder.generateName();     grpcCleanup         .register(InProcessServerBuilder             .forName(serverName)             .directExecutor()             .addService(serviceImpl)             .build()             .start());     return grpcCleanup         .register(InProcessChannelBuilder             .forName(serverName)             .directExecutor()             .build());   }    @Bean   @Primary   public CatalogErrorBlockingStub catalogErrorBlockingStubTest(ManagedChannel createChannelTest) {     return CatalogErrorGrpc.newBlockingStub(createChannelTest);   }  } |
| --- | --- |

1. En la clase controladora o controller añadir la siguiente anotación a nivel del nombre de la clase:

```
```

```
```

| 1 | @ContextConfiguration(classes = { GrpcClientConfigurationTest.class }) |
| --- | --- |

Esto permitirá que reconozca la configuración mockeada del servicio gRPC durante la ejecución de las pruebas unitarias.

### Archivo configuración (cfg)[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

Para configurar correctamente los archivos de propiedades (yaml) en los repositorios cfg-{equipo}-{ambiente}:

1. Ingresar al archivo de propiedades del microservicio
2. Añadir las siguientes propiedades:

```
```

```
```

| 1 2 3 4 5 6 7 8 | genesis:   catalog-error:     url: dns:///ms-{equipo}-catalogerror-svc.genesis.svc.cluster.local:50051     idle-timeout: 300     keep-alive-time: 30     keep-alive-timeout: 5     max-retry-attemps: 3     load-balancing-policy: round_robin |
| --- | --- |

En caso se requiera cambiar las configuraciones por defecto, este es la descripción para cada propiedad:

- **url:** Define la URL del servicio gRPC al cual se va a conectar el cliente, utiliza el esquema DNS para balanceo de carga entre múltiples instancias del catálogo de errores.
- **idle-timeout:** Especifica el tiempo en segundos que una conexión gRPC puede permanecer inactiva (sin recibir ni enviar solicitudes) antes de cerrarse automáticamente.
- **keep-alive-time:** Define el intervalo de tiempo en segundos que debe esperar el cliente gRPC antes de enviar un mensaje **keep-alive** en una conexión inactiva para verificar si el servidor sigue activo.
- **keep-alive-timeout:** Establece el tiempo en segundos que el cliente gRPC esperará una respuesta al mensaje **keep-alive**
- **max-retry-attemps:** Define el número máximo de intentos de reintento en caso de fallos temporales (como desconexiones o fallas transitorias en el servicio).
- **load-balancing-policy:** Especifica la política de balanceo de carga que usará el cliente gRPC para distribuir las solicitudes entre las diferentes instancias del servidor disponibles.

## Consideraciones[](48_Habilitaci%C3%B3n%20del%20cat%C3%A1logo%20de%20errores.md)

- La aplicación cuenta con una funcionalidad de actualización de información del catálogo de errores cada 24 horas, esta sincronización se realiza mediante Managed Identity y obtener la información del Table Storage de Genesis.
- Los microservicios que empleen este nuevo sistema asociado al framework Genesis 3.2.0 deberán de simular en su totalidad las pruebas unitarias para que funcione de manera correcta el servicio durante la instalación, de lo contrario el pipeline fallará.
- Para levantar un microservicio de manera local que emple el framework 3.2.0, deben optar por hacer un `port-forward` del catálogo de errores del cluster o simular un servidor grpc para que no presenten problemas al iniciar el microservicio.
