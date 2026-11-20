---
title: "Analisis de codigo estatico y pruebas unitarias con el stage CodeQuality"
module: "CoE Devops"
source_html: "17.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Analisis de codigo estatico y pruebas unitarias con el stage CodeQuality[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

El propósito de este documento consiste en guiar la configuración del nuevo stage CodeQuality de los pipelines. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran configurar el stage de CodeQuality en los entornos de desarrollo y certificación.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 05/07/2022 | Versión inicial | Hans Farro |
| ​ |  |  |  |
| ## # 1. Propósito |  |  |  |

El propósito de este documento consiste en guiar la configuracion del nuevo stage CodeQuality de los pipelines. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran configurar el stage de CodeQuality en los entornos de desarrollo y certificación.

## # 2. Requisitos[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

- Tener un pipeline creado con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/guideline/tool-profiling/onboarding-devops/create-pipelines-gencli.md)

## # 3. Flujos AS-IS y TO-BE[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

A continuacion se presentan los flujos de AS-IS y TO-BE de los pipelines:

Flujo Backend

En el flujo TO-BE la principal diferencia es que el stage CodeQuality vendría a reemplazar lo que anteriormente fueron los stages de UnitTest y Scan del flujo AS-IS. Las pruebas unitarias se desarrollan con JUnit.

![Flujo Backend](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/FlujoBackendAS-ISyTO-BE.png)

Flujo Frontend

En el flujo TO-BE la principal diferencia es que el stage CodeQuality vendría a reemplazar lo que anteriormente fueron los stages de UnitTest y Scan del flujo AS-IS. Las pruebas unitarias se desarrollan con Karma JS, JasmineJS o Jest.

![Flujo Frontend](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/FlujoFrontendAS-ISyTO-BE.png)

Flujo Azure Functions

En el flujo TO-BE la principal diferencia es que el stage CodeQuality vendría a reemplazar lo que anteriormente fueron los stages de UnitTest y Scan del flujo AS-IS. Las pruebas unitarias se desarrollan con JUnit si el lenguaje de programación es Java o XUnit si el lenguaje de programación es .NET.

![Flujo Azure Functions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/FlujoAzureFunctionsAS-ISyTO-BE.png)

## # 4. Proceso de despliegue en diferentes entornos con CodeQuality[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

Con el stage de CodeQuality los despliegues en entornos de desarrollo serán opcionales (para configurarlo ver punto 5), pero por defecto serán obligatorios en todos los pipelines de desarrollo. Por otro lado, en entornos de certificación será totalmente obligatorio pasar por el stage de CodeQuality y por entornos de producción no será obligatorio pasar por este stage.

![Proceso de despliegue en diferentes entornos con CodeQuality](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/ProcesodedespliegueendiferentesentornosconCodeQuality.png)

## # 5. Configuración[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

Para activar o desactivar el stage CodeQuality en el ambiente de desarrollo deberá de indicar la propiedad **codequality** en el archivo **devops.properties** dentro del directorio **cfg** de su proyecto. Por ejemplo, si desea desactivarlo puede añadir lo siguiente en las primeas líneas del archivo **devops.properties**. Solo se aceptan valores **true** o **false**.

```
```

```
```

| 1 2 | # ####################### CI/CD ####################### # codequality=false |
| --- | --- |

Recordar que para los pipelines de ambientes de certificación son obligatorios de pasar por el stage CodeQuality. Por ultimo, se recomienda diseñar y desarrollar las pruebas unitarias conjunto con su equipo, luego revisar que su proyecto cumpla con la cobertura de 75% de analisis que realiza SonarQube.

## # 6. Cobertura de Código[](17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)

- La cobertura de código está relacionada con las siguientes  reglas del sonar, que influyen en el porcentaje final de cobertura de código

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/qualityates.png)

- La cobertura de código de las mesas para los proyectos Frontend o Backend es 75% salvo excepciones
