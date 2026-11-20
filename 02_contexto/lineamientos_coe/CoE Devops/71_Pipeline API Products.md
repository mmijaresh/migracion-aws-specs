---
title: "Pipeline API Products"
module: "CoE Devops"
source_html: "71.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline API Products[](71_Pipeline%20API%20Products.md)

Fecha: 28-11-2022 14:03

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de API Products. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline para sus proyectos de API.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](71_Pipeline%20API%20Products.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|27/12/2022|Versión inicial|Alex Paredes|
​

# **Contenido**[](71_Pipeline%20API%20Products.md)

- [**Introducción**](71_Pipeline%20API%20Products.md)
- [**Alcance**](71_Pipeline%20API%20Products.md)
- [**Ejecución del Pipeline**](71_Pipeline%20API%20Products.md)

  - [**Pasos para ejecutar**](71_Pipeline%20API%20Products.md)

# **Introducción**[](71_Pipeline%20API%20Products.md)

Pipeline **API Products** es un activo de **DevOps** que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps.

Con la siguiente integración se puede crear productos(products) a través de la automatización con **Azure API Management**.

En este documento se describe el proceso de ejecución del Pipeline de **API Products** a través de la herramienta de integración continua Jenkins.

# **Alcance**[](71_Pipeline%20API%20Products.md)

- Crear Products(products) en **Azure API Management**.
- Disponbble para el equipo de integración y DevOps.

# **Ejecución del Pipeline**[](71_Pipeline%20API%20Products.md)

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/ApiGovernance/ApiProducts**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/001.png)

*Figura 1 - Formulario de pipeline ApiProducts*

## **Pasos para ejecutar**[](71_Pipeline%20API%20Products.md)

1. Seleccionar el pipeline **ApiProducts**.
2. Seleccionar la opción **Build with Parameters**.
3. Ingresar los parámetros requeridos.

**¡IMPORTANTE!** Los parámetros deben ser compartidos en el manual PaP.
 - **DISPLAY_NAME**: Nombre que se mostrará en el portal de Azure API Management.
 - **ID**: Identificador del producto. Debe ser único y no puede contener espacios en blanco ni caracteres especiales.
 - **DESCRIPTION**: Descripción del producto.
 - **PUBLISHED**: Estado del producto.
 - **SUBSCRIPTION_REQUIRED**: Indica si el producto requiere suscripción. En caso de ser **true** se debe ingresar el **SUBSCRIPTION_LIMIT**.
 - **APROVAL_REQUIRED**: Requiere aprobación.
 - **LEGAL_TERMS**: Términos legales.

1. Presionar el botón **Ejecución**.
2. Validar que el proceso se haya ejecutado correctamente.
