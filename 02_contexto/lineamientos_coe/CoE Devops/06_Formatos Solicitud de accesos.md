---
title: "Formatos: Solicitud de accesos"
module: "CoE Devops"
source_html: "06.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Formatos: Solicitud de accesos[](06_Formatos%20Solicitud%20de%20accesos.md)

En el presente documento se describe la guía para solicitar accesos y permisos a las herramientas de DevOps y está dirigido a los Líderes Técnicos (LTs) que requieran solicitar acceso o permisos para que los miembros de su equipo puedan ingresar a las herramientas de DevOps del CoE de Tecnología.

# CONTROL DE VERSIONES DEL DOCUMENTO[](06_Formatos%20Solicitud%20de%20accesos.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 28/05/2021 | Versión inicial | Alexis Huarac |
| 2.0 | 01/11/2021 | Control Acceso Jira | Christian Rojas |
| 3.0 | 01/12/2022 | Control Accesos Bitbucket | Katherine Velásquez |
| 4.0 | 03/12/2024 | Control Accesos Bitbucket | Katherine Velásquez |

## 1. Propósito[](06_Formatos%20Solicitud%20de%20accesos.md)

En la siguiente sección se describe la guia para solicitar accesos y permisos a las **herramientas DevOps** de AD.

## 2. Roles[](06_Formatos%20Solicitud%20de%20accesos.md)

Este documento está dirigido a los **Líderes Técnicos (LTs)** quienes deberán registrar las solicitudes para los miembros de su equipo.

## 3. Proceso de solicitud[](06_Formatos%20Solicitud%20de%20accesos.md)

Todas las solicitudes se realizarán a traves del tablero en Jira de "Control de Accesos".

1. Ingresar al proyecto en Jira **"Control de Acceso DevOps"** con código **"CADEVOPS"** como se muestra en la imagen o acceder directamente al siguiente link de **Jira**: [Control de Acceso DevOps](https://telefonicaperu.atlassian.net/jira/software/c/projects/CADEVOPS/boards/702)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/jira1.png)

1. Crear una incidencia y completar los siguientes campos del formulario:

2.1. **Resumen** => Campo obligatorio, ingresar una breve descripción de la solicitud.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/resumen1.png)

2.2. **Tren/Squad** => Campo obligatorio, seleccionar el tren y el squad al que pertenece el usuario solicitante.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/tren.png)

2.3. **Nombres y Apellidos** => Ingresar los nombres y apellidos del usuario solicitante.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/nombres.png)

2.4. **Correo corporativo** => Campo obligatorio, ingresar el correo del usuario solicitante.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/correo.png)

2.5. **Rol** => Campo obligatorio, seleccionar el rol que cumple el usuario solicitante.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/rol.png)

2.6. **Tipo de solicitud usuario** => Campo obligatorio, seleccionar el tipo de solicitud.
  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/tipo_solicitud.png)

| Tipo de solicitud | Descripción |
| --- | --- |
| Acceso | Solicitud acceso a una herramienta DevOps |
| Creación | Solicitud creación repositorio en Bitbucket |
| Retiro | Solicitud retiro accesos a una herramienta DevOps |

2.7. **Aplicación** => Campo obligatorio, seleccionar la aplicación DevOps a la cual necesitan acceso.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/app.png)

| Aplicación | Descripción |
| --- | --- |
| Jenkins | Herramienta ejecución pipelines |
| SiteAD | Herramienta lineamientos de los activos de AD |
| Sonarqube | Herramienta análisis de la calidad del código |
| Artifactory | Herramienta de artefactos |
| Bitbucket | Herramienta de repositorio de código |

2.8. **Proyecto Bitbucket** => Campo obligatorio solo si la aplicación seleccionada en el punto 2.7 es Bitbucket, seleccionar el nombre del proyecto en Bitbucket al cual se requiere el permiso.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/tool-profiling/onboarding-devops/access-request/proy_bitbucket.png)

## 3. Consideraciones[](06_Formatos%20Solicitud%20de%20accesos.md)

Seguir las siguientes consideraciones generales al momento de crear los tickets:
* Se debe crear un ticket por cada usuario que necesite un acceso.
* Para solicitudes masivas, enviar un correo al equipo de Arquitectura Digital.
* Se debe crear un ticket por cada aplicación a la cual necesita acceder un usuario.
* Es importante completar los campos indicados como obligatorios para la atención del ticket.
* El tiempo de atención de cada ticket tiene un promedio de 48hrs.
* No asignar a un responsable al ticket ya que los tickets son asignados automáticamente. 

### 3.1 Consideraciones SONARQUBE[](06_Formatos%20Solicitud%20de%20accesos.md)

Tener en cuenta las siguientes consideraciones al solicitar un acceso a SonarQube:
* Luego de la creación del ticket, se enviará un correo electronico al email registrado en el campo "correo corporativo" con los datos de acceso: usuario, contraseña y link de SonarQube.
* Una vez ingresada a la herramienta, se debe modificar la contraseña temporal.
* El usuario corresponde al prefijo del correo corporativo ingresado.
* Si hubieran observaciones y/o errores al ingresar, contactar con el usuario asignado al ticket.
