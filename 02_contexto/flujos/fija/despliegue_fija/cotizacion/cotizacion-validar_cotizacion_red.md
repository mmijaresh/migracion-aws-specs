---
flow_id: "FL-FIJ-RT-VALCOTI"
name: "Flujo Oficial de Validar Cotización RED"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 115
route: "/valCoti"
controller: "controllers/cf_cotizacion/C_validar_cotizacion.php"
view: "vf_cotizacion/v_validar_cotizacion.php"
model: "mf_cotizacion/m_validar_cotizacion.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-042"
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
  - "RN-FIJ-002"
---

# Flujo Oficial de Validar Cotización RED

> **Identificador del Flujo:** `FL-FIJ-RT-VALCOTI`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso ID:** `115` | **Ruta:** `/valCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-042`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Validar Cotización RED** (`/valCoti`), gobernando la evaluación, revisión de evidencias de obra (`uploads/evidencias/`), validación de montos de Mano de Obra (MO) y Materiales (MAT), dictamen de aprobación transaccional y generación automática de la Solicitud de Orden de Compra (OC CAPEX / OPEX) para proyectos de Red Fija.

### 1.2 Alcance
Aplica a los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) con permiso DB `115` activo (`VALIDAR COTIZACION RED`). La consola permite revisar las propuestas de cotización presentadas por la contrata, auditar archivos comprimidos ZIP de evidencias, validar la disponibilidad de saldo en cuentas OPEX o ejecutar la adjudicación automática en obras CAPEX.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Consola (/valCoti)** | **A / R** | C | I | **C** (Valida Permiso 115) |
| **2. Auditoría de Evidencias de Cotización** | **A / R** | C | I | **A** (Recupera Archivos ZIP) |
| **3. Ejecutar Aprobación de Cotización (`validarCotizacion` `accion=1`)** | **A / R** | C | **A** | **A / R** (Valida MO > 0, Opex/Capex, Actualiza BD) |
| **4. Ejecutar Rechazo de Cotización (`validarCotizacion` `accion=2`)** | **A / R** | C | **A** | **A / R** (Registra Motivo y Devuelve a EECC) |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Validar Cotización RED (/valCoti)"] --> act_init["Acceder a la Consola de Validación de Cotizaciones RED"]
    
    act_init --> act_query["Consultar Solicitudes de Cotización Pendientes (getItemplanPreRegistro)"]
    act_query --> act_render["Desplegar Grilla Tabulada de Propuestas con Accesos a Evidencias"]
    
    act_render --> act_evi["Auditar Archivos de Evidencias Técnicas (Modal #data-table2)"]
    act_evi --> gw_eval{"❓ ¿Dictamen del Validador TDP (Acción en validarCotizacion)?"}
    
    gw_eval -- "Aprobar Cotización (accion = 1)" --> gw_mo{"❓ ¿Monto de Mano de Obra (MO) > 0?"}
    
    gw_mo -- "No" --> end_mo_err["🔴 Reclamación: El Monto de MO no puede ser 0"]
    gw_mo -- "Sí" --> gw_opex{"❓ ¿Tipo de Financiamiento del Proyecto (flg_opex)?"}
    
    gw_opex -- "Proyecto OPEX (flg_opex = 2)" --> gw_saldo{"❓ ¿Cuenta OPEX posee Saldo Disponible?"}
    gw_saldo -- "Sin Saldo" --> end_saldo_err["🔴 Reclamación: Cuenta OPEX sin Monto Disponible"]
    gw_saldo -- "Con Saldo" --> act_app_opex["Actualizar Estado a Cotización Aprobada (4), Cargar Costos MO/MAT e Imputar Cuenta OPEX"]
    act_app_opex --> end_ok_opex["🔴 Cotización RED OPEX Aprobada y Registrada"]
    
    gw_opex -- "Proyecto CAPEX / Emergencia" --> act_app_capex["Adjudicar Obra a EECC, Transicionar Estado a 'PENDIENTE DE OC' y Generar Solicitud OC CAPEX"]
    act_app_capex --> end_ok_capex["🔴 Cotización RED CAPEX Aprobada y Solicitud OC Creada"]
    
    gw_eval -- "Rechazar Cotización (accion = 2)" --> act_input_motivo["Ingresar Motivo de Observación y Comentario Justificativo"]
    act_input_motivo --> act_rech_db["Actualizar Estado a Cotización Rechazada (3), Registrar Log y Devolver Expediente a EECC"]
    act_rech_db --> end_rech["🔴 Cotización RED Rechazada y Devuelta a EECC"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario Autorizado
    participant FE as Consola UI de Validación RED
    participant BE as Orquestador Backend (Orquestador Backend)
    participant DB as Base de Datos Repositorio

    U->>FE: 1. Inicia sesión y navega a /valCoti
    FE->>BE: 2. Solicita carga de bandeja y combos (Proyecto, EECC)
    BE->>DB: 3. Valida Permiso 115 e invoca Consultar Itemplan Pre-Registrado
    DB-->>BE: 4. Retorna dataset de cotizaciones pendientes
    BE-->>FE: 5. Renderiza vista Vista de Pantalla con grilla #data-table

    opt Consulta de Evidencias Adjuntas
        U->>FE: 6. Selecciona icono de Evidencias
        FE->>BE: 7. Solicita lista de archivos (makeHTMLTablaEvidencias)
        BE->>DB: 8. Consulta tabla evidencias_cotizacion
        DB-->>BE: 9. Retorna rutas de archivos ZIP/PDF en /uploads/evidencias/
        BE-->>FE: 10. Despliega modal #data-table2 con enlaces de descarga
    end

    alt Ejecución de Aprobación de Cotización (`validarCotizacion` accion=1)
        U->>FE: 11. Hace clic en botón Validar Cotización
        FE->>BE: 12. Envía Registrar Transacción de Registrar Validación de Cotización con itemplan y accion=1
        BE->>DB: 13. Obtiene infoPlan y infoCotizacion (getInfoCotizacionSub)
        alt Monto MO == 0
            BE-->>FE: 14. Retorna error ("El monto de MO no puede ser 0")
        else Monto MO > 0 y Proyecto OPEX (flg_opex = 2)
            BE->>DB: 15. Verifica disponibilidad en cuenta OPEX (countOpex y getOpex)
            alt Saldo Disponible OK
                BE->>DB: 16. Executa Registrar Aprobación de Cotización OPEX -> Actualiza cotizacion_analisis (estado=4) y planobra (costos MO/MAT)
                BE->>DB: 17. Inserta log en m_log_cotizacion (Estado 8 - Aprobado)
                BE-->>FE: 18. Muestra notificación de cotización OPEX aprobada
            else Sin Saldo OPEX
                BE-->>FE: 19. Retorna error ("Cuenta OPEX sin MONTO DISPONIBLE")
            end
        else Monto MO > 0 y Proyecto CAPEX
            BE->>DB: 20. Adjudica obra a EECC y genera Solicitud OC CAPEX
            BE->>DB: 21. Inserta log de aprobación
            BE-->>FE: 22. Muestra notificación de cotización CAPEX aprobada y Solicitud OC generada
        end
    else Ejecución de Rechazo de Cotización (`validarCotizacion` accion=2)
        U->>FE: 23. Hace clic en botón Rechazar Cotización e ingresa motivo
        FE->>BE: 24. Envía Registrar Transacción de Registrar Validación de Cotización con itemplan, accion=2 y motivo
        BE->>DB: 25. Actualiza cotizacion_analisis (estado=3) y registra comentario
        BE->>DB: 26. Inserta log de rechazo en m_log_cotizacion
        BE-->>FE: 27. Muestra notificación de cotización rechazada y devuelta a EECC
    end
```

---

## 3. Matriz Canónica de Componentes UI, Campos y Escenarios

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#subProy` | Dropdown Select2 | `Subproyecto` | Filtra las cotizaciones RED por subproyecto técnico. |
| `#eecc` | Dropdown Select2 | `Empresa Colaboradora (EECC)` | Filtra por la contratista que presentó la propuesta. |
| `#itemplanFil` | Input Text | `Itemplan` | Búsqueda rápida por código único de obra RED. |
| `#data-table` | DataTables UI | `Grilla de Propuestas RED` | Tabla principal con listado de cotizaciones, montos MO/MAT y botones de acción. |
| `#data-table2` | Modal Diálogo | `Archivos de Evidencias` | Modal que lista los archivos adjuntos (`ZIP`, `PDF`) subidos en `/uploads/evidencias/`. |
| `btnValidar` | Botón Acción | `Validar Cotización` | Invoca la función JS que dispara `validarCotizacion` con `accion = 1`. |
| `btnRechazar` | Botón Acción | `Rechazar Cotización` | Invoca la función JS que dispara `validarCotizacion` con `accion = 2` solicitando motivo. |

### 3.2 Campos y Datos de Negocio (Grilla `#data-table` de 10 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|:---:|---|---|---|
| 1 | `Acción` | Botones UI | Acciones operativas para aprobar (`validarCotizacion`) o rechazar la propuesta. |
| 2 | `Itemplan` | Alfanumérico | Código único del Itemplan de Red Fija (`itemplan`). |
| 3 | `Monto MO` | Numérico Moneda (S/) | Importe presupuestado para Mano de Obra (`costo_mano_obra`). Exige `> 0` para aprobar. |
| 4 | `Monto MAT` | Numérico Moneda (S/) | Importe valorizado para Materiales (`costo_materiales`). |
| 5 | `Monto Total` | Numérico Moneda (S/) | Importe total acumulado de la cotización RED (`costo_total`). |
| 6 | `Proyecto` | Texto | Descripción del proyecto padre (`proyectoDesc`). |
| 7 | `Subproyecto` | Texto | Descripción del subproyecto específico (`subProyectoDesc`). |
| 8 | `EECC` | Texto | Empresa Colaboradora / Contratista asignada (`empresaColabDesc`). |
| 9 | `Jefatura` | Texto | Jefatura zonal responsable de la zona. |
| 10 | `Evidencias` | Enlace / Icono | Botón que abre el modal `#data-table2` para descargar archivos adjuntos. |

### 3.3 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `EXC-VAL-001` | Sesión de usuario caducada al presionar Validar. | Interrumpe el proceso y exige autenticación activa. | `Su sesión ha expirado, ingrese nuevamente!!` |
| `EXC-VAL-002` | Presupuesto con Monto de Mano de Obra (MO) igual a 0. | Bloquea la aprobación y notifica el error de costo. | `El monto de la Mano de Obra no puede Ser 0.` |
| `EXC-VAL-003` | Obra OPEX sin saldo disponible en la cuenta presupuestal. | Rechaza la aprobación por insuficiencia de fondos OPEX. | `Cuenta OPEX sin MONTO DISPONIBLE` |
| `EXC-VAL-004` | Obra OPEX sin cuenta asignada al subproyecto. | Bloquea la aprobación exigiendo registro de cuenta OPEX. | `No tiene cuenta OPEX registrada` |
| `EXC-VAL-005` | Intento de duplicación de Solicitud de OC. | Previene la generación redundante de órdenes de compra. | `Ya tiene una solicitud pendiente, verificar.` |

---

## 9. Desensamblado Empírico Físico-Lógico AS-IS 1:1

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/application//valCoti`  
> **ID Permiso DB:** `115` (`VALIDAR COTIZACION RED`, Padre ID `224`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_validar_cotizacion.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_validar_cotizacion.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `m_validar_cotizacion.php` (`application/models/mf_cotizacion/`)  
> **Tablas DB Involucradas:** `planobra`, `cotizacion_analisis`, `evidencias_cotizacion`, `cuentas_opex`, `solicitud_orden_compra`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 5 componentes: Controlador, Vista, Modelo SQL, Lógica de Adjudicación/OPEX y Permisos DB)

#### 9.9.1 Objetivo y Alcance Técnico

### 9.1.1 Objetivo Técnico
Consola de validación técnico-económica de propuestas de cotización RED. Administra la recepción de evidencias adjuntas, valida la disponibilidad de montos MO/MAT y saldos en cuentas OPEX/CAPEX, y ejecuta la adjudicación automática o devolución a la contrata a través del método `Registrar Validación de Cotización`.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a /valCoti (Permiso DB 115)"] --> act_init["Invocación Orquestador Backend -> Cargar Consola Principal"]
    
    act_init --> act_sql["Ejecutar Consultar Itemplan Pre-Registrado en Modelo de Datos"]
    act_sql --> act_render["Cargar Consola de Vista de Pantalla con Grilla #data-table"]
    
    act_render --> gw_eval{"❓ ¿Acción Invocada en Registrar Validación de Cotización?"}
    
    gw_eval -- "accion = 1 (Aprobar Cotización)" --> gw_mo{"❓ ¿monto_mo > 0?"}
    
    gw_mo -- "No" --> end_mo_err["🔴 Exception: El monto de MO no puede Ser 0"]
    gw_mo -- "Sí" --> gw_opex{"❓ ¿flg_opex == 2 (Proyecto OPEX)?"}
    
    gw_opex -- "Sí (OPEX)" --> act_check_opex["Ejecutar countOpex() y getOpex()"]
    act_check_opex --> gw_saldo{"❓ ¿count(dataOpex) == 1?"}
    
    gw_saldo -- "No" --> end_saldo_err["🔴 Exception: Cuenta OPEX sin MONTO DISPONIBLE"]
    gw_saldo -- "Sí" --> act_app_opex["Ejecutar Registrar Aprobación de Cotización OPEX -> Actualizar estado=4 en cotizacion_analisis y costos en planobra"]
    act_app_opex --> act_log_opex["insertLog(Estado 8 - Aprobado)"]
    act_log_opex --> end_ok_opex["🔴 Cotización OPEX Aprobada"]
    
    gw_opex -- "No (CAPEX / Emergencia)" --> act_app_capex["Ejecutar Adjudicación Automática EECC -> Solicitar OC CAPEX"]
    act_app_capex --> end_ok_capex["🔴 Cotización CAPEX Aprobada y Solicitud OC Creada"]
    
    gw_eval -- "accion = 2 (Rechazar Cotización)" --> act_rech["Actualizar cotizacion_analisis estado=3 con motivo"]
    act_rech --> act_log_rech["insertLog(Estado Rechazado)"]
    act_log_rech --> end_rech_ok["🔴 Cotización Rechazada y Devuelta"]
```

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Mapeo de Métodos del Controlador (`C_validar_cotizacion.php`)
- `index()`: Valida sesión, recupera solicitudes pendientes con `Consultar Itemplan Pre-Registrado` y carga combos de Proyecto y EECC.
- `Registrar Validación de Cotización`: Procesa la validación técnico-económica (`accion = 1` para Aprobación OPEX/CAPEX / `accion = 2` para Rechazo con motivo).
- `makeHTMLTablaEvidencias()`: Genera la tabla modal `#data-table2` listando los archivos subidos en `uploads/evidencias/<itemplan>/`.
- `insertEvidenciaByItemplan()` / `zipTempFiles()`: Administra la subida y compresión ZIP de archivos de evidencia.

### 9.4.2 Permisos DB y Seguridad RBAC
- **ID Permiso Hijo:** `115` (`VALIDAR COTIZACION RED`).
- **ID Permiso Padre:** `224` (`ID_PERMISO_PADRE_NUEVO_MODELO_COTIZACION`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 224, 115, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `115`, Padre `224`).
- `RN-FIJ-001`: Invariante de Estados de Itemplan y Adjudicación de Contratista.
- `RN-FIJ-002`: Protocolo de Validación, Aprobación OPEX/CAPEX y Control de Fondos Presupuestales.