---
title: "Configuración para el despliegue del Pipeline"
module: "CoE Devops"
source_html: "96.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Configuración para el despliegue del Pipeline[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

Fecha: 07-11-2022 22:22

El siguiente documento tiene como propósito guiar al lector en la configuración del Pipeline de Backend en Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar el archivo devops.properties para ejecutar el pipeline.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 4.0 | 05/03/2024 | Agregadas opciones para volumenes persistentes y actualizacion de imagenes de pipelines para Hotfix en cert y redeploy en prod. | Daniel Márquez |
| 3.0 | 03/01/2023 | Versión inicial | Gerald Ortiz |
| 2.0 | 22/11/2022 | Versión inicial | Gerald Ortiz |
| 1.0 | 07/11/2022 | Versión inicial | Gerald Ortiz |
| ​ |  |  |  |
| ## **REQUISITOS:** |  |  |  |
| •   Registrar el service account del ocp por ambiente en jenkins (coordinar con operaciones). |  |  |  |

## **CONSIDERACIONES:**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

•   Se debe de utilizar la [versión 2.0 del workflow devops](https://ad-tdp.azurewebsites.net/lineamientos/devops/workflow-devops-2-0)
•   Se debe tener creada la carpeta cfg
•   Dentro de la carpeta cfg, se debe tener los archivos Dockerfile, devops.properties y sonar.properties
•   La versión dentro del archivo pom.xml debe tener la nomenclatura X.Y.Z 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/Captura78.PNG)

## **ARCHIVO DEVOPS.PROPERTIES**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

1. Ubicarse en la rama develop dentro del repositorio del ms
2. Crear el archivo devops.properties dentro de la carpeta “cfg”
3. Variable “codequality”sirve para indicar si el pipeline pasa por el stage de CodeQuality. En caso no necesitar que el pipeline pase por el stage de CodeQuality se puede establecer la variable en false.

```
```

```
```

| 1 | codequality=false |
| --- | --- |

4.  Variables para indicar los stages por donde se ejecuta el pipeline:

```
```

```
```

| 1 2 3 | dev.flow=build,publish,delivery cert.flow=build,publish,delivery prod.flow=build,publish,delivery |
| --- | --- |

**Ambiente Desarrollo**

1. Variables de sonarqube 

```
```

```
```

| 1 2 | dev.stages.scan.type=sonar dev.stages.scan.command=sonar-scanner -X -Dproject.settings=cfg/sonar.properties -Dhttp.proxyHost=10.226.14.59 -Dhttp.proxyPort=8080 -Dhttp.nonProxyHosts=".gp.inet\|127.0.0.1\|10.4.82.0/25\|10.0.0.0/8\|172.30.0.0/16\|LNXSRPVMO0049.gp.inet" |
| --- | --- |

1. Variables de la etapa Build 

```
```

```
```

| 1 2 | dev.stages.build.type=maven_openshift         dev.stages.build.commandParams=clean install -DskipTests=true |
| --- | --- |

1. Variables de la etapa Publish 

```
```

```
```

| 1 | dev.stages.publish.type=maven_lib_artifactory |
| --- | --- |

1. Variables de la etapa Delivery. Tener en consideración que las variables de requestCpu, limitCpu, requestMemory y limitMemory si no se colocan tomará valores por defecto de CPU y memoria establecidos en el pipeline.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | # Esto le indicará al pipeline que el despliegue se realizará en openshift, el realizará el despliegue en el ambiente de desarrollo, ya que se está especificando para el stage dev.         dev.stages.delivery.type=openshift         # Esto le indicará al pipeline en que namespace realizará el despliegue.         dev.stages.delivery.project=genesis-dev         # Esto le indicará cuánto cpu será asignado al despliegue.         dev.stages.delivery.requestCpu=100         # Esto indicará que no debe superar el consumo de 0.5 cpu, para el despliegue.         dev.stages.delivery.limitCpu=500         # Esto indicará la memoria que será asignada al despliegue.         dev.stages.delivery.requestMemory=128         # Esto indicará que no debe superar el consumo de 512 mb, para el despliegue.         dev.stages.delivery.limitMemory=512         # Esto indicará el volumen dentro de Openshift que será asignado al despliegue.         dev.stages.delivery.volumeName=genesis-dev-pvc         # Esto indicará a que ruta será asignada el volumen persistente indicado en la linea anterior.         dev.stages.delivery.volumePath=/tdp |
| --- | --- |

**Ambiente Certificación**

1. Variables de sonarqube 

```
```

```
```

| 1 2 | cert.stages.scan.type=sonar         cert.stages.scan.command=sonar-scanner -Dproject.settings=cfg/sonar.properties |
| --- | --- |

1. Variables de la etapa Build 

```
```

```
```

| 1 2 | cert.stages.build.type=maven_openshift         cert.stages.build.commandParams=clean install -DskipTests=true |
| --- | --- |

1. Variables de la etapa Publish 

```
```

```
```

| 1 | cert.stages.publish.type=maven_lib_artifactory |
| --- | --- |

1. Variables de la etapa Delivery. Tener en consideración que las variables de requestCpu, limitCpu, requestMemory y limitMemory si no se colocan tomará valores por defecto de CPU y memoria establecidos en el pipeline.

```
```

```
```

| 1 2 3 4 5 6 7 8 | cert.stages.delivery.type=openshift         cert.stages.delivery.project=genesis-dev         cert.stages.delivery.requestCpu=100         cert.stages.delivery.limitCpu=500         cert.stages.delivery.requestMemory=128         cert.stages.delivery.limitMemory=512         cert.stages.delivery.volumeName=genesis-cert-pvc         cert.stages.delivery.volumePath=/tdp |
| --- | --- |

**Ambiente Producción**

1. Variables de la etapa Build 

```
```

```
```

| 1 2 | prod.stages.build.type=maven_openshift         prod.stages.build.commandParams=clean install -DskipTests=true |
| --- | --- |

1. Variables de la etapa Publish 

```
```

```
```

| 1 | prod.stages.publish.type=maven_promote |
| --- | --- |

1. Variables de la etapa Delivery. Tener en consideración que las variables de requestCpu, limitCpu, requestMemory y limitMemory si no se colocan tomará valores por defecto de CPU y memoria establecidos en el pipeline.

```
```

```
```

| 1 2 3 4 5 6 7 8 | prod.stages.delivery.type=openshift         prod.stages.delivery.project=genesis-dev         prod.stages.delivery.requestCpu=100         prod.stages.delivery.limitCpu=500         prod.stages.delivery.requestMemory=128         prod.stages.delivery.limitMemory=512         prod.stages.delivery.volumeName=genesis-prod-pvc         prod.stages.delivery.volumePath=/tdp |
| --- | --- |

**Ejemplo de archivo devops.properties**

```
        codequality=false
        dev.flow=build,publish,delivery
        cert.flow=build,publish,delivery
        prod.flow=build,publish,delivery

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 | # ####################### DEVELOPMENT ####################### #     # Scan     dev.stages.scan.type=sonar     dev.stages.scan.command=sonar-scanner -X -Dproject.settings=cfg/sonar.properties -Dhttp.proxyHost=10.226.14.59 -Dhttp.proxyPort=8080 -Dhttp.nonProxyHosts=".gp.inet\|127.0.0.1\|10.4.82.0/25\|10.0.0.0/8\|172.30.0.0/16\|LNXSRPVMO0049.gp.inet"      # Build     dev.stages.build.type=maven_openshift     dev.stages.build.commandParams=clean install -DskipTests=true      # Publish     dev.stages.publish.type=maven_lib_artifactory      # Delivery     dev.stages.delivery.type=openshift     dev.stages.delivery.project=genesis-dev     dev.stages.delivery.requestCpu=100     dev.stages.delivery.limitCpu=500     dev.stages.delivery.requestMemory=128     dev.stages.delivery.limitMemory=512     dev.stages.delivery.volumeName=genesis-dev-pvc     dev.stages.delivery.volumePath=/tdp      # ####################### CERTIFICATION ####################### #     # Scan     cert.stages.scan.type=sonar     cert.stages.scan.command=sonar-scanner -Dproject.settings=cfg/sonar.properties      # Build     cert.stages.build.type=maven_openshift     cert.stages.build.commandParams=clean install -DskipTests=true      # Publish     cert.stages.publish.type=maven_lib_artifactory      # Delivery     cert.stages.delivery.type=openshift     cert.stages.delivery.project=genesis-dev     cert.stages.delivery.requestCpu=100     cert.stages.delivery.limitCpu=500     cert.stages.delivery.requestMemory=128     cert.stages.delivery.limitMemory=512     cert.stages.delivery.volumeName=genesis-cert-pvc     cert.stages.delivery.volumePath=/tdp      # ####################### PRODUCTION ####################### #     # Build     prod.stages.build.type=maven_openshift     prod.stages.build.commandParams=clean install -DskipTests=true      # Publish (Promote)     prod.stages.publish.type=maven_promote      # Delivery     prod.stages.delivery.type=openshift     prod.stages.delivery.project=genesis-dev     prod.stages.delivery.requestCpu=100     prod.stages.delivery.limitCpu=500     prod.stages.delivery.requestMemory=128     prod.stages.delivery.limitMemory=512     prod.stages.delivery.volumeName=genesis-prod-pvc     prod.stages.delivery.volumePath=/tdp |
| --- | --- |

```

## **ARCHIVO DOCKERFILE**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

•   Crear el archivo “Dockerfile” dentro de la carpeta cfg

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | FROM openjdk:17-jdk-slim         LABEL maintainer="TDP"         ARG APP_FILE_NAME=app.jar         ARG APP_ENV         RUN echo "APP_ENV = ${APP_ENV}"         RUN echo "America/Lima"  /etc/timezone         COPY ${APP_FILE_NAME} /app.jar         ENV JAVA_OPTS=""         ENTRYPOINT [ "sh", "-c", "java $JAVA_OPTS -Djava.security.egd=file:/dev/./urandom -jar /app.jar --spring.cloud.config.uri=http://172.22.58.20:9090 --spring.cloud.config.profile=${APP_ENV}" ] |
| --- | --- |

## **ARCHIVO SONAR.PROPERTIES**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

•   Crear el archivo “sonar.properties” dentro de la carpeta cfg
•   Tener en consideración que la variable sonar.projectName corresponde al nombre del registro que se creará en SonarQube 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | maven.test.skip=true         # datos del proyecto         sonar.host.url=http://10.226.12.46:9000         # sonar         sonar.tests=src/test/java         sonar.sources=src/main/java         sonar.java.binaries=target         sonar.coverage.jacoco.reportPaths=target/jacoco.exec         sonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml         # codificacion         sonar.sourceEncoding=UTF-8         # librerias         sonar.java.libraries=/home/jenkins/.m2/repository/org/projectlombok/lombok/1.18.20/lombok-1.18.20.jar |
| --- | --- |

## **EJECUTAR PIPELINE EN EL AMBIENTE DESARROLLO**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

1. Si se desea ejecutar el pipeline desde una rama feature en específico se debe marcar la opción "FEATURE_BRANCH" o en caso no se seleccione esta opción, se ejecutará por defecto desde la rama develop

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/pipeline_deploy_dev_2.png)

## **EJECUTAR PIPELINE EN EL AMBIENTE CERTIFICACIÓN**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

1. El pipeline se ejecutará automáticamente al dar clic en el botón construir

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/pipeline_deploy_cert_2.png)

1. Como resultado generará un rama release con la nomenclatura release/<versión-rc.<#build. La versión se obtiene del archivo pom.xml y el build es un contador que aumentará en 1 por cada ejecución. Esta rama release generada es la que se promoverá a la rama master cuando se ejecute el pipeline en producción

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/Captura71.PNG)

## **EJECUTAR PIPELINE EN EL AMBIENTE PRODUCCIÓN**[](96_Configuraci%C3%B3n%20para%20el%20despliegue%20del%20Pipeline.md)

1. Cuando se ejecute el pipeline, pedirá una rama release (generada en el ambiente de certificación), la cual se integrará en la rama master.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/pipeline_deploy_prod_2.png)

1. Al finalizar se integrará la rama release colocada en el paso anterior con la rama master.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/Captura77.PNG)
