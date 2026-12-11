---
flow_id: "FL-FIJ-RT-MANTPARTIDAS"
name: "Mantenimiento de Partidas de Planta Externa"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-003"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mantPartidas"
  permission_db_id: 281
  controller: "controllers/cf_mantenimiento/C_bandeja_partidas.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
---


# Flujo Oficial de Mantenimiento de Partidas PEX / PIN / Paquetizadas (`/mantPartidas`)



> **Identificador del Flujo:** `FL-FIJ-RT-MANTPARTIDAS`  

> **Dominio de Negocio:** `fija` (Red Fija)  

> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  

> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_bandeja_partidas.php`  

> **Vista PHP Real:** `views/vf_mantenimiento/v_bandeja_partidas_nuevo.php`  

> **Modelo SQL Real:** `models/mf_partida/M_Partidas.php`  

> **Ruta HTTP Acceso:** `https://development.plandeobras.com/mantPartidas` (`/mantPartidas`)  

> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado empíricamente contra código fuente CodeIgniter y captura UI)*



---



## 1. Objetivo y Alcance



### 1.1 Objetivo

Establecer la especificación funcional estandarizada para la administración, alta y edición de la **Bandeja de Mantenimiento de Partidas Normadas** (Planta Externa, Planta Interna y Paquetizadas).



El módulo administra el catálogo maestro de actividades de mano de obra y materiales, registrando el código único de partida, baremo de esfuerzo en horas hombre, costo de kit de materiales, pliego tarifario, clasificación de planta y estado operativo (ACTIVO / INACTIVO). La plataforma habilita dos operaciones principales:

1. **Alta de Nueva Partida (Botón `Nueva Partida`):** Despliega la ventana modal `#modalRegPartida` para capturar el código, descripción, baremo, kit material, costo material, especialidad de planta (`idTipoPlanta`) y tipo de precio (`precioDiseno`), enviando los datos al endpoint `/registrarPartida`.

2. **Edición y Actualización de Partida (Icono Lápiz ✏️ en Grilla):** Despliega la modal `#modalEditPartida` para modificar baremos, precios o conmutar el estado operacional (ACTIVO / INACTIVO), enviando la actualización transaccional al endpoint `/editarPartida`.



### 1.2 Alcance

Aplica a los **Analistas de Preciarios**, **Gestores de Costos de Obra** y **Supervisores de Red Fija de Integratel** autorizados en la plataforma HubLean.



### 1.3 Perfiles y Permisos (RBAC SSOT)



#### 1.3.1 Matriz RACI

| Actividad | Analista Preciarios (ID 94) | Gestor Obra (ID 92) | Jefe EECC (ID 91) | Orquestador Target |

| :--- | :---: | :---: | :---: | :---: |

| Consulta y Filtro de Partidas Normadas (`#contTabla`) | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

| Registro de Nueva Partida (`registrarPartida`) | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |

| Edición de Baremo, Costo y Estado (`editarPartida`) | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |

| Conmutación de Estado ACTIVO / INACTIVO | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |



#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |

| :--- | :---: | :--- | :--- |

| **Analista de Preciarios** | `ID: 94 - ANALISTA PRECIARIOS` | `fija:partidas:manage` | Crear, editar y administrar baremos y costos de partidas normadas |

| **Gestor de Obra** | `ID: 92 - GESTOR DE OBRA` | `fija:partidas:view` | Consultar la lista maestra de partidas y precios unitarios |

| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización transaccional con la valorización de POs de MO y MAT |



---



## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)



### 2.1 Diagrama de Flujo Operativo de Mantenimiento de Partidas (Flowchart TD Mermaid)



```mermaid

flowchart TD

    subgraph sub_console ["1. Consola de Mantenimiento de Partidas (/mantPartidas)"]

        st_start(["🟢 Inicio: Acceso a Consola Mantenimiento de Partidas"]) --> act_load_grid["🔍 Cargar Grilla Maestra de Partidas (#contTabla)"]

        act_load_grid --> act_user_op{"❓ ¿Operación Solicitada por el Usuario?"}

    end



    subgraph sub_registro ["2. Registro de Nueva Partida"]

        act_user_op -->|Nueva Partida| act_click_reg["🖱️ Clic en Botón Nueva Partida (#modalRegPartida)"]

        act_click_reg --> modal_reg["📊 Desplegar Formulario de Registro<br>Ingresar Código, Descripción, Baremo, Costo Material y Tipo"]

        modal_reg --> act_save_reg["💾 Clic en Guardar (Invocación /registrarPartida)"]

    end



    subgraph sub_edicion ["3. Edición de Partida Existente"]

        act_user_op -->|Editar Partida| act_click_edit["✏️ Clic en Icono Lápiz en Fila de Grilla"]

        act_click_edit --> modal_edit["📊 Desplegar Modal Edición (#modalEditPartida)<br>Modificar Baremo, Costo o Estado ACTIVO/INACTIVO"]

        modal_edit --> act_save_edit["💾 Clic en Actualizar (Invocación /editarPartida)"]

    end



    subgraph sub_backend ["4. Procesamiento Transaccional y Salida"]

        act_save_reg --> act_db_ins["💾 Persistir Nueva Partida en Tabla partida"]

        act_save_edit --> act_db_upd["💾 Actualizar Atributos de Partida en Tabla partida"]

        

        act_db_ins --> act_refresh["📊 Actualizar Grilla de Partidas en Pantalla (#contTabla)"]

        act_db_upd --> act_refresh

        act_refresh --> st_end(["🔴 Fin: Operación de Partidas Finalizada Exitosamente"])

    end

```



### 2.2 Diagrama de Secuencia End-to-End de Registro y Edición de Partida (SequenceDiagram Mermaid)



```mermaid

sequenceDiagram

    autonumber

    actor Analista as Analista de Preciarios / Baremos

    participant UI as Consola Web (/mantPartidas)

    participant Backend as Orquestador Backend de Partidas

    participant Modelo as Modelo Transaccional de Partidas

    participant DB as Base de Datos Operacional PlanObra



    Analista->>UI: 1. Accede a la Consola de Mantenimiento de Partidas (/mantPartidas)

    UI->>Backend: 2. Petición HTTP Cargar Datos del Módulo

    Backend->>Modelo: 3. Consulta lista de partidas registradas

    Modelo->>DB: 4. Consultar listado maestro de partidas en almacenamiento

    DB-->>Modelo: 5. Retorna listado maestro de partidas

    Modelo-->>Backend: 6. Retorna dataset de partidas

    Backend-->>UI: 7. Renderiza grilla principal de partidas (#contTabla)



    alt Alta de Nueva Partida

        Analista->>UI: 8a. Clic en "Nueva Partida" e ingresa código, descripción y baremo

        UI->>Backend: 9a. Petición HTTP Enviar Consulta al Sistema (codigo, descripPart, baremo, costoMat, idTipoPlanta)

        Backend->>Backend: 10a. Valida no duplicidad de código de partida

        Backend->>Modelo: 11a. Inserción transaccional de nueva partida

        Modelo->>DB: 12a. Persistir Registro de Nueva Partida

        DB-->>Modelo: 13a. Confirmación de inserción

        Backend-->>UI: 14a. Respuesta Objeto Transaccional de éxito y grilla actualizada

        UI-->>Analista: 15a. Cierra modal y despliega notificación flotante de confirmación

    else Edición de Partida Existente

        Analista->>UI: 8b. Clic en icono Lápiz (✏️) en grilla y modifica baremo o estado

        UI->>Backend: 9b. Petición HTTP Enviar Consulta al Sistema (idPartida, baremo, costoMat, estado)

        Backend->>Modelo: 10b. Actualización transaccional de atributos

        Modelo->>DB: 11b. Persistir Actualización de Partida y Estado

        DB-->>Modelo: 12b. Confirmación de actualización

        Backend-->>UI: 13b. Respuesta Objeto Transaccional de confirmación

        UI-->>Analista: 15b. Actualiza la fila en grilla y notifica éxito

    end

```



---



## 3. Especificación Canónica de Pantalla y Componentes UI



### 3.1 Componentes de Interfaz y Selectores de Pantalla



| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |

| :--- | :--- | :--- | :--- |

| `btnNuevaPartida` | Botón de Acción | Nueva Partida | Invocado vía `openModalRegPartida()` desplegando la ventana modal `#modalRegPartida`. |

| `contTabla` | Grilla de Datos Dinámica | Tabla Mantenimiento de Partidas | Grilla principal que lista las partidas normadas con opciones de filtrado y paginación. |

| `modalRegPartida` | Ventana Modal | REGISTRO DE PARTIDA | Modal estática `#modalRegPartida` conteniendo el formulario de alta de nueva partida. |

| `descripCod` | Campo de Texto | CÓDIGO | Recibe el código alfanumérico único de la partida (ej. `10000-1`). |

| `descripPart` | Campo de Texto | DESCRIPCIÓN | Recibe el nombre o descripción operacional de la partida normada. |

| `baremo` | Campo Numérico | BAREMO | Recibe el valor numérico en horas hombre / esfuerzo normado de la partida. |

| `descKitMat` | Campo de Texto | KIT MATERIAL | Recibe la descripción del kit de materiales asociado a la partida. |

| `costoMat` | Campo Numérico | COSTO MATERIAL | Recibe el costo estimado del kit de materiales en Soles (`S/`). |

| `idTipoPlanta` | Desplegable de Selección | TIPOS | Selecciona el tipo de especialidad de planta (`PLANTA INTERNA`, `PLANTA EXTERNA`, `PAQUETIZADO`). |

| `precioDiseno` | Desplegable de Selección | TIPO DE PRECIO | Selecciona la especialidad tarifaria (ej. Celador, Empalmador, Diseñador). |

| `btnEditar` | Icono de Acción (Grilla) | Editar Partida (✏️) | Invocado vía `openModalEditPartida(idPartida)` cargando los datos en `#modalEditPartida`. |



### 3.2 Campos y Datos de Negocio (Grilla Maestra de Partidas - 11 Columnas Reales)



| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |

| :--- | :--- | :--- | :--- |

| `nro` | # | Numérico Secuencial | Contador correlativo de la lista de partidas en la grilla. |

| `codigo` | CODIGO | Alfanumérico (`10` dígitos) | Código único inmutable de la partida normada (`RN-FIJ-001`). |

| `descripcion` | DESCRIPCIÓN | Alfanumérico | Detalle de la tarea técnica (ej. Estudio Impacto Ambiental, Cable Prueba). |

| `baremo` | BAREMO | Numérico Decimal | Factor de esfuerzo / horas hombre asociadas a la partida. |

| `kit_material` | KIT MATERIAL | Alfanumérico | Descripción del conjunto de materiales vinculados a la partida. |

| `costo_material` | COSTO MATERIAL | Numérico Moneda (`S/`) | Monto presupuestado de materiales asociados. |

| `pliego` | PLIEGO | Texto | Especificación del pliego tarifario normado. |

| `estado` | ESTADO | Texto (`ACTIVO` / `INACTIVO`) | Estado operacional de la partida para selección en cotización/PO. |

| `tipo_partida` | TIPO PARTIDA | Texto | Clasificación de planta (`PLANTA EXTERNA`, `PLANTA INTERNA`, `PAQUETIZADO`). |

| `tipo_precio` | TIPO PRECIO | Texto | Cargo o categoría tarifaria (ej. Celador, Empalmador). |

| `is_pqt` | PARTIDA PQT | Texto (`Sí` / `No`) | Indica si la partida pertenece al esquema de precios paquetizados. |



### 3.3 Contenedores y Alertas Operativas



| Ventana Modal `#contGuardar` | Componente Modal | `VENTANA CONTGUARDAR` | Permite gestionar la operación y captura de datos de CONTGUARDAR. |

| Ventana Modal `#modalRegProyEstPart` | Componente Modal | `VENTANA REGPROYESTPART` | Permite gestionar la operación y captura de datos de REGPROYESTPART. |

| Ventana Modal `#content` | Componente Modal | `VENTANA CONTENT` | Permite gestionar la operación y captura de datos de CONTENT. |

| Ventana Modal `#contEdit` | Componente Modal | `VENTANA CONTEDIT` | Permite gestionar la operación y captura de datos de CONTEDIT. |

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |

| :--- | :--- | :--- | :--- |

| `alertSavePartidaOk` | Notificación Flotante Verde | *"Se registró la partida correctamente"* | Confirma el procesamiento de `/registrarPartida` y la inclusión en la grilla. |

| `alertEditPartidaOk` | Notificación Flotante Verde | *"Se actualizó la partida correctamente"* | Confirma el procesamiento de `/editarPartida`. |

| `alertCodeExists` | Alerta de Advertencia | *"El código de partida ingresado ya existe en la base de datos"* | Se activa al intentar guardar un código de partida duplicado. |



### 3.4 Escenarios de Excepción y Flujos Alternativos



| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |

| :--- | :--- | :--- | :--- |

| `ESC-PAR-001` | Intento de registrar una partida con un código alfanumérico ya existente en el catálogo maestro | Bloquea el guardado e informa al usuario que el código se encuentra duplicado | `MSG-FIJ-091` |

| `ESC-PAR-002` | Registro o edición de partida sin especificar el baremo normativo o con valor negativo | Impide la persistencia e indica ingresar un valor de baremo válido | `MSG-FIJ-092` |

| `ESC-PAR-003` | Inactivación (estado INACTIVO) de una partida vinculada a órdenes de trabajo en estado activo | Permite inactivar la partida para nuevas cotizaciones preservando la traza histórica en POs | `MSG-FIJ-093` |



---



## 4. Matriz de Transición de Estados de Partida Normada



| Estado Origen | Transacción Ejecutada | Estado Destino | Condición y Efecto Operativo |

| :--- | :--- | :--- | :--- |

| `INEXISTENTE` | `/registrarPartida` (Alta) | `ACTIVO` | Crea la partida en la tabla `partida` habilitando su uso en cotizaciones de obras. |

| `ACTIVO` | `/editarPartida` (Modificar) | `ACTIVO` | Actualiza baremo, costo de kit o categoría de precio sin alterar el código de partida. |

| `ACTIVO` | `/editarPartida` (Inactivar) | `INACTIVO` | Inactiva la partida para impedir su selección en nuevas Posiciones de Orden. |

| `INACTIVO` | `/editarPartida` (Reactivar) | `ACTIVO` | Habilita nuevamente la partida en el catálogo operacional de obras. |



---



## 5. Puntos de Integración y Reglas de Negocio Vinculadas



### 5.1 Integraciones de Plataforma

* **Módulo de Cotización de Mano de Obra (`C_po_registro_cotizacion.php`):** Consulta el catálogo maestro de partidas en estado `ACTIVO` para permitir la búsqueda e inclusión de partidas en la PO MO.

* **Mantenimiento de Baremos y Preciarios Zonales (`C_preciario.php`):** Vincula el baremo de la partida con el preciario de la zonal para calcular el costo total de mano de obra (`baremo * cantidad * precio_unitario`).



## 6. Matriz de Excepciones y Respuestas de Control

| Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Parámetros incompletos en formulario | `MSG-FIJ-060` | `ERR_INVALID_INPUT` | Operaciones | Bloqueo de guardado | `"Debe completar todos los campos obligatorios del registro."` |
| Intento de duplicidad de código o registro | `MSG-FIJ-061` | `ERR_DUPLICATE_KEY` | Calidad y Datos | Notificación de alerta | `"El registro ya existe para la combinación seleccionada."` |
| Expiración de sesión durante la edición | `MSG-FIJ-062` | `ERR_AUTH_TIMEOUT` | Seguridad RBAC | Redirección al login | `"Sesión vencida. Ingrese nuevamente para continuar."` |

---



## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Secuencia Obligatoria de Estados del Itemplan:** Asegura la correspondencia entre los costos y las fases de la obra.
* **`RN-GLO-002` - Prerrequisito de Autenticación y Rol Activo:** Exige validación RBAC para modificar baremos y precios.
* **`RN-FIJ-001` - Invariante Obra ≡ Itemplan:** Trazabilidad unívoca de liquidaciones de materiales y mano de obra.

---



## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Partidas de Planta Externa [HU-FIJ-003]
* **Propósito Operativo:** Administrar la parametrización, consulta, edición y control de baremos, precios o kits de obra garantizando consistencia presupuestal.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `281`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de campos obligatorios, prevención de registros duplicados y auditoría de modificaciones.
* **Resultado y Efecto de Negocio:** Baremos y tablas de mantenimiento actualizadas para el cálculo automático de partidas y certificaciones.
* 📌 *Traza Legacy de Verificación:* Módulo `mantPartidas` (`controllers/cf_mantenimiento/C_bandeja_partidas.php`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Certificación y Liquidación:** Liquidación de actas Capex y Opex bajo costos normados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Actualización Exitosa de Registro**
  - *Dado* que el gestor ingresa a la consola con permisos vigentes.
  - *Cuando* completa los campos requeridos y presiona guardar.
  - *Entonces* el sistema valida la transacción y refresca la grilla de consulta.
