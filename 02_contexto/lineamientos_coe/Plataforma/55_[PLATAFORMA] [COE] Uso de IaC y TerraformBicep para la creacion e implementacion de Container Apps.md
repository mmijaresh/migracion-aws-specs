---
title: "[PLATAFORMA] [COE] Uso de IaC y Terraform/Bicep para la creacion e implementacion de Container Apps"
module: "Plataforma"
source_html: "55.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] [COE] Uso de IaC y Terraform/Bicep para la creacion e implementacion de Container Apps**[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

**TEC-4788**

Se desarrollan las pruebas necesarias para utilizar IaC y/o Terraform/Bicep para la creación e implementación de Container Apps de tal manera que se asegure que los recursos se gestionen de manera eficiente sin reemplazar los existentes, con la posibilidad de permitir modificaciones internas (memoria, cpu, outbound_ip_addresses, etc) sin afectar la estabilidad del entorno.

## **Criterios de Aceptación:**[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

**CA1:** Los recursos creados no deben ser reemplazados a menos que se realicen cambios internos necesarios, como aumento de memoria o ajustes en el cpu. Estas modificaciones no deben resultar en la destrucción del recurso.

**CA2:** Todos los recursos se deben desplegar y gestionar en un ambiente de pruebas.

**CA3:** A traves del pipeline de jenkins se visualizara si la creación y gestión de los recursos fue exitosa o si se encontraron problemas. Esto incluye verificar que los recursos se hayan creado o modificado de acuerdo a los parámetros establecidos sin ser destruidos.

**CA4:** Se debe documentar todo el proceso de creación y modificación de los recursos, incluyendo cualquier configuración especial en Terraform o ajustes en la herramienta de IaC seleccionada. La validación en el ambiente de pruebas debe ser detallada.

**CA5:** Toda la gestión de los recursos debe realizarse a través de Terraform/Bicep, evitando en lo posible el uso de AZ CLI, y asegurando que las configuraciones se mantengan dentro de las herramientas de IaC seleccionadas.

## **Desarrollo por criterios de aceptación**[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

### CA1: Los recursos creados no deben ser reemplazados a menos que se realicen cambios internos necesarios, como aumento de memoria o ajustes en el cpu. Estas modificaciones no deben resultar en la destrucción del recurso[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

- Se realizan los despliegues a través del pipeline de pruebas:
    [https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Terraform/job/iac-genesis-lab-bicep/](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Terraform/job/iac-genesis-lab-bicep/)

En este, se verifica que no se destruyen los recursos. Se toman de la plantilla main.bicep y se ejecutan con total normalidad. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen1.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen2.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen3.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen4.png)

- Asimismo, la actualización de las propiedades de los recursos, no conllevan la destrucción de los mismos. Como ejemplo se toma a los container apps creados:

CPU: 0.5 - Memoria: 1Gi

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen5.png)

CPU: 0.25 - Memoria: 0.5Gi 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen6.png)

### CA2: Todos los recursos se deben desplegar y gestionar en un ambiente de pruebas.[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

- Todos los recursos se despliegan a través del pipeline de pruebas:

[https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Terraform/job/iac-genesis-lab-bicep/](https://devopstdp.eastus2.cloudapp.azure.com/view/Genesis/job/Genesis_dev/job/Terraform/job/iac-genesis-lab-bicep/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen7.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen8.png)

- Para las plantillas bicep se usa el repositorio:

[https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/233a3daeaa7b742c254721f76db448883e1c8652/?at=feature%2FTEC-4788-bicep](https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/233a3daeaa7b742c254721f76db448883e1c8652/?at=feature%2FTEC-4788-bicep)

Rama: feture/TEC-4788-bicep

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen9.png)

### CA3: A traves del pipeline de jenkins se visualizara si la creación y gestión de los recursos fue exitosa o si se encontraron problemas. Esto incluye verificar que los recursos se hayan creado o modificado de acuerdo a los parámetros establecidos sin ser destruidos.[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

- Se verifica a través de los pipelines de Jenkins si los recursos fueron creados o administrados correctamente.

- En caso de error, el stage correspondiente, se mostrara con estado failed.

- En caso de éxito, el stage correspondiente, mostrara el mensaje Success.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen10.png)

### CA4: Se debe documentar todo el proceso de creación y modificación de los recursos, incluyendo cualquier configuración especial en Terraform o ajustes en la herramienta de IaC seleccionada. La validación en el ambiente de pruebas debe ser detallada.[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

- Todo el código se encuentra compartido en la ruta: 

[https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/233a3daeaa7b742c254721f76db448883e1c8652/?at=feature%2FTEC-4788-bicep](https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/233a3daeaa7b742c254721f76db448883e1c8652/?at=feature%2FTEC-4788-bicep)

Rama: feature/TEC-4788-bicep

En este se encuentran las plantillas bicep usadas para desplegar los recursos. 

- Asimismo, se comparte las modificaciones que se realizaron en la imagen que se usa para desplegar el container environment y los apps:

Ruta: [https://bitbucket.org/telefonica-peru/im-genesis-terraform/src/87f3166b9a617b5b809c977f223be539bad2001b/cfg/Dockerfile](https://bitbucket.org/telefonica-peru/im-genesis-terraform/src/87f3166b9a617b5b809c977f223be539bad2001b/cfg/Dockerfile) 

Rama: develop

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | --- se instala curl y jq  # Actualizar el sistema y instalar herramientas necesarias RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get -y upgrade && \     apt-get install -y wget unzip git curl jq && \     rm -rf /var/lib/apt/lists/*  --- Se instala libicu por un tema de globalización con la herramienta bicep # Instalar la biblioteca ICU para manejar globalización RUN apt-get update && apt-get install -y libicu-dev  --- Se instala la herramienta bicep  # Instalar Bicep CLI RUN curl -Lo bicep https://github.com/Azure/bicep/releases/latest/download/bicep-linux-x64 && \     chmod +x ./bicep && \     mv ./bicep /usr/local/bin/bicep && \     bicep –version |
| --- | --- |

El archivo dockerfile quedaría como el siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen11.png)

### CA5: Toda la gestión de los recursos debe realizarse a través de Terraform/Bicep, evitando en lo posible el uso de AZ CLI, y asegurando que las configuraciones se mantengan dentro de las herramientas de IaC seleccionadas.[](55_%5BPLATAFORMA%5D%20%5BCOE%5D%20Uso%20de%20IaC%20y%20TerraformBicep%20para%20la%20creacion%20e%20implementacion%20de%20Container%20Apps.md)

- Se evita el uso de comandos AZ, reduciéndose solo a los usados en el archivo jenkinsfile:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen12.png)

- Todas las configuraciones se mantienen en un archivo de parámetros:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen13.png)

- Y en las plantillas correspondientes a cada recurso:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/bicep-deploy-aca/Imagen14.png)
