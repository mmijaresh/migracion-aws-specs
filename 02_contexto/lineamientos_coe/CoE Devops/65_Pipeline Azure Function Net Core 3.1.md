---
title: "Pipeline Azure Function Net Core 3.1"
module: "CoE Devops"
source_html: "65.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Azure Function Net Core 3.1[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

Fecha: 23-11-2021 11:27

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function en Net Core 3.1.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function Net Core.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 23/11/2021 | Versión inicial | Christian Rojas |
| ​ |  |  |  |

### # 1. Propósito[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function con tecnología Net Core.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function Net Core

### 2. Requisitos[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

- [Crear tu proyecto function con el TDPCLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/lineamientos-para-arquitectura-serverless)

- [Solicitar acceso a las Heramienta Devops: Jenkins y Bitbucket](https://ad-tdp.azurewebsites.net/lineamientos/devops/solicitud-de-accesos2)

- [Solicitar a Ingenieria la creación del recurso de Azure function Net Core ](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

- [Crear Job de tipo Azure function con gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/creacion-de-job-con-gencli)

### 2. Alcance de funcionalidades[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

- Despliegue de funciones en Azure
- Soporte Net Core 3.1 en adelante

### 3. Credenciales en Jenkins[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

Validar que cada equipo tenga las siguientes credenciales registradas en la bóveda de jenkins  ( esta credencial es el service principal de la mesa)
* azure-[team]-dev
* azure-[team]-cert
* azure-[team]-prod

**Nota: Si ya se cuenta con un cluster obviar este paso** 

### **4. Procedimiento de pipeline**[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

1. Actualizar devops.properties
Adicionalmente a las configuraciones base del archivo devops.properties, se deben de validar o agregar al archivo devops.properties las siguientes configuraciones

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | # ########################### CI/CD ########################### language=csharp pckmgr=nuget  el nuevo properties tendra  los campos de lenguaje ("language=csharp") y el paquete("pckmgr=nuget")  # Publish dev.stages.publish.type=nuget_azure_function dev.stages.publish.releaseRepo=<mesa-nuget-dev-local |
| --- | --- |

**Nota: Remplazar el valor <mesa con el nombre de su mesa que se muestra en jenkins**

```
```

```
```

| 1 2 | # Delivery dev.stages.delivery.type=azure_function |
| --- | --- |

1. Actualizar archivo csproj
 Validar o Actualizar el tag functionAppName que se encuentra en el pom con el nombre del Function App creado en Azure

Ejemplo: 

```
```

```
```

| 1 | <functionAppNameFN-genesis-dotnetbase</functionAppName |
| --- | --- |

 Nota: Del nombre de su recurso en azure obviar el _dev, _cert y _prod

### **5. Ejecución del pipeline**[](65_Pipeline%20Azure%20Function%20Net%20Core%203.1.md)

Ingresar a su carpeta en jenkins luego a su carpeta Backend y seleccionar el pipeline creado con el gencli, para la ejecución del pipeline solo es necesario hacer click en la opción **Construir ahora**, y el pipeline se ejecutará automáticamente

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/pipeline_azf.png)
