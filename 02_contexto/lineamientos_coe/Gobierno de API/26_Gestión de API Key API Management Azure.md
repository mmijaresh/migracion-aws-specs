---
title: "Gestión de API Key API Management Azure"
module: "Gobierno de API"
source_html: "26.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Gestión de API Key API Management Azure

API Key es un mecanismo de autenticación complementario que se acopla ya sea a un flujo de autenticación con OAuth o mTLS, en este caso se ha de tener que asociar cada API Key a cada aplicación y sus diferentes plataformas donde están alojadas, por ejemplo:

- Si una aplicación tiene canales de ingreso tanto por Web como Móvil, se deben de generar diferentes API Keys por cada plataforma que tiene.

A continuación se mostrará una manera de distribución de API Key por aplicación.

![apim-azure-api-key](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/apim-azure-api-key.png)

En este escenario al estar trabajando con API Management de Azure los API Keys son administrados como "Subscriptions" y asociados a "Products" por lo que este enlace permite realizar el proceso de segregación y autenticación de las aplicaciones.
