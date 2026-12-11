---
title: "RESTful API"
module: "Gobierno de API"
source_html: "22.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# RESTful API

REST es el acrónimo para **RE**presentational **S**tate **T**ransfer. Es un estilo de arquitectura para sistemas distribuidos de datos hipermedia y fue presentado por Roy Fielding en el año 2000. REST es un estilo arquitectónico en el que los datos y funcionalidades son considerados como recursos y son accedidos usando URIs (Uniform Resource Identifiers).

## Principios REST[](22_RESTful%20API.md)

Como marco referencial para la definición de las APIs nos basaremos en los principios que establece RESTful API ([https://restfulapi.net](https://restfulapi.net/)), que son seis:

1. 

Cliente-Servidor

Las responsabilidades de la interfaz de usuario están separadas de las características del almacenamiento de datos. Se busca mejorar la portabilidad de la interfaz de usuario a través de diferentes plataformas y mejorar la escalabilidad simplificando los componentes del servidor.

2. 

Comunicación sin estado

Cada petición al servidor contiene toda la información necesaria para su procesamiento, y no debe tomar ventaja de información almacenada en el contexto del lado del servidor. El estado de la sesión es en su totalidad conservada por el cliente.

3. 

Cacheable

Este principio requiere que los datos dentro de un response correspondiente a petición sea implícita o explícitamente etiquetadas como cacheable o non-cacheable. En REST, el caching deberá ser aplicado a un recurso cuando aplica y entonces estos recursos DEBEN ser declarados cacheable por sí mismos. El caching puede ser implementado en el servidor o de lado del cliente.

4. 

Interfaz uniforme

Consiste en aplicar el principio de generalidad de ingeniería del software a la interfaz de un componente. Con la finalidad de obtener una interfaz uniforme se necesitan múltiples restricciones de arquitectura para guiar el comportamiento de los componentes. REST está definido por cuatro restricciones de interfaz: identificación de recursos, manipulación de recursos a través de representaciones, mensajes auto descriptivos, e hipermedia como la máquina de estado de la aplicación.

5. 

Sistema por capas

REST permite que se use una arquitectura compuesta de una jerarquía de capas restringida por el comportamiento del componente, en donde, cada componente no puede ver más allá de su capa inmediata con la que interactúa.

6. 

Código bajo demanda (opcional)

REST permite que la funcionalidad del cliente pueda ser extendida descargando y ejecutando código en forma de applets o scripts. Esto simplifica los clientes reduciendo el número de características requeridas a ser pre-implementadas.

## Recursos[](22_RESTful%20API.md)

La clave de la abstracción de la información en REST es un recurso. Cualquier información que pueda ser identificable puede ser un recurso: un documento o imagen, un servicio temporal, una colección de otros recursos, un objeto no virtual (e.g. una persona) entre otros. Adicionalmente, tenemos que tener en cuenta los siguientes aspectos sobre los recursos:

- Los recursos están desacoplados de su representación. Es decir, su contenido puede ser accedido en una variedad de formatos, tales como HTML, XML, texto plano, PDF, JSON, etc. 

- Un verdadero API RESTful se debería representar como hipertexto. Cada unidad de información porta una dirección, ya sea de forma explícita (e.g. enlaces e identificadores de atributos) o implícitas (e.g. derivado de la definición del tipo de medio y la estructura de representación).

## Identificar Modelo de objetos[](22_RESTful%20API.md)

El primer paso en el diseño de aplicaciones basadas en API REST es identificar los objetos a los cuales presentaremos como recursos.
Por ejemplo, en una aplicación sobre redes, el modelado de objetos es bastante sencillo. Podemos tener muchas cosas como dispositivos, entidades administradas, routers, módems, etc. Por simplicidad, consideremos los siguientes dos recursos:

- Dispositivos
- Configuraciones

Aquí, una “configuración” es un sub-recurso de un recurso denominado “dispositivo”. Y un dispositivo puede tener muchas opciones de configuración. Es importante observar que ambos objetos/recursos en el modelo puede tener un identificador único, el cuál es la propiedad entera id.

## URIs[](22_RESTful%20API.md)

Una vez que el modelo esté listo, es tiempo de decidir sobre las URI de los recursos. En este paso, mientras se diseña los URI de recursos es importante centrarse en la relación que existe entre los recursos y sus sub-recursos. Estos URIs de recursos son endpoints para servicios RESTful.
En nuestra aplicación, un dispositivo es un recurso de alto nivel. Y configuración es un subrecurso pertenecientes al dispositivo. Un ejemplo de esta relación la tenemos en las siguientes URIs.

- /devices
- /devices/{id}
- /configurations
- /configurations/{id}
- /devices/{id}/configurations
- /devices/{id}/configurations/{id}

Es importante observar que las URIs no usan verbos u operaciones. Por lo tanto, es crucial evitar incluir verbo alguno en las URIs y estas deberían contener solo sustantivos.

La URI de una API en API Management tendrá la siguiente estructura general:

{http|https}://<hostname>{:<port<}/;<basepath>/vx/<resource>{/identifier}{/sub-resource}{/identifier}

{http|https}: protocolo a utilizar dentro de una red segura. Lo usual puede ser http, pero la recomendación general es usar https.

<hostname>{:<port>}: El host y el puerto que expone nuestro api. Para nuestro caso, el host está asociado a la instancia de Azure API Management (una por cada ambiente), y son las siguientes:
- Desarrollo: apimngr-genesis-dev.azure-api.net
- Certificación: apimngr-genesis-cert.azure-api.net
- Producción: apimngr-genesis-prod.azure-api.net

<basepath>: Estará representado por el nombre de la API desplegada, según la taxonomía definida. Ejemplo:
api-ne-customerinformation-customer-op

vx: Se utilizará para identificar la versión mayor de la API. La primera versión de una API deberá ser: v1.

<resource>: Nombre del recurso. Por coherencia se deberán usar solo sustantivos en inglés y dependiendo de si el recurso hace referencia a una sola instancia del mismo (en singular) o si hace referencia a una colección de dicho recurso (en plural).
identifier: Identificador único de un elemento dentro de la colección del recurso.
Restricciones:

- Limitar en lo posible el URI del recurso a no ir más allá de dos niveles de recursos. Ejemplo:   /recurso/identificador/subrecurso/identificador
- Los campos o parámetros deberán estar en inglés.
- El uso de parámetros de tipo query (query parameters) solo debe usarse con fines de filtrado o búsquedas.

Buenos ejemplos de URIs:

- Lista de clientes:

**GET** [http://example.com/basepath/api/v1/customers](http://example.com/basepath/api/v1/customers)

- Filtrado en una consulta (utilizar query parameters):

**GET** [http://example.com/basepath/api/v1/customers?year=2011&sort=desc](http://example.com/basepath/api/v1/customers?year=2011&sort=desc)

**GET** [http://example.com/basepath/api/v1/customers?topic=economy&year=2020](http://example.com/basepath/api/v1/customers?topic=economy&year=2020)

- Consultar un solo cliente:

**GET** [http://example.com/basepath/api/v1/customers/1234](http://example.com/basepath/api/v1/customers/1234)

- Consultar todas las órdenes de un cliente:

**GET** [http://example.com/basepath/api/v1/customers/1234/orders](http://example.com/basepath/api/v1/customers/1234/orders)

- Especificar campos opcionales de un recurso, en una lista separada por comas:

**GET** [http://example.com/basepath/api/v1/customers/1234?fields=title,subtitle,date](http://example.com/basepath/api/v1/customers/1234?fields=title,subtitle,date)

- Agregar una nueva orden a un cliente en particular:

**POST** [http://example.com/basepath/api/v1/customers/1234/orders](http://example.com/basepath/api/v1/customers/1234/orders)

Ejemplos de URIs erróneos:

- El recurso es en un sustantivo, pero se está definido en singular, cuando debería ser en plural, debido a que se hace referencia a una sola instancia (1234) de dicho recurso customers:

**GET** [http://example.com/basepath/api/v1/customer/1234](http://example.com/basepath/api/v1/customer/1234)

- Se utilizan verbos en la URI:

**POST** [http://example.com/basepath/api/v1/customers/1234/create](http://example.com/basepath/api/v1/customers/1234/create)

- Filtros fuera de la sección de query parameters:

**GET** [http://example.com/basepath/api/v1/customers/2011/desc](http://example.com/basepath/api/v1/customers/2011/desc)

## Representación de los recursos en RESTful[](22_RESTful%20API.md)

Como los recursos están desacoplados de su representación, estos pueden estar disponibles en varios formatos, como: HTML, XML, texto plano, PDF, JPEG, JSON, entre otros. Es necesario indicar la metadata adecuada para el tratamiento correcto del recurso. En general, el formato más común en los proyectos con Arquitectura Digital (AD) será JSON en cualquiera de sus dos formas posibles:

- application/json (En peticiones síncronas o no reactivas)
- application/x-ndjson (En peticiones reactivas) 

### Colección de recursos[](22_RESTful%20API.md)

Cuando se retorne una colección de recursos, esta solo debe incluir la información más importante acerca del recurso. El objetivo es mantener pequeño el tamaño de la carga de datos, y de esta manera mejorar el rendimiento de las APIs REST. Una forma de disminuir esta carga de datos es mediante el uso de hipermedia. Por ejemplo:

- Respuestas no reactivas
    - Devices

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 | {     "href": "/devices",     "metadata": {         "resultset": {             "count": 2,             "offset": 0,             "limit": 20         }     },     "results": [{             "href": "/devices/12345",             "id": "12345",             "deviceFamily": "apple-es",             "OSVersion": "10.3R2.11",             "platform": "SRX100B",             "serialNumber": "32423457",             "connectionStatus": "up",             "ipAddr": "192.168.21.9",             "name": "apple-srx_200",             "status": "active"         },         {             "href": "/devices/556677",             "id": "556677",             "deviceFamily": "apple-es",             "OSVersion": "10.3R2.11",             "platform": "SRX100B",             "serialNumber": "6453534",             "connectionStatus": "up",             "ipAddr": "192.168.20.23",             "name": "apple-srx_200",             "status": "active"         }     ] } |
| --- | --- |

- Configurations

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 | {     "href": "/configurations",     "metadata": {         "resultset": {             "count": 20,             "offset": 0,             "limit": 20         }     },     "results": [{             "href": "/configurations/42342",             "id": "42342"         },         {             "href": "/configurations/675675",             "id": "42342"         }         ...         ...     ] } |
| --- | --- |

- Respuestas reactivas
    - Devices

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | {     "href": "/devices/12345",     "id": "12345",     "deviceFamily": "apple-es",     "OSVersion": "10.3R2.11",     "platform": "SRX100B",     "serialNumber": "32423457",     "connectionStatus": "up",     "ipAddr": "192.168.21.9",     "name": "apple-srx_200",     "status": "active" }  {     "href": "/devices/556677",     "id": "556677",     "deviceFamily": "apple-es",     "OSVersion": "10.3R2.11",     "platform": "SRX100B",     "serialNumber": "6453534",     "connectionStatus": "up",     "ipAddr": "192.168.20.23",     "name": "apple-srx_200",     "status": "active" } |
| --- | --- |

- Configurations

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | {     "href": "/configurations/42342",     "id": "42342" }  {     "href": "/configurations/675675",     "id": "42342" }   ...   ... |
| --- | --- |

En aquellos escenarios en el que se tiene un subconjunto de una colección principal que está relacionada a un recurso, entonces no se creará una representación diferente a la colección primaria. En estos casos se utilizará los mismos campos de presentación que la colección principal. Por ejemplo:
- Respuestas no reactivas

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 | {     "href": "/devices/12345/configurations",     "metadata": {         "resultset": {             "count": 2,             "offset": 0,             "limit": 20         }     },     "results": [{             "href": "/devices/12345/configurations/53324",             "id": "53324",             "links": [{                 "rel": "detail",                 "href": "/configurations/53324"             }]         },         {             "href": "/devices/12345/configurations/333443",             "id": "333443",             "links": [{                 "rel": "detail",                 "href": "/configurations/333443"             }]         }     ] } |
| --- | --- |

- Respuestas reactivas

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 | {     "href": "/devices/12345/configurations/53324",     "id": "53324",     "links": [{         "rel": "detail",         "href": "/configurations/53324"     }] }  {     "href": "/devices/12345/configurations/333443",     "id": "333443",     "links": [{         "rel": "detail",         "href": "/configurations/333443"     }] } |
| --- | --- |

En el ejemplo se puede ver que tener dos enlaces es esencial, ya que se puede proporcionar de manera más exclusiva el acceso a una configuración específica de un dispositivo y tener la capacidad de enmascarar campos (si el diseño lo requiere), que no serán visibles en una colección secundaria.

### Paginación[](22_RESTful%20API.md)

En los casos que se requiera retornar los datos paginados, se deberá mostrar un offset y el número de elementos a devolver. Esto aplica solo para peticiones no reactivas. Por ejemplo:

**GET** /users?limit=100&offset=200

- **offset**=200 significa: "salta los primeros 200 registros" 
- **limit**= 100 significa: "retorna un máximo de 100 registros"

En el cuerpo del mensaje del response se incluirá una sección de metadata para indicar el límite de registros disponibles (count), así como los valores de offset y limit indicados. Por ejemplo:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | {     "metadata": {         "resultset": {             "count": 227,             "offset": 0,             "limit": 25         }     },     "results": [] } |
| --- | --- |

En caso se espere una colección muy grande, pero solo se desea un subconjunto de elementos de la colección, se pueden usar parámetros que limiten y apliquen este filtro. Por ejemplo:

**GET** /users?startIndex=0&limit=20

- **startIndex**=0 significa: "Toma desde el valor de registro indexado (0)"
- **limit**= 20 significa: "retorna un máximo de 20 registros"

### Recurso Unico[](22_RESTful%20API.md)

Al contrario de una colección, en el caso de obtener la información de un único recurso se debe incluir la lista completa de enlaces para sub-recursos y otras operaciones soportadas. Esto hará que el API REST sea guiado por HATEOAS. Por ejemplo:
- Devices

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 | {     "@type": "Device",     "href": "/devices/12345",     "id": "12345",     "deviceFamily": "apple-es",     "OSVersion": "10.3R2.11",     "platform": "SRX100B",     "serialNumber": "32423457",     "connectionStatus": "up",     "ipAddr": "192.168.21.9",     "name": "apple-srx_200",     "status": "active",     "configurations": [{         "href": "/configurations/42342",         "id": "42342"     }, {         "href": "/configurations/675675",         "id": "675675"     }],     "methods": [{         "href": "/devices/12345/exec-rpc",         "rel": "rpc"     }, {         "href": "/devices/12345/synch-config",         "rel": "synch device configuration"     }] } |
| --- | --- |

- Configurations

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | {     "@type": "Configuration",     "href": "/configurations/42342",     "content": "DATA...",     "status": "active",     "links": [{         "rel": "raw configuration content",         "href": "/configurations/42342/raw"     }] } |
| --- | --- |

Cuando se tiene que representar a un sub-recurso específico asociado a un recurso, entonces se recurre a una representación similar del recurso en su colección principal y adicionalmente se puede enmascarar algunos campos. A esta representación del sub-recurso también de agregaría un enlace a su presentación primaria. Por ejemplo:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | {     "href": "/devices/12345/configurations/11223344",     "content": "DATA...",     "status": "active",     "links": [{             "rel": "raw configuration content",             "href": "/configurations/11223344/raw"         },         {             "rel": "detail",             "href": "/configurations/11223344"         }     ] } |
| --- | --- |

### Formato de fecha[](22_RESTful%20API.md)

Usar ISO 8601, en UTC.

Para solo fechas, el formato debe ser 2021-01-27.

Para fechas completas, el formato debe ser: 2016-01-27T10:00:00Z

## Operaciones sobre recursos RESTful[](22_RESTful%20API.md)

Es importante aclarar que REST y HTTP no son lo mismo. Por más que las personas comparen REST con la Web (HTTP).

En REST se actúa sobre los recursos utilizando un conjunto de operaciones simples y bien definidas. El intercambio entre clientes y servidores de la representación de los recursos se realiza mediante una interfaz y protocolo estandarizado, usualmente HTTP.

En Arquitectura Digital (AD) se estandarizará el uso de los verbos HTTP (GET, POST, PUT, DELETE, PATCH) para operar sobre las colecciones y elementos de un recurso.

## 6.1. Consulta[](22_RESTful%20API.md)

El verbo HTTP establecido es GET. Unos ejemplos de su uso serían:

- **HTTP GET** /devices
- **HTTP GET** /configurations
- **HTTP GET** /devices?startIndex=0&size=20
- **HTTP GET** /configurations?startIndex=0&size=20
- **HTTP GET** /devices/{id}/configurations
- **HTTP GET** /devices/{id}
- **HTTP GET** /configurations/{id}
- **HTTP GET** /devices/{id}/configurations/{id}

Es importante considerar que cuando se construyan APIs RESTful para consultas, estas deben estar representadas por una lista de enlaces con información resumida, no por arreglos con la representación del recurso original porque la consulta no es un substituto para la identificación de recursos.

Considerar que en aquellos casos en los que se quiera evitar la exposición de datos sensibles en la URI, se deberá recurrir al uso del método HTTP POST para enviar esta información en el BODY de la petición. Por ejemplo:

**POST** /oauth2/v1/refreshtoken HTTP/1.1

Host: example.com

Content-Type: application/json

```
```

```
```

| 1 2 3 | {     "refresh_token": "AAKsBDm0fztZ5bZ93QdETfeV0tmVkDEtSi" } |
| --- | --- |

En las consultas exitosas el estado HTTP a devolver debería ser 200 (OK) con el correspondiente mensaje en el body de la respuesta.

### Creación[](22_RESTful%20API.md)

La creación de un recurso no es una operación idempotente ni en el protocolo HTTP – POST tampoco es idempotente. Así que se usará POST. 

**HTTP POST** /devices

**HTTP POST** /configurations

Adicionalmente, se debe tomar en cuenta que la solicitud no contendrá ningún atributo id, dejando esta responsabilidad al servidor.

HTTP/1.1 201 Created  

Content-Type: application/json

Location: [http://example.com/network-app/configurations/678678](http://example.com/network-app/configurations/678678)

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | {     "href": "/configurations/678678",     "content": "DATA...",     "status": "active",     "links": [{         "rel": "raw configuration content",         "href": "/configurations/678678/raw"     }] } |
| --- | --- |

En las creaciones exitosas, el estado HTTP a devolver podría ser:

- 201 (Created), con el correspondiente mensaje en el body de la respuesta que incluye el ID del recurso
- 202 (Accepted), en caso la operación haya sido pospuesta o encolada (operación asíncrona)

### Actualización[](22_RESTful%20API.md)

Las operaciones de actualización son idempotentes en HTTP y para ello están los métodos PUT y PATCH. La diferencia entre ambos métodos es que el método PUT se recomienda para modificación del estado del recurso en su totalidad, en cambio PATCH se deberá utilizar para indicar cambios parciales en el recurso.

**HTTP PUT** /devices/{id}

**HTTP PATCH** /configurations/{id}

HTTP/1.1 200 OK

Content-Type: application/json

```
```

```
```

| 1 2 3 4 5 6 7 8 9 | {     "href": "/configurations/678678",     "content": "DATA...",     "status": "active",     "links": [{         "rel": "raw configuration content",         "href": "/configurations/678678/raw"     }] } |
| --- | --- |

Con respecto al estado HTTP a retornar se debe tomar en cuenta tres opciones:

- 200 (OK) cuando durante la actualización se desea retornar la representación del recurso actualizado.
- 204 (No Content) al finalizar la actualización no se desea retornar el recurso actualizado en el body de la respuesta.
- 202 (Accepted), en caso la operación haya sido pospuesta o encolada (operación asíncrona)

6.4. Eliminación

La eliminación como operación de borrado del recurso debería responder:

-HTTP 202 (Accepted) en caso que la operación haya sido pospuesta o encolada (operación asíncrona). 

Para una petición síncrona la respuesta sería:

- 200 (OK), si retorna el recurso eliminado
- 204 (No Content) si el recurso eliminado no se retorna como parte del body de la respuesta.

- **HTTP DELETE** /devices/{id}
- **HTTP DELETE** /configurations/{id}
- 

## Cabeceras HTTP[](22_RESTful%20API.md)

Las cabeceras que se utilizarán para las operaciones definidas en el artefacto OpenAPI son las siguientes:

### Petición (Request)[](22_RESTful%20API.md)

Propiedad | Tipo | Requerido | Descripción
|:---:|:---:|:---:|---|
| UNICA-ServiceId | `string` | Si | El valor de este elemento debe ser un identificador único de cada ejecución dentro del contexto de la aplicación consumidora. En cada petición la aplicación consumidora debe generar e informar este valor que deberá ser devuelto en la respuesta con el fin de correlacionar los mensajes de petición y respuesta. A diferencia del elemento PID, donde su valor puede ser compartido entre distintas ejecuciones, el valor de este elemento no pude ser compartido entre ejecuciones, aunque se trate de peticiones al mismo servicio. Patrón: “[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}” |
| UNICA-Application | `string` | Si | Identificación del sistema que origina la petición. |
| UNICA-PID | `string` | Si | El valor de este elemento debe ser un identificador único del flujo de ejecución para cubrir funcionalmente las interacciones que se puedan necesitar para completar un proceso o subproceso de negocio, permitiendo al consumidor asociar ejecuciones a varios servicios dentro de la misma unidad funcional. El valor de este elemento deberá ser retornado en la respuesta con el fin de correlacionar los mensajes de petición y respuesta asociados a determinado nivel de agrupación. Por ejemplo, si para realizar alguna tramitación es necesario ejecutar varias operaciones, la aplicación consumidora generará un identificador único que mantendrá vivo en su contexto y que será común en las invocaciones a los servicios implicados. Patrón: “[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}” |
| UNICA-User | `string` | Si | Identificador del usuario del sistema y/o subsistema que inicia la petición |
| Authorization| `string` | No | Incluye la prueba de acceso (usando el modelo de seguridad OAuth2.0) para garantizar que el consumidor tenga privilegios para acceder al recurso. |

Es importante considerar que la cabecera Authorization debe ser considerada solo en apis que serán desplegadas en API Management y no aplicarlo en API's de OAuth. 

### Respuesta (Response)[](22_RESTful%20API.md)

Propiedad | Tipo | Requerido | Descripción
|:---:|:---:|:---:|---|
| UNICA-ServiceId | `string` | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes a nivel de ejecución |
| UNICA-PID | `string` | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes. |
