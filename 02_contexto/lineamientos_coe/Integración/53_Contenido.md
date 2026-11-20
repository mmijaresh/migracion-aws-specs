---
title: "Contenido"
module: "Integración"
source_html: "53.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es Integración?](02_%C2%BFQu%C3%A9%20es%20Integraci%C3%B3n.md)
- [Roadmap](03_Roadmap.md)

---

**Versión en deprecación.** Este esquema (client assertion firmada en Azure Key Vault con Azure Function JWKS, starter 3.3.1) se está deprecando y sigue disponible solo para soporte. Para desarrollos nuevos y migraciones usar [Token M2M con federación de Kubernetes (AKS y EKS hacia 3Scale y APIM)](51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md).

## Token M2M - Manual de Ingeniería[](53_Contenido.md)

**Audiencia:** este manual es de uso exclusivo del equipo de **Ingeniería**. Describe el
aprovisionamiento de la infraestructura en Azure (Azure Function JWKS, Azure Key Vault, Managed
Identities) y el despliegue con el pipeline. Para el uso de la librería por parte de los equipos,
ver la guía principal [Autenticación M2M con Client Assertions](52_Contenido.md).

# Contenido[](53_Contenido.md)

[1. Componentes e identidades](53_Contenido.md)\
[2. Prerrequisito: Workload Identity y la UAMI del clúster](53_Contenido.md)\
[3. Azure Function JWKS (afn-genesis-jwks)](53_Contenido.md)\
[4. Creación de la Azure Function (Flex Consumption)](53_Contenido.md)\
[5. Permisos sobre Azure Key Vault](53_Contenido.md)\
[6. Despliegue con el pipeline de Jenkins](53_Contenido.md)\
[7. Orden recomendado de despliegue](53_Contenido.md)

## 1. []()Componentes e identidades[](53_Contenido.md)

La solución conecta tres zonas de red: **Azure** (microservicios en AKS, Azure Function y Key
Vault), la **DMZ** (Keycloak y la API de 3Scale) y **RCO/OCP** (API de negocio final).

Se usan dos Managed Identities distintas, cada una con el mínimo privilegio:

- **Microservicio → Azure Key Vault**: **Managed Identity de usuario (UAMI)**, con permiso `sign`
  para firmar el hash del JWT.
- **Azure Function → Azure Key Vault**: **Managed Identity asignada por el sistema
  (system-assigned)**, con permiso de lectura para exponer la llave pública (JWKS).

En ambos casos el código usa `DefaultAzureCredential`, que resuelve la Managed Identity en tiempo de
ejecución. No hay secretos ni certificados en la configuración.

## 2. []()Prerrequisito: Workload Identity y la UAMI del clúster[](53_Contenido.md)

**Importante:** antes de desplegar el microservicio con M2M, es imprescindible validar que el
clúster de AKS tenga habilitado el flujo de **Workload Identity con OIDC**. Si no lo tiene, el pod
no podrá resolver la identidad y `DefaultAzureCredential` fallará al firmar en Key Vault.

### 2.1. Validar o habilitar Workload Identity[](53_Contenido.md)

1. **Validar** que el AKS ya tenga habilitado el OIDC Issuer y Workload Identity (por ejemplo, en el
   portal de Azure: AKS → *Security configuration*, o revisando que exista el ServiceAccount
   `workload-identity-<team>` en el namespace del equipo).
2. Si **no** está habilitado, ejecutar el pipeline **`aks-workload`** (job del
   `iacGestionPipeline`, en `gestioniac_<env>`). Este pipeline habilita el OIDC Issuer y Workload
   Identity sobre un clúster ya existente y crea los recursos de identidad necesarios.

Parámetros del pipeline `aks-workload`:

- **TEAM**: la mesa (ej. `visor`, `genesis`).
- **ACTION**: `enable` para habilitar/crear la identidad de workload (también soporta
  `list / install / uninstall / upgrade`).
- **IDENTIFIER**: `Default` para la identidad de workload por defecto (no asociada a base de datos).
  Las opciones `CosmoDB / PosgretSQL / MySQL` son para identidades dedicadas al acceso a esas bases
  de datos.

![Pipeline aks-workload en Jenkins](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/12-aks-workload-pipeline.png)

### 2.2. Qué crea el pipeline[](53_Contenido.md)

Con `IDENTIFIER=Default`, el pipeline `aks-workload` crea (de forma idempotente):

- La **Managed Identity de usuario (UAMI)**: **`MI-<team>-aks-<env>`** (ej. `MI-genesis-aks-dev`).
- El **ServiceAccount** `workload-identity-<team>` en el namespace del equipo, anotado con el
  `client-id` de esa UAMI.
- La **federated credential** que une la UAMI con ese ServiceAccount.

Con `IDENTIFIER` = `CosmoDB/PosgretSQL/MySQL`, los nombres llevan sufijo
(`MI-<team>-<cdb|psql|mysql>-<env>`, `workload-identity-<team>-<cdb|psql|mysql>`), pensados para
identidades por base de datos.

### 2.3. Asignar el permiso en Key Vault (paso manual)[](53_Contenido.md)

**El pipeline `aks-workload` NO asigna permisos sobre Key Vault.** Solo crea la identidad, el
ServiceAccount y la federación. El permiso para firmar debe asignarse **manualmente**.

En el portal de Azure, sobre el Key Vault correspondiente (ej. `KV-genesis-dev`):

1. Ir a **Access policies → Create**.
2. En **Key Permissions**, otorgar como mínimo **Sign** (y **Verify** si se requiere) a la identidad
   **`MI-<team>-aks-<env>`**.
3. Guardar.

En la lista de **Access policies** del Key Vault debe quedar la identidad `MI-<team>-aks-<env>` con
sus Key Permissions asignados:

![Access policies del Key Vault con MI-team-aks-env](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/13-keyvault-access-policies-mi.png)

**Nota (Key Vaults con RBAC):** si el Key Vault está configurado con el modelo de permisos
**Azure RBAC** en lugar de *Access policies*, el paso equivalente es asignar a la identidad
`MI-<team>-aks-<env>` el rol **Key Vault Crypto User** (que incluye la operación `sign`), desde
**Access control (IAM) → Add role assignment**. Los ambientes que usan *Access policies* siguen el
procedimiento de arriba.

Sin este permiso, la operación de firma (`sign`) contra Key Vault devolverá un error de acceso
(403), aunque la identidad y el ServiceAccount estén correctamente configurados.

## 3. []()Azure Function JWKS (`afn-genesis-jwks`)[](53_Contenido.md)

`afn-genesis-jwks` es una Azure Function (Node.js / TypeScript) que expone la **llave pública** en
formato **JWKS**. Keycloak la consulta (a través de APIM) para validar la firma de las client
assertions. Lee la llave desde Azure Key Vault con una **Managed Identity system-assigned**; nunca
maneja la llave privada.

- **Método / ruta**: `GET /api/jwks` (auth level `anonymous`; solo expone material público).
- **Cache**: la respuesta incluye `Cache-Control: public, max-age=900` (15 min).

### Variables de entorno (App Settings)[](53_Contenido.md)

| Variable | Ejemplo | Descripción |
| --- | --- | --- |
| `AZURE_KEYVAULT_URL` | `https://kv-genesis-dev.vault.azure.net/` | URL del Key Vault que contiene la llave. |
| `AZURE_KEYVAULT_KEY_NAME` | `m2m-key-poc` | Nombre de la llave. Se publica como `kid` en el JWKS. |

`AZURE_KEYVAULT_KEY_NAME` debe coincidir con `genesis.token-m2m.vault.key-id` del microservicio.

## 4. []()Creación de la Azure Function (Flex Consumption)[](53_Contenido.md)

En despliegues estándar, la infraestructura y el despliegue del código se realizan con el
[pipeline de Jenkins](53_Contenido.md). Los siguientes pasos corresponden al aprovisionamiento manual en el
portal de Azure.

**1. Crear la Function App (plan Flex Consumption)**

![Creación de Azure Function en Flex Consumption](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/01-create-function-flex.png)

**2. Asignar el Storage**

![Asignación de Storage](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/02-storage-assignment.png)

**3. Configurar el acceso público**

![Public Access](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/03-public-access.png)

**4. Configurar las variables de entorno (App Settings)**

Agrega `AZURE_KEYVAULT_URL` y `AZURE_KEYVAULT_KEY_NAME`:

![Add Environments](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/04-app-settings-environments.png)

**5. Habilitar la Managed Identity (system-assigned)**

![Identity system-assigned](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/05-identity-system-assigned.png)

## 5. []()Permisos sobre Azure Key Vault[](53_Contenido.md)

**1. Otorgar acceso al Key Vault (RBAC)**

![Access Policies RBAC](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/06-keyvault-access-rbac1.png)

![Access Policies RBAC](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/06-keyvault-access-rbac2.png)

![Access Policies RBAC](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/06-keyvault-access-rbac3.png)

**2. Crear la llave asimétrica en Key Vault**

![Creamos la llave asimétrica](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/07-create-asymmetric-key.png)

**3. Configurar los permisos de la llave**

Los permisos requeridos son **`sign`** y **`verify`**:

![Permisos sign y verify](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/integration/assets/guideline/genesis-framework/token-m2m/08-key-permissions-sign-verify.png)

### Resumen de permisos sobre Key Vault[](53_Contenido.md)

| Identidad | Componente | Operaciones necesarias |
| --- | --- | --- |
| Managed Identity system-assigned | `afn-genesis-jwks` | Lectura de la llave (parte pública). |
| Managed Identity de usuario (UAMI) | Microservicio en AKS | `sign` (firmar el hash del JWT). |

## 6. []()Despliegue con el pipeline[](53_Contenido.md)

El despliegue de la Azure Function JWKS se realiza con el pipeline **autogestionado** de Azure
Functions Node, común a todas las Azure Functions desarrolladas en Node.js / TypeScript. Su
funcionamiento (etapas, configuración de flujos y generación del pipeline por equipo) se documenta en
la guía principal:
[Autenticación M2M con Client Assertions — Despliegue con el pipeline](52_Contenido.md).

## 7. []()Orden recomendado de despliegue[](53_Contenido.md)

1. **Validar** que el clúster de AKS tenga habilitado el flujo de Workload Identity con OIDC; en su
   defecto, ejecutar el pipeline `aks-workload` (`ACTION=enable`, `IDENTIFIER=Default`), que crea la
   UAMI `MI-<team>-aks-<env>`, el ServiceAccount `workload-identity-<team>` y la federación
   (ver [sección 2](53_Contenido.md)).
2. Crear la llave asimétrica en Azure Key Vault (permisos `sign` y `verify`).
3. **Asignar manualmente** en las *Access policies* del Key Vault el permiso **Sign** (Key
   Permissions) a la UAMI `MI-<team>-aks-<env>` (ver [sección 2.3](53_Contenido.md)).
4. Desplegar la Azure Function JWKS con el pipeline y configurar sus variables de entorno.
5. Habilitar la Managed Identity (system-assigned) de la Function y darle acceso de lectura al Key
   Vault.
6. Publicar el JWKS a través de APIM y registrarlo en Keycloak (ver
   [Manual de Integración](54_Contenido.md)).
7. Desplegar el microservicio con el starter configurado (ver
   [guía principal](52_Contenido.md)).
