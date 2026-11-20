---
title: "CosmosDB con Passwordless"
module: "CoE Seguridad"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# CosmosDB con Passwordless[](04_CosmosDB%20con%20Passwordless.md)

## Introdución[](04_CosmosDB%20con%20Passwordless.md)

El presente documento tiene como objetivo describir los pasos necesarios para la configuración y ejecución de microservicios y funciones que requieren conectarse con NoSQL empleando Passwordless como control de acceso.

## Configuración[](04_CosmosDB%20con%20Passwordless.md)

### Acceso[](04_CosmosDB%20con%20Passwordless.md)

El acceso a la base de datos debe de ser restrictivo, por lo que no se recomienda la habilitación de acceso público en su lugar usar [Private Endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview). En el caso de que sea necesario conectarse desde una ip pública se debe de habilitar la regla en el "Firewall".

![AddRuleToFirewall](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/addRuleToFirewallrbac.jpg)

Así mismo, se debe de deshabilitar el acceso por cadena de conexión con usuarios locales con diferentes permisos y el permiso de escritura a la metadata.

```
```

```
```

| 1 2 3 4 5 6 | az resource update \   --resource-group $resourceGroup \   --name $cosmosDbServiceName \   --resource-type "Microsoft.DocumentDB/databaseAccounts" \   --set properties.disableLocalAuth=true \         properties.disableKeyBasedMetadataWriteAccess=true |
| --- | --- |

Verificar que se deshabilitaron las opciones de LocalAuth y BasedMetadataWriteAccess.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 | az cosmosdb show \ --resource-group $resourceGroup \ --name $cosmosDbServiceName  ### Asignación de roles y usuarios  1. Antes de crear los usuarios se debe de considerar bajo juicio experto que tipo de rol se debe de emplear:  #### Custom Roles  Para la creación de roles personalizados se debe realizar lo siguiente:  1. Seleccionar el rol por defecto que se desea asignar al rol personalizado, los roles disponibles son los siguientes:  \| Permiso                                                                              \| Descripción                                                                                                      \| \|--------------------------------------------------------------------------------------\|------------------------------------------------------------------------------------------------------------------\| \| Microsoft.DocumentDB/databaseAccounts/readMetadata                                   \| Lee los metadatos requeridos desde la cuenta para operaciones del plano de datos                                \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/create           \| Crea nuevos elementos                                                                                          \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/read             \| Lee elementos específicos realizando una lectura puntual usando la clave de partición y un identificador único  \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/replace          \| Reemplaza elementos existentes                                                                                  \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/upsert           \| Crea un nuevo elemento si no existe o reemplaza uno existente                                                   \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/delete           \| Elimina un elemento                                                                                            \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/executeQuery           \| Ejecuta una consulta NoSQL                                                                                      \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/readChangeFeed         \| Lee desde el *change feed* del contenedor                                                                      \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/executeStoredProcedure \| Ejecuta procedimientos almacenados                                                                   \| \| Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/manageConflicts        \| Gestiona conflictos para cuentas usando el *conflict feed*                                          \|  Nota: El mismo proceso de creación del rol sirve para asignar al usuario que desarrolla o opera el recurso de BD en Azure.  2. Crear el archivo `create_role.json` con el siguiente contenido:  ```sh cat <<EOF > create_role.json {   "RoleName": "$customRoleName",   "Type": "CustomRole",   "AssignableScopes": ["/"],   "Permissions": [{     "DataActions": [       "$builtInAction"     ]   }] } EOF |
| --- | --- |

Las variables definidas en el archivo `create_role.json` son los siguientes:

| Variable | Descripción |
| --- | --- |
| customRoleName | Nombre del rol personalizado que se desea crear. |
| builtInAction | Rol por defecto que se desea asignar al rol personalizado. |

1. Una vez creado el archivo, se debe de ejecutar el siguiente comando para crear el rol personalizado:

```
```

```
```

| 1 2 3 4 | az cosmosdb sql role definition create \   --account-name $comosDbServiceName \   --resource-group $resourceGroup \   --body @create_role.json |
| --- | --- |

!IMPORTANT
Este rol esta asociado a `Control Plane` del servicio por lo que puede visualizarse en IAM y asignarse posteriormente.

#### Built-in Roles[](04_CosmosDB%20con%20Passwordless.md)

1. Se debe de elegir que rol emplear para el usuario, los roles disponibles son los siguientes:

| Nombre del rol | GUID del rol | Acción | Descripción |
| --- | --- | --- | --- |
| Cosmos DB Built-in Data Reader | 00000000-0000-0000-0000-000000000001 | Microsoft.DocumentDB/databaseAccounts/readMetadata | Lee los metadatos requeridos desde la cuenta |
|  |  | Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/read | Lee elementos específicos usando clave de partición e ID |
|  |  | Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/executeQuery | Ejecuta una consulta NoSQL |
|  |  | Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/readChangeFeed | Lee desde el *change feed* del contenedor |
| Cosmos DB Built-in Data Contributor | 00000000-0000-0000-0000-000000000002 | Microsoft.DocumentDB/databaseAccounts/readMetadata | Lee los metadatos requeridos desde la cuenta |
|  |  | Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/* | Permite todas las acciones sobre los contenedores |
|  |  | Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers/items/* | Permite todas las acciones sobre los elementos del contenedor |

Se puede encontrar mayor información sobre como configurar RBAC en `Data Plane` en el siguiente [link](https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/reference-data-plane-security#built-in-roles)

!IMPORTANT
Este rol esta asociado a `Data Plane` por lo que no puede visualizarse en IAM.

1. Asignar el rol personalizado o predeterminado a un usuario y/o aplicación:

```
```

```
```

| 1 2 3 4 5 6 | az cosmosdb sql role assignment create \   --account-name $cosmosDbServiceName \   --resource-group $resourceGroup \   --role-definition-id $guidRoleDefinition \   --principal-id $objectIdUserInEntraId \   --scope "/dbs/$cosmosDbName/colls/$cosmosDbContainerName" |
| --- | --- |

Las variables definidas son los siguientes:

| Variable | Descripción |
| --- | --- |
| cosmosDbServiceName | Nombre de la base de datos a la cual se requiere asociar el usuario y/o aplicación. |
| resourceGroup | Nombre del grupo de recursos donde se encuentra la base de datos. |
| guidRoleDefinition | Identificador único de rol (GUID). |
| objectIdUserInEntraId | Objeto identificador asociado al usuario en Entra ID. |
| cosmosDbName | Nombre de la base de datos interna que usará la aplicación. |
| cosmosDbContainerName | Nombre del contenedor de la base de dato. |

[!IMPORTANT]
Dependendiendo del rol asociado al usuario podrá ejecutar las acciones permitidas en la base de datos.

## Proceso[](04_CosmosDB%20con%20Passwordless.md)

Para activar el Management Identity en los aks se debe ejecutar el siguiente Pipeline.
El proceso activa el uso de Manager Identities que se asigna al AKS por medio autmatico:

[Proceso 1](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview?tabs=dotnet)

[Proceso 2](https://azure.github.io/azure-workload-identity/docs/)

[Proceso Automatizado Pipeline](https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_dev/job/aks-workload/)

![MI-1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI1.png)

![MI-2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI2.png)

Para activar el microservicio con Managed Identity automatico se debe realizar lo siguiente al desplegar el microservicio:

![MI-3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI3.png)

## Repositorio[](04_CosmosDB%20con%20Passwordless.md)

[Bitbucket](https://bitbucket.org/telefonica-peru/ms-trazabilidad-imcosmodb/src/30a381fa30bf250b426aaf35dc4ebdfc05a8741f/?at=feature%2Fim-cosmo-db-poc-ad)

## Pipeline[](04_CosmosDB%20con%20Passwordless.md)

[Jenkins](https://jenkins.genesiswebapps.net/job/arqdig_dev/job/Backend/job/ms-trazabilidad-imcosmodb/)

## Aplicación[](04_CosmosDB%20con%20Passwordless.md)

### Microservicios[](04_CosmosDB%20con%20Passwordless.md)

1. Para mantener un proceso con alto rendimiento se utilizará MongoDB reactivo para mantener la conexión con la base de datos, se debe de añadir lo siguiente en `dependencies` en el archivo `pom.xml`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 | <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-spring-data-cosmos</artifactId>     <version>5.22.0</version>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-identity</artifactId>     <version>1.15.4</version>     <scope>compile</scope>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-core</artifactId>     <version>1.54.1</version>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-cosmos</artifactId>     <version>4.68.0</version>   </dependency>    <dependency>     <groupId>org.springframework.data</groupId>     <artifactId>spring-data-commons</artifactId>   </dependency>    <dependency>     <groupId>org.reactivestreams</groupId>     <artifactId>reactive-streams</artifactId>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-api</artifactId>   </dependency> |
| --- | --- |

[!IMPORTANT]
No se estan definiendo las versiones de las dependencias de spring boot, ya que se está usando la gestión de dependencias de la versión 3.3.7.

1. Crear una clase de configuración para CosmosDB para habilitar el uso de repositorios reactivos:

```
```

```
```

| 1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45  46  47  48  49  50  51  52  53  54  55  56  57  58  59  60  61  62  63  64  65  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80  81  82  83  84  85  86  87  88  89  90  91  92  93  94  95  96  97  98  99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 | package com.tdp.ms.replaceWithPackageName.config;  import org.springframework.beans.factory.annotation.Value; import org.springframework.context.annotation.Bean; import org.springframework.context.annotation.Configuration; import com.azure.core.credential.TokenCredential; import com.azure.cosmos.CosmosAsyncClient; import com.azure.cosmos.CosmosClientBuilder; import com.azure.identity.AzureCliCredentialBuilder; import com.azure.identity.ClientSecretCredentialBuilder; import com.azure.identity.ManagedIdentityCredentialBuilder; import com.azure.identity.WorkloadIdentityCredentialBuilder; import com.azure.spring.data.cosmos.config.AbstractCosmosConfiguration; import com.azure.spring.data.cosmos.config.CosmosConfig; import com.azure.spring.data.cosmos.core.ReactiveCosmosTemplate; import com.azure.spring.data.cosmos.core.convert.MappingCosmosConverter; import com.azure.spring.data.cosmos.core.mapping.CosmosMappingContext; import com.azure.spring.data.cosmos.repository.config.EnableReactiveCosmosRepositories; import lombok.extern.slf4j.Slf4j;  @Slf4j @Configuration @EnableReactiveCosmosRepositories(basePackages = "com.tdp.ms.replaceWithPackageName.repository") public class CosmosDbConfig extends AbstractCosmosConfiguration {    @Value("${database.endpoint:none}")   private String endpoint;    @Value("${database.name:none}")   private String dbName;    @Value("${database.populateQueryMetrics:false}")   private boolean populateQueryMetrics;    @Value("${database.identity.credential-type:none}")   private String credentialType;    @Value("${database.identity.client-id:none}")   private String clientId;    @Value("${database.identity.client-secret:none}")   private String clientSecret;    @Value("${database.identity.tenant-id:none}")   private String tenantId;    @Override   protected String getDatabaseName() {     return dbName;   }    @Bean   @Override   public CosmosConfig cosmosConfig() {     return CosmosConfig         .builder()         .enableQueryMetrics(this.populateQueryMetrics)         .build();   }    @Bean   @Override   public CosmosMappingContext cosmosMappingContext() {     return new CosmosMappingContext();   }    @Bean   public CosmosClientBuilder cosmosClientBuilder() {     TokenCredential credential = tokenCredential();     return new CosmosClientBuilder().endpoint(this.endpoint).credential(credential);   }    @Bean   public CosmosAsyncClient cosmosClient() {     return cosmosClientBuilder().buildAsyncClient();   }    protected TokenCredential tokenCredential() {     switch (credentialType.toLowerCase()) {       case "user-msi":         log.info("User MSI credentials will be used");         return new ManagedIdentityCredentialBuilder()             .clientId(clientId)             .build();        case "system-msi":         log.info("System MSI credentials will be used");         return new ManagedIdentityCredentialBuilder()             .build();        case "cli":         log.info("Azure CLI credentials will be used");         return new AzureCliCredentialBuilder()             .build();        case "workload":         log.info("Workload credentials will be used");         return new WorkloadIdentityCredentialBuilder()             .tenantId(System.getenv("AZURE_TENANT_ID"))             .clientId(System.getenv("AZURE_CLIENT_ID"))             .tokenFilePath(System.getenv("AZURE_FEDERATED_TOKEN_FILE"))             .build();        default:         log.info("Service Principal credentials will be used");         return new ClientSecretCredentialBuilder()             .clientId(this.clientId)             .clientSecret(this.clientSecret)             .tenantId(this.tenantId)             .build();     }    }    @Bean   public ReactiveCosmosTemplate cosmosTemplate(CosmosConfig cosmosConfig,       MappingCosmosConverter mappingCosmosConverter) {     return new ReactiveCosmosTemplate(cosmosClientBuilder().buildAsyncClient(), getDatabaseName(), cosmosConfig(),         mappingCosmosConverter);   }  } |
| --- | --- |

1. Crear una clase DAO para obtener los datos de la base de datos.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 | package com.tdp.ms.replaceWithPackageName.model;  import org.springframework.data.annotation.Id; import com.azure.spring.data.cosmos.core.mapping.Container; import com.azure.spring.data.cosmos.core.mapping.PartitionKey; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @Container(containerName = "greeting", autoCreateContainer = false) @NoArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageDao {   @Id   private String id;   private String message;   private String language;    @PartitionKey   private String author; } |
| --- | --- |

[!IMPORTANT]
En el parámetro `containerName` se debe colocar el nombre del contendor de la base de datos y en `autoCreateContainer`, se debe colocar `true` si se creará desde el inicio del servicio o `false`, en caso ya exista. Considerar que los roles tienen un impacto importante en esta sección, dado que el modo lectura requiere que el valor de la propiedad `autoCreateContainer` este en `false`.

1. Crear las clases DTOs para las peticiones y respuestas del servicio:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | package com.tdp.ms.replaceWithPackageName.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageRequestDto {   private String message;   private String language;   private String author; } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | package com.tdp.ms.replaceWithPackageName.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageResponseDto {   private String id;   private String message;   private String language;   private String author; } |
| --- | --- |

1. Crear la interfaz para obtener las operaciones empleando CosmosDB reactivo en los escenarios que no sean operaciones complejas. De requerir personalizar las consultas se puede usar `@Query`, por ejemplo: `@Query("{accountNum:'?0'}")`

```
```

```
```

| 1 2 3 4 5 6 7 | package com.tdp.ms.replaceWithPackageName.repository;  import com.azure.spring.data.cosmos.repository.ReactiveCosmosRepository; import com.tdp.ms.nosqlcosmosdb.model.MessageDao;  public interface MessageRepository extends ReactiveCosmosRepository<MessageDao, String> { } |
| --- | --- |

1. En los casos que se requiera algo más elaborado, se debe de emplear `CosmosClient` de CosmosDB para ello primer se creará una interfaz:

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | package com.tdp.ms.replaceWithPackageName.repository;  import com.tdp.ms.nosqlcosmosdb.model.MessageDao; import com.tdp.ms.nosqlcosmosdb.model.MessageRequestDto; import reactor.core.publisher.Flux;  public interface MessageCosmos {   Flux<MessageDao> findByCriteria(MessageRequestDto request); } |
| --- | --- |

1. A continuación se implementará la interfaz `MessageCosmos`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 | package com.tdp.ms.replaceWithPackageName.repository.impl;  import java.util.ArrayList; import java.util.List; import org.springframework.beans.factory.annotation.Autowired; import org.springframework.stereotype.Repository; import com.azure.cosmos.CosmosAsyncClient; import com.azure.cosmos.CosmosAsyncContainer; import com.azure.cosmos.models.CosmosQueryRequestOptions; import com.azure.cosmos.models.SqlParameter; import com.azure.cosmos.models.SqlQuerySpec; import com.tdp.ms.nosqlcosmosdb.model.MessageDao; import com.tdp.ms.nosqlcosmosdb.model.MessageRequestDto; import com.tdp.ms.nosqlcosmosdb.repository.MessageCosmos; import reactor.core.publisher.Flux;  @Repository public class MessageCosmosImpl implements MessageCosmos {    @Autowired   private CosmosAsyncClient cosmosClient;    @Override   public Flux<MessageDao> findByCriteria(MessageRequestDto request) {     StringBuilder queryBuilder = new StringBuilder("SELECT * FROM c");     List<String> conditions = new ArrayList<>();     List<SqlParameter> parameters = new ArrayList<>();      if (request.getLanguage() != null) {       conditions.add("c.language = @language");       parameters.add(new SqlParameter("@language", request.getLanguage()));     }      if (request.getAuthor() != null) {       conditions.add("c.author = @author");       parameters.add(new SqlParameter("@author", request.getAuthor()));     }      if (request.getMessage() != null) {       conditions.add("CONTAINS(c.message, @message, true)");       parameters.add(new SqlParameter("@message", request.getMessage()));     }      if (!conditions.isEmpty()) {       queryBuilder.append(" WHERE ");       queryBuilder.append(String.join(" AND ", conditions));     }      SqlQuerySpec querySpec = new SqlQuerySpec(queryBuilder.toString(), parameters);      CosmosAsyncContainer container = cosmosClient         .getDatabase("poc")         .getContainer("greeting");      return Flux.from(container.queryItems(querySpec, new CosmosQueryRequestOptions(), MessageDao.class)         .byPage())         .flatMap(feedResponse -> Flux.fromIterable(feedResponse.getResults()));   } } |
| --- | --- |

[!IMPORTANT]
En los métodos `getDatabase` y `getContainer` se deben colocar los valores de la base de datos y contenedor que se han definido en el paso 2. En el caso de que no se haya definido el nombre de la base de datos, se debe de colocar el nombre del contenedor.

1. En la clase de implementación de lógica de negocio se debe de asociar a la clase repositoriy para obtener los datos de la base de datos. Al emplear CosmosDB con reactividad se debe de emplear `Mono` o `Flux`.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 | package com.tdp.ms.replaceWithPackageName.business.impl;  import java.util.UUID; import org.springframework.beans.factory.annotation.Autowired; import org.springframework.stereotype.Service; import com.tdp.ms.nosqlcosmosdb.business.MessageService; import com.tdp.ms.nosqlcosmosdb.model.MessageDao; import com.tdp.ms.nosqlcosmosdb.model.MessageRequestDto; import com.tdp.ms.nosqlcosmosdb.model.MessageResponseDto; import com.tdp.ms.nosqlcosmosdb.repository.MessageCosmos; import com.tdp.ms.nosqlcosmosdb.repository.MessageRepository; import reactor.core.publisher.Flux; import reactor.core.publisher.Mono;  @Service public class MessageServiceImpl implements MessageService {    @Autowired   private MessageRepository messageRepository;    @Autowired   private MessageCosmos messageCosmos;    @Override   public Flux<MessageResponseDto> getMessagesByCriteria(MessageRequestDto request) {     return messageCosmos.findByCriteria(request)         .map(msg -> new MessageResponseDto(msg.getId(), msg.getMessage(), msg.getLanguage(), msg.getAuthor()));   }    @Override   public Mono<MessageResponseDto> saveMessage(MessageRequestDto request) {      MessageDao messageDao = new MessageDao();     messageDao.setId(UUID.randomUUID().toString());     messageDao.setMessage(request.getMessage());     messageDao.setLanguage(request.getLanguage());     messageDao.setAuthor(request.getAuthor());     return messageRepository.save(messageDao)         .map(msg -> new MessageResponseDto(msg.getId(), msg.getMessage(), msg.getLanguage(), msg.getAuthor()));   }    @Override   public Mono<Void> deleteMessageById(String id) {     return messageRepository.deleteById(id);   }  } |
| --- | --- |

1. En el archivo `application.yaml` se deben añadir estas propiedades, los datos sensibles deben seguir el lineamiento Azure KeyVault:

```
```

```
```

| 1 2 3 4 5 6 7 | azure:   cosmos:     endpoint: https://account-arqdig-seguridad-dev.documents.azure.com:443/     database: cosmicworks     container: products     client: 85735619-d1d9-4b9e-b42d-134e5e19fc52     type: workload-identity |
| --- | --- |

Donde:

- credential-type: Es el tipo de autenticación que se desea usar, los valores son: `user-msi`, `system-msi`, `cli`, `workload`, `default`. El valor `default` permite conectar con un Service Principal.
- client-id: Es el id del cliente que se desea usar para la autenticación asociado a un Service Principal o User Managed Identity.
- client-secret: Es el secreto del cliente que se desea usar para la autenticación asociado a un Service Principal.
- tenant-id: Es el id del tenant al que pertenece la organización.
- endpoint: Es la URL de la base de datos.
- name: Es el nombre de la base de datos.
- username: Es el nombre de usuario de la base de datos.

### Funciones[](04_CosmosDB%20con%20Passwordless.md)

1. Se debe de añadir lo siguiente en `dependencies` en el archivo `pom.xml`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 | <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-cosmos</artifactId>     <version>4.68.0</version>   </dependency>    <dependency>     <groupId>com.microsoft.azure.functions</groupId>     <artifactId>azure-functions-java-spi</artifactId>     <version>1.0.0</version>     <scope>provided</scope>   </dependency>    <dependency>     <groupId>com.google.dagger</groupId>     <artifactId>dagger</artifactId>     <version>2.56.2</version>   </dependency>    <dependency>     <groupId>com.google.dagger</groupId>     <artifactId>dagger-compiler</artifactId>     <version>2.56.2</version>     <scope>provided</scope>   </dependency>    <dependency>     <groupId>org.projectlombok</groupId>     <artifactId>lombok</artifactId>     <version>1.18.38</version>     <scope>provided</scope>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-api</artifactId>     <version>2.0.17</version>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-simple</artifactId>     <version>2.0.17</version>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-identity</artifactId>     <version>1.16.1</version>     <scope>compile</scope>   </dependency> |
| --- | --- |

Adicionalmente se debe de modificar el plugin de `maven compiler` con lo siguiente:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | <!-- Maven Compiler -->   <plugin>     <groupId>org.apache.maven.plugins</groupId>     <artifactId>maven-compiler-plugin</artifactId>     <version>${maven-compiler-plugin.version}</version>     <configuration>       <source>${java.version}</source>       <target>${java.version}</target>       <encoding>${project.build.sourceEncoding}</encoding>       <compilerArgument>-Xlint:deprecation</compilerArgument>       <annotationProcessorPaths>         <path>           <groupId>com.google.dagger</groupId>           <artifactId>dagger-compiler</artifactId>           <version>2.56.2</version>         </path>         <path>           <groupId>org.projectlombok</groupId>           <artifactId>lombok</artifactId>           <version>1.18.38</version>         </path>       </annotationProcessorPaths>     </configuration>   </plugin> |
| --- | --- |

[!IMPORTANT]
Esto permitirá trabajar con Dependency Injection (DI) a través de Dagger.

1. Se debe de crear el siguiente archivo `com.microsoft.azure.functions.spi.inject.FunctionInstanceInjector` en la ruta `resources/META-INF/services`. El valor del archivo debe ser:

```
```

```
```

| 1 | com.tdp.afn.factory.FunctionFactory |
| --- | --- |

Así mismo, se debe de crear el archivo `simplelogger.properties` en la ruta `resources` con el siguiente contenido:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | # Nivel por defecto org.slf4j.simpleLogger.defaultLogLevel=error  # Quita el nombre del hilo org.slf4j.simpleLogger.showThreadName=false  # Quita la fecha org.slf4j.simpleLogger.showDateTime=false  # Quita el nombre del logger completo org.slf4j.simpleLogger.showLogName=false org.slf4j.simpleLogger.showShortLogName=false  # Solo muestra el mensaje org.slf4j.simpleLogger.levelInBrackets=true org.slf4j.simpleLogger.log.com.tdp.afn=info |
| --- | --- |

1. Crear la clase DAO para obtener los datos de la base de datos:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | package com.tdp.afn.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor public class MessageDao {   private String id;   private String message;   private String language;   private String author; } |
| --- | --- |

1. Crear las clases DTOs para las peticiones y respuestas de la función:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | package com.tdp.afn.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor public class MessageRequestDto {   private String message;   private String language;   private String author; } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | package com.tdp.afn.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor public class MessageResponseDto {   private String id;   private String message;   private String language;   private String author; } |
| --- | --- |

1. Crear una clase de configuración para obtener todas las propiedades del archivo `local.settings.json`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 | package com.tdp.afn.config;  import lombok.Getter;  @Getter public class AppConfig {   private final String databaseEndpoint;   private final String databaseName;   private final String databaseContainerName;   private final String credentialType;   private final String clientId;   private final String clientSecret;   private final String tenantId;    public AppConfig() {     this.databaseEndpoint = getEnv("DatabaseEndpoint", "");     this.databaseName = getEnv("DatabaseName", "");     this.databaseContainerName = getEnv("DatabaseContainerName", "");     this.credentialType = getEnv("DatabaseIdentityCredentialType", "");     this.clientId = getEnv("DatabaseIdentityClientId", "");     this.clientSecret = getEnv("DatabaseIdentityClientSecret", "");     this.tenantId = getEnv("DatabaseIdentityTenantId", "");   }    private String getEnv(String key, String defaultValue) {     String val = System.getenv(key);     return (val == null \|\| val.equalsIgnoreCase("none")) ? defaultValue : val;   }  } |
| --- | --- |

1. Crear la clase de seguridad que permitirá definir el tipo de identidad que se utilizará para conectar a la base de datos:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 | package com.tdp.afn.security;  import com.azure.core.credential.TokenCredential; import com.azure.identity.AzureCliCredentialBuilder; import com.azure.identity.ClientSecretCredentialBuilder; import com.azure.identity.ManagedIdentityCredentialBuilder; import com.azure.identity.WorkloadIdentityCredentialBuilder; import com.tdp.afn.config.AppConfig; import lombok.extern.slf4j.Slf4j;  @Slf4j public class CredentialProvider {    public static TokenCredential resolveCredential(AppConfig config) {     switch (config.getCredentialType().toLowerCase()) {       case "user-msi":         log.info("Using User-Assigned Managed Identity");         return new ManagedIdentityCredentialBuilder()             .clientId(config.getClientId())             .build();        case "system-msi":         log.info("Using System-Assigned Managed Identity");         return new ManagedIdentityCredentialBuilder().build();        case "cli":         log.info("Using Azure CLI credentials");         return new AzureCliCredentialBuilder().build();        case "workload":         log.info("Using Workload Identity credentials");         return new WorkloadIdentityCredentialBuilder()             .clientId(config.getClientId())             .tenantId(config.getTenantId())             .tokenFilePath(System.getenv("AZURE_FEDERATED_TOKEN_FILE"))             .build();        default:         log.info("Using Service Principal credentials");         return new ClientSecretCredentialBuilder()             .clientId(config.getClientId())             .clientSecret(config.getClientSecret())             .tenantId(config.getTenantId())             .build();     }   } } |
| --- | --- |

1. Crear la clase de interfaz que será utilizada en las funciones:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | package com.tdp.afn.business;  import java.util.List; import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto;  public interface MessageService {    List<MessageResponseDto> findByCriteria(MessageRequestDto message);    MessageResponseDto saveMessage(MessageRequestDto message);    void deleteMessageById(String id); } |
| --- | --- |

1. Crear la clase que implementa la interfaz `MessageService`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 | package com.tdp.afn.business.impl;  import java.util.UUID; import java.util.List; import java.util.stream.Collectors; import com.tdp.afn.model.MessageDao; import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto; import com.tdp.afn.repository.MessageRepository; import com.tdp.afn.business.MessageService; import lombok.RequiredArgsConstructor; import lombok.extern.slf4j.Slf4j;  @RequiredArgsConstructor @Slf4j public class MessageServiceImpl implements MessageService {   private final MessageRepository messageRepository;    @Override   public List<MessageResponseDto> findByCriteria(MessageRequestDto requestMessage) {     MessageDao messageDao = new MessageDao();     messageDao.setMessage(requestMessage.getMessage());     messageDao.setLanguage(requestMessage.getLanguage());     messageDao.setAuthor(requestMessage.getAuthor());     return messageRepository.findByCriteria(messageDao).stream()         .map(response -> new MessageResponseDto(response.getId(), response.getMessage(), response.getLanguage(),             response.getAuthor()))         .collect(Collectors.toList());   }    @Override   public MessageResponseDto saveMessage(MessageRequestDto requestMessage) {     MessageDao messageDao = new MessageDao();     messageDao.setId(UUID.randomUUID().toString());     messageDao.setMessage(requestMessage.getMessage());     messageDao.setLanguage(requestMessage.getLanguage());     messageDao.setAuthor(requestMessage.getAuthor());     MessageDao dao = messageRepository.save(messageDao);     return new MessageResponseDto(dao.getId(), dao.getMessage(), dao.getLanguage(), dao.getAuthor());   }    @Override   public void deleteMessageById(String id) {     messageRepository.deleteById(id);   } } |
| --- | --- |

1. Realizar el mismo proceso con las clases que permitirán realizar ejecuciones sobre la base de datos:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | package com.tdp.afn.repository;  import com.tdp.afn.model.MessageDao; import java.util.List;  public interface MessageRepository {   List<MessageDao> findByCriteria(MessageDao message);    MessageDao findById(String id);    MessageDao save(MessageDao message);    void deleteById(String id); } |
| --- | --- |

```
```

```
```

| 1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45  46  47  48  49  50  51  52  53  54  55  56  57  58  59  60  61  62  63  64  65  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80  81  82  83  84  85  86  87  88  89  90  91  92  93  94  95  96  97  98  99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 | package com.tdp.afn.repository.impl;  import java.util.ArrayList; import java.util.List; import java.util.stream.Collectors; import java.util.stream.StreamSupport; import com.azure.cosmos.CosmosContainer; import com.azure.cosmos.CosmosException; import com.azure.cosmos.models.CosmosItemRequestOptions; import com.azure.cosmos.models.CosmosItemResponse; import com.azure.cosmos.models.CosmosQueryRequestOptions; import com.azure.cosmos.models.PartitionKey; import com.azure.cosmos.models.SqlParameter; import com.azure.cosmos.models.SqlQuerySpec; import com.azure.cosmos.util.CosmosPagedIterable; import com.tdp.afn.model.MessageDao; import com.tdp.afn.repository.MessageRepository; import lombok.extern.slf4j.Slf4j; import lombok.RequiredArgsConstructor;  @RequiredArgsConstructor @Slf4j public class MessageRepositoryImpl implements MessageRepository {   private final CosmosContainer cosmosContainer;    @Override   public List<MessageDao> findByCriteria(MessageDao message) {     StringBuilder queryBuilder = new StringBuilder("SELECT * FROM c");     List<String> conditions = new ArrayList<>();     List<SqlParameter> parameters = new ArrayList<>();     CosmosQueryRequestOptions queryOpts = new CosmosQueryRequestOptions();      if (message.getLanguage() != null) {       conditions.add("c.language = @language");       parameters.add(new SqlParameter("@language", message.getLanguage()));     }      if (message.getAuthor() != null) {       conditions.add("c.author = @author");       parameters.add(new SqlParameter("@author", message.getAuthor()));       queryOpts.setPartitionKey(new PartitionKey(message.getAuthor()));     }      if (message.getMessage() != null) {       conditions.add("CONTAINS(c.message, @message, true)");       parameters.add(new SqlParameter("@message", message.getMessage()));     }      if (!conditions.isEmpty()) {       queryBuilder.append(" WHERE ");       queryBuilder.append(String.join(" AND ", conditions));     }      SqlQuerySpec querySpec = new SqlQuerySpec(queryBuilder.toString(), parameters);     CosmosPagedIterable<MessageDao> pagedIterable = cosmosContainer.queryItems(querySpec, queryOpts, MessageDao.class);      return StreamSupport.stream(pagedIterable.spliterator(), false)         .collect(Collectors.toList());   }    @Override   public MessageDao findById(String id) {      if (id == null \|\| id.isEmpty()) {       throw new IllegalArgumentException("id no puede ser nulo o vacío");     }      SqlQuerySpec spec = new SqlQuerySpec(         "SELECT * FROM c WHERE c.id = @id",         List.of(new SqlParameter("@id", id)));      CosmosPagedIterable<MessageDao> iterable = cosmosContainer.queryItems(spec, new CosmosQueryRequestOptions(),         MessageDao.class);     return StreamSupport.stream(iterable.spliterator(), false)         .findFirst().orElse(null);   }    @Override   public MessageDao save(MessageDao message) {     if (message.getAuthor() == null) {       throw new IllegalArgumentException("author no puede ser nulo");     }     try {       CosmosItemRequestOptions itemOps = new CosmosItemRequestOptions()           .setContentResponseOnWriteEnabled(true);       CosmosItemResponse<MessageDao> response = cosmosContainer.createItem(           message,           new PartitionKey(message.getAuthor()),           itemOps);        return response.getItem();     } catch (CosmosException e) {       throw e;     }   }    @Override   public void deleteById(String id) {     MessageDao message = findById(id);     if (message == null) {       return;     }     try {       cosmosContainer.deleteItem(           id,           new PartitionKey(message.getAuthor()),           new CosmosItemRequestOptions());     } catch (CosmosException e) {       if (e.getStatusCode() == 404) {       }       throw e;     }   }  } |
| --- | --- |

1. Crear las clases principales asociadas a las funciones que se desean implementar. En este caso se implementarán tres funciones: `CreateMessageFunction`, `DeleteMessageByIdFunction` y `GetMessagesByCriteriaFunction`.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 | package com.tdp.afn.function;  import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto; import com.tdp.afn.business.MessageService;  public class CreateMessageFunction {    private final MessageService messageService;    @Inject   public CreateMessageFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("createMessage")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.POST }, route = "nosqlcosmosdb/v1/messages", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<MessageRequestDto>> request,       final ExecutionContext context) {      context.getLogger().info("Request received to save message");      try {       MessageRequestDto dto = request.getBody().orElseThrow();       MessageResponseDto response = messageService.saveMessage(dto);       return request.createResponseBuilder(HttpStatus.CREATED)           .header("Content-Type", "application/json")           .body(response).build();     } catch (Exception e) {       context.getLogger().info("Error saving message" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error saving message: " + e.getMessage())           .build();     }   } } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 | package com.tdp.afn.function;  import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.microsoft.azure.functions.annotation.BindingName; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.business.MessageService;  public class DeleteMessageByIdFunction {    private final MessageService messageService;    @Inject   public DeleteMessageByIdFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("deleteMessageById")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.DELETE }, route = "nosqlcosmosdb/v1/messages/{id}", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<String>> request,       @BindingName("id") String id,       ExecutionContext context) {     context.getLogger().info("Request received to delete message by id");      try {       messageService.deleteMessageById(id);       return request.createResponseBuilder(HttpStatus.NO_CONTENT).build();     } catch (Exception e) {       context.getLogger().info("Error deleting message" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error deleting message by id: " + e.getMessage())           .build();     }   } } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 | package com.tdp.afn.function;  import java.util.List; import java.util.Map; import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.business.MessageService;  public class GetMessagesByCriteriaFunction {    private final MessageService messageService;    @Inject   public GetMessagesByCriteriaFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("getAllMessagesByCriteria")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.GET }, route = "nosqlcosmosdb/v1/messages", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<String>> request,       ExecutionContext context) {     context.getLogger().info("Request received to retrieve all messages");      try {       Map<String, String> queryParams = request.getQueryParameters();        String language = queryParams.get("language");       String author = queryParams.get("author");       String message = queryParams.get("message");        MessageRequestDto messageRequest = new MessageRequestDto();       if (language != null)         messageRequest.setLanguage(language);       if (author != null)         messageRequest.setAuthor(author);       if (message != null)         messageRequest.setMessage(message);        List<MessageResponseDto> messages = messageService.findByCriteria(messageRequest);       return request.createResponseBuilder(HttpStatus.OK)           .header("Content-Type", "application/json")           .body(messages)           .build();     } catch (Exception e) {       context.getLogger().info("Error retrieving messages" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error retrieving messages: " + e.getMessage())           .build();     }   } } |
| --- | --- |

1. Crear una interfaz que servirá para instanciar las clases con Dagger:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | package com.tdp.afn.config;  import javax.inject.Singleton; import com.tdp.afn.function.CreateMessageFunction; import com.tdp.afn.function.DeleteMessageByIdFunction; import com.tdp.afn.function.GetMessagesByCriteriaFunction; import com.tdp.afn.module.FunctionModule; import dagger.Component;  @Singleton @Component(modules = FunctionModule.class) public interface FunctionComponent {   CreateMessageFunction buildCreateMessageFunction();    DeleteMessageByIdFunction buildDeleteMessageByIdFunction();    GetMessagesByCriteriaFunction buildGeMessagesByCriteriaFunction(); } |
| --- | --- |

1. Para instanciar las clases según la petición que llegue a la función se debe de realizar la injección a las clases:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 | package com.tdp.afn.factory;  import java.util.Map; import java.util.function.Supplier;  import com.microsoft.azure.functions.spi.inject.FunctionInstanceInjector; import com.tdp.afn.config.DaggerFunctionComponent; import com.tdp.afn.config.FunctionComponent; import com.tdp.afn.function.CreateMessageFunction; import com.tdp.afn.function.DeleteMessageByIdFunction; import com.tdp.afn.function.GetMessagesByCriteriaFunction;  import lombok.extern.slf4j.Slf4j;  @Slf4j public class FunctionFactory implements FunctionInstanceInjector {    private final FunctionComponent functionComponent = DaggerFunctionComponent.create();    private final Map<Class<?>, Supplier<?>> registry = Map.of(       CreateMessageFunction.class, functionComponent::buildCreateMessageFunction,       DeleteMessageByIdFunction.class, functionComponent::buildDeleteMessageByIdFunction,       GetMessagesByCriteriaFunction.class, functionComponent::buildGeMessagesByCriteriaFunction);    @Override   public <T> T getInstance(Class<T> functionClass) {     Supplier<?> supplier = registry.get(functionClass);     if (supplier == null) {       log.error("No provider found for class: " + functionClass.getName());       throw new IllegalArgumentException("No provider found for class: " + functionClass.getName());     }      try {       Object instance = supplier.get();       return functionClass.cast(instance);     } catch (Exception e) {       log.error("Error creating instance: " + e.getMessage());       e.printStackTrace();       throw e;     }   }  } |
| --- | --- |

1. Dagger requiere de una clase que utilice la anotacion `Module` para que pueda instanciar las clases y parámetros que requieran:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 | package com.tdp.afn.module;  import javax.inject.Singleton; import com.azure.core.credential.TokenCredential; import com.azure.cosmos.CosmosClient; import com.azure.cosmos.CosmosClientBuilder; import com.azure.cosmos.CosmosContainer; import com.azure.cosmos.CosmosDatabase; import com.tdp.afn.business.MessageService; import com.tdp.afn.business.impl.MessageServiceImpl; import com.tdp.afn.config.AppConfig; import com.tdp.afn.repository.MessageRepository; import com.tdp.afn.repository.impl.MessageRepositoryImpl; import com.tdp.afn.security.CredentialProvider; import dagger.Module; import dagger.Provides;  @Module public class FunctionModule {    @Provides   @Singleton   public AppConfig provideAppConfig() {     return new AppConfig();   }    @Provides   @Singleton   public TokenCredential provideCredentialProvider(AppConfig appConfig) {     return CredentialProvider.resolveCredential(appConfig);   }    @Provides   @Singleton   public CosmosClient provideCosmosSyncClient(AppConfig appConfig, TokenCredential tokenCredential) {     return new CosmosClientBuilder()         .endpoint(appConfig.getDatabaseEndpoint())         .credential(tokenCredential)         .buildClient();   }    @Provides   @Singleton   public CosmosDatabase provideCosmosDatabase(CosmosClient cosmosClient,       AppConfig appConfig) {     return cosmosClient.getDatabase(appConfig.getDatabaseName());   }    @Provides   @Singleton   public CosmosContainer provideCosmosContainer(CosmosDatabase cosmosDatabase,       AppConfig appConfig) {     return cosmosDatabase.getContainer(appConfig.getDatabaseContainerName());   }    @Provides   @Singleton   public MessageRepository provideMessageRepository(CosmosContainer cosmosContainer) {     return new MessageRepositoryImpl(cosmosContainer);   }    @Provides   @Singleton   public MessageService provideMessageService(MessageRepository messageRepository) {     return new MessageServiceImpl(messageRepository);   }  } |
| --- | --- |

1. En el archivo `local.settings.json` se deben añadir las siguientes propiedades:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | {   "IsEncrypted": false,   "Values": {     "AzureWebJobsStorage": "UseDevelopmentStorage=true",     "FUNCTIONS_WORKER_RUNTIME": "java",     "DatabaseIdentityCredentialType": "user-msi",     "DatabaseIdentityClientId": "X-X-X-X",     "DatabaseIdentityClientSecret": "none",     "DatabaseIdentityTenantId": "none",     "DatabaseEndpoint": "https://cosmosdb-arqdig-poc-dev.documents.azure.com:443/",     "DatabaseName": "poc",     "DatabaseContainerName": "greeting"   } } |
| --- | --- |

Donde:

- DatabaseIdentityCredentialType: Es el tipo de autenticación que se desea usar, los valores son: `user-msi`, `system-msi`, `cli`, `workload`, `default`. El valor `default` permite conectar con un Service Principal.
- DatabaseIdentityClientId: Es el id del cliente que se desea usar para la autenticación asociado a un Service Principal o User Managed Identity.
- DatabaseIdentityClientSecret: Es el secreto del cliente que se desea usar para la autenticación asociado a un Service Principal.
- DatabaseIdentityTenantId: Es el id del tenant al que pertenece la organización.
- DatabaseEndpoint: Es la URL de la base de datos.
- DatabaseName: Es el nombre de la base de datos.
- DatabaseContainerName: Es el nombre del contenedor de la base de datos.

**Consideraciones**

- La propiedad `IsEncypted` debe mantenerse en `false` debido a que se empleará una estrategia de Key Vault para almacenar los secretos de la aplicación. Si se establece en `true`, la función no podrá acceder a las propiedades del archivo `local.settings.json` y se generará un error al intentar iniciar la función.
- A nivel de la autencición de las funciones debe usarse `AuthorizationLevel.FUNCTION`, ya que es una manera de proteger las funciones de accesos no autorizados.
- Las propiedades que deben ser cargadas al recurso Azure Function deben de obtener los secretos desde Key Vault empleando una conexión como la siguiente:

```
```

```
```

| 1 | Microsoft.KeyVault(SecretUri=https://$keyVaultName.vault.azure.net/secrets/$secretName/) |
| --- | --- |

Por ejemplo:

```
```

```
```

| 1 | Microsoft.KeyVault(SecretUri=https://arqdig-poc-dev.vault.azure.net/secrets/TOKEN_POC/) |
| --- | --- |
