---
flow_id: "FL-FIJ-RT-LIQUI"
name: "Bandeja de Aprobación PO y Asignación de Vale de Reserva"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-229"
  child_stories:
    - "HU-FIJ-211"
    - "HU-FIJ-212"
    - "HU-FIJ-213"
    - "HU-FIJ-214"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories: []
legacy_trace:
  route: "liqui"
  permission_db_id: 11
  controller: "controllers/cf_liquidacion/C_liquidacion.php"
  view: "views/vf_liquidacion/v_liquidacion.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-024"
  - "RN-FIJ-025"
---

# Bandeja de Aprobación PO y Asignación de Vale de Reserva (`/liqui`)

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUI`  
> **Propósito Operativo:** Administrar la evaluación, aprobación técnica y asignación de Vale de Reserva (VR) o Grafo de 7 dígitos sobre Órdenes de Pedido (PO) de Mano de Obra (MO) y Materiales (MAT) para obras de Planta Externa e Interna, ejecutando la transición de estados de obra, la orquestación asíncrona hacia los sistemas externos SIOM y SISEGO, y la exportación de vales de materiales en Excel.  
> **Ruta Legacy de Acceso:** `liqui` (Permiso DB: `11` - ID_PERMISO_HIJO_BANDEJA_APROB / Bandeja Aprobación PO / VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo **Bandeja de Aprobación PO / Liquidación** constituye la consola central de certificación técnica y financiera del despliegue en Red Fija. Permite a los gestores y validadores autorizados:

1. **Monitoreo y Filtrado Integral:** Explorar y filtrar la grilla interactiva de POs en estado pendiente (`1` o `2`), aplicando filtros combinados por Subproyecto, Empresa Colaboradora (EECC), Zonal, Fase anual, Estado, Mes/Año previsto de ejecución y Área (`MO` / `MAT`).
2. **Asignación de Vale de Reserva (VR):** Asignar mediante modales asistidos (`#modalVR` para flujo estándar y `#modalEjecutarVR` para flujo alterno v2) el código de Vale de Reserva de exactamente 7 dígitos numéricos a la PO seleccionada.
3. **Transición Atómica de Estados:** Transicionar el estado de la PO a `APROBADO (3)`, avanzar el Itemplan en `planobra` al estado `EN OBRA (4)` o `DISEÑO PARCIAL (10)` e insertar la bitácora de auditoría en `log_planobra_po`.
4. **Orquestación e Integración SIOM / SISEGO:** Despachar automáticamente la Orden de Servicio (OS) a la API de SIOM (`sendDataToSiom`) y emitir la notificación de diseño a SISEGO (`recibir_dis`).
5. **Exportación de Materiales:** Generar y descargar el reporte consolidado en Excel del Vale de Datos de materiales vinculados a la PO aprobada.

### 1.2 Alcance Funcional
Aplica a los **Validadores de Liquidación**, **Analistas de Control Presupuestal GETEC**, **Gestores de Obra Integratel** y contratistas de Red Fija. Inicia con la consulta de la bandeja `/liqui`, comprende la asignación y validación estricta de unicidad del Vale de Reserva y culmina con la persistencia en base de datos, la auditoría transaccional y el tramado asíncrono hacia SIOM y SISEGO.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane

#### 1.3.1 Matriz RACI por Fase Operativa
| Fase Operativa del Proceso | Validador Liquidación | Gestor GETEC | Jefe Obra EECC | Administrador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **Fase 1: Acceso y Validación de Permisos** | **A / R** | I | - | C | **S** (Control de Acceso) |
| **Fase 2: Filtrado Multidimensional de POs** | **R** | I | - | - | **A** (Consulta BD) |
| **Fase 3: Asignación de Vale de Reserva (VR)** | **A / R** | C | I | - | **S** (Validación Máscara 7d) |
| **Fase 4: Transacción y Cambio de Estado de Obra** | I | **A** | - | - | **R** (Operación Transaccional Segura) |
| **Fase 5: Despacho a SIOM y SISEGO** | I | I | **R** | - | **A** (Orquestación HTTP PUT) |
| **Fase 6: Exportación de Vale de Materiales** | **R** | I | I | - | **S** (Generación Excel) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
|---|---|:---:|:---:|---|
| `sub_validador` | Validador Liquidación | `ID: 11 - BANDEJA APROB` | **A / R** | `fija:po:approve`, `fija:vr:assign` |
| `sub_getec` | Gestor GETEC | `ID: 97 - GESTOR GETEC` | **A / C** | `fija:presupuesto:read`, `fija:pep:validate` |
| `sub_eecc` | Jefe de Obra EECC | `ID: 91 - JEFE DE OBRA EECC` | **R / I** | `fija:po:view_assigned` |
| `sub_admin` | Administrador | `ID: 1 - ADMINISTRADOR` | **C** | `fija:system:audit` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** Sesión activa en HubLean / Plan Obra con token JWT vigente y claims del dominio `FIJA`.
2. **Permiso de Seguridad RBAC:** Asignación obligatoria del Permiso DB `11` (`ID_PERMISO_HIJO_BANDEJA_APROB`). Usuarios no autorizados son redirigidos a la pantalla de login.
3. **Estado de PO Elegible:** La orden de pedido debe encontrarse en estado `PENDIENTE (1)` o `EN PROCESO (2)` con Solicitud de OC atendida (`po.estado_sol_oc = 'ATENDIDO'`).
4. **Unicidad de Vale de Reserva:** El código VR ingresado no debe estar registrado previamente en `planobra_po` ni en `web_unificada_det` (`existVROnAprobacion`).

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
La aprobación de POs y asignación de VR impacta sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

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

### 2.3 Catálogo de Estados Operativos de PO y Obra
| Entidad | ID Estado | Denominación Estado | Descripción en el Flujo |
|---|:---:|:---|:---|
| `planobra_po` | `1` | `PENDIENTE` | Estado inicial de la orden de pedido antes de la validación. |
| `planobra_po` | `2` | `EN PROCESO` | PO en revisión con pre-aprobación técnica. |
| `planobra_po` | `3` | `APROBADO` | PO con Vale de Reserva asignado y presupuesto confirmado. |
| `planobra` | `4` | `EN OBRA` | Obra liberada para ejecución física en terreno. |
| `planobra` | `10` | `DISEÑO PARCIAL` | Estado intermedio para obras con diseño en ejecución simultánea. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Consulta y Filtrado Multidimensional
1. **Paso 1 (Acceso e Inicialización de la Consola):** El validador ingresa a `/liqui`. El sistema autentica el Permiso DB `11` y puebla los filtros superiores `#selectSubProy`, `#selectEECC`, `#selectZonal`, `#selectFase`, `#selectEstado`, `#selectMesEjec`, `#selectAno` y `#selectArea`.
2. **Paso 2 (Ejecución de Filtro Asíncrono):** El usuario ajusta los selectores. El evento `onchange` o el clic en `#btnBuscar` invoca `filtrarTabla()`, enviando una petición AJAX POST hacia `/getDataTable`.
3. **Paso 3 (Renderizado Dinámico de Grilla):** El backend ejecuta el servicio de liquidaciones y actualiza `#contTabla`, desplegando `#data-table` con las columnas informativas (PTR, Itemplan, Estado Plan, PEP 2, Grafo, Subproyecto, Zonal, EECC, Fase, Fechas, Horas de Espera, Valor MAT, Valor MO, Estado, Indicador Priorizado y Estado Licencia).

### 3.2 Operativa en Modalidad Transaccional de Asignación de VR (Modales `#modalVR` y `#modalEjecutarVR`)
1. **Paso 1 (Disparo de Aprobación):** El validador localiza la orden en la grilla y pulsa el ícono `btnCheck` (o `btnCheck2` para la versión 2), ejecutando `addValeReserva(this)` o `addValeReservav2(this)`.
2. **Paso 2 (Apertura de Modal y Captura):** El sistema limpia `#inputVR` (o `#inputVR2`), transfiere el código PTR a `#botonContinuar` y despliega la modal interactiva `#modalVR` (o `#modalEjecutarVR`).
3. **Paso 3 (Validación de Máscara y Unicidad):** El operador digita el código VR. El control aplica máscara obligatoria (`data-mask="0000000"`, `maxlength="7"`). Al pulsar `#botonContinuar`, la función `asignarGrafo()` verifica que la longitud sea de 7 dígitos (`RN-FIJ-023`). Paralelamente, el backend valida que el VR no esté previamente registrado (`existVROnAprobacion`); si ya existe, interrumpe el flujo emitiendo `MSG-FIJ-611`.
4. **Paso 4 (Operación Transaccional Segura):** Tras la confirmación en el diálogo SweetAlert, se transmite el POST a `/asigGrafo`. El backend inicia la transacción (`trans_begin`):
   - Actualiza `planobra_po` (`estado_po = 3`, `vale_reserva = $vale_re`).
   - Sincroniza las tablas de enlace `itemplan_pep2_grafo`, `pep2_grafo` y `sisego_pep2_grafo`.
   - Inserta la auditoría en `log_planobra_po` con controlador `'BANDEJA APROB'` y usuario de sesión.
   - Actualiza `planobra` a estado `EN OBRA (4)` o `DISEÑO PARCIAL (10)`.
5. **Paso 5 (Orquestación SIOM / SISEGO y Cierre):** Verifica si el expediente requiere registro en SIOM (`getCountSiom`). Si no existe, resuelve el nodo central (`getEmplazamientoIdSiomByidCentral`), despacha la Orden de Servicio vía API PUT (`sendDataToSiom`) y persiste la traza en `siom_obra` y `log_tramas_siom`. Confirma la transacción (`trans_commit`), refresca `#contTabla` y emite notificación de éxito.

### 3.3 Operativa en Modalidad Exportación de Vale de Materiales (Excel)
1. **Paso 1 (Petición de Descarga):** El validador hace clic en el ícono de descarga `btnDownload` de una orden aprobada.
2. **Paso 2 (Construcción Asíncrona):** La función `generarExcelMat()` puebla `#itemplan`, `#codigopo` e `#idEECC` en el formulario oculto `#formGenerarExcelMat` y envía la solicitud AJAX POST a `/getExcelPOMatAprob`.
3. **Paso 3 (Descarga de Archivo):** El controlador consulta el servicio de liquidaciones, construye el libro de trabajo Excel con centro, almacén y cantidades valorizadas, devolviendo la ruta del archivo para su descarga directa en el cliente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_filtros ["1. Acceso y Filtros Multidimensionales"]
        A(["🟢 Inicio: Acceso a Consola /liqui"]) --> val_rbac{"¿Cuenta con Permiso DB 11?"}
        val_rbac -- "No" --> blk_auth["🔴 Bloqueo: Redirección a Login"]
        val_rbac -- "Sí" --> load_grid["📋 Cargar Consola y Grilla de POs Pendientes (#data-table)"]
        load_grid --> act_filter["🔍 Modificar Filtros (Subproyecto, EECC, Zonal, Fase, Estado)"]
        act_filter --> exec_ajax_filter["Consultar y renderizar grilla operativa"]
        exec_ajax_filter --> load_grid
    end

    subgraph sub_vr ["2. Asignación de Vale de Reserva y Transición"]
        load_grid --> click_check["✏️ Clic en Ícono de Aprobación (btnCheck / btnCheck2)"]
        click_check --> open_modal["📝 Abrir Modal de Captura (#modalVR / #modalEjecutarVR)"]
        open_modal --> input_code["🔢 Digitar Vale de Reserva (7 dígitos)"]
        input_code --> click_save["⚡ Pulsar Botón Continuar (#botonContinuar)"]
        click_save --> val_len{"¿Código VR tiene exactamente 7 dígitos?"}
        val_len -- "No" --> err_vr["⚠️ Notificación de Error: Requiere 7 dígitos"]
        err_vr --> open_modal
        val_len -- "Sí" --> confirm_swal["❓ Diálogo SweetAlert: ¿Confirmar Asignación de Grafo?"]
        confirm_swal -- "Cancelar" --> open_modal
        confirm_swal -- "Confirmar" --> start_tx["💾 Iniciar Operación Transaccional Segura en Base de Datos"]
        start_tx --> check_dup{"¿VR ya se encuentra registrado?"}
        check_dup -- "Duplicado" --> err_dup["🔴 Error: VR ya registrado (MSG-FIJ-611)"]
        err_dup --> rollback_tx["↩️ Revertir Transacción (trans_rollback)"]
        rollback_tx --> open_modal
        check_dup -- "Disponible" --> upd_po["⚙️ Actualizar planobra_po: estado_po = 3 y vale_reserva"]
        upd_po --> sync_pep["⚙️ Sincronizar itemplan_pep2_grafo y pep2_grafo"]
        sync_pep --> log_po["📝 Registrar Auditoría en log_planobra_po"]
        log_po --> upd_plan["⚙️ Actualizar planobra: Estado del Plan: En Obra [ID: 3]"]
    end

    subgraph sub_siom ["3. Orquestación e Integración SIOM y SISEGO"]
        upd_plan --> check_siom_reg{"¿PO cuenta con registro previo en SIOM?"}
        check_siom_reg -- "Ya Existe" --> commit_tx["✅ Confirmar Transacción (trans_commit)"]
        check_siom_reg -- "No Existe" --> eval_nodo{"¿Se encontró Nodo Emplazamiento Central?"}
        eval_nodo -- "No" --> log_siom_err["📝 Registrar Error (Estado 4: NODO NO ENCONTRADO) en log_tramas_siom"]
        log_siom_err --> commit_tx
        eval_nodo -- "Sí" --> call_siom["📡 Despachar Orden de Servicio a API SIOM (sendDataToSiom)"]
        call_siom --> save_siom["📝 Registrar OS generada en siom_obra y log_tramas_estados_siom"]
        save_siom --> commit_tx
    end

    subgraph sub_export ["4. Exportación de Vale de Materiales"]
        load_grid --> click_download["📄 Clic en Ícono de Descarga (btnDownload)"]
        click_download --> submit_form["⚡ Submit a /getExcelPOMatAprob"]
        submit_form --> gen_excel["💾 Construir Libro Excel con Detalle de Materiales SAP"]
        gen_excel --> download_file["📥 Descarga Directa de Archivo .xls"]
    end

    commit_tx --> refresh_grid["🔄 Actualizar Grilla de POs y Cerrar Modal"]
    refresh_grid --> end_ok(["🔴 Fin: Aprobación PO y Cierre Transaccional Registrado"])
    download_file --> end_ok
    blk_auth --> end_ok
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Validador as Validador Liquidación
    participant UI as Consola Web (/liqui)
    participant Ctrl as Controlador Backend (C_liquidacion)
    participant Model as Modelo Liquidación (m_liquidacion)
    participant Utils as Modelo Utilidades (m_utils)
    participant DB as Repositorio BD (MySQL / Aurora)
    participant SIOM as API Externa SIOM

    Validador->>UI: 1. Accede a /liqui
    UI->>Ctrl: 2. GET index()
    Ctrl->>Ctrl: 3. Validar Permiso DB 11 en sesión
    Ctrl->>Utils: 4. Cargar listas maestras (EECC, Zonal, Subproyecto, Fase)
    Ctrl->>Model: 5. Consultar POs pendientes (getPtrToLiquidacion)
    Model->>DB: 6. SELECT wud.*, ppo.* WHERE estado_po IN (1,2)
    DB-->>Model: 7. Retornar órdenes de trabajo
    Ctrl-->>UI: 8. Renderizar vista v_liquidacion y tabla #data-table

    Validador->>UI: 9. Clic en btnCheck sobre una PO
    UI->>UI: 10. Desplegar modal #modalVR
    Validador->>UI: 11. Ingresa código VR (ej. '7654321') y presiona Continuar
    UI->>UI: 12. Validar longitud (7 dígitos) y confirmar SweetAlert
    UI->>Ctrl: 13. POST asigGrafo (id_ptr, vale_reserva)
    
    Ctrl->>DB: 14. Iniciar Transacción ($this->db->trans_begin())
    Ctrl->>Utils: 15. Validar unicidad (existVROnAprobacion)
    alt Vale de Reserva Duplicado
        Utils-->>Ctrl: Retornar has_vr > 0
        Ctrl->>DB: Revertir Transacción (trans_rollback)
        Ctrl-->>UI: Retornar error 'El vale de Reserva ya se encuentra registrado'
    else Vale de Reserva Disponible
        Ctrl->>Model: 16. Ejecutar aprobarPOWebPO(arrayUpdate, arrayInsertLog)
        Model->>DB: 17. UPDATE planobra_po (estado_po=3, vale_reserva)
        Model->>DB: 18. UPDATE itemplan_pep2_grafo y pep2_grafo
        Model->>DB: 19. INSERT log_planobra_po (controlador: 'BANDEJA APROB')
        Model->>DB: 20. UPDATE planobra (Estado del Plan: En Obra [ID: 3])

        Ctrl->>Utils: 21. Verificar si existe registro previo (getCountSiom)
        alt Registro SIOM Inexistente
            Ctrl->>Model: 22. Obtener emplazamiento por Central (getEmplazamientoIdSiomByidCentral)
            alt Emplazamiento Encontrado
                Ctrl->>SIOM: 23. Despachar Orden de Servicio via API PUT (sendDataToSiom)
                SIOM-->>Ctrl: 24. Retornar código OS (codigo_siom)
                Ctrl->>Model: 25. Registrar inserción en siom_obra y log_tramas_estados_siom
            else Emplazamiento No Encontrado
                Ctrl->>Model: 26. Registrar error de nodo en log_tramas_siom (estado=4)
            end
        end

        Ctrl->>DB: 27. Confirmar Transacción ($this->db->trans_commit())
        Ctrl->>Model: 28. Regenerar tabla actualizada de POs
        Ctrl-->>UI: 29. Retornar JSON { error: 0, tablaAsigGrafo, msj: 'Operación exitosa' }
        UI-->>Validador: 30. Cerrar modal, refrescar grilla y mostrar toast de éxito
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#contTabla` | Contenedor HTML | Renderizado AJAX de grilla | Aloja la tabla dinámica `#data-table` refrescada asíncronamente. |
| `#data-table` | Grilla DataTable | el servicio de liquidaciones | Despliega POs con columnas PTR, Itemplan, Estado Plan, PEP 2, Grafo, Subproyecto, Zonal, EECC, Fase, Horas, Valor MAT y Valor MO. |
| `#selectSubProy` | Dropdown Select2 | Catálogo Subproyectos (el catálogo oficial del sistema) | Filtro multidimensional. Dispara `filtrarTabla()` en evento `onchange`. |
| `#selectEECC` | Dropdown Select2 | Catálogo Contratas (el catálogo oficial del sistema) | Filtro multidimensional de empresas colaboradoras habilitadas. |
| `#selectZonal` | Dropdown Select2 Múltiple | Catálogo Zonales (el catálogo oficial del sistema) | Permite selección múltiple de zonales territoriales. |
| `#selectHasItemPlan` | Dropdown Select2 | Opciones binarias (`SI` / `NO`) | Filtra registros que cuenten o no con código de Itemplan asociado. |
| `#selectEstado` | Dropdown Select2 Múltiple | Catálogo Estados de PO (`01`, `003`) | Filtra por estados específicos de la orden de pedido. |
| `#selectMesEjec` | Dropdown Select2 | Catálogo Meses (01 a 12) | Filtro por mes proyectado de ejecución de la obra. |
| `#selectAno` | Dropdown Select2 | Catálogo Años (2016 a 2019+) | Filtro por vigencia cronológica anual. |
| `#selectArea` | Dropdown Select2 | Opciones fijas (`MAT` / `MO`) | Filtra la tipología de compra por Materiales o Mano de Obra. |
| `#btnBuscar` | Botón Acción | Disparo manual de filtros | Ejecuta `filtrarTabla()` para refrescar la grilla. |
| `btnCheck` | Ícono / Botón de Grilla | Atributo `data-ptr` | Dispara `addValeReserva(this)` para abrir el modal `#modalVR`. |
| `btnCheck2` | Ícono / Botón de Grilla | Atributos `data-ptr`, `data-itmpl` | Dispara `addValeReservav2(this)` para abrir el modal `#modalEjecutarVR`. |
| `btnDownload` | Ícono / Botón de Grilla | Atributos `data-ptr`, `data-itemplan`, `data-eecc` | Dispara `generarExcelMat(this)` para exportar el detalle de materiales. |
| `#modalVR` | Diálogo Modal | Ventana Bootstrap Modal | Modal interactivo para ingreso y confirmación del Vale de Reserva estándar. |
| `#inputVR` | Input Texto | Máscara numérica `0000000` | Obligatorio. Longitud exacta de 7 dígitos (`maxlength="7"`). |
| `#botonContinuar` | Botón Acción Modal | Atributo `data-ptr` inyectado | Dispara la función `asignarGrafo(this)` tras validar la máscara. |
| `#modalEjecutarVR` | Diálogo Modal | Ventana Bootstrap Modal | Modal alterno para asignación de VR en flujo de ejecución rápida. |
| `#inputVR2` | Input Texto | Máscara numérica `0000000` | Obligatorio. Longitud exacta de 7 dígitos (`maxlength="7"`). |
| `#botonContinuar2` | Botón Acción Modal | Atributo `data-ptr` inyectado | Dispara la función `asignarGrafov2(this)`. |
| `#formGenerarExcelMat` | Formulario Oculto | Formulario POST asíncrono | Contiene inputs ocultos `#itemplan`, `#codigopo` e `#idEECC`. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Vale de Reserva ya registrado previamente en base de datos | `MSG-FIJ-611` | `existVROnAprobacion()` / has_vr > 0 | VALIDADOR / CONTROL | Alerta Modal / Bloqueo | "El vale de Reserva ya se encuentra registrado." |
| Sesión de usuario caducada al intentar confirmar asignación | `MSG-FIJ-612` | `asignarGrafo()` / Exception | GESTOR / SISTEMAS | Bloqueo / Redirección | "Su sesión ha caducado, actualizar la página" |
| Ingreso de Vale de Reserva con longitud diferente a 7 dígitos | `MSG-FIJ-613` | `asignarGrafo()` / Client Check | VALIDADOR | Alerta Modal / Bloqueo | "El vale de reserva debe tener 7 dígitos." |
| Falla en la respuesta AJAX al aplicar filtros sobre la grilla | `MSG-FIJ-614` | `filtrarTabla()` / error == 1 | VALIDADOR | Notificación Toast | "Hubo problemas al filtrar los datos!" |
| La EECC asignada a la PO no coincide con la del MDF en SIOM | `MSG-FIJ-615` | `nuevaOSTramaSiom()` / flg_eecc=0 | OPERACIONES / SIOM | Registro en Log SIOM | "No se puede generar OS SIOM, la EECC no pertenece al mdf asignado." |
| Servicio web SIOM no devuelve código de Orden de Servicio | `MSG-FIJ-616` | `sendDataToSiom()` / Null Return | OPERACIONES / SIOM | Registro en Log SIOM | "No se recepcionó un código siom" |
| Acceso a consola sin asignación del Permiso DB 11 | `MSG-FIJ-617` | `index()` / hasPermiso == false | SEGURIDAD / RBAC | Redirección a Login | "Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Inmutabilidad de Identificadores):** El código correlativo de PO y el código de Itemplan son inmutables durante toda la fase de aprobación y liquidación.
* **RN-GLO-002 (Control de Acceso y Autorización RBAC):** Solo usuarios con sesión autenticada y Permiso DB `11` (`ID_PERMISO_HIJO_BANDEJA_APROB`) pueden acceder a la bandeja y aprobar órdenes.
* **RN-FIJ-023 (Formato de Vale de Reserva OPEX):** El código de Vale de Reserva asignado debe estar compuesto obligatoriamente por una cadena numérica de exactamente 7 dígitos.
* **RN-FIJ-024 (Integración Automática de Orden de Servicio a SIOM):** Toda PO aprobada dispara la creación de una Orden de Servicio en SIOM asociada al emplazamiento de nodo central, garantizando la visibilidad del trabajo para la EECC en campo.
* **RN-FIJ-025 (Trazabilidad y Auditoría de Movimientos VR):** Cada aprobación registra el movimiento en `log_planobra_po` identificando al controlador `'BANDEJA APROB'`, fecha/hora y usuario de sesión, sincronizando las tablas de grafos PEP.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multidimensional de POs Pendientes de Aprobación [HU-FIJ-211]
* **Propósito Operativo:** Brindar a los validadores una consola interactiva para explorar, filtrar y localizar órdenes de pedido pendientes de certificación técnica y presupuestal.
* **Criterios de Entrada:** Parámetros de consulta `selectSubProy`, `selectEECC`, `selectZonal`, `selectHasItemPlan`, `selectEstado`, `selectMesEjec`, `selectAno` y `selectArea`.
* **Lógica de Decisión y Reglas de Negocio:** Validar sesión RBAC 11. Ejecutar consulta sobre `web_unificada_det` y `planobra_po` filtrando por estados `1` o `2`, vinculando PEP, Grafo y tiempos de espera.
* **Resultado y Efecto de Negocio:** Renderizado dinámico de la grilla `#data-table` con las órdenes listas para gestión.
* 📌 *Traza Legacy de Verificación:* Endpoints GET `/liqui` (`index`) y POST `/getDataTable` (`filtrarTabla`) en `C_liquidacion.php`.

#### Capacidad 2: Asignación de Vale de Reserva y Aprobación Transaccional de POs [HU-FIJ-212]
* **Propósito Operativo:** Asignar el código de Vale de Reserva de 7 dígitos a una PO seleccionada, validando unicidad, aprobando la orden y habilitando la ejecución de la obra.
* **Criterios de Entrada:** `id_ptr` (código PO), `vale_reserva` (7 dígitos numéricos) y `from` (tipo modal).
* **Lógica de Decisión y Reglas de Negocio:** Validar longitud exacta de 7 dígitos (`RN-FIJ-023`) y verificar que no exista duplicado en base de datos (`existVROnAprobacion`). Ejecutar operación transaccional segura: actualizar `estado_po = 3`, sincronizar `itemplan_pep2_grafo`, insertar auditoría en `log_planobra_po` y actualizar la obra a `EN OBRA (4)` (`RN-FIJ-025`).
* **Resultado y Efecto de Negocio:** PO aprobada formalmente, expediente en estado de ejecución y trazabilidad registrada.
* 📌 *Traza Legacy de Verificación:* Endpoint POST `/asigGrafo` (`asignarGrafo`) en `C_liquidacion.php`.

#### Capacidad 3: Transmisión e Integración Automática de Orden de Servicio a SIOM y SISEGO [HU-FIJ-213]
* **Propósito Operativo:** Orquestar de manera asíncrona la creación de la Orden de Servicio en SIOM y notificar a SISEGO para habilitar la liquidación física por la contrata.
* **Criterios de Entrada:** `itemplan`, `idEstacion`, `estacionDesc`, `idCentralPqt`, `id_eecc_reg` y `codigo_po`.
* **Lógica de Decisión y Reglas de Negocio:** Validar si ya existe registro en `siom_obra`. De ser nuevo, verificar coincidencia de EECC con el MDF (`getFlgEmpCoincide`). Si coincide, invocar API PUT SIOM; si no coincide, registrar error en `log_tramas_siom` con estado `4` (`RN-FIJ-024`).
* **Resultado y Efecto de Negocio:** Orden de Servicio generada y trazabilidad completa en `siom_obra` y `log_tramas_estados_siom`.
* 📌 *Traza Legacy de Verificación:* Métodos internos `sendDataToSiom()`, `nuevaOSTramaSiom()` e invocaciones a el servicio de liquidaciones en `C_liquidacion.php`.

#### Capacidad 4: Generación y Exportación de Vale de Datos de Materiales en Formato Excel [HU-FIJ-214]
* **Propósito Operativo:** Permitir la descarga del reporte formal de materiales SAP asociados a la PO aprobada para conciliación de almacén y auditoría de compras.
* **Criterios de Entrada:** `itemplan`, `codigoPO` e `idEmpresaColab`.
* **Lógica de Decisión y Reglas de Negocio:** Consultar el detalle de materiales en el servicio de liquidaciones, estructurar libro Excel con centros y almacenes, y retornar URL de descarga.
* **Resultado y Efecto de Negocio:** Archivo `.xls` generado y puesto a disposición del operador en navegador web.
* 📌 *Traza Legacy de Verificación:* Endpoint POST `/getExcelPOMatAprob` (`getExcelPOMatAprob`) en `C_liquidacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los registros generados durante la aprobación en esta bandeja impactan sobre los siguientes subsistemas:
1. **Plataforma Externa SIOM (Gestión en Campo):** Consume la Orden de Servicio despachada para que las cuadrillas de la EECC reporten el avance de tendido y empalmes.
2. **Sistema SISEGO (Proyectos B2B / Redes):** Recibe la confirmación del grafo para actualizar el avance del estudio técnico y coordinar la entrega al cliente final.
3. **Módulo de Liquidación y Certificación de Obra:** Recibe las POs en estado `APROBADO (3)` para habilitar la carga de metrados reales y emisión de solicitudes de certificación en SAP.
4. **Tópico Kafka AWS MSK (`fija.vr.aprobado`):** Emite el evento de dominio tras la confirmación de la transacción para notificar a los microservicios analíticos de la arquitectura target.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Aprobación Exitosa de PO con Vale de Reserva y Despacho a SIOM (Happy Path)**
  * **Dado que** el Validador de Liquidación se encuentra autenticado con Permiso DB 11 en la consola `/liqui`,
  * **Cuando** localiza una PO en estado PENDIENTE, hace clic en el ícono de verificación `btnCheck`, ingresa un Vale de Reserva válido de 7 dígitos numéricos (`7654321`) y confirma la operación,
  * **Entonces** el sistema valida que el VR no esté duplicado, actualiza la PO a estado `3` (APROBADO), marca la obra en estado `4` (EN OBRA), despacha la Orden de Servicio a SIOM, registra la auditoría en `log_planobra_po` y presenta la notificación exitosa refrescando la grilla.

* **Escenario 2: Bloqueo de Aprobación por Vale de Reserva Duplicado (Excepción)**
  * **Dado que** el operador abre el modal `#modalVR` para registrar un vale de reserva,
  * **Cuando** ingresa un código que ya fue asignado previamente a otra PO o registro y presiona `#botonContinuar`,
  * **Entonces** el sistema detecta la colisión mediante `existVROnAprobacion`, revierte la transacción e interrumpe la operación emitiendo la alerta `MSG-FIJ-611`: `"El vale de Reserva ya se encuentra registrado."`.

* **Escenario 3: Exportación de Vale de Datos de Materiales en Excel**
  * **Dado que** existe una PO aprobada en la grilla interactiva,
  * **Cuando** el usuario presiona el ícono `btnDownload` de la fila,
  * **Entonces** el sistema procesa la consulta de materiales SAP en backend y genera el archivo `.xls` para descarga directa en el navegador.
