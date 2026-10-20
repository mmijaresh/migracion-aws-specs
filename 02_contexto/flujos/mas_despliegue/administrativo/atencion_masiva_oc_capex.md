---
flow_id: "FLUJO-MAS-ADM-OC-MAS-CAPEX"
name: "Flujo Administrativo: Hub de Atención Masiva de Orden de Compra CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.1.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-ADM-016"
    - "HU-MAS-ADM-017"
    - "HU-MAS-ADM-018"
    - "HU-MAS-ADM-019"
    - "HU-MAS-ADM-020"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "upMasiOcMen"
  permission_db_id: 301
  controller: "controllers/cf_certificacion/C_registro_oc_solicitud_masivo_menu.php"
  view: "views/vf_certificacion/v_registro_oc_solicitud_masivo_menu.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-MAS-016"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Hub de Atención Masiva de Orden de Compra CAPEX (`/upMasiOcMen`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-CAPEX`  
> **Propósito Operativo:** Consola centralizadora y hub de navegación para la selección y despacho de las modalidades de atención y actualización masiva de Órdenes de Compra financiadas bajo gasto de capital (CAPEX) en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/upMasiOcMen` (Permiso DB: `301` - Atención Masiva de Orden Compra CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar el punto de entrada unificado y la distribución operativa para los procesos de conciliación, atención y actualización masiva de solicitudes de Orden de Compra (OC) bajo financiamiento de capital (**CAPEX**) en Más Despliegue.

Este módulo opera como el menú distribuidor para el equipo financiero de **GETEC (Gestión Económica)** y administradores presupuestales, garantizando que el usuario autenticado acceda de forma controlada a las **cinco modalidades transaccionales activas** de carga batch según sus privilegios en el árbol de permisos de transporte (`permisosArbolTransporte`):

1. **CREACIÓN MASIVA (`/upMasiOc`):** Carga en lote de Cestas, Números de OC y Costo SAP para solicitudes de Creación en estado `PENDIENTE`, auditando tolerancia ($\le 1.00$ PEN), unicidad de OC y ausencia de quiebres activos (`RN-MAS-023`, `RN-MAS-024`), transitando las obras hacia `EN OBRA`. (Ver flujo detallado: [atencion_masiva_creacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_capex.md)).
2. **EDICIÓN MASIVA (`/upMasiOcDev`):** Carga masiva de montos de Costo SAP conciliados y número de OC, actualizando el maestro de obra y liberando solicitudes de certificación en espera (`estado = 4` a `PENDIENTE`) (`RN-MAS-006`, `RN-MAS-008`). (Ver flujo detallado: [atencion_masiva_edicion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_capex.md)).
3. **ANULACIÓN MASIVA (`/upMasiOcAnul`):** Procesamiento en lote de bajas de posiciones de compra solicitadas (`CODIGO SOLICITUD` y `ORDEN COMPRA`), regularizando el expediente y actualizando la solicitud a `ATENDIDO`. (Ver flujo detallado: [atencion_masiva_anulacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_anulacion_oc_capex.md)).
4. **CERTIFICACIÓN MASIVA (`/upMasiOcCert`):** Ingesta en lote de Códigos Oficiales de Certificación contable para solicitudes con actas suscritas y aprobadas por el 100% de firmantes digitales (`idEstadoFirma = 5`), transitando los Itemplans hacia `CERTIFICADO`. (Ver flujo detallado: [atencion_masiva_certificacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_capex.md)).
5. **TRANSICIÓN MASIVA DE ACTAS (`/upMasiOcToPenCert`):** Regularización en lote de solicitudes en espera de acta (`estado = 5`) hacia estado `PENDIENTE` (`estado = 1`) tras la confirmación de firmas digitales. (Ver flujo detallado: [atencion_masiva_transicion_actas_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_capex.md)).

*(Nota de Dominio `obra2.1`: La opción `CANCELACION` con ruta `/upMasiOcCan` se encuentra deshabilitada/comentada en la plantilla de interfaz `v_registro_oc_solicitud_masivo_menu.php`)*.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso y Selección de Modalidad en Hub** | **A / R** | **A / R** | I | **S** (Valida Permiso 301 en Árbol) |
| **2. Enrutamiento a Sub-Consola de Carga Batch** | **A / R** | **A / R** | I | **R** (Redirige a Sub-Consola) |
| **3. Carga y Procesamiento de Archivo Excel** | **A / R** | **A / R** | I | **R** (Valida Archivo y Persiste) |
| **4. Notificación y Registro de Auditoría Delta** | I | I | I | **R** (Registra Log Atómico) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Validación de Seguridad"]
        start_node(["🟢 Inicio: Acceso a /upMasiOcMen"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 301?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir"]
        check_permiso -- "Sí" --> load_menu["📋 Desplegar Consola con Selector selectOptionCho"]
    end

    subgraph S2 ["2. Selección y Decisión de Modalidad"]
        load_menu --> select_option["📝 Seleccionar Modalidad en selectOptionCho"]
        select_option --> click_continue["👆 Clic en Botón 'IR A OPCION' (goToOption)"]
        click_continue --> validate_selection{"❓ ¿Opción Válida Seleccionada?"}
        validate_selection -- "No (Vacío)" --> alert_missing["⚠️ Recargar / Exigir Selección"]
        alert_missing --> select_option
        validate_selection -- "Sí" --> branch_route{"❓ ¿Ruta Destino Seleccionada?"}
    end

    subgraph S3 ["3. Despacho hacia Sub-Consolas de Carga Batch Activas"]
        branch_route -- "upMasiOc" --> nav_creacion["🧭 Redirigir a /upMasiOc (Creación Masiva OC)"]
        branch_route -- "upMasiOcDev" --> nav_edicion["🧭 Redirigir a /upMasiOcDev (Edición Masiva OC)"]
        branch_route -- "upMasiOcAnul" --> nav_anulacion["🧭 Redirigir a /upMasiOcAnul (Anulación Masiva OC)"]
        branch_route -- "upMasiOcCert" --> nav_certificacion["🧭 Redirigir a /upMasiOcCert (Certificación Masiva OC)"]
        branch_route -- "upMasiOcToPenCert" --> nav_transicion["🧭 Redirigir a /upMasiOcToPenCert (Transición de Actas)"]
    end

    nav_creacion --> end_node(["🔴 Fin: Redirección Concluida a Sub-Consola"])
    nav_edicion --> end_node
    nav_anulacion --> end_node
    nav_certificacion --> end_node
    nav_transicion --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Gestor GETEC / Administrador
    participant UI as Consola Hub (/upMasiOcMen)
    participant Core as Backend HubLean (C_registro_oc_solicitud_masivo_menu)
    participant LibUtils as Componente lib_utils (RBAC Transporte)
    participant SubConsola as Sub-Consola de Carga Batch Destino

    Note over GETEC,UI: Fase 1: Autenticación y Autorización por Dominio
    GETEC->>UI: 1. Accede a la URL /upMasiOcMen
    UI->>Core: 2. Petición GET /upMasiOcMen
    Core->>Core: 3. Validar sesión activa (usernameSession, idPersonaSession)
    Core->>LibUtils: 4. getHTMLPermisos(permisosArbolTransporte, 308, 301, ID_MODULO_ADMINISTRATIVO)
    LibUtils-->>Core: 5. Retorna hasPermiso = true y opciones HTML
    Core-->>UI: 6. Renderiza vista v_registro_oc_solicitud_masivo_menu con selector selectOptionCho

    Note over GETEC,UI: Fase 2: Selección y Despacho Operativo
    GETEC->>UI: 7. Selecciona modalidad en dropdown (#selectOptionCho)
    GETEC->>UI: 8. Hace clic en botón "IR A OPCION"
    UI->>UI: 9. Ejecuta función goToOption()
    alt Opción Válida Seleccionada
        UI->>SubConsola: 10a. Redirección HTTP hacia la sub-consola (window.location.href = opcion)
        SubConsola-->>GETEC: 11a. Despliega interfaz de carga de archivo Excel (.xls)
    else Opción Vacía
        UI-->>GETEC: 10b. Permanece en vista sin redirección
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de Navegación del Hub
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Modalidad** | `#selectOptionCho` | Select Dropdown (`select2`) | • `&nbsp;` (Vacío / Seleccionar)<br>• `upMasiOc: CREACION`<br>• `upMasiOcDev: EDICION`<br>• `upMasiOcAnul: ANULACION`<br>• `upMasiOcCert: CERTIFICACION`<br>• `upMasiOcToPenCert: PENDIENTE DE ACTA > PENDIENTE` | Obligatorio para continuar. Almacena la clave de ruta relativa de la sub-consola destino. |
| **Botón IR A OPCION** | Botón `.btn-success` | Botón Acción | Texto: "IR A OPCION" | Ejecuta la función JavaScript `goToOption()`. Redirige mediante `window.location.href = option`. |

### 3.2 Matriz de Opciones y Destinos de Sub-Consolas (`obra2.1`)
| Clave de Opción | Texto Desplegado en UI | Módulo / Transacción Asignada | Ruta Destino | Flujo Detallado | Estructura Requerida de Archivo Excel (`.xls`) |
|---|---|---|---|---|---|
| `upMasiOc` | `CREACION` | Carga Masiva de Creación de OC | `/upMasiOc` | [atencion_masiva_creacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_capex.md) | **4 columnas:** `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`. |
| `upMasiOcDev` | `EDICION` | Carga Masiva de Edición de OC | `/upMasiOcDev` | [atencion_masiva_edicion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_capex.md) | **3 columnas:** `CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`. |
| `upMasiOcAnul` | `ANULACION` | Carga Masiva de Anulación de OC | `/upMasiOcAnul` | [atencion_masiva_anulacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_anulacion_oc_capex.md) | **2 columnas:** `CODIGO SOLICITUD`, `ORDEN COMPRA`. |
| `upMasiOcCert` | `CERTIFICACION` | Carga Masiva de Certificación de OC | `/upMasiOcCert` | [atencion_masiva_certificacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_capex.md) | **2 columnas:** `CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`. |
| `upMasiOcToPenCert` | `PENDIENTE DE ACTA > PENDIENTE` | Transición Masiva de Espera a Pendiente | `/upMasiOcToPenCert` | [atencion_masiva_transicion_actas_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_capex.md) | **1 columna:** `CODIGO SOLICITUD`. |
| *`upMasiOcCan`* | *`CANCELACION`* | *Cancelación Masiva de Solicitudes* | *`/upMasiOcCan`* | *(Deshabilitado en menú)* | *(Inactiva en menú: comentada en plantilla `v_registro_oc_solicitud_masivo_menu.php`)*. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-ATM-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a pantalla de autenticación | "Su sesión ha expirado. Ingrese nuevamente al sistema." |
| Usuario sin permiso DB ID 301 asignado | `MSG-MAS-ATM-002` | `$result['hasPermiso'] == false` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login/inicio | "Acceso denegado: no cuenta con privilegios para Atención Masiva de OC CAPEX." |
| Intento de avanzar sin seleccionar modalidad | `MSG-MAS-ATM-003` | `goToOption(): option == ""` | GESTOR GETEC | Permanencia en la pantalla sin navegación | "Seleccione el menu a trabajar y hacer click 'IR A OPCION'" |
| Discrepancia de costo SAP superior a tolerancia en Creación | `MSG-MAS-ATM-004` | `costo_resta > 1` (`C_registro_oc_solicitud_masivo`) | GETEC / FINANZAS | Rechazo de fila en grilla previa | "La diferencia del costo SAP supera la tolerancia de S/ 1.00." |
| Orden de Compra duplicada en otro Itemplan | `MSG-MAS-ATM-005` | `existeItemplanConOC() > 0` | GETEC / OPERACIONES | Bloqueo de asignación de la fila | "La Orden de Compra ya se encuentra asignada a otro Itemplan." |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-ATM-006` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechazo de atención batch | "Tiene una solicitud en quiebre." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** Toda carga batch de creación ejecutada desde `/upMasiOc` debe contener estrictamente los cuatro atributos de sincronización con SAP: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`.
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Las cargas masivas de edición (`upMasiOcDev`) actualizan el costo SAP y sincronizan los compromisos contables del expediente.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** Las solicitudes certificadas en lote (`upMasiOcCert`) verifican que el 100% de los firmantes jerárquicos hayan suscrito el Acta de Certificación (`idEstadoFirma = 5`). Si la obra tenía adenda de edición pendiente (`estado = 4`), la certificación se habilita a estado `PENDIENTE` (`1`) al procesar la edición (`upMasiOcDev`).
* **`RN-MAS-016` (Forzado Invariable de Posición de Ítem: PO = 1):** Para subproyectos parametrizados con posición fija, la atención masiva garantiza la indexación invariable en la posición ordinal `1`.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera en Atención Masiva de OC):** La diferencia absoluta entre el costo registrado en web y el costo reportado por SAP no debe superar la tolerancia de S/ 1.00 ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$ PEN). Solicitudes en moneda extranjera (`USD`) quedan exentas de esta validación por fluctuación cambiaria.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Control de Quiebres Presupuestales en Carga Masiva):** La atención masiva exige que el número de OC no exista en ningún otro Itemplan, que la solicitud esté en estado `PENDIENTE` y que la obra no registre quiebres presupuestales activos. Al asignarse, transita el Itemplan a `EN OBRA`.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda navegación, selección y carga de archivo registra el usuario (`idPersonaSession`), marca de tiempo y traza en base de datos.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El procesamiento masivo bloquea atómicamente los registros de la solicitud para impedir colisiones con administraciones concurrentes en la bandeja individual.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Autenticación RBAC de Transporte y Carga de Menú Dinámico
* **Propósito Operativo:** Validar la identidad del usuario y verificar que cuente con el permiso de Atención Masiva CAPEX (ID `301`), desplegando la consola de navegación correspondiente.
* **Criterios de Entrada:** Credenciales de sesión activa, árbol de permisos de transporte (`permisosArbolTransporte`).
* **Lógica de Decisión y Reglas de Negocio:** Evaluar si `usernameSession` y `idPersonaSession` no son nulos. Invocar `lib_utils::getHTMLPermisos(permisos, 308, 301, ID_MODULO_ADMINISTRATIVO)`. Si `hasPermiso == true`, cargar la vista; caso contrario, redirigir a login (`MSG-MAS-ATM-002`).
* **Resultado y Efecto de Negocio:** Despliegue de la consola web con el selector `#selectOptionCho`.
* 📌 *Traza Legacy de Verificación:* Endpoint `/upMasiOcMen` -> `C_registro_oc_solicitud_masivo_menu::index()`.

#### Capacidad 2: Selección y Despacho Operativo de Modalidad Masiva
* **Propósito Operativo:** Permitir al gestor de GETEC elegir la modalidad de atención masiva que desea procesar y redirigirlo a la sub-consola correspondiente.
* **Criterios de Entrada:** Valor seleccionado en `#selectOptionCho`.
* **Lógica de Decisión y Reglas de Negocio:** Validar que el valor no sea vacío. Validar que pertenezca al catálogo activo de opciones autorizadas (`upMasiOc`, `upMasiOcDev`, `upMasiOcAnul`, `upMasiOcCert`, `upMasiOcToPenCert`). Ejecutar redirección hacia la URL correspondiente.
* **Resultado y Efecto de Negocio:** Apertura de la interfaz especializada para la carga del archivo Excel respectivo.
* 📌 *Traza Legacy de Verificación:* Función JavaScript `goToOption()` en `v_registro_oc_solicitud_masivo_menu.php`.

#### Capacidad 3: Enrutamiento hacia Carga Masiva de Creación OC
* **Propósito Operativo:** Despachar al usuario hacia la consola `/upMasiOc` para la importación en lote de órdenes de compra iniciales (`PDT_OC` a `EN OBRA`).
* **Criterios de Entrada:** Selección de `upMasiOc`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de creación masiva (`RN-MAS-003`, `RN-MAS-023`, `RN-MAS-024`).
* **Resultado y Efecto de Negocio:** Acceso a la interfaz de importación con plantilla de 4 columnas (`CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA`, `COSTO SAP`).
* 📌 *Traza Legacy:* Ruta `/upMasiOc` -> `C_registro_oc_solicitud_masivo`.

#### Capacidad 4: Enrutamiento hacia Carga Masiva de Edición OC
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiOcDev` para la actualización en lote de montos conciliados de Costo SAP (`RN-MAS-006`).
* **Criterios de Entrada:** Selección de `upMasiOcDev`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de edición masiva.
* **Resultado y Efecto de Negocio:** Acceso a la interfaz de edición con plantilla de 3 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`).
* 📌 *Traza Legacy:* Ruta `/upMasiOcDev` -> `C_registro_oc_solicitud_masivo_dev`.

#### Capacidad 5: Enrutamiento hacia Carga Masiva de Certificación OC
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiOcCert` para el registro masivo de códigos de certificación contable (`RN-MAS-008`).
* **Criterios de Entrada:** Selección de `upMasiOcCert`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de certificación masiva, condicionada al 100% de firmas digitales aprobadas.
* **Resultado y Efecto de Negocio:** Acceso a la interfaz de certificación con plantilla de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`).
* 📌 *Traza Legacy:* Ruta `/upMasiOcCert` -> `C_registro_oc_solicitud_masivo_cert`.

#### Capacidad 6: Enrutamiento hacia Sub-Consola de Anulación Masiva
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiOcAnul` para tramitar bajas y regularizaciones de solicitudes de OC en lote.
* **Criterios de Entrada:** Selección de `upMasiOcAnul`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de anulación.
* **Resultado y Efecto de Negocio:** Acceso a la interfaz de anulación masiva con plantilla de 2 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`).
* 📌 *Traza Legacy:* Ruta `/upMasiOcAnul` -> `C_registro_oc_solicitud_masivo_anul`.

#### Capacidad 7: Enrutamiento hacia Transición Masiva de Actas de Certificación
* **Propósito Operativo:** Despachar al usuario hacia `/upMasiOcToPenCert` para regularizar en lote solicitudes en espera de firma digital hacia estado pendiente.
* **Criterios de Entrada:** Selección de `upMasiOcToPenCert`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de transición de actas.
* **Resultado y Efecto de Negocio:** Acceso a la sub-consola de regularización con plantilla de 1 columna (`CODIGO SOLICITUD`).
* 📌 *Traza Legacy:* Ruta `/upMasiOcToPenCert` -> `C_registro_oc_solicitud_masivo_cert_to_pndte`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este hub actúa como compuerta previa y orquestador de navegación hacia los motores de ingesta batch de Más Despliegue:
1. **Sub-Consola de Creación (`/upMasiOc`):** Procesa archivos de 4 columnas, transita solicitudes a `ATENDIDO` y cambia el estado del Itemplan de `PDT_OC` a `EN OBRA` ([atencion_masiva_creacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_capex.md)).
2. **Sub-Consola de Edición (`/upMasiOcDev`):** Actualiza el costo SAP y libera solicitudes de certificación en espera (`estado = 4` a `PENDIENTE`) ([atencion_masiva_edicion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_capex.md)).
3. **Sub-Consola de Anulación (`/upMasiOcAnul`):** Procesa bajas y liberaciones de compras pendientes ([atencion_masiva_anulacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_anulacion_oc_capex.md)).
4. **Sub-Consola de Certificación (`/upMasiOcCert`):** Persiste el código de certificación y transita el Itemplan a `CERTIFICADO` ([atencion_masiva_certificacion_oc_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_capex.md)).
5. **Sub-Consola de Transición de Actas (`/upMasiOcToPenCert`):** Desbloquea solicitudes de espera de acta a pendiente ([atencion_masiva_transicion_actas_capex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_capex.md)).
6. **Sincronización SAP ERP:** Los archivos procesados a través de estas sub-consolas provienen directamente de los reportes de exportación del módulo MM/FI de SAP.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Acceso Conforme al Hub de Atención Masiva (Happy Path):**
  * **Dado que** un analista de GETEC o Administrador cuenta con sesión activa y permiso RBAC `301`,
  * **Cuando** accede a `/upMasiOcMen`,
  * **Entonces** el sistema valida satisfactoriamente los privilegios en `permisosArbolTransporte` y despliega la consola con el selector `#selectOptionCho` conteniendo las 5 modalidades activas.

* **Escenario 2: Despacho Exitoso hacia Sub-Consola de Creación Masiva:**
  * **Dado que** el analista se encuentra en la consola `/upMasiOcMen`,
  * **Cuando** selecciona la opción `upMasiOc: CREACION` y pulsa "IR A OPCION",
  * **Entonces** el sistema ejecuta `goToOption()` y redirige de inmediato a la sub-consola `/upMasiOc`.

* **Escenario 3: Permanencia en Pantalla por Omisión de Selección:**
  * **Dado que** el selector `#selectOptionCho` se encuentra en blanco (opción vacía),
  * **Cuando** el usuario hace clic en el botón "IR A OPCION",
  * **Entonces** el sistema no ejecuta navegación externa y permanece en la consola del hub.

* **Escenario 4: Bloqueo de Acceso por Falta de Permiso 301:**
  * **Dado que** un usuario autenticado carece del permiso DB ID `301`,
  * **Cuando** intenta acceder directamente a `/upMasiOcMen`,
  * **Entonces** el sistema deniega el acceso y lo redirige a la pantalla de login (`MSG-MAS-ATM-002`).
