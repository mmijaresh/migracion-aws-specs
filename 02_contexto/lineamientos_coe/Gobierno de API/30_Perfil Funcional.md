---
title: "Perfil Funcional"
module: "Gobierno de API"
source_html: "30.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Perfil Funcional

El documento de Perfil Funcional (PF) cuenta con toda la información necesaria que se solicitan desde el negocio, ya sea añadir y/o modificar funcionalidades sobre lo ya existente hasta la creación de un nuevo servicio. La estructura del documento se mantiene de la siguiente manera:

```
```

```
```

| 1 2 3 4 5 | ├───v1 │   └───spec │       ├───apiSpecification.md │       ├───operationId[0].md │       └───operationId[n].md |
| --- | --- |

Se pueden generar numerosos "operationId" del método o recurso que se requiere generar documentación. En la siguiente imagen se puede visualizar lo indicado:

![process-functional-profile-folder-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-folder-structure.png)

Esta estructura permite actualizar la documentación de manera ordenada y sobre todo logra el objetivo de ser mantenible, ya que se independiza el documento por operación.

## Especificación general del API[](30_Perfil%20Funcional.md)

### Especificación[](30_Perfil%20Funcional.md)

En esta sección se debe de completar datos necesarios para identificar el responsable de la solución, información propia de la API y url de donde se puede ubicar la solución solicitada. A continuación un breve detalle de que se solicita:

| **Campo** | **Descripción** |
| --- | --- |
| Responsable | Indicar a la persona responsable de la elaboración de este Perfil de API |
| URL del diseño de la solución en JIRA | URL del ticket en JIRA en donde se encuentra el documento de requisitos de negocio |
| URL del diseño de la solución en BitBucket | URL del BluePrint en BitBucket |
| Dominio API | Indicar el dominio de negocio al cuál se asociará esta API. Basado en los dominios (nivel 1) del framework TAM de TMForum. |
| API URL | Indicar nombre del API y/o el endpoint que se consumen actualmente en caso ya existiese. |
| Tipo de API | Indicar el enfoque del API de acuerdo al requerimiento de negocio. |
| Propósito de la API | Describir cuál es el propósito de esta API, indicando si con la API se podrán crear, modificar o eliminar entidades. |
| Seguridad del API | Indicar cuál será el mecanismo de seguridad a implementar para la API. |

Con respecto a la "Seguridad del API" se debe de tener presente que bajo lineamientos todas las APIs deben de tener Oauth 2.0. En caso de ir por API Key o Basic Authentication, se debe de adjuntar correo o documentos donde se tenga aprobación por parte de Seguridad. 

### Operaciones[](30_Perfil%20Funcional.md)

Se debe de mapear y enrutar (a nivel de repositorio git) cuales son las operaciones especificas que contará el API así como cuál es el método HTTP (GET, POST, PUT, DELETE, PATCH) que se utilizará. 

La documentación les dará una visión clara de que se requiere y lo podemos visualizar de la siguiente manera:

![process-functional-profile-api-specification](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-api-specification.png)

## Especificación del método del API[](30_Perfil%20Funcional.md)

Las operaciones del API se debe de mantener de trabajar en documentos independientes, los cuales pueden ser encontrados como "operationId.md".

### General[](30_Perfil%20Funcional.md)

Detalle general de lo que se espera realizar con la operación.

| **Campo** | **Descripción** |
| --- | --- |
| Propósito | Describir el objetivo por el cual se necesita esta nueva operación de la API. |
| Recurso | Un recurso está asociado al objeto o entidad que se requiere consultar, modificar, actualizar o eliminar. Enlace de referencia URIs. |
| Sub-recurso | Un sub-recurso tiene relación con respecto a un recurso, se puede interpretar como un parte-todo de un objeto. Enlace de referencia URIs. |

### Petición y Respuesta[](30_Perfil%20Funcional.md)

Se define los parametros de entrada y salida del API.

| **Campo** | **Descripción** |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Tipo de dato | Designar el tipo de dato que se asocia a la propiedad |
| Ejemplos | Valor referencial de la propiedad |
| Descripción | Breve detalle de la propiedad |
| Obligatoriedad | Define si la propiedad debe ser obligatoria u opcional |

![process-functional-profile-request-response](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-request-response.png)

#### Tipo de dato[](30_Perfil%20Funcional.md)

Los tipos de datos permitidos son:

- string
- number
- boolean
- array
- object

#### Obligatoriedad[](30_Perfil%20Funcional.md)

Existen 4 tipos de valores permitidos para definir si el campo a utilizar se requiere o no:

- Obligatorio
- Opcional
- Obligatorio Heredado
- Opcional Heredado

Con respecto a los valores que contienen "Heredado" se conocerá si será requerido o no cuando se defina el OpenAPI Specification (OAS), ya que el equipo que define el mapeo entre sistemas (Sunqu) valida como están conformados los contratos.

## Errores[](30_Perfil%20Funcional.md)

Se definen el catalogo de errores que manejará el API

| **Campo** | **Descripción** |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Código error TdP | Indicar el código de error estandar definido por Global |
| Código Backend | Indicar el código de error del backend |
| Descripción Backend | Breve descripción del error del backend |

![process-functional-profile-error](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-error.png)
