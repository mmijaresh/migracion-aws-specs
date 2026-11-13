---
id: HU-MAS-053
title: "Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Certificación y Compras CAPEX)"
domain: mas_despliegue
bounded_context: administrativo
parent_flow: "FLUJO-MAS-ADM-SOL-MAS-CAPEX"
parent_epic: "HL-134"
prerequisites: []
successor_stories:
  - "HU-MAS-054"
  - "HU-MAS-055"
  - "HU-MAS-056"
  - "HU-MAS-057"
applicable_business_rules:
  - "RN-MAS-007"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "upMasiCreOcMen"
  permission_db_id: 307
  endpoint: "/cf_certificacion/C_creacion_solicitud_oc_menu"
target_architecture:
  frontend: "Angular 18+ (Standalone Components / Reactive Navigation Hub / Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Spring Security 6.3"
status: Generated
priority: Medium
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-053 -- Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `administrativo`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Ruta Legacy:** `/upMasiCreOcMen` (Permiso DB: `307`) $\longrightarrow$ `/cf_certificacion/C_creacion_solicitud_oc_menu`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la **Consola Hub Centralizadora y Menú Dinámico** para la gestión masiva de solicitudes de Orden de Compra (**OC**) vinculadas a inversiones de capital (**CAPEX**) en Más Despliegue. Provee un portal institucional normado y seguro para que los gestores de red móvil (Telefónica e Integratel) canalicen en lote las solicitudes contractuales hacia la cola de atención financiera de GETEC y SAP ERP:
1. **Punto de Entrada Unificado y Segregado:** Centraliza el acceso y la distribución hacia las tres modalidades batch habilitadas: Creación de OC inicial (`upMasiOcCre`), Edición de OC por variación de cotización (`upMasiCreOcEdi`) y Anulación de OC (`upMasiCreOcAnul`).
2. **Bloqueo Mandatorio de Certificación Directa por Gobernanza (`RN-MAS-007`, `RN-MAS-008`):** Mantiene la opción de certificación en estado inactivo y bloqueado (`disabled: true`), garantizando que la certificación solo se dispare mediante la validación técnica en campo y la suscripción secuencial del acta digital visada.
3. **Control de Acceso Perfilado RBAC/ABAC (`RN-GLO-002`):** Protege la vista mediante guards reactivos en Angular 18+ y `@PreAuthorize` en Spring Boot 3 exigiendo el scope `mas_despliegue:solicitud_oc_capex:menu:read`.
4. **Gobierno Presupuestal CAPEX (`RN-MAS-010`):** Canaliza exclusivamente requerimientos de inversión de capital asociados a elementos `PEP 1` y `PEP 2` con producto estándar de telecomunicaciones `5000045046` (`config_id_producto_capex`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel (`ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`).
* **Quiero:** Acceder a una consola centralizada de gestión masiva de solicitudes de compra CAPEX que presente las opciones batch autorizadas (Creación, Edición y Anulación) y mantenga bloqueada la certificación directa.
* **Para:** Canalizar de forma ordenada, homogénea y normada los lotes de compra hacia el área financiera de GETEC, evitando registros manuales unitarios y cumpliendo con la gobernanza de compras corporativas.

### 1.3 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_PRESUPUESTAL`.
* **Contrato de Seguridad OAuth2 / OIDC:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_capex:menu:read`
  * **Claims Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend:** Ruta `/solicitudes-oc-capex/menu` protegida con `AuthGuard`. Si el usuario carece del permiso, se deniega el acceso y se redirige a login con la alerta `MSG-MAS-GMC-002`.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-MAS-053 @administrativo @solicitudes_oc @menu_hub @smoke @happy_path
Característica: Consola Hub y Menú Dinámico de Gestión Masiva de Solicitudes de Orden de Compra CAPEX

  Antecedentes:
    Dado que el usuario se encuentra autenticado en HubLean
    Y cuenta con el rol activo "ROLE_GESTOR_MOVIL"
    Y posee el claim de seguridad con el scope "mas_despliegue:solicitud_oc_capex:menu:read"

  @happy_path
  Escenario: Acceso exitoso a la consola Hub y renderizado de modalidades batch
    Cuando navega hacia la ruta "/solicitudes-oc-capex/menu"
    Entonces el sistema valida satisfactoriamente el token JWT y los permisos RBAC
    Y despliega el panel contenedor "pnlHubGestionMasivaOc" con la cabecera institucional
    Y puebla el selector "cboTipoSolicitudMasiva" con las modalidades de Creación, Edición y Anulación
    Y el botón "btnIrAOpcion" se inicializa en estado deshabilitado

  @business_rule @governance
  Escenario: Inhabilitación mandatoria de la opción de certificación directa en el menú
    Dado que el gestor visualiza el selector desplegable "cboTipoSolicitudMasiva"
    Cuando abre la lista de opciones
    Entonces la opción "CERTIFICACION (NO DISPONIBLE POR GOBERNANZA)" se exhibe en estado inactivo ("disabled = true")
    Y muestra un tooltip explicativo señalando que la certificación exige firmas digitales jerárquicas previas según "RN-MAS-007" y "RN-MAS-008"

  @negative @security
  Escenario: Bloqueo de acceso por carencia de scope o sesión expirada
    Dado que un usuario intenta acceder a "/solicitudes-oc-capex/menu" sin el scope "mas_despliegue:solicitud_oc_capex:menu:read"
    Cuando la solicitud alcanza el API Gateway o el guard de frontend
    Entonces el sistema deniega el acceso respondiendo HTTP 403 Forbidden
    Y redirige al usuario a la pantalla de login con el mensaje "MSG-MAS-GMC-002": "Acceso denegado: no cuenta con privilegios para Gestión Masiva de Orden Compra CAPEX."

  @alternative @reactivity
  Escenario: Habilitación reactiva del botón de acción al seleccionar una modalidad válida
    Dado que el gestor se encuentra en la consola hub con el botón "btnIrAOpcion" deshabilitado
    Cuando selecciona en "cboTipoSolicitudMasiva" la opción "CREACION (upMasiOcCre)"
    Entonces el formulario reactivo actualiza su estado
    Y habilita inmediatamente el botón "btnIrAOpcion" para permitir el despacho operativo
```

---

## 3. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-007` (Secuencia Jerárquica Estricta de Firmas Digitales):** La suscripción del Acta de Certificación exige el cumplimiento de la secuencia jerárquica obligatoria (Jefe EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP). Prohíbe la generación abierta de solicitudes de certificación por lote sin actas suscritas.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** La certificación de OC (`tipo_solicitud = 3`) solo puede transicionar a estado pendiente cuando el 100% de las firmas digitales se hayan completado y las adendas de edición previas hayan sido atendidas en SAP ERP.
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Este hub gobierna exclusivamente solicitudes de inversión de capital (**CAPEX**) vinculadas a elementos `PEP 1` y `PEP 2` y producto estándar de telecomunicaciones `5000045046` (`config_id_producto_capex`).
* **`RN-GLO-001` (Auditoría Inmutable):** Todo acceso a la consola y despacho de modalidad registra trazabilidad inmutable de usuario, perfil y timestamp en los logs estructurados del microservicio.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Requiere sesión activa y posesión del scope `mas_despliegue:solicitud_oc_capex:menu:read`.

---

## 4. Arquitectura y Especificación Técnica Resumida

### 4.1 Endpoints y Contratos REST

* **`GET /api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones`:**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_capex:menu:read')")`
  * **Respuesta 200 OK:**
    ```json
    {
      "modulo": "GESTION_MASIVA_OC_CAPEX",
      "opciones": [
        {
          "codigo": "upMasiOcCre",
          "nombre": "CREACION",
          "descripcion": "Generación masiva de solicitudes de creación de OC para obras en estado PDT. OC con cotización aprobada.",
          "habilitado": true,
          "rutaDestino": "/solicitudes-oc-capex/creacion-masiva"
        },
        {
          "codigo": "upMasiCreOcEdi",
          "nombre": "EDICION",
          "descripcion": "Generación masiva de adendas de edición de OC para obras liquidadas con variaciones de costo.",
          "habilitado": true,
          "rutaDestino": "/solicitudes-oc-capex/edicion-masiva"
        },
        {
          "codigo": "upMasiCreOcAnul",
          "nombre": "ANULACION",
          "descripcion": "Generación masiva de solicitudes de anulación de posiciones de compra desestimadas.",
          "habilitado": true,
          "rutaDestino": "/solicitudes-oc-capex/anulacion-masiva"
        },
        {
          "codigo": "CERTIFICACION",
          "nombre": "CERTIFICACION",
          "descripcion": "No disponible para generación masiva directa. Requiere validación técnica y firmas digitales jerárquicas.",
          "habilitado": false,
          "motivoBloqueo": "GOBERNANZA_FIRMAS_RN_MAS_007_008",
          "rutaDestino": null
        }
      ]
    }
    ```

### 4.2 Arquitectura Frontend (Angular 18+ Signals)
* **Componente:** `HubGestionMasivaOcComponent` (Standalone).
* **Manejo de Estado:** `selectedOption = signal<string>('')`, `menuOpciones = signal<MenuOpcionDto[]>([])`.
* **Ruta:** `/solicitudes-oc-capex/menu`.

### 4.3 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Móvil / Integratel
    participant UI as Angular 18 (HubGestionMasivaOc)
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as SolicitudOcMenuController
    participant Service as SolicitudOcMenuService

    Gestor->>UI: 1. Navega hacia /solicitudes-oc-capex/menu
    UI->>APIGW: 2. GET /api/v1/mas-despliegue/solicitudes-oc-capex/menu-opciones
    APIGW->>APIGW: 3. Valida Bearer JWT y Scope mas_despliegue:solicitud_oc_capex:menu:read
    APIGW->>Ctrl: 4. Despacha solicitud autorizada
    Ctrl->>Service: 5. obtenerMenuOpciones()
    Service-->>Ctrl: 6. Catálogo estructurado (Creación, Edición, Anulación y Certificación inhabilitada)
    Ctrl-->>APIGW: 7. HTTP 200 OK con payload de opciones
    APIGW-->>UI: 8. Renderiza panel pnlHubGestionMasivaOc y selector cboTipoSolicitudMasiva
    Gestor->>UI: 9. Selecciona modalidad "CREACION"
    UI->>UI: 10. Signal actualiza selectedOption y habilita btnIrAOpcion
    Gestor->>UI: 11. Clic en "IR A OPCION" (btnIrAOpcion)
    UI->>UI: 12. Despacha navegación interna hacia /solicitudes-oc-capex/creacion-masiva (HU-MAS-054)
```

---

## 5. Matriz de Trazabilidad y Riesgos

### 5.1 Matriz de Trazabilidad
| Requerimiento Funcional | Regla de Negocio | Componente UI / Frontend | Servicio / Backend | Endpoint REST | Criterio de Aceptación |
|---|---|---|---|---|---|
| Acceso y Autorización Hub | `RN-GLO-002` | `pnlHubGestionMasivaOc` | `SolicitudOcMenuController` | `GET /menu-opciones` | Escenario 1 (Acceso exitoso) |
| Inhabilitación de Certificación | `RN-MAS-007`, `RN-MAS-008` | `cboTipoSolicitudMasiva` | `SolicitudOcMenuService` | `GET /menu-opciones` | Escenario 2 (Gobernanza firmas) |
| Bloqueo de Acceso No Autorizado | `RN-GLO-002` | `AuthGuard` | Spring Security | `GET /menu-opciones` | Escenario 3 (Bloqueo 403) |
| Reactividad de Selección | Catálogo Canónico | `btnIrAOpcion` | Frontend Signals | N/A | Escenario 4 (Habilitación reactiva) |

### 5.2 Gestión de Riesgos y Mitigación
* **Riesgo 1: Intento de bypass de interfaz para forzar certificación masiva sin firmas.**  
  *Mitigación:* El backend del microservicio no expone ningún endpoint de ingestión masiva de certificación directa en este flujo; cualquier solicitud batch de certificación directa es rechazada por diseño de bounded context.
* **Riesgo 2: Desactualización de catálogos o rutas destino al refactorizar sub-consolas.**  
  *Mitigación:* El frontend consume dinámicamente las rutas y metadatos desde el endpoint `/menu-opciones`, garantizando desacoplamiento y consistencia ante cambios en la topología de navegación.

