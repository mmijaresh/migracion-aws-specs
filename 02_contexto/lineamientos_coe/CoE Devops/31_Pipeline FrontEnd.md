---
title: "Pipeline FrontEnd"
module: "CoE Devops"
source_html: "31.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline FrontEnd[](31_Pipeline%20FrontEnd.md)

## 1. Propósito[](31_Pipeline%20FrontEnd.md)

El propósito de este documento es guiar en la configuración y ejecución de los pipelines FrontEnd.
Este documento está dirigido a los LT, arquitecto, developpers , operaciones y demás personal técnico que requiran hacer uso de un pipeline de tipo FrontEnd

## 2. Requisitos[](31_Pipeline%20FrontEnd.md)

- Accesos a bitbucket para la actualización de fuentes
- Accesos a la Heramienta Devops: Jenkins

## 3. Alcance de funcionalidades[](31_Pipeline%20FrontEnd.md)

### Se debe tener como guía la configuración base de proyectos Frontend: [Lineamiento FrontEnd: Configuración de proyectos FrontEnd](https://backstage.genesiswebapps.net/catalog/default/component/frontend/docs/guideline/general-guid/)[](31_Pipeline%20FrontEnd.md)

## 4. Configuraciones previas[](31_Pipeline%20FrontEnd.md)

Para realizar los despliegues a blobstorage, se necesita coordinar con el equipo de **Ingeniería** el registro de las siguientes credenciales.

- **Blob Storage:** Crear credencial en Jenkins de tipo Secret Text para registrar el connection string del Access Key del storage account para conectarse al Blob Storage

* azure-blob-[team]-[deploy_key]-dev
  * azure-blob-[team]-[deploy_key]-cert
  * azure-blob-[team]-[deploy_key]-prod

Ejemplo:
  * azure-blob-genesis-designsystemWeb-dev
  * azure-blob-genesis-designsystemWeb-cert
  * azure-blob-genesis-designsystemWeb-prod

```
```

```
```

| 1 | Nota: El nombre **deploy_key**  es el valor del parametro -d que se utilizó por linea de comandos al momento de crear su job con gencli, esto se especificó en el modelo operativo **[Crear Job tipo FrontEnd con gencli](https://backstage.genesiswebapps.net/catalog/default/component/coe-devops/docs/guideline/tool-profiling/onboarding-devops/create-pipelines-gencli/)** |
| --- | --- |

## 5 . Ejecución de pipeline[](31_Pipeline%20FrontEnd.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-frontend/pipelineFrontEnd.png)
