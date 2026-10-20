---
flow_id: "FLUJO-HUB-017"
parent_flow: "FL-FIJ-HUB-001"
name: "Mantenimiento de Subproyectos y Proyectos (Red Fija y Más Despliegue)"
domain: "fija, mas_despliegue"
application: "Plan Obra 2.0 / HubLean"
version: "1.3.0"
status: "IN_REVIEW"
participants:
  - "sub_gestor"
  - "sub_orquestador"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-003"
route: "getMantSubProyecto"
permission_db_id: 427
fg_modulo: 3
---

# Flujo Oficial de Mantenimiento de Subproyectos y Proyectos (`getMantSubProyecto`)

> **Identificador del Flujo:** `FLUJO-HUB-017`  
> **Flujo Padre:** `FL-FIJ-HUB-001` (`Flujo Maestro HubLean`)  
> **Dominio de Negocio:** Red Fija (`fija`) / Más Despliegue (`mas_despliegue`)  
> **Sistema Orquestador:** HubLean (Módulo Configuración y Mantenimiento Maestros)  
> **Ruta Principal de Acceso:** `getMantSubProyecto` (`C_mant_subproyecto.php`)  
> **ID Permiso / Módulo BD:** `Permiso DB 427: SubProyecto` (`fg_modulo: 3`, Módulo Padre `426`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-002, RN-FIJ-003`

---

## 1. Objetivo y Alcance

### 1.1 Propósito Operativo
Gestión funcional, parametrización y administración consolidada del catálogo maestro de Proyectos y Subproyectos para los dominios de **Red Fija (`fija`)** y **Más Despliegue (`mas_despliegue`)**. Governa la selección de estaciones operativas (`subproyectoestacion`), gerencias responsables, promotores, banderas de automatización (diseño, atiende robot, OPEX, exención de firma EECC, Sirope, Sisego, adjudicación y aprobación automática), cuotas presupuestales de obras por fase anual (`subproyecto_fases_cant_itemplan`), la matriz de usuarios asignados a la firma digital (`usuario_x_subproyecto_valida_acta`) y la parametrización de elementos PEP SAP para proyectos de transporte.

### 1.2 Alcance
Aplica a la consulta, creación, modificación, inactivación y auditoría delta de Subproyectos tanto en Red Fija (vía modal `#mdlSubProyecto` de 2 pestañas) como en Más Despliegue (vía modal `#mdlSubProyectoMovil` de 3 pestañas: `Datos del Sub-Proyecto`, `Firmas del Sub-Proyecto` y `Opciones Adicionales`) desde la consola unificada `getMantSubProyecto`. Abarca la asociación de estaciones por tipo de planta (`tipoplanta` vs `tipoplanta_transporte`), la asignación de tipos de complejidad, capas de red, factores de medición y el registro inmutable en `log_subproyecto`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador HubLean / Mantenimiento** | Responsable (R) / Aprobador (A) | Crea y parametriza los subproyectos en los modales Fija y Móvil, asigna estaciones, gerencias, banderas de automatización, cupos por fase, opciones adicionales PEP y firmantes. |
| **Gestor de Proyectos / GETEC** | Consultado (C) | Revisa y convalida la asignación de presupuestos, estaciones operativas y estructuras de planta para Fija y Transporte. |
| **Sistema PlanObra HubLean** | Informado (I) | Ejecuta las validaciones de unicidad de nombre (`RN-FIJ-001`), aplica la vinculación de áreas/estaciones e inscribe la traza de auditoría delta. |

> 🔒 **Control de Acceso (SSOT):** Requiere **Perfil Gestor de Mantenimiento / Proyectos (Permiso DB 427: SubProyecto)** (Roles Autorizados: `ADMINISTRADOR`, `GESTOR DE OBRA`, `GESTOR INTEGRATEL`, `GESTOR GETEC`, `GESTOR PROYECTOS`).

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Diferenciado Fija vs Más Despliegue (Flowchart)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Unificada (/getMantSubProyecto)"]
        st_start(["🟢 Inicio: Acceso a Consola de Subproyectos"]) --> act_check_auth{"¿Sesión Activa y Permiso DB 427?"}
        act_check_auth -- "No" --> st_auth_err["🔴 Bloqueo Acceso (MSG-FIJ-001)"]
        act_check_auth -- "Sí" --> act_select_tab["📋 Seleccionar Pestaña de Dominio (#formFiltrar / #formFiltrarMovil)"]
        act_select_tab --> act_search["🔍 Filtrar por Proyecto o Subproyecto (#cmbProyecto / #cmbProyectoMovil)"]
        act_search --> act_render_grid["📊 Desplegar Grilla (#_tbSubproyecto o #_tbSubproyectoMovil)"]
    end

    subgraph sub_modals ["2. Formulación y Parametrización en Modales"]
        act_render_grid --> gw_domain{"❓ ¿Qué Dominio se está Parametrizando?"}

        gw_domain -- "Red Fija (2 Pestañas)" --> act_modal_fija["📦 Abrir Modal Fija (#mdlSubProyecto)<br>- Tab 1: Datos (TipoPlanta, Complejidad, Capa, FactorMedicion, Estación, 6 Banderas)<br>- Tab 2: Firmas (Roles TDP + Datatable EECC)"]

        gw_domain -- "Más Despliegue (3 Pestañas)" --> act_modal_movil["📱 Abrir Modal Más Despliegue (#mdlSubProyectoMovil)<br>- Tab 1: Datos (TipoPlanta, Estación, CódigoSitio, Sisego, OPEX, OCBolsa)<br>- Tab 2: Firmas (Roles TDP + Datatable EECC)<br>- Tab 3: Opciones Adicionales (Correlativo PEP2, Posición 1, Sin Contrata)"]

        act_modal_fija --> act_config_phases["📅 Configurar Cupos Planificados por Fase (#tbFase) y Firmas Digitales (#tbFirmaDigitalFija)"]
        act_modal_movil --> act_config_phases
    end

    subgraph sub_backend ["3. Persistencia y Auditoría Transaccional"]
        act_config_phases --> act_save["💾 Solicitar Guardado (#saveMantSubProyecto / #saveMantSubProyectoMovil)"]
        act_save --> gw_unique{"❓ ¿Nombre de Subproyecto Único en Proyecto?"}
        
        gw_unique -- "No" --> st_dup_err["🔴 Error: Nombre Duplicado (MSG-FIJ-002)"]
        st_dup_err --> act_config_phases

        gw_unique -- "Sí" --> proc_db["⚡ Insertar/Actualizar tablas subproyecto, subproyectoestacion, subproyecto_fases_cant_itemplan"]
        proc_db --> proc_log["📝 Registrar Auditoría Delta en log_subproyecto"]
        proc_log --> st_end(["🔴 Fin: Subproyecto Guardado Exitosamente"])
    end
```

### 2.2 Diagrama de Secuencia End-to-End (SequenceDiagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Administrador / Gestor de Proyectos
    participant UI as Consola Web v_mant_subproyecto
    participant C as Controlador C_mant_subproyecto
    participant M as Modelo m_mant_subproyecto
    participant DB as Base de Datos PostgreSQL / Aurora

    U->>UI: Accede a /getMantSubProyecto
    UI->>C: Carga inicial de datos index()
    C->>M: getCountPermisoByUsuarioPermiso(idPerfil, 427)
    M-->>C: Permiso Válido (>0)
    C->>M: Cargar selectores __buildCmbProyectoMantSub y __buildCmbProyectoMantSubMovil
    M-->>C: Listas de Proyectos Fija y Móvil
    C-->>UI: Renderiza vista v_mant_subproyecto

    alt Operación en Red Fija
        U->>UI: Abre modal #mdlSubProyecto (2 Pestañas) o edita (getDetalleMantSubProy)
        UI->>C: GET /getDetalleMantSubProy (idSubProyecto)
        C->>M: getEstacionesBySubProyecto, getInfoSubProyecto, getFasesBySubProyecto
        M-->>C: Estaciones Fija asociadas, Banderas Fija y Cupos
        C-->>UI: Popula modal #mdlSubProyecto (Tab 1: Datos, Tab 2: Firmas)
        U->>UI: Modifica estaciones, banderas y presiona Guardar (#btnSave)
        UI->>C: POST /saveMantSubProyecto (payload Fija)
        C->>M: countSubProyByDesc / insertSubProyecto / updateSubProyectoEstacion
    else Operación en Más Despliegue (Móvil)
        U->>UI: Abre modal #mdlSubProyectoMovil (3 Pestañas) o edita (getDetalleMantSubProyMovil)
        UI->>C: GET /getDetalleMantSubProyMovil (idSubProyecto)
        C->>M: getEstacionesBySubProyectoMovil, getInfoSubProyectoMovil
        M-->>C: Estaciones Móvil asociadas, Banderas Transporte (SISEGO, EECC, PEP2)
        C-->>UI: Popula modal #mdlSubProyectoMovil (Tab 1: Datos, Tab 2: Firmas, Tab 3: Opciones Adicionales)
        U->>UI: Modifica estaciones Móvil, banderas, correlativo PEP2 y presiona Guardar (#btnSaveMovil)
        UI->>C: POST /saveMantSubProyectoMovil (payload Móvil)
        C->>M: countSubProyByDescMovil / insertSubProyectoMovil / updateSubProyectoEstacionMovil
    end

    C->>M: insertLogSubProyecto / insertLogSubProyectoMovil
    M->>DB: Commit de Transacción SQL
    DB-->>M: Transacción Exitosamente Persistida
    M-->>C: OK
    C-->>UI: Retorna JSON {error: 0, msj: 'Se registró correctamente'}
    UI-->>U: Notifica éxito y refresca datatable
```

---

## 3. Catálogo de Componentes UI, Pestañas y Opciones de Desplegables

### 3.1 Estructura de Pestañas por Dominio en Modal "REGISTRAR / EDITAR SUBPROYECTO"

| Dominio | Pestaña Modal | Nombre Visible | Contenido y Controles Principales |
|:---|:---|:---|:---|
| **Red Fija (`FIJA`)** | Pestaña 1 | `Datos del Sub-Proyecto` | Proyecto, Subproyecto, Tipo Planta, Tiempo, Promotor, Realiza Diseño?, Complejidad, Capa, Factor Medición, Estación y 6 Checkboxes Operativos. |
| **Red Fija (`FIJA`)** | Pestaña 2 | `Firmas del Sub-Proyecto` | Checkbox `Permite firma de jefe EECC`, Tabla `FIRMA DIGITAL` (Gerente/Jefe/Supervisor) y Datatable `Firmantes como Jefe Empresa Colaboradora` (Añadir / Remover). |
| **Más Despliegue (`MOVIL`)** | Pestaña 1 | `Datos del Sub-Proyecto` | Proyecto, Subproyecto, Tipo Planta, Tiempo, Promotor, Estación, Checkboxes (`CÓDIGO DE SITIO`, `OPEX`, `SISEGO`, `OC BOLSA`) y Grilla de Cupos por Fase. |
| **Más Despliegue (`MOVIL`)** | Pestaña 2 | `Firmas del Sub-Proyecto` | Checkbox `Permite firma de jefe EECC`, Tabla `FIRMA DIGITAL` (Roles TDP) y Datatable de Firmantes EECC. |
| **Más Despliegue (`MOVIL`)** | Pestaña 3 | `Opciones Adicionales` | `[x] Correlativo especial para PEP2 (i)` (Banner: `Correlativo de pep2: 001`), `[ ] Establecer posición 1 (i)`, `[ ] SIN CONTRATA (i)`. |

### 3.2 Desglose de Desplegables y Opciones Seleccionables (`<select> / <option>`)

| Control UI | Dominio | Selector HTML / ID | Opciones Catalogadas Seleccionables |
|:---|:---|:---|:---|
| **`TIPO PLANTA`** | Red Fija | `#cmbTipoPlantaFija` | `PLANTA EXTERNA`, `PLANTA INTERNA` |
| **`TIPO PLANTA`** | Más Despliegue | `#cmbTipoPlantaMovil` | `MOVIL`, `ENERGIA`, `TRANSPORTE`, `REDES IP`, `CORE IP`, `FIJA` |
| **`TIPO DE COMPLEJIDAD`** | Red Fija | `#cmbTipoComplejidadFija` | `BAJA`, `MEDIA`, `ALTA`, `SIN DISEÑO`, `GENÉRICO` |
| **`CAPA`** | Red Fija | `#cmbCapaFija` | `CALIDAD Y ACCESO FIJO`, `FIJA`, `MOVIL`, `OBRA PUBLICA`, `PLANTA EXTERNA`, `REDES IP` |
| **`TIPO FACTOR DE MEDICIÓN`** | Red Fija | `#cmbTipoFacMedFija` | `UIP`, `TROBA`, `CTO`, `OBRA`, `DEPARTAMENTO`, `SIN FACTOR DE MEDICION` |
| **`REALIZA DISEÑO?`** | Red Fija | `#checkSinDiseno` | `SÍ`, `NO` |
| **`TIEMPO`** | Ambos | `#cmbTiempoFija` / `#cmbTiempoMovil` | `30 days`, `60 days`, `90 days`, `120 days`, `180 days` |

### 3.3 Matriz de Banderas Operativas (Checkboxes en Modal Datos)

| Checkbox / Banderas | Dominio | Selector ID | Significado Operativo de Negocio |
|:---|:---:|:---|:---|
| `APROBACIÓN VR AUTOMÁTICA` | Fija | `#checkAprobAuto` | Habilita la aprobación automática de Vales de Reserva. |
| `PAQUETIZADO?` | Fija | `#checkPaquetizado` | Define la liquidación por paquete cerrado de partidas. |
| `ROBOT OC?` | Fija | `#checkFlgRobot` | Habilita la emisión automatizada de Órdenes de Compra por Bot RPA. |
| `ADJUDICACIÓN AUTOMÁTICA` | Fija | `#checkAdjAutomatica` | Habilita la adjudicación directa de contratista. |
| `OPEX?` | Ambos | `#checkOpex` / `#checkOpexMovil` | Define si opera con presupuesto de Gasto Operativo (OPEX) o CAPEX. |
| `SIROPE?` | Fija | `#checkSirope` | Habilita exención/validación con el sistema Sirope. |
| `CÓDIGO DE SITIO?` | Móvil | `#checkSCodigoSitio` | Exige la vinculación del código único de estación/torre móvil. |
| `SISEGO?` | Móvil | `#checkSisegoMovil` | Habilita la recepción y sincronización automática de tramas desde SISEGO. |
| `OC BOLSA?` | Móvil | `#checkOCBolsa` | Habilita la emisión de Orden de Compra por bolsa de subproyecto. |

### 3.4 Estructura del Modal "LOG SUBPROYECTO" (Historial de Auditoría Delta)

| Columna Datatable | Nombre Visible | Tipo de Contenido | Función de Auditoría |
|:---|:---|:---|:---|
| `USUARIO REG.` | `USUARIO REG.` | Texto | Nombre y apellido del usuario que registró el cambio (ej: `ANGELA PARRILLA`, `JOSE HUMBERTO ROMERO`). |
| `FECHA REG.` | `FECHA REG.` | Timestamp | Fecha y hora exacta de la transacción (`YYYY-MM-DD HH:MM:SS`). |
| `TRANSSACCIÓN` | `TRANSSACCIÓN` | Texto | Tipo de movimiento (`REGISTRO NUEVO`, `ACTUALIZA SUPROYECTO`, `UPDATE`). |
| `MOVIMIENTO` | `MOVIMIENTO` | Payload JSON | Registro JSON del delta completo de atributos modificados (ej: `{"subProyectoDesc":"FZA CABALLOCOCHA","tiempo":"90 days","idProyecto":"110","idTipoPlanta":"2","paquetizado_fg":"1","estado":1,"flg_opex":"1"...}`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

Esta matriz consolida las respuestas de control y códigos unívocos catalogados para el mantenimiento de subproyectos.

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sin Permiso DB 427 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a pantalla de autenticación | Redirección automática a Login (`redirect('login')`) |
| Intento de registrar un subproyecto con descripción ya existente | `MSG-FIJ-002` | `countSubProyByDesc > 0` | Operaciones / Proyectos | Bloqueo preventivo en modal y resaltado del campo nombre | "Hubo un error al recibir el subproyecto a editar. El nombre de subproyecto ya existe." |
| Expiración o invalidez de la sesión del usuario durante el guardado | `MSG-FIJ-003` | `Session Expired` | Autenticación / Seguridad | Interrupción transaccional y recarga de página | "Su sesión ha expirado, ingrese nuevamente!!" |
| Error al recuperar la lista de estaciones o datos del proyecto | `MSG-FIJ-004` | `Data Retrieval Error` | Mantenimiento / Backend | Modal de alerta con mensaje de excepción | "Hubo un error al traer la data del subproyecto o de sus estaciones asociadas." |
| Error durante el commit transaccional en base de datos | `MSG-ERR-500` | `trans_rollback` | Equipo DevSecOps / SRE | Rollback automático de cambios en tablas afectadas | "Hubo un error al procesar la transacción en el servidor. Contacte a soporte." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC de Acceso | Verificación obligatoria de Permiso DB 427 en la sesión del usuario para acceder a la administración de subproyectos Fija y Móvil. |
| **`RN-GLO-002`** | Audit Log Delta Inmutable | Registro obligatorio de cada modificación de estaciones, banderas, cupos por fase o firmantes en la tabla `log_subproyecto`. |
| **`RN-FIJ-001`** | Unicidad de Nombre de Subproyecto | Un subproyecto no puede registrarse con una descripción que ya exista dentro del mismo proyecto macro (`countSubProyByDesc == 0`). |
| **`RN-FIJ-002`** | Asociación Obligatoria de Estaciones | Todo subproyecto activo debe contar con al menos una estación operativa asociada en `subproyectoestacion` para permitir la creación de obras/Itemplan. |
| **`RN-FIJ-003`** | Diferenciación de Tipo de Planta Fija vs Transporte | Los subproyectos Fija consumen el catálogo `tipoplanta`, mientras que los de Más Despliegue consumen `tipoplanta_transporte` con validaciones SISEGO y elementos PEP2 SAP. |

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Parametrización de Subproyectos Red Fija en Modal de 2 Pestañas
* **Propósito Operativo:** Permitir el alta y edición de subproyectos de Red Fija en el modal `#mdlSubProyecto`, configurando la Pestaña 1 (`Datos del Sub-Proyecto`: Tipo Planta, Complejidad, Capa, Factor Medición, Estaciones, 6 Checkboxes) y la Pestaña 2 (`Firmas del Sub-Proyecto`: Roles TDP y Datatable EECC con acciones Añadir/Remover).
* **Criterios de Entrada (Filtros / Datos):** ID Proyecto, Nombre Subproyecto, Tipo Planta Fija, Complejidad, Capa, Factor Medición, Estaciones Fija y Selección de Firmantes TDP/EECC.
* **Lógica de Decisión y Reglas de Negocio:** Validar unicidad de nombre (`RN-FIJ-001`), vincular áreas-estación en `subproyectoestacion` (`RN-FIJ-002`) y actualizar la matriz de firmas digitales.
* **Resultado y Efecto de Negocio:** Subproyecto Fija registrado/actualizado en BD, habilitado para la generación de Itemplan y registrado en `log_subproyecto`.
* 📌 *Traza Legacy de Verificación:* Métodos `getDetalleMantSubProy()` y `saveMantSubProyecto()` en `C_mant_subproyecto.php`.

#### Capacidad 2: Parametrización de Subproyectos Más Despliegue en Modal de 3 Pestañas
* **Propósito Operativo:** Permitir la administración de subproyectos del dominio Más Despliegue en el modal `#mdlSubProyectoMovil`, configurando Pestaña 1 (`Datos`: Estaciones Móvil, Banderas `Código de Sitio`, `OPEX`, `SISEGO`, `OC Bolsa`), Pestaña 2 (`Firmas`) y Pestaña 3 (`Opciones Adicionales`: Correlativo PEP2, Posición 1, Sin Contrata).
* **Criterios de Entrada (Filtros / Datos):** ID Proyecto Móvil, Nombre Subproyecto, Tipo Planta Transporte, Estaciones Móvil, Flag SISEGO, Flag Código de Sitio y Correlativo PEP2 SAP.
* **Lógica de Decisión y Reglas de Negocio:** Consumir el catálogo `tipoplanta_transporte` (`RN-FIJ-003`), asociar estaciones móviles, inyectar banderas SISEGO y definir la regla de correlativo PEP2 en SAP.
* **Resultado y Efecto de Negocio:** Subproyecto Móvil configurado para la recepción de tramas de obras de transporte y registrado en `log_subproyecto`.
* 📌 *Traza Legacy de Verificación:* Métodos `getDetalleMantSubProyMovil()` y `saveMantSubProyectoMovil()` en `C_mant_subproyecto.php`.

#### Capacidad 3: Planificación Presupuestal de Obras por Fase / Año (Tabla tbFase)
* **Propósito Operativo:** Asignar el cupo máximo planificado de Itemplan (`cantItemPlan`) registrables por fase anual para un subproyecto determinado.
* **Criterios de Entrada (Filtros / Datos):** ID Subproyecto, Nombre de Fase (e.g., '2017' a '2026+') y Cantidad Planificada.
* **Lógica de Decisión y Reglas de Negocio:** Comparar cantidad planificada contra cantidad registrada actual (`cantRegistrada`). Si la cantidad registrada supera el cupo, bloquear incremento o emitir alerta.
* **Resultado y Efecto de Negocio:** Actualización o inserción en la tabla `subproyecto_fases_cant_itemplan` controlando la creación de nuevas obras en PlanObra.
* 📌 *Traza Legacy de Verificación:* Métodos `makeHTMLTablaFases()`, `insertSubProyFaseCantPlanificada()` y `updateSubProyFaseCantPlanificada()`.

#### Capacidad 4: Asignación de Roles Directivos y Matriz de Firma Digital TDP y EECC
* **Propósito Operativo:** Parametrizar la lista de usuarios autorizados (Gerente TDP, Jefe TDP, Supervisor TDP y Jefes EECC) para la firma digital de actas Capex/Opex asociadas al subproyecto.
* **Criterios de Entrada (Filtros / Datos):** ID Subproyecto, Checkbox `Permite firma de jefe EECC`, Rol TDP e ID Usuario.
* **Lógica de Decisión y Reglas de Negocio:** Validar la existencia del usuario activo e insertar la relación en `usuario_x_subproyecto_valida_acta`, permitiendo añadir o remover firmantes EECC dinámicamente.
* **Resultado y Efecto de Negocio:** Habilitación de la secuencia de firmas digitales en las bandejas de actas Capex/Opex para las obras hijas del subproyecto.
* 📌 *Traza Legacy de Verificación:* Métodos `makeHTMLTablaUsuarioFirmaDigital()`, `insertConfigUsuarioFirma()` y `getUsuarioFirmaBySubproyecto()`.

#### Capacidad 5: Inactivación, Reactivación y Log de Auditoría Delta (log_subproyecto)
* **Propósito Operativo:** Cambiar el estado operacional de un subproyecto (ACTIVO / INACTIVO) y consultar la traza inalterable de auditoría histórica de modificaciones en el modal `LOG SUBPROYECTO`.
* **Criterios de Entrada (Filtros / Datos):** ID Subproyecto, Nuevo Estado (`estado`: 0 o 1) y sesión del usuario activo.
* **Lógica de Decisión y Reglas de Negocio:** Cambiar estado en `subproyecto`, registrar evento de auditoría delta (`RN-GLO-002`) con JSON del movimiento en `log_subproyecto`.
* **Resultado y Efecto de Negocio:** Bloqueo/habilitación de creación de obras para el subproyecto y renderizado de la grilla de auditoría `#tbLog`.
* 📌 *Traza Legacy de Verificación:* Métodos `inactivarSubProyectoFija()`, `reactivarSubProyecto()`, `getLogSubProyFija()` y `getLogSubProyMovil()`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
La configuración de subproyectos en esta consola gobierna directamente la creación de Itemplan en los módulos de obra de Fija y Más Despliegue, la validación de presupuestos por fase anual, la habilitación de firmas digitales de actas en las bandejas Capex/Opex y el enrutamiento de automatizaciones RPA/SISEGO y elementos PEP2 en SAP.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con el Permiso DB 427, *cuando* completa la parametrización en el modal correspondiente (Fija `#mdlSubProyecto` de 2 pestañas o Móvil `#mdlSubProyectoMovil` de 3 pestañas), asigna estaciones, opciones de desplegables, banderas y cuotas por fase, y presiona Guardar, *entonces* el sistema convalida la unicidad de nombre (`RN-FIJ-001`), persiste los datos transaccionalmente, registra la traza de auditoría en `log_subproyecto` y refresca la consola.
* **Escenario de Excepción / Nombre Duplicado:** *Dado que* el usuario intenta registrar un subproyecto con una descripción existente en el mismo proyecto, *cuando* presiona Guardar, *entonces* el sistema aplica la validación `RN-FIJ-001`, cancela la transacción y presenta la alerta descriptiva catalogada (`MSG-FIJ-002`).
