---
title: "Funcionalidades API Management Azure"
module: "Gobierno de API"
source_html: "27.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Funcionalidades API Management Azure

Existen diversas formas de trabajar con la lógica de la API mediante el uso de políticas propias del servicio de API Management o personalizando algunas funcionalidades.

## Backends[](27_Funcionalidades%20API%20Management%20Azure.md)

Permite centralizar los endpoints de los backends así como la gestión de credenciales, certificados y fallbacks, para utilizar esta funcionalidad se requiere de configurarlo en primera instancia.

1. Ubicar la opción de `Backends` en la lista de features de API Management de Azure.

![apim-azure-backend-functionality](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/apim-azure-backend-functionality.png)

1. Dar click en `Add` para incorporar un nuevo endpoint

![apim-azure-add-backend-functionality](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/apim-azure-add-backend-functionality.png)

1. Se deben de definir los siguientes valores según las necesidades:

![apim-azure-config-backend-functionality](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/apim-azure-config-backend-functionality.png)

- En la opción de `name` se de ingresar el nombre del backend. Emplear la siguiente nomenclatura `be-platform-team`, por ejemplo: `be-aks-genesis`. 

- En la opción de `Description`, se debe de añadir una breve descripción para el backend. 

- En la opción de `Type`, se debe de elegir si se definirá una URL personalizada o si se conectará a recursos como Function App, Logic App o Web App. 

- En la opción de `Type`, se debe de elegir si se añadirán `headers` o `queryParameters` para enviar la información al backend así mismo permite el envío de `certificates`. 

- En la opción de `Authorization` se permite añadir cualquier cabecerá a través de `Named Values` o especificamente una de Oauth con `Schema` como Basic o Bearer así como el valor que tendrá

-. En la opción de `Query` se permite añadir cualquier parámetro.

-. En la opción de `Certificate` se permite añadir los certificados que necesiten. Se recomienda que los certificados sean cargados desde Key Vault en la misma sección de `Certificates`.

- En las opciones de validación de certificados se debe de tener presente lo siguiente:
    - `Validate certificate chain`, se debe de habilitar si se usan certificados autofirmados para validar la cadena de certificados puede contemplar CA.
    - `Validate certificate name`, se debe de habilitar para validar el `Subject` o `SAN` del certificado.

1. Para incorporarlo dentro de las APIs, se debe de añadir la siguiente política al final de la etiqueta `inbound`:

`xml
<set-backend-service backend-id="be-aks-genesis" />`

## Fragments[](27_Funcionalidades%20API%20Management%20Azure.md)

Permite generar código reutilizable entre multiples políticas de APIs.

## Schemas[](27_Funcionalidades%20API%20Management%20Azure.md)

Valida los esquemas de entrada de las APIs para evitar ejercer la ejecución de la lógica asociado a la política del API.
