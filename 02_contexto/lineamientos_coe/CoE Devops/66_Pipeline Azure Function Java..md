---
title: "Pipeline Azure Function Java."
module: "CoE Devops"
source_html: "66.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Azure Function Java.[](66_Pipeline%20Azure%20Function%20Java..md)

### # 1. Propósito[](66_Pipeline%20Azure%20Function%20Java..md)

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function con tecnología java.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function java

### 2. Requisitos[](66_Pipeline%20Azure%20Function%20Java..md)

- [Crear tu proyecto function con el TDPCLI](https://backstage.genesiswebapps.net/catalog/default/component/integration/docs/guideline/guideline-ant/guide-serverless-arq/)

- [Solicitar acceso a las Heramienta Devops: Jenkins y Bitbucket](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/onboarding-devops/access-request/)

- [Solicitar a Ingenieria la creación del recurso de Azure function Java ](66_Pipeline%20Azure%20Function%20Java..md)

- [Crear Job de tipo Azure function con gencli](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/onboarding-devops/create-pipelines-gencli/)

### 2. Alcance de funcionalidades[](66_Pipeline%20Azure%20Function%20Java..md)

- Despliegue de funciones en Azure
- Soporte Java 11

### 3. Credenciales en Jenkins[](66_Pipeline%20Azure%20Function%20Java..md)

Validar que cada equipo tenga las siguientes credenciales registradas en la bóveda de jenkins  ( esta credencial es el service principal de la mesa)
* azure-[team]-dev
* azure-[team]-cert
* azure-[team]-prod

**Nota: Si ya se cuenta con un cluster obviar este paso** 

### **4. Procedimiento de pipeline**[](66_Pipeline%20Azure%20Function%20Java..md)

1. Actualizar devops.properties
 Adicionalmente a las configuraciones base del archivo devops.properties, se deben de validar o agregar al archivo devops.properties las siguientes configuraciones

```
```

```
```

| 1 2 3 | # Publish dev.stages.publish.type=maven_azure_function dev.stages.publish.releaseRepo=<mesa-mvn-dev-local |
| --- | --- |

**Nota: Remplazar el valor <mesa con el nombre de su mesa que se muestra en jenkins**

```
```

```
```

| 1 2 | # Delivery dev.stages.delivery.type=azure_function |
| --- | --- |

1. Actualizar archivo pom.xml
 Validar o Actualizar el tag functionAppName que se encuentra en el pom con el nombre del Function App creado en Azure

Ejemplo: 

```
```

```
```

| 1 | <functionAppNameFN-genesis-javabase</functionAppName |
| --- | --- |

 Nota: Del nombre de su recurso en azure obviar el _dev, _cert y _prod

### **5. Ejecución del pipeline**[](66_Pipeline%20Azure%20Function%20Java..md)

Ingresar a su carpeta en jenkins luego a su carpeta Backend y seleccionar el pipeline creado con el gencli, para la ejecución del pipeline solo es necesario hacer click en la opción **Construir ahora**, y el pipeline se ejecutará automáticamente

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/pipeline_azf.png)
