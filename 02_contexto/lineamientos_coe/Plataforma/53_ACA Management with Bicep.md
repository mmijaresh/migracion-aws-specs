---
title: "ACA Management with Bicep"
module: "Plataforma"
source_html: "53.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# ACA Management with Bicep[](53_ACA%20Management%20with%20Bicep.md)

## date: 25-09-2024 16:06[](53_ACA%20Management%20with%20Bicep.md)

El propósito de este documento es recopilar el despliegue de los Azure Container Apps y los recursos necesarios vinculados a este, a traves de la herramienta Bicep.

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](53_ACA%20Management%20with%20Bicep.md)

|  |  |
| --- | --- |
| Autor | Carmen Gonzales |
| Version | 1.0 |
| Fecha | 25/09/2024 |

# 2. Gestion de recurso ACA[](53_ACA%20Management%20with%20Bicep.md)

## Pre requisito: Modificacion del archivo Dockerfile[](53_ACA%20Management%20with%20Bicep.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/modDocker.png)

## Pre requisito: Pipeline actualizado de img_terraform[](53_ACA%20Management%20with%20Bicep.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/pushAcr.png)

## Estructura del proyecto a traves de modulos[](53_ACA%20Management%20with%20Bicep.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/estructuraProyecto.png)

## Ubicacion del repositorio plantillas bicep[](53_ACA%20Management%20with%20Bicep.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/github.png)

## Ubicación del pipeline de prueba en Jenkins[](53_ACA%20Management%20with%20Bicep.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/pipeline.png)

## Ejemplo Despliegue ACA[](53_ACA%20Management%20with%20Bicep.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/ejemploACA.png)

## Nota: registro de errores e incidencias en cuanto al despliegue[](53_ACA%20Management%20with%20Bicep.md)

1. 

Se debe mantener una proporcion en cuanto a las propiedades del Container App, en cuanto al cpu y la memoria:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/memComb.png)

2. 

Es importante el orden en que se declaran los recursos en el archivo main.bicep:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/ordenMain.png)

3. 

En caso de crear un resource group con una subscripcion activa y existente, se debe tomar como targetScope a la subscripcion. Para los demas recursos que se crearon en el resourceGroup, se toma el targetScope como 'resourceGroup'.

4. 

Verificar los comandos az sean los indicados:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/azCli.png)

5. 

Verificar el nombre de los modulos no se repita en los archivos main:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/nombresUnicos.png)
