---
title: "AZURE ACTIVE DIRECTORY B2C"
module: "FrontEnd"
source_html: "14.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Frontend?](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/what-is-frontend/)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/frontend/overview/roadmap/)

---

# AZURE ACTIVE DIRECTORY B2C[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

En el presente documento se describirá la solución de Azure Active Directory B2C.

## Control de versiones del documento[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 08/04/2021 | Respuesta política según tipo de usuario | Annie Azaña |
| 1.1 | 12/05/2021 | Actualización sección SSO | Annie Azaña |

## Implementación de Login utilizando Azure Active Directory B2C[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Repositorio con un proyecto base en:

- Angular: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c)  

El protocolo OAuth admite varios tipos diferentes de autenticación y autorización, el que se implementa a continuación será el flujo por token implícito que implementa la configuración del lado cliente. A continuación, el diagrama secuencial:  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-12.PNG)

  

**Figura 1.** Diagrama secuencial del flujo token implícito  

El flujo implícito funciona a través del navegador y su configuración se realizará a través de una aplicación de lado cliente, se debe contar con la política B2C creada previamente; asimismo, necesitaremos de otros datos los cuales se detallan a continuación:

- **ClientID** , es el ID de la aplicación registrada en el portal de Azure.
- **b2cScopes** , es el scope registrado en el portal de Azure.
- **webApi** , es la URL de la aplicación, registrada en el portal de Azure.
- **redirectUri** , URL con redirect uri que se asignó en el portal de Azure.
- **Authority** , está conformado por el nombre de la política y tenant. Tiene la siguiente estructura:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | https://\nombre-del-tenant\--- title: 'AZURE ACTIVE DIRECTORY B2C' published: true date: '13-05-2021 16:35' body_classes: 'header-dark header-transparent' hero_classes: 'text-light title-h1h2 overlay-dark-gradient hero-large parallax' hero_image: ad_frontend_banner.png blog_url: /lineamiento-frontend feed:     limit: 10 access:     site.login: true subtitle: 'Version 1.1' visibility_requires_access: true |
| --- | --- |

En el presente documento se describirá la solución de Azure Active Directory B2C.

## Control de versiones del documento[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 08/04/2021 | Respuesta política según tipo de usuario | Annie Azaña |
| 1.1 | 12/05/2021 | Actualización sección SSO | Annie Azaña |

# Implementación de Login utilizando Azure Active Directory B2C[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Repositorio con un proyecto base en:

- Angular: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c)  

El protocolo OAuth admite varios tipos diferentes de autenticación y autorización, el que se implementa a continuación será el flujo por token implícito que implementa la configuración del lado cliente. A continuación, el diagrama secuencial:  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-12.PNG)

  

**Figura 1.** Diagrama secuencial del flujo token implícito  

El flujo implícito funciona a través del navegador y su configuración se realizará a través de una aplicación de lado cliente, se debe contar con la política B2C creada previamente; asimismo, necesitaremos de otros datos los cuales se detallan a continuación:

- **ClientID** , es el ID de la aplicación registrada en el portal de Azure.
- **b2cScopes** , es el scope registrado en el portal de Azure.
- **webApi** , es la URL de la aplicación, registrada en el portal de Azure.
- **redirectUri** , URL con redirect uri que se asignó en el portal de Azure.
- **Authority** , está conformado por el nombre de la política y tenant. Tiene la siguiente estructura: `https://\nombre-del-tenant\.b2clogin.com/\nombre-del-tenant\.onmicrosoft.com/\nombre-de-la-politica\`  

La configuración de cache será en **LocalStorage** , facilitando el Single Sign-On (SSO). La configuración de la aplicación utilizará la librería Microsoft Authentication Library for JavaScript (msal.js). En el caso de angular, se utiliza **msal-angular**.  

## 1. Parámetros de configuración en el archivo Environment:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | export const environment: Environment = {   production: false,   environment: 'local',   b2cConfig: {     policy: {       policyName: 'B2C_1A_signup_signin',       b2cScopes: [         'https://tdppocb2c.onmicrosoft.com/telefonica/user_impersonation'       ],       webApi: 'http://localhost:4200',       authority: 'https://tdppocb2c.b2clogin.com/tdppocb2c.onmicrosoft.com/B2C_1A_signup_signin',       clientId: 'b4126890-d998-40a3-81fd-e11b61d159d4',       redirectUri: 'http://localhost:4200/',       postLogoutRedirectUri: 'http://localhost:4200/login'     }   } }; |
| --- | --- |

Recordar que, para un entorno de desarrollo en localhost es necesario registrar la URL del localhost en el portal de Azure, esto permitirá visualizar la política en el entorno local y continuar con el flujo de la aplicación. Asimismo, se debe considerar que culminada la etapa de desarrollo se debe informar al área que corresponda la eliminación de la URL de localhost del portal de Azure.  

## 2. Configuración de MSAL en la aplicación[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Se modificará el archivo **app-config.ts** , como se muestra a continuación. Se recomienda revisar el repositorio del proyecto base para obtener mayor alcance de las modificaciones en tu aplicación.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 | import { Configuration } from 'msal'; import { MsalAngularConfiguration } from '@azure/msal-angular'; import { environment } from 'src/environments/environment';  export const isIE = window.navigator.userAgent.indexOf('MSIE ') > -1 \|\| window.navigator.userAgent.indexOf('Trident/') > -1;  export const b2cPolicies = environment.b2cConfig.policy;  export const msalConfig: Configuration = {     auth: {         clientId: b2cPolicies.clientId,         authority: b2cPolicies.authority,         redirectUri: b2cPolicies.redirectUri,         postLogoutRedirectUri: b2cPolicies.postLogoutRedirectUri,         navigateToLoginRequestUrl: true,         validateAuthority: false,       },     cache: {         cacheLocation: 'localStorage',         storeAuthStateInCookie: isIE,     }, };  export const apiConfig: {   b2cScopes: string[],   webApi: string } = {     b2cScopes: b2cPolicies.b2cScopes,     webApi: b2cPolicies.webApi };  export const loginRequest: {scopes: string[]} = {     scopes: [         'openid',         'profile'     ], };  export const tokenRequest: {scopes: string[]} = {     scopes: apiConfig.b2cScopes };  export const protectedResourceMap: [string, string[]][] = [     [         apiConfig.webApi,         apiConfig.b2cScopes     ] ];  export const msalAngularConfig: MsalAngularConfiguration = {     popUp: !isIE,     consentScopes: [         ...loginRequest.scopes,         ...tokenRequest.scopes,     ],     unprotectedResources: [],     protectedResourceMap,     extraQueryParameters: {         prompt: 'none'     } }; |
| --- | --- |

Para facilitar el Single Sign On, se ingresará _ **none** _ en el parámetro **prompt**.  

## 3. Ejecución del proyecto[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Tras la configuración de los parámetros realizados previamente, se ejecutará el proyecto donde ante el clic en el botón **login** obtendremos la política. Estando en la política, se ingresará las credenciales del usuario.  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-13.PNG)

  

**Figura 2.** Visualización política según tipo de usuario: AD Interno - Externo

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/politica-cliente-externo-2.png)

**Figura 3.** Visualización política según tipo de usuario: cliente externo  

Adicionalmente, la política se puede visualizar de dos maneras: como un popup o como una redirección en toda la página. Esto dependerá de la configuración en la aplicación:

```
```

```
```

| 1 2 3 | this.authService.loginRedirect();  //  Para la visualización en una nueva página  this.authService.loginPopup();  //  Para la visualización como popup |
| --- | --- |

## 4. Analizando la data luego del login satisfactorio[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Luego de ingresar el usuario y contraseña, la política será quien validará la información ingresada contra el API Management OnPremise. Si las credenciales son correctas, obtendremos la siguiente información:  

### 4.1. Según tipo de usuario: AD Interno - Externo[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 | { uniqueId : 'test', tenantId : '31b58651-cd3d-40d3-b943-3f7758f3dfb0', tokenType : 'id_token', idToken : IdToken, idTokenClaims : {…}, …}   accessToken: null   account: Account   accountIdentifier: 'test'   environment: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'   homeAccountIdentifier:'dGVzdA==.MzFiNTg2NTEtY2QzZC00MGQzLWI5NDMtM2Y3NzU4ZjNkZmIw'   idToken:     access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'   aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'   auth_time: 1599687772   exp: 1599688132   expires_in: 3600   iat: 1599687772   iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'   'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'   nbf: 1599687772   nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'   procedencia_usuario: 'usuario_externo'   refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'   sub: 'test'   tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'   username: 'rolivaresd'   ver: '1.0'   __proto__: Object idTokenClaims:   access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'   aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'   auth_time: 1599687772   exp: 1599688132   expires_in: 3600   iat: 1599687772   iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'   'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'   nbf: 1599687772   nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'   procedencia_usuario: 'usuario_externo'   refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'   sub: 'test'   tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'   username: 'rolivaresd'   ver: '1.0'   __proto__: Object name: undefined sid: undefined userName: undefined __proto__: Object accountState: 'eyJpZCI6ImRlYTI5ZDFjLTU5NzQtNGE0Yi1iMTljLWEzN2NmNTQwODY4YSIsInRzIjoxNTk5Njg3NzY2LCJtZXRob2QiOiJyZWRpcmVjdEludGVyYWN0aW9uIn0=' expiresOn: Wed Sep 09 2020 16:48:52 GMT-0500 (Peru Standard Time) __proto__: Object fromCache: false scopes: Array(0) lastIndex: (...) lastItem: (...) length: 0 __proto__: Array(0) tenantId: '31b58651-cd3d-40d3-b943-3f7758f3dfb0' tokenType: 'id_token' uniqueId: 'test' __proto__: Object |
| --- | --- |

En adelante, se tomarán los valores de acuerdo a las necesidades del negocio. A continuación, se muestra a detalle el campo **metadata**.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | 'metadata': 'm:   accountName=rolivaresd;   nombres=rolivaresd;   apellidos=null;   correo=joset.manihuari@telefonica.com;   direccion=null;   ubigeo=null;   grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;   tipoDocumento=null;   numeroDocumento=null;   nombreEmpresa=null ' |
| --- | --- |

Análisis de la data que trae **metadata** :

| **Campo** | **Descripción** | **Ejemplo** |
| --- | --- | --- |
| accountName | Nombre de la cuenta del usuario en el AD | rolivaresd |
| nombres | Nombres del usuario | Rolando |
| apellidos | Apellidos del usuario | Olivares Diaz |
| correo | Correo asociado del usuario | joset.manihuari@telefonica.com |
| direccion | Dirección del usuario | Lima |
| ubigeo | Ubigeo de la dirección del usuario | 150120 |
| grupos | Conjunto de perfiles que tiene el usuario sobre las aplicaciones a las que tiene permiso | B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR |
| tipoDocumento | Tipo de documento del usuario | DNI |
| numeroDocumento | Número de documento del usuario | 10203040 |
| nombreEmpresa | Nombre de la empresa asociada al usuario | Telefonica |

Adicionalmente, citaremos la obtención del token, utilizado en llamadas API.

```
```

```
```

| 1 | localStorage.getItem('msal.idtoken'); |
| --- | --- |

Asimismo, si se desea decodificar el token y hacer uso de la información, se utilizaría una librería de decodificación como **jwt-decode** , para utilizarlo se ejecutará en la consola de comandos el siguiente comando: **npm install jwt-decode.**

```
```

```
```

| 1 2 3 4 5 | const token = localStorage.getItem('msal.idtoken');       console.log('Token: ' + token);        const tokenDecoded = decode(token);       console.log('Token decoded: ' + tokenDecoded['username']); |
| --- | --- |

Como resultado, en consola del navegador obtendremos lo siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-14.PNG)

  

**Figura 4.** Token B2C

### 4.2. Según tipo de usuario: Cliente externo[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 | Object     accessToken: null     account: Account {accountIdentifier: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", homeAccountIdentifier: "MjI2YzVlNWEtNjA1Mi00ZWE1LWIwYzItYjdjMGJmNzBkZTI2.MDMwNjNhOTUtNGUwYS00NzAyLWEzZmMtNGE4YjE5ZjZjMzU0", userName: undefined, name: "cimmuffyhuqa-9276@yopmail.com", idToken: {…}, …}     accountState: "eyJpZCI6IjdkZjM4YTFhLWM3YTctNGEyZi1hOGVkLTRiM2MwZGQ3YmE3MCIsInRzIjoxNjE3OTIyNTA4LCJtZXRob2QiOiJwb3B1cEludGVyYWN0aW9uIn0="     expiresOn: Thu Apr 08 2021 18:24:47 GMT-0500 (Peru Standard Time) {}     fromCache: false     idToken: IdToken {rawIdToken: "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6IkhXNW…nnyrXqgQJUJ2Ltvu7yvogcMggjRuhhZXRE35t9nBwS0GOLOPg", claims: {…}, issuer: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/", subject: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354", …}     idTokenClaims:         aud: "a5ca0791-f5fd-4841-9c19-2aa3901d3e4c"         auth_time: 1617923987         authenticationFlow: "document"         documentNumber: "70867224"         documentType: "dni"         exp: 1617924287         iat: 1617923987         iss: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/"         name: "cimmuffyhuqa-9276@yopmail.com"         nbf: 1617923987         nonce: "9ad2354b-0f86-4575-bab4-c41482689cf9"         sub: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"         tid: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"         ver: "1.0"         __proto__: Object     scopes: []     tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"     tokenType: "id_token"     uniqueId: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"     __proto__: Object |
| --- | --- |

## 5. Inicio de sesión único (Single Sign On - SSO)[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

La implementación de Azure Active Directory B2C (Azure AD B2C) en una aplicación facilita el inicio de sesión único (SSO). Con el inicio de sesión único, los usuarios inician sesión una vez con una sola cuenta y obtienen acceso a varias aplicaciones. La aplicación puede ser una aplicación web, móvil o de una sola página, independientemente de la plataforma o el nombre de dominio.

Para la configuración de SSO, las aplicaciones están registradas en el tenant de B2C y utilizan la misma política, permitiendo mantener una sesión de usuario entre las aplicaciones. Por ejemplo, si el usuario ingresa sus credenciales en la aplicación A y comparten una política entre múltiples aplicativos, siendo la aplicación B una de ellas, el usuario podrá acceder a la aplicación B sin la necesidad de ingresar nuevamente sus credenciales.   

### Flujo SSO mediante AAD B2C[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso-diagrama.png)

  

**Figura 5.** Diagrama de flujo SSO Azure Active Directory B2C  

Considerando que el usuario ingresó sus credenciales en la aplicación A y accedió de manera satisfactoria. Ahora intenta acceder a la aplicación B.

1. El flujo inicia cuando el usuario hace clic para iniciar sesión en la aplicación B, realizando una solicitud de autenticación de OpenID Connect, que incluye su ID de política B2C en la URL. 
2. 

El motor de políticas valida la solicitud de conexión de OpenID comparando sus parámetros con el registro de la aplicación almacenado.

3. 

El motor de políticas ejecuta la política y evalúa la política especificada en la URL en la memoria y ejecuta sus pasos secuencialmente.

4. 

El motor de políticas examina las cookies de sesión que se establecieron a partir de cualquier autenticación anterior. Encontrará los configurados durante el inicio de sesión en la aplicación A y lo usará para el inicio de sesión único en esta solicitud de autenticación en la aplicación B.

5. 

Suponiendo que la cookie no ha caducado y está dentro del alcance del inicio de sesión único, el motor de políticas evaluará que no es necesario volver a ingresar las credenciales. El motor de políticas completa el recorrido del usuario y emite un token de Azure AD B2C a la aplicación B, y el usuario ha iniciado sesión.

### Del lado de la aplicación:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

El propósito de la siguiente se basa en dos requerimientos: De un lado, que para el ingreso de la segunda aplicación sea mediante la ejecución del evento posterior a la carga de la página y de otro lado, que esta segunda aplicación reciba parámetros en la URL como query parameter, pudiendo ser un token o datos explícitos.

Para la demo se considera como primera aplicación al puerto 6420, desde el cual se realiza una redirección a la segunda aplicación en el puerto 4200. Posterior a la carga de la segunda aplicación se ejecuta el login y extrae los parámetros enviados mediante la redirección entre una y otra aplicación. 

Demo SSO: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso)

Configuración cacheLocation

```
```

```
```

| 1 | cacheLocation: ‘LocalStorage’ |
| --- | --- |

Para esta PoC, se tiene los valores insertados en el proyecto, dependerá de la mesa en la implementación de SSO el uso de funciones apropiadas y que se adapten al flujo de su desarrollo. A continuación, lo que se verá en la demo en el proyecto del puerto 4200:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | window.onload = function () {       if (location.href.match(/dni/)) {         let login = document.getElementById("login")         login.click();       }     }      const queryString = window.location.search;     console.log(queryString);      const urlParams = new URLSearchParams(queryString);      const dni = urlParams.get('dni');     console.log(dni);      const correo = urlParams.get('correo');     console.log(correo); |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso.png)

  

**Figura 6.** Diagrama de flujo SSO Azure Active Directory B2C  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso2.png)

  

**Figura 7.** Ejecución de demo en puertos 6420 y 4200 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso3.png)

  

**Figura 8.** Prueba SSO accediendo al puerto 4200

### Soporte:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Comunicarte con Alberto Arenas al correo: [alberto.arenas@telefonica.com](mailto:alberto.arenas@telefonica.com)

### Enlaces de referencia:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy](https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy)

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows](https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows)

b2clogin.com/\nombre-del-tenant.onmicrosoft.com/\nombre-de-la-politica  

La configuración de cache será en **LocalStorage** , facilitando el Single Sign-On (SSO). La configuración de la aplicación utilizará la librería Microsoft Authentication Library for JavaScript (msal.js). En el caso de angular, se utiliza **msal-angular**.  

## 1. Parámetros de configuración en el archivo Environment:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | export const environment: Environment = {   production: false,   environment: 'local',   b2cConfig: {     policy: {       policyName: 'B2C_1A_signup_signin',       b2cScopes: [         'https://tdppocb2c.onmicrosoft.com/telefonica/user_impersonation'       ],       webApi: 'http://localhost:4200',       authority: 'https://tdppocb2c.b2clogin.com/tdppocb2c.onmicrosoft.com/B2C_1A_signup_signin',       clientId: 'b4126890-d998-40a3-81fd-e11b61d159d4',       redirectUri: 'http://localhost:4200/',       postLogoutRedirectUri: 'http://localhost:4200/login'     }   } }; |
| --- | --- |

Recordar que, para un entorno de desarrollo en localhost es necesario registrar la URL del localhost en el portal de Azure, esto permitirá visualizar la política en el entorno local y continuar con el flujo de la aplicación. Asimismo, se debe considerar que culminada la etapa de desarrollo se debe informar al área que corresponda la eliminación de la URL de localhost del portal de Azure.  

## 2. Configuración de MSAL en la aplicación[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Se modificará el archivo **app-config.ts** , como se muestra a continuación. Se recomienda revisar el repositorio del proyecto base para obtener mayor alcance de las modificaciones en tu aplicación.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 | import { Configuration } from 'msal'; import { MsalAngularConfiguration } from '@azure/msal-angular'; import { environment } from 'src/environments/environment';  export const isIE = window.navigator.userAgent.indexOf('MSIE ') > -1 \|\| window.navigator.userAgent.indexOf('Trident/') > -1;  export const b2cPolicies = environment.b2cConfig.policy;  export const msalConfig: Configuration = {     auth: {         clientId: b2cPolicies.clientId,         authority: b2cPolicies.authority,         redirectUri: b2cPolicies.redirectUri,         postLogoutRedirectUri: b2cPolicies.postLogoutRedirectUri,         navigateToLoginRequestUrl: true,         validateAuthority: false,       },     cache: {         cacheLocation: 'localStorage',         storeAuthStateInCookie: isIE,     }, };  export const apiConfig: {   b2cScopes: string[],   webApi: string } = {     b2cScopes: b2cPolicies.b2cScopes,     webApi: b2cPolicies.webApi };  export const loginRequest: {scopes: string[]} = {     scopes: [         'openid',         'profile'     ], };  export const tokenRequest: {scopes: string[]} = {     scopes: apiConfig.b2cScopes };  export const protectedResourceMap: [string, string[]][] = [     [         apiConfig.webApi,         apiConfig.b2cScopes     ] ];  export const msalAngularConfig: MsalAngularConfiguration = {     popUp: !isIE,     consentScopes: [         ...loginRequest.scopes,         ...tokenRequest.scopes,     ],     unprotectedResources: [],     protectedResourceMap,     extraQueryParameters: {         prompt: 'none'     } }; |
| --- | --- |

Para facilitar el Single Sign On, se ingresará _ **'none'** _ en el parámetro **prompt**.  

## 3. Ejecución del proyecto[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Tras la configuración de los parámetros realizados previamente, se ejecutará el proyecto donde ante el clic en el botón **login** obtendremos la política. Estando en la política, se ingresará las credenciales del usuario.  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-13.PNG)

  

**Figura 2.** Visualización política según tipo de usuario: AD Interno - Externo

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/politica-cliente-externo-2.png)

**Figura 3.** Visualización política según tipo de usuario: cliente externo  

Adicionalmente, la política se puede visualizar de dos maneras: como un popup o como una redirección en toda la página. Esto dependerá de la configuración en la aplicación:

```
```

```
```

| 1 2 3 | this.authService.loginRedirect();  //  Para la visualización en una nueva página  this.authService.loginPopup();  //  Para la visualización como popup |
| --- | --- |

## 4. Analizando la data luego del login satisfactorio[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Luego de ingresar el usuario y contraseña, la política será quien validará la información ingresada contra el API Management OnPremise. Si las credenciales son correctas, obtendremos la siguiente información:  

### 4.1. Según tipo de usuario: AD Interno - Externo[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 | { uniqueId : 'test', tenantId : '31b58651-cd3d-40d3-b943-3f7758f3dfb0', tokenType : 'id_token', idToken : IdToken, idTokenClaims : {…}, …}   accessToken: null   account: Account   accountIdentifier: 'test'   environment: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'   homeAccountIdentifier:'dGVzdA==.MzFiNTg2NTEtY2QzZC00MGQzLWI5NDMtM2Y3NzU4ZjNkZmIw'   idToken:     access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'   aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'   auth_time: 1599687772   exp: 1599688132   expires_in: 3600   iat: 1599687772   iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'   'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'   nbf: 1599687772   nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'   procedencia_usuario: 'usuario_externo'   refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'   sub: 'test'   tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'   username: 'rolivaresd'   ver: '1.0'   __proto__: Object idTokenClaims:   access_token: 'AAIkMzcxZDFhNmYtYTM1YS00ZDA1LWE2ODYtMzU2OTM3MzVhYWFhWUYA4FeIMJU2X1qBxR7P80nWZLgTFox19rJPx_W8I5NN7oDWVFICZn3phFWBfW514SK8Jb2PgfyaKwUuf7Qsv1sLHd8keeAVx_UoZ61mhVe-4CSVmV59EO-1DrG2TS3ifclCANKP-DD2d8M8BJzjjJ5KqGDjTgV4z0elAKr3Dx_lYws1iHi5snKkl3N5KEem8Xe0QQnONQsxR53lAG4-irr1tCSMQgXexTG6ODns_O8-mGsmprGSFmtWZGzU9mz5rRfUog46fKu8oI6tP6NbhMdwmemV1wyTO8jo7BoOZYlzaKUgi-2txBJG6jYgulfAVhRq4WAdOANJKc060AMIl7piFBmTtOEc9WGgDjGps0O9jyDUg3-6NnZkBuvQVKsv3ENEdeRF7c6HZJXYJyp_4ozp_LmJLv9JBDYSkMPUlDCEgROt1tdoPqMa2rvsUt4F'   aud: 'b4126890-d998-40a3-81fd-e11b61d159d4'   auth_time: 1599687772   exp: 1599688132   expires_in: 3600   iat: 1599687772   iss: 'https://tdppocb2c.b2clogin.com/31b58651-cd3d-40d3-b943-3f7758f3dfb0/v2.0/'   'metadata': 'm:accountName=rolivaresd;nombres=rolivaresd;apellidos=null;correo=joset.manihuari@telefonica.com;direccion=null;ubigeo=null;grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;tipoDocumento=null;numeroDocumento=null;nombreEmpresa=null'   nbf: 1599687772   nonce: '2e58650b-581b-4ae4-9c09-f5d4d8ed61a5'   procedencia_usuario: 'usuario_externo'   refresh_token: 'AAK50jgsvHakCzq4IrU49uALdnAW9fi--QanAQNrMAiA0vaEmpL17u4KUDplnPWhjPi9_ttpDNsoDcTCjObyltFecaBoUFlLR3TFpTo1AC9IrUTrzAK9-a-o2nYwVoTShyo_K7X1OGw0vqisDP8nxKGEg0MUkx5WUB_kAWedVB7MhNMv_-CRyZaOAj4O05tTuoFZJ9c7CmxXoYl7FS1qVmTYEtEV5__8YzxhGXF4x3hVRcLbgrfqL0BS1BCZ0Nnxuh4w4cQGS7ceP7PDfzifqIE2x5a4Vsxta099_h4Ro3QqaFCVUJ9Q7zgzqcX_D9EYp7hocDjvFMexKgyC4I8blUCH9wuEPtFIV1bZH3tH5AdMxzQn_PNhrblUTLsc2bkUTsBsgMUC3CbU9NEGHbdyGUpbl63TTCiPo-EBit5oJjgyMIds7sVwAJgw_LvsP2xLrEzHB3aGtf6RY4PgHQYZbZHc'   sub: 'test'   tid: '31b58651-cd3d-40d3-b943-3f7758f3dfb0'   username: 'rolivaresd'   ver: '1.0'   __proto__: Object name: undefined sid: undefined userName: undefined __proto__: Object accountState: 'eyJpZCI6ImRlYTI5ZDFjLTU5NzQtNGE0Yi1iMTljLWEzN2NmNTQwODY4YSIsInRzIjoxNTk5Njg3NzY2LCJtZXRob2QiOiJyZWRpcmVjdEludGVyYWN0aW9uIn0=' expiresOn: Wed Sep 09 2020 16:48:52 GMT-0500 (Peru Standard Time) __proto__: Object fromCache: false scopes: Array(0) lastIndex: (...) lastItem: (...) length: 0 __proto__: Array(0) tenantId: '31b58651-cd3d-40d3-b943-3f7758f3dfb0' tokenType: 'id_token' uniqueId: 'test' __proto__: Object |
| --- | --- |

En adelante, se tomarán los valores de acuerdo a las necesidades del negocio. A continuación, se muestra a detalle el campo **metadata**.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 | 'metadata': 'm:   accountName=rolivaresd;   nombres=rolivaresd;   apellidos=null;   correo=joset.manihuari@telefonica.com;   direccion=null;   ubigeo=null;   grupos=B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR;   tipoDocumento=null;   numeroDocumento=null;   nombreEmpresa=null ' |
| --- | --- |

Análisis de la data que trae **metadata** :

| **Campo** | **Descripción** | **Ejemplo** |
| --- | --- | --- |
| accountName | Nombre de la cuenta del usuario en el AD | rolivaresd |
| nombres | Nombres del usuario | Rolando |
| apellidos | Apellidos del usuario | Olivares Diaz |
| correo | Correo asociado del usuario | joset.manihuari@telefonica.com |
| direccion | Dirección del usuario | Lima |
| ubigeo | Ubigeo de la dirección del usuario | 150120 |
| grupos | Conjunto de perfiles que tiene el usuario sobre las aplicaciones a las que tiene permiso | B2C_VISOR_ASESOR_TIENDA_VIRTUAL,B2C_VISOR-APP_ADMINISTRADOR |
| tipoDocumento | Tipo de documento del usuario | DNI |
| numeroDocumento | Número de documento del usuario | 10203040 |
| nombreEmpresa | Nombre de la empresa asociada al usuario | Telefonica |

Adicionalmente, citaremos la obtención del token, utilizado en llamadas API.

```
```

```
```

| 1 | localStorage.getItem('msal.idtoken'); |
| --- | --- |

Asimismo, si se desea decodificar el token y hacer uso de la información, se utilizaría una librería de decodificación como **jwt-decode** , para utilizarlo se ejecutará en la consola de comandos el siguiente comando: **npm install jwt-decode.**

```
```

```
```

| 1 2 3 4 5 | const token = localStorage.getItem('msal.idtoken');       console.log('Token: ' + token);        const tokenDecoded = decode(token);       console.log('Token decoded: ' + tokenDecoded['username']); |
| --- | --- |

Como resultado, en consola del navegador obtendremos lo siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/guideline/assets/guideline/az-active-dir/lineamientos-a-14.PNG)

  

**Figura 4.** Token B2C

### 4.2. Según tipo de usuario: Cliente externo[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 | Object     accessToken: null     account: Account {accountIdentifier: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", homeAccountIdentifier: "MjI2YzVlNWEtNjA1Mi00ZWE1LWIwYzItYjdjMGJmNzBkZTI2.MDMwNjNhOTUtNGUwYS00NzAyLWEzZmMtNGE4YjE5ZjZjMzU0", userName: undefined, name: "cimmuffyhuqa-9276@yopmail.com", idToken: {…}, …}     accountState: "eyJpZCI6IjdkZjM4YTFhLWM3YTctNGEyZi1hOGVkLTRiM2MwZGQ3YmE3MCIsInRzIjoxNjE3OTIyNTA4LCJtZXRob2QiOiJwb3B1cEludGVyYWN0aW9uIn0="     expiresOn: Thu Apr 08 2021 18:24:47 GMT-0500 (Peru Standard Time) {}     fromCache: false     idToken: IdToken {rawIdToken: "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6IkhXNW…nnyrXqgQJUJ2Ltvu7yvogcMggjRuhhZXRE35t9nBwS0GOLOPg", claims: {…}, issuer: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/", subject: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26", tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354", …}     idTokenClaims:         aud: "a5ca0791-f5fd-4841-9c19-2aa3901d3e4c"         auth_time: 1617923987         authenticationFlow: "document"         documentNumber: "70867224"         documentType: "dni"         exp: 1617924287         iat: 1617923987         iss: "https://telefonicaperuidmtest.b2clogin.com/03063a95-4e0a-4702-a3fc-4a8b19f6c354/v2.0/"         name: "cimmuffyhuqa-9276@yopmail.com"         nbf: 1617923987         nonce: "9ad2354b-0f86-4575-bab4-c41482689cf9"         sub: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"         tid: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"         ver: "1.0"         __proto__: Object     scopes: []     tenantId: "03063a95-4e0a-4702-a3fc-4a8b19f6c354"     tokenType: "id_token"     uniqueId: "226c5e5a-6052-4ea5-b0c2-b7c0bf70de26"     __proto__: Object |
| --- | --- |

## 5. Inicio de sesión único (Single Sign On - SSO)[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

La implementación de Azure Active Directory B2C (Azure AD B2C) en una aplicación facilita el inicio de sesión único (SSO). Con el inicio de sesión único, los usuarios inician sesión una vez con una sola cuenta y obtienen acceso a varias aplicaciones. La aplicación puede ser una aplicación web, móvil o de una sola página, independientemente de la plataforma o el nombre de dominio.

Para la configuración de SSO, las aplicaciones están registradas en el tenant de B2C y utilizan la misma política, permitiendo mantener una sesión de usuario entre las aplicaciones. Por ejemplo, si el usuario ingresa sus credenciales en la aplicación A y comparten una política entre múltiples aplicativos, siendo la aplicación B una de ellas, el usuario podrá acceder a la aplicación B sin la necesidad de ingresar nuevamente sus credenciales.   

### Flujo SSO mediante AAD B2C[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso-diagrama.png)

  

**Figura 5.** Diagrama de flujo SSO Azure Active Directory B2C  

Considerando que el usuario ingresó sus credenciales en la aplicación A y accedió de manera satisfactoria. Ahora intenta acceder a la aplicación B.

1. El flujo inicia cuando el usuario hace clic para iniciar sesión en la aplicación B, realizando una solicitud de autenticación de OpenID Connect, que incluye su ID de política B2C en la URL. 
2. 

El motor de políticas valida la solicitud de conexión de OpenID comparando sus parámetros con el registro de la aplicación almacenado.

3. 

El motor de políticas ejecuta la política y evalúa la política especificada en la URL en la memoria y ejecuta sus pasos secuencialmente.

4. 

El motor de políticas examina las cookies de sesión que se establecieron a partir de cualquier autenticación anterior. Encontrará los configurados durante el inicio de sesión en la aplicación A y lo usará para el inicio de sesión único en esta solicitud de autenticación en la aplicación B.

5. 

Suponiendo que la cookie no ha caducado y está dentro del alcance del inicio de sesión único, el motor de políticas evaluará que no es necesario volver a ingresar las credenciales. El motor de políticas completa el recorrido del usuario y emite un token de Azure AD B2C a la aplicación B, y el usuario ha iniciado sesión.

### Del lado de la aplicación:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

El propósito de la siguiente se basa en dos requerimientos: De un lado, que para el ingreso de la segunda aplicación sea mediante la ejecución del evento posterior a la carga de la página y de otro lado, que esta segunda aplicación reciba parámetros en la URL como query parameter, pudiendo ser un token o datos explícitos.

Para la demo se considera como primera aplicación al puerto 6420, desde el cual se realiza una redirección a la segunda aplicación en el puerto 4200. Posterior a la carga de la segunda aplicación se ejecuta el login y extrae los parámetros enviados mediante la redirección entre una y otra aplicación. 

Demo SSO: [https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso](https://bitbucket.org/telefonica-peru/ng-poc-aad-b2c-sso)

Configuración cacheLocation

```
```

```
```

| 1 | cacheLocation: ‘LocalStorage’ |
| --- | --- |

Para esta PoC, se tiene los valores insertados en el proyecto, dependerá de la mesa en la implementación de SSO el uso de funciones apropiadas y que se adapten al flujo de su desarrollo. A continuación, lo que se verá en la demo en el proyecto del puerto 4200:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 | window.onload = function () {       if (location.href.match(/dni/)) {         let login = document.getElementById("login")         login.click();       }     }      const queryString = window.location.search;     console.log(queryString);      const urlParams = new URLSearchParams(queryString);      const dni = urlParams.get('dni');     console.log(dni);      const correo = urlParams.get('correo');     console.log(correo); |
| --- | --- |

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso.png)

  

**Figura 6.** Diagrama de flujo SSO Azure Active Directory B2C  

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso2.png)

  

**Figura 7.** Ejecución de demo en puertos 6420 y 4200 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/frontend/assets/guideline/az-active-dir/sso3.png)

  

**Figura 8.** Prueba SSO accediendo al puerto 4200

### Soporte:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

Comunicarte con Alberto Arenas al correo: [alberto.arenas@telefonica.com](mailto:alberto.arenas@telefonica.com)

### Enlaces de referencia:[](14_AZURE%20ACTIVE%20DIRECTORY%20B2C.md)

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy](https://docs.microsoft.com/es-es/azure/active-directory-b2c/session-behavior?pivots=b2c-custom-policy)

- [https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows](https://docs.microsoft.com/es-es/azure/active-directory-b2c/implicit-flow-single-page-application#:~:text=Azure%20AD%20B2C%20extends%20the,and%20profile%20management%20user%20flows)
