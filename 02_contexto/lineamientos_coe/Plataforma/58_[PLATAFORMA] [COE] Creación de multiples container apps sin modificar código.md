---
title: "[PLATAFORMA] [COE] Creación de multiples container apps sin modificar código"
module: "Plataforma"
source_html: "58.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] [COE] Creación de multiples container apps sin modificar código**[](58_%5BPLATAFORMA%5D%20%5BCOE%5D%20Creaci%C3%B3n%20de%20multiples%20container%20apps%20sin%20modificar%20c%C3%B3digo.md)

**TEC-4777**

El presente documento describe las pruebas realizadas para implementar múltiples aplicaciones de contenedores en Azure Container Apps sin modificar el código fuente de las aplicaciones, para garantizar una implementación uniforme y eficiente que se alinee con las necesidades de escalabilidad de la organización

## **Criterios de aceptación**[](58_%5BPLATAFORMA%5D%20%5BCOE%5D%20Creaci%C3%B3n%20de%20multiples%20container%20apps%20sin%20modificar%20c%C3%B3digo.md)

- CA1: La solución debe permitir la implementación de múltiples aplicaciones de contenedores con configuraciones predefinidas utilizando Terraform u otras herramientas, sin requerir modificaciones en el código fuente de las aplicaciones.

## **Pasos**[](58_%5BPLATAFORMA%5D%20%5BCOE%5D%20Creaci%C3%B3n%20de%20multiples%20container%20apps%20sin%20modificar%20c%C3%B3digo.md)

1. 

**Creación de repositorio:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/create-mult-aca/Imagen1.png)

2. 

**Modificación en pipeline:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/create-mult-aca/Imagen2.png)

3. 

**Se realizan las pruebas en el pipeline:**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/create-mult-aca/Imagen3.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/guideline/assets/guideline/iac/aca-management/terraform/create-mult-aca/Imagen4.png)

## **Conclusiones:**[](58_%5BPLATAFORMA%5D%20%5BCOE%5D%20Creaci%C3%B3n%20de%20multiples%20container%20apps%20sin%20modificar%20c%C3%B3digo.md)

- Se verifica que el archivo tfstate mantiene un registro de todos los recursos creados al correr el pipeline. 
- Al eliminar un recurso se presentan problemas.
- Se añaden validaciones para controlar los recursos del tfstate.

Debido a que el archivo jenkinsfile cambia y se realizan muchas validaciones por comandos AZ Cli, se descarta la solucion por el pase de parametros via jenkinsfile.
