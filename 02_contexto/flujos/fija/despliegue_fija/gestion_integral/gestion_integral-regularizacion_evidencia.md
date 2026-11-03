---
flow_id: "FL-FIJ-RT-REGULARIZAREVIDENCIAITEMPLAN"
name: "Flujo Oficial de Regularización y Carga de Evidencia de Itemplan"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-237"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "regularizarEvidenciaItemplan"
  permission_db_id: 403
  controller: "cf_pqt_plan_obra/C_regularizar_evidencia_itemplan.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_regularizarEvidenciaItemplan.md"
  rag_collection: "code_docs_fija"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
---

# Flujo Oficial de Regularización y Carga de Evidencia de Itemplan (`/regularizarEvidenciaItemplan`)

> **Identificador del Flujo:** `FL-FIJ-RT-REGULARIZAREVIDENCIAITEMPLAN`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-237` (Gestión Integral / Carga de Evidencias)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_pqt_plan_obra/C_regularizar_evidencia_itemplan.php`  
> **Permiso DB:** Permiso DB 403: "Regularización Evidencia" (Módulo: `2 - Paquetizado`, Menú Padre: `237 - Gestión Integral`).  
> **Ruta Endpoint Principal:** `/regularizarEvidenciaItemplan` (Rutas hermanas: `/validarCargaItemplanForRegEvidencia`, `/cargarEvidenciaLiquiPIN`, `/regularizarEvidenciaItemplanMasivo`, `/cargarEvidenciaLiquiPINMasivo`)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-019`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Establecer la especificación operacional y técnica oficial para la capacidad de negocio de **Regularización y Carga Extemporánea de Evidencias Digitales de Obra** (`/regularizarEvidenciaItemplan`). Este flujo permite a los usuarios autorizados subsanar, regularizar o cargar expedientes documentales y fotográficos extemporáneos vinculados a un código de obra (Itemplan), diferenciando la lógica operativa y archivística según el tipo de infraestructura técnica (Planta Externa frente a Planta Interna) para garantizar el cumplimiento de los puntos de control de liquidación de obra.

### 1.2 Alcance
Aplica a los usuarios autorizados de la empresa colaboradora (EECC), gestores de obra y validadores que cuentan con asignación expresa para ejecutar la carga y reemplazo controlado de expedientes de evidencia digital bajo el árbol de permisos de Gestión Integral en la plataforma de Red Fija.

### 1.3 Matriz RACI
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor de Obra | Validador PQT | Jefe de Obra EECC | HubLean (Sistema Orquestador) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a Consola y Validación de Permiso DB 403** | **A / R** | C | I | **C** (Valida Permiso DB 403 y Sesión Activa) |
| **2. Búsqueda y Validación de Requisitos de Itemplan** | **A / R** | C | I | **A** (Consulta Estado y Tipo de Planta de la Obra) |
| **3. Carga y Reemplazo de Expediente Digital de Evidencia** | **A / R** | C | I | **A** (Recepciona Archivo Físico y Valida Tamaño) |
| **4. Clasificación Operativa por Tipo de Planta (PEXT / PIN)** | I | C | I | **A / R** (Direcciona a Carpeta de Expediente o Carpeta PIN) |
| **5. Registro de Auditoría y Trazabilidad de Evidencia** | I | **A** | I | **A / R** (Persiste en Tabla de Expediente y Evidencia) |
| **6. Confirmación y Notificación de Carga Conforme** | I | I | I | **A / R** (Cierra Diálogo Modal y Notifica al Usuario) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Activa:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 403** (`Regularización Evidencia`), dependiente del menú padre `237` (`Gestión Integral / Carga de Evidencias`), en el Módulo Paquetizado (`2`). Perfiles SSOT vinculados al dominio: Gestor de Obra, Validador PQT, Administrador HFC y Jefe de Obra EECC.
2. **Whitelist Operativa de Acceso Legacy:** El sistema legacy contempla control restrictivo por identificador de persona asignada en sesión, requiriendo habilitación explícita para la ejecución de cargas extemporáneas de expedientes.
3. **Existencia de Código de Obra:** El código de Itemplan debe encontrarse previamente registrado en el repositorio de obras, manteniendo asociación activa a subproyecto, empresa colaboradora y jefatura geográfica.
4. **Bifurcación por Tipo de Planta:**
   - **Planta Externa [Tipo Planta 1]:** La evidencia se consolida como Expediente Integral de Obra en la estructura archivística del Itemplan, reemplazando versiones previas e inactivando marcas anteriores con estado finalizado y validación inmediata.
   - **Planta Interna [Tipo Planta 2]:** La evidencia se registra como evidencia fotográfica y técnica bajo el directorio específico de Planta Interna (PIN), depurando archivos previos e inscribiendo el nuevo sustento en el repositorio de evidencias.
5. **Catálogo Maestro de 28 Estaciones Técnicas:** La parametrización técnica y asignación de evidencias de obra se homologa estrictamente contra el catálogo corporativo cerrado de estaciones:

| ID Estación | Descripción de Estación | Indicador Principal | Agrupador Padre | Tipo Estación | Indicador Ruta |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `1` | DISEÑO | No | - | - | No |
| `2` | COAXIAL | Sí | `0` | - | No |
| `3` | OC COAXIAL | Sí | `0` | - | No |
| `4` | FUENTE | No | - | - | No |
| `5` | FO | Sí | `0` | - | No |
| `6` | OC FO | Sí | `0` | - | No |
| `7` | ENERGIA | No | - | - | No |
| `8` | MULTIPAR | No | - | - | No |
| `9` | INST. TROBA | No | - | - | No |
| `10` | INTEGRACION TROBA | No | - | - | No |
| `11` | PIN | No | - | - | No |
| `12` | PART. OPTICA | No | - | - | No |
| `13` | UM | No | - | - | No |
| `14` | AT. CLIENTE | No | - | - | No |
| `15` | FO_ALIM | Sí | `5` | FO | No |
| `16` | FO_DIST | Sí | `5` | FO | No |
| `17` | ODF | No | - | - | No |
| `18` | RETIRO_CABLE | No | - | - | No |
| `19` | RUTA FO | No | - | - | Sí |
| `20` | LICENCIA | No | - | - | No |
| `21` | ADICIONALES_EXTRA | No | - | - | No |
| `22` | MANTENIMIENTO | No | - | - | No |
| `23` | RUTA COAX | No | - | - | Sí |
| `24` | TRANSPORTE | No | - | - | No |
| `25` | POSTE | No | - | - | No |
| `26` | INFRAESTRUCTURA | No | - | - | No |
| `27` | SIN TAPA | No | - | - | No |
| `28` | TAPA DAÑADA | No | - | - | No |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Regularización de Evidencia
1. **Paso 1 (Ingreso y Contextualización):** El operador autorizado accede a la ruta `/regularizarEvidenciaItemplan`. La consola inicializa el formulario de trabajo y verifica la presencia de un código de Itemplan remitido como parámetro contextual. Si la sesión o el perfil no se encuentran habilitados, el sistema redirecciona a la consola de inicio de sesión.
2. **Paso 2 (Búsqueda y Validación de Obra):** El usuario ingresa o confirma el código de Itemplan en el campo `#txtItemplan` y presiona el botón `#btnBuscar`. El sistema remite la solicitud de validación previa al endpoint de verificación, comprobando la existencia física de la obra y la vigencia de la sesión de la empresa colaboradora.
3. **Paso 3 (Apertura de Contenedor de Carga):** Confirmada la conformidad de la obra, el sistema habilita el componente de selección de archivo `#fileTable` y los contenedores dinámicos correspondientes (`#contCardMat`, `#cont_tb_evaluacion`).
4. **Paso 4 (Selección y Despacho del Archivo de Evidencia):** El usuario adjunta el expediente digital correspondiente (archivo comprimido o documento probatorio con extensión autorizada) y activa la orden de procesamiento. La interfaz despliega la ventana modal de progreso `#modalProgreso` para indicar el avance de la transferencia.
5. **Paso 5 (Bifurcación Archivística y Almacenamiento):**
   - Si la obra pertenece a **Planta Externa [Tipo Planta 1]**: El sistema verifica el directorio de expedientes de Itemplan. Si ya contenía archivos anteriores, ejecuta la limpieza controlada del directorio, deposita el nuevo archivo, cancela los registros de expediente vigentes en base de datos e inserta el nuevo registro de expediente con comentario de regularización, estado activo y validación automática.
   - Si la obra pertenece a **Planta Interna [Tipo Planta 2]**: El sistema asegura el árbol de directorios de evidencias fotográficas, crea el subdirectorio técnico PIN, almacena el archivo físico e inserta el nuevo registro en el repositorio de evidencias.
6. **Paso 6 (Cierre y Notificación Conforme):** Concluida la persistencia física y de base de datos, el sistema cierra la ventana modal `#modalProgreso` y despliega la confirmación de regularización exitosa en la pantalla.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Gestor de Obra / Usuario Autorizado"]
        node_start["🟢 Inicio: Ingreso a Consola de Regularización de Evidencia"] --> node_auth{"¿Cuenta con Sesión Activa y Permiso DB 403?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_user_check{"¿Usuario Habilitado para Regularización?"}
        node_user_check -- "No" --> node_login
        node_user_check -- "Sí" --> node_input["Ingresar Código de Itemplan en Consola"]
        node_input --> node_validar["Accionar Botón de Búsqueda y Validación"]
    end

    subgraph sub_validacion ["2. Orquestador de Validación y Preparación"]
        node_validar --> node_check_ip{"¿Itemplan Válido y Datos de Contrata Activos?"}
        node_check_ip -- "No / Sesión Expirada" --> node_err_val["Desplegar Mensaje de Error en Pantalla"]
        node_check_ip -- "Conforme" --> node_enable_upload["Habilitar Panel de Carga y Selección de Archivo"]
        node_enable_upload --> node_select_file["Adjuntar Archivo Digital de Evidencia"]
        node_select_file --> node_submit["Enviar Archivo de Evidencia para Procesamiento"]
    end

    subgraph sub_almacenamiento ["3. Procesamiento Archivístico y Persistencia"]
        node_submit --> node_open_modal["Desplegar Ventana Modal de Progreso"]
        node_open_modal --> node_eval_planta{"¿Tipo de Infraestructura Técnica de la Obra?"}
        
        node_eval_planta -- "Planta Externa (PEXT)" --> node_pext["Limpiar Directorio Previo y Guardar en Repositorio de Expedientes"]
        node_pext --> node_db_pext["Inactivar Expediente Previo e Insertar Nuevo Expediente Regularizado"]

        node_eval_planta -- "Planta Interna (PIN)" --> node_pin["Asegurar Directorio PIN y Almacenar Archivo Físico"]
        node_pin --> node_db_pin["Registrar Evidencia en Tabla de Evidencias Digitales"]

        node_db_pext --> node_close_modal["Cerrar Ventana Modal de Progreso y Notificar Éxito"]
        node_db_pin --> node_close_modal
        node_close_modal --> node_end["🔴 Fin: Expediente de Evidencia Regularizado Exitosamente"]
        node_err_val --> node_end
        node_login --> node_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / Usuario Autorizado
    participant UI as Consola Web (v_regularizar_evidencia_itemplan)
    participant MODAL as Ventana Modal de Progreso (#modalProgreso)
    participant CTRL as Orquestador Backend (C_regularizar_evidencia_itemplan)
    participant M_REG as Repositorio de Evidencias (m_regularizar_evidencia_itemplan)
    participant FS as Servidor de Archivos / Repositorio Digital

    U->>UI: 1. Accede a /regularizarEvidenciaItemplan
    UI->>CTRL: 2. Solicita inicialización de consola
    CTRL->>CTRL: 3. Valida sesión activa, perfil y habilitación de usuario
    CTRL-->>UI: 4. Renderiza formulario de captura con selector de Itemplan
    U->>UI: 5. Ingresa Itemplan y presiona Buscar (#btnBuscar)
    UI->>CTRL: 6. Envía petición de validación (validarCargaItemplanForRegEvidencia)
    CTRL->>M_REG: 7. Consulta datos del Itemplan (getInfoItemplan)
    M_REG-->>CTRL: 8. Retorna información técnica y tipo de planta
    CTRL-->>UI: 9. Confirma validación y autoriza habilitación de panel de carga
    U->>UI: 10. Selecciona archivo digital (#fileTable) y procesa carga
    UI->>MODAL: 11. Muestra ventana modal de progreso (#modalProgreso)
    UI->>CTRL: 12. Transfiere archivo y código de Itemplan (cargarEvidenciaLiquiPIN)
    ALT Tipo de Planta es Planta Externa [Tipo Planta 1]
        CTRL->>FS: 13a. Sanea directorio de expediente y almacena nuevo archivo
        CTRL->>M_REG: 14a. Cancela expediente anterior e inserta nuevo registro (insertExpediente)
    ELSE Tipo de Planta es Planta Interna (PIN)
        CTRL->>FS: 13b. Prepara directorio PIN y almacena archivo físico
        CTRL->>M_REG: 14b. Inserta registro de evidencia digital (insertEvidenciaPIN)
    END
    CTRL-->>UI: 15. Retorna respuesta de confirmación de carga exitosa
    UI->>MODAL: 16. Oculta ventana modal de progreso
    UI-->>U: 17. Despliega confirmación de evidencia cargada y regularizada
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#txtItemplan` | Campo de Entrada de Texto | Código unívoco de obra (13 caracteres) | Entrada mandatoria para identificar el expediente objeto de regularización. |
| `#btnBuscar` | Botón de Acción Principal | Función `validarCarga()` | Dispara la consulta y validación del Itemplan en el backend. |
| `#fileTable` | Selector de Archivo Local | Documento o archivo comprimido | Permite seleccionar el archivo de evidencia documental o fotográfica a cargar. |
| `#loadFileData` | Control de Datos de Archivo | Parámetros de archivo en memoria | Almacena temporalmente los metadatos del archivo seleccionado. |
| `#modalProgreso` | Ventana Modal de Notificación | Diálogo interactivo del sistema | Se despliega automáticamente durante la transferencia para advertir el estado de la carga. |
| `#contCardMat` | Contenedor Dinámico HTML | Contenedor de tarjeta informativa | Despliega información técnica de los componentes de obra regularizados. |
| `#contProgres` | Contenedor Dinámico HTML | Barra de progreso visual | Renderiza la barra de porcentaje durante la transmisión del archivo. |
| `#cont_tb_evaluacion` | Contenedor Dinámico HTML | Tabla de evaluación y resultados | Muestra el resumen y estado de la evidencia procesada. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Ausencia de código de Itemplan en solicitud** | `MSG-FIJ-001` | `MISSING_ITEMPLAN` | Control Documental y Obra | Bloqueo de consulta | Debe ingresar el itemplan para filtrar!! |
| **Sesión de contrata o usuario caducada** | `MSG-GLO-001` | `SESSION_EXPIRED` | Seguridad / Core RBAC | Interrupción de proceso y redirección | Su sesión ha expirado, ingrese nuevamente!! |
| **Omisión de archivo digital al procesar carga** | `MSG-FIJ-002` | `NO_FILE_SELECTED` | Operaciones de Carga | Detención de carga | Debe seleccionar un archivo para procesar data!! |
| **Fallo en recepción o integridad de código Itemplan** | `MSG-FIJ-003` | `ITEMPLAN_RECEIVE_ERROR` | Control de Integridad | Rechazo de transacción | Hubo un error al recibir el itemplan!! |
| **Error en creación de estructura física de carpetas** | `MSG-FIJ-004` | `DIR_CREATION_FAILED` | Infraestructura y Archivos | Interrupción de guardado | Hubo un error al crear la carpeta!! |
| **Fallo en persistencia de archivo en repositorio** | `MSG-FIJ-005` | `FILE_UPLOAD_FAILED` | Almacenamiento Digital | Detención y reporte | No se pudo subir el archivo: [NOMBRE_ARCHIVO] !! |
| **Error en inserción de evidencia en base de datos** | `MSG-FIJ-006` | `DB_INSERT_EVIDENCIA_ERROR` | Base de Datos y Persistencia | Deshacer cambios | Hubo un error al insertar en la tabla itemplan_evidencia!! |
| **Acceso no autorizado sin perfil o usuario habilitado** | `MSG-GLO-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Redirección inmediata a login | Acceso restringido: usuario no habilitado para regularización |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código RN | Nombre de la Regla | Descripción Operativa y Gobernanza |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Secuencia Obligatoria de Estados del Itemplan | El Itemplan debe encontrarse en una etapa operativa que admita subsanación de expediente previa a la liquidación definitiva. |
| **`RN-GLO-002`** | Prerrequisito de Autenticación y Rol Activo (RBAC / JWT) | El acceso a la funcionalidad de regularización está estrictamente reservado a usuarios con Permiso DB 403 y sesión activa verificada. |
| **`RN-FIJ-001`** | Validación de Ítem Plan y Estado Operativo | El código de Itemplan debe existir de manera unívoca en el inventario de obras y mantener coherencia con la empresa colaboradora ejecutora. |
| **`RN-FIJ-019`** | Los 4 Puntos de Control Obligatorios para Liquidar Obra | La carga completa y verídica de evidencias documentales y fotográficas As-Built es obligatoria e ineludible para viabilizar el cierre y liquidación de obra. |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Regularización de Evidencias Digitales de Obra (`HU-FIJ-001`)
* **Propósito Operativo:** Brindar a los operadores de obra una interfaz centralizada y controlada para buscar expedientes de obra e incorporar de manera extemporánea o correctiva los archivos de sustento fotográfico y documental, asegurando la clasificación por tipo de planta y la consistencia del archivo probatorio.
* **Criterios de Entrada:** Usuario con sesión vigente y Permiso DB 403 habilitado en el árbol de permisos de Gestión Integral; código de Itemplan registrado en el sistema.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Acceso y Contexto de Obra:** Verifica la habilitación del usuario en sesión. Comprueba que el código de Itemplan introducido en `#txtItemplan` exista físicamente y posea datos asociados de empresa colaboradora y central técnica.
  - **Eje 2: Habilitación de Controles de Carga:** Habilita el control de subida `#fileTable` y los contenedores informativos solo tras la confirmación de consistencia del Itemplan.
  - **Eje 3: Clasificación Archivística Diferenciada:** Si la obra corresponde a Planta Externa, almacena el archivo en el repositorio de expedientes generales e invalida los expedientes anteriores en base de datos. Si corresponde a Planta Interna, resguarda el archivo en el directorio especializado PIN e inscribe el registro en la tabla de evidencias.
  - **Eje 4: Supervisión Visual mediante Diálogo Modal:** Despliega `#modalProgreso` mientras se efectúa la transferencia física del archivo y el registro de base de datos, garantizando retroalimentación visual al operador.
  - **Eje 5: Auditoría y Persistencia de Transacción:** Registra la fecha y hora oficial del sistema, el usuario responsable de la acción y la ruta física final del archivo resguardado.
* **Resultado y Efecto de Negocio:** Habilitación de evidencias probatorias válidas para auditoría técnica y cumplimiento del requisito mandatorio de liquidación de obra estipulado en `RN-FIJ-019`.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `validarCarga()`, `cargarEvidenciaLiquiPIN()` en `cf_pqt_plan_obra/C_regularizar_evidencia_itemplan.php`, modelos `m_regularizar_evidencia_itemplan.php` y vista `vf_pqt_plan_obra/v_regularizar_evidencia_itemplan.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Bandeja de Validación de Obras:** Los expedientes regularizados quedan visibles para los supervisores técnicos encargados de certificar la culminación de los trabajos de campo.
- **Módulo de Liquidación Administrativa y Financiera:** La existencia de evidencias cargadas subsana bloqueos de liquidación, permitiendo que la obra avance a estado Pre-Liquidado o Terminado.
- **Auditoría Externa y Archivo Histórico:** Garantiza la disponibilidad permanente de los sustentos digitales de infraestructura ante eventuales inspecciones regulatorias.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
1. **Dado** un usuario con Permiso DB 403 en la consola `/regularizarEvidenciaItemplan`, **Cuando** ingrese un código de Itemplan válido y accione el botón `#btnBuscar`, **Entonces** el sistema validará la existencia del expediente y habilitará el control de adjuntos `#fileTable`.
2. **Dado** un expediente de Planta Externa validado, **Cuando** el usuario adjunte un archivo de evidencia conforme y procese la carga, **Entonces** el sistema guardará el archivo en el directorio de expedientes, cancelará expedientes previos e insertará el nuevo registro con estado activo.
3. **Dado** un expediente de Planta Interna validado, **Cuando** el usuario procese la carga de evidencia, **Entonces** el sistema resguardará el archivo en la subcarpeta PIN y registrará la evidencia en la tabla de evidencias digitales.
4. **Dado** un intento de carga sin seleccionar archivo o con sesión vencida, **Cuando** se envíe la solicitud, **Entonces** el sistema bloqueará la operación, mantendrá la integridad del almacenamiento y desplegará la advertencia correspondiente.
