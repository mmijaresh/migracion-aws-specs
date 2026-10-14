---
flow_id: "FL-FIJ-RT-GETREGITEMOP"
name: "Flujo Oficial de Registro y Alta de Itemplan OP (Obras Públicas)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-237"
    - "HU-FIJ-238"
    - "HU-FIJ-239"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getRegItemOp"
  permission_db_id: 284
  controller: "controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Registro y Alta de Itemplan OP (Obras Públicas) (`/getRegItemOp`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETREGITEMOP`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php`  
> **Permiso ID:** `284` | **Ruta:** `/getRegItemOp`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-237`, `HU-FIJ-238`, `HU-FIJ-239`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la captura interactiva, validación de ingeniería, georreferenciación cartográfica, verificación de jerarquía presupuestal y alta transaccional de Obras Hijas (`planobra`) clasificadas como Obra Pública (`ID_PROYECTO_OBRA_PUBLICA = 4`), asociándolas de manera atómica a un **Itemplan Madre** preexistente.

* **Ruta de Acceso Web Legacy:** `getRegItemOp` y `getRegItemOp?zona=true` (`cf_pqt_plan_obra/C_registro_itemplan_op.php`).
* **Vista Principal Legacy:** `vf_pqt_plan_obra/v_registro_itemplan_op.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_REGISTRO_ITEMPLAN_OP = 284` (Con restricción de zona) y `423` (Sin restricción de zona), dependientes del menú `298 - O. Publicas`.
* **Objetivo de Negocio:** Permitir a los gestores de infraestructura pública y supervisores de ingeniería dar de alta nuevas obras hijas, resolver su central y jefatura mediante geocodificación cartográfica con polígonos KMZ, validar la concordancia obligatoria de la Empresa Colaboradora (EECC) contra el Itemplan Madre, registrar la fecha prevista calculada de ejecución según el SLA técnico, transicionar automáticamente el expediente a estado `DISEÑO (2)`, auto-adjudicar la contrata y tramitar las notificaciones asíncronas hacia SIROPE.

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Obras Públicas / Red Fija (TDP)** | Registra los datos del expediente, selecciona subproyecto, localiza el punto geográfico en el mapa interactivo y formaliza el alta de la obra hija. |
| **Supervisor de Ingeniería / Territorio** | Valida la pertinencia técnica del trazo, la central seleccionada y la coherencia de la fecha de inicio y SLA previstos. |
| **Sistema PlanObra / Core Fija / SIROPE** | Valida permisos RBAC (284/423), evalúa el modo de mantenimiento (`M_MaintMode`), genera el correlativo de Itemplan, auto-adjudica en diseño y dispara tramas WebService hacia SIROPE. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Parametrización y Vinculación con Itemplan Madre

Permite configurar el subproyecto técnico y derivar la lista de expedientes de Itemplan Madre autorizados junto con el Factor de Medición operativo.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectSubproy` | Combo Select2 | `SUBPROYECTO` | Selecciona el subproyecto de Obras Públicas. Dispara `getItemplanMadre()` vía AJAX para obtener factores de medición y poblar `#cmbItemMadre`. |
| `#cmbItemMadre` | Combo Select2 | `ITEMPLAN MADRE` | Vincula de forma obligatoria la obra hija al expediente macro. Dispara `getItemplanMadreHeredero()` para heredar la contrata EECC. |
| `#divFactorMedicion` | Contenedor | `Factor Medición` | Despliega dinámicamente la etiqueta de factor (`#lblFactorMedicion`) e input numérico (`#inputCantidadFactorMedicion`). |
| `#selectFase` | Combo Select2 | `FASE` | Selecciona la fase presupuestal anual vigente (marcada por defecto con `isCurrent`). Dispara validación de cupos por fase. |

### 2.2 Modalidad Georreferenciación Cartográfica y Derivación Territorial

Permite ubicar espacialmente el proyecto en el mapa interactivo de Google Maps API, resolviendo la central, jefatura y zonal mediante polígonos KMZ geocercados.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#divMapCoordenadas` | Visor Cartográfico | `UBICACION DE COORDENADAS XY` | Mapa interactivo que permite posicionar el pin de obra, arrastrarlo y resolver coordenadas WGS84. |
| `#pac-input` | Buscador Autocomplete | `Buscar` | Permite buscar direcciones y topónimos en el mapa Google Maps. |
| `#inputCoordX` / `#inputCoordY` | Inputs Numéricos | `COORDENADAS X / Y` | Muestran y permiten ingresar manualmente latitud y longitud. Disparan `changeXY()` y `obtCentralPorCodigo()`. |
| `#selectCentral` | Combo Select2 | `CENTRAL` | Central telefónica resuelta automáticamente por intersección espacial KMZ (`_getDataKmz`). |
| `#inputJefatura` | Input Texto | `JEFATURA` | Jefatura regional resuelta a partir de la central seleccionada. |
| `#selectZonal` | Combo Select2 | `ZONAL` | Zonal geográfica asociada a la central telefónica. |
| `#selectEmpresaColab` | Combo Select2 | `EMPRESA COLABORADORA` | EECC asignada. Bloqueada si `zona = false`; editable si el usuario posee Permiso DB 423 (`zona = true`). |

### 2.3 Modalidad Formalización del Expediente y Alta Atómica

Permite ingresar los atributos complementarios de la obra, calcular la fecha prevista según SLA y ejecutar la transacción atómica de alta con tramado a SIROPE.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectEmpresaEle` | Combo Select2 | `EMPRESA ELECTRICA` | Selecciona la concesionaria de energía eléctrica obligatoria para la obra pública. |
| `#inputIndicador` | Input Texto | `INDICADOR (CÓDIGO ÚNICO)` | Clave o identificador de seguimiento único asignado al expediente. |
| `#inputNombrePlan` | Input Texto | `NOMBRE DEL PLAN` | Nombre descriptivo del proyecto de obra pública. |
| `#inputFechaInicio` | Date Picker | `FECHA DE INICIO` | Fecha programada de inicio. Dispara el cálculo automático de `#inputFechaPrev` según el SLA del subproyecto. |
| `#inputFechaPrev` | Date Picker | `FECHA PREV. EJECUCION` | Fecha calculada de fin de ejecución de obra. |
| `#btnSave` | Botón Primario | `Guardar Datos` | Ejecuta la transacción POST `/createplanobraop`. Valida que la EECC coincida con la del Itemplan Madre, inserta en `planobra`, pasa a estado DISEÑO, adjudica y envía tramas a SIROPE. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de Registro (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Evaluación de Alcance Zonal"]
        A(["🟢 Inicio: Alta de Obra Pública Hija"])
        load_form["🖥️ Cargar Formulario de Registro (/getRegItemOp)"]
        chk_maint{"¿Sistema se encuentra en ventana de mantenimiento?"}
        chk_auth{"¿Usuario cuenta con autorización de registro de obra pública?"}
        chk_scope{"¿Perfil asignado opera con asignación zonal o alcance multizona?"}
        set_zonal["🔒 Fijar Empresa Colaboradora según zonal del usuario"]
        set_free["🔓 Habilitar asignación libre de Empresa Colaboradora a nivel nacional"]
        view_form["📋 Desplegar Interfaz con Mapas y Selectores de Ingeniería"]
    end

    subgraph sub_config ["2. Parametrización y Georreferenciación"]
        sel_subproy["⚙️ Seleccionar Subproyecto de Obra Pública"]
        fetch_madre["🔄 Consultar Factores y Cargar Itemplans Madre"]
        sel_madre["📌 Seleccionar Itemplan Madre Vinculado"]
        
        locate_map["🗺️ Marcar Ubicación en Mapa Google Maps"]
        calc_central["📍 Resolver Central, Zonal y Jefatura por Polígonos KMZ"]
        verify_eecc{"¿Empresa Colaboradora seleccionada coincide con la del Itemplan Madre?"}
    end

    subgraph sub_alta ["3. Formalización y Alta Transaccional"]
        fill_datos["📝 Completar Datos: Nombre de Obra, Concesionaria Eléctrica, Fechas y Fase"]
        calc_sla["⏱️ Calcular Fecha Prevista de Ejecución según SLA Técnico"]
        submit_form["⚡ Confirmar Registro (Guardar Datos)"]
        
        exec_insert["💾 Insertar Obra en planobra (Estado Pre-Registro)"]
        exec_trans["🔄 Transicionar a DISEÑO (2) y Auto-Adjudicar Contrata"]
        send_sirope["📡 Transmitir Tramas WebService a SIROPE"]
    end

    subgraph sub_fin ["4. Finalización"]
        end_ok(["🔴 Fin: Itemplan Hijo Creado y Notificado"])
        end_err(["⚠️ Fin con Error: Operación Rechazada"])
    end

    A --> load_form
    load_form --> chk_maint
    chk_maint -->|Sí: En Mantenimiento| end_err
    chk_maint -->|No: Operativo| chk_auth
    chk_auth -->|No Autorizado| end_err
    chk_auth -->|Autorizado| chk_scope
    
    chk_scope -->|Asignación Zonal Estándar| set_zonal
    chk_scope -->|Alcance Multizona Libre| set_free
    set_zonal --> view_form
    set_free --> view_form
    
    view_form --> sel_subproy
    sel_subproy --> fetch_madre
    fetch_madre --> sel_madre
    
    sel_madre --> locate_map
    locate_map --> calc_central
    calc_central --> verify_eecc
    
    verify_eecc -->|Discrepancia de Contrata| end_err
    verify_eecc -->|Contrata Conforme| fill_datos
    
    fill_datos --> calc_sla
    calc_sla --> submit_form
    submit_form --> exec_insert
    exec_insert --> exec_trans
    exec_trans --> send_sirope
    send_sirope --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra Pública
    participant UI as Formulario Web (/getRegItemOp)
    participant C as Servidor Backend HubLean
    participant M as Modelos de PlanObra y Central
    participant DB as Base de Datos PostgreSQL / MySQL
    participant EXT as Sistema SIROPE

    U->>UI: Accede a Formulario de Registro de Obra Pública
    UI->>C: Cargar página principal (index)
    C->>C: Verificar ventana de mantenimiento y validar perfil de autorización
    C->>C: Evaluar alcance de asignación (Restricción Zonal vs Multizona Libre)
    C->>M: Obtener Subproyectos, Centrales y Concesionarias Eléctricas
    M->>DB: Consultar catálogos maestros de red fija
    DB-->>M: Devuelve registros autorizados
    M-->>C: Devuelve listas estructuradas
    C-->>UI: Renderiza vista v_registro_itemplan_op (bloqueando o liberando combo de EECC)

    U->>UI: Selecciona Subproyecto de Obra Pública
    UI->>C: Solicitar Itemplans Madre y Factores de Medición (getItemplanMadreFactorMed)
    C->>M: Obtener expedientes macro asociados al subproyecto
    M-->>C: Devuelve catálogo de obras madre
    C-->>UI: Pobla combo de selección #cmbItemMadre

    U->>UI: Ubica punto de intervención en mapa interactivo (#divMapCoordenadas)
    UI->>C: Resolver central técnica por coordenadas geográficas (obtCentralPorCodigo)
    C->>C: Interpolar coordenadas contra polígonos cartográficos KMZ (_getDataKmz)
    C-->>UI: Retorna Central, Zonal y Jefatura correspondiente

    U->>UI: Ingresa fechas, nombre y presiona "Guardar Datos"
    UI->>C: Enviar formulario completo de alta (createPlanobraOP)
    C->>M: Verificar que la Empresa Colaboradora coincida estrictamente con la Obra Madre
    alt Discrepancia de Empresa Colaboradora
        C-->>UI: Retornar excepción de bloqueo MSG-FIJ-703
    else Validación Conforme
        C->>M: Generar código de Itemplan e insertar registro
        M->>DB: Inserción atómica en planobra con idProyecto = 4
        C->>M: Actualizar estado a DISEÑO (2) y ejecutar auto-adjudicación de contrata
        C->>EXT: Transmitir tramas WebService (PROJECT y UPDATE_DATABASE)
        DB-->>M: Confirmar transacción persistida
        C-->>UI: Retornar código de Itemplan generado y confirmación MSG-FIJ-706
    end
```

---

## 4. Desensamblado Profundo de Acciones Backend (`C_registro_itemplan_op.php`)

### 4.1 Métodos del Controlador de Negocio

| Método del Controlador | Ruta / Endpoint HTTP | Operación de Negocio | Parámetros Entrante / Salida |
| :--- | :--- | :--- | :--- |
| `index()` | GET `/getRegItemOp` | Carga el formulario de registro validando permisos (284/423), evalúa bloqueo por mantenimiento y renderiza catálogos base. | **In:** GET `zona` (boolean)<br>**Out:** HTML `v_registro_itemplan_op` |
| `getItemplanMadreFactorMed()` | POST `/getItemplanMadreFactorMed` | Retorna el factor de medición y la lista de Itemplans Madre según el subproyecto seleccionado. | **In:** `idSupProyecto`<br>**Out:** JSON `{ descFactorMedicion, idFactorMedicion, cmbItemMadre }` |
| `getHTMLChoiceZonal()` | POST `/getHTMLChoiceZonal` | Deriva los selectores de zonal, EECC y jefatura al cambiar la central técnica. | **In:** `central`<br>**Out:** JSON `{ listaZonal, idZonalSelec, listaEECC, idEECCSelec, jefatura }` |
| `obtCentralPorCodigo()` | POST `/obtCentralPorCodigo` | Resuelve la central técnica a partir de las coordenadas latitud/longitud en el polígono KMZ. | **In:** `latitud`, `longitud`<br>**Out:** JSON `{ idCentral }` |
| `getFechaPreEjecuCalculo()` | POST `/getFechaPreEjecuCalculo` | Calcula la fecha prevista de ejecución en función del SLA del subproyecto. | **In:** `fecha`, `subproyecto`<br>**Out:** JSON `{ fechaCalculado }` |
| `createPlanobraOP()` | POST `/createplanobraop` | Ejecuta el alta atómica de la Obra Pública, valida consistencia de EECC con la madre, transiciona a DISEÑO, auto-adjudica y trama a SIROPE. | **In:** Form Multipart (subproyecto, central, zonal, eecc, eelec, fase, indicador, coordenadas, fechas)<br>**Out:** JSON `{ error, itemplannuevo }` |

### 4.2 Matriz de Transiciones de Estado del Itemplan Hijo

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| *Nuevo Registro* | Inserción en `createPlanobraOP` | `PRE REGISTRO (1)` | Registro inicial de la obra hija en tabla `planobra`. |
| `PRE REGISTRO (1)` | Transición inmediata en transacción | `DISEÑO (2)` | Actualización automática posterior al alta y asignación de contrata. |

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-701` | Seguridad | *"Su sesión ha caducado, recargue la página nuevamente."* | Caducidad de la variable `idPersonaSession` en la sesión web activa. | Iniciar sesión nuevamente en el portal de acceso unificado. |
| `MSG-FIJ-702` | Mantenimiento | *"El registro de Itemplans se encuentra temporalmente bloqueado por mantenimiento."* | Bandera activa en `M_MaintMode->isBloqueadoRegistroIp()`. | Esperar la finalización de la ventana de mantenimiento del sistema. |
| `MSG-FIJ-703` | Bloqueante | *"La EECC del Itemplan hijo debe ser igual al del Itemplan Madre."* | Discrepancia entre la contrata seleccionada para la obra hija y la contrata asignada a la obra madre. | Seleccionar la misma Empresa Colaboradora vinculada al Itemplan Madre. |
| `MSG-FIJ-704` | Error | *"Debe seleccionar el itemplan Madre y la empresa colaboradora eléctrica."* | Formulario enviado con omisión de campos mandatorios de jerarquía o energía. | Completar todos los selectores obligatorios marcados en la interfaz. |
| `MSG-FIJ-705` | Validación | *"Verificar la fecha ingresada, no es una fecha válida o es anterior a la fecha actual."* | Fecha fin de ejecución calculada menor a la fecha actual del sistema. | Ingresar una fecha de inicio futura y coherente con el SLA de obra. |
| `MSG-FIJ-706` | Éxito | *"Se registró con éxito la Obra Pública Hija y se tramitó la integración a SIROPE."* | Ejecución exitosa de `createPlanobraOP` con código correlativo generado. | Continuar con la consulta en la bandeja de obras públicas. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la ruta `/getRegItemOp` exige el permiso `ID_PERMISO_HIJO_REGISTRO_ITEMPLAN_OP = 284` (con restricción de zona) o `423` (sin restricción de zona).
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Todo registro exitoso inserta registros en `planobra`, genera bitácora de auditoría en `log_planobra` y logs de comunicación en `log_sigoplus`.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** La obra hija nace vinculada estructuralmente al Itemplan Madre, heredando su marco contractual y contable.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** La configuración del subproyecto determina si la obra hija exige frentes de Fibra Óptica, Coaxial o ambos para el dimensionamiento del SLA.
* **RN-FIJ-017 (Jerarquía Madre/Hijo en Obras Públicas):** Queda estrictamente prohibido dar de alta una obra de infraestructura pública sin asociarla a un Itemplan Madre activo en `itemplanMadre`.
* **RN-FIJ-018 (Consistencia de Contrata EECC):** La Obra Hija debe mantener obligatoriamente la misma Empresa Colaboradora (EECC) asignada a la Obra Madre, impidiendo bifurcaciones de contratista en el mismo expediente.
* **RN-FIJ-019 (Bloqueo Operativo por Modo Mantenimiento):** Si la bandera de mantenimiento general de PlanObra está activa, el formulario de registro interrumpe la carga y redirige a la vista de mantenimiento.
* **RN-FIJ-020 (Integración de Tramas a SIROPE):** Tras el alta exitosa y salto a estado DISEÑO, el sistema transmite automáticamente las tramas `PROJECT` y `UPDATE_DATABASE` al sistema SIROPE.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Parametrización y Vinculación con Itemplan Madre [HU-FIJ-237]
* **Propósito Operativo:** Proveer la interfaz reactiva para seleccionar subproyectos de Obras Públicas, cargar dinámicamente los Itemplans Madre disponibles y definir los factores de medición y fase presupuestal.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obra Pública y Permiso DB 284/423. Selección de subproyecto válido en `#selectSubproy`.
* **Lógica de Decisión:** Consulta `subproyecto` e `itemplan_madre`. Retorna el factor de medición técnico y la lista filtrada de obras madre. Permite la selección de la fase anual y valida que el expediente madre esté disponible.
* **Resultado y Efecto:** Poblamiento dinámico de combos y preparación del contexto de datos para la georreferenciación.
* 📌 *Traza Legacy:* Reemplaza `cf_pqt_plan_obra/C_registro_itemplan_op/index`, `getItemplanMadreFactorMed` y los combos `#selectSubproy` y `#cmbItemMadre`.

#### Capacidad 2: Georreferenciación Cartográfica e Interpolación Territorial [HU-FIJ-238]
* **Propósito Operativo:** Permitir la captura espacial del proyecto mediante mapas interactivos, resolviendo automáticamente la central telefónica, zonal y jefatura mediante polígonos KMZ geocercados.
* **Criterios de Entrada:** Interacción con el mapa `#divMapCoordenadas`, búsqueda por topónimo o ingreso manual de coordenadas X/Y.
* **Lógica de Decisión:** Evalúa las coordenadas en `_getDataKmz`. Determina la central técnica contenedora, resuelve la zonal y asigna la jefatura correspondiente. Hereda la EECC asignada al Itemplan Madre y valida permisos de edición de contrata según el parámetro `zona`.
* **Resultado y Efecto:** Despliegue de los campos territoriales resueltos y habilitación de las coordenadas confirmadas en el formulario.
* 📌 *Traza Legacy:* Reemplaza `obtCentralPorCodigo`, `getHTMLChoiceZonal`, `coordenadas_utils` y los campos `#pac-input`, `#divMapCoordenadas`, `#inputCoordX` e `#inputCoordY`.

#### Capacidad 3: Alta Atómica de Obra Pública, Transición a Diseño y Tramado SIROPE [HU-FIJ-239]
* **Propósito Operativo:** Ejecutar la creación formal de la obra hija en base de datos, validar la concordancia de contrata con la madre, transicionar a DISEÑO, adjudicar y enviar notificaciones hacia SIROPE.
* **Criterios de Entrada:** Formulario completo con concesionaria eléctrica, nombre del plan, fecha de inicio y confirmación del botón "Guardar Datos".
* **Lógica de Decisión:** Inicia transacción BD. Valida que `idEmpresaColab` de la obra hija coincida estrictamente con la obra madre. Calcula el correlativo de Itemplan (`getItemplanPlanObra`), inserta en `planobra`, actualiza a estado `DISEÑO (2)`, ejecuta la adjudicación automática y dispara las llamadas WebService hacia SIROPE.
* **Resultado y Efecto:** Creación exitosa de la Obra Pública Hija, emisión del mensaje `MSG-FIJ-706` y entrega del nuevo código de Itemplan al usuario.
* 📌 *Traza Legacy:* Reemplaza `createPlanobraOP`, `m_planobra::insertarPlanobraPaquetizado`, `adjudicarItemplan` y `m_integracion_sirope::execWs`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Itemplan Madre (`/banIMadreVali`):** Recibe la nueva obra hija dentro del inventario a auditar y calificar.
2. **Consola de Detalle de Obra (`/detalleObra`):** Permite consultar el análisis económico y la gestión técnica del nuevo Itemplan.
3. **Sistema SIROPE:** Procesa las tramas de alta para la planificación en sistemas corporativos de planta externa.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Alta Exitosa de Obra Pública Hija (Happy Path)**
  * **Dado que** el Gestor de Obra Pública completa todos los campos mandatorios y selecciona una contrata que coincide con el Itemplan Madre,
  * **Cuando** pulsa el botón "Guardar Datos",
  * **Entonces** el sistema genera el nuevo código correlativo de Itemplan, lo transiciona a estado DISEÑO, ejecuta la adjudicación, emite el mensaje `MSG-FIJ-706` y envía las tramas de integración a SIROPE.

* **Escenario 2: Rechazo por Discrepancia de Contrata EECC (Excepción)**
  * **Dado que** el operador intenta registrar una obra hija seleccionando una EECC distinta a la del Itemplan Madre,
  * **Cuando** se envía la petición de registro,
  * **Entonces** el sistema bloquea la transacción emitiendo la excepción `MSG-FIJ-703`: *"La EECC del Itemplan hijo debe ser igual al del Itemplan Madre."* y cancela la creación del registro.

* **Escenario 3: Bloqueo de Acceso por Modo Mantenimiento**
  * **Dado que** el módulo de registro de obras se encuentra bajo ventana de mantenimiento activo,
  * **Cuando** un usuario intenta cargar la ruta `/getRegItemOp`,
  * **Entonces** el sistema detecta `M_MaintMode->isBloqueadoRegistroIp()` e interrumpe el acceso redirigiendo a la pantalla de aviso correspondiente.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Registro Itemplan OP. |
| `1.1.0` | 2026-10-05 | Equipo de Arquitectura CoE / IA | Auditoría y reestructuración 1:1 con desensamblado completo de controladores, vistas y scripts JS. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, matriz SSOT de excepciones (`MSG-FIJ-701` a `706`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 capacidades (`HU-FIJ-237`, `HU-FIJ-238`, `HU-FIJ-239`). |
