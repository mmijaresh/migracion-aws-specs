---
flow_id: "FLUJO-HUB-008"
name: "Flujo Oficial de Firma Digital Opex"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.3.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-081"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getBandejaPdtActaOpex"
  permission_db_id: 415
  controller: "controllers/cf_certificacion/C_bandeja_pdt_acta_opex.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-005"
  - "RN-GLO-007"
  - "RN-FIJ-001"
  - "RN-FIJ-063"
  - "RN-FIJ-064"
  - "RN-FIJ-065"
---

# Flujo Oficial de Firma Digital Opex (`getBandejaPdtActaOpex`)

> **Identificador del Flujo:** `FLUJO-HUB-008`  
> **Propósito:** Consola de gestión, validación y firma digital en multinivel de actas de certificación de obras de gasto operativo (Opex), permitiendo el flujo jerárquico de aprobaciones (EECC, Supervisor, Jefe TDP, Gerente TDP), validación masiva en lote, rechazo justificado con trazabilidad, descarga de evidencias y exportación ejecutiva.  
> **Ruta Legacy de Acceso:** `getBandejaPdtActaOpex` (Permiso DB: 415 - Firma Digital Opex, Módulo Padre 413: Firma Digital)  
> **Dominio:** Red Fija / Certificación OPEX (`fija`) — *Consola transversal unificada para Red Fija y +Despliegue*  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo (El QUÉ del Negocio)

Proporcionar a los **Supervisores de Obra OPEX, Jefes de Certificación, Jefes de Empresa Colaboradora y Gerentes de Despliegue** una plataforma centralizada para procesar, auditar y gobernar el circuito de firmas digitales de actas de certificación de obras de gasto operativo (Opex).

* **Alcance Transversal Multi-Dominio (`fija` y `mas_despliegue`):** Consola unificada que administra expedientes de certificación tanto para obras de **Red Fija** (Plan Obra 2.0) como de **+Despliegue** (Móvil 2.1). Centraliza la aprobación de actas Opex en un único punto de control operativo evitando redundancia de interfaces.
* **Circuito Jerárquico de Firmas:** El avance del expediente se rige por un escalamiento secuencial y multinivel según `RN-GLO-005` y `RN-GLO-007`:
  $$\text{1. Pendiente EECC} \longrightarrow \text{2. Atendido EECC} \longrightarrow \text{3. Atendido Supervisor} \longrightarrow \text{4. Atendido Jefe Obra} \longrightarrow \text{5. Atendido Gerente}$$
  Cualquier rechazo formal en cualquier instancia conmuta el estado a `6. Rechazado`.
* **Habilitador Contable y Financiero:** La culminación satisfactoria del circuito de firmas es el prerrequisito mandatorio para la generación de la Hoja de Entrada de Servicios (HES) en SAP ERP y la consecuente liquidación para pago a empresas colaboradoras (EECC).

### 1.2 Acceso y Navegación en el Sistema (El CÓMO Operativo)

Define el punto de entrada, la disposición física en la interfaz y el comportamiento inicial de la consola:

* **Punto de Entrada y Navegación:** El usuario accede desde la barra de navegación lateral a través de la sección principal **"Firma Digital"**, seleccionando el submódulo **"Firma Digital Opex"** (`getBandejaPdtActaOpex`, Permiso DB 415).
* **Cabecera de la Consola:** Al ingresar, la vista se presenta bajo la cabecera oficial **"SISTEMA : PLAN DE OBRAS"**.
* **Estado Inicial:** A primera vista, la tabla de resultados se encuentra **completamente vacía por defecto**, optimizando la carga y evitando consultas desatendidas masivas al backend.
* **Estructura de Pestañas Operativas:**
  1. **`PLANOBRA FIJA / +DESPLIEGUE` (Pestaña Principal):** Requiere la interacción obligatoria con el modal de filtrado (`#mdlFiltrar`), siendo mandatorio seleccionar el parámetro **Sistema** (`Plan Obra` o `+ Despliegue`) para poblar la grilla de resultados (`RN-FIJ-063`).
  2. **`ITEMPLAN MADRE` (Pestaña Automática):** Al seleccionarla, ejecuta una consulta automática y desatendida de obras madre pendientes para el rol RBAC del usuario conectado (`RN-FIJ-064`), sin requerir interacción con modales de filtrado.
* **Menú Flotante de Acciones Rápidas (FAB):** Ubicado en la esquina inferior derecha (`.fab-container`), ofrece acceso directo a 5 utilidades verticales: Filtro (embudo), Logout (salida), Print Page (impresora), Full Screen (pantalla completa) y Scroll Top (retorno superior).

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Operador / Supervisor EECC | Supervisor / Jefe de Certificación TDP | Gerente de Despliegue TDP | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Filtrado Multicriterio Mandatorio (Pestaña Fija / +Despliegue)** | **A / R** | **A / R** | **A / R** | **S** |
| **2. Consulta Automática Desatendida (Pestaña Itemplan Madre)** | **R** | **R** | **R** | **A / S** |
| **3. Aprobación y Firma Digital Individual con Confirmación Emergente** | **R** | **A** | **A** | **S** |
| **4. Validación Masiva de Firmas por Lote** | I | **A / R** | **A / R** | **S** |
| **5. Rechazo Justificado con Confirmación Emergente y Motivo** | **R** | **A** | **A** | **S** |
| **6. Visualización de Evidencias (Carpeta) y Log Histórico (Lupa)** | **R** | **R** | **R** | **S** |
| **7. Operación de Menú Flotante (Filtro, Logout, Print, Fullscreen, Scroll)** | **R** | **R** | **R** | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Técnicas
* **Autenticación Obligatoria:** El usuario debe contar con una sesión activa y el Permiso DB `415` (Firma Digital Opex) asignado en su perfil RBAC.
* **Firma Digitalizada Registrada:** El usuario firmante (EECC, Supervisor, Jefe TDP o Gerente TDP) debe tener cargado su trazo gráfico activo en el padrón de firmas digitalizadas (`SUBFLUJO-HUB-010-05`).
* **Expediente de Gasto Opex Liquidado:** El Itemplan asociado debe encontrarse en estado terminado y apto para certificación Opex conforme a los lineamientos operativos (`RN-GLO-001`).

### 2.2 Catálogos de Dominio y Parámetros Operativos
* **Catálogo de Sistemas Operativos:**
  - `Plan Obra` (Red Fija): Obras de mantenimiento preventivo, correctivo y adecuación de red.
  - `+ Despliegue` (Obras Masivas): Mantenimiento y adecuaciones de planta externa masiva.
* **Catálogo de Estados de Firma Digital (`RN-GLO-007`):**
  - `Pendiente EECC [1]`: Firma de inicio requerida por la Empresa Colaboradora.
  - `Atendido EECC [2]`: Firma validada por EECC, pendiente de Supervisión.
  - `Atendido supervisor [3]`: Firma validada por Supervisor TDP, pendiente de Jefatura.
  - `Atendido jefe obra [4]`: Firma validada por Jefe de Obra TDP, pendiente de Gerencia.
  - `Atendido gerente [5]`: Aprobación final corporativa completada.
  - `Rechazado [6]`: Acta devuelta con observación justificada para subsanación.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 1.2 Acceso y Navegación en el Sistema (El CÓMO Operativo)

Define el punto de entrada, la disposición física en la interfaz y el comportamiento inicial de la consola:

* **Punto de Entrada y Navegación:** El usuario accede desde la barra de navegación lateral a través de la sección principal **"Firma Digital"**, seleccionando el submódulo **"Firma Digital Opex"** (`getBandejaPdtActaOpex`, Permiso DB 415).
* **Cabecera de la Consola:** Al ingresar, la vista se presenta bajo la cabecera oficial **"SISTEMA : PLAN DE OBRAS"**.
* **Estado Inicial:** A primera vista, la tabla de resultados se encuentra **completamente vacía por defecto**, optimizando la carga y evitando consultas desatendidas masivas al backend.
* **Estructura de Pestañas Operativas:**
  1. **`PLANOBRA FIJA / +DESPLIEGUE` (Pestaña Principal):** Requiere la interacción obligatoria con el modal de filtrado (`#mdlFiltrar`), siendo mandatorio seleccionar el parámetro **Sistema** (`Plan Obra` o `+ Despliegue`) para poblar la grilla de resultados (`RN-FIJ-063`).
  2. **`ITEMPLAN MADRE` (Pestaña Automática):** Al seleccionarla, ejecuta una consulta automática y desatendida de obras madre pendientes para el rol RBAC del usuario conectado (`RN-FIJ-064`), sin requerir interacción con modales de filtrado.
* **Menú Flotante de Acciones Rápidas (FAB):** Ubicado en la esquina inferior derecha (`.fab-container`), ofrece acceso directo a 5 utilidades verticales: Filtro (embudo), Logout (salida), Print Page (impresora), Full Screen (pantalla completa) y Scroll Top (retorno superior).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_operador ["Actor: Operador EECC / Supervisor / Jefe TDP / Gerente OPEX"]
        A(["🟢 Inicio: Menú Lateral 'Firma Digital' -> 'Firma Digital Opex'"]) --> act_cargar["📋 Acceso a Consola Central ('SISTEMA : PLAN DE OBRAS')"]
        act_cargar --> act_init["⚪ Estado Inicial: Grilla Principal Vacía"]
        act_init --> act_tabs{"📊 Selección de Pestaña"}

        %% Rama Pestaña Fija / +Despliegue
        act_tabs -- "PLANOBRA FIJA / +DESPLIEGUE" --> tab_fija_vacia["📋 Vista Pestaña Fija / +Despliegue (Tabla Vacía)"]
        tab_fija_vacia --> fab_menu["🔘 Menú Flotante de Herramientas (Inferior Derecha)"]
        fab_menu --> fab_actions{"🛠️ Opción Seleccionada en Menú Flotante"}
        fab_actions -- "1. Filtro (Embudo)" --> act_filtro["🔍 Apertura Modal 'FILTRAR' (#mdlFiltrar)"]
        fab_actions -- "2. Logout (Salida)" --> act_logout["🚪 Cierre de Sesión del Usuario"]
        fab_actions -- "3. Print Page (Impresora)" --> act_print["🖨️ Impresión de Vista Actual"]
        fab_actions -- "4. Full Screen (Encuadre)" --> act_fullscreen["⛶ Modo Pantalla Completa"]
        fab_actions -- "5. Scroll Top (Flecha Arriba)" --> act_scroll["⬆️ Retorno al Top de la Página"]

        act_filtro --> form_filtro["📝 Ingreso de Criterios: Itemplan, SubProyecto, Estado Firma, Sistema"]
        form_filtro --> val_sistema{"❓ ¿Seleccionó Sistema ('Plan Obra' o '+ Despliegue')?"}
        val_sistema -- "No" --> err_sistema["⚠️ Alerta Bloqueante: 'Debe seleccionar el sistema'"]
        val_sistema -- "Sí" --> act_modal_choice{"❓ ¿Confirmar o Cancelar Filtrado?"}
        act_modal_choice -- "Cancelar / Cerrar" --> tab_fija_vacia
        act_modal_choice -- "Confirmar Filtrado" --> act_consultar_solicitudes["🚀 Consulta y Carga de Solicitudes Opex"]

        call_filtrar --> tab_fija_datos["📊 Visualización Grilla con 14 Columnas (#tbPdtActa)"]
        tab_fija_datos --> act_grid_tools{"⚙️ Acciones de Grilla"}

        act_grid_tools -- "Botón Excel" --> act_excel["📥 Descarga de Reporte Excel"]
        act_grid_tools -- "Validación Masiva" --> act_masivo["⚡ Ejecutar Validación Masiva de Registros Visibles"]
        act_grid_tools -- "Acción por Fila" --> act_row_actions{"🎯 Columna Acciones (Íconos)"}

        act_row_actions -- "Check (Aprobar)" --> conf_check{"❓ Confirmación Emergente: ¿Aprobar Itemplan?"}
        act_row_actions -- "X (Rechazar)" --> conf_rechazo{"❓ Confirmación Emergente: ¿Rechazar Itemplan?"}
        act_row_actions -- "Carpeta (Evidencias)" --> act_carpeta["📂 Visualizar Evidencias y Documentos"]
        act_row_actions -- "Lupa (Historial)" --> act_lupa["🔍 Visualizar Log de Historial de Estados"]

        conf_check -- "Cancelar" --> tab_fija_datos
        conf_check -- "Aceptar" --> exec_aprobar["💾 Confirmar Aprobación y Avanzar Nivel"]

        conf_rechazo -- "Cancelar" --> tab_fija_datos
        conf_rechazo -- "Aceptar" --> modal_motivo["📝 Ingresar Motivo de Rechazo (Mín. 5 caracteres)"]
        modal_motivo --> exec_rechazar["💾 Confirmar Rechazo Transaccional"]

        %% Rama Pestaña Itemplan Madre
        act_tabs -- "ITEMPLAN MADRE" --> tab_madre_auto["⚡ Carga Automática según Rol Activo (Sin Filtros)"]
        tab_madre_auto --> tab_madre_datos["📊 Visualización Grilla Itemplan Madre (#tbPdtActaItemMadre)"]
        tab_madre_datos --> act_madre_actions{"🎯 Gestión de Obras Madre"}
        act_madre_actions -- "Validar / Rechazar / Evidencias / Log" --> conf_check
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Certificación Opex)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 415"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> act_init

        call_filtrar --> proc_filter["🔄 Invocación C_bandeja_pdt_acta_opex::filtrarTablaFirmaOpex"]
        proc_filter --> tab_fija_datos

        tab_madre_auto --> proc_madre["🔄 Invocación C_bandeja_pdt_acta_opex::getTablaPdtActaItemMadre"]
        proc_madre --> tab_madre_datos

        exec_aprobar --> proc_sign["💾 Actualización idEstadoFirma = idEstadoFirma + 1 e INSERT log_valida_firma"]
        act_masivo --> proc_batch["⚡ Actualización Masiva por Rol (actualizarFirmaMasivaGerenteOpex)"]
        exec_rechazar --> proc_reject["⚠️ Conmutación a RECHAZADO e INSERT log_bandeja_quiebre"]

        proc_sign & proc_batch & proc_reject --> ok_msg["✅ Confirmación SweetAlert y Refresco de Grilla"]
        act_excel --> ok_excel["✅ Generación de Archivo .xlsx"]
        act_carpeta --> ok_evidencias["✅ Carga de Archivos / S3"]
        act_lupa --> ok_log["✅ Renderizado de Traza Histórica"]
    end

    subgraph sub_downstream ["Gestión de Certificación PlanObra OPEX"]
        ok_msg --> F(["🔴 Fin de Operación de Firma OPEX"])
        act_logout --> F_logout(["🔴 Sesión Finalizada"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Operador EECC / Supervisor / Jefe TDP / Gerente OPEX
    participant UI as Consola Web (v_bandeja_pdt_acta_opex)
    participant CTRL as Controlador C_bandeja_pdt_acta_opex
    participant MDL as Modelo M_bandeja_pdt_acta
    participant DB as Base de Datos (solicitud_orden_compra, log_valida_firma, log_bandeja_quiebre)

    %% 1. Carga inicial
    U->>UI: 1. Navega a Menú 'Firma Digital' -> 'Firma Digital Opex' (/getBandejaPdtActaOpex)
    UI->>CTRL: 2. Petición GET index()
    CTRL->>CTRL: 3. Valida Permiso DB 415 (lib_utils::getHTMLMenuHublean)
    alt Sin Permiso RBAC 415
        CTRL-->>UI: Redirección forzada a /login
    else Con Permiso RBAC 415
        CTRL-->>UI: Renderiza vista 'SISTEMA : PLAN DE OBRAS' con tabla inicialmente vacía
    end

    %% 2. Caso Pestaña Fija / +Despliegue con Filtro
    opt Consulta en Pestaña PLANOBRA FIJA / +DESPLIEGUE
        U->>UI: 4. Presiona botón flotante (FAB) -> Filtro (Embudo)
        UI-->>U: 5. Despliega modal FILTRAR (#mdlFiltrar)
        U->>UI: 6. Ingresa filtros (Itemplan, Subproyecto, Estado Firma) e intenta omitir Sistema
        UI->>UI: 7. Valida campo obligatorio 'Sistema' (Plan Obra o +Despliegue)
        alt Sistema no seleccionado
            UI-->>U: Muestra SweetAlert de bloqueo: 'Debe seleccionar el sistema'
        else Sistema seleccionado
            U->>UI: 8. Presiona 'Aceptar' en modal FILTRAR
            UI->>CTRL: 9. Enviar Parámetros de Búsqueda Opex (itemplan, subproyecto, estado_firma, sistema)
            CTRL->>MDL: 10. getSolicitudOcCapexPdtActaOpex(filtros)
            MDL->>DB: 11. SELECT solicitudes de OC Opex (tipo_solicitud=3) según nivel y sistema
            DB-->>MDL: 12. Dataset de solicitudes Opex
            MDL-->>CTRL: 13. Retorna lista estructurada
            CTRL-->>UI: 14. Renderiza grilla #tbPdtActa con 14 columnas
        end
    end

    %% 3. Caso Pestaña Itemplan Madre (Automática)
    opt Consulta en Pestaña ITEMPLAN MADRE
        U->>UI: 15. Hace clic en pestaña 'ITEMPLAN MADRE'
        UI->>CTRL: 16. Consultar Expedientes Opex de Obras Madre Pendientes
        CTRL->>MDL: 17. getSolicitudOcOpexItemMadre(idUsuario, idRol)
        MDL->>DB: 18. SELECT solicitudes Itemplan Madre pendientes para el rol Fija
        DB-->>MDL: 19. Dataset obras madre
        MDL-->>CTRL: 20. Registros de obras madre
        CTRL-->>UI: 21. Carga automática de grilla #tbPdtActaItemMadre
    end

    %% 4. Aprobación Individual con Confirmación Emergente
    opt Aprobación Individual de Solicitud (Check)
        U->>UI: 22. Clic en ícono Check (Aprobar) de una fila
        UI-->>U: 23. Lanza modal emergente de confirmación: '¿Está seguro de validar la firma?'
        alt Usuario presiona 'Cancelar'
            UI-->>U: Cancela acción sin modificar base de datos
        else Usuario presiona 'Aceptar'
            UI->>CTRL: 24. Solicitar Aprobación y Firma Individual de Acta Opex (solicitud, itemplan, sistema)
            CTRL->>MDL: 25. Actualiza nivel de firma (idEstadoFirma = idEstadoFirma + 1)
            MDL->>DB: 26. UPDATE solicitud_orden_compra, INSERT log_valida_firma
            DB-->>MDL: 27. Transacción commit exitoso
            MDL-->>CTRL: 28. Confirmación transaccional
            CTRL-->>UI: 29. SweetAlert éxito: 'Firma OPEX validada correctamente' y recarga grilla
        end
    end

    %% 5. Rechazo con Confirmación Emergente y Comentario
    opt Rechazo de Solicitud (X)
        U->>UI: 30. Clic en ícono X (Rechazar) de una fila
        UI-->>U: 31. Lanza modal emergente de confirmación y captura de motivo
        alt Usuario presiona 'Cancelar'
            UI-->>U: Cancela acción sin impacto en BD
        else Usuario ingresa motivo (>= 5 car.) y presiona 'Aceptar'
            UI->>CTRL: 32. Solicitar Rechazo Justificado de Firma Opex (solicitud, itemplan, motivo_rechazo, sistema)
            CTRL->>MDL: 33. Conmuta estado a RECHAZADO (idEstadoFirma = 6)
            MDL->>DB: 34. UPDATE solicitud_orden_compra, INSERT log_bandeja_quiebre
            DB-->>MDL: 35. Transacción commit exitoso
            MDL-->>CTRL: 36. Confirmación de rechazo
            CTRL-->>UI: 37. SweetAlert: Rechazo OPEX registrado y actualiza grilla
        end
    end

    %% 6. Validación Masiva
    opt Validación Masiva por Lote
        U->>UI: 38. Clic en botón superior 'Validación Masiva'
        UI-->>U: 39. Confirmación emergente para procesar todos los registros visibles
        U->>UI: 40. Presiona 'Aceptar'
        UI->>CTRL: 41. Ejecutar Aprobación y Firma Masiva en Lote Opex (estado_firma, sistema)
        CTRL->>MDL: 42. Actualiza en bloque todas las solicitudes pendientes del rol
        MDL->>DB: 43. UPDATE masivo en solicitud_orden_compra e INSERT en log_valida_firma
        DB-->>MDL: 44. Commit masivo exitoso
        MDL-->>CTRL: 45. Resumen de registros procesados
        CTRL-->>UI: 46. Notificación de éxito y refresco de grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Estructura de Vistas, Pestañas y Componentes

| Componente UI | Identificador / Selector | Tipo Funcional | Ubicación / Estado Inicial | Comportamiento y Reglas Operativas |
|---|---|---|---|---|
| **Menú Lateral** | `Menu -> Firma Digital -> Firma Digital Opex` | Enlace Navegación | Barra Lateral Izquierda | Conduce al módulo bajo permiso RBAC 415. |
| **Cabecera Oficial** | `.page-title` | Header Principal | Superior de la Consola | Muestra el título oficial: `"SISTEMA : PLAN DE OBRAS"`. |
| **Pestaña Fija / +Despliegue** | `#tabPlanobra` | Tab de Navegación | Superior de la Tabla (Activa) | Inicialmente vacía. Requiere filtrado obligatorio por sistema (`RN-FIJ-063`). |
| **Pestaña Itemplan Madre** | `#tabItemMadre` | Tab de Navegación | Superior de la Tabla | Carga automática sin filtros para obras de Fija asociadas al rol del usuario (`RN-FIJ-064`). |
| **Menú Flotante de Herramientas** | `.fab-container` | Botón Flotante (FAB) | Esquina Inferior Derecha | Despliega menú vertical con 5 utilidades de arriba hacia abajo. |
| **Modal de Filtrado** | `#mdlFiltrar` | Formulario Modal | Emergente sobre pantalla | Contiene filtros multicriterio con selección mandatoria de Sistema. |
| **Botón Excel** | `#btnExportExcel` | Botón Superior | Cabecera de la Grilla | Descarga reporte `.xlsx` con la totalidad de registros cargados en la tabla. |
| **Validación Masiva** | `#btnValidarMasivo` | Botón Superior | Cabecera de la Grilla | Ejecuta la aprobación por lote de todos los registros visibles de la grilla. |
| **Grilla de Resultados** | `#tbPdtActa` | Grilla Datatable | Área Central | Grilla de 14 columnas con orden estrictamente tipificado. |

### 3.2 Menú Flotante de Herramientas (FAB Inferior Derecho)

Al presionar el botón flotante en la esquina inferior derecha, se despliega verticalmente el siguiente conjunto de acciones (en orden de arriba hacia abajo):

1. **Filtro (ícono de embudo):** Abre la ventana modal `"FILTRAR"` (`#mdlFiltrar`) para realizar búsquedas en la pestaña Fija / +Despliegue.
2. **Logout (ícono de salida):** Cierra de forma inmediata la sesión del usuario conectado (`/logout`).
3. **Print Page (ícono de impresora):** Invoca la función nativa de impresión del navegador para la vista actual.
4. **Full Screen (ícono de encuadre):** Conmuta la interfaz en modo pantalla completa para mayor visibilidad operativa.
5. **Scroll Top (ícono de flecha hacia arriba):** Desplaza suavemente la pantalla hacia el inicio superior de la página.

### 3.3 Modal "FILTRAR" (`#mdlFiltrar`)

| Campo / Control | Tipo de Control | Valores / Formato | Regla Operativa y Comportamiento |
|---|---|---|---|
| **Itemplan** | Campo de texto numérico libre | Numérico (ej. 24-00123456) | Búsqueda por coincidencia de Itemplan específico (opcional). |
| **SubProyecto** | Lista desplegable | Catálogo de subproyectos OPEX | Filtra por subproyectos existentes de Fija o +Despliegue (opcional). |
| **Estado Firma** | Lista desplegable | Catálogo de 6 estados: <br>• Pendiente EECC <br>• Atendido EECC <br>• Atendido supervisor <br>• Atendido jefe obra <br>• Atendido gerente <br>• Rechazado | Filtra según el estado actual de avance del circuito de firmas (opcional). |
| **Sistema** | Lista desplegable **(Obligatorio)** | Catálogo de procedencia: <br>• **Plan Obra** (Fija 2.0) <br>• **+ Despliegue** (2.1) | **Estrictamente Obligatorio.** Sin este campo no es posible realizar la consulta (`RN-FIJ-063`). Alerta `MSG-FIJ-002` si se omite. |
| **Botón Aceptar** | Botón de Acción | Disparador de consulta | Valida que Sistema esté seleccionado, aplica filtros y puebla la grilla. |
| **Botón Cerrar** | Botón de Cierre | Cierre del modal | Cancela la selección y mantiene la grilla en blanco sin ejecutar búsqueda. |

### 3.4 Estructura Estricta de 14 Columnas de la Grilla

| N° | Columna | Tipo / Formato | Descripción Funcional y Regla Operativa |
| :---: | :--- | :--- | :--- |
| **1** | **Acciones** | Componente interactivo | Contenedor de botones de acción por fila: Check (Aprobar), X (Rechazar), Carpeta (Evidencias en S3), Lupa (Log histórico). |
| **2** | **Itemplan** | Alfanumérico (`YY-NNNNNNNN`) | Código único identificador de la obra (`RN-FIJ-001: Obra ≡ Itemplan`). |
| **3** | **Solicitud** | Numérico | Código de la solicitud de Orden de Compra de certificación Opex (`tipo_solicitud = 4`). |
| **4** | **Proyecto** | Texto | Nombre del macro-proyecto de gasto operativo (Opex) asignado. |
| **5** | **Subproyecto** | Texto | Nombre del subproyecto específico de Fija o +Despliegue. |
| **6** | **Empresa Colaboradora** | Texto | Razón social de la contrata ejecutora (EECC). |
| **7** | **Zonal** | Texto | Demarcación territorial / zonal técnica de la obra. |
| **8** | **Orden de Compra** | Numérico (`10 dígitos`) | Número de Orden de Compra registrado o asignado en SAP. |
| **9** | **Costo Total** | Moneda (`S/` con decimales) | Importe total valorizado de la solicitud de certificación Opex. |
| **10** | **Estado Firma** | Texto (`Catálogo`) | Estado actual del circuito multinivel (`RN-GLO-005` y `RN-GLO-007`). |
| **11** | **Transacción** | Texto | Tipo de transacción registrada (Creación, Certificación, Anulación). |
| **12** | **Estado Solicitud** | Texto | Estado administrativo de la solicitud (Pendiente, En Proceso, Atendida). |
| **13** | **PEP 1** | Alfanumérico SAP | Elemento PEP presupuestal primario de gasto operativo (Opex). |
| **14** | **PEP 2** | Alfanumérico SAP | Elemento PEP presupuestal secundario asociado. |

### 3.5 Acciones por Fila y Ventana Emergente de Confirmación

| Ícono / Acción | Finalidad Operativa | Comportamiento y Validación | Ventana Emergente de Confirmación |
|---|---|---|---|
| **Check (Aprobar)** | Valida la firma del nivel actual | Avanza al siguiente nivel en la jerarquía (EECC -> Sup -> Jefe -> Gerente). | **Mandatoria (`RN-FIJ-065`):** Muestra confirmación *"¿Está seguro de validar la firma?"*. Solo al dar "Aceptar" se actualiza la BD. |
| **X (Rechazar)** | Rechaza la solicitud de certificación | Conmuta a estado `RECHAZADO` y registra en log de quiebre. | **Mandatoria (`RN-FIJ-065`):** Muestra confirmación y solicita comentario de rechazo (mín. 5 car.). Al dar "Aceptar" se persiste. |
| **Carpeta** | Visualizar Evidencias | Abre modal de visualización de documentos técnicos y evidencias fotográficas (S3). | Apertura directa de visor de evidencias. |
| **Lupa** | Consultar Log Histórico | Abre modal con el historial cronológico y traza de auditoría de estados del caso. | Apertura directa de la línea de tiempo de auditoría. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 415 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al login | Redirección automática a Login (`redirect('login')`) |
| Ausencia de Selección de Sistema en Filtro | `MSG-FIJ-002` | Validation JS (`!idSistema`) | Certificación / Operaciones | Bloqueo de filtro y alerta modal SweetAlert | `"Debe seleccionar el sistema"` |
| Comentario de Rechazo Insuficiente | `MSG-FIJ-003` | Validation JS (`length < 5`) | Certificación / Control Calidad | Bloqueo del rechazo en modal | `"Debe ingresar un comentario de rechazo válido"` |
| Expiración de Sesión PHP / JWT | `MSG-FIJ-004` | Excepción backend | Autenticación / Seguridad | Interrupción de firma y recarga | `"Se cerro la sesión cargue la pag."` |
| Cancelación en Modal de Confirmación | `MSG-FIJ-065` | `dismiss == 'cancel'` | Operaciones / UX | Cierre de modal emergente sin impacto en base de datos | No emite error; mantiene el estado inalterado |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Secuencia Obligatoria de Estados del Itemplan:** Garantiza que la certificación Opex se efectúe sobre obras terminadas en el ciclo de vida oficial.
* **`RN-GLO-002` - Prerrequisito de Autenticación y Rol Activo:** Valida que el usuario posea permisos para firmar en su nivel correspondiente según matriz RBAC.
* **`RN-GLO-005` - Circuito Universal Jerárquico de Firmas Digitales:** Establece el orden secuencial de cuatro niveles de aprobación (EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP).
* **`RN-GLO-007` - Matriz Estándar de Estados de Firma y Trazabilidad:** Gobierna la secuencia de estados (`Pendiente EECC`, `Atendido EECC`, `Atendido supervisor`, `Atendido jefe obra`, `Atendido gerente`, `Rechazado`).
* **`RN-FIJ-001` - Invariante Obra ≡ Itemplan:** Garantiza la unicidad y correspondencia estricta entre el Itemplan y la solicitud de certificación Opex.
* **`RN-FIJ-063` - Filtrado Mandatorio por Sistema en Bandeja Multidominio (Fija / +Despliegue):** Obliga a la selección del parámetro `Sistema` ("Plan Obra" o "+ Despliegue") en el modal de filtros para que la tabla inicial (vacía) pueda poblarse de información.
* **`RN-FIJ-064` - Carga Automática sin Filtros para Itemplan Madre en Firma Digital:** Al entrar a la pestaña "ITEMPLAN MADRE", los casos pendientes del usuario se cargan automáticamente sin requerir filtros, dado que estas obras son exclusivas de Red Fija.
* **`RN-FIJ-065` - Confirmación Emergente Mandatoria para Aprobación y Rechazo de Firmas:** Exige confirmación explícita mediante ventana emergente antes de ejecutar la firma (Check) o rechazo (X) en base de datos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Gestión y Firma Digital Opex Multinivel [HU-FIJ-081]
* **Propósito Operativo:** Administrar de manera centralizada la consulta, validación jerárquica multinivel (EECC, Supervisor, Jefe TDP, Gerente TDP), aprobación individual y masiva en lote, rechazo justificado con trazabilidad, auditoría documental de evidencias y exportación ejecutiva de actas de certificación de gasto operativo (Opex) tanto para Red Fija como para +Despliegue.
* **Criterios de Entrada (Precondiciones y Filtros):** Usuario con sesión activa y Permiso DB `415`. Pestaña `PLANOBRA FIJA / +DESPLIEGUE` filtrada mandatoriamente por parámetro Sistema (`Plan Obra` o `+ Despliegue`), o pestaña `ITEMPLAN MADRE` con consulta automática desatendida.
* **Lógica de Decisión y Reglas de Negocio:**
  - Si el parámetro Sistema no es especificado en el modal `#mdlFiltrar`, se bloquea la búsqueda emitiendo alerta SweetAlert (`MSG-FIJ-002`, `RN-FIJ-063`).
  - Cada validación y firma individual ejecuta confirmación emergente SweetAlert y valida la secuencia estricta de niveles (`RN-GLO-005`, `RN-GLO-007`).
  - La aprobación masiva en lote procesa la totalidad de actas pendientes correspondientes al nivel del usuario autenticado sin requerir confirmación una a una.
  - Todo rechazo exige obligatoriamente un motivo justificado (mínimo 5 caracteres, `MSG-FIJ-003`).
* **Resultado y Efecto de Negocio:** Actualización inmediata de los estados de firma del acta (`RN-GLO-007`), actualización en tiempo real de la grilla `#tbPdtActa`, registro en log de auditoría y disponibilidad del expediente para el siguiente nivel de aprobación o cierre presupuestal.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_certificacion/C_bandeja_pdt_acta_opex.php` (`index`, `filtrarTablaFirmaOpex`, `getTablaPdtActaItemMadre`, `validarPdtActaOpex`, `validarMasivaFirmaAutomaticaOpex`, `rechazarFirmaOpex`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las firmas registradas en este módulo habilitan la emisión contable de la Hoja de Entrada de Servicios (HES) OPEX en SAP ERP, la liquidación de partidas de mantenimiento operativo y la rendición de cuentas gerencial.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con el rol autorizado y se encuentra en la consola "SISTEMA : PLAN DE OBRAS", *cuando* aplica el filtro obligatorio seleccionando el Sistema "Plan Obra", *entonces* la tabla muestra las 14 columnas de información y, al hacer clic en Check y confirmar el mensaje emergente, el sistema avanza el nivel de firma e inserta el log de auditoría.
* **Escenario de Bloqueo por Falta de Sistema:** *Dado que* el usuario abre el modal "FILTRAR", *cuando* presiona "Aceptar" sin haber seleccionado el campo "Sistema", *entonces* el sistema bloquea la consulta y presenta la alerta `"Debe seleccionar el sistema"`.
* **Escenario de Carga Automática en Itemplan Madre:** *Dado que* el usuario posee obras pendientes como Itemplan Madre, *cuando* hace clic en la pestaña "ITEMPLAN MADRE", *entonces* el sistema carga automáticamente la grilla sin requerir la aplicación de ningún filtro.
