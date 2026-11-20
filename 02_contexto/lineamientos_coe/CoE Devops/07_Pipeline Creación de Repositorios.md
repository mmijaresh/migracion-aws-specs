---
title: "Pipeline Creación de Repositorios"
module: "CoE Devops"
source_html: "07.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Creación de Repositorios[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

## # CONTROL DE VERSIONES DEL DOCUMENTO[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|08/05/2023|Versión inicial|Javier Rengifo|
|2.0|01/06/2023|Inclusión de config server|Javier Rengifo|

# **Contenido**[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

- [**Introducción**](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)
- [**Alcance**](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)
- [**Ejecución del Pipeline**](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

  - [**Pasos para ejecutar**](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

- [**FAQs**](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

# **Introducción**[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

Un pipeline para la creación de repositorios es una herramienta clave para cualquier equipo. Este activo desarrollado por el equipo de DevOps busca mejorar la eficiencia y la calidad en el desarrollo de software. Este proceso automatizado permite a los desarrolladores y al equipo de operaciones trabajar juntos para crear y gestionar repositorios de código de manera rápida y eficiente, sin errores ni retrasos.

El pipeline para la creación de repositorios incluye una serie de pasos que van desde la creación inicial del repositorio hasta su configuración y despliegue. Algunas de las tareas que se realizan en este proceso son la creación del repositorio, la configuración de permisos y ramas.

Con la siguiente integración se puede crear repositorios de manera automatizada y eficiente sobre los proyectos de cada equipo.

En este documento se describe el proceso de ejecución del Pipeline de Creación de repositorios con la herramienta de CI Jenkins.

# **Alcance**[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

- Crear Repositorios en los proyectos para las mesas.
- Disponible para las mesas y el equipo de DevOps.

# **Ejecución del Pipeline**[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

La ubicación del Pipeline es la siguiente: **[mesa]-dev/Bitbucket/repository_create**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/repository-create/repository_create_1.png)

*Figura 1 - Ubicación pipeline repository_create*

## **Pasos para ejecutar**[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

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

# **FAQs**[](07_Pipeline%20Creaci%C3%B3n%20de%20Repositorios.md)

1. ¿Qué pasa si recibo un error 400 al inicio de la ejecución del Pipeline?
R: Puede que el pipeline ya exista, por lo cual debera crear otro o eliminar el existente.
2. ¿Qué pasa si después de haberse ejecutado el Pipeline no puedo ver el repositorio?
R: Validar en los parámetros ingresados al pipeline, de que se haya seleccionado el proyecto correcto, dado que los permisos se asignan de acuerdo al proyecto seleccionado.
