---
title: "Versionamiento de API"
module: "Gobierno de API"
source_html: "25.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Versionamiento de API

Es el proceso de gestión y seguimiento de los cambios en una API, esto implica que se tengan que entregar nuevas funcionalidades o características además de la corrección de vulnerabilidades de seguridad, todo cambio realizado se debe de comunicar con los consumidores de las APIs. 

## Versionamiento Semántico[](25_Versionamiento%20de%20API.md)

Para tener un mejor control sobre como se versionan las APIS se emplea un versionamiento de tipo semántico, en donde se emplean cambios mayores, menores y correciones que le indican al consumidor del API sobre que cambios ha sufrido el API. 

![api-versioning](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/api-versioning.png)

Para el manejo de versionamiento mayor se tiene que considerar los siguientes puntos:

1. Renombrar una propiedad o endpoint
2. Convertir un parámetro opcional en obligatorio:
3. Modificar un formato o tipo de datos
4. Nueva característica o funcionalidad que es incompatible con la versión existente

## Deprecación[](25_Versionamiento%20de%20API.md)

Cuando sea necesario eliminar una versión antigua de un API, se debe de realizar gradualmente. Estableciendo un calendario claro para su retiro, dando a los consumidores tiempo suficiente para migrar a la nueva versión. Durante el periodo de retiro, es importante que se mantenga dado solo soporte a la versión a retirar siga dando soporte a la versión antigua.

## Equipos[](25_Versionamiento%20de%20API.md)

Es imperativo que el diseño de las APIs lo elabore el equipo de **Sunqu**, desde su concepción hasta deprecación, con el apoyo del **Arquitectura de Sistemas** al tener contexto de las solicitudes de parte de negocio. La sinergia de los dos equipos permitirán tener un control claro y preciso del versionamiento de los servicios. 

Un punto principal de esto es que el diseño de las APIs bajo los lineamiento de Gobierno de API se rige con el principio de **API First Design** por lo que antes de iniciar los desarrollos se debe tener terminada la defición del API.
