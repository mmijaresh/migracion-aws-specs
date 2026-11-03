---
flow_id: "FL-FIJ-RT-PREAPROBDI"
name: "Flujo Oficial de Bandeja Pre-Aprobación Diseño"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-237"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/preAprobdi"
  permission_db_id: 48
  controller: "controllers/cf_liquidacion/C_bandeja_pre_aprob_diseno.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_preAprobdi.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-006"
---

# Flujo Oficial de Bandeja Pre-Aprobación Diseño (`/preAprobdi`)

> **Identificador del Flujo:** `FL-FIJ-RT-PREAPROBDI`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-237` (Gestión Integral / Ingeniería y Diseño)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_liquidacion/C_bandeja_pre_aprob_diseno.php` -> `index()`  
> **Ruta Endpoint Principal:** `[/preAprobdi]` | **Progreso en Pipeline:** `100%`  
> **Permiso DB ID:** `48` | **Rutas Hermanas:** `updtTo01di`, `getDataTablePredi`  
> **Dataset Físico Relacionado:** `vf_liquidacion/v_bandeja_pre_aprob_diseno.php`  
> **Estado:** `IN_REVIEW (Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Establecer la especificación operativa y de control de la **Bandeja de Pre-Aprobación de Diseño (`/preAprobdi`)**, utilizada por las Empresas Colaboradoras (EECC) y la Jefatura de Diseño / Gestores de Obra de Integratel. Este proceso gobierna la consulta multicriterio de órdenes de trabajo asociadas a obras de red fija, la verificación técnica de disponibilidad de trama de red en SIROPE o tipología Estudio de Campo, la confirmación de validación de la orden presupuestal (PO/PTR) mediante diálogo de confirmación, la transición de la PO a estado validado (`01`), y la derivación automatizada a estado En Certificación para proyectos truncos de alta complejidad o estudios de campo con emisión de solicitudes de Orden de Compra (OC) OPEX o CAPEX.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Diseñador EECC [Perfil: 9 / 19] | Gestor de Obra [Perfil: 92] | Jefatura Ingeniería [Perfil: 132 / 145] | Sistema SIROPE | Sistema SAP ERP | HubLean Core (Sistema) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso y Filtrado en Bandeja (`/preAprobdi`)** | **A / R** | C | C | I | I | **S** (Valida Permiso DB 48 y sesión) |
| **2. Consulta Dinámica de Órdenes (`/getDataTablePredi`)** | **A / R** | C | C | I | I | **A / R** (Ejecuta consulta y evalúa SIROPE) |
| **3. Verificación de Trama SIROPE / Estudio de Campo** | C | **A** | C | **A / R** | I | **A** (Habilita botón o fija FALTA SIROPE) |
| **4. Confirmación Modal de Validación (`/updtTo01di`)** | C | **A / R** | **A** | I | I | **A** (Gestiona confirmación explícita) |
| **5. Actualización PO a Estado 01 y Derivación** | I | **A** | C | I | **A / R** | **A / R** (Transacción atómica y emisión OC) |

### 1.3 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD SSOT (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
|---|---|---|---|
| **Diseño / Contrata Diseño** | `ID: 9 - DISENO` / `ID: 19 - EECC DISENO` | `fija:diseno:preaprob:view` | Acceso a `/preAprobdi`, consulta de grilla y filtros de diseño |
| **Gestor de Obra** | `ID: 92 - GESTOR DE OBRA` | `fija:diseno:preaprob:approve` | Confirmación modal de validación de PO, asignación de Grafo y actualización |
| **Jefe de Territorio Ingeniería** | `ID: 132 - TERRITORIO_INGENIERIA_JEFE` | `fija:diseno:preaprob:admin` | Supervisión integral, aprobación y validación de expedientes de alta complejidad |
| **Gestor de Territorio Ingeniería** | `ID: 145 - TERRITORIO_INGENIERIA_GESTOR` | `fija:diseno:preaprob:approve` | Revisión técnica y visado de diseño para paso a certificación |
| **Sistema SIROPE** | `EXTERNAL_SIROPE` | `fija:sirope:sync` | Verificación de trama de red física óptica / coaxial en proyectos de diseño |
| **Sistema SAP ERP** | `EXTERNAL_SAP` | `fija:sap:oc` | Recepción de Solicitud de Orden de Compra (OC) OPEX / CAPEX |
| **HubLean Orquestador** | `SYSTEM_ORCHESTRATOR` | `fija:diseno:orchestrate` | Servicio API target y conmutación de estados operacionales en base de datos |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El operador debe poseer sesión activa en el sistema con el **Permiso DB ID: 48** (`Bandeja Validacion Diseño`), dependiente del menú padre `237` (`Gestion Integral`).
2. **Existencia de Órdenes Presupuestales (PO/PTR):** La obra (Itemplan) debe contar con órdenes de trabajo de diseño registradas en `planobra_po` / `ptr_planta_interna`.
3. **Condición de Validación Técnica (SIROPE o Estudio de Campo):** Para habilitar la acción de validación, la obra debe contar con trama técnica validada en el sistema externo SIROPE (`has_sirope = 1` o `has_sirope_diseno = 1`) o corresponder a un subproyecto tipificado como Estudio de Campo (`id_tipo_diseno = 9`). Si no se cumple esta condición, el sistema bloquea la acción y fija la etiqueta de advertencia `FALTA SIROPE`.
4. **Vinculación a Catálogo Maestro de Estaciones Técnicas:** La orden de diseño se encuentra categorizada bajo la Estación Canónica 1 (**DISEÑO**) del dominio de Red Fija.

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas (SSOT Red Fija)
El flujo opera e interactúa con el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija, teniendo como estación gobernante la estación **DISEÑO**:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|---|---|
| 1 | **DISEÑO** | Especializada / Complementaria (Estación Gobernante de la Bandeja) |
| 2 | **COAXIAL** | Principal |
| 3 | **OC COAXIAL** | Principal |
| 4 | **FUENTE** | Especializada / Complementaria |
| 5 | **FO** | Principal |
| 6 | **OC FO** | Principal |
| 7 | **ENERGIA** | Especializada / Complementaria |
| 8 | **MULTIPAR** | Especializada / Complementaria |
| 9 | **INST. TROBA** | Especializada / Complementaria |
| 10 | **INTEGRACION TROBA** | Especializada / Complementaria |
| 11 | **PIN** | Especializada / Complementaria |
| 12 | **PART. OPTICA** | Especializada / Complementaria |
| 13 | **UM** | Especializada / Complementaria |
| 14 | **AT. CLIENTE** | Especializada / Complementaria |
| 15 | **FO_ALIM** | FO |
| 16 | **FO_DIST** | FO |
| 17 | **ODF** | Especializada / Complementaria |
| 18 | **RETIRO_CABLE** | Especializada / Complementaria |
| 19 | **RUTA FO** | Ruta |
| 20 | **LICENCIA** | Especializada / Complementaria |
| 21 | **ADICIONALES_EXTRA** | Especializada / Complementaria |
| 22 | **MANTENIMIENTO** | Especializada / Complementaria |
| 23 | **RUTA COAX** | Ruta |
| 24 | **TRANSPORTE** | Especializada / Complementaria |
| 25 | **POSTE** | Especializada / Complementaria |
| 26 | **INFRAESTRUCTURA** | Especializada / Complementaria |
| 27 | **SIN TAPA** | Especializada / Complementaria |
| 28 | **TAPA DAÑADA** | Especializada / Complementaria |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Pre-Aprobación y Validación de PO Diseño
1. **Paso 1 (Ingreso y Carga Inicial):** El operador ingresa a la ruta `/preAprobdi`. El sistema verifica la sesión y el Permiso DB 48. Tras la validación afirmativa, se inicializan las listas desplegables de Empresas Colaboradoras, Zonales y Subproyectos, cargando por defecto las órdenes con filtro Con Itemplan fijado en `SI`.
2. **Paso 2 (Filtrado Multicriterio):** El usuario parametriza los selectores de búsqueda (Subproyecto, EECC, Zonal, Con Itemplan, Estado de PO, Mes Previsto, Año y Área de trabajo) y ejecuta la consulta invocando el endpoint `/getDataTablePredi`.
3. **Paso 3 (Inspección de Grilla y Evaluación SIROPE):** La grilla principal despliega las órdenes de trabajo con 14 columnas de información valorizada y operativa. Para cada registro, el sistema evalúa si cuenta con trama SIROPE (`has_sirope`) o tipo de diseño Estudio de Campo:
   - Si no cumple: renderiza la etiqueta textual de bloqueo `FALTA SIROPE`.
   - Si cumple: renderiza el botón de validación activo (icono check circular verde) con atributos asociados (`data-ptr`, `data-grafo`, `data-itemplan`, `data-id_area`).
4. **Paso 4 (Disparo de Diálogo Modal de Confirmación):** Al pulsar el botón de validación, se despliega una ventana modal interactiva con el mensaje: *¿Está seguro de validar la PO?*.
5. **Paso 5 (Confirmación y Actualización Transaccional):** Al pulsar *Sí, actualizar estado!*, el cliente envía la petición `/updtTo01di`. El servicio backend ejecuta la transacción atómica:
   - Actualiza el estado de la PO a validado (`01`).
   - Si el Itemplan se encuentra en estado Trunco y pertenece a un subproyecto de Complejidad Alta (`idTipoComplejidad = 2`), actualiza la situación de la obra a En Certificación con la descripción de control *VALIDACION PO DISENO ALTA COMPLEJIDAD*.
   - Si el Itemplan se encuentra en estado Terminado y corresponde a Estudio de Campo (`id_tipo_diseno = 9`), evalúa el régimen presupuestal (OPEX o CAPEX) y genera la Solicitud de Certificación / Edición de Orden de Compra correspondiente.
6. **Paso 6 (Notificación y Refresco Operativo):** El sistema confirma la operación exitosa mediante notificación en pantalla y actualiza dinámicamente el contenido de la grilla de datos sin requerir recarga total de la consola.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Diseñador EECC / Gestor Integratel"]
        node_start["🟢 Inicio: Ingreso a Bandeja Pre-Aprobación Diseño (/preAprobdi)"] --> node_filter["Seleccionar Filtros: Subproyecto, EECC, Zonal, Con Itemplan, Estado, Mes, Año y Área"]
        node_filter --> node_fetch["Consultar Registros de Diseño (/getDataTablePredi)"]
        node_fetch --> node_grid["Visualizar Tabla de Órdenes de Trabajo (14 Columnas)"]
        node_grid --> node_check{"¿Registro Cuenta con Trama SIROPE o Tipo Estudio Campo?"}
        node_check -- "No (Falta SIROPE)" --> node_disabled["Desplegar Etiqueta FALTA SIROPE y Bloquear Acción"]
        node_check -- "Sí (Validado)" --> node_click_val["Accionar Botón Validar PO (Icono Check)"]
    end

    subgraph sub_gestor ["2. Confirmación Modal Operativa"]
        node_click_val --> node_modal["Desplegar Alerta Modal de Confirmación: ¿Está seguro de validar la PO?"]
        node_modal --> node_modal_decision{"¿Confirmar Actualización de Estado?"}
        node_modal_decision -- "Cancelar" --> node_grid
        node_modal_decision -- "Sí, actualizar estado!" --> node_submit["Enviar Solicitud de Validación (/updtTo01di)"]
    end

    subgraph sub_orquestador ["3. HubLean Orquestador y Procesamiento Backend"]
        node_submit --> node_update_po["Actualizar Estado de Orden PTR/PO a Validado (01)"]
        node_update_po --> node_eval_ip{"¿Evaluar Situación Especial de Itemplan?"}
        node_eval_ip -- "Estado Trunco + Complejidad Alta" --> node_trunco["Actualizar Situación a En Certificación (Validación PO Diseño Alta Complejidad)"]
        node_eval_ip -- "Estado Terminado + Estudio Campo (Tipo 9)" --> node_estudio["Generar Solicitud Certificación / Edición OC (OPEX o CAPEX)"]
        node_estudio --> node_certif_state["Actualizar Estado de Itemplan a En Certificación"]
        node_trunco --> node_render["Re-renderizar Tabla HTML y Notificar Éxito"]
        node_eval_ip -- "Flujo Estándar" --> node_render
        node_render --> node_end["🔴 Fin: Pre-Aprobación de Diseño Procesada Exitosamente"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Diseñador EECC / Gestor Integratel
    participant UI as Consola Web (BANDEJA PRE-APROBACIÓN DISEÑO)
    participant MODAL as Alerta Modal de Confirmación
    participant CORE as Sistema Orquestador HubLean Presupuestal
    participant SAP as Sistema SAP ERP / Certificación

    U->>UI: 1. Acceso a la consola de pre-aprobación (/preAprobdi)
    UI->>CORE: 2. Carga inicial de catálogo con filtros predeterminados (Con Itemplan: SI)
    CORE-->>UI: 3. Retorna dataset de órdenes PTR con validación SIROPE
    U->>UI: 4. Parametriza filtros y acciona consulta (/getDataTablePredi)
    UI->>CORE: 5. Envía parámetros de búsqueda (Subproyecto, EECC, Zonal, Estado, Mes, Año, Área)
    CORE-->>UI: 6. Renderiza contenedor de tabla HTML con 14 columnas
    U->>UI: 7. Selecciona registro verificado y acciona validación de PO
    UI->>MODAL: 8. Despliega confirmación: ¿Está seguro de validar la PO?
    U->>MODAL: 9. Confirma acción pulsando botón de validación
    MODAL->>CORE: 10. Envía solicitud de actualización (/updtTo01di) con identificador de PO
    CORE->>CORE: 11. Ejecuta actualización de PO a estado 01 y valida regla Trunco / Estudio Campo
    OPT Proceso de Certificación Especial
        CORE->>SAP: 12. Emite solicitud de certificación / edición OC (OPEX o CAPEX)
        SAP-->>CORE: 13. Confirma registro de solicitud contable
    END
    CORE-->>UI: 14. Retorna respuesta exitosa y estructura de tabla re-renderizada
    UI-->>U: 15. Muestra notificación operacional de éxito y actualiza grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores de Pantalla

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#selectSubProy` | Dropdown Select2 (Múltiple) | Catálogo de subproyectos activos de red fija | Filtro selector por tipo de subproyecto. Desencadena filtrado dinámico. |
| `#selectEECC` | Dropdown Select2 | Catálogo de Empresas Colaboradoras (`empresacolab`) | Filtro selector de la contrata responsable de la obra. |
| `#selectZonal` | Dropdown Select2 | Catálogo territorial de zonas (`zonal`) | Filtro selector de la jefatura o demarcación geográfica. |
| `#selectHasItemPlan` | Dropdown Select2 | Opciones fijas (`SI` / `NO`) | Filtro por existencia de obra vinculada. Por defecto: `SI`. |
| `#selectEstado` | Dropdown Select2 (Múltiple) | Catálogo de estados de PO (`po_estado`) | Filtro por estado operacional de la orden presupuestal. |
| `#selectMesEjec` | Dropdown Select2 | Catálogo de 12 meses calendario | Filtro por mes proyectado para la ejecución del diseño. |
| `#selectAno` | Dropdown Select2 | Catálogo de años presupuestales | Filtro por ejercicio anual presupuestal de la obra. |
| `#selectArea` | Dropdown Select2 | Catálogo de áreas técnicas (`area`) | Filtro por especialidad operativa (ej. `DISEÑO_FO`, `MAT`, `MO`). |
| `#btnFiltrar` | Botón de Acción Principal | Endpoint `/getDataTablePredi` | Dispara la consulta AJAX y actualiza el contenedor de la grilla. |
| `Botón Asignar Grafo / Validar` | Enlace Icono Check (`asignarGrafo`) | Atributos `data-ptr`, `data-grafo`, `data-itemplan`, `data-id_area` | Habilitado solo si existe trama SIROPE o es Estudio de Campo. Dispara el diálogo modal de confirmación. |

### 5.2 Estructura de Columnas de la Grilla de Órdenes (`#data-table`)

| N° Columna | Nombre de Cabecera | Tipo de Dato | Función de Negocio |
|:---:|---|---|---|
| **1** | **ACCIÓN** | Control Interactivo / Etiqueta | Botón check circular activo o etiqueta de bloqueo `FALTA SIROPE`. |
| **2** | **PTR** | Texto Cadena | Identificador único de la orden de trabajo presupuestal en el sistema. |
| **3** | **ITEM PLAN** | Texto Cadena | Código único inmutable de la Obra en Red Fija (**Obra ≡ Itemplan**). |
| **4** | **MONTO MAT** | Valor Decimal | Importe valorizado asignado al rubro de Materiales. |
| **5** | **MONTO MO** | Valor Decimal | Importe valorizado asignado al rubro de Mano de Obra. |
| **6** | **SUB PROY** | Texto Cadena | Nombre descriptivo del subproyecto al que pertenece la obra. |
| **7** | **ZONAL** | Texto Cadena | Zonal o región geográfica de cobertura de la obra. |
| **8** | **EECC** | Texto Cadena | Empresa colaboradora contratista responsable de la obra. |
| **9** | **FEC SOL.** | Fecha y Hora | Fecha y hora exacta de registro de la solicitud de liquidación o diseño. |
| **10** | **TPO. ESP** | Texto Formato | Tiempo de espera acumulado registrado en la orden de trabajo. |
| **11** | **MES. PREVISTO** | Texto Abreviado | Mes previsto para la ejecución de la obra de diseño. |
| **12** | **AÑO PREVISTO** | Numérico | Año presupuestal asignado para la ejecución. |
| **13** | **AREA** | Texto Cadena | Descripción técnica del área operacional (ej. `DISEÑO_FO`, `MAT`, `MO`). |
| **14** | **ESTADO** | Texto Abreviado | Primeros 3 caracteres del estado operacional actual de la orden (ej. `Reg`, `Pre`). |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección obligatoria | Su sesión a expirado, cargue la p´gina y vuelva a logearse. |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con el Permiso DB 48 para Bandeja Pre-Aprobación Diseño |
| **Falta de trama técnica SIROPE** | `MSG-FIJ-001` | `MISSING_SIROPE_VALIDATION` | Ingeniería de Red / SIROPE | Bloqueo de validación | FALTA SIROPE |
| **Identificador de área técnica nulo en orden posterior a 2018** | `MSG-FIJ-002` | `NULL_AREA_EXCEPTION` | Integridad Operativa / Datos | Interrupción de proceso | error, Area Null, comunicarse con el programador. |
| **Fallo en actualización de orden de trabajo** | `MSG-FIJ-003` | `PO_UPDATE_FAILED` | Transaccional / Base de Datos | Cancelación de transacción | error al actualizar la PO |
| **Inconsistencia en información de obra** | `MSG-FIJ-004` | `ITEMPLAN_NOT_FOUND` | Gestión de Obra / Catálogo | Interrupción de proceso | Hubo un error al traer la info del itemplan!! |
| **Inconsistencia en información de subproyecto** | `MSG-FIJ-005` | `SUBPROJECT_NOT_FOUND` | Gestión de Obra / Catálogo | Interrupción de proceso | Hubo un error al traer la info del subproyecto!! |
| **Fallo en generación de Solicitud OC OPEX** | `MSG-FIJ-006` | `OC_OPEX_GENERATION_FAILED` | Certificación / SAP OPEX | Interrupción de pase a certificación | No se genero las Solicitud OC Opex. |
| **Falta de orden de compra en Estudio de Campo** | `MSG-FIJ-007` | `MISSING_PURCHASE_ORDER` | Certificación / SAP CAPEX | Bloqueo de pase a certificación | No se crearon la solicitud de certificacion, verificar que tenga orden de compra (ESTUDIO DE CAMPO) |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso debe registrar traza inmutable del usuario autenticado y la marca temporal de actualización en las órdenes presupuestales y registros de obra.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Requiere sesión activa en la plataforma y validación del árbol de permisos institucionales con el Permiso DB 48 asignado.
* **RN-FIJ-001 (Invariante Obra ≡ Itemplan):** Garantía inmutable de trazabilidad unívoca entre la Obra física y el código alfanumérico Itemplan en Red Fija.
* **RN-FIJ-006 (Validación de Trama Técnica SIROPE o Estudio de Campo para Aprobación de Diseño):** La aprobación y pase de la PO de diseño exige la presencia obligatoria de la trama técnica validada en SIROPE o la tipificación del subproyecto como Estudio de Campo.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo
#### Capacidad 1: Pre-Aprobación y Validación Operativa de PO de Diseño (`HU-FIJ-001`)
* **Propósito Operativo:** Permitir la consulta interactiva, verificación técnica de tramas SIROPE y confirmación de validación de órdenes presupuestales de diseño, con actualización de estado y pase a certificación para proyectos truncos y estudios de campo.
* **Criterios de Entrada:** Parámetros de filtrado (Subproyecto, EECC, Zonal, Con Itemplan, Estado, Mes, Año, Área) e identificadores de orden de trabajo (`id_ptr`, `grafo`, `itemplan`, `idArea`).
* **Lógica de Decisión:**
  - Validación de sesión activa y autorización bajo Permiso DB 48.
  - Evaluación de bandera de red externa (`has_sirope`) o tipo de diseño (`id_tipo_diseno = 9`). Si no cumple, se inhabilita la acción con la etiqueta `FALTA SIROPE`.
  - En confirmación de validación, actualización atómica del estado de la PO a `01`.
  - Evaluación de regla para Itemplan Trunco de Complejidad Alta (`idTipoComplejidad = 2`), asignando situación En Certificación.
  - Evaluación de regla para Itemplan Terminado con Estudio de Campo, gestionando la emisión de Solicitud de Orden de Compra de edición o certificación (OPEX/CAPEX).
* **Resultado y Efecto:** Transición de estado de la orden presupuestal, actualización de situación del Itemplan, registro de trazabilidad en bitácoras y confirmación operacional al usuario.
* 📌 *Traza Legacy de Verificación:* Invocación del controlador `C_bandeja_pre_aprob_diseno.php` a través de los métodos `index()`, `filtrarTabla()` y `updateTo01()`, interactuando con los modelos `m_liquidacion`, `m_utils`, `M_solicitud_oc_capex`, `M_solicitud_oc_edit_certi_opex` y `m_pqt_terminado`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Gestión Integral de Obra (`pqt_gestionarObra`):** La validación de la orden de diseño habilita el avance del expediente técnico hacia la estación de En Licencia o En Aprobación.
- **Módulo de Certificación y Liquidación:** La derivación de obras truncas de alta complejidad o estudios de campo alimenta la bandeja de solicitudes de certificación presupuestal ante SAP ERP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - Validación de PO con Trama SIROPE Conforme):**  
  *Dado que* el Gestor de Obra o Diseñador EECC cuenta con sesión activa y Permiso DB 48,  
  *y* consulta la bandeja identificando una orden de trabajo con trama técnica SIROPE validada,  
  *cuando* pulsa el botón de validación de la orden y confirma la acción en el diálogo modal (*Sí, actualizar estado!*),  
  *entonces* el sistema actualiza la orden de trabajo al estado validado `01`, reevalúa la situación del Itemplan, refresca la grilla de datos y despliega el mensaje de éxito operacional.

* **Escenario de Excepción (Bloqueo por Falta de Trama SIROPE):**  
  *Dado que* una orden de trabajo de diseño no cuenta con trama validada en el sistema externo SIROPE (`has_sirope = 0`) ni corresponde a Estudio de Campo,  
  *cuando* el sistema renderiza la grilla de resultados en pantalla,  
  *entonces* inhabilita el botón de acción, despliega la etiqueta textual `FALTA SIROPE` y bloquea el envío de solicitudes de validación para dicho registro.
