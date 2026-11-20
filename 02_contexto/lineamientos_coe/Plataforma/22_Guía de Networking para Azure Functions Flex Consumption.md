---
title: "Guía de Networking para Azure Functions Flex Consumption"
module: "Plataforma"
source_html: "22.html"
---

## Menú de Navegación


### Vista General
- [¿A que nos referimos con plataformas?](02_%C2%BFA%20que%20nos%20referimos%20con%20plataformas.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/platform/overview/roadmap/)

---

# Guía de Networking para Azure Functions Flex Consumption[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

| **Autor** | **Fecha** | **Versión** |
| --- | --- | --- |
| Marlin Meneses | 11 de septiembre de 2026 | 1.0 |

## 1. Definición[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

### 1.1 Azure Functions Flex Consumption[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Flex Consumption es un plan de hospedaje de Azure Functions, basado en Linux, que combina el modelo de facturación serverless (pago por uso) con capacidades de personalización antes reservadas a los planes Premium/Dedicated: integración con redes virtuales, selección del tamaño de memoria por instancia y escalado rápido a gran escala.

### 1.2 Modelo de networking de Flex Consumption[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

A diferencia de los planes Premium (donde cada instancia consume una IP dedicada de la subnet), Flex Consumption usa un **pool de gateways de red administrados por la plataforma**: estos gateways —internos a la infraestructura de Flex Consumption— consumen las IPs de la subnet integrada para servir a todas las apps conectadas a ella. Esta arquitectura de multiplexado de IPs es la razón por la que el dimensionamiento de subnet difiere de otros planes.

Azure Functions expone dos direcciones de tráfico relevantes para el diseño de red:

- **Salida (outbound) — VNet Integration regional**: permite que la función acceda a recursos dentro de la VNet, en VNets peereadas, vía Service Endpoints, ExpressRoute o Private Endpoints. Requiere una subnet **delegada** a `Microsoft.App/environments` (a diferencia de Premium/Dedicated, que delegan a `Microsoft.Web/serverFarms`), y que el resource provider `Microsoft.App` esté registrado en la suscripción.
- **Entrada (inbound) — Private Endpoint**: el acceso privado entrante se resuelve con un **Private Endpoint** sobre el recurso `sites` de la función, enlazado a la zona DNS privada estándar de la plataforma (`privatelink.azurewebsites.net`, en el propio Resource Group del equipo/ambiente — nunca con prefijo de equipo: el CNAME que genera Azure para el Private Endpoint siempre apunta al nombre estándar, sin importar cómo se haya nombrado la zona).

**Requisitos/restricciones clave de la subnet de salida:**

| Escenario | CIDR recomendado | IPs utilizables | Nota |
| --- | --- | --- | --- |
| Una sola función Flex | `/27` | 27 | Tamaño mínimo soportado |
| Varias funciones Flex compartiendo subnet | `/26` | 59 | Recomendado para alta escala (1000+ instancias) |

- La subnet no puede reutilizarse para private/service endpoints ni estar delegada a otro plan o servicio.
- No se puede compartir subnet entre un entorno de Azure Container Apps y una app Flex Consumption.
- Los nombres de subnet no pueden contener guion bajo (`_`).

Fuente: [Azure Functions networking options – Flex Consumption plan](https://learn.microsoft.com/azure/azure-functions/functions-networking-options), [Create and manage function apps in the Flex Consumption plan](https://learn.microsoft.com/azure/azure-functions/flex-consumption-how-to)

## 2. Arquitectura del activo interno[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Para aprovisionar esta capa de networking de forma repetible por equipo/ambiente, se construyeron **dos módulos de Terraform independientes** en el repositorio [`azure-platform-iac`](https://bitbucket.org/integratelperu/azure-platform-iac/src/main/function-flex-cons/terraform/) (código de la Capa 2; la Capa 1 vive en la carpeta hermana `networking-function-flex-cons/terraform/`), desplegados por separado vía Jenkins:

| Módulo | Propósito | Se ejecuta |
| --- | --- | --- |
| `networking-function-flex-cons` | Crea (o referencia) las subnets outbound/inbound, la zona DNS privada y los recursos de monitoreo compartidos (Log Analytics + App Insights) | Una vez por equipo/ambiente (o cuando cambian los segmentos de red) |
| `function-flex-cons` | Crea el Storage Account, el Service Plan, la Function App Flex Consumption, las asignaciones RBAC, el Private Endpoint y los registros DNS de una función puntual | Una vez por cada función desplegada |

### 2.1 Capa 1 — `networking-function-flex-cons`[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Recursos gestionados:

- **Subnets** (`azurerm_subnet`), condicionadas por la variable `create_subnets`:

  - Si `create_subnets = true`: crea `SNET-<team>-outbound-<env>` (delegada a `Microsoft.App/environments`) y `SNET-<team>-endpoint-<env>`.
  - Si `create_subnets = false`: las lee como `data` (ya existentes).

- **Zona DNS privada** (`data.azurerm_private_dns_zone`): se referencia la zona **estándar** `privatelink.azurewebsites.net` ya existente en el propio `RG-<team>-<env>` del equipo/ambiente (no en un RG separado). Es un comportamiento de la plataforma Azure, no de cómo se provisionan recursos por equipo: el CNAME que Azure genera para el Private Endpoint siempre resuelve contra este nombre estándar.
- **Monitoreo compartido**, condicionado por `create_monitoring`: Log Analytics Workspace (`LAW-<team>-<env>`) y Application Insights (`AI-<team>-<env>`). Solo la primera función de un equipo/ambiente debe crearlos (`create_monitoring = true`); el resto los referencia como `data`.

### 2.2 Capa 2 — `function-flex-cons`[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Recursos gestionados (siempre lee subnets y monitoreo existentes de la Capa 1, vía `data`):

- **Storage Account**, condicionado por `create_storage`: crea uno nuevo o referencia uno existente. Se crea además un `azurerm_storage_container` (`deployment`) donde se aloja el paquete de la función.
- **Service Plan** `PLAN-FN-<team>-<function_name>-<env>`, SKU `FC1` (Flex Consumption).
- **Function App Flex Consumption** (`azurerm_function_app_flex_consumption`), nombre `FN-<team>-<function_name>-<env>`:

  - Identidad `SystemAssigned`.
  - `virtual_network_subnet_id` apuntando a la subnet outbound de la Capa 1.
  - `site_config` con conexión a Application Insights. La regla de `ip_restriction` que permitía la IP de una máquina de Jenkins-AD ya decomisionada quedó comentada (no eliminada); por defecto el sitio principal deniega todo tráfico público (`ip_restriction_default_action = "Deny"`), quedando accesible solo vía el Private Endpoint dentro de la VNet.
  - `app_settings` combina el JSON provisto por el pipeline con la config de storage vía identidad administrada.

- **RBAC** sobre la identidad de la función: `Storage Blob Data Contributor` y `Storage Account Contributor` (scope: storage account), y `Key Vault Secrets User` (scope: `KV-<team>-<env>`), para poder usar referencias de Key Vault en `app_settings` sin manejar secretos explícitos.
- **Private Endpoint** (`PE-<team>-<function_name>-<env>`) sobre el subresource `sites`, en la subnet inbound de la Capa 1.
- **Registros DNS tipo A** en la zona privada: uno para la función y otro para la consola Kudu/SCM (necesaria para despliegues), ambos apuntando a la IP del Private Endpoint.

### 2.3 Provider[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Ambos módulos usan `azurerm ~> 5.0`. El salto de versión se hizo en el commit [`068145a`](https://bitbucket.org/integratelperu/azure-platform-iac/commits/068145a) — *"migra provider azurerm a v5 y corrige azurerm_private_dns_a_record"* — que ajustó:

- `provider.tf` en ambos stacks: `version ">= 4.0.0"` → `"~> 5.0"` (evita saltar sin control a una futura v6.x).
- `main.tf`: los recursos `azurerm_private_dns_a_record.fn_record` y `.fn_scm_record` pasan de `zone_name` + `resource_group_name` a `private_dns_zone_id` (esquema requerido por el provider v5).
- `.terraform.lock.hcl` versionado en `azurerm 5.4.0` con hashes para linux/windows/darwin.
- `.gitignore` con reglas estándar de Terraform (`.terraform/`, `*.tfstate`, `*.tfplan`) con excepción explícita para `.terraform.lock.hcl`.

Además, se declara un provider alias `genesis_sub` para escenarios que requieran operar sobre la suscripción de Genesis (p.ej. vincular DNS a una VNet en otra suscripción).

### 2.4 Diagrama de arquitectura[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

![Arquitectura de Function Flex Consumption](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/azure-function-flex/azure-function-flex-arquitectura.png)

## 3. Prerrequisitos y limitaciones conocidas[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Antes de ejecutar los pipelines, tener en cuenta:

- **La VNet y la zona DNS privada deben existir de antemano.** Ambos módulos las referencian como `data`, no las crean. La zona DNS privada es siempre `privatelink.azurewebsites.net` (patrón estándar de la plataforma, sin prefijo de equipo) dentro del propio `RG-<team>-<env>`, y debe estar **previamente vinculada** a la VNet vía un Virtual Network Link — el recurso `azurerm_private_dns_zone_virtual_network_link` existe en el código pero está comentado, por lo que ese vínculo debe garantizarse por fuera de este módulo (o descomentarse y completarse con el RG/VNet real si se decide gestionarlo aquí).
- **El resource provider `Microsoft.App` debe estar registrado** en la suscripción del equipo antes de crear la subnet delegada; si no, la delegación falla al aplicar.
- **El Private Endpoint no usa `private_dns_zone_group` automático.** Ese bloque está comentado en `azurerm_private_endpoint.pe`; el registro en DNS se resuelve manualmente con los recursos `azurerm_private_dns_a_record` (uno para la función, otro para `*.scm`) apuntando a la IP del PE. Si se necesita el enlazado automático de Azure, hay que descomentar ese bloque.
- **El nombre final de la función no puede superar 32 caracteres** (`FN-<team>-<function_name>-<env>`); el pipeline de la Capa 2 lo valida y falla antes de tocar Terraform si se excede.
- **`create_monitoring` debe activarse solo una vez por equipo/ambiente.** Si dos ejecuciones lo dejan en `true` para el mismo `team`+`env`, Terraform intentará crear un Log Analytics Workspace / Application Insights con un nombre ya existente y fallará.
- **La subnet delegada a Flex Consumption no puede compartirse con un entorno de Azure Container Apps**, ni reutilizarse para otros private/service endpoints (restricción de la plataforma, no del módulo).

## 4. Pipelines Jenkins[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Ambos pipelines corren en el agente `genesisTerraformLatest`, con `disableConcurrentBuilds()`, y usan credenciales de Service Principal por equipo/ambiente (`azure-<team>-<env>`, tipo Azure Service Principal). Se ubican en `Plataforma > platform_dev > deploy-networking-function-flex` y `Plataforma > platform_dev > deploy-infra-function-flex`.

### 4.1 `deploy-networking-function-flex` (Capa 1)[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Job: [jenkins.genesiswebapps.net/.../deploy-networking-function-flex](https://jenkins.genesiswebapps.net/view/Plataforma/job/platform_dev/job/deploy-networking-function-flex/)

Parámetros:

| Parámetro | Descripción |
| --- | --- |
| `TEAM` | Equipo, poblado dinámicamente desde `az-flex-config.json` |
| `VNET_ADDRESS` | Rango de red de la VNet |
| `SNET_OUTBOUND_ADDRESS` | Rango de la subnet outbound |
| `SNET_ENDPOINT_ADDRESS` | Rango de la subnet endpoint (inbound) |
| `CREATE_SUBNETS` | `true` si las subnets no existen aún, `false` si ya existen |
| `CREATE_MONITORING` | `true` solo para la primera función del equipo/ambiente |

![Parámetros del pipeline deploy-networking-function-flex](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/azure-function-flex/deploy-networking-function-flex-parametros.png)

Flujo: resuelve la suscripción del equipo desde `az-priv-teams.json` → login con el Service Principal correspondiente → `terraform init` contra el backend remoto (`RG-<team>-<env>` / `sc<team>tfstate<env>` / contenedor `tfstate`, key `function-flex-cons/networking-<team>-<env>.tfstate`) → reemplaza placeholders del `.tfvars` con `sed` → `terraform plan` + `apply -auto-approve`.

![Stage view del pipeline deploy-networking-function-flex](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/azure-function-flex/deploy-networking-function-flex.png)

### 4.2 `deploy-infra-function-flex` (Capa 2)[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

Job: [jenkins.genesiswebapps.net/.../deploy-infra-function-flex](https://jenkins.genesiswebapps.net/view/Plataforma/job/platform_dev/job/deploy-infra-function-flex/)

Parámetros adicionales sobre los de la Capa 1: `FUNCTION_NAME`, `RUNTIME_VERSION` (lista `java 21` / `python 3.13`, extensible en `az-flex-config.json`), `FUNCTION_MEMORY` (512/2048/4096 MB), `INSTANCE_COUNT` (1–10), `APP_SETTINGS` (JSON de variables de entorno, soporta referencias `@Microsoft.KeyVault(...)`).

![Parámetros del pipeline deploy-infra-function-flex](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/azure-function-flex/deploy-infra-function-flex-parametros.png)

Validación propia: el pipeline calcula `FN-<team>-<function>-<env>` y falla si supera **32 caracteres** (límite de Azure para el nombre de Function App).

El resto del flujo es análogo a la Capa 1, con `key=function-flex-cons/<team>-<function>-<env>.tfstate` en el backend.

![Stage view del pipeline deploy-infra-function-flex](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/platform/assets/guideline/miscellaneous/azure-functions/azure-function-flex/deploy-infra-function-flex.png)

## 5. Convenciones de nomenclatura[](22_Gu%C3%ADa%20de%20Networking%20para%20Azure%20Functions%20Flex%20Consumption.md)

| Recurso | Patrón |
| --- | --- |
| Resource Group | `RG-<team>-<env>` |
| VNet | `VNET-<team>-<env>` |
| Subnet outbound | `SNET-<team>-outbound-<env>` |
| Subnet inbound (PE) | `SNET-<team>-endpoint-<env>` |
| Storage Account (backend tfstate) | `sc<team>tfstate<env>` |
| Log Analytics Workspace | `LAW-<team>-<env>` |
| Application Insights | `AI-<team>-<env>` |
| Service Plan | `PLAN-FN-<team>-<function_name>-<env>` |
| Function App | `FN-<team>-<function_name>-<env>` (≤ 32 caracteres) |
| Private Endpoint | `PE-<team>-<function_name>-<env>` |
| Key Vault | `KV-<team>-<env>` |
| Zona DNS privada | `privatelink.azurewebsites.net`, en el propio `RG-<team>-<env>` |
