---
title: "[PLATAFORMA] [COE] Exploracion y revision de documentacion IaC y Bicep para la creacion de container apps."
module: "Plataforma"
source_html: "54.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# **[PLATAFORMA] [COE] Exploracion y revision de documentacion IaC y Bicep para la creacion de container apps.**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

**TEC-4787**

## **IaC y terraform**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

### **Cambios Frecuentes en el Proveedor azurerm**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Terraform sigue evolucionando rápidamente, especialmente el proveedor de Azure (azurerm). Esto puede implicar ajustes frecuentes en las configuraciones de Terraform para alinearse con las nuevas versiones y evitar problemas de compatibilidad. Este aspecto puede ser una carga para equipos que desean estabilidad y consistencia a largo plazo en sus configuraciones de IaC.

Fuente: [https://github.com/hashicorp/terraform-provider-azurerm/releases](https://github.com/hashicorp/terraform-provider-azurerm/releases)

### **Gestión de Recursos sin Destrucción**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Uno de los desafíos de Terraform es que, dependiendo de los cambios que se hagan en la configuración, Terraform puede decidir que es necesario destruir y recrear un recurso para implementar los cambios. Esto es algo que a menudo se puede evitar con configuraciones cuidadosas, pero no siempre es posible debido a la naturaleza de cómo funciona Terraform.

*Ejemplo:* Cambiar el tamaño de una máquina virtual o la configuración de red en muchos casos podría forzar a Terraform a destruir el recurso y volver a crearlo, lo que no es deseable en un entorno de producción.

Podríamos regular los recursos con comandos terraform como por ejemplo:

**Listar y eliminar todos los recursos del estado**

```
```

```
```

| 1 2 3 4 5 6 | resources=\$(terraform state list)     for resource in \$resources; do         terraform state rm \$resource     done      terraform plan -out=tfplan -var client_id=$ARM_CLIENT_ID -var client_secret=$ARM_CLIENT_SECRET -var subscription_id=$ARM_SUBSCRIPTION_ID -var tenant_id=$ARM_TENANT_ID |
| --- | --- |

Pero esto no permitiría actualizar los recursos, entonces deberíamos gestionarlos con un terraform refresh, añadiendo mas líneas al jenkinsfile.

## **Consideraciones sobre CDKTF**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Para abordar algunas de estas limitaciones, CDKTF (Cloud Development Kit for Terraform) es una alternativa que permite definir la infraestructura utilizando lenguajes de programación como TypeScript, Python, Java, entre otros. Esto proporciona más flexibilidad en la manipulación de recursos y en la lógica de implementación sin tener que depender únicamente de la sintaxis de HCL (HashiCorp Configuration Language) de Terraform.

*Pruebas desarrolladas con Terraform:*
- Si limpiamos el archivo state:

```
```

```
```

| 1 2 3 | ![](../../../../assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen9.png)  No se ejecutan cambios, requiere más código |
| --- | --- |

- Si no mantenemos el archivo state:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen10.png)

Planea reemplazar los recursos creados por otros con diferente nombre.

## **Bicep**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

- Limitada a Azure. 

- Para la implementación se requiere de instalar en la imagen:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen11.png)

- No hay problemas de conflicto con Terraform (pueden instalarse ambas herramientas sin problemas).

### **Diferencias entre una plantilla ARM (JSON) y Bicep:**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Ejemplo plantilla ARM:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen12.png)

Ejemplo bicep:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen13.png)

- El código bicep es menos verboso y mas fácil de leer y escribir que las plantillas ARM.

- La declaración de recursos en bicep es mas directa.

- La sintaxis, por ejemplo, en bicep los parámetros se declaran como param y en ARM están en la seccion parameters.

- De igual manera, se ofrece facilidad si se requiere transformar la plantilla bicep a archivo JSON de ARM con el comando: 

## **Terragrunt**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Por ser de terraform, se prevee los mismos cambios y arreglos de bugs.

## **Pulumi**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Ofrece un modelo de facturación basado en el número de recursos gestionados, lo cual puede resultar costoso para proyectos grandes, en comparación con herramientas como Terraform, que son de código abierto y gratuitas para la mayoría de los casos de uso

## **Desarrollo y pruebas con Bicep**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Se explora la herramienta Bicep para la creacion de los container apps y los recursos necesarios para su implementacion.

## **Criterios de aceptación**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

- CA1: Se debe explorar y revisar las herramientas IaC y Bicep, a la par de escoger la mas adecuada, que permita la gestión eficiente de recursos en Azure, asegurando que los Container Apps no sean reemplazados innecesariamente y que las actualizaciones a recursos existentes no resulten en su destrucción.

- CA2: Se deben manejar los recursos existentes y nuevos desde Terraform y/o Bicep, minimizando el uso de AZ CLI.

- CA3: Se debe documentar el proceso, con un bosquejo de las configuraciones de Terraform y/o Bicep, las modificaciones al Jenkinsfile, y cualquier configuración adicional necesaria para garantizar que los recursos se gestionen adecuadamente.

## **Pruebas realizadas**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Se crea el repositorio: [https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/c28ac0c055dc4eb398895620049952a9c298397a/?at=feature%2FTEC-4788-bicep](https://bitbucket.org/telefonica-peru/iac-genesis-dev/src/c28ac0c055dc4eb398895620049952a9c298397a/?at=feature%2FTEC-4788-bicep)
Rama: feature/TEC-4788-bicep.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen.png)

En las pruebas con Bicep, se verifica que la actualizacion de los recursos se hace a traves del codigo: 

- CPU: 0.5 - Memoria: 1Gi

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen1.png)

- CPU: 0.25 - Memoria: 0.5Gi 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen2.png)

*Nota:* Se comparte la tabla de combinaciones de memoria y CPU para los container apps:

**Memory combinations:** 

[cpu: 0.25, memory: 0.5Gi] 

[cpu: 0.5, memory: 1.0Gi] 

[cpu: 0.75, memory: 1.5Gi] 

[cpu: 1.0, memory: 2.0Gi] 

[cpu: 1.25, memory: 2.5Gi] 

[cpu: 1.5, memory: 3.0Gi] 

[cpu: 1.75, memory: 3.5Gi]

[cpu: 2.0, memory: 4.0Gi]

- Asimismo, la creacion de nuevos recursos a traves del pipeline (Con un diferente parametro Team), no sustituye a los recursos creados previamente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen3.png)

- 

Para solucionar algunos problemas en cuanto al despliegue del resource group (El cual va a contener el environment y el container app, entre otros recursos). Se añadio la siguiente logica en el jenkinsfile: 

- Se crea primero el grupo de recursos a nivel de suscripcion:

```
```

```
```

| 1 2 3 4 5 6 | az deployment sub create \     --location eastus2 \     --subscription $ARM_SUBSCRIPTION_ID \     --template-file modules/resourceGroup.bicep \     --parameters @modules/parameters.json \     --parameters team=${params.team} environment=${env.JOB_NAME.split("/")[0].split("_")[1]} location=eastus2 |
| --- | --- |

  - 

Se crean los recursos a nivel de resource group:

```
```

```
```

| 1 2 3 4 5 6 | az deployment group create \     --resource-group rg-${params.team}-${env.JOB_NAME.split("/")[0].split("_")[1]} \     --template-file main.bicep \     --parameters @parameters.json \     --parameters resourceGroupName=rg-${params.team}-${env.JOB_NAME.split("/")[0].split("_")[1]} team=${params.team} \     --parameters environment=${env.JOB_NAME.split("/")[0].split("_")[1]} |
| --- | --- |

    - Se ejecuta el pipeline con las correcciones realizadas:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen4.png)

## **Errores encontrados**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Se adjunta el codigo de errores y advertencias Bicep: [https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/bicep-core-diagnostics](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/bicep-core-diagnostics)

## **Conclusiones:**[](54_%5BPLATAFORMA%5D%20%5BCOE%5D%20Exploracion%20y%20revision%20de%20documentacion%20IaC%20y%20Bicep%20para%20la%20creacion%20de%20container%20apps..md)

Luego de realizadas las pruebas, se verifica la actualizacion de las propiedades el container app, sin necesidad de destruirlo y/o reemplazarlo:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen5.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen6.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/iac/aca-management/bicep/create-aca-with-bicep/Imagen7.png)

Cumpliendo los criterios de aceptación:

- **CA1:** Se revisa la herramienta Bicep, y se verifica que es la mas idonea para la creacion y actualizacion de recursos.

- **CA2:** Se manejan los recursos existentes con el minimo de AZ Cli

- **CA3:** Se documenta el proceso en los comentarios de la HU
