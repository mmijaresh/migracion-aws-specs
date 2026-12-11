---
title: "Resolución de problemas en pases a producción"
module: "CoE Devops"
source_html: "19.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Resolución de problemas en pases a producción[](19_Resoluci%C3%B3n%20de%20problemas%20en%20pases%20a%20producci%C3%B3n.md)

Cuando el despliegue de un pipeline falla puede darse por dos motivos, inadecuada configuración antes del despliegue de un pipeline o un error del propio pipeline.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](19_Resoluci%C3%B3n%20de%20problemas%20en%20pases%20a%20producci%C3%B3n.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|06/01/2023|Versión inicial|Hans Farro|
​

Cuando el despliegue de un pipeline falla puede darse por dos motivos, inadecuada configuración antes del despliegue de un pipeline o un error del propio pipeline.
Bajo esta premisa surgen dos preguntas:

## 1. ¿Cuándo se considera que es un error del pipeline?[](19_Resoluci%C3%B3n%20de%20problemas%20en%20pases%20a%20producci%C3%B3n.md)

Se considera un error del pipeline cuando el log nos advierte de un error relacionado con la red de Jenkins y los nodos esclavos o que un comando no se ejecutó correctamente debido a Jenkins.
Ejemplo 1: El siguiente log nos muestra la ejecución de un comando de Git para clonar un repositorio genérico de Charts de Helm, este error sucede por la conectividad con los nodos esclavos que se encuentran desconectado. Para solucionarlo se debe volver a ejecutar el pipeline, tener en cuenta que esto no afecta en el despliegue del microservicio ya que hasta este punto no se ha desplegado el microservicio.

![New resolucion 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion1new.png)

Ejemplo 2: El siguiente log nos muestra que la creación de la imagen de un microservicio que falla en ubicar el archivo JAR, esto debido a que en pasos anteriores no se descargo este archivo. Para solucionarlo debemos volver a ejecutar el pipeline para que descargue el archivo y se supere el error.

![New resolucion 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion2new.png)

El siguiente log nos muestra un error al ubicar un archivo ZIP para subirlo a la función de Azure, esto debido a que en pasos anteriores no se descargó este archivo. Para solucionarlo debemos volver a ejecutar el pipeline para que descargue el archivo y se supere el error.

![New resolucion 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion3new.png)

Ejemplo 3: El siguiente log “java.io.IOException: Unexpected termination of the channel” es un error muy común y se debe a que los nodos esclavos se encuentran deshabilitados por una intermitencia de conectividad con el nodo maestro de Jenkins. Para solucionarlo debemos volver a ejecutar el pipeline, tener en cuenta que esto no afecta en el despliegue del microservicio ya que hasta este punto no se ha desplegado.

![New resolucion 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion4new.png)

## 2. ¿Cuándo es un error por configuración del pipeline ejecutado?[](19_Resoluci%C3%B3n%20de%20problemas%20en%20pases%20a%20producci%C3%B3n.md)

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

![New resolucion 8](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/jenkins-catalog-error/troubleshooting-prod/resolucion8new.png)
