---
title: "Especificación Técnica"
module: "Gobierno de API"
source_html: "33.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Gobierno de API?](02_%C2%BFQu%C3%A9%20es%20Gobierno%20de%20API.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/api-governance/overview/roadmap/)

---

# Especificación Técnica

El documento de Especificación Técnica (ET) cuenta con toda la información necesaria que se proporciona a las mesas de negocio con la finalidad de que sepan como se realizan los mapeos y comunicación entre los diversos sistemas para la comunicación del API. La estructura del documento se mantiene de la siguiente manera:

```
```

```
```

| 1 2 3 4 5 | ├───v1 │   └───mapping │       ├───operationId[0].md │       ├───operationId[1].md │       └───operationId[n].md |
| --- | --- |

Se pueden generar numerosos "operationId" del método o recurso que se requiere generar documentación. En la siguiente imagen se puede visualizar lo indicado:

![process-technical-specification-folder-structure](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-folder-structure.png)

Esta estructura permite actualizar la documentación de manera ordenada y sobre todo logra el objetivo de ser mantenible, ya que se independiza el documento por operación.

## Especificación del método del API[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Las operaciones del API se debe de mantener de trabajar en documentos independientes, los cuales pueden ser encontrados como "operationId.md".

### General[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Brinda la facilidad de direccionar hacia la sección especificada que se requiere visualizar en el documento..

| **Campo** | **Descripción** |
| --- | --- |
| Especificación | Se definen los parametros tecnicos del API |
| Mapeo | Se definen los mapeos de campos hacia los backends |
| Equivalencias | Se definen los valores equivalentes del API hacia los backends o viceversa |
| Errores | Se definen los errores a propagar del API |

### Especificación[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Se define los parametros de entrada y salida del API.

| **Campo** | **Descripción** |
| --- | --- |
| Método HTTP | Verbo HTTP que esta asociado a la exposición del recurso |
| Path | Recurso que se expondrá en el API |
| Identificador de la operación | Valor único asociado al recurso que se expondrá |
| Propósito | Breve descripción de lo que se espera realizar con este recurso |
| Tipo Autenticación | Indicar el mecanismo de seguridad que se implementará |
| Tipo Servicio Backend | Indicar si el backend es externo o interno |

![process-technical-specification-operation-specification](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-operation-specification.png)

### Esquema de Petición y Respuesta[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Se define los parametros de entrada y salida del API.

| **Campo** | **Descripción** |
| --- | --- |
| Ubicación parámetros | Designar en donde se enviarán los datos: header, body o query parameters |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Tipo de dato | Designar el tipo de dato que se asocia a la propiedad |
| Ejemplos | Valor referencial de la propiedad |
| Valores permitidos | Valor que forzosamente deben de enviarse o recibir del API |
| Descripción | Breve detalle de la propiedad |
| Obligatoriedad | Define si la propiedad debe ser obligatoria u opcional |

![process-technical-specification-request-response](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-request-response.png)

#### Tipo de dato[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Los tipos de datos permitidos son:

- string
- number
- boolean
- array
- object

Con los tipos de datos tambien se pueden realizar referencias que se verán en la sección de [Definiciones](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

## Mapeo[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Se indica el enlace de los campos entre el consumidor y proveedor de los servicios. El mapeo se divide en dos sección "Consumidor" (sección izquierda) y "Proveedor" (sección derecha) o viceversa dependiendo del flujo que se quiera realizar.

| **Campo** | **Descripción** |
| --- | --- |
| Lógica | Lógica que se debe implementar para cunplir con la petición funcional del servicio |
| Ubicación parámetros | Designar en donde se enviarán los datos: header, body o query parameters |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API, asociado a la ubicación de parámetros |

![process-technical-specification-request-response-mapping](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-request-response-mapping.png)

## Equivalencias[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Se definen cuales son los valores homologos entre el envío de datos de consumidor a proveedor o viceversa.

| **Campo** | **Descripción** |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del servicio |
| Valor consumidor | Indicar el valor que tendrá desde el lado del consumidor |
| Valor proveedor | Indicar el valor que tendrá desde el lado del proveedor |

![process-technical-specification-equivalences](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/assets/process/technical-specification-equivalences.png)

## Errores[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Se definen el catalogo de errores que manejará el API

| **Campo** | **Descripción** |
| --- | --- |
| Propiedad | Nombre de la propiedad asociada al parámetro de entrada o salida del API |
| Código error TdP | Indicar el código de error estandar definido por Global |
| Código Backend | Indicar el código de error del backend |
| Descripción Backend | Breve descripción del error del backend |

## Definiciones[](33_Especificaci%C3%B3n%20T%C3%A9cnica.md)

Se deben de mapear las definiciones o relaciones que se requieren para definir todos los parametros del API. El mismo esquema planteado en [Petición y Respuesta](33_Especificaci%C3%B3n%20T%C3%A9cnica.md) se trabaja en las definiciones.

![process-technical-specification-definitions](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/api-governance/process/assets/process/technical-specification-definitions.png)
