---
title: "Creacion de pipelines de Frontend con nuevos planes de Azure Front Door"
module: "CoE Devops"
source_html: "29.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Creacion de pipelines de Frontend con nuevos planes de Azure Front Door[](29_Creacion%20de%20pipelines%20de%20Frontend%20con%20nuevos%20planes%20de%20Azure%20Front%20Door.md)

## Introducción[](29_Creacion%20de%20pipelines%20de%20Frontend%20con%20nuevos%20planes%20de%20Azure%20Front%20Door.md)

Ante los nuevos planes que ofrece Azure sobre su servicio de CDN "Azure Front Door" como los planes Estandar y Premium, ha llevado a que la migracion hacia estos nuevos planes desde el plan Clasico considere una cadena de conexion distinta, la cual deberá ser registrada en Jenkins para .

---

## 1. Prerrequisito[](29_Creacion%20de%20pipelines%20de%20Frontend%20con%20nuevos%20planes%20de%20Azure%20Front%20Door.md)

1. Crear los recursos de Blob Storage + Azure Front Door (CDN) con planes Estandar o Premium.
2. Solicitar al área de ingenieria la generación de la cadena de conexion de su nuevo Blob Storage con Front Door con plan Estandar o Premium.
3. Solicitar al área de ingenieria la creación de una credencial Jenkins con el formato "azure-frontdoor-(team)-(identifier)-(env)". Dentro de esta credencial estará la cadena de conexión que nos permitirá desplegar el sitio web.

En donde:

(team) - Es el nombre de la mesa ágil o equipo de trabajo. Por ejemplo: visor.

(identifier) - Es el identificador de su recurso de Blob Storage y FrontDoor. Por ejemplo: retentions.

(env) - Es el identificador del entorno desarrollo (dev), certificacion (cert) o producción (prod). Por ejemplo: dev, cert o prod.

## 2. Creacion de pipeline de Frontend con nuevo plan de Azure Front Door[](29_Creacion%20de%20pipelines%20de%20Frontend%20con%20nuevos%20planes%20de%20Azure%20Front%20Door.md)

Para crear pipelines en Jenkins usamos **Gencli**, el cual nos ayuda a crear pipelines en desarrollo, certificacion y producción con una simple ejecución. Lo podemos encontrar en la ruta de (team)-dev/Tools. Por ejemplo: Genesis-dev/Tools.

![Ruta de Gencli](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/frontend/path-gencli.png)

Ejecutaremos el pipeline Gencli especificando los parametros que nos pide:

![Parametros de gencli](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/frontend/gencli_parameters.png)

1. 

TIPO: Tipo de tecnologia como Frontend, Backend, etc. En este caso será solo Frontend.

2. 

TECNOLOGIA: Es la tecnologia que se usa para desplegar un activo Frontend como un sitio web estatico o libreria.

[IMPORTANTE]
El despliegue del Frontend con el nuevo Front Door debe ejecutarse solo con el tipo de tecnologia (TIPO) Blob CDN LTS o Node 18.

1. 

REPOSITORIO: Es el enlace del repositorio de Git de Bitbucket.

2. 

NOMBRE: Se generá en automatico dado el enlace del repositorio del paso 3.

3. 

KEY: Es el identificador de su recurso de Blob Storage y FrontDoor. Por ejemplo: retentions.

Finalmente, ejecutaremos el pipeline para ello le daremos click en Construir (Build) y este se encargará de crear los pipelines en desarrollo, certificacion y producción del recurso web estatico.
