---
title: "TOKEN OAUTH 2.0"
module: "FrontEnd"
source_html: "12.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# TOKEN OAUTH 2.0[](12_TOKEN%20OAUTH%202.0.md)

En el presente documento se describe el flujo de la estrategia Oauth 2.0.

# 1. CONTROL DE VERSIONES DEL DOCUMENTO[](12_TOKEN%20OAUTH%202.0.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/03/2020 | Diagrama del proceso | Joan Peramas |

# 2. DIAGRAMA[](12_TOKEN%20OAUTH%202.0.md)

En el diagrama de proceso siguiente se describen las actividades involucradas en el flujo del token oauth 2.0

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/token-oauth2.0/oauth20.PNG)

# 3. CONSIDERACIONES[](12_TOKEN%20OAUTH%202.0.md)

El equipo de desarrollo debe considerar los siguientes lineamientos:
* Coordinar previamente con el equipo de Ingeniería la generación y actualización del Service Principal de tipo OAuth en Jenkins.
* El token semilla se genera y renueva automáticamente en cada ejecución del pipeline de despliegue de la aplicación web.
* El token semilla tiene un período de vigencia de un (1) año.
* En caso de que el Service Principal de tipo OAuth caduque, será necesario renovar el valor del token semilla.
* Cuando se requiera la renovación del token semilla, se deberá gestionar un PaP, solicitando el despliegue de la última versión estable de la aplicación web, sin realizar cambios a nivel de código.

# 4. CONFIGURAR APLICACIÓN FRONTEND[](12_TOKEN%20OAUTH%202.0.md)

En la aplicación frontend angular o react se debe configurar lo siguiente:

## 4.1. ENVIRONMENTS[](12_TOKEN%20OAUTH%202.0.md)

Dentro del archivo **environment.(dev|cert|prod).ts** agregamos una llave llamada APPLICATION_TOKEN con el valor **TOKEN DE TELEFONICA** para cada ambiente de despliegue. Recuerda tener la siguiente estructura de carpetas **src/enviroments/*.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/token-oauth2.0/env.png)

```
```

```
```

| 1 2 3 4 5 | export const enviroment = {   ...   APPLICATION_TOKEN: "TOKEN DE TELEFONICA",   ... } |
| --- | --- |

## 4.2. DEVOPS PROPERTIES[](12_TOKEN%20OAUTH%202.0.md)

Agrega el stage **token** en el archivo **cfg/devops.properties** por cada environment (**dev|cert|prod**)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/token-oauth2.0/cfg.png)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 | # Ejemplo dev.flow=token,prepare,unittest,scan,build,delivery cert.flow=token,prepare,unittest,scan,build,delivery prod.flow=token,prepare,build,delivery  .... # Token dev.stages.token.type=tokeno ... # Token cert.stages.token.type=tokeno ... # Token prod.stages.token.type=tokeno ... |
| --- | --- |

Esta configuración se ejecutará en tiempo de despliegue por Jenkins, el cual reemplazará la cadena 'TOKEN DE TELEFONICA' creada en el paso anterior por el **id token**, esto antes de que se inicie el stage "build" del pipeline de despliegue de la aplicación.

```
```

```
```

| 1 2 3 4 5 | export const enviroment = {   ...   APPLICATION_TOKEN: "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJPbmxpbmUgSldUIEJ1aWxkZXIiLCJpYXQiOjE2MDI2MzA2NTMsImV4cCI6MTYzNDE2NjY1MywiYXVkIjoiaHR0cHM6Ly9hcGltbmdyLWdlbmVzaXMtZGV2LmF6dXJlLWrwaS5uZXQiLCJzdWIiOiJqcm9ja2V0QGV4YW1wbGUuY29tIiwiY2xpZW50X2lkIjoiMjMwZGJiOWEtZjhjMC00NTY2LWJiYWUtMmZmZTE5MmVlYmJjIiwidGVuYW50IjoiOTI5NjE2ZmYtODE4Yy00NTQxLWIwNzEtMmJkNmFiOTEyZTg4Iiwic2VjcmV0X2lkIjoibjQuNl92ZXlpcUdRLjFkfjB3NXMzM1l5bn5mbFpfUUZlUSJ9.wHubZFSdjsGeVjv-VKr-F_chsW0fp9ZZ81rlQ43LX04",   ... } |
| --- | --- |

Obtenido el id token, la aplicación frontend podrá consultar a la url de autenticación para validar el **token id** y obtener el **access token** para consultar las APIs, para esto se recomienda utilizar **interceptores** para gestionar todo el flujo de API REST.

**Interceptores HTTP**

[Angular](https://angular.io/guide/http#write-an-interceptor)

[React](https://github.com/axios/axios#interceptors)

# 5. CASOS DE USO[](12_TOKEN%20OAUTH%202.0.md)

- Aplicaciones alineadas al flujo de devops de arquitectura digital sobre Azure.
- Aplicaciones que no usen autenticación B2C.
- Aplicaciones que no usen login a través del cual verifican la identificación de usuario.

# 6. RECURSOS[](12_TOKEN%20OAUTH%202.0.md)

**Workshop sobre Oauth 2.0**
[https://ad-tdp.azurewebsites.net/ad-pi5-sp3-w20200924-1600](https://ad-tdp.azurewebsites.net/ad-pi5-sp3-w20200924-1600)
