---
title: "Recursividad"
module: "Gobierno de API"
source_html: "05.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Recursividad

La recursividad es un término que hace alusión a lo recurrente, es decir, una tarea, proceso o actividad que se ejecuta frecuentemente. Con respecto al diseño de las APIs, la recursividad se ve reflejada a nivel de los esquemas de las operaciones.

![api-recursion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-recursion.png)

## Aplicación[](05_Recursividad.md)

**Es importante recordar que para aplicar polimorfismo se debe conocer las bases del [diseño de APIs](03_OpenAPI%20Specification.md) con OpenAPI Specification**

La aplicación de la recursividad esta enfocada en los esquemas, esto quiere decir que se puede aplicar tanto para las peticiones como respuestas de las operaciones de las APIs. 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | TreeNode:   type: object   properties:     name:       type: string       description: The name of the tree node.     children:       type: array       items:         $ref: '#/components/schemas/TreeNode' |
| --- | --- |

En este escenario OpenAPI Specification no genera de manera automatica los ejemplos, por lo que se debe de añadir manualmente (revisar los [tipos de datos](03_OpenAPI%20Specification.md) de OAS).

```
```

```
```

| 1 2 3 4 5 6 | example:     name: treeNode       children:         - name: childrenNode           children:             - name: treeNodeFromChildrenNode |
| --- | --- |

La diferencia entre el esquema sin ejemplo y con ejemplos es lo siguiente:

![api-recursion-comparison](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-recursion-comparison.png)

**Adicionalmente recordar emplear las [referencias de objetos](03_OpenAPI%20Specification.md) dentro de la recursividad**
