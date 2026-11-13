---
id: "HU-MAS-095"
title: "Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-IP-GRUPAL-HUB"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/orden_de_compra_ip_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "Menú Principal -> Módulo Administrativo -> Orden De Compra IP Grupal"
  permission_db_id: 451
  endpoint: "/SolicitudOcBolsa/getBandeja"
target_architecture:
  frontend: "Angular 18+ (Standalone Hub Dashboard / Angular Material Cards / Dynamic RBAC Directives)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Virtual Threads)"
status: "Generated"
priority: "Medium"
estimate_story_points: 6.00
estimated_hours:
  analysis: 6.00
  development: 6.00
  architecture: 2.00
  testing: 4.00
  total: 18.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-095

## Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-095`
* **Título:** Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-OC-IP-GRUPAL-HUB`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/orden_de_compra_ip_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** Ninguno (Punto de entrada raíz del módulo de Órdenes de Compra Grupales)
* **Estimación:** **6.00 Story Points** (18.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Gestor Móvil Telefónica / Analista GETEC (Finanzas) / Supervisor de Finanzas.
* **Quiero:** Acceder a una consola centralizadora protegida por el permiso padre DB `451` que articule y enrute de forma interactiva y segura hacia los 3 submódulos operacionales de Órdenes de Compra en modalidad Grupal (Bandeja Regular de Consulta, Bandeja de Quiebres y Atención Masiva de Solicitudes Batch SAP), habilitando condicionalmente cada opción según los privilegios RBAC del usuario.
* **Para:** Contar con un punto de entrada único, intuitivo y estandarizado que organice el ciclo de vida de las bolsas de compra en Más Despliegue, garantizando que cada perfil (Gestor de Obra o Analista Financiero) acceda exclusivamente a las funciones autorizadas sin dispersión de enlaces ni fallos de seguridad.

---

## 2. Reglas de Negocio Oficiales (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** El Hub enruta hacia submódulos especializados que aplican la distinción contable obligatoria entre CAPEX (PEP 2) y OPEX (CECO/Cuenta).
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal):** Articula la gobernanza integral de bolsas de compra que consolidan obras hijas bajo un único contenedor presupuestario ante SAP ERP.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** Centraliza los submódulos que gestionan techos presupuestales y topes financieros de contratación.
* **`RN-MAS-020` (Transición de Estado Condicional de Itemplan Bolsa):** Supervisa el ciclo de vida coordinado entre bolsas y solicitudes (`REGISTRADO` $\rightarrow$ `PDT. OC` $\rightarrow$ `EN OBRA`).
* **`RN-MAS-021` (Fast-Track y Asignación Directa de OC Bolsa a Obras Hijas):** Facilita el acceso directo hacia el submódulo de Atención Masiva que transiciona masivamente obras hijas a `EN OBRA`.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal y Contrato Marco):** Enrutamiento condicionado a la existencia de contratos marco activos y verificación preventiva de saldos.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera):** Conecta con la liquidación batch sujeta a márgenes de tolerancia financiera paramétricos.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Circuitos Masivos):** Segrega rigurosamente la Bandeja Regular, la Bandeja de Quiebres y la Atención Masiva para evitar colisiones y carreras transaccionales.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados y Trazabilidad Inmutable):** Asegura que el flujo de navegación respete la secuencia formal de estados y conserve auditoría de accesos.
* **`RN-GLO-002` (Autenticación y Rol Activo RBAC/JWT):** Requiere sesión activa y posesión obligatoria del scope `mas_despliegue:solicitud_oc_grupal:hub:read` (Permiso Padre DB `451`).

---

## 3. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-MAS-095 @smoke @happy_path
Escenario: Acceso y visualización exitosa del Hub de Orden de Compra Grupal con privilegios completos
  Dado que el usuario autenticado cuenta con el scope padre "mas_despliegue:solicitud_oc_grupal:hub:read"
  Y posee los scopes correspondientes para Bandeja Regular, Quiebres y Atención Masiva
  Cuando navega hacia la ruta "/mas-despliegue/administrativo/oc-grupal-hub"
  Entonces el sistema renderiza el Dashboard Hub "pnlHubOcGrupal"
  Y despliega habilitadas las 3 tarjetas operativas: "Bandeja de Orden de Compra Grupal", "Bandeja de Quiebres Presupuestales" y "Atención Masiva de Solicitudes (Batch SAP)"
  Y cada tarjeta muestra el badge "Acceso Habilitado" y su respectivo botón de navegación interactivo

@HU-MAS-095 @positive @navigation
Escenario: Navegación contextual hacia la Bandeja Regular
  Dado que el usuario visualiza el Hub de OC Grupal
  Cuando hace clic en el botón "btnAccederBandejaRegular"
  Entonces el Angular Router realiza la transición inmediata hacia "/mas-despliegue/administrativo/bandeja-oc-grupal"
  Y preserva el contexto de autenticación y permisos

@HU-MAS-095 @alternative @partial_permissions
Escenario: Visualización con permisos parciales (Gestor de Obra sin privilegios de Quiebres)
  Dado que un Gestor Móvil cuenta con scope "mas_despliegue:solicitud_oc_grupal:hub:read" pero carece de "mas_despliegue:solicitud_oc_grupal:quiebre:read"
  Cuando accede al Hub de navegación
  Entonces el sistema despliega habilitadas las tarjetas de "Bandeja Regular" y "Atención Masiva"
  Y renderiza la tarjeta de "Bandeja de Quiebres" en estilo atenuado con el badge "Solo Finanzas"
  Y mantiene deshabilitado el botón "btnAccederBandejaQuiebres" impidiendo el acceso a dicha consola

@HU-MAS-095 @negative @security
Escenario: Bloqueo de acceso por carecer del permiso padre del módulo
  Dado que un usuario autenticado no posee el scope "mas_despliegue:solicitud_oc_grupal:hub:read"
  Cuando intenta acceder directamente a la URL del Hub
  Entonces el guardia de seguridad intercepta la petición
  Y deniega el acceso desplegando la notificación oficial "MSG-MAS-OCG-017"
  Y redirige al usuario a la página de inicio
```

---

## 4. Diseño Funcional y Flujo Operativo

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario selecciona 'Orden De Compra IP Grupal'"]) --> CheckAuth{"¿Sesión Activa?"}
    CheckAuth -- "No" --> RedirectLogin["🔴 Redirigir a Login (MSG-MAS-OCG-001)"]
    CheckAuth -- "Sí" --> CheckParentPerm{"¿Scope Padre DB 451 Activo?<br>(hub:read)"}
    CheckParentPerm -- "No" --> DenyHub["🔴 Bloquear Acceso al Hub (MSG-MAS-OCG-017)"]
    CheckParentPerm -- "Sí" --> RenderHub["1. Renderiza Dashboard Hub (pnlHubOcGrupal)"]
    
    RenderHub --> EvalSubmodules["2. Evalúa Scopes Específicos por Tarjeta"]
    
    EvalSubmodules --> Card1["Tarjeta 1: Bandeja Regular<br>(bandeja:read - DB 452)"]
    EvalSubmodules --> Card2["Tarjeta 2: Bandeja Quiebres<br>(quiebre:read - DB 453)"]
    EvalSubmodules --> Card3["Tarjeta 3: Atención Masiva<br>(atencion_masiva:write - DB 451/452)"]
    
    Card1 --> Nav1["Navega a /bandeja-oc-grupal (HU-MAS-088)"]
    Card2 --> Nav2["Navega a /bandeja-quiebres-oc-grupal (HU-MAS-092)"]
    Card3 --> Nav3["Navega a /atencion-masiva-oc-grupal (HU-MAS-085)"]

    classDef proceso fill:#1e293b,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc;
    classDef decision fill:#0f172a,stroke:#f59e0b,stroke-width:1.5px,color:#f8fafc;
    classDef inicioFin fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5;
    classDef error fill:#4c0519,stroke:#f43f5e,stroke-width:1.5px,color:#ffe4e6;

    class RenderHub,EvalSubmodules,Card1,Card2,Card3,Nav1,Nav2,Nav3 proceso;
    class CheckAuth,CheckParentPerm decision;
    class Inicio inicioFin;
    class RedirectLogin,DenyHub error;
```

---

## 5. Arquitectura Técnica y Contrato de Servicio

### 5.1 Endpoint REST de Consulta de Opciones y Métricas Rápidas
* **Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc-grupal/hub/opciones`
* **Microservicio:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Seguridad:** Requiere OAuth2 Bearer Token con scope `mas_despliegue:solicitud_oc_grupal:hub:read`.
* **Respuesta 200 OK:**
  ```json
  {
    "moduloPadre": "ORDEN_DE_COMPRA_IP_GRUPAL",
    "permisoPadre": 451,
    "usuario": "calvarado",
    "submodulos": [
      {
        "id": "BANDEJA_REGULAR",
        "titulo": "Bandeja de Orden de Compra Grupal",
        "descripcion": "Monitoreo multicriterio de solicitudes regulares, auditoría de desglose de obras hijas en modal y desvío a quiebres.",
        "rutaFrontend": "/mas-despliegue/administrativo/bandeja-oc-grupal",
        "scopeRequerido": "mas_despliegue:solicitud_oc_grupal:bandeja:read",
        "permisoLegacyId": 452,
        "habilitado": true,
        "conteoPendientes": 14
      },
      {
        "id": "BANDEJA_QUIEBRES",
        "titulo": "Bandeja de Quiebres Presupuestales",
        "descripcion": "Evaluación técnica de bolsas retenidas por déficit de fondos y dictamen de liberación transaccional por GETEC.",
        "rutaFrontend": "/mas-despliegue/administrativo/bandeja-quiebres-oc-grupal",
        "scopeRequerido": "mas_despliegue:solicitud_oc_grupal:quiebre:read",
        "permisoLegacyId": 453,
        "habilitado": true,
        "conteoPendientes": 3
      },
      {
        "id": "ATENCION_MASIVA",
        "titulo": "Atención Masiva de Solicitudes (Batch SAP)",
        "descripcion": "Carga de archivos Excel para creación, edición o anulación de OC y orquestación Fast-Track hacia EN OBRA.",
        "rutaFrontend": "/mas-despliegue/administrativo/atencion-masiva-oc-grupal",
        "scopeRequerido": "mas_despliegue:solicitud_oc_grupal:atencion_masiva:write",
        "permisoLegacyId": 451,
        "habilitado": true,
        "conteoPendientes": 0
      }
    ]
  }
  ```

---

## 6. Enlaces de Navegación y Entregables Relacionados

* 📄 **Especificación Funcional Detallada:** [`HU-MAS-095-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-095/HU-MAS-095-funcional.md)
* 🌐 **Visor Funcional Interactivo:** [`HU-MAS-095-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-095/HU-MAS-095-funcional.html)
* ⚙️ **Especificación Técnica Detallada (SDD):** [`HU-MAS-095-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-095/HU-MAS-095-tecnica.md)
* 🌐 **Visor Técnico Interactivo (SDD):** [`HU-MAS-095-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-095/HU-MAS-095-tecnica.html)
* 📁 **Carpeta de Assets:** [`assets/`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-095/assets/)

