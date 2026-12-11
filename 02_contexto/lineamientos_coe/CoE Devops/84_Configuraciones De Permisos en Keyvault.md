---
title: "Configuraciones De Permisos en Keyvault"
module: "CoE Devops"
source_html: "84.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Configuraciones De Permisos en Keyvault[](84_Configuraciones%20De%20Permisos%20en%20Keyvault.md)

Fecha: 14-03-2023 16:24

El propósito de este documento es guiar en la configuración de permisos en el azure keyvault para el uso del pipeline de copiado y actualización de secretos de keyvault
Este documento está dirigido al equipo de ingenieria, LT, arquitecto, developpers , operaciones y demás personal técnico que necesite configurar el componente de Azure Keyvault para que pueda integrarse con los pipeline  de copiado y actualización de secretos.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](84_Configuraciones%20De%20Permisos%20en%20Keyvault.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 07/02/2022 | Versión inicial | Alexis Huarac |
| 1.1 | 16/03/2023 | Versión inicial | Alexis Huarac |
| ​ |  |  |  |

## 1. Propósito[](84_Configuraciones%20De%20Permisos%20en%20Keyvault.md)

El propósito de este documento es guiar en la configuración de permisos en el azure keyvault para el uso del pipeline de copiado y actualización de secretos de keyvault.

## 2. Requisitos[](84_Configuraciones%20De%20Permisos%20en%20Keyvault.md)

- Tener permisos de administrador en el componente de keyvault

## 3. Configuraciones[](84_Configuraciones%20De%20Permisos%20en%20Keyvault.md)

Se debe de realizar los siguientes pasos para el componete de azure keyvault de cada mesa en los tres ambientes (DEV,CERT y PROD)

- **Estos pasos se debe de realizar para brindarle permiso al service principal de la mesa y al service principal del aks**

- **se debe de repetir los siguientes pasos por cada service principal mencionado** 

**3.1. Permisos a nivel de Access Policies**
Se debe de brindar permisos al service principal del aks y del propio azure keyvault de la mesa o tren, para ello se tiene que realizar los siguientes pasos

a. Hacer click en Access Policies (Politicas de Acceso) 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/AccessPolicies.png)

b. Hacer click en crear y seleccionar el template "**Key & secret Managment**" y seleccionar los valores que se muestran en la imagen referencial

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/crearPoliticas_1.png)

c. En la siguiente opción, agregar el service principal que se va a brindar permiso  ya sea el service principal de la mesa o del aks

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/crearPoliticas_2.png)

d. Darle click en siguiente y finalizar dando en **create**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/crearPoliticas_3.png)

**3.2. Permisos a nivel del IAM**

A nivel del  **Access control (IAM)** se debe de brindar permisos al service principal del aks y del propio azure keyvault de la mesa o tren, para ello se tiene que realizar los siguientes pasos

a. Hacer click en **Access control (IAM)**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/permisosIAM.png)

b. Se debe de seleccionar la opción **Role Assignments** y crear un role de tipo contributor  para el service principal del aks y keyvault ( se adjunta imagen referencial)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/keyvault/config-access-keyvault/iam3.png)
