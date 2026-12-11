---
title: "Pipeline Rollback Centralizado"
module: "CoE Devops"
source_html: "93.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Rollback Centralizado[](93_Pipeline%20Rollback%20Centralizado.md)

Fecha: 22-04-2024 12:31

El propósito de este documento es guiar en el proceso de rollback de los diferentes
pipelines que se tiene en los flujos de DevOps.
Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y equipo de testing y demás personal técnico que necesite realizar un
rollback de un pipeline.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](93_Pipeline%20Rollback%20Centralizado.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|22/04/2024|Versión inicial|Alexis Huarac|

## PROPÓSITO[](93_Pipeline%20Rollback%20Centralizado.md)

El propósito de este documento es guiar en el proceso de rollback de los diferentes pipelines que se tiene en los flujos de DevOps.
Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y equipo de testing y demás personal técnico que necesite realizar un
rollback de un pipeline.

# **Alcance**[](93_Pipeline%20Rollback%20Centralizado.md)

- Realizar rollback de diferentes pipelines Backend, Frontend y Mobile.

# **1. Rollback Backend**[](93_Pipeline%20Rollback%20Centralizado.md)

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/Rollback/RollbackBackend**

## **Ambiente Productivo:**[](93_Pipeline%20Rollback%20Centralizado.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/rollbackBackedn.png)

### **Pasos para ejecutar**[](93_Pipeline%20Rollback%20Centralizado.md)

1. Seleccionar el pipeline RollbackBackend
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase
3. En el parámetri TAG ingresar el tag de la versión a donde realizará reversión de fuentes en **Bitbucket**
4. Click en la opción **Ejecutar**

## **Ambiente Certificación:**[](93_Pipeline%20Rollback%20Centralizado.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/RollbackBackend_certi.png)

### **Pasos para ejecutar**[](93_Pipeline%20Rollback%20Centralizado.md)

1. Seleccionar el pipeline RollbackBackend
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase
3. En el parámetri RELEASE_BRANCH ingresar un release estable generado previamente en el ambiente de certificación
4. Click en la opción **Ejecutar**

# **2. Rollback Frontend**[](93_Pipeline%20Rollback%20Centralizado.md)

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/Rollback/RollbackFrontend**

## **Ambiente Productivo:**[](93_Pipeline%20Rollback%20Centralizado.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/RollbackFrontend_Prod.png)

### **Pasos para ejecutar**[](93_Pipeline%20Rollback%20Centralizado.md)

1. Seleccionar el pipeline RollbackBackend
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase
3. En el parámetri TAG ingresar el tag de la versión a donde realizará reversión de fuentes en **Bitbucket**
4. Click en la opción **Ejecutar**

## **Ambiente Certificación:**[](93_Pipeline%20Rollback%20Centralizado.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/rollbacFrontend_cert.png)

### **Pasos para ejecutar**[](93_Pipeline%20Rollback%20Centralizado.md)

1. Seleccionar el pipeline RollbackBackend
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase
3. En el parámetri RELEASE_BRANCH ingresar un release estable generado previamente en el ambiente de certificación
4. Click en la opción **Ejecutar**
