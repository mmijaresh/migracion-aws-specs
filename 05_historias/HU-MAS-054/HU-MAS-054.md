---
id: HU-MAS-054
title: "Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Certificación y Compras CAPEX)"
domain: mas_despliegue
bounded_context: administrativo
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-053"
successor_stories:
  - "HU-MAS-055"
  - "HU-MAS-056"
  - "HU-MAS-057"
applicable_business_rules:
  - "RN-MAS-007"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcMen"
  permission_db_id: 307
  endpoint: "goToOption()"
target_architecture:
  frontend: "Angular 18+ (Reactive Router / Dynamic Dispatcher / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Spring Security 6.3"
status: Generated
priority: Medium
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-054 -- Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `administrativo`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Ruta Legacy:** `/upMasiCreOcMen` (Permiso DB: `307`) $\longrightarrow$ función JS `goToOption()`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente reactivo de **selección, validación y despacho operativo** de modalidades de generación masiva de órdenes de compra (**OC**) bajo financiamiento de capital (**CAPEX**) en Más Despliegue. Provee el motor de enrutamiento dinámico que evalúa la opción elegida por el gestor de red móvil, asegura la validez del estado del formulario y canaliza la transición fluida hacia las sub-consolas batch correspondientes:
1. **Validación Previa al Despacho:** Verifica que la modalidad seleccionada no sea vacía (`MSG-MAS-GMC-003`) ni corresponda a opciones restringidas o deshabilitadas (`MSG-MAS-GMC-004`).
2. **Despacho Reactivo sin Recarga (Angular Router):** Ejecuta la transición de vista mediante el enrutador de Angular 18+ hacia las sub-consolas hijas:
   * `upMasiOcCre` $\longrightarrow$ `/solicitudes-oc-capex/creacion-masiva` ([`HU-MAS-055`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-055/HU-MAS-055.md)).
   * `upMasiCreOcEdi` $\longrightarrow$ `/solicitudes-oc-capex/edicion-masiva` ([`HU-MAS-056`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-056/HU-MAS-056.md)).
   * `upMasiCreOcAnul` $\longrightarrow$ `/solicitudes-oc-capex/anulacion-masiva` ([`HU-MAS-057`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-057/HU-MAS-057.md)).
3. **Gobernanza de Certificación y Firmas (`RN-MAS-007`, `RN-MAS-008`):** Impide cualquier intento de despacho hacia procesos de certificación abierta en lote, preservando la exclusividad del circuito de firmas digitales jerárquicas.
4. **Protección Perimetral y Auditoría (`RN-GLO-002`):** Valida la vigencia de la sesión y emite feedback visual inmediato (spinner de despacho y notificación de redirección `MSG-MAS-INF-054`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel (`ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`).
* **Quiero:** Seleccionar la modalidad de compra batch deseada y pulsar el botón "IR A OPCION", obteniendo validación inmediata y despacho directo hacia la sub-consola especializada.
* **Para:** Acceder ágilmente al formulario de importación masiva correspondiente sin errores de navegación ni pérdida de contexto operativo.

### 1.3 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2 / OIDC:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:menu:dispatch`
  * **Claims Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-MAS-054 @administrativo @solicitudes_oc @dispatch @smoke @happy_path
Característica: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX

  Antecedentes:
    Dado que el usuario autenticado posee el rol "ROLE_GESTOR_MOVIL"
    Y cuenta con el scope activo "mas_despliegue:solicitud_oc_capex:menu:dispatch"
    Y se encuentra en la consola Hub de gestión masiva ("HU-MAS-053")

  @happy_path @creation
  Escenario: Despacho exitoso hacia la sub-consola de Creación Masiva de Solicitudes OC
    Dado que el gestor selecciona la opción "CREACION (upMasiOcCre)" en "cboTipoSolicitudMasiva"
    Cuando hace clic en el botón "btnIrAOpcion"
    Entonces el sistema valida que la opción es conforme y habilitada
    Y despliega el spinner de despacho "spnDespachoRuta"
    Y emite la notificación informativa "MSG-MAS-INF-054" con modalidad "CREACION"
    Y transiciona la navegación hacia la ruta "/solicitudes-oc-capex/creacion-masiva"

  @happy_path @edition
  Escenario: Despacho exitoso hacia la sub-consola de Edición Masiva de Solicitudes OC
    Dado que el gestor selecciona la opción "EDICION (upMasiCreOcEdi)" en "cboTipoSolicitudMasiva"
    Cuando hace clic en el botón "btnIrAOpcion"
    Entonces el sistema valida la opción y transiciona la navegación hacia la ruta "/solicitudes-oc-capex/edicion-masiva"

  @happy_path @cancellation
  Escenario: Despacho exitoso hacia la sub-consola de Anulación Masiva de Solicitudes OC
    Dado que el gestor selecciona la opción "ANULACION (upMasiCreOcAnul)" en "cboTipoSolicitudMasiva"
    Cuando hace clic en el botón "btnIrAOpcion"
    Entonces el sistema valida la opción y transiciona la navegación hacia la ruta "/solicitudes-oc-capex/anulacion-masiva"

  @negative @validation
  Escenario: Bloqueo de despacho por omisión de selección de modalidad
    Dado que el selector "cboTipoSolicitudMasiva" se encuentra en estado inicial vacío
    Cuando el usuario intenta accionar el botón "btnIrAOpcion"
    Entonces el sistema detiene la navegación
    Y despliega la alerta oficial "MSG-MAS-GMC-003": "Debe seleccionar una opción para continuar."
    Y el usuario permanece en la consola Hub sin alteración de ruta

  @negative @governance
  Escenario: Bloqueo de despacho ante intento de selección forzada de opción restringida
    Dado que un usuario manipula el DOM intentando seleccionar la opción inhabilitada "CERTIFICACION"
    Cuando hace clic en "btnIrAOpcion"
    Entonces el dispatcher de navegación rechaza la acción
    Y emite la alerta "MSG-MAS-GMC-004": "La opción seleccionada no está disponible para generación masiva directa."
    Y no se produce ningún cambio de ruta
```

---

## 3. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-007` (Secuencia Jerárquica Estricta de Firmas Digitales):** Prohíbe cualquier intento de despacho hacia procesos de certificación masiva abierta sin respaldo de firmas digitales jerárquicas previas.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** Inhabilita la selección y despacho hacia transacciones de certificación desfasadas de las adendas de edición previas.
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Garantiza que las rutas de despacho correspondan estrictamente a sub-consolas parametrizadas para inversión CAPEX con producto estándar `5000045046`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Valida la vigencia de la sesión y pertenencia a roles autorizados antes de autorizar el salto de ruta.

---

## 4. Arquitectura y Especificación Técnica Resumida

### 4.1 Endpoint de Validación de Despacho (Spring Boot 3)
* **`POST /api/v1/mas-despliegue/solicitudes-oc-capex/validar-opcion`:**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:menu:dispatch')")`
  * **Payload Request:**
    ```json
    {
      "codigoModalidad": "upMasiOcCre"
    }
    ```
  * **Respuesta 200 OK:**
    ```json
    {
      "valido": true,
      "codigoModalidad": "upMasiOcCre",
      "rutaDestino": "/solicitudes-oc-capex/creacion-masiva",
      "mensaje": "Modalidad autorizada para despacho batch."
    }
    ```
  * **Respuesta 400 Bad Request / 422 Unprocessable Entity:**
    ```json
    {
      "valido": false,
      "codigoMensaje": "MSG-MAS-GMC-004",
      "mensaje": "La opción seleccionada no está disponible para generación masiva directa."
    }
    ```

### 4.2 Arquitectura Frontend (Angular 18+ Dispatcher Service)
* **Servicio:** `SolicitudOcDispatcherService` con método `despachar(codigo: string): Observable<boolean>`.
* **Enrutamiento:** `Router.navigate([rutaDestino])` con manejo de estados de carga (`isNavigating = signal(false)`).

### 4.3 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil / Integratel
    participant UI as Angular 18 (Hub / Selector)
    participant Dispatcher as SolicitudOcDispatcherService
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as SolicitudOcDispatchController
    participant Router as Angular Router

    Gestor->>UI: 1. Selecciona "upMasiOcCre" en selector
    Gestor->>UI: 2. Clic en "IR A OPCION" (btnIrAOpcion)
    UI->>UI: 3. Sanitiza valor seleccionado y activa spinner spnDespachoRuta
    UI->>Dispatcher: 4. despachar("upMasiOcCre")
    Dispatcher->>APIGW: 5. POST /validar-opcion (Payload: codigoModalidad)
    APIGW->>APIGW: 6. Valida JWT y Scope mas_despliegue:solicitud_oc_capex:menu:dispatch
    APIGW->>Ctrl: 7. Despacha solicitud de validación
    Ctrl-->>APIGW: 8. HTTP 200 OK (valido: true, rutaDestino: '/creacion-masiva')
    APIGW-->>Dispatcher: 9. Confirmación de validación
    Dispatcher->>Router: 10. Router.navigate(['/solicitudes-oc-capex/creacion-masiva'])
    Router-->>UI: 11. Carga componente destino (HU-MAS-055)
    UI-->>Gestor: 12. Despliega interfaz de Creación Masiva
```

---

## 5. Matriz de Trazabilidad y Riesgos

### 5.1 Matriz de Trazabilidad
| Requerimiento Funcional | Regla de Negocio | Componente UI / Frontend | Servicio / Backend | Endpoint REST | Criterio de Aceptación |
|---|---|---|---|---|---|
| Despacho a Creación Masiva | `RN-MAS-010` | `btnIrAOpcion` | `SolicitudOcDispatcherService` | `POST /validar-opcion` | Escenario 1 (Creación masiva) |
| Despacho a Edición Masiva | `RN-MAS-010` | `btnIrAOpcion` | `SolicitudOcDispatcherService` | `POST /validar-opcion` | Escenario 2 (Edición masiva) |
| Despacho a Anulación Masiva | `RN-MAS-010` | `btnIrAOpcion` | `SolicitudOcDispatcherService` | `POST /validar-opcion` | Escenario 3 (Anulación masiva) |
| Bloqueo Selección Vacía | Catálogo Canónico | `cboTipoSolicitudMasiva` | Frontend Validator | N/A | Escenario 4 (Selección vacía) |
| Bloqueo Certificación Forzada | `RN-MAS-007`, `RN-MAS-008` | `cboTipoSolicitudMasiva` | `SolicitudOcDispatchController` | `POST /validar-opcion` | Escenario 5 (Bloqueo certificación) |

### 5.2 Gestión de Riesgos y Mitigación
* **Riesgo 1: Intentos de navegación directa forzada por URL en el navegador hacia sub-consolas.**  
  *Mitigación:* Cada sub-consola destino (`HU-MAS-055`, `HU-MAS-056`, `HU-MAS-057`) cuenta con su propio `CanActivate` guard específico, impidiendo accesos no autorizados aun si el usuario teclea la URL directamente.
* **Riesgo 2: Pérdida de estado de sesión durante la transición de ruta.**  
  *Mitigación:* La autenticación stateless basada en interceptor HTTP con Bearer JWT preserva el contexto de seguridad de forma transparente en toda la navegación.

