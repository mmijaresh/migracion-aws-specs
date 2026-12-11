---
title: "[PLATAFORMA] Exploración de Uso de Azure Function Flex Consumption como nuevo activo de Plataformas"
module: "Plataforma"
source_html: "65.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] Exploración de Uso de Azure Function Flex Consumption como nuevo activo de Plataformas**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

**TEC-4968**

## **1. Azure Functions Flex Consumption**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

**¿Qué es?**

Flex Consumption es un plan de hospedaje de Azure Functions basado en Linux que se basa en el modelo de facturación sin servidor de pago por uso. Le brinda más flexibilidad y capacidad de personalización al incorporar redes privadas, selección del tamaño de la memoria de instancia y funciones de escalamiento rápido y de gran escala que aún se basan en un modelo serverless.

Azure Functions es un servicio serverless que permite ejecutar código controlado por eventos sin tener que administrar la infraestructura. Su compatibilidad inmediata con desencadenadores y enlaces, y su escalabilidad sin inconvenientes según la demanda lo convierten en la opción preferida de muchos desarrolladores.

### **1.1 Azure Functions Flex Consumption | Características**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/flex-consumption-explore/Imagen1.png)

### **1.2 Azure Functions Flex Consumption| ¿Cuánto cuesta?**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

| **Plan** | **Descripción** |
| --- | --- |
| **Consumption** | Solo se le cobra por el tiempo que se ejecuta su aplicación de funciones. Este plan incluye una concesión gratuita por suscripción. |
| **Flex Consumption** | Paga por el tiempo de ejecución en las instancias en las que se ejecutan sus funciones, más las instancias que siempre están listas. Las instancias se agregan y eliminan dinámicamente según la cantidad de eventos entrantes. También admite la integración de redes virtuales. |
| **Premium** | Le proporciona las mismas características y el mismo mecanismo de escalado que el plan de consumo, pero con un rendimiento mejorado y la integración de redes virtuales. El costo se basa en el nivel de precios que elija. Para obtener más información, consulte el plan Premium de Azure Functions. |
| **Dedicated (App Service)** | Cuando necesita ejecutar en máquinas virtuales dedicadas o de forma aislada, usar imágenes personalizadas o desea usar la capacidad excedente de su plan de App Service. Utiliza la facturación del plan de App Service normal. El costo se basa en el nivel de precios que elija. |

### **1.3 Azure Functions Flex Consumption | Evaluación de costos**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

**Azure Functions Flex Consumption** basa sus costos principalmente en los siguientes componentes:

- **Ejecuciones (Invocations):** El número de veces que se ejecuta la función. Este componente de costo se mide por millón de ejecuciones.

- **Duración (Execution Duration):** La duración de cada ejecución, que se mide en milisegundos y está multiplicada por la cantidad de memoria asignada a la instancia (en GB).

- **Memoria Asignada:** La cantidad de memoria asignada a cada instancia de la Azure Function. En el plan Flex Consumption, puedes definir configuraciones de memoria de 2048 MB o 4096 MB.

- **Instancias y Escalabilidad:** Puedes definir un límite de instancias (entre 1 y 1000 instancias) para el escalado, lo cual puede impactar en el costo total si hay una alta carga de trabajo.

- **VNet Integration:** La integración con VNets puede conllevar costos adicionales si se utiliza la infraestructura de red de Azure para comunicarse de manera segura con otros servicios.

- **Otros Servicios Relacionados:**
    - **Application Insights, Log Analytics, y almacenamiento** (Azure Storage) son servicios necesarios para el funcionamiento de Azure Functions, los cuales también añaden costos.

- **Fórmulas para Estimar los Costos**
Para realizar un cálculo estimado de los costos de Flex Consumption, se usan las siguientes fórmulas:

**Ejecuciones:**
Costo de Ejecuciones=(Número de Ejecuciones/1,000,000)×Tarifa por Millón de Ejecuciones

**Costo por Duración:**
Costo por Duración=(Duración Total de Ejecución en GB-s)×Tarifa por GB-s

Donde la duración total de ejecución se calcula como:

Duración Total en GBs=Número de Ejecuciones×(Duración en segundos)×(Memoria en GB)

## **2. Elaboración de prueba**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

Repositorio: [https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/d3ea55dc015924a36815e72f66b8930783cad695/?at=feature%2FTEC-4968](https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/d3ea55dc015924a36815e72f66b8930783cad695/?at=feature%2FTEC-4968) 

Rama: feature/TEC-4968

Se crean los módulos:

- **appInsight:** Se crea una instancia de Azure Application Insights, un servicio que permite monitorizar las aplicaciones y obtener telemetría en tiempo real sobre el desempeño, errores y trazas.
- **host:** Este módulo gestiona la creación del plan de hospedaje o hosting plan para las funciones (en este caso, Azure Function Flex Consumption Plan).
- **logAnalyticsWorkspace:** Este módulo crea un Log Analytics Workspace en Azure, el cual permite almacenar y analizar datos de monitoreo generados por los diferentes servicios de la nube.
- **managedIdentity:** El módulo crea una Managed Identity en Azure para la autenticación de los recursos sin necesidad de gestionar credenciales explícitas. Aún queda pendiente el desarrollo y vinculación de este recurso.
- **resourceGroup:** El módulo crea un Resource Group en Azure, que sirve como un contenedor lógico donde se agrupan todos los recursos relacionados entre sí.
- **storage:** El módulo crea una cuenta de almacenamiento de Azure (Storage Account) que proporciona servicios de almacenamiento escalables y redundantes.
- **storageRole:** Este módulo crea asignaciones de roles para el acceso a la cuenta de almacenamiento. Aun queda pendiente la vinculación de este recurso debido a la dependencia con el Managed Identity.
- **vnet:** Este módulo se encarga de la creación de una Virtual Network (VNet) y sus subredes. Es la red virtual que contiene los diferentes recursos y asegura su comunicación interna.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/flex-consumption-explore/Imagen2.png)

## **3. Pipeline Jenkins**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

[https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Bicep/job/iac-genesis-lab-azfunc/](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Bicep/job/iac-genesis-lab-azfunc/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/flex-consumption-explore/Imagen3.png)

### **3.1 Pipeline Jenkins – parámetros usados**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/flex-consumption-explore/Imagen4.png)

### **3.2 Pipeline Jenkins: Recursos creados**[](65_%5BPLATAFORMA%5D%20Exploraci%C3%B3n%20de%20Uso%20de%20Azure%20Function%20Flex%20Consumption%20como%20nuevo%20activo%20de%20Plataformas.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/azure-functions-management/bicep/flex-consumption-explore/Imagen5.png)
