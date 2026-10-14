---
id: FL-FIJ-RT-GETSOLICITUDVR
route: getSolicitudVR
permission_db_id: 125
module_id: 2
name: Solicitud de Gestión VR (Vales de Reserva)
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
controller_target: cf_liquidacion/C_solicitud_Vr
controller_file: C_solicitud_Vr.php
primary_view: vf_liquidacion/v_solicitud_Vr
child_stories:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
  - "HU-FIJ-221"
participants:
  - Gestor de Obra / Supervisor EECC
  - Validador Logístico VR
  - HubLean Core Engine (Spring Boot 3 / API Gateway)
  - Repositorio Aurora PostgreSQL / MySQL PlanObra
---

# Flujo Oficial de Proceso: Solicitud de Gestión VR (Vales de Reserva)

> **Código de Flujo:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Ruta Canónica de Entrada:** `/getSolicitudVR`  
> **Controlador PHP Legacy:** `controllers/cf_liquidacion/C_solicitud_Vr.php`  
> **Vista Principal:** `views/vf_liquidacion/v_solicitud_Vr.php`  
> **Script JS Asociado:** `solicitud_Vr.js` *(Cargado en vista)*  
> **Permiso DB Vinculado:** `125` (`ID_PERMISO_HIJO_SOLICITUD_VR`, Padre: `229 - Gestion VR`)  
> **Dominio Arquitectónico:** Fija (`fija`)  
> **Certeza Empírica:** 100% verificado contra código fuente físico, traza RAG `trace_getSolicitudVR.md` y base de datos operacional.

---

## 1. Identificación y Control de Accesos

### 1.1 Resumen Ejecutivo y Propósito
El módulo de **Solicitud de Gestión VR (Vales de Reserva)** establece la especificación operacional para la creación, ajuste de metrados y emisión formal de solicitudes de materiales complementarios o devoluciones sobre proyectos de red fija. Los gestores de obra y contratistas (EECC) introducen el código de Itemplan, seleccionan la Orden de Trabajo (PTR/PO) asociada y evalúan el kit de materiales autorizado por estación. El sistema valida la no coexistencia de solicitudes pendientes de validación, verifica el estado del expediente técnico y permite dos modalidades de ingreso: manual por grilla dinámica o carga masiva estructurada mediante archivo de texto tabulado (Bloc de Notas / Excel SAP), registrando las transacciones en `solicitud_vale_reserva` con código unívoco correlativo.

### 1.2 Actores y Matriz de Roles (RBAC)
| Actor / Rol | Ámbito de Intervención | Responsabilidades y Permisos |
|---|---|---|
| **Gestor de Obra / Supervisor EECC** | Operador Principal | Ingresa el Itemplan, selecciona la PTR/PO, ajusta cantidades de materiales requeridos o sobrantes, o sube archivo masivo de suministros. |
| **Validador Logístico VR** | Fiscalizador | Recibe las solicitudes generadas para su posterior auditoría en la bandeja de atención de solicitudes VR (`/getBandejaAtencionSolicitud`). |
| **HubLean Core Engine** | Orquestador Backend | Controla la autenticación con Permiso DB `125`, valida bloqueos por solicitudes pendientes, calcula expedientes activos y comisiones por estación, y gestiona la persistencia atómica. |
| **Repositorio Transaccional** | Capa de Persistencia | Almacena y procesa inserciones en batch en `solicitud_vale_reserva`, actualiza `kit_material` y muta `web_unificada_det`. |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** Sesión activa en HubLean / Plan Obra con token JWT vigente y claims del dominio `FIJA`.
2. **Permiso de Seguridad RBAC:** Asignación obligatoria del Permiso DB `125` (`ID_PERMISO_HIJO_SOLICITUD_VR`). Usuarios sin permiso son redirigidos a la pantalla de login.
3. **Inexistencia de Solicitudes Pendientes:** El Itemplan ingresado no debe registrar solicitudes de Vale de Reserva en estado pendiente de validación (`flg_estado IS NULL` en `solicitud_vale_reserva`).
4. **Estado de Estación No Liquidada:** La estación técnica asociada a la PTR no debe encontrarse al 100% de liquidación en `itemplanestacionavance` para permitir nuevas solicitudes de materiales.
5. **Estado de Obra Elegible:** La obra vinculada debe encontrarse en estado operativo permisivo (`idEstadoPlan IN (3: En Obra, 4: Pre Liquidado, 5: Trunco, 6: Cancelado, 9: Terminado, 10: Diseño Parcial, 11: Aprobado)`).

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
La solicitud de materiales por Vale de Reserva impacta sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido y empalmes) |
| 06 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 07 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 08 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 09 | `INST. TROBA` | Instalación de Trobadas HFC |
| 10 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 11 | `PIN` | Planta Interna (Salas MDF / Core) |
| 12 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 13 | `UM` | Última Milla de cliente final |
| 14 | `AT. CLIENTE` | Atención técnica y acometida |
| 15 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 16 | `FO_DIST` | Fibra Óptica Distribuidora |
| 17 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 19 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 20 | `LICENCIA` | Gestiones municipales y permisos viales |
| 21 | `ADICIONALES_EXTRA` | Obras complementarias no estandarizadas |
| 22 | `MANTENIMIENTO` | Mantenimiento preventivo y correctivo |
| 23 | `RUTA COAX` | Canalización y tendido coaxial |
| 24 | `TRANSPORTE` | Enlaces de alta capacidad / Backhaul |
| 25 | `POSTE` | Izado y mantenimiento de posteado |
| 26 | `INFRAESTRUCTURA` | Obras civiles, cámaras y canalizaciones |
| 27 | `SIN TAPA` | Regularización de buzones sin tapa |
| 28 | `TAPA DAÑADA` | Sustitución de tapas de buzón deterioradas |

### 2.3 Catálogo de Componentes UI y Modales Físicos
| Selector / Componente UI | Tipo de Control | Comportamiento y Origen de Datos |
|---|---|---|
| `#inputItemplan` | Input Text (maxlength 13) | Captura del código Itemplan. Al tipear (`onkeyup`), invoca la función JS `getComboPtr()`. |
| `#contCmbPtr` | Dropdown Select2 (`onchange`) | Selector dinámico poblado con las PTRs asociadas al Itemplan. Ejecuta `getVr()`. |
| `#contVr` | Input Text | Despliega el código del Vale de Reserva asociado a la PTR. |
| `#contEmpresaColab` | Input Text (Disabled) | Muestra la EECC asignada a la orden de trabajo. |
| `#contJefatura` | Input Text (Disabled) | Muestra la Jefatura zonal responsable. |
| `#contCentro` | Input Text (Disabled) | Muestra el código de Centro logístico SAP. |
| `#contAlmacen` | Input Text (Disabled) | Muestra el código de Almacén logístico SAP. |
| `#cardKit` | Contenedor Tarjeta UI | Sección colapsable que aloja `#contTablaKit` con la grilla de materiales evaluados. |
| `#data-table` | Grilla Dinámica DataTable | Tabla de materiales con cantidades vigentes, combos de tipo de solicitud y nuevos metrados. |
| `#modalAlertaAceptacion` | Modal Diálogo Emergente | Ventana de confirmación previa al guardado formal del formulario (`#btnAceptarFormulario`). |
| `#modalKitMaterial` | Modal Diálogo Emergente | Ventana emergente con el catálogo de materiales adicionales disponibles para agregar al kit. |
| `#modalFormatoBloc` | Modal Diálogo Emergente | Ventana de auditoría previa para archivos de texto/tabulación cargados vía Dropzone. |
| `#modalCodigoSolicitud` | Modal Diálogo Emergente | Despliega el código transaccional generado (`#codigo`) tras la persistencia exitosa. |

#### Tipos de Solicitud de Material VR
| ID Tipo Solicitud | Denominación del Tipo | Significado Operativo |
|:---:|:---|:---|
| `1` | `ADICIONAL` | Requerimiento de mayor cantidad de material para cubrir avance de obra. |
| `2` | `DEVOLUCION` | Reintegro de material sobrante o no utilizado a almacén central. |
| `4` | `REASIGNACION` | Transferencia o ajuste entre órdenes de trabajo autorizadas. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Registro Manual y Configuración de Kit
1. **Paso 1 (Acceso e Inicialización de la Consola):** El usuario ingresa a `/getSolicitudVR`. El backend valida la sesión activa (`usernameSession`) y el Permiso DB `125`. Si no cuenta con autorización, es redirigido a `/login`.
2. **Paso 2 (Ingreso de Itemplan y Búsqueda de PTRs):** El operador digita el Itemplan en `#inputItemplan`. El evento `onkeyup` ejecuta `getComboPtr()`, enviando una petición AJAX POST hacia `/getComboPtr`.
3. **Paso 3 (Validación de No Concurrencia de Solicitudes):** El backend ejecuta `m_solicitud_Vr::getCountPendienteValidVr($itemplan)`. Si detecta solicitudes pendientes de validación, interrumpe el flujo y arroja `MSG-FIJ-641`. De ser conforme, consulta las órdenes en `m_utils::getPtrByItemplanPqt` (si es paquetizado) o `m_utils::getPtrByItemplan` y puebla el selector `#contCmbPtr` con las estaciones técnicas asociadas.
4. **Paso 4 (Selección de PTR y Extracción de Datos SAP):** Al seleccionar una orden en `#contCmbPtr`, el evento `onchange` invoca `getVr()`. Se extraen automáticamente la Jefatura, EECC, Centro y Almacén SAP, desplegando el código VR en `#contVr`.
5. **Paso 5 (Construcción Dinámica de Grilla de Materiales):** El método `tablakit` evalúa si el expediente técnico se encuentra activo (`getCounExpedienteItemplanByItem`) y si la estación cuenta con avance menor al 100%. Genera `#data-table` dentro de `#cardKit` mostrando las cantidades de obra (`cantidadIngreso`) y los inputs para captura de cantidades solicitadas (`inputCantidad_X`).
6. **Paso 6 (Inclusión de Nuevos Materiales de Kit):** Si el operador requiere partidas no contempladas inicialmente en la PO, pulsa el botón *"Nuevo Material"*, abriendo `#modalKitMaterial`. La función `getKitMaterial()` consulta `m_solicitud_Vr::getKitMaterialSolicitud` y permite incorporar nuevos ítems al formulario.
7. **Paso 7 (Confirmación y Persistencia Transaccional):** El operador presiona el botón Aceptar en el pie de página. Se despliega `#modalAlertaAceptacion`. Tras la confirmación, la función JS `insertSolicitudKit()` envía la petición POST a `/insertSolicitudKit`. El backend genera un código único correlativo (`getCodigoSolicitudVr()`), ejecuta la inserción en batch en `solicitud_vale_reserva`, abre `#modalCodigoSolicitud` mostrando el código generado y limpia el formulario.

### 3.2 Operativa en Modalidad Carga Masiva por Archivo Estructurado (Bloc de Notas / Excel)
1. **Paso 1 (Activación de Contenedor de Carga):** Al habilitarse la opción de subida masiva (`#subirExcel`), el usuario puede descargar la plantilla oficial (`formato_VR.xlsx`) o preparar un archivo tabulado `.txt`.
2. **Paso 2 (Arrastre y Carga vía Dropzone):** El operador arrastra el archivo al componente `#dropzone1`.
3. **Paso 3 (Inspección y Pre-Auditoría):** Al presionar *"Bloc Notas"*, se despliega `#modalFormatoBloc`, ejecutando la validación del formato en pantalla (verificando que no existan filas en blanco, columnas incorrectas o inconsistencias de tipos de solicitud mediante colores verde, rojo y amarillo).
4. **Paso 4 (Procesamiento en Servidor):** El formulario envía el archivo mediante multipart/form-data hacia el endpoint `/insertSap`. El backend lee línea por línea el archivo tabulado:
   - Valida que la columna tipo de solicitud sea 1, 2 o 4 (`MSG-FIJ-644`).
   - Si es Devolución (tipo 2), valida que la PTR se encuentre en estados autorizados (`05`, `052`, `004`, `041`, `04`) arrojando `MSG-FIJ-645` si no cumple.
5. **Paso 5 (Persistencia Batch):** Se genera el código correlativo de solicitud, se insertan los registros en `solicitud_vale_reserva` mediante `insert_batch`, se actualiza el Vale de Reserva en `web_unificada_det` y se retorna el código generado al operador.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_filtro ["1. Búsqueda y Validación de Itemplan y PTR"]
        A(["🟢 Inicio: Acceso a /getSolicitudVR"]) --> val_rbac{"¿Cuenta con Permiso DB 125?"}
        val_rbac -- "No" --> blk_auth["🔴 Bloqueo: Redirección a Login"]
        val_rbac -- "Sí" --> load_view["📋 Renderizar Consola de Solicitud VR"]
        load_view --> input_item["🔢 Ingreso de Itemplan (#inputItemplan)"]
        input_item --> call_combo["📡 Petición AJAX POST /getComboPtr"]
        call_combo --> check_pending{"¿Registra Solicitudes Pendientes de Validación?"}
        check_pending -- "Sí" --> err_pending["⚠️ Alerta Bloqueante: Solicitud Pendiente en Bandeja (MSG-FIJ-641)"]
        err_pending --> load_view
        check_pending -- "No" --> populate_ptr["📋 Cargar Selector #contCmbPtr con PTRs y Estaciones"]
        populate_ptr --> select_ptr["👉 Selección de PTR / Orden de Trabajo"]
        select_ptr --> call_vr["📡 Petición AJAX POST /getVR"]
        call_vr --> fill_sap["🏢 Poblar Jefatura, EECC, Centro, Almacén y Código VR"]
    end

    subgraph sub_modalidad ["2. Selección de Modalidad de Captura"]
        fill_sap --> choose_mode{"¿Modalidad de Ingreso de Materiales?"}
        
        choose_mode -- "Registro Manual por Grilla" --> render_kit["📊 Desplegar Grilla Dinámica de Materiales (#cardKit)"]
        render_kit --> opt_new_mat{"¿Requiere Materiales Adicionales de Kit?"}
        opt_new_mat -- "Sí" --> open_kit_modal["🪟 Abrir Modal #modalKitMaterial (getKitMaterial)"]
        open_kit_modal --> select_kit_items["✏️ Seleccionar Partidas e Inyectar a Grilla"]
        select_kit_items --> fill_quantities["📝 Ingresar Cantidades Solicitadas y Tipos"]
        opt_new_mat -- "No" --> fill_quantities
        fill_quantities --> click_accept["⚡ Clic en Botón Aceptar Formulario"]
        click_accept --> confirm_save["❓ Modal de Confirmación #modalAlertaAceptacion"]
        confirm_save -- "Cancelar" --> render_kit
        confirm_save -- "Confirmar" --> call_insert_kit["💾 Transmitir POST /insertSolicitudKit"]

        choose_mode -- "Carga Masiva Archivo" --> drop_file["📂 Carga de Archivo Tabulado en #dropzone1"]
        drop_file --> audit_bloc["👀 Inspección Previa en Modal #modalFormatoBloc"]
        audit_bloc --> submit_sap["💾 Transmitir Archivo POST /insertSap"]
        submit_sap --> val_file{"¿Formato y Estados Válidos?"}
        val_file -- "Inválido" --> err_file["🔴 Error en Archivo (MSG-FIJ-644 / 645)"]
        err_file --> drop_file
        val_file -- "Válido" --> persist_batch["💾 Inserción Batch en solicitud_vale_reserva"]
    end

    call_insert_kit --> gen_code["🔢 Generar Código Correlativo de Solicitud (getCodigoSolicitudVr)"]
    persist_batch --> gen_code
    gen_code --> show_code_modal["🪟 Desplegar Modal #modalCodigoSolicitud con Código Generado"]
    show_code_modal --> end_flow(["🔴 Fin: Solicitud de Material VR Registrada Satisfactoriamente"])
    blk_auth --> end_flow
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Obra / EECC
    participant UI as Consola Web (/getSolicitudVR)
    participant Ctrl as Controlador Backend (C_solicitud_Vr)
    participant Model as Modelo Solicitud (m_solicitud_Vr)
    participant Utils as Modelo Utilidades (m_utils)
    participant DB as Repositorio BD (MySQL / Aurora)

    Operador->>UI: 1. Navega hacia /getSolicitudVR
    UI->>Ctrl: 2. GET index()
    Ctrl->>Ctrl: 3. Validar sesión activa y Permiso DB 125
    Ctrl-->>UI: 4. Desplegar vista v_solicitud_Vr con inputs limpios

    Operador->>UI: 5. Digita Itemplan en #inputItemplan
    UI->>Ctrl: 6. POST /getComboPtr (itemplan)
    Ctrl->>Model: 7. getCountPendienteValidVr(itemplan)
    Model->>DB: 8. SELECT COUNT(1) WHERE flg_estado IS NULL
    DB-->>Model: 9. Retornar conteo pendientes
    alt Registra Solicitudes Pendientes
        Ctrl-->>UI: Retornar error 'TIENE SOLICITUD PENDIENTE DE VALIDACIÓN' (MSG-FIJ-641)
    else Sin Solicitudes Pendientes
        Ctrl->>Utils: 10. getPtrByItemplan / getPtrByItemplanPqt
        Utils->>DB: 11. Consultar PTRs y datos de almacén/centro SAP
        DB-->>Utils: 12. Retornar dataset de órdenes
        Ctrl-->>UI: 13. Retornar opciones de selector #contCmbPtr
    end

    Operador->>UI: 14. Selecciona PTR en el combo
    UI->>Ctrl: 15. POST /getVR (ptr, itemplan, idEstacion)
    Ctrl->>Utils: 16. getMaterialByPo(ptr, itemplan, idEstacion)
    Utils->>DB: 17. Consultar detalle de partidas y kit
    DB-->>Utils: 18. Retornar materiales
    Ctrl->>Ctrl: 19. Generar tabla HTML de materiales (tablakit)
    Ctrl-->>UI: 20. Desplegar #cardKit y grilla #data-table

    Operador->>UI: 21. Ajusta cantidades requeridas y pulsa Aceptar
    UI->>UI: 22. Desplegar modal #modalAlertaAceptacion
    Operador->>UI: 23. Confirma operación
    UI->>Ctrl: 24. POST /insertSolicitudKit (arrayDataKitInsert)
    Ctrl->>Model: 25. getCodigoSolicitudVr()
    Model->>DB: 26. SELECT MAX(codigo)+1
    DB-->>Model: 27. Retornar nuevo código correlativo
    Ctrl->>Model: 28. insertSolicitudKit(arrayNew, arrayPlanObraPoCantFin, codigo)
    Model->>DB: 29. INSERT BATCH en solicitud_vale_reserva
    DB-->>Model: 30. Confirmación de inserción
    Ctrl-->>UI: 31. Respuesta JSON (codigoSolicitud)
    UI->>UI: 32. Desplegar modal #modalCodigoSolicitud y limpiar formulario
```

---

## 5. Trazabilidad E2E y Contratos de Integración

### 5.1 Endpoints Backend Analizados y Especificación de Contratos
| Ruta HTTP (`routes.php`) | Verbo | Método Controlador | Parámetros de Entrada | Formato de Salida | Propósito Operacional |
|---|:---:|---|---|:---:|---|
| `/getSolicitudVR` | `GET` | `index()` | Variables de sesión (`usernameSession`, `permisosArbol`) | `HTML` | Carga inicial de la consola, validación de Permiso DB 125 y renderizado de la interfaz. |
| `/getComboPtr` | `POST` | `getComboPtr()` | `itemplan` | `JSON` | Valida solicitudes pendientes y retorna opciones HTML de PTRs con datos de Jefatura y Almacén. |
| `/getVR` | `POST` | `getVr()` | `itemplan`, `ptr`, `idEstacion` | `JSON` | Extrae el código VR de la PTR y construye la tabla de materiales asociados a la estación. |
| `/getKitMaterial` | `POST` | `getKitMaterial()` | `itemplan`, `po`, `idEstacion` | `JSON` | Obtiene los materiales del kit autorizados para la estación no contemplados en la PO inicial. |
| `/insertSolicitudKit` | `POST` | `insertSolicitudKit()` | `arrayDataKitInsert` (JSON con PTR, material, cantidades, tipo) | `JSON` | Genera código correlativo e inserta las partidas de materiales solicitadas en base de datos. |
| `/insertSap` | `POST` | `insertSap()` | `itemplan`, `ptr`, `idJefaturaSap`, `idEmpresaColab`, `valeReserva`, `ptr_estado`, `FILE:file` | `JSON` | Procesa la carga masiva por archivo tabulado, valida columnas y persiste la solicitud. |

### 5.2 Modelos SQL Invocados y Análisis de Persistencia
- **`m_solicitud_Vr::getCountPendienteValidVr`:** Consulta de bloqueo en `solicitud_vale_reserva` verificando si existen registros activos con `flg_estado IS NULL`.
- **`m_solicitud_Vr::getCodigoSolicitudVr`:** Genera un correlativo transaccional mediante `CONCAT(YEAR(NOW()), ...)` o incrementando el valor máximo registrado.
- **`m_solicitud_Vr::insertSolicitudKit`:** Inserción en lote mediante `insert_batch` en `solicitud_vale_reserva` de las partidas seleccionadas.
- **`m_solicitud_Vr::getKitMaterialSolicitud`:** Cruza `kit_material`, `material` y `planobra` para identificar partidas de kit aún no asociadas a la orden.
- **Tablas de Lectura:** `estacion`, `itemplan_expediente`, `itemplanestacionavance`, `jefatura_sap`, `jefatura_sap_x_empresacolab`, `kit_material`, `material`, `pan_planobra_hijo`, `planobra`, `planobra_po`, `planobra_po_detalle`, `solicitud_vale_reserva`, `subproyecto`, `web_unificada`, `web_unificada_det`.
- **Tablas de Escritura:** `solicitud_vale_reserva` (INSERT batch), `kit_material` (UPDATE), `web_unificada_det` (UPDATE).

---

## 6. Matriz de Excepciones y Mensajes de Negocio

La siguiente matriz documenta las validaciones, códigos de excepción y mensajes formales del sistema alineados a la Fuente Única de Verdad (SSOT):

| Código Formal SSOT | Escenario de Disparo / Causa de Falla | Severidad | Comportamiento del Sistema y Mensaje al Usuario |
|---|---|:---:|---|
| `MSG-FIJ-641` | El Itemplan ingresado cuenta con solicitudes previas sin validar. | Bloqueante | Interrupción de búsqueda y alerta: *"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN BANDEJA SOLICITUD VALE RESERVA"*. |
| `MSG-FIJ-642` | La estación técnica asociada a la PTR se encuentra liquidada al 100%. | Advertencia | Bloqueo de adición de materiales: *"La estación no debe estar liquidada (100%), para generar una solicitud de vr"*. |
| `MSG-FIJ-643` | Falla en generación de código correlativo de solicitud en base de datos. | Error | Notificación técnica: *"Error código vr comunicarse con el programador"*. |
| `MSG-FIJ-644` | El archivo masivo contiene tipos de solicitud no reconocidos (distintos a 1, 2, 4). | Error | Cancelación de procesamiento: *"La columna tipo de solicitud no tiene el formato correcto"*. |
| `MSG-FIJ-645` | Solicitud de Devolución (tipo 2) sobre PTR que no se encuentra en estado 05, 052 o 004. | Bloqueante | Notificación de regla de negocio: *"Error al subir el documento, la devolución solo se permite por ptr en estado 05, 052 o 004"*. |
| `MSG-FIJ-646` | Registro exitoso de la solicitud manual o por carga masiva. | Informativa | Despliegue de modal emergente `#modalCodigoSolicitud` presentando el código formal de seguimiento generado. |

---

## 7. Reglas de Negocio Aplicables

| Identificador RN | Título de la Regla | Dominio | Descripción Normativa de Negocio |
|---|---|:---:|---|
| `RN-GLO-001` | Control de Sesión y Autenticación Centralizada | Transversal | El ingreso a la gestión de solicitudes exige sesión activa autenticada en el portal. |
| `RN-GLO-002` | Autorización Basada en Roles (RBAC) | Transversal | El acceso a este módulo requiere estrictamente la asignación del Permiso DB `125` en el perfil del usuario. |
| `RN-FIJ-032` | No Concurrencia de Solicitudes VR sin Atender | Fija | No se permite registrar una nueva solicitud de Vale de Reserva sobre un Itemplan que registre solicitudes previas pendientes de validación por logística. |
| `RN-FIJ-033` | Restricción de Solicitud sobre Estaciones Liquidadas | Fija | No se admiten solicitudes de materiales sobre estaciones cuyo porcentaje de avance físico se encuentre al 100% en `itemplanestacionavance`. |
| `RN-FIJ-034` | Validación de Estados de PTR para Devolución de Material | Fija | Las solicitudes de devolución de materiales (tipo 2) solo son elegibles sobre órdenes de trabajo en estados de liquidación autorizados (`05`, `052`, `004`, `041`, `04`). |
| `RN-FIJ-035` | Generación de Código Correlativo Único de Solicitud | Fija | Toda solicitud confirmada debe generar un código correlativo único anual para auditoría transversal entre la bandeja de atención y los robots RPA. |

---

## 8. Desacoplamiento INVEST en Microhistorias Atómicas

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Búsqueda y Validación de Órdenes de Trabajo por Itemplan [HU-FIJ-219]
* **Propósito Operativo:** Permitir la exploración de órdenes de trabajo asociadas a un Itemplan, validando la inexistencia de solicitudes pendientes y precargando los atributos logísticos SAP (Jefatura, Almacén, Centro, Vale de Reserva).
* **Criterios de Entrada:** Código único de Itemplan ingresado en `#inputItemplan`.
* **Lógica de Decisión:** Validar sesión RBAC 125. Consultar `m_solicitud_Vr::getCountPendienteValidVr`; si es mayor a cero, bloquear con alerta `MSG-FIJ-641`. Si es cero, resolver PTRs paquetizadas o estándar y desplegar en `#contCmbPtr` (`RN-FIJ-032`).
* **Resultado y Efecto:** Poblado del combo de PTRs y precarga de los atributos logísticos SAP en los inputs informativos.
* 📌 *Traza Legacy:* Endpoints GET `/getSolicitudVR` (`index()`) y POST `/getComboPtr` (`getComboPtr()`) en `C_solicitud_Vr.php`.

#### Capacidad 2: Registro Manual y Ajuste de Materiales con Inclusión de Kit [HU-FIJ-220]
* **Propósito Operativo:** Habilitar al gestor para ajustar cantidades requeridas o sobrantes de materiales en la grilla dinámica, incorporar nuevos suministros autorizados del kit e ingresar la solicitud formal.
* **Criterios de Entrada:** Selección de PTR en `#contCmbPtr`, partidas ajustadas en `#data-table` o ítems seleccionados en `#modalKitMaterial`.
* **Lógica de Decisión:** Invocar `getVr()` y `tablakit` para desplegar la grilla. Verificar avance de estación menor a 100% (`RN-FIJ-033`). Al pulsar Aceptar, validar confirmación en `#modalAlertaAceptacion`, invocar `insertSolicitudKit`, asignar correlativo unívoco (`getCodigoSolicitudVr()`) e insertar en batch en `solicitud_vale_reserva` (`RN-FIJ-035`).
* **Resultado y Efecto:** Solicitud persistida, código generado desplegado en `#modalCodigoSolicitud` y limpieza de pantalla.
* 📌 *Traza Legacy:* Endpoints POST `/getVR`, `/getKitMaterial` e `/insertSolicitudKit` en `C_solicitud_Vr.php`.

#### Capacidad 3: Carga Masiva y Validación Estructurada de Materiales por Archivo [HU-FIJ-221]
* **Propósito Operativo:** Permitir la carga de solicitudes masivas mediante archivos de texto tabulado o Excel SAP vía Dropzone con validación previa de columnas y estados.
* **Criterios de Entrada:** Archivo cargado en `#dropzone1` y parámetros de cabecera (`itemplan`, `ptr`, `idJefaturaSap`, `idEmpresaColab`, `valeReserva`).
* **Lógica de Decisión:** Validar que el archivo contenga columnas válidas (tipo de solicitud 1, 2, 4) (`MSG-FIJ-644`). Si es devolución (tipo 2), validar estado de PTR en 05, 052 o 004 (`MSG-FIJ-645`, `RN-FIJ-034`). Generar código correlativo y persistir mediante `insert_batch`.
* **Resultado y Efecto:** Partidas de materiales registradas en bloque y código transaccional retornado al operador.
* 📌 *Traza Legacy:* Endpoint POST `/insertSap` y método de previsualización `tablaBlocNotas` en `C_solicitud_Vr.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Atención de Solicitudes VR (`/getBandejaAtencionSolicitud`):** Recibe las solicitudes en estado `PENDIENTE` para su evaluación por analistas de logística.
2. **Robots RPA de Materiales:** Procesan las solicitudes validadas para despachar transacciones de reserva o devolución en SAP R/3.
3. **Control de Liquidación de Obra:** Actualiza las cantidades finales autorizadas para contrastar con las valorizaciones de la contrata.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Validación y Carga de PTRs sin Solicitudes Pendientes (Happy Path)**
  * **Dado que** el Gestor de Obra ingresa a `/getSolicitudVR` con Permiso DB 125,
  * **Cuando** digita un Itemplan válido que no tiene solicitudes pendientes en base de datos,
  * **Entonces** el sistema puebla el selector `#contCmbPtr` con las órdenes de trabajo disponibles y muestra la EECC y Jefatura correspondientes.

* **Escenario 2: Bloqueo por Solicitud Previa sin Validar (Excepción)**
  * **Dado que** el operador ingresa un Itemplan en `#inputItemplan`,
  * **Cuando** el backend detecta registros activos con `flg_estado IS NULL`,
  * **Entonces** el sistema interrumpe la carga emitiendo el mensaje `MSG-FIJ-641`: *"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN BANDEJA SOLICITUD VALE RESERVA"*, bloqueando el registro concurrente.

* **Escenario 3: Registro Exitoso de Solicitud Manual con Asignación de Código**
  * **Dado que** el usuario ha ajustado las cantidades de materiales en la grilla y confirmado `#modalAlertaAceptacion`,
  * **Cuando** se ejecuta la llamada a `/insertSolicitudKit`,
  * **Entonces** el sistema genera un código transaccional unívoco, inserta las partidas en `solicitud_vale_reserva` y despliega la modal `#modalCodigoSolicitud` con el código para seguimiento.

---

## 9. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del borrador del flujo de solicitud de gestión VR. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: inclusión de las 28 Estaciones Técnicas, desglose de modalidades 3.1 y 3.2, estandarización de códigos de excepción SSOT (`MSG-FIJ-641` a `646`), reglas de negocio `RN-FIJ-032` a `035`, y desacoplamiento INVEST en microhistorias `HU-FIJ-219`, `HU-FIJ-220` y `HU-FIJ-221`. |
