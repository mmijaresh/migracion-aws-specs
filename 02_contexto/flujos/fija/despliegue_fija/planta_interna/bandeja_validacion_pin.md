---
flow_id: "FL-FIJ-RT-BANDEJA_VALIDACION_PIN"
name: "Flujo Oficial de Bandeja de Validación de Liquidación PIN (Planta Interna)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejavalidacionpin"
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
# Flujo Oficial de Bandeja de Validación de Liquidación PIN (Planta Interna)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_VALIDACION_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_bandeja_validacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejavalidacionpin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Validación de Liquidación PIN (Planta Interna)** (`/bandejavalidacionpin`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_bandeja_validacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejavalidacionpin` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejavalidacionpin)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_preliq ["Pre-Liquidación por EECC"]
        start_node["🟢 Inicio: Obra Pre-Liquidada por EECC"]
        st_pre_liq["🏷️ Estado Obra: PRE-LIQUIDADO"]
    end

    subgraph sub_bandeja ["Gestión en Bandeja /bandejavalidacion"]
        act_ver_bandeja["📋 Visualizar Bandeja de Validación PIN"]
        act_filtrar["🔍 Filtrar Obras por Itemplan, Subproyecto o Zonal"]
        
        subgraph sub_iconos ["Acciones por Iconos de Tabla"]
            act_ico_ptr["📊 Icono 1: Consultar Posiciones de Orden / PTR"]
            act_ico_edit_ptr["✏️ Icono Edición: Abrir Modal Edición PTR"]
            act_ico_fotos["🖼️ Icono 2: Inspeccionar Evidencias Fotográficas"]
            act_ico_rech["❌ Icono 3: Rechazar Obra Pre-Liquidada"]
            act_ico_aprob["✅ Icono 4: Aprobar Validación de Obra"]
        end

        subgraph sub_modal_edit ["Sub-flujo Edición PTR (Permiso DB 60)"]
            gw_permiso{"❓ ¿Tiene Permiso DB 60?"}
            mode_read["👁️ Modo Lectura (Sin Botón Guardar)"]
            mode_write["✏️ Modo Edición Habilitado"]
            act_save["💾 Guardar Cambios en Partidas"]
        end
    end

    subgraph sub_dictamen ["Dictamen y Cierre Operativo"]
        gw_dictamen{"❓ ¿Resultado de Auditoría?"}
        st_terminado["🟢 Estado: TERMINADO<br>(Aprobación al 100%, Pasa a Certificación)"]
        st_rechazado["🔴 Estado: EN OBRA / PRE-LIQUIDADO RECHAZADO<br>(Devuelta a EECC para Corrección)"]
    end

    start_node --> st_pre_liq
    st_pre_liq --> act_ver_bandeja
    act_ver_bandeja --> act_filtrar
    act_filtrar --> act_ico_ptr
    act_filtrar --> act_ico_edit_ptr
    act_filtrar --> act_ico_fotos
    
    act_ico_edit_ptr --> gw_permiso
    gw_permiso -->|No| mode_read
    gw_permiso -->|Sí| mode_write
    mode_write --> act_save

    act_ico_ptr --> gw_dictamen
    act_ico_fotos --> gw_dictamen
    act_ico_rech --> act_ico_rech
    act_ico_aprob --> act_ico_aprob
    act_save --> gw_dictamen

    gw_dictamen -->|Rechazar| st_rechazado
    gw_dictamen -->|Aprobar| st_terminado

    st_terminado --> end_ok["🔴 Fin Validación: Obra Terminada"]
    st_rechazado --> end_nok["🔴 Fin Validación: Devuelta a Campo"]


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

    U->>FE: 1. Navega a /bandejavalidacionpin e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejavalidacionpin)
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

> **Identificador del Flujo:** `FLUJO-FIJ-VAL-PIN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `99` (`Planta Interna | Bandeja Validación PIN`)  
> **Permiso de Edición PO/PTR:** Permiso DB `60` (`Librería Editar PIN`)  
> **Ruta de Acceso Web:** `/bandejavalidacion`  
> **Transacción de Filtros:** `/filtrartablavalid` (`filtrartablavalid`)  
> **Transacción de Edición de PTR:** `/getPtrEditar` (`editptrpi`) $\rightarrow$ `/updateptrpi`  
> **Transacción de Aprobación:** `/ejecvalidacion` (`ejecvalidacion`)  
> **Transacción de Rechazo:** `/rechazaritemplanvalid` (`rechazaritemplanvalid`)  
> **Consultas de Detalle:** `/getPtrByItemplan` y `/abrirEvidenciaFotos`  
> **Vista Física Integrada:** `vf_plantaInterna/V_bandeja_validacion.php` y `V_edit_ptr_planta_interna.php`  
> **Controladores de Negocio:** `c_bandeja_validacion.php` y `c_edit_ptr_planta_interna.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controladores físicos c_bandeja_validacion y c_edit_ptr_planta_interna, updateptrpi y catálogo JS)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Validación de Liquidación de Planta Interna (PIN)**.

Este proceso administra la auditoría de calidad, revisión de evidencias fotográficas, verificación y edición de Posiciones de Orden (PO / PTR) y dictamen de aprobación o rechazo sobre las obras de Planta Interna pre-liquidadas por las Empresas Colaboradoras (EECC).

Al hacer clic en el botón de consultar/editar PTR (`/getPtrEditar`), el sistema despliega la modal de actividades. Si el usuario cuenta con el **Permiso DB 60** (`Librería Editar PIN`), la pantalla habilita los controles de edición por partidas y el botón de guardado **`btnSave`**, el cual transmite los cambios mediante la transacción `/updateptrpi` hacia la tabla `ptr_x_actividades_x_zonal`. Si el usuario no tiene dicho permiso, la modal se presenta en **modo lectura sin botón de guardado**.

La aprobación de esta etapa (`/ejecvalidacion`) valida el 100% de ejecución física en central telefónica/sala de datos, transicionando la obra al estado `TERMINADO` y desencadenando la generación de Solicitudes de Edición y Certificación de Orden de Compra ante SAP ERP.

### 9.1.2 Alcance
Aplica a los **Gestores de Calidad**, **Supervisores de Red Fija de Integratel**, **Jefes de Despliegue de Redes** y **Auditores Operativos** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Validación PIN (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_preliq ["Pre-Liquidación por EECC"]
        start_node["🟢 Inicio: Obra Pre-Liquidada por EECC"]
        st_pre_liq["🏷️ Estado Obra: PRE-LIQUIDADO"]
    end

    subgraph sub_bandeja ["Gestión en Bandeja /bandejavalidacion"]
        act_ver_bandeja["📋 Visualizar Bandeja de Validación PIN"]
        act_filtrar["🔍 Filtrar Obras por Itemplan, Subproyecto o Zonal"]
        
        subgraph sub_iconos ["Acciones por Iconos de Tabla"]
            act_ico_ptr["📊 Icono 1: Consultar Posiciones de Orden / PTR"]
            act_ico_edit_ptr["✏️ Icono Edición: Abrir Modal Edición PTR"]
            act_ico_fotos["🖼️ Icono 2: Inspeccionar Evidencias Fotográficas"]
            act_ico_rech["❌ Icono 3: Rechazar Obra Pre-Liquidada"]
            act_ico_aprob["✅ Icono 4: Aprobar Validación de Obra"]
        end

        subgraph sub_modal_edit ["Sub-flujo Edición PTR (Permiso DB 60)"]
            gw_permiso{"❓ ¿Tiene Permiso DB 60?"}
            mode_read["👁️ Modo Lectura (Sin Botón Guardar)"]
            mode_write["✏️ Modo Edición Habilitado"]
            act_save["💾 Guardar Cambios en Partidas"]
        end
    end

    subgraph sub_dictamen ["Dictamen y Cierre Operativo"]
        gw_dictamen{"❓ ¿Resultado de Auditoría?"}
        st_terminado["🟢 Estado: TERMINADO<br>(Aprobación al 100%, Pasa a Certificación)"]
        st_rechazado["🔴 Estado: EN OBRA / PRE-LIQUIDADO RECHAZADO<br>(Devuelta a EECC para Corrección)"]
    end

    start_node --> st_pre_liq
    st_pre_liq --> act_ver_bandeja
    act_ver_bandeja --> act_filtrar
    act_filtrar --> act_ico_ptr
    act_filtrar --> act_ico_edit_ptr
    act_filtrar --> act_ico_fotos
    
    act_ico_edit_ptr --> gw_permiso
    gw_permiso -->|No| mode_read
    gw_permiso -->|Sí| mode_write
    mode_write --> act_save

    act_ico_ptr --> gw_dictamen
    act_ico_fotos --> gw_dictamen
    act_ico_rech --> act_ico_rech
    act_ico_aprob --> act_ico_aprob
    act_save --> gw_dictamen

    gw_dictamen -->|Rechazar| st_rechazado
    gw_dictamen -->|Aprobar| st_terminado

    st_terminado --> end_ok["🔴 Fin Validación: Obra Terminada"]
    st_rechazado --> end_nok["🔴 Fin Validación: Devuelta a Campo"]
```

### 9.2.2 Diagrama de Secuencia de Interacción y Edición de PTR (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor de Calidad / Integratel
    participant UI as Vista Web (/bandejavalidacion)
    participant C_VAL as Controlador c_bandeja_validacion
    participant C_EDIT as Controlador c_edit_ptr_planta_interna
    participant M_EDIT as Modelo M_edit_ptr_planta_interna
    participant DB as Base de Datos Operacional

    G->>UI: 1. Accede a la Bandeja de Validación PIN
    UI->>C_VAL: 2. Petición HTTP GET /bandejavalidacion
    C_VAL-->>UI: 3. Renderiza grilla con lista de obras y botones de acción

    G->>UI: 4. Clic en "Editar / Consultar PTR" (Itemplan + PTR)
    UI->>C_EDIT: 5. Petición HTTP GET /getPtrEditar (?item=...&ptr=...)
    C_EDIT->>M_EDIT: 6. Consulta actividades de la PTR en ptr_x_actividades_x_zonal
    M_EDIT-->>C_EDIT: 7. Retorna lista de partidas, baremos, costos MO y MAT
    C_EDIT->>C_EDIT: 8. Evalúa Permiso DB 60 (Librería Editar PIN)

    alt Con Permiso DB 60
        C_EDIT-->>UI: 9a. Retorna modal con inputs editables y botón "btnSave" (Guardar)
        G->>UI: 10. Modifica cantidades/partidas y presiona "Guardar" (btnSave)
        UI->>C_EDIT: 11. Petición HTTP POST /updateptrpi (actividades[])
        C_EDIT->>M_EDIT: 12. Actualiza/Inserta registros en ptr_x_actividades_x_zonal
        M_EDIT->>DB: 13. Actualizar Registros / Inscribir Registro partidas valorizadas
        DB-->>M_EDIT: 14. Confirmación de actualización
        C_EDIT-->>UI: 15. Respuesta Respuesta Backend de éxito: PTR Actualizada
    else Sin Permiso DB 60
        C_EDIT-->>UI: 9b. Retorna modal en modo solo lectura (Sin botón Guardar)
    end

    G->>UI: 16. Dictamina aprobación final al 100%
    UI->>C_VAL: 17. Petición HTTP POST /ejecvalidacion (itemplan)
    C_VAL->>DB: 18. Actualizar Registros planobra SET idEstadoPlan = TERMINADO
    DB-->>C_VAL: 19. Confirmación
    C_VAL-->>UI: 20. Notificación: Obra Aprobada y Terminada
```

---
#### 9.9.3 Especificación Canónica de Pantalla y Componentes UI

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `filtrarItem` | Campo de Texto | Filtro por Código Itemplan | Permite buscar de forma directa una obra específica por su código de 10 dígitos. |
| `selectSubProy` | Desplegable de Selección | Subproyecto | Filtra las obras pre-liquidadas por su especialidad técnica. |
| `contTabla` | Grilla de Datos Dinámica | Tabla de Obras a Validar | Muestra las obras pendientes con columnas de fechas, EECC, Zonal e iconos de acción. |
| `btnIcoPtr` | Icono de Acción (Tabla) | Consultar PTR / POs | Invoca `/getPtrByItemplan` para revisar la valorización en modo resumen. |
| `btnEditPtr` | Icono de Acción (Tabla) | Editar PTR / Partidas | Invoca `/getPtrEditar` desplegando la ventana modal de edición de partidas. |
| `btnSave` | Botón de Acción (Modal) | Guardar Cambios (Edición PTR) | Disparado por evento `savePTR(this)` invocando `/updateptrpi` para guardar los cambios (visible con Permiso DB 60). |
| `btnIcoFotos` | Icono de Acción (Tabla) | Evidencias Fotográficas | Invoca la transacción `/abrirEvidenciaFotos` para auditar fotos de instalación en sala. |
| `btnIcoRechazar` | Icono de Acción (Tabla) | Rechazar Validación | Invoca `/rechazaritemplanvalid` previa confirmación para devolver la obra a la EECC. |
| `btnIcoAprobar` | Icono de Acción (Tabla) | Aprobar Validación (100%) | Invoca `/ejecvalidacion` para aprobar la pre-liquidación y pasar la obra a estado TERMINADO. |
| `modalEditarPTR` | Ventana Modal | Editar PTR / Partidas PIN | Vista `V_edit_ptr_planta_interna` con tabla de partidas, cantidades y montos desglosados. |

### 9.3.2 Campos y Datos de Negocio (Edición de PTR PIN - `updateptrpi`)

| Columna / Campo | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `itemplan` | Código Itemplan | Alfanumérico (`10` dígitos) | Código único de la obra asociada a la Posición de Orden. |
| `ptr` | Código de PTR / PO | Alfanumérico (`YYYY-XXXXXXXXX`) | Identificador de la Posición de Orden de Mano de Obra en Planta Interna. |
| `idActividad` | Partida / Actividad | Numérico (ID) | Código de la partida normada seleccionada. |
| `descripcion` | Descripción de Partida | Alfanumérico | Detalle de la tarea técnica (ej. Inserción de Tarjetas, TSS). |
| `baremo` | Baremo Normativo | Numérico Decimal | Factor de esfuerzo / horas hombre asociadas a la partida. |
| `cantidad` | Cantidad Ejecutada | Numérico Entero / Decimal | Cantidad real instalada/ejecutada en la central telefónica. |
| `costo` | Precio Unitario MO | Numérico Moneda (`S/`) | Costo de mano de obra por unidad según el preciario zonal. |
| `costo_mo` | Costo Total Mano Obra | Numérico Moneda (`S/`) | Calculado: `baremo * cantidad * costo`. |
| `costo_mat` | Costo Total Materiales | Numérico Moneda (`S/`) | Costo de kits o materiales asociados a la partida. |
| `total` | Costo Total Partida | Numérico Moneda (`S/`) | Calculado: `costo_mo + costo_mat`. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `alertSavePtrOk` | Notificación Flotante Verde | *"Se actualizó la PTR correctamente"* | Confirma el procesamiento de `/updateptrpi` y la actualización de partidas. |
| `alertValidaOk` | Notificación Flotante Verde | *"Se ejecutó la validación correctamente para el Itemplan: [CÓDIGO]"* | Confirma el dictamen de aprobación al 100% y el pase a estado TERMINADO. |
| `alertRechazoOk` | Notificación Flotante Roja | *"Se registró el rechazo de validación para el Itemplan: [CÓDIGO]"* | Confirma el rechazo y la devolución de la obra a la EECC. |
| `alertNoPermisoSave` | Bloqueo Visibilidad | Botón `btnSave` oculto | Se aplica en `V_edit_ptr_planta_interna` cuando el perfil no posee el Permiso DB 60. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-PIN-VAL-001` | Intento de guardar edición de PTR sin contar con el Permiso DB 60 (`Librería Editar PIN`) | El sistema oculta el botón Guardar y restringe la modal a modo solo lectura | `MSG-FIJ-023` |
| `ESC-PIN-VAL-002` | Edición de partidas en `/updateptrpi` que supere el límite de la bolsa presupuestal | Bloquea el guardado y exige solicitar un incremento vía Solicitud de Exceso | `MSG-FIJ-020` |
| `ESC-PIN-VAL-003` | Rechazo de validación por inconsistencia en partidas o evidencias fotográficas | Devuelve la obra a la EECC en estado `EN OBRA` registrando el quiebre de calidad | `MSG-FIJ-021` |

---
#### 9.9.4 Matriz de Transición de Estados en Validación PIN

| Estado Origen | Transacción Ejecutada | Estado Destino | Condición y Efecto Operativo |
| :--- | :--- | :--- | :--- |
| `PRE-LIQUIDADO` | `/updateptrpi` | `PRE-LIQUIDADO` | Actualiza montos y partidas de la PTR en `ptr_x_actividades_x_zonal`. |
| `PRE-LIQUIDADO` | `/ejecvalidacion` (Aprobar) | `TERMINADO` | Auditoría conforme al 100%. Genera solicitudes para edición/certificación OC. |
| `PRE-LIQUIDADO` | `/rechazaritemplanvalid` (Rechazar) | `EN OBRA` | Auditoría rechazada. Revierte la obra a la EECC para subsanar observaciones. |

---
#### 9.9.5 Puntos de Integración y Reglas de Negocio Vinculadas

### 9.5.1 Integraciones de Plataforma
* **Librería de Edición PTR PIN (`c_edit_ptr_planta_interna`):** Invocación de `/getPtrEditar` y envío de partidas vía `/updateptrpi` para actualizar la composición financiera de la PO.
* **Inspección de Evidencias Fotografícas:** Consulta asíncrona de la galería de fotos cargadas por la EECC mediante `/abrirEvidenciaFotos`.
* **Control Presupuestal y SAP ERP:** Al culminar la aprobación (`/ejecvalidacion`), se activa la verificación de presupuesto para habilitar la certificación desatendida en SAP ERP.

### 9.5.2 Reglas de Negocio Aplicables
* [`RN-FIJ-017`](../../../01_glosario/reglas_negocio/fija.md): Control de permisos RBAC para edición de PTR (Permiso DB 60).
* [`RN-FIJ-018`](../../../01_glosario/reglas_negocio/fija.md): Obligatoriedad de auditoría de evidencias fotográficas para pre-liquidación PIN.
* [`RN-FIJ-019`](../../../01_glosario/reglas_negocio/fija.md): Validación del 100% de avance de actividades registradas para pase a TERMINADO.