---
title: "Deployment MongoDB: Gestión de cambios en bases de datos MongoDB 4.2"
module: "CoE Devops"
source_html: "A22.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Deployment MongoDB: Gestión de cambios en bases de datos MongoDB 4.2[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

Este lineamiento esta enfocado en la configuración e implementación de pipelines para el despliegue de cambios en bases de datos MongoDB versión 4.2, utilizando archivos JavaScript ejecutados con `mongosh`.

## ¿Que es mongosh?[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

`mongosh` es el shell interactivo oficial para MongoDB, que permite ejecutar comandos y scripts JavaScript para administrar y modificar bases de datos MongoDB. Usar archivos `.js` en el pipeline permite versionar y automatizar los cambios en la base de datos.

## Pre Requisitos[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

- Acceso al repositorio de código (Bitbucket)
- Acceso a Jenkins o herramienta de CI/CD
- Tener instalado `mongosh` en el agente de despliegue
- Contar con credenciales y conexión a la base de datos MongoDB 4.2

## Estructura del Proyecto[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

Para garantizar una correcta integración del pipeline de MongoDB, el repositorio debe seguir una estructura similar a la siguiente:

- cfg/connection.properties
- cfg/devops.properties
- scripts/
    - [version]/
        - update/
            - [scripts de actualización].js
        - rollback/
            - [scripts de reversión].js
- README.md

**cfg/connection.properties**: Archivo con las propiedades de conexión a la base de datos (host, puerto, usuario, contraseña, base de datos).

**cfg/devops.properties**: Define las propiedades del pipeline, como la versión a desplegar y el tipo de operación (update/rollback).

**scripts/[version]/update/**: Contiene los scripts JavaScript para aplicar cambios en la base de datos. Los archivos deben estar ordenados y nombrados por prefijo numerico: `01_`, `02_`, etc.

**scripts/[version]/rollback/**: Contiene los scripts JavaScript para revertir los cambios aplicados en la base de datos.

## Contenido de un archivo .js[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

Cada archivo `.js` debe cumplir lo siguiente:

- Nombrarse y ordenarse por prefijo numérico: `01_`, `02_`, ...
- Incluir comentarios descriptivos al inicio sobre el proposito del script
- Usar comandos de `mongosh` para realizar operaciones (insert, update, delete, drop, etc.)
- Ejemplo de script de rollback:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | const dbName = db.getName(); print(`Rollback en la base de datos: ${dbName}`);  const collectionName = "clientes";  if (db.getCollectionNames().includes(collectionName)) {     const emailsAEliminar = [         "juan.perez@example.com",         "maria.lopez@example.com",         "carlos.sanchez@example.com"     ];     const result = db[collectionName].deleteMany({         email: { $in: emailsAEliminar }     });     print(`Se eliminaron ${result.deletedCount} documentos de la colección '${collectionName}'.`); } else {     print(`La colección '${collectionName}' no existe. No se eliminó nada.`); } |
| --- | --- |

## Pipeline de despliegue y rollback[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

Para la ejecución de los pipelines de actualización y rollback, se recomienda:

- Versionar los scripts en el repositorio siguiendo la estructura mencionada
- Configurar el pipeline para ejecutar los scripts con `mongosh`, pasando las credenciales y la base de datos como parametros
- Ejemplo de comando de ejecución:

```
```

```
```

| 1 | mongosh "mongodb://usuario:password@host:puerto/dbname" scripts/1.0/update/01_create-collection.js |
| --- | --- |

- Para rollback, ejecutar los scripts en la carpeta `rollback` de la versión correspondiente

## Nomenclatura de repositorios[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

Se recomienda que los repositorios sigan la nomenclatura:

- mongo-[team]-[bd]

Ejemplo: **mongo-genesis-clientes**

## Pipeline de despliegue[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

Para la ejecución de los pipelines de update de base de datos, es necesario que previamente se haya creado el pipeline mediante Gencli, colocando en un repositorio de Bitbucket las sentencias a ejecutar mediante este pipeline.

Los pipelines para actualización con Liquibase se encuentran en la siguiente ruta:

- [team] _ [entorno]/FastData/mongo-[team]-[bd]

Un ejemplo de la ruta del pipeline: **genesis_dev/FastData/mongo-genesis-scripts**

En entorno desarrollo el pipeline podra seleccionar una rama feature (ejemplo : feature/una_rama_ejemplo) en caso no se seleccione una rama feature pcto usara la rama develop

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/mongodb/parametros_dev.png)

En entorno certificacion se puede seleccionar una rama tipo hotfix (ejemplo : hotfix/una_rama_ejemplo) en caso no se seleccione una rama feature por defecto usara la rama develop

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_cert.png)

Para entorno productivo se debe previamente ubicar la rama creada desde certificación

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_prod_branch.png)

Una vez ubicada la rama creada para el release se debe de ingresar en la casilla de RELEASE_BRANCH del pipeline de producción.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_prod.png)

## Pipeline rollback[](A22_Deployment%20MongoDB%20Gesti%C3%B3n%20de%20cambios%20en%20bases%20de%20datos%20MongoDB%204.2.md)

En cada entorno existe una carpeta Rollback en donde se puede realizar el rollback tanto por carpeta como por archivo de las sentencias ejecutadas previamente por el pipeline de update.

Para la ejecución del pipeline se debe de ingresar a la siguiente ruta: [team] _ [entorno]/Rollback/RollbackMongo

Para la ejecución se debe de realizar lo siguiente:

- Hacer click en "Construir con parametros".
- Indicar el nombre del pipeline de actualización de liquibase.
- Indicar el tag que se utilizará para la reversión.

![Pipeline Rollback Parametros](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/mongodb/rollback_con_parametros.png)

![Rollback Mongo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/mongodb/rollback_stages_mongo.png)

---

Este lineamiento permite a los equipos realizar cambios seguros, trazables y reversibles en bases de datos MongoDB 4.2 usando pipelines automatizados y scripts JavaScript.
