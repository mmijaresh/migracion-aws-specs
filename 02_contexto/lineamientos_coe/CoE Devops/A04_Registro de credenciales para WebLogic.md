---
title: "Registro de credenciales para WebLogic"
module: "CoE Devops"
source_html: "A04.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Registro de credenciales para WebLogic[](A04_Registro%20de%20credenciales%20para%20WebLogic.md)

Fecha: 04-03-2024 15:17

El siguiente documento tiene como propósito guiar al lector en la configuración del Pipeline de Backend para Weblogic en el ambiente Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar credenciales de Weblogic y los secretos de jenkins.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A04_Registro%20de%20credenciales%20para%20WebLogic.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|04/03/2024|Versión inicial|Daniel Márquez|
​

## **REQUISITOS:**[](A04_Registro%20de%20credenciales%20para%20WebLogic.md)

•   Las credenciales del usuario de weblogic y su password (Deben ser iguales que las credenciales ssh)

## **CONSIDERACIONES:**[](A04_Registro%20de%20credenciales%20para%20WebLogic.md)

•   La configuración de los secretos en jenkins la debe realizar el equipo de operaciones
•   Para el presente documento se utiliza como ejemplo la mesa "genesis" y el ambiente de desarrollo (dev) 

## **PASO A PASO:**[](A04_Registro%20de%20credenciales%20para%20WebLogic.md)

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

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/registry-cred-weblogic/creating_hostname_cred.png)
