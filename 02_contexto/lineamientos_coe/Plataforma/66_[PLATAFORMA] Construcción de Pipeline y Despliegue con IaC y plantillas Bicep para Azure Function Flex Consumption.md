---
title: "[PLATAFORMA] Construcción de Pipeline y Despliegue con IaC y plantillas Bicep para Azure Function Flex Consumption"
module: "Plataforma"
source_html: "66.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] Construcción de Pipeline y Despliegue con IaC y plantillas Bicep para Azure Function Flex Consumption**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

**TEC-4969**

## **1. Azure Functions Flex Consumption | Diagrama**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen1.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen2.png)

## **2. Pipeline**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

### **2.1 Infraestructura**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

**2.1.1 Infraestructura - Variables**

Repositorio: [https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Bicep/job/iac-genesis-lab-azfunc/](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Bicep/job/iac-genesis-lab-azfunc/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen3.png)

**2.1.2 Infraestructura - Stages**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen4.png)

| **Stages** | **Descripción** |
| --- | --- |
| **Select** | Se verifica que la herramienta Bicep esté disponible y lista para ser utilizada en etapas posteriores del pipeline. |
| **Zip Function App** | Se crea un archivo comprimido (ZIP) del código fuente de la Azure Function. |
| **Deploy Infrastructure** | Se despliega la infraestructura de Azure utilizando plantillas Bicep. |
| **Check and Assign Role** | Se verifica y asigna el rol adecuado a la función creada para acceder al almacenamiento. |
| **Upload Function Zip to Blob Storage** | Se carga el archivo ZIP de la función a un contenedor en Azure Blob Storage. |
| **Configure Function App to Run From Package** | Se configura la Azure Function para ejecutarse directamente desde el archivo ZIP cargado en Blob Storage. |
| **Restart Function App** | Se reinicia la Azure Function para aplicar los cambios. |

### **2.2 Pipeline afn-genesis-javabase**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

**2.2.1 Variables**

Repositorio: [https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Backend/job/afn-genesis-javabase/](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Backend/job/afn-genesis-javabase/)  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen5.png)

**2.2.2  Stages**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen6.png)

*Nota:* Solo se realizan cambios/implementaciones en el Stage Delivery 

**2.2.3  Configuración**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen7.png)

**2.2.4  Archivos Modificados**

**AzureFuncDelivery.Groovy**

- **Subida del archivo ZIP:** Necesario para proporcionar el código fuente de la Function App.

- **Configuración de la Function App:** Para que la función se ejecute directamente desde el archivo ZIP (lo cual mejora la fiabilidad y evita problemas de sincronización de archivos). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen8.png)

### **3. Función: afn-genesis-javabase**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

### **3.1 Archivos modificados**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

Repositorio: [https://bitbucket.org/telefonica-peru/afn-genesis-javabase/src/main/](https://bitbucket.org/telefonica-peru/afn-genesis-javabase/src/main/)

Branch: feature/TEC-4969 

**devops.properties**

Se comenta la sección de certificación y producción.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen9.png)

**pom.xml**
- fn-cgon1-test-app1
- plan-fn-cgon1-dev
- plan-fn-cgon1-dev

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen10.png)

## **4. Recursos - Plantillas  Bicep**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

Repositorio: [https://bitbucket.org/telefonica-peru/iac-genesis-dev/](https://bitbucket.org/telefonica-peru/iac-genesis-dev/) 

Branch: feature/TEC-4968 

**Modulo Host**
- flexFunPlan.bicep
    - Se manejan las propiedades del SKU - tier:  'FlexConsumption', name: 'FC1’. Se selecciona Flex Consumption porque ofrece autoescalado según demanda, minimizando costos en escenarios de uso esporádico.
    - kind: 'linux’ - La infraestructura se orienta a Linux para optimizar el rendimiento y compatibilidad.

**Modulo appInsight**
- applicationinsights.bicep
    - Se define como Application_Type: 'web' porque está orientado al monitoreo de aplicaciones web.
    - logAnalyticsWorkspaceId: Relaciona Application Insights con el Log Analytics Workspace para integrar los registros y datos.

**Modulo logAnalyticsWorkspace**
- loganalytics.bicep
    - Se permite buscar información usando features.searchVersion = 1.
    - retentionInDays: 30: Define una política de retención de datos, que es el mínimo recomendado para monitoreo.
    - sku: 'PerGB2018': Este SKU es óptimo para manejar el costo según el volumen de datos que se envía al workspace.

**Modulo resourceGroup**
- resourceGroup.bicep
    - resourceGroupName se exporta para utilizarse en otras plantillas.
    - Se ejecuta primero en el jenkinsfile debido a que se usara de scope en los demás recursos.

**Modulo vnet**
- main.bicep
    - Contiene el despliegue de las plantillas vnet, subnet y nsg.
    - Toma los parámetros de vnetCIDR, subnetCIDRs, los cuales hacen referencia a el rango de direcciones IP definidas para la red virtual y subredes.

**Modulo storage**
- storage-account.bicep
    - supportsHttpsTrafficOnly: true, Obligatorio para seguridad.
    - publicNetworkAccess = 'Enabled’, el cual permite el acceso desde la red pública. Acceso
    - sku: { name: 'Standard_LRS' }: Proporciona almacenamiento Standard, redundancia local (LRS), adecuado para uso general y menor costo.
    - containers: Define contenedores donde se almacenarán archivos de despliegue.

**Main principal**
- main.bicep – Function apps
    - Se despliegan todos los recursos y plantillas antes mencionados.
    - Se agrega la creación del recurso Azure Function App (flexFuncApp.bicep). En esta parte, se configuran los parámetros functionAppRuntime y functionAppRuntimeVersion que definen el runtime para la función (e.g., Java 17). Esto se debe definir acorde al lenguaje utilizado por la aplicación.
    - Se configura el maximumInstanceCount e instanceMemoryMB, los cuales hacen referencia a la configuración de escalado y tamaño de instancia. Se configura 100 instancias con 2048 MB de memoria, optimizando para cargas variables.
    - vnetId: Vinculación a la VNet para seguridad.
    - kind: 'functionapp,linux’: Especifica que se trata de una Function App en un sistema operativo Linux, optimizando el rendimiento y reduciendo costos en comparación con Windows.
    - serverFarmId: flexFunPlan.outputs.flexFuncPlanId: Asocia la Function App al Hosting Plan Flex Consumption, lo cual permite que la función escale automáticamente según la demanda.
    - publicNetworkAccess: 'Enabled' :Permite el acceso a la Function App desde la red pública
    - AzureWebJobsStorage: Define la cadena de conexión a la cuenta de almacenamiento. Se utiliza una combinación de protocolo HTTPS y las credenciales de acceso de la cuenta.
    - AzureWebJobsStorage__credential: SystemAssignedIdentity: Configura el uso de la identidad administrada por el sistema para autenticar el acceso a la cuenta de almacenamiento
    - APPLICATIONINSIGHTS_CONNECTION_STRING: Configura la conexión con Application Insights para la recopilación de métricas y logs que ayudan a monitorear y diagnosticar problemas en la función.
    - type: 'blobContainer': El tipo de almacenamiento desde donde se desplegará el código.
    - value: '${storage.outputs.storagePrimaryEndpointsBlob}${deploymentStorageContainerName}': La ubicación del contenedor que contiene el archivo ZIP de la aplicación.
    - authentication: { type: 'SystemAssignedIdentity' }: Utiliza la identidad administrada del sistema para acceder al contenedor, mejorando la seguridad.

## **5. Pruebas – Archivo Jenkinsfile**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

Debido a la falta de documentación clara, no se logra desplegar la función afn-genesis-javabase, en el app function fn-cgon1-test-app1. Por ello se realizaron pruebas en el pipeline iac-genesis-lab-azfunc modificándose el archivo jenkinsfile y añadiéndose dos funciones (una función HelloWorld en C# y otra HttpTriggerCSharp1 con archivos csx y json). 

- Zip Function App
    - Empaqueta la aplicación en un archivo ZIP. Este archivo se utilizará para desplegar la Azure Function en el plan de Flex Consumption.
    - Es requerido para el WEBSITE_RUN_FROM_PACKAGE y facilita el despliegue de una aplicación completa sin descomprimir los archivos en el servidor de la Function App.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen11.png)

- Check and Assign Role
    - Se asignan los permisos necesarios para el acceso a Storage Blob Data Owner. Esto permite que la Function App tenga acceso a los archivos de blob que se necesitan para su despliegue.
    - Se recurre a un archivo sh, a modo de prueba, para verificar si existen los roles a crear.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen12.png)

- Archivo sh: check_role_assignment.sh
    - Se verifican si los roles existen. De no existir, se ejecuta la creación de roles para poder acceder y realizar pruebas en el Blob Storage.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen13.png)

- Upload Function Zip to Blob Storage (Subir ZIP a Blob Storage)
    - Se sube el archivo ZIP que contiene la función a un contenedor de **Blob Storage**. Este archivo se usará para desplegar la aplicación mediante el **WEBSITE_RUN_FROM_PACKAGE**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen14.png)

- Configure Function App to Run from Package
    - Se configura la Function App para que se ejecute desde el archivo ZIP que está en Blob Storage.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen15.png)

- Restart Function App
    - Se reinicia la Function App para aplicar los cambios realizados en la configuración. Esto es necesario después de cambiar la configuración de ejecución para asegurar que se levanta la versión actualizada.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen16.png)

## **6. Archivo de parámetros**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

**parameters.json**

- El Archivo de parametros permite manejar los valores para las variables definidas en todas las plantillas bicep, permitiendo la reutilizacion y flexibilidad de las plantillas, sin modificar el codigo.

- Se basa en el esquema JSON de ARM (deploymentParameters.json) y define valores necesarios para desplegar diferentes recursos.

- Lo mas resaltante del archivo parameters del Proyecto principal, es la parte de la configuracion de los functionApps, el cual a futuro permitiria crear mas de un function que puede ser recorrido con un for en la plantilla main. Debido a una restriccion en el plan Flex Consumption, por el momento solo se realizan las pruebas con una sola function app.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen17.png)

## **7. Recursos creados**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen18.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen19.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/deploy-pipeline-azure-functions/Imagen20.png)

## **8. Enlaces de interés**[](66_%5BPLATAFORMA%5D%20Construcci%C3%B3n%20de%20Pipeline%20y%20Despliegue%20con%20IaC%20y%20plantillas%20Bicep%20para%20Azure%20Function%20Flex%20Consumption.md)

- Azure Function Deployment Methods: [https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/azure-function-app-v2?view=azure-pipelines#run-from-package](https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/azure-function-app-v2?view=azure-pipelines#run-from-package)

- WEBSITE_RUN_FROM_PACKAGE setting: [https://learn.microsoft.com/en-us/azure/azure-functions/run-functions-from-deployment-package](https://learn.microsoft.com/en-us/azure/azure-functions/run-functions-from-deployment-package)

- Issues deploying Azure Functions: [https://github.com/Azure/Azure-Functions/issues/2558](https://github.com/Azure/Azure-Functions/issues/2558)

- Issues Azure Functions: [https://github.com/Azure/Azure-Functions/issues](https://github.com/Azure/Azure-Functions/issues)

- General Information: [https://learn.microsoft.com/en-us/azure/azure-functions/flex-consumption-plan](https://learn.microsoft.com/en-us/azure/azure-functions/flex-consumption-plan)

- Samples: [https://github.com/Azure-Samples/azure-functions-flex-consumption-samples/tree/main/IaC/bicep/core](https://github.com/Azure-Samples/azure-functions-flex-consumption-samples/tree/main/IaC/bicep/core)
