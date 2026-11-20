---
title: "[PLATAFORMA] - [COE] Desarrollo pipeline despliegue microservicio en Container App"
module: "Plataforma"
source_html: "56.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] - [COE] Desarrollo pipeline despliegue microservicio en Container App**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**TEC-4668**

## **1. Azure Container Apps**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**¿Qué es?**

Azure Container App es un servicio serverless proporcionado por Microsoft Azure que permite ejecutar contenedores en la nube sin necesidad de gestionar servidores de manera directa. Container Apps es ideal para escenarios en los que se necesita escalar dinámicamente aplicaciones en contenedores, lo que lo hace adecuado para microservicios, aplicaciones basadas en eventos, y cargas de trabajo que deben adaptarse a la demanda.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen1.png)

### **1.1 Azure Container Apps | Características**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

- **Escalado Automático:** Utiliza **KEDA (Kubernetes Event-Driven Autoscaling)** para ajustar automáticamente el número de instancias de contenedores en función de métricas como la demanda de tráfico, mensajes en cola, uso de CPU, etc. Puede escalar de cero a cualquier número de instancias cuando haya tráfico y reducirse a cero cuando no haya actividad, lo cual optimiza el costo.

- **Orquestación y Soporte para Microservicios:** Soporta patrones de microservicios y la construcción de arquitecturas distribuidas, permitiendo dividir aplicaciones monolíticas en componentes manejables e independientes.

- **Compatibilidad con Dapr:** Container Apps incluye integración con **Dapr (Distributed Application Runtime)**, lo cual facilita la creación de aplicaciones distribuidas añadiendo capacidades de comunicación entre servicios, gestión de estado, manejo de pub/sub, entre otros.

- **Compatibilidad con Ingress:** Container Apps proporciona la opción de configurar **ingress** (entrada) para exponer aplicaciones de contenedores a internet o dentro de la red de Azure, ya sea para servicios HTTP o TCP.

- **VNet e Integración Segura:** Se pueden integrar a redes virtuales (VNet) para conectarse de manera segura con otros recursos en Azure, como bases de datos o servicios internos. Utiliza **Managed Identity** para asegurar el acceso y la integración con otros servicios de Azure de forma segura sin necesidad de administrar credenciales.

### **1.2 Azure Container Apps| ¿Cuánto cuesta?**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**Precios**

Azure Container Apps proporciona una infraestructura completamente administrada para ejecutar aplicaciones en contenedores, con un enfoque serverless que se adapta automáticamente a las necesidades de tráfico. Permite que los desarrolladores se centren en el código sin preocuparse por la infraestructura subyacente.

El modelo de facturación de Azure Container Apps incluye varios componentes. **Container Apps cobra por el uso de CPU y memoria, así como por la transferencia de datos en función del uso.** Los medidores de facturación recopilan información sobre los recursos consumidos por cada contenedor. La factura mensual de Azure agrega la información de facturación durante el mes y aplica los precios para determinar la cantidad a pagar.

[https://learn.microsoft.com/es-es/azure/frontdoor/billing](https://learn.microsoft.com/es-es/azure/frontdoor/billing)

#### **Componentes del Precio**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

- **Uso de CPU:** Precio basado en segundos de vCPU. Ejemplo: $0.00024 por segundo por vCPU.
- **Uso de Memoria:** Precio basado en segundos por GiB de memoria. Ejemplo: $0.00003 por segundo por GiB.
- **Escalado Automático:** Se cobra solo por los recursos que se utilicen, permitiendo el escalado a cero cuando no hay solicitudes.
- **Transferencia de Datos:** Cobro adicional por la salida de datos a otras ubicaciones fuera de la región. 

### **1.3 Azure Container Apps | Evaluación de costos**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**NOTA:**

Los costos de Azure Container Apps dependen del uso de CPU, memoria, y las solicitudes de red entrantes/salientes. A continuación, se presenta una evaluación aproximada basada en el tipo de recursos utilizados.

| **Medidor de Azure Container Apps** | **Dimensiones de precios** |
| --- | --- |
| **Precio base** | No hay un precio base fijo; el costo se calcula en función de los recursos asignados (CPU y memoria) durante el tiempo de ejecución. |
| **CPU** | $0.00024 por segundo por vCPU. Ejemplo: 0.25 vCPU durante 8 horas diarias ≈ $1.73/mes. |
| **Memoria** | $0.00003 por segundo por GiB. Ejemplo: 0.5 GiB durante 8 horas diarias ≈ $1.30/mes. |
| **Escalado Automático** | El escalado a cero reduce costos cuando no hay tráfico. |
| **Salida de Datos** | Los costos de salida de datos se aplican para transferencia hacia ubicaciones fuera de la región. |

### **Arquitectura**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

En esta arquitectura de referencia, se implementan dos containers apps.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen2.png)

## **2. Activos de Plataforma AD**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**¿Qué es un Activo Digital de Plataforma?**

Un activo digital de plataforma es un recurso o componente que reside en la nube y que se utiliza para construir, desplegar y gestionar aplicaciones y servicios digitales. Estos activos pueden incluir:

- **Servicios en la Nube:** Como bases de datos, almacenamiento, y servicios de cómputo.
- **Herramientas de Automatización:** Scripts y configuraciones que facilitan la gestión y el despliegue de recursos.
- **APIs y Microservicios:** Componentes reutilizables que permiten la integración y comunicación entre diferentes sistemas.
- **Infraestructura como Código (IaC):** Plantillas y scripts que definen y gestionan la infraestructura de manera programática.

El objetivo de estos activos es proporcionar una base sólida y escalable para el desarrollo y operación de soluciones tecnológicas, aprovechando las ventajas de la computación en la nube, como la flexibilidad, la escalabilidad y la eficiencia en costos.

### **2.1 Herramientas utilizadas**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**Azure Bicep**

- Bicep es un lenguaje declarativo diseñado específicamente para simplificar la implementación de infraestructuras en Azure. A diferencia de ARM Templates, Bicep proporciona una sintaxis más limpia y simplificada. 

- En este contexto, se utilizó Bicep para definir y gestionar todos los recursos necesarios: Redes Virtuales, Container Apps, Managed Identities, y más.

**Jenkins y los archivos Groovy**

- Jenkins se utilizó para automatizar el pipeline de CI/CD. En el script de Groovy, se definió la lógica de despliegue y se automatizó el proceso de autenticación y despliegue en Azure. 

- Groovy, en este caso, interactúa directamente con Azure CLI y con el archivo de configuración de Bicep.

**Azure CLI**

- Azure CLI es una herramienta que permite interactuar con los servicios de Azure mediante comandos.

- Se utilizó principalmente para realizar la autenticación de Azure y ejecutar las implementaciones desde el script Groovy.

**Dockerfile**

- El Dockerfile personalizado se creó para el Jenkins Agent, donde se instalaron todas las herramientas necesarias como Azure CLI, Bicep y otras utilidades para el despliegue. 

- Docker permitió tener un entorno consistente y fácil de reproducir.

### **2.2 Activos creados/gestionados con Bicep**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

| **Activo** | **Descripción** |
| --- | --- |
| **Resource Group** | Grupo de recursos que sirve como contenedor lógico para todos los recursos creados. Todos los módulos de Bicep se despliegan dentro de este grupo. |
| **Managed Identity** | Identidad gestionada del tipo UserAssigned creada para ser utilizada por los Container Apps, permitiendo autenticarse en otros servicios de Azure sin necesidad de gestionar credenciales explícitas. |
| **Log Analytics Workspace** | Workspace utilizado para recolectar logs y métricas del entorno de Azure, incluyendo los Container Apps. |
| **Virtual Network (VNet) y Subnets** | Red virtual utilizada para alojar subnets específicas que contienen los recursos, tales como el entorno de Container Apps. Estas subnets tienen asociadas Network Security Groups (NSG) para manejar la seguridad a nivel de red. |
| **Azure Container App Environment** | Entorno para alojar los Container Apps, al cual se conectan la VNet y los servicios de log analytics. |
| **Azure Container Apps** | Aplicaciones en contenedores desplegadas en el entorno creado. Estos Container Apps acceden al Azure Container Registry (ACR) para obtener las imágenes del contenedor. |
| **Azure Container Registry (ACR)** | El ACR almacena las imágenes de los contenedores que se despliegan en los Container Apps. |

### **2.3 Interacción entre los activos**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen3.png)

## **3. Activo Digital para Backend**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**Proceso de Adopción Tecnológica**

- **Construcción del Activo:** Se ha desarrollado un nuevo activo de Plataforma/AD para la creación de Azure Container Apps y sus recursos subyacentes.
- **Automatización con Bicep:** El proceso utiliza plantillas Bicep para automatizar la configuración y gestión de los recursos.
- **Despliegue con Jenkins:** La implementación se realiza mediante pipelines de Jenkins, asegurando un flujo de trabajo continuo y eficiente.
- **Objetivo:** Facilitar que los diferentes equipos puedan alojar sus aplicaciones Backend utilizando la última tecnología de Microsoft Azure.

Este enfoque no solo mejora la eficiencia, sino que también asegura que las aplicaciones estén utilizando las mejores prácticas y tecnologías disponibles.

### **3.1 Pipeline Jenkins**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

**Vía portal web:**
**Owners:** Arquitectura Digital – Plataforma
**Ejecución:** Ingeniería – Operaciones (Cloud)

[https://jenkins-apps.movistar.com.pe/view/Genesis/job/Genesis_dev/job/Backend/job/ms-genesis-mavenbase-jdk17-cosign](https://jenkins-apps.movistar.com.pe/view/Genesis/job/Genesis_dev/job/Backend/job/ms-genesis-mavenbase-jdk17-cosign)

| **Parámetro obtenido del pipeline** | **Descripción** |
| --- | --- |
| **team** | Nombre del grupo de trabajo o mesa responsable del despliegue. |
| **jobEnv** | Indica el entorno en el cual se está ejecutando el pipeline. Los valores pueden ser “dev” (desarrollo), “cert” (certificación), “prod” (producción). |
| **principalId** | Es el identificador del Managed Identity o identidad principal que se utiliza para autenticarse y acceder a los recursos de Azure sin requerir credenciales explícitas. Se utiliza para asignar permisos específicos a la identidad, como el acceso a Azure Container Registry (ACR) mediante el rol “AcrPull”. |
| **BBUCKET_TOKEN** | Es el token de acceso al repositorio de Bitbucket. A través del Groovy, se permite clonar el repositorio de código fuente que contiene la infraestructura y el código de despliegue en plantillas Bicep. |
| **USERNAME** | Es el nombre de usuario que se utiliza para acceder al repositorio de Bitbucket, junto con “BBUCKET_TOKEN”. |
| **AZURE_CLIENT_ID** | Es el identificador del cliente (client ID) del Service Principal registrado en Azure AD. |
| **AZURE_CLIENT_SECRET** | Es la clave secreta asociada al Service Principal. Funciona como una contraseña que se usa junto con el “AZURE_CLIENT_ID”. |
| **AZURE_TENANT_ID** | Es el identificador del inquilino (tenant ID) de Azure AD que contiene el Service Principal y los recursos de la suscripción. |
| **AZURE_SUBSCRIPTION_ID** | Es el identificador único de la suscripción de Azure bajo la cual se crearán y administrarán los recursos. |
| **AZURE_REGISTRY** | Es la URL o el nombre del Azure Container Registry (ACR) donde se almacenan las imágenes de los contenedores Docker. |
| **team** | Nombre del grupo de trabajo o mesa responsable del despliegue. |
| **jobEnv** | Indica el entorno en el cual se está ejecutando el pipeline. Los valores pueden ser “dev” (desarrollo), “cert” (certificación), “prod” (producción). |
| **principalId** | Es el identificador del Managed Identity o identidad principal que se utiliza para autenticarse y acceder a los recursos de Azure sin requerir credenciales explícitas. Se utiliza para asignar permisos específicos a la identidad, como el acceso a Azure Container Registry (ACR) mediante el rol “AcrPull”. |
| **BBUCKET_TOKEN** | Es el token de acceso al repositorio de Bitbucket. A través del Groovy, se permite clonar el repositorio de código fuente que contiene la infraestructura y el código de despliegue en plantillas Bicep. |
| **USERNAME** | Es el nombre de usuario que se utiliza para acceder al repositorio de Bitbucket, junto con “BBUCKET_TOKEN”. |
| **AZURE_CLIENT_ID** | Es el identificador del cliente (client ID) del Service Principal registrado en Azure AD. |
| **AZURE_CLIENT_SECRET** | Es la clave secreta asociada al Service Principal. Funciona como una contraseña que se usa junto con el “AZURE_CLIENT_ID”. |
| **AZURE_TENANT_ID** | Es el identificador del inquilino (tenant ID) de Azure AD que contiene el Service Principal y los recursos de la suscripción. |
| **AZURE_SUBSCRIPTION_ID** | Es el identificador único de la suscripción de Azure bajo la cual se crearán y administrarán los recursos. |
| **AZURE_REGISTRY** | Es la URL o el nombre del Azure Container Registry (ACR) donde se almacenan las imágenes de los contenedores Docker. |

### **3.2 Pipeline Jenkins**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen4.png)

### **3.3 Pipeline Jenkins (Azure Container Apps y recursos vinculados)**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen5.png)

### **3.4 Pipeline Jenkins (Azure Container Apps - ACR)**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen6.png)

### **3.5 Pipeline Jenkins (Managed Identity - AcrPull)**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen7.png)

### **3.6 Pipeline Jenkins (VNet)**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen8.png)

### **3.8 Pipeline Jenkins (Container App Environment – VNet/Container Apps)**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen9.png)

## **Repositorios y Pipelines**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

- Repositorio Shared Libraries,
    Rama: feature/4788-bicep
    [https://bitbucket.org/telefonica-peru/shared-libraries/src/2f32be1ba2e012b49a67b89b70979954f74cecdf/?at=feature%2F4788-bicep](https://bitbucket.org/telefonica-peru/shared-libraries/src/2f32be1ba2e012b49a67b89b70979954f74cecdf/?at=feature%2F4788-bicep)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen11.png)

- Repositorio elementos IAC y Serverless:
    Rama: feature/TEC-4788-bicep
    [https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/a24be1a4a3660baae67f493aa994d59156bb3569/modules/?at=feature%2FTEC-4788-bicep](https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/a24be1a4a3660baae67f493aa994d59156bb3569/modules/?at=feature%2FTEC-4788-bicep)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen10.png)

- Pipeline ms-genesis-mavenbase-jdk17-cosign
    [https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Backend/job/ms-genesis-mavenbase-jdk17-cosign/](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Backend/job/ms-genesis-mavenbase-jdk17-cosign/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/aca-pipeline-microservices/Imagen12.png)

## **Referencias**[](56_%5BPLATAFORMA%5D%20-%20%5BCOE%5D%20Desarrollo%20pipeline%20despliegue%20microservicio%20en%20Container%20App.md)

- Roles Azure para Managed Identity: [https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles#acrpull](https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles#acrpull)

- Ejemplos varibles usadas para el acrpull: [https://www.xprtz.net/azure-app-service-container-bicep](https://www.xprtz.net/azure-app-service-container-bicep)
