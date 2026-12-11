---
title: "AZURE KEY VAULT"
module: "FrontEnd"
source_html: "10.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# AZURE KEY VAULT[](10_AZURE%20KEY%20VAULT.md)

En el presente documento se describirán los diferentes aspectos y lineamientos para tener en cuenta en el manejo de valores sensibles dentro de los repositorios código y uso de Azure Key Vault para manejar los valores sensibles.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](10_AZURE%20KEY%20VAULT.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 31/01/2024 | Documento Inicial | Fabio Colan |

## 2. PROPOSITO[](10_AZURE%20KEY%20VAULT.md)

En el presente documento se describirán los diferentes aspectos y lineamientos a tener en cuenta para el manejo de valores sensibles dentro de los repositorios código y uso de Azure Key Vault para manejar los valores sensibles.

## 3. CONFIGURACIÓN EN LA APLICACIÓN[](10_AZURE%20KEY%20VAULT.md)

En la aplicación frontend angular o react se debe configurar lo siguiente archivos:

### 3.1 Environments[](10_AZURE%20KEY%20VAULT.md)

Dentro del archivo environment según sea el ambiente (dev | cert | prod) agregamos una llave con el valor para cada ambiente de despliegue, considerar que el valor tiene que ser el mismo que el nombre del Azure Key Vault y debe tener la siguiente estructura KV-FRONTEND-{NOMBRE}
Recuerda tener la siguiente estructura de carpetas *src/enviroments/.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/enviroment.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/enviroment-var.png)

### 3.2 DevOps Properties[](10_AZURE%20KEY%20VAULT.md)

En el archivo cfg/devops.properties agregar el stage setsecrets según sea el ambiente (dev, cert, prod).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/devopspropeties.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/devopspropetiesstage.png)

En el archivo cfg/devops.properties agregar el siguiente flag {ambiente}.stages.setsecrets.type=from_kv según sea el ambiente (dev, cert, prod).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/devopspropetiesflag.png)

Esta configuración se ejecutará en tiempo de despliegue por Jenkins, el cual reemplazará la cadena 'KV-FRONTEND-{NOMBRE}' creada en los archivos environment en el paso anterior por el valor que se ha declarado en el Azure key Vault, esto antes de que se inicie el stage "build" del pipeline de despliegue de la aplicación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/pipelinesetsecret.png)

## 4. CREACION DE SECRETOS CON AZURE KEY VAULT[](10_AZURE%20KEY%20VAULT.md)

Crear su variable dentro del baúl de Azure Key Valult en el ambiente que requieran de la siguiente manera KV-FRONTEND-{NOMBRE }y setear el valor del secreto.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/keyvault.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-kv/keyvaultsecret.png)

## 5. REFERENCIA[](10_AZURE%20KEY%20VAULT.md)

[https://ad-tdp.azurewebsites.net/lineamientos/integracion/seguridad-en-arquitectura-serverless#6-1-referencias-a-key-vault-en-las-configuraciones-de-aplicaciones](https://ad-tdp.azurewebsites.net/lineamientos/integracion/seguridad-en-arquitectura-serverless#6-1-referencias-a-key-vault-en-las-configuraciones-de-aplicaciones)
