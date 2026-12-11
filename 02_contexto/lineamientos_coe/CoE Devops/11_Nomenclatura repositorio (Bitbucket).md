---
title: "Nomenclatura repositorio (Bitbucket)"
module: "CoE Devops"
source_html: "11.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Nomenclatura repositorio (Bitbucket)[](11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)

El propósito de este documento es estandarizar los repositorios de fuentes dentro de bitbucket para almacenar fuentes de microservicios / frontend. Este documento está dirigido a los Líderes Técnicos, para que configuren y utilicen correctamente los estandares del CoE de Tecnología del frente de DevOps.

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/11/2021 | Versión inicial | Christian Rojas |

# 1. Overview Arquitectura DevOps[](11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)

Esta arquitectura abarca el proceso de DevOps, desde su etapa de control de versiones, contemplando la definición y creación de repositorios, hasta el almacenamiento y desarrollo paralelo.

# 2. Bitbucket[](11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)

**Estructura**

La estructura definida contempla varios niveles:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-repo-nom/bitbucket.png)

- **Cuenta:** Corresponde al primer nivel de la jerarquía que engloba todas las organizaciones de la empresa. Ejemplo: Workspace Telefónica del Perú.
- **Project:** Corresponde a una distribución lógica de squad y/o Mesa.
- **Repositorio:** Espacios donde se almacena y gestiona el código fuente, de tal forma que permite garantizar la consistencia del código en las diferentes etapas de su ciclo de vida.

**Permisos**
Los permisos contemplados son los siguientes:

- **Read:** Puede leer y clonar el repositorio.
- **Write:** Puede leer, clonar y hacer push al repositorio, gestionar issues y pull request.
- **Admin_del_Repositorio:** Puede leer, clonar y hacer push al repositorio, gestionar issues, pull request y algunas configuraciones del repositorio, Aceptar pull request.

# 3. Nomenclatura de repositorios Git[](11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)

## 3.1. Nomenclatura para repositorios backend[](11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-repo-nom/lineamientos-a-51.PNG)

**tipo_repositorio**
- fr: Repositorio con el código fuente de librería, dependencias o starters perteneciente a un framework de TdP.
- cfg: Repositorio para contener propiedades y configuraciones de los microservicios.
- ms: Repositorio con el código fuente de un microservicio.
• cli: Repositorio con el código fuente de plantilla utilizado por el generador de código para un tipo específico de microservicio.

**nombre_proyecto**
Nombre identificador del proyecto. Ej: genesis.

**nombre_repositorio**
Identificador con solo caracteres alfabéticos [a-z] y los símbolos guión (-).
El identificador siempre debe comenzar con una letra.

Ejemplos de nombres válidos de repositorio:

- cfg-genesis
- fr-genesis-core
- ms-genesis-gvs
- cli-genesis-generico

## 3.2. Nomenclatura para repositorios frontend[](11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-repo-nom/lineamientos-a-52.PNG)

**tipo_repositorio**
- st: Repositorio con el código fuente para aplicaciones stencil.
- ng: Repositorio con el código fuente para aplicaciones angular.
- nd: Repositorio con el código fuente para aplicaciones node.
- va: Repositorio con el código fuente para aplicaciones javascript (vanilla.js)
- scss: Repositorio con el código fuente para aplicaciones css.
- rt: Repositorio con el código fuente para aplicaciones react.
- io: Repositorio con el código fuente para aplicaciones Ionic.

**nombre_proyecto**
Nombre identificador del proyecto. Ej: genesis.

**nombre_repositorio**
Identificador con solo caracteres alfabéticos [a-z] y los símbolos guión (-).
El identificador siempre debe comenzar con una letra.

Ejemplos de nombres válidos de repositorio:
- ng-genesis-webhogar
- ng-genesis-styleguide
