---
title: "Flujo Oficial de Mantenimiento de Kit de Materiales Planta Externa (`/getKitPlantaExterna`)"
domain: "fija"
subdomain: "mantenimiento/certificacion"
route: "getKitPlantaExterna"
controller: "controllers/cf_plan_obra/C_kit_planta_externa.php"
view: "views/vf_plan_obra/v_kit_planta_externa.php"
model: "models/mf_plan_obra/m_kit_planta_externa.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_KIT"
parent_flow: "02_contexto/flujos/fija/mantenimiento/certificacion.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 151
fg_modulo: 4
flow_id: "FL-FIJ-RT-GETKITPLANTAEXTERNA"
version: "1.0.0"
status: "IN_REVIEW"
---


# Flujo Oficial de Mantenimiento de Kit de Materiales Planta Externa (`/getKitPlantaExterna`)



> **Identificador del Flujo:** `FL-FIJ-RT-GETKITPLANTAEXTERNA`  

> **Dominio de Negocio:** `fija` (Red Fija)  

> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  

> **Controlador PHP Real:** `controllers/cf_plan_obra/C_kit_planta_externa.php`  

> **Vista PHP Real:** `views/vf_plan_obra/v_kit_planta_externa.php`  

> **Modelo SQL Real:** `models/mf_plan_obra/m_kit_planta_externa.php`  

> **Ruta HTTP Acceso:** `https://development.plandeobras.com/getKitPlantaExterna` (`/getKitPlantaExterna`)  

> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado empíricamente contra código fuente CodeIgniter y captura UI)*



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Establecer la especificación funcional estandarizada para la administración y configuración de los **Kits de Materiales de Planta Externa (PEX)**.



Este proceso administra la asociación normada de materiales, factores porcentuales de consumo y cantidades estandarizadas por pareja de **SubProyecto** y **Estación Técnica**. La plataforma permite dos modalidades operacionales:

1. **Modalidad Individual (Pestaña `Individual`):** Selección directa de SubProyecto (`#selectSubProy`) y Estación (`#selectEstacion`), consulta del catálogo de materiales disponibles (`#contTablaMaterial`), adición individual de componentes mediante la modal de valorización (`#modalCantValorPorcentual`) y eliminación/desvinculación de partidas (`#modalAlertaEliminar`).

2. **Modalidad Masiva (Pestaña `Masivo`):** Carga e ingesta batch mediante plantilla Excel estructurada (`ejemplo_masivo_kit.xlsx`), validando la consistencia de códigos de materiales y asociaciones de subproyecto/estación.



### 1.2 Alcance

Aplica a los **Analistas de Materiales y Logística**, **Gestores de Obra de Planta Externa** y **Supervisores de Contratas Integratel** autorizados en la plataforma HubLean.



### 1.3 Perfiles y Permisos (RBAC SSOT)



#### 1.3.1 Matriz RACI

| Actividad | Analista Materiales (ID 93) | Gestor Obra (ID 92) | Jefe EECC (ID 91) | Orquestador Target |

| :--- | :---: | :---: | :---: | :---: |

| Consulta y Filtro de Kits por Subproyecto / Estación | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

| Adición de Materiales al Kit (`insertMaterial`) | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |

| Carga Masiva de Kits mediante Excel (`insertTbkitMaterialMasivo`) | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |

| Desvinculación de Materiales (`eliminarMaterial`) | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |



#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |

| :--- | :---: | :--- | :--- |

| **Analista de Materiales** | `ID: 93 - ANALISTA MATERIALES` | `fija:kit:manage` | Configurar, agregar, modificar y cargar kits de materiales PEX |

| **Gestor de Obra** | `ID: 92 - GESTOR DE OBRA` | `fija:kit:view` | Consultar composición de kits por subproyecto y estación |

| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Persistencia transaccional batch y sincronización con presupuesto PO |



---



## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)



### 2.1 Diagrama de Flujo Operativo de Mantenimiento de Kits (Flowchart TD Mermaid)



```mermaid

flowchart TD

    subgraph sub_console ["1. Operación en Consola /getKitPlantaExterna"]

        st_start(["🟢 Inicio: Acceso a Consola Mantenimiento Kit"]) --> act_sel_subp["📋 Seleccionar SubProyecto en Desplegable (#selectSubProy)"]

        act_sel_subp --> act_sel_est["🏢 Seleccionar Estación Técnica (#selectEstacion)"]

        act_sel_est --> act_mode{"❓ ¿Modalidad de Gestión Seleccionada?"}

    end



    subgraph sub_individual ["2. Gestiones Individuales (Pestaña Individual)"]

        act_mode -->|Individual| act_load_kit["🔍 Cargar Kit Existente (#contTablaKit) y Catálogo (#contTablaMaterial)"]

        act_load_kit --> act_user_choice{{"❓ ¿Operación Seleccionada sobre Material?"}}

        

        act_user_choice -->|Agregar Material| act_click_add["🖱️ Clic en Icono Agregar (+) en Fila de Material"]

        act_click_add --> modal_add["📊 Abrir Modal de Parámetros (#modalCantValorPorcentual)<br>Ingresar Cantidad Kit y Factor Porcentual"]

        modal_add --> act_save_mat["💾 Clic en Aceptar (Invocación servicio backend)"]

        

        act_user_choice -->|Eliminar Material| act_click_del["🗑️ Clic en Icono Eliminar en Grilla Kit"]

        act_click_del --> modal_del["⚠️ Abrir Modal de Confirmación (#modalAlertaEliminar)"]

        modal_del --> act_conf_del["⚡ Clic en Aceptar Confirmación de Eliminación"]

    end



    subgraph sub_masivo ["3. Carga Masiva (Pestaña Masivo)"]

        act_mode -->|Masivo| act_down_tmpl["📄 Descargar Plantilla Excel (ejemplo_masivo_kit.xlsx)"]

        act_down_tmpl --> act_up_excel["📤 Cargar Archivo Excel de Kits y Procesar Lote"]

    end



    subgraph sub_backend ["4. Procesamiento Transaccional y Salida"]

        act_save_mat --> act_db_ins["💾 Persistir Material en Kit (tabla kit_material)"]

        act_conf_del --> act_db_del["💾 Inactivar o Remover Registro de Kit"]

        act_up_excel --> act_db_batch["💾 Persistencia Transaccional Batch de Kits"]

        

        act_db_ins --> act_refresh["📊 Actualizar Grillas de Consola (#contTablaKit)"]

        act_db_del --> act_refresh

        act_db_batch --> act_refresh

        act_refresh --> st_end(["🔴 Fin: Configuración de Kit Actualizada Exitosamente"])

    end

```



### 2.2 Diagrama de Secuencia End-to-End de Adición y Eliminación de Kit (SequenceDiagram Mermaid)



```mermaid

sequenceDiagram

    autonumber

    actor Analista as Analista de Materiales / Logística

    participant UI as Consola Web (/getKitPlantaExterna)

    participant Backend as Orquestador Backend de Kits

    participant Modelo as Modelo m_kit_planta_externa

    participant DB as Base de Datos Operacional PlanObra



    Analista->>UI: 1. Selecciona SubProyecto (#selectSubProy) y Estación (#selectEstacion)

    UI->>Backend: 2. Transmite solicitud HTTP POST /getCmbEstacion y /getKitMateriales

    Backend->>Modelo: 3. Consulta kits configurados y catálogo de materiales

    Modelo->>DB: 4. Ejecutar consulta de materiales y kits por subproyecto y estación

    DB-->>Modelo: 5. Retorna listado de materiales y kit actual

    Modelo-->>Backend: 6. Retorna dataset de partidas

    Backend-->>UI: 7. Renderiza grilla de catálogo (#contTablaMaterial) y grilla kit (#contTablaKit)



    alt Adición Individual de Material al Kit

        Analista->>UI: 8a. Clic en icono "Agregar (+)" e ingresa cantidad y factor porcentual

        UI->>Backend: 9a. Petición HTTP POST /insertMaterial (idSubProyecto, idEstacion, idMaterial, cantidad, factor)

        Backend->>Modelo: 10a. Registra nueva asociación en kit_material

        Modelo->>DB: 11a. Persistir Inserción de Material

        DB-->>Modelo: 12a. Confirmación de inserción

        Backend-->>UI: 13a. Respuesta Objeto Transaccional de éxito y grilla actualizada

        UI-->>Analista: 14a. Actualiza grilla inferior y muestra mensaje de éxito

    else Eliminación de Material del Kit

        Analista->>UI: 8b. Clic en icono "Eliminar" y confirma en modal (#modalAlertaEliminar)

        UI->>Backend: 9b. Petición HTTP POST /eliminarMaterial (idSubProyecto, idEstacion, idMaterial)

        Backend->>Modelo: 10b. Desvincula o inactiva registro en kit_material

        Modelo->>DB: 11b. Remover o Desvincular Registro

        DB-->>Modelo: 12b. Confirmación de actualización

        Backend-->>UI: 13b. Respuesta Objeto Transaccional de confirmación

        UI-->>Analista: 14b. Remueve fila de la grilla de kit

    end

```



---



## 3. Especificación Canónica de Pantalla y Componentes UI



### 3.1 Componentes de Interfaz y Selectores de Pantalla



| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |

| :--- | :--- | :--- | :--- |

| `selectSubProy` | Desplegable de Selección | SubProyecto | Selecciona el SubProyecto objetivo para consultar o configurar la matriz de kit. |

| `selectEstacion` | Desplegable de Selección | Estación | Selecciona la Estación técnica normada (ej. FO, Coaxial, Equipos) asociada al SubProyecto. |

| `tabIndividual` | Pestaña de Navegación | INDIVIDUAL | Habilita la interfaz de gestión individual por grillas de catálogo y kit. |

| `tabMasivo` | Pestaña de Navegación | MASIVO | Habilita el panel de ingesta batch de kits mediante archivo Excel. |

| `contTablaMaterial` | Grilla de Datos Dinámica | Catálogo de Materiales | Presenta la lista global de materiales disponibles con costo unitario y tipo de bucle. |

| `contTablaKit` | Grilla de Datos Dinámica | Kit de Materiales Configurado | Muestra las partidas vinculadas al SubProyecto/Estación con cantidades y costo total kit. |

| `btnAgregarMat` | Icono de Acción (Grilla) | Agregar (+) | Dispara la modal `#modalCantValorPorcentual` para especificar cantidad y factor del material. |

| `modalCantValorPorcentual` | Ventana Modal | Parámetros de Valorización Kit | Recibe los valores numéricos `CANTIDAD KIT` y `FACTOR PORCENTUAL` antes de guardar. |

| `modalAlertaEliminar` | Ventana Modal | Confirmación de Eliminación | Solicita confirmación explícita para desvincular un material de la plantilla del kit. |

| `btnDescargarEjemplo` | Enlace / Botón Acción | Descargar Ejemplo Plantilla | Permite obtener el archivo `ejemplo_masivo_kit.xlsx` para cargas batch. |



### 3.2 Campos y Datos de Negocio (Grillas de Catálogo y Kit Mantenido)



| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |

| :--- | :--- | :--- | :--- |

| `nro` | NRO. | Numérico Secuencial | Contador correlativo de la lista de registros en grilla. |

| `idMaterial` | CÓDIGO | Alfanumérico (`8` dígitos) | Código SAP / catálogo único del material o insumo de infraestructura. |

| `descripMaterial` | MATERIAL | Alfanumérico | Descripción técnica del material (ej. Carrete de Madera, Absorbedor Soldadura). |

| `costo` | COSTO | Numérico Moneda (`S/`) | Precio unitario del material registrado en el preciario maestro. |

| `tipo` | TIPO | Texto (`BUCLE` / `NO BUCLE`) | Clasificación técnica del material según norma de despliegue. |

| `factorPorcentual` | FACTOR PORCENTUAL | Numérico Porcentaje (`%`) | Porcentaje de consumo o merma asignado al kit para el cálculo presupuestal. |

| `cantKit` | CANTIDAD KIT | Numérico Decimal | Cantidad normada del material asignada al kit estándar. |

| `costoMaterial` | COSTO MATERIAL | Numérico Moneda (`S/`) | Calculado: `costo * cantKit`. |

| `costoKit` | COSTO KIT | Numérico Moneda (`S/`) | Calculado: `costoMaterial * (factorPorcentual / 100)`. |

| `estado` | ESTADO | Texto (`ACTIVO` / `INACTIVO`) | Estado operacional de la regla de kit en el subproyecto. |



### 3.3 Contenedores y Alertas Operativas



| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |

| :--- | :--- | :--- | :--- |

| `alertSaveKitOk` | Notificación Flotante Verde | *"Se registró el material en el kit correctamente"* | Confirma el procesamiento de `/insertMaterial` y la actualización del kit. |

| `alertDelKitOk` | Notificación Flotante Verde | *"Se desvinculó el material del kit correctamente"* | Confirma la eliminación de la partida en `/eliminarMaterial`. |

| `alertMasivoOk` | Notificación Flotante Verde | *"Se procesó la carga masiva de kits exitosamente"* | Confirma la ingesta batch del archivo Excel en `/insertTbkitMaterialMasivo`. |

| `alertErrSubp` | Alerta de Advertencia | *"Debe seleccionar un SubProyecto y Estación para continuar"* | Se activa al intentar agregar o consultar sin haber completado los filtros superiores. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |

| :--- | :--- | :--- | :--- |

| `ESC-KIT-001` | Intento de agregar un material al kit sin especificar la cantidad o con valor menor o igual a cero | El sistema detiene la transacción e informa que la cantidad debe ser positiva | `MSG-FIJ-081` |

| `ESC-KIT-002` | Carga masiva de kits mediante Excel conteniendo códigos de materiales no registrados en SAP | Rechaza las filas con inconsistencia y procesa únicamente las partidas válidas | `MSG-FIJ-082` |

| `ESC-KIT-003` | Desvinculación de un material asignado a obras con POs en estado de liquidación activa | Bloquea la eliminación e informa la restricción de integridad presupuestal | `MSG-FIJ-083` |



---



## 4. Matriz de Transición de Estados de Configuración de Kit



| Estado Origen | Transacción Ejecutada | Estado Destino | Condición y Efecto Operativo |

| :--- | :--- | :--- | :--- |

| `SIN CONFIGURAR` | `/insertMaterial` (Agregar) | `CONFIGURADO` | Asigna la primera partida de material al kit del SubProyecto y Estación. |

| `CONFIGURADO` | `/insertMaterial` / `/eliminarMaterial` | `CONFIGURADO` | Actualiza la composición de materiales y factores porcentuales de valorización. |

| `CONFIGURADO` | `/insertTbkitMaterialMasivo` | `ACTUALIZADO MASIVO` | Sobrescribe o actualiza masivamente las plantillas de kit desde archivo Excel. |



---



## 5. Puntos de Integración y Reglas de Negocio Vinculadas



### 5.1 Integraciones de Plataforma

* **Módulo de Cotización de Obras (`C_po_registro_cotizacion.php`):** Consulta la matriz de kit registrada para pre-cargar automáticamente los materiales normados al generar la PO MAT.

* **Liquidación de Materiales y Vale de Reserva:** Utiliza los factores porcentuales y cantidades kit para auditar mermas y conciliar materiales instalados por la EECC.

