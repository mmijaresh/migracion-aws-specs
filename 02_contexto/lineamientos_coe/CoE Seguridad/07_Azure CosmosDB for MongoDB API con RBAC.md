---
title: "Azure CosmosDB for MongoDB API con RBAC"
module: "CoE Seguridad"
source_html: "07.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# Azure CosmosDB for MongoDB API con RBAC[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

## Introdución[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

El presente documento tiene como objetivo describir los pasos necesarios para la configuración y ejecución de microservicios que requieren conectarse con Azure CosmosDB for MongoDB API empleando Passwordless como control de acceso.

## Configuración[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

### Servidor[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

Para habilitar la funcionalidad de RBAC para usuarios en MongoDB se debe de tener la versión del servidor superior a 3.2.

### Acceso[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

El acceso a la base de datos debe de ser restrictivo, por lo que no se recomienda la habilitación de acceso público en su lugar usar [Private Endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview). En el caso de que sea necesario conectarse desde una ip pública se debe de habilitar la regla en el "Firewall".

![AddRuleToFirewall](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/mongodbapi-rbac/assets/addRuleToFirewall.jpg)

Así mismo, se debe de deshabilitar el acceso por cadena de conexión con usuarios locales con diferentes permisos.

```
```

```
```

| 1 2 3 4 | az cosmosdb update \   --name $comosDbServiceName \   --resource-group $resourceGroup \   --capabilities EnableMongoRoleBasedAccessControl |
| --- | --- |

De esta manera se fuerza que el acceso a la base de datos sea mediante los usuarios registrados con roles específicos.

### Asignación de roles y usuarios[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

1. Antes de crear los usuarios se debe de considerar bajo juicio experto que tipo de rol se debe de emplear:

#### Custom Roles[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

Para la creación de roles personalizados se debe realizar lo siguiente:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 | cat <<EOF > create_role.json {   "Id": "$databaseName.$customRoleName",   "RoleName": "$customRoleName",   "Type": "CustomRole",   "DatabaseName": "$databaseName",   "Privileges": [     {       "Resource": {         "Db": "$databaseName",         "Collection": "$collectionName"       },       "Actions": [         "insert",         "find",         "update",         "remove"       ]     }   ],   "Roles": [     {       "Role": "$anotherRoleName",       "Db": "$databaseName"     }   ] } EOF |
| --- | --- |

Las variables definidas en el archivo `create_role.json` son los siguientes:

| Variable | Descripción |
| --- | --- |
| databaseName | Nombre de la base de datos a la cual se requiere asociar el rol personalizado. |
| customRoleName | Nombre del rol personalizado que se desea crear. |
| collectionName | Nombre de la colección a la cual se requiere asociar el rol personalizado. |
| anotherRoleName | Nombre de otro rol que se requiere asociar al rol personalizado a nivel de privilegios. |

Una vez creado el archivo, se debe de ejecutar el siguiente comando para crear el rol en la base de datos:

```
```

```
```

| 1 2 3 4 | az cosmosdb mongodb role definition create \   --account-name $comosDbServiceName \   --resource-group $resourceGroup \   --body @create_role.json |
| --- | --- |

#### Built-in Roles[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

Se debe de elegir que rol emplear para el usuario, los roles disponibles son los siguientes:

| Acción | read | readWrite | dbAdmin | dbOwner |
| --- | --- | --- | --- | --- |
| changeStream | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes |
| collStats | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes |
| listCollections | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes |
| listIndexes | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes |
| createCollection | ✖️ No | ✅ Yes | ✅ Yes | ✅ Yes |
| createIndex | ✖️ No | ✅ Yes | ✅ Yes | ✅ Yes |
| dropCollection | ✖️ No | ✅ Yes | ✅ Yes | ✅ Yes |
| dbStats | ✖️ No | ✖️ No | ✅ Yes | ✅ Yes |
| dropDatabase | ✖️ No | ✖️ No | ✅ Yes | ✅ Yes |
| reIndex | ✖️ No | ✖️ No | ✅ Yes | ✅ Yes |
| find | ✅ Yes | ✅ Yes | ✖️ No | ✅ Yes |
| killCursors | ✅ Yes | ✅ Yes | ✖️ No | ✅ Yes |
| dropIndex | ✖️ No | ✅ Yes | ✅ Yes | ✅ Yes |
| insert | ✖️ No | ✅ Yes | ✖️ No | ✅ Yes |
| remove | ✖️ No | ✅ Yes | ✖️ No | ✅ Yes |
| update | ✖️ No | ✅ Yes | ✖️ No | ✅ Yes |

Se puede encontrar mayor información sobre como configurar RBAC en MongoDB en el siguiente [link](https://learn.microsoft.com/en-us/azure/cosmos-db/mongodb/how-to-setup-rbac)

1. Para la creación del usuario basados en roles en la base de datos se debe ejecutar el siguiente comando:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | cat <<EOF > create_user.json {   "Id": "$databaseName.$userName",   "UserName": "$userName",   "Password": "$password",   "DatabaseName": "$databaseName",   "CustomData": "$someRandomInfo",   "Mechanisms": "SCRAM-SHA-256",   "Roles": [     {       "Role": "$roleName",       "Db": "$databaseName"     }   ] } EOF |
| --- | --- |

Las variables definidas en el archivo `create_user.json` son los siguientes:

| Variable | Descripción |
| --- | --- |
| databaseName | Nombre de la base de datos a la cual se requiere asociar el usuario. |
| userName | Nombre del usuario que se desea crear. |
| password | Contraseña del usuario que se desea crear. |
| someRandomInfo | Información adicional que se desea añadir del usuario |
| roleName | Nombre del rol que se desea asignar al usuario. |

Una vez creado el archivo, se debe de ejecutar el siguiente comando para crear el usuario en la base de datos:

```
```

```
```

| 1 2 3 4 | az cosmosdb mongodb user definition create \   --account-name $cosmosDbServiceName \   --resource-group $resourceGroup \   --body @create_user.json |
| --- | --- |

1. Se debe de ingresar a la base de datos ya sea por [mongosh](https://www.mongodb.com/docs/mongodb-shell/install/) o mediante un software de gestión de base de datos como [Studio 3T](https://studio3t.com/) entre otros. La manera de obtener una cadena de conexión es bajo el siguiente formato:

```
```

```
```

| 1 | mongodb://$userName:$password@$cosmosDbServiceName.mongo.cosmos.azure.com:10255/?ssl=true&replicaSet=globaldb&retrywrites=false&authSource=$databaseName&authMechanism=SCRAM-SHA-256 |
| --- | --- |

[!IMPORTANT]
Dependendiendo del rol asociado al usuario podrá ejecutar las acciones permitidas en la base de datos.

## Aplicación[](07_Azure%20CosmosDB%20for%20MongoDB%20API%20con%20RBAC.md)

1. Para mantener un proceso con alto rendimiento se utilizará MongoDB reactivo para mantener la conexión con la base de datos, se debe de añadir lo siguiente en `dependencies` en el archivo `pom.xml`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 | <dependency>     <groupId>org.springframework.boot</groupId>   <artifactId>spring-boot-starter-data-mongodb-reactive</artifactId>   </dependency>    <dependency>     <groupId>org.springframework.data</groupId>     <artifactId>spring-data-mongodb</artifactId>   </dependency>    <dependency>     <groupId>org.springframework.data</groupId>     <artifactId>spring-data-commons</artifactId>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-api</artifactId>   </dependency> |
| --- | --- |

Adicionalmente se debe añadir lo siguiente en `ignoredUnusedDeclaredDependencies`:

```
```

```
```

| 1 | <ignoredUnusedDeclaredDependency>org.springframework.boot:spring-boot-starter-data-mongodb-reactive:jar::</ignoredUnusedDeclaredDependency> |
| --- | --- |

[!IMPORTANT]
No se estan definiendo las versiones de las dependencias de spring boot, ya que se está usando la gestión de dependencias de la versión 3.3.7.

1. Crear una clase DAO para obtener los datos de la base de datos.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 | package com.tdp.ms.replaceWithPackageName.model;  import org.springframework.data.annotation.Id; import org.springframework.data.mongodb.core.mapping.Document; import lombok.AllArgsConstructor; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @Document(collection = "greeting") @NoArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageDao {   @Id   private String id;   private String message;   private String language;   private String author; } |
| --- | --- |

1. Crear la interfaz para obtener las operaciones empleando MongoDB reactivo en los escenarios que no sean operaciones complejas. De requerir personalizar las consultas se puede usar `@Query`, por ejemplo: `@Query("{accountNum:'?0'}")`

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | package com.tdp.ms.replaceWithPackageName.repository;  import org.springframework.data.mongodb.repository.Query; import org.springframework.data.mongodb.repository.ReactiveMongoRepository; import org.springframework.data.mongodb.repository.Update; import reactor.core.publisher.Mono; import com.tdp.ms.replaceWithPackageName.model.MessageDao;  public interface MessageRepository extends ReactiveMongoRepository<MessageDao, String> { } |
| --- | --- |

1. En los casos que se requiera algo más elaborado, se debe de emplear `Templates` de MongoDB:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 | package com.tdp.ms.replaceWithPackageName.template;  import static org.springframework.data.mongodb.core.query.Criteria.where; import static org.springframework.data.mongodb.core.query.Query.query; import static org.springframework.data.mongodb.core.query.Update.update;  import com.tdp.ms.replaceWithPackageName.model.MessageDao; import com.tdp.ms.replaceWithPackageName.model.MessageRequestDto; import org.springframework.data.mongodb.core.FindAndModifyOptions; import org.springframework.data.mongodb.core.ReactiveMongoTemplate; import org.springframework.data.mongodb.core.query.Criteria; import org.springframework.data.mongodb.core.query.Query; import org.springframework.data.mongodb.core.query.Update; import org.springframework.stereotype.Service; import org.springframework.beans.factory.annotation.Autowired; import reactor.core.publisher.Flux;  @Service public class MessageTemplate {      @Autowired     private ReactiveMongoTemplate template;      public Flux<MessageDao> findByMultipleCriteria(MessageRequestDto request) {         Query query = new Query();         if (request.getLanguage() != null) {             query.addCriteria(Criteria.where("language").is(request.getLanguage()));         }         if (request.getAuthor() != null) {             query.addCriteria(Criteria.where("author").is(request.getAuthor()));         }         if (request.getMessage() != null) {             query.addCriteria(Criteria.where("message").regex(".*" + request.getMessage() + ".*", "i"));         }         return template.find(query, MessageDao.class);     }  } |
| --- | --- |

1. 

En la clase de implementación de lógica de negocio se debe de asociar a la clase repositoriy para obtener los datos de la base de datos. Al emplear CosmosDB con reactividad se debe de emplear `Mono` o `Flux`.

2. 

En el archivo `application.yaml` se deben añadir estas propiedades:

```
```

```
```

| 1 2 3 4 5 | spring:   data:     mongodb:       uri: mongodb://localhost       database: poc |
| --- | --- |

Donde:

- uri: Es la cadena de conexión asociada al usuario que tiene roles mediante RBAC.
- database: Nombre de la base de datos con la que se ha brindado el permiso para ejecutar acciones el usuario.
