---
flow_id: "FL-FIJ-RT-LIQUIDISE"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralliquidacionadministrativa"
controller: "controllers/cf_liquidacion/C_liquidacion.php"
view: "vf_liquidacion/v_liquidacion.php"
model: "mf_liquidacion/M_liquidacion.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# 

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUIDISE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_liquidacion/C_liquidacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralliquidacionadministrativa`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralliquidacionadministrativa`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_liquidacion/C_liquidacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralliquidacionadministrativa` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralliquidacionadministrativa)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_liquidacion/C_liquidacion.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_liquidacion/v_liquidacion.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Gestor Integratel / Diseñador EECC"]
        node_start["🟢 Inicio: Ingreso a Consola Liquidación Administrativa (/liquidise)"] --> node_filter["Ingresar Filtros: Tipo Planta, Proyecto, Subproyecto, Itemplan, Nombre, Nodo, Zonal, Estado, Rango Fechas"]
        node_filter --> node_fetch["Ejecutar Búsqueda de Obras (/liquidisefil)"]
        node_fetch --> node_grid["Visualizar Tabla de Consulta (12 Columnas)"]
        node_grid --> node_click["Accionar Enlace de Itemplan (Texto Azul)"]
    end

    subgraph sub_gestor ["2. Confirmación Modal Operativa"]
        node_click --> node_modal["Desplegar Alerta Modal SweetAlert: Desea Liquidar Administrativamente el Itemplan?"]
        node_modal --> node_modal_decision{"¿Confirmar Salto de Flujo Normal?"}
        node_modal_decision -- "Cancelar" --> node_grid
        node_modal_decision -- "Si, confirmar!" --> node_submit["Enviar Solicitud de Liquidación (/updatePlanDi)"]
    end

    subgraph sub_orquestador ["3. HubLean Orquestador y Validaciones Presupuestales"]
        node_submit --> node_val_pqt{"¿Obra Pertenece al Modelo Paquetizado?"}
        node_val_pqt -- "No (Antiguo Modelo)" --> node_err_pqt["Desplegar Alerta: No permite liquidar administrativamente, ya que es del antiguo modelo."]
        node_val_pqt -- "Sí (Paquetizado)" --> node_eval_state{"¿Estado Origen de Itemplan?"}
        
        node_eval_state -- "Diseño (2) / Licencia (19)" --> node_val_po2{"¿Cuenta con PO MAT2 Registrada?"}
        node_val_po2 -- "No (PO MAT2 = 0)" --> node_err_po2["Desplegar Alerta Notificación: Hizo algo indebido! No tiene PO MAT2"]
        node_val_po2 -- "Sí (PO MAT2 > 0)" --> node_del_ot["Eliminar OT Principal SIROPE y Fijar Estado Destino EN APROBACIÓN"]

        node_eval_state -- "En Aprobación (3)" --> node_val_po1{"¿Cuenta con PO MAT1 Registrada?"}
        node_val_po1 -- "No (PO MAT1 = 0)" --> node_err_po1["Desplegar Alerta Notificación: Hizo algo indebido! No tiene PO MAT1"]
        node_val_po1 -- "Sí (PO MAT1 > 0)" --> node_set_obra["Fijar Estado Destino EN OBRA"]

        node_del_ot --> node_update_db["Actualizar Estado de Plan de Obra en Base de Datos"]
        node_set_obra --> node_update_db
        node_update_db --> node_render["Re-renderizar Tabla HTML y Notificar Éxito Operativo"]
        node_render --> node_end["🔴 Fin: Liquidación Administrativa Procesada Exitosamente"]
        node_err_pqt --> node_end
        node_err_po2 --> node_end
        node_err_po1 --> node_end
    end


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /gestionintegralliquidacionadministrativa e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_liquidacion/C_liquidacion.php` y modelo `mf_liquidacion/M_liquidacion.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralliquidacionadministrativa)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUIDISE`  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestion Integral / Pre-Diseño e Ingeniería`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija - Liquidación Administrativa de Diseño)  
> **Cobertura de Rutas:** `liquidise`, `liquidisefil`, `updatePlanDi`  
> **Cobertura de Historias:** `HU-FIJ-035`, `HU-FIJ-045`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-019`  
> **Mapeado por Segregación:** Sí  
> **Descripción de Segregación:** INTEGRATEL, permite realizar una liquidación administrativa con la finalidad de enviar el itemplan directo a certificación  
> **Asociado a Perfiles:** Sí  
> **Nombre de Segregación:** Liquidación Administrativa
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional del proceso de **Liquidación Administrativa de Diseño** (`liquidise`), accionado por los gestores de ingeniería y la empresa colaboradora (EECC). Gobierna la búsqueda multicriterio de Itemplans en etapa de diseño, la validación obligatoria de existencia de Órdenes de Pedido de Materiales (`PO MAT1` / `PO MAT2`), la confirmación mediante alerta modal SweetAlert de salto del flujo normal de obra, y la transición forzada de estado hacia `EN APROBACIÓN` o `EN OBRA` para proyectos bajo el modelo paquetizado.

### 9.1.2 Alcance
Comprende la consulta en la consola de liquidación administrativa (`liquidise`), la filtración por Tipo Planta, Proyecto, Subproyecto, Itemplan, Nombre de Proyecto, Nodo/MDF, Zonal, Estado y Rango de Fechas Previstas de Ejecución (`liquidisefil`), el despliegue de la DataGrilla de 12 columnas con enlaces de acción directa (`changeEstadoPlan`), el despliegue de alertas modales de confirmación/advertencia, la verificación de existencia de PO MAT2/MAT1 (`updatePlanDi`), la eliminación de la OT Principal de red en SIROPE, la actualización del estado de plan de obra y la notificación al usuario.

### 9.1.3 Perfiles y Permisos (RBAC SSOT)

### 1.3.1 Matriz RACI

| Actividad / Acción | Diseñador EECC (ID 88) | Gestor Integratel (ID 92) | Gestor Quiebres (ID 102) | Orquestador HubLean |
| :--- | :---: | :---: | :---: | :---: |
| **1. Filtrar Consulta de Obras (`liquidisefil`)** | **A / R** | C | I | **C** (Despliegue Visual DataGrilla) |
| **2. Solicitar Liquidación Administrativa (`updatePlanDi`)** | C | **A / R** | I | **A** (Validación RBAC y Estado) |
| **3. Validar Existencia de PO MAT1 / PO MAT2** | I | C | I | **A** (Verificación Presupuestal) |
| **4. Eliminar OT Principal SIROPE (si aplica)** | I | C | I | **A** (Log e Invocación SIROPE) |
| **5. Aprobar Pase de Estado (a APROBACIÓN u OBRA)** | C | **A / R** | C | **A / R** (Transición de Estado BD) |

### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Empresa Colaboradora (EECC)** | `ID: 88 - CONTRATA DISENO` | `fija:liquidacion:write` | Consultar la bandeja de liquidación administrativa y enviar solicitudes |
| **Gestor Obra Integratel** | `ID: 92 - GESTOR DE OBRA` | `fija:liquidacion:approve` | Confirmar diálogo modal de salto de flujo y ejecutar la liquidación a Aprobación/Obra |
| **Gestor Quiebres** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:liquidacion:audit` | Supervisar excepciones presupuestales por falta de PO MAT |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:liquidacion:orchestrate` | Servicio API target, actualización de estado en BD y eventos Kafka |

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Gestor Integratel / Diseñador EECC"]
        node_start["🟢 Inicio: Ingreso a Consola Liquidación Administrativa (/liquidise)"] --> node_filter["Ingresar Filtros: Tipo Planta, Proyecto, Subproyecto, Itemplan, Nombre, Nodo, Zonal, Estado, Rango Fechas"]
        node_filter --> node_fetch["Ejecutar Búsqueda de Obras (/liquidisefil)"]
        node_fetch --> node_grid["Visualizar Tabla de Consulta (12 Columnas)"]
        node_grid --> node_click["Accionar Enlace de Itemplan (Texto Azul)"]
    end

    subgraph sub_gestor ["2. Confirmación Modal Operativa"]
        node_click --> node_modal["Desplegar Alerta Modal SweetAlert: Desea Liquidar Administrativamente el Itemplan?"]
        node_modal --> node_modal_decision{"¿Confirmar Salto de Flujo Normal?"}
        node_modal_decision -- "Cancelar" --> node_grid
        node_modal_decision -- "Si, confirmar!" --> node_submit["Enviar Solicitud de Liquidación (/updatePlanDi)"]
    end

    subgraph sub_orquestador ["3. HubLean Orquestador y Validaciones Presupuestales"]
        node_submit --> node_val_pqt{"¿Obra Pertenece al Modelo Paquetizado?"}
        node_val_pqt -- "No (Antiguo Modelo)" --> node_err_pqt["Desplegar Alerta: No permite liquidar administrativamente, ya que es del antiguo modelo."]
        node_val_pqt -- "Sí (Paquetizado)" --> node_eval_state{"¿Estado Origen de Itemplan?"}
        
        node_eval_state -- "Diseño (2) / Licencia (19)" --> node_val_po2{"¿Cuenta con PO MAT2 Registrada?"}
        node_val_po2 -- "No (PO MAT2 = 0)" --> node_err_po2["Desplegar Alerta Notificación: Hizo algo indebido! No tiene PO MAT2"]
        node_val_po2 -- "Sí (PO MAT2 > 0)" --> node_del_ot["Eliminar OT Principal SIROPE y Fijar Estado Destino EN APROBACIÓN"]

        node_eval_state -- "En Aprobación (3)" --> node_val_po1{"¿Cuenta con PO MAT1 Registrada?"}
        node_val_po1 -- "No (PO MAT1 = 0)" --> node_err_po1["Desplegar Alerta Notificación: Hizo algo indebido! No tiene PO MAT1"]
        node_val_po1 -- "Sí (PO MAT1 > 0)" --> node_set_obra["Fijar Estado Destino EN OBRA"]

        node_del_ot --> node_update_db["Actualizar Estado de Plan de Obra en Base de Datos"]
        node_set_obra --> node_update_db
        node_update_db --> node_render["Re-renderizar Tabla HTML y Notificar Éxito Operativo"]
        node_render --> node_end["🔴 Fin: Liquidación Administrativa Procesada Exitosamente"]
        node_err_pqt --> node_end
        node_err_po2 --> node_end
        node_err_po1 --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia de Negocio End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Diseñador EECC
    participant UI as Consola Web (LIQUIDACIÓN ADMINISTRATIVA)
    participant MODAL as Alerta Modal SweetAlert
    participant CORE as Sistema Orquestador HubLean Presupuestal
    participant SIROPE as Sistema SIROPE (OT Principal)

    U->>UI: 1. Accede a la pantalla /liquidise
    UI->>CORE: 2. Carga inicial de catálogos (Proyectos, Nodos, Zonales, Estados)
    CORE-->>UI: 3. Retorna interfaz vacía / inicial
    U->>UI: 4. Ingresa criterios de búsqueda y acciona "Buscar" (/liquidisefil)
    UI->>CORE: 5. Envía parámetros de filtrado (Itemplan, Nombre, Nodo, Zonal, Rango Fechas)
    CORE-->>UI: 6. Renderiza contenedor HTML de la DataGrilla (12 columnas)
    U->>UI: 7. Selecciona enlace azul de Itemplan (changeEstadoPlan)
    UI->>MODAL: 8. Muestra modal: Desea Liquidar Administrativamente el Itemplan?
    U->>MODAL: 9. Pulsa "Si, confirmar!"
    MODAL->>CORE: 10. Envía solicitud de actualización (/updatePlanDi)
    CORE->>CORE: 11. Valida flag paquetizado y verifica existencia de PO MAT2 / PO MAT1
    ALT Falta PO Materiales
        CORE-->>UI: 12a. Retorna error: Hizo algo indebido! No tiene PO MAT2 / MAT1
        UI-->>U: 13a. Despliega alerta flotante emergente de error
    ELSE PO Materiales Validada
        OPT Estado Inicial es Diseño (2)
            CORE->>SIROPE: 12b. Cancela/Elimina OT Principal en SIROPE (delOtPrincipal)
            SIROPE-->>CORE: 13b. Confirma eliminación de trama OT
        END
        CORE->>CORE: 14. Actualiza estado de plan en BD a EN APROBACIÓN o EN OBRA
        CORE-->>UI: 15. Retorna respuesta exitosa y estructura de tabla re-renderizada
        UI-->>U: 16. Muestra notificación Toast de éxito y actualiza la grilla
    END
```

---
#### 9.9.3 Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectTipoPlanta` | Dropdown Select2 | **TIPO PLANTA** | Filtro por tipo de planta (Planta Externa, Planta Interna, etc.). |
| `#selectProy` | Dropdown Select2 | **PROYECTO** | Filtro por proyecto corporativo principal. |
| `#selectSubProy` | Dropdown Select2 | **SUB PROYECTO** | Filtro por subproyecto técnico específico. |
| `#txtItemPlan` | Input Texto + Botón | **ITEMPLAN** | Campo de texto para buscar por código inmutable de Itemplan + Botón Buscar. |
| `#nombreproyecto` | Input Texto + Botón | **NOMBRE** | Campo de texto para buscar por nombre del proyecto ("nombre del proyecto") + Botón Buscar. |
| `#nodo` | Dropdown Select2 | **MDF/NODO** | Selector por central o nodo técnico de cobertura. |
| `#selectZonal` | Dropdown Select2 (Múltiple) | **ZONAL** | Selector por zona o región geográfica. |
| `#estado` | Dropdown Select2 | **Estado** | Filtro por estado operacional actual del plan de obra. |
| `#fechaInicio` | Input Date | **Desde:** | Fecha inicial para acotar la búsqueda por Fecha Prevista de Ejecución. |
| `#fechaFin` | Input Date | **Hasta:** | Fecha final para acotar la búsqueda por Fecha Prevista de Ejecución. |
| `#contTabla` | Contenedor HTML | **Contenedor Tabla Consulta** | Área dinámicamente actualizada con el HTML de la grilla de consulta. |
| `a[onclick="changeEstadoPlan(this)"]` | Enlace Interactivo (Azul) | **Código Itemplan (Celda)** | Dispara la alerta modal para iniciar la liquidación administrativa del registro. |
| Modal Confirmación SWAL | Diálogo Modal SweetAlert | **Alerta Modal de Confirmación** | Muestra mensaje de confirmación advirtiendo que la acción salta el flujo normal del Itemplan. |

### 9.3.2 Campos y Datos de Negocio (Grilla de 12 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :---: | :--- |
| **1** | **ITEMPLAN** | Enlace HTML (Azul) | Código único inmutable de la Obra en Red Fija (**Obra ≡ Itemplan**). Al hacer clic ejecuta `changeEstadoPlan`. |
| **2** | **SUBPROYECTO** | Texto Cadena | Nombre descriptivo del subproyecto asignado. |
| **3** | **NOMBRE** | Texto Cadena | Nombre del proyecto de infraestructura registrado. |
| **4** | **MDF/NODO** | Texto Cadena | Código y tipo de central o nodo (Ej: `CUSI-SICUANI`). |
| **5** | **ZONAL** | Texto Cadena | Zonal o región geográfica de cobertura. |
| **6** | **EECC** | Texto Cadena | Empresa colaboradora contratista asignada. |
| **7** | **FEC. INICIO** | Fecha Cadena | Fecha registrada de inicio de actividades. |
| **8** | **FEC. PREV. EJECUCION** | Fecha Cadena | Fecha prevista originalmente para la ejecución del proyecto. |
| **9** | **FEC EJEC.** | Fecha Cadena | Fecha real de ejecución reportada. |
| **10** | **ESTADO** | Texto Cadena | Descripción del estado operacional del Itemplan (Ej: `DISEÑO`, `EN APROBACIÓN`). |
| **11** | **PAQUETIZADO** | Texto Cadena | Descripción de la modalidad de paquetización del proyecto. |
| **12** | **ADELANTO FEC** | Texto Badge | Indicador de adelanto de fecha (`SI` en texto verde resaltado / `NO`). |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Modal SweetAlert Confirmación | SweetAlert Modal | **Desea Liquidar Administrativamente el itemplan XXX a APROBACIÓN / OBRA?** | Diálogo modal que requiere la confirmación explícita del usuario advirtiendo el salto de flujo normal. |
| Alerta Error PO Faltante | Notificación Modal / SWAL | **Hizo algo indebido! No tiene PO MAT2 / MAT1** | Ventana modal de advertencia que bloquea la liquidación si el Itemplan no cuenta con la PO de materiales requerida. |
| Alerta Modelo Legacy | Notificación Modal / SWAL | **No permite liquidar administrativamente, ya que es del antiguo modelo.** | Bloquea la acción para proyectos que no pertenecen al esquema de paquetización actual. |
| Alerta Éxito Operativo | Notificación Toast | **Se hizo la liquidacion administrativa correctamente** | Confirma el cambio exitoso de estado en la base de datos y refresca la DataGrilla. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Usuario intenta operar sin sesión activa en el sistema. | Interrumpe la acción y solicita volver a iniciar sesión. | `MSG-GLO-001` |
| `EXC-02` | El Itemplan seleccionado en estado Diseño (2) / Licencia (19) no registra PO MAT2 (`countPO == 0`). | Rechaza la transacción y despliega la alerta `Hizo algo indebido! No tiene PO MAT2`. | `MSG-FIJ-019` |
| `EXC-03` | El Itemplan seleccionado en estado En Aprobación (3) no registra PO MAT1 (`countPO == 0`). | Rechaza la transacción y despliega la alerta `Hizo algo indebido! No tiene PO MAT1`. | `MSG-FIJ-019` |
| `EXC-04` | Intento de liquidar un Itemplan del antiguo modelo no paquetizado (`flg_paquetizado != 1, 2`). | Rechaza la acción y alerta sobre la restricción del modelo legacy. | `MSG-FIJ-001` |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Sistema SIROPE:** Desvinculación y eliminación sincrónica de la OT Principal de red (`delOtPrincipal` / `removeOTPrincipal`) al transicionar desde estado Diseño.
- **Sistema SAP ERP / Módulo Presupuestal:** Validación de existencia y vinculación de Órdenes de Pedido de Materiales (`PO MAT1` / `PO MAT2`).
- **Servicio de Almacenamiento HubLean:** Registro del historial de liquidación administrativa y traza delta de auditoría de usuarios.
- **Bus de Eventos (Kafka MSK):** Publicación del evento de dominio `fija.obra.liquidada_administrativamente.v1`.

---
#### 9.9.5 Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Restricción de acceso según perfil y autorización en árbol de permisos de liquidación. |
| **`RN-GLO-002`** | Auditoría y Registro de Transacciones | Traza inmutable de usuario (`idPersonaSession`) y registro en `log_tramas_sirope`. |
| **`RN-FIJ-001`** | Invariante Obra ≡ Itemplan | Garantía inmutable de trazabilidad unívoca del código de Itemplan en Red Fija. |
| **`RN-FIJ-019`** | Requisito Obligatorio de PO Materiales | Condición inmutable de contar con PO MAT2 o PO MAT1 autorizada para efectuar la liquidación administrativa. |