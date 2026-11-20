---
title: "TRAZABILIDAD EN LAS APLICACIONES"
module: "FrontEnd"
source_html: "06.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# TRAZABILIDAD EN LAS APLICACIONES[](06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)

Fecha: 04-05-2021 22:00

En el presente documento se describirá el lineamiento para la trazabilidad en las aplicaciones frontend.

## 1. CONTROL DE VERSIONES DEL DOCUMENTO[](06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 29/04/2020 | Trazabilidad de aplicaciones y ajustes | Annie Azaña |

## 2. TRAZABILIDAD EN LAS APLICACIONES[](06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)

### 2.1. Generación de un ID correlacional para trazabilidad de logs[](06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)

La generación de un ID correlacional como trazabilidad de logs ayudará al seguimiento de una transacción a lo largo del flujo del proceso. Para esto, se manejan 2 ID de trazabilidad:

- **UNICA-PID** : Identificador que se genera para un proceso de negocio y el cual se utilizará para todas las invocaciones a backends que haya para dicho proceso.
- **UNICA-ServiceId** : Identificador que se genera por cada invocación a un backend.

Adicionalmente, se tiene dos headers obligatorios:

- **UNICA-User** , tomará el valor del usuario tras iniciar sesión.
- **UNICA-Application** , tomará el valor del identificador de tu aplicación.

Si la aplicación no contara con un inicio de sesión, se establecerá un valor por defecto en el archivo de configuración de tu proyecto Frontend.

A continuación, se detallan los headers que se utilizarán en el **request** al invocar a los backend:

**Request**

| **Header** | **Tipo** | **Obligatorio** | **Descripción** |
| --- | --- | --- | --- |
| **UNICA-ServiceId** | string | Si | El valor de este elemento debe ser un identificador único de cada ejecución dentro del contexto de la aplicación consumidora. En cada petición la aplicación consumidora debe generar e informar este valor que deberá ser devuelto en la respuesta con el fin de correlacionar los mensajes de petición y respuesta. A diferencia del elemento PID, donde su valor puede ser compartido entre distintas ejecuciones, el valor de este elemento no pude ser compartido entre ejecuciones, aunque se trate de peticiones al mismo servicio.Patrón:`'[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}'` |
| **UNICA-Application** | string | Si | Identificación del sistema que origina la petición. |
| **UNICA-PID** | string | Si | El valor de este elemento debe ser un identificador único del flujo de ejecución para cubrir funcionalmente las interacciones que se puedan necesitar para completar un proceso o subproceso de negocio, permitiendo al consumidor asociar ejecuciones a varios servicios dentro de la misma unidad funcional. El valor de este elemento deberá ser retornado en la respuesta con el fin de correlacionar los mensajes de petición y respuesta asociados a determinado nivel de agrupación. Por ejemplo, si para realizar alguna tramitación es necesario ejecutar varias operaciones, la aplicación consumidora generará un identificador único que mantendrá vivo en su contexto y que será común en las invocaciones a los servicios implicados.Patrón: `'[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}'` |
| **UNICA-User** | string | Si | Identificador del usuario del sistema y/o subsistema que inicia la petición. |
| **UNICA-ServiceId** | string | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes a nivel de ejecución |
| **UNICA-PID** | string | Si | El valor de este elemento debe ser el mismo que el indicado por el elemento con mismo nombre en la cabecera recibida en el proveedor de servicios. Será utilizado para poder correlacionar los mensajes. |

**Interceptores HTTP**

Angular: [https://angular.io/guide/http#write-an-interceptor](https://angular.io/guide/http#write-an-interceptor)

React: [https://github.com/axios/axios#interceptors](https://github.com/axios/axios#interceptors)
