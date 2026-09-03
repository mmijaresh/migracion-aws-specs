# Consolidado de Documentacion - CoE DevOps

Este archivo contiene toda la documentacion consolidada de forma lineal, ordenada segun el archivo `INDEX.md`.

---

# SECCION: Vista General > ¿Qué es Gobierno de API?
**Ruta original:** `Vista General/¿Qué es Gobierno de API.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/what-is-api-governance/

# ¿Qué es Gobierno de API?

El Gobierno de API se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales, los objetivos complementarios son: 

- Consistencia: Asegurar que las APIs sean coherentes en cuanto a diseño, estilo y documentación. 
- [Seguridad](https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/api-security/): Garantizar que las APIs cumplan con las normas de seguridad y privacidad. 
- Calidad: Mantener un alto estándar en el desarrollo y mantenimiento de APIs. 
- Cumplimiento: Asegurarse de que las APIs cumplen con las regulaciones y políticas corporativas. 
- [Gestión de ciclo de vida](https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/api-lifecycle/): Supervisar el ciclo de vida de las APIs, desde su diseño hasta su retiro. 

Así mismo lo que busca la gobernanza de APIs es buscar solución a las siguientes preguntas: 

- ¿Cuántas APIs existen en el entorno productivo? 
- ¿Dónde puedo encontrar la documentación? 
- ¿Cuantas versiones existen? 
- ¿Quién lo consume? 
- ¿Quién es el responsable? 
- ¿Qué hago con las versiones deprecadas? 
- ¿Cuáles son los procesos de creación y actualización? 
- ¿Cuáles son los diseños y estándares para definir un API?

---

# SECCION: Diseño > OpenAPI Specification
**Ruta original:** `Diseño/OpenAPI Specification.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/

# OpenAPI Specification

Define un estandar para la interfaz del servicio, el cual es agnostico al lenguaje de programación. Esto permite tanto humanos como personas descubrir y entender las capacidades de un servicio sin necesidad de acceder al código fuente. 

OpenAPI Specification (OAS) es la evolución de Swagger 2.0, la iniciativa de OpenAPI brinda las siguientes caracteristicas: 

- Especificación reestructurada para aumentar la reutilización 
- Cambios en los flujos de seguridad 
- Soporte ampliado del esquema JSON 
- Se ha añadido soporte para la negociación del tipo de contenido 
- Soporte de Callbacks para operaciones asíncronas 

La diferencia entre ambas versión (2.0 y 3.0) se puede apreciar en la siguiente imagen: 

![api-specification-comparison](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-specification-comparison.png) 

## Esquemas

Se definirán todos los campos que son necesarios para generar artefactos OpenAPI: 

### OpenAPI Object

Objeto base o raíz para la generación del API. 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` [número de versión semantica](https://semver.org/spec/v2.0.0.html) | openapi | string | Si | Esta cadena debe ser el  de la versión de la especificación OpenAPI cuyo valor debe ser 3.0.1. |
[Info Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#info-object) | info |  | Si | Proporciona metadatos sobre la API. |
[Server Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#server-object) | servers | [] | No | Proporciona información del servidor destino. |
[Paths Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#paths-object) | paths |  | Si | Proporciona información de las operaciones y rutas disponibles del API. |
[Components Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#components-object) | components |  | No | Elemento que contiene los esquemas del API. |
[Tag Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#tag-object) | tags | [] | No | Arreglo de etiquetas con valor único utilizadas para asociar grupo de operaciones. |

### Info Object

Los metadatos PUEDEN ser utilizados por los clientes si son necesarios. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | title | string | Si | Contiene el nombre de la aplicación, el cuál será importado al campo "display name" en API Management Azure |
`` | description | string | No | Contiene la descripción de la API, indicando aquello para lo que sería utilizada esta API. Debería además incluirse el vínculo a la documentación de la API en BitBucket, mediante el uso de Markdown. |
[Contact Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#contact-object) | contact |  | No | Contiene la información de contacto del API expuesta. |
`` | version | string | Si | Contiene la versión del documento de la OpenAPI (que es distinta de la versión de la especificación de la OpenAPI o de la versión de la implementación de la API). |

**Estructura de ejemplo** 

```
1
2
3
4
5
6
```

```
info:
  title: API Prueba
  description: 'Esta es una versión de prueba a desplegar en API Management Azure. Artefacto OAS en [BitBucket](http://localhost:8080/GobiernoAPI-TdP/api-ne-otros-apiprueba-oc)'
  version: 1.0.0
  contact:
    ...

```
|  |  |

### Contact Object

Información de contacto de la API expuesta. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | name | string | Si | El nombre identificativo de la persona/organización de contacto. |
`` | email | string | Si | La dirección de correo electrónico de la persona/organización de contacto. |

**Estructura de ejemplo** 

```
1
2
```

```
name: Juan Pérez
email: juan.perez@prueba.com

```
|  |  |

### Server Object

Un objeto que representa a un servidor. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | url | string | Si | Una URL al host de destino |

**Estructura de ejemplo** 

```
1
2
```

```
servers:
  - url: https://localhost:8899/api-ne-otros-apiprueba-oc/v1

```
|  |  |

Consideraciones para la definición del valor en **servers**: 

- La URL del dominio asociado al servidor en el cual se encuentra desplegado el servicio. En el caso del ejemplo anterior, se está asignando la URL de un cluster de microservicios en el servicio Azure AKS o en su defecto una url de localhost 
- El endpoint path asociado al servicio backend que está siendo expuesto. En el caso del ejemplo anterior, el endpoint path sigue el lineamiento de taxonomía de APIs, definido aquí, pero sin incluir el sufijo de la versión. La versión deberá colocarse agregando /v al final de la URL. 
- Se debe de utilizar un endpoint funcional, de preferencia asociado al entorno de certificación para la integración de OAS con Backstage. 

### Components Object

Contiene un conjunto de objetos reutilizables para diferentes aspectos del API 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
``[Schema Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#schema-object) | schemas | Map[string, ] | No | Sección donde se definirán los esquemas comunes del API. |
``[Response Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#response-object) | responses | Map[string, ] | No | Sección donde se definirán las respuestas comunes del API. |
``[Parameter Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-object) | parameters | Map[string, ] | No | Sección donde se definirán los parámetros comunes del API. |
``[Header Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#header-object) | headers | Map[string, ] | No | Sección donde se definirán las cabeceras comunes del API. |
``[Security Scheme Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#security-scheme-object) | securitySchemes | Map[string, ] | No | Sección donde se definirán las recursos de seguridad comunes del API. |

**Estructura de ejemplo** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
```

```
schemas:
  ErrorType:
    type: object
    properties:
      exceptionId:
        type: string
      exceptionText:
        type: string
      moreInfo:
        type: string
      userMessage:
        type: string
    required:
      - exceptionId
      - exceptionText
      - moreInfo
      - userMessage
responses:
  BadRequest:
    description: "Bad Request"
    content:
      application/json:
        schema:
          allOf:
            - $ref: "#/components/schemas/ErrorType"
          example:
            exceptionId: "SVC0001"
            exceptionText: "Generic Client Error: client error"
            moreInfo: "API Generic wildcard fault response"
            userMessage: "Generic Client Error"
    headers:
      UNICA-ServiceId:
        $ref: "#/components/headers/UNICA-ServiceId"
parameters:
  unicaServiceId:
    name: UNICA-ServiceId
    in: header
    description: 'If this API is used via a platform acting as a common entry point to different OBs, this identifier is used to route the request to the corresponding OB environment'
    required: true
    schema:
      type: string
headers:
  UNICA-ServiceId:
  description: 'If this API is used via a platform acting as a common entry point to different OBs, this identifier is used to route the request to the corresponding OB environment'
    schema:
      type: string

```
|  |  |

### Paths Object

Contiene as rutas y endpoints de las operaciones definidas en el API 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
[Path Item Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#path-item-object) `` | /{path} |  | Si | Una ruta relativa a un punto final individual. El nombre del campo DEBE comenzar con una barra y se puede utilizar {} para definir recursos específicos a los que se desea invocar. |

**Estructura de ejemplo** 

```
1
2
3
4
```

```
/users:
  ...
/users/{usersId}:
  ...

```
|  |  |

### Path Item Object

Describe las operaciones disponibles en una ruta. 

**Campos** 

| Campo | Tipo | Descripción |
| --- | --- | --- |
[Operation Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#operation-object) | get |  | Una definición de la operación GET en esta ruta. |
[Operation Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#operation-object) | put |  | Una definición de la operación PUT en esta ruta. |
[Operation Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#operation-object) | post |  | Una definición de la operación POST en esta ruta. |
[Operation Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#operation-object) | delete |  | Una definición de la operación DELETE en esta ruta. |
[Operation Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#operation-object) | patch |  | Una definición de la operación PATCH en esta ruta. |

### Operation Object

Describe la operación de un API. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | tags | [string] | No | Una lista de etiquetas que se utiliza para la agrupación lógica de operaciones por recurso. |
`` | summary | string | Si | Se utiliza para definir una descripción corta de lo que hace esta operación. |
`` | description | string | No | Se utiliza para definir una descripción más detallada del comportamiento de esta operación. |
`` | operationId | string | Si | Permite identificar la operación del API por lo que su valor debe ser único. |
[Parameter Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-object)[Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) | parameters | [ \| ] | No | Lista de parámetros que puede ser aplicables a la operación. Se aplica para los métodos GET, POST, PUT, PATCH y DELETE y si se empleando para realizar filtrados. |
[Request Body Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#request-body-object)[Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) | requestBody | \| | No | El cuerpo del mensaje solo será aplicable cuando se utilicen los métodos POST, PUT y PATCH. |
[Responses Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#responses-object) | responses |  | Si | Lista de posibles respuestas que retornará la operación. |

**Estructura de ejemplo** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
```

```
/users:
  get:
    summary: Obtiene una lista de usuarios
    operationId: retrieveUsers
    responses:
      '200':
        description: Successful operation
        content:
          application/json:
            schema:
              type: array
              items:
                $ref: '#/components/schemas/Users'
/users/{usersId}:
  get:
    summary: Obtiene a un usuario
    operationId: retrieveUser
    parameters:
      - name: id
        in: path
        description: Identificador del usuario
        required: true
        schema:
          type: integer
          format: int64
    responses:
      '200':
        description: Successful operation
        content:
          application/json:
            schema:
              type: array
              items:
                $ref: '#/components/schemas/User'
  post:
    summary: Registro a un usuario
    operationId: createUser
    requestBody:
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/CreateUser'
      required: true
    responses:
      '200':
        description: Successful operation
        content:
          application/json:
            schema:
              type: array
              items:
                $ref: '#/components/schemas/User'

```
|  |  |

### Parameter Object

Describe los parámetros de la operación. Describe un único parámetro de operación. Un parámetro único se define mediante la combinación de un `name` e `in`(#parameter-in). 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` ****

- ``[in](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-in)````[path](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#pathsPath)
- ``[in](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-in)``````````
- ````[in](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-in)
| name | string | Si | Los nombres de parámetros son case sensitive. Si el campo  tiene el valor "path", el campo name debe de asociarse a lo definido en el  Si el campo  tiene el valor "header" y el campo name tiene valores como: "Accept", "Content-Type" or "Authorization", la definición de parámetros será ignorada.Para los demás casos el campo namecorresponde al nombre del parámetro utilizado por el campo  property. |
`` | in | string | Si | Los posibles valores a asignar son: "query", "header" o "path". |
`` | description | string | Si | Breve descripción del parámetro |
`` ``[in](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-in)`````` | required | boolean | Si | Determina si el parametro es obligatorio. Si existen parámetros que tengan en el campo  el valor "path" entonces debe definirse como obligatorio y el valor ser true, de lo contrario se le asignará el valor por defecto que es false. |
[Schema Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#schema-object)[Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) | schema | \| | Si | El esquema que define el tipo utilizado para los parámetros. |

Adicionalmente se detalle brevemente sobre el uso de las ubicaciones asociadas al campo `in`: 

- path - Se utiliza junto con Path, donde el valor del parámetro es realmente parte de la URL de la operación. Esto no incluye el host o la ruta base de la API. Por ejemplo, en `/users/{userId}`, el parámetro de ruta es `userId`. 
- query - Parámetros que se añaden a la URL 
- header - Cabeceras personalizadas que se esperan como parte de la solicitud 

**Estructura de ejemplo** 

**Header** 

```
1
2
3
4
5
6
```

```
name: UNICA-ServiceId
in: header
description: Identificador del servicio
required: true
schema:
  type: string

```
|  |  |

**Path** 

```
1
2
3
4
5
6
```

```
name: userId
in: path
description: Identificador del usuario.
required: true
schema:
  type: string

```
|  |  |

**Query** 

```
1
2
3
4
5
6
```

```
name: status
in: query
description: Estado del usuario
required: false
schema:
  type: boolean

```
|  |  |

### Request Body Object

Describe el cuerpo de la solicitud. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | description | string | No | Breve descripción del cuerpo de la solicitud. |
``[Media Type Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#media-type-object) | content | Map[string, ] | Si | Contenido del cuerpo de la solicitud basado en tipo de medio (application/json, application/xml, etc) |
`` `` | required | boolean | No | Determina si el cuerpo de la solicitud es requerido. Por defecto el valor es false. |

**Estructura de ejemplo** 

**Request Body** 

```
1
2
3
4
5
6
```

```
description: Usuario para agregar al sistema
content:
  application/json:
    schema:
      $ref: '#/components/schemas/User'
required: true

```
|  |  |

### Media Type Object

Cada objeto de tipo de medio proporciona un esquema para el tipo de medio identificado por su clave. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
[Schema Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#schema-object)[Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) | schema | \| | Si | El esquema que define el tipo utilizado para el cuerpo de la solicitud. |

**Estructura de ejemplo** 

**Media Type** 

```
1
2
3
```

```
application/json:
  schema:
    $ref: '#/components/schemas/User'

```
|  |  |

### Responses Object

Cada operación debe de tener definido al menos un código de respuesta y debería ser la respuesta para una llamada de operación exitosa 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
[HTTP Status Code](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#http-status-codes) [Response Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#response-object)[Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) |  | \| | Si | Se puede utilizar cualquier HTTP Status Code](#http-status-codes) como nombre de propiedad, pero sólo una propiedad por código para describir la respuesta esperada para ese código de estado HTTP. |

**Estructura de ejemplo** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
```

```
'200':
  content:
    application/json:
      schema:
        $ref: '#/components/schemas/User'
'400':
  content:
    application/json:
      schema:
        $ref: '#/components/schemas/Error'

```
|  |  |

### Response Object

Describe una única respuesta de una operación del API 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | description | string | Si | Breve descripción de la respuesta. |
``[Header Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#header-object)[Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) | headers | Map[string,   \| ] | Si | Asigna un nombre de cabecera a su definición |
``[Media Type Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#media-type-object) | content | Map[string, ] | Si | Contenido de la respuesta del API basado en tipo de medio  (application/json, application/xml, etc). |

**Estructura de ejemplo** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
description: Successful operation
content:
  application/json:
    schema:
      type: array
      items:
        $ref: '#/components/schemas/User'
headers:
  UNICA-ServiceId:
    description: 'If this API is used via a platform acting as a common entry point to different OBs, this identifier is used to route the request to the corresponding OB environment'
    schema:
      type: string

```
|  |  |

### Header Object

Se utiliza la misma estructura que [Parameter Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#parameter-object) pero con los siguientes cambios: 

- El campo `name` no debe ser especificado, ya que se está definiendo en `headers`. 
- El campo `in` no debe de ser especificado, debido a que ya está implícito en `header`. 

**Estructura de ejemplo** 

```
1
2
3
```

```
description: Identificador del servicio
schema:
  type: string

```
|  |  |

### Tag Object

Se definen las etiquetas (tags) para agrupar las operaciones que serán visualizadas en la interfaz final. Se utiliza a nivel de [Operation Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#operation-object). 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | name | string | Si | Nombre de la etiqueta. |
`` | description | string | No | Breve descripción para la etiqueta. |

**Estructura de ejemplo** 

```
1
2
```

```
name: users
description: Operaciones relacionadas a los usuarios

```
|  |  |

### Reference Object

Permite referenciar otros componentes dentro del API. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | $ref | string | Si | Referencia a utilizar. |

**NOTA:** Es importante utilizar las referencias para asociar a los esquemas, esto permite tener un documento más limpio a comparación de generar propiedades dentro del mismo esquema. 

**Estructura de ejemplo** 

```
1
```

```
$ref: '#/components/schemas/User'

```
|  |  |

### Schema Object

Define los tipos de datos de la entrada y salida del API, se puede utilizar [Data Type](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#data-types) de referencia. Las siguientes propiedades también forman parte de OAS. 

- allOf 
- oneOf 
- anyOf 
- items 
- properties 

Los esquemas también puede referenciarse utilizando [Reference Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object). Esto permite que no se generen definiciones dentro del esquema sino externamente. 

### Discriminator Object

Cuando los datos de una petición o respuesta requieren de manejar diveras estructuras de datos bajo el mismo objeto, se puede utilizar la propiedad `discriminator`. Esto permite al consumidor identificar los esquemas alternativos basados en el valor asociado a la propiedad indicada previamente. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` | propertyName | string | Si | Nombre de la propiedad en la carga útil que contendrá el valor del discriminador. |

La propiedad `discriminator` sólo es aplicable cuando se utiliza una de las palabras clave como: 

- `oneOf` 
- `anyOf` 
- `allOf`. 

**Estructura de ejemplo** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
```

```
ConfigurationDiscType:
  type: object
  properties:
    '@type':
      type: string
    oneOf:
      - $ref: "#/components/schemas/MobileType"
      - $ref: "#/components/schemas/LandlineType"
    discriminator:
      propertyName: '@type'
    required:
      - '@type'

```
|  |  |

### Security Scheme Object

Permite definir que esquema de seguridad puede ser utilizado por las operaciones. 

**Campos** 

| Campo | Tipo | Aplica a | Requerido | Descripción |
| --- | --- | --- | --- | --- |
`` ```````` | type | string | Any | Si | El tipo de esquema de seguridad. Los valores válidos son: apiKey, http, oauth2, openIdConnect. |
`` | description | string | Any | No | Breve descripción para el esquema de seguridad |
`` `` | name | string | apiKey | Si | Nombre del parámetro que se va a utilizar. |
`` `` `````` | in | string | apiKey | Si | Localización del API key. Los valores validos son: query, header o cookie. |
`` `` ```` | scheme | string | http | Si | Nombre del esquema de autorización HTTP que se utilizará. Los valores validos son: basic y bearer |
`` ```` | bearerFormat | string | http ("bearer") | Si | Sirve como pista para que el cliente identifique cómo está formateado el token a enviar. Habitualmente los tokens suelen ser generados por un servidor de autorización, por lo que esta información es principalmente para fines de documentación. |
[OAuth Flows Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#oauth-flows-object) `` | flows |  | oauth2 | Si | Contiene información de configuración para los tipos de flujo soportados. |
`` `` | openIdConnectUrl | string | openIdConnect | Si | URL de OpenId Connect para descubrir los valores de configuración de OAuth2. |

**Estructura de ejemplo** 

**Basic Authentication** 

```
1
2
```

```
type: http
scheme: basic

```
|  |  |

**API Key** 

```
1
2
3
```

```
type: apiKey
name: api_key
in: header

```
|  |  |

**JWT Bearer** 

```
1
2
3
```

```
type: http
scheme: bearer
bearerFormat: JWT

```
|  |  |

**Client Credentials OAuth2** 

```
1
2
3
4
5
6
7
8
```

```
type: oauth2
flows:
  implicit:
    tokenUrl: https://example.com/api/oauth/token
    refreshUrl: https://example.com/api/oauth/token
    scopes:
      write:users: modify users
      read:users: read users

```
|  |  |

### OAuth Flows Object

Configuración de los flujos OAuth soportados. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
[OAuth Flow Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#oauth-flow-object) | implicit |  | No | Configuración de flujo implicito OAuth. |
[OAuth Flow Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#oauth-flow-object) | password |  | No | Configuración de flujo contraseña OAuth. |
[OAuth Flow Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#oauth-flow-object) | clientCredentials |  | No | Configuración de flujo credenciales OAuth. |
[OAuth Flow Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#oauth-flow-object) | authorizationCode |  | No | Configuración de flujo código OAuth. |

### OAuth Flow Object

Detalles de los flujos OAuth soportados. 

**Campos** 

| Campo | Tipo | Aplica a | Requerido | Descripción |
| --- | --- | --- | --- | --- |
`` `````` | authorizationUrl | string | oauth2 ("implicit", "authorizationCode") | Si | URL de autorización utilizado para este flujo. |
`` ```````` | tokenUrl | string | oauth2 ("password", "clientCredentials", "authorizationCode") | Si | URL del token que se utilizará para este flujo. |
`` `` | refreshUrl | string | oauth2 | No | URL que se utilizará para obtener los tokens de actualización. |
```` `` | scopes | Map[string, string] | oauth2 | Si | Disponible para el esquema de seguridad OAuth2. |

**Estructura de ejemplo** 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
```

```
type: oauth2
flows:
  implicit:
    authorizationUrl: https://example.com/api/oauth/dialog
    scopes:
      write:users: modify users
      read:users: read users
  authorizationCode:
    authorizationUrl: https://example.com/api/oauth/dialog
    tokenUrl: https://example.com/api/oauth/token
    scopes:
      write:users: modify users
      read:users: read users

```
|  |  |

### Security Requirement Object

Esquemas de seguridad necesarios para autorizar las solicitudes. 

**Campos** 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
`` ``[Components Object](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#components-object)```` | {name} | [string] | Si | Cada nombre DEBE corresponder a un esquema de seguridad declarado en securitySchemes bajo el . Si el esquema de seguridad es del tipo "oauth2" o "openIdConnect", el valor es una lista de nombres de ámbito necesarios para la ejecución. Para otros tipos de esquema de seguridad, el array debe estar vacío. |

**Estructura de ejemplo** 

**Non-OAuth2 Security Requirement** 

```
1
```

```
api_key: []

```
|  |  |

**OAuth2 Security Requirement** 

```
1
2
3
```

```
users_auth:
- write:users
- read:users

```
|  |  |

## Especificación

### Data Type

Los tipos de datos definidos para OAS son: 

| Nombre común | Tipo | Formato | Descripción |
| --- | --- | --- | --- |
``[integer](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#numbers-additional-properties) `` | integer |  | int32 | Con signo de 32 bits. |
``[integer](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#numbers-additional-properties) `` | long |  | int64 | Con signo de 64 bits. |
``[number](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#numbers-additional-properties) `` | float |  | float | - |
``[number](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#numbers-additional-properties) `` | double |  | double | - |
``[string](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#string-additional-properties) | string |  | - | - |
`` `` | byte | string | byte | Caracteres codificados en base64. |
`` `` | binary | string | binary | Cualquier secuencia de octetos. |
`` `` `` | date | string | date | Formato a emplear YYYY-MM-DD. |
`` `` `` | dateTime | string | date-time | Formato a emplear YYYY-MM-DDThh:mm:ssZ. |
`` `` | password | string | password | Permite ocultar los parámetros de entrada. |
`` | boolean | boolean | - | - |
`` | array | array | - | Permite definir una lista de tipos de datos. |
`` | object | object | - | Permite definir la estructura de un objecto. |

La definición de los tipos de datos se hace a través de la propiedad `type` y para asignar formato es con la propiedad `format`, por ejemplo: 

```
1
2
```

```
type: string
format: date-time

```
|  |  |

Existen propiedades que solo pueden ser utilizadas en tipos de datos específicos: 

#### Strings

Se puede utilizar expresiones regulares para que los valores coincidan con la sintaxis de la expresión definida. Se debe tener presente que el uso de expresiones regulares es `case-sensitive`, la manera de utilizarlo es mediante la propiedad `pattern`. Por ejemplo: 

```
1
2
```

```
 type: string
 pattern: '^\d{4}-\d{2}-\d{2}-\d{4}$'

```
|  |  |

La expresión regular espera valores como '1234-12-34-5678'. Es necesario entender que los caracteres `^` y `$` hacen referencia al inicio y final de la cadena respectivamente por lo que se realizará una coincidencia exacta, en caso de no utilizar los caracteres la coincidencia se hará parcialmente. 

Así mismo la propiedad `enum` permite definir los posibles valores que forman parte de la solicitud o modelo de datos. Por ejemplo: 

```
1
2
```

```
 type: string
 enum: [active, suspend, inactive] 

```
|  |  |

Al estar trabajando con YAML se puede definir de la siguiente manera: 

```
1
2
3
4
5
```

```
 type: string
 enum: 
   - active
   - suspend
   - inactive 

```
|  |  |

En caso de que se necesite reutilizar los valores en otros parámetros de operación o modelos de datos, se puede definir en la sección `components.schema` y hacer referencia utilizando `$ref`. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
```

```
/users:
  get:
    summary: Obtiene una lista de usuarios
    operationId: retrieveUsers
    parameters:
      - name: status
        in: query
        description: Estado de los usuarios
        required: false
        schema:
          $ref: '#/components/schemas/Status'
    responses:
      '200':
        description: Successful operation
        ...
 components:
  schemas:
    Status:
      type: string
      enum:
        - active
        - suspend
        - inactive

```
|  |  |

También se puede limitar el tamaño de los caracteres utilizando las propiedades `minLength` y `maxLength`. Por ejemplo: 

```
1
2
3
```

```
type: string
minLength: 3
maxLength: 20

```
|  |  |

#### Numbers

Las propiedades `minimum` y `maximun` pueden ser aplicadas para `number` e `integer`, estas propiedades permiten limitar el rango de valores a tomar. Por ejemplo: 

```
1
2
3
```

```
type: integer
minimum: 1
maximum: 20

```
|  |  |

### HTTP Status Codes

Para el manejo de los estatus HTTP que responden las API's, estos deberán respetar el estándar establecido por lo establecido por el IANA. 

| Código | Definición | Descripción |
| --- | --- | --- |
[2xx*](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#2xx-sucess) |  | Success | Esta clase de código de estado indica que la solicitud del cliente fue recibida, entendida y aceptada satisfactoriamente. |
[4xx*](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#4xx-client-error) |  | Client Error | El código de estado de la clase 4xx está destinado a los casos en los que el cliente parece haber cometido un error. Estos códigos de estado son aplicables a cualquier método de solicitud. |
[5xx*](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#5xx-server-error) |  | Server Error | Los códigos de estado de respuesta que comienzan con el dígito "5" indican casos en los que el servidor sabe que se ha equivocado o que no puede realizar la solicitud. |

**xx se refiere a los números comprendidos del 1 al 99.** 

#### 2xx Success

| Código | Definición | Descripción |
| --- | --- | --- |
| 200 | OK | Respuesta estándar para solicitudes HTTP exitosas. La respuesta real dependerá del método de solicitud utilizado. |
| 201 | Created | La solicitud se ha cumplido y dio como resultado la creación de un nuevo recurso. |
| 204 | No Content | El servidor procesó correctamente la solicitud, pero no devuelve ningún contenido. |

#### 4xx Client Errors

| Código | Definición | Descripción |
| --- | --- | --- |
| 400 | Bad Request | La solicitud no pudo ser entendida por el servidor debido a una sintaxis mal formada. El cliente no debe repetir la solicitud sin modificaciones. |
| 401 | Unauthorized | Código de respuesta para un token de autenticación inválido o perdido. |
| 403 | Forbidden | La solicitud fue una solicitud legal, pero el servidor se niega a responder. Código de error para el usuario no autorizado para realizar la operación o el recurso no está disponible por algún motivo. |
| 404 | Not Found | El servidor no ha encontrado nada que coincida con el URI de solicitud. No se indica si la condición es temporal o permanente. Se usa cuando no se encuentra el recurso solicitado, si no existe o si hubo un 401 o un 403 que, por razones de seguridad, el servicio desea enmascarar. |

#### 5xx Server Error

| Código | Definición | Descripción |
| --- | --- | --- |
| 500 | Internal Server Error | El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. |
| 503 | Service Unavailable | El servidor actualmente no puede manejar la solicitud debido a una sobrecarga temporal o mantenimiento del servidor. La implicación es que esta es una condición temporal que se aliviará después de un poco de retraso. |

### Media Types

Las definiciones de los tipos de medios se divide en varios recursos. Algunos tipos de medios son: 

```
1
2
3
4
5
6
7
8
```

```
  application/json
  application/xml
  application/x-www-form-urlencoded
  multipart/form-data
  text/plain; charset=utf-8
  text/html
  application/pdf
  image/png

```
|  |  |

Existen escenarios en donde se requiere utilizar tipos de medios especificos asociados a un "vendor" en especifico, los cuales requieren la siguiente caracteristica `.vnd`. 

```
1
2
3
4
5
6
```

```
  application/vnd.mycompany.myapp.v2+json
  application/vnd.ms-excel
  application/vnd.openstreetmap.data+xml
  application/vnd.github-issue.text+json
  application/vnd.github.v3.diff
  image/vnd.djvu

```
|  |  |

---

# SECCION: Diseño > Polimorfismo
**Ruta original:** `Diseño/Polimorfismo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/polymorphism/

# Polimorfismo

El polimorfismo refiere a la adaptación de un objeto en multiples formas, dependiendo normalmente de la herencia explícita de objetos. El uso de polimorfismo permite tener mayor flexibilidad e independencia entre la aplicación de objetos y las caracteristicas propias de los objetos derivados. 

![api-polymorphism](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-polymorphism.png) 

## Aplicación

**Es importante recordar que para aplicar polimorfismo se debe conocer las bases del [diseño de APIs](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/) con OpenAPI Specification** 

La aplicación de polimorfismo esta enfocada en los esquemas y el uso de una propiedad especifica llamada `discriminator` que permite al API discenir el tipo de esquema debe de utilizar, es aplicable tanto para las peticiones como respuestas de las operaciones de las APIs. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
CharacteristicType:
  type: object
  properties:
    '@type':
      type: string
      enum:
        - Mobile
        - Landline
        - InternetConnection
        - TvPackage
    name:
      type: string
    description:
      type: string
  discriminator: 
    propertyName: '@type'
  required:
    - '@type'

```
|  |  |

NOTA: Se debe de utilizar `@type` para asociar la propiedad que hará referencia al polimorfismo. 

Los objetos asociados al esquema con propiedad `discriminator` deben de hacer referencia hacia el mediante `allOf`. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
```

```
Mobile:
  allOf:
    - $ref: "#/components/schemas/CharacteristicType"
    - type: object
      properties:
        simcard:
          type: string
        phoneNumber:
          type: integer
          format: int64
      required:
        - simcard
        - phoneNumber
Landline:
  allOf:
    - $ref: "#/components/schemas/CharacteristicType"
    - type: object
      properties:
        number:
          type: integer
          format: int64
      required:
        - number
InternetConnection:
  allOf:
    - $ref: "#/components/schemas/CharacteristicType"
    - type: object
      properties:
        downloadSpeed:
          type: integer
        uploadSpeed:
          type: integer
        unit:
          type: "string"
          enum:
            - "bytes"
            - "KB"
            - "MB"
            - "GB"
          default: "MB"
      required:
        - downloadSpeed
        - uploadSpeed
        - unit
TvPackage:
  allOf:
    - $ref: "#/components/schemas/CharacteristicType"
    - type: object
      properties:
        movieChannel:
          type: boolean
        musicChannel:
          type: boolean

```
|  |  |

En este escenario OpenAPI Specification no genera de manera automatica los ejemplos, por lo que se debe de añadir manualmente (revisar los [tipos de datos](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#data-type) de OAS). 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
```

```
  example:
    id: "1"
    href: "/product/1"
    name: "Movistar Total 199"
    status: "active"
    characteristic:
      - '@type': "Mobile"
        name: "ELE-29"
        simcard: "A3F3D3DD93GFF"
        phoneNumber: 987687978
      - '@type': "Landline"
        number: 5768564
      - '@type': "InternetConnection"
        downloadSpeed: 10
        uploadSpeed: 10
        unit: "MB"
      - '@type': "TvPackage"
        name: "Paquete Premium"
        movieChannel: true
        musicChannel: true

```
|  |  |

La diferencia entre el esquema sin ejemplo y con ejemplos es lo siguiente: 

![api-polymorphism-comparison](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-polymorphism-comparison.png) 

**Adicionalmente recordar emplear las [referencias de objetos](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) dentro del polimorfismo**

---

# SECCION: Diseño > Recursividad
**Ruta original:** `Diseño/Recursividad.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/recursion/

# Recursividad

La recursividad es un término que hace alusión a lo recurrente, es decir, una tarea, proceso o actividad que se ejecuta frecuentemente. Con respecto al diseño de las APIs, la recursividad se ve reflejada a nivel de los esquemas de las operaciones. 

![api-recursion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-recursion.png) 

## Aplicación

**Es importante recordar que para aplicar polimorfismo se debe conocer las bases del [diseño de APIs](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/) con OpenAPI Specification** 

La aplicación de la recursividad esta enfocada en los esquemas, esto quiere decir que se puede aplicar tanto para las peticiones como respuestas de las operaciones de las APIs. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
```

```
TreeNode:
  type: object
  properties:
    name:
      type: string
      description: The name of the tree node.
    children:
      type: array
      items:
        $ref: '#/components/schemas/TreeNode'

```
|  |  |

En este escenario OpenAPI Specification no genera de manera automatica los ejemplos, por lo que se debe de añadir manualmente (revisar los [tipos de datos](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#data-type) de OAS). 

```
1
2
3
4
5
6
```

```
  example:
    name: treeNode
      children:
        - name: childrenNode
          children:
            - name: treeNodeFromChildrenNode

```
|  |  |

La diferencia entre el esquema sin ejemplo y con ejemplos es lo siguiente: 

![api-recursion-comparison](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/design/api-recursion-comparison.png) 

**Adicionalmente recordar emplear las [referencias de objetos](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/#reference-object) dentro de la recursividad**

---

# SECCION: Documentación > Estructura de proyectos
**Ruta original:** `Documentación/Estructura de proyectos.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/documentation/project-structure/

# Estructura de proyectos

Para manejar un estándar de la documentación de las APIS, se ha planteado una estructura con la que se puede identificar y versionar de manera eficiente los diversos cambios que presentan un API a lo largo de su ciclo de vida:  

![documentation-project-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/project-structure.png) 

### Estructura de carpetas

### `/version`

Carpeta donde se aloja el código fuente de las versiones de las APIs 

#### `/flows`

Artefactos asociados a diagramas de secuencia que están asociados a los flujos funcionales de las operaciones, denominado como [Secuencia Técnica](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-sequence/). 

#### `/mapping`

Artefactos asociados al mapeo de los servicios (integración entre diversos sistemas) conocidos también como [Especificación Técnica](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-specification/). 

#### `/oas`

Artefactos donde se plasma las funcionalidades del servicio que son es entendible tanto por maquinas como humanos [OpenAPI Specification](https://backstage.genesiswebapps.net/docs/default/component/api-governance/design/openapi-specification/). 

#### `/spec`

Artefactos donde se definen los requisitos del servicio a nivel funcional, tomando el nombre de [Perfil Funcional](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/functional-profile/). 

En el siguiente enlace se puede encontrar el arquetipo referencial donde se cargan todos los cambios por parte de la documentación del Gobierno de API: [Documentación Referencial](https://bitbucket.org/telefonica-peru/api-ne-customer-customermanagement-oc-workshop) 

## Terminología

Los proyectos están basados en la metodología **API First Design**, en donde se requiere crear la documentación de todo servicio antes de implementarlo. Se emplean los siguientes terminos para el entendimiento de la documentación: 

- OpenAPI Specification: Define un estandar para la interfaz del servicio, el cual es agnostico al lenguaje de programación. Esto permite tanto humanos como personas descubrir y entender las capacidades de un servicio sin necesidad  de acceder al código fuente 
- PlantUML: Herramienta que permite generar diagramas en base a código, facilita la documentación de los proyectos. 
- Markdown: Herramienta que facilita la generación de página HTML empleando texto plano fácil de leer y escribir 
- YAML: Archivo que mantiene un formato para estructurar datos.

---

# SECCION: Documentación > PlantUML
**Ruta original:** `Documentación/PlantUML.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/documentation/plantuml/

# PlantUML

Es una herramienta de código abierto que permite a los usuarios crear diagramas a partir de un lenguaje de texto sin formato, algunos de los diagramas que soporta son: 

- Secuencia 
- Clase 
- Objeto 
- Componentes 
- Estados 
- Casos de uso 
- Actividad 

Adicionalmente admite varios otros formatos relacionados con el desarrollo de software, así como la visualización de archivos JSON, YAML, etc. 

## Diagrama de secuencia

Se utiliza para dibujar un mensaje entre dos o más participantes. 

### Participantes

Un participante es quien emite un mensaje, para declararlo se debe de utilizar la palabra clave  `participant`, su uso mejora el control sobre los flujos del diagrama. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
```

```
@startuml
participant participant as Foo
actor actor as Foo1
boundary boundary as Foo2
control control as Foo3
entity entity as Foo4
database database as Foo5
collections collections as Foo6
queue queue as Foo7

Foo -> Foo1 : To actor
Foo -> Foo2 : To boundary
Foo -> Foo3 : To control
Foo -> Foo4 : To entity
Foo -> Foo5 : To database
Foo -> Foo6 : To collections
Foo -> Foo7: To queue
@enduml

```
|  |  |

![documentation-plantuml-participants](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-participants.png) 

A los participantes se le pueden asociar alias mediante la palabra clave `as` adicionalmente el orden de declaración será el orden de visualización. 

### Dirección de mensajes

Para representar el envío y recepción de mensajes sincronos como asícronos se maneja de la siguiente manera: 

- Se emplea `>` ara indicar mensajes síncronos, en el diagrama se representa como lineas sólidas. 
- Se emplea `>>` para indicar mensajes asíncronos, en el diagrama se representa como lineas punteadas. 

Adicionalmente para identificar si la acción a realizar es una petición o respuesta se debe de emplear lo siguiente: 

- Se debe de utilizar `-` para indicar que se realizará alguna acción (petición) sobre el siguiente participante (dirección de izquierda a derecha). 
- Se debe de utilizar `--` para indicar que respuesta retornara el participante (dirección de derecha a izquierda). 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
```

```
@startuml
participant Consumer as consumer
participant "Cloud Provider" as cloudProvider

consumer -> cloudProvider: AuthenticationCall
cloudProvider --> consumer: AuthenticationResponse

consumer ->> cloudProvider: MessageCall
cloudProvider -->> consumer: MessageCallAckResponse
@enduml

```
|  |  |

![documentation-plantuml-message-direction](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-message-direction.png) 

### Agrupación de mensajes

Los mensajes puede agruparse utilizando las siguientes palabras claves: 

- alt: Muestra 1 o más alternativas que pueden suceder. 
- else: Muestra el evento que puede suceder si ningúna altenativa anterior se cumple. 
- opt: Muestra escenarios opcionales. 
- loop: Muestra el bucle de acciones o eventos a realizar. 
- par: Muestra actividades que se realizan en paralelo. 
- group: Muestra un conjunto de actividades. 

Para finalizar la agrupación se utiliza `end` 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
```

```
@startuml
participant Consumer as consumer
participant "OAuth Server" as oauthServer

consumer -> oauthServer: Authentication Request
alt successful case
    oauthServer -> consumer: Authentication Accepted
else some kind of failure
    oauthServer -> consumer: Authentication Failure
    opt Validate failter
        consumer -> log: Request log
        log --> consumer: Response log
    end
    group Attack flow
        consumer -> Log : Log attack start
        loop 1000 times
            consumer -> oauthServer: DNS Attack
        end
        consumer -> Log : Log attack end
    end
    else Another type of failure
    oauthServer -> consumer: Please repeat
end
@enduml

```
|  |  |

![documentation-plantuml-message-grouping](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-message-grouping.png) 

### Activación y desactivación de línea de vida

Permite activar y desactivar una línea que hace referencia a las actividades de los participantes. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
15
16
17
```

```
@startuml
participant User as user
participant "System A" as systemA
participant "System B" as systemB

user -> systemA: DoWork
activate systemA

systemA -> systemB: << createRequest >>
activate systemB

systemB --> systemA: RequestCreated
deactivate systemB

systemA -> user: Done
deactivate systemA
@enduml

```
|  |  |

![documentation-plantuml-life-line-activation-deactivation](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-life-line-activation-deactivation.png) 

### Notas

Para añadir detalles adicionales en el flujo se debe de utilizar las siguientes palabras claves: 

- `note left` 
- `note right` 

Se deben de aplicar después de un mensaje. 

```
 1
 2
 3
 4
 5
 6
 7
 8
 9
10
11
12
13
14
```

```
@startuml
participant User as user
participant "System A" as systemA

user -> systemA : hello
note left: this is a first note
systemA -> user : ok
note right: this is another note
note left
a note
can also be defined
on several lines
end note
@enduml

```
|  |  |

![documentation-plantuml-notes](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/documentation/plantuml-notes.png) [Previous
              
              
                Markdown](https://backstage.genesiswebapps.net/docs/default/component/api-governance/documentation/markdown/) [Next
              
              
                Business Partner](https://backstage.genesiswebapps.net/docs/default/component/api-governance/domain/business-partner/)

---

# SECCION: Dominio > Common
**Ruta original:** `Dominio/Common.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/domain/common/

# Common

Representa los roles de negocio, información y actividades que soportan otros dominios del Framework TAM. 

## Sub-dominios

El dominio "Common" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación: 

![common-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/common.png) 

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs. 

### Catalog Management

Aplicación multidominio y multicapa que funciona como un repositorio maestro de entidades de productos, servicios y/o recursos en uno o más dominios del entorno de un proveedor de servicios. La gestión de catálogos incluye lo siguiente: 

- La capacidad de crear y diseñar nuevas entidades. 
- Asignar definiciones de entidades, gestionar reglas complejas. 
- Soportar la componentización de entidades. 
- Gestionar sus relaciones y dependencias. 
- Control de versiones. 
- Gestión de cambios. 
- Visualización mejorada. 
- Funciones de edición y seguimiento. 

### Fallout Management

Gestionan los pasos manuales dentro de un flujo de pedidos, estos pasos pueden deberse a un error, una excepción o simplemente a un paso manual planificado. Las fallas pueden provenir de aplicaciones de gestión de pedidos dentro de las capas de clientes, servicios o recursos. 

### Orchestration Management

Pertime la instanciación, descomposición, coordinación y gestión automatizadas en el ámbito del despliegue, la activación y la actualización de elementos de infraestructura. Satisface las necesidades de orquestación cuando se aplica en uno o más dominios empresariales del entorno de un proveedor de servicios.

---

# SECCION: Dominio > Custom
**Ruta original:** `Dominio/Custom.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/domain/custom/

# Custom

Esta orientado a asociar todos aquellos servicios que no serán reutilizado por diversas aplicaciones y/o sean un híbrido de diversos dominios del framework TAM. 

![custom-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/custom.png)

---

# SECCION: Dominio > Enterprise
**Ruta original:** `Dominio/Enterprise.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/domain/enterprise/

# Enterprise

Representa las funciones, la información y las actividades relacionadas con los siguientes puntos: 

- Establecimiento de metas y objetivos corporativos estratégicos. 
- Prestación de los servicios de apoyo para la empresa. 
- Funciones y/o procesos corporativos 

Dado que la gestión empresarial tiene por objeto el apoyo general dentro de la empresa, pueden interactuar, según sea necesario, con casi todos los demás procesos de la empresa, ya sean operativos, estratégicos, de infraestructura o de productos. 

## Sub-dominios

El dominio "Enterprise" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación: 

![enterprise-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/enterprise.png) 

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs. 

### Revenue Assurance Management

Asociado al conjunto de métodos de mejora de la calidad de los datos y los procesos que reducen las pérdidas, mejoran los beneficios, los ingresos y los flujos de caja sin influir en la demanda. 

### HR Management

Gestiona al personal del proveedor de servicios, incluyendo los siguientes puntos: 

- Planes para mejorar la eficiencia y la productividad 
- Planifica las necesidades futuras de personal. 
- Encontrar y desarrollar el talento adecuado 
- Formar al personal para garantizar que tenga las aptitudes adecuadas 
- Alinear las estrategias corporativas con los objetivos individuales y de equipo. 

### Financial Management

Gestiona las finanzas, incluyendo la contabilidad, la elaboración de informes, el análisis y la gestión de tesorería, además de los controles internos y la documentación de todos los procesos y transacciones financieras. 

### Asset Management

Gestiona los activos físicos y financieros desplegados en la empresa y optimiza la economía asociada a esas inversiones a lo largo de su ciclo de vida, desde su introducción hasta su eventual eliminación, pasando por su mantenimiento. 

### Security Management

Proporciona un enfoque unificado de la seguridad y las tecnologías básicas para:  

- Proteger los sistemas y la infraestructura de red contra el acceso no autorizado 
- Modificación de la información, ya sea en almacenamiento, procesamiento o tránsito 
- Restringir la prestación de servicios sólo a los usuarios autorizados 
- Impedir cualquier denegación de servicio a los usuarios autorizados 
- Proporcionar las medidas necesarias para detectar, documentar y contrarrestar tales amenazas. 

### Knowledge Management

Gestiona el conocimiento a partir de la identifcación, recopilación, etiqueta y almacenamiento de los datos. El conocimiento incluye ideas, experiencias, propiedades intelectuales, procesos y prácticas organizativas que son vitales para el funcionamiento y el desarrollo de la empresa. 

**Garantiza que una organización tenga acceso al mismo conjunto de información y datos sobre el conocimiento que se adquiere con el tiempo y la experiencia pasada.** 

### Fraud Management

Brinda funcionalidades para Investigar, prevenir y responder a actividades que indiquen un uso fraudulento de redes o sistemas. Esto se consigue mediante sistemas eficaces de gestión del fraude, junto con la instrumentación y supervisión que permiten identificar posibles actividades fraudulentas. 

### Regulatory & Compliance Management

Asociado a aplicaciones que deben de estar al día de los cambios en la legislación, la normativa, los reglamentos específicos del sector, las normas y las políticas internas. 

### Administrative Services

Prestan servicios jurídicos, como asistencia y asesoramiento sobre : 

- Adquisiciones 
- Contratación 
- Derecho público 
- Actividades conexas.  

La gestión de la conservación de registros garantiza el cumplimiento de las leyes federales y estatales, los requisitos legales o las expectativas, las políticas y los procedimientos de la empresa para la gestión de los datos y la información relacionados con el funcionamiento de la empresa. 

### Supply Chain Management

Proporciona funcionalidades necesarias para planificar los materiales y servicios necesarios, adquirirlos, almacenarlos, prepararlos para su envío y transportarlos hasta su destino final.

---

# SECCION: Dominio > Product
**Ruta original:** `Dominio/Product.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/domain/product/

# Product

Representa las funciones, la información y las actividades relacionadas con los siguientes puntos: 

- Planificación estratégica: Abarca la definición, desarrollo y aspectos de los productos que serán ofrecidos a los clientes 
- Gestión del producto: Estrategias, capacidades, ciclos de vida, ofertas, instancias, rendimiento, operaciones contractuales, estadísticas de uso y soporte de los bienes y servicios (productos) que se ofrece a los clientes. 

## Sub-dominios

El dominio "Product" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación: 

![product-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/product.png) 

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs. 

### Product Strategy/Proposition Management

La gestión de la estrategia y propuestas de productos provee la capacidad de captar y gestionar los detalles de la estrategia de una empresa y las propuestas resultantes, con la finalidad de que definan los productos que se desarrollarán, entregarán y venderán. Permitiendo así gestionar la información a nivel de la empresa, grupos operativos y unidades de mercado en los que opera la empresa además de ofrecer la posibilidad de vincular las propuestas de productos con los productos reales que se pueden vender, a fin de hacer un seguimiento de la forma en que la estrategia de productos se aplica realmente en el mercado. 

### Product Catalog Management

Brinda un listado de productos dentro de un proveedor de servicios e incluye la capacidad de diseñar, crear, aumentar y asignar nuevas entidades y datos de apoyo. Para gestionar la oferta de productos se utiliza el sub-dominio "Catalog Management" del dominio "Common", ya que es un dominio cross. 

### Product Lifecycle Management

Permite gestionar todo el ciclo de vida del producto y sus componentes subyacentes, incluye los procesos necesarios para diseñar, construir, desplegar, mantener y retirar el producto además de apoyarse sobre herramientas que permitan definir nuevos productos y actualizaciones de los existentes. 

### Product Performance Management

Aborda las actividades y herramientas que recopilan y analizan los datos relativos a la eficacia de la estrategia de productos, las propuestas y los productos en función de su rendimiento en el mercado.

---

# SECCION: Dominio > Service
**Ruta original:** `Dominio/Service.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/domain/service/

# Service

Representa las funciones, la información y las actividades relacionadas con los siguientes puntos: 

- Planificación estratégica, definición, desarrollo y aspectos operativos de los servicios. 
- Gestión de estrategias, capacidades, ciclos de vida, catálogos, inventarios, instalaciones, activaciones, problemas, etc. orientados al cliente. 

## Sub-dominios

El dominio "Service" según el framework TAM está relacionado en un nivel 0 o macro, el cual cuenta con diversos sub-dominios como se muestra a continuación: 

![service-domain](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/domain/service.png) 

Cada sub-dominio presentado está relacionado a un nivel 1, el cual puede agrupar diversas funcionalidades de APIs. 

### Service Catalog Management

Listado de servicios dentro de un proveedor de servicios e incluyen la capacidad de diseñar, crear, aumentar y asignar nuevas entidades y datos de apoyo. 

### Service Inventory Management

Gestiona la información sobre las instancias de servicios en una organización de telecomunicaciones, puede almacenar y gestionar algunas entidades como Customer Facing Service (CFS) y Resource Facing Service (RFS) y sus atributos. También puede almacenar y gestionar relaciones entre servicios como los previamente mencionados además de componentes de servicio como: 

- Recursos y gestores de dominio de recursos utilizados para implementar el servicio o bien  
- Servicios y recursos en sistemas de proveedores/socios utilizados para implementar el servicio. 

El Inventario de Servicios puede incluir los siguientes tipos de relaciones entre instancias de entidades: 

- Realización por Composición 
- Realización por Agregación 
- Dependencia 

### Service Order Management

Gestiona el ciclo de vida completo de una solicitud de servicio, incluyendo la validación de la disponibilidad del servicio, así como la solicitud de la orden de servicio. Otras funcionalidades incluyen: 

- Emisión de la orden de servicio. 
- Descomposición de la orden de servicio y/o producto. 
- Seguimiento de la orden de servicio junto con la orquestación de la activación. 
- Procesos de prueba 
- Puesta en marcha. 

### Service Problem Management

Recepciona los problemas de los clientes que afectan al servicio, así como los problemas/fallos de la red, relacionar los distintos problemas y resolverlos de forma eficaz. 

### Service Performance Management

Brinda funcionalidades para supervisar, analizar y elaborar informes sobre el rendimiento de los servicios finales. Esto puede incluir una vista en tiempo real, de extremo a extremo, para garantizar que cada servicio funciona correctamente, así como una vista histórica. 

### Service Test Management

Garantiza que los distintos servicios funcionan correctamente, los cuales forman parte tanto del proceso de cumplimiento como del de aseguramiento. En el proceso de cumplimiento, la prueba del servicio es responsable de garantizar que el servicio asignado funcione según lo diseñado, mientras que en el proceso de garantía, las pruebas del servicio son responsables del aislamiento de problemas/problemas del servicio. 

### Service Quality Management

Permite a los operadores controlar y gestionar los niveles de servicio que prestan, las mediciones de la calidad del servicio se recogen y comparan con indicadores de calidad establecidos. 

### Service Assurance Control

Responsable de la ejecución de actividades proactivas y reactivas basadas en reglas para garantizar que los servicios prestados a los clientes estén continuamente disponibles y funcionen de acuerdo con los valores de rendimiento y calidad establecidos. 

### Service Capability Orchestration

Contempla la descomposición automatizada de servicios, la integración de servicios, la coordinación y la gestión en el despliegue de servicios, la activación de servicios o servicios conectados y la actualización de elementos de servicio.

---

# SECCION: Lineamiento > Ciclo de vida
**Ruta original:** `Lineamiento/Ciclo de vida.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/api-lifecycle/

# Ciclo de vida

Uno de los desafíos en el mundo de las APIs es cómo lograr agilidad e independencia entre equipos a la vez que se desarrollan productos con calidad. El API Governance propone una serie de lineamientos que ayudan a agregar valor a dicho objetivo desde antes que se comience a desarrollar los productos, por medio de buenas prácticas que permiten búsqueda, reutilización simple y procesos optimizados a lo largo de todo el ciclo de vida de las APIs, por esa razón es de vital importancia cumplir con las mejores prácticas en el Ciclo de Vida de las APIs para garantizar activos de Calidad. 

## Ciclo de Vida de las APIs

En términos generales el Ciclo de Vida de APIs utiliza cinco fases clásicas: Pla  nificación, Desarrollo, Pruebas, Implementación y Retiro. 

![api-lifecycle](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/api-lifecycle.png) 

### Planificación:

Cualquier proyecto de desarrollo de API debe comenzar con la planificación y el diseño. Los miembros del equipo de negocios deben identificar qué servicios y capacidades debe exponer una API. Se deben documentar las necesidades comerciales específicas y refinar los objetivos iniciales de la API en un conjunto integral de requisitos funcionales y no funcionales. 

Una vez que se establecen los requisitos de la API, los equipos de desarrollo pueden tomar decisiones de diseño informadas sobre convenciones de nomenclatura, modelos arquitectónicos y los protocolos específicos a utilizar. La planificación y el diseño deben dar como resultado una especificación de API que describa los métodos y operaciones admitidos por la interfaz, así como también cualquier restricción técnica. 

### Desarrollo:

La codificación y las pruebas pueden requerir numerosas iteraciones, pero los equipos de desarrollo no deben publicar una API a producción antes de que sea estable. En última instancia, el desarrollo de API necesita excelentes habilidades de planificación, codificación y prueba, junto con la disciplina necesaria para minimizar los cambios de la API orientada al cliente. 

El desarrollo de API puede ser realizado por un solo desarrollador, pero es manejado con mayor frecuencia por un equipo de desarrollo de API separado y dedicado. Un enfoque de equipo permite que múltiples desarrolladores accedan, creen y mantengan el portafolio de APIs de la organización de una manera cuidadosamente controlada. Además, varios desarrolladores facilitan la creación de la documentación, los casos de prueba e incluso algunos de los materiales de marketing que se necesitarían para que las APIs públicas sean exitosas para el negocio. 

Dado que es un esfuerzo de equipo, múltiples desarrolladores necesitarán acceder y mantener cooperativamente sus APIs. Todo el equipo API debería poder ver e interactuar con el código API, la documentación y los archivos de prueba. Esto también hace que sea importante implementar controles integrales de búsqueda y control de versiones, lo que ayuda a los desarrolladores autorizados a ubicar las API por criterios, como proyecto y versión. 

La planificación del desarrollo de API siempre debe rodear estas tres consideraciones: 

•   Cómo rastreará el uso, el rendimiento, los errores y otras métricas importantes de la API.
•   Componentes de seguridad, en particular la autorización OAuth 2.0 y la validación de API Key.
•   Problemas de rendimiento y accesibilidad, para garantizar un acceso adecuado de la API. 

### Prueba:

Los desarrolladores deben probar a fondo cada iteración de la API para la funcionalidad, el rendimiento y la aceptación del usuario. Los evaluadores pueden enviar resultados insatisfactorios a los desarrolladores para construir y refinar aún más el código de la API. 

Las pruebas funcionales validan que cada característica o función opere según lo previsto. Se pueden utilizar plantillas y versiones de prueba para evaluar la funcionalidad de la API en comparación con su especificación. Las pruebas funcionales también enfatizan el enfoque en las capacidades de seguridad y manejo de errores que aseguran que la API esté protegida contra fallas o ataques. 

Las pruebas de rendimiento evalúan el rendimiento de la API bajo carga. Muchas API están sujetas a tráfico errático y condiciones de carga impredecibles. Las métricas de pruebas de rendimiento miden qué tan bien funciona la API bajo cargas pesadas, como el tiempo que lleva responder a una determinada solicitud de aplicación. 

La prueba de aceptación rastrea el uso de la API y determina si cumple con el propósito comercial previsto. Las pruebas de aceptación pueden revelar cualquier requisito nuevo que pueda surgir de un cambio en el proceso comercial o en la API misma. Puede ayudar a identificar posibles cambios en las funciones existentes que podrían hacer que la API sea más útil. Por ejemplo, en los casos en que los datos pueden pasarse hacia o desde la API, las pruebas de aceptación pueden revelar la necesidad de pasar más o diferentes datos como argumento de parámetro. 

### Implementación:

Una vez que una API es estable y segura, está lista para la producción. Sin embargo, al igual que con muchos productos de software, la versión inicial de una API puede actuar como una segunda etapa de pruebas de rendimiento y validación. 

Por ejemplo, los desarrolladores pueden lanzar una nueva API en un entorno de implementación tipo espejo, donde los desarrolladores prueban la versión de API más nueva con el software sin afectar la versión en vivo. Idealmente, cuando los desarrolladores hayan preparado su última versión, la API está lista para el entorno de producción completo. Una parte clave de este proceso es recopilar métricas que rastrean el rendimiento de la API, como la cantidad de errores que experimenta. 

Los desarrolladores deben minimizar las interrupciones causadas por una nueva versión de API. Una API bien escrita debe incluir una función de llamada de versión que pueda recuperar una versión válida conocida para ponerla en producción en caso de que la nueva resulte inadecuada. 

Los cambios de API que corrigen errores o mejoran el rendimiento generalmente no afectarán las llamadas y respuestas de API. Sin embargo, los nuevos parámetros y argumentos para la autenticación, u otros cambios de diseño fundamentales, pueden obligar a los usuarios a realizar actualizaciones de software antes de que puedan acceder a la nueva versión de API. 

### Retiro:

Los desarrolladores pueden ampliar y actualizar las API a lo largo del tiempo para mejorar el valor comercial, pero cada API acumula costos de infraestructura y soporte a medida que pasa el tiempo. Finalmente, los equipos de software retiran las APIs antiguas y las versiones antiguas de las mismas para no desperdiciar los recursos que las respaldan. 

La entidad empresarial necesita planificar diligentemente la ruta de migración de una versión de API a otra y aprender a mantener varias versiones de API a la vez mientras refina nuevas versiones. Los equipos de software necesitan un plan de fin de vida para suspender las API sin afectar drásticamente las operaciones diarias. 

El monitoreo es una gran parte de este proceso de retiro, especialmente cuando se trata de rastrear la antigüedad y el historial de una API. Por ejemplo, una empresa puede descubrir que algunas API han quedado prácticamente sin usar en 90 a 120 días. Sin embargo, todavía están alojadas en la infraestructura, consumen recursos y crean costos. Es por eso que el rastreo de estas API es una parte tan esencial de un plan de retiro de API eficaz y equilibrado.

---

# SECCION: Lineamiento > Perfilado de equipo
**Ruta original:** `Lineamiento/Perfilado de equipo.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/api-team-profiling/

# Perfilado de equipo

Es muy importante, dentro de una organización, definir los roles y procesos que intervienen dentro del gobierno de APIs, así como delimitar sus tareas y responsabilidades. Tal y como podemos ver en la imagen, es importante definir además como estos roles se incorporarán dentro de los equipos o squads de la compañía, con el fin de que las APIs estén bien definidas a nivel corporativo. 

## Equipos

| Rol | Equipo | Descripción |
| --- | --- | --- |
| API Security | Seguridad | Encargados de la detección de vulnerabilidades en las APIs desarrolladas. |
| API Developer | Integración | Encargados de la construcción, implementación, validación y mantenimiento de las APIs. |
| API Designer | Sunqu | Encargados de la elaboración de documentos asociados al mapeo (integración de sistemas) que requiera el API, así como artefactos OpenAPI Specification (OAS). |
| API Architect | Arquitectura de Sistemas | Encargados de proponer diseño arquitectónico de soluciones técnicas para requerimientos de negocio. |
| API Lead | Líder Técnico | Supervisar y gestionar todo lo relacionado al API de la solución presentada por negocio. |
| API Product Manager | Product Manager (Operaciones/Arquitectura Digital) | Encargado de supervisar todas las aprobaciones durante el ciclo de vida del API para ejecución de despliegues en Producción. |
| API Owner | Product Owner | Encargado brindar apoyo en todo lo relacionado al negocio. |
| Test/QA engineer | Certificación | Encargado de realizar las pruebas a las APIs. |
| DevOps engineer | DevOps - CoE TI | Encargados de mantener, actualizar e impulsar los flujos de despliegue continuo e integración continua (CI/CD). |
| API Evangelist | CoE TI - Gobierno API | Encargados de promover y dar soporte relacionado a la cultura de APIs. |

---

# SECCION: Lineamiento > Funcionalidades API Management Azure
**Ruta original:** `Lineamiento/Funcionalidades API Management Azure.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/apim-azure-functionalities/

# Funcionalidades API Management Azure

Existen diversas formas de trabajar con la lógica de la API mediante el uso de políticas propias del servicio de API Management o personalizando algunas funcionalidades. 

## Backends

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
` 

## Fragments

Permite generar código reutilizable entre multiples políticas de APIs. 

## Schemas

Valida los esquemas de entrada de las APIs para evitar ejercer la ejecución de la lógica asociado a la política del API.

---

# SECCION: Lineamiento > Logs API Management Azure
**Ruta original:** `Lineamiento/Logs API Management Azure.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/apim-azure-logs/

# Logs API Management Azure

Se empleará la propuesta de log forwarding, la cuál realizará la ingesta de datos en background para no alterar el rendimiento y operativa de los servicios expuestos en API Management Azure. 

## Arquitectura

Para la solución se realizará la ingesta de datos a través de 3 event hubs para los requests, responses y errors; los cuales serán procesados por un Function App, el cuál realizará la ingesta de datos a New Relic 

![apim-azure-log-architecture](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/apim-azure-log-architecture.png)

---

# SECCION: Proceso > Gestión de accesos
**Ruta original:** `Proceso/Gestión de accesos.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/access-management/

# Gestión de accesos

## Proyecto Jira CADEVOPS

Para solicitar accesos a los repositorios generados por el equipo Sunqu con Arquitectura de Sistemas, se deben de realizar los pasos planteados en [accesos DevOps](https://ad-tdp.azurewebsites.net/lineamientos/devops/gestion-de-accesos/solicitud-de-accesos3). 

![jira-project-cadevops](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/jira-project-cadevops.png) 

En el campo del resumen o descripción solicitar que se añada da los siguiente equipos según su rol: 

| Rol/Equipo | Equipo BitBucket |
| --- | --- |
| LT | GAPI_LT |
| Integración | GAPI_Integracion |
| Developer | GAPI_ Developer |

Para la visualización de repositorios asociados en [GAPIM](https://bitbucket.org/telefonica-peru/workspace/projects/GAPIM)

---

# SECCION: Proceso > Perfil Funcional
**Ruta original:** `Proceso/Perfil Funcional.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/functional-profile/

# Perfil Funcional

El documento de Perfil Funcional (PF) cuenta con toda la información necesaria que se solicitan desde el negocio, ya sea añadir y/o modificar funcionalidades sobre lo ya existente hasta la creación de un nuevo servicio. La estructura del documento se mantiene de la siguiente manera: 

```
1
2
3
4
5
```

```
├───v1
│   └───spec        
│       ├───apiSpecification.md
│       ├───operationId[0].md
│       └───operationId[n].md

```
|  |  |

Se pueden generar numerosos "operationId" del método o recurso que se requiere generar documentación. En la siguiente imagen se puede visualizar lo indicado:

![process-functional-profile-folder-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-folder-structure.png) 

Esta estructura permite actualizar la documentación de manera ordenada y sobre todo logra el objetivo de ser mantenible, ya que se independiza el documento por operación. 

## Especificación general del API

### Especificación

En esta sección se debe de completar datos necesarios para identificar el responsable de la solución, información propia de la API y url de donde se puede ubicar la solución solicitada. A continuación un breve detalle de que se solicita: 

**** **** | Campo | Descripción |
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

### Operaciones

Se debe de mapear y enrutar (a nivel de repositorio git) cuales son las operaciones especificas que contará el API así como cuál es el método HTTP (GET, POST, PUT, DELETE, PATCH) que se utilizará. 

La documentación les dará una visión clara de que se requiere y lo podemos visualizar de la siguiente manera: 

![process-functional-profile-api-specification](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-api-specification.png) 

## Especificación del método del API

Las operaciones del API se debe de mantener de trabajar en documentos independientes, los cuales pueden ser encontrados como "operationId.md". 

### General

Detalle general de lo que se espera realizar con la operación. 

**** **** | Campo | Descripción |
| --- | --- |
| Propósito | Describir el objetivo por el cual se necesita esta nueva operación de la API. |
[URIs](https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/api-restful/#uris) | Recurso | Un recurso está asociado al objeto o entidad que se requiere consultar, modificar, actualizar o eliminar. Enlace de referencia . |
[URIs](https://backstage.genesiswebapps.net/docs/default/component/api-governance/guideline/api-restful/#uris) | Sub-recurso | Un sub-recurso tiene relación con respecto a un recurso, se puede interpretar como un parte-todo de un objeto. Enlace de referencia . |

### Petición y Respuesta

Se define los parametros de entrada y salida del API. 

**** **** | Campo | Descripción |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Tipo de dato | Designar el tipo de dato que se asocia a la propiedad |
| Ejemplos | Valor referencial de la propiedad |
| Descripción | Breve detalle de la propiedad |
| Obligatoriedad | Define si la propiedad debe ser obligatoria u opcional |

![process-functional-profile-request-response](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-request-response.png) 

#### Tipo de dato

Los tipos de datos permitidos son: 

- string 
- number 
- boolean 
- array 
- object 

#### Obligatoriedad

Existen 4 tipos de valores permitidos para definir si el campo a utilizar se requiere o no: 

- Obligatorio 
- Opcional 
- Obligatorio Heredado 
- Opcional Heredado 

Con respecto a los valores que contienen "Heredado" se conocerá si será requerido o no cuando se defina el OpenAPI Specification (OAS), ya que el equipo que define el mapeo entre sistemas (Sunqu) valida como están conformados los contratos. 

## Errores

Se definen el catalogo de errores que manejará el API 

**** **** | Campo | Descripción |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Código error TdP | Indicar el código de error estandar definido por Global |
| Código Backend | Indicar el código de error del backend |
| Descripción Backend | Breve descripción del error del backend |

![process-functional-profile-error](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/functional-profile-error.png) [Previous
              
              
                Gestión de accesos](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/access-management/) [Next
              
              
                Flujo Jira](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/jira-flow/)

---

# SECCION: Proceso > Flujo Jira
**Ruta original:** `Proceso/Flujo Jira.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/jira-flow/

# Flujo Jira

El flujo Jira nace con al finalidad de centralizar, controlar y coordinar la documentación del proceso de creación de un API. 

![jira-project-gapi](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/jira-project-gapi.png) 

Se manejan diferentes estados que van alineados a las actividades que realizan los equipos involucrados en el proceso de Gobierno de API. 

### Estados

**** **** | Estado | Descripción |
| --- | --- |
| Registrado | Se registra el ticket jira para que se proceda a revisar la documentación de Perfil Funcional (es) adjuntos. |
| Validación PF | Se validan los documentos de Perfil Funcional generados por los Arquitectos de Sistemas. |
| Especificación Técnica | Se realiza la carga de documentos realizados por parte del equipo de Sunqu/Integración. |
| Validación ET | Se validan los documentos de Especificación Técnica generados por Sunqu/Integración. |
| API | Se construyen los artefactos OpenAPI bajo los lineamientos estipulados. |

#### Flujo atención Perfil Funcional

![process-spec-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/spec-flow-diagram.png) 

#### Flujo atención Especificación Técnica

![process-mapping-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/mapping-flow-diagram.png) 

#### Flujo atención API

![process-api-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/api-flow-diagram.png) 

#### Flujo atención Secuencia Técnica

![process-technical-flow-diagram](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-flow-diagram.png) 

#### Creación ticket GAPI

1. 

Ingresar al proyecto Jira 
[GAPI](https://telefonicaperu.atlassian.net/jira/software/c/projects/GAPI/boards/849) 
2. 

Dar clic en "Create"
![process-create-ticket-jira](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/create-ticket-jira.png) 
3. 

Rellenar o validar los campos enumerados según los siguientes puntos:
- Se debe llenar bajo la siguiente nomenclatura: **FEAT-XXXX –  - **
- Añadir comentarios adicional a tomar en cuenta para que el equipo de Gobierno o Sunqu lo considere durante su atención
- Seleccionar si la petición es generada por un proyecto **local** o **hispam**
- Seleccionar el dominio del Framework TAM al cuál el API esta asociado
- Asociar la HU que están relacionadas a la generación de documentos del Gobierno de API
- Nivel de prioridad de atención para que el equipo de Gobierno procesa a atenderlo según criticidad.
- PI en el que se genera el ticket.
- Plataforma de donde se implementará el API.
- Indicar al Líder Técnico con quien se verá esta petición.
- Indicar al Arquitecto de Sistemas con quien se verá esta petición.
- Indicar al Arquitecto de Dominio con quien se verá esta petición.
- Crear ticket. 
[Previous
              
              
                Perfil Funcional](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/functional-profile/) [Next
              
              
                Secuencia Técnica](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-sequence/)

---

# SECCION: Proceso > Secuencia Técnica
**Ruta original:** `Proceso/Secuencia Técnica.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-sequence/

# Secuencia Técnica

El documento de Flujo Secuencia Técnica (ST) cuenta con toda la información necesaria que se proporciona a los LT's o Arq. Sistemas para que conozcan como se conectan los sistemas y dirigen los flujos de los servicios. 

```
1
2
3
4
5
```

```
├───v1
│   └───flows       
│       ├───operationId[0].md
│       ├───operationId[1].md
│       └───operationId[n].md

```
|  |  |

Se pueden generar numerosos "operationId" del método o recurso que se requiere generar documentación. En la siguiente imagen se puede visualizar lo indicado:

![process-technical-sequence-folder-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-sequence-folder-structure.png) 

Esta estructura permite actualizar la documentación de manera ordenada y sobre todo logra el objetivo de ser mantenible, ya que se independiza el documento por operación. 

Para realizar la actualización de los flujos de secuencia técnica, se requiere que se brinde por parte de Arq. Sistemas para adecuar los campos de los sistemas previamente definidos con terminos no técnicos. De esta manera Sunqu puede presentar los flujos de sencuencia técnica más apegado al consumo real del API.

---

# SECCION: Proceso > Especificación Técnica
**Ruta original:** `Proceso/Especificación Técnica.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-specification/

# Especificación Técnica

El documento de Especificación Técnica (ET) cuenta con toda la información necesaria que se proporciona a las mesas de negocio con la finalidad de que sepan como se realizan los mapeos y comunicación entre los diversos sistemas para la comunicación del API. La estructura del documento se mantiene de la siguiente manera: 

```
1
2
3
4
5
```

```
├───v1
│   └───mapping     
│       ├───operationId[0].md
│       ├───operationId[1].md
│       └───operationId[n].md

```
|  |  |

Se pueden generar numerosos "operationId" del método o recurso que se requiere generar documentación. En la siguiente imagen se puede visualizar lo indicado:

![process-technical-specification-folder-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-folder-structure.png) 

Esta estructura permite actualizar la documentación de manera ordenada y sobre todo logra el objetivo de ser mantenible, ya que se independiza el documento por operación. 

## Especificación del método del API

Las operaciones del API se debe de mantener de trabajar en documentos independientes, los cuales pueden ser encontrados como "operationId.md". 

### General

Brinda la facilidad de direccionar hacia la sección especificada que se requiere visualizar en el documento.. 

**** **** | Campo | Descripción |
| --- | --- |
| Especificación | Se definen los parametros tecnicos del API |
| Mapeo | Se definen los mapeos de campos hacia los backends |
| Equivalencias | Se definen los valores equivalentes del API hacia los backends o viceversa |
| Errores | Se definen los errores a propagar del API |

### Especificación

Se define los parametros de entrada y salida del API. 

**** **** | Campo | Descripción |
| --- | --- |
| Método HTTP | Verbo HTTP que esta asociado a la exposición del recurso |
| Path | Recurso que se expondrá en el API |
| Identificador de la operación | Valor único asociado al recurso que se expondrá |
| Propósito | Breve descripción de lo que se espera realizar con este recurso |
| Tipo Autenticación | Indicar el mecanismo de seguridad que se implementará |
| Tipo Servicio Backend | Indicar si el backend es externo o interno |

![process-technical-specification-operation-specification](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-operation-specification.png) 

### Esquema de Petición y Respuesta

Se define los parametros de entrada y salida del API. 

**** **** | Campo | Descripción |
| --- | --- |
| Ubicación parámetros | Designar en donde se enviarán los datos: header, body o query parameters |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Tipo de dato | Designar el tipo de dato que se asocia a la propiedad |
| Ejemplos | Valor referencial de la propiedad |
| Valores permitidos | Valor que forzosamente deben de enviarse o recibir del API |
| Descripción | Breve detalle de la propiedad |
| Obligatoriedad | Define si la propiedad debe ser obligatoria u opcional |

![process-technical-specification-request-response](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-request-response.png) 

#### Tipo de dato

Los tipos de datos permitidos son: 

- string 
- number 
- boolean 
- array 
- object 

Con los tipos de datos tambien se pueden realizar referencias que se verán en la sección de [Definiciones](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-specification/#definiciones) 

## Mapeo

Se indica el enlace de los campos entre el consumidor y proveedor de los servicios. El mapeo se divide en dos sección "Consumidor" (sección izquierda) y "Proveedor" (sección derecha) o viceversa dependiendo del flujo que se quiera realizar. 

**** **** | Campo | Descripción |
| --- | --- |
| Lógica | Lógica que se debe implementar para cunplir con la petición funcional del servicio |
| Ubicación parámetros | Designar en donde se enviarán los datos: header, body o query parameters |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API, asociado a la ubicación de parámetros |

![process-technical-specification-request-response-mapping](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-request-response-mapping.png) 

## Equivalencias

Se definen cuales son los valores homologos entre el envío de datos de consumidor a proveedor o viceversa. 

**** **** | Campo | Descripción |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del servicio |
| Valor consumidor | Indicar el valor que tendrá desde el lado del consumidor |
| Valor proveedor | Indicar el valor que tendrá desde el lado del proveedor |

![process-technical-specification-equivalences](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-equivalences.png) 

## Errores

Se definen el catalogo de errores que manejará el API 

**** **** | Campo | Descripción |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Código error TdP | Indicar el código de error estandar definido por Global |
| Código Backend | Indicar el código de error del backend |
| Descripción Backend | Breve descripción del error del backend |

## Definiciones

Se deben de mapear las definiciones o relaciones que se requieren para definir todos los parametros del API. El mismo esquema planteado en [Petición y Respuesta](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-specification/#petici%C3%B3n-y-respuesta) se trabaja en las definiciones. 

![process-technical-specification-definitions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/process/assets/process/technical-specification-definitions.png) [Previous
              
              
                Secuencia Técnica](https://backstage.genesiswebapps.net/docs/default/component/api-governance/process/technical-sequence/)

---

# SECCION: Proceso > Vista General
**Ruta original:** `Proceso/Dominio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance

# Gobierno de API

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión del Gobierno de API y sus siguientes pasos. 

## Documentación

Aborda sobre el formato y tipo de tecnologías que se emplean para elaborar y/o actualizar los documentos relacionados al Gobierno de API bajo una estrategia de Documentation As Code. 

## Lineamiento

Definición de estándares y guías para cubrir desarrollos, actualizaciones y mantenimiento de APIs . 

## Proceso

Flujo de atención e interacciones de los equipos involucrados en el Gobierno de API, cubre etapas de definición, creación, implementación y publicación de las APIs. 

## Diseño

Trata sobre la forma de crear o generar artefactos asociados a APIs de diversas tecnologías y sintaxis. 

## Dominio

Definición de agrupamiento de funcionalidades basados en framework TAM del [TMForum](https://www.tmforum.org/)

---

# SECCION: Proceso > Documentación
**Ruta original:** `Proceso/Dominio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance

# Gobierno de API

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión del Gobierno de API y sus siguientes pasos. 

## Documentación

Aborda sobre el formato y tipo de tecnologías que se emplean para elaborar y/o actualizar los documentos relacionados al Gobierno de API bajo una estrategia de Documentation As Code. 

## Lineamiento

Definición de estándares y guías para cubrir desarrollos, actualizaciones y mantenimiento de APIs . 

## Proceso

Flujo de atención e interacciones de los equipos involucrados en el Gobierno de API, cubre etapas de definición, creación, implementación y publicación de las APIs. 

## Diseño

Trata sobre la forma de crear o generar artefactos asociados a APIs de diversas tecnologías y sintaxis. 

## Dominio

Definición de agrupamiento de funcionalidades basados en framework TAM del [TMForum](https://www.tmforum.org/)

---

# SECCION: Proceso > Lineamiento
**Ruta original:** `Proceso/Dominio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance

# Gobierno de API

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión del Gobierno de API y sus siguientes pasos. 

## Documentación

Aborda sobre el formato y tipo de tecnologías que se emplean para elaborar y/o actualizar los documentos relacionados al Gobierno de API bajo una estrategia de Documentation As Code. 

## Lineamiento

Definición de estándares y guías para cubrir desarrollos, actualizaciones y mantenimiento de APIs . 

## Proceso

Flujo de atención e interacciones de los equipos involucrados en el Gobierno de API, cubre etapas de definición, creación, implementación y publicación de las APIs. 

## Diseño

Trata sobre la forma de crear o generar artefactos asociados a APIs de diversas tecnologías y sintaxis. 

## Dominio

Definición de agrupamiento de funcionalidades basados en framework TAM del [TMForum](https://www.tmforum.org/)

---

# SECCION: Proceso > Proceso
**Ruta original:** `Proceso/Dominio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance

# Gobierno de API

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión del Gobierno de API y sus siguientes pasos. 

## Documentación

Aborda sobre el formato y tipo de tecnologías que se emplean para elaborar y/o actualizar los documentos relacionados al Gobierno de API bajo una estrategia de Documentation As Code. 

## Lineamiento

Definición de estándares y guías para cubrir desarrollos, actualizaciones y mantenimiento de APIs . 

## Proceso

Flujo de atención e interacciones de los equipos involucrados en el Gobierno de API, cubre etapas de definición, creación, implementación y publicación de las APIs. 

## Diseño

Trata sobre la forma de crear o generar artefactos asociados a APIs de diversas tecnologías y sintaxis. 

## Dominio

Definición de agrupamiento de funcionalidades basados en framework TAM del [TMForum](https://www.tmforum.org/)

---

# SECCION: Proceso > Diseño
**Ruta original:** `Proceso/Dominio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance

# Gobierno de API

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión del Gobierno de API y sus siguientes pasos. 

## Documentación

Aborda sobre el formato y tipo de tecnologías que se emplean para elaborar y/o actualizar los documentos relacionados al Gobierno de API bajo una estrategia de Documentation As Code. 

## Lineamiento

Definición de estándares y guías para cubrir desarrollos, actualizaciones y mantenimiento de APIs . 

## Proceso

Flujo de atención e interacciones de los equipos involucrados en el Gobierno de API, cubre etapas de definición, creación, implementación y publicación de las APIs. 

## Diseño

Trata sobre la forma de crear o generar artefactos asociados a APIs de diversas tecnologías y sintaxis. 

## Dominio

Definición de agrupamiento de funcionalidades basados en framework TAM del [TMForum](https://www.tmforum.org/)

---

# SECCION: Proceso > Dominio
**Ruta original:** `Proceso/Dominio.md` \
**URL de Origen:** https://backstage.genesiswebapps.net/docs/default/component/api-governance

# Gobierno de API

Se refiere a un conjunto de prácticas, políticas y procedimientos destinados a gestionar, supervisar el uso y desarrollo de APIs dentro de una organización. Su objetivo principal es asegurar que las APIs sean eficientes, seguras y esten alineadas con los objetivos empresariales. 

La información esta segmentada en 6 enfoques para una mejor ubicación de la documentación: 

## Vista General

Detalla de manera general la visión del Gobierno de API y sus siguientes pasos. 

## Documentación

Aborda sobre el formato y tipo de tecnologías que se emplean para elaborar y/o actualizar los documentos relacionados al Gobierno de API bajo una estrategia de Documentation As Code. 

## Lineamiento

Definición de estándares y guías para cubrir desarrollos, actualizaciones y mantenimiento de APIs . 

## Proceso

Flujo de atención e interacciones de los equipos involucrados en el Gobierno de API, cubre etapas de definición, creación, implementación y publicación de las APIs. 

## Diseño

Trata sobre la forma de crear o generar artefactos asociados a APIs de diversas tecnologías y sintaxis. 

## Dominio

Definición de agrupamiento de funcionalidades basados en framework TAM del [TMForum](https://www.tmforum.org/)