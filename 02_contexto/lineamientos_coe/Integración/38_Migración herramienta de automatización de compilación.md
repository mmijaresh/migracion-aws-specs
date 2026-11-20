---
title: "Migración herramienta de automatización de compilación"
module: "Integración"
source_html: "38.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Migración herramienta de automatización de compilación[](38_Migraci%C3%B3n%20herramienta%20de%20automatizaci%C3%B3n%20de%20compilaci%C3%B3n.md)

En el presente documento se indicarán los pasos a realizar cuando se utilicen las herramientas de automatización de compilación en versiones iguales o superiores de Gradle 7.X y Maven 3.8.X. Este lineamiento es crucial para lograr descargar las depedendencias necesarias para trabajar con el Framework Genesis.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](38_Migraci%C3%B3n%20herramienta%20de%20automatizaci%C3%B3n%20de%20compilaci%C3%B3n.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 12/07/2021 | Versión inicial | Bryan Julca |
| 1.1 | 22/02/2023 | Nueva configuración y conexión a Artifactory | Bryan Julca |

## 2. Propósito[](38_Migraci%C3%B3n%20herramienta%20de%20automatizaci%C3%B3n%20de%20compilaci%C3%B3n.md)

En el presente documento se indicarán los pasos a realizar cuando se utilicen las herramientas de automatización de compilación en versiones iguales o superiores de Gradle 7.X y Maven 3.8.X. Este lineamiento es crucial para lograr descargar las depedendencias necesarias para trabajar con el Framework Genesis.

## 3. Configuración[](38_Migraci%C3%B3n%20herramienta%20de%20automatizaci%C3%B3n%20de%20compilaci%C3%B3n.md)

a- Gradle

Para los microservicios que tengan versión superior a 0.1.37 no es necesario realizar alguna modificación debido a que el TdP CLI ya controla la nueva URL de artifactory.

b- Maven

1. 

Ingresar al archivo **settings.xml** que se ubica en la siguiente ruta **$HOME/.m2/settings.xml**.

2. 

Reemplazar y/o adecuar la configuración que cuentan con la siguiente estructura:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 | <?xml version="1.0" encoding="UTF-8"?> <settings xsi:schemaLocation="http://maven.apache.org/SETTINGS/1.1.0 http://maven.apache.org/xsd/settings-1.1.0.xsd" xmlns="http://maven.apache.org/SETTINGS/1.1.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">     <servers>         <server>             <username>{artifactory-username}</username>             <password>{artifactory-password}</password>             <id>central</id>         </server>         <server>             <username>{artifactory-username}</username>             <password>{artifactory-password}</password>             <id>snapshots</id>         </server>     </servers>     <profiles>         <profile>             <repositories>                 <repository>                     <snapshots>                         <enabled>false</enabled>                     </snapshots>                     <id>central</id>                     <name>{artifactory-prod-repository}</name>                     <url>{artifactory-repository-prod-url}</url>                 </repository>                 <repository>                     <snapshots/>                     <id>snapshots</id>                     <name>{artifactory-dev-repository}</name>                     <url>{artifactory-repository-dev-url}</url>                 </repository>             </repositories>             <id>artifactory</id>         </profile>     </profiles>     <activeProfiles>         <activeProfile>artifactory</activeProfile>     </activeProfiles> </settings> |
| --- | --- |

Detalle de cada propiedad:
* artifactory-username: Usuario para acceder al servidor de Artifactory.
* password-username: Contraseña para acceder al servidor de Artifactory.
* artifactory-prod-repository: Nombre del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: mvn-genesis-prod
* artifactory-repository-prod-url: URL del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: [https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-prod](https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-prod)
* artifactory-dev-repository: Nombre del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: mvn-genesis-dev
* artifactory-repository-dev-url: URL del repositorio productivo de la mesa donde alojan los compilados. Por ejemplo: [https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-dev](https://devopstdp.eastus2.cloudapp.azure.com/artifactory/genesis-mvn-dev)

1. Validar que se pueda realizar la descarga de las dependencias en el entorno local.
