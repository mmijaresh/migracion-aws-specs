---
title: "Polimorfismo"
module: "Gobierno de API"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Polimorfismo

El polimorfismo refiere a la adaptación de un objeto en multiples formas, dependiendo normalmente de la herencia explícita de objetos. El uso de polimorfismo permite tener mayor flexibilidad e independencia entre la aplicación de objetos y las caracteristicas propias de los objetos derivados.

![api-polymorphism](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-polymorphism.png)

## Aplicación[](04_Polimorfismo.md)

**Es importante recordar que para aplicar polimorfismo se debe conocer las bases del [diseño de APIs](03_OpenAPI%20Specification.md) con OpenAPI Specification**

La aplicación de polimorfismo esta enfocada en los esquemas y el uso de una propiedad especifica llamada `discriminator` que permite al API discenir el tipo de esquema debe de utilizar, es aplicable tanto para las peticiones como respuestas de las operaciones de las APIs.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | CharacteristicType:   type: object   properties:     '@type':       type: string       enum:         - Mobile         - Landline         - InternetConnection         - TvPackage     name:       type: string     description:       type: string   discriminator:      propertyName: '@type'   required:     - '@type' |
| --- | --- |

NOTA: Se debe de utilizar `@type` para asociar la propiedad que hará referencia al polimorfismo.

Los objetos asociados al esquema con propiedad `discriminator` deben de hacer referencia hacia el mediante `allOf`.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 | Mobile:   allOf:     - $ref: "#/components/schemas/CharacteristicType"     - type: object       properties:         simcard:           type: string         phoneNumber:           type: integer           format: int64       required:         - simcard         - phoneNumber Landline:   allOf:     - $ref: "#/components/schemas/CharacteristicType"     - type: object       properties:         number:           type: integer           format: int64       required:         - number InternetConnection:   allOf:     - $ref: "#/components/schemas/CharacteristicType"     - type: object       properties:         downloadSpeed:           type: integer         uploadSpeed:           type: integer         unit:           type: "string"           enum:             - "bytes"             - "KB"             - "MB"             - "GB"           default: "MB"       required:         - downloadSpeed         - uploadSpeed         - unit TvPackage:   allOf:     - $ref: "#/components/schemas/CharacteristicType"     - type: object       properties:         movieChannel:           type: boolean         musicChannel:           type: boolean |
| --- | --- |

En este escenario OpenAPI Specification no genera de manera automatica los ejemplos, por lo que se debe de añadir manualmente (revisar los [tipos de datos](03_OpenAPI%20Specification.md) de OAS).

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 | example:     id: "1"     href: "/product/1"     name: "Movistar Total 199"     status: "active"     characteristic:       - '@type': "Mobile"         name: "ELE-29"         simcard: "A3F3D3DD93GFF"         phoneNumber: 987687978       - '@type': "Landline"         number: 5768564       - '@type': "InternetConnection"         downloadSpeed: 10         uploadSpeed: 10         unit: "MB"       - '@type': "TvPackage"         name: "Paquete Premium"         movieChannel: true         musicChannel: true |
| --- | --- |

La diferencia entre el esquema sin ejemplo y con ejemplos es lo siguiente:

![api-polymorphism-comparison](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-polymorphism-comparison.png)

**Adicionalmente recordar emplear las [referencias de objetos](03_OpenAPI%20Specification.md) dentro del polimorfismo**
