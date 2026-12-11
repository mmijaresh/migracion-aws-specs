---
title: "PostgreSQL con Passwordless"
module: "CoE Seguridad"
source_html: "05.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# PostgreSQL con Passwordless[](05_PostgreSQL%20con%20Passwordless.md)

## Introdución[](05_PostgreSQL%20con%20Passwordless.md)

El presente documento tiene como objetivo describir los pasos necesarios para la configuración y ejecución de microservicios que requieren conectarse con PostgreSQL empleando Passwordless como control de acceso.

## Configuración[](05_PostgreSQL%20con%20Passwordless.md)

### Acceso[](05_PostgreSQL%20con%20Passwordless.md)

El acceso a la base de datos debe de ser restrictivo, por lo que no se recomienda la habilitación de acceso público en su lugar usar [Private Endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview). En el caso de que sea necesario conectarse desde una ip pública se debe de habilitar la regla en el "Firewall".

![AddRuleToFirewall](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/im-postgret-addRuleToFirewall.jpg)

Así mismo, se debe de deshabilitar el acceso por cadena de conexión con usuarios locales con diferentes permisos.

```
```

```
```

| 1 2 3 4 5 | az postgres flexible-server update \   --name $postgresqlServiceName \   --resource-group $resourceGroup \   --active-directory-auth Enabled \   --password-auth Disabled |
| --- | --- |

De esta manera se fuerza que el acceso a la base de datos sea mediante los usuarios registrados en Entra ID.

Considerar crear una cuenta administradora para realizar acciones que requieran privilegios elevados dentro de la base de datos.

```
```

```
```

| 1 2 3 4 5 6 | az postgres flexible-server ad-admin create \   --server-name $postgresqlServiceName \   --resource-group $resourceGroup \   --display-name $displayNameInEntraId \   --object-id $objectIdUserInEntraId \   --type $type |
| --- | --- |

Tener en cuenta que el valor de la variable $objectIdUserInEntraId lo puedes obtener desde el mismo portal en Entra ID o con comando `az cli`:

```
```

```
```

| 1 2 3 4 | az ad user show \   --id $userEmail \   --query "id" \   --output tsv |
| --- | --- |

o

```
```

```
```

| 1 2 3 4 | az ad group show \   --group $displayGroupName \   --query "id" \   --output tsv |
| --- | --- |

Adicionalmente, el valor de $type se debe de definir unicamente con "User","Group" o "ServicePrincipal".

### Asignación de roles y usuarios[](05_PostgreSQL%20con%20Passwordless.md)

Nota: para ejecutar las sentencias sql debes primero habilitar las siguientes opciones a nivel de infraestructura en el recurso de base de datos (después de migrar todos los microservicios a MI debes cambiar a la autenticacion por Microsoft Entra authentication only).

![MI-0](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI4.png)

![MI-01](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI4-1.png)

1. Se debe de ingresar a la base de datos ya sea por `psql` o mediante un software de gestión de base de datos como [DBeaver](https://dbeaver.io/) entre otros. Considerar que para obtener la contraseña o en este caso el token de acceso se debe ejecutar el siguiente comando:

```
```

```
```

| 1 2 3 4 | az account get-access-token \   --resource https://ossrdbms-aad.database.windows.net \   --query accessToken \   --output tsv |
| --- | --- |

1. Ejecutar el siguiente comando para asignar los permisos necesarios al rol.

```
```

```
```

| 1 | SELECT * FROM pgaadauth_create_principal_with_oid($displayNameInEntraId, $objectIdUserInEntraId, $objectType,$isAdmin, $isMfa) |
| --- | --- |

Como premisa para ejecutar este comando en la base de datos, se debe de contemplar que el valor de $objectType pueden ser "user", "group" o "service". El último valor "service" se aplica tanto para "Managed Identity" como "Service Principal".

[!IMPORTANT]
Los valores de $isAdmin y $isMfa son booleanos, por lo que se debe de definir como "true" o "false". Solo aplicar el valor "true" si es necesario según corresponda, de lo contrario usar el valor "false" por defecto.

### Permisos[](05_PostgreSQL%20con%20Passwordless.md)

Se requiere asignar permisos para los roles creados previamente para ello se requiere definir el alcance de lo que realizará cada usuario o aplicación registrada:

```
```

```
```

| 1 | GRANT [TRIGGER\|REFERENCES\|TRUNCATE\|SELECT\|INSERT\|UPDATE\|DELETE] ON TABLE $tableName TO $displayNameEntraId; |
| --- | --- |

Además de trabajar con secuencias se de asignar el siguiente permiso:

```
```

```
```

| 1 | GRANT [SELECT\|UPDATE] ON SEQUENCE $sequenceId TO $displayNameEntraId; |
| --- | --- |

## Proceso[](05_PostgreSQL%20con%20Passwordless.md)

Para activar el Management Identity en los aks se debe ejecutar el siguiente Pipeline.
El proceso activa el uso de Manager Identities que se asigna al AKS por medio autmatico:

[Proceso 1](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview?tabs=dotnet)

[Proceso 2](https://azure.github.io/azure-workload-identity/docs/)

[Proceso Automatizado Pipeline](https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_dev/job/aks-workload/)

![MI-1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI1.png)

![MI-2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI2-1.png)

Para activar el microservicio con Managed Identity automatico se debe realizar lo siguiente al desplegar el microservicio:

![MI-3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/MI3-1.png)

## Repositorio[](05_PostgreSQL%20con%20Passwordless.md)

[Bitbucket](https://bitbucket.org/telefonica-peru/ms-genesis-impostgresql/src/4ff6bd6606f5e2d2a3fc62f48d24da974c7fb92b/?at=feature%2Fmi)

## Pipeline[](05_PostgreSQL%20con%20Passwordless.md)

[Jenkins](https://jenkins.genesiswebapps.net/job/arqdig_dev/job/Backend/job/ms-genesis-impostgresql/)

## Aplicación[](05_PostgreSQL%20con%20Passwordless.md)

### Microservicios[](05_PostgreSQL%20con%20Passwordless.md)

1. Para mantener un proceso con alto rendimiento se utilizará R2DBC para mantener la conexión con la base de datos, se debe de añadir lo siguiente en `dependencies` en el archivo `pom.xml`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 | <dependency>     <groupId>org.springframework.boot</groupId>     <artifactId>spring-boot-starter-data-r2dbc</artifactId>   </dependency>    <dependency>   <groupId>org.postgresql</groupId>   <artifactId>r2dbc-postgresql</artifactId>   </dependency>    <dependency>     <groupId>org.springframework.data</groupId>     <artifactId>spring-data-r2dbc</artifactId>   </dependency>    <dependency>     <groupId>io.r2dbc</groupId>     <artifactId>r2dbc-pool</artifactId>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-identity</artifactId>     <version>1.15.4</version>     <scope>compile</scope>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-core</artifactId>     <version>1.54.1</version>   </dependency>    <dependency>     <groupId>org.reactivestreams</groupId>     <artifactId>reactive-streams</artifactId>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-api</artifactId>   </dependency>    <dependency>     <groupId>io.r2dbc</groupId>     <artifactId>r2dbc-spi</artifactId>     <version>1.0.0.RELEASE</version>   </dependency>    <dependency>     <groupId>jakarta.persistence</groupId>     <artifactId>jakarta.persistence-api</artifactId>   </dependency>    <dependency>     <groupId>org.springframework.data</groupId>     <artifactId>spring-data-commons</artifactId>   </dependency>    <dependency>     <groupId>org.springframework.data</groupId>     <artifactId>spring-data-relational</artifactId>   </dependency>    <dependency>     <groupId>org.springframework</groupId>     <artifactId>spring-r2dbc</artifactId>   </dependency> |
| --- | --- |

Adicionalmente se debe añadir lo siguiente en `ignoredUnusedDeclaredDependencies`:

```
```

```
```

| 1 2 3 | <ignoredUnusedDeclaredDependency>org.springframework.boot:spring-boot-starter-data-r2dbc:jar::</ignoredUnusedDeclaredDependency>   <ignoredUnusedDeclaredDependency>jakarta.persistence:jakarta.persistence-api:jar::</ignoredUnusedDeclaredDependency>   <ignoredUnusedDeclaredDependency>org.postgresql:r2dbc-postgresql:jar::</ignoredUnusedDeclaredDependency> |
| --- | --- |

[!IMPORTANT]
No se estan definiendo las versiones de las dependencias de spring boot, ya que se está usando la gestión de dependencias de la versión 3.3.7.

1. Modificar en la clase principal de ejecución `*Application.java` y modificar la línea

```
```

```
```

| 1 | @SpringBootApplication |
| --- | --- |

Por

```
```

```
```

| 1 | @SpringBootApplication(exclude = { org.springframework.boot.autoconfigure.data.r2dbc.R2dbcDataAutoConfiguration.class })` |
| --- | --- |

1. Crear una clase que gestionará los tokens que permitirán almacenarlos en cache para las conexiones de la base de datos.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 | package com.tdp.ms.replaceWithPackageName.config;  import static io.r2dbc.spi.ConnectionFactoryOptions.PASSWORD;  import java.time.Duration; import java.time.OffsetDateTime; import java.time.ZoneOffset;  import org.reactivestreams.Publisher;  import com.azure.core.credential.AccessToken; import com.azure.core.credential.TokenCredential; import com.azure.core.credential.TokenRequestContext;  import io.r2dbc.spi.Connection; import io.r2dbc.spi.ConnectionFactories; import io.r2dbc.spi.ConnectionFactory; import io.r2dbc.spi.ConnectionFactoryMetadata; import io.r2dbc.spi.ConnectionFactoryOptions; import lombok.RequiredArgsConstructor; import reactor.core.publisher.Mono;  @RequiredArgsConstructor public class TokenAwareConnectionFactory implements ConnectionFactory {    private final TokenCredential credential;   private final ConnectionFactoryOptions baseOptions;    private static final String SCOPE = "https://ossrdbms-aad.database.windows.net/.default";   private static final Duration RENEW_BEFORE = Duration.ofMinutes(5);    private volatile AccessToken cachedToken;    private Mono<String> getCachedToken() {     return Mono.defer(() -> {       OffsetDateTime now = OffsetDateTime.now(ZoneOffset.UTC);       if (cachedToken != null &&           cachedToken.getExpiresAt().isAfter(now.plus(RENEW_BEFORE))) {         return Mono.just(cachedToken.getToken());       }        return credential.getToken(new TokenRequestContext().addScopes(SCOPE))           .map(token -> {             this.cachedToken = token;             return token.getToken();           });     });   }    @Override   public Publisher<? extends Connection> create() {     return getCachedToken()         .map(token -> {           ConnectionFactoryOptions optionsWithToken = ConnectionFactoryOptions.builder()               .from(baseOptions)               .option(PASSWORD, token)               .build();           return ConnectionFactories.get(optionsWithToken);         })         .flatMapMany(ConnectionFactory::create);   }    @Override   public ConnectionFactoryMetadata getMetadata() {     return () -> "TokenAwareConnectionFactory";   } } |
| --- | --- |

1. Crear una clase de configuración para conectarse y manejar los pools de la base de datos.

```
```

```
```

| 1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45  46  47  48  49  50  51  52  53  54  55  56  57  58  59  60  61  62  63  64  65  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80  81  82  83  84  85  86  87  88  89  90  91  92  93  94  95  96  97  98  99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155 156 157 158 159 160 161 162 163 164 165 166 167 | package com.tdp.ms.replaceWithPackageName.config;  import static io.r2dbc.spi.ConnectionFactoryOptions.DATABASE; import static io.r2dbc.spi.ConnectionFactoryOptions.DRIVER; import static io.r2dbc.spi.ConnectionFactoryOptions.HOST; import static io.r2dbc.spi.ConnectionFactoryOptions.PORT; import static io.r2dbc.spi.ConnectionFactoryOptions.SSL; import static io.r2dbc.spi.ConnectionFactoryOptions.USER;  import java.time.Duration;  import org.springframework.beans.factory.annotation.Value; import org.springframework.context.annotation.Bean; import org.springframework.context.annotation.Configuration; import org.springframework.context.annotation.Primary; import org.springframework.data.r2dbc.core.R2dbcEntityTemplate; import org.springframework.data.r2dbc.dialect.MySqlDialect; import org.springframework.data.r2dbc.dialect.R2dbcDialect; import org.springframework.data.r2dbc.repository.config.EnableR2dbcRepositories; import org.springframework.r2dbc.core.DatabaseClient;  import com.azure.core.credential.TokenCredential; import com.azure.identity.AzureCliCredentialBuilder; import com.azure.identity.ClientSecretCredentialBuilder; import com.azure.identity.ManagedIdentityCredentialBuilder; import com.azure.identity.WorkloadIdentityCredentialBuilder;  import io.r2dbc.pool.ConnectionPool; import io.r2dbc.pool.ConnectionPoolConfiguration; import io.r2dbc.spi.ConnectionFactory; import io.r2dbc.spi.ConnectionFactoryOptions; import io.r2dbc.spi.Option; import lombok.extern.slf4j.Slf4j;  @Slf4j @Configuration @EnableR2dbcRepositories public class R2dbcConfig {    @Value("${database.host:none}")   private String host;    @Value("${database.port:5432}")   private int port;    @Value("${database.name:none}")   private String dbName;    @Value("${database.username:none}")   private String dbUsername;    @Value("${database.identity.credential-type:none}")   private String credentialType;    @Value("${database.identity.client-id:none}")   private String clientId;    @Value("${database.identity.client-secret:none}")   private String clientSecret;    @Value("${database.identity.tenant-id:none}")   private String tenantId;    @Primary   @Bean   public ConnectionPool connectionFactory(TokenCredential tokenCredential) {     ConnectionFactoryOptions baseOptions = ConnectionFactoryOptions.builder()         .option(DRIVER, "postgresql")         .option(HOST, this.host)         .option(PORT, this.port)         .option(DATABASE, this.dbName)         .option(USER, this.dbUsername)         .option(SSL, true)         .option(Option.valueOf("useServerPrepStmts"), true)         .build();      var tokenFactory = new TokenAwareConnectionFactory(tokenCredential, baseOptions);     var poolConfig = ConnectionPoolConfiguration.builder(tokenFactory)         .initialSize(10)         .maxSize(50)         .maxIdleTime(Duration.ofMinutes(30))         .maxCreateConnectionTime(Duration.ofSeconds(5))         .build();      return new ConnectionPool(poolConfig);   }    @Bean   public R2dbcDialect mysqlDialect() {     return MySqlDialect.INSTANCE;   }    @Bean   public DatabaseClient databaseClient(ConnectionFactory connectionFactory, R2dbcDialect dialect) {     return DatabaseClient.builder()         .connectionFactory(connectionFactory)         .bindMarkers(dialect.getBindMarkersFactory())         .build();   }    @Bean   public R2dbcEntityTemplate r2dbcEntityTemplate(DatabaseClient databaseClient, R2dbcDialect dialect) {     return new R2dbcEntityTemplate(databaseClient, dialect);   }    @Bean   public TokenCredential tokenCredential() {     switch (credentialType.toLowerCase()) {       case "user-msi":         log.info("User MSI credentials will be used");         return new ManagedIdentityCredentialBuilder()             .clientId(clientId)             .build();        case "system-msi":         log.info("System MSI credentials will be used");         return new ManagedIdentityCredentialBuilder()             .build();        case "cli":         log.info("Azure CLI credentials will be used");         return new AzureCliCredentialBuilder()             .build();        case "workload":         log.info("Workload credentials will be used");         return new WorkloadIdentityCredentialBuilder()             .tenantId(System.getenv("AZURE_TENANT_ID"))             .clientId(System.getenv("AZURE_CLIENT_ID"))             .tokenFilePath(System.getenv("AZURE_FEDERATED_TOKEN_FILE"))             .build();        default:         log.info("Service Principal credentials will be used");         return new ClientSecretCredentialBuilder()             .clientId(this.clientId)             .clientSecret(this.clientSecret)             .tenantId(this.tenantId)             .build();     }    } }```  5. Crear una clase DAO para obtener los datos de la base de datos.  ```java package com.tdp.ms.replaceWithPackageName.model;  import org.springframework.data.annotation.Id; import org.springframework.data.relational.core.mapping.Table; import lombok.AllArgsConstructor; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @Table(name = "greeting") @NoArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageDao {    @Id   private Long id;   private String message;  } |
| --- | --- |

[!IMPORTANT]
Se debe de reemplazar el valor de parámetro `name` en la anotación `@Table` por el nombre de la tabla que se desea usar.

1. Crear las clases DTOs para las peticiones y respuestas del servicio.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 | package com.tdp.ms.replaceWithPackageName.model;  import jakarta.validation.constraints.NotEmpty; import lombok.AllArgsConstructor; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageRequestDto {   public static final String MSG_NOT_EMPTY = "no puede quedar sin valor";    @NotEmpty(message = MSG_NOT_EMPTY)   private String message;  } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | package com.tdp.ms.replaceWithPackageName.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.EqualsAndHashCode; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor @EqualsAndHashCode(callSuper = false) public class MessageResponseDto {   private Long id;   private String message; } |
| --- | --- |

1. Crear la interfaz para obtener las operaciones empleando R2DBC.

```
```

```
```

| 1 2 3 4 5 6 7 8 | package com.tdp.ms.replaceWithPackageName.repository;  import org.springframework.data.repository.reactive.ReactiveCrudRepository; import com.tdp.ms.replaceWithPackageName.model.MessageDao;  public interface MessageRepository extends ReactiveCrudRepository<MessageDao, Long> { } |
| --- | --- |

1. En la clase de implementación de lógica de negocio se debe de asociar a la clase repositoriy para obtener los datos de la base de datos. Al emplear R2DBC se utiliza reactividad por lo que se debe de emplear `Mono` o `Flux`.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 | package com.tdp.ms.replaceWithPackageName.business.impl;  import com.tdp.ms.impostgresql.business.MessageService; import com.tdp.ms.impostgresql.model.MessageDao; import com.tdp.ms.impostgresql.model.MessageRequestDto; import com.tdp.ms.impostgresql.model.MessageResponseDto; import com.tdp.ms.impostgresql.repository.MessageRepository; import org.springframework.beans.factory.annotation.Autowired; import org.springframework.stereotype.Service; import reactor.core.publisher.Mono; import reactor.core.publisher.Flux;  @Service public class MessageServiceImpl implements MessageService {    @Autowired   private MessageRepository messageRepository;    @Override   public Flux<MessageResponseDto> getAllMessages() {     return messageRepository.findAll()         .map(msg -> new MessageResponseDto(msg.getId(), msg.getMessage()));   }    @Override   public Mono<MessageResponseDto> getMessageById(Long id) {     return messageRepository.findById(id)         .map(msg -> new MessageResponseDto(msg.getId(), msg.getMessage()));   }    @Override   public Mono<MessageResponseDto> saveMessage(MessageRequestDto request) {     MessageDao messageDao = new MessageDao();     messageDao.setMessage(request.getMessage());     return messageRepository.save(messageDao)         .map(msg -> new MessageResponseDto(msg.getId(), msg.getMessage()));   }    @Override   public Mono<Void> deleteMessageById(Long id) {     return messageRepository.deleteById(id);   }  } |
| --- | --- |

1. En el archivo `application.yaml` se deben añadir estas propiedades, los datos sensibles deben seguir el lineamiento Azure KeyVault:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | database:   identity:     credential-type: workload     #client-id: none     #client-secret: none     #tenant-id: none   host: pg-arqdig-seguridad-dev.postgres.database.azure.com   port: 5432   name: postgres   username: MI-arqdig-psql-dev   resource: https://ossrdbms-aad.database.windows.net/.default |
| --- | --- |

Donde:

- credential-type: Es el tipo de autenticación que se desea usar, los valores son: `user-msi`, `system-msi`, `cli`, `workload`, `default`. El valor `default` permite conectar con un Service Principal.
- client-id: Es el id del cliente que se desea usar para la autenticación asociado a un Service Principal o User Managed Identity.
- client-secret: Es el secreto del cliente que se desea usar para la autenticación asociado a un Service Principal.
- tenant-id: Es el id del tenant al que pertenece la organización.
- host: Es el host de la base de datos.
- port: Es el puerto de la base de datos.
- name: Es el nombre de la base de datos.
- username: Es el nombre de usuario de la base de datos.

### Funciones[](05_PostgreSQL%20con%20Passwordless.md)

1. Se debe de añadir lo siguiente en `dependencies` en el archivo `pom.xml`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 | <dependency>     <groupId>org.postgresql</groupId>     <artifactId>postgresql<</artifactId>     <version>42.7.5</version>   </dependency>    <dependency>     <groupId>com.zaxxer</groupId>     <artifactId>HikariCP</artifactId>     <version>6.3.0</version>   </dependency>    <dependency>     <groupId>com.microsoft.azure.functions</groupId>     <artifactId>azure-functions-java-spi</artifactId>     <version>1.0.0</version>     <scope>provided</scope>   </dependency>    <dependency>     <groupId>com.google.dagger</groupId>     <artifactId>dagger</artifactId>     <version>2.56.2</version>   </dependency>    <dependency>     <groupId>com.google.dagger</groupId>     <artifactId>dagger-compiler</artifactId>     <version>2.56.2</version>     <scope>provided</scope>   </dependency>    <dependency>     <groupId>org.projectlombok</groupId>     <artifactId>lombok</artifactId>     <version>1.18.38</version>     <scope>provided</scope>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-api</artifactId>     <version>2.0.17</version>   </dependency>    <dependency>     <groupId>org.slf4j</groupId>     <artifactId>slf4j-simple</artifactId>     <version>2.0.17</version>   </dependency>    <dependency>     <groupId>com.azure</groupId>     <artifactId>azure-identity</artifactId>     <version>1.16.1</version>     <scope>compile</scope>   </dependency> |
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

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | package com.tdp.afn.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor public class MessageDao {   private Long id;   private String message; } |
| --- | --- |

1. Crear las clases DTOs para las peticiones y respuestas de la función:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | package com.tdp.afn.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor public class MessageRequestDto {   private String message; } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | package com.tdp.afn.model;  import lombok.AllArgsConstructor; import lombok.Data; import lombok.NoArgsConstructor;  @Data @NoArgsConstructor @AllArgsConstructor public class MessageResponseDto {   private Long id;   private String message; } |
| --- | --- |

1. Crear una clase de configuración para obtener todas las propiedades del archivo `loca.settings.json`:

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

1. Crear la clase que permitirá conectarse con la base de datos:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 | package com.tdp.afn.config;  import javax.sql.DataSource; import com.azure.core.credential.TokenCredential; import com.azure.core.credential.TokenRequestContext; import com.zaxxer.hikari.HikariConfig; import com.zaxxer.hikari.HikariDataSource; import lombok.RequiredArgsConstructor;  @RequiredArgsConstructor public class DataSourceProvider {    private final AppConfig appConfig;   private final TokenCredential tokenCredential;    private static final String AAD_SCOPE = "https://ossrdbms-aad.database.windows.net/.default";   private static final String JDBC_PREFIX = "jdbc:postgresql://";   private static final String JDBC_SSL_REQUIRE = "?sslmode=require";    public DataSource createDataSource() {     try {       String accessToken = tokenCredential           .getToken(new TokenRequestContext()               .addScopes(AAD_SCOPE))           .block()           .getToken();        HikariConfig hikariConfig = new HikariConfig();        StringBuilder jdbcUrlBuilder = new StringBuilder(JDBC_PREFIX);       jdbcUrlBuilder.append(appConfig.getDatabaseHost())           .append(":")           .append(appConfig.getDatabasePort())           .append("/")           .append(appConfig.getDatabaseName())           .append(JDBC_SSL_REQUIRE);        String jdbcUrl = jdbcUrlBuilder.toString();        hikariConfig.setJdbcUrl(jdbcUrl);       hikariConfig.setUsername(appConfig.getDatabaseUsername());       hikariConfig.setPassword(accessToken);       hikariConfig.setMaximumPoolSize(5);        return new HikariDataSource(hikariConfig);     } catch (Exception e) {       throw new RuntimeException("Failed to initialize DataSource", e);     }   } } |
| --- | --- |

1. Crear la clase de interfaz que será utilizada en las funciones:

```
```

```
```

| 1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37  38  39  40  41  42  43  44  45  46  47  48  49  50  51  52  53  54  55  56  57  58  59  60  61  62  63  64  65  66  67  68  69  70  71  72  73  74  75  76  77  78  79  80  81  82  83  84  85  86  87  88  89  90  91  92  93  94  95  96  97  98  99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155 156 157 158 159 160 161 162 163 164 165 166 167 168 169 170 171 172 173 174 175 176 177 178 179 180 181 182 183 184 185 186 187 188 189 190 191 192 193 194 195 196 197 198 199 200 201 202 203 204 205 206 207 208 209 210 211 212 213 214 215 216 217 218 219 220 221 222 223 224 225 226 | package com.tdp.afn.business;  import java.util.List; import java.util.Optional;  import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto;  public interface MessageService {   List<MessageResponseDto> getAllMessages();    Optional<MessageResponseDto> getMessageById(Long id);    MessageResponseDto saveMessage(MessageRequestDto message);    void deleteMessageById(Long id); }```  9. Crear la clase que implementa la interfaz `MessageService`:  ```java package com.tdp.afn.business.impl;  import java.util.List; import java.util.Optional; import java.util.stream.Collectors; import com.tdp.afn.model.MessageDao; import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto; import com.tdp.afn.repository.MessageRepository; import com.tdp.afn.business.MessageService; import lombok.RequiredArgsConstructor;  @RequiredArgsConstructor public class MessageServiceImpl implements MessageService {   private final MessageRepository messageRepository;    @Override   public List<MessageResponseDto> getAllMessages() {     return messageRepository.findAll().stream()         .map(response -> new MessageResponseDto(response.getId(), response.getMessage()))         .collect(Collectors.toList());   }    @Override   public Optional<MessageResponseDto> getMessageById(Long id) {     return messageRepository.findById(id)         .map(response -> new MessageResponseDto(response.getId(), response.getMessage()));   }    @Override   public MessageResponseDto saveMessage(MessageRequestDto requestMessage) {     MessageDao message = new MessageDao();     message.setMessage(requestMessage.getMessage());     MessageDao dao = messageRepository.save(message);     return new MessageResponseDto(dao.getId(), dao.getMessage());   }    @Override   public void deleteMessageById(Long id) {     messageRepository.deleteById(id);   } }```  10. Realizar el mismo proceso con las clases que permitirán realizar ejecuciones sobre la base de datos:  ```java package com.tdp.afn.repository;  import com.tdp.afn.model.MessageDao; import java.util.List; import java.util.Optional;  public interface MessageRepository {   List<MessageDao> findAll();    Optional<MessageDao> findById(Long id);    MessageDao save(MessageDao message);    void deleteById(Long id); }```  ```java package com.tdp.afn.repository.impl;  import java.sql.Connection; import java.sql.PreparedStatement; import java.sql.ResultSet; import java.sql.SQLException; import java.sql.Statement; import java.util.ArrayList; import java.util.List; import java.util.Optional; import javax.sql.DataSource; import com.tdp.afn.model.MessageDao; import com.tdp.afn.repository.MessageRepository; import lombok.RequiredArgsConstructor;  @RequiredArgsConstructor public class MessageRepositoryImpl implements MessageRepository {   private final DataSource dataSource;    @Override   public List<MessageDao> findAll() {     List<MessageDao> list = new ArrayList<>();     try (Connection conn = dataSource.getConnection();         PreparedStatement stmt = conn.prepareStatement("SELECT id, message FROM greeting");         ResultSet rs = stmt.executeQuery()) {        while (rs.next()) {         MessageDao m = new MessageDao();         m.setId(rs.getLong("id"));         m.setMessage(rs.getString("message"));         list.add(m);       }     } catch (SQLException e) {       throw new RuntimeException("DB Error", e);     }     return list;   }    @Override   public Optional<MessageDao> findById(Long id) {     try (Connection conn = dataSource.getConnection();         PreparedStatement stmt = conn.prepareStatement("SELECT id, message FROM greeting WHERE id = ?")) {       stmt.setLong(1, id);       ResultSet rs = stmt.executeQuery();       if (rs.next()) {         MessageDao m = new MessageDao();         m.setId(rs.getLong("id"));         m.setMessage(rs.getString("message"));         return Optional.of(m);       }       return Optional.empty();     } catch (SQLException e) {       throw new RuntimeException("DB Error", e);     }   }    @Override   public MessageDao save(MessageDao message) {     try (Connection conn = dataSource.getConnection()) {       conn.setAutoCommit(false);       PreparedStatement stmt = conn.prepareStatement(           "INSERT INTO greeting (message) VALUES (?)", Statement.RETURN_GENERATED_KEYS);       stmt.setString(1, message.getMessage());       stmt.executeUpdate();       ResultSet rs = stmt.getGeneratedKeys();       rs.next();       Long id = rs.getLong(1);       conn.commit();        MessageDao dao = new MessageDao();       dao.setId(id);       dao.setMessage(message.getMessage());       return dao;     } catch (SQLException e) {       throw new RuntimeException("Insert failed", e);     }   }    @Override   public void deleteById(Long id) {     try (Connection conn = dataSource.getConnection();         PreparedStatement stmt = conn.prepareStatement("DELETE FROM greeting WHERE id = ?")) {       stmt.setLong(1, id);       stmt.executeUpdate();     } catch (SQLException e) {       throw new RuntimeException("Delete failed", e);     }   } }```  11. Crear las clases principales asociadas a las funciones que se desean implementar. En este caso se implementarán tres funciones: `CreateMessageFunction`, `DeleteMessageByIdFunction`, `GetAllMessagesFunction` y `getMessageByIdFunction`.  ```java  package com.tdp.afn.function;  import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.model.MessageRequestDto; import com.tdp.afn.model.MessageResponseDto; import com.tdp.afn.business.MessageService;  public class CreateMessageFunction {    private final MessageService messageService;    @Inject   public CreateMessageFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("createMessage")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.POST }, route = "impostgresql/v1/messages", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<MessageRequestDto>> request,       final ExecutionContext context) {      context.getLogger().info("Request received to save message");      try {       MessageRequestDto dto = request.getBody().orElseThrow();       MessageResponseDto response = messageService.saveMessage(dto);       return request.createResponseBuilder(HttpStatus.CREATED)           .header("Content-Type", "application/json")           .body(response).build();     } catch (Exception e) {       context.getLogger().info("Error saving message" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error saving message: " + e.getMessage())           .build();     }   } } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 | package com.tdp.afn.function;  import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.microsoft.azure.functions.annotation.BindingName; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.business.MessageService;  public class DeleteMessageByIdFunction {    private final MessageService messageService;    @Inject   public DeleteMessageByIdFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("deleteMessageById")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.DELETE }, route = "impostgresql/v1/messages/{id}", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<String>> request,       @BindingName("id") Long id,       ExecutionContext context) {     context.getLogger().info("Request received to delete message by id");      try {       messageService.deleteMessageById(id);       return request.createResponseBuilder(HttpStatus.NO_CONTENT).build();     } catch (Exception e) {       context.getLogger().info("Error deleting message" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error deleting message by id: " + e.getMessage())           .build();     }   } } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 | package com.tdp.afn.function;  import java.util.List; import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.model.MessageResponseDto; import com.tdp.afn.business.MessageService;  public class GetAllMessagesFunction {    private final MessageService messageService;    @Inject   public GetAllMessagesFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("getAllMessages")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.GET }, route = "impostgresql/v1/messages", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<String>> request,       ExecutionContext context) {     context.getLogger().info("Request received to retrieve all messages");      try {       List<MessageResponseDto> messages = messageService.getAllMessages();       return request.createResponseBuilder(HttpStatus.OK)           .header("Content-Type", "application/json")           .body(messages)           .build();     } catch (Exception e) {       context.getLogger().info("Error retrieving messages" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error retrieving messages: " + e.getMessage())           .build();     }   } } |
| --- | --- |

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 | package com.tdp.afn.function;  import java.util.Optional; import javax.inject.Inject; import com.microsoft.azure.functions.ExecutionContext; import com.microsoft.azure.functions.HttpMethod; import com.microsoft.azure.functions.HttpRequestMessage; import com.microsoft.azure.functions.HttpResponseMessage; import com.microsoft.azure.functions.HttpStatus; import com.microsoft.azure.functions.annotation.AuthorizationLevel; import com.microsoft.azure.functions.annotation.BindingName; import com.microsoft.azure.functions.annotation.FunctionName; import com.microsoft.azure.functions.annotation.HttpTrigger; import com.tdp.afn.model.MessageResponseDto; import com.tdp.afn.business.MessageService;  public class GetMessageByIdFunction {    private final MessageService messageService;    @Inject   public GetMessageByIdFunction(MessageService messageService) {     this.messageService = messageService;   }    @FunctionName("getMessageById")   public HttpResponseMessage run(       @HttpTrigger(name = "req", methods = {           HttpMethod.GET }, route = "impostgresql/v1/messages/{id}", authLevel = AuthorizationLevel.ANONYMOUS) HttpRequestMessage<Optional<String>> request,       @BindingName("id") Long id,       ExecutionContext context) {     context.getLogger().info("Request received to retrieve message by id");      try {       MessageResponseDto message = messageService.getMessageById(id).get();       return request.createResponseBuilder(HttpStatus.OK)           .header("Content-Type", "application/json")           .body(message).build();     } catch (Exception e) {       context.getLogger().info("Error retrieving message" + e.getLocalizedMessage());       return request.createResponseBuilder(HttpStatus.INTERNAL_SERVER_ERROR)           .header("Content-Type", "application/json")           .body("Error retrieving message by id: " + e.getMessage())           .build();     }   } } |
| --- | --- |

1. Crear una interfaz que servirá para instanciar las clases con Dagger:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 | package com.tdp.afn.config;  import javax.inject.Singleton; import com.tdp.afn.function.CreateMessageFunction; import com.tdp.afn.function.DeleteMessageByIdFunction; import com.tdp.afn.function.GetAllMessagesFunction; import com.tdp.afn.function.GetMessageByIdFunction; import com.tdp.afn.module.FunctionModule; import dagger.Component;  @Singleton @Component(modules = FunctionModule.class) public interface FunctionComponent {   CreateMessageFunction buildCreateMessageFunction();    DeleteMessageByIdFunction buildDeleteMessageByIdFunction();    GetAllMessagesFunction buildGetAllMessagesFunction();    GetMessageByIdFunction buildGetMessageByIdFunction(); } |
| --- | --- |

1. Para instanciar las clases según la petición que llegue a la función se debe de realizar la injección a las clases:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 | package com.tdp.afn.factory;  import java.util.Map; import java.util.function.Supplier; import com.microsoft.azure.functions.spi.inject.FunctionInstanceInjector; import com.tdp.afn.config.DaggerFunctionComponent; import com.tdp.afn.config.FunctionComponent; import com.tdp.afn.function.CreateMessageFunction; import com.tdp.afn.function.DeleteMessageByIdFunction; import com.tdp.afn.function.GetAllMessagesFunction; import com.tdp.afn.function.GetMessageByIdFunction; import lombok.extern.slf4j.Slf4j;  @Slf4j public class FunctionFactory implements FunctionInstanceInjector {    private final FunctionComponent functionComponent = DaggerFunctionComponent.create();    private final Map<Class<?>, Supplier<?>> registry = Map.of(       CreateMessageFunction.class, functionComponent::buildCreateMessageFunction,       DeleteMessageByIdFunction.class, functionComponent::buildDeleteMessageByIdFunction,       GetAllMessagesFunction.class, functionComponent::buildGetAllMessagesFunction,       GetMessageByIdFunction.class, functionComponent::buildGetMessageByIdFunction);    @Override   public <T> T getInstance(Class<T> functionClass) {     Supplier<?> supplier = registry.get(functionClass);     if (supplier == null) {       log.error("No provider found for class: " + functionClass.getName());       throw new IllegalArgumentException("No provider found for class: " + functionClass.getName());     }      try {       Object instance = supplier.get();       return functionClass.cast(instance);     } catch (Exception e) {       log.error("Error creating instance: " + e.getMessage());       e.printStackTrace();       throw e;     }   }  } |
| --- | --- |

1. Dagger requiere de una clase que utilice la anotacion `Module` para que pueda instanciar las clases y parámetros que requieran:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 | package com.tdp.afn.module;  import javax.inject.Singleton; import javax.sql.DataSource; import com.azure.core.credential.TokenCredential; import com.tdp.afn.config.AppConfig; import com.tdp.afn.config.DataSourceProvider; import com.tdp.afn.repository.MessageRepository; import com.tdp.afn.repository.impl.MessageRepositoryImpl; import com.tdp.afn.security.CredentialProvider; import com.tdp.afn.business.MessageService; import com.tdp.afn.business.impl.MessageServiceImpl; import dagger.Module; import dagger.Provides;  @Module public class FunctionModule {    @Provides   @Singleton   public AppConfig provideAppConfig() {     return new AppConfig();   }    @Provides   @Singleton   public TokenCredential provideCredentialProvider(AppConfig appConfig) {     return CredentialProvider.resolveCredential(appConfig);   }    @Provides   @Singleton   public DataSourceProvider provideDataSourceProvider(AppConfig appConfig, TokenCredential tokenCredential) {     return new DataSourceProvider(appConfig, tokenCredential);   }    @Provides   @Singleton   public DataSource provideDataSource(DataSourceProvider dataSourceProvider) {     return dataSourceProvider.createDataSource();   }    @Provides   @Singleton   public MessageRepository provideMessageRepository(DataSource dataSource) {     return new MessageRepositoryImpl(dataSource);   }    @Provides   @Singleton   public MessageService provideMessageService(MessageRepository messageRepository) {     return new MessageServiceImpl(messageRepository);   }  } |
| --- | --- |

1. En el archivo `local.settings.json` se deben añadir las siguientes propiedades:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | {   "IsEncrypted": false,   "Values": {     "AzureWebJobsStorage": "UseDevelopmentStorage=true",     "FUNCTIONS_WORKER_RUNTIME": "java",     "DatabaseIdentityCredentialType": "user-msi",     "DatabaseIdentityClientId": "X-X-X-X",     "DatabaseIdentityClientSecret": "none",     "DatabaseIdentityTenantId": "none",     "DatabaseHost": "pg-arqdig-seguridad-dev.postgres.database.azure.com",     "DatabasePort": "5432",     "DatabaseName": "poc",     "DatabaseUsername": "MI-AKS-ARQDIG-DEV"   } } |
| --- | --- |

Donde:

- DatabaseIdentityCredentialType: Es el tipo de autenticación que se desea usar, los valores son: `user-msi`, `system-msi`, `cli`, `workload`, `default`. El valor `default` permite conectar con un Service Principal.
- DatabaseIdentityClientId: Es el id del cliente que se desea usar para la autenticación asociado a un Service Principal o User Managed Identity.
- DatabaseIdentityClientSecret: Es el secreto del cliente que se desea usar para la autenticación asociado a un Service Principal.
- DatabaseIdentityTenantId: Es el id del tenant al que pertenece la organización.
- DatabaseHost: Es el host de la base de datos.
- DatabasePort: Es el puerto de la base de datos.
- DatabaseName: Es el nombre de la base de datos.
- DatabaseUsername: Es el nombre del usuario de la base de datos.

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
