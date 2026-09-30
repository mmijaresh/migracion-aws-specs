---
flow_id: "FL-FIJ-RT-PREAPROBDI"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralbandejavalidaciondiseno"
controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
view: "vf_plantaInterna/V_bandeja_validacion.php"
model: "mf_itemplan_madre/M_bandeja_validacion.php"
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

> **Identificador del Flujo:** `FL-FIJ-RT-PREAPROBDI`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_bandeja_validacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralbandejavalidaciondiseno`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralbandejavalidaciondiseno`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_bandeja_validacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralbandejavalidaciondiseno` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralbandejavalidaciondiseno)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plantaInterna/C_bandeja_validacion.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plantaInterna/V_bandeja_validacion.php) |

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

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /gestionintegralbandejavalidaciondiseno e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plantaInterna/C_bandeja_validacion.php` y modelo `mf_itemplan_madre/M_bandeja_validacion.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralbandejavalidaciondiseno)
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

> **Identificador del Flujo:** `FL-FIJ-RT-PREAPROBDI`  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestion Integral / Ingeniería y Diseño`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija - Pre-Aprobación de Diseño)  
> **Cobertura de Rutas:** `preAprobdi`, `updtTo01di`, `getDataTablePredi`  
> **Cobertura de Historias:** `HU-FIJ-034`, `HU-FIJ-044`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-006, RN-FIJ-012, RN-FIJ-015`  
> **Mapeado por Segregación:** Sí  
> **Descripción de Segregación:** INTEGRATEL, permite consultar y validar los diseños de las obras de complejidad media/alta con la finalidad de aprobar  
> **Asociado a Perfiles:** Sí  
> **Nombre de Segregación:** Bandeja Validacion Diseño
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional de la **Bandeja de Pre-Aprobación de Diseño** (`preAprobdi`), gestionada por las empresas colaboradoras (EECC) y los gestores de ingeniería. Gobierna el filtrado mulicriterio de órdenes de trabajo (PTR) asociadas a Itemplans, la verificación de disponibilidad de tramas técnicas en el sistema SIROPE o tipo de diseño (Estudio de Campo), la confirmación mediante diálogo modal de validación, la actualización del estado de PO a validado (`01`), la derivación automatizada a estado En Certificación para proyectos truncos de alta complejidad o estudios de campo, y la emisión de solicitudes de Orden de Compra (OC) OPEX / CAPEX según corresponda.

### 9.1.2 Alcance
Comprende la consulta interactiva en la consola de pre-aprobación de diseño (`preAprobdi`), la aplicación de filtros multicriterio (Subproyecto, EECC, Zonal, Con Itemplan, Estado, Mes Previsto Ejecución, Año y Área), el renderizado dinámico de la grilla principal de 14 columnas, la confirmación modal de validación de PO/Grafo (`updtTo01di`), la reevaluación de la situación de Itemplan (Proyectos Truncos / Estudio de Campo), la actualización sincrónica del catálogo de registros y la notificación operacional al usuario.

### 9.1.3 Perfiles y Permisos (RBAC SSOT)

### 1.3.1 Matriz RACI

| Actividad / Acción | Diseñador EECC (ID 88) | Gestor Integratel (ID 92) | Sistema SIROPE | Sistema SAP ERP | HubLean Orquestador |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Filtrado de Órdenes en Bandeja (`preAprobdi`)** | **A / R** | C | I | I | **C** (Despliegue Visual DataGrilla) |
| **2. Verificación de Trama SIROPE / Estudio Campo** | I | C | **A / R** | I | **A** (Validación Trama Óptica) |
| **3. Confirmación Modal de Validación PO (`updtTo01di`)** | C | **A / R** | I | I | **A** (Modal Confirmación / SWAL) |
| **4. Actualización a Estado Validado (01)** | C | **A / R** | I | **A / R** | **A** (Actualización de PO) |
| **5. Derivación de Certificación y Solicitud OC OPEX/CAPEX** | C | **A / R** | C | C | **A / R** (Transición de Estado) |

### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Diseñador EECC** | `ID: 88 - CONTRATA DISENO` | `fija:diseno:preaprob:write` | Acceso a `preAprobdi`, consulta de grilla y envío de solicitudes de validación |
| **Gestor Integratel / Obra** | `ID: 92 - GESTOR DE OBRA` | `fija:diseno:preaprob:approve` | Confirmación modal de validación PO, asignación de Grafo y derivación de estado |
| **Sistema SIROPE** | `EXTERNAL_SIROPE` | `fija:sirope:sync` | Verificación de disponibilidad de trama de red en proyectos de diseño |
| **Sistema SAP ERP** | `EXTERNAL_SAP` | `fija:sap:grafo` | Generación de Solicitudes de Orden de Compra (OC) OPEX / CAPEX |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:diseno:orchestrate` | Servicio API target y conmutación de estado operacional de Itemplan |

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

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

### 9.2.2 Diagrama de Secuencia de Negocio End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Diseñador EECC / Gestor Integratel
    participant UI as Consola Web (BANDEJA PRE-APROBACIÓN DISEÑO)
    participant MODAL as Alerta Modal de Confirmación
    participant CORE as Sistema Orquestador HubLean Presupuestal
    participant SAP as Sistema SAP ERP / Certificación

    U->>UI: 1. Accedes a la pantalla /preAprobdi
    UI->>CORE: 2. Carga inicial de catálogo con filtros predeterminados (Con Itemplan: SI)
    CORE-->>UI: 3. Retorna dataset de órdenes PTR con validación SIROPE
    U->>UI: 4. Modifica filtros y acciona consulta (/getDataTablePredi)
    UI->>CORE: 5. Envía parámetros (Subproyecto, EECC, Zonal, Estado, Mes, Año, Área)
    CORE-->>UI: 6. Renderiza contenedor de tabla HTML con 14 columnas
    U->>UI: 7. Selecciona registro verificado y pulsa botón de confirmación (Check)
    UI->>MODAL: 8. Despliega diálogo modal: ¿Está seguro de validar la PO?
    U->>MODAL: 9. Confirma acción pulsando "Si, actualizar estado!"
    MODAL->>CORE: 10. Envía solicitud de actualización (/updtTo01di) con datos de PTR e Itemplan
    CORE->>CORE: 11. Ejecuta actualización de PO a estado 01 y valida regla Trunco / Estudio Campo
    OPT Proceso de Certificación Especial
        CORE->>SAP: 12. Emite solicitud de certificación / edición OC (OPEX o CAPEX)
        SAP-->>CORE: 13. Confirma registro de solicitud contable
    END
    CORE-->>UI: 14. Retorna respuesta exitosa y estructura de tabla re-renderizada
    UI-->>U: 15. Muestra notificación operacional de éxito y actualiza grilla
```

---
#### 9.9.3 Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectSubProy` | Dropdown Select2 (Múltiple) | **SUB PROYECTO** | Filtro selector por tipo de subproyecto de red fija. Desencadena filtrado dinámico. |
| `#selectEECC` | Dropdown Select2 | **EECC** | Filtro selector de la empresa colaboradora asignada a la obra. |
| `#selectZonal` | Dropdown Select2 | **ZONAL** | Filtro selector de la zona geográfica de ejecución del proyecto. |
| `#selectHasItemPlan` | Dropdown Select2 | **CON ITEM PLAN** | Filtro de existencia de Itemplan asociado. Valores: `SI` (Por defecto), `NO`. |
| `#selectEstado` | Dropdown Select2 (Múltiple) | **ESTADO** | Filtro por estados de registro de orden de trabajo (Valores: `003`, `004`, `005`). |
| `#selectMesEjec` | Dropdown Select2 | **MES PREVISTO EJECUCION** | Filtro por mes de programación de ejecución (Valores: Enero a Diciembre). |
| `#selectAno` | Dropdown Select2 | **AÑO** | Filtro por año de programación presupuestal (Valores: 2016 en adelante). |
| `#selectArea` | Dropdown Select2 | **AREA** | Filtro por área operativa de liquidación (Valores: `MAT`, `MO`). |
| `#contTabla` | Contenedor HTML | **Contenedor Tabla de Órdenes** | Área dinámicamente actualizada con el HTML de la grilla de pre-aprobación de diseño. |
| `a[onclick="asignarGrafo(this)"]` | Icono Accionable | **Boton Validar PO (Check)** | Inicia el proceso de confirmación para validar la PO e imputar el estado `01`. |
| Modal Confirmacion SWAL | Diálogo Modal Operativo | **Alerta Modal de Confirmación** | Muestra mensaje `¿Está seguro de validar la PO?` con confirmación explícita del usuario. |

### 9.3.2 Campos y Datos de Negocio (Grilla de 14 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :---: | :--- |
| **1** | **Acción / Validar** | Icono / Enlace HTML | Botón de validación (check verde) o etiqueta explicativa `FALTA SIROPE` si no cuenta con trama. |
| **2** | **PTR** | Texto Cadena | Identificador único de la orden de trabajo presupuestal en el sistema. |
| **3** | **ITEM PLAN** | Texto Cadena | Código único inmutable de la Obra en Red Fija (**Obra ≡ Itemplan**). |
| **4** | **MONTO MAT** | Valor Decimal | Importe valorizado asignado al rubro de Materiales. |
| **5** | **MONTO MO** | Valor Decimal | Importe valorizado asignado al rubro de Mano de Obra. |
| **6** | **SUB PROY** | Texto Cadena | Nombre descriptivo del subproyecto al que pertenece el Itemplan. |
| **7** | **ZONAL** | Texto Cadena | Zonal o región geográfica de cobertura de la obra. |
| **8** | **EECC** | Texto Cadena | Empresa colaboradora contratista responsable de la obra. |
| **9** | **FEC SOL.** | Fecha y Hora | Fecha y hora exacta de registro de la solicitud de liquidación/diseño. |
| **10** | **TPO. ESP** | Texto Formato | Tiempo de espera registrado acumulado de la orden de trabajo. |
| **11** | **MES. PREVISTO** | Texto Abreviado | Mes previsto para la ejecución de la obra de diseño. |
| **12** | **AÑO PREVISTO** | Numérico | Año presupuestal asignado para la ejecución. |
| **13** | **AREA** | Texto Cadena | Descripción técnica del área operacional (Ej: `DISEÑO_FO`, `MAT`, `MO`). |
| **14** | **ESTADO** | Texto Abreviado | Primeros 3 caracteres del estado operacional actual de la orden (Ej: `Reg`, `Pre`). |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Modal Confirmación PO | SweetAlert Modal | **¿Está seguro de validar la PO?** | Diálogo modal que requiere la confirmación explícita del usuario para ejecutar `/updtTo01di`. |
| Alerta Éxito Operativo | Notificación Toast | **Operación exitosa.** | Confirma la actualización del estado de la PO y refresca dinámicamente la tabla. |
| Alerta Error Asignación | Notificación Toast | **Error al asociar Grafo** | Notifica fallas en la actualización de la orden presupuestal o inconsistencias en BD. |
| Etiqueta Trama Pendiente | Inyección HTML Tabla | **FALTA SIROPE** | Desplegado en la columna de acción cuando la obra no cumple la validación técnica SIROPE. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intento de acceso sin sesión activa en el sistema. | Redirecciona automáticamente a la pantalla de autenticación. | `MSG-GLO-001` |
| `EXC-02` | El registro no cuenta con trama SIROPE ni corresponde a Estudio de Campo (Tipo 9). | Inhabilita el botón de validación y despliega la etiqueta de advertencia. | `MSG-FIJ-006` |
| `EXC-03` | Error en la transacción de base de datos durante la actualización de la PO (`updtTo01di`). | Cancela la transacción (rollback) y despliega alerta modal con el motivo del fallo. | `MSG-FIJ-015` |
| `EXC-04` | Falla en la generación de Solicitud de Certificación Edición OPEX / CAPEX para Estudio de Campo. | Interrumpe el proceso de pase a certificación y alerta sobre la falta de Orden de Compra. | `MSG-FIJ-012` |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Sistema SIROPE:** Validación sincrónica de disponibilidad de trama de red física óptica y coaxial (`has_sirope`).
- **Sistema SAP ERP / Módulo Certificación:** Generación automatizada de Solicitudes de Orden de Compra (OC) de edición y certificación para proyectos OPEX y CAPEX.
- **Servicio de Almacenamiento HubLean:** Resguardo inmutable del historial de liquidación y trazabilidad de cambios de estado en órdenes.
- **Bus de Eventos (Kafka MSK):** Publicación del evento de dominio `fija.obra.diseno.pre_aprobado.v1` tras la validación exitosa.

---
#### 9.9.5 Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Restricción de acceso según perfil y autorización en árbol de permisos de la bandeja. |
| **`RN-GLO-002`** | Auditoría y Registro de Transacciones | Registro inmutable del usuario (`idPersonaSession`) y fecha de actualización en BD. |
| **`RN-FIJ-001`** | Invariante Obra ≡ Itemplan | Garantía inmutable de trazabilidad unívoca entre la Obra y el Itemplan en Red Fija. |
| **`RN-FIJ-006`** | Requisito de Trama Técnica SIROPE | Condición obligatoria de existencia de trama SIROPE o tipo de diseño Estudio de Campo para validar la PO. |
| **`RN-FIJ-012`** | Transición a Estado En Certificación | Automatización de cambio de estado para proyectos truncos de alta complejidad o Estudio de Campo. |
| **`RN-FIJ-015`** | Imputación y Certificación OPEX/CAPEX | Regla de emisión de solicitudes OC de edición o certificación según la clasificación contable del proyecto. |