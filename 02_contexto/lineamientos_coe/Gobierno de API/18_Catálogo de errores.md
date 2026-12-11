---
title: "Catálogo de errores"
module: "Gobierno de API"
source_html: "18.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Catálogo de errores

En el catálogo de errores se definen las directrices para diseñar, desarrollar y nutrir con información a una entidad centralizada con todos los errores que interactúan en la arquitectura, los cuales deben ser recopilados para luego ser utilizados por todos los elementos del sistema que lo requieran de manera de tener una organización de los errores posibles en la arquitectura y así facilitar la realización de las posibles soluciones de una manera más rápida y eficiente. La estructura de respuesta mediante el catálogo de errores es la siguiente:

## Nomenclatura[](18_Cat%C3%A1logo%20de%20errores.md)

Para mantener un estandar en los errores se ha definido una nomenclatura que ayuda a clasificar cada error, la cuál contempla la siguiente estructura:

![api-nomenclature-error](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/guideline/api-nomenclature-error.png)

**Prefijo del tipo de error**:
Representa las abreviaturas para la clasificación de los tipos de error. Estos pueden ser: 

- POL: Politica 
- SVC: Cliente 
- SEC: Seguridad 
- SVR: Servidor. 

**Numeración del error**:
Código numérico progresivo para identificar a los errores. 

## Formato del mensaje de respuesta[](18_Cat%C3%A1logo%20de%20errores.md)

Siguiendo el estándar TOpen-APIS de Telefónica el cuerpo del mensaje de respuesta contempla el siguiente formato: 

| Propiedad | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| exceptionId | String | Sí | Identificador de la excepción. Es la concatenación de la clasificación del error del cliente más un valor entero que identifica de manera única el error dentro de cada categoría. |
| exceptionText | String | Sí | Descripción del error asociado que puede incluir algunas variables específicas. |
| moreInfo | String | No | Información adicional sobre el error y preferiblemente una URI donde se puede encontrar información más completa sobre el error. |
| userMessage | String | No | Mensaje destinado a ser mostrado al usuario de la aplicación que implementa la llamada del API. |

Un ejemplo del mensaje en JSON es el siguiente: 

```
```

```
```

| 1 2 3 4 5 6 | {      "exceptionId": "SVR1003",      "userMessage": "There was a problem in the Service Providers network that prevented carry out the request",      "exceptionText": "Not Implemented Operation",      "moreInfo": "Sin descripcion configurada." } |
| --- | --- |

## Tabla de errores[](18_Cat%C3%A1logo%20de%20errores.md)

### Errores de Cliente[](18_Cat%C3%A1logo%20de%20errores.md)

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SVC0001 | Generic Client Error | API Generic wildcard fault response | “Generic Client Error: %1”, %1 - additional info | 400 BAD REQUEST |
| SVC0003 | Invalid Input Value with a list of valid values | API Request with an element or attribute value not conforming to Swagger definitions or to a list of allowed Query Parameter values, because the element or attribute value belongs to an enumerated list of possible values. API Request with an element or attribute value not conforming to Swagger definitions or to a list of allowed Query Parameter values, because the element or attribute value belongs to an enumerated list of possible values. | “Invalid parameter value: %1. Possible values are: %2”, %1 Element/Attribute name, %2 - List of valid values | 400 BAD REQUEST |
| SVC0004 | Invalid Request URI | Requested API port or resource does not exist. | Invalid Request URI | 404 NOT FOUND |
| SVC0005 | Duplicated correlator | Correlator specified in a request message is invalid because it already exists. | “Correlator %1 specified in field %2 is a duplicate”, %1 Correlator, %2 - Field | 409 CONFLICT |
| SVC1000 | Missing Mandatory Parameter | API Request without mandatory field. | “Missing mandatory parameter: %1”, %1 Element/Attribute name | 400 BAD REQUEST |
| SVC1001 | Invalid Parameter | API Request with an element not conforming to Swagger definitions or to a list of allowed Query Parameters. | “Invalid parameter: %1”, %1 Element/Attribute name | 400 BAD REQUEST |
| SVC1003 | Invalid Requested Operation | Requested Operation does not exist | Requested HTTP Method Operation does not exist | 405 METHOD NOT ALLOWED |
| SVC1004 | Deprecated API version | API error response for requests over a deprecated version of the API. | “Requested version of API is deprecated. Use %1”, %1 - Supported versions of API | 400 BAD REQUEST |
| SVC1006 | Non Existent Resource ID | Reference to a resource identifier which does not exist in the collection/repository referred (e.g.: invalid Id) | “Resource %1 does not exist”, %1 Resource Identifier | 404 NOT FOUND |
| SVC1011 | Invalid parameter length | Request is indicating a parameter which overcomes length limit established by the service. | “Invalid %1 length. Length should be less than %2 characters”, %1 - Parameter %2 Parameter Maximum | 400 BAD REQUEST |
| SVC1013 | Non Allowed Operation | Operation syntax is right, but it does not fulfil the conditions (permissions,...) of the scenario or service. | “%1 Operation is not allowed: %2”, %1 Operation, %2 - Details | 403 FORBIDDEN |
| SVC1020 | Expected parameter missing | API error response for requests with the absence of some expected parameter. I.e.: a parameter that is needed in certain use case, even when the parameter is optional in Swagger | “Needed parameter was not found. %1”, %1 element/attribute name | 400 BAD REQUEST |
| SVC1021 | Wrong or unsupported parameter value | API Request with an element or attribute value in the body which is not valid in the body (not supported by the service logic, out of range, etc.). The value is valid according to Swagger but service logic does not support/allow it. | “Invalid parameter value: %1. Supported values are %2”, %1 Element/Attribute name, %2 - Supported values (inclusion of this information is optional) | 400 BAD REQUEST |
| SVC1023 | Content not well formed | The body of a REST request is not correctly formed, i.e.: the JSON body is not well formed | Parser Error: JSON content not well formed | 400 BAD REQUEST |
| SVC1024 | Repeated query parameter | API Request with a repeated query parameter | “Repeated query parameter: %1”, %1 name of the repeated query parameter | 400 BAD REQUEST |
| SVC3700 | Restart device request failed | The restart request failed and it was not possible to signal a restart command to the device | Restart device request failed when attempting it: %1.%1- additional info | 400 BAD REQUEST |
| SVC10653 | Unknown status in request | Indicated value for status in query parameter is not known for the application | “Status value set invalid %1. Possible values are: %2”, %1 status in query parameter %2 ? List of valid values | 400 BAD REQUEST |
| SVC10654 | Invalid date definition in request | Indicated value for endOrderDate and startOrderDate or endCompletionDate and startCompletionDate or other start/end date pairs is not valid (start must be prior to end) | Indicated combination for endDate and startDate is not valid | 400 BAD REQUEST |
| SVC10655 | Unknown substatus in request | Indicated value for substatus in query parameter is not known for the application | “subStatus value set invalid %1. Possible values are: %2”, %1 status in query parameter, %2 ? List of valid values | 400 BAD REQUEST |

### Errores de Servidor[](18_Cat%C3%A1logo%20de%20errores.md)

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SVR1000 | Generic Server Fault | There was a problem in the Service Providers network that prevented to carry out the request. | 'Generic Server Error: %1', %1 - Details | 500 INTERNAL SERVER ERROR |
| SVR1003 | Not Implemented Operation | There was a problem in the Service Providers network that prevented to carry out the request. | 'Requested Operation is not implemented: %1', %1 - HTTP method | 501 NOT IMPLEMENTED |
| SVR1006 | Service Unavailable | There was a problem in Server side, unable to handle the request due to a temporary overloading or maintenance of the server. | Service temporarily unavailable: system overloaded | 503 SERVICE UNAVAILABLE |
| SVR1008 | Timeout processing request | There was a timeout in the server side while processing the request. | 'Timeout processing request[:%s]', [:%s] is optional %s - a string with more details about the timeout cause | 504 GATEWAY TIMEOUT |

### Errores de Seguridad[](18_Cat%C3%A1logo%20de%20errores.md)

| exceptionId | userMessage | moreInfo | exceptionText | HTTP Status |
| --- | --- | --- | --- | --- |
| SEC1001 | This response means "unauthenticated" | Although the HTTP standard specifies "unauthorized", semantically this response means "unauthenticated". That is, the client must authenticate itself to get the requested response. | The client must authenticate itself to get the requested response | 401 Unauthorized |
| SEC1008 | Invalid Security Header | Request has invalid security parameters present in message header. | “Invalid Security Header: %1”, %1- details | 401 Unauthorized |

## Manejo de los estatus HTTP[](18_Cat%C3%A1logo%20de%20errores.md)

Para el manejo de los estatus HTTP se deberán respetar el estándar establecido por lo establecido por el IANA. En este documento haremos una breve descripción de los más relevantes para su uso en el manejo de errores y respuestas satisfactorias de parte de los microservicios.

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 2xx* | Success | Esta clase de código de estado indica que la solicitud del cliente fue recibida, entendida y aceptada satisfactoriamente. |
| 4xx* | Client Error | El código de estado de la clase 4xx está destinado a los casos en los que el cliente parece haber cometido un error. Estos códigos de estado son aplicables a cualquier método de solicitud. |
| 5xx* | Server Error | Los códigos de estado de respuesta que comienzan con el dígito "5" indican casos en los que el servidor sabe que se ha equivocado o que no puede realizar la solicitud. |

- xx se refiere a los números comprendidos del 1 al 99. 

### 2xx Success[](18_Cat%C3%A1logo%20de%20errores.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 200 | OK | Respuesta estándar para solicitudes HTTP exitosas. La respuesta real dependerá del método de solicitud utilizado. |
| 201 | Created | La solicitud se ha cumplido y dio como resultado la creación de un nuevo recurso. |
| 204 | No Content | El servidor procesó correctamente la solicitud, pero no devuelve ningún contenido. |

### 4xx Client errors[](18_Cat%C3%A1logo%20de%20errores.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 400 | Bad Request | La solicitud no pudo ser entendida por el servidor debido a una sintaxis mal formada. El cliente no debe repetir la solicitud sin modificaciones. |
| 401 | Unauthorized | Código de respuesta para un token de autenticación inválido o perdido. |
| 403 | Forbidden | La solicitud fue una solicitud legal, pero el servidor se niega a responder. Código de error para el usuario no autorizado para realizar la operación o el recurso no está disponible por algún motivo. |
| 404 | Not Found | El servidor no ha encontrado nada que coincida con el URI de solicitud. No se indica si la condición es temporal o permanente. Se usa cuando no se encuentra el recurso solicitado, si no existe o si hubo un 401 o un 403 que, por razones de seguridad, el servicio desea enmascarar. |
| 409 | Conflict | La solicitud no pudo completarse debido a un conflicto con el estado actual del recurso. Este código solo se permite en situaciones en las que se espera que el usuario pueda resolver el conflicto y volver a enviar la solicitud. |

### 5xx Server errors[](18_Cat%C3%A1logo%20de%20errores.md)

| CÓDIGO | DEFINICIÓN | DESCRIPCIÓN |
| --- | --- | --- |
| 500 | Internal Server Error | El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. El servidor encontró una condición inesperada que le impidió cumplir con la solicitud. |
| 503 | Service Unavailable | El servidor actualmente no puede manejar la solicitud debido a una sobrecarga temporal o mantenimiento del servidor. La implicación es que esta es una condición temporal que se aliviará después de un poco de retraso. |
