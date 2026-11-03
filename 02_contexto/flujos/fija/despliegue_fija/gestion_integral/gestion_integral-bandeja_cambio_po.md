---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_BANDEJA_CAMBIO_PO"
name: "Gestion Integral Bandeja Cambio Po"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
legacy_trace:
  route: "getBandejaCambioPo"
  permission_db_id: 186
  controller: "controllers/cf_plan_obra/C_bandeja_cambio_po.php"
  legacy_view: "views/vf_plan_obra/v_bandeja_cambio_po.php"
  legacy_model: "models/mf_plan_obra/M_bandeja_cambio_po.php"
participants:
  - "GESTOR DE OBRA [ID: 92]"
  - "JEFE DE OBRA EECC [ID: 91]"
  - "VALIDADOR PQT [ID: 51]"
  - "GESTOR VR [ID: 78]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-028"
  - "RN-FIJ-060"
---

# Gestion Integral Bandeja Cambio Po (`getBandejaCambioPo`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_BANDEJA_CAMBIO_PO`  
> **Flujo Orquestador Padre:** [`consulta_obras_itemplan.md`](./consulta_obras_itemplan.md)  
> **Dominio de Negocio:** `fija` | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_plan_obra/C_bandeja_cambio_po.php`  
> **Vista de Interfaz:** `views/vf_plan_obra/v_bandeja_cambio_po.php`  
> **Modelo Transaccional:** `models/mf_plan_obra/M_bandeja_cambio_po.php`  
> **Permiso DB:** `Permiso DB 186: "Cambio PO Diseño"` (Módulo: `2 - Red Fija`, Menú Padre: `237 - Gestion Integral`)  
> **Ruta Endpoint:** `getBandejaCambioPo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-028`, `RN-FIJ-060`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, gobernar y auditar el procedimiento operacional de **Cambio de Orden de Pedido (PO) y Emisión de PO por Complejidad de Diseño** en obras de Red Fija, accesible mediante la ruta `getBandejaCambioPo`. Esta consola permite a los perfiles de ingeniería y supervisión registrar solicitudes de cambio de PO por estación de diseño, evaluar la complejidad técnica de la red (estándar o con elementos de amplificación y trobas en tecnología coaxial HFC) y autorizar la generación atómica de nuevas Órdenes de Pedido de diseño con sus partidas tarifarias asociadas, garantizando el cumplimiento de los prerrequisitos de liquidación y provisión de materiales.

### 1.2 Matriz RACI de Responsabilidades
| Actividad Operativa / Hito | GESTOR DE OBRA [ID: 92] | JEFE DE OBRA EECC [ID: 91] | VALIDADOR PQT [ID: 51] | GESTOR VR [ID: 78] | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Validación de Permiso** | **A / R** | C | I | I | **S** (Valida Permiso DB 186, Padre 237, Módulo 2) |
| **2. Búsqueda de Itemplan y Carga de Estaciones** | **A / R** | C | I | I | **S** (Filtra estaciones de diseño aplicables a la obra) |
| **3. Asociación y Registro de Solicitud de Cambio** | **A / R** | C | I | I | **S** (Persiste registro en bandeja operativa `po_cambio`) |
| **4. Evaluación de Complejidad de Diseño (HFC/Trobas)** | **R** | C | **A** | I | **S** (Valida tipo de complejidad y parámetros de red) |
| **5. Emisión Atómica de Nueva PO de Complejidad** | I | C | **A** | I | **S** (Invoca función transaccional de emisión de PO) |
| **6. Auditoría y Actualización de Bandeja** | I | I | I | I | **S** (Refresca grilla operativa y notifica al usuario) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Reglas Bloqueantes
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 186** (`Cambio PO Diseño`), subordinado al menú padre `237` (`Gestion Integral`) en el Módulo Paquetizado (`2`). Perfiles SSOT autorizados: `GESTOR DE OBRA [ID: 92]`, `JEFE DE OBRA EECC [ID: 91]`, `VALIDADOR PQT [ID: 51]`, `GESTOR VR [ID: 78]`, `ADMINISTRADOR [ID: 4]`.
2. **Itemplan Válido Registrado:** El código de obra digitado debe contar con 13 caracteres de longitud y existir en el maestro `planobra`.
3. **Estado de Obra Elegible:** Para la emisión de la PO por complejidad, la obra debe encontrarse en estado apto o liquidado según la tipología del subproyecto.
4. **Prerrequisito de PO Material:** El expediente debe contar con Orden de Pedido de material generada previamente cuando la regla del subproyecto lo requiera.
5. **No Duplicidad de PO Diseño:** No debe existir una PO de diseño previamente emitida para la misma estación en el Itemplan.
6. **Configuración Tarifaria Vigente:** Las partidas presupuestales de complejidad deben encontrarse parametrizadas en el catálogo de tarifas para el tipo de complejidad seleccionado.

### 2.2 Inventario de Entidades y Tablas del Dominio Afectadas
| Entidad / Tabla | Tipo de Operación | Atributos Críticos Afectados | Propósito Operativo |
|---|:---:|---|---|
| `po_cambio` | Registrar Transacción / Consultar Registros | `itemplan`, `idEstacion`, `codigo_po`, `fecha_registro`, `idUsuario` | Registro operativo de solicitudes de cambio de PO en la bandeja. |
| `planobra` | Consultar Registros | `itemplan`, `idSubProyecto`, `idEstadoPlan` | Datos maestros de la obra y subproyecto ejecutor. |
| `subproyecto` | Consultar Registros | `idSubProyecto`, `subProyectoDesc`, `idTipoComplejidad`, `idProyecto` | Parámetros de complejidad y tipología de proyecto. |
| `estacion` | Consultar Registros | `idEstacion`, `estacionDesc` | Identificación de la estación de diseño asignada. |
| `planobra_po` | Consultar Registros / Registrar Transacción | `codigo_po`, `itemplan`, `idEstacion`, `costo_total` | Maestro de Órdenes de Pedido y emisión de nueva PO de diseño. |
| `detalleplan` | Consultar Registros | `poCod`, `itemplan` | Trazabilidad del detalle operacional de la orden en el plan. |
| `central` | Consultar Registros | `idCentral`, `codigo`, `tipoCentralDesc` | Catálogo de centrales para contexto zonal de la obra. |

### 2.3 Catálogo Maestro de Estaciones Técnicas del Dominio Fija
El sistema evalúa las estaciones técnicas sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC (Parámetro Amplificadores) |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido, empalmes y Trobas HFC) |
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

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Bandeja de Cambio de PO y Emisión por Complejidad
1. **Paso 1 (Captura de Itemplan y Carga de Estaciones):**  
   El gestor accede a `getBandejaCambioPo` e ingresa el código de 13 caracteres en `#inputItemplan`. Al completar los 13 dígitos, el sistema consulta dinámicamente y puebla el selector `#cmbEstacion` con las estaciones de diseño válidas para la obra.
2. **Paso 2 (Selección de Estación y PO Vigente):**  
   El usuario selecciona la estación deseada en `#cmbEstacion`. El sistema consulta las Órdenes de Pedido de diseño existentes y las despliega en `#cmbPo` dentro del contenedor `#contCmbPo`. Si la obra no registra PO previa, el selector se oculta permitiendo registrar una solicitud para nueva PO.
3. **Paso 3 (Registro de Solicitud en Bandeja):**  
   Al presionar el botón `#btnRegistrar` (`registrarData`), el sistema valida que los campos requeridos estén completos, almacena la solicitud en `po_cambio` asociando usuario y fecha actual, y actualiza inmediatamente la grilla principal `#contTabla` (`#data-table`).
4. **Paso 4 (Apertura de Modal de Complejidad de Diseño):**  
   En la grilla principal, el usuario hace clic en el icono de acción de fila (`openModalGenerarPO`). El sistema verifica que el registro cuente con Itemplan, estación y código de PO, evalúa si el subproyecto posee complejidad configurada y si pertenece al proyecto HFC (Proyecto ID: 1), habilitando en `#modalGenerarComplejidadPO` los campos condicionales:
   - Para estación Coaxial (Estación 2): campo de entrada `#cant_amplificador`.
   - Para estación Fibra Óptica (Estación 5): campo de entrada `#cant_troba`.
   - Selector de nivel de complejidad `#idCmbComplejidad`.
5. **Paso 5 (Emisión de PO por Complejidad de Diseño):**  
   El operador selecciona el tipo de complejidad en `#idCmbComplejidad`, digita las cantidades de amplificadores o trobas cuando aplique, y presiona el botón `#btnGenerarPO` (`generarPOComplejidadDiseno`).
6. **Paso 6 (Validación de Reglas de Emisión y Cierre Transaccional):**  
   El backend ejecuta la función transaccional de emisión evaluando que la obra esté liquidada, que cuente con PO material, que no duplique PO de diseño y que las partidas de complejidad existan en el tarifario. Ante éxito, despliega una alerta de confirmación con recarga de consola.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Cambio PO / Complejidad"] --> B["Ingresar Itemplan en Formulario"]
    B --> C["Cargar Estaciones Disponibles para el Itemplan"]
    C --> D["Seleccionar Estacion de Diseno"]
    D --> E["Cargar Codigos de PO Asociados a la Estacion"]
    E --> F["Seleccionar Codigo PO o Dejar Vacio para Nueva PO"]
    F --> G["Hacer Clic en Registrar Solicitud"]
    G --> H["Actualizar Grilla Principal de Registros"]

    H --> I{"Seleccionar Registro en Grilla"}
    I -- "Abrir Modal Generar PO Complejidad" --> J["Abrir Modal Cambio Complejidad PO"]
    J --> K["Validar Complejidad de Diseno del Itemplan"]
    
    K --> L{"¿Requiere Parametros Adicionales (Amplificador/Troba)?"}
    L -- "Si (Estacion Coaxial/HFC)" --> M["Ingresar Cantidad de Amplificadores o Trobas"]
    L -- "No (Diseno Estandar)" --> N["Seleccionar Tipo de Complejidad de Diseno"]
    
    M --> N
    N --> O["Hacer Clic en Generar PO"]
    O --> P{"Validar Reglas de Emision PO"}
    
    P -- "Obra No Liquidada / Error Partida" --> Q["Desplegar Mensaje de Error Operativo"]
    Q --> J
    
    P -- "Validacion Conforme" --> R["Generar Nueva PO con Partidas de Complejidad"]
    R --> S["🔴 Fin del Proceso: PO Registrada Exitosamente"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra [ID: 92]
    participant UI as Consola Bandeja (v_bandeja_cambio_po)
    participant Modal as Modal Complejidad (modalGenerarComplejidadPO)
    participant Backend as Controlador (C_bandeja_cambio_po)
    participant Modelo as Modelo Transaccional (M_bandeja_cambio_po)
    participant BD as Repositorio Base de Datos (PlanObra)

    Gestor->>UI: Ingresa Itemplan de 13 digitos
    UI->>Backend: Solicita estaciones de diseno para el Itemplan
    Backend-->>UI: Retorna listado de estaciones disponibles
    Gestor->>UI: Selecciona estacion y PO existente
    Gestor->>UI: Hace clic en Registrar Solicitud
    UI->>Backend: Envia datos de asociacion de cambio de PO
    Backend->>Modelo: Ejecuta registro en tabla po_cambio
    Modelo->>BD: Inserta registro operativo
    BD-->>Modelo: Confirma insercion
    Modelo-->>Backend: Retorna grilla actualizada
    Backend-->>UI: Despliega tabla operativa actualizada
    Gestor->>UI: Pulsa icono de fila para generar PO por complejidad
    UI->>Backend: Solicita apertura de modal y validacion de complejidad
    Backend->>Modelo: Comprueba tipo de complejidad y proyecto HFC
    Backend-->>Modal: Carga campos de amplificador, troba y complejidad
    Modal-->>Gestor: Despliega formulario modal de emision
    Gestor->>Modal: Selecciona complejidad e ingresa parametros
    Gestor->>Modal: Pulsa boton Generar PO de Complejidad
    Modal->>Backend: Envia solicitud de emision con parametros
    Backend->>Modelo: Invoca funcion transaccional de generacion de PO
    Modelo->>BD: Valida liquidacion, PO material y crea orden de diseno
    BD-->>Modelo: Confirma creacion exitosa de nueva PO
    Modelo-->>Backend: Retorna confirmacion transaccional
    Backend-->>UI: Notifica exito de emision y recarga consola
    UI-->>Gestor: Despliega mensaje de confirmacion satisfactoria
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo de Control | Origen de Datos / Entidad | Comportamiento y Validación |
|---|---|---|---|
| `#inputItemplan` | Campo de Texto (Longitud 13) | Entrada de Usuario (`planobra.itemplan`) | Captura el código de obra; al alcanzar 13 caracteres dispara la búsqueda de estaciones. |
| `#cmbEstacion` | Selector Desplegable (Select2) | Catálogo de Estaciones de Diseño | Despliega las estaciones de diseño válidas asociadas al proyecto del Itemplan. |
| `#contCmbPo` | Contenedor Dinámico | Visibilidad Reactiva | Se muestra únicamente cuando existen órdenes de pedido de diseño registradas. |
| `#cmbPo` | Selector Desplegable (Select2) | `planobra_po.codigo_po` | Muestra los códigos de PO de diseño disponibles para la estación seleccionada. |
| `#contTabla` | Contenedor de Grilla | Vista Parcial Tabla | Aloja la tabla dinámica `#data-table` con los registros operativos de cambio de PO. |
| `#data-table` | Grilla Operativa (DataTable) | `po_cambio`, `planobra`, `estacion`, `subproyecto` | Columnas: ACCIÓN, ITEMPLAN, SUBPROYECTO, ESTACION, PO. Incluye botón de apertura modal. |
| `#modalGenerarComplejidadPO` | Ventana Modal Emergente | Contenedor de Formulario Modal | Diálogo modal que aloja la captura de parámetros y generación de la nueva PO. |
| `#idCmbComplejidad` | Selector Desplegable (Select2) | Catálogo de Tipos de Complejidad | Permite seleccionar el nivel de complejidad técnica asignable al diseño. |
| `#cant_amplificador` | Campo Numérico | Entrada de Usuario (Coaxial HFC) | Captura la cantidad de amplificadores cuando la estación es Coaxial en proyecto HFC. |
| `#cant_troba` | Campo Numérico | Entrada de Usuario (FO HFC) | Captura la cantidad de trobas cuando la estación es Fibra Óptica en proyecto HFC. |
| `#txtObservacion` | Campo de Texto | Entrada Opcional | Permite ingresar justificaciones o glosas sobre la solicitud de cambio de PO. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario caducada en registro | `MSG-FIJ-001A` | `ERR_SESSION_EXPIRED` | Seguridad y Control de Acceso | Cancelación de operación | "error, la sesión a caducado." |
| Sesión de usuario finalizada en emisión | `MSG-FIJ-001B` | `ERR_SESSION_TIMEOUT` | Seguridad y Control de Acceso | Cancelación de operación | "error, su sesión a finalizado, actualice la página." |
| Registro sin ingresar código de Itemplan | `MSG-FIJ-001C` | `ERR_NO_ITEMPLAN` | Validación de Formulario | Cancelación de operación | "error, No se ingresó itemplan." |
| Registro sin seleccionar estación de diseño | `MSG-FIJ-001D` | `ERR_NO_ESTACION` | Validación de Formulario | Cancelación de operación | "error, No se ingresó idEstacion." |
| Registro sin seleccionar código de PO requerido | `MSG-FIJ-001E` | `ERR_NO_PO` | Validación Operativa | Cancelación de operación | "error, No se ingresó PO." |
| Intento de apertura de modal sin PO asociada | `MSG-FIJ-001F` | `ERR_SIN_PO_ASOCIADA` | Lógica de Negocio | Bloqueo de apertura de modal | "No tiene PO" |
| Parámetros incompletos en emisión de PO | `MSG-FIJ-001G` | `ERR_PARAM_INCOMPLETOS` | Lógica de Negocio | Cancelación de emisión | "error, comunicarse con el programador" |
| Obra no se encuentra en estado liquidado | `MSG-FIJ-001H` | `ERR_NO_LIQUIDADO` | Ciclo de Vida de Obra | Rechazo de emisión de PO | "error, No está liquidado." |
| Obra ya cuenta con PO de diseño emitida | `MSG-FIJ-001I` | `ERR_YA_TIENE_PO_DISENO` | Integridad de Órdenes | Rechazo por duplicidad | "error, ya tiene PO diseño." |
| Obra no cuenta con PO de material requerida | `MSG-FIJ-001J` | `ERR_NO_TIENE_PO_MATERIAL` | Prerrequisito de Suministro | Bloqueo por falta de material | "error, No tiene PO material." |
| Falla general en creación de orden de pedido | `MSG-FIJ-001K` | `ERR_NO_GENERO_PO` | Motor Transaccional de PO | Rechazo de transacción | "error, No se generó la PO." |
| Falta de partida tarifaria para la complejidad | `MSG-FIJ-001L` | `ERR_FALTA_PARTIDA_COMPLEJIDAD` | Catálogo Presupuestal y Tarifas | Rechazo de emisión | "error, No se generó la PO, se debe agregar la partida de la complejidad que desea crear." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** La emisión de órdenes de diseño por complejidad exige la validación del estado del plan de obra previo al asentamiento presupuestal.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso a la bandeja operativa exige sesión activa y Permiso DB `186` (`Cambio PO Diseño`) bajo el menú `237` en Módulo `2`.
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda operación de cambio de PO se ejecuta sobre un Itemplan formalmente registrado y validado en el inventario central.
* **RN-FIJ-028 (Asignación Automática de Partidas por Nivel de Complejidad):** Al emitir una PO de complejidad, el sistema vincula las partidas presupuestales configuradas para el nivel técnico seleccionado.
* **RN-FIJ-060 (Validación de Preciario y Baremo en PO de Mano de Obra):** Comprueba la existencia y vigencia de partidas tarifarias en el catálogo correspondiente antes de autorizar la emisión de la orden.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión de Bandeja de Cambio de PO y Emisión por Complejidad de Diseño (`HU-FIJ-001`)
* **Propósito Operativo:** Proveer la interfaz unificada y los servicios de backend para registrar solicitudes de cambio de Orden de Pedido por estación técnica, validar la complejidad de diseño de la obra y autorizar la emisión atómica de nuevas PO de diseño con sus partidas tarifarias asociadas.
* **Criterios de Entrada:**
  - Usuario autenticado con Permiso DB `186` (`Cambio PO Diseño`).
  - Código de Itemplan de 13 caracteres existente en `planobra`.
  - Estación de diseño y código de PO seleccionados.
  - Parámetros de amplificadores o trobas ingresados cuando aplique a tecnología coaxial HFC.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Captura y Asociación Operativa en Bandeja:** Valida la completitud de campos obligatorios e inserta la solicitud en la tabla `po_cambio`, actualizando de forma reactiva la grilla principal de registros.
  - **Eje 2: Determinación Dinámica de Parámetros de Red:** Evalúa si la obra corresponde al proyecto HFC (Proyecto ID: 1) y si la estación técnica requiere recuento de amplificadores (Estación 2 Coaxial) o trobas (Estación 5 FO), habilitando los controles condicionales en el formulario modal.
  - **Eje 3: Emisión Transaccional de Nueva Orden de Pedido:** Invoca la función de emisión de PO evaluando los candados bloqueantes: liquidación de obra, existencia de PO material previa, ausencia de duplicados de PO de diseño y presencia de partidas en el catálogo tarifario de complejidad.
* **Resultado y Efecto de Negocio:** Reasignación y emisión ordenada de órdenes de pedido de diseño ajustadas a la complejidad real de la red, evitando retrasos en la liquidación técnica de la obra y garantizando el correcto dimensionamiento presupuestal.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `makeHTLMTablaBandeja()`, `getCmbEstacionCambioPo()`, `getCmbCodigoPo()`, `registrarData()`, `openModalGenerarPO()` y `generarPOComplejidadDiseno()` en `controllers/cf_plan_obra/C_bandeja_cambio_po.php`, modelo `models/mf_plan_obra/M_bandeja_cambio_po.php` y vista `views/vf_plan_obra/v_bandeja_cambio_po.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Diseño (`/bandejaValidacionDiseno`):** Las nuevas Órdenes de Pedido emitidas quedan disponibles para la supervisión y validación por parte del equipo de diseño.
2. **Módulo de Gestión de Órdenes de Compra:** La nueva PO de diseño alimenta la solicitud de Orden de Compra ante los sistemas comerciales y de compras (SAP).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro Exitoso de Solicitud de Cambio de PO en Bandeja (Happy Path)
* **Dado que** un Gestor de Obra con Permiso DB `186` accede a la bandeja `getBandejaCambioPo`,  
* **Cuando** ingresa un Itemplan válido de 13 dígitos, selecciona la estación de diseño y el código de PO vigente, y pulsa el botón `"Registrar"`,  
* **Entonces** el sistema persiste la solicitud en `po_cambio`, actualiza la grilla principal con las 5 columnas de detalle y presenta una notificación de registro exitoso.

#### Escenario 2: Detección y Condicionamiento de Parámetros Coaxiales / HFC
* **Dado que** un operador selecciona un registro correspondiente al proyecto HFC con estación Coaxial (Estación 2),  
* **Cuando** hace clic en el botón de acción para abrir el modal de complejidad,  
* **Entonces** el sistema abre el diálogo modal habilitando el campo numérico `"CANT. AMPLIFICADOR"` junto con el selector de complejidad técnica.

#### Escenario 3: Bloqueo de Emisión por Falta de Liquidación de Obra
* **Dado que** una obra no se encuentra en estado liquidado o apto para emisión de diseño,  
* **Cuando** el usuario intenta generar la PO de complejidad desde el formulario modal,  
* **Entonces** el sistema rechaza la transacción, mantiene el formulario abierto y despliega el mensaje de excepción `MSG-FIJ-001H` ("error, No está liquidado.").
