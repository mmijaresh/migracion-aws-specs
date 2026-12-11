---
title: "Flujo colaborativo para PaP Devops"
module: "CoE Devops"
source_html: "69.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Flujo colaborativo para PaP Devops[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

Fecha: 30-11-2022 16:37

El siguiente documento tiene como objetivo detallar el flujo de trabajo entre el equipo de Integración y las Mesas ágiles para la atención de solicitudes de componentes cloud por el flujo ágil Devops.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que necesiten conocer el flujo de trabajo colaborativo 

## # CONTROL DE VERSIONES DEL DOCUMENTO[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 30/11/2022 | Versión inicial | Alexis Huarac |
| ​ |  |  |  |

## 1. Propósito[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

El siguiente documento tiene como objetivo detallar el flujo de trabajo entre el equipo de Integración y las Mesas ágiles para la atención de solicitudes de componentes cloud por el flujo ágil Devops
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que necesiten conocer el flujo de trabajo colaborativo 

## 2. Alcance de Pipelines[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

- Pipeline Api Deployment

- Pipeline Api Name Values

- Pipeline Api migration

- Pipeline de Products

- Pipelines de despliegue en AKS

- Pipelines Function

- Pipelines Frontend

## 3. Flujo del Trabajo Colaborativo entre las mesas y el equipo de Integración[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

### 3.1 Escenario: Flujo de PaP[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

| # | PASOS | INTEGRACIÓN | LT |
| --- | --- | --- | --- |
| 1 | Crear los tickets GDC del componente y compartirlo con el LT de la mesa solicitante | X | - |
| 2 | Brindar al LT de la mesa permisos en el ticket GDC creado | X | - |
| 3 | Adjuntar el manual de instalación, copr y acta de certificación en el ticket GDC ( si no se tuviera el copr o acta en el momento de la creación del ticket indicar al LT para que lo adjunte cuando se intencione el PaP | X | - |
| 4 | Completar y adjuntar la ficha ágil devops en el ticket GDC, en la ficha se tiene que declarar los pipelines y sus parámetros a ejecutar en el PaP | X | - |
| 5 | Indicar al LT el valor de los parámetros que no se tenga y que sea actualizado por él antes del pase a producción, como el parámetro release Branch | X | - |
| 6 | Actualizar la ficha ágil con los valores correctos del release branch en caso sea necesario (Pipelines de Apis cloud, camelk o camelets) | - | x |
| 7 | Dar inicio al flujo GDC | - | x |
| ​ |  |  |  |

### 3.2 Escenario: En caso falle un componente de Integración[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

​
|#|PASOS|INTEGRACIÓN|LT|
|-|-|-|-|
|1|Revisar el error del componente fallido y resolver cualquier conflicto que se presente a nivel de fuentes.|X|-
|2|Aumentar la versión del componente fallido en el PaP y volver a pasar por los ambientes de desarrollo y certificación |X|-
|3|Repetir los Pasos descritos en el primer cuadro|X|X

​

### 3.3 Escenario Rollback: En caso falle componente de la mesa[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

| # | PASOS | INTEGRACIÓN | LT |
| --- | --- | --- | --- |
| 1 | Solo para los pipelines de Apis Cloud, camelk y cameletes, se debe de eliminar el tag generado automáticamente en el PaP, en PaP de ms no es necesario realizar esto | X | - |
| 2 | Repetir los Pasos descritos en el primer cuadro | X | X |

### Pasos para compartir un ticket GDC[](69_Flujo%20colaborativo%20para%20PaP%20Devops.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pap-devops/compartirGDC.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pap-devops/compartirGDC2.png)

Nota:
- Para las ejecuciones en el ambiente de certificación se mantiene el flujo actual que se viene trabajando por CRQ en remedy
