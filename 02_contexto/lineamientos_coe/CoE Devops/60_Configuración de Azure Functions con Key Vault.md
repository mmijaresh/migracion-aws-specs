---
title: "Configuración de Azure Functions con Key Vault"
module: "CoE Devops"
source_html: "60.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Configuración de Azure Functions con Key Vault[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

## 1. Propósito[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

El propósito de este documento es guiar en la configuración de las Azure Functions para que se pueda conectar con el servicio Azure Key Vault y configurar las propiedades de la funcion.

## 2. Requisitos[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

- Tener un pipeline de Azure Functions creado en Jenkins bajo los lineamiento de AD.

## 3. Flujo CI/CD[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

Se agrega un nuevo stage Config, el cual se encargará de configurar automaticamente la conexión con el Azure Key Vault de la mesa y adicionalmente se puede configurar valores tipo clave/valor para la funcion de Azure(Ver punto 4).

![Flujo CI/CD](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/conf-azfunc-keyvault/FlujoCICDdeazurefunctions.png)

## 4. Configuración del devops.properties[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

Para realizar las configuraciones de la aplicacion Function debemos agregar la palabra **config** en el flow de los ambientes dentro del archivo **devops.properties**, ubicado en el directorio **cfg**.

```
```

```
```

| 1 2 3 4 | # ########################## STAGES ######################### # dev.flow=build,unittest,scan,publish,config,delivery cert.flow=build,unittest,scan,publish,config,delivery prod.flow=publish,config,delivery,rollback |
| --- | --- |

Debemos registrar las configuracion clave/valor como una propiedad dentro del archivo **devops.properties**, ubicado en el directorio **cfg**. Podemos agregar N claves y valores reemplazando  por la clave o identificador y el  por el valor de la llave

**Importante** : el valor no debera contener espacios en blanco, dos puntos (:) o una barra oblicua (/) , ya que estos caracteres permiten realizar la división entre claves y valores.

```
```

```
```

| 1 2 3 4 5 6 7 8 | # Config dev.stages.config.type=azure_function dev.stages.config.property1=application.storage.connection.tables.batch.name/<valor> dev.stages.config.property2=application.storage.connection.tables.batch.partitionKey/<valor> dev.stages.config.property3=<clave>/<valor> dev.stages.config.propertyN=<clave>/<valor> ... ... |
| --- | --- |

Ejemplo de configuración de Azure Function Java

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 | # ########################## CI/CD ########################## # language=java pckmgr=maven  # ########################## STAGES ######################### # dev.flow=build,unittest,scan,publish,config,delivery cert.flow=build,unittest,scan,publish,config,delivery prod.flow=publish,config,delivery,rollback  # ####################### DEVELOPMENT ####################### # # Build dev.stages.build.type=maven_lib_artifactory dev.stages.build.releaseRepo=genesis-mvn-prd dev.stages.build.snapshotRepo=genesis-mvn-dev dev.stages.build.commandParams=clean package -DskipTests=true # UnitTest dev.stages.unittest.type=test dev.stages.unittest.releaseRepo=genesis-mvn-prd dev.stages.unittest.snapshotRepo=genesis-mvn-dev dev.stages.unittest.command=test # Scan dev.stages.scan.type=sonar dev.stages.scan.command=sonar-scanner -Dproject.settings=cfg/sonar.properties # Publish dev.stages.publish.type=maven_azure_function dev.stages.publish.releaseRepo=genesis-mvn-dev-local # Config dev.stages.config.type=azure_function dev.stages.config.property1=application.storage.connection.tables.batch.name/<valor> dev.stages.config.property2=application.storage.connection.tables.batch.partitionKey/<valor> dev.stages.config.property3=<clave>/<valor> # Delivery dev.stages.delivery.type=azure_function  # ####################### CERTIFICATION ######################## # Build cert.stages.build.type=maven_lib_artifactory cert.stages.build.releaseRepo=genesis-mvn-cert cert.stages.build.commandParams=clean package -DskipTests=true # UnitTest cert.stages.unittest.type=test cert.stages.unittest.releaseRepo=genesis-mvn-cert cert.stages.unittest.command=test # Scan cert.stages.scan.type=sonar cert.stages.scan.command=sonar-scanner -Dproject.settings=cfg/sonar.properties # Publish cert.stages.publish.type=maven_azure_function cert.stages.publish.releaseRepo=genesis-mvn-cer-local # Config cert.stages.config.type=azure_function cert.stages.config.property1=application.storage.connection.tables.batch.name/<valor> cert.stages.config.property2=application.storage.connection.tables.batch.partitionKey/<valor> cert.stages.config.property3=<clave>/<valor> # Delivery cert.stages.delivery.type=azure_function  # ####################### PRODUCTION ####################### # # Publish (Promote) prod.stages.publish.type=maven_promote prod.stages.publish.sourceRepo=genesis-mvn-cer-local prod.stages.publish.targetRepo=genesis-mvn-prd-local # Config prod.stages.config.type=azure_function prod.stages.config.property1=application.storage.connection.tables.batch.name/<valor> prod.stages.config.property2=application.storage.connection.tables.batch.partitionKey/<valor> prod.stages.config.property3=<clave>/<valor> # Delivery prod.stages.delivery.type=azure_function # Rollback prod.stages.rollback.type=rollbackazf prod.stages.rollback.releaseRepo=genesis-mvn-prd-local |
| --- | --- |

Ejemplo de configuración de Azure Function NetCore

```

###### ##################### CI/CD[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

language=csharp
pckmgr=nuget

###### ##################### STAGES[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.flow=build,unittest,scan,publish,config,delivery
cert.flow=build,unittest,scan,publish,config,delivery
prod.flow=publish,config,delivery,rollback

###### ################## DEVELOPMENT[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

# Build[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.stages.build.type=nuget_lib
dev.stages.build.releaseRepo=genesis-nuget-prod

# UnitTest[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.stages.unittest.type=dotnet

# Scan[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.stages.scan.type=sonardotnet

# Publish[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.stages.publish.type=nuget_azure_function
dev.stages.publish.releaseRepo=genesis-nuget-dev-local

# Config[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.stages.config.type=azure_function
dev.stages.config.property1=application.storage.connection.tables.batch.name/
dev.stages.config.property2=application.storage.connection.tables.batch.partitionKey/
dev.stages.config.property3=/

# Delivery[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

dev.stages.delivery.type=azure_function

###### ################# CERTIFICATION[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

# Build[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

cert.stages.build.type=nuget_lib
cert.stages.build.releaseRepo=genesis-nuget-cert

# UnitTest[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

cert.stages.unittest.type=dotnet

# Scan[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

cert.stages.scan.type=sonardotnet

# Publish[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

cert.stages.publish.type=nuget_azure_function
cert.stages.publish.releaseRepo=genesis-nuget-cert-local

# Config[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

cert.stages.config.type=azure_function
cert.stages.config.property1=application.storage.connection.tables.batch.name/
cert.stages.config.property2=application.storage.connection.tables.batch.partitionKey/
cert.stages.config.property3=/

# Delivery[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

cert.stages.delivery.type=azure_function

###### ################## PRODUCTION[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

# Publish (Promote)[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

prod.stages.publish.type=nuget_promote
prod.stages.publish.sourceRepo=genesis-nuget-cert-local
prod.stages.publish.targetRepo=genesis-nuget-prod-local

# Config[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

prod.stages.config.type=azure_function
prod.stages.config.property1=application.storage.connection.tables.batch.name/
prod.stages.config.property2=application.storage.connection.tables.batch.partitionKey/
prod.stages.config.property3=/

# Delivery[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

prod.stages.delivery.type=azure_function

# Rollback[](64_Configuraci%C3%B3n%20de%20Azure%20Functions%20con%20Key%20Vault.md)

prod.stages.rollback.type=rollbackazf
prod.stages.rollback.releaseRepo=genesis-nuget-prod-local
 ```
