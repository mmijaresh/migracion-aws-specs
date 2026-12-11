---
title: "Pipeline Eliminación de Repositorios"
module: "CoE Devops"
source_html: "12.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Eliminación de Repositorios[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

## # CONTROL DE VERSIONES DEL DOCUMENTO[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 30/09/2023 | Versión inicial | Katherine Velásquez |
| ​ |  |  |  |
| # **Contenido** |  |  |  |
| - **Introducción** |  |  |  |
| - **Alcance** |  |  |  |
| - **Ejecución del Pipeline** |  |  |  |
| - **Pasos para ejecutar** |  |  |  |
| - **FAQs** |  |  |  |

# **Introducción**[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

Un pipeline para la creación de repositorios es una herramienta clave para cualquier equipo. Este activo desarrollado por el equipo de DevOps busca mejorar la eficiencia y la calidad en el desarrollo de software. Este proceso automatizado permite a los desarrolladores y al equipo de operaciones trabajar juntos para eliminar y gestionar repositorios de código de manera rápida y eficiente, sin errores ni retrasos.

El pipeline para la eliminación de repositorios incluye una serie de pasos que van desde la validación de que el repositorio exista en el proyecto seleccionado hasta su eliminación. 

En este documento se describe el proceso de ejecución del Pipeline de Eliminación de repositorios con la herramienta de CI Jenkins.

# **Alcance**[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

- Eliminar Repositorios en los proyectos para las mesas.
- Disponible para las mesas y el equipo de DevOps.

# **Ejecución del Pipeline**[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

La ubicación del Pipeline es la siguiente: **[mesa]-dev/Bitbucket/repository_delete**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/pipeline-repo-delete/repository_delete_1.png)

*Figura 1 - Ubicación pipeline repository_delete*

## **Pasos para ejecutar**[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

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

# **FAQs**[](12_Pipeline%20Eliminaci%C3%B3n%20de%20Repositorios.md)

1. ¿Qué pasa si ingreso un repositorio que no se encuentra del proyecto seleccionado?
R: Se mostrará un mensaje de error y el repositorio no se elimina.
2. ¿Qué pasa si deseo recuperar un repositorio eliminado?
R: Los repositorios eliminados no se pueden recuperar por eso es importante validar la información antes de ejecutar el pipeline. Se recomienda tener un backup local antes de la eliminación.
