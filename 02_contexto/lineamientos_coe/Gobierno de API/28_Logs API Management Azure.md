---
title: "Logs API Management Azure"
module: "Gobierno de API"
source_html: "28.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Logs API Management Azure

Se empleará la propuesta de log forwarding, la cuál realizará la ingesta de datos en background para no alterar el rendimiento y operativa de los servicios expuestos en API Management Azure.

## Arquitectura[](28_Logs%20API%20Management%20Azure.md)

Para la solución se realizará la ingesta de datos a través de 3 event hubs para los requests, responses y errors; los cuales serán procesados por un Function App, el cuál realizará la ingesta de datos a New Relic

![apim-azure-log-architecture](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/apim-azure-log-architecture.png)
