---
title: "Gestión Ramas: Branching Model"
module: "CoE Devops"
source_html: "14.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Gestión Ramas: Branching Model[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

El propósito de este documento es recopilar las diferentes reglas, lineamientos y descripción de activos del CoE de Tecnología para la adopción de DevOps.
Este documento está dirigido a los líderes técnico.

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/11/2019 | Versión inicial | Christian Rojas |

# 1. Overview Arquitectura DevOps[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

Esta arquitectura abarca el proceso de DevOps, desde su etapa de control de versiones, contemplando la definición y creación de repositorios, hasta el almacenamiento y desarrollo paralelo, la administración de gestión de ramas.

# 2. Gestión de Ramas[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

Para garantizar un proceso de DevOps con la continuidad y calidad esperada, es necesario partir de una estructura de ramas con acuerdos de claros de subidas, merges, tags, del código fuente. En principio la herramienta base para este proceso es el Bitbucket y los acuerdos de trabajo principales están basado en el GitFlow.

Cada repositorio manejara dos ramas principales con una línea de vida infinita en el tiempo, estas son: master – main y develop.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/branching-model/lineamientos-a-34.PNG)

## 2.1. Master – Main[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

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

## 3.2. Develop[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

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

## 3.3. Ramas de Soporte[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

Cada repositorio va a manejar las ramas de soporte establecidas por GitFlow, estas son: feature, reléase y hotfix.

### 3.3.1. Feature[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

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

### 3.3.2. Release/Certificación[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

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

# 4. Aseguramiento de Branching Model[](14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)

Para llevar a cabo el aseguramiento del branching model en los jobs de jenkins,
el valor del ambiente y la rama será seleccionada automaticamente por el pipeline: Los branch se organizan de la siguiente manera:

- **develop**: ambiente de desarrollo
- **master o main**: ambiente de producción ( Solo se debe de tener una rama maestra)
- **certificación** se utilizara una rama de tipo release con la siguiente nomenclatura: **release/certification**
