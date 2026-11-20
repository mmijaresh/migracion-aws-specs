---
title: "Ejecucion de pruebas automatizadas por multiples tags"
module: "CoE Devops"
source_html: "A23.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Ejecucion de pruebas automatizadas por multiples tags[](A23_Ejecucion%20de%20pruebas%20automatizadas%20por%20multiples%20tags.md)

Fecha: 15-03-2022 10:49

El propósito de este documento consiste en una guía para la configuración y uso de la ejecución de pipelines de pruebas automatizadas por múltiples tags. Este documento está dirigido a los Lideres Técnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran hacer uso de ejecuciones por múltiples tags en pruebas automatizadas.

## **CONTROL DE VERSIONES DEL DOCUMENTO**[](A23_Ejecucion%20de%20pruebas%20automatizadas%20por%20multiples%20tags.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|15/03/2022|Versión inicial|Hans Farro|
​

## **1. Propósito**[](A23_Ejecucion%20de%20pruebas%20automatizadas%20por%20multiples%20tags.md)

El propósito de este documento consiste en una guía para la configuración y uso de la ejecución de pipelines de pruebas automatizadas por múltiples tags. Este documento está dirigido a los Lideres Técnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran hacer uso de ejecuciones por múltiples tags en pruebas automatizadas.

## ** 2. Requisitos**[](A23_Ejecucion%20de%20pruebas%20automatizadas%20por%20multiples%20tags.md)

- [Creacion de pipeline de testing automation Frontend Testing](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli)
- [Configuración y ejecución de pipelines de testing automation Frontend](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/pipeline-testing-automation)

## **3. Configuración y uso de ejecuciones por multiples tags**[](A23_Ejecucion%20de%20pruebas%20automatizadas%20por%20multiples%20tags.md)

1. Agregar las siguientes línea en cfg/devops.properties ya sea para ambientes de desarollo o certificación: **dev.stages.testautomui.tags=** o **cert.stages.testautomui.tags=**
2. Colocar los tags que se usara en la ejecución del build del pipeline. No es necesario agregar el @ por cada tag solo definirlo tal cual se encuentra en su proyecto.
3. Puede usarlo en varios builds con diferentes ejecuciones por tags. Se recomienda usar 4 tags.
4. Si se desea ejecutar todo el proyecto con todos los tags, solo debe dejarlo en blanco como el paso 1.
5. Todos los resultados de cucumber se subiran a un blob storage la siguiente nomenclatura: *nombreDeMesaAgil-tipoDePrueba**ByTags**-ambiente-timeStamp*

Imagen referencial de configuración en cfg/devops.properties con ejecución por múltiples tags. 

![Imagen referencial](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/auto-test-mult-tags/devopscode.png)
