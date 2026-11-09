---
flow_id: "FL-FIJ-RT-CRECIMIENTO_VERTICAL"
name: "Flujo Oficial de Gestión de Obras de Cableado de Edificios"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
permission_parent_id: 233
module_id: 2
route: "/crecimientovertical"
legacy_controller: "cf_crecimiento_vertical/C_crecimiento_vertical"
legacy_view: "vf_crecimiento_vertical/v_crecimiento_vertical"
legacy_model: "mf_crecimiento_vertical/M_crecimiento_vertical"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-066"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
  - "SISTEMA SAP / GETEC"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-016"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/crecimientovertical"
  controller: "C_crecimiento_vertical"
  method: "index"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: ['v_crecimiento_vertical']
---

# Flujo Oficial de Gestión de Obras de Cableado de Edificios (`/crecimientovertical`)

> **Identificador del Flujo:** `FL-FIJ-RT-CRECIMIENTO_VERTICAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_crecimiento_vertical.php`  
> **Permiso ID:** `100` (Padre `233` - `Crecimiento Vertical`, Módulo: `2`) | **Ruta:** `/crecimientovertical`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-066`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-016`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y especifica la consola central de orquestación, supervisión macro y despacho operativo de expedientes de obras de verticalización en la ruta `/crecimientovertical`. Permite a los Gestores de Obra, Jefes de Obra de las Empresas Colaboradoras (EECC) y Validadores Presupuestales gobernar la evolución integral de las obras adscritas al proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**, asegurando la trazabilidad de las transiciones operativas desde el viabilizado inicial, diseño vertical, permisos municipales/junta de propietarios, cableado riser, hasta la liquidación de obra, circuito de cuatro firmas digitales y certificación contable en SAP.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | GESTOR VR (ID: 78) | HubLean Core (Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso y Consulta Centralizada** | **A / R** | C | I | I | **S** (Valida Permiso DB 100, Padre 233, Módulo 2) |
| **2. Asignación y Diseño Vertical** | I | **A / R** | I | I | **S** (Genera partidas 10001-3 / DC en `planobra_po`) |
| **3. Validación de Cotización de Red** | **A / R** | C | **A** | I | **S** (Emite solicitud de Orden de Compra) |
| **4. Gestión de Licencias y Vales de Reserva** | I | **A / R** | I | **A / R** | **S** (Asocia Grafos y suministra materiales) |
| **5. Liquidación en Campo y Auditoría** | **A / R** | **A / R** | **A** | I | **S** (Valida 4 puntos de control y expediente final) |
| **6. Circuito de Firmas y Certificación SAP** | **A / R** | **A / R** | I | I | **S** (Sincroniza actas firmadas con finanzas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Permiso:** Sesión activa en el sistema con Permiso DB `100` (`Gestión de Obras Crecimiento Vertical`), asignado bajo la jerarquía de Crecimiento Vertical (Padre `233`, Módulo `2`).
2. **Obras del Proyecto CV:** Expedientes registrados formalmente en la entidad `planobra` bajo el proyecto Cableado de Edificios (Proyecto ID: 21).
3. **Subproyectos Habilitados:** Corresponde a modalidades Bucle e Integral (subproyectos 96, 97, 98, 99, 395, 396, 463, 464 y 686).

### 2.2 Catálogos de Dominio Asociados
| Entidad / Catálogo | Tabla Base de Datos | Clave Primaria | Propósito Funcional |
|---|---|---|---|
| **Maestro de Obras** | `planobra` | `itemplan` | Contenedor principal de la obra y estado operativo. |
| **Detalle de Edificio** | `planobra_detalle_cv` | `itemplan` | Estructura inmobiliaria (bloques, pisos, departamentos). |
| **Planillas Paquetizadas** | `planobra_po` | `codigo_po` | Planillas de Mano de Obra, Materiales y Diseño. |
| **Bitácora de Eventos** | `log_planobra` | `id_log` | Historial de auditoría inmutable de transiciones. |

### 2.3 Matriz de Transiciones de Estado del Ciclo de Vida
| Estado Origen | Evento / Disparador Operativo | Estado Destino | Impacto en el Negocio |
|---|---|---|---|
| `REGISTRADO` | Carga de diseño y envío de cotización | `EN APROBACIÓN` | Planillas valorizadas enviadas para visto bueno de TDP. |
| `EN APROBACIÓN` | Gestor Integratel aprueba cotización técnica | `PDT. OC` | Habilita la emisión y registro de la Orden de Compra en SAP. |
| `PDT. OC` | Registro de OC por orquestador financiero | `EN OBRA` | Habilita el inicio de los trabajos de despliegue físico. |
| `EN OBRA` | Liquidación de planillas y pre-liquidación 100% | `PRE-LIQUIDADO` | Registro de mediciones reflectométricas y fin de tendido. |
| `PRE-LIQUIDADO` | Validación de cuatro puntos y expediente As-Built | `TERMINADO` | Conformidad técnica de la red vertical construida. |
| `TERMINADO` | Completitud de 4 firmas digitales y ajuste de OC | `EN CERTIFICACIÓN` | Traslado formal al área financiera para imputación contable. |
| `EN CERTIFICACIÓN` | Registro de código de certificación SAP | `CERTIFICADO` | Liquidación económica final y cierre del expediente. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola Central y Orquestación Operativa de Obras CV
1. **Acceso y Filtrado:** El Gestor de Obra ingresa a `/crecimientovertical`. El sistema verifica credenciales y Permiso DB 100, presentando los filtros por zonal, contratista, subproyecto y estado operativo.
2. **Supervisión de Bandeja:** Despliega la grilla dinámica con el consolidado de obras verticales, indicando el avance de diseño, licencias, suministro de materiales y estado de liquidación.
3. **Despacho y Gestión:** Permite al operador interactuar con cada expediente, visualizando el historial de movimientos, auditando las planillas económicas asociadas y derivando las solicitudes correspondientes hacia los submódulos especializados de validación o certificación.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_integratel ["Actor: Gestor Integratel"]
        start_node(["🟢 Inicio: Edificio Viabilizado"])
        act_reg_edif["📋 Registro de Obra Edificios<br>(Carga Masiva CV y PO Diseño Media/Baja)"]
        gw_val_cot{"❓ ¿Validar Cotización?"}
        act_revision_liquidacion["📋 Validación de Liquidación"]
        gw_val_liq{"❓ ¿Terminar Obra?"}
    end

    subgraph sub_eecc ["Actor: Empresa Colaboradora (EECC)"]
        act_diseno_vertical["📋 Diseño Vertical y Permisos de Junta de Propietarios<br>(Partidas 10001-3 / DC)"]
        act_cotizar["📋 Cotización de Partidas Verticales (Baremo)"]
        act_ejec_vertical["📋 Cableado y Verticalización (MDU)"]
        act_liquidar["📋 Liquidación de Obra y Evidencias"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        st_reg["🏷️ REGISTRADO"]
        st_en_aprob["🏷️ EN APROBACIÓN"]
        st_pdt_oc["🏷️ PDT. OC"]
        st_en_obra["🏷️ EN OBRA"]
        st_pre_liq["🏷️ PRE-LIQUIDADO"]
        st_terminado["🏷️ TERMINADO"]
        act_sol_edicion["📋 Solicitud EDICIÓN OC"]
        act_sol_cert["📋 Solicitud CERTIFICACIÓN OC"]
        gw_sync_cert{"❓ ¿Firmas + Edición OK?"}
        st_en_cert["🏷️ EN CERTIFICACIÓN"]
        st_certificado["🏷️ CERTIFICADO"]
    end

    subgraph sub_getec ["Actor: GETEC / SAP ERP"]
        act_crear_oc["📋 Creación OC en SAP"]
        act_editar_oc["📋 Edición OC en SAP"]
        act_certificar_oc["📋 Certificación en SAP"]
    end

    subgraph sub_firmantes ["Actor: Firmantes Digitales"]
        act_firmas["📋 Firmas: Jefe EECC → Supervisor → Jefe TDP → Gerente TDP"]
    end

    start_node --> act_reg_edif
    act_reg_edif --> st_reg
    st_reg --> act_diseno_vertical
    act_diseno_vertical --> act_cotizar
    act_cotizar --> st_en_aprob
    st_en_aprob --> gw_val_cot

    gw_val_cot -->|Aprobar| st_pdt_oc
    gw_val_cot -->|Rechazar| st_reg

    st_pdt_oc --> act_crear_oc
    act_crear_oc --> st_en_obra

    st_en_obra --> act_ejec_vertical
    act_ejec_vertical --> act_liquidar
    act_liquidar --> st_pre_liq

    st_pre_liq --> act_revision_liquidacion
    act_revision_liquidacion --> gw_val_liq

    gw_val_liq -->|Aprobar| st_terminado
    gw_val_liq -->|Rechazar| st_en_obra

    st_terminado --> act_sol_cert
    st_terminado --> act_sol_edicion
    act_sol_edicion --> act_editar_oc
    act_editar_oc --> gw_sync_cert

    act_sol_cert --> act_firmas
    act_firmas --> gw_sync_cert

    gw_sync_cert --> st_en_cert
    st_en_cert --> act_certificar_oc
    act_certificar_oc --> st_certificado
    st_certificado --> end_node(["🔴 Fin Cableado Edificios"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor de Obra (ID: 92)
    participant UI as Consola Web (/crecimientovertical)
    participant BE as Orquestador Backend CV
    participant DB as Base de Datos
    participant SAP as Sistema SAP / Finanzas

    G->>UI: 1. Ingresa a la consola central de Crecimiento Vertical
    UI->>BE: 2. Solicitar obras registradas con filtros seleccionados
    BE->>DB: 3. Consultar maestro de obras, detalle CV y estados vigentes
    DB-->>BE: 4. Retorna dataset de obras verticales
    BE-->>UI: 5. Despliega grilla interactiva de obras y estados
    
    G->>UI: 6. Selecciona obra y solicita detalle operacional
    UI->>BE: 7. Solicitar estado de avance, planillas PO y documentación
    BE->>DB: 8. Consultar planillas de mano de obra, materiales y licencias
    DB-->>BE: 9. Retorna resumen técnico de la obra
    BE-->>UI: 10. Despliega ficha técnica de seguimiento
    
    opt Aprobación de Hito y Certificación
        G->>UI: 11. Dictamina visto bueno de liquidación
        UI->>BE: 12. Confirmar avance de hito operativo
        BE->>SAP: 13. Sincronizar solicitud de certificación presupuestal
        SAP-->>BE: 14. Confirma registro contable
        BE->>DB: 15. Actualizar estado de obra a Certificado
        BE-->>UI: 16. Confirma cierre operativo y financiero de la obra
        UI-->>G: 17. Notifica estado final en pantalla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola Central
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#txtItemplan` | Input Text | `Búsqueda por Itemplan` | Filtro de entrada para consultar una obra específica. |
| `#cmbSubProyecto` | Selector Dropdown | `Subproyecto CV` | Filtra modalidades de red vertical (Bucle vs Integral). |
| `#cmbZonal` | Selector Dropdown | `Zonal Territorial` | Delimita geográficamente la cartera de proyectos. |
| `#selectEECC` | Selector Dropdown | `Empresa Colaboradora` | Filtra por empresa contratista responsable. |
| `#cmbEstado` | Selector Dropdown | `Estado Operacional` | Filtra obras según etapa del ciclo de vida. |
| `#btnBuscar` | Botón Acción | `Consultar Obras` | Dispara la consulta asíncrona hacia el backend. |
| `#data-table` | Grilla Dinámica | `Bandeja de Obras CV` | Despliega los expedientes con acciones contextuales. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_crecimiento_vertical/C_crecimiento_vertical.php`
- **Vista Legacy:** `vf_crecimiento_vertical/v_crecimiento_vertical.php`
- **Modelo SQL Legacy:** `mf_crecimiento_vertical/M_crecimiento_vertical.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión ha expirado, ingrese nuevamente |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `AUTH_PERM_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: se requiere permiso activo |
| **Sin registros coincidentes** | `MSG-FIJ-066A` | `NO_RECORDS_FOUND` | Búsqueda Operativa | Notificación informativa | No se encontraron obras con los criterios aplicados |
| **Partidas de diseño omitidas** | `MSG-FIJ-066B` | `DESIGN_PO_MISSING` | Control de Ingeniería | Advertencia operativa | La obra no cuenta con partidas de diseño configuradas |
| **Licencia municipal pendiente** | `MSG-FIJ-066C` | `LICENSE_PENDING` | Gestión Administrativa | Pausa transaccional | Requiere registro de licencia municipal para continuar |
| **Materiales sin reserva asignada** | `MSG-FIJ-066D` | `VR_NOT_ASSIGNED` | Gestión de Materiales | Bloqueo de avance | La planilla de materiales requiere asignación de Vale de Reserva |
| **Acta de liquidación incompleta** | `MSG-FIJ-066E` | `EXPEDIENTE_INCOMPLETE` | Control de Calidad | Bloqueo de pase a Terminado | Faltan documentos sustentatorios en el expediente |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las obras deben transitar secuencialmente por cada estado del plan sin omisiones.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Exige sesión activa y Permiso DB `100` (Padre `233`, Módulo `2`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica restrictivamente a obras pertenecientes al proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**.
* **`RN-FIJ-010` (Hitos Secuenciales Obligatorios de Planta Externa y Registro As-Built):** Los planos y expedientes de término son requisitos indispensables para dar por concluida la obra física.
* **`RN-FIJ-016` (Parámetros de Diseño y Carga Masiva en Cableado de Edificios):** Rige la estructura de partidas de diseño (`10001-3` y `DC-BAJA`) asociadas a obras de verticalización.
* **`RN-FIJ-020` (Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación):** Requiere la conformidad secuencial de 4 niveles jerárquicos para autorizar el desembolso financiero.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola Central y Orquestación Operativa de Crecimiento Vertical [HU-FIJ-066]
* **Propósito Operativo:** Proveer la plataforma unificada de visualización, auditoría, filtrado multidimensional y orquestación general de obras de Crecimiento Vertical (Proyecto ID: 21), permitiendo a los gestores de red supervisar el avance de las fases constructivas, comprobar la consistencia de planillas presupuestales, monitorear la tramitación de licencias y coordinar la secuencia de hitos hasta la certificación contable.
* **Criterios de Entrada:** Usuario autenticado con rol Gestor de Obra o Administrador CV con Permiso DB `100`. Parámetros de consulta en formulario (Itemplan, Zonal, EECC, Subproyecto, Estado del Plan).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Supervisión Centralizada y Filtro de Expedientes:** Consulta la tabla `planobra` cruzando con `planobra_detalle_cv`, `central`, `subproyecto` y `empresacolab`. Permite la búsqueda ágil por múltiples criterios y renderiza el estado operativo consolidado en la grilla `#data-table`.
  - **Eje 2: Orquestación de Hitos Técnicos y Transición de Estados:** Valida el cumplimiento de requisitos previos para cada cambio de estado (carga de cotización técnica, emisión de Orden de Compra, licencias y vales de reserva de materiales). Conduce la obra a través de los hitos de ejecución hasta la pre-liquidación.
  - **Eje 3: Sincronización Contable, Firmas Digitales y Cierre de Obra:** Centraliza el seguimiento de las solicitudes de Edición y Certificación de OC, valida el circuito de 4 firmas digitales y asegura la recepción del código de certificación de SAP para decretar el estado Certificado.
* **Resultado y Efecto de Negocio:** Visibilidad operacional total sobre el despliegue vertical de fibra en edificios, minimizando tiempos muertos y asegurando el control financiero de los proyectos.
* 📌 **Traza Legacy de Verificación:** Controlador `cf_crecimiento_vertical/C_crecimiento_vertical.php`, vista `views/vf_crecimiento_vertical/v_crecimiento_vertical.php` y modelo `models/mf_crecimiento_vertical/M_crecimiento_vertical.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Obras (`/validaObra`):** Recibe las obras terminadas para el visto bueno del Gestor Integratel.
2. **Bandeja de Firmas Digitales (`/firmasDigitales`):** Canaliza las actas para la secuencia de rúbricas electrónicas.
3. **Módulo de Certificación SAP (`/certificacionSap`):** Recibe los expedientes listos para la imputación contable definitiva.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa de Obras Verticales (Happy Path)
* **Dado que** un Gestor de Obra con Permiso DB `100` ingresa a `/crecimientovertical`,
* **Cuando** aplica filtros por zonal `\"LIMA\"` y subproyecto `\"CV RESIDENCIAL\"` y pulsa `\"Consultar Obras\"`,
* **Entonces** el sistema recupera las obras correspondientes y despliega la grilla de expedientes con sus estados operacionales actualizados.

#### Escenario 2: Restricción de Acceso por Permiso Insuficiente
* **Dado que** un usuario sin Permiso DB `100` intenta ingresar a la ruta `/crecimientovertical`,
* **Cuando** el sistema evalúa los privilegios de sesión,
* **Entonces** intercepta la navegación, bloquea el acceso y muestra la notificación formal de seguridad `MSG-GLO-001`.

#### Escenario 3: Búsqueda sin Resultados Coincidentes
* **Dado que** el operador ingresa un código de Itemplan que no existe en el sistema,
* **Cuando** ejecuta la búsqueda,
* **Entonces** el sistema despliega la grilla vacía acompañada del mensaje informativo `MSG-FIJ-066A`.

#### Escenario 4: Auditoría de Transición Operativa
* **Dado que** un expediente avanza a un nuevo estado del ciclo de vida,
* **Cuando** se confirma la transición en la base de datos,
* **Entonces** el sistema asienta el registro inmutable en `log_planobra` indicando el usuario, fecha y estado destino alcanzado.

---
