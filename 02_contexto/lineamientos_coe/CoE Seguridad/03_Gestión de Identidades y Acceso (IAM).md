---
title: "Gestión de Identidades y Acceso (IAM)"
module: "CoE Seguridad"
source_html: "03.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# Gestión de Identidades y Acceso (IAM)

Es un conjunto de políticas y herramientas que aseguran que los usuarios y sistemas adecuados tengan acceso solo a los recursos necesarios. En un entorno cada vez más digital y basado en la nube, IAM permite a las organizaciones proteger sus datos críticos mediante un control de acceso eficaz.

## Componentes[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

- Autenticación y gestión de identidades:
Proceso que verifica la identidad del usuario para permitirle acceso, minimizando riesgos con opciones avanzadas como autenticación multifactor (MFA) y sistemas passwordless.

- Autorización de accesos:
Define qué puede hacer cada usuario según su perfil aplicando modelos como el Control de Acceso Basado en Roles (RBAC), estas políticas de acceso estan alineadas a las necesidades de la organización.

- Ciclo de vida de identidades:
Permite gestionar usuarios desde su incorporación hasta su salida, actualizando permisos y asegurando que solo acceden a lo necesario.

- Zero Trust y verificación constante:
Un enfoque de “confianza cero” verifica cada solicitud de acceso de manera independiente, evitando que un usuario autenticado inicialmente tenga acceso ilimitado.

## Características[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

- Las politicas o reglas de acceso se asocian hacia los recursos y/o usuarios/grupos.
- Definición de politicas personalizadas (custom-rules).
- Acceso orientado a la programación mediante CLI propio de cada nube.
- Politicas y/o roles predefinidos.

## Azure[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

### Managed Identity (MI)[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

Característica propia de Azure Active Directory (AAD), el cual permite asignarle una identidad a uno o varios recursos para que las credenciales de acceso como token, secretos, etc. Sean autogestionadas por la plataforma de Azure.

![managed-identity](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/managed-identity.png)

| Concepto | Service Principal | Managed Identity |
| --- | --- | --- |
| Consumo | Aplicaciones internas (desplegadas sobre el mismo tenant) y externas (desplegadas en diferentes nubes y/o on premise) | Aplicaciones internas (desplegadas sobre el mismo tenant) |
| Relación con AAD | Se relaciona directamente 1 a 1 con el recurso/servicio Azure a la aplicación | Se relaciona directamente 1 a muchos con el recurso/servicio Azure a la aplicación |
| Autenticación | Se accede mediante el uso de Client-Id y Client-Secret | Se accede mediante el uso de Client-Id (identificador público de la aplicación), roles y permisos de AAD |

#### Tipos[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

Existen dos tipos de identidades que brindan beneficios sobre su uso.

![managed-identity-types](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-security/assets/guideline/iam/managed-identity-types.png)

| Concepto | Sistema | Usuario |
| --- | --- | --- |
| Creación | Se crea como parte del servicio | Se crea como un recurso independiente y se vincula a los servicios |
| Ciclo de vida | Depende del recurso para existir | Se elimina de manera independiente |
| Asignación | Se asigna a una sola instancia del servicio | Se asigna a varias instancias de diferentes servicios |
| Casos de uso | Se le puede asignar a un servicio único como API Management o Virtual Machine | Se le puede asignar a múltiples servicios de tipo Function App para agrupar los accesos |

#### Beneficios[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

Las principales razones por las que se debe de adoptar estrategías de tipo IAM son:

- Passwordless: Elimina el proceso de almacenamiento de credenciales dentro de las aplicaciones y servicios
- Gratis: No incurre en ningún costo
- Autenticación: El acceso o consumo entre servicios es delegada a la plataforma de Azure

### Proceso[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

#### Equipos[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

La solicitud de atención de permisos entre recursos/servicios y usuarios esta segmentada entre dos equipos:

##### Ingeniería[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

Serán responsables de designar los roles (IAM) al momento de generar el recursos en Azure:

1. LT de la mesa solicita la creación de recursos en azure, para ello debe solicitar capacidad y proporcionar feature a Ingeniería.
2. Ingeniería registra la HU, de acuerdo al alcance del pedido.
3. Ingeniería comparte una plantilla al LT de la mesa
    - Especificar nombre del recurso.
    - Indicar el tipo de identidad que se utilizará.
    - Indicar permisos que requieren a nivel de los componentes mapeados en la tabla inferior
4. Ingeniería les hará notificación de que los recursos han sido creado y asignados correctamente para su uso

NOTA: En entornos no productivos la asignación de Cloud IAM lo puede realizar el equipo de Ingería

##### Operaciones[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

Serán responsable de asignar roles exlusivamente en recursos existentes del entorno productivo:
1. Se debe de solicitar capacidad a Operaciones para habilitar IAM al recurso especificio, esto se realizará como PaP de infraestructura
2. El equipo de Operaciones asignará los roles sin que impacte la funcionalidad actual del servicio
3. El equipo de Operaciones notificará al LT el cambio realizado.

NOTA: Una vez se tenga habilitada la configuración a nivel de la infraestructura, se procederá con el PaP de aplicación.

#### Tabla de recursos por roles[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

En la siguiente tabla se tendrá en cuenta los recursos con los cuales se puede establecer la conexión de IAM exclusivas para funciones:

| Servicio | Rol | Descripción |
| --- | --- | --- |
| Table Storage | Storage Table Data Reader | Permite el acceso de lectura a las tablas y entidades de Azure Storage |
| Table Storage | Storage Table Data Contributor | Permite el acceso de lectura, escritura y eliminación a las tablas y entidades de Azure Storage |
| Blob Storage | Blob Storage Data Reader | Permite el acceso de lectura a los blobs y containers de Azure Storage |
| Blob Storage | Blob Storage Data Contributor | Permite el acceso de lectura, escritura y eliminación de los blobs y containers dede Azure Storage |

El acceso hacia los recursos en primera instancia estará bajo el alcance entre Azure Function Apps, Table Storage y Blob Storage.

### Desarrollo[](03_Gesti%C3%B3n%20de%20Identidades%20y%20Acceso%20%28IAM%29.md)

1. Se debe de añadir la librería Identity propia de Azure en el pom.xml:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | <dependency>   <groupId>com.azure</groupId>   <artifactId>azure-identity</artifactId>   <version>1.5.3</version> </dependency>  ``` NOTA: La versión de la librería puede ser tomada como la más reciente según documentación.  2. A nivel de las configuraciones de la aplicación se debe de contemplar lo siguiente:  ```java protected static TokenCredential buildTokenCredential() {   switch (credentialType) {     // Configuración para acceder con credenciales gestionadas por la identididad de tipo usuario alojado en la plataforma      case "user-managed-identity":       return new ManagedIdentityCredentialBuilder().clientId(<MI_PUBLIC_CLIENT_ID>).build();     // Configuración para acceder con credenciales gestionadas por la identididad de tipo sistema alojado en la plataforma      case "system-managed-identity":       return new ManagedIdentityCredentialBuilder().build();     // Configuración para acceder con credenciales gestionadas por AZ CLI - default-azure-credentials     default:       return new AzureCliCredentialBuilder().build();   } } |
| --- | --- |

1. A nivel de emplearlo con las conexiones de tipo Table o Blob se debe de mapear lo siguiente:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | public TableAsyncClient tableServiceClientBuilder() {   // Se invoca metodo buildTokenCredential para gestionar las credenciales a acceder al servicio requerido     TokenCredential tokenCredential = buildTokenCredential();   TableServiceAsyncClient tableServiceClient = new TableServiceClientBuilder()           .endpoint(<URL_TABLE_STORAGE>)           // Se asocia la credencial gestionada por el SDK Identity           .credential(tokenCredential)           .buildAsyncClient();   log.info("Configuring Table Service Client");   TableAsyncClient client = tableServiceClient.getTableClient(<TABLE_NAME>>);   return client; } |
| --- | --- |

1. Toda cadena de conexión deben ser retiradas de la configuración del servicio y en su lugar emplear la URL de los Blob o Table Storage para su configuración respectiva, ello se obtiene de la siguiente manera:

| Servicio de Storage | Url |
| --- | --- |
| Blob Storage | https://<STORAGE_ACCOUNT_NAME>.blob.core.windows.net |
| Static website (Blob Storage) | https://<STORAGE_ACCOUNT_NAME>.web.core.windows.net |
| Data Lake Storage Gen2 | https://<STORAGE_ACCOUNT_NAME>.dfs.core.windows.net |
| Azure Files | https://<STORAGE_ACCOUNT_NAME>.file.core.windows.net |
| Queue Storage | https://<STORAGE_ACCOUNT_NAME>.queue.core.windows.net |
| Table Storage | https://<STORAGE_ACCOUNT_NAME>.table.core.windows.net |
