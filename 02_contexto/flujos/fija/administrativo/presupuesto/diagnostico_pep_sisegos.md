---
flow_id: FL-FIJ-RT-BANPEPSISE
parent_flow: FL-FIJ-PADRE-238
name: "Flujo Atómico - Diagnóstico PEP Sisegos"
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
  - RN-FIJ-016
---

# Flujo Oficial de Diagnóstico PEP Sisegos (`banPepSise`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANPEPSISE`  
> **Flujo Padre:** `FL-FIJ-PADRE-238` (`Presupuesto`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija / Administrativo)  
> **Cobertura de Rutas:** `banPepSise` (`cf_presupuesto/C_diagnostico_pep_sisego`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-016`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, diagnóstico presupuestal y conciliación financiera de Elementos PEP 1 / PEP 2 (`banPepSise`) en la plataforma HubLean. Permite evaluar la disponibilidad presupuestal de proyectos Sisego, calcular el monto proyectado disponible en tiempo real, verificar la asignación de grafos SAP, auditar solicitudes de Orden de Compra (OC), vales de reserva y supervisar el avance de diseño por cada Itemplan.

### 1.2 Alcance
Cobertura integral de la consola `banPepSise` invocada desde la ruta backend `cf_presupuesto/C_diagnostico_pep_sisego.php`. Incluye:
- Búsqueda y filtrado por código de PEP 1.
- Cálculo de saldo disponible proyectado (`MONTO PROYECTADO: S/.`).
- Despliegue de grilla de control operacional con 16 atributos de negocio.
- Consulta detallada de certificación de Hoja de Gestión (`#modalCertificarHG`).
- Registro y actualización de Cesta u Orden de Compra para proyectos en proceso (`#modalEnProceso`).

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad Operativa | Gestor Presupuestal (ID 92) | Administrador Financiero (ID 92) | EECC / Proveedor (ID 91) | Orquestador Backend |
| :--- | :---: | :---: | :---: | :---: |
| Consultar Diagnóstico PEP 1 | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **I** (Informed) |
| Evaluar Monto Proyectado | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |
| Registrar Cesta y Orden de Compra | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |
| Auditar Vales de Reserva y Grafos | **I** (Informed) | **A** (Accountable) | **I** (Informed) | **R** (Responsible) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Permisos RBAC (`C_diagnostico_pep_sisego.php`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :---: | :--- | :--- |
| **Gestor de Presupuesto** | `ID: 92 - GESTOR DE PRESUPUESTO` | Padre: `238`, Hijo: `258`, Módulo: `4` | `fija:presupuesto:pepsisego:manage` | Consultar bolsas PEP 1, evaluar saldos y registrar OCs |
| **Administrador Financiero** | `ID: 92 - ADMIN FINANCIERO` | Padre: `238`, Hijo: `258`, Módulo: `4` | `fija:presupuesto:pepsisego:admin` | Auditar disponibilidad presupuestal y aprobar Solicitudes OC |
| **Empresa Colaboradora (EECC)** | `ID: 91 - JEFE DE OBRA EECC` | Padre: `238`, Hijo: `258`, Módulo: `4` | `fija:presupuesto:pepsisego:view` | Visualizar estado de asignación PEP2 y vale de reserva |
| **Sistema Orquestador** | `SYSTEM_ORCHESTRATOR` | Interno | `fija:presupuesto:pepsisego:orchestrate` | Sincronización asíncrona de grafos y partidas SAP |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_search ["1. Búsqueda y Diagnóstico PEP 1"]
        st_start(["🟢 Inicio: Acceso a Diagnóstico PEP Sisego"]) --> act_init["📋 Cargar Consola de Diagnóstico PEP 1"]
        act_init --> act_input["✏️ Ingresar Código PEP 1 (#txtPep1)"]
        act_input --> act_query["🖱️ Accionar Botón CONSULTAR (#btnConsultar)"]
        act_query --> act_fetch["⚡ Cargar Resumen Valorizado y Saldo (#contTabla)"]
    end

    subgraph sub_detail ["2. Evaluación de Saldos y Detalle"]
        act_fetch --> act_calc["📊 Presentar Monto Proyectado Disponible (#montoDispoProy)"]
        act_calc --> gw_action{"❓ ¿Acción Operativa Seleccionada?"}
        
        gw_action -->|Ver Detalle Certificación| act_modal_cert["🔍 Desplegar Historial de Certificación (#modalCertificarHG)"]
        gw_action -->|Registrar Cesta / OC| act_modal_proc["📝 Desplegar Formulario Cesta y OC (#modalEnProceso)"]
    end

    subgraph sub_backend ["3. Validaciones y Registro de Cesta / OC"]
        act_modal_proc --> act_input_proc["✏️ Ingresar Código de Cesta y Orden de Compra (#txtCesta / #txtOC)"]
        act_input_proc --> act_val_proc["⚡ Validar Formato de Código de Cesta (16 d) y Orden de Compra (16 d)"]
        
        act_val_proc --> gw_check_proc{"❓ ¿Datos Conformes?"}
        gw_check_proc -->|Sí| act_save_proc["💾 Consolidar Asignación de Cesta y OC en Base de Datos"]
        gw_check_proc -->|No| act_err_proc["🔴 Notificar Alerta de Campo Inválido (MSG-PEP-003)"]
    end

    subgraph sub_finish ["4. Notificación y Presentación Final"]
        act_save_proc --> act_refresh["📊 Presentar Resumen Valorizado Actualizado (#contTabla)"]
        act_modal_cert --> st_end(["🔴 Fin: Diagnóstico PEP Sisego Finalizado"])
        act_refresh --> st_end
        act_err_proc --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Operador / Gestor Presupuestal
    participant UI as Consola Diagnóstico PEP Sisego
    participant JS as Script de Eventos UI
    participant Backend as Servicios Backend Orquestador
    participant Modelo as Modelo Transaccional BD
    participant DB as Almacenamiento MySQL

    Usuario->>UI: 1. Accede al Módulo Diagnóstico PEP Sisego (/banPepSise)
    UI->>Backend: 2. Solicitar carga inicial de consola
    Backend->>Modelo: 3. Consultar permisos RBAC y estructura inicial
    Backend-->>UI: 4. Cargar Consola de Diagnóstico PEP 1
    UI-->>Usuario: 5. Presenta interfaz con campo PEP 1 y botón CONSULTAR

    Usuario->>UI: 6. Ingresa código PEP 1 y acciona "CONSULTAR" (#txtPep1)
    UI->>JS: 7. Invocación de función de filtrado
    JS->>Backend: 8. Solicitar consulta de saldo proyectado y tabla de diagnóstico
    Backend->>Modelo: 9. Consultar bolsas presupuestales y saldo proyectado
    Modelo->>DB: 10. Consultar bolsas presupuestales y consumos Sisego
    DB-->>Modelo: 11. Retorna saldo proyectado y detalle de obras Sisego
    Modelo-->>Backend: 12. Retorna dataset de registros y monto proyectado
    Backend-->>JS: 13. Retorna resumen de registros y monto
    JS-->>UI: 14. Presentar Resumen Valorizado en Pantalla (#contTabla y #montoDispoProy)

    opt Registrar Cesta y Orden de Compra para Proyectos en Proceso
        Usuario->>UI: 15. Acciona opción "En Proceso" (#modalEnProceso)
        UI->>JS: 16. Desplegar Formulario Cesta y OC
        Usuario->>UI: 17. Ingresa Cesta (#txtCesta) y Orden de Compra (#txtOC) y acciona "Enviar"
        UI->>JS: 18. Validar formato de códigos
        JS->>Backend: 19. Transmitir actualización de Cesta y OC
        Backend->>Modelo: 20. Consolidar Asignación de Cesta y OC en BD
        Modelo->>DB: 21. Persistencia Operativa de Datos de Cesta y OC
        DB-->>Modelo: 22. Confirmación exitosa de actualización
        Modelo-->>Backend: 23. Retorna estado conforme
        Backend-->>JS: 24. Notificar confirmación exitosa
        JS-->>UI: 25. Presentar Resumen Valorizado Actualizado (#contTabla)
    end
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#txtPep1` | Campo de Texto Input | `PEP 1` | Permite ingresar el código identificador del elemento PEP 1 (max 20 char). |
| `button:contains('CONSULTAR')` | Botón Primario (`btn-success`) | `CONSULTAR` | Desencadena la búsqueda de presupuesto PEP 1 (`filtrarTablaHG()`) vía AJAX `filDPS`. |
| `#montoDispoProy` | Etiqueta Informativa Badge | `MONTO PROYECTADO: S/.` | Muestra el saldo proyectado disponible calculado dinámicamente para el PEP 1. |
| `#modalCertificarHG` | Ventana Modal de Tabla | `DETALLE CERTIFICACIÓN` | Despliega grilla `#contTablaSiom` con el desglose de certificación de Hoja de Gestión. |
| `#modalEnProceso` | Ventana Modal de Formulario | `EN PROCESO` | Permite capturar Cesta y Orden de Compra para proyectos Sisego en trámite. |
| `#txtCesta` | Campo de Texto Input | `CESTA` | Campo de entrada para código de Cesta asignado (max 16 char). |
| `#txtOC` | Campo de Texto Input | `ORDEN DE COMPRA` | Campo de entrada para código de Orden de Compra (max 16 char). |
| `#btnSendEnProceso` | Botón Primario (`btn-primary`) | `Enviar` | Envía los códigos de Cesta y OC para persistencia en base de datos. |

### 3.2 Campos y Datos de Negocio (Grilla de 16 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | `Subproyecto` | Texto | Nombre descriptivo del subproyecto (ej. `SISEGO FIJA`). |
| 2 | `Itemplan` | Alfanumérico (13) | Código identificador único de la obra o Itemplan. |
| 3 | `Sisego` | Alfanumérico | Código de indicador o código de solicitud Sisego. |
| 4 | `EECC` | Texto | Nombre de la Empresa Colaboradora asignada (ej. `CAM PERU S.A.`). |
| 5 | `Estado Plan` | Texto | Estado operativo de la obra (ej. `DISEÑO`, `EN OBRA`, `TERMINADO`). |
| 6 | `Fase` | Texto (4) | Año / Fase presupuestal correspondiente (ej. `2024`). |
| 7 | `Costo MAT` | Moneda (S/) | Costo valorizado de materiales asignados. |
| 8 | `Costo MO` | Moneda (S/) | Costo valorizado de mano de obra. |
| 9 | `Costo TOTAL` | Moneda (S/) | Sumatoria de Costo Materiales + Costo Mano de Obra. |
| 10 | `PEP 2` | Alfanumérico | Código del elemento PEP 2 asignado a la obra. |
| 11 | `Grafo` | Alfanumérico | Número de grafo SAP asociado a la obra. |
| 12 | `SOLICITUD OC` | Alfanumérico | Código de Solicitud de Orden de Compra emitida. |
| 13 | `SITUACION` | Texto | Situación o condición operativa de la solicitud. |
| 14 | `ORDEN COMPRA` | Alfanumérico | Número de Orden de Compra SAP confirmada (`con_oc`). |
| 15 | `VALE RESERVA` | Texto | Indicador de aprobación de Vale de Reserva (`has_vr_aprob`). |
| 16 | `EJEC. DISENO` | Texto | Estado de avance o ejecución de diseño técnico. |

### 3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Modal `#modalCertificarHG` | Ventana Modal de Tabla | `HISTORIAL DE CERTIFICACIÓN` | Muestra grilla `#contTablaSiom` con el detalle de Hoja de Gestión de la obra. |
| Modal `#modalEnProceso` | Ventana Modal de Formulario | `ASIGNAR CESTA Y ORDEN DE COMPRA` | Formularios `#sendEnProcesoForm` para asociar Cesta y OC a la obra Sisego. |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-PEP-001` | Campo PEP 1 vacío al hacer clic en CONSULTAR | Notificación de alerta requiriendo ingreso de PEP 1 | `MSG-PEP-001: Ingrese código PEP 1` |
| `ESC-PEP-002` | Código PEP 1 no encontrado o sin saldo disponible | Notificación de error y monto proyectado en cero | `MSG-PEP-002: No se encontraron datos para el PEP 1 ingresado` |
| `ESC-PEP-003` | Cesta u OC vacía al enviar formulario modal `#modalEnProceso` | Bloqueo de envío en cliente | `MSG-PEP-003: Ingrese código de Cesta y Orden de Compra` |

---

## 4. Puntos de Integración Asíncrona y Servicios Backend

- **Modelo Backend (`m_diagnostico_pep_sisego.php`):**
  - `getPepPresupuestoProy2($pep1)`: Calcula el monto proyectado disponible del PEP 1.
  - `getBandejaPepSisego($pep1)`: Consulta y construye la grilla de 16 columnas con datos de Sisego, Itemplan, PEP 2, Grafo, Solicitud OC y Vale de Reserva.
- **Sistemas Externos:**
  - Integración con SISEGO / SMART para validación de indicadores y trazabilidad de solicitudes de Orden de Compra.
  - Integración con SAP ERP para verificación de Grafos y Vales de Reserva aprobados.

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria del Permiso RBAC `258` y scope `fija:presupuesto:pepsisego:manage` para acceso a la consola. |
| **`RN-GLO-002`** | Auditoría Inmutable Log Delta | Registro inmutable de auditoría para la transacción y asignación de Cesta / OC. |
| **`RN-FIJ-001`** | Invariante Obra ≡ Itemplan | Clave única de obra para correlacionar la petición Sisego y el Elemento PEP 2. |
| **`RN-FIJ-016`** | Conciliación PEP 1 / PEP 2 Sisego | Restricción de disponibilidad presupuestal proyectada antes de emitir Solicitudes de Orden de Compra OPEX/CAPEX. |
