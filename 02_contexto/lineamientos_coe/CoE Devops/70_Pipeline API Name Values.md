---
title: "Pipeline API Name Values"
module: "CoE Devops"
source_html: "70.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline API Name Values[](70_Pipeline%20API%20Name%20Values.md)

Fecha: 28-11-2022 15:28

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de API Name Values. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline para sus proyectos de API.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](70_Pipeline%20API%20Name%20Values.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 27/12/2022 | Versión inicial | Alex Paredes |
| ​ |  |  |  |
| # **Contenido** |  |  |  |
| - **Introducción** |  |  |  |
| - **Alcance** |  |  |  |
| - **Ejecución del Pipeline** |  |  |  |
| - **Pasos para ejecutar** |  |  |  |

# **Introducción**[](70_Pipeline%20API%20Name%20Values.md)

Pipeline **API Name Values** es un activo de **DevOps** que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps.

Con la siguiente integración se puede crear secretos(named values) a través de la automatización con **Azure API Management**.

En este documento se describe el proceso de ejecución del Pipeline de **API Name Values** a través de la herramienta de integración continua Jenkins.

# **Alcance**[](70_Pipeline%20API%20Name%20Values.md)

- Crear secretos(named values) que tengan valores sensibles en **Azure API Management**.
- Disponbble para el equipo de integración y DevOps.

Nota: En el alcance actual del pipeline no se tiene la integración con el keyvault

# **Ejecución del Pipeline**[](70_Pipeline%20API%20Name%20Values.md)

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/ApiGovernance/ApiNameValues**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/001.png)

*Figura 1 - Formulario de pipeline ApiNameValues*

## **Pasos para ejecutar**[](70_Pipeline%20API%20Name%20Values.md)

1. Seleccionar el pipeline **ApiNameValues**.
2. Seleccionar la opción **Build with Parameters**.
3. 

Ingresar los parámetros requeridos.
     **¡IMPORTANTE!** Los parámetros deben ser compartidos en el manual PaP.
    - **NAME**: Nombre del secreto.
    - **DISPLAY_NAME**: Nombre que se mostrará en el portal de Azure API Management.
    - **TYPE**: Tipo de secreto(PLAIN, SECRET).
    - **VALUE**: Valor del secreto.

4. 

Presionar el botón **Ejecución**.

5. Validar que el proceso se haya ejecutado correctamente.
