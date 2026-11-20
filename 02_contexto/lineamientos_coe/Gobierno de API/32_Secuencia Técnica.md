---
title: "Secuencia Técnica"
module: "Gobierno de API"
source_html: "32.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Secuencia Técnica

El documento de Flujo Secuencia Técnica (ST) cuenta con toda la información necesaria que se proporciona a los LT's o Arq. Sistemas para que conozcan como se conectan los sistemas y dirigen los flujos de los servicios.

```
```

```
```

| 1 2 3 4 5 | ├───v1 │   └───flows │       ├───operationId[0].md │       ├───operationId[1].md │       └───operationId[n].md |
| --- | --- |

Se pueden generar numerosos "operationId" del método o recurso que se requiere generar documentación. En la siguiente imagen se puede visualizar lo indicado:

![process-technical-sequence-folder-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-sequence-folder-structure.png)

Esta estructura permite actualizar la documentación de manera ordenada y sobre todo logra el objetivo de ser mantenible, ya que se independiza el documento por operación.

Para realizar la actualización de los flujos de secuencia técnica, se requiere que se brinde por parte de Arq. Sistemas para adecuar los campos de los sistemas previamente definidos con terminos no técnicos. De esta manera Sunqu puede presentar los flujos de sencuencia técnica más apegado al consumo real del API.
