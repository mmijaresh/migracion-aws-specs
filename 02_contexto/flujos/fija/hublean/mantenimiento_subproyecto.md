---
flow_id: "FLUJO-HUB-018"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Mantenimiento de SubProyectos (Fija y +Despliegue / Móvil)"
route: "getMantSubProyecto"
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-003
  - RN-FIJ-004
  - RN-FIJ-005
  - RN-FIJ-006
  - RN-FIJ-041
  - RN-GLO-002
participants:
  - "Gestor de Arquitectura de Red / Subproyectos"
  - "Especialista de Ingeniería y Mantenimiento O&M"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-087"
---

# Especificación de Flujo de Proceso: Mantenimiento de SubProyectos (Fija y +Despliegue / Móvil)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, parametrización, control de capacidad por fase y gobernanza operacional del catálogo maestro de Subproyectos (`getMantSubProyecto`). Permite la configuración de atributos de ingeniería, complejidad de diseño, banderas de automatización RPA/SIOM/SIROPE, imputación contable CAPEX/OPEX, asignación de perfiles de firma digital y control de cupos anualmente planificados.

### 1.2 Alcance y Pestañas Operativas
Aplica a la consulta, creación, modificación e inactivación de subproyectos en la vista física `v_mant_subproyecto.php`, el controlador `C_mant_subproyecto.php` y el modelo `M_mant_subproyecto.php`. La consola está dividida en **2 pestañas de dominio operativo (`nav-tabs`)**:

1. **Pestaña SubProyectos FIJA (`#subproyecto_fija`)**:
   - Grilla `#_tbSubproyecto`: Muestra subproyectos de la infraestructura Fija (`db_fija`).
   - Modal `#titModalSubproyFija` (o `modalEditarMantSubproyecto`): Configuración de costo MO (`inputCostoMo`), tipo de planta (`cmbTipoPlantaFija`), complejidad de diseño, banderas de automatización (`checkAprobAuto`, `checkPaquetizado`, `checkFlgRobot`, `checkSiom`, `checkSirope`, `checkOpex`, `checkJefeEECCFija`), fases activas (`tbFase`) y padrón de firmantes digitales (`usuario_x_subproyecto_valida_acta`).
   - Bitácora `#titModalLogSubproyFija`: Despliega el historial auditado en `tbLogFija`.
2. **Pestaña SubProyectos +DESPLIEGUE / MÓVIL (`#subproyecto_movil`)**:
   - Grilla `#_tbSubproyectoMovil`: Muestra subproyectos de infraestructura Móvil y Transporte (`db_transporte`).
   - Modal `#titModalSubproyMovil`: Configuración de código de sitio (`checkSCodigoSitio`), banderas OPEX (`checkOpexMovil`), SISEGO (`checkSisegoMovil`), Orden de Compra Bolsa (`checkOCBolsa`, `txtOrdenCompra`, `txtCesta`), contratas (`checkSinContrata`), PEPs y Posiciones Adicionales (`pep1`, `posicion1`), fases (`tbFaseMovil`) y firmantes.
   - Bitácora `#titModalLogSubproyMovil`: Despliega el historial auditado en `tbLogMovil`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Gestor de Arquitectura / Subproyectos** | Responsable (R) / Aprobador (A) | Parametriza atributos de subproyecto, define costo MO, activa banderas de automatización y asigna cupos. |
| **Especialista de Mantenimiento O&M** | Consultado (C) | Configura las reglas de cotización O&M (Especiales / Rutas / Ordinarios) y perfiles de firmantes EECC. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida no duplicidad, controla cupos de fases, persiste en `subproyecto` e inscribe trazabilidad en `log_mant_subproyecto`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Completo de Mantenimiento de SubProyecto (Fija y Móvil)
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Mantenimiento de SubProyecto (getMantSubProyecto)"] --> B["Carga Inicial de Consola y Navegador por Pestañas (#subproyecto_fija / #subproyecto_movil)"]
    B --> C{"¿Selección de Dominio Operativo?"}
    
    C -- "Pestaña SubProyectos FIJA (#subproyecto_fija)" --> D1["Consultar Grilla _tbSubproyecto (Proyecto, Tipo Planta, Costo MO, Banderas RPA/SIOM)"]
    C -- "Pestaña SubProyectos MÓVIL (#subproyecto_movil)" --> D2["Consultar Grilla _tbSubproyectoMovil (Promotor, Estación, OC Bolsa, Cesta, PEPs)"]
    
    D1 --> E1{"¿Operación Seleccionada en SubProyecto FIJA?"}
    D2 --> E2{"¿Operación Seleccionada en SubProyecto MÓVIL?"}
    
    E1 -- "Editar Parámetros FIJA" --> F1["Abrir Modal #titModalSubproyFija (inputCostoMo, cmbTipoPlantaFija, checkAprobAuto, checkFlgRobot, checkOpex)"]
    E1 -- "Configurar Fases y Firmantes FIJA" --> F2["Cargar Grilla tbFase (Cupos Anuales) y Asignar Usuarios Firma Digital (usuario_x_subproyecto_valida_acta)"]
    E1 -- "Consultar Bitácora FIJA" --> F3["Desplegar Modal titModalLogSubproyFija y Grilla tbLogFija"]
    
    E2 -- "Editar Parámetros MÓVIL" --> F4["Abrir Modal #titModalSubproyMovil (checkSCodigoSitio, checkOpexMovil, txtOrdenCompra, txtCesta, pep1, posicion1)"]
    E2 -- "Configurar Fases y Firmantes MÓVIL" --> F5["Cargar Grilla tbFaseMovil y Asignar Firmantes Digitales Transporte"]
    E2 -- "Consultar Bitácora MÓVIL" --> F6["Desplegar Modal titModalLogSubproyMovil y Grilla tbLogMovil"]
    
    F1 --> G1{"¿Validación de Campos FIJA Exitosa?"}
    G1 -- "No: Costo MO Invalido o Faltan Selecciones" --> H1["🔴 Notificación: 'Debe ingresar un costo unitario de mano de obra válido (>0) y seleccionar el tipo de planta'"]
    G1 -- "Sí: Campos Conformes" --> G2{"¿Capacidad de Cupos por Fase Validados en subproyecto_fase?"}
    
    G2 -- "No: Cupos Inconsistentes" --> H2["🔴 Notificación: 'La cantidad planificada por fase no puede ser menor a las obras ya registradas'"]
    G2 -- "Sí: Capacidad Ok" --> H3["Persistir Atributos de Subproyecto FIJA en Tabla subproyecto, Actualizar subproyecto_fase e Inscribir Bitácora log_mant_subproyecto"]
    H3 --> I1["🟢 Notificación: 'SubProyecto Fija y sus parámetros de automatización actualizados correctamente'"]
    
    F4 --> G3{"¿Validación de Campos MÓVIL Exitosa?"}
    G3 -- "No: Faltan Orden Compra / Cesta" --> H4["🔴 Notificación: 'Complete los campos obligatorios de Orden de Compra y Cesta'"]
    G3 -- "Sí: Campos Conformes" --> H5["Persistir Configuración MÓVIL (OC Bolsa, Cesta, PEPs) en Tabla subproyecto e Inscribir log_mant_subproyecto"]
    H5 --> I2["🟢 Notificación: 'SubProyecto Móvil actualizado correctamente'"]
    
    I1 --> J1["Cerrar Modal e Recargar Grilla Server-Side (_tbSubproyecto / _tbSubproyectoMovil)"]
    I2 --> J1
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectProyecto` | Desplegable (Select2) | Proyecto Fija | Filtra subproyectos por proyecto macro Fija. |
| `cmbProyFijaEdit` | Desplegable (Select2) | Proyecto Fija Edición | Asigna el proyecto madre del subproyecto en edición. |
| `cmbTipoPlantaFija` | Desplegable (Select2) | Tipo Planta Fija | Define la tipología de red (`Planta Externa`, `Planta Interna`). |
| `cmbTiempoFija` | Desplegable (Select2) | Tiempo SLA Fija | Define el plazo estándar de ejecución en días. |
| `inputCostoMo` | Campo Numérico | Costo Unitario MO | Costo base de mano de obra para valorizaciones (`costo_mo`). |
| `checkSinDiseno` | Casilla de Verificación | Sin Diseño | Exime al subproyecto de la etapa de diseño de ingeniería. |
| `checkAprobAuto` | Casilla de Verificación | Aprobación Automática | Habilita aprobación automática de cotizaciones (`flg_aprob_auto`). |
| `checkPaquetizado` | Casilla de Verificación | Paquetizado | Activa tarifario por partidas paquetizadas PQT (`flg_paquetizado`). |
| `checkFlgRobot` | Casilla de Verificación | Robot RPA | Asigna la creación de obras a la cola automatizada RPA (`flg_robot`). |
| `checkSiom` | Casilla de Verificación | Sincronización SIOM | Activa integración asíncrona de liquidación con SIOM (`flg_siom`). |
| `checkSirope` | Casilla de Verificación | Tramas SIROPE | Habilita el reenvío de tramas de obra a SIROPE (`flg_sirope`). |
| `checkOpex` | Casilla de Verificación | Imputación OPEX | Clasifica el subproyecto como gasto operativo OPEX (`flg_opex`). |
| `checkJefeEECCFija` | Casilla de Verificación | Firma Jefe EECC | Exige firma prioritaria del Jefe EECC (Rol 3) (`flg_jefe_eecc`). |
| `checkSCodigoSitio` | Casilla de Verificación | Sin Código Sitio | Permite crear obras Móvil sin código de sitio asignado. |
| `checkOpexMovil` | Casilla de Verificación | OPEX Móvil | Imputación OPEX para proyectos de transporte/móvil. |
| `checkOCBolsa` | Casilla de Verificación | OC Bolsa | Habilita el uso de bolsa de Orden de Compra. |
| `txtOrdenCompra` | Campo de Entrada | Orden de Compra | Número de OC pre-asignada al subproyecto. |
| `txtCesta` | Campo de Entrada | Cesta SAP | Número de cesta contable en SAP. |
| `pep1` | Campo de Entrada | Elemento PEP | Código de elemento PEP para imputación presupuestal SAP. |
| `posicion1` | Campo de Entrada | Posición PEP | Número de posición contable del elemento PEP. |
| `btnSave` | Botón de Acción | Guardar Subproyecto Fija | Invocación de guardado previa comprobación de costo MO y fases. |
| `btnSaveMovil` | Botón de Acción | Guardar Subproyecto Móvil | Invocación de guardado previa comprobación de OC y Cesta. |
| `tbFase` | Grilla DataTables | Capacidades por Fase FIJA | Muestra y edita los cupos anualmente planificados por fase (`subproyecto_fase`). |
| `tbFaseMovil` | Grilla DataTables | Capacidades por Fase MÓVIL | Muestra y edita los cupos anualmente planificados para Móvil. |
| `tbLogFija` | Grilla DataTables | Bitácora Audit FIJA | Historial de modificaciones de parámetros Fija (`log_mant_subproyecto`). |

### 3.2 Campos y Datos de Negocio (Grillas Físicamente Asociadas)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `proyecto` | PROYECTO | Texto | Nombre del proyecto macro al que pertenece el subproyecto. |
| `subproyecto` | SUBPROYECTO | Texto | Nombre descriptivo del subproyecto. |
| `tipo_planta` | TIPO PLANTA | Texto | Tipología de red (`Planta Externa` / `Planta Interna`). |
| `costo_mo` | COSTO MO | Decimal | Costo unitario base de mano de obra para liquidación. |
| `paquetizado` | PAQUETIZADO | Indicador (0/1) | Define si opera con tarifario paquetizado PQT. |
| `estado` | ESTADO | Texto | Estado operativo (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | UI Controls | Botones `Editar Parámetros`, `Ver Fases`, `Ver Firmantes` y `Ver Bitácora`. |

### 3.3 Estructura de Campos Exportados en Excel (`exportarMantSubProyecto`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `PROYECTO` | Nombre de proyecto macro | `proyecto.proyectoDesc` |
| `SUBPROYECTO` | Nombre de subproyecto | `subproyecto.subProyectoDesc` |
| `TIPO_PLANTA` | Tipo de planta de red | `tipo_planta.tipoPlantaDesc` |
| `COSTO_MO` | Costo unitario base de mano de obra | `subproyecto.costo_mo` |
| `FLG_APROB_AUTO` | Indicador de aprobación automática | `subproyecto.flg_aprob_auto` |
| `FLG_ROBOT` | Indicador de automatización RPA | `subproyecto.flg_robot` |
| `ESTADO` | Estado del subproyecto (`ACTIVO`/`INACTIVO`) | `subproyecto.estado` |

---

## 4. Puntos de Integración Asíncrona

- **Gestión de Capacidades por Fase:** Inserción y actualización dinámica en `subproyecto_fase` al modificar cupos planificados en `tbFase`.
- **Padrón de Firmantes Digitales:** Vinculación de usuarios con perfil de firma digital en `usuario_x_subproyecto_valida_acta` (`addSingToSp` / `removeSingToSp`).
- **Bitácora de Trazabilidad:** Inserción automática en `log_mant_subproyecto` capturando el `id_usuario`, `fecha_registro` y tramado Respuesta Backend de banderas modificadas.

---

## 5. Reglas de Negocio Vinculadas (Heredadas de Historias HU-FIJ-001 a 021)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-001` | Filtros Relacionales y Jerarquía | Permite la selección en cascada Proyecto $
ightarrow$ Subproyecto $
ightarrow$ Fase $
ightarrow$ Estación. | INICIAL | FILTRADO |
| `RN-FIJ-002` | Ciclo de Vida e Inactivación | La inactivación de un subproyecto impide crear nuevos Itemplans, pero mantiene obras vigentes en ejecución. | ACTIVO | INACTIVO |
| `RN-FIJ-003` | Parámetros de Ingeniería | Define el catálogo de estaciones (hasta 28 estaciones) y complejidad de diseño. | CONFIGURANDO | CONFIGURADO |
| `RN-FIJ-004` | Motor de Banderas de Automatización | Gobernante de integración RPA (`flg_robot`), SIOM (`flg_siom`), SIROPE (`flg_sirope`) y Paquetizado PQT (`flg_paquetizado`). | PARAMETRIZANDO | ACTIVADO |
| `RN-FIJ-005` | Control de Capacidad por Fase | Valida que la cantidad planificada por fase no sea inferior a la cantidad de obras registradas en `planobra`. | CAPACIDAD OK | CAPACIDAD EXCEDIDA |
| `RN-FIJ-006` | Circuito de Firmas Digitales | Si `flg_jefe_eecc = 1`, exige la firma prioritaria del Jefe EECC (Rol 3) antes de habilitar la supervisión. | PENDIENTE EECC | PENDIENTE SUPERVISOR |
| `RN-FIJ-041` | Motor de Tipificación O&M | Clasifica el subproyecto en Proyectos Especiales (cotización PDF obligatoria + Costo MO > 0), Rutas (partida 23109-6 sin PDF) u Ordinarios OPEX. | ALTA O&M | TIPIFICADO |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_pqt_mantenimiento/C_mant_subproyecto.php`
- **Vista Físicamente Asociada:** `application/views/vf_pqt_mantenimiento/v_mant_subproyecto.php`
- **Modelos SQL Asociados:** `M_mant_subproyecto.php`, `M_subproyecto_fases_cant_itemplan.php`, `M_Subproyecto.php`, `M_SubproyectoOptions.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `saveMantSubProyecto()`
- **Propósito:** Valida el costo unitario de mano de obra (`inputCostoMo > 0`), actualiza las banderas de automatización en `subproyecto`, persiste la capacidad por fases en `subproyecto_fase` e inscribe la bitácora en `log_mant_subproyecto`.

#### Método Físico: `saveMantSubProyectoMovil()`
- **Propósito:** Valida Orden de Compra y Cesta contable, actualiza la configuración de subproyecto Móvil (`checkSCodigoSitio`, `checkOpexMovil`, `pep1`, `posicion1`) e inscribe el registro en `log_mant_subproyecto`.

#### Método Físico: `addSingToSp()` / `removeSingToSp()`
- **Propósito:** Asigna o remueve usuarios autorizados para firma digital en la tabla `usuario_x_subproyecto_valida_acta`.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-087`**: Administración de SubProyectos y Parámetros HubLean (Estado: Draft)
