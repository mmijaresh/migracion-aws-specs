---
title: "Pipeline para pruebas funcionales de API"
module: "CoE Devops"
source_html: "A27.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline para pruebas funcionales de API[](A27_Pipeline%20para%20pruebas%20funcionales%20de%20API.md)

Fecha: 29-09-2022 16:49

El propósito de este documento consiste en guiar en la configuración y ejecución de pipelines de pruebas funcionales de APIs. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requiran hacer uso de un pipeline de pruebas funcionales de APIs.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A27_Pipeline%20para%20pruebas%20funcionales%20de%20API.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 29/09/2022 | Versión inicial | Hans Farro |
| ​ |  |  |  |

### # 1. Propósito[](A27_Pipeline%20para%20pruebas%20funcionales%20de%20API.md)

El propósito de este documento consiste en guiar en la configuración y ejecución de pipelines de pruebas funcionales de APIs. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requiran hacer uso de un pipeline de pruebas funcionales de APIs.

### # 2. Requisitos[](A27_Pipeline%20para%20pruebas%20funcionales%20de%20API.md)

- [Crear Pipelines con el Job de Gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli)

### # 3. Configuracion de propiedades de DevOps[](A27_Pipeline%20para%20pruebas%20funcionales%20de%20API.md)

Referencia de propiedades de DevOps para la ejecucion de API

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | dev.flow=build,pubtestresults cert.flow=build,pubtestresults ############################# # Development ############################# # Build dev.stages.build.type=automation_api dev.stages.build.commandParams=clean install dev.stages.build.cucumberTags=<colocar_tags_separados_por_coma>  ############################# # Certification ############################# # Build cert.stages.build.type=automation_api cert.stages.build.commandParams=clean install cert.stages.build.cucumberTags=<colocar_tags_separados_por_coma> |
| --- | --- |
