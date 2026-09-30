---
flow_id: "FL-FIJ-RT-PQT_REVERSIONTRUNCO"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralreversiontruncoenobra"
controller: "controllers/cf_pqt_plan_obra/C_consulta.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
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

> **Identificador del Flujo:** `FL-FIJ-RT-PQT_REVERSIONTRUNCO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralreversiontruncoenobra`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralreversiontruncoenobra`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_plan_obra/C_consulta.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralreversiontruncoenobra` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralreversiontruncoenobra)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_plan_obra/C_consulta.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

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
    subgraph sub_gestor ["1. Gestor de Obra / Analista de Licencias"]
        node_start["🟢 Inicio: Acceso a Consola de Reversión Trunco (/pqt_reversionTrunco)"] --> node_auth{"¿Cuenta con Permiso Habilitado para Reversión Trunca?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_input["Ingresar Código de Itemplan y Solicitar Búsqueda"]
    end

    subgraph sub_busqueda ["2. Motor de Validación de Situación Trunca"]
        node_input --> node_val_trunco{"¿Obra en Sub-Estado Trunco Validadas (Situación 3)?"}
        node_val_trunco -- "No" --> node_err_trunco["Notificar Error: El Itemplan no se encuentra en situación trunca válida"]
        node_val_trunco -- "Sí" --> node_check_po{"¿Registra Orden de Pedido (PO) de Materiales Activa?"}
    end

    subgraph sub_evaluacion ["3. Evaluación Automática de Destino de Reversión"]
        node_check_po -- "Sí (PO Material Activa)" --> node_block_po["Bloquear Transacción y Desplegar Alerta: TIENE PO DE MATERIAL ACTIVA"]
        node_check_po -- "No (Sin PO Material)" --> node_check_lic{"¿Registra Licencias de Obra (total_licencias > 0)?"}
        
        node_check_lic -- "Sí (> 0 Licencias)" --> node_set_lic["Establecer Sub-Estado Destino: En Licencia (ID 19)"]
        node_check_lic -- "No (0 Licencias)" --> node_set_dis["Establecer Sub-Estado Destino: Diseño (ID 2)"]
    end

    subgraph sub_reversion ["4. Confirmación y Registro Inmutable"]
        node_set_lic --> node_render_grid["Desplegar Fila en Grilla con Botón Revertir (Icono Azul Replay)"]
        node_set_dis --> node_render_grid
        node_render_grid --> node_click["Accionar Botón Revertir"]
        node_click --> node_save["Actualizar Sub-Estado Trunco y Registrar Traza Inmutable en Log de Reversión"]
        node_save --> node_eval_cert["Evaluar Pase en Certificación y Confirmar Transacción"]
        node_eval_cert --> node_end["🔴 Fin: Itemplan Revertido Exitosamente"]
        node_block_po --> node_end
        node_err_trunco --> node_end
        node_login --> node_end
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

    U->>FE: 1. Navega a /gestionintegralreversiontruncoenobra e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_plan_obra/C_consulta.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralreversiontruncoenobra)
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

> **Identificador del Flujo:** `FL-FIJ-RT-PQT_REVERSIONTRUNCO` (Ruta: `pqt_reversionTrunco`)  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestión Integral / Reversión Trunco`)  
> **Dominio:** Red Fija (`fija`)  
> **Ubicación Código Físico:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\`  
> **Controlador Backend:** `application/controllers/cf_pqt_plan_obra/C_reversion_trunco_diseno_licencia.php`  
> **Vista Frontend:** `application/views/vf_pqt_plan_obra/v_reversion_trunco_diseno_licencia.php`  
> **Modelo SQL:** `application/models/mf_pqt_plan_obra/m_reversion_trunco.php`  
> **Ruta URL:** `/pqt_reversionTrunco`  
> **Permisos DB (Tree ID):** `ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL`, `ID_REVERSION_TRUNCO_OBRA` (`ID_MODULO_PAQUETIZADO`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-019`  
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Especificar el flujo operacional de la consola de **Reversión Trunco en Obra a Estado Diseño / Licencia** (`/pqt_reversionTrunco`). Este módulo permite a los gestores de obra autorizados consultar Itemplans en condición trunca en la etapa En Obra, validar si cuentan con Orden de Pedido de Materiales activa (`has_po_mat_activa`), evaluar el conteo de licencias registradas y ejecutar el cambio de sub-estado trunco hacia **Diseño** (ID 2) o **En Licencia** (ID 19).

### 9.1.2 Alcance
Comprende la filtración de la obra por código de Itemplan (`filtrarTabla`), la validación de la situación trunca previa (`trunco_situacion == 3`), el bloqueo transaccional si la obra registra PO de materiales activa (`TIENE PO DE MATERIAL ACTIVA`), la evaluación automática del destino (`total_licencias > 0` $\rightarrow$ En Licencia / `0` $\rightarrow$ Diseño), la transacción con log inmutable (`revetirTruncoObra`) y la consulta del historial (`getLogRevertLicByIP`).

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid - Lenguaje 100% Gerencial)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Gestor de Obra / Analista de Licencias"]
        node_start["🟢 Inicio: Acceso a Consola de Reversión Trunco (/pqt_reversionTrunco)"] --> node_auth{"¿Cuenta con Permiso Habilitado para Reversión Trunca?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_input["Ingresar Código de Itemplan y Solicitar Búsqueda"]
    end

    subgraph sub_busqueda ["2. Motor de Validación de Situación Trunca"]
        node_input --> node_val_trunco{"¿Obra en Sub-Estado Trunco Validadas (Situación 3)?"}
        node_val_trunco -- "No" --> node_err_trunco["Notificar Error: El Itemplan no se encuentra en situación trunca válida"]
        node_val_trunco -- "Sí" --> node_check_po{"¿Registra Orden de Pedido (PO) de Materiales Activa?"}
    end

    subgraph sub_evaluacion ["3. Evaluación Automática de Destino de Reversión"]
        node_check_po -- "Sí (PO Material Activa)" --> node_block_po["Bloquear Transacción y Desplegar Alerta: TIENE PO DE MATERIAL ACTIVA"]
        node_check_po -- "No (Sin PO Material)" --> node_check_lic{"¿Registra Licencias de Obra (total_licencias > 0)?"}
        
        node_check_lic -- "Sí (> 0 Licencias)" --> node_set_lic["Establecer Sub-Estado Destino: En Licencia (ID 19)"]
        node_check_lic -- "No (0 Licencias)" --> node_set_dis["Establecer Sub-Estado Destino: Diseño (ID 2)"]
    end

    subgraph sub_reversion ["4. Confirmación y Registro Inmutable"]
        node_set_lic --> node_render_grid["Desplegar Fila en Grilla con Botón Revertir (Icono Azul Replay)"]
        node_set_dis --> node_render_grid
        node_render_grid --> node_click["Accionar Botón Revertir"]
        node_click --> node_save["Actualizar Sub-Estado Trunco y Registrar Traza Inmutable en Log de Reversión"]
        node_save --> node_eval_cert["Evaluar Pase en Certificación y Confirmar Transacción"]
        node_eval_cert --> node_end["🔴 Fin: Itemplan Revertido Exitosamente"]
        node_block_po --> node_end
        node_err_trunco --> node_end
        node_login --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia Técnico End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra
    participant C as C_reversion_trunco_diseno_licencia (Controlador)
    participant M as m_reversion_trunco (Modelo)
    participant V as v_reversion_trunco_diseno_licencia (Vista)

    U->>C: GET /pqt_reversionTrunco
    C->>C: Verifica sesión y permiso ID_REVERSION_TRUNCO_OBRA
    C->>V: load->view('vf_pqt_plan_obra/v_reversion_trunco_diseno_licencia', $data)
    V-->>U: Muestra consola con input Itemplan
    U->>C: POST /filtrarTabla (itemplan)
    C->>M: getItemplanByFiltros(itemplan)
    C->>C: Evalúa has_po_mat_activa y total_licencias
    ALT Con PO Material Activa
        C-->>V: Muestra mensaje rojo: TIENE PO DE MATERIAL ACTIVA
    ELSE Sin PO Material
        C-->>V: Renderiza fila con botón Revertir (ID 19 En Licencia / ID 2 Diseño)
        U->>C: POST /revetirTruncoObra (itemplan, idTruncoSituacion)
        C->>M: updateTruncoSituacionPlanobra(itemplan, dataUpdate, dataLog)
        C->>M: evaluarTruncoPaseEnCertificacion(itemplan, trunco_situacion)
        C-->>V: Confirma commit de transacción y actualiza tabla
    END
```

---
#### 9.9.3 Componentes Físicos y Elementos de Pantalla

### 9.3.1 Formulario de Búsqueda y Validación

| Elemento UI | Componente / Selector HTML | Uso y Función de Negocio |
| :--- | :--- | :--- |
| **Input Código Itemplan** | `#txtItemplan` | Recibe el código de obra para consultar la condición trunca. |
| **Acción Buscar** | Botón / Action `filtrarTabla` | Ejecuta la consulta de la obra y evalúa la presencia de POs activas y licencias. |

### 9.3.2 Campos de la Grilla de Reversión (9 Columnas Reales)

| Columna | Nombre en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :---: | :--- |
| **1** | **ACCIÓN** | Botón HTML / Alerta Texto | Muestra el **Botón Revertir** (icono azul `zmdi-replay`) o el texto rojo bloqueante `TIENE PO DE MATERIAL ACTIVA.`. |
| **2** | **ITEMPLAN** | Texto Cadena | Código único inmutable de la Obra en Red Fija (**Obra ≡ Itemplan**). |
| **3** | **ESTADO IP** | Texto Cadena | Estado operacional principal de la obra (ej: `EN OBRA`). |
| **4** | **TRUNCO SITUACIÓN ACTUAL** | Texto Cadena | Descripción del sub-estado trunco actual de la obra. |
| **5** | **TRUNCO SITUACIÓN NUEVO** | Texto Cadena | Muestra el sub-estado destino: **En Licencia** (si `total_licencias > 0`) o **Diseño** (si `total_licencias == 0`). |
| **6** | **NOMBRE** | Texto Cadena | Nombre del proyecto de infraestructura registrado. |
| **7** | **PROYECTO** | Texto Cadena | Nombre del proyecto institucional de Red Fija. |
| **8** | **SUBPROYECTO** | Texto Cadena | Nombre del subproyecto técnico asignado. |
| **9** | **EECC** | Texto Cadena | Empresa colaboradora contrata asignada a la obra. |

### 9.3.3 Tabla de Log e Historial de Reversión (`#table_log`)

| Columna | Nombre en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :---: | :--- |
| **1** | **ESTACIÓN** | Texto Cadena | Estación de trabajo asociada al cambio de sub-estado. |
| **2** | **USUARIO REGISTRO** | Texto Cadena | Nombre del usuario que ejecutó la transacción de reversión. |
| **3** | **FECHA REGISTRO** | Fecha / Hora | Estampa de tiempo inmutable en que se procesó el cambio. |

---
#### 9.9.4 Auditoría de Código y Invariante de Verdad

* **Ubicación Físico-Lógica Comprobada:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_pqt_plan_obra\C_reversion_trunco_diseno_licencia.php`
* **Vista Asociada Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\views\vf_pqt_plan_obra\v_reversion_trunco_diseno_licencia.php`
* **Modelo Asociado Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\models\mf_pqt_plan_obra\m_reversion_trunco.php`
* **Confirmación de No-Alucinación:** Módulo verificado contra código PHP real en `obra2.0`.