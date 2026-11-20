---
title: "Crear Pipelines con el Job de Gencli"
module: "CoE Devops"
source_html: "08.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Crear Pipelines con el Job de Gencli[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

El propósito de este documento es guiar en la creación de pipelines.
Este documento está dirigido a los LT, arquitecto, developers  que necesiten crear un pipeline para contruir sus proyectos.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|2.0|27/07/2022|Se incluye las opciones de Java 11|Hans Farro|
|1.0|25/01/2022|Versión inicial|Alex Paredes|

### # 1. Propósito[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

El propósito de este documento es guiar en la creación de pipelines.
Este documento está dirigido a los LT, arquitecto, developers  que necesiten crear un pipeline para contruir sus proyectos.

### 2. Requisitos[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

- Para los nuevos team en jenkins, previamente se debe de solicitar al frente de DevOps del CoE de Tecnología la configuración y la asignación de permisos para este nuevo team
- Para los proyectos frontend AppServices o BlobStorage, antes de ejecutar el job de gencli se debe de coordinar con ingeniera lo siguiente:
     1. Aprovisionamiento del recurso en azure
     2. Registro de las credenciales
     3. Proporcionar el nombre de la credencial para el appservice o blobstorage registrada en jenkins al LT de la mesa

### 3. Formato de credenciales en Jenkins[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

Los nombres de la credencial por ambiente tiene el siguiente formato:

**App Service**
 * azure-webapps-[team]-[deploy_key]-dev
 * azure-webapps-[team]-[deploy_key]-cert
 * azure-webapps-[team]-[deploy_key]-prod

**Blob Storage**
 * azure-blob-[team]-[deploy_key]-dev
 * azure-blob-[team]-[deploy_key]-cert
 * azure-blob-[team]-[deploy_key]-prod

**Nota:** Una vez entregado los nombres de la credencial, utilizar solo el valor del deploy_key como valor del campo KEY del pipeline de gencli

### 4. Pasos para la creación de pipeline[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

1. Desde la consola de Jenkins ubicamos e ingresamos en carpeta de *Tools* dentro del directorio de desarrollo correspondiente a team.
2. Selecciona el job con nombre: "pipeline_gencli"
3. Ejecutar el job desde el menú "Build with Parameters"

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/onboarding-devops/create-pipelines-gencli/tools-dir.png)

Seguido obtendremos el siguiente formulario que se describe a continuación.

### 5. Formulario del Job de Gencli[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/onboarding-devops/create-pipelines-gencli/form2.png)

1. **TIPO:** tipo de proyecto de Backend, Frontend, Function
2. **TECNOLOGIA:** la tecnologia que utilizará el pipeline para distintos tipos de proyecto.
    * **Backend**
        * **Microservice Java 8:** microservicios desarrollados con Maven y Java 8.
        * **Library Java 8:** librerias de backend con Java 8.
        * **Microservice Java 11:** microservicios desarrollados con Maven y Java 11.
        * **Library Java 11:** librerias de backend con Java 11.
    * **Frontend**
        * **Library:** librerias de frontend desarrolladas con Node.JS 10.x.
        * **Library LTS:** librerias de frontend desarrolladas con Node.JS 14.x
        * **Blob CDN:** aplicaciones desarrolladas con Node.JS 10.x, para ser desplegadas en blobstorage.
        * **Blob CDN LTS:** aplicaciones desarrolladas con Node.JS 14.x, para ser desplegadas en blobstorage.
    * **Function**
        * **Java:** funcion azure desarrolladas con Java.
        * **NetCore:** funcion azure desarrolladas con NET Core.
    * **Frontend Testing**
        * **Selenium:** realizar testing a las aplicaciones desarrolladas utilizando selenium.
3. **REPOSITORIO:** url del repositorio de codigo del proyecto.
4. **NOMBRE:** nombre del proyecto que será asignado como nombre del pipeline
5. **KEY:** identificador de la credencial de appservice o blobstorage

### 5. Notas Finales[](08_Crear%20Pipelines%20con%20el%20Job%20de%20Gencli.md)

- Las carpetas por ambientes se crearan automáticamente con la primera ejecución correcta del job de gencli
- En la salida de ejecución del Job se muestra información del repositorio y nombre del pipeline creado
