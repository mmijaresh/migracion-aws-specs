---
title: "[PLATAFORMA] [COE] Desarrollo activo creación de entornos usando container apps ó container apps job"
module: "Plataforma"
source_html: "57.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] [COE] Desarrollo activo creación de entornos usando container apps ó container apps job**[](57_%5BPLATAFORMA%5D%20%5BCOE%5D%20Desarrollo%20activo%20creaci%C3%B3n%20de%20entornos%20usando%20container%20apps%20%C3%B3%20container%20apps%20job.md)

**TEC-4667**

El presente documento tiene como objetivo describir el proceso y las pruebas realizadas con la herramienta Terraform para desplegar los Container Apps y los recursos vinculados.

## **Criterios de aceptación**[](57_%5BPLATAFORMA%5D%20%5BCOE%5D%20Desarrollo%20activo%20creaci%C3%B3n%20de%20entornos%20usando%20container%20apps%20%C3%B3%20container%20apps%20job.md)

- CA1: Los activos deben permitir la creación automatizada de entornos con Container Apps o Container Apps Job.
- CA2: La solución debe ser escalable y adaptable para diferentes entornos de desarrollo y producción.
- CA3: La creación de entornos debe integrarse con pipelines de CI/CD (Jenkins)  utilizando Terraform o herramientas equivalentes

## **Pasos**[](57_%5BPLATAFORMA%5D%20%5BCOE%5D%20Desarrollo%20activo%20creaci%C3%B3n%20de%20entornos%20usando%20container%20apps%20%C3%B3%20container%20apps%20job.md)

1. 

Se crea el pipeline:

[https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Terraform/job/iac-genesis-dev](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Terraform/job/iac-genesis-dev)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/Imagen1.png)

2. 

Se crea el repositorio en bitbucket:
    Rama: feature/TEC-4667

[https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/a0fafb69184a1952d5f293c661efc84a01f1bc7d/?at=feature%2FTEC-4667](https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/a0fafb69184a1952d5f293c661efc84a01f1bc7d/?at=feature%2FTEC-4667)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/Imagen2.png)

3. 

Se realizan las pruebas en las cuales se detecta que se toman los recursos del tfstate y se reemplazan por unos nuevos:

```
```

```
```

| 1 2 | [1mPlan:[0m 8 to add, 0 to change, 8 to destroy. [0m[90m |
| --- | --- |

  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/Imagen3.png)

4. 

Se intentan realizar mejoras y añadir scripts en python para analizar los recursos que se guardan en el tfstate:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/Imagen4.png)

5. 

Se verifican algunos errores en la ejecucion del pipeline y que aun sigue tomando los recursos del tfstate por loque se sugiere el uso de IaC para el manejo de condicionales y los recursos del state file.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | [1m  # module.vnet.azurerm_virtual_network.virtual_network [0m will be created    [0m  [32m+ [0m [0m resource "azurerm_virtual_network" "virtual_network" {         [32m+ [0m [0m address_space       = [             [32m+ [0m [0m "10.163.0.0/16",            ]        [32m+ [0m [0m dns_servers         = (known after apply)        [32m+ [0m [0m guid                = (known after apply)        [32m+ [0m [0m id                  = (known after apply)        [32m+ [0m [0m location            = "eastus2"        [32m+ [0m [0m name                = "VNET-cgonzales-aca-dev"        [32m+ [0m [0m resource_group_name = "RG-genesis-dev"        [32m+ [0m [0m subnet              = (known after apply)        [32m+ [0m [0m tags                = {            [32m+ [0m [0m "Environment" = "dev"            }        }        [1mPlan: [0m 16 to add, 0 to change, 1 to destroy.      [0m [90m    ───────────────────────────────────────────────────────────────────────────── [0m     Saved the plan to: tfplan     To perform exactly these actions, run the following command to apply: |
| --- | --- |

## **Conclusión:**[](57_%5BPLATAFORMA%5D%20%5BCOE%5D%20Desarrollo%20activo%20creaci%C3%B3n%20de%20entornos%20usando%20container%20apps%20%C3%B3%20container%20apps%20job.md)

Se cumplen con los CA:

- Se realiza el despliegue del Environment y Container apps a traves del pipeline, modifcando los parametros de entrada. 

- Se crean los recursos correspondientes, tomando la nomenclatura establecida hasta el momento del team, container_app_environment_name, container_app_name, environment, log works analytics, Vnet y subnet.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/terraform/Imagen5.png)

Sin embargo, debido a la destruccion y reemplazo de recursos por cada ejecución del pipeline, se sugiere probar otra herramienta.
