---
flow_id: "FLUJO-MAS-ADM-PRE-PROV"
name: "Flujo Administrativo: Presupuesto - Mantenimiento Línea OPEX Proveedor"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-080"
    - "HU-MAS-081"
    - "HU-MAS-082"
    - "HU-MAS-083"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-009"
    - "HU-MAS-ADM-021"
legacy_trace:
  route: "getMantLineaOpexProveedor"
  permission_db_id: 344
  controller: "controllers/cf_certificacion/C_mant_lineaopex_proveedor.php"
  view: "views/vf_certificacion/v_mant_lineaopex_proveedor.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Mantenimiento Línea OPEX Proveedor

> **Identificador:** `FLUJO-MAS-ADM-PRE-PROV`  
> **Propósito Operativo:** Gobernar la parametrización, asignación relacional y control de techos presupuestales de gasto operativo (OPEX) por Empresa Colaboradora (EECC / Proveedor) dentro de los proyectos de Más Despliegue. Este flujo vincula de manera estructurada al Promotor de inversión, la Línea OPEX Origen, la Empresa Colaboradora y la Línea OPEX Proveedor específica, permitiendo la gestión unitaria interactiva y la importación masiva mediante plantillas Excel para controlar el saldo disponible en la emisión de órdenes de compra.  
> **Ruta Legacy de Acceso:** `/getMantLineaOpexProveedor` (Permiso DB: `344` - *Mant. Linea Opex Proveedor*, Módulo Padre DB: `319` - *Presupuesto*) | Ruta Hermana: `/getCargaMasivaLineaOpexProveedor` (Permiso DB: `342` en vista, Módulo Padre DB: `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Establecer y controlar las asignaciones presupuestarias operativas (**OPEX**) que rigen la contratación de servicios de telecomunicaciones por Empresa Colaboradora en Más Despliegue (`Plan Obra 2.1 / HubLean`).

A diferencia de las obras de capital (CAPEX) financiadas mediante elementos PEP fijos, el gasto operativo exige asociar cada contrato de proveedor a una línea OPEX específica derivada de un promotor y una línea de origen:

1. **GESTIÓN UNITARIA DE LÍNEA OPEX PROVEEDOR (`/getMantLineaOpexProveedor`):**
   * Consulta, filtrado dinámico y monitoreo de la matriz relacional de proveedores homologados y sus líneas OPEX activas en `lineaopex_proveedor`.
   * Alta y configuración interactiva mediante ventana modal de la cuádrupla de negocio: **Promotor** + **Línea OPEX Origen** + **Empresa Colaboradora** + **Línea OPEX Proveedor**. Al seleccionar la contrata, el sistema consulta dinámicamente sus sub-líneas autorizadas (`/getComboLineaOpexProv`).
   * Activación o inactivación lógica de la relación (*Soft Delete*) para habilitar o suspender temporalmente la emisión de órdenes de compra sobre dicho proveedor sin perder el historial de consumos.
2. **CARGA E IMPORTACIÓN MASIVA POR LOTES (`/getCargaMasivaLineaOpexProveedor`):**
   * Descarga de plantilla estandarizada Excel (`/exportFmtLineaOpexProv`) con las cabeceras requeridas (`PROMOTOR`, `LINEA OPEX ORIGEN`, `PROVEEDOR`, `LINEA OPEX PROVEEDOR`).
   * Procesamiento en bloque mediante archivo estructurado (`/procesarFileLineaOpexProv`), desplegando la tabla de observaciones (`tbObservacion`) que clasifica registros válidos (verde) e inconsistencias (rojo/amarillo).
   * Confirmación transaccional atómica del lote válido (`/masiveUploadLineaOpexProv`) hacia la entidad `lineaopex_proveedor`.
3. **GOBERNANZA Y CONTROL PRESUPUESTAL BLOQUEANTE EN EMISIÓN DE COMPRAS:**
   * Garantizar que al momento de emitirse solicitudes de compra OPEX en las bandejas operativas (Bandeja OPEX `/getBandejaQuiebreOpex`, Atención Masiva `/upMasiOcMenOpex` o Registro Unitario), el sistema audite en tiempo real la disponibilidad de fondos de la línea asignada al proveedor (`RN-MAS-022`) antes de permitir la imputación contractual.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel (`idPerfil IN [57, 4, 53]`) | Empresa Colaboradora (EECC) | HubLean (Sistema Orquestador) | SAP ERP (Sistema Financiero) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Consulta y Filtro de Líneas Proveedor** | **A / R** | C | I | **S** (Valida Permiso DB 344) | - |
| **2. Alta Unitaria de Asignación Cuádrupla** | **A / R** | C | I | **R** (Valida Cuádrupla y Guarda) | - |
| **3. Descarga de Formato y Carga Masiva** | **A / R** | I | I | **R** (Valida Permiso DB 342 y Procesa) | - |
| **4. Inactivación / Suspensión de Asignación** | **A / R** | I | I | **R** (Aplica Inactivación Lógica) | - |
| **5. Control Bloqueante al Emitir Compra** | I | C | I | **R** (Audita Techo en Solicitud OC) | I |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Control de Privilegios RBAC"]
        start_node(["🟢 Inicio: Acceso a Mantenimiento Línea OPEX Proveedor"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 344 / 342?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir a Login"]
        check_permiso -- "Sí" --> select_interfaz{"❓ ¿Modalidad Operativa Seleccionada?"}
    end

    subgraph S2 ["2. Gestión Unitaria de Líneas OPEX Proveedor (/getMantLineaOpexProveedor)"]
        select_interfaz -- "Gestión Unitaria (Permiso 344)" --> load_grid["📋 Cargar Consola: Grilla data-table con Asignaciones Vigentes"]
        load_grid --> user_decision{"❓ ¿Acción a Ejecutar?"}
        
        user_decision -- "Filtrar por Línea" --> filter_action["🔍 Ingresar Criterio y Disparar filtrarLineaOpexProveedor"]
        filter_action --> reload_grid["🔄 Actualizar Grilla con Resultados Coincidentes"]

        user_decision -- "Registrar Nueva Asignación" --> open_modal_alta["📋 Abrir Modal: Cargar Combos Promotor, Línea Origen, Proveedor y Línea Prov."]
        open_modal_alta --> submit_alta["👆 Seleccionar Valores y Confirmar Guardado (saveLineaOpexProveedor)"]
        submit_alta --> val_alta{"❓ ¿Cuádrupla Válida y No Duplicada?"}
        val_alta -- "No" --> alert_alta_err["⚠️ Alerta: Error al registrar asignación"]
        alert_alta_err --> open_modal_alta
        val_alta -- "Sí" --> persist_alta["⚙️ Persistir en lineaopex_proveedor y Registrar Log"]

        user_decision -- "Editar / Inactivar Fila" --> open_modal_edit["📋 Abrir Modal Edición: Invocar getInfoLineaOpexProv"]
        open_modal_edit --> submit_edit["👆 Modificar Datos o Estado y Confirmar (updateLineaOpexProveedor)"]
        submit_edit --> persist_edit["⚙️ Actualizar Registro en Base de Datos (Soft Delete)"]
    end

    subgraph S3 ["3. Carga e Importación Masiva Excel (/getCargaMasivaLineaOpexProveedor)"]
        select_interfaz -- "Carga Masiva (Permiso 342)" --> load_masiva["📋 Cargar Vista Masiva: Descarga de Plantilla y Zona de Carga"]
        load_masiva --> click_download["📥 Descargar Formato Excel estructurado (exportFmtLineaOpexProv)"]
        click_download --> upload_file["📤 Seleccionar y Subir Archivo Excel diligenciado"]
        upload_file --> submit_upload["👆 Procesar Archivo: Invocar masiveUploadLineaOpexProv"]
        submit_upload --> val_batch{"❓ ¿Proveedores y Líneas Válidos en Archivo?"}
        val_batch -- "No" --> display_obs["⚠️ Renderizar Tabla de Observaciones e Inconsistencias"]
        display_obs --> load_masiva
        val_batch -- "Sí" --> persist_batch["⚙️ Registrar Lote de Asignaciones en lineaopex_proveedor"]
    end

    reload_grid --> end_node(["🔴 Fin: Acción Concluida en Vista"])
    persist_alta --> end_node
    persist_edit --> end_node
    persist_batch --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getMantLineaOpexProveedor)
    participant Core as Backend HubLean (C_mant_lineaopex_proveedor)
    participant LibUtils as Componente lib_utils (RBAC)
    participant ModelProv as m_mant_lineaopex_proveedor
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Fase 1: Autenticación, Verificación RBAC y Carga Inicial
    Operador->>UI: 1. Accede a /getMantLineaOpexProveedor
    UI->>Core: 2. GET /getMantLineaOpexProveedor
    Core->>Core: 3. Validar sesión activa (usernameSession)
    Core->>LibUtils: 4. getHTMLPermisos(permisos, 319, 344, ID_MODULO_ADMINISTRATIVO)
    LibUtils-->>Core: 5. Retorna hasPermiso = true y menú dinámico
    Core->>ModelProv: 6. getLineaOpexProveedor()
    ModelProv->>DB: 7. SELECT sobre lineaopex_proveedor INNER JOIN promotor, lineaopex l1, empresacolab, lineaopex l2
    DB-->>ModelProv: 8. Dataset de asignaciones vigentes
    ModelProv-->>Core: 9. Array de registros estructurados
    Core-->>UI: 10. Renderiza vista v_mant_lineaopex_proveedor con grilla data-table

    Note over Operador,UI: Fase 2: Registro Unitario de Asignación Cuádrupla
    Operador->>UI: 11. Clic en "Registrar" / Abre modal (#modalRegEdit)
    UI->>Core: 12. POST /getInfoLineaOpexProv (id=null, flgAction=1)
    Core->>ModelProv: 13. getAllProveedor()
    ModelProv->>DB: 14. SELECT idEmpresaColab, empresaColabDesc FROM empresacolab WHERE estado = 1
    DB-->>ModelProv: 15. Catálogo de contratas activas
    ModelProv-->>Core: 16. Combos poblados
    Core-->>UI: 17. Despliega modal con selectores poblados (#cmbPromotor, #cmbLineaOpexFase, #cmbProveedor)
    Operador->>UI: 18. Selecciona Proveedor en selector (#cmbProveedor)
    UI->>Core: 19. POST /getComboLineaOpexProv (idEmpresaColab)
    Core-->>UI: 20. Retorna opciones para #cmbLineaOpexProv
    Operador->>UI: 21. Confirma datos y pulsa "Guardar"
    UI->>Core: 22. POST /saveLineaOpexProveedor (idPromotor, idLineaOpexFase, idEmpresaColab, idLineaOpexProv, flgAction=1)
    Core->>DB: 23. trans_begin()
    Core->>ModelProv: 24. insertLineaOpexProveedor(datosAsignacion)
    ModelProv->>DB: 25. INSERT INTO lineaopex_proveedor VALUES (...)
    DB-->>ModelProv: 26. Confirmación de inserción
    Core->>DB: 27. trans_commit()
    Core-->>UI: 28. Retorna JSON { error: 0, msj: "Se registró correctamente.", tbLineaOpexProv: "..." }
    UI->>UI: 29. Cierra modal y refresca grilla principal

    Note over Operador,UI: Fase 3: Edición o Inactivación Lógica (Soft Delete)
    Operador->>UI: 30. Clic en botón "Editar" de una fila (.btn-editar)
    UI->>Core: 31. POST /getInfoLineaOpexProv (id, flgAction=2)
    Core->>ModelProv: 32. getInfoLineaOpexProv(id)
    ModelProv->>DB: 33. SELECT detalle de asignación por ID
    DB-->>ModelProv: 34. Datos de la asignación
    ModelProv-->>Core: 35. Objeto estructurado
    Core-->>UI: 36. Carga datos en modal
    Operador->>UI: 37. Modifica parámetros o estado (Inactivo) y pulsa "Actualizar"
    UI->>Core: 38. POST /updateLineaOpexProveedor (id, flgAction=2)
    Core->>DB: 39. trans_begin()
    Core->>ModelProv: 40. updateLineaOpexProveedor(id, datosUpdate)
    ModelProv->>DB: 41. UPDATE lineaopex_proveedor SET estado = 0 WHERE id = ?
    DB-->>ModelProv: 42. Confirmación de actualización
    Core->>DB: 43. trans_commit()
    Core-->>UI: 44. Retorna confirmación de actualización exitosa
    UI->>UI: 45. Actualiza grilla reflejando estado INACTIVO
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getMantLineaOpexProveedor`)
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro de Línea Proveedor** | `#inputLineaOpex` | Input Texto | Alfanumérico, hasta 9 caracteres | Permite filtrar dinámicamente las asignaciones en la grilla mediante `/filtrarLineaOpexProveedor`. |
| **Botón Buscar** | `#btnBuscar` | Botón Acción | Texto: "Buscar" | Invoca `filtrarTabla()`, recarga asíncronamente el cuerpo de la grilla `#data-table` con las filas coincidentes y despliega indicador de carga. |
| **Botón Limpiar** | `#btnRefresh` | Botón Acción | Texto: "Limpiar" | Limpia el input de búsqueda y restaura el catálogo completo. |
| **Botón Carga Masiva** | `#btnCarga` | Botón Navegación | Texto: "Carga Masiva" | Invoca `goToRegMasive()`, redirigiendo hacia la consola batch `/getCargaMasivaLineaOpexProveedor`. |

### 3.2 Modal de Registro y Edición de Asignación (`#modalRegEdit`)
| Campo en Modal | Selector DOM / ID | Tipo de Control | Regla de Negocio / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Promotor de Inversión** | `#cmbPromotor` | Select Dropdown (Select2) | Catálogo de promotores (`tabla promotor`, ej: Telefónica) | Obligatorio. Mensaje si omite: `"Debe Seleccionar el promotor."` |
| **Línea OPEX Fase Origen** | `#cmbLineaOpexFase` | Select Dropdown (Select2) | Catálogo maestro de combinatorias `lineaopex_fase` | Obligatorio. Mensaje si omite: `"Debe Seleccionar la linea opex fase origen."` |
| **Empresa Colaboradora** | `#cmbProveedor` | Select Dropdown (Select2) | Contratas homologadas activas (`tabla empresacolab`) | Obligatorio. Mensaje si omite: `"Debe Seleccionar el proveedor."` Al cambiar, dispara AJAX para cargar `#cmbLineaOpexProv`. |
| **Línea OPEX Proveedor** | `#cmbLineaOpexProv` | Select Dropdown (Select2) | Sub-líneas OPEX asociadas al proveedor | Obligatorio. Mensaje si omite: `"Debe Seleccionar la lina opex."` |
| **Botón Guardar / Actualizar** | `.btn-success` en footer | Botón Acción | Texto: "Guardar" / "Actualizar" | Dispara SweetAlert confirmatorio y ejecuta `saveLineaOpexProveedor()` o `updateLineaOpexProveedor()`. |

### 3.3 Grilla Principal de Asignaciones (`#data-table`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **NRO** | `correlativo` | Numérico Entero | Número ordinal correlativo de la fila. |
| **PROMOTOR** | `nom_promotor` | Texto | Denominación del promotor corporativo asignado. |
| **LINEA OPEX ORIGEN** | `lineaopex_origen` | Texto | Nombre descriptivo de la línea de origen presupuestal. |
| **PROVEEDOR** | `empresaColabDesc` | Texto Resaltado | Razón social de la Empresa Colaboradora (EECC). |
| **LINEA OPEX PROV.** | `lineaopex_proveedor` | Texto | Código y descripción de la línea OPEX asignada al proveedor. |
| **ESTADO** | `desc_estado` | Badge / Texto | `ACTIVO` (verde) o `INACTIVO` (gris/rojo). |
| **ACCIÓN** | `null` | Botón Icono | Botón de edición (`.btn-editar`, evento `updateLineaOpexProv`), con atributos `data-id` y `data-action`. Abre el modal de edición con los datos precargados. |

### 3.4 Consola y Controles de Carga Masiva (`/getCargaMasivaLineaOpexProveedor`)
* **Descarga de Plantilla (`#btnExportFmt`):** Invoca `/exportFmtLineaOpexProv`, generando un archivo Excel estructurado con las 4 columnas canónicas (`PROMOTOR`, `LINEA OPEX ORIGEN`, `PROVEEDOR`, `LINEA OPEX PROVEEDOR`).
* **Control de Carga Multipart (`#fileUpload` / `#file`):** Input de tipo file que acepta exclusivamente extensiones `.xlsx` y `.xls`.
* **Botón Procesar Masivo (`#btnMasive`):** Ejecuta la validación masiva (`procesarFileLineaOpexProv`).
* **Tabla de Observaciones (`#tbObservacion`):** Grilla generada en servidor que despliega el resultado del pre-procesamiento:
  * Filas conformes (resaltadas en verde con etiqueta `REGISTRO VÁLIDO`) listas para confirmación.
  * Filas con errores (fondo rosado `#ffcece` y texto rojo) detallando la columna y la causa del fallo:
    - `"DEBE INGRESAR UN PROMOTOR."` / `"EL PROMOTOR INGRESADO NO ES VÁLIDO."`
    - `"DEBE INGRESAR UN CONTRATO MARCO."` / `"LA LINEA OPEX ORIGEN INGRESADA NO ES VÁLIDO."`
    - `"DEBE INGRESAR UN PROVEEDOR."` / `"EL PROVEEDOR INGRESADO NO ES VÁLIDO."`
    - `"DEBE INGRESAR UNA LINEA OPEX."` / `"LA LINEA OPEX INGRESADA NO ES VÁLIDO."`
    - `"LA COMBINATORIA INGRESADA YA EXISTE."`
* **Botón Aprobación Masiva (`#btnAprobMasiva` / `goToAprobMasiva`):** Ejecuta la transacción definitiva (`masiveUploadLineaOpexProv`) para persistir el lote de registros válidos.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-PRV-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 344 (Mant. Proveedor) | `MSG-MAS-PRV-002` | `empty($result['hasPermiso'])` en `C_mant` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX por Proveedor." |
| Usuario sin permiso DB 342 (Carga Masiva) | `MSG-MAS-PRV-003` | `empty($result['hasPermiso'])` en `C_carga_masiva` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login | "Acceso denegado: no cuenta con privilegios para la Carga Masiva de Línea OPEX Proveedor." |
| Identificador de asignación no recibido | `MSG-MAS-PRV-004` | `Hubo un error al recibir el id.` | GESTIÓN GETEC | Bloqueo de apertura de modal | "Hubo un error al recibir el id." |
| Transacción o acción operativa no válida | `MSG-MAS-PRV-005` | `tipo de transacción no válida.` | GESTIÓN GETEC | Rechazo de la solicitud y notificación | "tipo de transacción no válida." |
| Error al recuperar detalle de asignación | `MSG-MAS-PRV-006` | `error al traer la info de linea opex prov.` | SISTEMA / HUBLEAN | Notificación de fallo en consulta | "Hubo un error al traer la info de linea opex proveedor." |
| Falla transaccional al insertar asignación | `MSG-MAS-PRV-007` | `error al registrar la linea opex proveedor.` | SISTEMA / HUBLEAN | Rollback transaccional y alerta | "Hubo un error al registrar la linea opex proveedor." |
| Falla transaccional al actualizar asignación | `MSG-MAS-PRV-008` | `error al actualizar la linea opex proveedor.` | SISTEMA / HUBLEAN | Rollback transaccional y alerta | "Hubo un error al actualizar la linea opex proveedor." |
| Omisión de promotor en modal | `MSG-MAS-PRV-010` | Validación cliente `empty(idPromotor)` | GESTIÓN GETEC | Bloqueo de envío y notificación Toastr | "Debe Seleccionar el promotor." |
| Omisión de línea origen en modal | `MSG-MAS-PRV-011` | Validación cliente `empty(idLineaOpexFase)` | GESTIÓN GETEC | Bloqueo de envío y notificación Toastr | "Debe Seleccionar la linea opex fase origen." |
| Omisión de proveedor en modal | `MSG-MAS-PRV-012` | Validación cliente `empty(idEmpresaColab)` | GESTIÓN GETEC | Bloqueo de envío y notificación Toastr | "Debe Seleccionar el proveedor." |
| Omisión de línea proveedor en modal | `MSG-MAS-PRV-013` | Validación cliente `empty(idLineaOpexProv)` | GESTIÓN GETEC | Bloqueo de envío y notificación Toastr | "Debe Seleccionar la lina opex." |
| Archivo de carga masiva no seleccionado | `MSG-MAS-PRV-014` | `count($_FILES) == 0` | GESTIÓN GETEC | Bloqueo de procesamiento y advertencia | "Debe seleccionar un archivo para procesar data!!" |
| Archivo con extensión distinta a Excel | `MSG-MAS-PRV-015` | Validación MIME spreadsheet | GESTIÓN GETEC | Rechazo de subida | "Sólo puede subir archivos de tipo excel (.xls , .xlsx)!!" |
| Inconsistencias en filas del archivo Excel | `MSG-MAS-PRV-016` | Discrepancias detectadas en `tbObservacion` | GESTIÓN GETEC | Despliegue de grilla de observaciones | "LA COMBINATORIA INGRESADA YA EXISTE." / "EL PROVEEDOR INGRESADO NO ES VÁLIDO." |
| Carga masiva exitosa de lote | `MSG-MAS-PRV-017` | `$data['error'] == EXIT_SUCCESS` | GESTIÓN GETEC | Commit atómico y notificación | "CARGA MASIVA DE LINEA OPEX PROVEEDOR, EXITOSO." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Este mantenimiento gobierna exclusivamente las imputaciones de gasto operativo (**OPEX**). No admite la parametrización de elementos PEP ni estructuras WBS de inversión de capital. La cuádrupla configurada vincula al promotor institucional con las líneas de costo sobre las que se emitirán las órdenes de servicio.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco):** Para asignar una línea OPEX a un proveedor o autorizar la emisión de solicitudes de compra sobre ella, la Empresa Colaboradora debe contar con Contrato Marco vigente y activo. Al emitir cotizaciones OPEX, el motor financiero valida en tiempo real la disponibilidad de saldo en la línea del proveedor asignada (`lineaopex_proveedor`). Si el presupuesto es insuficiente, la solicitud es bloqueada o desviada a quiebre presupuestal OPEX.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan / Auditoría Inmutable):** Toda modificación a la matriz de asignación presupuestal, cambio de estado (activo/inactivo) o inserción masiva debe persistirse con trazabilidad inmutable registrando timestamp exacto y usuario responsable (`idPersonaSession`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Toda consulta y operación exige credenciales de sesión válidas y la posesión formal de los permisos RBAC correspondientes (`344` para gestión unitaria bajo módulo padre `319`, y `342` para importación masiva bajo módulo padre `54`).

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio y Filtrado Dinámico de Asignaciones OPEX por Proveedor
* **Propósito Operativo:** Permitir al analista financiero de GETEC auditar el catálogo vigente de asignaciones entre empresas colaboradoras y líneas presupuestarias de gasto operativo.
* **Criterios de Entrada (Filtros):** `inputLineaOpex` (código o descripción de línea proveedor, máx 9 caracteres).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar sesión activa y verificar posesión del Permiso DB ID `344` (`MSG-MAS-PRV-002`).
  * Ejecutar consulta relacional sobre `lineaopex_proveedor` vinculando `promotor`, `lineaopex` (origen), `empresacolab` y `lineaopex` (proveedor).
  * Evaluar el campo `estado`: si es `1`, desplegar etiqueta `ACTIVO`; caso contrario, desplegar `INACTIVO`.
  * Generar botones contextuales de edición con atributos `data-id` y `data-action`.
* **Resultado y Efecto de Negocio:** Despliegue de la grilla de asignaciones activas con capacidades de ordenamiento y filtrado.
* 📌 *Traza Legacy de Verificación:* `/getMantLineaOpexProveedor` y `/filtrarLineaOpexProveedor` en `C_mant_lineaopex_proveedor.php`.

#### Capacidad 2: Registro Unitario y Validación de Cuádrupla Contractual
* **Propósito Operativo:** Asociar formalmente una contrata homologada a una línea OPEX derivada de un promotor institucional.
* **Criterios de Entrada:** `idPromotor`, `idLineaOpexFase` (origen), `idEmpresaColab`, `idLineaOpexProv`, `flgAction = 1`.
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que ningún selector se encuentre vacío en cliente (`MSG-MAS-PRV-010` al `013`).
  * Verificar que la Empresa Colaboradora se encuentre en estado activo en `empresacolab` (`RN-MAS-022`).
  * Al seleccionar la contrata, consultar dinámicamente sus sub-líneas OPEX asociadas vía `/getComboLineaOpexProv`.
  * Iniciar transacción de base de datos (`trans_begin`).
  * Insertar registro en `lineaopex_proveedor` fijando estado inicial `1` (Activo).
  * Confirmar transacción (`trans_commit`) y registrar la traza de auditoría (`RN-GLO-001`).
* **Resultado y Efecto de Negocio:** Nueva asignación presupuestal disponible para respaldar solicitudes de compra OPEX de la contrata.
* 📌 *Traza Legacy de Verificación:* `/saveLineaOpexProveedor` en `C_mant_lineaopex_proveedor.php`.

#### Capacidad 3: Edición y Suspensión Lógica de Asignación Presupuestal (Soft Delete)
* **Propósito Operativo:** Modificar los parámetros de una asignación existente o suspender su vigencia temporal sin eliminar el historial de consumo.
* **Criterios de Entrada:** `id` de asignación, `flgAction = 2`, `estado` (`1: Activo`, `0: Inactivo`).
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar que el identificador corresponda a un registro existente (`MSG-MAS-PRV-004`).
  * Recuperar los datos actuales mediante `getInfoLineaOpexProv`.
  * Ejecutar actualización atómica en `lineaopex_proveedor`.
  * Prohibir la eliminación física de registros que posean consumo histórico (aplicar inactivación lógica / *Soft Delete*).
* **Resultado y Efecto de Negocio:** Actualización del estado operativo de la asignación en tiempo real, inhabilitando futuras compras si se suspende.
* 📌 *Traza Legacy de Verificación:* `/updateLineaOpexProveedor` en `C_mant_lineaopex_proveedor.php`.

#### Capacidad 4: Carga Batch, Validación de Catálogos y Procesamiento Masivo vía Excel
* **Propósito Operativo:** Procesar por lotes múltiples asignaciones de líneas OPEX por proveedor para el inicio de ejercicios fiscales o renegociaciones contractuales.
* **Criterios de Entrada:** Archivo binario Excel (`.xlsx`, `.xls`), descargado previamente mediante `/exportFmtLineaOpexProv`.
* **Lógica de Decisión y Reglas de Negocio:**
  * Validar permiso DB ID `342` (`MSG-MAS-PRV-003`).
  * Validar recepción de archivo multipart no vacío y formato válido (`MSG-MAS-PRV-014`, `015`).
  * Parsear filas y cotejar cada tupla contra las entidades maestras (`promotor`, `lineaopex`, `empresacolab`).
  * Generar grilla de pre-visualización (`tbObservacion`) clasificando filas válidas e inconsistencias detectadas (`LA COMBINATORIA INGRESADA YA EXISTE`, `EL PROVEEDOR INGRESADO NO ES VÁLIDO`).
  * Al confirmar la aprobación masiva (`masiveUploadLineaOpexProv`), persistir atómicamente el lote de asignaciones válidas en `lineaopex_proveedor` bajo transacción (`trans_begin` / `trans_commit`).
* **Resultado y Efecto de Negocio:** Lote de asignaciones OPEX incorporado de manera masiva y validado contra catálogos.
* 📌 *Traza Legacy de Verificación:* `/getCargaMasivaLineaOpexProveedor`, `procesarFileLineaOpexProv` y `masiveUploadLineaOpexProv` en `C_carga_masiva_lineaopex_proveedor.php`.

#### Capacidad 5: Gobernanza y Control Presupuestal Bloqueante en Emisión de Compras OPEX
* **Propósito Operativo:** Interceptar transacciones de compra en Más Despliegue para verificar la existencia de cupo en la línea OPEX del proveedor.
* **Criterios de Entrada:** `idEmpresaColab`, `idSubProyecto`, `idFase`, importe cotizado de Mano de Obra.
* **Lógica de Decisión y Reglas de Negocio:**
  * Verificar si la obra opera bajo presupuesto `OPEX` (`RN-MAS-010`).
  * Consultar `lineaopex_proveedor` para verificar que la contrata cuente con asignación activa (`estado = 1`).
  * Contrastar el importe cotizado contra el saldo disponible proyectado (`RN-MAS-022`).
  * Si la línea no existe o el saldo es insuficiente, denegar la emisión de la orden de compra o derivarla a la Bandeja de Quiebres OPEX (`/getBandejaQuiebreOpex`).
* **Resultado y Efecto de Negocio:** Blindaje financiero contra sobregiros y compras sin respaldo presupuestario.
* 📌 *Traza Legacy de Verificación:* Consultas cruzadas en `m_mant_lineaopex_proveedor` y circuitos consumidores en `C_consulta_solicitud_oc_bolsa` y `C_creacion_oc`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este módulo actúa como el guardián presupuestal para la contratación operativa de servicios:
1. **Emisión de Solicitudes de Orden de Compra OPEX:** Cuando un gestor tramita una solicitud de compra para una obra de Planta Interna o Despliegue financiada con fondos operativos, el motor de cotización audita la existencia de una línea en `lineaopex_proveedor` activa para dicha contrata. Si no existe asignación o el estado es inactivo, se bloquea la emisión de la orden de compra (`RN-MAS-022`).
2. **Atención Masiva OPEX de GETEC (`/upMasiOcMenOpex`):** Las imputaciones contractuales resueltas en este módulo son validadas por GETEC para autorizar la liquidación de las cestas y órdenes de servicio emitidas ante SAP ERP.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Asignación Unitaria Exitosa de Línea OPEX Proveedor (Happy Path):**
  * **Dado que** un analista de GETEC cuenta con sesión activa y permiso RBAC `344`,
  * **Cuando** accede a `/getMantLineaOpexProveedor`, abre el modal de nueva asignación, selecciona Promotor, Línea Origen, Proveedor y Línea Proveedor, y pulsa "Guardar",
  * **Entonces** el sistema persiste de forma transaccional el registro en `lineaopex_proveedor` con estado activo, cierra el modal y despliega la nueva fila en la grilla principal.

* **Escenario 2: Suspensión Lógica de una Asignación Presupuestal (Soft Delete):**
  * **Dado que** una asignación se encuentra en estado `ACTIVO`,
  * **Cuando** el analista pulsa el botón de edición de la fila, cambia el estado a `INACTIVO` y confirma la actualización,
  * **Entonces** el sistema actualiza `estado = 0` en base de datos sin borrar el registro físico, reflejando el estado inactivo en la grilla y bloqueando futuras órdenes de compra para esa contrata en dicha línea presupuestal.

* **Escenario 3: Pre-procesamiento de Archivo Excel en Carga Masiva con Inconsistencias:**
  * **Dado que** el analista sube un archivo Excel que contiene filas con combinatorias ya existentes o proveedores no válidos,
  * **Cuando** ejecuta el procesamiento masivo en `/getCargaMasivaLineaOpexProveedor`,
  * **Entonces** el sistema despliega la grilla `#tbObservacion` resaltando en fondo rosado las filas observadas con mensajes explicativos (`"LA COMBINATORIA INGRESADA YA EXISTE."`, `"EL PROVEEDOR INGRESADO NO ES VÁLIDO."`) y retiene la aprobación masiva hasta su subsanación (`MSG-MAS-PRV-016`).

* **Escenario 4: Bloqueo de Acceso por Ausencia de Permisos RBAC:**
  * **Dado que** un usuario autenticado carece del permiso DB `344`,
  * **Cuando** intenta acceder a `/getMantLineaOpexProveedor`,
  * **Entonces** el sistema bloquea el acceso y lo redirige a la pantalla de login (`MSG-MAS-PRV-002`).

### 6.4 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta Multicriterio y Filtrado Dinámico de Asignaciones OPEX por Proveedor** | `HU-MAS-080` | Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor | `presupuesto` | Consulta / Filtrado Multicriterio | `04_borradores/HU-MAS-080/` (`Draft`) |
| **Capacidad 2: Registro Unitario y Validación de Cuádrupla Contractual** | `HU-MAS-081` | Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor | `presupuesto` | Formulario Modal / Cascada Reactiva / Mutación Atómica | `04_borradores/HU-MAS-081/` (`Draft`) |
| **Capacidad 3: Edición y Suspensión Lógica de Asignación Presupuestal (Soft Delete)** | `HU-MAS-082` | Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor | `presupuesto` | Edición / Soft Delete / Integridad | `04_borradores/HU-MAS-082/` (`Draft`) |
| **Capacidad 4: Carga Batch, Validación de Catálogos y Procesamiento Masivo vía Excel** | `HU-MAS-083` | Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel | `presupuesto` | Ingesta Multipart / Pre-validación Batch / Transacción Masiva | `04_borradores/HU-MAS-083/` (`Draft`) |

