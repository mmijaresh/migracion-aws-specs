---
title: "Creación de Config Server y configuración con Azure Key Vault &amp; BitBucket"
module: "CoE Devops"
source_html: "58.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Creación de Config Server y configuración con Azure Key Vault & BitBucket[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Fecha: 20-01-2022 17:00

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para la externalización de configuraciones y creación del Spring Cloud Config Con el TDP-CLI, la configuración del repositorio de archivos en BitBucket y el manejo de valores sensibles en secretos en Azure Key Vault y Git.

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 9/06/2021 | Versión inicial | Bryan Julca |
| 1.1 | 23/06/2021 | Se agregó creación de repositorios para archivos de configuraciones GitHub y se retira la creación de PAT | Bryan Julca |
| 1.2 | 02/07/2021 | Todo el lineamiento para la externalización de propiedades se unifica en este documento. | Arnoldo Gásperi |
| 1.3 | 20/01/2022 | Se actualiza flujo de atención de actualización de archivos de propiedades por entorno | Bryan Julca |

# 2. Propósito[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para la externalización de configuraciones y creación del Spring Cloud Config Con el TDP-CLI, la configuración del repositorio de archivos en BitBucket y el manejo de valores sensibles en secretos en Azure Key Vault y Git.

# 3. Pre-requisitos[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Validar que esté configurado el cluster de Azure Kubernetes Services (AKS) y Azure Key Vault como se indica en el siguiente link:
- [KEYVAULT - Prerequisitos, Deployment y Configuracion (incluyendo AKS)](https://ad-tdp.azurewebsites.net/lineamientos/plataforma/keyvault). 

# 4. Componentes de la solución[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Los componentes de la arquitectura:

**Config Server:** Componente de software desarrollado en Sprint Cloud, encargado de centralizar, delegar y aprovisionar en un solo servicio las configuraciones de todas las aplicaciones en todos los entornos.

**Git:** Sistema de control de versiones que permite gestionar y seguir el historial del código fuente de las aplicaciones, en este caso se utiliza **BitBucket**.

**Azure Key Vault:** Servicio SAAS que ofrece almacenamiento y acceso seguro a certificados, cadenas de conexión y otros secretos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/componentDiagram.PNG)

# 5. Centralización de las configuraciones[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

El manejo centralizado de los datos de configuración es esencial para evitar colocar datos en duro en los fuentes, es decir, los valores para ajustar el comportamiento o parámetros según el ambiente quedan en repositorios externos a sus archivos de propiedades. Para lograrlo la herramienta a utilizar será Spring Cloud Config con BitBucket y Azure Key Vault.

## 5.1 Spring Cloud Config[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

El mecanismo principal para la centralización de las configuración en Arquitectura Digital en TdP es implementar un microservicio de Spring Cloud Config cumpliendo los siguientes criterios. 

- Cada mesa o tribu implementará su propio Spring Cloud Config según los pasos que se establecen en este documento.
- Cada microservicio deberá tener un nombre de servicio diferente, único e irrepetible. Este nombre deberá estar en el archivo bootstrap en la propiedad spring.application.name. 
- En el archivo bootstrap no se debe encontrar ninguna configuración para la conexión al config server ya que esta configuración también estará externalizada.
- Para externalizar la configuración del Config Server se debe crear la variable de entorno SPRING_APPLICATION_JSON. Esta variable debe crearla el desarrollador en su ambiente local. En el caso de los ambientes (desarrollo, certificación y producción) la creación de esta variable lo debe atender Plataforma y DevOps. Un ejemplo del contenido de esta variable para el contenido local es: 

```
```

```
```

| 1 | {"spring":{"cloud":{"config":{"profile":"local"}},"config": {"import":"optional:configserver:http://localhost:8888"}}}} |
| --- | --- |

- Para los diferentes ambientes el valor de los perfiles válidos son los siguientes: 

  - Equipo del desarrollado: local 
  - Desarrollo: dev
  - Certificación: cert
  - Producción: prod

- En las pruebas en los ambientes locales el desarrollador deberá usar el perfil: local. 
- El archivo bootstrap puede ser bootstrap.yml o bootstrap.properties, según sea la opción elegida por los equipos para manejar la configuración de los microservicios. 

# 6. Implementación[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

La configuración a realizar en los componentes de la solución es la siguiente:

## 6.1. Gestión de los repositorios de configuración[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Se deben de crear repositorios para cargar los archivos de configuraciones por entornos:

1. El **líder técnico** debe de crear repositorios utilizando la siguiente nomenclatura **cfg-squad-env**

| Entorno | Repositorio | Rama Default |
| --- | --- | --- |
| Desarrollo | cfg-genesis-dev | main |
| Certificación | cfg-genesis-cert | main |
| Producción | cfg-genesis-prod | main |

**NOTA:** En el cuadró se usan de ejemplo el squad **genesis**, tener presente que la rama por defecto que debe crearse en estos repositorios debe ser **main**.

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

**NOTA:** Los archivos tendrán este nombre debido a que los repositorios ya cuentan con el identificador por entorno.

1. Los archivos se pueden actualizar utilizando el siguiente documento plantilla: [Plantilla base de actualización de archivo de propiedades](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/Procedimiento_ActualizarArchivoPropiedades_v1.0.docx)

## 6.2. Secretos para la conexión Spring Cloud Config con el Azure Key Vault[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/kv-1.PNG)

## 6.3. Generación del Config Server[](58_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)

Se utilizará el TdP-CLI para la generación del servicio, por lo que se debe realizar lo siguiente:

1. Se debe de contar con el TdP-CLI para la creación del config server:

- Para su primera instalación: 

```
```

```
```

| 1 | npm install -g @tdp/tdp-cli |
| --- | --- |

- Para su actualización: 

```
```

```
```

| 1 | npm install -g @tdp/tdp-cli --force |
| --- | --- |

- Para la ejecución del TdP-CLI ejecutamos el siguiente comando: 

```
```

```
```

| 1 | tdp |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/tdpcli-1.PNG)

**NOTA:** A partir de la versión **1.1.34** se podrá visualizar la opción de **configserver**.

1. Ejecutar el siguiente comando para la creación del config server.

```
```

```
```

| 1 | tdp configserver |
| --- | --- |

1. Seleccionar la organización GitHub de la mesa que corresponda y asignar el marco del trabajo respectivo.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/tdpcli-3.PNG)

1. 

El TdP-CLI generará el proyecto listo para ser cargado en el repositorio de GitHub y posterior ejecución del Job en Jenkins.

2. 

Para la ejecución del Job en Jenkins se debe configurar de la siguiente manera: 

| Parámetro | Descripción | Ejemplo |
| --- | --- | --- |
| ENV | Entorno donde se desplegará el microservicio | dev |
| TEAM | Mesa del proyecto | genesis |
| OBJDATA | Cadena de valores relacionados a los secretos de Azure Key Vault | AZURE-KEYVAULT-CLIENT-ID,AZURE-KEYVAULT-CLIENT-KEY,AZURE-KEYVAULT-TENANT-ID,AZURE-KEYVAULT-URI,GIT-URI,GIT-USERNAME,GIT-TOKEN |
| KEYVAULT | Habilita/deshabilita la comunicación con Azure Key Vault | true |
| USECFGSERVER | Habilita/deshabilita la comunicación con Config Server | false |
| CFGSERVERNAME | Nombre del Config Server | x |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/jenkins.PNG)

**NOTA**: Los valores del parametro **OBJDATA** deben ser los mismo que el ejemplo mostrado cuando se ejecute el job del config server,  dado que están definidos como lineamientos.

1. Tras la ejecución del Job se debe validar que todo termine de manera satisfactoria y proceder a revisar el AKS de su mesa el despliegue del correcto.
