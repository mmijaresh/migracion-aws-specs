---
title: "Especificación de consumo APIs en API Management Azure"
module: "Integración"
source_html: "34.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

# Especificación de consumo APIs en API Management Azure[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

El presente documento tiene como finalidad explicar sobre el proceso de autenticación que se tiene para consumir las APIs que están expuestas en API Management Azure utilizando el Token AD.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 20/06/2022 | Versión inicial | Bryan Julca |

## 2. Propósito[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

El presente documento tiene como finalidad explicar sobre el proceso de autenticación que se tiene para consumir las APIs que están expuestas en API Management Azure utilizando Token AD. Se puede revisar los flujos de autenticación al siguiente enlace [Flujos de autenticación API Management](https://ad-tdp.azurewebsites.net/lineamientos/integracion/flujos-oauth-apimanagement)

## 3. Arquitectura[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

Para realizar una integración con los servicios expuestos en TdP se debe hacer llamado a las APIs expuestas en API Management de Azure.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/oauthArchitecture.png)

## 4. Autenticación[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

#### 4.1. JWT[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

En Azure se emplea JSON Web Token (JWT) para la generación y validación de tokens hacia la capa de API Management el cual está vinculado con Azure Active Directory, el cual tendrá un rol significativo para validar los tokens que se envíen en las peticiones o consultas a las APIs de TdP.

Para la elaboración del JWT en un entorno de desarrollo se debe de ingresar a la página [JWT Generator](https://www.javainuse.com/jwtgenerator).

En la sección "JWT Payload", se requiere llenar los valores de los siguientes campos con información relevante para el token:

| Campo | Descripción |
| --- | --- |
| Issuer | Identificada al servidor o sistema que emite el token |
| Issued At | Fecha y hora con la que se está emitiendo el token |
| Expiration | Fecha y hora asociada la caducidad del token |
| Audience | Identificada a los destinatarios a los que va dirigido el token. Está asociado al host del API Management del entorno que se requiera generar el token |
| Subject | Identificada al usuario que emite el token. Está asociado al correo corporativo de quien genera el token |
| client_id | Identificador público de la aplicación. Asociado al Service Principal en AAD |
| secret_id | Dato confidencial para validar la autenticidad de la aplicación. Asociado al Service Principal en AAD |
| tenant | Identificador de la organización. Asociado al Service Principal en AAD |

- Nota: Los valores como **client_id**, **client_secret** y **tenant** los proporciona el equipo de ingeniería.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/claims.png)

En la sección "Create JSON Web Token Using Secret Key",  se debe utilizar el siguiente valor para el entorno de desarrollo:

| Campo | Valor | Descripción |
| --- | --- | --- |
| Key | <key> | Llave para firmar el token. Solicitar al responsable de cada entorno |
| Algorithm | HS256 | Algoritmo que se necesita para firmar el token |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/signedJwt.png)

**Para los entornos de Certificación y Producción los gestores de cada entorno deben de proporcionar el JWT que se ha generado manualmente en esta sección ya que los valores asociados al Service Principal son datos sensibles. En el entorno de Desarrollo el LT es el responsable de generar los JWT en caso se requiera para un proceso manual, en el escenario de despliegues automatizados el flujo para Frontend se realizará de manera automatica en base a una propiedad**

- Nota: El JWT generado puede tener un tiempo de validez de hasta máximo 1 año.

#### 4.2. OAuth[](34_Especificaci%C3%B3n%20de%20consumo%20APIs%20en%20API%20Management%20Azure.md)

El flujo de autenticación empleado para consumir los servicios expuestos en API Management es "Client Credentials", el diagrama de flujo para comprender mejor la integración es el siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/oauthDiagramFlow.png)

El primer paso para consumir los servicios expuesto en Azure es generar un "Access Token", para ello se requieren los siguientes datos:

| Concepto | Valor | Descripción |
| --- | --- | --- |
| Método HTTP | POST | Método HTTP asociado al recurso a consumir |
| Endpoint | https://apimngr-genesis-dev.azure-api.net/auth | URL para consumir el API de Oauth en API Management Azure |
| Cabecera - Authorización | Bearer | Dato asociado al token generado manualmente |
| Cabecera - Ocp-Apim-Subscription-Key | 675cd0dfe70e40c7aab70a2257f7542e | Dato asociado a cada entorno de API Management para validar los accesos |

Petición ejemplo para consumir el servicio

```
```

```
```

| 1 2 3 | curl --location --request POST 'https://apimngr-genesis-dev.azure-api.net/auth' \ --header 'Ocp-Apim-Subscription-Key: 675cd0dfe70e40c7aab70a2257f7542e' \ --header 'Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE2NTU3NjA2ODUsImV4cCI6MTY4NzI5NjY4NSwiYXVkIjoiaHR0cHM6Ly9hcGltbmdyLWdlbmVzaXMtZGV2LmF6dXJlLWFwaS5uZXQiLCJzdWIiOiJ4eHh4eHhAdGVsZWZvbmljYS5jb20iLCJjbGllbnRfaWQiOiIzZGNiZmJjMi01MGU0LTQyZjctYmFjNy0xYzdmOGQxMGMzNDAiLCJzZWNyZXRfaWQiOiI1U0Q4UX5KWWl6MX5xZ2NjYmVLT1VMeEtFdFhGTktnb3A2fmt6YS5VIiwidGVuYW50IjoiOTI5NjE2ZmYtODE4Yy00NTQxLWIwNzEtMmJkNmFiOTEyZTg4In0.ahL9vPSONnUOtJfJD2jF7y8p839uVg3ffJMyqn_a04M' |
| --- | --- |

Al obtener respuesta del API Oauth, el valor asociado a "access_token" debe ser enviado en la petición hacia el Web API que la aplicación necesita consumir, el valor debe viajar a través de la cabecera "Authorization" de tipo "Bearer Token".

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/oauthResponse.png)

De esta manera se deben de realizar las peticiones hacia la Web API

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/guideline-ant/spec-consume-apis-on-apim/webApiRequest.png)
