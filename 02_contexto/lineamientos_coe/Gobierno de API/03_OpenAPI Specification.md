---
title: "OpenAPI Specification"
module: "Gobierno de API"
source_html: "03.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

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

## Esquemas[](03_OpenAPI%20Specification.md)

Se definirán todos los campos que son necesarios para generar artefactos OpenAPI:

### OpenAPI Object[](03_OpenAPI%20Specification.md)

Objeto base o raíz para la generación del API.

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| openapi | `string` | Si | Esta cadena debe ser el número de versión semantica de la versión de la especificación OpenAPI cuyo valor debe ser 3.0.1. |
| info | Info Object | Si | Proporciona metadatos sobre la API. |
| servers | [Server Object] | No | Proporciona información del servidor destino. |
| paths | Paths Object | Si | Proporciona información de las operaciones y rutas disponibles del API. |
| components | Components Object | No | Elemento que contiene los esquemas del API. |
| tags | [Tag Object] | No | Arreglo de etiquetas con valor único utilizadas para asociar grupo de operaciones. |

### Info Object[](03_OpenAPI%20Specification.md)

Los metadatos PUEDEN ser utilizados por los clientes si son necesarios.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| title | `string` | Si | Contiene el nombre de la aplicación, el cuál será importado al campo "display name" en API Management Azure |
| description | `string` | No | Contiene la descripción de la API, indicando aquello para lo que sería utilizada esta API. Debería además incluirse el vínculo a la documentación de la API en BitBucket, mediante el uso de Markdown. |
| contact | Contact Object | No | Contiene la información de contacto del API expuesta. |
| version | `string` | Si | Contiene la versión del documento de la OpenAPI (que es distinta de la versión de la especificación de la OpenAPI o de la versión de la implementación de la API). |

**Estructura de ejemplo**

```
```

```
```

| 1 2 3 4 5 6 | info:   title: API Prueba   description: 'Esta es una versión de prueba a desplegar en API Management Azure. Artefacto OAS en [BitBucket](http://localhost:8080/GobiernoAPI-TdP/api-ne-otros-apiprueba-oc)'   version: 1.0.0   contact:     ... |
| --- | --- |

### Contact Object[](03_OpenAPI%20Specification.md)

Información de contacto de la API expuesta.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| name | `string` | Si | El nombre identificativo de la persona/organización de contacto. |
| email | `string` | Si | La dirección de correo electrónico de la persona/organización de contacto. |

**Estructura de ejemplo**

```
```

```
```

| 1 2 | name: Juan Pérez email: juan.perez@prueba.com |
| --- | --- |

### Server Object[](03_OpenAPI%20Specification.md)

Un objeto que representa a un servidor.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| url | `string` | Si | Una URL al host de destino |

**Estructura de ejemplo**

```
```

```
```

| 1 2 | servers:   - url: https://localhost:8899/api-ne-otros-apiprueba-oc/v1 |
| --- | --- |

Consideraciones para la definición del valor en **servers**:

- La URL del dominio asociado al servidor en el cual se encuentra desplegado el servicio. En el caso del ejemplo anterior, se está asignando la URL de un cluster de microservicios en el servicio Azure AKS o en su defecto una url de localhost
- El endpoint path asociado al servicio backend que está siendo expuesto. En el caso del ejemplo anterior, el endpoint path sigue el lineamiento de taxonomía de APIs, definido aquí, pero sin incluir el sufijo de la versión. La versión deberá colocarse agregando /v<númeroVersión> al final de la URL.
- Se debe de utilizar un endpoint funcional, de preferencia asociado al entorno de certificación para la integración de OAS con Backstage.

### Components Object[](03_OpenAPI%20Specification.md)

Contiene un conjunto de objetos reutilizables para diferentes aspectos del API

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| schemas | Map[`string`, Schema Object] | No | Sección donde se definirán los esquemas comunes del API. |
| responses | Map[`string`, Response Object] | No | Sección donde se definirán las respuestas comunes del API. |
| parameters | Map[`string`, Parameter Object] | No | Sección donde se definirán los parámetros comunes del API. |
| headers | Map[`string`, Header Object] | No | Sección donde se definirán las cabeceras comunes del API. |
| securitySchemes | Map[`string`, Security Scheme Object] | No | Sección donde se definirán las recursos de seguridad comunes del API. |

**Estructura de ejemplo**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 | schemas:   ErrorType:     type: object     properties:       exceptionId:         type: string       exceptionText:         type: string       moreInfo:         type: string       userMessage:         type: string     required:       - exceptionId       - exceptionText       - moreInfo       - userMessage responses:   BadRequest:     description: "Bad Request"     content:       application/json:         schema:           allOf:             - $ref: "#/components/schemas/ErrorType"           example:             exceptionId: "SVC0001"             exceptionText: "Generic Client Error: client error"             moreInfo: "API Generic wildcard fault response"             userMessage: "Generic Client Error"     headers:       UNICA-ServiceId:         $ref: "#/components/headers/UNICA-ServiceId" parameters:   unicaServiceId:     name: UNICA-ServiceId     in: header     description: 'If this API is used via a platform acting as a common entry point to different OBs, this identifier is used to route the request to the corresponding OB environment'     required: true     schema:       type: string headers:   UNICA-ServiceId:   description: 'If this API is used via a platform acting as a common entry point to different OBs, this identifier is used to route the request to the corresponding OB environment'     schema:       type: string |
| --- | --- |

### Paths Object[](03_OpenAPI%20Specification.md)

Contiene as rutas y endpoints de las operaciones definidas en el API

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| /{path} | Path Item Object | Si | Una ruta relativa a un punto final individual. El nombre del campo DEBE comenzar con una barra y se puede utilizar `{}` para definir recursos específicos a los que se desea invocar. |

**Estructura de ejemplo**

```
```

```
```

| 1 2 3 4 | /users:   ... /users/{usersId}:   ... |
| --- | --- |

### Path Item Object[](03_OpenAPI%20Specification.md)

Describe las operaciones disponibles en una ruta.

**Campos**

| Campo | Tipo | Descripción |
| --- | --- | --- |
| get | Operation Object | Una definición de la operación GET en esta ruta. |
| put | Operation Object | Una definición de la operación PUT en esta ruta. |
| post | Operation Object | Una definición de la operación POST en esta ruta. |
| delete | Operation Object | Una definición de la operación DELETE en esta ruta. |
| patch | Operation Object | Una definición de la operación PATCH en esta ruta. |

### Operation Object[](03_OpenAPI%20Specification.md)

Describe la operación de un API.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| tags | `[string]` | No | Una lista de etiquetas que se utiliza para la agrupación lógica de operaciones por recurso. |
| summary | `string` | Si | Se utiliza para definir una descripción corta de lo que hace esta operación. |
| description | `string` | No | Se utiliza para definir una descripción más detallada del comportamiento de esta operación. |
| operationId | `string` | Si | Permite identificar la operación del API por lo que su valor debe ser único. |
| parameters | [Parameter Object \| Reference Object] | No | Lista de parámetros que puede ser aplicables a la operación. Se aplica para los métodos GET, POST, PUT, PATCH y DELETE y si se empleando para realizar filtrados. |
| requestBody | Request Body Object \| Reference Object | No | El cuerpo del mensaje solo será aplicable cuando se utilicen los métodos POST, PUT y PATCH. |
| responses | Responses Object | Si | Lista de posibles respuestas que retornará la operación. |

**Estructura de ejemplo**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 | /users:   get:     summary: Obtiene una lista de usuarios     operationId: retrieveUsers     responses:       '200':         description: Successful operation         content:           application/json:             schema:               type: array               items:                 $ref: '#/components/schemas/Users' /users/{usersId}:   get:     summary: Obtiene a un usuario     operationId: retrieveUser     parameters:       - name: id         in: path         description: Identificador del usuario         required: true         schema:           type: integer           format: int64     responses:       '200':         description: Successful operation         content:           application/json:             schema:               type: array               items:                 $ref: '#/components/schemas/User'   post:     summary: Registro a un usuario     operationId: createUser     requestBody:       content:         application/json:           schema:             $ref: '#/components/schemas/CreateUser'       required: true     responses:       '200':         description: Successful operation         content:           application/json:             schema:               type: array               items:                 $ref: '#/components/schemas/User' |
| --- | --- |

### Parameter Object[](03_OpenAPI%20Specification.md)

Describe los parámetros de la operación. Describe un único parámetro de operación. Un parámetro único se define mediante la combinación de un `name` e `in`(#parameter-in).

**Campos**

- 
- 
- 

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| name | `string` | Si | Los nombres de parámetros son **case sensitive**. Si el campo `in` tiene el valor `"path"`, el campo `name` debe de asociarse a lo definido en el path Si el campo `in` tiene el valor `"header"` y el campo `name` tiene valores como: `"Accept"`, `"Content-Type"` or `"Authorization"`, la definición de parámetros será ignorada.Para los demás casos el campo `name`corresponde al nombre del parámetro utilizado por el campo `in` property. |
| in | `string` | Si | Los posibles valores a asignar son: "query", "header" o "path". |
| description | `string` | Si | Breve descripción del parámetro |
| required | `boolean` | Si | Determina si el parametro es obligatorio. Si existen parámetros que tengan en el campo `in` el valor `"path"` entonces debe definirse como obligatorio y el valor ser `true`, de lo contrario se le asignará el valor por defecto que es `false`. |
| schema | Schema Object \| Reference Object | Si | El esquema que define el tipo utilizado para los parámetros. |

Adicionalmente se detalle brevemente sobre el uso de las ubicaciones asociadas al campo `in`:

- path - Se utiliza junto con Path, donde el valor del parámetro es realmente parte de la URL de la operación. Esto no incluye el host o la ruta base de la API. Por ejemplo, en `/users/{userId}`, el parámetro de ruta es `userId`.
- query - Parámetros que se añaden a la URL
- header - Cabeceras personalizadas que se esperan como parte de la solicitud

**Estructura de ejemplo**

**Header**

```
```

```
```

| 1 2 3 4 5 6 | name: UNICA-ServiceId in: header description: Identificador del servicio required: true schema:   type: string |
| --- | --- |

**Path**

```
```

```
```

| 1 2 3 4 5 6 | name: userId in: path description: Identificador del usuario. required: true schema:   type: string |
| --- | --- |

**Query**

```
```

```
```

| 1 2 3 4 5 6 | name: status in: query description: Estado del usuario required: false schema:   type: boolean |
| --- | --- |

### Request Body Object[](03_OpenAPI%20Specification.md)

Describe el cuerpo de la solicitud.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| description | `string` | No | Breve descripción del cuerpo de la solicitud. |
| content | Map[`string`, Media Type Object] | Si | Contenido del cuerpo de la solicitud basado en tipo de medio (application/json, application/xml, etc) |
| required | `boolean` | No | Determina si el cuerpo de la solicitud es requerido. Por defecto el valor es `false`. |

**Estructura de ejemplo**

**Request Body**

```
```

```
```

| 1 2 3 4 5 6 | description: Usuario para agregar al sistema content:   application/json:     schema:       $ref: '#/components/schemas/User' required: true |
| --- | --- |

### Media Type Object[](03_OpenAPI%20Specification.md)

Cada objeto de tipo de medio proporciona un esquema para el tipo de medio identificado por su clave.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| schema | Schema Object \| Reference Object | Si | El esquema que define el tipo utilizado para el cuerpo de la solicitud. |

**Estructura de ejemplo**

**Media Type**

```
```

```
```

| 1 2 3 | application/json:   schema:     $ref: '#/components/schemas/User' |
| --- | --- |

### Responses Object[](03_OpenAPI%20Specification.md)

Cada operación debe de tener definido al menos un código de respuesta y debería ser la respuesta para una llamada de operación exitosa

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| HTTP Status Code | Response Object \| Reference Object | Si | Se puede utilizar cualquier HTTP Status Code](#http-status-codes) como nombre de propiedad, pero sólo una propiedad por código para describir la respuesta esperada para ese código de estado HTTP. |

**Estructura de ejemplo**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | '200':   content:     application/json:       schema:         $ref: '#/components/schemas/User' '400':   content:     application/json:       schema:         $ref: '#/components/schemas/Error' |
| --- | --- |

### Response Object[](03_OpenAPI%20Specification.md)

Describe una única respuesta de una operación del API

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| description | `string` | Si | Breve descripción de la respuesta. |
| headers | Map[`string`, Header Object  \| Reference Object] | Si | Asigna un nombre de cabecera a su definición |
| content | Map[`string`, Media Type Object] | Si | Contenido de la respuesta del API basado en tipo de medio  (application/json, application/xml, etc). |

**Estructura de ejemplo**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | description: Successful operation content:   application/json:     schema:       type: array       items:         $ref: '#/components/schemas/User' headers:   UNICA-ServiceId:     description: 'If this API is used via a platform acting as a common entry point to different OBs, this identifier is used to route the request to the corresponding OB environment'     schema:       type: string |
| --- | --- |

### Header Object[](03_OpenAPI%20Specification.md)

Se utiliza la misma estructura que [Parameter Object](03_OpenAPI%20Specification.md) pero con los siguientes cambios:

- El campo `name` no debe ser especificado, ya que se está definiendo en `headers`.
- El campo `in` no debe de ser especificado, debido a que ya está implícito en `header`.

**Estructura de ejemplo**

```
```

```
```

| 1 2 3 | description: Identificador del servicio schema:   type: string |
| --- | --- |

### Tag Object[](03_OpenAPI%20Specification.md)

Se definen las etiquetas (tags) para agrupar las operaciones que serán visualizadas en la interfaz final. Se utiliza a nivel de [Operation Object](03_OpenAPI%20Specification.md).

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| name | `string` | Si | Nombre de la etiqueta. |
| description | `string` | No | Breve descripción para la etiqueta. |

**Estructura de ejemplo**

```
```

```
```

| 1 2 | name: users description: Operaciones relacionadas a los usuarios |
| --- | --- |

### Reference Object[](03_OpenAPI%20Specification.md)

Permite referenciar otros componentes dentro del API. 

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| $ref | `string` | Si | Referencia a utilizar. |

**NOTA:** Es importante utilizar las referencias para asociar a los esquemas, esto permite tener un documento más limpio a comparación de generar propiedades dentro del mismo esquema.

**Estructura de ejemplo**

```
```

```
```

| 1 | $ref: '#/components/schemas/User' |
| --- | --- |

### Schema Object[](03_OpenAPI%20Specification.md)

Define los tipos de datos de la entrada y salida del API, se puede utilizar [Data Type](03_OpenAPI%20Specification.md) de referencia. Las siguientes propiedades también forman parte de OAS.

- allOf
- oneOf
- anyOf
- items
- properties

Los esquemas también puede referenciarse utilizando [Reference Object](03_OpenAPI%20Specification.md). Esto permite que no se generen definiciones dentro del esquema sino externamente.

### Discriminator Object[](03_OpenAPI%20Specification.md)

Cuando los datos de una petición o respuesta requieren de manejar diveras estructuras de datos bajo el mismo objeto, se puede utilizar la propiedad `discriminator`. Esto permite al consumidor identificar los esquemas alternativos basados en el valor asociado a la propiedad indicada previamente.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| propertyName | `string` | Si | Nombre de la propiedad en la carga útil que contendrá el valor del discriminador. |

La propiedad `discriminator` sólo es aplicable cuando se utiliza una de las palabras clave como:

- `oneOf`
- `anyOf`
- `allOf`.

**Estructura de ejemplo**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | ConfigurationDiscType:   type: object   properties:     '@type':       type: string     oneOf:       - $ref: "#/components/schemas/MobileType"       - $ref: "#/components/schemas/LandlineType"     discriminator:       propertyName: '@type'     required:       - '@type' |
| --- | --- |

### Security Scheme Object[](03_OpenAPI%20Specification.md)

Permite definir que esquema de seguridad puede ser utilizado por las operaciones.

**Campos**

| Campo | Tipo | Aplica a | Requerido | Descripción |
| --- | --- | --- | --- | --- |
| type | `string` | Any | Si | El tipo de esquema de seguridad. Los valores válidos son: `apiKey`, `http`, `oauth2`, `openIdConnect`. |
| description | `string` | Any | No | Breve descripción para el esquema de seguridad |
| name | `string` | `apiKey` | Si | Nombre del parámetro que se va a utilizar. |
| in | `string` | `apiKey` | Si | Localización del API key. Los valores validos son: `query`, `header` o `cookie`. |
| scheme | `string` | `http` | Si | Nombre del esquema de autorización HTTP que se utilizará. Los valores validos son: `basic` y `bearer` |
| bearerFormat | `string` | `http` (`"bearer"`) | Si | Sirve como pista para que el cliente identifique cómo está formateado el token a enviar. Habitualmente los tokens suelen ser generados por un servidor de autorización, por lo que esta información es principalmente para fines de documentación. |
| flows | OAuth Flows Object | `oauth2` | Si | Contiene información de configuración para los tipos de flujo soportados. |
| openIdConnectUrl | `string` | `openIdConnect` | Si | URL de OpenId Connect para descubrir los valores de configuración de OAuth2. |

**Estructura de ejemplo**

**Basic Authentication**

```
```

```
```

| 1 2 | type: http scheme: basic |
| --- | --- |

**API Key**

```
```

```
```

| 1 2 3 | type: apiKey name: api_key in: header |
| --- | --- |

**JWT Bearer**

```
```

```
```

| 1 2 3 | type: http scheme: bearer bearerFormat: JWT |
| --- | --- |

**Client Credentials OAuth2**

```
```

```
```

| 1 2 3 4 5 6 7 8 | type: oauth2 flows:   implicit:     tokenUrl: https://example.com/api/oauth/token     refreshUrl: https://example.com/api/oauth/token     scopes:       write:users: modify users       read:users: read users |
| --- | --- |

### OAuth Flows Object[](03_OpenAPI%20Specification.md)

Configuración de los flujos OAuth soportados.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| implicit | OAuth Flow Object | No | Configuración de flujo implicito OAuth. |
| password | OAuth Flow Object | No | Configuración de flujo contraseña OAuth. |
| clientCredentials | OAuth Flow Object | No | Configuración de flujo credenciales OAuth. |
| authorizationCode | OAuth Flow Object | No | Configuración de flujo código OAuth. |

### OAuth Flow Object[](03_OpenAPI%20Specification.md)

Detalles de los flujos OAuth soportados.

**Campos**

| Campo | Tipo | Aplica a | Requerido | Descripción |
| --- | --- | --- | --- | --- |
| authorizationUrl | `string` | `oauth2` (`"implicit"`, `"authorizationCode"`) | Si | URL de autorización utilizado para este flujo. |
| tokenUrl | `string` | `oauth2` (`"password"`, `"clientCredentials"`, `"authorizationCode"`) | Si | URL del token que se utilizará para este flujo. |
| refreshUrl | `string` | `oauth2` | No | URL que se utilizará para obtener los tokens de actualización. |
| scopes | Map[`string`, `string`] | `oauth2` | Si | Disponible para el esquema de seguridad OAuth2. |

**Estructura de ejemplo**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | type: oauth2 flows:   implicit:     authorizationUrl: https://example.com/api/oauth/dialog     scopes:       write:users: modify users       read:users: read users   authorizationCode:     authorizationUrl: https://example.com/api/oauth/dialog     tokenUrl: https://example.com/api/oauth/token     scopes:       write:users: modify users       read:users: read users |
| --- | --- |

### Security Requirement Object[](03_OpenAPI%20Specification.md)

Esquemas de seguridad necesarios para autorizar las solicitudes.

**Campos**

| Campo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| {name} | [`string`] | Si | Cada nombre DEBE corresponder a un esquema de seguridad declarado en `securitySchemes` bajo el Components Object. Si el esquema de seguridad es del tipo `"oauth2"` o `"openIdConnect"`, el valor es una lista de nombres de ámbito necesarios para la ejecución. Para otros tipos de esquema de seguridad, el array debe estar vacío. |

**Estructura de ejemplo**

**Non-OAuth2 Security Requirement**

```
```

```
```

| 1 | api_key: [] |
| --- | --- |

**OAuth2 Security Requirement**

```
```

```
```

| 1 2 3 | users_auth: - write:users - read:users |
| --- | --- |

## Especificación[](03_OpenAPI%20Specification.md)

### Data Type[](03_OpenAPI%20Specification.md)

Los tipos de datos definidos para OAS son:

| Nombre común | Tipo | Formato | Descripción |
| --- | --- | --- | --- |
| integer | `integer` | `int32` | Con signo de 32 bits. |
| long | `integer` | `int64` | Con signo de 64 bits. |
| float | `number` | `float` | - |
| double | `number` | `double` | - |
| string | `string` | - | - |
| byte | `string` | `byte` | Caracteres codificados en base64. |
| binary | `string` | `binary` | Cualquier secuencia de octetos. |
| date | `string` | `date` | Formato a emplear `YYYY-MM-DD`. |
| dateTime | `string` | `date-time` | Formato a emplear `YYYY-MM-DDThh:mm:ssZ`. |
| password | `string` | `password` | Permite ocultar los parámetros de entrada. |
| boolean | `boolean` | - | - |
| array | `array` | - | Permite definir una lista de tipos de datos. |
| object | `object` | - | Permite definir la estructura de un objecto. |

La definición de los tipos de datos se hace a través de la propiedad `type` y para asignar formato es con la propiedad `format`, por ejemplo:

```
```

```
```

| 1 2 | type: string format: date-time |
| --- | --- |

Existen propiedades que solo pueden ser utilizadas en tipos de datos específicos:

#### Strings[](03_OpenAPI%20Specification.md)

Se puede utilizar expresiones regulares para que los valores coincidan con la sintaxis de la expresión definida. Se debe tener presente que el uso de expresiones regulares es `case-sensitive`, la manera de utilizarlo es mediante la propiedad `pattern`. Por ejemplo:

```
```

```
```

| 1 2 | type: string  pattern: '^\d{4}-\d{2}-\d{2}-\d{4}$' |
| --- | --- |

La expresión regular espera valores como '1234-12-34-5678'. Es necesario entender que los caracteres `^` y `$` hacen referencia al inicio y final de la cadena respectivamente por lo que se realizará una coincidencia exacta, en caso de no utilizar los caracteres la coincidencia se hará parcialmente.

Así mismo la propiedad `enum` permite definir los posibles valores que forman parte de la solicitud o modelo de datos. Por ejemplo:

```
```

```
```

| 1 2 | type: string  enum: [active, suspend, inactive] |
| --- | --- |

Al estar trabajando con YAML se puede definir de la siguiente manera:

```
```

```
```

| 1 2 3 4 5 | type: string  enum:     - active    - suspend    - inactive |
| --- | --- |

En caso de que se necesite reutilizar los valores en otros parámetros de operación o modelos de datos, se puede definir en la sección `components.schema` y hacer referencia utilizando `$ref`.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 | /users:   get:     summary: Obtiene una lista de usuarios     operationId: retrieveUsers     parameters:       - name: status         in: query         description: Estado de los usuarios         required: false         schema:           $ref: '#/components/schemas/Status'     responses:       '200':         description: Successful operation         ...  components:   schemas:     Status:       type: string       enum:         - active         - suspend         - inactive |
| --- | --- |

También se puede limitar el tamaño de los caracteres utilizando las propiedades `minLength` y `maxLength`. Por ejemplo:

```
```

```
```

| 1 2 3 | type: string minLength: 3 maxLength: 20 |
| --- | --- |

#### Numbers[](03_OpenAPI%20Specification.md)

Las propiedades `minimum` y `maximun` pueden ser aplicadas para `number` e `integer`, estas propiedades permiten limitar el rango de valores a tomar. Por ejemplo:

```
```

```
```

| 1 2 3 | type: integer minimum: 1 maximum: 20 |
| --- | --- |

### HTTP Status Codes[](03_OpenAPI%20Specification.md)

Para el manejo de los estatus HTTP que responden las API's, estos deberán respetar el estándar establecido por lo establecido por el IANA.

| Código | Definición | Descripción |
| --- | --- | --- |
| 2xx* | Success | Esta clase de código de estado indica que la solicitud del cliente fue recibida, entendida y aceptada satisfactoriamente. |
| 4xx* | Client Error | El código de estado de la clase 4xx está destinado a los casos en los que el cliente parece haber cometido un error. Estos códigos de estado son aplicables a cualquier método de solicitud. |
| 5xx* | Server Error | Los códigos de estado de respuesta que comienzan con el dígito "5" indican casos en los que el servidor sabe que se ha equivocado o que no puede realizar la solicitud. |

**xx se refiere a los números comprendidos del 1 al 99.**

#### 2xx Success[](03_OpenAPI%20Specification.md)

| Código | Definición | Descripción |
| --- | --- | --- |
| 200 | OK | Respuesta estándar para solicitudes HTTP exitosas. La respuesta real dependerá del método de solicitud utilizado. |
| 201 | Created | La solicitud se ha cumplido y dio como resultado la creación de un nuevo recurso. |
| 204 | No Content | El servidor procesó correctamente la solicitud, pero no devuelve ningún contenido. |

#### 4xx Client Errors[](03_OpenAPI%20Specification.md)

| Código | Definición | Descripción |
| --- | --- | --- |
| 400 | Bad Request | La solicitud no pudo ser entendida por el servidor debido a una sintaxis mal formada. El cliente no debe repetir la solicitud sin modificaciones. |
| 401 | Unauthorized | Código de respuesta para un token de autenticación inválido o perdido. |
| 403 | Forbidden | La solicitud fue una solicitud legal, pero el servidor se niega a responder. Código de error para el usuario no autorizado para realizar la operación o el recurso no está disponible por algún motivo. |
| 404 | Not Found | El servidor no ha encontrado nada que coincida con el URI de solicitud. No se indica si la condición es temporal o permanente. Se usa cuando no se encuentra el recurso solicitado, si no existe o si hubo un 401 o un 403 que, por razones de seguridad, el servicio desea enmascarar. |

#### 5xx Server Error[](03_OpenAPI%20Specification.md)

| Código | Definición | Descripción |
| --- | --- | --- |
| 500 | Internal Server Error | El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. |
| 503 | Service Unavailable | El servidor actualmente no puede manejar la solicitud debido a una sobrecarga temporal o mantenimiento del servidor. La implicación es que esta es una condición temporal que se aliviará después de un poco de retraso. |

### Media Types[](03_OpenAPI%20Specification.md)

Las definiciones de los tipos de medios se divide en varios recursos. Algunos tipos de medios son:

```
```

```
```

| 1 2 3 4 5 6 7 8 | application/json   application/xml   application/x-www-form-urlencoded   multipart/form-data   text/plain; charset=utf-8   text/html   application/pdf   image/png |
| --- | --- |

Existen escenarios en donde se requiere utilizar tipos de medios especificos asociados a un "vendor" en especifico, los cuales requieren la siguiente caracteristica `.vnd`.

```
```

```
```

| 1 2 3 4 5 6 | application/vnd.mycompany.myapp.v2+json   application/vnd.ms-excel   application/vnd.openstreetmap.data+xml   application/vnd.github-issue.text+json   application/vnd.github.v3.diff   image/vnd.djvu |
| --- | --- |
