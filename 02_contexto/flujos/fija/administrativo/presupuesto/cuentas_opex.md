---
flow_id: FL-FIJ-RT-MCONFIGOPEXITEM
parent_flow: FL-FIJ-PADRE-238
name: "Flujo Atómico - Configuración de Cuentas OPEX"
domain: fija
application: HubLean
version: 1.0.0
status: IN_REVIEW
participants:
  - sub_gestor
  - sub_eecc
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
---

# Flujo Oficial de Cuentas OPEX (`mConfigOpexItem`)

> **Identificador del Flujo:** `FL-FIJ-RT-MCONFIGOPEXITEM`  
> **Flujo Padre:** `FL-FIJ-PADRE-238` (`Presupuesto`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija / Administrativo)  
> **Cobertura de Rutas:** `mConfigOpexItem` (`cf_itemplan/C_configOpex`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-015`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, presupuestación, reservación y control financiero de la capacidad de negocio **Cuentas OPEX** (`mConfigOpexItem`) en la plataforma HubLean. Permite la administración individual y masiva (vía plantillas Excel) de bolsas presupuestales de gasto operativo (OPEX) vinculadas a subproyectos, asignación de CECO (Centro de Costo), Cuenta Contable, Área Funcional y Línea OPEX, así como la supervisión en tiempo real del saldo inicial presupuestado, proyectado, reservado, consumido y disponible utilizable en obras.

### 1.2 Alcance
Cobertura integral de la interfaz de consola `mConfigOpexItem` invocada desde la ruta backend `cf_itemplan/C_configOpex.php`. Incluye:
- Filtrado por Subproyecto/Evento y Año/Fase.
- Creación de nuevas bolsas presupuestales OPEX.
- Modificación incremental de techos financieros.
- Desactivación de cuentas OPEX inactivas.
- Consulta de trazabilidad histórica de transacciones (POs y Órdenes de Compra SAP).
- Auditoría de modificaciones de usuario (Log de Cambios).
- Importación y validación masiva de datos mediante archivos Excel (`.xlsx`).

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad Operativa | Gestor Presupuestal (ID 92) | Administrador OPEX (ID 92) | EECC / Proveedor (ID 91) | Orquestador Backend |
| :--- | :---: | :---: | :---: | :---: |
| Consultar y Filtrar Cuentas OPEX | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **I** (Informed) |
| Registrar / Editar Bolsa OPEX | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |
| Carga Masiva desde Excel | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |
| Desactivar Bolsa OPEX | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **I** (Informed) |
| Auditar Historial de Transacciones PO/OC | **I** (Informed) | **A** (Accountable) | **I** (Informed) | **R** (Responsible) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Permisos RBAC (`C_configOpex.php`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :---: | :--- | :--- |
| **Gestor de Presupuesto** | `ID: 92 - GESTOR DE PRESUPUESTO` | Padre: `238`, Hijo: `282`, Módulo: `4` | `fija:presupuesto:opex:manage` | Administrar, crear, editar y cargar masivamente cuentas OPEX |
| **Administrador OPEX** | `ID: 92 - ADMIN FINANCIERO` | Padre: `238`, Hijo: `282`, Módulo: `4` | `fija:presupuesto:opex:admin` | Aprobación de techos financieros y desactivación de cuentas |
| **Empresa Colaboradora (EECC)** | `ID: 91 - JEFE DE OBRA EECC` | Padre: `238`, Hijo: `282`, Módulo: `4` | `fija:presupuesto:opex:view` | Consulta de saldo disponible para ejecución de obras |
| **Sistema Orquestador** | `SYSTEM_ORCHESTRATOR` | Interno | `fija:presupuesto:opex:orchestrate` | Sincronización asíncrona de consumos SAP/BSS |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_filter ["1. Filtrado y Consola de Cuentas OPEX"]
        st_start(["🟢 Inicio: Acceso a Consola Cuentas OPEX"]) --> act_init["📋 Cargar Consola de Control Presupuestal por Subproyecto y Año"]
        act_init --> act_query["🖱️ Accionar Botón CONSULTAR (#selectEvento / #selectAno)"]
        act_query --> act_fetch["⚡ Presentar Resumen Valorizado en Pantalla (#tbOpexDatos / #contTabla)"]
    end

    subgraph sub_actions ["2. Operaciones y Gestión Presupuestal"]
        act_fetch --> gw_action{"❓ ¿Selección de Operación de Negocio?"}
        
        gw_action -->|Nueva Configuración| act_modal_add["➕ Desplegar Pantalla Registro de Cuenta (#modalAddOpex)"]
        gw_action -->|Modificar Techo| act_modal_edit["✏️ Desplegar Pantalla Modificación de Techo (#modalAddOpex)"]
        gw_action -->|Carga Masiva Excel| act_modal_import["📥 Desplegar Ventana Carga Masiva (#modal-import)"]
        gw_action -->|Desactivar Cuenta| act_confirm_del["❌ Confirmar Inactivación de Cuenta OPEX (#idOpex)"]
        gw_action -->|Historial Transacciones| act_modal_hist["🔍 Desplegar Historial de OTs y POs (#modal_form_usuario)"]
        gw_action -->|Log de Cambios| act_modal_log["⌛ Desplegar Bitácora de Auditoría (#modal_form_log)"]
    end

    subgraph sub_backend ["3. Validaciones y Persistencia de Negocio"]
        act_modal_add --> act_val_add["⚡ Validar Formato de Código CECO, Cuenta Contable y Área Funcional"]
        act_modal_edit --> act_val_edit["⚡ Validar Incremento de Techo Financiero"]
        act_modal_import --> act_val_import["⚡ Validar Estructura y Catálogos en Matriz Excel"]
        
        act_val_add --> gw_check_add{"❓ ¿Datos Conformes?"}
        gw_check_add -->|Sí| act_save_add["💾 Consolidar Registro de Bolsa OPEX y Subproyectos"]
        gw_check_add -->|No| act_err_add["🔴 Notificar Alerta de Campo Inválido (MSG-OPX-001)"]

        act_val_edit --> gw_check_edit{"❓ ¿Monto Mayor o Igual al Actual?"}
        gw_check_edit -->|Sí| act_save_edit["💾 Actualizar Techo Financiero y Log Auditoría"]
        gw_check_edit -->|No| act_err_edit["🔴 Notificar Alerta: Monto Inválido (MSG-OPX-004)"]

        act_confirm_del --> act_save_del["💾 Marcar Estado Inactivo de Cuenta OPEX"]
    end

    subgraph sub_finish ["4. Notificación y Presentación Final"]
        act_save_add --> act_refresh["📊 Presentar Resumen Valorizado Actualizado (#contTabla)"]
        act_save_edit --> act_refresh
        act_save_del --> act_refresh
        act_val_import --> act_refresh
        
        act_refresh --> st_end(["🔴 Fin: Gestión Presupuestal OPEX Finalizada"])
        act_err_add --> st_end
        act_err_edit --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Gestor Presupuestal
    participant UI as Consola de Control OPEX
    participant JS as Script de Eventos UI
    participant Backend as Servicios Backend Orquestador
    participant Svc as Servicio Validador Cuenta OPEX
    participant Modelo as Modelo Transaccional BD
    participant DB as Almacenamiento MySQL

    Usuario->>UI: 1. Accede al Módulo Cuentas OPEX (/mConfigOpexItem)
    UI->>Backend: 2. Solicitar carga inicial de consola
    Backend->>Modelo: 3. Consultar subproyectos, fases y saldos de cuentas OPEX
    Modelo->>DB: 4. Consultar bolsas presupuestales y líneas OPEX activas
    DB-->>Modelo: 5. Retorna bolsas presupuestales y consumos
    Modelo-->>Backend: 6. Retorna dataset de registros
    Backend-->>UI: 7. Cargar Consola de Control Presupuestal con saldos
    UI-->>Usuario: 8. Presenta consola con 15 columnas y botones de acción

    alt Filtrar Registros por Subproyecto / Año
        Usuario->>UI: 9a. Selecciona Subproyecto / Año y acciona "CONSULTAR" (#selectEvento / #selectAno)
        UI->>JS: 10a. Solicitar consulta filtrada
        JS->>Backend: 11a. Enviar parámetros de filtrado
        Backend->>Modelo: 12a. Consultar bolsas OPEX por subproyecto y año
        Modelo-->>Backend: 13a. Retorna filas filtradas
        Backend-->>JS: 14a. Retorna resumen de registros
        JS-->>UI: 15a. Presentar Resumen Valorizado en Pantalla (#contTabla)
    else Registrar Nueva Cuenta OPEX
        Usuario->>UI: 9b. Acciona "NUEVA CONFIGURACIÓN" y completa datos en pantalla (#modalAddOpex)
        UI->>JS: 10b. Acciona "CONFIRMAR" (#inputCecoAdd / #inputCuentaAdd)
        JS->>Backend: 11b. Transmitir registro de nueva cuenta OPEX
        Backend->>Svc: 12b. Validar formato de CECO, Cuenta y Área Funcional
        Svc->>Modelo: 13b. Consolidar Registro de Bolsa OPEX y Subproyectos
        Modelo->>DB: 14b. Registrar nueva cuenta OPEX y log auditoría
        DB-->>Modelo: 15b. Confirmación exitosa de registro
        Modelo-->>Svc: 16b. Retorna estado conforme
        Svc-->>Backend: 17b. Retorna resultado de validación
        Backend-->>JS: 18b. Notificar confirmación exitosa
        JS-->>UI: 19b. Presentar Resumen Valorizado Actualizado (#contTabla)
    end
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectEvento` | Desplegable Select2 | `SUBPROYECTO` | Filtra las cuentas OPEX asociadas a un subproyecto específico o todos. |
| `#selectAno` | Desplegable Select2 | `AÑO` | Filtra las cuentas OPEX por fase / año presupuestal. |
| `button:contains('CONSULTAR')` | Botón Primario (`btn-success`) | `CONSULTAR` | Desencadena la búsqueda de cuentas OPEX con los filtros seleccionados. |
| `button:contains('NUEVA CONFIGURACIÓN')` | Botón Acción (`btn-success`) | `NUEVA CONFIGURACIÓN` | Desplegar Pantalla Registro de Cuenta (`#modalAddOpex`). |
| `button:contains('MASIVO CONFIGURACION')` | Botón Acción (`btn-success`) | `MASIVO CONFIGURACION` | Desplegar Ventana Carga Masiva (`#modal-import`) para importación Excel. |
| Icono Lápiz (`.zmdi-edit`) | Enlace de Grilla (`editar_opex`) | `Acción Editar` | Carga los datos de la cuenta en `#modalAddOpex` para modificación de techos. |
| Icono Cruz (`.zmdi-close-circle`) | Enlace de Grilla (`eliminar_opex`) | `Acción Desactivar` | Confirma la inactividad de la cuenta OPEX (`idEstadoOpex = 3`). |
| Icono Lupa (`.zmdi-search`) | Enlace de Grilla (`historialOpex`) | `Acción Historial PO/OC` | Desplegar Historial de OTs y POs (`#modal_form_usuario`). |
| Icono Reloj (`.zmdi-hourglass-alt`) | Enlace de Grilla (`historialLogOpex`) | `Acción Log Auditoría` | Desplegar Bitácora de Auditoría (`#modal_form_log`). |

### 3.2 Campos y Datos de Negocio (Grilla de 15 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | `ACCION` | Componente UI | Enlaces interactivos para Editar, Desactivar, Ver Historial PO/OC y Ver Log Auditoría. |
| 2 | `SUBPROYECTO` | Etiqueta Badge | Nombre del Subproyecto asignado a la bolsa OPEX (ej. `DESOCUPACION DE LOCALES MORRO SOLAR`). |
| 3 | `PROMOTOR` | Texto | Nombre de la gerencia/dirección promotora (ej. `TECNOLOGÍA`). |
| 4 | `CECO` | Alfanumérico (8) | Código de Centro de Costo asignado en el ERP (ej. `55005115`). |
| 5 | `CUENTA` | Alfanumérico (10) | Número de Cuenta Contable de gasto OPEX (ej. `6220499020`). |
| 6 | `AREA FUNCIONAL` | Alfanumérico (8) | Código de Área Funcional asignado en estructura de costos (ej. `90030030`). |
| 7 | `DESCRIPCION` | Texto (50) | Nombre o descripción corta de la bolsa de presupuesto OPEX. |
| 8 | `MONTO PRESUPUESTADO` | Moneda (S/) | Monto inicial autorizado para la bolsa presupuestal. |
| 9 | `MONTO PROYECTADO` | Moneda (S/) | Monto comprometido temporalmente en proyectos en trámite. |
| 10 | `MONTO RESERVADO` | Moneda (S/) | Monto reservado en Solicitudes de Orden de Compra (OC). |
| 11 | `MONTO CONSUMIDO` | Moneda (S/) | Monto efectivamente liquidado y contabilizado en POs/OCs SAP. |
| 12 | `MONTO DISPONIBLE` | Moneda (S/) | Saldo remanente real utilizable (`Monto Presupuestado - Consumido/Reservado`). |
| 13 | `AÑO` | Texto (4) | Fase / Año presupuestal correspondiente (ej. `2024`). |
| 14 | `ESTADO` | Texto | Estado de la bolsa OPEX (`ACTIVO` / `INACTIVO`). |
| 15 | `LINEA OPEX` | Texto | Código de clasificación de Línea OPEX vinculada. |

### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Modal `#modalAddOpex` | Ventana Modal de Formulario | `NUEVA CONFIGURACIÓN DE CUENTA OPEX` | Permite capturar CECO, Cuenta, Área Funcional, Monto, Subproyectos, Fase y Línea OPEX. |
| Modal `#modal_form_usuario` | Ventana Modal de Tabla | `HISTORIAL TRANSACCIONES` | Despliega grilla `#tbOpexDetalle` con las POs y OCs que consumen saldo de la cuenta. |
| Modal `#modal_form_log` | Ventana Modal de Tabla | `LOG` | Despliega grilla `#tbOpexDetalleLog` con el registro histórico de modificaciones de montos. |
| Modal `#modal-import` | Ventana Modal Carga Masiva | `NUEVA CONFIGURACION DE CUENTA OPEX` | Componente reutilizable para carga masiva de Excel y descarga de plantilla/catálogos. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-OPX-001` | CECO no tiene exactamente 8 caracteres numéricos | Bloqueo de envío en cliente con borde rojo | `MSG-OPX-001: El CECO debe tener 8 dígitos` |
| `ESC-OPX-002` | Cuenta Contable no tiene 10 caracteres | Bloqueo de envío en cliente con borde rojo | `MSG-OPX-002: La Cuenta debe tener 10 dígitos` |
| `ESC-OPX-003` | Área Funcional no tiene 8 caracteres | Bloqueo de envío en cliente con borde rojo | `MSG-OPX-003: El Área Funcional debe tener 8 dígitos` |
| `ESC-OPX-004` | Intento de reducir monto configurado por debajo del monto actual | Rechazo de actualización en backend | `MSG-OPX-004: El monto configurado debe ser mayor al monto actual` |
| `ESC-OPX-005` | Inconsistencia en fila de archivo Excel cargado masivamente | Reporte de error especificando número de fila | `MSG-OPX-005: No existe el subproyecto X en el catálogo` |

---

## 4. Puntos de Integración Asíncrona y Servicios Backend

- **Servicios de Capa de Negocio (`application/services/cuentaopex/`):**
  - `ConfigCuentaOpexService`: Encapsula la lógica de validación (`validate()`) y persistencia (`save()`) de bolsas OPEX.
  - `ExcelParserService`: Lectura y extracción tipada de celdas desde archivos `.xlsx`.
  - `TemplateImportService`: Generación dinámica en caliente de plantillas de carga masiva y catálogos Excel.
- **Integración con Módulo de Certificación u Orden de Compra:**
  - Las Solicitudes de Orden de Compra OPEX (`solicitud_orden_compra`) consumen de forma síncrona/asíncrona el saldo de la tabla `cuenta_opex` actualizando `monto_reservado` y `monto_real`.

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria del Permiso RBAC `282` y scope `fija:presupuesto:opex:manage` para acceso a la consola. |
| **`RN-GLO-002`** | Auditoría Inmutable Log Delta | Registro obligatorio en `log_cuenta_opex` de cada cambio de monto, especificando `usr`, `monto_actual`, `monto_update` y fecha. |
| **`RN-FIJ-001`** | Invariante Presupuestal Obra | Prohibición de generar OCs o POs OPEX si la bolsa asignada al subproyecto no cuenta con saldo disponible suficiente (`monto_real > 0`). |
| **`RN-FIJ-015`** | Integridad de Cuentas Contables | Restricción estructural de longitud de CECO (8 dígitos), Cuenta (10 dígitos) y Área Funcional (8 dígitos). |
