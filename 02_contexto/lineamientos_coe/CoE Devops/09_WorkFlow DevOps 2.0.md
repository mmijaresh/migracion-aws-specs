---
title: "WorkFlow DevOps 2.0"
module: "CoE Devops"
source_html: "09.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# WorkFlow DevOps 2.0[](09_WorkFlow%20DevOps%202.0.md)

El objetivo del siguiente documento está enfocado en mostrar el workflow DevOps 2.0 y como intereactuar con ello para los diferentes ambientes. Este documento mismo está dirigido a los desarrolladores, lideres técnicos, operaciones y demás personas que requieran cononecer e implementar el nuevo workflow devops.

# **CONTROL DE VERSIONES DEL DOCUMENTO**[](09_WorkFlow%20DevOps%202.0.md)

# **Contenido**[](09_WorkFlow%20DevOps%202.0.md)

1. Introducción
2. Alcance
3. Versionamiento Semantico
4. Nomenclatura semantica para el manejo del Pull request
5. 

WorkFlow de Trabajo Devops 2.0
 5.1. WorkFlow de Trabajo Develop
 5.2. WorkFlow de Trabajo Certificación
  5.2.1. Validaciones previas antes de gestionar mi pase a Certificación
  5.2.2. Workflow Certificación
 5.3. WorkFlow de Trabajo Producción

6. 

Escenarios GitFlow 2.0

6.1. Escenario: Happy Path
  6.2 Escenario: Trabajos Paralelos
  6.3 Escenario: Trabajos Priorizados
  6.4 Escenario: Trabajos Hotfix
  6.5 Escenario: Manejo de Multiples Cambios en repositorios Monolitos 

7. 

Ejecución de Pipelines por ambientes

7.1 Desarrollo: Ejecución por features
  7.2 Desarrollo: Ejecución rama principal develop
  7.3 Certificación: Ejecución en el ambiente de certificación
  7.4 Certificación: Ejecución por hotfix en el ambiente de certificación
  7.5 Producción: Ejecución Despliegue de rama candidate
  7.6 Producción: Re-Despliegue de una versión en producción

8. 

Flujo de Rollback actualizados

# **1. Introducción**[](09_WorkFlow%20DevOps%202.0.md)

El objetivo del siguiente documento está enfocado en mostrar el workflow DevOps 2.0 y como intereactuar con ello para los diferentes ambientes. Este documento mismo está dirigido a los desarrolladores, lideres técnicos, operaciones y demás personas que requieran cononecer e implementar el nuevo workflow devops.

# **2. Alcance**[](09_WorkFlow%20DevOps%202.0.md)

Este Workflow DevOps 2.0 abarca los siguientes tipos de tecnologías y pipelines

- Pipelines Backend actuales (microservicios, configserver)
- Pipelines Frontend actuales desplegados por jenkins
- Pipelines Azure Function actuales
- Pipelines Librerias Backend actuales
- Pipelines de Apis

Nota está dentro del alcance
- Pipeline mobile Android Native (Aplicación Dito)
- Pipeline Frontend Magento ( Aplicación Magento)
- Pases cfg properties

# **3. Versionamiento Semantico**[](09_WorkFlow%20DevOps%202.0.md)

El versionamiento semántico proporciona una comunicación clara y coherente sobre las actualizaciones de software, lo que facilita la toma de decisiones y garantiza la compatibilidad entre versiones.

Tanto en las aplicaciones Backend o Frontend se debe de mantener el siguiente versionamiento semantico para el manejo de versiones

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/versionamientoSemantico.png)

# **4. Nomenclatura Semantica para el manejo de Pull Request**[](09_WorkFlow%20DevOps%202.0.md)

El equipo de desarrollo es responsable de generar los pull request desde sus ramas features a la rama principal Develop, en el titulo del pull request
se debe de manejar la siguiente nomenclatura:

1. 

Pase tipo proyectos:
[TIOLIM-XYZ]- [descripción]
* Tiolim: Este valor es obligatorio e importante, se debe de indicar el tiolim relacionado al PaP (certi o prod)
* Descripción: Pequeño titulo del pase

2. 

Pase tipo Incidencias o defectos:
 [CRQ000055555]- [Descripción]

- CRQ: Se debe de ingresar el crq generado para el pase de incidencia o defectos
- Descripción: Pequeño titulo del pase

1. Pase Mixto de Incidencias, defectos y Proyectos
[TIOLIM-XYZ]-[CRQ000055555]-[CRQ000055222555]-[CRQ000055444555]-[CRQ000055552]- [descripción]

- Tiolim y CRQ: Este valor es obligatorio e importante, se debe de indicar el tiolim relacionado al PaP (certi o prod) y el crq de defecto o incidencia
- Descripción: Pequeño titulo del pase

1. Pase agrupado de Proyectos
[TIOLIM-XYZ]-[TIOLIM-KDZ]-[TIOLIM-JHG] [descripción]

- Tiolim: Se debe de poner todos los tiolims que estan agrupando para el pase a certificación y producción.
- Descripción: Pequeño titulo del pase

A continuación se muestra un ejemplo de como usar la nomenclatura semantica de PR, aprobación y Merge
a. Crear Pull request
El pull request debe de partir desde la rama feature hacia la rama develop (responsable del desarrollador)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/createPullRequest.png)

b. Aprobar Pull Request
Es responsabilidad del LT la aprobación de los pull request hacia la rama develop

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/aprobePR.png)

c. Realizar el Merge
Es responsabilidad del LT realizar el merge del PR, utilizar como tipo de estrategia de merge la opción **SQUASH**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/mergePR.png)

****

# **5. WorkFlow de Trabajo **[](09_WorkFlow%20DevOps%202.0.md)

## **5.1. WorkFlow de Trabajo Develop **[](09_WorkFlow%20DevOps%202.0.md)

El flujo de trabajo en desarrollo, tendra los siguientes puntos resaltantes
1. El desarrollador trabajará bajó ramas features y una vez finalizado su HU tiene que realizar un Pull request, teniendo en consideración el versionamiento
semantico y la nomeclatura de pull request
2. El LT será responsable de aprobar el pull request, validando que se respete las nomenclaturas descritas en el punto 1, cuando se realice el merge es necesario que se seleccione el merge de tipo SQUASH para mantener la trazabilidad de cambios en la rama develop
3. Una vez aprobado los cambios, el pipeline se ejecutará automáticamente tomando los cambios de develop, adicional el pipeline te permitirá ejecutar de forma manual de acuerdo a las necesidades de la mesa

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/workflowDevelop.png)

## **5.2. WorkFlow de Trabajo Certificación **[](09_WorkFlow%20DevOps%202.0.md)

### **5.2.1. Validaciones previas antes de gestionar mi pase a Certificación **[](09_WorkFlow%20DevOps%202.0.md)

El pipeline realizará las siguientes validaciones cuando se ejecute el pipeline de certificación
1. El semantic versión de PR sea la correcta
2. El tiolim ingresado se encuentre en un estado diferente a cerrado o done
3. La versión entregada tiene que ser una versión diferente a la que ya existe en producción
4. No exista conflicto entre la rama develop con la rama principal (main o master)

### **5.2.2. Workflow Certificación **[](09_WorkFlow%20DevOps%202.0.md)

Se debe de mantener las siguientes recomendaciones para trabajar en certificación
1. Una vez que se haya gestionado el Pase a certificación y compartido todos los documentos necesarios, es responsabilidad del certificador ejecutar el pipeline con los parametros necesarios del pipeline descritos en los documentos (ficha agil o manual de instalación)
2. Una vez ejecutado el pipeline y finalizado su ejecución, el certificador debe de ingresar al log del pipeline ejecutado y obtener la rama release generada automáticamente ( esta rama release se genera desde los cambios que se encuentran en la rama develop)
3. Es responsabilidad del certificador de guardar el release generado en un archivo txt y adjuntarlo en el ticket GDC o ticket de remedy e indicado a que pipeline le corresponde

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/workflowCertificacion.png)

## **5.3. WorkFlow de Trabajo Producción **[](09_WorkFlow%20DevOps%202.0.md)

Se debe de mantener las siguientes recomendaciones para trabajar en producción

1. Luego que se haya coordinado el PaP, es responsabilidad del Operador de turno ejecutar el pipeline de acuerdo a la ficha agil o manual de instalación (ingresar el release a ejecutar)
2. Una vez ejecutado el pipeline y haya terminado su ejecución, el pipeline automáticamente realizará el merge automático hacia la rama master o main, y procederá en tagear el commit generado con la versión del componente desplegado

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/workflowProduccion.png)

# **6. Escenarios Git Flow 2.0**[](09_WorkFlow%20DevOps%202.0.md)

Acontinuación se describen 4 escenarios comunes que pueden manejar con las siguientes recomendaciones y adecuados con el nuevo workflow de trabajo con DevOps

## **6.1. Escenario: Happy Path **[](09_WorkFlow%20DevOps%202.0.md)

En un escenario Happy Path se debe de considerar los siguientes puntos
1. El desarrollador debe de trabajar bajo ramas feature y luego realizar el pull request hacia develop
2. El lt aprueba y realiza el merge de los cambios hacia develop
3. Luego debe de coordinar sus pases a certificación, en certificación el pipeline generará la rama release, y debe de ser compartido por el certificador
4. En el pase a producción, con el input de la rama release el pipeline realizará el merge automatico hacia master y creará el nuevo tag en el último commit 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/gitflowDevelop.png)

## **6.2. Escenario: Trabajos Paralelos **[](09_WorkFlow%20DevOps%202.0.md)

En un escenario cuando se topen con trabajos en paralelos se recomienda realizar los siguientes puntos

1. Cuando se tenga trabajos en paralelo bajo un mismo componente, es responsabilidad del LT coordinar con su team, cual coponente debe de pasar a certi y prod
2. Solo debe de realizar el pull request a devop cuando se tenga la premisa que pasaran a certi y a prod
3. Una vez que se haya definido el orden de pase, el desarrollador debe de realizar el pull request hacia develop
4. El lt aprueba y realiza el merge de los cambios hacia develop
5. Luego debe de coordinar sus pases a certificación, en certificación el pipeline generará la rama release, y debe de ser compartido por el certificador
6. En el pase a producción, con el input de la rama release el pipeline realizará el merge automatico hacia master y creará el nuevo tag en el último commit 
7. La rama que no se priorizó, es responsabilidad del desarrollador realizar un pull request de los nuevos cambios en la rama master o main

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/gitFlowTrabajosParalelos.png)

## **6.3. Escenario: Trabajos Priorizados **[](09_WorkFlow%20DevOps%202.0.md)

En un escenario cuando se topen con trabajos en paralelos se recomienda realizar los siguientes puntos

1. Cuando se tenga trabajos en paralelo bajo un mismo componente, es responsabilidad del LT coordinar con su team, cual coponente debe de pasar a certi y prod
2. Solo debe de realizar el pull request a devop cuando se tenga la premisa que pasaran a certi y a prod
3. Una vez que se haya definido el orden de pase, el desarrollador debe de realizar el pull request hacia develop
4. El lt aprueba y realiza el merge de los cambios hacia develop
5. Luego debe de coordinar sus pases a certificación, en certificación el pipeline generará la rama release, y debe de ser compartido por el certificador
6. **Bajo un escenario donde se prioriza un cambio por urgencia**, lo que se debe de realizar es realizar un revert a la rama develop,
7. Luego los trabajos que se tenga en paralelo en ramas features, deben de realizar un pull request
8. Luego de confirmar el revert en la rama develop, la rama priorizada debe de coordinar su pase y seguir los pasos ya descritos anteriormente

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/gitFlowPriorizados.png)

## **6.4. Escenario: Trabajos Hotfix **[](09_WorkFlow%20DevOps%202.0.md)

En un escenario cuando se topen con trabajos de Hotfix de debe de realizar los siguientes puntos

1. El desarrollador debe de trabajar bajo ramas feature y luego realizar el pull request hacia develop
2. El lt aprueba y realiza el merge de los cambios hacia develop
3. Luego debe de coordinar sus pases a certificación, en certificación el pipeline generará la rama release, y debe de ser compartido por el certificador
4. En el pase a producción, con el input de la rama release el pipeline realizará el merge automatico hacia master y creará el nuevo tag en el último commit 
5. Luego del pase cuando se haya instalado la nueva versión, y es necesario realizar un pase de urgencia, se debe de crear una rama hotfix desde la rama master o main
6. Se debe de trabajar bajo esa rama hotfix, y luego coordinar su validación con certificación
7. Cuando pasen por el ambiente de certificación, en el pipeline se debe de seleccionar el check de hotfix e ingresar la rama hotfix
8. El pipeline creará una rama release de la rama ingresada y debe de seguir los pasos ya descritos anteriormente
9. una vez que ya se instaló el hotfix en producción las ramas en desarrollo deben de realizar un pull request para homologar sus cambios con la nueva versión de la rama principal master o main

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/gitflowHotfix.png)

## **6.5. Escenario: Manejo de Multiples Cambios en repositorios Monolitos **[](09_WorkFlow%20DevOps%202.0.md)

Este escenario aplica cuando tengamos multiples cambios de diferentes equipos o mesas y se neceite pasar en conjunto

1. Se debe de crear una rama **feature/integration**
2. Todos los features que se van a uni deben de realizar un pull request hacia la rama feature/integration
3. Una vez finalizado la unificación de cambios, se debe de generar un pull request hacia la rama develop, manteniendo la nomenclatura ya expuesta lineas arriba
4. Pasar por el flujo de certificación  (ya expuesto en escenarios anteriores)
5. Pasar por el flujo de producción (ya expuesto en escenarios anteriores)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/RepositorioMonolitos.png)

# **7. Ejecución de Pipelines por ambiente**[](09_WorkFlow%20DevOps%202.0.md)

## 7.1 Desarrollo: Ejecución por features[](09_WorkFlow%20DevOps%202.0.md)

Para la ejecución y despliegue de un componente en desarrollo usando una rama feature,
se debe de ejecutar de la siguiente manera

1. 

Ingresar al pipeline, luego seleccionar la opción Build With Parameters

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/pipelineParameter.png)

2. 

En la nueva opción que se muestra seleccionar el check Feature branch, y luego ingresar el branch a ejecutar ( esto aplica para todos los pipelines backend y frontend)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/featureBranchDeploy.png)

## 7.2 Desarrollo: Ejecución rama principal develop[](09_WorkFlow%20DevOps%202.0.md)

Para ejecutar el pipeline en desarrollo para que tome la rama principal develop, se debe de realizar los siguientes pasos

1. 

Ingresar al pipeline, luego seleccionar la opción Build With Parameters

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/pipelineParameter.png)

2. 

En la nueva opción que se muestra seleccionar el check Feature branch, y luego ingresar el branch a ejecutar ( esto aplica para todos los pipelines backend y frontend)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/developExecute.png)

## 7.3 Certificación: Ejecución en el ambiente de certificación[](09_WorkFlow%20DevOps%202.0.md)

El certificador de Testing es el responsable de ejecutar el pipeline

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters y luego ejecución

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/ExecuteCertification.png)

## 7.4 Certificación: Ejecución por hotfix en el ambiente de certificación[](09_WorkFlow%20DevOps%202.0.md)

El certificador de Testing es el responsable de ejecutar el pipeline, una vez ejecutado el pipeline por rama hotfix, el pipeline te generará una rama release candidate

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters, 
2. Darle check en HOTFIX_BRANCH
3. Ingresar la rama hotfix con tus cambios
4. Darle click en ejecucion

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/certificacion_hotfix.png)

## 7.5 Producción: Ejecución Despliegue de rama candidate[](09_WorkFlow%20DevOps%202.0.md)

El responsable de ejecutar el pipeline es el operador asignado al pase, este pipeline entregará la rama release candidate generada en certificación
para su instalación en producción

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters, 
2. Ingresar la rama release generada en certificación
3. Dar click en Ejecución

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/productionMainMaster.png)

## 7.6 Producción: Re-Despliegue de una versión en producción[](09_WorkFlow%20DevOps%202.0.md)

El responsable de ejecutar el pipeline, es el operador asignado al pase, este pipeline con la opción de check replay seleccionada, tomará la versión de master o main y realizará la instalación.
Esta opción se puede usar ante una acción de rollback, o por algun incidente de intermitencia los cambios de la rama release se mergearon a mastes o main y la instalación falló

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters, 
2. Seleccionar el check replay
3. Dar click en Ejecución

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/productionReplay.png)

# **9. Flujo de Rollback actualizados**[](09_WorkFlow%20DevOps%202.0.md)

Para la incorporación del workflow 2.0, se realizó un cambio en el flujo de rollback frontend,
por el cual se le brinda el siguiente lineamiento 

[Flujo Rollback Frontend](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/deployment-strategies/rollbackfrontend/)
