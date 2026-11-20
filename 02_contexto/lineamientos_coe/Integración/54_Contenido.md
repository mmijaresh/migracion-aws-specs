---
title: "Contenido"
module: "Integración"
source_html: "54.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

**Versión en deprecación.** Este esquema (client assertion firmada en Azure Key Vault con Azure Function JWKS, starter 3.3.1) se está deprecando y sigue disponible solo para soporte. Para desarrollos nuevos y migraciones usar [Token M2M con federación de Kubernetes (AKS y EKS hacia 3Scale y APIM)](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md).

## Token M2M - Manual de Integración[](54_Contenido.md)

**Audiencia:** este manual es de uso exclusivo del equipo de **Integración**. Describe el registro
del cliente en **Keycloak** y la publicación del producto/aplicación en **3Scale**. Para el uso de
la librería por parte de los equipos, ver la guía principal
[Autenticación M2M con Client Assertions](52_Contenido.md). Para el
aprovisionamiento de la Azure Function y Key Vault, ver el
[Manual de Ingeniería](53_Contenido.md).

# Contenido[](54_Contenido.md)

[1. Keycloak](54_Contenido.md)\
[2. 3Scale](54_Contenido.md)\
[3. Correspondencia de valores (checklist)](54_Contenido.md)

## 1. []()Keycloak[](54_Contenido.md)

El microservicio se autentica con **client assertion (private_key_jwt)** en lugar de
`client_secret`. Requiere:

- **Cliente confidencial** en el realm (ej. `3scale-dev`) con `grant_type=client_credentials` y
  autenticación por firma JWT (`client_assertion_type=jwt-bearer`).
- **Client ID** (ej. `b4787749`): va en `genesis.token-m2m.auth.client-id` y se emite como `iss` y
  `sub`.
- **Fuente de llaves (JWKS)** del cliente apuntando al endpoint expuesto por `afn-genesis-jwks` (vía
  APIM). El `kid` y el algoritmo (**RS256**) deben coincidir con el header del JWT.
- **Token endpoint**:
  `https://<keycloak-host>/realms/<realm>/protocol/openid-connect/token`.

### 1.1. Registro del cliente[](54_Contenido.md)

En el realm correspondiente, sección **Clients**, se registra (o ubica) el cliente OpenID Connect
del microservicio:

![Keycloak - Clients list](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/kc-01-clients-list.png)

### 1.2. Autenticación por Signed JWT[](54_Contenido.md)

En la pestaña **Credentials** del cliente, el **Client Authenticator** debe ser **Signed Jwt**
(autenticación por client assertion firmada). El algoritmo de firma es **RS256**.

![Keycloak - Credentials Signed JWT](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/kc-03-credentials-signed-jwt.png)

### 1.3. Fuente de llaves (JWKS)[](54_Contenido.md)

En la pestaña **Keys** del cliente se habilita **Use JWKS URL** (`On`) y se indica la **JWKS URL**
expuesta por `afn-genesis-jwks` a través de APIM. Con esto, Keycloak descarga la llave pública para
validar la firma de la client assertion (y la vuelve a descargar automáticamente cuando ve un `kid`
desconocido durante la autenticación del cliente).

![Keycloak - Keys / JWKS URL](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/kc-02-keys-jwks-url.png)

### 1.4. Parámetros del intercambio[](54_Contenido.md)

Parámetros que envía la librería al token endpoint (form-urlencoded):

| Parámetro | Valor |
| --- | --- |
| `grant_type` | `client_credentials` |
| `client_id` | El client ID registrado |
| `client_assertion_type` | `urn:ietf:params:oauth:client-assertion-type:jwt-bearer` |
| `client_assertion` | El JWT firmado |

## 2. []()3Scale[](54_Contenido.md)

En 3Scale se modela el acceso como un **Product** (la API, ej. PIU) con su **Application / Client
ID** (la aplicación cliente autorizada, enlazada con el cliente de Keycloak). 3Scale valida el
`access_token` (integración OIDC) y enruta a la API de negocio en RCO/OCP. Endpoint tipo:
`https://apis.itelcorp.net.pe:443/PIU`.

La creación/renovación de credenciales de 3Scale se solicita por **equipo** y **microservicio**.

### 2.1. Product[](54_Contenido.md)

Vista general del **Product** (ej. `AksAD-Eklin`), autenticado por **OpenID Connect** e integrado a
través de un **Self-managed Gateway**:

![3Scale - Product Overview](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-01-product-overview.png)

### 2.2. Application Plan[](54_Contenido.md)

El producto expone al menos un **Application Plan** que rige el acceso de las aplicaciones:

![3Scale - Application Plans](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-02-application-plans.png)

### 2.3. Application y credenciales[](54_Contenido.md)

La **Application** representa la aplicación cliente autorizada (enlazada con la cuenta y el cliente
de Keycloak):

![3Scale - Applications listing](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-03-applications-listing.png)

En el detalle de la aplicación se observan las **API Credentials** (el `Client ID` debe coincidir
con el cliente de Keycloak):

![3Scale - Application credentials](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-04-application-credentials.png)

### 2.4. Integración (APIcast)[](54_Contenido.md)

En **Integration → Configuration** se define el ruteo del gateway (APIcast): reglas de mapeo,
ubicación de credenciales y las URL de los ambientes (Staging/Production):

![3Scale - Integration configuration](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-05-integration-configuration.png)

Reglas de mapeo (**Mapping Rules**) que asocian los patrones de ruta con los métodos/metrics:

![3Scale - Mapping rules](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-06-mapping-rules.png)

**Backend** con la URL base privada de la API de negocio y su ruta pública:

![3Scale - Backends](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/3scale-07-backends.png)

## 3. []()Correspondencia de valores (checklist)[](54_Contenido.md)

| Concepto | Microservicio (`application.yml`) | Azure Function | Keycloak / 3Scale |
| --- | --- | --- | --- |
| Identificador de la llave (`kid`) | `genesis.token-m2m.vault.key-id` | `AZURE_KEYVAULT_KEY_NAME` | `kid` del JWKS registrado |
| Key Vault | `genesis.token-m2m.vault.endpoint` | `AZURE_KEYVAULT_URL` | — |
| Client ID | `genesis.token-m2m.auth.client-id` | — | Client ID en Keycloak / Application en 3Scale |
| Token endpoint | `genesis.token-m2m.auth.token-endpoint` | — | Realm de Keycloak |
| Audience | `genesis.token-m2m.auth.audience` | — | `aud` esperado por Keycloak |
