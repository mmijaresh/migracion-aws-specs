---
flow_id: "FL-FIJ-RT-LIQUIOPEX"
name: "Bandeja de Aprobación PO OPEX y Asignación de Vale de Reserva"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-296"
  child_stories:
    - "HU-FIJ-207"
    - "HU-FIJ-208"
    - "HU-FIJ-209"
    - "HU-FIJ-210"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories: []
legacy_trace:
  route: "liquiOpex"
  permission_db_id: 296
  controller: "controllers/cf_liquidacion/C_liquidacion_opex.php"
  view: "views/vf_liquidacion/v_liquidacion_opex.php"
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

# Bandeja de Aprobación PO OPEX y Asignación de Vale de Reserva (`/liquiOpex`)

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUIOPEX`  
> **Propósito Operativo:** Administrar la evaluación, aprobación y asignación de Vale de Reserva (VR) de 7 dígitos sobre Órdenes de Pedido (PO) financiadas con presupuesto OPEX, ejecutando la actualización transaccional de estados de obra, el débito presupuestal en cuenta OPEX, la orquestación asíncrona hacia el sistema SIOM y la exportación del informe de materiales en Excel.  
> **Ruta Legacy de Acceso:** `liquiOpex` (Permiso DB: `296` - NUEVO MODELO GESTION VR / Bandeja Aprob OPEX)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo **Bandeja de Aprobación PO OPEX** constituye la consola financiera y operacional encargada de gobernar la validación técnica y la imputación presupuestaria de las órdenes de trabajo de gasto operativo (OPEX) en Red Fija. Permite a los gestores autorizados:

1. **Monitoreo y Filtrado:** Consultar la grilla interactiva de POs OPEX en estado pendiente (`1` o `2`), aplicando filtros combinados por Subproyecto, Empresa Colaboradora (EECC), Zonal, Fase anual, Estado, Mes/Año de ejecución y Área (`MO` / `MAT`).
2. **Asignación de Vale de Reserva:** Asignar mediante diálogo modal asistido el código de Vale de Reserva de exactamente 7 dígitos numéricos a la PO seleccionada.
3. **Transición Atómica de Estados:** Transicionar el estado de la PO a `APROBADO (3)`, debitar el monto en la bolsa `cuenta_opex_pex` y avanzar el expediente del Itemplan a estado `EN OBRA (4)`.
4. **Orquestación e Integración SIOM:** Despachar de manera automatizada la Orden de Servicio (OS) hacia la API del sistema SIOM para la ejecución en campo por la EECC.
5. **Reporte de Materiales:** Generar y descargar el archivo consolidado en Excel del Vale de Datos de materiales asociados a la PO.

### 1.2 Alcance Funcional
Aplica a los **Validadores OPEX**, **Analistas de Control Presupuestal GETEC**, **Gestores de Obra de Integratel** y supervisores de contratos de Red Fija. Inicia con la carga de la bandeja `/liquiOpex`, abarca la asignación controlada del Vale de Reserva y culmina con la persistencia en base de datos, el registro de auditoría dual y la notificación asíncrona a SIOM.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane

#### 1.3.1 Matriz RACI por Fase Operativa
| Fase Operativa del Proceso | Validador OPEX | Gestor GETEC | Jefe Obra EECC | Administrador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **Fase 1: Acceso y Validación de Permisos** | **A / R** | I | - | C | **S** (Control de Acceso) |
| **Fase 2: Filtrado Multidimensional de POs** | **R** | I | - | - | **A** (Consulta BD) |
| **Fase 3: Asignación de Vale de Reserva (VR)** | **A / R** | C | I | - | **S** (Validación Máscara 7d) |
| **Fase 4: Transacción y Débito Presupuestal** | I | **A** | - | - | **R** (Operación Transaccional Segura) |
| **Fase 5: Despacho e Integración con SIOM** | I | I | **R** | - | **A** (Orquestación HTTP PUT) |
| **Fase 6: Exportación de Vale de Materiales** | **R** | I | I | - | **S** (Generación Excel) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
|---|---|:---:|:---:|---|
| `sub_validador` | Validador OPEX | `ID: 296 - BANDEJA APROB OPEX` | **A / R** | `fija:opex:approve`, `fija:vr:assign` |
| `sub_getec` | Gestor GETEC | `ID: 97 - GESTOR GETEC` | **A / C** | `fija:presupuesto:read`, `fija:cuenta_opex:manage` |
| `sub_eecc` | Jefe de Obra EECC | `ID: 91 - JEFE DE OBRA EECC` | **R / I** | `fija:po:view_assigned` |
| `sub_admin` | Administrador | `ID: 1 - ADMINISTRADOR` | **C** | `fija:system:audit` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** Sesión activa en HubLean / Plan Obra con token JWT vigente y claims de segmento `FIJA`.
2. **Permiso de Seguridad RBAC:** Asignación obligatoria del Permiso DB `296` (`NUEVO MODELO GESTION VR - Bandeja Aprob OPEX`). Si el usuario carece del permiso, es redirigido a la pantalla de login.
3. **Preexistencia de la PO:** La Orden de Pedido debe haber sido creada previamente vinculada a un Subproyecto configurado como OPEX (`flg_opex = 2`) y encontrarse en estado `PENDIENTE (1)` o `EN PROCESO (2)`.
4. **Disponibilidad de Saldo en Cuenta OPEX:** Existencia de saldo presupuestal en la cuenta parametrizada (`cuenta_opex_pex`) para soportar el débito del costo de la PO.

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
La aprobación de POs OPEX impacta sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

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
| `planobra_po` | `1` | `PENDIENTE` | Estado inicial de la orden de pedido OPEX antes de aprobación. |
| `planobra_po` | `2` | `EN PROCESO` | PO pre-aprobada en evaluación técnica. |
| `planobra_po` | `3` | `APROBADO / ASIGNADO` | PO con Vale de Reserva asignado y presupuesto debitado. |
| `planobra` | `4` | `EN OBRA` | Obra habilitada para ejecución física en campo tras aprobación del VR. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Consulta y Filtrado Multidimensional
1. **Paso 1 (Carga Inicial de Bandeja):** El Validador OPEX accede a la ruta `/liquiOpex`. El sistema verifica el Permiso DB `296` y carga los catálogos en los selectores `#selectSubProy`, `#selectEECC`, `#selectZonal`, `#selectFase`, `#selectEstado`, `#selectMesEjec`, `#selectAno` y `#selectArea`.
2. **Paso 2 (Aplicación de Criterios de Filtro):** El operador selecciona los parámetros deseados. El evento `onchange` de cada selector dispara asíncronamente la función `filtrarTabla()`, transmitiendo la petición AJAX POST a `/getDataTable`.
3. **Paso 3 (Renderizado Dinámico de Grilla):** El servidor ejecuta el servicio de liquidación OPEX y actualiza el contenedor `#contTabla` renderizando la tabla `#data-table` con las columnas informativas (Proyecto, Subproyecto, Itemplan, PTR, Costo Total, Estado PO, Estación, EECC, Fase, Situación de Presupuesto, CECO, Cuenta y Área Funcional).

### 3.2 Operativa en Modalidad Transaccional de Asignación de Vale de Reserva (Modal `#modalVR`)
1. **Paso 1 (Selección de PO):** Sobre la fila de la PO a aprobar, el usuario hace clic en el ícono de verificación `btnCheck` (`circle-check`), disparando la función `addValeReserva(component)`.
2. **Paso 2 (Apertura de Modal y Captura de VR):** El sistema limpia el campo `#inputVR`, asocia el atributo `data-ptr` al botón `#botonContinuar` y despliega la ventana modal flotante `#modalVR`.
3. **Paso 3 (Validación de Formato):** El usuario digita el código de Vale de Reserva. El control implementa máscara numérica obligatoria (`data-mask="0000000"`, `maxlength="7"`). Al pulsar `#botonContinuar`, la función `asignarGrafo()` valida que la longitud sea estrictamente igual a 7 dígitos (`RN-FIJ-023`). Si no cumple, detiene el envío y notifica error.
4. **Paso 4 (Confirmación y Operación Transaccional Segura):** El validador confirma el diálogo de seguridad SweetAlert. El cliente envía la petición POST a `/asigGrafoOpex`. El backend inicia una operación transaccional segura (`trans_begin`):
   - Actualiza `planobra_po` estableciendo `estado_po = 3` y `vale_reserva = $vale_re`.
   - Inserta la bitácora en `log_planobra_po` con controlador `'BANDEJA APROB OPEX'` y usuario de sesión.
   - Actualiza el Itemplan en `planobra` a estado `EN OBRA (4)` con descripción `'VR OPEX'`.
   - Debita el costo total de la PO en `cuenta_opex_pex` (`monto_real = monto_real - costo_total`).
5. **Paso 5 (Orquestación SIOM y Cierre):** Verifica si el expediente ya cuenta con registro en SIOM (`getCountSiom`). Si no existe, resuelve el emplazamiento (`getEmplazamientoIdSiomByidCentral`) y transmite la Orden de Servicio vía API PUT a SIOM (`sendDataToSiom`), registrando el resultado en `siom_obra` y `log_tramas_siom`. Confirma la transacción (`trans_commit`), refresca `#contTabla` y emite notificación de éxito.

### 3.3 Operativa en Modalidad Exportación de Vale de Materiales (Excel)
1. **Paso 1 (Solicitud de Exportación):** El operador hace clic en el ícono de descarga `btnDownload` (`zmdi-case-download`) de una PO aprobada.
2. **Paso 2 (Disparo de Generación):** La función `generarExcelMat()` puebla los campos ocultos `#itemplan`, `#codigopo` e `#idEECC` en el formulario `#formGenerarExcelMat` y ejecuta el submit asíncrono hacia `/getExcelPOMatAprobOpex`.
3. **Paso 3 (Descarga de Archivo):** El controlador consulta el servicio de liquidación OPEX, construye el libro de trabajo con la librería `excel` y devuelve la URL del archivo generado para descarga automática en el navegador.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_filtros ["1. Acceso y Filtros Multidimensionales"]
        A(["🟢 Inicio: Acceso a Consola /liquiOpex"]) --> val_rbac{"¿Cuenta con Permiso DB 296?"}
        val_rbac -- "No" --> blk_auth["🔴 Bloqueo: Redirección a Login"]
        val_rbac -- "Sí" --> load_grid["📋 Cargar Consola y Grilla de POs Pendientes (#data-table)"]
        load_grid --> act_filter["🔍 Modificar Filtros (Subproyecto, EECC, Zonal, Fase, Estado)"]
        act_filter --> exec_ajax_filter["Consultar y renderizar grilla operativa"]
        exec_ajax_filter --> load_grid
    end

    subgraph sub_vr ["2. Asignación de Vale de Reserva y Transición"]
        load_grid --> click_check["✏️ Clic en Ícono de Aprobación (btnCheck)"]
        click_check --> open_modal["📝 Abrir Modal de Captura (#modalVR)"]
        open_modal --> input_code["🔢 Digitar Vale de Reserva (7 dígitos)"]
        input_code --> click_save["⚡ Pulsar Botón Continuar (#botonContinuar)"]
        click_save --> val_len{"¿Código VR tiene exactamente 7 dígitos?"}
        val_len -- "No" --> err_vr["⚠️ Notificación de Error: Requiere 7 dígitos"]
        err_vr --> open_modal
        val_len -- "Sí" --> confirm_swal["❓ Diálogo SweetAlert: ¿Confirmar Asignación?"]
        confirm_swal -- "Cancelar" --> open_modal
        confirm_swal -- "Confirmar" --> start_tx["💾 Iniciar Operación Transaccional Segura en Base de Datos"]
        start_tx --> upd_po["⚙️ Actualizar planobra_po: estado_po = 3 y vale_reserva"]
        upd_po --> log_po["📝 Registrar Auditoría en log_planobra_po"]
        upd_po --> upd_plan["⚙️ Actualizar planobra: Estado del Plan: En Obra [ID: 3]"]
        upd_po --> debit_opex["💰 Debitar Monto en cuenta_opex_pex"]
    end

    subgraph sub_siom ["3. Orquestación e Integración SIOM"]
        debit_opex --> check_siom_reg{"¿PO cuenta con registro previo en SIOM?"}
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
        click_download --> submit_form["⚡ Submit a /getExcelPOMatAprobOpex"]
        submit_form --> gen_excel["💾 Construir Libro Excel con Detalle de Materiales SAP"]
        gen_excel --> download_file["📥 Descarga Directa de Archivo .xls"]
    end

    commit_tx --> refresh_grid["🔄 Actualizar Grilla de POs y Cerrar Modal"]
    refresh_grid --> end_ok(["🔴 Fin: Aprobación PO OPEX y Cierre Transaccional Registrado"])
    download_file --> end_ok
    blk_auth --> end_ok
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Validador as Validador OPEX
    participant UI as Consola Web (/liquiOpex)
    participant Ctrl as Controlador Backend (C_liquidacion_opex)
    participant Model as Modelo Liquidación (m_liquidacion_opex)
    participant Utils as Modelo Utilidades (m_utils)
    participant DB as Repositorio BD (MySQL / Aurora)
    participant SIOM as API Externa SIOM

    Validador->>UI: 1. Accede a /liquiOpex
    UI->>Ctrl: 2. GET index()
    Ctrl->>Ctrl: 3. Validar Permiso DB 296 en sesión
    Ctrl->>Utils: 4. Cargar listas maestras (EECC, Zonal, Subproyecto, Fase)
    Ctrl->>Model: 5. Consultar POs OPEX pendientes (getPoOpexToAprobacion)
    Model->>DB: 6. SELECT ppo.* FROM planobra_po WHERE flg_tipo_area = 1 AND estado_po IN (1,2)
    DB-->>Model: 7. Retornar conjunto de órdenes
    Ctrl-->>UI: 8. Renderizar vista v_liquidacion_opex y tabla #data-table

    Validador->>UI: 9. Clic en btnCheck sobre una PO
    UI->>UI: 10. Desplegar modal #modalVR
    Validador->>UI: 11. Ingresa código VR (ej. '1234567') y presiona Continuar
    UI->>UI: 12. Validar máscara (longitud == 7) y confirmar SweetAlert
    UI->>Ctrl: 13. POST asigGrafoOpex (id_ptr, vale_reserva)
    
    Ctrl->>DB: 14. Iniciar Transacción ($this->db->trans_begin())
    Ctrl->>Model: 15. Consultar detalle de la PO (getInfoPoByCodPo)
    Ctrl->>Model: 16. Ejecutar asignarVrOpex(dataPo, dataLog, dataItemplan)
    Model->>DB: 17. UPDATE planobra_po (estado_po=3, vale_reserva)
    Model->>DB: 18. INSERT log_planobra_po (controlador: 'BANDEJA APROB OPEX')
    Model->>DB: 19. UPDATE planobra (Estado del Plan: En Obra [ID: 3])
    Model->>DB: 20. UPDATE cuenta_opex_pex (monto_real = monto_real - costo)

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
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#contTabla` | Contenedor HTML | Renderizado AJAX de grilla | Aloja la tabla dinámica `#data-table` refrescada asíncronamente. |
| `#data-table` | Grilla DataTable | el servicio de liquidación OPEX | Despliega POs con columnas de Proyecto, Subproyecto, Itemplan, PTR, Costo, Estado, Estación, EECC, Fase, CECO, Cuenta y Área Funcional. |
| `#selectSubProy` | Dropdown Select2 | Catálogo Subproyectos (el catálogo oficial del sistema) | Filtro multidimensional. Dispara `filtrarTabla()` en evento `onchange`. |
| `#selectEECC` | Dropdown Select2 | Catálogo Contratas (el catálogo oficial del sistema) | Filtro multidimensional de empresas colaboradoras habilitadas. |
| `#selectZonal` | Dropdown Select2 Múltiple | Catálogo Zonales (el catálogo oficial del sistema) | Permite selección múltiple de zonales territoriales. |
| `#selectHasItemPlan` | Dropdown Select2 | Opciones binarias (`SI` / `NO`) | Filtra registros que cuenten o no con código de Itemplan asociado. |
| `#selectEstado` | Dropdown Select2 Múltiple | Catálogo Estados de PO (`01`, `003`) | Filtra por estados específicos de la orden de pedido. |
| `#selectMesEjec` | Dropdown Select2 | Catálogo Meses (01 a 12) | Filtro por mes proyectado de ejecución de la obra. |
| `#selectAno` | Dropdown Select2 | Catálogo Años (2016 a 2019+) | Filtro por vigencia cronológica anual. |
| `#selectArea` | Dropdown Select2 | Opciones fijas (`MAT` / `MO`) | Filtra la tipología de compra por Materiales o Mano de Obra. |
| `btnCheck` | Ícono / Botón de Grilla | Atributo `data-ptr` | Dispara `addValeReserva(this)` para abrir el modal `#modalVR`. |
| `btnDownload` | Ícono / Botón de Grilla | Atributos `data-ptr`, `data-itemplan`, `data-eecc` | Dispara `generarExcelMat(this)` para exportar el detalle de materiales. |
| `#modalVR` | Diálogo Modal | Ventana Bootstrap Modal | Modal interactivo para ingreso y confirmación del Vale de Reserva. |
| `#inputVR` | Input Texto | Máscara numérica `0000000` | Obligatorio. Longitud exacta de 7 dígitos (`maxlength="7"`). |
| `#botonContinuar` | Botón Acción Modal | Atributo `data-ptr` inyectado | Dispara la función `asignarGrafo(this)` tras validar la máscara. |
| `#formGenerarExcelMat` | Formulario Oculto | Formulario POST asíncrono | Contiene inputs ocultos `#itemplan`, `#codigopo` e `#idEECC`. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario caducada al intentar aprobar PO | `MSG-FIJ-601` | `asignarGrafo()` / Exception | GESTOR / SISTEMAS | Bloqueo / Redirección | "Su sesión ha expirado, ingrese nuevamente." |
| Ingreso de Vale de Reserva con longitud diferente a 7 dígitos | `MSG-FIJ-602` | `asignarGrafo()` / Client Check | VALIDADOR OPEX | Alerta Modal / Bloqueo | "El vale de reserva debe tener 7 dígitos." |
| Falla en la respuesta AJAX al aplicar filtros sobre la grilla | `MSG-FIJ-603` | `filtrarTabla()` / error == 1 | VALIDADOR OPEX | Notificación Toast | "Hubo problemas al filtrar los datos!" |
| Error en la transacción de base de datos al asociar Vale de Reserva | `MSG-FIJ-604` | `asignarGrafo()` / error == 1 | SISTEMAS / GETEC | Notificación Toast | "Error al asociar Grafo" |
| Nodo central de la PO no cuenta con emplazamiento registrado en SIOM | `MSG-FIJ-605` | `asignarGrafo()` / estadoError=4 | OPERACIONES / SIOM | Registro en Log SIOM | "NO SE ENCONTRO EMPLAZAMIENTO ID PARA ESE NODO" |
| Servicio web SIOM no devuelve código de Orden de Servicio | `MSG-FIJ-606` | `sendDataToSiom()` / Null Return | OPERACIONES / SIOM | Registro en Log SIOM | "No se recepcionó un código siom" |
| Acceso a consola sin asignación del Permiso DB 296 | `MSG-FIJ-607` | `index()` / hasPermiso == false | SEGURIDAD / RBAC | Redirección a Login | "Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación OPEX." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Inmutabilidad de Identificadores):** El código correlativo de PO y el código de Itemplan son inmutables durante toda la fase de aprobación y liquidación.
* **RN-GLO-002 (Control de Acceso y Autorización RBAC):** Solo usuarios con sesión autenticada y Permiso DB `296` (`NUEVO MODELO GESTION VR - Bandeja Aprob OPEX`) pueden acceder a la consola y autorizar vales de reserva.
* **RN-FIJ-023 (Formato de Vale de Reserva OPEX):** El código de Vale de Reserva asignado para financiamiento OPEX debe estar compuesto obligatoriamente por una cadena numérica de exactamente 7 dígitos.
* **RN-FIJ-024 (Integración Automática de Orden de Servicio a SIOM):** Toda PO OPEX aprobada dispara la creación de una Orden de Servicio en SIOM asociada al emplazamiento de nodo central, garantizando la visibilidad del trabajo para la EECC en campo.
* **RN-FIJ-025 (Trazabilidad y Auditoría de Movimientos VR):** Cada aprobación registra el movimiento en `log_planobra_po` identificando al controlador `'BANDEJA APROB OPEX'`, fecha/hora y usuario de sesión, debitando simultáneamente el costo de la obra en `cuenta_opex_pex`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multidimensional de POs OPEX Pendientes [HU-FIJ-207]
* **Propósito Operativo:** Brindar a los validadores una consola interactiva para explorar, filtrar y localizar órdenes de pedido OPEX pendientes de aprobación técnica y presupuestal.
* **Criterios de Entrada:** Parámetros de consulta `selectSubProy`, `selectEECC`, `selectZonal`, `selectHasItemPlan`, `selectEstado`, `selectMesEjec`, `selectAno` y `selectArea`.
* **Lógica de Decisión y Reglas de Negocio:** Validar sesión RBAC 296. Ejecutar consulta SQL sobre `planobra_po` filtrando por `flg_tipo_area = 1` y estados `1` o `2`, vinculando datos de CECO, Cuenta y Área Funcional desde `itemplan_solicitud_orden_compra`.
* **Resultado y Efecto de Negocio:** Renderizado dinámico de la grilla `#data-table` con las órdenes listas para gestión.
* 📌 *Traza Legacy de Verificación:* Endpoints GET `/liquiOpex` (`index`) y POST `/getDataTable` (`filtrarTabla`) en `C_liquidacion_opex.php`.

#### Capacidad 2: Asignación de Vale de Reserva y Aprobación Transaccional de PO OPEX [HU-FIJ-208]
* **Propósito Operativo:** Asignar el código de Vale de Reserva de 7 dígitos a una PO seleccionada, aprobando la orden y habilitando la ejecución de la obra.
* **Criterios de Entrada:** `id_ptr` (código PO) y `vale_reserva` (7 dígitos numéricos).
* **Lógica de Decisión y Reglas de Negocio:** Validar longitud exacta de 7 dígitos (`RN-FIJ-023`). Ejecutar operación transaccional segura en base de datos: actualizar `estado_po = 3`, insertar auditoría en `log_planobra_po`, actualizar obra a `EN OBRA (4)` y debitar el monto en `cuenta_opex_pex` (`RN-FIJ-025`).
* **Resultado y Efecto de Negocio:** PO aprobada formalmente, expediente en estado de ejecución y saldo presupuestal OPEX debitado.
* 📌 *Traza Legacy de Verificación:* Endpoint POST `/asigGrafoOpex` (`asignarGrafo`) en `C_liquidacion_opex.php`.

#### Capacidad 3: Transmisión e Integración Automática de Orden de Servicio a SIOM [HU-FIJ-209]
* **Propósito Operativo:** Orquestar de manera asíncrona la creación de la Orden de Servicio en la plataforma externa SIOM para habilitar la liquidación física por parte de la contrata.
* **Criterios de Entrada:** `itemplan`, `idEstacion`, `estacionDesc`, `idCentralPqt`, `id_eecc_reg` y `codigo_po`.
* **Lógica de Decisión y Reglas de Negocio:** Validar si ya existe registro en `siom_obra`. De ser nuevo, consultar emplazamiento de nodo central. Si existe nodo, invocar API PUT SIOM; si no existe, registrar error en `log_tramas_siom` con estado `4` (`RN-FIJ-024`).
* **Resultado y Efecto de Negocio:** Orden de Servicio generada y trazabilidad completa en `siom_obra` y `log_tramas_estados_siom`.
* 📌 *Traza Legacy de Verificación:* Método interno `sendDataToSiom()` y llamadas a el servicio de liquidación OPEX en `C_liquidacion_opex.php`.

#### Capacidad 4: Generación y Exportación de Vale de Datos de Materiales en Formato Excel [HU-FIJ-210]
* **Propósito Operativo:** Permitir la descarga del reporte formal de materiales SAP asociados a la PO aprobada para conciliación con la contrata y auditoría de compras.
* **Criterios de Entrada:** `itemplan`, `codigoPO` e `idEmpresaColab`.
* **Lógica de Decisión y Reglas de Negocio:** Consultar el catálogo de materiales en el servicio de liquidación OPEX, estructurar libro de cálculo con cabeceras oficiales y generar archivo descargable.
* **Resultado y Efecto de Negocio:** Archivo `.xls` generado y puesto a disposición del operador en navegador web.
* 📌 *Traza Legacy de Verificación:* Endpoint POST `/getExcelPOMatAprobOpex` (`getExcelPOMatAprob`) en `C_liquidacion_opex.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los registros generados durante la aprobación en esta bandeja impactan sobre los siguientes subsistemas:
1. **Plataforma Externa SIOM (Gestión en Campo):** Consume la Orden de Servicio despachada para que los técnicos de la EECC reporten el avance de los trabajos de planta externa/interna.
2. **Módulo de Liquidación y Certificación OPEX:** Recibe las POs en estado `APROBADO (3)` para que, tras la ejecución, se proceda con la carga de metrados reales y emisión de solicitudes de certificación.
3. **Módulo de Control Presupuestal CECO/Cuenta:** Monitorea la bolsa `cuenta_opex_pex` debitada para proyectar ampliaciones de saldo ante el área financiera de Telefónica / GETEC.
4. **Tópico Kafka AWS MSK (`fija.vr.opex_aprobado`):** Emite el evento de dominio tras la confirmación de la transacción para notificar a los microservicios analíticos de la arquitectura target.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Aprobación Exitosa de PO OPEX con Vale de Reserva y Despacho a SIOM (Happy Path)**
  * **Dado que** el Validador OPEX se encuentra autenticado con Permiso DB 296 en la consola `/liquiOpex`,
  * **Cuando** localiza una PO en estado PENDIENTE, hace clic en el ícono de verificación `btnCheck`, ingresa un Vale de Reserva válido de 7 dígitos numéricos (`1234567`) y confirma la operación,
  * **Entonces** el sistema actualiza la PO a estado `3` (APROBADO), marca la obra en estado `4` (EN OBRA), debita el monto en `cuenta_opex_pex`, despacha la Orden de Servicio a SIOM, registra la auditoría en `log_planobra_po` y presenta la notificación exitosa refrescando la grilla.

* **Escenario 2: Bloqueo de Aprobación por Formato Inválido de Vale de Reserva (Excepción)**
  * **Dado que** el operador abre el modal `#modalVR` para registrar el vale de reserva,
  * **Cuando** ingresa una cadena de 5 dígitos (ej. `12345`) o deja el campo incompleto y pulsa `#botonContinuar`,
  * **Entonces** el sistema intercepta el evento en cliente, detiene el envío HTTP y emite la alerta `MSG-FIJ-602`: `"El vale de reserva debe tener 7 dígitos."`, manteniendo la modal abierta para corrección.

* **Escenario 3: Exportación de Vale de Datos de Materiales en Excel**
  * **Dado que** existe una PO OPEX aprobada en la grilla interactiva,
  * **Cuando** el usuario presiona el ícono `btnDownload` de la fila,
  * **Entonces** el sistema procesa la consulta de materiales SAP en backend y genera el archivo `.xls` para descarga directa en el navegador.
