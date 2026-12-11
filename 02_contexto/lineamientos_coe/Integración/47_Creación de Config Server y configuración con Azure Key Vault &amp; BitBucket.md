---
title: "Creación de Config Server y configuración con Azure Key Vault &amp; BitBucket"
module: "Integración"
source_html: "47.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Creación de Config Server y configuración con Azure Key Vault & BitBucket[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para la externalización de configuraciones y creación del Spring Cloud Config con el ITP CLI (antes TDP CLI), la configuración del repositorio de archivos en BitBucket y el manejo de valores sensibles en secretos en Azure Key Vault (o AWS Secrets Manager) y Git. Aplica a la línea **Genesis 4.0.0** (Spring Boot 4.1.1, Spring Cloud 2025.1.4, Java 25).

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 9/06/2021 | Versión inicial | Bryan Julca |
| 1.1 | 23/06/2021 | Se agregó creación de repositorios para archivos de configuraciones GitHub y se retira la creación de PAT | Bryan Julca |
| 1.2 | 02/07/2021 | Todo el lineamiento para la externalización de propiedades se unifica en este documento. | Arnoldo Gásperi |
| 1.3 | 20/01/2022 | Se actualiza flujo de atención de actualización de archivos de propiedades por entorno | Bryan Julca |
| 2.0 | 13/11/2026 | Se actualiza a Genesis 4.0.0 (Java 25) y al ITP CLI. Se documenta la maqueta del Config Server agnóstica de nube (Azure Key Vault o AWS Secrets Manager) | Equipo Genesis |

# 2. Propósito[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para la externalización de configuraciones y creación del Spring Cloud Config con el ITP CLI, la configuración del repositorio de archivos en BitBucket y el manejo de valores sensibles en secretos en Azure Key Vault (o AWS Secrets Manager) y Git.

# 3. Pre-requisitos[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Validar que esté configurado el cluster de Azure Kubernetes Services (AKS) y Azure Key Vault como se indica en el siguiente link:
- [KEYVAULT - Prerequisitos, Deployment y Configuración (incluyendo AKS)](https://ad-tdp.azurewebsites.net/lineamientos/plataforma/keyvault). 

# 4. Componentes de la solución[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Los componentes de la arquitectura:

**Config Server:** Componente de software desarrollado en Sprint Cloud, encargado de centralizar, delegar y aprovisionar en un solo servicio las configuraciones de todas las aplicaciones en todos los entornos.

**Git:** Sistema de control de versiones que permite gestionar y seguir el historial del código fuente de las aplicaciones, en este caso se utiliza **BitBucket**.

**Azure Key Vault:** Servicio SAAS que ofrece almacenamiento y acceso seguro a certificados, cadenas de conexión y otros secretos. En AWS cumple el mismo rol **AWS Secrets Manager**; el Config Server Genesis 4.0.0 trae los dos adaptadores y usa uno u otro según la configuración (ver [6.4](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/configserver-azkv-bb/componentDiagram.PNG)

# 5. Centralización de las configuraciones[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

El manejo centralizado de los datos de configuración es esencial para evitar colocar datos en duro en los fuentes, es decir, los valores para ajustar el comportamiento o parámetros según el ambiente quedan en repositorios externos a sus archivos de propiedades. Para lograrlo la herramienta a utilizar será Spring Cloud Config con BitBucket y Azure Key Vault.

## 5.1 Spring Cloud Config[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

El mecanismo principal para la centralización de las configuración en Arquitectura Digital en TdP es implementar un microservicio de Spring Cloud Config cumpliendo los siguientes criterios. 

- Cada mesa o tribu implementará su propio Spring Cloud Config según los pasos que se establecen en este documento.
- Cada microservicio deberá tener un nombre de servicio diferente, único e irrepetible. Este nombre deberá estar en el `application.yml` en la propiedad `spring.application.name`. Con Genesis 4.0.0 (Spring Cloud 2025.1) ya no se usa el archivo bootstrap.
- En el `application.yml` no se debe encontrar ninguna configuración para la conexión al config server ya que esta configuración también estará externalizada.
- La conexión se define con la propiedad `spring.config.import`. `spring-cloud-starter-config` la exige: sin ella el microservicio no arranca (`No spring.config.import property has been defined`).
- Para externalizar la configuración del Config Server se debe crear la variable de entorno SPRING_APPLICATION_JSON. Esta variable debe crearla el desarrollador en su ambiente local. En el caso de los ambientes (desarrollo, certificación y producción) la creación de esta variable lo debe atender Plataforma y DevOps. Un ejemplo del contenido de esta variable para el contenido local es: 

```
```

```
```

| 1 | {"spring":{"cloud":{"config":{"profile":"local"}},"config":{"import":"optional:configserver:http://localhost:8888"}}} |
| --- | --- |

- Con el prefijo `optional:` el microservicio arranca aunque el Config Server no responda.

- Para los diferentes ambientes el valor de los perfiles válidos son los siguientes: 

  - Equipo del desarrollado: local 
  - Desarrollo: dev
  - Certificación: cert
  - Producción: prod

- En las pruebas en los ambientes locales el desarrollador deberá usar el perfil: local. 
- Las maquetas Genesis 4.0.0 (MVC y hexagonal) usan `application.yml`. Para levantarlas en local sin Config Server se pasa `--spring.config.import=optional:configserver:`. 

# 6. Implementación[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

La configuración a realizar en los componentes de la solución es la siguiente:

## 6.1. Gestión de los repositorios de configuración[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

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

## 6.2. Secretos para la conexión Spring Cloud Config con el Azure Key Vault[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/configserver-azkv-bb/kv-1.png)

## 6.3. Generación del Config Server[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Se utilizará el ITP CLI para la generación del servicio, por lo que se debe realizar lo siguiente:

1. Se debe de contar con el ITP CLI para la creación del config server. La instalación y la versión aprobada están en [ITP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md):

```
```

```
```

| 1 | npm install --global @itp/itp-cli |
| --- | --- |

- Antes de instalar, el `.npmrc` debe tener el scope `@itp` (ver [ITP CLI](15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md) y [Generación de Credenciales Artifactory](16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)).
- Si el equipo tiene instalado el paquete anterior, primero se desinstala con `npm uninstall --global @tdp/tdp-cli`.
- Para la ejecución del ITP CLI ejecutamos el siguiente comando: 

```
```

```
```

| 1 | itp |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/configserver-azkv-bb/tdpcli-1.png)

1. Ejecutar el siguiente comando para la creación del config server.

```
```

```
```

| 1 | itp configserver |
| --- | --- |

1. 

Seleccionar la organización de la mesa que corresponda. Es la única pregunta del comando.

2. 

El ITP CLI generará el proyecto listo para ser cargado en el repositorio de BitBucket y posterior ejecución del Job en Jenkins.

3. 

Para la ejecución del Job en Jenkins se debe configurar de la siguiente manera: 

| Parámetro | Descripción | Ejemplo |
| --- | --- | --- |
| ENV | Entorno donde se desplegará el microservicio | dev |
| TEAM | Mesa del proyecto | genesis |
| OBJDATA | Cadena de valores relacionados a los secretos de Azure Key Vault | AZURE-KEYVAULT-CLIENT-ID,AZURE-KEYVAULT-CLIENT-KEY,AZURE-KEYVAULT-TENANT-ID,AZURE-KEYVAULT-URI,GIT-URI,GIT-USERNAME,GIT-TOKEN |
| KEYVAULT | Habilita/deshabilita la comunicación con Azure Key Vault | true |
| USECFGSERVER | Habilita/deshabilita la comunicación con Config Server | false |
| CFGSERVERNAME | Nombre del Config Server | x |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/configserver-azkv-bb/jenkins.png)

- **NOTA**: Los valores del parámetro **OBJDATA** deben ser los mismos que el ejemplo mostrado cuando se ejecute el job del config server,  dado que están definidos como lineamientos.

1. Tras la ejecución del Job se debe validar que todo termine de manera satisfactoria y proceder a revisar el AKS de su mesa el despliegue del correcto.

## 6.4. Maqueta del Config Server (Genesis 4.0.0)[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

El proyecto generado parte de la maqueta `cli-genesis-config-server`: parent `parent-spring` **4.0.0** (Spring Boot 4.1.1, Spring Cloud 2025.1.4 con Config Server 5.0.x, Java 25) y artifact `com.tdp.ms:config-server`. El mismo JAR sirve para Azure y AWS.

**Qué trae**

1. El núcleo del Config Server (`genesis-spring-configserver`) y los dos adaptadores de secretos en el mismo JAR: `genesis-spring-configserver-azure-keyvault` y `genesis-spring-configserver-aws-secretsmanager`.
2. Git (BitBucket) como fuente de configuración. Azure Key Vault o AWS Secrets Manager solo resuelven las referencias explícitas `{secret}`.
3. La selección del proveedor de secretos en **runtime**, no en el build.

**Proveedor de secretos**

| Proveedor | `genesis.configserver.secrets.provider` |
| --- | --- |
| Azure Key Vault | `azure-key-vault` (valor por defecto en `application.yml`) |
| AWS Secrets Manager | `aws-secrets-manager` |

El `application.yml` de la maqueta fija `provider: azure-key-vault` y no lee la variable `CONFIG_SERVER_SECRETS_PROVIDER` que menciona el README de `cli-genesis-config-server`. Para usar AWS se cambia la propiedad `genesis.configserver.secrets.provider`, por ejemplo con la variable de entorno `GENESIS_CONFIGSERVER_SECRETS_PROVIDER` (binding relajado de Spring), o se edita el `application.yml`. Todas las properties están en [6.5](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md).

**Referencias de secretos** en los archivos del repositorio de configuración:

```
```

```
```

| 1 2 | datasource:   password: "{secret}customer/database#password" |
| --- | --- |

- Azure interpreta `customer/database` como nombre del secreto de Key Vault.
- AWS lo interpreta como nombre o ARN de Secrets Manager.
- `#password` extrae un campo de un secreto JSON.

Cada microservicio cifra o referencia sus propios valores. El Config Server no aplica el prefijo `{cipher}`.

**Build y arranque local** (puerto 8888):

```
```

```
```

| 1 2 3 4 | mvn clean install mvn spring-boot:run -Dspring-boot.run.arguments="--GIT_URI=<GIT_URI> --GIT_USERNAME=<GIT_USERNAME> --GIT_TOKEN=<GIT_TOKEN>" curl http://localhost:8888/{applicationName}/{profile} curl http://localhost:8888/actuator/health |
| --- | --- |

No se deben escribir tokens reales en comandos compartidos, tickets ni capturas.

**Despliegue** (`cfg/devops.properties`):

| Etapa | Valor activo | Alternativa comentada |
| --- | --- | --- |
| `package` | `maven_docker` (igual para Azure o AWS) | — |
| `delivery` | `azure_aks` | `aws_eks` |

Para AWS se comenta `azure_aks` y se descomenta `aws_eks` en dev, cert y prod. El cluster, el Helm chart, el Secrets Store CSI y las identidades o roles de la nube los resuelve DevOps en el pipeline; este repositorio entrega la imagen. El job de Jenkins debe compilar con **JDK 25** y la imagen de `cfg/Dockerfile` debe ejecutar un runtime **Java 25**, porque el JAR está compilado para esa versión.

## 6.5. Resolución de secretos en el Config Server[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

El Config Server detecta en los archivos del repositorio de configuración los valores marcados con `{secret}`, los resuelve contra el gestor de secretos y entrega al microservicio el valor **ya en claro**. Por eso las librerías cliente (por ejemplo [Token On-Premise](50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)) reciben `cipher.password`, `salt` y connection strings resueltos, sin hablar con Key Vault ni Secrets Manager.

```
```

```
```

| 1 2 3 | Repo de config ──{secret}ref──▶ Config Server ──resuelve──▶ Key Vault / Secrets Manager                                        │                                        └── entrega valor en claro ──▶ microservicio |
| --- | --- |

Estas properties configuran **al propio Config Server**. No pueden venir de un Config Server remoto (sería circular): van en el `application.yml` o en el entorno de `ms-<organización>-config-server`.

La selección del proveedor usa el mismo patrón que los starters de token: `enabled` + `provider` + `@ConditionalOnClass(<SDK>)`. `provider` es obligatorio cuando `enabled=true`.

| `provider` | Módulo / SDK | Adaptador activo |
| --- | --- | --- |
| `azure-key-vault` | `genesis-spring-configserver-azure-keyvault` (`SecretClient`) | `AzureKeyVaultSecretValueProvider` |
| `aws-secrets-manager` | `genesis-spring-configserver-aws-secretsmanager` (`SecretsManagerClient`) | `AwsSecretsManagerSecretValueProvider` |

Si `provider` apunta a un adaptador cuyo módulo no está en el classpath, el Config Server registra un `SecretValueProvider` de respaldo que **falla con un mensaje claro** (`No SecretValueProvider adapter is available for provider '...'`), en lugar de dejar un secreto sin resolver.

### Azure Key Vault[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | genesis:   configserver:     secrets:       enabled: true       provider: azure-key-vault       # marker: "{secret}"     # opcional (default)       # fail-fast: true        # opcional (default del módulo; la maqueta lo fija en false)       azure:         key-vault:           uri: https://mi-keyvault.vault.azure.net/           credential-type: client-credentials           # Alternativas de credential-type:           #   user-managed-identity   (requiere client-id)           #   azure-cli-credentials           #   client-credentials      (requiere client-id, client-key, tenant-id)           # cache-ttl: 5m |
| --- | --- |

La maqueta `cli-genesis-config-server` trae `credential-type: client-credentials` con `AZURE_KEYVAULT_CLIENT_ID`, `AZURE_KEYVAULT_CLIENT_KEY` y `AZURE_KEYVAULT_TENANT_ID`. Para producción en AKS se recomienda una identidad administrada (`system-managed-identity` o `user-managed-identity`) en lugar de un client secret.

### AWS Secrets Manager[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | genesis:   configserver:     secrets:       enabled: true       provider: aws-secrets-manager       aws:         secrets-manager:           region: us-east-1           # cache-ttl: 5m |
| --- | --- |

En AWS las credenciales las resuelve la cadena por defecto del SDK (rol de instancia, IRSA, variables de entorno). Por eso no hay `credential-type`.

### Checklist para el LT / operador[](47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

-  Añadí el módulo adaptador (`...-azure-keyvault` o `...-aws-secretsmanager`) al `pom` del Config Server. La maqueta ya trae ambos.
-  Configuré `genesis.configserver.secrets.enabled: true` y el `provider` correcto.
-  Azure: definí `uri` y `credential-type` (y credenciales si aplica). AWS: definí `region`.
-  Puse esta configuración en el **propio Config Server**, no en un Config Server remoto.
-  Marqué los secretos en el repositorio de configuración con `{secret}...` (o `{secret}...#campo`).
-  Verifiqué que los microservicios reciben los valores ya en claro.
