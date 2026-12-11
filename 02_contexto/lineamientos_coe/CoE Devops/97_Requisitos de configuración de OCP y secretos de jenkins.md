---
title: "Requisitos de configuración de OCP y secretos de jenkins"
module: "CoE Devops"
source_html: "97.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Requisitos de configuración de OCP y secretos de jenkins[](97_Requisitos%20de%20configuraci%C3%B3n%20de%20OCP%20y%20secretos%20de%20jenkins.md)

Fecha: 04-11-2022 16:32

El siguiente documento tiene como propósito guiar al lector en la configuración del Pipeline de Backend en Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar el ocp y los secretos de jenkins.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](97_Requisitos%20de%20configuraci%C3%B3n%20de%20OCP%20y%20secretos%20de%20jenkins.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 6.0 | 22/03/2024 | Versión Actualizada | Daniel Márquez |
| 5.0 | 03/01/2023 | Versión Actualizada | Gerald Ortiz |
| 4.0 | 22/11/2022 | Versión Actualizada | Gerald Ortiz |
| 3.0 | 10/11/2022 | Versión Actualizada | Gerald Ortiz |
| 2.0 | 07/11/2022 | Versión Actualizada | Gerald Ortiz |
| 1.0 | 04/11/2022 | Versión inicial | Gerald Ortiz |

##### **CONFIGURACIÓN DE OPENSHIFT**[](97_Requisitos%20de%20configuraci%C3%B3n%20de%20OCP%20y%20secretos%20de%20jenkins.md)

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
```

```
```

| 1 2 3 4 5 6 | Name: Colocar "jenkinsAdmin"   Namespace: Elegir el proyecto creado   Role Name: Seleccionar "admin"   Subject: Seleccionar "ServiceAccount"   Subject namespace: Seleccionar el proyecto creado   Subject name: Colocar el nombre del ServiceAccount creado (jenkins-op) |
| --- | --- |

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

    

##### **CONFIGURACIÓN DE JENKINS**[](97_Requisitos%20de%20configuraci%C3%B3n%20de%20OCP%20y%20secretos%20de%20jenkins.md)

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
