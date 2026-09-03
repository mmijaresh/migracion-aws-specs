# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Vista General > ¿Qué es CoE Seguridad?
**Ruta original:** `Vista General/¿Qué es CoE Seguridad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/what-is-coe-security/

# ¿Qué es CoE Seguridad?

A medida que la transformación digital y la adopción de la nube avanzan, la ciberseguridad en el contexto de aplicaciones e infraestructura en la nube se convierte en una prioridad estratégica para las empresas. Un entorno de trabajo en la nube permite escalabilidad y flexibilidad sin precedentes, pero también introduce nuevas complejidades y riesgos. En este proyecto empresarial, exploraremos cómo las organizaciones pueden implementar y gestionar la seguridad en aplicaciones e infraestructura cloud para asegurar su continuidad operativa y proteger sus activos más críticos. 

El objetivo que nos planteamos es proporcionar un enfoque integral que permita a la empresa: 

- Asegurar sus aplicaciones y datos en la nube frente a amenazas cibernéticas. 
- Optimizar la gestión de riesgos con una estrategia de seguridad robusta adaptada a entornos cloud. 
- Garantizar el cumplimiento normativo y proteger la reputación empresarial.

---

# SECCION: Lineamiento > Gestión de Identidades - MongoApi (RBAC)
**Ruta original:** `Lineamiento/Gestión de Identidades - MongoApi (RBAC).md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/mongodbapi-rbac/

# Azure CosmosDB for MongoDB API con RBAC

## Introdución

El presente documento tiene como objetivo describir los pasos necesarios para la configuración y ejecución de microservicios que requieren conectarse con Azure CosmosDB for MongoDB API empleando Passwordless como control de acceso. 

## Configuración

### Servidor

Para habilitar la funcionalidad de RBAC para usuarios en MongoDB se debe de tener la versión del servidor superior a 3.2. 

### Acceso

El acceso a la base de datos debe de ser restrictivo, por lo que no se recomienda la habilitación de acceso público en su lugar usar [Private Endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview). En el caso de que sea necesario conectarse desde una ip pública se debe de habilitar la regla en el "Firewall". 

![AddRuleToFirewall](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/mongodbapi-rbac/assets/addRuleToFirewall.jpg) 

Así mismo, se debe de deshabilitar el acceso por cadena de conexión con usuarios locales con diferentes permisos. 

```
1
2
3
4
```

```
az cosmosdb update \
  --name $comosDbServiceName \
  --resource-group $resourceGroup \
  --capabilities EnableMongoRoleBasedAccessControl

```
|  |  |

De esta manera se fuerza que el acceso a la base de datos sea mediante los usuarios registrados con roles específicos. 

### Asignación de roles y usuarios

1. Antes de crear los usuarios se debe de considerar bajo juicio experto que tipo de rol se debe de emplear: 

#### Custom Roles

Para la creación de roles personalizados se debe realizar lo siguiente: 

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
```

```
cat < create_role.json
{
  "Id": "$databaseName.$customRoleName",
  "RoleName": "$customRoleName",
  "Type": "CustomRole",
  "DatabaseName": "$databaseName",
  "Privileges": [
    {
      "Resource": {
        "Db": "$databaseName",
        "Collection": "$collectionName"
      },
      "Actions": [
        "insert",
        "find",
        "update",
        "remove"
      ]
    }
  ],
  "Roles": [
    {
      "Role": "$anotherRoleName",
      "Db": "$databaseName"
    }
  ]
}
EOF

```
|  |  |

Las variables definidas en el archivo `create_role.json` son los siguientes: 

| Variable | Descripción |
| --- | --- |
| databaseName | Nombre de la base de datos a la cual se requiere asociar el rol personalizado. |
| customRoleName | Nombre del rol personalizado que se desea crear. |
| collectionName | Nombre de la colección a la cual se requiere asociar el rol personalizado. |
| anotherRoleName | Nombre de otro rol que se requiere asociar al rol personalizado a nivel de privilegios. |

Una vez creado el archivo, se debe de ejecutar el siguiente comando para crear el rol en la base de datos: 

```
1
2
3
4
```

```
az cosmosdb mongodb role definition create \
  --account-name $comosDbServiceName \
  --resource-group $resourceGroup \
  --body @create_role.json

```
|  |  |

#### Built-in Roles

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
cat < create_user.json
{
  "Id": "$databaseName.$userName",
  "UserName": "$userName",
  "Password": "$password",
  "DatabaseName": "$databaseName",
  "CustomData": "$someRandomInfo",
  "Mechanisms": "SCRAM-SHA-256",
  "Roles": [
    {
      "Role": "$roleName",
      "Db": "$databaseName"
    }
  ]
}
EOF

```
|  |  |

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
1
2
3
4
```

```
az cosmosdb mongodb user definition create \
  --account-name $cosmosDbServiceName \
  --resource-group $resourceGroup \
  --body @create_user.json

```
|  |  |

1. Se debe de ingresar a la base de datos ya sea por [mongosh](https://www.mongodb.com/docs/mongodb-shell/install/) o mediante un software de gestión de base de datos como [Studio 3T](https://studio3t.com/) entre otros. La manera de obtener una cadena de conexión es bajo el siguiente formato: 

```
1
```

```
mongodb://$userName:$password@$cosmosDbServiceName.mongo.cosmos.azure.com:10255/?ssl=true&replicaSet=globaldb&retrywrites=false&authSource=$databaseName&authMechanism=SCRAM-SHA-256

```
|  |  |

[!IMPORTANT]
Dependendiendo del rol asociado al usuario podrá ejecutar las acciones permitidas en la base de datos. 

## Aplicación

1. Para mantener un proceso con alto rendimiento se utilizará MongoDB reactivo para mantener la conexión con la base de datos, se debe de añadir lo siguiente en `dependencies` en el archivo `pom.xml`: 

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
```

```
  
    org.springframework.boot
  spring-boot-starter-data-mongodb-reactive
  

  
    org.springframework.data
    spring-data-mongodb
  

  
    org.springframework.data
    spring-data-commons
  

  
    org.slf4j
    slf4j-api
  

```
|  |  |

Adicionalmente se debe añadir lo siguiente en `ignoredUnusedDeclaredDependencies`: 

```
1
```

```
  org.springframework.boot:spring-boot-starter-data-mongodb-reactive:jar::

```
|  |  |

[!IMPORTANT]
No se estan definiendo las versiones de las dependencias de spring boot, ya que se está usando la gestión de dependencias de la versión 3.3.7. 

1. Crear una clase DAO para obtener los datos de la base de datos. 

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
```

```
package com.tdp.ms.replaceWithPackageName.model;

import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.EqualsAndHashCode;
import lombok.NoArgsConstructor;

@Data
@Document(collection = "greeting")
@NoArgsConstructor
@EqualsAndHashCode(callSuper = false)
public class MessageDao {
  @Id
  private String id;
  private String message;
  private String language;
  private String author;
}

```
|  |  |

1. Crear la interfaz para obtener las operaciones empleando MongoDB reactivo en los escenarios que no sean operaciones complejas. De requerir personalizar las consultas se puede usar `@Query`, por ejemplo: `@Query("{accountNum:'?0'}")` 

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
package com.tdp.ms.replaceWithPackageName.repository;

import org.springframework.data.mongodb.repository.Query;
import org.springframework.data.mongodb.repository.ReactiveMongoRepository;
import org.springframework.data.mongodb.repository.Update;
import reactor.core.publisher.Mono;
import com.tdp.ms.replaceWithPackageName.model.MessageDao;

public interface MessageRepository extends ReactiveMongoRepository<MessageDao, String> {
}

```
|  |  |

1. En los casos que se requiera algo más elaborado, se debe de emplear `Templates` de MongoDB: 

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
```

```
package com.tdp.ms.replaceWithPackageName.template;

import static org.springframework.data.mongodb.core.query.Criteria.where;
import static org.springframework.data.mongodb.core.query.Query.query;
import static org.springframework.data.mongodb.core.query.Update.update;

import com.tdp.ms.replaceWithPackageName.model.MessageDao;
import com.tdp.ms.replaceWithPackageName.model.MessageRequestDto;
import org.springframework.data.mongodb.core.FindAndModifyOptions;
import org.springframework.data.mongodb.core.ReactiveMongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.data.mongodb.core.query.Update;
import org.springframework.stereotype.Service;
import org.springframework.beans.factory.annotation.Autowired;
import reactor.core.publisher.Flux;

@Service
public class MessageTemplate {

    @Autowired
    private ReactiveMongoTemplate template;

    public Flux<MessageDao> findByMultipleCriteria(MessageRequestDto request) {
        Query query = new Query();
        if (request.getLanguage() != null) {
            query.addCriteria(Criteria.where("language").is(request.getLanguage()));
        }
        if (request.getAuthor() != null) {
            query.addCriteria(Criteria.where("author").is(request.getAuthor()));
        }
        if (request.getMessage() != null) {
            query.addCriteria(Criteria.where("message").regex(".*" + request.getMessage() + ".*", "i"));
        }
        return template.find(query, MessageDao.class);
    }

}

```
|  |  |

1. 

En la clase de implementación de lógica de negocio se debe de asociar a la clase repositoriy para obtener los datos de la base de datos. Al emplear CosmosDB con reactividad se debe de emplear `Mono` o `Flux`. 
2. 

En el archivo `application.yaml` se deben añadir estas propiedades: 

```
1
2
3
4
5
```

```
spring:
  data:
    mongodb:
      uri: mongodb://localhost
      database: poc

```
|  |  |

Donde: 

- uri: Es la cadena de conexión asociada al usuario que tiene roles mediante RBAC. 
- database: Nombre de la base de datos con la que se ha brindado el permiso para ejecutar acciones el usuario.

---

# SECCION: Lineamiento > Cloud Prisma
**Ruta original:** `Lineamiento/Cloud Prisma.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/cloudprisma/

# 1. Control de versión del documento

| Versión | Fecha | Descripción | Responsable |
| --- | --- | --- | --- |
| 1.0 | 19/05/2025 | Versión inicial | Diego Herrera |

# 2. Introducción

El presente documento tiene como objetivo el uso de Cloud Prisma y sus funcionalidades. 

![Cloud Prisma](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/cloudprisma/cloudprisma.png) 

[Remediación Vulnerabilidades](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/cloudprisma/CloudPrismaVulnerabilidades.pdf)

---

# SECCION: Lineamiento > Security Headers
**Ruta original:** `Lineamiento/Security Headers.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/security-headers/

# Security Headers

Son configuraciones que se añaden en las cabeceras HTTP de las respuestas de una API para aumentar la seguridad y proteger la interacción entre el cliente y el servidor. Estos encabezados ayudan a mitigar ciertos tipos de ataques como el Cross-Site Scripting (XSS), Cross-Site Request Forgery (CSRF), Clickjacking, y otros tipos de amenazas comunes en aplicaciones web y APIs. 

Las configuraciones de seguridad que se pueden aplicar en las APIs son: 

## HTTP Strict Transport Security (HSTS)

El encabezado Strict-Transport-Security obliga al navegador a comunicarse con HTTPS en lugar de HTTP. HTTPS es la versión cifrada del protocolo HTTP. El uso estricto de HTTPS puede prevenir la mayoría de los ataques de intermediarios y de secuestro de sesiones. Este encabezado debe configurarse en todas las páginas del sitio para obligar a los navegadores a usar HTTPS. 

Strict-Transport-Security: max-age=31536000; includeSubDomains; preload 

![api-security-header-hsts](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-hsts.png) 

## Content-Security-Policy (CSP)

El encabezado Content-Security-Policy controla qué recurso puede cargar el navegador para la página. Por ejemplo, los servidores pueden restringir los scripts que usan los navegadores a unos pocos orígenes de confianza. Esto previene algunos ataques de secuencias de comandos entre sitios que cargan secuencias de comandos desde un dominio malicioso.
Content-Security-Policy: default-src 'self’ 

![api-security-header-csp](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-csp.png) 

## X-XSS-Protection

El encabezado X-XSS-Protection evita los ataques de inserción de java script maliciosos. 

X-XSS-Protection: 1; mode=block 

![api-security-header-x-xss](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-x-xss.png) 

## X-Frame-Options

El encabezado X-Frame-Options evita los ataques de clickjacking. El secuestro de clics es un ataque en el que los atacantes enmarcan el sitio de la víctima como una capa transparente en una página maliciosa para engañar a los usuarios para que ejecuten acciones no deseadas. 

X-Frame-Options: sameorigin 

![api-security-header-x-frame](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-x-frame.png) 

## X-Content-Type-Options

Este encabezado evita la detección de MIME. MIME-sniffing es cuando los navegadores intentan determinar el tipo de archivo del documento examinando su contenido y haciendo caso omiso de las instrucciones del servidor establecidas en el encabezado Content-Type. 

MIME-sniffing es una función útil, pero puede generar vulnerabilidades. Por ejemplo, un atacante puede cargar un archivo JavaScript con la extensión de un archivo de imagen. Cuando otros intentan ver la imagen, sus navegadores detectan que el archivo es un archivo JavaScript y lo ejecutan en lugar de representarlo como una imagen. 

X-Content-Type-Options: nosniff 

![api-security-header-x-content-type](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-x-content-type.png) 

## Permissions-Policy

El encabezado Permissions-Policy le permite habilitar y deshabilitar las funciones del navegador. Por ejemplo, puede controlar si la página actual y las páginas que incrusta tienen acceso a la cámara, el micrófono y el altavoz del usuario. Esto permite a los desarrolladores crear sitios que protejan la privacidad y la seguridad de los usuarios. 

Permissions-Policy: microphone=(), camera=(), geolocation=() 

![api-security-header-permissions-policy](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-permissions-policy.png) 

## Referrer-Policy

El encabezado HTTP Referrer-Policy controla la cantidad de información del remitente (enviada a través del encabezado Referrer) que se debe incluir con las solicitudes. 

Referrer-Policy: no-referrer 

![api-security-header-referrer-policy](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-referrer-policy.png) 

## Rate Limit

El encabezado Rate Limit evita denegación de servicios poniendo un limite de solicitudes de conexión al servicio. 

![api-security-header-rate-limit](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/guideline/assets/guideline/securityheaders/api-security-header-rate-limit.png) [Previous
              
              
                Cloud Prisma](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/cloudprisma/) [Next
              
              
                Peer-review](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/peerReview/)

---

# SECCION: Lineamiento > Peer-review
**Ruta original:** `Lineamiento/Peer-review.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/peerReview/

# Peer-review

El presente documento tiene como objetivo establecer un procedimiento para la revisión por pares, describiendo cada etapa y detallando los requerimientos básicos para llevarlo a cabo. 

### **Procedimiento de Revisión por pares (Peer Review)**

## 1. Definiciones

- **Defectos:** Bugs, errores o imperfectos que pueden causar un resultado no deseado o incumplimiento de un requerimiento de software. 

- **Feature:** Es una unidad funcional de un sistema de software que satisface un requisito, representa una decisión de diseño, y puede generar una opción de implementación. 

- **Revisión de código:**  Evaluar cualquier código nuevo en busca de defectos y verificar que se mantienen los estándares de calidad establecidos por la organización. 

- **Revisión por pares:** Tipo de revisión de código realizada por dos desarrolladores en simultáneo con el fin de encontrar defectos, proponer mejoras o buenas prácticas que puedan ser replicadas en otros proyectos. 

## 2. Revisión de código

La revisión del código es un proceso de verificación del código por parte de otro desarrollador. El objetivo principal de la revisión del código es mantener una alta calidad del código. La revisión del código puede exponer problemas de lógica, legibilidad, dependencias y ayuda a mejorar la capacidad de darle mantenimiento. La revisión del código es útil en cualquier equipo y se recomienda realizarla con la ayuda de una lista de verificación. 

## 3. Listas de verificación

Una lista de verificación ayuda a crear un enfoque estructurado para las revisiones de código. Además, incluyen todos los controles de calidad que debe realizar antes de un “commit” o “merge” al código. 

### Ejemplo de lista de verificación para Java

[https://deepsource.io/blog/java-code-review-guidelines/](https://deepsource.io/blog/java-code-review-guidelines/) 

## 4. Procedimiento de revisión por pares y metodología implementada

Realizar una revisión por pares requiere de seriedad y compromiso de parte del equipo que llevará a cabo esta práctica. Un factor clave para el éxito de este procedimiento es que se revisa el producto o trabajo realizado, no al autor del código o desarrollador. 

### Beneficios de la revisión por pares

- Es uno de los métodos más eficientes y eficaces para identificar defectos en fases tempranas del proyecto. 
- Permite compartir conocimiento entre los miembros del equipo de desarrollo. 
- Ayuda a los miembros del equipo a socializar, intercambiar opiniones y a hacer trabajo en equipo. 

La metodología a utilizar ha tomado como referencia el método Fagan. Los roles identificados en este procedimiento son autor del código (desarrollador), revisor del código (desarrollador Senior) y líder del equipo. Las fases que se han definido son las siguientes: 

### Planificación

El autor solicita un revisor al líder del equipo y se reúnen (forma remota o presencial). Son objetivos de esta fase:
-   Definir alcance del código bajo revisión (Pull Request).
-   Definir revisor del código.
-   Definir fecha de reunión de inspección. 

### Reunión de inspección

El autor y el revisor se reúnen (forma remota o presencial) y con el apoyo de una lista de verificación, identifican los defectos y proponen mejoras. En caso no existan defectos y/o mejoras, se da por concluido el procedimiento. Es objetivo de esta fase:
-   Obtener un listado de defectos y/o mejoras.
-   Definir fecha de reunión de verificación. 

### Rehacer

Los defectos y/o mejoras encontradas durante la reunión de inspección son resueltos por el autor del código. Es objetivo de esta fase:
-   Corregir los defectos obtenidos en la reunión de inspección.
-   Implementar las mejoras e identificar las buenas prácticas para poder aplicarlas en futuros proyectos. 

### Verificación

El autor y el revisor deben verificar que se hayan solucionado todos los defectos y que no se hayan insertado nuevos defectos mientras se corregían los defectos iniciales. Es objetivo de esta fase:
-   Dar por concluido el procedimiento de revisión de pares y aprobar los cambios.

---

# SECCION: Lineamiento > Secret-search
**Ruta original:** `Lineamiento/Secret-search.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/secretsearch/

El presente documento tiene como objetivo emplear la herramienta esencial para la gestión segura de datos sensibles en desarrollo. 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 07/03/2023 | Versión inicial | Lionard Leyva |
| 1.1 | 11/05/2023 | Se agrega la visualización en Jenkins y el control de falsos positivos | Bryan Julca |
| 1.2 | 11/05/2023 | Se agrega proceso de exclusión de detección de secretos en desarrollo y certificación | Bryan Julca |

# 2. Introducción:

En el desarrollo de software, el manejo seguro de datos sensibles es esencial para proteger la información confidencial y evitar brechas de seguridad. La gestión de estos datos puede ser compleja y arriesgada, especialmente cuando se trata de compartir información confidencial entre múltiples desarrolladores y equipos. En este contexto, Secret Search se presenta como una herramienta esencial para la gestión segura de datos sensibles en el desarrollo de software. 

# 3. ¿Qué es Secret Search?

Secret Search es una herramienta de búsqueda diseñada para ayudar a los desarrolladores a buscar de forma segura en datos sensibles. La herramienta utiliza técnicas avanzadas de cifrado y autenticación para garantizar que solo los usuarios autorizados tengan acceso a los datos. Además, Secret Search es fácil de usar y ofrece una interfaz intuitiva que permite a los usuarios buscar rápidamente en los datos sensibles sin tener que solicitar acceso a un administrador de bases de datos o tener que buscar manualmente en múltiples ubicaciones. 

# 4. Beneficios de Secret Search

Entre los principales beneficios de Secret Search se encuentran: 

- Mejora de la seguridad: Secret Search permite a los desarrolladores buscar de forma segura en los datos sensibles, evitando posibles brechas de seguridad. La herramienta utiliza técnicas avanzadas de cifrado y autenticación para garantizar que solo los usuarios autorizados tengan acceso a los datos. 
- Ahorro de tiempo: Los desarrolladores pueden buscar rápidamente en los datos sensibles sin tener que solicitar acceso a un administrador de bases de datos o tener que buscar manualmente en múltiples ubicaciones. Esto ahorra tiempo y aumenta la eficiencia del equipo. 
- Facilidad para cumplir con regulaciones: Secret Search ayuda a los equipos de desarrollo a cumplir con las regulaciones de seguridad y privacidad al limitar el acceso a los datos sensibles solo a aquellos que necesitan trabajar con ellos. 
- Mejora de la colaboración: Los desarrolladores pueden compartir información confidencial de manera más segura y eficiente utilizando Secret Search. Esto aumenta la colaboración y mejora la eficiencia del equipo. 
- Ayuda a la escalabilidad: Secret Search facilita la escalabilidad de las aplicaciones y la infraestructura de los equipos de desarrollo, ya que permite una gestión eficiente de los datos sensibles. 
- Proporciona trazabilidad: Secret Search permite a los desarrolladores realizar un seguimiento de quién ha accedido a los datos sensibles y cuándo lo han hecho, lo que ayuda a detectar y prevenir posibles violaciones de seguridad. 
- Reduce el riesgo de errores humanos: Al automatizar la búsqueda de datos sensibles, Secret Search reduce el riesgo de errores humanos y garantiza la integridad de los datos. 

Ejemplos de uso:
Algunos ejemplos en los que Secret Search ha sido útil para la gestión segura de datos sensibles en el desarrollo de software son: 

- En una empresa de servicios financieros, Secret Search se utiliza para buscar rápidamente en los datos sensibles de los clientes sin tener que solicitar acceso a un administrador de bases de datos, lo que aumenta la eficiencia del equipo y mejora la satisfacción del cliente. 
- En una empresa de tecnología de la información, Secret Search se utiliza para compartir información confidencial entre múltiples equipos de desarrollo de manera segura y eficiente 

# 5. Uso y aplicación

La detección de secretos se encuentra alojada como una etapa llamada "SecretsSearch" dentro del flujo de Jenkins (CI/CD): 

![Secrets Search](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/secretsearch/secretsSearchStage.png) 

Para la lectura e interpretación de las herramientas se debe de realizar los siguientes pasos:
1. Ubicar el icono al costado de la ejecución del pipeline 

![Secrets Search Icon](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/secretsearch/secretsSearchIcon.png) 

1. Aparecerá una ventana emergente en donde saldrá el archivo procesado. 

![Secrets Search Report](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/secretsearch/secretsSearchReport.png) 

1. Se debe de dar correción a las vulnerabilidades reportadas para que se haga entrega de código libre de datos sensibles. 

# 6. Manejo de falsos positivos

Para mitigar que la herramienta no detecte datos sensibles donde no los hay, se ha implementado un control de falsos positivos por lo que se debe de seguir la siguiente estructura para que el reporte de datos sensibles sea preciso. 

![Secrets Search False Positive](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/secretsearch/secretsSearchFalsePositive.png) 

# 7. Proceso de exclusión de pipelines

Para excluir el analisis de la herramienta en los entornos de desarrollo y certificació, se deben de considerar los siguientes puntos:
- Desarrollo:

Se debe de añadir la siguiente configuración a nivel del archivo **devops.properties**: 

```
1
```

```
secretsSearch=false

```
|  |  |

- Certificación:

Se debe de enviar un correo de solicitud a [bryan.julca@telefonica.com](mailto:bryan.julca@telefonica.com) con el asunto "Exclusión secrets search - FEAT-XXXX" en el contenido del correo se debe adjuntar el BluePrint de la solución, sustento del motivo de exclusión temporal y la lista de pipelines a tratar. De obtener una respuesta satisfactoria se generará un ticket en el proyecto Jira de "Gestión de Deuda Técnica" donde el LT quien envió el correo deberá anexar el FEAT y sprint de compromiso en donde se tendrá solventada la vulnerabilidad detectada.

[Previous
              
              
                Peer-review](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/peerReview/) [Next
              
              
                sonarLint](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/sonarLint/)

---

# SECCION: Lineamiento > sonarLint
**Ruta original:** `Lineamiento/sonarLint.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/sonarLint/

El presente documento tiene como objetivo implementar Sonarlint, herramienta que nos ayudará a detectar y corregir problemas de calidad y seguridad en nuestro código. 

# **¿Qué es Sonarlint?**

### Clean Code empieza en su IDE

Su IDE es el mejor lugar para detectar y solucionar problemas de codificación. Piense en Sonarlint como un corrector automático que te proporciona comentarios en tiempo real y una guía de corrección para que puedas entregar un código limpio (desde el principio). 

![../assets/guideline/sonarLint/IDEs.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/IDEs.png) 

### Mejora los niveles de programación de tu equipo

SonarLint es un gran aliado en la entrega de código sin errores. Gracias a esta herramienta inteligente los miembros de tu equipo podrán ver sus errores en tiempo real, comprenderlos y corregirlos rápidamente, de esta manera seguirán mejorando a lo largo del camino. SonarLint es la herramienta perfecta para ayudar a los desarrolladores de todos los niveles a mejorar y entregar un código limpio y seguro. 

### ¿Quieres saber qué lenguajes de programación soporta?

Gestiona más de veinte lenguajes de programación (entre otros java, C #, C / C ++, PL / SQL, Cobol, JavaScrip, Groovy, etc). Ahora podrás detectar errores, code smells y vulnerabilidades de seguridad directamente en tu IDE, mientras codificas. 

![../assets/guideline/sonarlint/lenguajesdeprogramacion.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/lenguajesdeprogramacion.png) 

### ¿Cómo funciona Sonarlint?

![../assets/guideline/sonarLint/sonarlintejemplo.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintejemplo.png) ![../assets/guideline/sonarlint/sonarlintejemplo3.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintejemplo3.png) 

## ¿Cómo añadir Sonarlint en VS Code?

- Abrir VS Code 
- Clic en Extensions -> Marketplace 
- Escribir Sonarlint (SonarSource) 
- Clic en Install 

![../assets/guideline/sonarLint/sonarlintvscode.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintvscode.png) 

### Enlazar SonarLint con SonarQube

- Una vez instalado aparacerá una pestaña en la parte inferior izquierda 

![../assets/guideline/sonarLint/sonarlintvscodeconfig.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintvscodeconfig.png) 

- Clic en SonarQube -> + 
- Clic en Bind project to SonarQube/SonarCloud -> Configure the connection... 
- Clic en Settings -> SonarQube connections -> Clic en + 

![../assets/guideline/sonarLint/sonarlintvscodeconnection.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintvscodeconnection.png) 

- Asegurarse de tener el SonarQube abierto y con la sesion iniciada 
- Pegar el URL: [http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/](http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/) **Más detalles en preguntas frecuentes 1** 
- Clic en Generate token, se abrirá el navegador y clic en Allow connection 
- Copiar el token y pegarlo en el VS Code 
- Asignarle un nombre a la conexión 
- Clic en Save Connection 
- Sonarlint está listo y configurado para usarse 

## ¿Cómo añadir Sonarlint en IntelliJ?

- Abrir IntelliJ 
- Clic en File -> Settings -> Plugins -> Marketplace 
- Escribir Sonarlint (SonarSource) 
- Clic en Install 

![../assets/guideline/sonarLint/sonarlintintellij.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellij.png) 

### Enlazar SonarLint con SonarQube

- Una vez instalado aparacerá una pestaña en la parte inferior izquierda 

![../assets/guideline/sonarLint/sonarlintintellijconfig.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellijconfig.png) 

- Clic en Taint vulnerabilities -> Configure Binding 
- Clic en Bind project to SonarQube/SonarCloud -> Configure the connection... 
- Clic en Settings -> SonarQube connections -> Clic en + 

![../assets/guideline/sonarLint/sonarlintintellijconnection.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellijconnection.png) 

- Clic en SonarQube, escoger un nombre para la conexión y pegar el URL: [http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/](http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000/) **Más detalles en preguntas frecuentes 1** 
- Asegurarse de tener el SonarQube abierto y con la sesion iniciada 
- Clic en Create token, se abrirá el navegador y clic en Allow connection 
- Copiar el token y pegarlo en el IntelliJ, clic en Next, Next, Create 
- Seleccionar la conexión recién creada 
- Configurar el Project key: Clic en Search in list... y escoger el nombre del proyecto **Más detalles en preguntas frecuentes 2** 
- **Nota: Cada vez que se trabaje con un proyecto nuevo se debe configurar el project key, la conexión solo se crea la primera vez** 

![../assets/guideline/sonarLint/sonarlintintellijok.png](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/sonarLint/sonarlintintellijok.png) 

- Sonarlint está listo y configurado para usarse 

## Preguntas Frecuentes:

- ¿Cómo obtengo acceso al SonarQube 9.7?
Envia un correo a [lionard.leyva@telefonica.com](mailto:lionard.leyva@telefonica.com) con copia a tu LT solicitando accesos, indicar nombre, apellidos, correo corporativo y mesa/tren a la que pertenecen. 

- No me aparece el nombre del proyecto al momento de configurar el plugin
Solo aparecerán proyectos los cuales sus pipelines de Jenkins han sido ejecutados, no hay problema si no puedes conectarlo, puedes seguir usando SonarLint con normalidad. 
[Previous
              
              
                Secret-search](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/secretsearch/) [Next
              
              
                dynamic-application-security-testing-dast](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/dast/)

---

# SECCION: Lineamiento > dynamic-application-security-testing-dast
**Ruta original:** `Lineamiento/dynamic-application-security-testing-dast.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/dast/

title: 'Dynamic Application Security Testing (DAST)' 

# date: '23-05-2023 16:56'

# body_classes: 'header-dark header-transparent'

# hero_classes: 'text-light title-h1h2 overlay-dark-gradient hero-large parallax'

# feed:

# limit: 10

# access:

# site.login: true

# permissions:

# inherit: true

# subtitle: 'Version 1.0'

# page-toc:

# active: true

# visibility_requires_access: true

# media_order: dastMinuatura.png

## hero_image:assets/guideline/dast/dastMinuatura.png

El presente documento tiene como objetivo emplear la herramienta esencial para detección de vulnerabilidades y/o ataques a aplicaciones web. 

# 1. Control de versión del documento

| Versión | Fecha | Descripción | Responsable |
| --- | --- | --- | --- |
| 1.0 | 23/05/2023 | Versión inicial | Lionard Leyva |

# 2. Introducción

Dynamic Application Security Testing (DAST) es un enfoque de pruebas de seguridad que busca identificar vulnerabilidades y riesgos de seguridad en aplicaciones web y servicios en tiempo de ejecución, analizando su comportamiento en un entorno de prueba o producción. 

- Contexto: Desarrollo de microservicios frontend y backend 
- Importancia de la seguridad en el desarrollo de software 

# 3. Beneficios

- Identificación temprana de vulnerabilidades: DAST permite detectar problemas de seguridad en tiempo de ejecución, ayudando a identificar y corregir vulnerabilidades antes de que sean explotadas. 
- Reducción de riesgos asociados a ataques de seguridad: Al identificar y solucionar vulnerabilidades, se minimiza la superficie de ataque y se reduce el riesgo de brechas de seguridad. 
- Aumento de la confianza en la calidad del software: La implementación de DAST en el proceso de desarrollo garantiza que se aborden las preocupaciones de seguridad, lo que conduce a un software más seguro y de mayor calidad. 
- Mejora en la protección de datos sensibles: DAST ayuda a proteger la información confidencial de los usuarios y la organización, asegurando que los datos estén protegidos contra accesos no autorizados y brechas de seguridad. 
- Cumplimiento de normativas y estándares de seguridad: La adopción de DAST ayuda a cumplir con las regulaciones y estándares de la industria, lo que puede ser esencial para mantener la reputación de la empresa y evitar sanciones legales. 

# 4. Integración del DAST en el ciclo de desarrollo

- Incorporación de DAST en la fase de desarrollo y pruebas 
- Automatización del DAST mediante herramientas y scripts 
- Utilización de herramientas como OWASP ZAP y similares 
- Configuración de herramientas DAST en entornos CI/CD 

# 5. Proceso de escaneo de aplicaciones

- Configuración de escaneos de seguridad para microservicios frontend y backend 
- Análisis de resultados y generación de informes 
- Interpretación de alertas y evaluación de riesgos 
- Priorización y solución de vulnerabilidades identificadas 

# 6. Formación y concienciación del equipo de desarrollo

- Capacitación del equipo de desarrollo en prácticas de seguridad 
- Aprendizaje de cómo mitigar vulnerabilidades comunes (OWASP Top 10, etc.) 
- Fomento de una cultura de seguridad en el equipo de desarrollo 

# 7. Mantenimiento y actualización de las prácticas de DAST

- Monitoreo constante de la evolución de las amenazas de seguridad 
- Ajustes y actualizaciones en las herramientas y procesos de DAST 
- Análisis periódico de la eficacia de las prácticas de DAST 
- Integración de nuevas tecnologías y enfoques en seguridad de aplicaciones 

Implementar DAST en el proceso de desarrollo de microservicios frontend y backend les permitirá a los desarrolladores identificar y solucionar vulnerabilidades de manera efectiva, mejorar la calidad y seguridad de sus aplicaciones, y garantizar la protección de los datos sensibles de los usuarios y la organización. Además, contribuirá al cumplimiento de las normativas y estándares de seguridad, manteniendo la reputación de la empresa y evitando posibles sanciones legales. 

Al integrar DAST en el ciclo de vida del desarrollo del software, los desarrolladores también podrán adaptarse a las cambiantes amenazas de seguridad y mantenerse actualizados con las mejores prácticas de la industria. Esto les permitirá abordar de manera proactiva los riesgos y garantizar la seguridad a lo largo de todo el proceso de desarrollo, lo cual es esencial para proteger los activos y la información de la organización.
En resumen, adoptar DAST en el desarrollo de microservicios frontend y backend proporciona beneficios significativos para los desarrolladores de software, incluida la identificación temprana de vulnerabilidades, la reducción de riesgos asociados a ataques de seguridad, el aumento de la confianza en la calidad del software y la protección de datos sensibles. Al capacitar a los equipos de desarrollo en prácticas de seguridad y promover una cultura de seguridad, las organizaciones estarán mejor preparadas para enfrentar los desafíos de seguridad en el panorama tecnológico actual y en constante evolución. 

Un ejemplo práctico de cómo DAST puede beneficiar a los desarrolladores de software en el contexto de los microservicios frontend y backend es el siguiente: 

Suponga que un equipo de desarrolladores está trabajando en un proyecto de microservicios para una aplicación de pagos en línea llamada "AppPagoUnico". La aplicación incluye varios microservicios que gestionan diferentes aspectos del proceso de pago, como la autenticación del usuario, la verificación de la tarjeta de crédito y el procesamiento del pago en sí. 

Al implementar DAST en el proceso de desarrollo de la aplicación, los desarrolladores podrán identificar y corregir cualquier vulnerabilidad de seguridad antes de que la aplicación se implemente en producción. Por ejemplo, DAST podría descubrir una vulnerabilidad en la forma en que la aplicación maneja la autenticación de usuarios, lo que podría permitir a un atacante acceder a las cuentas de los usuarios y realizar transacciones no autorizadas 

Al abordar esta vulnerabilidad antes de la implementación, el equipo de desarrollo puede evitar una posible brecha de seguridad que podría haber resultado en la pérdida de datos confidenciales de los clientes, daños a la reputación de la empresa y posibles sanciones legales. 

Además, al integrar DAST en el ciclo de vida del desarrollo, los desarrolladores de "AppPagoUnico" estarán mejor equipados para adaptarse a las cambiantes amenazas de seguridad y mantenerse actualizados con las mejores prácticas de la industria. Esto les permitirá abordar de manera proactiva los riesgos y garantizar la seguridad a lo largo de todo el proceso de desarrollo, protegiendo la información y los activos de la organización.

---

# SECCION: Lineamiento > Ciclo de vida de desarrollo
**Ruta original:** `Lineamiento/Ciclo de vida de desarrollo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/ciclovidadesarrolloseguro/

Esta Normativa tiene por objeto definir los controles que se deben implementar, supervisar, revisar y mejorar para asegurar que se alcanzan los objetivos de control del dominio de ”Seguridad en el ciclo de vida del desarrollo” definidos en la Normativa global de seguridad. 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/12/2021 | Versión inicial | Equipo Seguridad |

# 2. Introducción

Esta Normativa tiene por objeto definir los controles que se deben implementar, supervisar, revisar y mejorar para asegurar que se alcanzan los objetivos de control del dominio de ”Seguridad en el ciclo de vida del desarrollo” definidos en la Normativa global de seguridad. 

# 3. Controles de Seguridad

El enfoque del Grupo Telefónica sobre la seguridad en el ciclo de vida del desarrollo de los sistemas de información se basa en la adecuada definición de los requisitos de seguridad en la fase de planificación y el seguimiento efectivo de su cumplimiento tanto en el desarrollo como en el posterior mantenimiento de los sistemas y aplicaciones (en adelante aplicaciones). 

La Normativa global de seguridad establece los objetivos de control (OC) necesarios para alcanzar un nivel de seguridad homogéneo y adecuado a las necesidades del negocio. A continuación, se describen los objetivos desarrollados en este reglamento: 

- OC.02 Establecer un marco de gestión para controlar la implementación y operación de la seguridad dentro de la organización.  
- OC.16 Prevenir el acceso no autorizado a los sistemas y aplicaciones. 
- OC.18 Asegurar el funcionamiento correcto y seguro de las instalaciones de tratamiento de la información. 
- OC.21 Asegurar la integridad del software en explotación. 
- OC.24 Asegurar que los empleados y contratistas conozcan y cumplan con sus obligaciones y responsabilidades en materia de seguridad. 
- OC.34 Garantizar que la seguridad de la información sea parte integral de los sistemas de información a través de todo el ciclo de vida. 
- OC.35 Garantizar que los requisitos de seguridad de la información hayan sido diseñados e implementados en el ciclo de vida del desarrollo de sistemas de información relevantes. 
- OC.36 Asegurar la protección de los datos de prueba. 
- OC.42 Garantizar que la seguridad se implementa y opera de acuerdo con las políticas y procedimientos de la organización. 

## 3.1. Metodología de desarrollo seguro

Se debe realizar las actividades de desarrollo de acuerdo con una metodología debidamente documentada, con el fin de asegurar que las aplicaciones (incluyendo las que se encuentren en desarrollo) cumplen los requisitos de negocio y de seguridad aplicables. 

En caso de que se traten datos financieros y se deba dar cumplimiento SOX (Ley Sarbanes-Oxley), deberá ser revisada anualmente y dejar constancia fehaciente de dicha revisión. 

Dentro de las actividades del desarrollo de aplicaciones debe asegurarse que, en el inicio del proyecto, se llevan a cabo las siguientes acciones: 

- **Notificación al personal de seguridad** sobre los detalles del proyecto (como el plan y tipo de proyecto, responsables e involucrados, incluyendo terceros, tecnología, etc.), para que esté al tanto desde el inicio del proyecto y pueda acompañar al equipo de desarrollo. 
- **Clasificación de la información** que procesará la aplicación. 
- **Evaluación de los riesgos** 
- Responsabilidad compartida, acuerdos de confidencialidad e intercambio de información con terceros 

Por lo tanto, los proyectos de desarrollo de aplicaciones deben cubrir un conjunto de actividades que serán documentadas formalmente: 

- **Diseño seguro de la arquitectura de red y las comunicaciones.** 
- **Configuración segura de las aplicaciones.** 
- Actualización de los análisis de riesgos correspondientes, cuando existan cambios relevantes en el proyecto. 
- **Pruebas de la aplicación**, a realizar en un entorno distinto al de producción. 
- Mecanismos controlados y seguros de paso a producción, ello incluye la configuración de las aplicaciones en entornos de producción y los planes de contingencia en caso de incidentes. 
- **Matriz de roles en el desarrollo de la aplicación**, asegurando la segregación de entornos de desarrollo, implantación/administración y pruebas de aceptación. 
- **Auditoría**, habilitando el registro y la protección de los eventos de seguridad, permitiendo a los responsables de seguridad, obtener trazabilidad de los eventos ante incidentes o necesidades de análisis forense. La adherencia a la metodología de desarrollo debe ser monitorizada y demostrada en cada una de las distintas etapas clave del ciclo de vida. 

Dentro de la metodología de desarrollo a utilizar se requiere que: 

- La documentación se mantenga actualizada y completa. 
- Las buenas prácticas de seguridad no se sacrifican en interés de la velocidad de entrega (“time-to-market”). 

Los procesos de verificación y pruebas de código (Ej. pruebas unitarias y de integración) deben ser ejecutados por personas con los conocimientos suficientes para ello. 

Los procesos de revisión de código pueden apoyarse en herramientas automáticas para la revisión y seguimiento de deficiencias de seguridad en el código fuente, facilitando así su remediación mediante planes de acción adecuados. La seguridad de las dependencias y los componentes de código abierto, por ejemplo: vulnerabilidades conocidas para bibliotecas, también deben tenerse en cuenta. 

El Área de Seguridad de la Información deberá difundir e impulsar procesos de concienciación, educación y capacitación en seguridad de la información adaptados a los equipos de desarrollo internos. 

## 3.2. Entornos de desarrollo

Las actividades de desarrollo deben realizarse en entornos de desarrollo especializados, aislados de los entornos de prueba y de producción, y protegidos contra el acceso no autorizado, proporcionando un entorno seguro para las actividades de desarrollo y evitando interrupciones del negocio. 

Por regla general, deben existir entornos diferentes de desarrollo, pruebas y producción. Independiente de si estos entornos son máquinas físicas o contenedores virtuales creados/destruidos bajo demanda, el proceso con los diferentes pasos desde desarrollo a producción debe quedar perfectamente definido, seguro y con capacidad para ser auditado. 

Los entornos de desarrollo y/o pruebas deben estar aislados completamente del entorno productivo (por ejemplo, desplegados en redes distintas o debidamente segmentadas mediante VLANs y firewalls o sus equivalentes). Además, existirá una segregación de funciones entre el equipo de desarrollo y el de producción, encargado de la implantación y administración de la aplicación final para equipos que siguen modelos tradicionales de desarrollo y operación. En los modelos CI (Continuous Integration - Integración Continua) / CD (Continuous Delivery – Distribución Continua) / DevOps, donde los equipos de desarrollo también son responsables de operar en la producción, debe haber un proceso general que defina la segregación de funciones. 

El código fuente usado en los entornos de desarrollo debe ser protegido de manera adecuada: 
- Eliminando la información sensible innecesaria (por ejemplo, detalles de autenticación, comentarios de los desarrolladores, etc.) antes de desplegar en el entorno de producción. 
- Implementando controles para prevenir el acceso y la modificación del código. 
- Seguimiento de la modificación del código fuente para auditar quién modificó, agregó o eliminó qué partes del código fuente (por ejemplo, mediante confirmaciones firmadas). 
- Utilizando herramientas de prevención\detección de malware. 
- Se deben utilizar herramientas de versionado con el fin de tener un proceso estándar de seguimiento y evolución en el código, permitiendo recuperar tanto versiones anteriores como revisar los cambios entre versiones en caso de ser necesario. 

Los cambios en las aplicaciones de negocio, incluso durante su desarrollo, se realizarán de acuerdo con un proceso formal y documentado de gestión de cambios, que incluirá tanto controles como autorizaciones.  

## 3.3. Control de las actividades de seguridad

Se deberá controlar la ejecución de las actividades clave de seguridad durante todo el ciclo de vida del desarrollo y así garantizar que los requisitos de seguridad se definan adecuadamente y se cumplan, así como que se desarrollen los controles de seguridad acordados. 

Los **controles de seguridad** deben mantenerse durante todas las etapas de desarrollo y garantizar que las deficiencias de seguridad están documentadas y asignadas al responsable del proyecto para su tratamiento. 

Los **riesgos de seguridad** relacionados con el desarrollo deben ser identificados y notificados, debiéndose establecer una actividad formal para verificar que los requisitos de seguridad sean definidos claramente al inicio del proyecto y se actualicen convenientemente a lo largo del ciclo de desarrollo. 

El responsable del proyecto de desarrollo debe garantizar que se realice un análisis de riesgos, con su posterior seguimiento y gestión, para ello se apoyará en las Áreas de Seguridad y la metodología de modelado de amenazas. 

La aplicación de los controles de seguridad debe ser validada y acordada por los distintos roles con responsabilidad involucrados en el ciclo de vida del desarrollo. 

## 3.4. Especificación de requisitos de seguridad

Se deben cumplir los lineamientos documentados que contienen la especificación de requisitos de seguridad, basados en el análisis de la aplicación. Dichos lineamientos tienen en cuenta la seguridad por diseño y por defecto. 

Dichas especificaciones incluyen a nivel de seguridad: 

- **Confidencialidad** (por ejemplo, tipo de información a almacenar). 
- **Integridad/Autenticidad** (por ejemplo, para preservar la veracidad de la información). 
- **Disponibilidad** (por ejemplo, para garantizar que la información está siempre accesible). 
- **Privacidad** (por ejemplo, para proteger el acceso a la información almacenada). 
- **Trazabilidad / Auditoria** 

Adicionalmente, los requisitos deben hacer referencia y estar alineados con: 

•   Las **políticas, normas y procedimientos** de seguridad aplicables (locales y globales). 
•   Las **obligaciones legales, reglamentarias y de privacidad** específicas (locales y globales). 
•   La **tipología de datos** (por ejemplo: datos de clientes, proveedores, datos personales). 
•   La **clasificación de la información**.
•   Las **necesidades de acceso a la información** según el tipo de usuario, su localización y el tipo de información a la que acceda. 
•   Los **planes de contingencia** en caso de error o caída del servicio/aplicación. 

En concreto, respecto a los requisitos de privacidad, se establecen tres objetivos de protección de los datos personales, que deberán ser tenidos en cuenta a la hora del diseño: 

- **Desvinculación (Unlinkability)**: persigue que el procesamiento de la información se realice de modo que los datos personales de un dominio de tratamiento no puedan vincularse con los datos personales de otro dominio diferente o que el establecimiento de dicha vinculación suponga un esfuerzo desproporcionado. 
- **Transparencia (Transparency)**: busca clarificar el tratamiento de los datos de modo que la recogida, el procesamiento y el uso de la información pueda ser comprendido y reproducido por cualquiera de las partes implicadas y en cualquier momento del tratamiento. 
- **Control (Intervenability)**: garantiza la posibilidad de que las partes involucradas en el tratamiento de los datos personales y, principalmente, los sujetos cuyos datos son tratados, pueden intervenir en el tratamiento cuando sea necesario para aplicar medidas correctivas al procesamiento de la información 

## 3.5. Diseño de aplicaciones seguras

Se deben considerar los requisitos de seguridad desde la fase de diseño de aplicaciones, teniendo en cuenta en el diseño de la arquitectura de la aplicación, para producir aplicaciones que integren la seguridad como principio de diseño, que permitan incorporar fácilmente controles, resistir ataques maliciosos y ayudar a garantizar que no se introduzcan debilidades de seguridad en la aplicación. 

La fase de diseño debe: 

- Incluir la **identificación de amenazas** potenciales para determinar:
    - Las amenazas significativas, incluidas las directas, las accidentales o las ambientales (como, por ejemplo: actuación de grupos criminales organizados, desarrolladores inexpertos o proveedores desinformados). 
    - Las amenazas que podrían comprometer la información manejada por la aplicación (por ejemplo, ataques de malware o errores de usuario). 
- Abordar los **requisitos de seguridad** al mismo tiempo que se analiza su coste riesgo\beneficio con las necesidades del negocio. 
- Integrar una **arquitectura de seguridad** que pueda soportar la seguridad técnica, incluyendo principios básicos como “defensa en profundidad”, “gestión de errores” o 
“regla del menor privilegio” (todo acceso que no está expresamente aprobado se considera denegado). 
- Identificar los **controles de seguridad** aplicables para determinar: 
    - La **gama completa de controles de seguridad** requeridos para proteger la información y las aplicaciones contra los eventos adversos identificados (como, por ejemplo: políticas, métodos, procedimientos, dispositivos, etc.). 
    - Los **controles específicos de seguridad** requeridos por las aplicaciones en desarrollo (como, por ejemplo: cifrado de información sensible, comprobaciones de integridad o el uso de firma digital). 
    - **Dónde y cómo se aplicarán dichos controles de seguridad** (por ejemplo, mediante la integración con la arquitectura de referencia de la infraestructura). 

Adicionalmente, dependiendo del tipo de información de la aplicación, la fase de diseño debe incluir el análisis completo del ciclo de vida de la información en las aplicaciones en desarrollo, incluyendo: 

- Entradas de datos. 
- Transmisión segura de datos entre componentes de la aplicación. 
- Almacenamiento de información (acceso a bases de datos y/o a cualquier otra tipología de almacenamiento). 
- Conexiones salientes y entrantes (implicaciones de seguridad de cómo las aplicaciones interactúan con otras aplicaciones). 
- Seguridad de las salidas de información. 
- Borrado seguro de la información. 

Como **paso previo** al comienzo de la fase de codificación o adquisición se debe entregar el diseño de la solución incluyendo:
- La arquitectura y manejo de seguridad de interconexiones (DMZ, Cliente - Servidor, Servidor - Servidor, Web, etc.).
- La arquitectura y flujos de datos entre todos los componentes de la solución, indicado de forma explícita:
    a.- Los puertos y servicios utilizados entre cada componente.
    b.- Los protocolos de comunicación segura.
    c.- Diagramas de secuencia.
    d.- Los mecanismos y flujos de autenticación, protección y control de acceso robustos.
- Documentación o diagramas de Infraestructura. 

Dicha documentación debe ser entregada dentro de plazos oportunos a fin de que sea revisada por un especialista de seguridad (por ejemplo, para verificar que se han aplicado los principios de la arquitectura de seguridad definida). 

## 3.6. Utilización  de software de terceros

El software adquirido por la organización debe ser robusto y confiable, por lo que previo a su compra se deben considerar los requisitos de seguridad y la identificación de cualquier deficiencia que pudiera existir, para asegurar que el software adquirido a proveedores externos proporciona la funcionalidad requerida y no compromete la seguridad de las aplicaciones. 

El software debe ser validado antes de su uso (por ejemplo, realizando pruebas de vulnerabilidad o pentesting) para ayudar a identificar y resolver debilidades de seguridad. Los proveedores deben garantizar que pueden cumplir con los requisitos de seguridad, demostrando adherencia a los estándares a través de evaluaciones externas de fuentes confiables como, por ejemplo, ITSEC, SOC 2 o FIPS. 

Los proveedores de software deben proporcionar un método eficaz para la entrega y despliegue de parches del software. Los proveedores de software deben comprometerse al cumplimiento de los controles determinados por las leyes de protección de datos de carácter personal. Los proveedores de software deben comprometerse al cumplimiento de los controles determinados por las leyes de protección de datos de carácter personal. 

## 3.7. Construcción de aplicaciones seguras

Las actividades de construcción de aplicaciones (incluyendo la codificación de programas y la personalización de paquetes de software) deben llevarse a cabo de acuerdo con las buenas prácticas de la industria, y ser realizadas por personas con habilidades/herramientas adecuadas e inspeccionadas para identificar modificaciones o cambios no autorizados, a efectos de garantizar que las aplicaciones estén construidas correctamente, sean capaces de resistir ataques maliciosos y que no presenten debilidades de seguridad. 

Además, la construcción de software debe estar regida por procedimientos que especifiquen: 

- **Metodologías de construcción de aplicaciones** (Ej. Metodología Agile o Cascada). 
- Mecanismos para asegurar que las aplicaciones cumplan con las **buenas prácticas** de construcción de aplicaciones (por ejemplo, técnicas de programación, métodos de codificación segura de programas, ofuscación de código, documentación del código, uso de bibliotecas, etc.). Los procedimientos e instrucciones deben establecer mecanismos con el fin de controlar el uso de técnicas de diseño inseguras (por ejemplo, el uso de contraseñas escritas en el código fuente –“hardcoded”- o el uso de servicios web no autenticados). 
- **La revisión del código se debe realizar a través de herramientas** que identifiquen vulnerabilidades introducidas por errores o malas prácticas de programación. 
- Métodos seguros de **gestión de cambios del código fuente** (por ejemplo, utilizando software de control de versiones y realizando inspecciones para identificar modificaciones o cambios no autorizados), que tengan en cuenta que: 
    - Cuando haya que introducir modificaciones o adaptaciones del código fuente de los paquetes de software se debe aplicar un proceso que considere el riesgo de que: 
        - Los proveedores se nieguen a mantener el software modificado. 
        - Los controles de seguridad vigentes queden comprometidos. 
        - Exista incompatibilidad con otras versiones de software. 
    - El proceso de adaptación debe especificar que las modificaciones en el código se hagan: 
        - Después de la aprobación por un responsable de desarrollo. 
        - Con el permiso expreso del proveedor del paquete de software, tras un acuerdo que especifique las condiciones de soporte. 
        - Manteniendo el control de versiones y la documentación del desarrollo. 
    - El uso de **controles criptográficos** quedará determinado por el análisis de riesgos de la aplicación, la clasificación de la información, así como el nivel o fortaleza de los mecanismos de cifrado a utilizar (algoritmos, longitudes de clave mínimas, etc.). 

## 3.8. Pruebas de la aplicación

Se deben probar las aplicaciones, incluyendo sistema operativo, paquetes de software de aplicación, el hardware, las comunicaciones y los servicios, en un entorno de pruebas dedicado que reproduzca el entorno real, antes de que la aplicación pase a producción, para garantizar que las aplicaciones funcionen según lo previsto, cumpliendo con los requisitos de seguridad y no comprometan la seguridad de la organización. 

Los **componentes clave de todas las nuevas aplicaciones deben ser probados** antes de ser instalados en el entorno de producción (incluyendo aplicaciones, software de sistema, hardware y servicios de comunicaciones). 

Las nuevas aplicaciones deben ser probadas de acuerdo con los **planes de prueba predefinidos y documentados**. Los usuarios clave (área de negocios que solicita el nuevo desarrollo), o los representantes que actúen en su nombre, deben participar en la planificación de dichas pruebas, proporcionando los datos de prueba y la revisión de los resultados. 

Deben desarrollarse **procedimientos documentados** sobre la realización de pruebas a las aplicaciones en desarrollo, que incluyan: 

- Tipos de hardware, software y servicios a probar. 
- Uso de los planes de prueba (incluida la participación de los usuarios). 
- Tipos de pruebas (por ejemplo: pruebas de end-to-end, de rendimiento, de regresión, etc.). 
- Conjuntos de datos utilizados para realizar pruebas. 
- Documentación, revisión y aprobación de los resultados de las pruebas. 

Adicionalmente, las pruebas de la aplicación deben: 

- Llevarse a cabo por un área independiente de la que desarrolla la aplicación. En las nuevas metodologías de desarrollo ágil, donde los equipos de desarrollo también realizan pruebas, debe haber un proceso general que defina la segregación de funciones. 
- Involucrar a los usuarios de negocio, donde corresponda. 
- Simular el entorno real adecuadamente, e incluir todos los controles de seguridad aplicables. 

Las pruebas deben **probar el entorno de la aplicación completo** con el fin de identificar cualquier conflicto o dependencias con otras aplicaciones, lo que incluye probar: 

- El uso de la infraestructura de seguridad (por ejemplo, gestores de identidad y acceso, infraestructura de clave pública). 
- La interconexión con otras aplicaciones (por ejemplo, el uso de arquitectura orientada a servicios (SOA), Servicios Web, uso de hipervínculos, etc.). 
- La compatibilidad necesaria con los distintos sistemas operativos y/o navegadores. 
- La interacción con las bases de datos y servicios de directorio. 
- La operación sobre distintas plataformas hardware (por ejemplo, laptops y dispositivos móviles). 
- Las distintas tipologías o protocolos de comunicación (por ejemplo: intranet, Internet, Bluetooth, RFID, etc.). 

Las pruebas de funcionamiento de la aplicación, bajo las **condiciones normales esperadas**, deben incluir: 

- Las **pruebas funcionales**, para verificar el funcionamiento de la aplicación según los requisitos de negocio. 
- Las **pruebas de integración**, para garantizar que no habrá efectos adversos sobre los módulos individuales bien sean nuevos o ya existentes. 
- Las **pruebas de rendimiento**, para determinar la velocidad de respuesta de la aplicación en condiciones normales de carga. 
- Las **pruebas de alta disponibilidad**, en caso de que la aplicación lo requiera. 
- Las **pruebas de regresión**, a realizar tras corregir un error en la aplicación para comprobar que dicha corrección no ha dado lugar a nuevos errores. 

Las pruebas, bajo **condiciones inesperadas o infrecuentes** (condiciones de estrés), deben incluir:  

- Las **pruebas de instalación/desinstalación** de los componentes de la aplicación. 
- Las **pruebas de estrés**, que someten a la aplicación a grandes volúmenes de datos para evaluar el rendimiento bajo cargas no habituales, e identificar su capacidad máxima. 
- Las **pruebas de gestión de errores** (verificación de cómo la aplicación trata o gestiona los distintos errores reproducibles). 
- Las **pruebas de rollback o marcha atrás** (vuelta a versiones anteriores por errores inesperados de la última versión instalada). 

En los entornos de pruebas y desarrollo **no se realizarán pruebas con datos reales**. 

Si para la ejecución de pruebas se realizasen copias de datos procedentes del entorno de producción: 

- Se requerirá autorización previa del Propietario del Activo (información a emplear) por cada copia. 
- Se recomienda usar un proceso de enmascaramiento de datos para ocultar información real, en caso de datos relevantes (datos confidenciales, personales, críticos de negocios, etc.). 
- Una vez finalizada la prueba, se realizará y certificará la destrucción segura de las copias. 

Para la ejecución de pruebas con datos personales procedentes del entorno de producción, se deberán anonimizar previamente los datos personales. 

En el caso de que fuera técnicamente inviable la anonimización, para la utilización de datos personales en la ejecución de las pruebas: 

- Se requerirá autorización previa del Propietario del Activo (información a emplear) por cada copia. 
- Se ejecutará un proceso de enmascaramiento de datos para ocultar información real. 
- Una vez finalizada la prueba, se realizará y certificará la destrucción segura de las copias. 
- En todo caso, deberán existir medidas de seguridad en el entorno de ejecución de pruebas que garanticen la seguridad de los datos de carácter personal. 

Debe quedar registro de los resultados de las pruebas para ser revisadas y aprobadas localmente.  

## 3.9. Pruebas de seguridad

**Las pruebas de seguridad** de las aplicaciones en desarrollo tienen como finalidad **determinar la efectividad de los controles de seguridad** y deben incluir: 

- Evaluación de vulnerabilidades (con el fin de identificar debilidades en los controles). 
- Test de penetración (por ejemplo, técnicas de caja negra o caja blanca para simular ataques y demostrar como explotar las vulnerabilidades halladas), en los cambios de características relevantes para la seguridad o regularmente, en función de la criticidad cuando se trabaja con ciclos de lanzamiento cortos. 
- Pruebas de autenticación y control de acceso (por ejemplo, ataques de fuerza bruta o de diccionario). 
- Ataques basados en vulnerabilidades conocidas (SQL Injection, Cross-Site Scripting, etc.). 
- Verificación de seguridad del código fuente (incluida la verificación de dependencias para vulnerabilidades conocidas), cuando el código fuente está disponible. 

Tras la ejecución de dichas pruebas, debe existir un proceso formal de seguimiento con el fin asegurar que los fallos o debilidades identificados durante el proceso de prueba se resuelven de una manera consistente, lo que incluye: 

- Registro de los detalles de las debilidades de seguridad identificadas. 
- Evaluación de los riesgos asociados. 
- Aplicación de medidas para hacer frente a los riesgos (mitigar, aceptar, eliminar o trasferir) 
- Repetición de las pruebas (retesting) para verificar la validez de las acciones correctivas. 

Especialmente para aquellas aplicaciones identificadas como críticas durante la evaluación de riesgos tanto la verificación de seguridad del código fuente como el seguimiento de la remediación de las debilidades detectadas, deberá realizarse a través de una herramienta automática de análisis de código. Dicha verificación deberá integrarse en etapas tempranas del desarrollo, facilitando así la remediación desde el punto inicial. 

## 3.10. Seguridad en paso a producción de una aplicación

Implantar/instalar las nuevas aplicaciones en el entorno de producción de acuerdo con un proceso seguro y documentado, para minimizar el impacto en la operativa de la organización cuando se instalan nuevas aplicaciones en el entorno de producción. 

Deben efectuarse **revisiones previas al paso a producción** para asegurar que: 

- Las evaluaciones de seguridad se han llevado a cabo. 
- Las limitaciones de los controles de seguridad se han documentado. 

Las aplicaciones deben instalarse en **entornos de producción protegidos** por una infraestructura técnica robusta y fiable que siga las prácticas estándar de gestión de la seguridad, tales como: 

- Bastionado de las aplicaciones y protección contra el malware. 
- Gestión de parches y cambios. 
- Gestión de incidencias, incluidas las de seguridad. 
- Mecanismos de control de acceso, tanto físicos como lógicos. 
- Integración con la infraestructura técnica de seguridad de la organización (por ejemplo, infraestructura de clave pública (PKI), gestión de identidad y acceso (IAM) o gestión de eventos de seguridad (SIEM). 

Se deben definir y documentar los **criterios de aceptación** a ser verificados antes de desplegar aplicaciones en producción con el objetivo de asegurar que: 

- Se garantiza la integridad del código fuente de la aplicación. 
- Se pueden cumplir los requisitos de rendimiento y capacidad. 
- Se han probado y aplicado los parches y actualizaciones necesarias. 
- Se han tratado todas las debilidades encontradas. 
- La seguridad de la nueva aplicación será operada y gestionada adecuadamente en producción. 
- Los datos de prueba sensibles o procedente de procesos de pseudonimización o anonimización de datos personales han sido eliminados (por ejemplo, las cuentas predeterminadas y de prueba se han eliminado o protegido). 

Previo al paso a producción deben llevarse a cabo las **pruebas de aceptación** pertinentes, por un equipo distinto al de desarrollo. 

Se deben llevar a cabo revisiones posteriores a la implementación que incluyan los objetivos de seguridad, para todas las nuevas aplicaciones y actualizaciones de aplicaciones existentes, para proporcionar garantías de que la seguridad sea abordada adecuadamente a lo largo de cada etapa del ciclo de vida del desarrollo de aplicaciones, y que los controles de seguridad aplicados funcionen como se espera. 

Las **evaluaciones** de post-implementación deben garantizar los siguientes aspectos: 

- El cumplimiento de los requisitos de negocio y los de seguridad. 
- El registro y tratamiento de los incidentes de seguridad que se produjeron durante el desarrollo de la aplicación. 
- La identificación, evaluación y tratamiento de riesgos asociados con la nueva aplicación.

---

# SECCION: Lineamiento > runtime-application-self-protection
**Ruta original:** `Lineamiento/runtime-application-self-protection.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/runtimeselfappprotection.md

En el presente documento se explicarán sobre las caracteristicas de seguridad que se deben aplicar en los contenedores 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 01/06/2023 | Versión inicial | Bryan Julca |

# 2. Introducción

Los contenedores se están convirtiendo en la nueva normalidad para desplegar aplicaciones de software y muchas organizaciones están adoptando las tecnologías de contenedores a gran velocidad. Como toda herramienta y/o solución tecnológica tiende a ser propensa a ser vulnerado si no se contemplan las correctas configuraciones y estándares definidos. 

# 3. Contenedores

## 3.1 Uso de imágenes seguras

No se deben de utilizar imágenes de fuentes desconocidas, ya que pueden contener vulnerabilidades, código malicioso o algún exploit que repercute con nuestros servicios. En su lugar se deben emplear imágenes de contenedores proporcionadas por los repositorios oficiales del proveedor, las cuales suelen estar probadas, verificadas y mantenidas por el proveedor o la organización, lo que garantiza su calidad y seguridad. 

Se debe de asegurar utilizar imágenes firmadas, que utilizan firmas criptográficas para garantizar que la imagen no ha sido manipulada ni modificada desde que fue firmada por el autor. Las imágenes firmadas pueden ayudar a proteger contra ataques maliciosos y ataques a la cadena de suministro 

![Trusted Registry And Sign Images](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/seguridadencontenedores/TrustedRegistryAndSignImages.png) 

## 3.2. Imágenes actualizadas

Mantener al día sus imágenes de contenedor con los últimos parches de seguridad y actualizaciones de software es vital para evitar que se exploten vulnerabilidades conocidas. Se debe de establecer un calendario regular para actualizar sus imágenes de contenedor. 

En tal sentido, se debe de definir la frecuencia (semanales, quincenales o mensuales) de las actualizaciones publicadas por el proveedor de software o la organización. 

![Update Images](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/seguridadencontenedores/UpdateImages.png) 

## 3.3. Reducir la superficie de ataque

Emplear imágenes minimalistas con sólo el software necesario instalado para reducir la superficie de ataque y minimizar las brechas de seguridad. El uso de imágenes ligeras también aumentará el tiempo de arranque y el rendimiento del contenedor. Se debe de utilizar **Alpine Linux**, ya que es una distribución de Linux ligera que pesa sólo 5 MB. 

![Alpine Linux](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/seguridadencontenedores/AlpineLinux.png) 

## 3.4. Limitar los privilegios

Los contenedores deben ejecutarse con privilegios mínimos, como usuario no root, y limitar su acceso al sistema y a otros contenedores. De ejecutar contenedores con usuario por defecto o root puede dar a los contenedores demasiado poder y acceso al sistema. 

Utilizar UID (User ID) y GID (Group ID) para aislar a los usuarios de contenedores del sistema anfitrión mientras les permites tener acceso a los recursos del anfitrión. Esto puede ser útil para ejecutar contenedores con diferentes niveles de privilegio y reducir el riesgo de ataques de escalada de privilegios. 

![Least Privilege Access](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/seguridadencontenedores/LeastPrivilegeAccess.png) 

## 3.5. Implementar controles de acceso

Utilizar mecanismos de autenticación y autorización para garantizar que solo los usuarios autorizados puedan acceder a los contenedores. En Kubernetes RBAC (Role-Based Access Control) es una función de seguridad que permite a los administradores controlar el acceso a los recursos de un clúster Kubernetes en función del rol o la función de un usuario. Con RBAC, los administradores pueden definir roles, vinculaciones de roles y cuentas de servicio que otorgan permisos específicos a usuarios o grupos de usuarios. 

Los componentes clave de Kubernetes RBAC: 

- Roles: Es un conjunto de permisos que definen qué acciones puede realizar un usuario o grupo de usuarios en un conjunto específico de recursos. 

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
kind: Role
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  namespace: security
  name: pod-reader
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["get", "watch", "list"]

```
|  |  |

- Role Bindings: Es una asignación entre un rol y uno o más usuarios, grupos de usuarios o cuentas de servicio. 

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
kind: RoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  name: read-pods
  namespace: security
subjects:
- kind: User
  name: demo
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: Role
  name: pod-reader
  apiGroup: rbac.authorization.k8s.io

```
|  |  |

- Service Accounts: Es una identidad que utiliza un pod para acceder a otros recursos de Kubernetes. A las cuentas de servicio se les pueden conceder permisos específicos mediante Role Bindings. 

```
1
2
3
4
5
```

```
apiVersion: v1
kind: ServiceAccount
metadata:
  name: sa-security
  namespace: security

```
|  |  |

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
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: rb-security
  namespace: security
roleRef:
  kind: Role
  name: demo-role
  apiGroup: rbac.authorization.k8s.io
subjects:
- kind: ServiceAccount
  name: sa-security

```
|  |  |

## 3.6. Análisis de imágenes en busca de vulnerabilidades

Utilizar herramientas de escaneado de imágenes de contenedores para detectar vulnerabilidades y garantizar que sus imágenes están libres de riesgos de seguridad antes de su despliegue. Actualmente se emplea [Anchore](https://ad-tdp.azurewebsites.net/lineamientos/seguridad/anchore) dentro de los flujos CI/CD para realizar la corrección respectiva a la imagen. 

![Anchore](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/seguridadencontenedores/Anchore.png) 

## 3.7. Implementar seguridad en las redes

Emplear controles de seguridad de red para evitar el acceso no autorizado a sus contenedores. Se debe segmentar la red para aislar los contenedores y limitar el acceso a la red únicamente a los servicios necesarios. 

Se puede manejar de diferentes vías las reglas del tráfico de los pods en el cluster: 

- Políticas de red de Kubernetes: Pueden utilizarse para definir reglas para el tráfico entrante y saliente a los pods de su clúster, limitando el tráfico a puertos y protocolos específicos y restringiendo el tráfico a pods específicos basándose en etiquetas. Se puede implementar el cifrado TLS para la comunicación entre pods, y utilizar certificados SSL/TLS para proteger la comunicación entre el servidor API y otros componentes de su cluster así como se pueden utilizar equilibradores de carga y otras herramientas para limitar el tráfico de entrada a su clúster. 

- Service Mesh: Herramientas como Istio o Linkerd para proteger el tráfico entre los microservicios de su clúster. Proporcionan un plano de control centralizado para la gestión del tráfico y pueden ayudar a proteger la comunicación entre servicios mediante el cifrado mTLS. 

## 3.8. Monitorear la actividad

Se debe contar con herramientas que permitan supervisar los registros y las métricas para detectar anomalías y responder a incidentes de seguridad, tales como Prometheus y Grafana, Falco, etc. Para supervisar el rendimiento y la actividad de los contenedores que se ejecutan en su clúster. Estas herramientas pueden ayudarte a detectar problemas con el uso de recursos, el rendimiento de las aplicaciones y otras métricas importantes. [Previous
              
              
                Ciclo de vida de desarrollo](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/ciclovidadesarrolloseguro/) [Next
              
              
                Linemientos-y-controles-de-seguridad-en-la-construccion-de-aplicaciones](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/guidelinecontrolsecurity/)

---

# SECCION: Lineamiento > Seguridad-en-el-desarrollo-y-despliegue-de-codigo
**Ruta original:** `Lineamiento/Seguridad-en-el-desarrollo-y-despliegue-de-codigo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/securityincodedevdeploy/

El presente documento aplican a todos los desarrollos de las aplicaciones Web, API o Móviles que traten información o den servicio a Telefónica del Perú; y para  soluciones desplegadas en infraestructura: On Premise, Híbrido y en la Nube. 

# 1. CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 13/10/2022 | Versión inicial | Equipo Seguridad |

# 2. Introducción

El presente documento aplican a todos los desarrollos de las aplicaciones Web, API o Móviles que traten información o den servicio a Telefónica del Perú; y para  soluciones desplegadas en infraestructura: On Premise, Híbrido y en la Nube. 

# 3. Consideraciones generales

## 3.1. Desarrollo de Software

- **Elegir cuidadosamente el nombre de las clases**: El nombre de las clases debe ser definida en singular, tiene que ser significativo y tener relación con el propósito de la clase. Evitar los  nombres largos. 
- **Elegir cuidadosamente el nombre de los métodos**: El nombre debe contener un verbo, seguido de la finalidad del método. Se debe utilizar nombres que tengan sentido, sean entendibles y se expliquen por sí mismos. Evitar los nombres excesivamente largos. 
- **Codificar clases pequeñas**: El tamaño de la clase debe tener el alcance de solo la funcionalidad para la cual fue creada. Se debe asegurar que las clases se enfoquen en hacer un pequeño número de acciones de manera efectiva. 
- **Codificar métodos pequeños**: Limitar los métodos a una única tarea o actividad. Un método grande puede contener subgrupos de funcionalidades. Refactorizar cuando será necesario para mejorar la responsabilidad y el alcance de los métodos. 
- **Utilizar librerías estándar**: Respecto a este punto más adelante en el documento ahondaremos sobre el uso de librerías y frameworks, sin embargo, es recomendable usar librerías estándar que ya han sido testeadas, ejecutadas y usadas por otros, esto no sólo mejora la eficiencia del developer, sino que reduce las posibilidades de tener errores en el código. 
- **Documentar el código**: Este proceso es sumamente importante ya que al documentar el código se optimiza tiempo respecto a la resolución de bugs, o futuras features. Además, es una buena práctica a nivel de seguridad para establecer el paradigma de programación utilizado y continuar con el hilo, sin salirse del estándar actual. Esta documentación debe mantenerse actualizada. 
- **Comentar el código**: Mantener el código limpio, comentando lo estrictamente necesario y evitando los comentarios que no aporten valor. 
- **Utilizar un sistema de codificación**: Todos los archivos del proyecto deben utilizar la codificación UTF-8. 
- **Código duplicado**: Evitar duplicar código, cada fragmento de código debe tener una representación única e inequívoca en el sistema. Refactorizar el código para extraer los fragmentos comunes para no duplicar funcionalidad 

## 3.2. Despliegue

### 3.2.1. Seguridad en Imágenes y Contenedores

Cuando se construye una imagen en contenedor, lo común es partir de una imagen base de un sistema operativo o un producto ya terminado y desde ahí el tamaño de la imagen va creciendo. A nivel de seguridad cada paquete individualmente puede comprometer la seguridad de nuestras aplicaciones si en ellas se contienen fallas de seguridad 

# 4. CI/CD Security Risk

El flujo de CI/CD conforman una parte esencial de cualquier software en una organización. Entregan código desde la estación de trabajo de un desarrollador hacia los ambientes productivos. 

Estas características permiten una entrega de software más rápida, flexible y diversa. Sin embargo, también se han actualizado la superficie de ataque con una variedad de nuevos vectores y oportunidades para los atacantes. 

A continuación, se va identificar áreas de enfoque con la finalidad de asegurar su ecosistema de CI/CD, tomando en cuenta las siguiente 

## 4.1. Mecanismo flujo de control insuficiente

**Definición**: Los mecanismos de control de flujo insuficientes se refieren a la capacidad de un atacante, que ha obtenido permisos a un sistema dentro del proceso de CI/CD (SCM, CI, repositorio de artefactos, dependencias, librerías, etc.), para introducir sin ayuda código malicioso a través del proceso CI/CD, principalmente debido a la falta de mecanismos que imponen una aprobación o revisión adicional. Es decir, no existe mecanismos de control sobre lo ya mencionado. 

**Descripción**: Los flujos de CI/CD están diseñados para la distribución de aplicaciones con velocidad. Se puede crear un nuevo código en la máquina de un desarrollador y que luego llegue a entornos productivos en cuestión de minutos, a menudo con plena confianza en la automatización y un mínimo participación humana. Se deben introducir continuamente medidas y controles destinados a garantizar que ninguna entidad individual (humana o aplicación) pueda introducir código a través del proceso sin tener que someterse a un conjunto estricto de revisiones y aprobaciones. 

**Impacto**: Un atacante con acceso puede abusar de los mecanismos de control de flujo insuficientes para implementar código malicioso. Una vez creado, se envía a través del pipeline, potencialmente hasta producción, sin cualquier aprobación o revisión. De darse el caso expuesto, un atacante podría realizar las siguientes acciones: 

- Push a código a una rama del repositorio, que se implementa automáticamente a través 
del pipeline a la producción. 
- Push a código a una rama del repositorio y luego active manualmente un pipeline que 
envía el código a producción. 
- Push a el código a una librería de utilidades, que es utilizada por el código que se ejecuta 
en producción. 

## 4.1.1. Lineamiento de mecanismos flujo de control insuficiente

Establecer mecanismos de control de flujo de pipelines para garantizar que ninguna entidad individual (humano /programa) es capaz de enviar código y artefactos confidenciales a través del despliegue sin verificación o validación externa. Esto se puede lograr implementando las siguientes medidas 

- Configurar reglas de protección de ramas en el código que se utiliza en producción y otros sistemas sensibles. Siempre que sea posible, evite la exclusión del usuario cuentas o ramas, de las reglas de protección de ramas. Donde se otorgan las cuentas de usuario permiso para enviar código no revisado a un repositorio, asegurarse de que esas cuentas no tengan el permiso para activar los pipline de implementación conectadas al  repositorio. 
- Limitar el uso de las reglas de combinación automática y asegurar de que, dondequiera xque estén en uso, son aplicables a la cantidad mínima de contextos. Revisar el código de todas las fusiones automáticas y reglas minuciosamente, para garantizar que no se puedan eludir y evitar la importación de terceros códigos en el proceso de integración automática. 
- Detectar y evitar desviaciones e inconsistencias entre el código que se ejecuta en producción y su origen CI/CD 

## 4.2. Identidad inadecuada y gestión de acceso

**Definición**: Los riesgos de una gestión de acceso e identidad inadecuada se derivan de las dificultades para gestionar la gran cantidad de identidades repartidas en los diferentes sistemas del ecosistema, desde el control de la fuente hasta la implementación. La existencia de identidades mal administradas, tanto cuentas humanas como robots, aumenta el riesgo y el daño potencial.
**Descripción**: Los procesos de entrega de software consisten en múltiples sistemas conectados entre sí con el objetivo de mover código y elementos desde los ambientes de desarrollo a los de producción. Cada sistema proporciona múltiples métodos de acceso e integración (nombre de usuario y contraseña, token de acceso personal, aplicaciones de autenticación, complementos y/o claves SSH). Los diferentes tipos de cuentas y el método de acceso pueden tener potencialmente su propio método de aprovisionamiento, conjunto de políticas de seguridad y modelo de autorización. Esta complejidad crea desafíos en gestionar las diferentes identidades a lo largo de todo el ciclo de vida de la identidad y garantizar que los permisos están alineados con el principio de privilegio mínimo. Además, en un entorno típico, las cuentas de usuario promedio son altamente permisivas, y son utilizadas principalmente por ingenieros que requieren la flexibilidad para poder crear cambios importantes en el código y la infraestructura durante el desarrollo u operación. 

Debe ser considerado en este punto el tratamiento de:
- **Identidades obsoletas**: Empleados/sistemas que no están activos y/o ya no requieren acceder, pero que conservan sus privilegios por una inadecuada gestión del ciclo de vida del usuario o identidad. 
- **Identidades externas**: Empleados registrados con una dirección de correo electrónico de un dominio que no es de su propiedad o gestionado por la organización. En este escenario, la seguridad de estas cuentas depende en gran medida de la seguridad de las cuentas externas a las que están asignados. Dado que estas cuentas no son administradas por la organización, no necesariamente cumplen con la política de seguridad de la organización. 

**Impacto**: La existencia de un gran número de identidades, tanto humanas como robots en todo el ecosistema de CI/CD, administradas sin una correcta gestión de usuarios, así como la falta de mecanismos de autenticación robustos, aumentan los riesgos de comprometer cuentas. Asimismo, las prácticas de administración de acceso y uso de cuentas demasiado permisivas sin respetar el principio de mínimo privilegio, potencian el riesgo de daño de los sistemas. 

## 4.2.1. Lineamientos de identidad inadecuada y gestión de acceso

- Se debe llevar a cabo un análisis y un mapeo continuos de todas las identidades en todos los sistemas dentro del ecosistema (Desarrollo, Certificación y Producción). Para cada identidad, se debe asignar el proveedor de identidad, el nivel de permisos otorgados de acuerdo a su rol. Asegurar de que todos los métodos de acceso programático están cubiertos en el análisis. 
- Eliminar los permisos que no sean necesarios para el trabajo en curso de cada identidad en todos los diferentes sistemas en el medio ambiente. 
- Determinar un período aceptable para deshabilitar/eliminar cuentas obsoletas y deshabilitar/eliminar cualquier identidad que haya superado el período predeterminado de inactividad. 
- Evitar crear cuentas de usuario locales. En su lugar, crear y administrar identidades utilizando un componente de organización centralizada. Siempre que se utilicen cuentas de usuario locales, asegurar de que las cuentas que ya no requieren acceso estén deshabilitadas/eliminadas y que las políticas de seguridad de todas las cuentas existentes coinciden con las políticas de la organización. 
- Mapear continuamente a todos los colaboradores externos, asegurando que sus identidades estén alineadas con el principio de mínimo privilegio. Siempre que sea posible, conceder permisos con una fecha de caducidad predeterminada, tanto para cuentas humanas como programáticas, y deshabilitar la cuenta una vez que el trabajo esté culminado.
-Abstenerse de permitir que los usuarios se autorregistren en los sistemas y conceda permisos según sea necesario. 

## 4.3. Abuso cadena de dependencia

**Definición**: Los peligros de abuso de la cadena de dependencia se refieren a la acción de un agresor para abusar de fallas en relación con la manera en que los ambientes de trabajo y los espacios de creación obtienen dependencias de código. El abuso de la cadena de dependencia da como consecuencia que un paquete maligno se ejecute localmente sin percatarse cuando se integra en producción. 

**Descripción**: La administración de dependencias y paquetes externos usados por el código escrito por uno mismo, se está volviendo cada vez más difícil, dado el número total de sistemas relacionados en el proceso por medio de todos los entornos de desarrollo en una organización. Comúnmente, los paquetes se obtienen por medio de un desarrollador dedicado por lenguaje de programación, comúnmente desde una conjunción de repositorios de paquetes (por ejemplo, Jfrog Artifactory) y repositorios SaaS específicos del lenguaje (por ejemplo, ejemplo: Node.js tiene npm y el registro npm, el pip de Python usa PyPI y las gemas de Ruby utiliza RubyGems). Muchas empresas realizan todo lo viable para identificar la utilización de paquetes con vulnerabilidades y hacer estudios estáticos de código escrito por ellos mismos y de terceros. No obstante, en el entorno del uso de dependencias, hace falta un grupo de controles por igual, fundamental para garantizar el ecosistema de dependencia implicado. Las configuraciones inadecuadas posibilitan que un usuario desprevenido pueda descargar y/o instalar un paquete maligno en vez del paquete que estaba designado a ser integrado. 

**Impacto**: La finalidad de los atacantes que suben paquetes a repositorios públicos utilizando 6una de las técnicas previamente mencionadas, es inyectar código maligno en un host que extrae el paquete. Esto puede ser la estación de trabajo de un desarrollador o un servidor de compilación que extrae el paquete. Una vez el código maligno se está ejecutando, se puede aprovechar para el hurto de credenciales y el desplazamiento lateral dentro del ámbito en el cual se hace. Otro escenario potencial es que el código maligno del atacante llegue a producción. En varios casos, el paquete maligno continuará coexistiendo con las funcionalidades originales que el cliente espera, lo cual conlleva a una menor probabilidad de ser descubierto 

### 4.3.1. Linemientos de abuso cadena de dependencia

- No se deberá permitir que ningún desarrollador extraiga código de manera directa de Internet o de fuentes no confiables. Se debe implementar de la siguiente forma:
    - Constantemente que se consuman paquetes de terceros de un repositorio externo, asegúrese de todos los paquetes se extraen por medio de un proxy interno en vez de manera directa a partir del Internet. Esto posibilita llevar a cabo controles de estabilidad extras en la capa de proxy, como, así como conceder habilidades de indagación alrededor de los paquetes extraídos, en caso de un incidente de vulnerabilidad. 
- Una vez que corresponda, prohibir la sustracción de paquetes de manera directa a partir del exterior. 
- Habilitar la verificación de la suma de control y la verificación de la firma para los paquetes extraídos. 
- Evitar configurar consumidores para sustraer la última versión de un paquete. Es preferible configurar una versión anteriormente examinada o rangos de versión. 
- Asegurar de que todos los paquetes privados se encuentren registrados bajo el alcance de la organización 
- Asegurar de que todo el código que realice alusión a un paquete privado utilice el alcance 
del paquete. 
- Asegurar de que los consumidores se vean forzados a buscar paquetes que se encuentren bajo el control de su organización. alcance solamente de su registro interno. 
- Una vez que se ejecuten scripts de instalación como parte de la instalación del paquete, asegúrese de existente un entorno separado para aquellos scripts, que no posee ingreso a secretos y otros recursos confidenciales accesibles en otras fases del proceso de construcción. 
- Asegurar de que los proyectos internos continuamente contengan archivos de configuración de administradores de paquetes (por ejemplo, .npmrc en NPM) dentro del repositorio de código del plan, para anular cualquier configuración insegura potencialmente que existe en un comprador que busca el paquete. 
- Como regla general, dada la proporción de administradores de paquetes y configuraciones en uso simultáneo, la prevención completa del abuso de la cadena de terceros está lejos de ser trivial. Por consiguiente, se propone aseverarse de que se pone un grado correcto de atención alrededor de la detección, el seguimiento y la mitigación para asegurar que, en caso de incidente, se identifica lo más veloz viable y tiene la porción mínima de mal potencial. En este entorno, todos los sistemas importantes tienen que afianzarse correctamente. 
- Utilizar dependencias, librerías con código vulnerable o componentes maliciosos, estas pasarán por cada etapa del pipeline hasta llegar a prod (esto es muy frecuente por la cantidad de paquetes que en dev se instalan). 

## 4.4. Abuso cadena de dependencia

**Definición**: Es la acción de un atacante con ingreso a sistemas de control de código fuente, y sin ingreso al ámbito de creación, para manipular el proceso de compilación por medio de la inyección de códigos/comandos malignos en la configuración de la canalización de compilación. En esencia "envenenar" la canalización y llevar a cabo código maligno como parte del proceso de compilación 

**Descripción**: El vector PPE abusa de las funciones contra un repositorio SCM, de una forma que causa un CI pipeline para realizar comandos malignos. Usuarios que poseen roles para manipular los archivos de configuración de CI u otros archivos que el trabajo de pipeline de CI se basa, pueden modificar los archivos para que contengan comandos malignos; en última instancia "envenenar" el pipline de CI ejecutando dichos comandos. El motivo es que dichos escenarios, por diseño, tienen dentro código que no ha sufrido ninguna revisión o aprobación. Cuando puede realizar código maligno en el pipeline de CI, el atacante puede hacer una extensa diversidad de operaciones maliciosas, todo dentro del entorno de la identidad del pipeline. Hay 3 tipos de EPI: 

- **PPE directo (D-PPE)**: el atacante modifica el archivo de configuración de CI en un repositorio al que tiene acceso, ya sea dando push al cambio directamente a un repositorio desprotegido con rama remota, o enviando un PR con el cambio de una rama. Dado que la ejecución del despliegue de CI se desencadena a partir de los eventos "push" o "PR", y la ejecución del pipeline se define mediante los comandos en el archivo de configuración de CI modificado, los comandos maliciosos del atacante finalmente se ejecutan en el nodo de compilación una vez que se completa el build pipeline. 
- **PSA indirecto (I-PPE)**: En ciertos casos, el D-PPE no es posible para un atacante con acceso a un repositorio SCM, por ejemplo:
    - Sí, el canal está configurado para utilizar el documento de configuración CI de una rama en el mismo repositorio.
    - Es el documento de configuración de CI se almacena en un repositorio separado del código fuente, ya existente la probabilidad de que un cliente lo edite de manera directa. 
    - Si la compilación del CI está determinada en un sistema propio del CI y no en un documento guardado en el código fuente 

En tal escenario, el atacante todavía puede envenenar el pipline inyectando código maligno en archivos a los que se refiere el documento de configuración de despliegue, ejemplificando: 

- Ejecuta comandos definidos en el archivo “Makefile”.
-Scripts a los que se hace referencia desde el archivo de configuración de la ejecución del pipeline, que se almacenan en el mismo repositorio que el propio código fuente (por ejemplo, Python myscript.py, donde el atacante manipularía myscript.py). 
- Pruebas de código: los marcos de prueba que se ejecutan en el código de la aplicación dentro del proceso de compilación se basan en archivos dedicados, almacenados en el mismo repositorio que el propio código fuente. Los atacantes que pueden manipular el código responsable de las pruebas pueden ejecutar comandos maliciosos dentro de la compilación. 
- Herramientas automatizadas: Linters y escáneres de seguridad utilizados en el CI también suelen depender de un archivo de configuración que reside en el repositorio. Muchas veces estas configuraciones implican cargar y ejecutar código externo desde una ubicación definida dentro del archivo de configuración. 

- **PPE público (3PE)**: la ejecución de un ataque PPE necesita ingreso al repositorio que alberga el documento de configuración de ejecución del pipeline o a los archivos a los que se refiere. Por lo general, el permiso para realizarlo se proveería a los miembros de la organización, primordialmente desarrolladores. Por consiguiente, los atacantes comúnmente tienen que estar en posesión del permiso de un desarrollador en el repositorio para realizar un ataque directo o indirecto de PPE. No obstante, en algunas ocasiones, el envenenamiento de pipeline de CI es posible para atacantes anónimos en Internet: 
    - Los repositorios públicos (por ejemplo, proyectos de código abierto) comúnmente permiten que cualquier cliente pueda contribuir, principalmente por medio de la construcción de demandas de sustracción, ofreciendo cambios en el código. Estos proyectos usualmente se prueban y construyen automáticamente usando una solución de CI, de igual manera a proyectos privados. Si el pipeline de CI de un repositorio público realiza código no supervisado sugerido por anónimo usuarios, es susceptible a un ataque PPE público, o en resumen 3PE. 

**Impacto**: En un ataque PPE exitoso, los atacantes ejecutan código malicioso no revisado en el CI. Esto proporciona al atacante las mismas habilidades y el mismo nivel de acceso que el trabajo de compilación, que incluye: 

- Acceso a cualquier secreto disponible para el trabajo de CI, como variables de entorno o secretos adicionales almacenados en el CI. Al ser responsables de crear código y desplegar artefactos, los sistemas de CI/CD generalmente contienen docenas de credenciales y tokens de alto valor, como para un proveedor de cloud, registros de artefactos y el propio SCM. 
- Ingreso a activos externos para los que el nodo de trabajo tiene permisos, como archivos almacenados en el sistema de archivos del nodo, o las credenciales a un entorno cloud accesible por medio del host oculto. 
- Capacidad de enviar código en la ejecución del pipeline, bajo la apariencia de código legítimo creado por el proceso de compilación. 
- Capacidad para entrar a hosts en la red/entorno del nodo de trabajo. 

### 4.4.1. Linemientos de pipelines envenedados

- Aseguridad que las ejecuciones de pipeline que despliegan código no revisado se ejecuten en nodos aislados, no expuestos a secretos ni entornos confidenciales. 
- Evaluar la necesidad de desencadenar despliegues en repositorios públicos a partir de fuentes externas. Privarse de llevar a cabo pipelines que se originen en bifurcaciones, y considere añadir controles como solicitar aceptación manual para la ejecución de despliegue. 
- Para despliegues confidenciales, ejemplificando esas que permanecen expuestas a secretos, asegurar que cada rama que esté configurada para activar un pipline en el sistema de CI, tenga una regla de defensa de rama en el SCM. 
- Para evadir la manipulación del archivo de configuración de CI, debe revisarse antes de que se ejecute el pipeline. Alternativamente, el archivo de configuración de CI se puede regir en una rama remota, separada de la rama que tiene el código que se está creando en el despliegue. La rama remota debe configurarse como protegida. 
- Elimine los permisos otorgados en el repositorio de SCM de los usuarios que no los necesitan. 
- Cada pipeline solo debe tener acceso a las credenciales que necesita para cumplir su propósito. Las credenciales deben tener los privilegios mínimos requeridos. 

## 4.5. Control de acceso en pipeline

**Definición**: Los nodos de ejecución de pipeline poseen ingreso a varios recursos y sistemas dentro y fuera del ámbito de despliegue. Al llevar a cabo código maligno en una ejecución de pipeline, los atacantes aprovechan los peligros PBAC (Controles de ingreso basados en pipelines) insuficientes para abusar del permiso otorgado al pipeline para desplazarse lateralmente dentro o fuera del sistema CI/CD. 

**Descripción**: Los nodos que ejecutan pipelines conducen a cabo los comandos especificados en la configuración de despliegue y, al hacerlo, realizan una amplia gama de actividades confidenciales, tales como: 

- Entrar al código fuente, compilarlo y probarlo. 
- Obtener secretos de numerosas ubicaciones, como variables de entorno, bóvedas, servicios de identidad basados en la nube (como el servicio de metadatos de AWS) y otras ubicaciones. 
- Producir, cambiar y desplegar paquetes. PBAC es un término que hace referencia al entorno en el cual cada pipeline y cada paso dentro dicho despliegue se está ejecutando. Dada la naturaleza enormemente sensible y crítica de cada pipeline, es imperativo determinar cada pipeline al grupo preciso de datos y recursos a los que requiere entrar. 
- Idealmente, cada step del pipeline debería estar restringido de tal forma que asegure que en caso de que un atacante logre realizar código maligno dentro del entorno del despliegue, la expansión del mal potencial mínima. PBAC incluye controles involucrados con varios recursos en el entorno de ejecución del pipeline: 
- Ingreso dentro del ámbito de ejecución del despliegue: al código, secretos y variables de entorno. 
- Permisos para el host oculto y otros nodos de despliegue. 
- Filtros de ingreso y egreso a internet. 

**Impacto**: Una pieza de código maligno que puede ejecutarse en el entorno del nodo de ejecución de despliegue tiene todos los permisos de la fase de la ejecución pipeline en la que se realiza. Puede ingresar a bóvedas de secretos, entrar a la host ocultos y conectarse a cualquiera de los sistemas a los que tiene ingreso la ejecución del pipeline en cuestión. Esto puede conducir a la exposición de datos confidenciales, desplazamiento lateral dentro del ámbito de CI, ingreso potencial a servidores y sistemas fuera del ámbito de CI, e integración de paquetes malignos durante el despliegue, incluido producción 

### 4.5.1. Linemientos de control de acceso en pipeline

- No debe ser usado un nodo compartido para despliegues con diferentes niveles de sensibilidad que requieran ingreso a diferentes recursos. Los nodos compartidos tienen que usarse solo para despliegues con idénticos niveles de confidencialidad. 
- Confirmar que los secretos que se usan en los sistemas de CI/CD tengan un alcance que posibilite cada pipeline y paso para tener ingreso solo a los secretos que necesita. 
- Revertir el nodo de ejecución a su estado original luego de cada ejecución de despliegue. 
- Asegurar de que el cliente del sistema operativo que hace el trabajo de despliegue tenga roles de sistema operativo en el nodo de ejecución según el principio de mínimo privilegio. 
- Los trabajos de despliegue de CI y CD deben tener funciones limitados en el nodo del controlador. Una vez que corresponda, se ejecutará trabajos de canalización en un nodo sin dependencia y dedicado. 
- Asegurar de que el nodo de ejecución tenga los parches que corresponden. 
- Asegurar de que la segmentación de la red en el ámbito en el cual se hace el trabajo, se encuentre configurada para permitir que el nodo de ejecución acceda solo a los recursos que necesita en la red. Abstenerse de conceder ingreso ilimitado a Internet para construir nodos. 
- Una vez que se ejecuten scripts de instalación como parte de la instalación del paquete, asegurar la existencia de un entorno separado para aquellos scripts, que no posea ingreso a secretos y otros recursos confidenciales accesibles en otras fases del proceso de construcción. 
- Los usuarios solo deberán acceder a los pipelines que tienen permisos 

## 4.6. Higiene insuficiente de credenciales

**Definición**: Los peligros de depuración insuficientes de credenciales se relacionan con la acción de un atacante para obtener y utilizar diversos secretos y tokens repartidos por toda la ejecución del pipeline, debido a fallas en relación con la entrada a controles alrededor de las credenciales, administración secreta insegura y credenciales con acceso permisivos. 

**Descripción**: Los espacios de CI/CD permanecen construidos con diversos sistemas que se comunican y autentican uno contra el otro, construyendo enormes retos alrededor de la custodia de las credenciales, debido a la enorme variedad de entornos en los cuales tienen la posibilidad de existir. Las credenciales son usadas por la aplicación en tiempo de ejecución. Las credenciales para los sistemas de producción son usadas por despliegues para implementar infraestructura, paquetes y aplicaciones en producción. Los desarrolladores usan credenciales como parte de sus ámbitos de prueba y en su código e instrumentos. Esta variedad de contextos, junto con la gran cantidad de métodos y técnicas para almacenarlos y usarlos, crea un gran potencial para el uso inseguro de las credenciales 

Algunas fallas importantes que afectan la higiene de las credenciales: 

- Código que tiene credenciales que se envían a una de las ramas de un SCM en el repositorio: Esto podría ser por error, sin notar la sensibilidad del código, o deliberadamente, sin entender el peligro de realizarlo. Desde aquel instante, las credenciales permanecen expuestas a cualquiera con ingreso de lectura al repositorio, e inclusive si se eliminan de la rama en la que se hizo push, continúan apareciendo en el historial de confirmaciones, disponible para ser observado por cualquiera con ingreso al repositorio. 
- Credenciales usadas de manera insegura en los procesos de compilación y utilización. Estas credenciales se usan para el ingreso a repositorios de códigos, leer y escribir en ellos; y enviar recursos y paquetes en espacios de producción. Se debe efectuar las siguientes interrogantes:
    - ¿En qué entorno y con qué procedimiento se usa cada grupo de credenciales?
    - ¿Puede cada pipeline entrar solo a las credenciales que requiere para llevar a cabo su propósito?
    - ¿Se puede obtener credenciales por medio de código no inspeccionado que fluye por medio de la integración? 
    - ¿Cómo se inyectan estas credenciales en la compilación? ¿Están las credenciales disponibles solo en tiempo de ejecución, y solo a partir de los entornos donde se requieren? 
- Credenciales en capas de imagen del contenedor: Credenciales que únicamente se requieren para crear la imagen y que todavía existen en una de las capas de imagen, que podrían estar disponibles para cualquier persona que pueda descargar la imagen. 
- Credenciales impresas en la salida de la consola: las credenciales que se utilizan en los despliegues acostumbran imprimirse en la salida de la consola, de manera deliberada o desapercibida. Esto podría dejar credenciales expuestas en escrito en los registros, disponible para cualquiera con ingreso a los resultados de compilación. Dichos registros tienen la posibilidad de fluir potencialmente a los sistemas de administración de registros, extendiendo su superficie de exposición. 
- Credenciales no rotadas: ya que las credenciales permanecen repartidas por todo el ecosistema, permanecen expuestas a un enorme conjunto de empleados y terceros. Rotar credenciales tiene como consecuencia un constante aumento de usuarios en posesión de credenciales válidas. 

**Impacto**: Las credenciales son el objeto más buscado por los atacantes, buscan usarlas para ingresar a recursos de importancia o para inyectar códigos y paquetes malignos. Los ambientes de desarrollo otorgan a los atacantes diversas vías para obtener credenciales. El enorme potencial de error humano, junto con la falta de entendimiento alrededor de la estabilidad administración de credenciales, colocan los recursos de la organización en peligro de compromiso debido a la exposición de sus credenciales. 

### 4.6.1. Linemientos de higiene insuficiente de credenciales

- Entablar métodos para mapear constantemente las credenciales encontradas en las diferentes aplicaciones del ecosistema. Asegurar de que cada grupo de credenciales sigue el principio del privilegio mínimo y se le ha otorgado el grupo preciso de permisos que requiere el servicio que lo usa. 
- Evitar compartir el mismo grupo de credenciales en diversos entornos. 
- Utilizar credenciales temporales sobre credenciales fijas durante la fase de desarrollo. En el caso de credenciales fijas, establezca un método para rotar periódicamente cada una de las credenciales e identificar credenciales obsoletas. 
- Configurar la utilización de credenciales para que se limite a condiciones predeterminadas (pertenecer a una lista de accesos o tener una procedencia específica) para asegurar que, inclusive en caso de compromiso, las credenciales filtradas sean imposibles de utilizar fuera de su ámbito. 
- Identificar secretos enviados y almacenados en repositorios de códigos. Utilizar controles como un complemento en el IDE para detectar secretos usados en los cambios locales, escaneo automático en cada push de código y escaneos periódicos en el repositorio y sus confirmaciones anteriores. 
- Confirmar que los secretos que se aplican en los sistemas de CI/CD tengan un alcance que posibilite que step en el pipeline pueda tener ingreso solo a los secretos que necesita. 
- Utilizar los recursos integrados de los proveedores o herramientas de terceros para prevenir que se imprima información confidencial en las salidas de la consola de compilación. 
- Verificar que toda información confidencial sea eliminen de cualquier tipo de paquete, tales como: capas de imágenes de contenedores, archivos binarios o gráficos de Helm. 

## 4.7. Configuración insegura del sistema

**Definición**: Los riesgos de configuración insegura del sistema surgen de errores de configuración de seguridad, configuración y compactación de varios sistemas (p. ej., SCM, CI, repositorio de paquetes), que podrían estar al alcance de la mano para los atacantes que desean expandir su entorno. 

**Descripción**: Los ambientes de CI/CD se conforman de diversos sistemas, proporcionados por una diversidad de proveedores. Al optimizar la estabilidad de CI/CD, los desarrolladores tienen que hacer hincapié tanto en el código como en instrumentos que fluyen por medio del pipeline así como la postura de cada sistema personal. De igual manera a otros sistemas que almacenan y procesan datos, los sistemas CI/CD implican diversos ajustes y configuraciones de estabilidad en todos los niveles: aplicación, red e infraestructura. Esta configuración tiene una gigantesca predominación en la postura de estabilidad de los espacios de CI/CD y la susceptibilidad a un compromiso potencial. Atacantes de todos los niveles de sofisticación, permanecen continuamente atentos a probables vulnerabilidades de CI/CD y configuraciones incorrectas que tienen la posibilidad de aprovecharse en su beneficio. A continuación algunos escenarios de configuración insegura de sistemas: 

- Un sistema y/o elemento autogestionado con una versión desactualizada o carente de importantes parches de seguridad. 
- Un sistema que tiene controles de ingreso a la red bastante permisivos. 
- Un sistema auto hosteado que tiene permisos administrativos en el sistema operativo oculto. 
- Un sistema con configuraciones inseguras. Las configuraciones típicamente determinan propiedades clave de estabilidad que deben ver con autorización, controles de ingreso y registro. En varios casos, las configuraciones establecidas no son seguras y requieren mejoras. 

**Impacto**: Un atacante puede aprovechar una brecha de vulnerabilidad en uno de los sistemas CI/CD para obtener ingreso no autorizado o comprometer el SO. Un atacante puede abusar de estas fallas para manipular flujos de CI/CD, obtener tokens confidenciales y acceder potencialmente a espacios de producción. En ciertos escenarios, dichas deficiencias tienen la posibilidad de permitir que un atacante se mueva lateralmente dentro del ambiente y fuera del entorno de los sistemas CI/CD. 

### 4.7.1. Linemientos de configuración insegura del sistema

- Mantener un inventario de las versiones y sistemas actuales en donde se incluya los propietarios de cada uno de ellos. Comprobar continuamente las vulnerabilidades en estos componentes. Si hay un parche de seguridad está disponible, actualizar el componente vulnerable. Si no existe un parche de seguridad para la vulnerabilidad, considerar remover el componente o sistema, o en todo caso reducir el impacto potencial de la vulnerabilidad restringiendo el acceso al sistema, o la capacidad de ejecutar operaciones sensibles en él. 
- Asegurar que el ingreso a la red en la que se encuentran los sistemas esté alineado con el principio del mínimo privilegio. 
- Establecer un proceso para comprobar periódicamente cada una de las configuraciones del sistema que tienen la posibilidad de generar un impacto en la postura de estabilidad y garantizar que todos los ajustes sean óptimos. 
- Asegurar de que las funciones para los nodos de ejecución del despliegue, se concedan según el mínimo privilegio. Una mala configuración común en este entorno es conceder funciones de depuración en los nodos de ejecución a los desarrolladores. Es imperativo tener presente que cualquier usuario con la función de entrar al nodo de ejecución en modo de depuración puede exponer todos los secretos. 

## 4.8. Uso no permitido de servicios de terceros

**Definición**: Los riesgos que tienen que ver con el uso no controlado de servicios de terceros se basan en la extrema facilidad con la que se puede otorgar acceso a un servicio de terceros a los recursos en los sistemas de CI/CD, expandiendo efectivamente la superficie de ataque de la organización. 

**Descripción**: Es común encontrar en una organización a varios terceros conectados a sus sistemas y procesos de CI/CD. Los procedimientos para conceder ingreso a terceros son cada vez más variados. Tomando un SCM común - GitHub SAAS - como ejemplo, las aplicaciones de terceros tienen la posibilidad de estar conectadas por medio de los siguientes procedimientos: 
- Aplicación Repositorio
- Aplicación OAuth 
- Aprovisionamiento de un token de ingreso proporcionado a la aplicación de terceros.
- Aprovisionamiento de una clave SSH concedida a la aplicación de terceros. 

**Impacto**: La falta de gobernanza y visibilidad en torno a las implementaciones de terceros impide que las organizaciones mantengan RBAC dentro de sus sistemas de CI/CD. Toda la inseguridad de un tercero es trasladada a la compañía, las organizaciones son tan seguras como los terceros implementen. La implementación insuficiente de RBAC y los privilegios mínimos en torno a terceros, junto con un gobierno y diligencia mínimos en torno al proceso de implementaciones de terceros, crean un aumento significativo de la superficie de ataque de la organización 

Dada la naturaleza altamente interconectada de los sistemas y entornos de CI/CD,si la seguridad de un tercero se ve comprometida puede aprovecharse para causar daños mucho más allá del alcance del sistema al que está conectado (por ejemplo, un tercero con permisos de escritura en un repositorio, puede ser aprovechado por un atacante para enviar código al repositorio, lo que a su vez desencadenará una compilación y ejecutará el código malicioso del atacante en el sistema de compilación) 

### 4.8.1. Linemientos para uso no permitido de servicios de terceros

Los controles de gobernanza alrededor de los servicios de terceros tienen que implementarse en cada fase del periodo de vida de uso de servicios de terceros: 

- Aprobación: Establezca procedimientos de investigación para garantizar que los terceros a los que se otorga acceso a los recursos en cualquier parte del ecosistema, sean aprobados antes de que se le otorgue acceso al entorno, y que el nivel de permiso que se les otorgue esté alineado con el principio de privilegio mínimo. 
- Integración: Introducir controles y procedimientos para mantener una visibilidad continua y seguimiento sobre todos los terceros integrados en los sistemas de CI/CD, incluidos:
    - Método de integración. Asegúrese de que todos los procedimientos de integración para cada sistema permanecen cubiertos (incluidas aplicaciones de mercado, accesorios, aplicaciones OAuth, tokens de ingreso, etcétera.). 
    - Nivel de permiso otorgado a la tercera parte. 
    - Nivel de permiso actualmente en uso por el tercero. 
- Visibilidad sobre la utilización constante: asegúrese de que cada tercero se encuentre reducido y alcance los recursos específicos a los que necesita ingreso y remover los no usados y/o redundantes permisos. Los terceros que permanecen incluidos como parte del proceso de compilación tienen que ejecutarse en un entorno de alcance con ingreso reducido a secretos y código, y con estrictos filtros de acceso y salida. 
- Des aprovisionamiento: revise periódicamente todos los terceros incluidos y elimine los que por el momento no se aplican. 
- Cierre de accesos autorizados a los servicios y recursos a terceros, al término del tiempo establecido del trabajo. 

## 4.9. Artefacto inadecuado de validación de integridad

**Definición**: Los peligros de validación de totalidad de instrumentos inadecuados permiten que un atacante tenga ingreso a uno de los sistemas en el proceso de CI/CD para dar push a código maligno (aunque aparentemente benigno) o paquetes en el pipeline, gracias a mecanismos insuficientes para asegurar la validación de código e instrumentos. 

**Descripción**: Los procesos de CI/CD consisten en múltiples pasos, responsables en última instancia de llevar el código desde la estación de trabajo de un desarrollador hasta producción. Hay múltiples recursos que se alimentan en cada paso, combinando recursos y artefactos internos con paquetes y artefactos de terceros obtenidos de ubicaciones remotas. El hecho de que el recurso final dependa de múltiples fuentes repartidas en los diferentes pasos, proporcionadas por múltiples contribuyentes, crea múltiples puntos de entrada a través de los cuales se puede manipular este recurso final. Si un recurso manipulado pudo infiltrarse con éxito en el proceso de entrega, sin despertar sospechas ni encontrar puertas de seguridad, lo más probable es que continúe fluyendo a través del pipeline, hasta producción, bajo la apariencia de un recurso legítimo. 

**Impacto**: La validación errónea de la totalidad del paquete podría ser aprovechada por un atacante con un punto de apoyo dentro el proceso de entrega de programa para mandar un paquete maligno por medio del despliegue, en última instancia resultando en la ejecución de código maligno, así sea en sistemas dentro del proceso de CI/CD en producción. 

Dada la naturaleza altamente interconectada de los sistemas y entornos de CI/CD,si la seguridad de un tercero se ve comprometida puede aprovecharse para causar daños mucho más allá del alcance del sistema al que está conectado (por ejemplo, un tercero con permisos de escritura en un repositorio, puede ser aprovechado por un atacante para enviar código al repositorio, lo que a su vez desencadenará una compilación y ejecutará el código malicioso del atacante en el sistema de compilación) 

### 4.9.1. Linemientos de artefacto inadecuado de validación de integridad

La prevención de riesgos de validación de integridad de paquetes inadecuados requiere una   colección de medidas, a través de diferentes sistemas y etapas dentro de la cadena de entrega de software. Considere los siguientes lineamientos: 

- Implemente procesos y tecnologías para validar la integridad de los recursos desde el desarrollo hasta producción. Cuando se genera un recurso, el proceso incluirá la firma de ese recurso mediante una infraestructura de firma de recursos externa. Antes de consumir el recurso en los pasos posteriores del despliegue, la integridad del recurso debe validarse con la autoridad de firma. Algunas medidas predominantes a considerar en este contexto: 
- Firma de código: las resoluciones de SCM brindan la función de firmar compromisos por medio de una clave exclusiva para cada colaborador. Esta medida se puede aprovechar para evitar que las confirmaciones sin firmar fluyan por el despliegue. 
- Programa de verificación de paquetes: uso de herramientas para la firma y verificación del código y los aparatos dan una forma de eludir que el programa no verificado sea entregado por el pipeline. 
- Detección sin control de configuración: medidas destinadas a identificar la configuración de desviaciones, por ejemplo: recursos en ámbitos de nube que no se gestionan por medio de una plantilla de IAC firmada; potencialmente indicativa de los recursos que fueron desplegados por una fuente o un proceso que no es de confianza. 

## 4.10. Registro insuficiente y seguridad

**Definición**: Los peligros de registro y visibilidad insuficientes permiten que un atacante lleve a cabo ocupaciones maliciosas dentro del ámbito de CI/CD sin ser detectado a lo largo de ninguna etapa de la supervisión del ataque en cadena, incluida la identificación de las técnicas, estrategias y procedimientos del atacante como parte de cualquier indagación siguiente al incidente. 

**Descripción**: La existencia de sólidas capacidades de registro y visibilidad es esencial para que una organización pueda prepararse, detectar e investigar un incidente relacionado con la seguridad. 

Si bien las estaciones de trabajo, los servidores, los dispositivos de red y las aplicaciones comerciales y de TI generalmente se tratan en profundidad dentro de los programas de registro y visibilidad de una organización, a menudo no es el caso con los sistemas y procesos en entornos de desarrollo. Dada la cantidad de posibles vectores de ataque que aprovechan los entornos y procesos de desarrollo, es imperativo que los equipos de seguridad desarrollen las capacidades adecuadas para detectar estos ataques tan pronto como ocurran. Dado que muchos de estos vectores implican aprovechar el acceso en los diferentes sistemas, un aspecto clave para enfrentar este desafío, es crear niveles sólidos de visibilidad en torno al acceso humano. Dada la naturaleza sofisticada de los vectores de ataque de CI/CD, existe el mismo nivel de importancia para los registros de auditoría de los sistemas, acceso de usuarios, creación de usuarios, modificación de permisos y registros de aplicación, push a eventos a un repositorio, ejecución de compilaciones, carga de paquetes. 

**Impacto**: Con atacantes cambiando gradualmente su enfoque a los espacios de desarrollo como un medio para poder hacer sus fines, las empresas que no aseguran el conveniente registro y controles de visibilidad cerca de aquellos espacios, puede fracasar en identificar una brecha y confrontar enormes problemas en la mitigación o remediación gracias a las mínimas habilidades de averiguación. La era y los datos son los bienes más importantes para una organización bajo ataque. La realidad de cada una de las fuentes de datos importantes en una localización centralizada podría ser la diferencia entre un resultado conocido y devastador en un escenario de contestación a incidentes. 

Dada la naturaleza altamente interconectada de los sistemas y entornos de CI/CD,si la seguridad de un tercero se ve comprometida puede aprovecharse para causar daños mucho más allá del alcance del sistema al que está conectado (por ejemplo, un tercero con permisos de escritura en un repositorio, puede ser aprovechado por un atacante para enviar código al repositorio, lo que a su vez desencadenará una compilación y ejecutará el código malicioso del atacante en el sistema de compilación) 

### 4.10.1. Linemientos para registro insuficiente y seguridad

Existen varios elementos para lograr un adecuado registro y visibilidad: 

- Mapeo del entorno: no se puede lograr capacidades de visibilidad sólidas al no estar muy familiarizado con todos los diferentes sistemas involucrados y es una amenaza potencial. Las infracciones potenciales pueden involucrar a cualquier sistema que realice las siguientes acciones:
    - Participación en el proceso de CI/CD, incluidos SCM, CI, repositorio de artefactos, paquetes Software de gestión, registros de contenedores, CD y motores de orquestación (p. ej., K8). Identificar y crear un inventario de todos los sistemas utilizados en la organización, cubrir todas las instancias de estos sistemas (especialmente en relación con el autogobierno) tal como, Jenkins. 
- Identificación y activación de las fuentes de registro apropiadas cuando corresponda. Una vez que se identifica el sistema, el siguiente paso es asegurarse de que todos los registros relevantes estén habilitados. Porque no es el modo predeterminado en diferentes sistemas, debe haber visibilidad optimizada para acceso manual y programado para todos los eventos permitidos. Es importante colocar al mismo nivel énfasis en identificar todas las fuentes relevantes de registros de auditoría y fuente de registro. 
- Enviar registros a una ubicación centralizada (por ejemplo, SIEM) para admitir la agregación y correlación de registro entre diferentes sistemas de detección e investigación. 
- Crear alertas para detectar actividades inusuales y potencialmente maliciosas. 

# 5. Client-Site Storage e IndexedDB

## 5.1. Local Storage

Datos que se guardan persistentes en el cliente, alternativa de cookies también conocido como “Client-Site storage” es similar a las cookies tradicionales, sin embargo, es más completo y robusto ya que no solamente extiende el tamaño de los datos que se pueden guardar, que en el caso de las cookies es solamente de 4kb, mientras que en el caso del almacenamiento local en HTML5 puede llegar hasta los 10MB. Por otro lado, a diferencia de las cookies, los datos almacenados no caducan y además, no se envían en cada petición entre cliente y servidor como sí que ocurre con las cookies. El mecanismo de almacenamiento local de HTML5, es una mejora considerable a la hora de guardar datos en el cliente sin depender de las cookies tradicionales y cuenta con una API que permite acceder y manipular sus elementos por medio de JavaScript, utiliza tres métodos: 

- setItem ('clave", valor') 
- getItem("clave “): 'valor 
- removeItem (' clave ') => elimina el valor almacenado. 

El almacenamiento Global es un espacio de memoria en el navegador en el que los sitios web pueden almacenar datos persistentes que no necesitan ser enviados posteriormente al servidor y aunque en los primeros borradores de la especificación se mencionaba que los valores almacenados en dicho espacio podían ser públicos a cualquier dominio, los desarrolladores de los navegadores web más populares no adoptaron esa recomendación por cuestiones de seguridad y los datos almacenados en dicha zona, ahora se asocian automáticamente con el dominio en cuestión. En las versiones más recientes de navegadores como Chrome o Firefox, el objeto “globalStorage” deja de ser soportado y en su lugar se utiliza el objeto “localStorage”, con lo cual los tipos de almacenamiento Local y Global se fusionan en uno solo por medio del uso del objeto “localStorage” 

## 5.2. Session Storage

**Descripción**: El almacenamiento del tipo Session Storage funciona básicamente igual que el almacenamiento del tipo Local, con la diferencia de que el objeto “sessionStorage” se limpia automáticamente cuando el usuario cierra el navegador web o la pestaña del sitio web. 

Ahora bien, una vez comprendido el funcionamiento del “Client-Site storage” definido en HTML5, se puede apreciar rápidamente que si existe una API para acceder a los objetos que se encuentran almacenados en dicho espacio, un atacante podría aprovechar de dicha API para acceder a información sensible que se encuentre almacenada allí y eso es justo lo que puede ocurrir cuando una aplicación web con HTML5 tiene vulnerabilidades que permiten la ejecución arbitraria de código. 

## 5.3. IndexedDB

Es una manera de almacenar datos de manera persistente en el navegador. Almacena pares llave - valor. Los valores pueden ser objetos con estructuras complejas, y las llaves pueden ser propiedades de esos objetos La API de IndexedDB  es mayormente asíncrona. IndexedDB usa eventos DOM para notificar cuando los resultados están disponibles. IndexedDB es orientada a objetos. 

Además, IndexedDB es un sistema de base de datos transaccionales, capaz de almacenar información estructurada dentro del navegador. IndexedDB, a diferencia de otras opciones que tenemos para el almacenamiento en el navegador, es perfecta para almacenar grandes cantidades de datos, como por ejemplo catálogos, u otros que necesitan además una forma de búsqueda rápida de la información. 

Una característica que lo hace perfecto para que sea usado con Progressive Web Apps es que es Asíncrono, por lo que el sistema de acceso a la información mediante Javascript no es bloqueante para el navegador. 

Entre las librerías más conocidas y apropiadas para facilitar el trabajo con la base de datos IndexedDB sugerimos un par de alternativas: 

- **LocalForage**: Su funcionalidad es bastante sencilla, y muy parecido al localStorage. 
- **Dexie.js**: Permite utilizar fácilmente promesas y está muy bien documentada. 

## 5.4. Lineamientos para el almacenamiento de data en Client Storage e IndexedDB

En **Local Storage** la data que vamos a establecer como información poco sensible pueden ser datos genéricos, información ya visualizada, data de css y html. Esta debe almacenarse en localStorage ya que puede ocupar entre 5 y 10MB dependiendo del navegador web. 

En **Session Storage** la data que podemos establecer para su uso debe ser información del usuario, tokens siempre y cuando se manden como header y no como cookie para enviar ataques CSRF, es un ataque que falsifica una petición a un servidor web haciéndose pasar por un usuario de confianza. Esto se puede hacer, por ejemplo, incluyendo parámetros maliciosos en una URL después de un enlace que pretende redirigir a otro sitio. 

En **IndexedDB**, dado el caso que el ClientStorage solo nos permite utilizar hasta 10MB de almacenamiento de data, IndexdDB es perfecta para almacenar grandes cantidades de data, como por ejemplo catálogos, u otros que necesitan además una forma de búsqueda rápida de la información, funciona sin conexión a internet, se debe utilizar para el manejo de estados como por ejemplo para un carrito de compras en una web. Este es un claro ejemplo del tipo de información a utilizar. 

## 5.5. Lineamiento Client-Site Storage e IndexedDB

Para un ataque Cross-site scripting, buscar de manera activa cuando se está guardando algo en la base de datos la etiqueta de **script** y en caso de encontrarla se debe proceder a eliminarlo junto con todo su contenido, está implementación se puede realizar utilizando triggers en la base de datos o modelando toda la aplicación para que se utilice un solo punto de escritura. 

# 6. JSON Web tokens (JWT): claves para usarlos de manera segura

**Definición**: JWT (JSON Web Token) es un estándar que define un mecanismo para poder propagar entre dos partes, y de forma segura, la identidad de un determinado usuario, además con una serie de privilegios. Estos privilegios están codificados en objetos de tipo JSON, que se incrustan dentro del payload o cuerpo de un mensaje que va firmado digitalmente. 

Descripción de tipos de tokens y casos de uso:En su forma serializada un JWT es bastante compacto y simple de transmitir en demandas HTTP y se utiliza para el trueque de datos. ID token: Emitido por un gestor de identidades, a demanda de una aplicación, tras haber autenticado a un cliente. Posibilita a la aplicación obtener datos del cliente de forma confiable sin tener que gestionar sus credenciales. Access token: Emitido por un servidor de autorización, a súplica de una aplicación, y posibilita a esta el ingreso a un recurso salvaguardado en nombre de un cliente. Este token se utiliza como procedimiento de autenticación y autorización de parte de la aplicación frente al servidor que alberga el recurso. JWT posibilita el trueque de datos de forma segura entre piezas de forma más eficiente que otros estándares, debido a su menor tamaño, lo cual lo hace ideal para los próximos casos de uso: Trueque de datos de sesión entre comprador y servidor: debido a su mecanismo de serialización en ocasiones son utilizados para transmitir información de sesión y estado entre el servidor y sus consumidores. 

Se acostumbran utilizar " tokens inseguros" (sin firma). Autenticación federada: Borra la necesidad de que las aplicaciones gestionen las credenciales de sus usuarios, encargando en un gestor de identidad de confianza el proceso de autenticación de los mismos. El gestor produce un token verificable por la aplicación que tiene los datos necesarios del cliente. Autorización de ingreso: El token tiene la información elemental para que un servicio de APIs logre evaluar si la operación requerida por el tenedor del token se puede permitir. Cada caso de uso tiene diferente destinatario (aplicación y servicio de API), sin embargo, en la situación de que se ejerza control simultáneo sobre ambas, un exclusivo token podría ser utilizado para los dos casos. 

# 7. Lineamiento para la generación de token

- **Emitir siempre tokens firmados**: Salvo bastante contadas excepciones (para uso en el lado comprador para llevar información de sesión y datos para rehacer interfaz de usuario) un token no debería emitirse sin firma. La firma es una custodia elemental que posibilita que los clientes del token logren fiar en él y afirmar que no fue manipulado. 
- **Usar algoritmos criptográficos fuertes**: Usar algoritmos criptográficos fuertes En el momento de escoger el algoritmo de firma se debe considerar que los algoritmos de clave simétrica son vulnerables a ataques de fuerza si la clave utilizada no es los suficientemente intenso, con lo cual se debe dar suficiente dificultad si se escogen algoritmos de clave simétrica. Sin embargo, los algoritmos de clave asimétrica simplifican la defensa de la clave, debido a que esta solamente es elemental en la parte servidora que crea el token. 
- **Poner fecha de expiración e identificador único**: Un token, una vez firmado, es válido para toda la vida si no existe una fecha de expiración. En la situación de los "Access tokens", si alguien captura uno va a poder tener ingreso a la operativa permitida para toda la vida. El destinar identificadores a los tokens posibilita su revocación, en caso de compromiso del token es bastante deseable tener la elección de poder revocarlo. 
- **Dar valor al emisor y destinatarios**: De cara a facilitar la administración a causa de los clientes de los tokens se necesita detectar el emisor y todos los probables destinatarios, tal van a poder detectar la clave de validación y verificar que está dirigido a ellos. 
- **No incluir datos sensibles sin cifrar**: Como mencionamos inicialmente los tokens no van cifrados por defecto, de esta forma que se debe tener cuidado con la información que se mete en ellos. Si fuera primordial integrar información sensible o secretos se debe utilizar tokens cifrados. 
- **No aceptar tokens sin firma**: La firma es el exclusivo medio de comprobar que los datos contenidos dentro son de confianza. La primera validación que debemos hacer, luego de revisar el formato, es que el token está firmado. Esta alternativa tiene que estar continuamente activada, si no un atacante podría capturar un token, quitar la firma, modificarlo a su hambre y reenviarlo. No admitir jamás un token con "none"’ en su cabecera. La mejor defensa es validar constantemente que el campo tenga un valor específico que definamos, cuanto más diminuto mejor. 
- **Validar claims de cabecera**: No fiar en la inocuidad de la información recibida en la cabecera o en los claims, más que nada si los vamos a utilizar para búsquedas en backends. Constantemente debemos sanitizarlos antecedente de usarlos para eludir ataques de inyección, ejemplificando el costo del campo kid (identificador de clave) podría ser utilizado para la averiguación en una base de datos (inyeccion SQL) y el costo de los campos jku (URL a la definición de una clave) y x5u (URL a la cadena de certificados de la clave) son URLs arbitrarias que tienen la posibilidad de ocasionar ataques SSRF y que deberíamos validar contra una whitelist de URLs. 
- **Validar siempre emisor y destinatarios**: Antes de admitir un token se debe revisar que está dirigido a nosotros mismos y que fue emitido por la entidad esperada, tal cual disminuiremos el peligro de que un atacante utilice un token emitido para otro objetivo, pero cuya firma podamos comprobar. 
- **Almacenar las claves de firma por emisor y algoritmo**: Una vez que se seleccione la clave para validar la firma, se debe considerar no solamente el editor sino además el algoritmo.

---

# SECCION: Lineamiento > Cloud-iam
**Ruta original:** `Lineamiento/Cloud-iam.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/cloud-iam/

El presente documento tiene como objetivo el uso de Cloud IAM para los accesos y permisos hacia los recursos entre usuarios, servicios y aplicaciones en la nube. 

# 1. Control de versión del documento

| Versión | Fecha | Descripción | Responsable |
| --- | --- | --- | --- |
| 1.0 | 19/09/2023 | Versión inicial | Bryan Julca |

# 2. Introducción

El presente documento tiene como objetivo el uso de Cloud IAM para los accesos y permisos hacia los recursos entre usuarios, servicios y aplicaciones en la nube. 

# 3. Identity Access Management (IAM)

Gestiona las identidades y accesos de las aplicaciones, delimitando de esta manera que acciones se pueden realizar sobre recursos en específico. 

## 3.1. Características

- Las politicas o reglas de acceso se asocian hacia los recursos y/o usuarios/grupos. 
- Definición de politicas personalizadas (custom-rules). 
- Acceso orientado a la programación mediante CLI propio de cada nube. 
- Politicas y/o roles predefinidos. 

## 3.2. Managed Identity (MI)

Característica propia de Azure Active Directory (AAD), el cual permite asignarle una identidad a uno o varios recursos para que las credenciales de acceso como token, secretos, etc. Sean autogestionadas por la plataforma de Azure. 

![Managed Identity](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/cloud-iam/managedIdentity.png) 

| Concepto | Service Principal | Managed Identity |
| --- | --- | --- |
| Consumo | Aplicaciones internas (desplegadas sobre el mismo tenant) y externas (desplegadas en diferentes nubes y/o on premise) | Aplicaciones internas (desplegadas sobre el mismo tenant) |
| Relación con AAD | Se relaciona directamente 1 a 1 con el recurso/servicio Azure a la aplicación | Se relaciona directamente 1 a muchos con el recurso/servicio Azure a la aplicación |
| Autenticación | Se accede mediante el uso de Client-Id y Client-Secret | Se accede mediante el uso de Client-Id (identificador público de la aplicación), roles y permisos de AAD |

## 3.2.1. Tipos

Existen dos tipos de identidades que brindan beneficios sobre su uso. 

![Managed Identity Type](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/cloud-iam/managedIdentityType.png) 

| Concepto | Sistema | Usuario |
| --- | --- | --- |
| Creación | Se crea como parte del servicio | Se crea como un recurso independiente y se vincula a los servicios |
| Ciclo de vida | Depende del recurso para existir | Se elimina de manera independiente |
| Asignación | Se asigna a una sola instancia del servicio | Se asigna a varias instancias de diferentes servicios |
| Casos de uso | Se le puede asignar a un servicio único como API Management o Virtual Machine | Se le puede asignar a múltiples servicios de tipo Function App para agrupar los accesos |

## 3.3 Beneficios

Las principales razones por las que se debe de adoptar estrategías de tipo IAM son: 

- Passwordless: Elimina el proceso de almacenamiento de credenciales dentro de las aplicaciones y servicios 
- Gratis: No incurre en ningún costo 
- Autenticación: El acceso o consumo entre servicios es delegada a la plataforma de Azure 

# 4. Proceso

La solicitud de atención de permisos entre recursos/servicios y usuarios esta segmentada entre dos equipos: 

## 4.1. Ingenieria

Serán responsables de designar los roles (IAM) al momento de generar el recursos en Azure: 

1. LT de la mesa solicita la creación de recursos en azure, para ello debe solicitar capacidad y proporcionar feature a Ingeniería. 
2. Ingeniería registra la HU, de acuerdo al alcance del pedido. 
3. Ingeniería comparte una plantilla al LT de la mesa
    - Especificar nombre del recurso.
    - Indicar el tipo de identidad que se utilizará.
    - Indicar permisos que requieren a nivel de los componentes mapeados en la tabla inferior 
4. Ingeniería les hará notificación de que los recursos han sido creado y asignados correctamente para su uso 

NOTA: En entornos no productivos la asignación de Cloud IAM lo puede realizar el equipo de Ingería 

## 4.2. Operaciones

Serán responsable de asignar roles exlusivamente en recursos existentes del entorno productivo:
1. Se debe de solicitar capacidad a Operaciones para habilitar IAM al recurso especificio, esto se realizará como PaP de infraestructura
2. El equipo de Operaciones asignará los roles sin que impacte la funcionalidad actual del servicio
3. El equipo de Operaciones notificará al LT el cambio realizado. 

NOTA: Una vez se tenga habilitada la configuración a nivel de la infraestructura, se procederá con el PaP de aplicación. 

# 5. Tabla de recursos por roles

En la siguiente tabla se tendrá en cuenta los recursos con los cuales se puede establecer la conexión de IAM exclusivas para funciones: 

| Servicio | Rol | Descripción |
| --- | --- | --- |
| Table Storage | Storage Table Data Reader | Permite el acceso de lectura a las tablas y entidades de Azure Storage |
| Table Storage | Storage Table Data Contributor | Permite el acceso de lectura, escritura y eliminación a las tablas y entidades de Azure Storage |
| Blob Storage | Blob Storage Data Reader | Permite el acceso de lectura a los blobs y containers de Azure Storage |
| Blob Storage | Blob Storage Data Contributor | Permite el acceso de lectura, escritura y eliminación de los blobs y containers dede Azure Storage |

El acceso hacia los recursos en primera instancia estará bajo el alcance entre Azure Function Apps, Table Storage y Blob Storage. 

# 6. Desarrollo

1. Se debe de añadir la librería Identity propia de Azure en el pom.xml: 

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

  com.azure
  azure-identity
  1.5.3

 ```
NOTA: La versión de la librería puede ser tomada como la más reciente según documentación.

2. A nivel de las configuraciones de la aplicación se debe de contemplar lo siguiente:

```java
protected static TokenCredential buildTokenCredential() {
  switch (credentialType) {
    // Configuración para acceder con credenciales gestionadas por la identididad de tipo usuario alojado en la plataforma 
    case "user-managed-identity":
      return new ManagedIdentityCredentialBuilder().clientId().build();
    // Configuración para acceder con credenciales gestionadas por la identididad de tipo sistema alojado en la plataforma 
    case "system-managed-identity":
      return new ManagedIdentityCredentialBuilder().build();
    // Configuración para acceder con credenciales gestionadas por AZ CLI - default-azure-credentials
    default:
      return new AzureCliCredentialBuilder().build();
  }
}

```
|  |  |

1. A nivel de emplearlo con las conexiones de tipo Table o Blob se debe de mapear lo siguiente: 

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
public TableAsyncClient tableServiceClientBuilder() {
  // Se invoca metodo buildTokenCredential para gestionar las credenciales a acceder al servicio requerido  
  TokenCredential tokenCredential = buildTokenCredential();
  TableServiceAsyncClient tableServiceClient = new TableServiceClientBuilder()
          .endpoint(<URL_TABLE_STORAGE>)
          // Se asocia la credencial gestionada por el SDK Identity
          .credential(tokenCredential)
          .buildAsyncClient();
  log.info("Configuring Table Service Client");
  TableAsyncClient client = tableServiceClient.getTableClient(<TABLE_NAME>>);
  return client;
}

```
|  |  |

1. Toda cadena de conexión deben ser retiradas de la configuración del servicio y en su lugar emplear la URL de los Blob o Table Storage para su configuración respectiva, ello se obtiene de la siguiente manera: 

| Servicio de Storage | Url |
| --- | --- |
| Blob Storage | https://.blob.core.windows.net |
| Static website (Blob Storage) | https://.web.core.windows.net |
| Data Lake Storage Gen2 | https://.dfs.core.windows.net |
| Azure Files | https://.file.core.windows.net |
| Queue Storage | https://.queue.core.windows.net |
| Table Storage | https://.table.core.windows.net |

[Previous
              
              
                Software-composition-analysis](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/softcompanalysis/) [Next
              
              
                sign-images](https://backstage.genesiswebapps.net/docs/default/component/coe-security/guideline/sign-images/)