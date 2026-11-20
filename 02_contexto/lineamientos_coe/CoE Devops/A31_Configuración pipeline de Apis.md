---
title: "Configuración pipeline de Apis"
module: "CoE Devops"
source_html: "A31.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Configuración pipeline de Apis[](A31_Configuraci%C3%B3n%20pipeline%20de%20Apis.md)

Fecha: 21-02-2024 02:16

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/config-pipeline-apis/apis.jpg)

En el presente documento se detalla los lineamientos actuales la configuración y creación de pipeline de Apis.

# CONTROL DE VERSIONES DEL DOCUMENTO[](A31_Configuraci%C3%B3n%20pipeline%20de%20Apis.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 21/02/2024 | Versión inicial | Katherine Gamboa |

# Propósito[](A31_Configuraci%C3%B3n%20pipeline%20de%20Apis.md)

Establecer un lineamiento de creación de Apis y la configuración para el respectivo uso.

## **1. Creación de pipeline en GenCli**[](A31_Configuraci%C3%B3n%20pipeline%20de%20Apis.md)

- Se debe seleccionar la opción de Testing / APIAutomation
- Se coloca la URL del repositorio
- Se ejecuta el pipeline

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/config-pipeline-apis/gencli.jpg)

## **2. Validación de creación de pipeline en los diferentes ambientes**[](A31_Configuraci%C3%B3n%20pipeline%20de%20Apis.md)

- Cuando la ejecución haya finalizado, el pipeline se habrá generado en los ambientes de **cert, dev y prod**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/config-pipeline-apis/gencli_api.jpg)
