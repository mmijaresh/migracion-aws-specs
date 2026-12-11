---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REVERSION_TRUNCO_EN_OBRA"
name: "Flujo Oficial de Reversión Trunco en Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "pqt_reversionTrunco"
  permission_db_id: 366
  controller: "cf_pqt_plan_obra/C_reversion_trunco_diseno_licencia.php"
  legacy_view: "vf_pqt_plan_obra/v_reversion_trunco_diseno_licencia.php"
  legacy_model: "mf_pqt_plan_obra/m_reversion_trunco.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_pqt_reversionTrunco.md"
  rag_collection: "code_docs_fija"
participants:
  - "TERRITORIO_INGENIERIA_GESTOR [ID: 145]"
  - "TERRITORIO_INGENIERIA_SOPORTE [ID: 126]"
  - "TERRITORIO_INGENIERIA_JEFE [ID: 132]"
  - "DESPLIEGUE_SOPORTE [ID: 106]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Reversión Trunco en Obra (`pqt_reversionTrunco`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REVERSION_TRUNCO_EN_OBRA`  
> **Flujo Orquestador Padre:** [`gestion_integral-reversion_licencia.md`](./gestion_integral-reversion_licencia.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_pqt_plan_obra/C_reversion_trunco_diseno_licencia.php`  
> **Vista de Interfaz:** `vf_pqt_plan_obra/v_reversion_trunco_diseno_licencia.php`  
> **Modelo Transaccional:** `mf_pqt_plan_obra/m_reversion_trunco.php`  
> **Permiso DB:** Permiso DB 366 (`Reversión Trunco En Obra`), Menú Padre: `237 - Gestión Integral`, Módulo: `2 - Red Fija`. Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR [ID: 145]`, `TERRITORIO_INGENIERIA_SOPORTE [ID: 126]`, `TERRITORIO_INGENIERIA_JEFE [ID: 132]`, `DESPLIEGUE_SOPORTE [ID: 106]`  
> **Ruta Endpoint:** `pqt_reversionTrunco`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** RN-GLO-001, RN-GLO-002, RN-FIJ-001  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, gobernar y auditar el procedimiento operacional de **Reversión de Obra Trunca en Fase Constructiva hacia Estado Diseño o Licencia** en el dominio de Red Fija, accesible a través de la ruta `pqt_reversionTrunco`. Esta consola permite a los supervisores de obra autorizados consultar Itemplans que se encuentran en condición trunca durante la etapa constructiva (`En Obra [3]`), validar exhaustivamente que la obra no mantenga órdenes de pedido de materiales activas (`has_po_mat_activa == 0`), verificar la existencia de licencias municipales registradas y ejecutar la reversión controlada de la situación trunca hacia los estados técnicos habilitados: **En Licencia** (`ID: 19`) si registra licencias en curso o **Diseño** (`ID: 2`) si no cuenta con licencias, disparando de manera atómica la evaluación del pase hacia certificación constructiva y preservando la trazabilidad inmutable de auditoría.

### 1.2 Matriz RACI de Responsabilidades
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Hito | TERRITORIO_INGENIERIA_GESTOR [ID: 145] | TERRITORIO_INGENIERIA_JEFE [ID: 132] | TERRITORIO_INGENIERIA_SOPORTE [ID: 126] | DESPLIEGUE_SOPORTE [ID: 106] | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Validación de Permiso** | **A / R** | C | C | I | **S** (Valida Permiso DB 366, Menú Padre 237, Módulo 2) |
| **2. Búsqueda y Filtrado de Obra Trunca por Itemplan** | **A / R** | C | C | I | **S** (Consulta registros en planobra y pre_diseno) |
| **3. Validación de Situación Trunca y PO Material** | **A / R** | C | I | I | **S** (Evalúa trunco_situacion == 3 y bloquea si has_po_mat_activa > 0) |
| **4. Ejecución Transaccional de Reversión** | **R** | **A** | C | I | **S** (Actualiza situación trunca, registra log y evalúa certificación) |
| **5. Consulta de Historial y Log de Auditoría** | **A / R** | C | C | I | **S** (Renderiza trazabilidad histórica en modalLog) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Reglas Bloqueantes
1. **Autenticación y Perfil Activo:** El operador debe contar con una sesión activa y un perfil habilitado con **Permiso DB ID: 366** (`Reversión Trunco En Obra`), asignado al menú padre `237` (`Gestión Integral`) en el módulo de Red Fija (`2`). Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR [ID: 145]`, `TERRITORIO_INGENIERIA_SOPORTE [ID: 126]`, `TERRITORIO_INGENIERIA_JEFE [ID: 132]`, `DESPLIEGUE_SOPORTE [ID: 106]`.
2. **Itemplan Válido Registrado:** El código de obra ingresado debe corresponder a un Itemplan formalmente existente en `planobra`.
3. **Estado de Obra Trunco Elegible:** La obra debe encontrarse en estado principal de ejecución (`En Obra [3]`) y registrar la sub-situación trunca validada (`trunco_situacion == 3`). Si la obra no registra esta condición, el sistema cancela la operación informando que el Itemplan no se encuentra en situación trunca válida.
4. **Candado de Órdenes de Pedido de Materiales Activas:** El Itemplan no debe presentar órdenes de pedido (PO) de materiales activas (`has_po_mat_activa == 0`). Si registra compromisos de materiales pendientes o vigentes, el botón de reversión se bloquea automáticamente y el sistema expone la alerta de negocio literal: `"TIENE PO DE MATERIAL ACTIVA."`.
5. **Determinación Automática de Destino:**
   - Si la obra cuenta con licencias registradas (`total_licencias > 0`), el sub-estado destino se fija en **En Licencia** (`ID: 19`).
   - Si la obra no registra licencias (`total_licencias == 0`), el sub-estado destino se fija en **Diseño** (`ID: 2`).

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas de Red Fija
A continuación se tabula el Catálogo Maestro de 28 Estaciones de Red Fija conforme al estándar SSOT del sistema, gobernado en este flujo por las estaciones vinculadas a diseño (`ID: 1`), licencias (`ID: 20`) y ejecución constructiva de infraestructura:

| ID Estación | Descripción Estación | Rol y Alcance Operativo en Red Fija |
|:---:|---|---|
| `1` | DISEÑO | Levantamiento técnico inicial, ingeniería básica y planos constructivos de red. |
| `2` | COAXIAL | Infraestructura física y tendido de cable coaxial en planta externa. |
| `3` | OC COAXIAL | Obras civiles asociadas a canalización y postería para red coaxial. |
| `4` | FUENTE | Instalación y balanceo de fuentes de poder y respaldo de energía. |
| `5` | FO | Despliegue de cable de fibra óptica para distribución y alimentación. |
| `6` | OC FO | Canalizaciones subterráneas, zanjado y cámaras para tendido de fibra óptica. |
| `7` | ENERGIA | Acometidas eléctricas, tableros de protección y sistemas de energía de red. |
| `8` | MULTIPAR | Red de telefonía convencional basada en cables de pares de cobre. |
| `9` | INST. TROBA | Montaje electromecánico de nodos ópticos y trobas en campo. |
| `10` | INTEGRACION TROBA | Pruebas de encendido, calibración de señal e integración de troba a la red. |
| `11` | PIN | Despliegue técnico y equipamiento en Planta Interna / Centrales telefónicas. |
| `12` | PART. OPTICA | Instalación de divisores ópticos pasivos (splitters) y derivadores de señal. |
| `13` | UM | Construcción de última milla y conexiones de enlace directo a clientes. |
| `14` | AT. CLIENTE | Habilitación de infraestructura para entrega final y soporte a usuarios. |
| `15` | FO_ALIM | Red troncal de alimentación primaria de fibra óptica desde la central. |
| `16` | FO_DIST | Red secundaria de dispersión y distribución capilar de fibra óptica. |
| `17` | ODF | Bastidores y distribuidores generales de fibra óptica en estaciones cabecera. |
| `18` | RETIRO_CABLE | Desmantelamiento y desmontaje de cables en desuso o reordenamiento aéreo. |
| `19` | RUTA FO | Fiscalización y trazado de ruta de tendido de fibra en vía pública. |
| `20` | LICENCIA | Gestión de permisos municipales, pago de aranceles, fiscalización de licencias y evaluación de reversión administrativa. |
| `21` | ADICIONALES_EXTRA | Trabajos técnicos no tipificados ejecutados bajo requerimiento justificado. |
| `22` | MANTENIMIENTO | Acciones correctivas y preventivas sobre infraestructura ya operativa. |
| `23` | RUTA COAX | Verificación de trayectoria y postación para cableado coaxial. |
| `24` | TRANSPORTE | Enlaces troncales de transporte y transmisión de alta capacidad. |
| `25` | POSTE | Habilitación, plantado y reforzamiento de postes de soporte aéreo. |
| `26` | INFRAESTRUCTURA | Cámaras subterráneas, ductos maestros y canalizaciones compartidas. |
| `27` | SIN TAPA | Mantenimiento preventivo por sustitución de tapas en cámaras de registro. |
| `28` | TAPA DAÑADA | Reparación urgente de cámaras públicas por rotura o deterioro de tapas. |

### 2.3 Catálogo de Estados y Sub-Estados de Obra Relacionados
* **Diseño [ID: 2]:** Fase técnica de elaboración, cálculo y validación de ingeniería de red.
* **En Obra [ID: 3]:** Fase física constructiva y tendido operativo de infraestructura.
* **Pre Liquidado [ID: 9]:** Obra con trabajos terminados en campo pendiente de liquidación formal.
* **En Licencia [ID: 19]:** Estado técnico condicionado a la obtención y gestión de licencias municipales.
* **En Aprobación [ID: 20]:** Expediente de obra en proceso de auditoría y aprobación por supervisión técnica.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Búsqueda y Reversión Trunco en Obra
La interfaz opera bajo una modalidad única de consulta tabular, validación de candados de material y ejecución transaccional de reversión estructurada en las siguientes etapas operativas:

1. **Paso 1 (Ingreso a Consola y Búsqueda Operativa de Obra):**  
   El operador accede a la consola mediante la ruta `pqt_reversionTrunco`. Ingresa el código unívoco de obra en `#txtItemplan`. Al presionar el botón de búsqueda `#btnBuscar`, el sistema ejecuta la consulta de la obra y evalúa la presencia de situaciones truncas registradas.
2. **Paso 2 (Evaluación de Situación Trunca y Candado de Material):**  
   El sistema verifica que la obra pertenezca a la condición trunca validada (`trunco_situacion == 3`). A continuación evalúa la presencia de órdenes de pedido de materiales activas (`has_po_mat_activa`):
   - Si la obra registra PO de material activa (`has_po_mat_activa > 0`), el sistema bloquea la acción de reversión y despliega el mensaje de advertencia rojo: `"TIENE PO DE MATERIAL ACTIVA."`.
   - Si la obra no registra PO de material activa (`has_po_mat_activa == 0`), el sistema evalúa el conteo de licencias registradas: si `total_licencias > 0`, fija el destino en **En Licencia** (`ID: 19`); si `total_licencias == 0`, fija el destino en **Diseño** (`ID: 2`). Se habilita el botón de acción **Revertir** con icono azul (`zmdi-replay`).
3. **Paso 3 (Confirmación de Operación y Diálogo SweetAlert):**  
   Al presionar el botón Revertir, el sistema presenta un diálogo modal de confirmación solicitando la validación explícita del operador: `"Está seguro de revetir la obra a [Situación Destino]!! Asegurese de validar la información"`.
4. **Paso 4 (Procesamiento Transaccional y Auditoría Atómica):**  
   Al confirmar la operación, el sistema ejecuta la transacción atómica:
   - Valida la sesión activa del usuario y los parámetros remitidos.
   - Actualiza el campo de situación trunca en la tabla principal de obras (`planobra.trunco_situacion = idTruncoSituacion`).
   - Inserta la traza inmutable en la bitácora de reversión `log_reversion_trunco_situacion` registrando el Itemplan, usuario auditor, fecha cronológica y nueva situación.
   - Ejecuta la evaluación automática de pase a certificación constructiva para validar si la obra cumple con las condiciones técnicas para avanzar al circuito certificador.
   - Confirma la persistencia de la transacción, notifica al operador el mensaje exitoso `"Se revirtió correctamente el itemplan!!"` y refresca la grilla de resultados.
5. **Paso 5 (Auditoría y Consulta de Historial en Modal):**  
   La consola provee el contenedor de auditoría `#modalLog` para visualizar el histórico de cambios en `#table_log` detallando estación técnica, usuario responsable y estampa cronológica.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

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
        node_save --> node_pase_certificacion["Evaluar Pase en Certificación y Confirmar Transacción"]
        node_pase_certificacion --> node_end["🔴 Fin: Itemplan Revertido Exitosamente"]
        node_block_po --> node_end
        node_err_trunco --> node_end
        node_login --> node_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Territorio Ingeniería Gestor [ID: 145]
    participant FE as Consola Frontend (v_reversion_trunco_diseno_licencia.php)
    participant BE as Controlador Orquestador (C_reversion_trunco_diseno_licencia.php)
    participant DB as Repositorio Base de Datos PlanObra

    U->>FE: 1. Ingresa a consola pqt_reversionTrunco e ingresa código Itemplan
    FE->>BE: 2. Solicita consulta de obra trunca por código Itemplan (filtrarTabla)
    BE->>DB: 3. Consulta datos de la obra trunca en planobra y pre_diseno
    DB-->>BE: 4. Retorna obra con indicadores de PO de material y licencias
    BE-->>FE: 5. Renderiza grilla con botón Revertir o alerta de PO de material activa
    U->>FE: 6. Acciona botón Revertir hacia nueva situación trunca
    FE->>BE: 7. Solicita transacción de reversión con Itemplan y nueva situación (revetirTruncoObra)
    BE->>DB: 8. Actualiza situación trunca en planobra e inserta log de auditoría
    BE->>DB: 9. Invoca evaluación de pase a certificación sp_pasarIpTruncoDisenoLicEnCertiByIP
    DB-->>BE: 10. Confirma ejecución exitosa de procedimiento
    BE-->>FE: 11. Notifica reversión exitosa y refresca grilla de resultados
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#txtItemplan` | Input Alfanumérico | Código unívoco del plan de obra (13 caracteres) | Campo obligatorio para la búsqueda puntual de la obra trunca a revertir. Restringido por máscara numérica. |
| `#btnBuscar` | Botón de Acción | Disparador de consulta tabular (`filtrarTabla`) | Valida el ingreso de código de obra y renderiza los resultados en la grilla principal. |
| `#contTabla` | Contenedor Dinámico | Registros de obras encontradas (`#data-table`) | Grilla principal con 9 columnas informativas: ACCIÓN, ITEMPLAN, ESTADO IP, TRUNCO SITUACIÓN ACTUAL, TRUNCO SITUACIÓN NUEVO, NOMBRE, PROYECTO, SUBPROYECTO, EECC. |
| `revetirTrunco` | Botón de Acción en Grilla | Disparador transaccional con icono azul `zmdi-replay` | Despliega diálogo de confirmación y procesa la reversión hacia Diseño o En Licencia. |
| `#modalRevertLic` | Ventana Modal | Formulario de control de reversión | Diálogo modal auxiliar para parametrización operativa de reversión. |
| `#modalLog` | Ventana Modal | Diálogo de trazabilidad y auditoría | Muestra el histórico cronológico de reversiones registradas para el Itemplan. |
| `#contTablaLog` | Contenedor Dinámico | Registros históricos de reversión (`#table_log`) | Grilla con columnas: ESTACIÓN, USUARIO REGISTRO, FECHA REGISTRO. |

- **Selectores de Formulario y Grillas:** `#txtItemplan, #btnBuscar, #contTabla, #data-table, #table_log`.
- **Componentes de Vista / Scripts:** Archivos frontend `public/jquery.numeric/jquery.numeric-min.js` | Endpoints asociados: `/pqt_reversionTrunco -> index()`, `/getIPForReverTruncoByFiltros -> filtrarTabla()`, `/revertirTruncoObraByIP -> revetirTruncoObra()`.
- **Diálogos y Alertas:** Alertas SweetAlert de confirmación, notificación PNotify y diálogo modal `#modalLog`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Consulta sin ingresar código de Itemplan | `MSG-FIJ-001` | `Debe ingresar el itemplan para filtrar!!` | Validación de Formulario | Cancelación de búsqueda | Debe ingresar el itemplan para filtrar!! |
| Obra no cumple condición de situación trunca | `MSG-FIJ-002` | `El itemplan se encuentra trunco [descripción]` | Integridad de Datos | Cancelación de operación | El itemplan se encuentra trunco [descripción] |
| Reversión sin remitir código de Itemplan | `MSG-FIJ-003` | `Hubo un error al recibir el itemplan!!` | Validación de Formulario | Cancelación de reversión | Hubo un error al recibir el itemplan!! |
| Reversión sin remitir la nueva situación trunca | `MSG-FIJ-004` | `Hubo un error al recibir la nueva situación trunca!!` | Validación de Formulario | Cancelación de reversión | Hubo un error al recibir la nueva situación trunca!! |
| Sesión de usuario caducada en reversión | `MSG-GLO-002` | `Su sesión ha expirado, ingrese nuevamente!!` | Seguridad y Control de Acceso | Cancelación de operación | Su sesión ha expirado, ingrese nuevamente!! |
| Obra en situación no válida para evaluación técnica | `MSG-FIJ-005` | `El itemplan se encuentra en una situación no válido para evaluar!!` | Integridad de Datos | Interrupción de transacción | El itemplan se encuentra en una situación no válido para evaluar!! |
| Error al obtener información general de la obra | `MSG-FIJ-006` | `Hubo un error al traer la info del itemplan!!` | Integridad de Datos | Cancelación de operación | Hubo un error al traer la info del itemplan!! |
| Error al actualizar la tabla de obras | `MSG-FIJ-007` | `Hubo un error al actualizar la tabla planobra!!` | Integridad de Persistencia | Reversión de transacción (Rollback) | Hubo un error al actualizar la tabla planobra!! |
| Error al insertar registro en bitácora de reversión | `MSG-FIJ-008` | `Hubo un error al insertar en la tabla log_reversion_trunco_situacion!!` | Integridad de Persistencia | Reversión de transacción (Rollback) | Hubo un error al insertar en la tabla log_reversion_trunco_situacion!! |
| Error al ejecutar procedimiento de pase a certificación | `MSG-FIJ-009` | `Error al ejecutar el procedure : sp_pasarIpTruncoDisenoLicEnCertiByIP()` | Integridad de Persistencia | Reversión de transacción (Rollback) | Error al ejecutar el procedure : sp_pasarIpTruncoDisenoLicEnCertiByIP() |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** La reversión de una obra trunca en fase constructiva exige que el Itemplan se encuentre en estado de ejecución técnica (`En Obra [3]`) y con la condición trunca homologada en el catálogo central de estados.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso a la consola y la confirmación de la reversión exige sesión autenticada y Permiso DB `366` (`Reversión Trunco En Obra`) bajo el menú `237` en el módulo de Red Fija (`2`).
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda operación de reversión de trunco se realiza sobre un Itemplan preexistente, activo y verificado en los inventarios centrales de Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Reversión de Obra Trunca en Ejecución Constructiva (`HU-FIJ-001`)
* **Propósito Operativo:** Proveer una consola centralizada para la búsqueda de planes de obra truncos en fase constructiva, evaluar el candado de órdenes de pedido de materiales activas, determinar de manera automática el sub-estado destino (En Licencia o Diseño) y procesar la reversión atómica evaluando el pase a certificación e insertando la auditoría inmutable.
* **Criterios de Entrada:**
  - Usuario autenticado con sesión válida y Permiso DB `366` (`Reversión Trunco En Obra`).
  - Código de Itemplan ingresado en `#txtItemplan` correspondiente a una obra en ejecución física (`En Obra [3]`) con situación trunca validada (`trunco_situacion == 3`).
  - Ausencia de órdenes de pedido de materiales activas (`has_po_mat_activa == 0`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado y Validación de Elegibilidad Trunca:** Valida el ingreso obligatorio del código de obra y consulta los atributos del Itemplan. Si la obra no registra la situación trunca de origen, cancela la consulta.
  - **Eje 2: Verificación de Candado de Órdenes de Pedido de Materiales:** Evalúa si la obra presenta órdenes de pedido de materiales activas. Si registra órdenes activas, inhabilita la reversión y expone la alerta roja `"TIENE PO DE MATERIAL ACTIVA."`.
  - **Eje 3: Determinación Automática del Sub-Estado Destino:** Si no registra materiales activos, verifica el conteo de licencias registradas: si `total_licencias > 0`, fija el destino en **En Licencia** (`ID: 19`); si `total_licencias == 0`, fija el destino en **Diseño** (`ID: 2`). Renderiza el botón de reversión en la columna de acción.
  - **Eje 4: Confirmación y Transaccionalidad Atómica:** Al accionar el botón de reversión y confirmar en el diálogo interactivo, inicia la transacción en el repositorio, actualiza la situación trunca en `planobra`, inserta el registro inmutable en `log_reversion_trunco_situacion`, ejecuta el procedimiento `sp_pasarIpTruncoDisenoLicEnCertiByIP` para evaluar el pase a certificación constructiva y confirma la persistencia de los cambios.
* **Resultado y Efecto de Negocio:** Reactivación formal de la obra trunca hacia su fase técnica correspondiente (Diseño o Licencia), liberando el bloqueo constructivo, habilitando el avance hacia certificación y resguardando la trazabilidad de auditoría.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `filtrarTabla()`, `revetirTruncoObra()`, `getLogRevertLicByIP()`, `makeHTMLTablaConsulta()` y `makeHTMLTBLOG()` en `cf_pqt_plan_obra/C_reversion_trunco_diseno_licencia.php`, modelo `mf_pqt_plan_obra/m_reversion_trunco.php` y vista `vf_pqt_plan_obra/v_reversion_trunco_diseno_licencia.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Licencias y Expedientes Constructivos:** Al revertirse la obra hacia En Licencia (`ID: 19`), se reactiva la fiscalización y validación de expedientes de licencias en las estaciones técnicas correspondientes.
2. **Circuito de Certificación y Liquidación:** La ejecución del procedimiento de evaluación de certificación permite que las obras que cumplan con la totalidad de licencias validadas o diseños ejecutados avancen directamente al flujo de certificación de obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario Exitoso (Happy Path) - Reversión Conforme de Obra Trunca sin PO Material Activa
* **Dado que** el Territorio Ingeniería Gestor [ID: 145] ha consultado un Itemplan en situación trunca validada (`trunco_situacion == 3`),
* **Cuando** el sistema constata que no registra órdenes de pedido de materiales activas (`has_po_mat_activa == 0`) y el operador confirma la reversión en el diálogo interactivo,
* **Entonces** el sistema actualiza la situación trunca del Itemplan hacia En Licencia (si registra licencias) o Diseño (si no registra licencias), registra la traza inmutable en la bitácora de auditoría, ejecuta la evaluación de certificación constructiva, confirma la transacción y despliega el mensaje `"Se revirtió correctamente el itemplan!!"`.

#### Escenario de Excepción - Bloqueo de Reversión por Orden de Pedido de Material Activa
* **Dado que** el operador consulta un Itemplan en situación trunca mediante `#txtItemplan`,
* **Cuando** el sistema detecta que la obra registra una o más órdenes de pedido de materiales activas (`has_po_mat_activa > 0`),
* **Entonces** el sistema bloquea la acción de reversión, no renderiza el botón de acción y expone la alerta de negocio `"TIENE PO DE MATERIAL ACTIVA."`.
