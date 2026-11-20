---
title: "Rollback:Generic"
module: "CoE Devops"
source_html: "92.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Rollback:Generic[](92_RollbackGeneric.md)

Fecha: 07-11-2021 16:17

El propósito de este documento es guiar en la configuración del proceso de rollback para la capa Frontend, Properties CFG y Microservicios Berserker.
Este documento está dirigido a los LT,Operador, arquitecto, developpers , operaciones y demás personal técnico que requira conocer el proceso de rollback.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](92_RollbackGeneric.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|2020|Versión inicial|Arquitectura|
|2.0|07/11/2021|Se hace actualiza la documentación|Alexis Huarac|
​

## 1. Propósito[](92_RollbackGeneric.md)

Para garantizar un proceso de DevOps con la continuidad y calidad esperada, se establece el proceso de rollback para los proyectos Frontend, Properties CFG y Microservicios Berserker..

Para poder realizar este proceso es necesario partir de una estructura de ramas con acuerdos claros de subidas, merges, tags, del código fuente. En principio la herramienta base para este proceso es Bitbucket y los acuerdos de trabajo principales están basado en GitFlow.

El job de rollback frontend necesita una seria de parámetros necesarios para su ejecución, mostrados en este documento

## 2. Pasos Previos a la ejecución del pipeline[](92_RollbackGeneric.md)

Se debe de realizar las siguientes configuraciones previas en el repositorio a la ejecución del pipeline

#### 2.1 Brindar permisos a nivel de las ramas[](92_RollbackGeneric.md)

- Ingresar a la sección de "Branch Restrictions",
- Dar permisos al grupo arquitecturadigital y activar el check "Allow rewriting branch history"

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/rollback_Generic.png)

## 3. Procedimiento Rollback para Frontend y Microservicios de la mesa Berserker[](92_RollbackGeneric.md)

Para realizar rollback a nivel de proyectos Frontend de todas las mesas y Microservicios de la mesa Berserker se tiene que realizar los siguientes pasos

1. Rollback de fuentes: Ejecutar el Pipeline Rollback-Generic para regresar las fuentes a un tag específico, completando los siguientes parámetros como se muestra en la siguiente imagen

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/rollbackGeneric.png)

Link: [https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/Rollback-Generic/](https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/Rollback-Generic/)

1. Rollback de Aplicación: Luego de haber ejecutado el paso anterior, ejecutar el pipeline de su proyecto ya sea Frontend o algun microservicio de Berserker
Ejemplo:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/Frontend.png)

## 4. Procedimiento Rollback para properties de CFG[](92_RollbackGeneric.md)

Para realizar rollback de las fuentes del proyecto properties CFG se debe de ejecutar el siguiente paso 

1. Rollback de fuentes: Ejecutar el Pipeline Rollback-Generic para regresar las fuentes a un tag específico, completando los siguientes parámetros como se muestra en la siguiente imagen

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/rollbackGeneric.png)
