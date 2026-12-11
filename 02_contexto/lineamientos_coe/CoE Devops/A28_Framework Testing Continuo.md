---
title: "Framework Testing Continuo"
module: "CoE Devops"
source_html: "A28.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Framework Testing Continuo[](A28_Framework%20Testing%20Continuo.md)

Fecha: 12-10-2022 17:55

[](https://backstage.genesiswebapps.net/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/framework.png)

En el presente documento se detalla la estructura actual que manejan las mesas de testing continuo sobre el framework usado para realizar las pruebas automatizadas a nivel web, apis y mobile.

# CONTROL DE VERSIONES DEL DOCUMENTO[](A28_Framework%20Testing%20Continuo.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 14/10/2022 | Versión inicial | Katherine Gamboa |

# Propósito[](A28_Framework%20Testing%20Continuo.md)

En el presente documento se detalla la estructura actual que manejan las mesas de testing continuo sobre el framework usado para realizar las pruebas automatizadas a nivel web, apis y mobile.

## **1. Framework Web**[](A28_Framework%20Testing%20Continuo.md)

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

## **2. Framework Mobile**[](A28_Framework%20Testing%20Continuo.md)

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

## **3. Framework de Apis**[](A28_Framework%20Testing%20Continuo.md)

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/fr-testing-cont/name_project.jpeg)
