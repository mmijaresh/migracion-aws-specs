---
title: "Artifactory"
module: "CoE Devops"
source_html: "A38.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Artifactory[](A38_Artifactory.md)

El propósito de este documento es mostrar la configuración de JFrog Artifactory, la herramienta de almacenamiento, gestión y distribución de binarios y artefactos.

Este documento está dirigido al equipo de Arquitectura Digital.

## Arquitectura de Artifactory[](A38_Artifactory.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-architecture.png)

Artifactory tiene los siguientes componentes:

- Servidor Artifactory: gestiona las solicitudes REST/API, la gestión de artefactos, la replicación y todas las funciones principales. Requiere una base de datos y un almacén de archivos para funcionar. La versión que usamos es la 7.47.14 rev 74714900.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-vm.png)

- Base de datos: almacena todos los metadatos: información de usuario, permisos, configuraciones del repositorio, rutas/nombres de artefactos y configuración de la plataforma. En nuestro caso usamos PostgreSQL.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-db.png)

- Almacenamiento de objetos: almacena los archivos binarios (artefactos), organizados por sumas de comprobación (p. ej., SHA-1). En nuestro caso usamos Azure Blob.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-sc.png)

## Ubicación de los archivos de Artifactory[](A38_Artifactory.md)

- Se usa docker compose para el funcionamiento del servicio

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 | artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ ls -lart total 80 -rwxr-xr-x 1 artifacsuser artifacsuser  3264 Dec 18  2022 config.sh -rwxr-xr-x 1 artifacsuser artifacsuser   901 Dec 18  2022 README.md drwxr-xr-x 4 artifacsuser artifacsuser  4096 Dec 18  2022 third-party drwxr-xr-x 2 artifacsuser artifacsuser  4096 Jul  2 19:01 templates -rw-r--r-- 1 root         root          2813 Jul  2 19:06 systemDiagnostics.log drwxr-xr-x 3 artifacsuser artifacsuser  4096 Jul  2 19:06 bin -rwxr-xr-x 1 artifacsuser artifacsuser   762 Jul  2 19:21 .env -rw-r----- 1 root         root         38475 Jul  2 19:21 config.log -rw-r--r-- 1 root         root           925 Jul  3 17:22 docker-compose.yaml drwxr-xr-x 5 artifacsuser artifacsuser  4096 Jul  3 17:22 . drwxrwxr-x 5 artifacsuser artifacsuser  4096 Aug 29 12:05 .. artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ cat .env ## This file contains environment variables used by the docker-compose yaml files  ## IMPORTANT: During installation, this file may be updated based on user choices or existing configuration  ## Docker registry to fetch images from DOCKER_REGISTRY=releases-docker.jfrog.io  ## Version of artifactory to install ARTIFACTORY_VERSION=7.47.14  ## The Installation directory for Artifactory. IF not entered, the script will prompt you for this input. Default [$HOME/.jfrog/artifactory] ROOT_DATA_DIR=/data/jfrog/artifactory  ## Router external port mapping. This property may be overridden from the system.yaml (router.entrypoints.externalPort) JF_ROUTER_ENTRYPOINTS_EXTERNALPORT=8082  ## Nginx logrotation configuration NGINX_LOG_ROTATE_COUNT= NGINX_LOG_ROTATE_SIZE= artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ cat docker-compose.yaml version: '3' services:   artifactory:     image: ${DOCKER_REGISTRY}/jfrog/artifactory-pro:${ARTIFACTORY_VERSION}     container_name: artifactory     environment:       - JF_ROUTER_ENTRYPOINTS_EXTERNALPORT=${JF_ROUTER_ENTRYPOINTS_EXTERNALPORT}       - ARTIFACTORY_EXTRA_JAVA_OPTIONS=-Dartifactory.webapp.useRemoteAddressHeader=false -Dartifactory.tomcat.remoteIpHeader=x-forwarded-for -Dartifactory.tomcat.protocolHeader=x-forwarded-proto     ports:       - ${JF_ROUTER_ENTRYPOINTS_EXTERNALPORT}:${JF_ROUTER_ENTRYPOINTS_EXTERNALPORT} # for router communication       - 8081:8081 # for artifactory communication     volumes:       - ${ROOT_DATA_DIR}/var:/var/opt/jfrog/artifactory       - /etc/localtime:/etc/localtime:ro     restart: always     logging:       driver: json-file       options:         max-size: "50m"         max-file: "10"     ulimits:       nproc: 65535       nofile:         soft: 32000         hard: 40000 |
| --- | --- |

* Arranque/parada de la aplicación

```
```

```
```

| 1 2 3 | artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ docker compose up -d # Arranque  artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ docker compose stop # Parada |
| --- | --- |

- Los archivos de la aplicación están sobre volúmenes persistentes

```
```

```
```

| 1 2 3 4 5 6 7 8 | artifacsuser@LNXVMARTFC00:/data/jfrog/artifactory$ pwd /data/jfrog/artifactory artifacsuser@LNXVMARTFC00:/data/jfrog/artifactory$ ls -lart total 16 drwxr-xr-x 3 1030 1030 4096 Jul  2 19:21 .. drwxr-xr-x 3 1030 1030 4096 Jul  2 19:21 app drwxr-xr-x 4 1030 1030 4096 Jul  2 19:21 . drwxr-xr-x 8 1030 1030 4096 Aug 17 12:42 var |
| --- | --- |

- En el archivo binarystore.xml se configura el Blob donde se almacenarán los artefactos.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ sudo cat /data/jfrog/artifactory/var/etc/artifactory/binarystore.xml <?xml version="1.0" encoding="UTF-8" standalone="yes"?> <config version="3">     <chain template="azure-blob-storage-direct"/>     <provider type="cache-fs" id="cache-fs">         <maxCacheSize>5e+10</maxCacheSize>         <cacheProviderDir>cache</cacheProviderDir>     </provider>     <provider type="azure-blob-storage" id="azure-blob-storage">         <endpoint>https://scadartifactoryprod.blob.core.windows.net/</endpoint>         <multipartElementSize>100000000</multipartElementSize>         <accountName>5d2323.aesgcm128.B66Kjv3GdHG0xjYPGKH5FmYWfOtrz5QPZbebhYNkTaKdMGhIwO0nYK-jiVFiBLY</accountName>         <testConnection>true</testConnection>         <containerName>binarystore</containerName>         <accountKey>5d2323.aesgcm128.DegD21lAW2hmN955VgOOZGNvgpdgtnd8mhyrS_7xd5b98WzSq8aHO26cRPJ-grbFucv6Xpf5ifUH9SHa20mLRNc9OTrCJgawCHLoJ_d84XuHk0QpQsw1ciB6ZXAPMvTxtIxr2aNlayZaExZoOgbHzr9syxE</accountKey>         <multiPartLimit>256000000</multiPartLimit>     </provider> </config> |
| --- | --- |
