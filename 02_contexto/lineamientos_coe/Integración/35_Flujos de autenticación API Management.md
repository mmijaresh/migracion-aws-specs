---
title: "Flujos de autenticación API Management"
module: "Integración"
source_html: "35.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Flujos de autenticación API Management[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

En el presente documento se explicarán la arquitectura y flujos asociados a los diferentes mecanismos de autenticación que se maneja para la autenticación de servicios expuestos en API Management Cloud y On Premise.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 08/03/2022 | Versión inicial | Bryan Julca |

## 2. Propósito[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

En el presente documento se explicarán la arquitectura y flujos asociados a los diferentes mecanismos de autenticación que se maneja para la autenticación de servicios expuestos en API Management Cloud y On Premise

## 3. API Management Azure[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

La autenticación que se emplea para consumir los servicios expuestos en el API Management son Oauth 2.0 y existen casos excepcionales donde se utiliza Basic Authenticatión (no recomendable) con previa aprobación del equipo de Seguridad. Los flujos que están presentes en esta nube son:

#### 3.1 API OAuth (Token AD)[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

La generación del token que permite interactuar con las API's expuesta en API Management se realiza a través de la herramienta Jenkins. En cada ejecución se generá un nuevo token que tiene tiempo de vida de 1 año.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/TokenAD.png)

- Las aplicaciones móviles nativas e hibridas se encuentran fuera del alcance.

###### 3.1.1 Diagramas de procesos[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

La generación del token asociado a las WebApp que son desplegadas en Blob Storage se realiza de la siguiente manera:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/JenkinsProcessFlowDiagram.png)

Así mismo el proceso de interacción de las WebApps hacia API Management mediante este tipo de flujo es el siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/ConsumptionTokenADProcessFlowDiagram.png)

#### 3.2 AD B2C[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

La generación del token que permite interactuar con las API's expuesta en API Management se realiza a través de la interacción de AD B2C que es un servicio de Azure, el cuál controla los accesos de las cuentas de usuarios internos.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/TokenB2C.png)

Existen 2 tipos de autenticaciónes las cuales son:
* Seguridad

Esta orientado a aplicaciones selfservice como web autogestion
* TI:

Esta orientado a aplicaciones internas como wappe

###### 3.2.1 Diagramas de procesos[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

La generación del token asociado a este tipo de aplicaciones se realiza de la siguiente manera:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/OauthB2CProcessFlowDiagram.png)

- Cuando el tiempo de vida del logeo expire o el token caduque se debe de realizar nuevamente el proceso de logeo.

## 4. API MAnagement On Premise[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

La generación del token que permite interactuar con las API's expuesta en API Management se realiza a través de los componentes Functions y Table Storage (gestión de token on premise), los cuales permiten que los microservicios tengan activos los tokens de "access token" que tiene un tiempo de vida de 1 hora y "refresh token" que tiene un tiempo de vida de 30 días. 

- El tiempo que se utilice para ejecutar los functions de tipo "Timmer" deben de ser mejor a lo indicado previamente para no presentar problemas de que el token o refresh token han vencido.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/TokenOnPremise.png)

###### 4.1 Diagramas de procesos[](35_Flujos%20de%20autenticaci%C3%B3n%20API%20Management.md)

El diagrama de proceso para la generación de token es el siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/OauthOnPremiseProcessFlowDiagram.png)

Así mismo el proceso de interacción de los microservicios hacia API Management On Premise mediante este tipo de flujo es el siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/flow-auth-apim/ConsumptionTokenOnPremiseProcessFlowDiagram.png)
