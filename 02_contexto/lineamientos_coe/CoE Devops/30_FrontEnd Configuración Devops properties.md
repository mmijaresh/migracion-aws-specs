---
title: "FrontEnd: Configuración Devops properties"
module: "CoE Devops"
source_html: "30.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# FrontEnd: Configuración Devops properties[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

El propósito de este documento es guiar en la configuración del archivo devops.properties para los proyectos FrontEnd
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que necesite hacer uso del pipeline de tipo FrontEnd

## 1. Configuración base[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

### 1.1 Propósito[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

El propósito de este documento es guiar en la configuración y ejecución de los pipelines FrontEnd.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo FrontEnd.

### 1.2. Stage Token[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

El stage Token permite definir una cadena para la autorización segura de una API de modo estandar y simple. Este token nos permitirá consumir el endpoint de autorización que esta publicado en Azure API Management. Este stage es utilizado solo para despliegues de Frontend.

```
```

```
```

| 1 2 | #Token dev.stages.token.type=tokeno |
| --- | --- |

### 1.3. Stage Prepare[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

Este stage es solamente utilizado para despligues de Frontend y permite realizar la descarga e instalación de los paquetes y los paquetes de los que estos dependen, basado en la definición encontrada en el archivo package.json (aplicaciones en Angular y React). Estos paquetes son descargados a un nuevo directorio denominado node_modules.

```
```

```
```

| 1 2 3 4 | # Prepare dev.stages.prepare.type=node dev.stages.prepare.command=npm i --audit=false --package-lock=false dev.stages.prepare.repository=genesis-npm-dev |
| --- | --- |

Ejemplo de configuración para una aplicación en Angular

## 2. Despliegue en Blob Storage[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

El archivo devops.properties debe de tener la siguiente configuración para desplegar en blobstorage

```
```

```
```

| 1 2 3 4 | # Delivery  {ambiente}.stages.delivery.type=azure_blob {ambiente}.stages.delivery.source=dist {ambiente}.stages.delivery.blobstorage=scgenesiswebdev |
| --- | --- |

Nota: Configuracion referencial

## 3. Configuración nuevo Front Door[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

### 3.1. Propósito[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

Con el objetivo de mejorar la entrega de recursos estáticos y garantizar una distribución eficiente a través de Azure Front Door, se han definido cambios específicos en los despliegues de Frontend. Estos cambios incluyen la actualización del archivo de configuración `devops.properties` para implementación de un comando para purgar la caché del CDN durante el proceso de despliegue de un Azure Front Door Profile Standard.

A continuación se describe detalladamente los pasos necesarios para realizar estos ajustes y asegurar que los recursos estáticos se sirvan correctamente a través de Azure Front Door.

---

### 3.2. Actualización del flag new frontdoor en el archivo `devops.properties`[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

Agrega las siguientes líneas al archivo `devops.properties`:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | ######################################### # Development ######################################### # Delivery dev.stages.delivery.frontdoor=true  ######################################### # Certification ######################################### # Delivery cert.stages.delivery.frontdoor=true  ######################################### # Production ######################################### # Delivery prod.stages.delivery.frontdoor=true |
| --- | --- |

### 3.3. Comando para purgar la caché[](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)

Durante el stage de Delivery en el pipeline de Jenkins del Frontend, es necesario purgar la caché de Azure Front Door para garantizar que los usuarios reciban la versión más reciente de los recursos estáticos. Esto es especialmente importante después de realizar actualizaciones en los artefactos del proyecto.

Al realizar la configuracion del [paso 1](30_FrontEnd%20Configuraci%C3%B3n%20Devops%20properties.md)
automaticamente veremos reflejado en los pasos que realiza Jenkins un nuevo comando el cual hará un purga del cache:

```
```

```
```

| 1 2 | # Ejemplo: az afd endpoint purge --resource-group RG-team-env --profile-name fd-team-env --endpoint-name scteamidentifierenv --content-paths /* |
| --- | --- |
