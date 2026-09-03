# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Vista General > ¿Que es el CoE DevOps?
**Ruta original:** `Vista General/¿Que es el CoE DevOps.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/overview/what-is-coe-devops/

# CoE Devops

El CoE DevOps (Centro de Excelencia DevOps) es un equipo transversal dentro de la dirección de TI cuya misión principal es liderar guiar y acelerar la adopción de prácticas DevOps en todos los equipos. 

- Define y promueve las mejores prácticas DevOps. 
- Ofrece capacitación, consultoría y soporte técnico. 
- Facilita la creación de frameworks, librerías compartidas y pipelines reutilizables. 
- Evalúa continuamente los indicadores de desempeño DevOps. 

## Misión

Impulsar la transformación digital mediante la implementación eficiente, segura y colaborativa de prácticas DevOps en toda la organización, promoviendo una cultura de automatización, calidad continua y entrega ágil de valor al cliente. 

## Visión

Ser un referente interno de excelencia, habilitando equipos autónomos y resilientes capaces de entregar valor de manera continua, segura y a escala. 

## Objetivos Clave

- Adopción de prácticas DevOps 
- Reducción del tiempo de entrega 
- Calidad y estabilidad 
- Automatización y eficiencia 
- Cultura y colaboración 
- Seguridad integrada (DevSecOps)

---

# SECCION: Lineamiento > Perfilado Herramientas > Perfilado Jenkins
**Ruta original:** `Lineamiento/Perfilado Herramientas/Perfilado Jenkins.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/tools-profile/jenkins-profile/

# Perfilado para la gestión y uso de Jenkins

## Introducción

La siguiente página tiene como objetivo definir y gestionar los distintos niveles de acceso y responsabilidades de los usuarios dentro de la plataforma de integración continua. 

A través del perfilado, se asignan permisos específicos que regulan qué acciones puede realizar cada usuario o grupo, como ejecutar pipelines, administrar configuraciones, visualizar resultados de builds o gestionar credenciales. Esta sección detalla los roles más comunes utilizados en Jenkins, los permisos asociados a cada uno, y las recomendaciones para su correcta aplicación según el tipo de usuario o equipo. 

## Tipo de permisos en Jenkins

### Permisos Globales por rol

**** **** **** **** | Grupo Jenkins | Tipo Permiso | Descripción | Rol |
| --- | --- | --- | --- |
**** | JENKINS_READ | Global Read (Login) | Grupo con permiso global que se asigna a todos los usuarios para que puedan acceder a la herramienta. | Todos |
**** | INGENIERIA | Credentials | Grupo con permiso para que el equipo de Ingeniería pueda gestionar las credenciales en Jenkins | Ingeniería |
**** | ADMIN | Admin | Grupo con permiso de administrador en la herramienta | Equipo AD |

### Permisos Por Proyecto

**** **** **** | Tipo Permiso | Pipeline | Credentials |
| --- | --- | --- |
**** | Read | X | - |
**** | Build | X | - |
**** | Configure | X | - |
**** | Update | - | X |

## 1. PERFILADO SOBRE CARPETAS DE APLICACIONES

Asignación de los permisos de acuerdo con el rol: 

**** **** **** **** **** | Grupo Jenkins | Tipo Permiso | Ambiente | Descripcipon | Rol |
| --- | --- | --- | --- | --- |
**** **** | XXXX_DEVELOP | Build | Desarrollo | Grupo orientado para el perfil Developer y cuente con permisos de ejecución de jobs en desarrollo. | Desarrollador |
**** 
**** | XXXX_LT_VIEW | Read | - Certificación - Producción | Grupo orientado para el perfil LT y cuente con permisos de lectura de logs en certificación y producción. | Líder Técnico |
**** **** | XXXX_LT_WRITE | Build | Desarrollo | Grupo orientado para el perfil LT y cuente con permisos de ejecución de jobs en desarrollo. | Líder Técnico |
**** ****
**** | OPERADOR_PROD_DEVOPS | Build | Producçión | Grupo orientado para el perfil Operador y cuente con permisos de ejecución de jobs en producción. | - Gestor de Operaciones - Gestor de Plataforma |
**** 
**** | CERTIFICADOR_QA | Build | - Desarrollo (Testing) - Certificación | Grupo orientado para el perfil QA y cuente con permisos de ejecución de jobs de pruebas en desarrollo y certificación y desplegar cambios en el ambiente de certificación. | QA |
**** **** | CERTIFICADOR_QAN | Build | Producción (Testing) | Grupo orientado para el perfil QAN y cuente con permisos de ejecución de jobs de pruebas en producción. | QAN |
**** 
****
**** | REVIEWER_OPERATOR | Read | - Certificación - Producción | Grupo orientado para el perfil CAB y cuente con permisos de lectura de logs en certificación y producción. | - Equipo CAB - Equipo CAB Plataforma |

*Donde XXXX es el nombre del aplicativo o team.* 

## 2. PERFILADO SOBRE CARPETAS DE TESTING

Asignación de los permisos de acuerdo con el rol: 

**** **** **** **** **** | Grupo Jenkins | Tipo Permiso | Carpeta | Descripcipon | Rol |
| --- | --- | --- | --- | --- |
**** **** | CERTIFICADOR_QA | Build | Testing | Permiso para que el equipo QA pueda gestionar sus propios repositorios y utilitarios. | QA |
**** **** | CERTIFICADOR_QAN | Build | Testing | Permiso para que el equipo QA pueda gestionar sus propios repositorios y utilitarios. | QAN |

[Previous
              
              
                Perfilado Bitbucket](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/tools-profile/bitbucket-profile/) [Next
              
              
                Formatos - Solicitud de accesos](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/access-request/)

---

# SECCION: Lineamiento > Onboarding Devops > Pipeline creacion de repositorios
**Ruta original:** `Lineamiento/Onboarding Devops/Pipeline creacion de repositorios.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/repository-create/

# Pipeline Creación de Repositorios

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|08/05/2023|Versión inicial|Javier Rengifo|
|2.0|01/06/2023|Inclusión de config server|Javier Rengifo| 

# **Contenido**

- ****[Introducción](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/repository-create/#introducci%C3%B3n) 
- ****[Alcance](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/repository-create/#alcance) 
- ****[Ejecución del Pipeline](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/repository-create/#ejecuci%C3%B3n-del-pipeline)

  - ****[Pasos para ejecutar](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/repository-create/#pasos-para-ejecutar) 

- ****[FAQs](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/repository-create/#faqs) 

# **Introducción**

Un pipeline para la creación de repositorios es una herramienta clave para cualquier equipo. Este activo desarrollado por el equipo de DevOps busca mejorar la eficiencia y la calidad en el desarrollo de software. Este proceso automatizado permite a los desarrolladores y al equipo de operaciones trabajar juntos para crear y gestionar repositorios de código de manera rápida y eficiente, sin errores ni retrasos. 

El pipeline para la creación de repositorios incluye una serie de pasos que van desde la creación inicial del repositorio hasta su configuración y despliegue. Algunas de las tareas que se realizan en este proceso son la creación del repositorio, la configuración de permisos y ramas. 

Con la siguiente integración se puede crear repositorios de manera automatizada y eficiente sobre los proyectos de cada equipo. 

En este documento se describe el proceso de ejecución del Pipeline de Creación de repositorios con la herramienta de CI Jenkins. 

# **Alcance**

- Crear Repositorios en los proyectos para las mesas. 
- Disponible para las mesas y el equipo de DevOps. 

# **Ejecución del Pipeline**

La ubicación del Pipeline es la siguiente: **[mesa]-dev/Bitbucket/repository_create** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/repository-create/repository_create_1.png) 

*Figura 1 - Ubicación pipeline repository_create* 

## **Pasos para ejecutar**

1. Seleccione el pipeline **repositoy_create**. 
2. Seleccione el tipo de repositorio a crear en el dropdown **TIPO**. 
3. Selecciona el Proyecto al que pertenece el repositorio en el dropdown **PROYECTO**. 
4. Escriba un nombre para el repositorio en el campo **REPOSITORIO**. De acuerdo con el "TIPO" seleccionado, el nombre se autocompleta con la nomenclatura definida. 
Si en "TIPO" selecciona "Config Server (CFG), en el campo "REPOSITORIO" solo se debe completar el nombre del team o aplicativo y en automatico se crearan 3 repositorios, uno por cada ambiente. 
*Ejemplo: 
Team o equipo: genesis 
Los repositorios que se crearan son: cfg-genesis-dev, cfg-genesis-cert y cfg-genesis-prod.* 

Haga clic en el espacio sombreado de **URL(s) REPOSITORIO(S)** el mismo que cambiará de acuerdo con la selección del tipo de repositorio escogido a crearse. 
Copie la(s) URL(s) de acuerdo con el tipo para tener un acceso directo a su repositorio recién creado.
5. Hacer clic en **Ejecución**.
6. Ingrese a la opción "Console Output" de la ejecución en curso para ver el detalle y al final de la consola se visualiza el link del repositorio creado. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/repository-create/repository_create_2.png) 

*Figura 2 - Formulario pipeline repository_create* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/repository-create/repository_create_3.png) 

*Figura 3 - Detalle de la ejecución del repository_create* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/repository-create/repository_create_4.png) 

*Figura 4 - Link del repositorio creado al final del registro de la ejecución del pipeline repository_create* 

# **FAQs**

1. ¿Qué pasa si recibo un error 400 al inicio de la ejecución del Pipeline?
R: Puede que el pipeline ya exista, por lo cual debera crear otro o eliminar el existente. 
2. ¿Qué pasa si después de haberse ejecutado el Pipeline no puedo ver el repositorio?
R: Validar en los parámetros ingresados al pipeline, de que se haya seleccionado el proyecto correcto, dado que los permisos se asignan de acuerdo al proyecto seleccionado. 
[Previous
              
              
                Formatos - Solicitud de accesos](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/access-request/) [Next
              
              
                Crear pipelines con el job de Gencli](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/create-pipelines-gencli/)

---

# SECCION: Lineamiento > Estrategia de despliegue > WorkFlow DevOps 2.0
**Ruta original:** `Lineamiento/Estrategia de despliegue/WorkFlow DevOps 2.0.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/deployment-strategy/workflow2/

# WorkFlow DevOps 2.0

El objetivo del siguiente documento está enfocado en mostrar el workflow DevOps 2.0 y como intereactuar con ello para los diferentes ambientes. Este documento mismo está dirigido a los desarrolladores, lideres técnicos, operaciones y demás personas que requieran cononecer e implementar el nuevo workflow devops. 

# **CONTROL DE VERSIONES DEL DOCUMENTO**

# **Contenido**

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

# **1. Introducción**

El objetivo del siguiente documento está enfocado en mostrar el workflow DevOps 2.0 y como intereactuar con ello para los diferentes ambientes. Este documento mismo está dirigido a los desarrolladores, lideres técnicos, operaciones y demás personas que requieran cononecer e implementar el nuevo workflow devops. 

# **2. Alcance**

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

# **3. Versionamiento Semantico**

El versionamiento semántico proporciona una comunicación clara y coherente sobre las actualizaciones de software, lo que facilita la toma de decisiones y garantiza la compatibilidad entre versiones. 

Tanto en las aplicaciones Backend o Frontend se debe de mantener el siguiente versionamiento semantico para el manejo de versiones 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/versionamientoSemantico.png) 

# **4. Nomenclatura Semantica para el manejo de Pull Request**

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/mergePR.png)**** 

# **5. WorkFlow de Trabajo **

## **5.1. WorkFlow de Trabajo Develop **

El flujo de trabajo en desarrollo, tendra los siguientes puntos resaltantes
1. El desarrollador trabajará bajó ramas features y una vez finalizado su HU tiene que realizar un Pull request, teniendo en consideración el versionamiento
semantico y la nomeclatura de pull request
2. El LT será responsable de aprobar el pull request, validando que se respete las nomenclaturas descritas en el punto 1, cuando se realice el merge es necesario que se seleccione el merge de tipo SQUASH para mantener la trazabilidad de cambios en la rama develop
3. Una vez aprobado los cambios, el pipeline se ejecutará automáticamente tomando los cambios de develop, adicional el pipeline te permitirá ejecutar de forma manual de acuerdo a las necesidades de la mesa 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/workflowDevelop.png) 

## **5.2. WorkFlow de Trabajo Certificación **

### **5.2.1. Validaciones previas antes de gestionar mi pase a Certificación **

El pipeline realizará las siguientes validaciones cuando se ejecute el pipeline de certificación
1. El semantic versión de PR sea la correcta
2. El tiolim ingresado se encuentre en un estado diferente a cerrado o done
3. La versión entregada tiene que ser una versión diferente a la que ya existe en producción
4. No exista conflicto entre la rama develop con la rama principal (main o master) 

### **5.2.2. Workflow Certificación **

Se debe de mantener las siguientes recomendaciones para trabajar en certificación
1. Una vez que se haya gestionado el Pase a certificación y compartido todos los documentos necesarios, es responsabilidad del certificador ejecutar el pipeline con los parametros necesarios del pipeline descritos en los documentos (ficha agil o manual de instalación)
2. Una vez ejecutado el pipeline y finalizado su ejecución, el certificador debe de ingresar al log del pipeline ejecutado y obtener la rama release generada automáticamente ( esta rama release se genera desde los cambios que se encuentran en la rama develop)
3. Es responsabilidad del certificador de guardar el release generado en un archivo txt y adjuntarlo en el ticket GDC o ticket de remedy e indicado a que pipeline le corresponde 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/workflowCertificacion.png) 

## **5.3. WorkFlow de Trabajo Producción **

Se debe de mantener las siguientes recomendaciones para trabajar en producción 

1. Luego que se haya coordinado el PaP, es responsabilidad del Operador de turno ejecutar el pipeline de acuerdo a la ficha agil o manual de instalación (ingresar el release a ejecutar) 
2. Una vez ejecutado el pipeline y haya terminado su ejecución, el pipeline automáticamente realizará el merge automático hacia la rama master o main, y procederá en tagear el commit generado con la versión del componente desplegado 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/workflowProduccion.png) 

# **6. Escenarios Git Flow 2.0**

Acontinuación se describen 4 escenarios comunes que pueden manejar con las siguientes recomendaciones y adecuados con el nuevo workflow de trabajo con DevOps 

## **6.1. Escenario: Happy Path **

En un escenario Happy Path se debe de considerar los siguientes puntos
1. El desarrollador debe de trabajar bajo ramas feature y luego realizar el pull request hacia develop
2. El lt aprueba y realiza el merge de los cambios hacia develop
3. Luego debe de coordinar sus pases a certificación, en certificación el pipeline generará la rama release, y debe de ser compartido por el certificador
4. En el pase a producción, con el input de la rama release el pipeline realizará el merge automatico hacia master y creará el nuevo tag en el último commit 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/gitflowDevelop.png) 

## **6.2. Escenario: Trabajos Paralelos **

En un escenario cuando se topen con trabajos en paralelos se recomienda realizar los siguientes puntos 

1. Cuando se tenga trabajos en paralelo bajo un mismo componente, es responsabilidad del LT coordinar con su team, cual coponente debe de pasar a certi y prod 
2. Solo debe de realizar el pull request a devop cuando se tenga la premisa que pasaran a certi y a prod 
3. Una vez que se haya definido el orden de pase, el desarrollador debe de realizar el pull request hacia develop 
4. El lt aprueba y realiza el merge de los cambios hacia develop 
5. Luego debe de coordinar sus pases a certificación, en certificación el pipeline generará la rama release, y debe de ser compartido por el certificador 
6. En el pase a producción, con el input de la rama release el pipeline realizará el merge automatico hacia master y creará el nuevo tag en el último commit 
7. La rama que no se priorizó, es responsabilidad del desarrollador realizar un pull request de los nuevos cambios en la rama master o main 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/gitFlowTrabajosParalelos.png) 

## **6.3. Escenario: Trabajos Priorizados **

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

## **6.4. Escenario: Trabajos Hotfix **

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

## **6.5. Escenario: Manejo de Multiples Cambios en repositorios Monolitos **

Este escenario aplica cuando tengamos multiples cambios de diferentes equipos o mesas y se neceite pasar en conjunto 

1. Se debe de crear una rama **feature/integration** 
2. Todos los features que se van a uni deben de realizar un pull request hacia la rama feature/integration 
3. Una vez finalizado la unificación de cambios, se debe de generar un pull request hacia la rama develop, manteniendo la nomenclatura ya expuesta lineas arriba 
4. Pasar por el flujo de certificación  (ya expuesto en escenarios anteriores) 
5. Pasar por el flujo de producción (ya expuesto en escenarios anteriores) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/RepositorioMonolitos.png) 

# **7. Ejecución de Pipelines por ambiente**

## 7.1 Desarrollo: Ejecución por features

Para la ejecución y despliegue de un componente en desarrollo usando una rama feature,
se debe de ejecutar de la siguiente manera 

1. 

Ingresar al pipeline, luego seleccionar la opción Build With Parameters
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/pipelineParameter.png) 
2. 

En la nueva opción que se muestra seleccionar el check Feature branch, y luego ingresar el branch a ejecutar ( esto aplica para todos los pipelines backend y frontend)
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/featureBranchDeploy.png) 

## 7.2 Desarrollo: Ejecución rama principal develop

Para ejecutar el pipeline en desarrollo para que tome la rama principal develop, se debe de realizar los siguientes pasos 

1. 

Ingresar al pipeline, luego seleccionar la opción Build With Parameters
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/pipelineParameter.png) 
2. 

En la nueva opción que se muestra seleccionar el check Feature branch, y luego ingresar el branch a ejecutar ( esto aplica para todos los pipelines backend y frontend)
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/developExecute.png) 

## 7.3 Certificación: Ejecución en el ambiente de certificación

El certificador de Testing es el responsable de ejecutar el pipeline 

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters y luego ejecución
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/ExecuteCertification.png) 

## 7.4 Certificación: Ejecución por hotfix en el ambiente de certificación

El certificador de Testing es el responsable de ejecutar el pipeline, una vez ejecutado el pipeline por rama hotfix, el pipeline te generará una rama release candidate 

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters, 
2. Darle check en HOTFIX_BRANCH 
3. Ingresar la rama hotfix con tus cambios 
4. Darle click en ejecucion
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/certificacion_hotfix.png) 

## 7.5 Producción: Ejecución Despliegue de rama candidate

El responsable de ejecutar el pipeline es el operador asignado al pase, este pipeline entregará la rama release candidate generada en certificación
para su instalación en producción 

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters, 
2. Ingresar la rama release generada en certificación 
3. Dar click en Ejecución 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/productionMainMaster.png) 

## 7.6 Producción: Re-Despliegue de una versión en producción

El responsable de ejecutar el pipeline, es el operador asignado al pase, este pipeline con la opción de check replay seleccionada, tomará la versión de master o main y realizará la instalación.
Esta opción se puede usar ante una acción de rollback, o por algun incidente de intermitencia los cambios de la rama release se mergearon a mastes o main y la instalación falló 

1. Ingresar al pipeline, luego seleccionar la opción Build With Parameters, 
2. Seleccionar el check replay 
3. Dar click en Ejecución 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/deployment-strategies/bluegreen/productionReplay.png) 

# **9. Flujo de Rollback actualizados**

Para la incorporación del workflow 2.0, se realizó un cambio en el flujo de rollback frontend,
por el cual se le brinda el siguiente lineamiento 

[Flujo Rollback Frontend](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/deployment-strategies/rollbackfrontend/) [Previous
              
              
                Crear pipelines con el job de Gencli](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/onboarding-devops/create-pipelines-gencli/) [Next
              
              
                Despliegue con Blue-Green para Frontend](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/deployment-strategy/blue-green/)

---

# SECCION: Lineamiento > Buenas practicas en Bitbucket > Pipeline Eliminacion de Repositorios
**Ruta original:** `Lineamiento/Buenas practicas en Bitbucket/Pipeline Eliminacion de Repositorios.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/pipeline-repo-delete/

# Pipeline Eliminación de Repositorios

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 30/09/2023 | Versión inicial | Katherine Velásquez |
| ​ |  |  |  |
**** | # Contenido |  |  |  |
****[Introducción](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/pipeline-repo-delete/#introducci%C3%B3n) | - |  |  |  |
****[Alcance](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/pipeline-repo-delete/#alcance) | - |  |  |  |
****[Ejecución del Pipeline](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/pipeline-repo-delete/#ejecuci%C3%B3n-del-pipeline) | - |  |  |  |
****[Pasos para ejecutar](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/pipeline-repo-delete/#pasos-para-ejecutar) | - |  |  |  |
****[FAQs](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/pipeline-repo-delete/#faqs) | - |  |  |  |

# **Introducción**

Un pipeline para la creación de repositorios es una herramienta clave para cualquier equipo. Este activo desarrollado por el equipo de DevOps busca mejorar la eficiencia y la calidad en el desarrollo de software. Este proceso automatizado permite a los desarrolladores y al equipo de operaciones trabajar juntos para eliminar y gestionar repositorios de código de manera rápida y eficiente, sin errores ni retrasos. 

El pipeline para la eliminación de repositorios incluye una serie de pasos que van desde la validación de que el repositorio exista en el proyecto seleccionado hasta su eliminación. 

En este documento se describe el proceso de ejecución del Pipeline de Eliminación de repositorios con la herramienta de CI Jenkins. 

# **Alcance**

- Eliminar Repositorios en los proyectos para las mesas. 
- Disponible para las mesas y el equipo de DevOps. 

# **Ejecución del Pipeline**

La ubicación del Pipeline es la siguiente: **[mesa]-dev/Bitbucket/repository_delete** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/pipeline-repo-delete/repository_delete_1.png) 

*Figura 1 - Ubicación pipeline repository_delete* 

## **Pasos para ejecutar**

1. Seleccione el pipeline **repositoy_delete**. 
2. Selecciona el Proyecto al que pertenece el repositorio en el dropdown **PROYECTO**. 
3. Ingrese el link del repositorio a eliminar en el campo **REPOSITORIO**. El link debe tener el formato *"[https://bitbucket.org/telefonica-peru/mi-repositorio.git](https://bitbucket.org/telefonica-peru/mi-repositorio.git)"* 
4. Hacer clic en **Ejecución**. 
5. Ingrese a la opción "Console Output" de la ejecución en curso para ver el detalle y al final de la consola se visualiza el detalle del repositorio eliminado. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/pipeline-repo-delete/repository_delete_2.png) 

*Figura 2 - Formulario pipeline repository_delete* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/pipeline-repo-delete/repository_delete_3.png) 

*Figura 3 - Detalle de la ejecución del repository_delete* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/pipeline-repo-delete/repository_delete_4.png) 

*Figura 4 - Detalle del repositorio eliminado al final del registro de la ejecución del pipeline repository_delete* 

# **FAQs**

1. ¿Qué pasa si ingreso un repositorio que no se encuentra del proyecto seleccionado?
R: Se mostrará un mensaje de error y el repositorio no se elimina. 
2. ¿Qué pasa si deseo recuperar un repositorio eliminado?
R: Los repositorios eliminados no se pueden recuperar por eso es importante validar la información antes de ejecutar el pipeline. Se recomienda tener un backup local antes de la eliminación. 
[Previous
              
              
                Nomenclatura repositorio (Bitbucket)](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/bb-repo-nom/) [Next
              
              
                Git Revert Commit](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/git-revert-commit/)

---

# SECCION: Lineamiento > Buenas practicas en Bitbucket > Gestion de ramas - Branching Model
**Ruta original:** `Lineamiento/Buenas practicas en Bitbucket/Gestion de ramas - Branching Model.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/branching-model/

# Gestión Ramas: Branching Model

El propósito de este documento es recopilar las diferentes reglas, lineamientos y descripción de activos del CoE de Tecnología para la adopción de DevOps.
Este documento está dirigido a los líderes técnico. 

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/11/2019 | Versión inicial | Christian Rojas |

# 1. Overview Arquitectura DevOps

Esta arquitectura abarca el proceso de DevOps, desde su etapa de control de versiones, contemplando la definición y creación de repositorios, hasta el almacenamiento y desarrollo paralelo, la administración de gestión de ramas. 

# 2. Gestión de Ramas

Para garantizar un proceso de DevOps con la continuidad y calidad esperada, es necesario partir de una estructura de ramas con acuerdos de claros de subidas, merges, tags, del código fuente. En principio la herramienta base para este proceso es el Bitbucket y los acuerdos de trabajo principales están basado en el GitFlow. 

Cada repositorio manejara dos ramas principales con una línea de vida infinita en el tiempo, estas son: master – main y develop. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/branching-model/lineamientos-a-34.PNG) 

## 2.1. Master – Main

- Siempre reflejará el estado actual de producción. 
- Esta rama deberá estar restringida para escritura y eliminación a los usuarios responsables de la rama. 
- Se requiere la activación de la regla para aplicar push force. 
- La incorporación de fuentes deberá ser a través de ramas de release o hotfix. 
- Se requiere el uso de Pull Request aprobado y asociado a un **pase exitoso a producción** para aplicar el merge. 
- Para el merge del Pull Request se requiere que se cumpla las siguientes condiciones: 
- El código compila. 
- Pruebas unitarias satisfactorias. 
- Comprobación de la calidad del código. 
- No existen conflictos de merge. 
- Se tiene la aceptación de los responsables del pase a producción LT. 
- Se requiere taggear el commit del merge del PR siguiendo el versionamiento semántico versión 2. [https://semver.org/](https://semver.org/) 

## 3.2. Develop

- Código estable y comprobado sin funcionalidad o código incompleto. 
- Esta rama deberá estar restringida para escritura y eliminación a los usuarios responsables de la rama. 
- La incorporación de fuentes deberá ser a través de ramas de feature, release o hotfix. 
- Se requiere el uso de Pull Request para aplicar un merge. 
- Para el merge del Pull Request se requiere que se cumpla las siguientes condiciones:

  - El código compila. 
  - Pruebas unitarias satisfactorias. 
  - Comprobación de la calidad del código. 
  - No existen conflictos de merge. 
  - Se tiene el consenso del equipo de desarrollo. 
  - El pull request de aprobación es por parte del LT 

## 3.3. Ramas de Soporte

Cada repositorio va a manejar las ramas de soporte establecidas por GitFlow, estas son: feature, reléase y hotfix. 

### 3.3.1. Feature

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/branching-model/lineamientos-a-35.PNG) 

- Se originan de la rama: **develop**. 
- Deben hacer el merge con la rama: **develop**. 
- El nombre de la rama debe comenzar con el prefijo: **feature/** 
- Su existencia abarca todo el tiempo del desarrollo de la funcionalidad. 
- Para la integración con la rama develop se deberá crear un Pull Request para usando los siguientes pasos:

  - Subir la rama de feature al repositorio remoto. 
  - Hace un squash de commit de la rama con la finalidad que solo quede un commit con todos los cambios o en su defecto el menor número posible 
  - Se solicita el pull request a la rama develop. 
  - Si se cumplen las condiciones se aplica el merge del Pull Request sobre la rama develop. 
  - En el repositorio remoto se elimina la rama del feature 

### 3.3.2. Release/Certificación

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/branching-model/lineamientos-a-36.PNG) 

- El Lt es responsable de crear la rama para un repositorio nuevo. 
- Deben hacer el merge con las ramas: develop y master - main (solo se debe de usar una rama maestra por repositorio). 
- El nombre de la rama debe comenzar con el prefijo: release/ 
- Es importante que la rama develop se encuentre en un estado que casi refleje el estado deseado del nuevo reléase. 
- El nombre de la rama deberá cumplir con las reglas de versionamiento establecidas. 
- Se realizan las pruebas restantes de certificación del reléase para el pase a producción. 
- Para la integración con la rama master-main se deberá crear un Pull Request y ejecutar los siguientes pasos:

  - Subir la rama de release al repositorio remoto. 
  - Se solicita el pull request a la rama master o main. 
  - En caso que se haya producido un cambio en la rama del reléase se solicita el pull request a la rama develop. 
  - Si se cumplen las condiciones se aplica el merge del Pull Request sobre la rama master - main y si existe se hace el merge del Pull Request que va contra la rama develop. 
  - 

En el repositorio remoto se elimina la rama del release. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/branching-model/lineamientos-a-37.PNG) 

# 4. Aseguramiento de Branching Model

Para llevar a cabo el aseguramiento del branching model en los jobs de jenkins,
el valor del ambiente y la rama será seleccionada automaticamente por el pipeline: Los branch se organizan de la siguiente manera: 

- **develop**: ambiente de desarrollo 
- **master o main**: ambiente de producción ( Solo se debe de tener una rama maestra) 
- **certificación** se utilizara una rama de tipo release con la siguiente nomenclatura: **release/certification** 
[Previous
              
              
                Git Revert Commit](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/git-revert-commit/) [Next
              
              
                Flujo despliegue Bitbucket Jenkins](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/bb-jenkins-deploy/)

---

# SECCION: Lineamiento > Buenas practicas en Bitbucket > Flujo despliegue Bitbucket Jenkins
**Ruta original:** `Lineamiento/Buenas practicas en Bitbucket/Flujo despliegue Bitbucket Jenkins.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/bb-jenkins-deploy/

# Flujo despliegue Bitbucket Jenkins

Consideraciones para el desarrollo y despliegue utilizando Bitbucket y Jenkins. 

# Despliegue en el ambiente DESARROLLO

Para trabajar en el ambiente de desarrollo se tienen los siguientes escenarios: 

## # ** Branch FEATURE**

Los equipos de desarrollo pueden trabajar de forma independiente sobre ramas del tipo FEATURE y desplegar el cambio puntual en el ambiente de desarrollo.
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-jenkins-deploy/flujo_feature.png)
Para ello, al ingresar a Jenkins, seleccionar el checkbox "FEATURE_BRANCH" e ingresar el nombre de la rama,
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-jenkins-deploy/pipeline_desarrollo.png) 

Si no selecciona el checkbox, por defecto el pipeline desplegará la versión que se encuentre en la rama "DEVELOP". 

## **Branch DEVELOP**

Una vez que se tengan los cambios listos, estos pasan a la rama "DEVELOP". Para ello, el desarrollador genera una Pull Request que es aprobado y mergeado por el Líder Técnico, y al realizar el merge, de forma automatica se ejecuta el despliegue en el ambiente de desarrollo.
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-jenkins-deploy/flujo_develop.png)

---

# SECCION: Lineamiento > Buenas practicas en SonarQube > Analisis de codigo estatico y pruebas unitarias con el stage CodeQuality
**Ruta original:** `Lineamiento/Buenas practicas en SonarQube/Analisis de codigo estatico y pruebas unitarias con el stage CodeQuality.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices-sonarqube/unit-test-codequality/

# Analisis de codigo estatico y pruebas unitarias con el stage CodeQuality

El propósito de este documento consiste en guiar la configuración del nuevo stage CodeQuality de los pipelines. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran configurar el stage de CodeQuality en los entornos de desarrollo y certificación. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 05/07/2022 | Versión inicial | Hans Farro |
| ​ |  |  |  |
| ## # 1. Propósito |  |  |  |

El propósito de este documento consiste en guiar la configuracion del nuevo stage CodeQuality de los pipelines. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran configurar el stage de CodeQuality en los entornos de desarrollo y certificación. 

## # 2. Requisitos

- Tener un pipeline creado con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/guideline/tool-profiling/onboarding-devops/create-pipelines-gencli.md) 

## # 3. Flujos AS-IS y TO-BE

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

## # 4. Proceso de despliegue en diferentes entornos con CodeQuality

Con el stage de CodeQuality los despliegues en entornos de desarrollo serán opcionales (para configurarlo ver punto 5), pero por defecto serán obligatorios en todos los pipelines de desarrollo. Por otro lado, en entornos de certificación será totalmente obligatorio pasar por el stage de CodeQuality y por entornos de producción no será obligatorio pasar por este stage. 

![Proceso de despliegue en diferentes entornos con CodeQuality](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/ProcesodedespliegueendiferentesentornosconCodeQuality.png) 

## # 5. Configuración

Para activar o desactivar el stage CodeQuality en el ambiente de desarrollo deberá de indicar la propiedad **codequality** en el archivo **devops.properties** dentro del directorio **cfg** de su proyecto. Por ejemplo, si desea desactivarlo puede añadir lo siguiente en las primeas líneas del archivo **devops.properties**. Solo se aceptan valores **true** o **false**.

```
1
2
```

```
# ####################### CI/CD ####################### #
codequality=false

```
|  |  |

Recordar que para los pipelines de ambientes de certificación son obligatorios de pasar por el stage CodeQuality. Por ultimo, se recomienda diseñar y desarrollar las pruebas unitarias conjunto con su equipo, luego revisar que su proyecto cumpla con la cobertura de 75% de analisis que realiza SonarQube.

## # 6. Cobertura de Código

- La cobertura de código está relacionada con las siguientes  reglas del sonar, que influyen en el porcentaje final de cobertura de código 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices-sonarqube/unit-test-codequality/qualityates.png) 

- La cobertura de código de las mesas para los proyectos Frontend o Backend es 75% salvo excepciones 
[Previous
              
              
                Flujo despliegue Bitbucket Jenkins](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/good-practices/bb-jenkins-deploy/) [Next
              
              
                Catalogo de errores Devops](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/jenkins-catalog-error/devops-catalog-error/)

---

# SECCION: Lineamiento > Catalogo de error Jenkins > Catalogo de errores Devops
**Ruta original:** `Lineamiento/Catalogo de error Jenkins/Catalogo de errores Devops.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/jenkins-catalog-error/devops-catalog-error/

# Catalogo De Errores Devops

El propósito de este documento es guiar en la detección de errores durante la ejecución de los pipelines,
esto ayudará en la identificación del error y canalizarlo con el responsable. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y demás personal técnico que necesite identificar un error durante la ejecución de los pipelines de Devops. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 13/07/2023 | Versión inicial | Alexis Huarac |
| 2.0 | 13/07/2023 | Versión actualización 2 | Jose Cortez |

## PROPÓSITO

El propósito de este documento es guiar en la detección de errores durante la ejecución de los pipelines,
esto ayudará en la identificación del error y canalizarlo con el responsable. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y demás personal técnico que necesite identificar un error durante la ejecución de los pipelines de Devops. 

## 1.   Frontend:

### 1.1 Escenario: Servicio inestable de Bitbucket

#### 1.1.1 Responsable: Servicio externo Atlasian

#### 1.1.2 Detalle: Este error es por latencia e inestabilidad en los servicios de Bitbucket

#### 1.1.3 Error:

```
1
2
3
```

```
parse error: Invalid numeric literal at line 1, column 5
curl: no URL specified!
curl: try 'curl --help' or 'curl --manual' for more information

```
|  |  |

### 1.2 Escenario: Configuración errónea en el devops.properties para despliegue en blobStorage

#### 1.2.1 Responsable: LT

#### 1.2.2 Lineamiento: [lineamiento pipeline frontend](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/pipeline-frontend/)

#### 1.2.3 Error:

```
1
2
3
4
5
```

```
z cdn endpoint purge -g RG-berserkers-dev -n scberserkerswebditodevendpointcdnendpointcdn --profile-name scberserkerswebditodevendpointcdnprofilecdn --no-wait --content-paths / /index.html

ERROR: (ResourceNotFound) The Resource 'Microsoft.Cdn/profiles/scberserkerswebditodevendpointcdnprofilecdn/endpoints/scberserkerswebditodevendpointcdnendpointcdn' under resource group 'RG-berserkers-dev' was not found. For more details please go to https://aka.ms/ARMResourceNotFoundFix
Code: ResourceNotFound
Message: The Resource 'Microsoft.Cdn/profiles/scberserkerswebditodevendpointcdnprofilecdn/endpoints/scberserkerswebditodevendpointcdnendpointcdn' under resource group 'RG-berserkers-dev' was not found. For more details please go to https://aka.ms/ARMResourceNotFoundFix

```
|  |  |

#### 1.2.5 Error 2:

```
1
2
3
```

```
az cdn endpoint purge -g RG-berserkers-dev -n nullendpointcdn --profile-name nullprofilecdn --no-wait --content-paths / /index.html
ERROR: (ResourceNotFound) The Resource 'Microsoft.Cdn/profiles/nullprofilecdn/endpoints/nullendpointcdn' under resource group 'RG-berserkers-dev' was not found. For more details please go to https://aka.ms/ARMResourceNotFoundFix
Code: ResourceNotFound

```
|  |  |

### 1.3 Escenario: Credencial de BlobStorage no registrada Correctamente

#### 1.3.1 Responsable: Ingenieria u Operaciones

#### 1.3.2 Detalle: Este error es por que no se configuró correctamente la cadena de conexión del blobstorage

#### 1.3.3 Error:

```
1
2
```

```
az storage blob upload-batch --account-name ng-fesimple-webconvergente --connection-string **** -s ./dist -d $web –overwrite
ERROR: Invalid connection string: ****, err detail: Connection string missing required connection details.

```
|  |  |

### 1.4 Escenario: Problemas de compatibilidad entre sus depedencias

#### 1.4.1 Responsable: LT

#### 1.4.2 Detalle: Este error pasa cuando la mesa esta utilizando dependencias que no son compatibles con la version de node establecida o acordada, corrija este error por dependencias y vuelva a ejecutar el pipeline .

#### 1.4.3 Error:

```
1
2
3
4
5
6
7
```

```
npm WARN notsup Not compatible with your version of node/npm: @stencil/core@2.22.3

npm ERR! Unexpected end of JSON input while parsing near '...7e9f.0.tgz",
npm ERR!         '

npm ERR! A complete log of this run can be found in:
npm ERR!     /root/.npm/_logs/2023-07-15T04_47_55_397Z-debug.log

```
|  |  |

### 1.5 Escenario: Error de código, no existe variable

#### 1.5.1 Responsable: LT

#### 1.5.2 Detalle: Este error pasa cuando la mesa intenta realizar un despliegue pero hay errores en el código.

#### 1.5.3 Error:

```
1
2
3
4
```

```
ERROR in src/app/business/flows/home-page-flow/commons/components/home-page-step03/common/services/http/open-debt.service.ts:133:28 - error TS2339: Property 'serviceId' does not exist on type 'OpenDebtService'.

133         'UNICA-ServiceId': this.serviceId,
                                    ~~~~~~~~~

```
|  |  |

## 2.   Backend:

### 2.1 Escenario: Latencia con AZURE ACR en el stage Package

#### 2.1.1 Responsable: Servicio externo Azure

#### 2.1.2 Detalle: Este error es por latencia en el servicio del componente de azure acr, se debe de esperar unos minutos y volver a desplegar

#### 2.1.3 Error 1:

```
1
2
3
```

```
Get "https://registry-1.docker.io/v2/": net/http: request canceled while waiting for connection (Client.Timeout exceeded while awaiting headers)
2023/06/21 03:28:20 Container failed during run: build. No retries remaining.
failed to run step ID: build: exit status 1

```
|  |  |

#### 2.1.4 Error 2:

```
1
2
3
4
```

```
wget: bad address 'aka.ms'
The command '/bin/sh -c wget -nv -O jdk.tar.gz https://aka.ms/download-jdk/microsoft-jdk-11-alpine-x64.tar.gz &&     mkdir $JAVA_HOME &&     tar xf jdk.tar.gz -C $JAVA_HOME --strip-components 1 --no-same-owner' returned a non-zero code: 1
2023/06/14 03:48:03 Container failed during run: build. No retries remaining.
failed to run step ID: build: exit status 1

```
|  |  |

### 2.2 Escenario: La mesa intenta pasar a prod una versión no existente en certificación

#### 2.2.1 Responsable: LT

#### 2.2.2 Detalle: Este error es porque la mesa no hizo el despliegue de esa versión del artefacto en certificación, se debe hacer el despliegue en certificación y luego desplegar a producción.

#### 2.2.3 Error:

```
1
2
3
```

```
05:50:21 [ABORT] MavenPromote:63 process(): No se encontró el artefacto pushnotificationadmin-0.2.50.jar en el repositorio convergente-mvn-cert-local
[Pipeline] 
Found 0 artifacts.

```
|  |  |

### 2.3 Escenario: La mesa intenta ejecutar un pipeline de otra mesa o que no existe

#### 2.3.1 Responsable: LT

#### 2.3.2 Detalle: Este error es porque la mesa colocó el nombre de un pipeline de otra mesa o que no existe, debe de asegurarse de colocar el pipeline de su mesa y que éste exista

#### 2.3.3 Error:

```
1
2
3
4
5
6
7
```

```
Also:   org.jenkinsci.plugins.workflow.actions.ErrorAction$ErrorId: 0afe78e3-0dd7-4abf-ab30-c32ae1897e4c
java.lang.Exception: Pipeline not found
    at com.genesis.services.JenkinsService.getPipeline(JenkinsService.groovy:141)
    at com.genesis.steps.tools.MigrationJdk8Jdk11.run(MigrationJdk8Jdk11.groovy:43)
    at com.genesis.process.FlowAbstract.runStep(FlowAbstract.groovy:197)
    at ___cps.transform___(Native Method)
    at java.base/jdk.internal.reflect.GeneratedConstructorAccessor22797.newInstance(Unknown Source)

```
|  |  |

### 2.4 Escenario: Despliegue con el cluster de Kubernetes apagado

#### 2.4.1 Responsable: LT

#### 2.4.2 Detalle: Este error es porque la mesa intenta ejecutar un pase en este caso a prod con el cluster de kubernetes apagado, para que el pase sea exitoso el cluster debe estar encendido.

#### 2.4.3 Error:

```
1
2
```

```
TASK [values : install release helm] *******************************************
fatal: [localhost]: FAILED! => {"changed": true, "cmd": "helm install -n disney ms-disney-config-server ../java-micro-service\n", "delta": "0:00:00.157550", "end": "2023-06-01 22:15:12.480570", "msg": "non-zero return code", "rc": 1, "start": "2023-06-01 22:15:12.323020", "stderr": "Error: INSTALLATION FAILED: Kubernetes cluster unreachable: Get \"https://aks-disney-rg-disney-prod-c6a127-afc287ja.hcp.eastus2.azmk8s.io:443/version\": dial tcp: lookup aks-disney-rg-disney-prod-c6a127-afc287ja.hcp.eastus2.azmk8s.io on 10.100.0.10:53: no such host", "stderr_lines": ["Error: INSTALLATION FAILED: Kubernetes cluster unreachable: Get \"https://aks-disney-rg-disney-prod-c6a127-afc287ja.hcp.eastus2.azmk8s.io:443/version\": dial tcp: lookup aks-disney-rg-disney-prod-c6a127-afc287ja.hcp.eastus2.azmk8s.io on 10.100.0.10:53: no such host"], "stdout": "", "stdout_lines": []}

```
|  |  |

### 2.5 Escenario: Intermitencia con el function

#### 2.5.1 Responsable: LT

#### 2.5.2 Detalle: Este error es porque la mesa intenta desplegar un pipeline function y el function esta itermitente.

#### 2.5.3 Error 1:

```
1
2
3
```

```
Cannot contact genesisDeployLTS-000tnfw8y1cy5: hudson.remoting.ChannelClosedException: Channel "hudson.remoting.Channel@35f46a54:genesisDeployLTS-000tnfw8y1cy5": Remote call on genesisDeployLTS-000tnfw8y1cy5 failed. The channel is closing down or has closed down
Agent genesisDeployLTS-000tnfw8y1cy5 was deleted; cancelling node body
Could not connect to genesisDeployLTS-000tnfw8y1cy5 to send interrupt signal to process

```
|  |  |

#### 2.5.4 Error 2:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
```

```
Agent was removed
Also:   hudson.model.Computer$TerminationRequest: Termination requested at Fri Jan 13 02:53:43 PET 2023 by Thread[DockerContainerWatchdog Asynchronous Periodic Work thread,5,main] [id=506527]
        at hudson.model.Computer.recordTermination(Computer.java:227)
        at hudson.model.Computer.disconnect(Computer.java:491)
        at hudson.slaves.SlaveComputer.disconnect(SlaveComputer.java:757)
        at jenkins.model.Nodes$6.run(Nodes.java:268)
        at hudson.model.Queue._withLock(Queue.java:1398)
        at hudson.model.Queue.withLock(Queue.java:1275)
        at jenkins.model.Nodes.removeNode(Nodes.java:262)
        at jenkins.model.Jenkins.removeNode(Jenkins.java:2165)
        at com.nirima.jenkins.plugins.docker.DockerContainerWatchdog.removeNode(DockerContainerWatchdog.java:98)
        at com.nirima.jenkins.plugins.docker.DockerContainerWatchdog.cleanUpSuperfluousComputer(DockerContainerWatchdog.java:501)
        at com.nirima.jenkins.plugins.docker.DockerContainerWatchdog.execute(DockerContainerWatchdog.java:154)
        at hudson.model.AsyncPeriodicWork.lambda$doRun$0(AsyncPeriodicWork.java:100)
java.io.IOException: Unable to create live FilePath for genesisDeployLTS-000tnfw8y1cy5
    at org.jenkinsci.plugins.workflow.support.steps.FilePathDynamicContext.get(FilePathDynamicContext.java:64)
    at org.jenkinsci.plugins.workflow.support.steps.FilePathDynamicContext.get(FilePathDynamicContext.java:47)
    at org.jenkinsci.plugins.workflow.steps.DynamicContext$Typed.get(DynamicContext.java:94)
    at org.jenkinsci.plugins.workflow.cps.ContextVariableSet.get(ContextVariableSet.java:139)
    at org.jenkinsci.plugins.workflow.cps.CpsThread.getContextVariable(CpsThread.java:135)
    at org.jenkinsci.plugins.workflow.cps.CpsStepContext.doGet(CpsStepContext.java:297)
    at org.jenkinsci.plugins.workflow.cps.CpsBodySubContext.doGet(CpsBodySubContext.java:88)
    at org.jenkinsci.plugins.workflow.support.DefaultStepContext.get(DefaultStepContext.java:75)
    at org.jenkinsci.plugins.credentialsbinding.impl.BindingStep$Callback.finished(BindingStep.java:258)
    at org.jenkinsci.plugins.credentialsbinding.impl.BindingStep$Execution2$Callback2.finished(BindingStep.java:163)
    at org.jenkinsci.plugins.workflow.steps.GeneralNonBlockingStepExecution$TailCall.lambda$onFailure$1(GeneralNonBlockingStepExecution.java:156)
    at org.jenkinsci.plugins.workflow.steps.GeneralNonBlockingStepExecution.lambda$run$0(GeneralNonBlockingStepExecution.java:77)
    at java.util.concurrent.Executors$RunnableAdapter.call(Executors.java:511)
    at java.util.concurrent.FutureTask.run(FutureTask.java:266)
    at java.util.concurrent.ThreadPoolExecutor.runWorker(ThreadPoolExecutor.java:1149)
    at java.util.concurrent.ThreadPoolExecutor$Worker.run(ThreadPoolExecutor.java:624)
    at java.lang.Thread.run(Thread.java:748)

```
|  |  |

### 2.6 Escenario: EL archivo del proyecto no esta bien configurado

#### 2.6.1 Responsable: LT

#### 2.6.2 Detalle: Para el despliegue a calidad o producción el archivo pom de su proyecto debe estar configurado segun los lineamientos establecidos, en este caso el versionado debe debe terner el formato X.X.X ejemplo 1.0.0

#### 2.6.3 Error:

```
1
2
```

```
ERROR: En el ambiente PROD la versión de su proyecto (1.1.0-SNAPSHOT) debe tener el formato: X.X.X
Finished: FAILURE

```
|  |  |

### 2.7 Escenario: No se tiene la rama master o main creada en el repositorio

#### 2.7.1 Responsable: LT

#### 2.7.2 Detalle: El despliegue falló porque no existía la rama master o main en el repositorio del proyecto, para soluconarlo se debe crear la rama y volver a desplegar.

#### 2.7.3 Error:

```
1
2
3
4
5
6
7
```

```
01:40:44  ABORT  deliveryPipeline:53 call(): No se pudo obtener la rama por defecto del repositorio fn-mimovistar-pagoprogramado, vuelva a intentarlo.
[Pipeline] 

[Pipeline] // ansiColor
[Pipeline] End of Pipeline
ERROR: No se pudo obtener la rama por defecto del repositorio fn-mimovistar-pagoprogramado, vuelva a intentarlo.
Finished: ABORTED

```
|  |  |

### 2.8 Escenario: Conflicto con su versión de csproj del proyecto function con netcore

#### 2.8.1 Responsable: LT

#### 2.8.2 Detalle: Este error pasó por un conflicto de version del proyecto function con netcore, pero ya solucionó por lo que ya se despliega con normalidad.

#### 2.8.3 Error:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
```

```
org.xml.sax.SAXParseException; lineNumber: 1; columnNumber: 1; Content is not allowed in prolog.
    at com.sun.org.apache.xerces.internal.parsers.AbstractSAXParser.parse(AbstractSAXParser.java:1239)
    at com.sun.org.apache.xerces.internal.jaxp.SAXParserImpl$JAXPSAXParser.parse(SAXParserImpl.java:643)
    at groovy.util.XmlParser.parse(XmlParser.java:250)
    at groovy.util.XmlParser.parseText(XmlParser.java:283)
    at sun.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
    at sun.reflect.NativeMethodAccessorImpl.invoke(NativeMethodAccessorImpl.java:62)
    at sun.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:43)
    at java.lang.reflect.Method.invoke(Method.java:498)
    at org.codehaus.groovy.reflection.CachedMethod.invoke(CachedMethod.java:93)

```
|  |  |

### 2.9 Escenario: EL repositorio no tiene las plantillas base de cfg

#### 2.9.1 Responsable: LT

#### 2.9.2 Detalle: Este error es debidó a que la mesa no agregó la plantilla base cfg en el repositorio del proyecto, se debe agregar, configurar debidamente y volver a desplegar

#### 2.9.3 Error 1:

```
1
```

```
05:26:11 [WARN] FlowAbstract:303 loadProperties(): No se encontro el archivo de configuracion

```
|  |  |

#### 2.9.4 Error 2:

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
Also:   org.jenkinsci.plugins.workflow.actions.ErrorAction$ErrorId: 3b2852c0-00a3-4851-8907-3dcd45262151
java.lang.NullPointerException: Cannot invoke method contains() on null object
    at org.codehaus.groovy.runtime.NullObject.invokeMethod(NullObject.java:91)
    at org.codehaus.groovy.runtime.callsite.PogoMetaClassSite.call(PogoMetaClassSite.java:47)
    at org.codehaus.groovy.runtime.callsite.CallSiteArray.defaultCall(CallSiteArray.java:47)
    at org.codehaus.groovy.runtime.callsite.NullCallSite.call(NullCallSite.java:34)
    at org.codehaus.groovy.runtime.callsite.CallSiteArray.defaultCall(CallSiteArray.java:47)
    at org.codehaus.groovy.runtime.callsite.AbstractCallSite.call(AbstractCallSite.java:116)
    at com.cloudbees.groovy.cps.sandbox.DefaultInvoker.methodCall(DefaultInvoker.java:20)
    at com.genesis.process.FlowAbstract.hasStage(FlowAbstract.groovy:79)
    at backendLibPipeline_docker.call(backendLibPipeline_docker.groovy:51)
    at 

```
|  |  |

### 2.10    Escenario: Intermitencia con el acr

#### 2.10.1 Responsable: LT

#### 2.10.2 Detalle: Este error es debidó a una itermitencia con el acr, vuelva a ejecutar el pipeline por segunda vez.

#### 2.10.3 Error:

```
1
```

```
java.lang.Exception: Error occurred while downloading securityb2c-mvn-prod-local/com/tdp/ms/azadbtocmail/0.1.45/azadbtocmail-0.1.45.jar, please refer to logs for more information

```
|  |  |

### 2.11    Escenario: Despliegue de un microservicio con newrelick, pero sin tener new relick configurado

#### 2.11.1 Responsable: LT

#### 2.11.2 Detalle: Este error pasa cuando la mesa intenta realizar un despliegue con newrelik, pero este no esta debidamente configurado en la plantilla cfg.

#### 2.11.3 Error:

```
1
2
```

```
Also:   org.jenkinsci.plugins.workflow.actions.ErrorAction$ErrorId: 1192477a-2df1-4184-a9c7-26850b0ea15c
java.lang.Exception: El config server ms-securityb2c-config-server no tiene la variable de entorno NEW_RELIC_LICENSE_KEY, debe volver a desplegar el config server con la configuracion de la variable de entorno NEW_RELIC_LICENSE_KEY

```
|  |  |

### 2.12    Escenario: Timeout al ejecutar el pipeline de actualización de secretos

#### 2.12.1 Responsable: LT

#### 2.12.2 Detalle: Este error pasa cuando se intenta actualizar los secretos y hay una latencia superior a lo permitido. En este caso vuelva a ejecutar el pipeline

#### 2.12.3 Error:

```
1
2
3
4
5
6
7
```

```
Descargar archivo de secretos: https://devopstdp.eastus2.cloudapp.azure.com/job/simcard_prod/job/Tools/job/kv-secrets-update/1/artifact/master/secretos.properties
[Pipeline] timeout
Timeout set to expire in 10 min
[Pipeline] 
[Pipeline] input
Input requested
Cancelling nested steps due to timeout

```
|  |  |

### 2.13    Escenario: No crearon correctamente el pipeline

#### 2.13.1 Responsable: LT

#### 2.13.2 Detalle: Este error pasa cuando la mesa no crea correctamente el pipeline (quita o agrega parametros), para solucionar esto debe de configurar su pipeline correctamente (revisar pipelines similares).

#### 2.13.3 Error:

```
1
2
3
4
5
6
```

```
Cloning the remote Git repository
ERROR: Error cloning remote repo 'origin'
hudson.plugins.git.GitException: Command "git fetch --tags --force --progress -- https://bitbucket.org/telefonica-peru/ms-cn-visor-omnicanal-trouble-ticketing.git +refs/heads/*:refs/remotes/origin/*" returned status code 128:
stdout: 
stderr: fatal: not a git repository (or any parent up to mount point /home)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).

```
|  |  |

## 3.   APIS:

### 3.1 Escenario: Tag existente en despliegue de apis

#### 3.1.1 Responsable: LT de la mesa

#### 3.1.2 Detalle: Este error hace referencia a que se está volviendo a desplegar una api con la misma versión con la cual ya fué ejecutada en producción, se tiene que subir la versión de la api desde el ambiente de desarrollo para mantener los ambiente homologados

#### 3.1.3 Error :

```
1
2
```

```
git tag 1.0.0
        fatal: tag '1.0.0' already exists

```
|  |  |

### 3.2 Escenario: Conflicto al realizar merge automático

#### 3.2.1 Responsable: LT de la mesa

#### 3.2.2 Detalle: Este error es por que la rama con la cual se desarrolló el entregable no está alineada con la rama principal, actualizar su rama de desarrollo alineado a su rama principal

#### 3.2.3 Error :

```
1
2
3
```

```
git merge --no-ff -m Merge branch 'release/1.0.0-rc.2+b4ac004' into 'main' for release 'RC-1.0.0-CERT-20230706000947' origin/release/1.0.0-rc.2+b4ac004
    CONFLICT (modify/delete): readme.md deleted in origin/release/1.0.0-rc.2+b4ac004 and modified in HEAD. Version HEAD of readme.md left in tree.
    Automatic merge failed; fix conflicts and then commit the result.

```
|  |  |

---

# SECCION: Lineamiento > Catalogo de error Jenkins > Resolucion de problemas en pases a produccion
**Ruta original:** `Lineamiento/Catalogo de error Jenkins/Resolucion de problemas en pases a produccion.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/jenkins-catalog-error/troubleshooting-prod/

# Resolución de problemas en pases a producción

Cuando el despliegue de un pipeline falla puede darse por dos motivos, inadecuada configuración antes del despliegue de un pipeline o un error del propio pipeline. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|06/01/2023|Versión inicial|Hans Farro|
​ 

Cuando el despliegue de un pipeline falla puede darse por dos motivos, inadecuada configuración antes del despliegue de un pipeline o un error del propio pipeline.
Bajo esta premisa surgen dos preguntas: 

## 1. ¿Cuándo se considera que es un error del pipeline?

Se considera un error del pipeline cuando el log nos advierte de un error relacionado con la red de Jenkins y los nodos esclavos o que un comando no se ejecutó correctamente debido a Jenkins.
Ejemplo 1: El siguiente log nos muestra la ejecución de un comando de Git para clonar un repositorio genérico de Charts de Helm, este error sucede por la conectividad con los nodos esclavos que se encuentran desconectado. Para solucionarlo se debe volver a ejecutar el pipeline, tener en cuenta que esto no afecta en el despliegue del microservicio ya que hasta este punto no se ha desplegado el microservicio. 

![New resolucion 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion1new.png) 

Ejemplo 2: El siguiente log nos muestra que la creación de la imagen de un microservicio que falla en ubicar el archivo JAR, esto debido a que en pasos anteriores no se descargo este archivo. Para solucionarlo debemos volver a ejecutar el pipeline para que descargue el archivo y se supere el error. 

![New resolucion 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion2new.png) 

El siguiente log nos muestra un error al ubicar un archivo ZIP para subirlo a la función de Azure, esto debido a que en pasos anteriores no se descargó este archivo. Para solucionarlo debemos volver a ejecutar el pipeline para que descargue el archivo y se supere el error. 

![New resolucion 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion3new.png) 

Ejemplo 3: El siguiente log “java.io.IOException: Unexpected termination of the channel” es un error muy común y se debe a que los nodos esclavos se encuentran deshabilitados por una intermitencia de conectividad con el nodo maestro de Jenkins. Para solucionarlo debemos volver a ejecutar el pipeline, tener en cuenta que esto no afecta en el despliegue del microservicio ya que hasta este punto no se ha desplegado. 

![New resolucion 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion4new.png) 

## 2. ¿Cuándo es un error por configuración del pipeline ejecutado?

Se considera un error por la configuración del pipeline por los siguientes escenarios:
Escenario 1: La rama master o main no existe en repositorio.
Descripción: No se encuentra ni la rama main o master, lo que impide el pase a producción por no contar con algunas de esas dos ramas. Por ello, se debe crear una rama master o main a partir de la rama release/certificacion y validar que estén modificados los parámetros de producción.
Responsable de configuración: El Líder técnico debe asegurarse de que en un escenario de pase a producción se cuente con la rama master o main en el repositorio de Bitbucket. 

![New resolucion 5](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion5new.png) 

Escenario 2: Falla la instalación del release del microservicio por el nombre 
Descripción: El release del microservicio a instalar se encuentra creado en el clúster, por consiguiente, la instalación del reléase fallará.
Responsable de configuración: Antes del despliegue del microservicio, el operador debe asegurarse que el microservicio no está instalado como un reléase de Helm para que el siguiente despliegue instale la nueva version del microservicio. 

![New resolucion 6](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion6new.png) 

Escenario 3: El repositorio no puede tener 2 ramas maestras
Descripción: El repositorio de Bitbucket del proyecto tiene la rama master y main, esto no cumple con el requisito para el despliegue en producción ya que se necesita solo una de estas dos ramas.
Responsable de configuración: El Líder técnico de la mesa deber asegurar que en un pase a producción solo exista una rama principal ya sea main o master. 

![New resolucion 7](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion7new.png) 

Escenario 4: Definición de recursos personalizados (CRD) de Kubernetes no instalados correctamente en el clúster 

Descripción: El siguiente log nos muestra que la instalación del reléase del microservicio falló en crear un recurso de tipo SecretProviderClass con la version v1, el cual es usado por los microservicios de tipo config server.
Responsable de configuración: El operador debe asegurar que el clúster de Kubernetes tenga instalado el Secrets Store CSI Driver el cual debe estar en la version v1. De acuerdo con lo que se encuentre en el cluster se tienen dos opciones: se reinstala el driver o si se encuentra instalado se puede actualizar a una version v1. 
[https://learn.microsoft.com/es-es/azure/aks/hybrid/secrets-store-csi-driver](https://learn.microsoft.com/es-es/azure/aks/hybrid/secrets-store-csi-driver) 

INSTALLATION FAILED: unable to build kubernetes objects from release manifest: unable to recognize, no matches for kind "SecretProviderClass" in version "secrets-store.csi.x-k8s.io/v1" 

![New resolucion 8](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion8new.png) [Previous
              
              
                Catalogo de errores Devops](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/jenkins-catalog-error/devops-catalog-error/) [Next
              
              
                Nomenclatura Credenciales Jenkins](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/credential-nom-jenkins/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Nomenclatura Credenciales Jenkins
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Nomenclatura Credenciales Jenkins.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/credential-nom-jenkins/

# Nomenclatura Credenciales Jenkins

Fecha: 22-08-2023 17:25 

En el siguiente documento se detalla la nomenclatura establecida para el registro de credenciales en Jenkins, el cual esta dirigido a Líderes Técnicos, equipo de Ingenieria y Operaciones. 

# Nomenclatura ID de credenciales en Jenkins

Para registrar credenciales en Jenkins, se debe seguir el siguiente estandar por tipo de credencial:
|Tipo de credencial|Nomenclatura ID credencial|Leyenda|Descripción|
|-|-|-|-|
|Azure Service Principal|azure-oauth-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Service Principal para la generación del TOKEN para el consumo por Oauth de las API|
|Azure Service Principal|azure-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Service Principal para el despliegue en la suscripción de Azure|
|Azure Service Principal|azure-kv-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Service Principal para el despliegue de Config Server y manejo de credenciales (lectura/escritura) en Key Vault|
|Username with Password|azure-webapps-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Usuario y contraseña para despliegue de aplicación front en Service Principal *(Deprecado)*|
|Secret Test|azure-blob-[TEAM]-[ENTORNO]|[TEAM] = Aplicación  [ENTORNO] = Ambiente|Credencial del tipo texto para despliegue de aplicación front en Blob Storage + CDN|

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Frontend > Configuracion de propiedades DevOps
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Frontend/Configuracion de propiedades DevOps.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/config-devops-prop/

# FrontEnd: Configuración Devops properties

El propósito de este documento es guiar en la configuración del archivo devops.properties para los proyectos FrontEnd
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que necesite hacer uso del pipeline de tipo FrontEnd 

## 1. Configuración base

### 1.1 Propósito

El propósito de este documento es guiar en la configuración y ejecución de los pipelines FrontEnd.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo FrontEnd. 

### 1.2. Stage Token

El stage Token permite definir una cadena para la autorización segura de una API de modo estandar y simple. Este token nos permitirá consumir el endpoint de autorización que esta publicado en Azure API Management. Este stage es utilizado solo para despliegues de Frontend. 

```
1
2
```

```
#Token
dev.stages.token.type=tokeno

```
|  |  |

### 1.3. Stage Prepare

Este stage es solamente utilizado para despligues de Frontend y permite realizar la descarga e instalación de los paquetes y los paquetes de los que estos dependen, basado en la definición encontrada en el archivo package.json (aplicaciones en Angular y React). Estos paquetes son descargados a un nuevo directorio denominado node_modules. 

```
1
2
3
4
```

```
# Prepare
dev.stages.prepare.type=node
dev.stages.prepare.command=npm i --audit=false --package-lock=false
dev.stages.prepare.repository=genesis-npm-dev

```
|  |  |

Ejemplo de configuración para una aplicación en Angular

## 2. Despliegue en Blob Storage

El archivo devops.properties debe de tener la siguiente configuración para desplegar en blobstorage 

```
1
2
3
4
```

```
# Delivery
 {ambiente}.stages.delivery.type=azure_blob
{ambiente}.stages.delivery.source=dist
{ambiente}.stages.delivery.blobstorage=scgenesiswebdev

```
|  |  |

Nota: Configuracion referencial

## 3. Configuración nuevo Front Door

### 3.1. Propósito

Con el objetivo de mejorar la entrega de recursos estáticos y garantizar una distribución eficiente a través de Azure Front Door, se han definido cambios específicos en los despliegues de Frontend. Estos cambios incluyen la actualización del archivo de configuración `devops.properties` para implementación de un comando para purgar la caché del CDN durante el proceso de despliegue de un Azure Front Door Profile Standard. 

A continuación se describe detalladamente los pasos necesarios para realizar estos ajustes y asegurar que los recursos estáticos se sirvan correctamente a través de Azure Front Door. 

### 3.2. Actualización del flag new frontdoor en el archivo `devops.properties`

Agrega las siguientes líneas al archivo `devops.properties`: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
#########################################
# Development
#########################################
# Delivery
dev.stages.delivery.frontdoor=true

#########################################
# Certification
#########################################
# Delivery
cert.stages.delivery.frontdoor=true

#########################################
# Production
#########################################
# Delivery
prod.stages.delivery.frontdoor=true

```
|  |  |

### 3.3. Comando para purgar la caché

Durante el stage de Delivery en el pipeline de Jenkins del Frontend, es necesario purgar la caché de Azure Front Door para garantizar que los usuarios reciban la versión más reciente de los recursos estáticos. Esto es especialmente importante después de realizar actualizaciones en los artefactos del proyecto. 

Al realizar la configuracion del [paso 1](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/config-devops-prop/#1-actualizaci%C3%B3n-del-archivo-devopsproperties)
automaticamente veremos reflejado en los pasos que realiza Jenkins un nuevo comando el cual hará un purga del cache: 

```
1
2
```

```
# Ejemplo:
az afd endpoint purge --resource-group RG-team-env --profile-name fd-team-env --endpoint-name scteamidentifierenv --content-paths /*

```
|  |  |

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Frontend > Pipeline Frontend
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Frontend/Pipeline Frontend.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/pipeline-frontend/

# Pipeline FrontEnd

## 1. Propósito

El propósito de este documento es guiar en la configuración y ejecución de los pipelines FrontEnd.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo FrontEnd 

## 2. Requisitos

- Accesos a bitbucket para la actualización de fuentes 
- Accesos a la Heramienta Devops: Jenkins 

## 3. Alcance de funcionalidades

### Se debe tener como guía la configuración base de proyectos Frontend: [Lineamiento FrontEnd: Configuración de proyectos FrontEnd](https://backstage.genesiswebapps.net/catalog/default/component/frontend/docs/guideline/general-guid/)

## 4. Configuraciones previas

Para realizar los despliegues a blobstorage, se necesita coordinar con el equipo de **Ingeniería** el registro de las siguientes credenciales. 

- **Blob Storage:** Crear credencial en Jenkins de tipo Secret Text para registrar el connection string del Access Key del storage account para conectarse al Blob Storage

* azure-blob-[team]-[deploy_key]-dev
  * azure-blob-[team]-[deploy_key]-cert
  * azure-blob-[team]-[deploy_key]-prod 

Ejemplo:
  * azure-blob-genesis-designsystemWeb-dev
  * azure-blob-genesis-designsystemWeb-cert
  * azure-blob-genesis-designsystemWeb-prod 

```
1
```

```
Nota: El nombre **deploy_key**  es el valor del parametro -d que se utilizó por linea de comandos al momento de crear su job con gencli, esto se especificó en el modelo operativo **[Crear Job tipo FrontEnd con gencli](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/tool-profiling/onboarding-devops/create-pipelines-gencli/)**

```
|  |  |

## 5 . Ejecución de pipeline

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-frontend/pipelineFrontEnd.png)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Frontend > Pipeline despliegue Web Publica
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Frontend/Pipeline despliegue Web Publica.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/

# Pipeline despliegue Webpublica

Fecha: 20-08-2024 13:47 

El propósito de este documento es guiar en el proceso de ejecución de los diferentes pipelines para WebPublica que se tienen en los flujos de DevOps. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones, equipo de testing y demás personal técnico que necesite realizar una ejecución de un pipeline de WebPublica. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 20/08/2024 | Versión inicial | Daniel Márquez |
| ​ |  |  |  |

**Alcance**
- El pipeline de WebPublica realiza la publicación de un proyecto de Wordpress desde el código fuente de un repositorio de git.
- Gestiona automáticamente la creación de las ramas y etiquetado para las etapas de certificación y producción. 

# **1. Requisitos**

- Accesos a bitbucket para la actualización de fuentes 
- Accesos a la Heramienta Devops: Jenkins 
- Cumplir con la estructura. 

# **2. Configuraciones previas**

#### Estructura de Carpetas

Antes de poder crear un pipeline o ejecutarlo, se debe realizar la configuración del repositorio, en el cual debe tener:​
- **Carpeta cfg**: Dentro de esta carpeta debe de existir el archivo 'devops.properties' en el cual reposan las configuraciones necesarias para la ejecución del pipeline. ​
- **Carpeta wp**: Adicionalmente se requiere tener todos los archivos que van a ser cargados en el blob storage dentro de una carpeta llamada 'wp'.​
- **Archivo VERSION**: Dentro de este archivo solo debe tener el numero de la versión de la aplicación para un mejor control de fuentes.​ 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/estructura-carpeta-repo.png) 

#### Devops Properties

El repositorio dentro de la carpeta de cfg debe existir el archivo devops.properties, el cual debe tener lo siguiente: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/devops-properties.png) 

1. 

Variables para indicar cuales son los stages que se van a ejecutar en el pipeline.​ 
2. 

Variables de la etapa del Delivery del pipeline, acá se definen:​
    - **Tipo de Delivery**: En este caso, es un blob de webpublica (blob_wp).​
    - **Fuente del Delivery**: Indica la carpeta que va a desplegarse en blob storage, en este caso es la carpeta 'wp'.​
    - **Container del Delivery**: Indica el contenedor del blob storage donde se desplegará la fuente, en este caso el contenido de la carpeta 'wp' se cargará en el container 'web-publica'.​
    - **Blob Storage del Delivery**: Indica el nombre del storage donde se va a realizar la carga del código. ​
    En caso de que la carga de la aplicación se deba realizar en varios blobs storages, debe anotarse separados por comas, como en el ejemplo: 'dev.stages.delivery.blobstorage'​ 

​Una plantilla del devops properties seria la siguiente: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
```

```
dev.flow=delivery
cert.flow=delivery
prod.flow=delivery

#DESARROLLO

# Delivery
dev.stages.delivery.type=blob_wp
dev.stages.delivery.source=wp
dev.stages.delivery.container=web-publica
dev.stages.delivery.blobstorage=scappdev1,scappdev2,scappdev3

#####################################

#CERTIFICACION

# Delivery
cert.stages.delivery.type=blob_wp
cert.stages.delivery.source=wp
cert.stages.delivery.container=blob-wp
cert.stages.delivery.blobstorage=scappcert

#####################################

#Production

# Delivery
prod.stages.delivery.type=blob_wp
prod.stages.delivery.source=wp
prod.stages.delivery.container=blob-wp
prod.stages.delivery.blobstorage=scappprod

```
|  |  |

# **3. Pipeline de WebPublica - Desarrollo**

Para ubicar  el pipeline de Desarrollo desde Jenkins, debe dirigirse a la carpeta del Team, en este caso "WebPublica" e ingresar en la carpeta de Dev, alli buscar el pipeline creado previamente con el Gencli. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/pipeline-dev.png) 

Si se desea ejecutar el pipeline desde una rama feature en específico se debe marcar la opción "FEATURE_BRANCH" o en caso de seleccionarse esta opción, se ejecutará por defecto desde la rama develop. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/ejecutar-desarrollo.png) 

# **4. Pipeline de WebPublica - Certificacion**

Para ubicar  el pipeline de Certificacion desde Jenkins, debe dirigirse a la carpeta del Team, en este caso "WebPublica" e ingresar en la carpeta de Cert, alli buscar el pipeline creado previamente con el Gencli. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/pipeline-cert.png) 

Si se desea ejecutar el pipeline desde una rama hotfix en específico se debe marcar la opción "HOTFIX_BRANCH" en caso de no seleccionar ninguna rama, se ejecutará por defecto desde la rama develop. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/ejecutar-cert.png) 

Una vez se ejecute este pipeline, se realizará una nueva rama en el repositorio con esta versión, la cual se utilizará para realizar el pase a producción.​ 

​En los logs del pipeline, podemos visualizar el siguiente indicando:​
- Número de Versión​
- Rama release​
- Tag del release​ 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/output-cert.png) 

# **5. Pipeline de WebPublica - Produccion**

Para ubicar  el pipeline de Produccion desde Jenkins, debe dirigirse a la carpeta del Team, en este caso "WebPublica" e ingresar en la carpeta de Prod, alli buscar el pipeline creado previamente con el Gencli. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/pipeline-prod.png) 

Para la ejecución se debe de realizar lo siguiente:​
- Hacer click en Build with Parameter.​
- Ingresar la rama release, si no se especifica el pipeline fallará. La rama release se genera con la ejecucion del pipeline de Cert.​
- Hacer click en el botón de Ejecutar.​ 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/ejecutar-prod.png) [Previous
              
              
                Pipeline Frontend](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/pipeline-frontend/) [Next
              
              
                Configuracion de propiedades DevOps](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/config-prop-devops/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Microservicios > Configuracion de propiedades DevOps
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Microservicios/Configuracion de propiedades DevOps.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/config-prop-devops/

# Configuración de propiedades DevOps

A continuación presentan todas las combinaciones posibles usando el archivo de configuracion DevOps conocido como "devops.properties" para el despliegue de un microservicio en AKS (Azure Kubernetes Service). 

## 1. Integracion con New Relic

### 1.1. Propósito

Guiar en la configuración de un proyecto con la herramienta de New Relic. Dirigido a los LT, arquitecto, desarrolladores, operaciones y demás personal técnico que necesite integrar un microservicio con new relic 

### 1.2. Requisitos

Antes de comenzar con la configuración del proyecto con New Relic, se deben cumplir los siguientes requisitos: 

- El microservicio y config server tiene que estar con Java 11 minimo 
- Se debe de crear el secreto NEW-RELIC-LICENSE-KEY con el valor de la licencia de new relic ( este valor se debe de coordinar con Observabilidad) 

### 1.3. Configuraciones

En el configserver y microservicios, se debe de declarar el siguiente flag en el archivo devops.properties, esto varia dependiendo del ambiente que desee monitorear. 

### 1.3.1. Declaración del flag en el archivo devops.properties

En el archivo devops.properties, se deben declarar los flags necesarios para activar New Relic en el ambiente correspondiente.
Por ejemplo, si se desea activar New Relic en el ambiente de Desarrollo, se debe agregar la siguiente línea en el archivo devops.properties: 

```
1
2
```

```
#Desarrollo
dev.stages.delivery.newrelic=true

```
|  |  |

De la misma manera, para activar New Relic en los ambientes de Certificación y Producción, se deben agregar las siguientes líneas, respectivamente: 

```
1
2
3
4
```

```
#Certificación
cert.stages.delivery.newrelic=true
#Producción
prod.stages.delivery.newrelic=true

```
|  |  |

Es importante coordinar con Observabilidad antes de realizar esta configuración, ya que el valor del flag dependerá del ambiente que se desee monitorear. 

### 1.3.2. Version New Relic

Para la trabajar con una versión especifica del agente de New Relic es necesario contar con el secreto NEW-RELIC-VERSION en cada entorno. 

![Manejo de versiones NeW Relic](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/new-relic/NEW-RELIC-VERSION.jfif)
Imagen referencial 

### 1.3.3. Agregar información en el Dockerfile

En cada microservicio que se va a integrar con New relic se debe de agregar en el dockerfile la siguiente informaciónEn el Dockerfile de cada microservicio que se va a integrar con New Relic, se deben agregar las siguientes líneas de código: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
```

```
# ------------------------------------------------------------------------ #
# BEGIN: New Relic
# ------------------------------------------------------------------------ #

ARG NEW_RELIC_AGENT_VERSION=8.15.0
RUN apk update \
    && apk --no-cache add \
    curl \
    unzip

RUN curl -q https://download.newrelic.com/newrelic/java-agent/newrelic-agent/${NEW_RELIC_AGENT_VERSION}/newrelic-java.zip --output ./newrelic.zip \
    && unzip -q ./newrelic.zip -d /opt \
    && rm /opt/newrelic/newrelic.yml \
    && rm ./newrelic.zip

# ------------------------------------------------------------------------ #
# END: New Relic
# ------------------------------------------------------------------------ #

CMD ["sh","-c","java -javaagent:/opt/newrelic/newrelic.jar -jar ${nombreArtefacto}"]

```
|  |  |

En estas líneas de código, se descarga y descomprime el agente de New Relic y se configura su ejecución al iniciar el microservicio.
Es importante tener en cuenta que estas líneas de código se deben agregar al Dockerfile, sin reemplazar algún valor existente. 

Nota: Es necesario que primero se active el flag de new relic en el devops.properties del configserver, antes del despliegue de sus microservicios 

Nota: Para la integración del config server con new relic no es necesario realizar modificación alguna a nivel del dockerfile que se encuentra dentro del cfg 

### 1.4. Funcionamiento

Una vez realizadas las configuraciones necesarias, el microservicio estará integrado con New Relic y se podrá monitorear su rendimiento y comportamiento en tiempo real.
Al ingresar al panel de New Relic, se podrán ver las métricas y estadísticas del microservicio, como por ejemplo: uso de CPU, uso de memoria, tiempos de respuesta, errores, entre otros. 

Además, se debe tener en cuenta que el valor de **NEW_RELIC_AGENT_VERSION** en el Dockerfile debe ser actualizado a la última versión disponible de New Relic. 

Una vez que el microservicio ha sido configurado con el agente de New Relic, se pueden visualizar los datos de monitoreo en la plataforma de New Relic. Para esto, se debe acceder a la plataforma de New Relic y navegar a la sección de APM (Application Performance Monitoring).
Es importante mencionar que antes de implementar la configuración descrita en este documento en un ambiente de producción, se debe realizar pruebas exhaustivas en un ambiente de pre-producción y asegurarse de que la configuración es correcta y no causa problemas en la aplicación. 

## 2. Escalamiento de Pods (Manual)

### 2.1. Propósito

Guiar en la configuración de las dimensiones de los pods a nivel de CPU y memoria. Dirigido a los LT, arquitecto, desarrolladores , operaciones y demás personal técnico que requira dimensionar la construcción de los pods 

Se debe de tener en cuenta que los contenedores no pueden utilizar más CPU y memoria que el límite configurado. 

### 2.2. Requisitos

Accesos a bitbucket para la actualización de fuentes
Accesos a la Heramienta Devops: Jenkins 

### 2.3. Dimensiones de POD predeterminada

A continuación se detallan los valores por defecto con lo que se dimensionan los pods. 

- requestCpu = 100m 
- limitCpu=1000m 
- requestMemory=256Mi 
- limitMemory=512Mi 

Nota:
Las dimensiones se miden con la siguiente categoria: 

- m = milicpu = milicores 

- Mi = Mebibyte 

### 2.4. Procedimiento

1. Utilizar el gencli para la creación de su pipeline backend(Micro servicio y Config Server) en caso no se tuviera. 
2. Registrar o Actualizar el archivo devops.properties con los siguientes datos

Nota: El pipeline asignará automaticamente las propiedades con los valores predeterminados para los tres ambientes en caso que no se le indique en el archivo devops.properties como se indica en el punto 3 

Nota: La propiedad requestCpu no puede ser mayor a limitCpu y requestMemory no puede ser mayor a limitMemory. 

#### 2.4.1 Propiedades para Desarrollo

Propiedad para especificar una request y limit de CPU para un contenedor 

```
1
2
```

```
    dev.stages.delivery.requestCpu=100
    dev.stages.delivery.limitCpu=1000

```
|  |  |

Propiedad para especificar una request y limit de memoria para un contenedor 

```
1
2
```

```
    dev.stages.delivery.requestMemory=256
    dev.stages.delivery.limitMemory=512

```
|  |  |

#### 2.4.2. Propiedades para Certificación

Propiedad para especificar una request y limit de CPU para un contenedor 

```
1
2
```

```
    cert.stages.delivery.requestCpu=100
    cert.stages.delivery.limitCpu=1000

```
|  |  |

Propiedad para especificar una request y limit de memoria para un contenedor 

```
1
2
```

```
    cert.stages.delivery.requestMemory=256
    cert.stages.delivery.limitMemory=512

```
|  |  |

#### 2.4.3. Propiedades para Producción

Propiedad para especificar una request y limit de CPU para un contenedor 

```
1
2
```

```
    prod.stages.delivery.requestCpu=100
    prod.stages.delivery.limitCpu=1000

```
|  |  |

Propiedad para especificar una request y limit de memoria para un contenedor 

```
1
2
```

```
    prod.stages.delivery.requestMemory=256
    prod.stages.delivery.limitMemory=512

```
|  |  |

Nota:
- Ingresar solo valores númericos para las propiedades de dimensiones del pod, el pipeline le asignará la medida automaticamente.
- La dimensión del CPU se mide en miliCPU y la dimensión de memoria en Mebibytes. 

## 3. Salud y preparacion de Pods (Health Probes)

### 3.1. Proposito

Configuración de los Health Probes (estado de salud) en los microservicios dentro de un clúster de kubernetes. Dirigido a los desarrolladores, lideres técnicos, operaciones y demás personas que requieran implementar los Health probes en los microservicios 

### 3.2 Alcance

- Microservicios basado en los lineamientos de AD 
- Spring Boot 2.4 o superior 

### 3.3. Configuraciones Previas

- Habilitar los Health probes en el CFG de cada microservicio 

![Configuración de Health Probes en microservicio](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/health-probes/healtprobes_cfg.png)
Imagen referencial 

### 3.4. Activación en Devops properties

En el repositorio del microservicio es necesario adicionar los flags por cada ambiente en el archiv cfg/devops.properties 

```
1
2
3
4
```

```
# Health Probes
 {ambiente}.stages.delivery.healthProbes=true
 {ambiente}.stages.delivery.startupInitialDelay=120
 {ambiente}.stages.delivery.startupTimeout=100

```
|  |  |

Nota: los valores seteados en los flag son referenciales, estos valores deben de ser seteados por la mesa de acuerdo a la disponibilidad de cada microservicio 

#### 3.4.1. Detalle de los parámetros

**startupInitialDelay**(initialDelaySeconds): Este parámetro define el tiempo de espera inicial antes de que Kubernetes comience a verificar el estado del contenedor utilizando la sonda de inicio. Es útil cuando se necesita dar tiempo a los componentes del contenedor para que se inicien correctamente antes de realizar la verificación.** 

Ejemplo: Supongamos que tienes una aplicación en contenedores que tarda unos segundos en inicializarse adecuadamente después de que se inicia. Puedes establecer initialDelaySeconds en 50 segundos para dar suficiente tiempo a la aplicación para que se inicie antes de que la sonda de inicio comience a verificar su estado. 

**timeoutSeconds**(startupTimeout): Este parámetro indica el tiempo máximo permitido para que la sonda de inicio complete una verificación. Si el tiempo de espera se agota y la sonda de inicio no ha proporcionado una respuesta, Kubernetes considerará que la sonda ha fallado. 

Ejemplo: Supongamos que tienes una aplicación en contenedores cuya inicialización debe completarse en un tiempo máximo de 5 segundos. Puedes establecer timeoutSeconds en 5 segundos para asegurarte de que la sonda de inicio no espere más tiempo del necesario. 

#### 3.4.2. Parametros por defecto

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
```

```
# Valores por defecto

  readiness:
    initialDelaySeconds: 60
    periodSeconds: 30
    timeoutSeconds: 120
  liveness:
    initialDelaySeconds: 60
    periodSeconds: 30
    timeoutSeconds: 120
  startup:
    initialDelaySeconds: {{ startupInitialDelay }} -- Valor parametrizado
    periodSeconds: 30
    timeoutSeconds: {{ startupTimeout }}  -- Valor parametrizado

```
|  |  |

### 3.5. Ejemplo completo

![Detalle de health probes en microservicios](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/health-probes/healthprobesDetail.png) 

1. El contenedor se inicia en el Pod. 
2. Pasan los primeros 10 segundos para dar tiempo al contenedor para que se inicialice completamente. 
3. Después de 10 segundos, la sonda de inicio comienza a verificar el estado del contenedor. 
4. La sonda de inicio envía una solicitud al contenedor para verificar si está listo. 
5. Si el contenedor responde dentro del tiempo límite de 3 segundos, se considera que ha pasado la sonda de inicio. 
6. Si el contenedor pasa la sonda de inicio al menos una vez consecutiva (según el valor de successThreshold), se marca como listo para recibir tráfico. 
7. Si el contenedor no pasa la sonda de inicio en al menos una ocasión consecutiva, se considera que ha fallado la sonda de inicio. 
8. Si el contenedor falla la sonda de inicio tres veces consecutivas (según el valor de failureThreshold), se tomarán medidas, como reiniciar el contenedor. 

## 4. Replicas de contenedores (Pod)

### 4.1. Alcance

- Solo para microservicios que despliegan en AKS (Azure) 

### 4.2. ¿Qué es POD replicas?

- Modifica el manifiesto “**deployment.yaml**” para que se despliegue con el **número** de replicas que se le indique. 

NOTA: No colocar un número mayor de 10 

### 4.3. Como y donde se configura esta opción?

En el archivo  **“cfg/devops.properties**” del repositorio del Microservicio que quiera esta caracteristica, tal como se ve en esta figura: 

![Archivo devops.properties con configuración de réplicas](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/how-to-config-pod-replica/devops.properties.png) 

### 4.4. Y como se ve en el cluster de AKS?

![Despliegue en AKS mostrando deployment](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/how-to-config-pod-replica/deployment-aks.png) 

![Listado de pods en AKS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/how-to-config-pod-replica/pods-aks.png) 

## 5. Autoescalamiento de Pods

### 5.1. Proposito

El autoescalamiento horizontal es una funcionalidad que ajusta automáticamente el número de pods basándose en métricas como cpu, memoria u otras personalizadas. 

### 5.2. Alcance

La estrategia de escalamiento horizontal la identificara el **LT** según los recursos disponibles con los que cuente además podrá asesorarse con el equipo **Operaciones** en base al monitoreo de la aplicación en el entorno productivo para designar el mejor de los casos, los escenarios son: 

- HPA: Cuando la aplicación requiera escalar mediante métricas sencillos como **cpu** o **memoria**. 
- KEDA: Cuando la aplicación reuqiera escalar mediante métricas más elaboradas como **apiCall** entre otros más. 

Se debe considerar la capacidad disponible del cluster para escalar de manera automatica. 

### 5.3. Limitaciones

- Solo cuando se emplee KEDA para escalar los pods, se requiere el que AKS cuente con la versión 1.29.x y utilizar NewRelic para el monitoreo de los servicios en AKS. 

### 5.4. Configuración

#### 5.4.1. KEDA

Es un componente que permite escalar mediante diferentes métricas así como el incremento de pods mediante eventos para aplicarlo se debe considerar lo siguiente: 

##### 5.4.1.1. AKS

1. Solicitar al equipo de **Ingeniería** (entorno no productivo) y **Operaciones** (entorno productivo) la ejecución de los pipelines con la intención de instalar el componente en el AKS. 

- [aks-keda-dev](https://devopstdp.eastus2.cloudapp.azure.com/view/gestioniac/job/gestioniac_dev/job/aks-keda/) 

- [aks-keda-cert](https://devopstdp.eastus2.cloudapp.azure.com/view/gestioniac/job/gestioniac_cert/job/aks-keda/) 

- [aks-keda-prod](https://devopstdp.eastus2.cloudapp.azure.com/view/gestioniac/job/gestioniac_prod/job/aks-keda/) 

IMPORTANTE: Considerar que para la instalación de KEDA en entorno no productivo se requiere tener previamente instalado New Relic y una HU por parte de Ingeniería para la ejecución del pipeline.** 

1. Solicitar la validación del componente instalado en el cluster 

![KedaValidationK8S](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/autoscale-pod-aks/KedaValidationK8S.png) 

##### 5.4.1.2. Key Vault

1. Se deben de registrar 2 secretos que permiten autenticar el servicio de KEDA con New Relic: 

- NEW-RELIC-ACCOUNT 
- NEW-RELIC-USER-KEY 

Ambos datos deben ser solicitados por ticket al equipo de **Operaciones**. Considerar de manera imperativa que el valor del secreto **NEW-RELIC-USER-KEY** no puede ser el mismo que se utiliza con **NEW-RELIC-LICENSE-KEY**, ya que tienen diferente alcance. 

IMPORTANTE: Si no se ingresa el correcto formato para el secreto NEW-RELIC-USER-KEY se emitirá un error en el despliegue del pipeline que impedirá su despliegue 

##### 5.4.1.3. Microservicios

###### Config Server

1. En el repositorio del microservicio es necesario adicionar los flags en cfg/devops.properties. 

```
1
```

```
{ambiente}.stages.delivery.keda=true

```
|  |  |

1. Redesplegar a nivel del pipeline de Jenkins 

Considerar que si no se han añadido los secretos indicados en el punto 4.1.1 no se podrá desplegar la solución 

###### Aplicación

1. En el repositorio del microservicio es necesario adicionar los flags en cfg/devops.properties. 

```
1
2
3
4
5
6
```

```
{ambiente}.stages.delivery.keda=true
{ambiente}.stages.delivery.maxReplicaCount={cantidadMaximaPods}
{ambiente}.stages.delivery.minReplicaCount={cantidadMinimaPods}
{ambiente}.stages.delivery.apiCallThreshold={cantidadRequestsAlMicroservicioPorMinuto}
{ambiente}.stages.delivery.cpuThreshold={porcentajeCpuParaHabilitarEscalamiento}
{ambiente}.stages.delivery.memoryThreshold={porcentajeMemoriaParaHabilitarEscalamiento}

```
|  |  |

1. Redesplegar a nivel del pipeline de Jenkins 

### 5.6. HPA

Componente que permite escalar los pods de los servicios instalados en Kubernetes de manera nativa, se debe considerar lo siguiente: 

#### 5.6.1. Microservicios

1. En el repositorio del microservicio es necesario adicionar los flags en cfg/devops.properties. 

```
1
2
3
4
5
6
7
8
9
```

```
{ambiente}.stages.delivery.hpa=true
{ambiente}.stages.delivery.requestMemory=(Cantidad mínima de memoria RAM garantizada que el clúster reserva para el pod)
{ambiente}.stages.delivery.limitMemory=(Límite máximo de memoria RAM permitido antes de que el pod sea reiniciado por OOMKill)
{ambiente}.stages.delivery.requestCpu=(Capacidad de CPU garantizada y base sobre la cual el HPA calcula el porcentaje de uso para escalar)
{ambiente}.stages.delivery.limitCpu=(Límite máximo de ciclos de CPU permitidos antes de que se aplique estrangulamiento o throttling)
{ambiente}.stages.delivery.minReplicaCount=(Cantidad mínima de instancias en ejecución para garantizar alta disponibilidad)
{ambiente}.stages.delivery.maxReplicaCount=(Límite máximo de instancias que el HPA puede desplegar ante picos de carga)
{ambiente}.stages.delivery.cpuThreshold=(Porcentaje de uso de CPU promedio que dispara la creación de nuevos pods)
{ambiente}.stages.delivery.memoryThreshold=(Porcentaje de uso de memoria promedio que dispara la creación de nuevos pods)

```
|  |  |

1. Ejemplo Práctico (Entorno: Producción) 

```
1
2
3
4
5
6
7
8
9
```

```
prod.stages.delivery.hpa=true
prod.stages.delivery.requestMemory=256Mi
prod.stages.delivery.limitMemory=512Mi
prod.stages.delivery.requestCpu=250m
prod.stages.delivery.limitCpu=500m
prod.stages.delivery.minReplicaCount=2
prod.stages.delivery.maxReplicaCount=10
prod.stages.delivery.cpuThreshold=70
prod.stages.delivery.memoryThreshold=80

```
|  |  |

1. Redesplegar a nivel del Pipeline de Jenkins 

### 5.7. Consideraciones

Tener en consideración las siguientes consideraciones que aplica tanto para HPA como KEDA con respecto a las propiedades que se incorporan en el archivo **devops.properties**:
- **maxReplicaCount**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 4 por defecto**. Tener en consideración que si se usa el lineamiento de [configuración de replicas](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/pod-replicas-como-configurar), la propiedad **maxReplicaCount** tomará mayor privilegio.
- **minReplicaCount**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 1 para entorno no productivo y 2 para entorno productivo por defecto**.
- **cpuThreshold**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 70  por defecto**, considerar que este valor al interno de las herramientas de escalamiento se expresa como porcentaje (%).
- **memoryThreshold**: Propiedad expresada en números enteros, **si no es declarado se setea el valor de 70  por defecto para el escenario de KEDA**, considerar que este valor al interno de las herramientas de escalamiento se expresa como porcentaje(%). **Por otra parte en el caso de HPA se setea el valor de 400**, considerar que este valor al procesarlo de manera interna es expresado con Mi (valor númerico asociado a la ram o memoria).
- **apiCallThreshold**: Propiedad expresada en números enteros, **si no se declara, no se configura ningún valor por defecto**. 

## 6. Configuracion del tamaño de solicitudes

### 6.1. Proposito

Guiar en la configuración del tamaño de solicitudes en los microservicios. Dirigido a Lideres Técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de incrementar el tamaño de la solicitudes por defecto que tienen los microservicios para que acepte solicitudes más pesadas. 

### 6.2. Prerequisitos

- Tener alineada la arquitectura del microservicio al flujo agíl. 
- Acceso a las fuentes del microservicio en las ramas develop, release/certification y master o main. 

### 6.3. AS-IS y TO-BE de Ingress de los microservicios

AS-IS: 

- Manifiesto (Archivo YAML) de Ingress de los microservicios. 
- Tamaño del cuerpo de la solicitud por defecto será 1 MB. 

![Ingress AS-IS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/ingressAS-IS.png) 

TO-BE: 

- Se habilita la propiedad de tamaño del mensaje para incrementar el valor por defecto de 1MB hasta 25MB. 
- Modificación en el Ingress del microservicio con la anotación nginx.ingress.kubernetes.io/proxy-body-size. Al agregar esta anotacion usted modificará el tamaño del cuerpo de la solicitud hasta 25 MB. 
- Configuración a través de las propiedades de DevOps, sin editar el ingress. (Ver punto 4.Configuración de propiedades DevOps) 

![Ingress TO-BE](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/ingressTO-BE.png) 

Nota:
En las imagenes presentadas del AS-IS y TO-BE los valores se representan por lo siguiente: 

- MS-SERVICE-NAME : Nombre del microservicio. 
- TEAM : Nombre del equipo o mesa ágil. 
- ENV : Identificador de ambiente o entorno de trabajo (dev, cert y prod). 
- PATH : Ruta del microservicio del Request Mapping. Ejemplo: /mavenbase/v1/greeting 

### 6.4. Configuración de propiedades DevOps

A nivel de configuración de propiedades de DevOps, se debe indicar el flag sizeRequestBody seguido del valor en entero, indicando el tamaño de la solicitud en MB. 

Valor maximo: 25 MB
El valor maximo permitido es 25 MB si es que supera este número se le advertira que no puede exceder del limite 25 MB. 

![Valor maximo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/valor-ingress-maximo.png) 

Valor por defecto: 1MB 

Si no especifica ninguna valor en la configuracion de las propiedades de DevOps, se asignara 1MB. 

![Valor por defecto](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/config-size-ms/valor-ingress-pordefecto.png) 

Ejemplo de configuración en el archivo cfg/devops.properties 

```
1
2
3
4
5
6
```

```
# Development
dev.stages.delivery.sizeRequestBody=10
# Certification
cert.stages.delivery.sizeRequestBody=20
# Production
prod.stages.delivery.sizeRequestBody=25

```
|  |  |

A tener en cuenta de la propiedad Size Request Body: 

- Debe agregarse la linea dev.stages.delivery.sizeRequestBody=`valor` 
- El `valor` debe ser entero. 
- No debe ser 0 ni negativo y no puede exceder de 25. 
- La unidad que se maneja en MB. 
- Si esta linea no existe, por defecto se asignará el valor de 1. 
[Previous
              
              
                Pipeline despliegue Web Publica](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/) [Next
              
              
                Pipeline Microservicio](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/ms-pipeline/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Microservicios > Pipeline Microservicio
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Microservicios/Pipeline Microservicio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/ms-pipeline/

# Pipeline microservicio

## 1. Propósito

El propósito de este documento es guiar en el uso del pipeline de microservicios
Este documento está dirigido a los LT, arquitecto, desarrolladores, operaciones y demás personal técnico que necesite hacer uso del pipeline de microservicios 

## 2. Requisitos

- Accesos a bitbucket para la actualización de fuentes 
- Accesos a la Heramienta Devops: Jenkins 

## 3. Validar nombre de ConfigServer del Inventario

Validar que el nombre de su config server sea lo correcto, el pipeline evaluará automáticamente el nombre de configserver que le corresponde por cada carpeta en jenkins, leyendo el siguiente inventario: 

- berserkers: ms-fesimple-configserver 
- frontendb2b: ms-fesimple-configserver 
- genesis: ms-genesis-config-server 
- integracion: ms-integracion-config-server 
- mimovistar: ms-ne-mimovistar-config-server 
- mta: ms-mta-configserver 
- qallarix: ms-qallarix-config-server 
- stark: ms-stark-config-server 
- trazabilidad: ms-trazabilidad-config-server 
- visor: ms-visor-omnicanal-config-server 
- wappe: ms-wappe-config-server 
- webfija: ms-webfija-configserver 

Nota: Es muy importante que se valide si el nombre de su config server es correcto, en caso contrario para realizar la actualización por favor comunicarse con el equipo de AD. 

## 4. Ejecución de pipeline

1. Utilizar el pipeline de **Gencli** para la creación de su pipeline de Config Server en caso no se tuviera y del microservicio. 
2. Ingresar al pipeline del microservicio que genero el **Gencli**. 
3. Hacer click en el boton de **Ejecución con parametros** 

![Ejecución del pipeline de microservicio](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/ms-pipeline/Microservicio_Pipeline.png)
Imagen referencial

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Microservicios > Flujo de pase a produccion de los microservicios
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Microservicios/Flujo de pase a produccion de los microservicios.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/

# Flujo del pase a producción de un microservicio

## Importante

**Antes de realizar el pase a produccion, el Lider Tecnico debe crear un Pull Request de la rama de release/certification a la rama master o main.** 

Ejemplo de creación del Pull Request (PR) en Bitbucket
![Ejemplo pull request](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/pullrequestexample.png) 

## 1. Detalle del flujo de pase a produccion de un microservicio

A continuación, se detalla el flujo del pase a producción de un microservicio:
En un pase a producción mediante el flujo ágil se tiene en cuenta la ejecución de un pipeline que se encarga de realizar el despliegue a producción de un microservicio, es requisito indispensable contar la certificación del microservicio para el despliegue en producción. El pipeline consiste en 4 etapas que se detallan a continuación:
1. Checkout: En espacio de trabajo contenerizado se realiza la clonación del repositorio de Bitbucket donde se encuentra el código fuente del microservicio y se cambia a la rama master o main.
2. Publish: Se busca y descarga el artefacto (JAR y POM) del microservicio en el repositorio de certificación de la mesa en Artifactory, la version del microservicio a descargar se obtiene del archivo pom.xml. Luego de realizar la descarga del artefacto se procede a publicarlo en el repositorio de producción de la mesa en Artifactory. 

![Publish Artifactory](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/etapapublish.png) 

**Requisito: Es indispensable y responsabilidad del LT que la versión del pom.xml en producción sea la misma que se ha certificado.** 

En un pase a producción se debe revisar el archivo pom.xml donde debemos ver principalmente estas etiquetas señaladas en la imagen a continuación (artifactId y version): 

![Pomxml](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/pomxml.png) 

1. Package: Se construye una imagen Docker con el Dockerfile del directorio cfg, tomando como argumento el nombre del microservicio y la version del pom.xml. Luego se publica la imagen en registro de contenedores de Azure con el nombre del microservicio y como etiqueta la versión.
EJEMPLO: El microservicioA con la version 1.2.0 es publicado en el registro de contenedores como una imagen bajo la nomenclatura microservicioA:1.2.0-latest. 

![ACRPackage](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/packageACR.png) 

1. Delivery: Clona un chart de Helm, el cual sirve como plantilla para el despliegue de microservicios en un clúster de Kubernetes, luego se instala el release de Helm con el nombre del microservicio y su version. 

## 2. Comparativa de etapas en certificación vs producción:

![flujo comparativo entre ambientes de certificacion y producccion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/flujodepasesaproducciondemicroservicios.png) 

## 3. Posterior al despliegue

Posterior al despliegue del microservicio en el pipeline, se crean o actualizan un conjunto de recursos de Kubernetes útiles para el funcionamiento del microservicio, dentro de estos recursos se encuentran:
1. Deployment: Es donde vive la aplicación de microservicio como un conjunto de contenedores (PODS).
2. Service: Es una abstracción que define un conjunto lógico de PODS y una política para acceder a ellos. Se define el puerto interno y el conjunto de PODS asociados al microservicio en un solo recurso de Kubernetes denominado servicio.
3. Ingress Controller: Es un controlador que exponer las rutas HTTPS desde el exterior a servicios dentro del clúster. Este recurso expone un enlace que permite el uso del microservicio desde cualquier cliente (navegador). [Previous
              
              
                Pipeline Microservicio](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/ms-pipeline/) [Next
              
              
                Creacion de Config Server y configuración con Azure Key Vault y BitBucket](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Microservicios > Reinicio de microservicios en cloud
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Microservicios/Reinicio de microservicios en cloud.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/

# Reinicio de microservicios en cloud

El propósito de este documento es guiar en el uso del pipeline para reiniciar microservicios cloud.
Este documento está dirigido a los lideres tecnicos, desarrolladores, equipo de certificación, operadores y demás personal técnico que requira conocer el proceso de reinicio de microservicios. 

## 1. Propósito

Habilitar un pipeline para reiniciar de forma automatica los microservicios cloud de cada equipo. 

## 2. Ejecución del pipeline

El pipeline de reinicio de microservicios se encuentra en la carpeta Tools de cada aplicativo en Jenkins, bajo el siguiente formato: **[miaplicativo]_[entorno]/Tools/restart_microservice** 

Donde: 

[miaplicativo] = Es el nombre de mi iequipo o aplicativo. Por ejemplo: Visor, wappe, etc. 

[entorno] = Es el entorno donde se va a ejecutar el pipeline: dev, cert o prod._ 

Ejemplo:  [https://devopstdp.eastus2.cloudapp.azure.com/job/webfija_dev/job/Tools/restart_microservice](https://devopstdp.eastus2.cloudapp.azure.com/job/webfija_dev/job/Tools/restart_microservice) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio.png) 

Para la ejecución del pipeline, seguir los siguientes pasos: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio_1.png) 

1. Ingresar a la ruta del pipeline de acuerdo con el ambiente donde se requiere el reinicio (dev, cert o prod) 
2. Seleccionar la opción "Build with Parameters" 
3. Ingresar el nombre del microservicios que desea reiniciar y dar click en "Ejecución" 
4. Para validar la ejecución del pipeline, ingresar a la opción "Console Output" y verificar el mensaje de reinicio exitoso como se muestra en la imagen. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio_2.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio_3.png) [Previous
              
              
                Creacion de Config Server y configuración con Azure Key Vault y BitBucket](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/microservicios/config-server-integration/) [Next
              
              
                Configuracion de Azure Functions con Key Vault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/conf-azfunc-keyvault/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Functions > Pipeline Azure Function Net Core 3.1
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Functions/Pipeline Azure Function Net Core 3.1.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/

# Pipeline Azure Function Net Core 3.1

Fecha: 23-11-2021 11:27 

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function en Net Core 3.1.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function Net Core. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 23/11/2021 | Versión inicial | Christian Rojas |
| ​ |  |  |  |

### # 1. Propósito

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function con tecnología Net Core.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function Net Core 

### 2. Requisitos

- [Crear tu proyecto function con el TDPCLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/lineamientos-para-arquitectura-serverless) 

- [Solicitar acceso a las Heramienta Devops: Jenkins y Bitbucket](https://ad-tdp.azurewebsites.net/lineamientos/devops/solicitud-de-accesos2) 

- [Solicitar a Ingenieria la creación del recurso de Azure function Net Core](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/#) 

- [Crear Job de tipo Azure function con gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/creacion-de-job-con-gencli) 

### 2. Alcance de funcionalidades

- Despliegue de funciones en Azure 
- Soporte Net Core 3.1 en adelante 

### 3. Credenciales en Jenkins

Validar que cada equipo tenga las siguientes credenciales registradas en la bóveda de jenkins  ( esta credencial es el service principal de la mesa) 
* azure-[team]-dev
* azure-[team]-cert
* azure-[team]-prod 

**Nota: Si ya se cuenta con un cluster obviar este paso** 

### **4. Procedimiento de pipeline**

1. Actualizar devops.properties
Adicionalmente a las configuraciones base del archivo devops.properties, se deben de validar o agregar al archivo devops.properties las siguientes configuraciones 

```
1
2
3
4
5
6
7
8
9
```

```
# ########################### CI/CD ###########################
language=csharp
pckmgr=nuget
 el nuevo properties tendra  los campos de lenguaje ("language=csharp") y el paquete("pckmgr=nuget")

# Publish
dev.stages.publish.type=nuget_azure_function
dev.stages.publish.releaseRepo=
```
|  |  |

**Nota: Remplazar el valor 

```
1
2
```

```
# Delivery
dev.stages.delivery.type=azure_function

```
|  |  |

1. Actualizar archivo csproj 
 Validar o Actualizar el tag functionAppName que se encuentra en el pom con el nombre del Function App creado en Azure

Ejemplo: 

```
1
```

```

```
|  |  |

 Nota: Del nombre de su recurso en azure obviar el _dev, _cert y _prod

### **5. Ejecución del pipeline**

Ingresar a su carpeta en jenkins luego a su carpeta Backend y seleccionar el pipeline creado con el gencli, para la ejecución del pipeline solo es necesario hacer click en la opción **Construir ahora**, y el pipeline se ejecutará automáticamente 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/pipeline_azf.png) [Previous
              
              
                Configuracion de Azure Functions con Key Vault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/conf-azfunc-keyvault/) [Next
              
              
                Pipeline Azure Function Java 11](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Functions > Pipeline Azure Function Java 11
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Functions/Pipeline Azure Function Java 11.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java/

# Pipeline Azure Function Java.

### # 1. Propósito

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function con tecnología java.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function java 

### 2. Requisitos

- [Crear tu proyecto function con el TDPCLI](https://backstage.genesiswebapps.net/catalog/default/component/integration/docs/guideline/guideline-ant/guide-serverless-arq/) 

- [Solicitar acceso a las Heramienta Devops: Jenkins y Bitbucket](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/onboarding-devops/access-request/) 

- [Solicitar a Ingenieria la creación del recurso de Azure function Java](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java/#) 

- [Crear Job de tipo Azure function con gencli](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/onboarding-devops/create-pipelines-gencli/) 

### 2. Alcance de funcionalidades

- Despliegue de funciones en Azure 
- Soporte Java 11 

### 3. Credenciales en Jenkins

Validar que cada equipo tenga las siguientes credenciales registradas en la bóveda de jenkins  ( esta credencial es el service principal de la mesa) 
* azure-[team]-dev
* azure-[team]-cert
* azure-[team]-prod 

**Nota: Si ya se cuenta con un cluster obviar este paso** 

### **4. Procedimiento de pipeline**

1. Actualizar devops.properties
 Adicionalmente a las configuraciones base del archivo devops.properties, se deben de validar o agregar al archivo devops.properties las siguientes configuraciones 

```
1
2
3
```

```
# Publish
dev.stages.publish.type=maven_azure_function
dev.stages.publish.releaseRepo=
```
|  |  |

**Nota: Remplazar el valor 

```
1
2
```

```
# Delivery
dev.stages.delivery.type=azure_function

```
|  |  |

1. Actualizar archivo pom.xml 
 Validar o Actualizar el tag functionAppName que se encuentra en el pom con el nombre del Function App creado en Azure

Ejemplo: 

```
1
```

```

```
|  |  |

 Nota: Del nombre de su recurso en azure obviar el _dev, _cert y _prod

### **5. Ejecución del pipeline**

Ingresar a su carpeta en jenkins luego a su carpeta Backend y seleccionar el pipeline creado con el gencli, para la ejecución del pipeline solo es necesario hacer click en la opción **Construir ahora**, y el pipeline se ejecutará automáticamente 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/pipeline_azf.png) [Previous
              
              
                Pipeline Azure Function Net Core 3.1](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/) [Next
              
              
                Pipeline Azure Function Java 21](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java-21/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Functions > Pipeline Azure Function Java 21
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Functions/Pipeline Azure Function Java 21.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java-21/

# Pipeline Azure Function Java 21.

### # 1. Propósito

El propósito de este documento es guiar en la configuración y ejecución de los pipelines de Azure function con tecnología java.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo Azure function java 

### 2. Requisitos

- [Crear tu proyecto function con el TDPCLI](https://backstage.genesiswebapps.net/catalog/default/component/integration/docs/guideline/guideline-ant/guide-serverless-arq/) 

- [Solicitar acceso a las Heramienta Devops: Jenkins y Bitbucket](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/onboarding-devops/access-request/) 

- [Solicitar a Ingenieria la creación del recurso de Azure function Java](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java-21/#) 

- [Crear Job de tipo Azure function con gencli](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/onboarding-devops/create-pipelines-gencli/) 

### 2. Alcance de funcionalidades

- Despliegue de funciones en Azure 
- Soporte Java 21 

### 3. Credenciales en Jenkins

Validar que cada equipo tenga las siguientes credenciales registradas en la bóveda de jenkins  ( esta credencial es el service principal de la mesa) 
* azure-[team]-dev
* azure-[team]-cert
* azure-[team]-prod 

**Nota: Si ya se cuenta con un cluster obviar este paso** 

### **4. Procedimiento de pipeline**

1. Actualizar devops.properties
 Adicionalmente a las configuraciones base del archivo devops.properties, se deben de validar o agregar al archivo devops.properties las siguientes configuraciones 

```
1
2
3
```

```
# Publish
dev.stages.publish.type=maven_azure_function
dev.stages.publish.releaseRepo=
```
|  |  |

**Nota: Remplazar el valor 

```
1
2
```

```
# Delivery
dev.stages.delivery.type=azure_function

```
|  |  |

1. Actualizar archivo pom.xml 
 Validar o Actualizar el tag functionAppName que se encuentra en el pom con el nombre del Function App creado en Azure

Ejemplo: 

```
1
```

```

```
|  |  |

 Nota: Del nombre de su recurso en azure obviar el _dev, _cert y _prod

Validar o Actualizar la versión de Java que se encuentra en el pom. 

```
1
```

```
Ejemplo:

```
|  |  |

`21` 

### **5. Ejecución del pipeline**

Ingresar a su carpeta en jenkins luego a su carpeta Backend y seleccionar el pipeline creado con el gencli, para la ejecución del pipeline solo es necesario hacer click en la opción **Build with Parameters**, y el pipeline se ejecutará automáticamente 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-netcore/pipeline_azf.png) [Previous
              
              
                Pipeline Azure Function Java 11](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/functions/pipeline-azfunc-java/) [Next
              
              
                Flujo colaborativo para PaP Devops](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pap-devops/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Apim > Flujo colaborativo para PaP Devops
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Apim/Flujo colaborativo para PaP Devops.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pap-devops/

# Flujo colaborativo para PaP Devops

Fecha: 30-11-2022 16:37 

El siguiente documento tiene como objetivo detallar el flujo de trabajo entre el equipo de Integración y las Mesas ágiles para la atención de solicitudes de componentes cloud por el flujo ágil Devops.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que necesiten conocer el flujo de trabajo colaborativo 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 30/11/2022 | Versión inicial | Alexis Huarac |
| ​ |  |  |  |

## 1. Propósito

El siguiente documento tiene como objetivo detallar el flujo de trabajo entre el equipo de Integración y las Mesas ágiles para la atención de solicitudes de componentes cloud por el flujo ágil Devops
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que necesiten conocer el flujo de trabajo colaborativo 

## 2. Alcance de Pipelines

- Pipeline Api Deployment 

- Pipeline Api Name Values 

- Pipeline Api migration 

- Pipeline de Products 

- Pipelines de despliegue en AKS 

- Pipelines Function 

- Pipelines Frontend 

## 3. Flujo del Trabajo Colaborativo entre las mesas y el equipo de Integración

### 3.1 Escenario: Flujo de PaP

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

### 3.2 Escenario: En caso falle un componente de Integración

​
|#|PASOS|INTEGRACIÓN|LT|
|-|-|-|-|
|1|Revisar el error del componente fallido y resolver cualquier conflicto que se presente a nivel de fuentes.|X|-
|2|Aumentar la versión del componente fallido en el PaP y volver a pasar por los ambientes de desarrollo y certificación |X|-
|3|Repetir los Pasos descritos en el primer cuadro|X|X 

​ 

### 3.3 Escenario Rollback: En caso falle componente de la mesa

| # | PASOS | INTEGRACIÓN | LT |
| --- | --- | --- | --- |
| 1 | Solo para los pipelines de Apis Cloud, camelk y cameletes, se debe de eliminar el tag generado automáticamente en el PaP, en PaP de ms no es necesario realizar esto | X | - |
| 2 | Repetir los Pasos descritos en el primer cuadro | X | X |

### Pasos para compartir un ticket GDC

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pap-devops/compartirGDC.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pap-devops/compartirGDC2.png) 

Nota: 
- Para las ejecuciones en el ambiente de certificación se mantiene el flujo actual que se viene trabajando por CRQ en remedy

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Apim > Pipeline API Name Values
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Apim/Pipeline API Name Values.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/

# Pipeline API Name Values

Fecha: 28-11-2022 15:28 

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de API Name Values. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline para sus proyectos de API. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 27/12/2022 | Versión inicial | Alex Paredes |
| ​ |  |  |  |
**** | # Contenido |  |  |  |
****[Introducción](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/#introducci%C3%B3n) | - |  |  |  |
****[Alcance](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/#alcance) | - |  |  |  |
****[Ejecución del Pipeline](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/#ejecuci%C3%B3n-del-pipeline) | - |  |  |  |
****[Pasos para ejecutar](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/#pasos-para-ejecutar) | - |  |  |  |

# **Introducción**

Pipeline **API Name Values** es un activo de **DevOps** que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps. 

Con la siguiente integración se puede crear secretos(named values) a través de la automatización con **Azure API Management**. 

En este documento se describe el proceso de ejecución del Pipeline de **API Name Values** a través de la herramienta de integración continua Jenkins. 

# **Alcance**

- Crear secretos(named values) que tengan valores sensibles en **Azure API Management**. 
- Disponbble para el equipo de integración y DevOps. 

Nota: En el alcance actual del pipeline no se tiene la integración con el keyvault 

# **Ejecución del Pipeline**

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/ApiGovernance/ApiNameValues** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-api-name-values/001.png) 

*Figura 1 - Formulario de pipeline ApiNameValues* 

## **Pasos para ejecutar**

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

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Apim > Pipeline API Products
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Apim/Pipeline API Products.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/

# Pipeline API Products

Fecha: 28-11-2022 14:03 

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de API Products. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline para sus proyectos de API. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|27/12/2022|Versión inicial|Alex Paredes|
​ 

# **Contenido**

- ****[Introducción](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/#introducci%C3%B3n) 
- ****[Alcance](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/#alcance) 
- ****[Ejecución del Pipeline](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/#ejecuci%C3%B3n-del-pipeline)

  - ****[Pasos para ejecutar](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/#pasos-para-ejecutar) 

# **Introducción**

Pipeline **API Products** es un activo de **DevOps** que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps. 

Con la siguiente integración se puede crear productos(products) a través de la automatización con **Azure API Management**. 

En este documento se describe el proceso de ejecución del Pipeline de **API Products** a través de la herramienta de integración continua Jenkins. 

# **Alcance**

- Crear Products(products) en **Azure API Management**. 
- Disponbble para el equipo de integración y DevOps. 

# **Ejecución del Pipeline**

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/ApiGovernance/ApiProducts** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/001.png) 

*Figura 1 - Formulario de pipeline ApiProducts* 

## **Pasos para ejecutar**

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

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Apim > Rollback API Deployment
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Apim/Rollback API Deployment.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/

# Rollback API Deployment

Fecha: 13-06-2022 18:58 

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de rollback de APIM. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline de rollback de APIM para revertir los despliegues de sus API. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|2.0|2/10/2022|Versión inicial|Arquitectura|
|1.0|6/05/2022|Versión inicial|Arquitectura|
​ 

### # 1. Propósito

Para garantizar un proceso de DevOps con la continuidad y calidad esperada, se establece el proceso de rollback para los despliegues en el Azure  Apimangment. 

Para poder realizar este proceso es necesario que se utilice la estructura estandar de repositorio de gobierno de apis 

El job de rollback de Apis necesita una seria de parámetros necesarios para su ejecución, mostrados en este documento 

# Introducción

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/005.png) *Figura 1 - Flujo CI/CD Rollback* 

Pipeline de Rollback APIM es un activo de DevOps que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps. 

Con el siguiente activo se puede aplicar una estrategia de reversión que consiste en degradar la versión actual del servicio. Esto generalmente sucede debido a fallas que son tan importantes que la versión actual no puede seguir funcionando. 

En este documento se describe los pasos a seguir configurar y ejecutar el pipeline de Rollback de APIM 

# Alcance

- El pipeline solo realiza rollback a proyectos publicados desde el pipeline de APIM. 
- El pipeline realiza rollback a nivel de fuentes en la rama principal(main) de Bitbucket. 
- El pipeline publica la versión que se especifica en el parámetro tag version. 

# Limitaciones

- Solo se soporta proyectos de API que tengan la estructura del proyecto recomendada. 

# Requisitos

- URL del repositorio de Bitbucket del proyecto de API. 
- Permisos para ejecutar el pipeline de rollback. 
- Tag de la versión hacia donde se quiere retroceder. 

**Configuraciones a nivel de Bitbucket:**
* solicitar al LT que se active la opción "Allow rewriting branch history" en la sección Branch permission, siguiendo los siguientes pasos
* Primer paso: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/pagina1.png) 

- Segundo paso: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/paso2.png) 

- Tercer paso: ( Configurar como se muestra la siguiente imagen) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/paso3.png) 

## Ejecución del Pipeline de Rollback APIM

El pipeline de Rollback APIM se encuentra en Jenkins en la sección de Plataforma en el entorno de producción, la ubicación es [https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/rollback_ApiDeployment/](https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/rollback_ApiDeployment/) 

El pipeline está compuesto por 3 etapas en su ejecución. En la primera etapa realiza la reversión del código fuente de su proyecto en la rama principal(**main**) hasta el tag versión especificado como parámetro de entrada. 

En la segunda etapa realiza el despliegue de la versión anterior del proyecto de API en la Azure API Management. Y en la última etapa publica y asocia las políticas que corresponden a la versión desplegada. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/006.png) *Figura 2 - Formulario del Pipeline de Rollback APIM* 

**Descripción de los parámetros de pipeline del entorno de producción:** 

- GIT URL **(requerido)**: La dirección url del repositorio de Bitbucket del proyecto, por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git) 

- TAG VERSION **(requerido): El tag de la versión hasta donde se quiere realizar la reversión del servicio.** 

- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM. 

- DELETE **(opcional)**: Si la casilla de versificación está activada elimina el API del servicio de Azure API Management. 

**¿Cuándo activar el parámetro DELETE?**
La casilla de verificación **DELETE** solo se recomienda activar en aquellas API que son revertidas hasta una versión inicial y no es necesario o importante mantener el API en el servicio de Azure API Management. [Previous
              
              
                Pipeline API Products](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-api-products/) [Next
              
              
                Pipeline despliegue de APIS en APIM](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Apim > Pipeline despliegue de APIS en APIM
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Apim/Pipeline despliegue de APIS en APIM.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/

# Pipeline despliegue de APIS en APIM

Fecha: 03-05-2022 15:55 

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de APIM. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline de APIM para sus proyectos de API. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 2.0 | 02/10/2022 | Versión Actualizada | Alex Paredes |
| 1.0 | 02/05/2022 | Versión inicial | Alex Paredes |
| ​ |  |  |  |
**** | # Contenido |  |  |  |
****[Introducción](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#introducci%C3%B3n) | - |  |  |  |
****[Requisitos Esenciales](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#requisitos-esenciales) | - |  |  |  |
****[Alcance](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#alcance) | - |  |  |  |
****[Limitaciones](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#limitaciones) | - |  |  |  |
****[Estructura Del Proyecto](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#estructura-del-proyecto) | - |  |  |  |
****[TDP-CLI para el arquetipo base del proyecto](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#tdp-cli-para-el-arquetipo-base-del-proyecto) | - |  |  |  |
****[Importando una nueva API desde Azure API Management](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#importando-una-nueva-api-desde-azure-api-management) | - |  |  |  |
****[Exportando políticas de una API nueva desde Azure API Management](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#exportando-pol%C3%ADticas-de-una-api-nueva-desde-azure-api-management) | - |  |  |  |
****[Publicar los archivos en el repositorio de Bitbucket](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#publicar-los-archivos-en-el-repositorio-de-bitbucket) | - |  |  |  |
****[Prefijos de Archivos y directorios](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#prefijos-de-archivos-y-directorios) | - |  |  |  |
****[Configuración de las propiedades del archivo OAS](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#configuraci%C3%B3n-de-las-propiedades-del-archivo-oas) | - |  |  |  |
****[Configuración de Secretos](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#configuraci%C3%B3n-de-secretos) | - |  |  |  |
****[Configuración de Productos](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#configuraci%C3%B3n-de-productos) | - |  |  |  |
****[Configuración de CORS](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#configuraci%C3%B3n-de-cors) | - |  |  |  |
****[Configuración de la versión del proyecto (API)](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#configuraci%C3%B3n-de-la-versi%C3%B3n-del-proyecto-api) | - |  |  |  |
****[Flujo de trabajo Gitflow](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#flujo-de-trabajo-gitflow) | - |  |  |  |
****[Funcionamiento](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#funcionamiento) | - |  |  |  |
****[Ramas de características(feature)](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#ramas-de-caracter%C3%ADsticasfeature) | - |  |  |  |
****[Ramas de publicaciones(release)](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#ramas-de-publicacionesrelease) | - |  |  |  |
****[Recomendaciones para limpieza de ramas](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#recomendaciones-para-limpieza-de-ramas) | - |  |  |  |
****[Ejecución del Pipeline de APIM](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#ejecuci%C3%B3n-del-pipeline-de-apim) | - |  |  |  |
****[Ejecución en el ambiente de desarrollo](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#ejecuci%C3%B3n-en-el-ambiente-de-desarrollo) | - |  |  |  |
****[Ejecución en el ambiente de certificación](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#ejecuci%C3%B3n-en-el-ambiente-de-certificaci%C3%B3n) | - |  |  |  |
****[Ejecución en el ambiente de producción](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/#ejecuci%C3%B3n-en-el-ambiente-de-producci%C3%B3n) | - |  |  |  |

# **Introducción**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/005.png) *Figura 1 - Flujo CI/CD APIM* 

Pipeline APIM es un activo de **DevOps** que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps. 

Con la siguiente integración se puede entregar despliegues de API continuamente a través de la automatización con **Azure API Management**. 

En este documento se describe el proceso de configuración y ejecución del Pipeline de APIM para que pueda interactuar con el repositorio de Bitbucket de su proyecto. Adicionalmente se describe el **flujo de trabajo** que se utiliza para gestionar las ramas del repositorio de Git. 

# **Requisitos Esenciales**

- Acceso al repositorio de Bitbucket 
- Acceso a la herramienta Jenkins 
- Herramienta TDP-CLI de línea de comandos 
- Opcionales:

  - **Si utiliza secretos con valores sensibles**, primero debe crearlos utilizando el pipeline de creación de secretos **APIM Secrets** de Jenkins. 
  - **Si utiliza productos**, primero debe crearlos utilizando el pipeline de creación de productos **APIM Products** de Jenkins. 

# **Alcance**

- El pipeline de APIM realiza la publicación de un proyecto de API desde el código fuente de un repositorio de git. 
- Gestiona automáticamente la creación de las ramas y etiquetado para las etapas de certificación y producción. 

# **Limitaciones**

- Solo se soporta proyectos nuevos o proyectos que sigan el lineamiento de la nomenclatura del nombre de API y se adapten a la estructura de repositorio requerida. 
- El pipeline de APIM no crea productos, por lo que es necesario haberlo creado previamente. 
- La creación y actualización de secretos solo se recomienda para valores no sensibles. 

# **Estructura Del Proyecto**

La estructura de directorios y archivos es requisito obligatorio para permitir la integración con el Pipeline de APIM. A continuación, se detalla el uso de la herramienta de generación de arquetipos y una explicación de cada directorio y archivo generado. 

## **TDP-CLI para el arquetipo base del proyecto**

La estructura se crea utilizando la herramienta de línea de comandos **[TDPCLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli)** que permite agilizar la generación de los arquetipos base para los proyectos de desarrollo de AD. Utilizando el comando **tdp api** *(Creación de un arquetipo de devops para apis.)* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/006.png) *Figura 2 - TDPCLI* 

El arquetipo base generado por la herramienta **TDP-CLI** nos crea la siguiente estructura de archivos y directorios que permite integrarse fácilmente con el pipeline de APIM. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/007.png) *Figura 3 - Estructura base de archivos* 

## **Importando una nueva API desde Azure API Management**

Los siguientes pasos son para APIs que ya se encuentran desplegadas y desean integrarse con el pipeline de APIM. 

Ingresar el servicio de Azure API Management y buscar el API que desea exportar. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/008.png) *Figura 4 - Exportar un API desde Azure API Management* 

En la siguiente ventana elegir el cuadro que dice **OpenAPI v3 (YAML),** se generará un archivo descargable que puede guardarlo en su dispositivo local. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/009.png) *Figura 5 - Tipos de archivos para exportar* 

Una vez que el archivo ya se encuentra descargado tiene que ubicarlo en la carpeta **contract**.** Previo al paso anterior es importante realizar el cambio de nombre del archivo de OpenAPI siguiendo la nomenclatura de los lineamientos de integración y añadiendo el prefijo **OAS**, por ejemplo **OAS-api-ne-enterprise-demodevops-oc.yml.** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/010.png) *Figura 6 - Ubicar el archivo de OpenAPI* 

## **Exportando políticas de una API nueva desde Azure API Management**

Para exportar las políticas el proceso también es manual y deberá hacerse para cada operación de su API, siguiendo los lineamientos de nombres de archivos que se explica más adelante en la sección de **Prefijos de Archivos y directorios.** 

El primer paso es exportar las políticas que afectan a todas las operaciones del API. Podemos acceder al contenido de la siguiente manera. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/004.png) *Figura 7 - Exportación de AllOperations.xml* 

Copiamos todo el contenido del cuadro que se muestra en la imagen y lo guardamos en la carpeta **policies** con el nombre de **Policy-allOperations.xml.** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/003.png) *Figura 8 - Ubicación de los archivos policies* 

El proceso se repite, pero esta vez para cada operación que tenga definido al menos una política. La asociación de nombres de archivos y operaciones se explica mas adelante en sección de **Prefijos de Archivos y directorios** en la figura 12. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/002.png) *Figura 9 - Exportación de políticas por operación* 

## **Publicar los archivos en el repositorio de Bitbucket**

Cuando ha finalizado los cambios necesarios en el arquetipo base tiene que crear un repositorio en Bitbucket y publicar los archivos en la rama principal(**main**) además de etiquetar el primer commit de la rama principal con una versión inicial, por ejemplo: **1.0**.**0** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/011.png) *Figura 10 -Etiquetado en el primer commit de la rama principal* 

A continuación, crear una nueva rama con el nombre **develop** a partir de la rama principal para heredar toda la estructura base del proyecto e iniciar con el desarrollo de las características. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/012.png) *Figura 11 - Rama develop ramificada desde la rama principal* 

## **Prefijos de Archivos y directorios**

Como se puede observar en la **figura 3**, los nombres de los archivos y directorios tienen prefijos que son obligatorios para la integración con el pipeline de APIM. 

- **Prefijo para los nombres de directorios:** 
- **v1:** es el nombre del** directorio donde se ubican los archivos de la versión 1.x.x del API. El nombre del directorio tiene como prefijo la letra “v” seguido de la versión Mayor. Más adelante se detalla como realizar la configuración del versionado del API. 
- **contract:** en este directorio** se almacena el archivo de especificación de OpenAPI. 
- **policies:** aquí se ubican los archivos que definen las políticas para las operaciones del API. 
- **Prefijos para los nombres de archivos:** 
- **OAS:** se utiliza como prefijo para los archivos OpenAPI Specification, seguido del nombre del API definido en los lineamientos de integración. 
- **Policy:** se utiliza como prefijo para los archivos donde se definen políticas que afectan a todas las operaciones o también para políticas que están asociadas a una operación en particular. El contenido de estos archivos no puede estar vacíos o de lo contrario el pipeline fallará al intentar asociar una política vacía con el API. En el arquetipo base que genera la herramienta **tdpcli** tenemos 2 políticas que podemos utilizar de ejemplo.

  - **Policy-allOperations.xml:** se usa este archivo para definir las políticas que afectan a todas las operaciones del API. 
  - **Policy-retrieveDevices.xml:** el nombre de este archivo está compuesto por el prefijo “Policy-” seguido del id de la operación con el cual se quiere asociar. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/013.png) *Figura 12 - Asociación de políticas especificas* 

## **Configuración de las propiedades del archivo OAS**

Es un requisito indispensable que todos los archivos de tipo OAS definan en su contenido la propiedad “**x-devops-properties**” como parte de la configuración e identificación de esta para permitir una correcta integración con el pipeline de APIM. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/014.png) *Figura 13 - Configuración x-devops-properties* 

- **Descripción de las propiedades x-devops-properties:**

  - **apiType:** en esta propiedad se especifica el tipo al que corresponde el API. Por Ejemplo, para tipo “negocio” su equivalente para ingresar en este campo seria: “ne”. 
  - **apiDomain:** el id del dominio con el cual se va a asociar el API.  El dominio también es conocido como producto en el servicio de Azure API Management. 
  - **apiName:** es el nombre que se va a asignar al API para identificarlo en el servicio de Azure API Management y también para identificar el versionset al cual corresponde. 
  - **apiPlatform:** esta propiedad representa el prefijo de la plataforma en la cual se está realizando el despliegue, por ejemplo “oc” para el ambiente cloud. 

## **Configuración de Secretos**

Los secretos se definen en el archivo **cfg/devops.properties** en la etapa de **“apimpolicy”** usando la opción de **“secrets”**.  Un secreto es equivalente a los **Named Values** del servicio Azure API Management. Los secretos se definen utilizando un nombre de **clave** seguido del **valor** y opcionalmente el **tipo** de secreto. 

**Consideraciones sobre el uso y creación de secretos:** 

- **Los secretos se crean o actualizan en cada ejecución** por cada ambiente en el que se ejecute. 
- Los secretos que tengan **valores sensibles** se deben crear previamente en el portal de **Azure API Management** y asociarlo en la definición en sus políticas de API. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/015.png) *Figura 14- Configuración de secretos* 

## **Configuración de Productos**

Así mismo los productos se definen en el archivo **cfg/devops.properties** en la etapa de “**apimimport**” utilizando como opción “**products**”. Los valores que se enumeran en la opción de productos representan al **ID del producto**, para especificar varios id de productos se utiliza el separador de coma (,). 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/017.png) *Figura 15 - Configuración de productos* 

## **Configuración de CORS**

La configuración de CORS permite definir los distintos orígenes que están habilitados para realizar solicitudes a contenido restringido. La configuración se define en el archivo **cfg/devops.properties** en la etapa de “**apimpolicy**” usando la opción “**cors.origin**” y enumerados de forma ascendente empezando por el número 0. Debe tener en cuenta que para que esta configuración pueda aplicarse necesita tener habilitado la política de control de acceso (CORS) y además debe permitir todos los orígenes de la siguiente forma * 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/019.png) *Figura 16- Configuración de control de acceso* 

# **Configuración de la versión del proyecto (API)**

El archivo **src/main.yml** es el responsable de definir la siguiente versión que será publicada en el servicio de Azure API Management. La propiedad **versión** es el numero con el cual se va a etiquetar la publicación una vez que pase a la rama principal. Además, también hace referencia a la carpeta desde donde se van a obtener las fuentes para la publicación. Por ejemplo, la versión mayor de **1.3.0** es “**1**” y hace referencia al directorio **src/v1** del proyecto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/021.png) *Figura 17 - Configuración de versión de API* 

# **Flujo de trabajo Gitflow**

Gitflow es un modelo de creación de ramas de Git en el que se utilizan varias ramas para separar el desarrollo de características y la rama principal de publicación.  Gitflow es recomendado para utilizarse en proyectos que tienen un ciclo de publicación programado, así también como una buena práctica recomendada por DevOps. 

## **Funcionamiento**

El lugar de tener una única rama principal(**main**), este flujo de trabajo utiliza 2 ramas para registrar el historial de cambios del proyecto. La rama principal es la rama oficial que contiene los cambios estables y la rama **develop** o desarrollo sirve como rama de integración de las distintas características(**feature**) que se van acumulando durante el ciclo de vida del proyecto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/023.png) *Figura 18 - Funcionamiento Gitflow* 

## **Ramas de características(feature)**

Toda nueva característica debe residir en su propia rama con una nomenclatura que pueda identificar el tipo y nombre de la característica. 

Las ramas **feature** siempre tienen que ramificarse desde la rama **develop** y cuando la característica ya está terminada, se vuelve a fusionar en la rama **develop** creando un nuevo **pull request** en la plataforma de Bitbucket y notificando al responsable para que pueda aprobar la solicitud. Sin embargo, el flujo de trabajo de Gitflow no termina aquí. 

Tenga en cuenta que las ramas **feature** nunca deben de interactuar con la rama principal(**main**) y la nomenclatura recomendada para nombrar una rama es, por ejemplo: **feature/**nombre-característica. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/024.png) *Figura 19 – Ramas de características(feature)* 

## **Ramas de publicaciones(release)**

**El siguiente proceso de publicación es realizado automáticamente por el pipeline de APIM y en esta sección se describe el proceso para fines de entendimiento.** 

Cuando la rama **develop** haya adquirido suficientes características para realizar una publicación (o se acerque una fecha de publicación predeterminada), se debe crear una nueva rama **release** a partir de la rama **develop.** 

Al crear esta rama, se inicia el ciclo de certificación, por lo que no pueden añadirse nuevas características una vez pasado este punto (en esta rama solo deben producirse las soluciones de errores, generación de documentación y otras tareas orientadas a la publicación). 

Cuando la rama **release** pasó el ciclo de certificación y está lista para un nuevo lanzamiento, se debe fusionar en la rama principal(**main**) y etiquetar con un numero de versión que se encuentra en el archivo **src/main.yml** del proyecto. Además, debería volver a fusionarse en la rama **develop** (este proceso es manual y depende del responsable realizar dicha fusión). 

La nomenclatura recomendada para nombrar una rama **release** es, por ejemplo: **release/**1.0.0-rc.1+commitHash 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/025.png) *Figura 20 - Ramas de publicación (release)* 

## **Recomendaciones para limpieza de ramas**

Es posible que pasado el tiempo se acumule en el repositorio muchas ramas que ya no tienen la necesidad de seguir existiendo. Para mantener un repositorio limpio y ordenado es importante que el responsable de realizar el **pull request** de la rama **feature** marque la casilla de “**Delete branch**”. Esta acción eliminará la rama automáticamente una vez que sus cambios pasen a pertenecer a la rama **develop**. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/031.png) *Figura 21 - Eliminar ramas feature* 

Además de las ramas de tipo **feature**, también es recomendable que un responsable pueda eliminar aquellas ramas de tipo **release** que no consiguieron llegar a la rama principal o no consiguieron pasar de la etapa de certificación. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/032.png) *Figura 22 - Eliminar ramas feature* 

# **Ejecución del Pipeline de APIM**

El pipeline de APIM se encuentra en Jenkins y está distribuido en 3 ambientes, la ubicación por cada ambiente es la misma, por ejemplo: **_/ApiGovernance/ApiDeployment.** El pipeline tiene un comportamiento distinto por cada ambiente y también el formulario varía entre cada uno de ellos. A continuación, se describe los parámetros y comportamiento por cada ambiente de ejecución. 

## **Ejecución en el ambiente de desarrollo**

El pipeline del ambiente de desarrollo por defecto realiza el despliegue del API y sus políticas en el servicio Azure API Management desde la rama **develop**. Además, también permite realizar un despliegue desde una rama **feature** para probar características de forma independiente. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/026.png) *Figura 23 – Formulario del pipeline de desarrollo* 

**Descripción de los parámetros del pipeline del ambiente de desarrollo:** 

- GIT URL **(requerido)**:  La dirección url del repositorio de Bitbucket del proyecto de API. Por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git) 
- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM. 
- FEATURE BRANCH **(opcional):** Casilla de verificación opcional para despliegues que se quieran realizar desde una rama **feature.** 
- FEATURE BRANCH NAME **(opcional):** En caso de que la casilla de verificación de FEATURE BRANCH esté activada el campo se convierte en **requerido** y aquí debe de especificarse el nombre de la rama **feature**. 

## **Ejecución en el ambiente de certificación**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/027.png) *Figura 24 - Formulario del pipeline de certificación* 

**Los parámetros requeridos para la ejecución son:** 

- GIT URL **(requerido)**:  La dirección url del repositorio de Bitbucket del proyecto de API. Por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git) 
- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM. 

El pipeline realiza 2 tareas importantes en su ejecución. 

- **En la primera tarea** automatiza el flujo de trabajo de **Gitflow** creando una rama **release** candidata para producción a partir de la rama de desarrollo(**develop**) y lo etiqueta con una marca de tiempo para diferenciar de otras publicaciones que tengan la misma versión. Al terminar la primera tarea nos mostrará información relacionada al flujo de trabajo como se muestra en la siguiente imagen. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/028.png) *Figura 25 - Log de salida del pipeline de Jenkins* 

**La información de salida del pipeline muestra:** 

- **Repository URL:** la dirección url del repositorio de origen. 
- **Api Version:**  la versión candidata para producción. 
- **Git Release Branch:** el nombre de la rama **release** que se ha publicado. 
- **Git Release Tag:** el tag con la información de marca de tiempo. 

*En este punto es importante que el responsable copie el nombre de la rama **release** (Git Release Branch) lo guarde localmente en un archivo con el nombre “**release.txt**” y lo adjunte al **CRQ** de **Remedy**. Porque luego se deberá utilizar como parámetro para ejecutar el pipeline del ambiente de producción.* 

- En la segunda tarea el pipeline realiza el despliegue del API y sus políticas en Azure API Management para el proceso de certificación. 

## **Ejecución en el ambiente de producción**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/029.png) *Figura 26 - Formulario del ambiente de producción* 

**Los parámetros requeridos para este ambiente son:** 

- GIT URL **(requerido)**:  La dirección url del repositorio de Bitbucket del proyecto de API. Por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git) 
- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM. 
- RELEASE BRANCH **(requerido):** *El nombre de este campo se obtiene desde el **CRQ** publicado por el responsable en la etapa de certificación en **Remedy**. Por ejemplo: **release/1.1.0-rc.1+abc.*** 

El pipeline ambiente de producción se comporta de forma similar al pipeline de certificación. También cuenta con 2 tareas muy importantes. 

- **En la primera tarea** automatiza el flujo de trabajo de **Gitflow** publicando en la rama principal(**main**) los cambios de la rama **release** que esté lista para llevar a producción. Por ejemplo, si se quiere llevar a producción la rama **1.2.3-rc.2+ d6c7c0a** nos mostrará la siguiente información en log de ejecución del pipeline. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/030.png) *Figura 27 - Salida del pipeline de producción* 

**Descripción del log de ejecución:** 

- **Repository URL:** muestra la dirección url del repositorio de origen. 
- **Api Version:** la versión que fue publicada en la rama principal del repositorio. 
- **Git Release Branch:** la rama certificada que se publicará en el ambiente de producción del servicio de Azure API Management. 
- **Git Release Tag:** el tag correspondiente a la rama **release** que se puede usar para obtener información adicional en caso de documentación o seguimiento. 

**En la última tarea** realiza el despliegue del API y sus políticas en el servicio de Azure API Management en el ambiente de producción. [Previous
              
              
                Rollback API Deployment](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/) [Next
              
              
                Eliminar una versión del APIM](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/apim-eliminar-version/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Apim > Eliminar una versión del APIM
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Apim/Eliminar una versión del APIM.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/apim-eliminar-version/

**El siguiente documento tiene como propósito guiar al lector en la ejecución del Pipeline de eliminación de versión de APIM en los ambientes de cert y prod.** 

**Está dirigido a los Lideres Técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de eliminar una versión en concreto del APIM en Certificación o Producción.** 

| Versión | Fecha | Autor |
| --- | --- | --- |
| 1.0 | 03/03/2025 | Daniel Márquez |

# Propósito

Para garantizar un buen manejo de versiones en las Apis del APIM, se establece el proceso de 'delete' para las versiones desplegadas ya deprecadas en el Azure Api Mangment. 

El job de delete de Apis necesita una serie de parámetros necesarios para su ejecución, mostrados en este documento. 

# Introducción

![Jenkins-Pipeline-DeleteApiDeployment-Flujo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/flujo-pipeline-apim-delete.png) 

*Figura 1 - Flujo del Pipeline de Delete APIM* 

El pipeline de Delete APIM es un activo de DevOps que pretende realizar la eliminación de una versión en específico en el APIM de algún api que ya no esté en uso, sin la necesidad de ejecutar un Rollback. 

En este documento se describe los pasos a seguir configurar y ejecutar el pipeline Delete de APIM. 

# Alcance

- El pipeline solo realiza la eliminación de versión a proyectos publicados desde el pipeline de APIM. 
- El pipeline realiza la eliminación de la versión utilizando las fuentes en las ramas 'develop' (para el ambiente de certificación) y 'main' (para el ambiente de producción) de Bitbucket. Esto es necesario para que el pipeline tome algunos valores de la configuración, como el API ID, API Name, etc... 
- El pipeline elimina la versión que se especifica en el parámetro VERSION_TO_DELETE. 

# Limitaciones

- Solo se soporta proyectos de API que tengan la estructura del proyecto recomendada. 

# Requisitos

- URL del repositorio de Bitbucket del proyecto de API. 
- Permisos para ejecutar el pipeline de rollback. 
- Número de la versión que se requiere eliminar. 

# Primer paso:

Ubicar el pipeline en la siguiente ruta: `integracion_[entorno]/Tools/DeleteApiDeployment`, tenga encuenta que solo está disponible para los entornos de cert y prod. 

![Jenkins-Pipeline-DeleteApiDeployment-Ubicacion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/ubicacion-pipeline-apim-delete.png) 

# Segundo paso:

Hacer click en el boton de 'Build with Parameters' o 'Construir con parámetros'. 

![Jenkins-Pipeline-DeleteApiDeployment-Ubicacion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/build-pipeline-apim-delete.png) 

# Tercer paso:

Llenar los parámetros requeridos por el pipeline, en este caso solicitará: 

- **GIT_URL**: Debe colocar la url del repositorio del api que desea eliminar su versión, es importante que mantenga el siguiente formato: "[https://bitbucket.org/proyecto/aplicacion-ejemplo.git](https://bitbucket.org/proyecto/aplicacion-ejemplo.git)" 

- **VERSION_TO_DELETE**: Debe de validar el nombre de la api a eliminar en Azure y tomar la version al final del nombre, por ejemplo:
    - Si en Azure el nombre del api es: 'api-ne-service-nombreservicio-oc-v1', solo se va a colocar '1'.
    - Si en Azure el nombre del api es: 'api-ne-customer-accountmanagement-oc-v1-pmx2', solo se va a colocar '1-pmx2'. 

![Jenkins-Pipeline-DeleteApiDeployment](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/assets/guideline/apim-eliminar-version/pipeline-apim-delete-params.png) [Previous
              
              
                Pipeline despliegue de APIS en APIM](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/) [Next
              
              
                Configuraciones De Permisos en Keyvault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Keyvault > Configuraciones De Permisos en Keyvault
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Keyvault/Configuraciones De Permisos en Keyvault.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/

# Configuraciones De Permisos en Keyvault

Fecha: 14-03-2023 16:24 

El propósito de este documento es guiar en la configuración de permisos en el azure keyvault para el uso del pipeline de copiado y actualización de secretos de keyvault
Este documento está dirigido al equipo de ingenieria, LT, arquitecto, developpers , operaciones y demás personal técnico que necesite configurar el componente de Azure Keyvault para que pueda integrarse con los pipeline  de copiado y actualización de secretos. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 07/02/2022 | Versión inicial | Alexis Huarac |
| 1.1 | 16/03/2023 | Versión inicial | Alexis Huarac |
| ​ |  |  |  |

## 1. Propósito

El propósito de este documento es guiar en la configuración de permisos en el azure keyvault para el uso del pipeline de copiado y actualización de secretos de keyvault. 

## 2. Requisitos

- Tener permisos de administrador en el componente de keyvault 

## 3. Configuraciones

Se debe de realizar los siguientes pasos para el componete de azure keyvault de cada mesa en los tres ambientes (DEV,CERT y PROD) 

- **Estos pasos se debe de realizar para brindarle permiso al service principal de la mesa y al service principal del aks** 

- **se debe de repetir los siguientes pasos por cada service principal mencionado** 

**3.1. Permisos a nivel de Access Policies**
Se debe de brindar permisos al service principal del aks y del propio azure keyvault de la mesa o tren, para ello se tiene que realizar los siguientes pasos 

a. Hacer click en Access Policies (Politicas de Acceso) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/AccessPolicies.png) 

b. Hacer click en crear y seleccionar el template "**Key & secret Managment**" y seleccionar los valores que se muestran en la imagen referencial 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/crearPoliticas_1.png) 

c. En la siguiente opción, agregar el service principal que se va a brindar permiso  ya sea el service principal de la mesa o del aks 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/crearPoliticas_2.png) 

d. Darle click en siguiente y finalizar dando en **create** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/crearPoliticas_3.png) 

**3.2. Permisos a nivel del IAM** 

A nivel del  **Access control (IAM)** se debe de brindar permisos al service principal del aks y del propio azure keyvault de la mesa o tren, para ello se tiene que realizar los siguientes pasos 

a. Hacer click en **Access control (IAM)** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/permisosIAM.png) 

b. Se debe de seleccionar la opción **Role Assignments** y crear un role de tipo contributor  para el service principal del aks y keyvault ( se adjunta imagen referencial) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/iam3.png) [Previous
              
              
                Eliminar una versión del APIM](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/apim/apim-eliminar-version/) [Next
              
              
                Pipeline Actualizar secretos en KeyVault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/update-secrets-keyvault/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Keyvault > Pipeline Actualizar secretos en KeyVault
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Keyvault/Pipeline Actualizar secretos en KeyVault.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/update-secrets-keyvault/

# Pipeline Actualizar secretos en KeyVault

Fecha: 23-07-2021 16:03 

El propósito de este documento es guiar en el uso del Pipeline para actualizar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran actualizar secretos de azure keyyvault. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|22/07/2021|Versión inicial|Alexis Huarac|
​ 

### # 1. Propósito

El propósito de este documento es guiar en el uso del Pipeline para actualizar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran actualizar secretos de azure keyyvault. 

### 2. Requisitos

- [Accesos a bitbucket para la actualización de fuentes](https://ad-tdp.azurewebsites.net/lineamientos/devops/solicitud-de-accesos2) 

- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline kv-secrets-update en los tres ambientes (dev, cert y prod) 

**Nota: El pipeline kv-secrets-update se encuentra en la carpeta tools dentro de las carpetas individuales por ambiente dev, cert y prod  **      

### 3. Alcance de funcionalidad requeridas

- [Lineamiento Plataforma: Configuraciones en Keyvault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/update-secrets-keyvault/#) 

### 3. Flujo del pipeline

1. Ingresar al pipeline kv-secrets-update que se encuentra en la carpeta tols dentro de cada carpeta individual ([team]_dev/Tools/kv-secrets-update) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/update-secrets-keyvault/UpdateSecret.png) 

1. Ingresar al log de la ejecución y posicionarse hasta la sección "**Descargar archivo de secretos**" y hacer click para descargar el archivo properties con todas las keys del Keyvault por ambiente seleccionado 
2. Abrir el archivo properties descargado y actualizar las keys con los valores correctos como se muestra en la siguiente imagen 
3. Una vez finalizado la actualización del archivo, dirigirse nuevamente en el log de la ejecución y seleccionar en la opción Input como se muestra en la siguiente imagen 
4. Una vez finalizado la ejecución del job, los valores de los secretos ya se encuentran actualizados 

Nota: 
El archivo properties lista todas las keys activas de los secretos del Keyvault por ambiente
Solo actualizar las key que necesiten por cada pase
No ingresar salto de lineas en el archivo properties 

Nota: 
* [team] : Es el nombre de la carpeta en jenkins que usa la mesa
* La ejecución de este pipeline solo copia los secretos que no se encuentren en el keyvault destino

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Keyvault > Pipeline copia de secretos entre KeyVault
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Keyvault/Pipeline copia de secretos entre KeyVault.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/

# Pipeline copia de secretos entre KeyVault

Fecha: 22-07-2021 09:44 

El propósito de este documento es guiar en el uso del Pipeline para copiar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran copiar secretos de keyyvault entre ambientes 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|22/07/2021|Versión inicial|Alexis Huarac|
​ 

### # 1. Propósito

El propósito de este documento es guiar en la configuración y uso del Pipeline para copiar los secretos registrados en keyvault.
Este documento está dirigido a los LT, Certificador y Operaciones que requiran copiar secretos de keyyvault entre ambientes 

### 2. Requisitos

- [Accesos a bitbucket para la actualización de fuentes](https://ad-tdp.azurewebsites.net/lineamientos/devops/solicitud-de-accesos2) 
- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline kv-secrets-copy en los tres ambientes (dev, cert y prod)

**Nota: El pipeline kv-secrets-copy se encuentra en la carpeta tools dentro de las carpetas individuales por ambiente dev, cert y prod  **      

### 3. Alcance de funcionalidad requeridas

- [Lineamiento Plataforma: Configuraciones en Keyvault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/#) 

### 3. Flujo del pipeline

- Pipeline [team]_dev/Tools/kv-secrets-copy : 
Este pipeline solo es informativo 

- Pipeline [team]_cert/Tools/kv-secrets-copy : 

#### La ejecución del pipeline en el ambiente de certificación copia los secretos(llave y valor) del keyvault de dev hacia cert

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/devopsDiagrams.png) 

- Pipeline [team]_prod/Tools/kv-secrets-copy : 

#### La ejecución del pipeline en el ambiente de producción copia los secretos(llave y valor) del keyvault de cert hacia prod

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/devopsDiagrams-KV-cert-prod.png) 

Nota: 
* [team] : Es el nombre de la carpeta en jenkins que usa la mesa
* La ejecución de este pipeline solo copia los secretos que no se encuentren en el keyvault destino 

### 4. Ejecución del pipeline

Ubicarse en el pipeline kv-secrets-copy y seleccionar la opción **"Construi ahora"** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/pipelineCopiarSecretos.png) 

### 5. Siguiente paso

Una vez ejecutado el pipeline se debe de realizar la actualización de los secretos, utlizar el siguiente Modelo Operativo para realizar la actualización de secretos: [Pipeline Actualización de Secretos en Keyvault](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/pipeline-actualizar-secretos-en-keyvault)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Keyvault > Pipeline generico de copia de secretos entre KeyVault
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Keyvault/Pipeline generico de copia de secretos entre KeyVault.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/

# Pipeline genérico de copia de secretos entre KeyVault

Fecha: 05-01-2023 11:24 

El propósito de este documento es guiar en el uso del pipeline genérico para copiar los secretos registrados en Key vault. Este documento está dirigido a los LT, Certificador y Operaciones que requieran copiar secretos entre Key vaults sin importar el ambiente, ni el nombre del recurso Key Vault. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|05/01/2023|Versión inicial|Hans Farro|
​ 

## 1. Propósito

El propósito de este documento es guiar en el uso del pipeline genérico para copiar los secretos registrados en Key vault. Este documento está dirigido a los LT, Certificador y Operaciones que requieran copiar secretos entre Key vaults sin importar el ambiente, ni el nombre del recurso Key Vault. 

## 2. Requisitos

- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline kv-secrets-copy-generic en los tres ambientes (dev, cert y prod) 

**Nota: El pipeline kv-secrets-copy-generic se encuentra en la carpeta tools dentro de las carpetas individuales por ambiente dev, cert y prod ** 

- Los recursos Keyvaults ya sea el de origen (donde se extraera todos los secretos) y destino (donde se copiara todos los secretos) deben existir bajo la misma subscripción y grupo de recursos. 

## 3. Flujo del pipeline genérico de secretos

El flujo de pipeline genérico de copia de secretos valida que tanto Key Vault de origen como destino se encuentren bajo el mismo grupo de recursos y la subscripcion de Azure, el pipeline copiará todos los secretos del recurso de Azure Key Vault de origen al de destino, además se asegurar de que Jenkins tenga los permiso para copiar los secretos de un lado a otro. A continuacion, se muestra el flujo de referencia.
![Flujo de copia de secretos](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/Flujodecopiadesecretosgenerico.png) 

```
1
2
3
4
5
```

```
Nota: 
* Subscripcion A: Es la subscripcion de Azure al cual pertenece la mesa.
* [equipo] : Es el nombre de la carpeta solo el prefijo en jenkins que usa la mesa. Por ejemplo: la carpeta integracion_dev, de aqui podemos sacar el prefijo **integracion**.
* [ambiente] : Es el nombre de la carpeta solo el sufijo en Jenkins, donde dev hace referencia al entorno de desarrollo, cert a certificacion y prod a produccion
* La ejecución de este pipeline solo copia los secretos que no se encuentren en el keyvault destino.

```
|  |  |

## 4. Ejecución del pipeline

1. 

Ubicarse en el pipeline kv-secrets-copy-generic y seleccionar la opción "Construir con parametros"
 ![Build with parameters](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/secretscopygenercBuildwithparameters.png) 
2. 

Completar los campos con 1. el nombre del recurso Key Vault de origen y 2. el nombre del recurso Key Vault de destino (donde se copiarán los secretos)
![Input parameters](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/ParametersJenkins.png) 
3. 

Clic en "Construir o Build" y validar en los logs de la ejecución que se haya terminado con exito.
![Log copy secrets](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/logscopysecretsgeneric.png) 
[Previous
              
              
                Pipeline copia de secretos entre KeyVault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/copy-secrets-keyvault/) [Next
              
              
                Rollback Generic](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Rollback > Rollback Generic
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Rollback/Rollback Generic.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/

# Rollback:Generic

Fecha: 07-11-2021 16:17 

El propósito de este documento es guiar en la configuración del proceso de rollback para la capa Frontend, Properties CFG y Microservicios Berserker.
Este documento está dirigido a los LT,Operador, arquitecto, developpers , operaciones y demás personal técnico que requira conocer el proceso de rollback. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|2020|Versión inicial|Arquitectura|
|2.0|07/11/2021|Se hace actualiza la documentación|Alexis Huarac|
​ 

## 1. Propósito

Para garantizar un proceso de DevOps con la continuidad y calidad esperada, se establece el proceso de rollback para los proyectos Frontend, Properties CFG y Microservicios Berserker.. 

Para poder realizar este proceso es necesario partir de una estructura de ramas con acuerdos claros de subidas, merges, tags, del código fuente. En principio la herramienta base para este proceso es Bitbucket y los acuerdos de trabajo principales están basado en GitFlow. 

El job de rollback frontend necesita una seria de parámetros necesarios para su ejecución, mostrados en este documento 

## 2. Pasos Previos a la ejecución del pipeline

Se debe de realizar las siguientes configuraciones previas en el repositorio a la ejecución del pipeline 

#### 2.1 Brindar permisos a nivel de las ramas

- Ingresar a la sección de "Branch Restrictions", 
- Dar permisos al grupo arquitecturadigital y activar el check "Allow rewriting branch history"
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/rollback_Generic.png) 

## 3. Procedimiento Rollback para Frontend y Microservicios de la mesa Berserker

Para realizar rollback a nivel de proyectos Frontend de todas las mesas y Microservicios de la mesa Berserker se tiene que realizar los siguientes pasos 

1. Rollback de fuentes: Ejecutar el Pipeline Rollback-Generic para regresar las fuentes a un tag específico, completando los siguientes parámetros como se muestra en la siguiente imagen 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/rollbackGeneric.png) 

Link: [https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/Rollback-Generic/](https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/Rollback-Generic/) 

1. Rollback de Aplicación: Luego de haber ejecutado el paso anterior, ejecutar el pipeline de su proyecto ya sea Frontend o algun microservicio de Berserker
Ejemplo: 
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/Frontend.png) 

## 4. Procedimiento Rollback para properties de CFG

Para realizar rollback de las fuentes del proyecto properties CFG se debe de ejecutar el siguiente paso 

1. Rollback de fuentes: Ejecutar el Pipeline Rollback-Generic para regresar las fuentes a un tag específico, completando los siguientes parámetros como se muestra en la siguiente imagen 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/rollbackGeneric.png) [Previous
              
              
                Pipeline generico de copia de secretos entre KeyVault](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/keyvault/gen-copy-secrets-keyvault/) [Next
              
              
                Pipeline Rollback Centralizado](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/rollback/rollback-central/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Rollback > Pipeline Rollback Centralizado
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Rollback/Pipeline Rollback Centralizado.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/rollback/rollback-central/

# Pipeline Rollback Centralizado

Fecha: 22-04-2024 12:31 

El propósito de este documento es guiar en el proceso de rollback de los diferentes
pipelines que se tiene en los flujos de DevOps.
Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y equipo de testing y demás personal técnico que necesite realizar un
rollback de un pipeline. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|22/04/2024|Versión inicial|Alexis Huarac| 

## PROPÓSITO

El propósito de este documento es guiar en el proceso de rollback de los diferentes pipelines que se tiene en los flujos de DevOps.
Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y equipo de testing y demás personal técnico que necesite realizar un
rollback de un pipeline. 

# **Alcance**

- Realizar rollback de diferentes pipelines Backend, Frontend y Mobile. 

# **1. Rollback Backend**

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/Rollback/RollbackBackend** 

## **Ambiente Productivo:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/rollbackBackedn.png) 

### **Pasos para ejecutar**

1. Seleccionar el pipeline RollbackBackend 
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase 
3. En el parámetri TAG ingresar el tag de la versión a donde realizará reversión de fuentes en **Bitbucket** 
4. Click en la opción **Ejecutar** 

## **Ambiente Certificación:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/RollbackBackend_certi.png) 

### **Pasos para ejecutar**

1. Seleccionar el pipeline RollbackBackend 
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase 
3. En el parámetri RELEASE_BRANCH ingresar un release estable generado previamente en el ambiente de certificación 
4. Click en la opción **Ejecutar** 

# **2. Rollback Frontend**

La ubicación del Pipeline es la siguiente: **[mesa]_[ambiente]/Rollback/RollbackFrontend** 

## **Ambiente Productivo:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/RollbackFrontend_Prod.png) 

### **Pasos para ejecutar**

1. Seleccionar el pipeline RollbackBackend 
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase 
3. En el parámetri TAG ingresar el tag de la versión a donde realizará reversión de fuentes en **Bitbucket** 
4. Click en la opción **Ejecutar** 

## **Ambiente Certificación:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/rollback/rollback-central/rollbacFrontend_cert.png) 

### **Pasos para ejecutar**

1. Seleccionar el pipeline RollbackBackend 
2. En el parametro NAME ingresar el nombre del **pipeline** ejecutado en el pase 
3. En el parámetri RELEASE_BRANCH ingresar un release estable generado previamente en el ambiente de certificación 
4. Click en la opción **Ejecutar** 
[Previous
              
              
                Rollback Generic](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/rollback/rollback-generic/) [Next
              
              
                Pipelines validacion Azure SP](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/tools/pipelines-validacion-azure-sp/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Azure > Utilitarios > Pipelines validacion Azure SP
**Ruta original:** `Lineamiento/Pipelines CICD/Azure/Utilitarios/Pipelines validacion Azure SP.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/tools/pipelines-validacion-azure-sp/

# Pipelines validacion Azure SP

## Introducción

La siguiente página tiene como objetivo definir e instruir el uso de los pipelines de validación de Credenciales de Azure Service Principal. 

A través de este pipeline se puede validar por dominios (equipos) las credenciales que esten registradas en Jenkins y que tengan azure en su nombre, este pipeline permite loguearse con cada una de esas credenciales para validar su estado y posteriormente almacenarlas en un Table Storage. 

## Ubicación del Pipeline

El pipeline se encuentra ubicado en las siguiente rutas:
    - Pipeline para validar y actualizar en el table storage todas las credenciales: Genesis_dev/Tools/validate-credentials.
    - Pipeline para validar el estado actual de las credenciales: {team}_dev/Tools/validate-azure-credentials 

### Pipeline para validar y actualizar en el table storage todas las credenciales

![Pipeline de actualización](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/serviceprincipal/pipeline-de-actualizacion.png) 

El pipeline de validación/actualización de Credenciales nace como una solución para el equipo de Devops ante los errores de pipelines que suelen surgir por credenciales expiradas. 

La función de este pipeline es realizar una (1) prueba de todas las credenciales de Azure registradas en Jenkins y validar cuales son las credenciales que están OK, EXPIRADAS o con ERROR. Al finalizar la ejecución guardará el estatus de todas estas credenciales en una tabla de Table Storage para poder consultarse. 

Este pipeline está programado para ejecutarse 3 veces a la semana de manera automática (Lunes, Miércoles y Viernes a las 8 am aprox.) y se encuentra en /Genesis_dev/Tools/validate-credentials. 

El pipeline también permite la opción de recibir como parametro consultar y actualizar en el table storage de un equipo en específico. 

### Pipeline para validar el estado actual de las credenciales

![Pipeline de validación por equipo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/serviceprincipal/pipeline-de-consulta.png) 

El pipeline de validación de Credenciales, en este caso, para las mesas, nace como una solución para los equipos puedan autogestionarse en el conocimiento del estatus de las credenciales de Azure de sus mesas. 

La función de este pipeline es realizar una consulta a la tabla de Table Storage en donde están todas las credenciales registradas para poder consultar el estatus, el pipeline automáticamente validará el equipo que está consultando para regresarle los resultados de sus credenciales. 

![Resultado de consulta](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/serviceprincipal/validacion-pipeline-credenciales.png) [Previous
              
              
                Pipeline Rollback Centralizado](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/azure/rollback/rollback-central/) [Next
              
              
                Adicion de propiedades para pipelines de Motor](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/add-prop-pipeline-motor/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Openshift > Microservicios > Adicion de propiedades para pipelines de Motor
**Ruta original:** `Lineamiento/Pipelines CICD/Openshift/Microservicios/Adicion de propiedades para pipelines de Motor.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/add-prop-pipeline-motor/

# Adición de propiedades para pipelines de Motor

Fecha: 05-03-2024 08:49 

El siguiente documento tiene como propósito guiar al lector en la configuración del stage de **despliegue** para los pipelines de Backend de Motor y cualquier otro equipo que desee realizar despliegues en Openshift dentro del ambiente Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar stage de despliegue en los pipelines para Openshift. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|05/03/2024|Versión inicial|Daniel Márquez|
​ 

## **REQUISITOS:**

•   Tener un pipeline ya establecido para el ambiente OnPremise destinado a Openshift sin el stage de 'Delivery'.  

## **CONSIDERACIONES:**

•   Solo se realizarán modificaciones dentro del archivo **devops.properties**. 
•   Para el presente documento se utiliza como ejemplo la mesa "genesis" y el ambiente de desarrollo (dev) 

## **PASO A PASO:**

1. Se debe de modificar el archivo **devops.properties** para agregar el stage de 'Delivery' donde se van a incluir las siguientes propiedades: 

- dev.stages.delivery.type=**openshift** -- Esto le indicará al pipeline que el despliegue se realizará en openshift, el realizará el despliegue en el ambiente de desarrollo, ya que se está especificando para el stage dev. 

- dev.stages.delivery.project=nombre_del_namespace (Ejemplo: genesis-dev) -- Esto le indicará al pipeline en que namespace realizará el despliegue. 

- dev.stages.delivery.requestCpu=cpu_request (Ejemplo: 100) -- Esto le indicará cuánto cpu será asignado al despliegue. 

- dev.stages.delivery.limitCpu=cpu_limit (Ejemplo: 500) -- Esto indicará que no debe superar el consumo de 0.5 cpu, para el despliegue. 

- dev.stages.delivery.requestMemory=memory_request (Ejemplo: 128) -- Esto indicará la memoria que será asignada al despliegue. 

- dev.stages.delivery.limitMemory=memory_limit (Ejemplo: 512) -- Esto indicará que no debe superar el consumo de 512 mb, para el despliegue. 

- dev.stages.delivery.volumeName=nombre_del_volumen (Ejemplo: genesis-dev-pvc) -- Esto indicará el volumen dentro de Openshift que será asignado al despliegue. 

- dev.stages.delivery.volumePath=ruta_del_volumen (Ejemplo: /tdp) -- Esto indicará a que ruta será asignada el volumen persistente indicado en la linea anterior. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/add-prop-pipeline-motor/difference_props.png)

---

# SECCION: Lineamiento > Pipelines CI/CD > Openshift > Microservicios > Configuracion para el despliegue del Pipeline
**Ruta original:** `Lineamiento/Pipelines CICD/Openshift/Microservicios/Configuracion para el despliegue del Pipeline.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/

# Configuración para el despliegue del Pipeline

Fecha: 07-11-2022 22:22 

El siguiente documento tiene como propósito guiar al lector en la configuración del Pipeline de Backend en Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar el archivo devops.properties para ejecutar el pipeline. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 4.0 | 05/03/2024 | Agregadas opciones para volumenes persistentes y actualizacion de imagenes de pipelines para Hotfix en cert y redeploy en prod. | Daniel Márquez |
| 3.0 | 03/01/2023 | Versión inicial | Gerald Ortiz |
| 2.0 | 22/11/2022 | Versión inicial | Gerald Ortiz |
| 1.0 | 07/11/2022 | Versión inicial | Gerald Ortiz |
| ​ |  |  |  |
**** | ## REQUISITOS: |  |  |  |
| •   Registrar el service account del ocp por ambiente en jenkins (coordinar con operaciones). |  |  |  |

## **CONSIDERACIONES:**

•   Se debe de utilizar la [versión 2.0 del workflow devops](https://ad-tdp.azurewebsites.net/lineamientos/devops/workflow-devops-2-0) 
•   Se debe tener creada la carpeta cfg 
•   Dentro de la carpeta cfg, se debe tener los archivos Dockerfile, devops.properties y sonar.properties 
•   La versión dentro del archivo pom.xml debe tener la nomenclatura X.Y.Z 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/Captura78.PNG) 

## **ARCHIVO DEVOPS.PROPERTIES**

1. Ubicarse en la rama develop dentro del repositorio del ms 
2. Crear el archivo devops.properties dentro de la carpeta “cfg” 
3. Variable “codequality”sirve para indicar si el pipeline pasa por el stage de CodeQuality. En caso no necesitar que el pipeline pase por el stage de CodeQuality se puede establecer la variable en false. 

```
1
```

```
codequality=false

```
|  |  |

4.  Variables para indicar los stages por donde se ejecuta el pipeline:

```
1
2
3
```

```
dev.flow=build,publish,delivery 
cert.flow=build,publish,delivery
prod.flow=build,publish,delivery 

```
|  |  |

**Ambiente Desarrollo** 

1. Variables de sonarqube 

```
1
2
```

```
dev.stages.scan.type=sonar 
dev.stages.scan.command=sonar-scanner -X -Dproject.settings=cfg/sonar.properties -Dhttp.proxyHost=10.226.14.59 -Dhttp.proxyPort=8080 -Dhttp.nonProxyHosts=".gp.inet|127.0.0.1|10.4.82.0/25|10.0.0.0/8|172.30.0.0/16|LNXSRPVMO0049.gp.inet"

```
|  |  |

1. Variables de la etapa Build 

```
1
2
```

```
        dev.stages.build.type=maven_openshift
        dev.stages.build.commandParams=clean install -DskipTests=true

```
|  |  |

1. Variables de la etapa Publish 

```
1
```

```
        dev.stages.publish.type=maven_lib_artifactory

```
|  |  |

1. Variables de la etapa Delivery. Tener en consideración que las variables de requestCpu, limitCpu, requestMemory y limitMemory si no se colocan tomará valores por defecto de CPU y memoria establecidos en el pipeline. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
```

```
# Esto le indicará al pipeline que el despliegue se realizará en openshift, el realizará el despliegue en el ambiente de desarrollo, ya que se está especificando para el stage dev.
        dev.stages.delivery.type=openshift 
# Esto le indicará al pipeline en que namespace realizará el despliegue.
        dev.stages.delivery.project=genesis-dev 
# Esto le indicará cuánto cpu será asignado al despliegue.
        dev.stages.delivery.requestCpu=100 
# Esto indicará que no debe superar el consumo de 0.5 cpu, para el despliegue.
        dev.stages.delivery.limitCpu=500 
# Esto indicará la memoria que será asignada al despliegue.
        dev.stages.delivery.requestMemory=128 
# Esto indicará que no debe superar el consumo de 512 mb, para el despliegue.
        dev.stages.delivery.limitMemory=512 
# Esto indicará el volumen dentro de Openshift que será asignado al despliegue.
        dev.stages.delivery.volumeName=genesis-dev-pvc 
# Esto indicará a que ruta será asignada el volumen persistente indicado en la linea anterior.
        dev.stages.delivery.volumePath=/tdp 

```
|  |  |

**Ambiente Certificación** 

1. Variables de sonarqube 

```
1
2
```

```
        cert.stages.scan.type=sonar
        cert.stages.scan.command=sonar-scanner -Dproject.settings=cfg/sonar.properties

```
|  |  |

1. Variables de la etapa Build 

```
1
2
```

```
        cert.stages.build.type=maven_openshift
        cert.stages.build.commandParams=clean install -DskipTests=true

```
|  |  |

1. Variables de la etapa Publish 

```
1
```

```
        cert.stages.publish.type=maven_lib_artifactory

```
|  |  |

1. Variables de la etapa Delivery. Tener en consideración que las variables de requestCpu, limitCpu, requestMemory y limitMemory si no se colocan tomará valores por defecto de CPU y memoria establecidos en el pipeline. 

```
1
2
3
4
5
6
7
8
```

```
        cert.stages.delivery.type=openshift 
        cert.stages.delivery.project=genesis-dev 
        cert.stages.delivery.requestCpu=100 
        cert.stages.delivery.limitCpu=500 
        cert.stages.delivery.requestMemory=128 
        cert.stages.delivery.limitMemory=512 
        cert.stages.delivery.volumeName=genesis-cert-pvc 
        cert.stages.delivery.volumePath=/tdp 

```
|  |  |

**Ambiente Producción** 

1. Variables de la etapa Build 

```
1
2
```

```
        prod.stages.build.type=maven_openshift
        prod.stages.build.commandParams=clean install -DskipTests=true

```
|  |  |

1. Variables de la etapa Publish 

```
1
```

```
        prod.stages.publish.type=maven_promote

```
|  |  |

1. Variables de la etapa Delivery. Tener en consideración que las variables de requestCpu, limitCpu, requestMemory y limitMemory si no se colocan tomará valores por defecto de CPU y memoria establecidos en el pipeline. 

```
1
2
3
4
5
6
7
8
```

```
        prod.stages.delivery.type=openshift 
        prod.stages.delivery.project=genesis-dev 
        prod.stages.delivery.requestCpu=100 
        prod.stages.delivery.limitCpu=500 
        prod.stages.delivery.requestMemory=128 
        prod.stages.delivery.limitMemory=512 
        prod.stages.delivery.volumeName=genesis-prod-pvc 
        prod.stages.delivery.volumePath=/tdp 

```
|  |  |

**Ejemplo de archivo devops.properties** 

```
        codequality=false
        dev.flow=build,publish,delivery
        cert.flow=build,publish,delivery
        prod.flow=build,publish,delivery 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
```

```
# ####################### DEVELOPMENT ####################### #
# Scan
    dev.stages.scan.type=sonar
    dev.stages.scan.command=sonar-scanner -X -Dproject.settings=cfg/sonar.properties -Dhttp.proxyHost=10.226.14.59 -Dhttp.proxyPort=8080 -Dhttp.nonProxyHosts=".gp.inet|127.0.0.1|10.4.82.0/25|10.0.0.0/8|172.30.0.0/16|LNXSRPVMO0049.gp.inet"
# Build
    dev.stages.build.type=maven_openshift
    dev.stages.build.commandParams=clean install -DskipTests=true
# Publish
    dev.stages.publish.type=maven_lib_artifactory
# Delivery
    dev.stages.delivery.type=openshift 
    dev.stages.delivery.project=genesis-dev 
    dev.stages.delivery.requestCpu=100 
    dev.stages.delivery.limitCpu=500 
    dev.stages.delivery.requestMemory=128 
    dev.stages.delivery.limitMemory=512 
    dev.stages.delivery.volumeName=genesis-dev-pvc 
    dev.stages.delivery.volumePath=/tdp
# ####################### CERTIFICATION ####################### #
# Scan
    cert.stages.scan.type=sonar
    cert.stages.scan.command=sonar-scanner -Dproject.settings=cfg/sonar.properties
# Build
    cert.stages.build.type=maven_openshift
    cert.stages.build.commandParams=clean install -DskipTests=true
# Publish
    cert.stages.publish.type=maven_lib_artifactory
# Delivery
    cert.stages.delivery.type=openshift 
    cert.stages.delivery.project=genesis-dev 
    cert.stages.delivery.requestCpu=100 
    cert.stages.delivery.limitCpu=500 
    cert.stages.delivery.requestMemory=128 
    cert.stages.delivery.limitMemory=512 
    cert.stages.delivery.volumeName=genesis-cert-pvc 
    cert.stages.delivery.volumePath=/tdp
# ####################### PRODUCTION ####################### #
# Build
    prod.stages.build.type=maven_openshift
    prod.stages.build.commandParams=clean install -DskipTests=true
# Publish (Promote)
    prod.stages.publish.type=maven_promote
# Delivery
    prod.stages.delivery.type=openshift 
    prod.stages.delivery.project=genesis-dev 
    prod.stages.delivery.requestCpu=100 
    prod.stages.delivery.limitCpu=500 
    prod.stages.delivery.requestMemory=128 
    prod.stages.delivery.limitMemory=512 
    prod.stages.delivery.volumeName=genesis-prod-pvc 
    prod.stages.delivery.volumePath=/tdp

```
|  |  |

``` 

## **ARCHIVO DOCKERFILE**

•   Crear el archivo “Dockerfile” dentro de la carpeta cfg 

```
1
2
3
4
5
6
7
8
9
```

```
        FROM openjdk:17-jdk-slim
        LABEL maintainer="TDP"
        ARG APP_FILE_NAME=app.jar
        ARG APP_ENV
        RUN echo "APP_ENV = ${APP_ENV}"
        RUN echo "America/Lima"  /etc/timezone
        COPY ${APP_FILE_NAME} /app.jar
        ENV JAVA_OPTS=""
        ENTRYPOINT [ "sh", "-c", "java $JAVA_OPTS -Djava.security.egd=file:/dev/./urandom -jar /app.jar --spring.cloud.config.uri=http://172.22.58.20:9090 --spring.cloud.config.profile=${APP_ENV}" ]

```
|  |  |

## **ARCHIVO SONAR.PROPERTIES**

•   Crear el archivo “sonar.properties” dentro de la carpeta cfg 
•   Tener en consideración que la variable sonar.projectName corresponde al nombre del registro que se creará en SonarQube 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
        maven.test.skip=true
# datos del proyecto
        sonar.host.url=http://10.226.12.46:9000
# sonar
        sonar.tests=src/test/java
        sonar.sources=src/main/java
        sonar.java.binaries=target
        sonar.coverage.jacoco.reportPaths=target/jacoco.exec
        sonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml
# codificacion
        sonar.sourceEncoding=UTF-8
# librerias
        sonar.java.libraries=/home/jenkins/.m2/repository/org/projectlombok/lombok/1.18.20/lombok-1.18.20.jar

```
|  |  |

## **EJECUTAR PIPELINE EN EL AMBIENTE DESARROLLO**

1. Si se desea ejecutar el pipeline desde una rama feature en específico se debe marcar la opción "FEATURE_BRANCH" o en caso no se seleccione esta opción, se ejecutará por defecto desde la rama develop 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/pipeline_deploy_dev_2.png) 

## **EJECUTAR PIPELINE EN EL AMBIENTE CERTIFICACIÓN**

1. El pipeline se ejecutará automáticamente al dar clic en el botón construir 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/pipeline_deploy_cert_2.png) 

1. Como resultado generará un rama release con la nomenclatura release/ 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/Captura71.PNG) 

## **EJECUTAR PIPELINE EN EL AMBIENTE PRODUCCIÓN**

1. Cuando se ejecute el pipeline, pedirá una rama release (generada en el ambiente de certificación), la cual se integrará en la rama master. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/pipeline_deploy_prod_2.png) 

1. Al finalizar se integrará la rama release colocada en el paso anterior con la rama master. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/Captura77.PNG) [Previous
              
              
                Adicion de propiedades para pipelines de Motor](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/add-prop-pipeline-motor/) [Next
              
              
                Requisitos de configuracion de OCP y secretos de jenkins](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Openshift > Microservicios > Requisitos de configuracion de OCP y secretos de jenkins
**Ruta original:** `Lineamiento/Pipelines CICD/Openshift/Microservicios/Requisitos de configuracion de OCP y secretos de jenkins.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/

# Requisitos de configuración de OCP y secretos de jenkins

Fecha: 04-11-2022 16:32 

El siguiente documento tiene como propósito guiar al lector en la configuración del Pipeline de Backend en Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar el ocp y los secretos de jenkins. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 6.0 | 22/03/2024 | Versión Actualizada | Daniel Márquez |
| 5.0 | 03/01/2023 | Versión Actualizada | Gerald Ortiz |
| 4.0 | 22/11/2022 | Versión Actualizada | Gerald Ortiz |
| 3.0 | 10/11/2022 | Versión Actualizada | Gerald Ortiz |
| 2.0 | 07/11/2022 | Versión Actualizada | Gerald Ortiz |
| 1.0 | 04/11/2022 | Versión inicial | Gerald Ortiz |

##### **CONFIGURACIÓN DE OPENSHIFT**

**Consideraciones:** 
•   La configuración de openshift la debe realizar el equipo de operaciones 
•   Para el presente documento se utiliza como ejemplo la mesa genesis y el ambiente de desarrollo (dev) 
•   Tener en consideración que, para la creación del **Proyecto**, **ServiceAccount** y **RoleBiding** se debe utilizar un **usuario con privilegios de administrador** para evitar errores de permisos 

1. 

**CREAR UN PROYECTO EN OPENSHIFT** (En caso de no existir) 

a. Ir a la sección de "projects" y dar clic en la sección de "create project"
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura37.PNG) 

b. En el campo "name" colocar el nombre de la mesa y el ambiente( < mesa >-< ambiente > ) y dar clic en el botón "create"
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura38.PNG) 
2. 

**CREAR EL SERVICEACCOUNT** (En caso de no existir) 

a. Ir a la sección de User Management -> ServiceAccounts, seleccionar el proyecto creado en el paso anterior y dar clic en el botón "Create ServiceAccount" 
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura40.PNG) 

b. Colocar el nombre de "jenkins-op" y dar clic en el botón "create" 
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura41.PNG) 
3. 

**CREAR EL ROLEBINDING** 

a. Ir a la sección de User Management -> RoleBinding, seleccionar el proyecto creado y dar clic en el botón "create binding"
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura42.PNG) 

b. Completar los siguientes campos y dar clic en el botón "create": 

```
1
2
3
4
5
6
```

```
  Name: Colocar "jenkinsAdmin"     
  Namespace: Elegir el proyecto creado     
  Role Name: Seleccionar "admin"     
  Subject: Seleccionar "ServiceAccount"     
  Subject namespace: Seleccionar el proyecto creado     
  Subject name: Colocar el nombre del ServiceAccount creado (jenkins-op)

```
|  |  |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura43.PNG) 
4. 

**PROBAR CONEXIÓN AL PROYECTO DE OPENSHIFT** 

a. Ir a la sección workloads -> secrets, selecionar el proyecto creado y entrar en el primer secret "Jenkins-op-token"
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura44.PNG) 

b. Copiar el token
  ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura45.PNG) 

c. Ir a command line tools -> copy login command -> display token -> copiar el server 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura46.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura47.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura48.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura49.PNG) 

d. Ejecutar el siguiente comando para probar la conexión al proyecto de openshift **oc login --server=XXXX --insecure-skip-tls-verify=true --token=XXXXX** (En las opción de server colocar el server copiado en la opción "c" y en la opción de token copiar el token de la opción "b")
    ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura50.PNG) 

##### **CONFIGURACIÓN DE JENKINS**

**Consideraciones:** 
•   La configuración de los secretos en jenkins la debe realizar el equipo de operaciones 
•   Para el presente documento se utiliza como ejemplo la mesa "genesis" y el ambiente de desarrollo (dev) 

1. 

**CREAR UN DOMINIO EN JENKINS** (En caso de no existir)
    En caso de no existir el dominio del team en el Jenkins, debe crearse, para ello debe acceder a: Administrar Jenkins -> Manage Credentials -> Jenkins -> System (Add Domain) 
    ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/administrar_jenkins.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/manage_credentials.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/scopes_credentials.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/add_cred_to_domain.png) 

Debe agregarse el nombre del team en minúsculas, en este caso: 'genesis', agregar una descripción y hacer click en OK. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/creating_domain.png) 
2. 

**SELECCIONANDO EL DOMINIO DONDE GUARDAR LAS CREDENCIALES**
    Ir a Administrar Jenkins -> Manage Credentials -> Bajamos al final -> Stores scoped to Jenkins -> Seleccionamos nuestro team 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura51.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura52.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/select_scope.png) 
3. 

**CREANDO CREDENCIALES EN JENKINS**
    Elegir add credentials -> completar los campos -> dar clic en ok
    Tener en cuenta que project_name es el project el cual tiene asignado la ServiceAccount, puede ser genesis-dev-2, genesis-qa-2, etc... 

Kind -> Secret Text   

  Secret -> Colocar el token del secret jenkins-op-token generado en openshift    

  ID -> ocpcreds-< project_name >   (Ejemplo: ocpcreds-genesis-qa-3)

  Description -> ocpcreds- < project_name >   
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/Captura55.PNG) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/creds-ocp.png) 
[Previous
              
              
                Configuracion para el despliegue del Pipeline](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/conf-deploy-pipeline/) [Next
              
              
                Pipelines de despliegue y rollback para APP Nativo](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/pipeline-app-native/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Playstore > App Nativo > Pipelines de despliegue y rollback para APP Nativo
**Ruta original:** `Lineamiento/Pipelines CICD/Playstore/App Nativo/Pipelines de despliegue y rollback para APP Nativo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/pipeline-app-native/

# Pipeline de despliegue y rollback de Dito

## Introducción

El siguiente contenido tiene como objetivo explicar el paso a paso del despliegue y rollback de una aplicación nativa Android, pudiendo comprender los pasos que se realiza al desplegar un cambio y rollback, asi como debe registrarse correctamente en la ficha GDC. 

## Despliegue de pipeline APP Nativo

El despliegue de un app nativo consta en 5 etapas que varian de acuerdo al ambiente donde nos encontremos o carpeta de Jenkins. 

### Desarrollo / Certificación

Etapa 1 - Checkout: Se clona el repositorio de Bitbucket de la aplicacion nativa desde la rama *develop* o rama *feature/** como parametro en desarrollo o *hotfix/** en certificación como parametro. 

Etapa 2 - Build: 

1. 

Carga de propiedades del proyecto  

Se leen parámetros desde devops.properties y gradle.properties: 

buildType = release (inicialmente). 

fileExtension = apk (formato de archivo para APK). 

type = android_native_v2. 

assemblyFlavor = prodPlay.
2. Configuración del build 

Se establece el modo de compilación en Debug  (aunque inicialmente se cargó release). 

buildType final: Debug. 

Versión del proyecto: FE-Simple 1.5.0.14 . 

Tipo de proyecto: projectType = app. 

Extensión del archivo de salida: APK  (fileExtension = apk). 
2. 

Preparación del entorno  

Se ajusta el script gradlew para sistemas Unix (dos2unix).

  Se otorgan permisos de ejecución al script: chmod +x ./gradlew. 
3. 

Búsqueda de configuración de firma  

Se busca la configuración de firma (signingConfigs) en build.gradle, utilizando variables de entorno como KEYSTORE_PWD y KEYSTORE_ALIAS. 
4. 

Lectura de archivos de configuración  

Se procesa el archivo app/build.gradle.kts (configuración de Gradle en Kotlin). 
5. 

Ejecución del build  

Se limpia cualquier build previo con ./gradlew clean.

  Se compila y empaqueta la aplicación en un APK  usando el comando:  

```
1
```

```
./gradlew :app:assembleProdPlayDebug --stacktrace

```
|  |  |

Etapa 3 - Publish: 

1. 

Configuración de Artifactory  

Se obtiene el servidor de Artifactory desde la configuración de Jenkins:
  ArtifactorySecure.

  Se define el tipo de artefacto como APK  (fileExtension: apk). 
2. 

Preparación del artefacto  

Se especifica la variante de compilación: 

Flavor : prodPlay. 

Build Type : debug. 

Se nombra el archivo del artefacto: Como por ejemplo ProdPlayDebug-FE-Simple-1.5.0.19-125.apk 
3. 

Publicación en Artifactory  

Se establece el repositorio a publicar: Como por ejemplo berserkers-mobile-qan-local. 

Se define la ruta de publicación: telefonica/(nombre_de_aplicacion)/(nombre_del_artefacto).apk. 

Se envía el artefacto usando cURL  con autenticación básica: 

```
1
```

```
curl -X PUT -H "Authorization: Basic YWRtaW46U2FsdGVkX1..." -T ProdPlayDebug-FE-Simple-1.5.0.19-125.apk https://[url-de-artifactory]/ProdPlayDebug-FE-Simple-1.5.0.19-125.apk

```
|  |  |

Etapa 4 - Promote release: 

Se generá una rama release y un releas tag a partir del ultimo commit que tenemos en la rama develop o hotfix (si es que se indico como parametro). Para asegurar la integridad del release branch se realiza un git merge --no-ff para simular el merge con master o main. 

### Producción

Etapa 1 - Checkout: Se clona el repositorio de Bitbucket de la aplicacion nativa desde la rama release que se indico como parametro **RELEASE_BRANCH** 

Etapa 2 - Build: 

1. 

Carga de propiedades del proyecto 

Se leen las propiedades desde devops.properties y gradle.properties para configurar parámetros como: 

type = android_native_v2 

buildType = release 

projectType = app 

fileExtension = aab (formato de archivo para AndroiApp Bundle) 

assemblyFlavor = prodPlay (variante de compilación). 
2. 

Configuración inicial del build 

Se establece el modo de compilación en Release  y se confirma la versión del proyecto. 
3. 

Preparación del entorno 

Se ajusta el script gradlew para su ejecución en sistemas Unix (dos2unix) y se otorgan permisos de ejecución. 
4. 

Búsqueda de configuración de firma 

Se busca la configuración de firma (signingConfigs) en el archivo build.gradle, utilizando variables de entorno como KEYSTORE_PWD y KEYSTORE_ALIAS para firmar la aplicación. 
5. 

Lectura de archivos de configuración 

Se procesa el archivo app/build.gradle.kts (configuración de Gradle en Kotlin) para aplicar ajustes específicos del proyecto. 
6. 

Ejecución del build 

Se limpia cualquier build previo con ./gradlew clean.

  Se compila y empaqueta la aplicación en un Android App Bundle (AAB)  usando el comando:  

```
1
```

```
./gradlew :app:bundleProdPlayRelease --stacktrace --SigningConfig=release

```
|  |  |

El proceso finaliza exitosamente generando el archivo .aab listo para publicación. 

Etapa 3 - Promote Production: 

Se promueve los cambios de producción en el repositorio de Bitbucket, se efecturará el cambio tomando como base la rama release y luego se unirá con la rama de master o main y creará el tag con la versión que se indica. 

## Rollback de pipeline APP Nativo

El rollback de un app nativo consta de 2 etapas o stages en Jenkins, los cuales tendran como objetivo común revertir los cambios a nivel de fuente Git. 

Etapa 1 - Prepare: 

Se realiza un clonación del repositorio de Bitbucket que se indico como parametro **GIT URL** 

Etapa 2 - Rollback: 

Se realiza la reversion a nivel de fuente usando el comando de git reset --hard a la version de tag **TAG** que se coloco y luego se publican estos cambios en el repositorio de Bitbucket **GIT URL**. 

Una vez finalizado el rollback a nivel de fuentes es necesario desplegar el cambio del APP con una nueva version a subir en play store y homologar a nivel de git con la rama principal (master o main). Para lograr ello es necesario hacer un redespliegue en producción usando el [Pipeline de despliegue de app nativo](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/pipeline-app-native/#despliegue-de-pipeline-app-nativo) 

## Ficha de gestión de cambio (GDC) APP Nativo

Para realizar la gestión de un cambio en el APP Nativo debemos especificar correctamente las rutas de pipeline de despliegue y rollback respectivamente: 

### Despliegue

RUTA PIPELINE → Es el enlace de Jenkins donde se encuentra el pipeline de APP Nativo que queremos desplegar. 

RELEASE BRANCH → Es la rama relase que se generó en el OUTPUT del pipeline de certificación. 

REPLAY → Es la ejecución nuevamente del cambio desde la rama master o main. 

### Rollback

RUTA PIPELINE → Es el enlace de Jenkins donde se encuentra el pipeline de rollback que queremos desplegar, para una aplicación nativa será el pipeline Rollback-generic. 

GIT URL → Es el enlace del repositorio de Bitbucket de la aplicacion nativa, siempre debe terminar con un **.git**. 

TAG → Es el tag de Git que existe en el repositorio de Bitbucket (GIT URL) al cual queremos regresar o revertir. 

DELETE → Colocar NO dado que no aplica por no ser ni un microservicio ni azure function. 

### Ejemplo de ficha GDC con despliegue y rollback

![alt text](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/assets/guideline/pipelines/gdc-pipeline-app-native.png) 

[Ficha Ágil GDC v11](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/assets/guideline/pipelines/devopsManualFichaAgilv3.11.xlsx) o descargarlo desde el siguiente enlace: [https://telefonicaperu.atlassian.net/wiki/spaces/DEV/pages/2541223947/Ficha+gil+DevOps](https://telefonicaperu.atlassian.net/wiki/spaces/DEV/pages/2541223947/Ficha+gil+DevOps) [Previous
              
              
                Requisitos de configuracion de OCP y secretos de jenkins](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/openshift/microservicios/conf-ocp-secrets-jenkins/) [Next
              
              
                Creacion de cuenta de servicio en Play Console](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/create-account/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Playstore > App Nativo > Creacion de cuenta de servicio en Play Console
**Ruta original:** `Lineamiento/Pipelines CICD/Playstore/App Nativo/Creacion de cuenta de servicio en Play Console.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/create-account/

# Creación de cuenta de servicio en Play Console

Fecha: 25-11-2022 19:04 

El proposito de este documento es guiar en la creación de cuenta de servicio en la consola Google Play para publicar una aplicación Android. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|25/11/2022|Versión inicial|Hans Farro|
​ 

## 1. Propósito

El proposito de este documento es guiar en la creación de cuenta de servicio en la consola Google Play para publicar una aplicación Android. 

## 2. Requisitos

- Cuenta creada en la consola Google Play 

## 3. Pasos para crear una cuenta de servicio

1. Ir a la console de Google Play ([https://play.google.com/console](https://play.google.com/console)) e iniciar sesion. 

![Step 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step1.png) 

1. Clic en Acceso a la API. 

![Step 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step2.png) 

1. Luego en Credenciales nos ubicaremos en Cuentas de servicio, clic en **Aprender a crear cuentas de servicio**. 

![Step 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step3.png) 

1. Clic en Google Cloud Platform 

![Step 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step4.png) 

1. Detalles de la cuenta de servicio 

![Step 5](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step5.png) 

1. Otorgar roles a la cuenta de servicio 

![Step 6](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step6.png) 

1. Otorgar a usuarios, colocar como usuario a el correo de la cuenta de servicio 

![Step 7](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step7.png) 

1. Ubicar las claves de la cuenta de servicio y crea una clave nueva. 

![Step 8](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step8.png) 

1. Elegir JSON y clic en CREAR, luego se nos descargar un archivo JSON el cual guardaremos y utilizaremos para la credencial de Jenkins que permite el despliegue de la aplicacion en tienda. 

![Step 9](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step9.png) 

Nota: Para la credencial de Jenkins **${team}-serviceaccount-email** es necesario colocar el correo electronico de la cuenta de servicio creada, donde ${team} es el nombre de la mesa. 

![Correo electronico cuenta de servicio](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/correoelectronicocuentadeservicio.png) 

1. Administracion de permisos de la cuenta de servicio. 

![Step 10](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step10.png) 

1. Conceder permisos de administrador a la cuenta de servicio. 

![Step 11](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step11.png) 

1. Enviar la invitacion al correo electronico de la cuenta de servicio 

![Step 12](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step12.png) 

1. Agregar permisos de la aplicacion. 

![Step 13](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/playstore/app-native/create-account/step13.png) [Previous
              
              
                Pipelines de despliegue y rollback para APP Nativo](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/pipeline-app-native/) [Next
              
              
                Pipeline para despliegues en Weblogic](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Weblogic > Pipeline para despliegues en Weblogic
**Ruta original:** `Lineamiento/Pipelines CICD/Weblogic/Pipeline para despliegues en Weblogic.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/

# Pipeline para despliegues en Weblogic

Fecha: 05-03-2024 11:09 

El siguiente documento tiene como propósito guiar al lector en la configuración para los pipelines de Backend de Wic y cualquier otro equipo que desee automatizar los despliegues en Weblogic dentro del ambiente Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar los pipelines para Weblogic. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|05/03/2024|Versión inicial|Daniel Márquez|
​ 

## **REQUISITOS:**

• Tener el repositorio ya cargado en el control de versiones Bitbucket.  

## **CONSIDERACIONES:**

• Se debe de utilizar la [versión 2.0 del workflow devops](https://ad-tdp.azurewebsites.net/lineamientos/devops/workflow-devops-2-0) 
• Se debe tener creada la carpeta cfg dentro del repositorio 
• Dentro de la carpeta cfg, se debe tener los archivos devops.properties y sonar.properties. 
• La versión dentro del archivo pom.xml debe tener la nomenclatura X.Y.Z. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/cfg_files.png) 

## **ARCHIVO DEVOPS.PROPERTIES**

1. Ubicarse en la rama develop dentro del repositorio del ms  
2. Crear el archivo devops.properties dentro de la carpeta “cfg”  
3. Variables para indicar los stages por donde se ejecuta el pipeline:  

```
1
2
3
```

```
>       dev.flow=build,publish,delivery
>       cert.flow=build,publish,delivery
>       prod.flow=build,publish,delivery

```
|  |  |

**Ambiente Desarrollo** 

1. Variables de la etapa Build 

```
1
2
```

```
>       dev.stages.build.type=maven_lib_artifactory
>       dev.stages.build.commandParams=clean install -DskipTests=true

```
|  |  |

1. Variables de la etapa Publish 

```
1
```

```
>       dev.stages.publish.type=maven_lib_artifactory

```
|  |  |

1. Variables de la etapa Delivery. 

```
1
```

```
>       dev.stages.delivery.type=weblogic_op

```
|  |  |

**Ambiente Certificación** 

1. Variables de la etapa Build  

```
1
2
```

```
>       cert.stages.build.type=maven_lib_artifactory 
>       cert.stages.build.commandParams=clean install -DskipTests=true 

```
|  |  |

1. Variables de la etapa Publish   

```
1
```

```
>       cert.stages.publish.type=maven_lib_artifactory 

```
|  |  |

1. Variables de la etapa Delivery 

```
1
```

```
>       cert.stages.delivery.type=weblogic_op 

```
|  |  |

**Ambiente Producción** 

1. Variables de la etapa Publish 

```
1
```

```
>       prod.stages.publish.type=maven_promote

```
|  |  |

1. Variables de la etapa Delivery 

```
1
```

```
>       prod.stages.delivery.type=weblogic_op

```
|  |  |

**Ejemplo de archivo devops.properties** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
```

```
>       dev.flow=build,publish,delivery
>       cert.flow=build,publish
>       prod.flow=publish
>       
>       # ####################### DEVELOPMENT ####################### #
>       
>       # Build
>       dev.stages.build.type=maven_lib_artifactory
>       dev.stages.build.commandParams=clean install -DskipTests=true
>       
>       # Publish
>       dev.stages.publish.type=maven_lib_artifactory
>       
>       # Delivery
>       dev.stages.delivery.type=weblogic_op
>       
>       # ####################### CERTIFICATION ####################### #
>       
>       # Build
>       cert.stages.build.type=maven_lib_artifactory
>       cert.stages.build.commandParams=clean install -DskipTests=true
>       
>       # Publish
>       cert.stages.publish.type=maven_lib_artifactory
>       
>       # Delivery
>       cert.stages.delivery.type=weblogic_op
>       
>       # ####################### PRODUCTION ####################### #
>       
>       # Publish (Promote)
>       prod.stages.publish.type=maven_promote
>       
>       # Delivery
>       prod.stages.delivery.type=weblogic_op

```
|  |  |

## **ARCHIVO SONAR.PROPERTIES**

•   Crear el archivo “sonar.properties” dentro de la carpeta cfg 
•   Tener en consideración que la variable sonar.projectName corresponde al nombre del registro que se creará en SonarQube 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
>       maven.test.skip=true
>       # datos del proyecto
>       sonar.host.url=http://10.226.12.46:9000
>       # sonar
>       sonar.tests=src/test/java
>       sonar.sources=src/main/java
>       sonar.java.binaries=target
>       sonar.coverage.jacoco.reportPaths=target/jacoco.exec
>       sonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml
>       # codificacion
>       sonar.sourceEncoding=UTF-8
>       # librerias
>       sonar.java.libraries=/home/jenkins/.m2/repository/org/projectlombok/lombok/1.18.20/lombok-1.18.20.jar

```
|  |  |

## **EJECUTAR PIPELINE EN EL AMBIENTE DESARROLLO**

***En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD​*** 

1. Si se desea ejecutar el pipeline desde una rama feature en específico se debe marcar la opción "FEATURE_BRANCH" o en caso no se seleccione esta opción, se ejecutará por defecto desde la rama develop 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/pipeline_deploy_dev.png) 

## **EJECUTAR PIPELINE EN EL AMBIENTE CERTIFICACIÓN**

***En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD​*** 

1. El pipeline se ejecutará automáticamente al dar clic en el botón construir 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/pipeline_deploy_cert.png) 

1. Como resultado generará un rama release con la nomenclatura release/-rc.<#build>. La versión se obtiene del archivo pom.xml y el build es un contador que aumentará en 1 por cada ejecución. Esta rama release generada es la que se promoverá a la rama master cuando se ejecute el pipeline en producción 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/release_branch_pipeline.png) 

## **EJECUTAR PIPELINE EN EL AMBIENTE PRODUCCIÓN**

***En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD​*** 

1. Cuando se ejecute el pipeline, pedirá una rama release (generada en el ambiente de certificación), la cual se integrará en la rama master. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/pipeline_prod.png) 

1. Al finalizar se integrará la rama release colocada en el paso anterior con la rama master. 
[Previous
              
              
                Creacion de cuenta de servicio en Play Console](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/app-native/create-account/) [Next
              
              
                Registro de credenciales para WebLogic](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Weblogic > Registro de credenciales para WebLogic
**Ruta original:** `Lineamiento/Pipelines CICD/Weblogic/Registro de credenciales para WebLogic.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/

# Registro de credenciales para WebLogic

Fecha: 04-03-2024 15:17 

El siguiente documento tiene como propósito guiar al lector en la configuración del Pipeline de Backend para Weblogic en el ambiente Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar credenciales de Weblogic y los secretos de jenkins. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|04/03/2024|Versión inicial|Daniel Márquez|
​ 

## **REQUISITOS:**

•   Las credenciales del usuario de weblogic y su password (Deben ser iguales que las credenciales ssh) 

## **CONSIDERACIONES:**

•   La configuración de los secretos en jenkins la debe realizar el equipo de operaciones 
•   Para el presente documento se utiliza como ejemplo la mesa "genesis" y el ambiente de desarrollo (dev) 

## **PASO A PASO:**

1. En caso de no existir el dominio del team en el Jenkins, debe crearse, para ello debe acceder a: Administrar Jenkins -> Manage Credentials -> Jenkins -> System (Add Domain) 
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/administrar_jenkins.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/manage_credentials.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/scopes_credentials.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/add_domain_cred.png) 

Debe agregarse el nombre del team en minúsculas, en este caso: 'genesis', agregar una descripción y hacer click en OK. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/creating_domain.png) 

1. Ir a Administrar Jenkins -> Manage Credentials -> Jenkins -> Team ( Aqui debe elegirse el team asignar, en este caso de ejemplo: Genesis, en caso de no existir, seguir los pasos en indicados en el punto anterior (0) ) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/administrar_jenkins.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/manage_credentials.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/scopes_credentials.png) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/add_cred_to_domain.png) 

1. Elegir add credentials -> Completar los campos -> Dar clic en ok  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/adding_credentials.png) 

Para credenciales de login
        Kind -> Username with Password 
        Username -> Colocar el nombre del usuario del servidor de Weblogic (El usuario debe poder conectarse por SSH y al weblogic)

        Password -> Colocar el password del usuario (El usuario debe poder conectarse por SSH y al weblogic)

        ID -> wblcreds- < mesa > - < app > - < ambiente >

        Description -> wblcreds- < mesa > - < app > - < ambiente >  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/creating_data_cred.png) 

Para hostname (IP) servidor de weblogic
*(En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD)*

        Kind -> Secret Text

        Secret -> Colocar el ip del servidor de Welogic (Por ejemplo: 123.34.567.89)

        ID -> wblconnx - < mesa > - < mesa > - < ambiente >

        Description -> wblconnx - < mesa > - < mesa > - < ambiente >
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/creating_hostname_cred.png) [Previous
              
              
                Pipeline para despliegues en Weblogic](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/) [Next
              
              
                Flujo Backup Rollback BD mysql](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/flow-bk-rollback-mysql/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Magento > Flujo Backup Rollback BD mysql
**Ruta original:** `Lineamiento/Pipelines CICD/Magento/Flujo Backup Rollback BD mysql.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/flow-bk-rollback-mysql/

# Flujo Backup Rollback BD mysql

Fecha: 05-09-2023 18:27 

El propósito de este documento es guiar en la configuración e ejecución de pipeline para generar Backup de BD mysql y Resturación de Backup de BD mysql. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y demás personal técnico que necesite hacer rollback de Una BD mysql 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|07/02/2023|Versión inicial|Willy Ramos|
|2.0|13/08/2023|Actualización de la Documentación|Alexis Huarac|
​ 

## 1. PROPÓSITO

El propósito de este documento es guiar en hacer uso de los pipelines de generación de backup de BD mysql y asi mismo restaurar un backup de BD mysql 

## 1.1  Requisitos previos:

### 1.1.1 Aprovisionar File Share:

Solicitar al equipo de ingenieria (dev y cert) y operaciones(prod) el aprovisionamiento de un fileShare, se le debe de proporcionar el identificador el siguiente identificador para su creación  "**backupdb**" 

**Nomenclatura:**  sc + team+ backupdb + jobEnv (ambiente)
Ejemplo: scgenesisbackupdbdev 

### 1.1.2. Registrar los siguientes secretos en su respectivo ambiente de KV

- Host: [APPLICATION]–[DATABASE]-[HOST] 
- Name: [APPLICATION]–[DATABASE]-[NAME] 
- Pasword: [APPLICATION]–[DATABASE]-[PASWORD] 
- Username [APPLICATION]–[DATABASE]-[USERNAME] - usuario de bd con permisos de generar y restaurar backup de BD 

### 1.1.3. Solicitar creación de usuario de base de datos

Solicitar al responsable de la administración de la BD la generación de un usuario de tipo admin para la generación de backup de BD y restauración de BD, no se debe de usar el usuario sysadmin. 

Luego de tener el usuario de Base de datos, proceder en actualizar el usuario correspondiente como se indica en el punto 1.1.2 

## 2.1. PIPELINES IMPLICADOS:

### 2.1.1. Pipeline de generación de Backup

En el campo versión, ingresar una versión para el backup a generar, durante la ejecución del pipeline
 se realizará una tarea de asignar a la aplicación de magento en modo de mantenimiento, luego procederá con la
 generación de backup
 ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/flow-bk-rollback-mysql/generateBackup.png) 

### 2.1.2. Pipeline de Rollback de BD

En el campo versión, ingresar la versión de backup generado en el paso anterior
 ![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/flow-bk-rollback-mysql/restoreBackup.png)

---

# SECCION: Lineamiento > Pipelines CI/CD > Magento > Rollback pipeline magento
**Ruta original:** `Lineamiento/Pipelines CICD/Magento/Rollback pipeline magento.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/

# Rollback pipeline magento

Fecha: 13-02-2023 15:26 

El propósito de este documento es guiar el pipeline de rollback de despliegue de nuevas versiones de Magento que realizará la reversión de fuentes de su repositorio dado un tag de git. Este documento está dirigido a los LT, arquitecto, developers, operaciones y demás personal técnico que necesite revertir cambios sobre el despliegue de Magento. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|13/02/2023|Versión inicial|Hans Farro|
​ 

## 1. Descripción

El pipeline de rollback de despliegue de nuevas versiones de Magento realizará la reversión de fuentes de su repositorio dado un tag de git, luego se aplicará los parches de kubernetes con la versión basado en la propiedad de magentoAppVersion del archivo devops.properties. 

## 2. Prerequisitos

- Tagear el commit en Bitbucket del repositorio container-images-tdp. 
- Asegurar que la propiedad magentoAppVersion. 

## 3. Alcance

- El pipeline de Rollback magento, no realiza rollback de componentes externos o algun servicio PaaS (AKS, blob storage, BD postgres) 

## 4. Procedimiento de ejecución

1. Ubicar la vista platform y seleccionar la carpeta platform_prod. 

![Paso 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso1.png) 

1. Ubicar el pipeline Rollback-magento y dar clic. 

![Paso 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso2.png) 

1. En el pipeline Rollback-magento clic en Build with Parameters 

![Paso 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso3.png) 

1. Especificar los parámetros del pipeline de rollback magento 

GITURL: URL del repositorio del repositorio de Bitbucket. Por defecto la URL del repositorio será [https://bitbucket.org/telefonica-peru/container-images-tdp.git](https://bitbucket.org/telefonica-peru/container-images-tdp.git).
TAG: Tag de Git al cual queremos hacerle el rollback. Por defecto el tag será v1.0. **El valor por defecto se puede borrar y colocar el tag del commit al cual quiere realizar el rollback. 

![Paso 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso4.png) 

1. Visualizar que la ejecución haya finalizado correctamente 

Verificar que la ejecución haya finalizado y que las etapas Checkout, Rollback y Delivery estén de color verde. 

![Paso 5](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso5.png) [Previous
              
              
                Flujo de Backup y Rollback de BD](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/flow-bk-rollback-bd/) [Next
              
              
                Pipeline para despliegue de aplicacion de magento](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/pipeline-app-magento/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Magento > Pipeline para despliegue de aplicacion de magento
**Ruta original:** `Lineamiento/Pipelines CICD/Magento/Pipeline para despliegue de aplicacion de magento.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/pipeline-app-magento/

# Pipeline para despliegue de aplicacion de magento

Fecha: 28-09-2022 13:35 

El propósito de este documento es guiar en el uso del pipeline para despliegue de aplicacion de magento.
Este documento está dirigido a los LT, Certificador y Operaciones que necesiten realizar el despliegue inicial en un AKS (Azure Kubernetes Service) o simplemente hacer despliegues evolutivos de la aplicacion de magento. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|28/09/2022|Versión inicial|Hans Farro|
​ 

### # 1. Propósito

El propósito de este documento es guiar en el uso del pipeline para despliegue de aplicacion de magento.
Este documento está dirigido a los LT, Certificador y Operaciones que necesiten realizar el despliegue inicial en un AKS (Azure Kubernetes Service) o simplemente hacer despliegues evolutivos de la aplicacion de magento. 

### 2. Requisitos

- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline **deploy-magento-app** en los tres ambientes (dev, cert y prod) que se encuentra ubicado en la carpeta de Ecommerce. 

### 3. Diagrama de flujo de CI/CD

![Flujo de CI/CD para el despliegue inicial de magento](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/pipeline-app-magento/FlujodeCICDparaeldespliegueinicialdemagento.png) 

### 4. Propiedades de devops

Referencia de propiedades de devops para realizar el despliegue inicial de magento para el ambiente de desarrollo

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
```

```
magentoBaseVersion=2
magentoAppVersion=2.44

# ####################### CI/CD ####################### #
dev.flow=install,build,initialdeploy

# #################### DEVELOPMENT #################### #
# Install
dev.stages.install.type=magento_aks
dev.stages.install.mysqlHost=msql-magentodbbk-dev.mysql.database.azure.com
dev.stages.install.webHost=myownhost.com

# Build
dev.stages.build.type=magento_docker
dev.stages.build.mysqlHost=msql-magentodbbk-dev.mysql.database.azure.com
dev.stages.build.redisHost=redis-genesis-cache-dev.redis.cache.windows.net

# Initial Deploy
dev.stages.initialdeploy.type=magento_k8s

```
|  |  |

Referencia de propiedades de devops para realizar el despliegue evolutivo de nuevas versions de la aplicacion magento para el ambiente de desarrollo

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
magentoBaseVersion=2
magentoAppVersion=2.44

# ####################### CI/CD ####################### #
dev.flow=build,delivery

# #################### DEVELOPMENT #################### #
# Build
dev.stages.build.type=magento_docker
dev.stages.build.mysqlHost=msql-magentodbbk-dev.mysql.database.azure.com
dev.stages.build.redisHost=redis-genesis-cache-dev.redis.cache.windows.net

# Delivery
dev.stages.delivery.type=magento_k8s
dev.stages.delivery.requestCpu=1
dev.stages.delivery.limitCpu=3
dev.stages.delivery.requestMemory=4Gi
dev.stages.delivery.limitMemory=8Gi

```
|  |  |

---

# SECCION: Lineamiento > Pipelines CI/CD > Base de datos > Registro de credenciales
**Ruta original:** `Lineamiento/Pipelines CICD/Base de datos/Registro de credenciales.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/cred-registry-onpremise/

# Registro de credenciales a BBDD Oracle On-premise DEV-CERT y PROD desde servicio Jenkins

Fecha: 09-02-2024 15:56 

El objetivo del siguiente documento está enfocado en mostrar el registro en el servicio Jenkins de las credenciales necesarias para la ejecución de Liquibase sobre la base de datos Oracle DEV-CERT y PROD. 

**CONTROL DE VERSIONES DEL DOCUMENTO**
​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|20/02/2024|Versión inicial|Miguel Llacuna|
​ 

### #1. Propósito

Jenkins es la herramienta de CI/CD que usamos en nuestros proyectos y aparte de alojar los jobs necesarios para ejecutar Liquibase, también nos sirve como repositorio de las credenciales necesarias para conectarse y trabajar sobre la base de datos. 

### #2. Requisitos

Accesos a bitbucket para la actualización de fuentes
Accesos a la Heramienta Devops: Jenkins
Acceso a la VPN mediante Citrix, conexión **teletrabajo.telefonica.com.pe** 

### #3. Recursos

Servidores On premise: **10.226.12.43** 

URL del servicio Jenkins: **[http://10.226.12.43:8080/](http://10.226.12.43:8080/)** 

### #4. Credenciales

Las credenciales será creadas en función del entorno de base de datos a actualizar: 

bdcreds-[team]-[app]-[entorno] - Credenciales de acceso a bbdd. 

bdconnx-[team]-[app]-[entorno] - Cadena de conexión a la bbdd. 

Por ejemplo, para ingresar las credenciales de BBDD para el equipo y aplicación WIC en desarrollo, el ID a ingresar es: 

**bdcreds-wic-wic-dev** 

el usuario es **app_wic** 

el password está oculto 

y la descripción es **Liquibase credentials | Oracle | WIC DEV-CERT - Onpremise** 

Credenciales de BBDD Oracle: **Tipo username/password** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/cred-registry-onpremise/Capturadepantalla2024-02-19172757.png) 

Valor de cadena de conexión: **Tipo secret text** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/cred-registry-onpremise/Capturadepantalla2024-02-19173025.png) [Previous
              
              
                Pipeline para despliegue de aplicacion de magento](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/magento/pipeline-app-magento/) [Next
              
              
                Implementacion Liquibase](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/liquibase/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Base de datos > Implementacion Liquibase
**Ruta original:** `Lineamiento/Pipelines CICD/Base de datos/Implementacion Liquibase.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/liquibase/

# Liquibase: Gestion del cambio en el esquema de bases de datos

El objetivo de este lineamiento está enfocado en la configuración e implementacion del pipeline de Liquibase para el despliegue de cambios en bases de datos relacionales de manera segura y versionada. 

## ¿Que es Liquibase?

Liquibase es una herramienta de control de versiones de base de datos que permite a los equipos de desarrollo de software mantener un registro de los cambios en la estructura de sus bases de datos. Al usar Liquibase como parte del pipeline de Jenkins, los equipos pueden asegurarse de que los cambios en la base de datos se integren en el proceso de integración continua, lo que ayuda a reducir errores y brinda un registro de cambios sobre su base de datos. 

## Pre Requisitos

- Acceso a Bitbucket para la actualización de fuentes 
- Acceso a Jenkins 
- Tener instalado el TDP CLI 
- Contar con una base de datos en Azure que tenga como motor PostgreSQL 
- Ejecutar script para crear rol y permisos 

## Compatibilidad de Liquibase

Liquibase es compatible con la mayoría de gestores de base de datos, en el caso de querer usar uno diferente, existe la posibilidad de usar drivers. 

Se ha validado el driver para PostgreSQL y Oracle: 

- org.postgresql.Driver 
- oracle.jdbc.OracleDriver 

## Generación de arquetipo

Para gestionar los cambios de base de datos es necesario un conjunto de archivos de configuración usando **TDP CLI**, en el cual podemos especificar el equipo al que pertenecemos, nombre y motor de base de datos. 

![Liquibase TDP CLI](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/tdpcli-liquibase.png) 

Como resultado genera un carpeta similar a la imagen acontinuacion con la siguiente estructura: 

![Estructura proyecto](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/arquetipo-generado.png) 

## Estructura del proyecto

Para garantizar una correcta integración del pipeline de Liquibase en un repositorio de código, es esencial que el repositorio cumpla con una estructura específica que sigue los lineamientos del frente de DevOps.  

- cfg/db.changelog-root.xml 

- cfg/devops.properties 

- cfg/liquibase.properties 

- src/scripts/ 

- README.md 

**cfg/db.changelog-root.xml**: es el archivo de configuración principal que se utiliza para definir los cambios que se aplicarán en la base de datos utilizando el pipeline de Liquibase. Al utilizar este archivo, se garantiza una ejecución ordenada y confiable de los scripts de actualización de la base de datos.
Nota: No debe reemplazar o modificar la palabra $VERSION dentro del archivo, ya que esta se utiliza para ubicar el directorio a aplicar los changeset. 

**cfg/devops.properties**: En este archivo se definen las propiedades del flujo del pipeline de Liquibase como Update (aplicar cambios) y Rollback. Tambien se especifica la **version** a desplegar que debe coincidir con el nombre de la carpeta a ejecutar dentro de **src/scripts**. Por ejemplo si especifica la version 1.0 entonces buscara en la carpeta **src/scripts** la carpeta 1.0 y lo aplicará. 

**cfg/liquibase.properties**: Este archivo es necesario para definir las propiedades que se utilizarán al ejecutar la actualización de los scripts de base de datos. Aquí es donde se definen las credenciales que se utilizarán para conectarse a la base de datos. Además, este archivo tiene una funcionalidad adicional para obtener los valores directamente desde el Key Vault de Azure asociado al equipo o mesa. Para indicar que el valor se debe extraer del Key Vault, se utiliza como prefijo "secret:" seguido del nombre de la clave asociada a la propiedad. Por ejemplo, para definir las credenciales de la base de datos desde el Key Vault: 

Por ejemplo: 

username=secret:LIQUIBASE-TEST-USERNAME 

password=secret:LIQUIBASE-TEST-PASSWORD 

url=secret:LIQUIBASE-TEST-URL 

**src/scripts**/: Este directorio es donde se encuentran los archivos de la base de datos que se utilizarán para las actualizaciones. Estos archivos deben ser SQL y se recomienda respetar la estructura de carpetas para organizar los archivos de la base de datos según version del cambio. Por ejemplo, puede haber archivos para tablas, procedimientos almacenados, vistas, etc sobre una carpeta. 

## Contenido de un archivo .sql

Cada archivo .sql debe cumplir lo siguiente: 

- Nombrarse y ordenarse por orden númerico seguiendo el prefijo: 1_, 2_, ... 
- Comenzar con el comentario:
`--liquibase formatted sql` 

- Cada changeset en el formato SQL comienza con un comentario de la forma:
`--changeset autor:id tag:version` 

Nota: La version en los changeset debe concidir con el nombre de la carpeta. Por ejemplo, si la carpeta es 1.0 entonces cada changeset debe tener como tag:1.0. 

## Pipeline de despliegue y rollback

Para la ejecución de los pipelines de update de base de datos, es necesario que previamente se haya creado el pipeline mediante Gencli, colocando en un repositorio de Bitbucket las sentencias a ejecutar mediante este pipeline. 

Los repositorios para estos pipelines deben cumplir con la siguiente nomenclatura: 

- db-[team]-[bd]-[motor] 

Un ejemplo de nombre de repositorio: **db-genesis-general-postgresql** 

Los pipelines para actualización con Liquibase se encuentran en la siguiente ruta: 

- [team] _ [entorno]/FastData/db-[team]-[bd]-[motor] 

Un ejemplo de la ruta del pipeline: **genesis_dev/FastData/db-genesis-general-postgresql** 

En entorno desarrollo el pipeline podra seleccionar una rama feature (ejemplo : feature/una_rama_ejemplo) en caso no se seleccione una rama feature pcto usara la rama develop 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_dev.png) 

En entorno certificacion se puede seleccionar una rama tipo hotfix (ejemplo : hotfix/una_rama_ejemplo) en caso no se seleccione una rama feature por defecto usara la rama develop 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_cert.png) 

Para entorno productivo se debe previamente ubicar la rama creada desde certificacion 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_prod_branch.png) 

Una vez ubicada la rama creada para el release se debe de ingresar en la casilla de RELEASE_BRANCH del pipeline de producción. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_prod.png) 

## Pipeline Rollback

En cada entorno existe una carpeta Rollback en donde se puede realizar el rollback tanto por carpeta como por archivo de las sentencias ejecutadas previamente por el pipeline de update. 

Para la ejecución del pipeline se debe de ingresar a la siguiente ruta: [team] _ [entorno]/Rollback/RollbackLiquibase 

Para la ejecución se debe de realizar lo siguiente:​ 

- Hacer click en "Construir con parametros".​ 
- Indicar el nombre del pipeline de actualización de liquibase. 
- Indicar el tag que se utilizará para la reversión.​ 

![Pipeline Rollback Parametros](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_rollback_parametros.png) 

![Rollback Liquibase](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/rollback-liquibase.png) [Previous
              
              
                Registro de credenciales](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/cred-registry-onpremise/) [Next
              
              
                Pipeline de despliegue MongoDB](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/deployment_mongodb/)

---

# SECCION: Lineamiento > Pipelines CI/CD > Base de datos > Pipeline de despliegue MongoDB
**Ruta original:** `Lineamiento/Pipelines CICD/Base de datos/Pipeline de despliegue MongoDB.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/deployment_mongodb/

# Deployment MongoDB: GestiÃ³n de cambios en bases de datos MongoDB 4.2

Este lineamiento esta enfocado en la configuración e implementación de pipelines para el despliegue de cambios en bases de datos MongoDB versión 4.2, utilizando archivos JavaScript ejecutados con `mongosh`. 

## ¿Que es mongosh?

`mongosh` es el shell interactivo oficial para MongoDB, que permite ejecutar comandos y scripts JavaScript para administrar y modificar bases de datos MongoDB. Usar archivos `.js` en el pipeline permite versionar y automatizar los cambios en la base de datos. 

## Pre Requisitos

- Acceso al repositorio de código (Bitbucket) 
- Acceso a Jenkins o herramienta de CI/CD 
- Tener instalado `mongosh` en el agente de despliegue 
- Contar con credenciales y conexión a la base de datos MongoDB 4.2 

## Estructura del Proyecto

Para garantizar una correcta integración del pipeline de MongoDB, el repositorio debe seguir una estructura similar a la siguiente: 

- cfg/connection.properties 
- cfg/devops.properties 
- scripts/
    - [version]/
        - update/
            - [scripts de actualización].js
        - rollback/
            - [scripts de reversión].js 
- README.md 

**cfg/connection.properties**: Archivo con las propiedades de conexión a la base de datos (host, puerto, usuario, contraseña, base de datos). 

**cfg/devops.properties**: Define las propiedades del pipeline, como la versión a desplegar y el tipo de operación (update/rollback). 

**scripts/[version]/update/**: Contiene los scripts JavaScript para aplicar cambios en la base de datos. Los archivos deben estar ordenados y nombrados por prefijo numerico: `01_`, `02_`, etc. 

**scripts/[version]/rollback/**: Contiene los scripts JavaScript para revertir los cambios aplicados en la base de datos. 

## Contenido de un archivo .js

Cada archivo `.js` debe cumplir lo siguiente: 

- Nombrarse y ordenarse por prefijo numérico: `01_`, `02_`, ... 
- Incluir comentarios descriptivos al inicio sobre el proposito del script 
- Usar comandos de `mongosh` para realizar operaciones (insert, update, delete, drop, etc.) 
- Ejemplo de script de rollback: 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
const dbName = db.getName();
print(`Rollback en la base de datos: ${dbName}`);

const collectionName = "clientes";

if (db.getCollectionNames().includes(collectionName)) {
    const emailsAEliminar = [
        "juan.perez@example.com",
        "maria.lopez@example.com",
        "carlos.sanchez@example.com"
    ];
    const result = db[collectionName].deleteMany({
        email: { $in: emailsAEliminar }
    });
    print(`Se eliminaron ${result.deletedCount} documentos de la colecciÃ³n '${collectionName}'.`);
} else {
    print(`La colecciÃ³n '${collectionName}' no existe. No se eliminÃ³ nada.`);
}

```
|  |  |

## Pipeline de despliegue y rollback

Para la ejecución de los pipelines de actualización y rollback, se recomienda: 

- Versionar los scripts en el repositorio siguiendo la estructura mencionada 
- Configurar el pipeline para ejecutar los scripts con `mongosh`, pasando las credenciales y la base de datos como parametros 
- Ejemplo de comando de ejecución: 

```
1
```

```
mongosh "mongodb://usuario:password@host:puerto/dbname" scripts/1.0/update/01_create-collection.js

```
|  |  |

- Para rollback, ejecutar los scripts en la carpeta `rollback` de la versiÃ³n correspondiente 

## Nomenclatura de repositorios

Se recomienda que los repositorios sigan la nomenclatura: 

- mongo-[team]-[bd] 

Ejemplo: **mongo-genesis-clientes** 

## Pipeline de despliegue

Para la ejecución de los pipelines de update de base de datos, es necesario que previamente se haya creado el pipeline mediante Gencli, colocando en un repositorio de Bitbucket las sentencias a ejecutar mediante este pipeline. 

Los pipelines para actualización con Liquibase se encuentran en la siguiente ruta: 

- [team] _ [entorno]/FastData/mongo-[team]-[bd] 

Un ejemplo de la ruta del pipeline: **genesis_dev/FastData/mongo-genesis-scripts** 

En entorno desarrollo el pipeline podra seleccionar una rama feature (ejemplo : feature/una_rama_ejemplo) en caso no se seleccione una rama feature pcto usara la rama develop 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/mongodb/parametros_dev.png) 

En entorno certificacion se puede seleccionar una rama tipo hotfix (ejemplo : hotfix/una_rama_ejemplo) en caso no se seleccione una rama feature por defecto usara la rama develop 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_cert.png) 

Para entorno productivo se debe previamente ubicar la rama creada desde certificación 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_prod_branch.png) 

Una vez ubicada la rama creada para el release se debe de ingresar en la casilla de RELEASE_BRANCH del pipeline de producción. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/liquibase-structure/liquibase_prod.png) 

## Pipeline rollback

En cada entorno existe una carpeta Rollback en donde se puede realizar el rollback tanto por carpeta como por archivo de las sentencias ejecutadas previamente por el pipeline de update. 

Para la ejecución del pipeline se debe de ingresar a la siguiente ruta: [team] _ [entorno]/Rollback/RollbackMongo 

Para la ejecución se debe de realizar lo siguiente:â€‹ 

- Hacer click en "Construir con parametros". 
- Indicar el nombre del pipeline de actualización de liquibase. 
- Indicar el tag que se utilizará para la reversión. 

![Pipeline Rollback Parametros](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/mongodb/rollback_con_parametros.png) 

![Rollback Mongo](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/base-de-datos/mongodb/rollback_stages_mongo.png) 

Este lineamiento permite a los equipos realizar cambios seguros, trazables y reversibles en bases de datos MongoDB 4.2 usando pipelines automatizados y scripts JavaScript. [Previous
              
              
                Implementacion Liquibase](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/pipelines-ci-cd/base-de-datos/liquibase/) [Next
              
              
                Ejecucion de pruebas automatizadas por multiples tags](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/auto-test-mult-tags/)

---

# SECCION: Lineamiento > Testing continuo > Ejecucion de pruebas automatizadas por multiples tags
**Ruta original:** `Lineamiento/Testing continuo/Ejecucion de pruebas automatizadas por multiples tags.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/auto-test-mult-tags/

# Ejecucion de pruebas automatizadas por multiples tags

Fecha: 15-03-2022 10:49 

El propósito de este documento consiste en una guía para la configuración y uso de la ejecución de pipelines de pruebas automatizadas por múltiples tags. Este documento está dirigido a los Lideres Técnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran hacer uso de ejecuciones por múltiples tags en pruebas automatizadas. 

## **CONTROL DE VERSIONES DEL DOCUMENTO**

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|15/03/2022|Versión inicial|Hans Farro|
​ 

## **1. Propósito**

El propósito de este documento consiste en una guía para la configuración y uso de la ejecución de pipelines de pruebas automatizadas por múltiples tags. Este documento está dirigido a los Lideres Técnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que requieran hacer uso de ejecuciones por múltiples tags en pruebas automatizadas. 

## ** 2. Requisitos**

- [Creacion de pipeline de testing automation Frontend Testing](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli) 
- [Configuración y ejecución de pipelines de testing automation Frontend](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/pipeline-testing-automation) 

## **3. Configuración y uso de ejecuciones por multiples tags**

1. Agregar las siguientes línea en cfg/devops.properties ya sea para ambientes de desarollo o certificación: **dev.stages.testautomui.tags=** o **cert.stages.testautomui.tags=** 
2. Colocar los tags que se usara en la ejecución del build del pipeline. No es necesario agregar el @ por cada tag solo definirlo tal cual se encuentra en su proyecto. 
3. Puede usarlo en varios builds con diferentes ejecuciones por tags. Se recomienda usar 4 tags. 
4. Si se desea ejecutar todo el proyecto con todos los tags, solo debe dejarlo en blanco como el paso 1. 
5. Todos los resultados de cucumber se subiran a un blob storage la siguiente nomenclatura: *nombreDeMesaAgil-tipoDePrueba**ByTags**-ambiente-timeStamp* 

Imagen referencial de configuración en cfg/devops.properties con ejecución por múltiples tags. 

![Imagen referencial](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/auto-test-mult-tags/devopscode.png)

---

# SECCION: Lineamiento > Testing continuo > Pipeline continuous testing para iOS con Sauce Labs
**Ruta original:** `Lineamiento/Testing continuo/Pipeline continuous testing para iOS con Sauce Labs.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/ios-sauce-labs/

# Pipeline continuous testing para iOS con Sauce Labs

Fecha: 16-06-2022 14:38 

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma iOS. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma iOS con el uso de Sauce Labs. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|16/06/2022|Versión inicial|Hans Farro|
|2.0|19/03/2024|Actualizacion de devops.properties|Hans Farro|
​ 

## # 1. Propósito

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma iOS. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma iOS con el uso de Sauce Labs. 

## # 2. Requisitos

- Tener un pipeline de tipo MOBILE_SELENIUM con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli) 

## # 3. Configuración

A continuacion se describe la configuración ideal del archivo (devops.properties) que deberan tener los arquetipos de iOS. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
```

```
# ####################### CI/CD ####################### #

# ####################### STAGES ####################### #
dev.flow=testautomapp,pubtestresults
cert.flow=testautomapp,pubtestresults

# ####################### DEVELOPMENT ####################### #
# Testing Mobile Selenium
dev.stages.testautomapp.appName=[NombreDeApp].zip
dev.stages.testautomapp.type=ios_platform
dev.stages.testautomapp.commandParams=clean install -Dspring.profiles.active=ios

# Publish Test Results
dev.stages.pubtestresults.type=selenium_testmobile

# ####################### CERTIFICATION ####################### #
# Testing Mobile Selenium
cert.stages.testautomapp.type=ios_platform
cert.stages.testautomapp.commandParams=clean install -Dspring.profiles.active=ios

# Publish Test Results
cert.stages.pubtestresults.type=selenium_testmobile

```
|  |  |

Importante: Debe modificar "[NombreDeApp]" por el nombre de la aplicacion que cargo en su repositorio de Artifactory. Por ejemplo, si la mesa es **genesis** deberia cargar la nueva version de la aplicacion en genesis-mobile-**ambiente**, supongamos que sea desarrollo entonces seria **genesis-mobile-dev** dentro de la carpeta **testing-ios**. 

## # 4. Estructura de repositorio en Artifactory

`.
-mobile- 
├── testing-ios
│   ├── Mi_Movistar_App.ipa
│   └── Mi_Movistar_Peru_12.2.38.zip
├── convergente.apk
└── app-debug-P11.apk`
 Referencia : Estructura de un repositorio en Artifactory donde se guardarán las aplicaciones. 

## # 5. Flujo de funcionamiento del pipeline iOS.

![Referencia flujo de funcionamiento del pipeline iOS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/ios-sauce-labs/FlujodepipelineiOS.png)

---

# SECCION: Lineamiento > Testing continuo > Pipeline continuous testing para web
**Ruta original:** `Lineamiento/Testing continuo/Pipeline continuous testing para web.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/pipeline-cont-web/

# Pipeline continuous testing para web

Fecha: 22-12-2023 08:30 

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma Web. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma Web con el uso de Sauce Labs. 

## # CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/12/2023 | Versión inicial | Marizé Mijares H. |
| 1.1 | 12/03/2024 | Actualizacion Chrome Driver | Cesar Gutierrez T. |
| ​ |  |  |  |

## # 1. Propósito

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma Web. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma Web con el uso de Sauce Labs. 

## # 2. Requisitos

- Tener un pipeline de tipo FRONTEND_SELENIUM con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli) 

## # 3. Configuración

A continuacion se describe la configuración ideal del archivo (devops.properties) que deberan tener los arquetipos de Web. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
```

```
dev.flow=testautomui,pubtestresults
cert.flow=testautomui,pubtestresults

# Prueba API
dev.stages.testautomapi.type=testing_api_artifactory
dev.stages.testautomapi.typeTest=api
dev.stages.testautomapi.commandParams=clean install

# #################### CI/CD ####################### #
chromeVersion=122 # Se actualiza la version a la ultima (122 a la fecha)

# Regression Test
dev.stages.testautomui.type=testing_ui_artifactory
dev.stages.testautomui.typeTest=regression
dev.stages.testautomui.commandParams=clean install
dev.stages.testautomui.tags=MigracionDown

# Publish Test Results
dev.stages.pubtestresults.type=selenium

# ####################### CERTIFICATION ####################### #

# Prueba API
cert.stages.testautomapi.type=testing_lib_artifactory
cert.stages.testautomapi.typeTest=api
cert.stages.testautomapi.commandParams=test

# Regression Test
cert.stages.testautomui.type=testing_ui_artifactory
cert.stages.testautomui.typeTest=regression
cert.stages.testautomui.commandParams=clean install
cert.stages.testautomui.tags=BajaPostPago

```
|  |  |

Importante: Debe modificar "" por el nombre de la aplicacion que cargo en su repositorio de Artifactory. Por ejemplo, si la mesa es **genesis** deberia cargar la nueva version de la aplicacion en genesis-mobile-**ambiente**, supongamos que sea desarrollo entonces seria **genesis-mobile-dev** dentro de la carpeta **testing-web**. 

## # 4. Flujo de funcionamiento del pipeline Web

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/pipeline-cont-web/TestinPipelineWeb2.jpg)

---

# SECCION: Lineamiento > Testing continuo > Framework Testing Continuo
**Ruta original:** `Lineamiento/Testing continuo/Framework Testing Continuo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/fr-testing-cont/

# Framework Testing Continuo

Fecha: 12-10-2022 17:55 

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/framework.png) 

En el presente documento se detalla la estructura actual que manejan las mesas de testing continuo sobre el framework usado para realizar las pruebas automatizadas a nivel web, apis y mobile. 

# CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 14/10/2022 | Versión inicial | Katherine Gamboa |

# Propósito

En el presente documento se detalla la estructura actual que manejan las mesas de testing continuo sobre el framework usado para realizar las pruebas automatizadas a nivel web, apis y mobile. 

## **1. Framework Web**

El framework web, está diseñado especificamente para desarrollar pruebas automatizadas a nivel web 

**Estructura:**
 La estructura web consta de los siguientes componentes que es parte de su estructura:
*  CFG: 
    - devops.properties
    - sonar.properties
*  Drivers 

**Arquetipo del proyecto web de testing continuo:**
Para facilitar y acelerar la adaptación de soluciones para automatizaciones web se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología. 

Esta arquitectura plantea los siguientes componentes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/arquetipo_web.png) 

Arquetipo básico para framework web 

(1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue. 

devops.properties
sonar.properties 

(2) Carpeta con el código fuente de la aplicación 

(3) Archivos de configuración de la escritura de casos de prueba y reportes. 

**Lenguajes de programación:**
El framework admite diferentes lenguajes de programación: 

- Soportados:
    *         Kotlin
    *         Groovy
    *         Html
    *         Python
    *         Scala 

En el arquetipo construido por el COE se está trabajando solo con los siguientes lenguajes: 

- Java
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/java.png) 

**Repositorio y documentación**
Para la configuración del repositorio git encontraremos los archivos habituales: 

- .gitignore 

En el caso de la documentación se tiene los siguientes archivos: 

- README.md 

## **2. Framework Mobile**

El framework mobile, está diseñado especificamente para desarrollar pruebas automatizadas a nivel mobile 

**Estructura:**
 La estructura mobile consta de los siguientes componentes que es parte de su estructura:
*  CFG: 
    - devops.properties
    - sonar.properties
*  Drivers 

**Arquetipo del proyecto mobile de testing continuo:**
Para facilitar y acelerar la adaptación de soluciones para automatizaciones móviles se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología. 

Esta arquitectura plantea los siguientes componentes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/framework_mobile.png) 

Arquetipo básico para framework mobile 

(1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue. 

devops.properties
sonar.properties 

(2) Carpeta con el código fuente de la aplicación 

(3) Archivos de configuración de la escritura de casos de prueba y reportes. 

**Lenguajes de programación:**
El framework admite diferentes lenguajes de programación: 

- Soportados:
    *         Kotlin
    *         Groovy
    *         Html
    *         Python
    *         Scala 

En el arquetipo construido por el COE se está trabajando solo con los siguientes lenguajes: 

- Java
![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/android.png) 

**Repositorio y documentación**
Para la configuración del repositorio git encontraremos los archivos habituales: 

- .gitignore 

En el caso de la documentación se tiene los siguientes archivos: 

- README.md 

En el caso de la configuración de ambientes para android o IOS se utiliza el siguiente archivo de configuración: 

- application.yml 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/mobile.png) 

## **3. Framework de Apis**

El framework de apis, está diseñado especificamente para desarrollar pruebas automatizadas a nivel de apis 

**Estructura:**
 La estructura del framework de apis consta de los siguientes componentes que es parte de su estructura:
*  CFG: 
    - devops.properties
    - sonar.properties
*  Drivers 

**Arquetipo del proyecto de apis de testing continuo:**
Para facilitar y acelerar la adaptación de soluciones para automatizaciones de apis se ha establecido un arquetipo que se ajuste a los mecanismos y lineamientos establecidos en el COE de Tecnología. 

Esta arquitectura plantea los siguientes componentes: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/framework_apis.png) 

Arquetipo básico para framework de apis 

(1) Carpeta de configuración: aquí encontramos los archivos para la configuración del aplicativo y despligue. 

devops.properties
sonar.properties 

(2) Carpeta con el código fuente de la aplicación 

(3) Archivos de configuración de la escritura de casos de prueba y reportes. 

**Lenguajes de programación:**
El framework admite diferentes lenguajes de programación: 

- Soportados:
    *         Kotlin
    *         Groovy
    *         Html
    *         Python
    *         Scala 

En el arquetipo construido por el COE se está trabajando solo con los siguientes lenguajes: 

- Java 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/apis.png) 

**Repositorio y documentación**
Para la configuración del repositorio git encontraremos los archivos habituales: 

- .gitignore 

En el caso de la documentación se tiene los siguientes archivos: 

- 

README.md 

## **4. Generación de Framework mediante TDPCli** 

Para generar los frameworks de testing en Web, Mobile, Performance y Apis, se deberá realizar mediante el TDPCli, siguiendo el siguiente lineamiento: [Requisitos TdP CLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli) 

Una vez tengamos claro los lineamientos a seguir, demos considerar crearlo mediante la siguiente forma: 

a. Considerar para los proyectos de testing la palabra clave **testautom** 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/tdpcli_api.jpeg) 

b. Seleccionar el proyecto a trabajar, como **Api, Mobile, Web o Performance**: 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/option.jpeg) 

c. Colocar el nombre del proyecto: 

*Ejemplo:* 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/name_project.jpeg) [Previous
              
              
                Pipeline para pruebas funcionales de API](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/pipeline-test-fun-api/) [Next
              
              
                Actualizacion Dependencias Framework](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/fr-upd-dependencies/)

---

# SECCION: Lineamiento > Testing continuo > Actualizacion Dependencias Framework
**Ruta original:** `Lineamiento/Testing continuo/Actualizacion Dependencias Framework.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/fr-upd-dependencies/

# Actualización Dependencias Framework

Fecha: 16-04-2024 14:09 

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-upd-dependencies/dependencias.png) 

En el presente documento se detalla las actualizaciones de las dependencias de los frameworks web y mobile 

# CONTROL DE VERSIONES DEL DOCUMENTO

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 16/04/2024 | Versión inicial | Katherine Gamboa |
| 1.1 | 11/07/2024 | Modificación del soporte de Java | Katherine Gamboa |

# 1. Actualización dependencias Web:

- Actualización de Selenium a la versión 4.18.1 
- Actualización de Cucumber a la versión 7.16.0 
- Actualización de Spring Boot a la versión 3.2.4 
- Actualización de log4j a la versión 2.23.1 
- Actualización de lombok a la versión 1.18.32 
- Actualización de Rest assured a la versión 5.4.0 
- Actualización de Extentreports a la versión 1.14.0 
- Actualización de Apache POI 5.2.5 
- Actualización de Apache Maven a la versión 3.13.0 
- Actualización de Maven a la versión 3.2.5 
- Actualización de Maven Cucumber a la versión 5.8.1 

# 2. Actualización dependencias Mobile:

- Actualización de Appium a la versión 9.2.2 
- Actualización de Cucumber a la versión 7.16.0 
- Actualización de Spring Boot a la versión 3.2.4 
- Actualización de Spring Framework a la versión 6.1.5 
- Actualización de lombok a la versión 1.18.32 
- Actualización de Rest assured a la versión 5.4.0 
- Actualización de Extentreports a la versión 1.14.0 
- Actualización de Apache POI 5.2.5 
- Actualización de Apache Maven a la versión 3.13.0 
- Actualización de Maven a la versión 3.2.5 
- Actualización de Maven Cucumber a la versión 5.8.1 
- Actualización de Apache Maven Source plugin a la versión 3.3.1 
- Actualización de Apache Maven Java doc plugin a la versión 3.6.3 
- Actualización de Postgresql a la versión 42.7.3 

# 3. Soporte de Java 11 en los framework:

Los frameworks web y mobile que actualmente usan la versión de Java 11, pasarán a migrar a Java 17, la cual solo estará disponible el soporte hasta el 15 de noviembre. A partir del 18 de noviembre se iniciará con el uso de Java 17 en los frameworks. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/assets/guideline/testing-continuo/fr-upd-dependencies/soporte_java.jpg)

---

# SECCION: Lineamiento > Testing continuo > Arquitectura Testing Continuo
**Ruta original:** `Lineamiento/Testing continuo/Arquitectura Testing Continuo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/testing-continuo/cont-test-arq/

# Arquitectura Testing Continuo

Fecha: 04-07-2022 10:51 

En el presente documento de detalla la arquitectura actual de los proyectos a nivel web, mobile y apis, señalando las distintas tecnologías usadas. 

# ## **Arquitectura de pruebas automatizadas de Web y Móvil.**

## 1. Arquetipo actual de pruebas continuas Web

### Esquema actual de la arquitectura web de testing continuo.

###### * La arquitectura web utiliza diferentes tecnologías como, selenium web driver, java 8, maven, cucumber, jenkins, blobstorage.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/cont-test-arq/ArquitecturaWEB_TDP.jpg) 

## 2. Arquetipo actual de pruebas continuas con Android

### Esquema actual de la arquitectura movil con Android de testing continuo.

###### * La arquitectura móvil utiliza diferentes tecnologías como, android studio, contenedores AKS, selenium web driver, java 8, maven, cucumber.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/cont-test-arq/Arquitectura_ANDROID_TDP.jpg) 

## 3. Arquetipo actual de pruebas continuas con IOS

### Esquema actual de la arquitectura movil con IOS de testing continuo.

###### * La arquitectura web utiliza diferentes tecnologías como, saucelabs, appium, contenedores AKS, selenium web driver, java 8, maven, cucumber.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/cont-test-arq/Arquitectura_IOS_TDP.jpg)

---

# SECCION: Lineamiento > Configuración Herramientas > Artifactory
**Ruta original:** `Lineamiento/Configuración Herramientas/Artifactory.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/setting-tools/artifactory/

# Artifactory

El propósito de este documento es mostrar la configuración de JFrog Artifactory, la herramienta de almacenamiento, gestión y distribución de binarios y artefactos. 

Este documento está dirigido al equipo de Arquitectura Digital. 

## Arquitectura de Artifactory

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-architecture.png) 

Artifactory tiene los siguientes componentes: 

- Servidor Artifactory: gestiona las solicitudes REST/API, la gestión de artefactos, la replicación y todas las funciones principales. Requiere una base de datos y un almacén de archivos para funcionar. La versión que usamos es la 7.47.14 rev 74714900. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-vm.png) 

- Base de datos: almacena todos los metadatos: información de usuario, permisos, configuraciones del repositorio, rutas/nombres de artefactos y configuración de la plataforma. En nuestro caso usamos PostgreSQL. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-db.png) 

- Almacenamiento de objetos: almacena los archivos binarios (artefactos), organizados por sumas de comprobación (p. ej., SHA-1). En nuestro caso usamos Azure Blob. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/artifactory/artifactory-sc.png) 

## Ubicación de los archivos de Artifactory

- Se usa docker compose para el funcionamiento del servicio 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
```

```
artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ ls -lart
total 80
-rwxr-xr-x 1 artifacsuser artifacsuser  3264 Dec 18  2022 config.sh
-rwxr-xr-x 1 artifacsuser artifacsuser   901 Dec 18  2022 README.md
drwxr-xr-x 4 artifacsuser artifacsuser  4096 Dec 18  2022 third-party
drwxr-xr-x 2 artifacsuser artifacsuser  4096 Jul  2 19:01 templates
-rw-r--r-- 1 root         root          2813 Jul  2 19:06 systemDiagnostics.log
drwxr-xr-x 3 artifacsuser artifacsuser  4096 Jul  2 19:06 bin
-rwxr-xr-x 1 artifacsuser artifacsuser   762 Jul  2 19:21 .env
-rw-r----- 1 root         root         38475 Jul  2 19:21 config.log
-rw-r--r-- 1 root         root           925 Jul  3 17:22 docker-compose.yaml
drwxr-xr-x 5 artifacsuser artifacsuser  4096 Jul  3 17:22 .
drwxrwxr-x 5 artifacsuser artifacsuser  4096 Aug 29 12:05 ..
artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ cat .env
## This file contains environment variables used by the docker-compose yaml files

## IMPORTANT: During installation, this file may be updated based on user choices or existing configuration

## Docker registry to fetch images from
DOCKER_REGISTRY=releases-docker.jfrog.io

## Version of artifactory to install
ARTIFACTORY_VERSION=7.47.14

## The Installation directory for Artifactory. IF not entered, the script will prompt you for this input. Default [$HOME/.jfrog/artifactory]
ROOT_DATA_DIR=/data/jfrog/artifactory

## Router external port mapping. This property may be overridden from the system.yaml (router.entrypoints.externalPort)
JF_ROUTER_ENTRYPOINTS_EXTERNALPORT=8082

## Nginx logrotation configuration
NGINX_LOG_ROTATE_COUNT=
NGINX_LOG_ROTATE_SIZE=
artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ 
artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ cat docker-compose.yaml 
version: '3'
services:
  artifactory:
    image: ${DOCKER_REGISTRY}/jfrog/artifactory-pro:${ARTIFACTORY_VERSION}
    container_name: artifactory
    environment:
      - JF_ROUTER_ENTRYPOINTS_EXTERNALPORT=${JF_ROUTER_ENTRYPOINTS_EXTERNALPORT}
      - ARTIFACTORY_EXTRA_JAVA_OPTIONS=-Dartifactory.webapp.useRemoteAddressHeader=false -Dartifactory.tomcat.remoteIpHeader=x-forwarded-for -Dartifactory.tomcat.protocolHeader=x-forwarded-proto
    ports:
      - ${JF_ROUTER_ENTRYPOINTS_EXTERNALPORT}:${JF_ROUTER_ENTRYPOINTS_EXTERNALPORT} # for router communication
      - 8081:8081 # for artifactory communication
    volumes:
      - ${ROOT_DATA_DIR}/var:/var/opt/jfrog/artifactory
      - /etc/localtime:/etc/localtime:ro
    restart: always
    logging:
      driver: json-file
      options:
        max-size: "50m"
        max-file: "10"
    ulimits:
      nproc: 65535
      nofile:
        soft: 32000
        hard: 40000

```
|  |  |

* Arranque/parada de la aplicación

```
1
2
3
```

```
artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ docker compose up -d # Arranque

artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ docker compose stop # Parada

```
|  |  |

- Los archivos de la aplicación están sobre volúmenes persistentes 

```
1
2
3
4
5
6
7
8
```

```
artifacsuser@LNXVMARTFC00:/data/jfrog/artifactory$ pwd
/data/jfrog/artifactory
artifacsuser@LNXVMARTFC00:/data/jfrog/artifactory$ ls -lart
total 16
drwxr-xr-x 3 1030 1030 4096 Jul  2 19:21 ..
drwxr-xr-x 3 1030 1030 4096 Jul  2 19:21 app
drwxr-xr-x 4 1030 1030 4096 Jul  2 19:21 .
drwxr-xr-x 8 1030 1030 4096 Aug 17 12:42 var

```
|  |  |

- En el archivo binarystore.xml se configura el Blob donde se almacenarán los artefactos.

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
artifacsuser@LNXVMARTFC00:~/artifactory7/artifactory-pro-7.47.14$ sudo cat /data/jfrog/artifactory/var/etc/artifactory/binarystore.xml

    
    
        5e+10
        cache
    
    
        https://scadartifactoryprod.blob.core.windows.net/
        100000000
        5d2323.aesgcm128.B66Kjv3GdHG0xjYPGKH5FmYWfOtrz5QPZbebhYNkTaKdMGhIwO0nYK-jiVFiBLY
        true
        binarystore
        5d2323.aesgcm128.DegD21lAW2hmN955VgOOZGNvgpdgtnd8mhyrS_7xd5b98WzSq8aHO26cRPJ-grbFucv6Xpf5ifUH9SHa20mLRNc9OTrCJgawCHLoJ_d84XuHk0QpQsw1ciB6ZXAPMvTxtIxr2aNlayZaExZoOgbHzr9syxE
        256000000
    

```
|  |  |

[Previous
              
              
                Open Policy Agent (OPA)](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/guideline/setting-tools/opa/) [Next
              
              
                Example](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/quick-tips/example-quick-tip/)

---

# SECCION: Otros > TdP Backstage  coe-devops
**Ruta original:** `Otros/TdP Backstage  coe-devops.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/coe-devops

# CoE DevOps

DevOps es importante en cualquier tipo de proyecto de software, independientemente de su arquitectura, plataforma o propósito. Entre los casos de uso comunes se incluyen: aplicaciones móviles y [nativas en la nube](https://www.redhat.com/es/topics/cloud-native-apps), integración de aplicaciones y modernización y gestión multinube. 

## Vista General

Proporciona una visión integral referente a DevOps. 

## Lineamiento

Define estándares y guías técnicas. 

## Pildoras

Recomendaciones concretas y específicas que resumen los lineamientos clave para implementar mejoras en aplicaciones, configuraciones e infraestructura dentro del CoE Devops.