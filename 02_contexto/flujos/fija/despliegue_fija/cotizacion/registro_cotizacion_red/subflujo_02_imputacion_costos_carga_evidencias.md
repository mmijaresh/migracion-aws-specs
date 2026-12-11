---
flow_id: "FL-FIJ-SUB-040-02-IMPUTACION-COSTOS-EVIDENCIAS"
name: "Sub-Flujo de Imputación de Costos y Carga de Evidencias Técnicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/insertEviCoti"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
child_stories:
  - "HU-FIJ-040-02"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-03"
  - "RN-COT-04"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "carga_masiva", "robot"]
legacy_trace:
  route: "/insertEviCoti"
  controller: "C_carga_archivo_robot"
  method: "insertEviCoti"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Imputación de Costos y Carga de Evidencias Técnicas (`/insertEviCoti`)

> **Identificador del Flujo:** `FL-FIJ-SUB-040-02-IMPUTACION-COSTOS-EVIDENCIAS`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso DB:** `114` (`Registro de Cotizacion RED`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/insertEviCoti`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-registro_cotizacion_red.md`](../cotizacion-registro_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-040-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-COT-01`, `RN-COT-03`, `RN-COT-04`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el formulario modal interactivo (`#edi-evidencias`) para la captura, pre-cálculo automatizado y bloqueo de valores monetarios de Mano de Obra (MO) y Materiales (MAT), junto con la gestión condicional del cronograma de duración y la carga, sanitización y almacenamiento del expediente técnico de sustento (`.pdf`, `.zip`, `.rar`, `.xlsx`). Este subproceso evalúa dinámicamente la tipología de la obra para determinar si los costos deben ser derivados de órdenes presupuestales preexistentes o digitados manualmente, conmutando la situación operativa del expediente de `SIN EVIDENCIA` (estado `1`) a `CON EVIDENCIA` (estado `2`) y habilitando su posterior despacho formal a validación.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Empresa Colaboradora (EECC) | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Sistema Orquestador / HubLean Core |
|---|:---:|:---:|:---:|
| **1. Apertura e Inspección de Parámetros** | **A / R** | **A / R** | **S** (Evalúa tipología, costos automáticos y gerencia en `/getInfoCoti`) |
| **2. Captura o Bloqueo Preventivo de Montos** | **A / R** | **A / R** | **S** (Auto-completa y bloquea MO/MAT si aplica o habilita edición manual) |
| **3. Carga y Sanitización de Archivo de Sustento** | **A / R** | **A / R** | **S** (Valida patrón alfanumérico estricto `^[a-zA-Z0-9._-]+$`) |
| **4. Persistencia y Transición de Estado** | I | I | **S** (Almacena en disco, persiste importes y conmuta a `CON EVIDENCIA`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Autenticación RBAC
1. **Autenticación y Autorización RBAC:** Sesión activa con el Permiso DB `114` (**`Registro de Cotizacion RED`**, Menú Padre `230` - `Cotización`, Módulo `2` - Red Fija), asignado normativamente a los perfiles **`GESTOR DE OBRA` (Perfil Gestor de Cotizaciones / TDP [92] - TDP)**, **`EECC DISENO` / `GESTOR EECC PEXT` (Perfiles 19, 86 - Contratas)**, **`ADMINISTRADOR` (Perfil Administrador TDP [4])** y **`TERRITORIO_INGENIERIA_GESTOR` (Perfil Auditor Financiero [145])** según el Catálogo Maestro Fija.
2. **Custodia Operativa Vigente:** El usuario en sesión debe ostentar la responsabilidad de la cotización (`responsable == row->responsable`), desbloqueando el icono de lápiz en la grilla.
3. **Restricción de Nomenclatura (`RN-COT-04`):** El nombre del archivo digital debe cumplir estrictamente con el patrón alfanumérico sin tildes, eñes, espacios ni caracteres especiales (`^[a-zA-Z0-9._-]+$`).

### 2.2 Entidades y Campos Maestros Consultados en Base de Datos
Al invocar el servicio de parametrización (`/getInfoCoti`), el backend ejecuta la extracción relacional sobre el núcleo maestro de la obra para sustentar las decisiones de negocio:

| Entidad Relacional | Campo / Atributo | Propósito Funcional y Valor de Negocio |
|---|---|---|
| `planobra` | `itemplan` | Identificador unívoco del expediente de obra. |
| `planobra` | `idSubProyecto` | Subproyecto asignado para clasificar la obra y extraer tarifas marco. |
| `planobra` | `idEstadoPlan` | Estado de la obra en el ciclo de vida de despliegue. |
| `planobra` | `idEmpresaColab` | Identificador de la contrata asignada para validación de custodia. |
| `subproyecto` | `idProyecto` | Proyecto macro de pertenencia para identificar tipologías especiales. |
| `subproyecto` | `costo_unitario_mo` | Tarifa unitaria pactada por baremo normativo de Mano de Obra. |
| `subproyecto` | `flg_ruta` | Bandera de red mayorista (`flg_mayorista`) para parametrizar transporte. |
| `proyecto` | `idGerencia` | Gerencia requirente (evalúa si pertenece a O&M / Gerencia `2`). |
| `planobra_po` | `costo_total` (Área `2`) | Sumatoria de importes de órdenes presupuestales de Mano de Obra activas. |
| `planobra_po` | `costo_total` (Área `1`) | Sumatoria de importes de órdenes presupuestales de Materiales activas. |

### 2.3 Matriz de Reglas de Decisión Presupuestal y Bloqueo Poka-Yoke
El sistema cruza los datos maestros obtenidos contra la matriz normativa para dictaminar la modalidad de captura y los controles visuales del modal:

| Regla de Clasificación | Catálogo de Identificadores Aplicables | Comportamiento del Sistema | Efecto en Formulario Modal (`#edi-evidencias`) | Valor Gerencial y Mitigación de Riesgos |
|---|---|---|---|---|
| **Automatización por Emergencia** | Proyectos IDs: `70` (Daño Causante Desconocido), `71` (Robo), `88` (Cortes), `90` (Daño Causante Conocido), `93` (Monetización CAPEX), `94` (Monetización OPEX), `105` (Pronatel Lambayeque), `133`, `134`, `135`, `136`, `148`, `153`, `197` | Activa `hasMontoAutomatico = 1`. Recupera sumatoria de órdenes PO de Mano de Obra y Materiales. | Puebla `#inputMonto` y `#inputMontoMat` y **aplica bloqueo estricto (`disabled = true`)**. | **Cero Alteración Fraudulenta:** Impide sobreprecios en atenciones de emergencias críticas. |
| **Automatización en Monetización** | Subproyectos IDs: `1099` (Red Directa), `1100` (Compactación), `1101`, `1102` (Precompactación), `1103` (Desmontaje) | Activa `hasMontoAutomatico = 1`. Extrae costos precalculados de órdenes presupuestales. | Puebla `#inputMonto` y `#inputMontoMat` y **aplica bloqueo estricto (`disabled = true`)**. | **Gobernanza de Tarifas:** Asegura el respeto a los baremos corporativos negociados. |
| **Automatización en Edificaciones** | Proyecto ID: `21` (Cableado de Edificios) | Activa `hasMontoAutomatico = 1`. Asigna sumatoria de importes de órdenes PO. | Puebla `#inputMonto` y `#inputMontoMat` y **aplica bloqueo estricto (`disabled = true`)**. | **Estandarización Operativa:** Evita inconsistencias en despliegues masivos en edificios. |
| **Cotización Manual Regular** | Obras fuera de los catálogos de Emergencias, Monetización o Edificios | Fija `hasMontoAutomatico = null`. | Mantiene `#inputMonto` e `#inputMontoMat` vacíos y habilitados para digitación manual. | **Flexibilidad de Negocio:** Permite capturar propuestas en obras con ingeniería singular. |
| **Condicionamiento de Duración (O&M)** | Obras pertenecientes a la Gerencia de Mantenimiento (`idGerencia = 2`, `countGerencia > 0`) | Exige registro de cronograma estimado. | Mantiene visible el contenedor `#contDuracion` y el campo de duración en días. | **Control Contractual:** Permite auditar plazos y SLA en actividades de mantenimiento. |
| **Simplificación de Cronograma Estándar** | Obras fuera de la gerencia de mantenimiento (`countGerencia == 0`) | Suprime el requerimiento de duración en la captura. | Oculta el contenedor `#contDuracion` (`display: none`). | **Eficiencia Operativa:** Evita la carga de datos innecesarios en obras estándar. |

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Inspección Paramétrica de la Obra y Apertura de Formulario
1. En la consola `/reCoti`, el operador en custodia hace clic en el icono de lápiz de la columna `ACCIÓN`.
2. La interfaz inicializa el formulario `#edi-evidencias`:
   - Coloca el título dinámico con el código de obra (`#tituloModalEvi`: *"Itemplan {itemplan}"*).
   - Limpia los campos de montos (`#inputMonto`, `#inputMontoMat`) y duración (`#inputDuracion`).
   - Despliega pantalla de espera preventiva (*"Espere por favor..."*).
3. El frontend consulta la parametrización de la obra al servicio `/getInfoCoti`, enviando el identificador del expediente (`itemplan`).
4. **Lógica de Negocio y Clasificación en Servidor (`getInfoCotizacion`):**
   - El sistema consulta los datos maestros de la obra: subproyecto, proyecto, gerencia (`idGerencia`), costo unitario de mano de obra y bandera de red mayorista (`flg_ruta`).
   - Evalúa el catálogo de proyectos y subproyectos para determinar la modalidad presupuestal:
     * **Modalidad de Cotización Automática (`hasMontoAutomatico = 1`):** Si la obra pertenece al catálogo de Emergencias, Subproyectos Monetizados o Cableado de Edificaciones, el sistema calcula de forma desasistida:
       - **Costo de Mano de Obra:** Sumatoria de costos de órdenes PO de Mano de Obra asociadas a la obra, o la tarifa unitaria pactada en el subproyecto.
       - **Costo de Materiales:** Sumatoria de costos de órdenes PO de Materiales asociadas a la obra.
     * **Modalidad de Cotización Manual (`hasMontoAutomatico = null`):** Para obras de red regular o no estandarizadas, el sistema no pre-carga importes, permitiendo la formulación directa del operador.
   - Evalúa la pertinencia del cronograma de ejecución (`countGerencia`):
     * Si la obra no pertenece a la Gerencia de Operación y Mantenimiento (`idGerencia != 2`, `countGerencia == 0`), el cronograma de duración en días no es aplicable.
     * Si la obra pertenece a dicha gerencia, la duración en días es exigible.
   - Retorna la estructura de parametrización con los importes resueltos, banderas de automatización y configuración de gerencia.

### 3.2 Adaptación Dinámica de la Interfaz y Captura
1. Al recibir la respuesta de parametrización, el frontend adapta los controles del modal `#edi-evidencias`:
   - **Caso Costos Automáticos (`hasMontoAutomatico == 1`):**
     * Puebla automáticamente `#inputMonto` con el costo de Mano de Obra recuperado.
     * Puebla automáticamente `#inputMontoMat` con el costo de Materiales recuperado.
     * **Bloqueo Poka-Yoke de Seguridad:** Inhabilita ambos campos (`disabled = true`), impidiendo que el operador modifique manualmente costos derivados de contratos marco u órdenes de compra pre-aprobadas.
   - **Caso Costos Manuales (`hasMontoAutomatico != 1`):**
     * Mantiene los campos `#inputMonto` e `#inputMontoMat` habilitados para digitación directa.
   - **Regulación del Campo Duración:**
     * Si `countGerencia == 0`, oculta completamente el contenedor de duración (`#contDuracion` con estilo `display: none`).
     * Si `countGerencia > 0`, mantiene visible el campo `#inputDuracion` para el registro del plazo estimado de ejecución.
2. El sistema despliega la ventana modal `#edi-evidencias` al operador.
3. El operador digita los montos (en caso de modalidad manual) e interactúa con el componente Dropzone para adjuntar el archivo de sustento técnico.
4. **Validación Preventiva de Nomenclatura (Poka-Yoke):**
   - Al seleccionar o soltar el archivo en el contenedor, el sistema evalúa inmediatamente el nombre del archivo mediante la expresión regular `^[a-zA-Z0-9._-]+$`.
   - Si detecta espacios, tildes, letras eñes o caracteres especiales, bloquea de inmediato la carga y despliega la advertencia literal:  
     `"Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales o tildes."`.

### 3.3 Procesamiento de Guardado, Persistencia y Transición
1. El operador pulsa el botón *"Guardar"*.
2. El sistema transmite la solicitud de registro al servicio `/insertEviCoti`:
   - Valida que el monto de Mano de Obra no esté vacío (alerta: `"Ingresar monto MO"`).
   - Valida que el monto de Materiales no esté vacío (alerta: `"Ingresar monto MAT"`).
   - Valida que exista al menos un archivo de respaldo adjunto (alerta: `"Ingresar evidencia."`).
3. El servidor crea el directorio físico en el sistema de almacenamiento (`./uploads/cotizacion/{itemplan}/`), mueve y custodia el archivo de sustento.
4. **Persistencia Relacional en Base de Datos:**
   - Actualiza la tabla `planobra_cotizacion` registrando los importes de Mano de Obra, Materiales, duración, ruta del archivo digital (`ruta_pdf`) y transiciona el estado operativo a **`2`** (`CON EVIDENCIA`).
   - Asienta el evento inmutable de auditoría en `log_cotizacion` (Acción `5` - `REGISTRO DE EVIDENCIA` y/o Acción `4` - `ACTUALIZACION DE MONTO`).
5. **Cierre y Habilitación de Despacho:**
   - El sistema cierra el modal `#edi-evidencias`, refresca la grilla de cotizaciones y exhibe la notificación de éxito:  
     `"Se guardó la cotización y la evidencia correctamente."`.
   - En la fila del expediente, la situación conmuta visualmente a `CON EVIDENCIA` y habilita de inmediato el botón de despacho formal `ENVIAR` (`btnEnviarCoti` con icono de verificación circular).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Imputación de Cotización]) --> ClicEditar["Operador Pulsa Icono de Edición en Columna ACCIÓN"]
    ClicEditar --> ConsultarParametros["Consultar Parámetros y Reglas de Tipología de Obra"]
    
    ConsultarParametros --> EvaluarTipologia{"¿Obra en Emergencia, Monetización o Cableado de Edificios?"}
    
    EvaluarTipologia -- "Sí" --> AsignarAutomaticos["Calcular Costos MO y MAT desde Órdenes Presupuestales"]
    AsignarAutomaticos --> PoblarYBloquear["Poblar Campos MO/MAT y Bloquear Edición Manual"]
    
    EvaluarTipologia -- "No" --> HabilitarManuales["Habilitar Campos MO y MAT para Captura Directa"]
    
    PoblarYBloquear --> EvaluarGerencia{"¿Obra Pertenece a Gerencia de Mantenimiento?"}
    HabilitarManuales --> EvaluarGerencia
    
    EvaluarGerencia -- "Sí" --> MostrarDuracion["Mantener Visible Campo de Duración en Días"]
    EvaluarGerencia -- "No" --> OcultarDuracion["Ocultar Campo de Duración en Formulario"]
    
    MostrarDuracion --> DesplegarFormulario["Desplegar Modal Formulario con Itemplan Destacado"]
    OcultarDuracion --> DesplegarFormulario
    
    DesplegarFormulario --> SeleccionarArchivo["Operador Selecciona o Arrastra Archivo de Evidencia"]
    SeleccionarArchivo --> ValidarNombre{"¿Nombre de Archivo Cumple con Regla Alfanumérica?"}
    
    ValidarNombre -- "No (Tiene Tildes o Espacios)" --> AlertaNomenclatura["Bloquear Carga y Exigir Renombrar Archivo"]
    AlertaNomenclatura --> SeleccionarArchivo
    
    ValidarNombre -- "Sí (Conforme)" --> ClicGuardar["Operador Pulsa Botón Guardar"]
    ClicGuardar --> ValidarCompletitud{"¿Montos MO/MAT y Archivo Presentes?"}
    
    ValidarCompletitud -- "No" --> AlertaFaltantes["Notificar Campos o Evidencia Faltante"]
    AlertaFaltantes --> DesplegarFormulario
    
    ValidarCompletitud -- "Sí" --> GuardarServidor["Almacenar Archivo en Directorio Físico de Obra"]
    GuardarServidor --> PersistirTransaccion["Actualizar Importes en Base de Datos y Conmutar a Estado CON EVIDENCIA"]
    PersistirTransaccion --> AsentarBitacora["Registrar Asiento de Auditoría en Historial"]
    AsentarBitacora --> HabilitarDespacho["Refrescar Grilla y Habilitar Botón ENVIAR a Validación"]
    HabilitarDespacho --> FinExito([🔴 Fin: Expediente Sustentado y Bloqueado])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador en Custodia (EECC / TDP)
    participant UI as Consola Web (/reCoti)
    participant Modal as Formulario Modal (#edi-evidencias)
    participant Backend as Controlador de Cotizaciones
    participant Repositorio as Repositorio de Obra y Costos
    participant Almacenamiento as Sistema de Archivos Digitales

    Operador->>UI: Clic en icono de edición (columna ACCIÓN)
    UI->>Backend: Solicita parametrización de cotización con itemplan
    Backend->>Repositorio: Consulta datos de proyecto, subproyecto y gerencia
    alt Obra de Emergencia, Monetización o Edificio
        Backend->>Repositorio: Extrae costos precalculados de órdenes presupuestales
        Backend-->>UI: Retorna costos unitarios y bandera de automatización activa
        UI->>Modal: Asigna importes MO/MAT y bloquea campos de texto
    else Obra Estándar
        Backend-->>UI: Retorna bandera de captura manual
        UI->>Modal: Habilita campos MO/MAT para digitación
    end
    alt Obra No Pertenece a Gerencia de Mantenimiento
        UI->>Modal: Oculta contenedor de duración en días
    end
    UI->>Modal: Despliega ventana de captura al operador
    
    Operador->>Modal: Adjunta archivo de respaldo técnico
    Modal->>Modal: Valida patrón alfanumérico sin caracteres especiales
    alt Nombre no cumple regla
        Modal-->>Operador: Alerta de nomenclatura inválida y bloquea subida
    else Nombre conforme
        Operador->>Modal: Clic en botón Guardar
        Modal->>Backend: Envía formulario con montos y archivo adjunto
        Backend->>Almacenamiento: Crea directorio de obra y deposita archivo físico
        Backend->>Repositorio: Actualiza importes, ruta PDF y estado = 2 (CON EVIDENCIA)
        Backend->>Repositorio: Inserta evento de auditoría en bitácora
        Backend-->>UI: Retorna confirmación de guardado exitoso
        UI->>Modal: Cierra ventana de captura
        UI->>UI: Refresca grilla, actualiza etiqueta a CON EVIDENCIA y activa botón ENVIAR
        UI-->>Operador: Notifica operación exitosa en pantalla
    end
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/getInfoCoti` | Consulta de reglas de tipología, costos automáticos y visibilidad de gerencia |
| **Consola Web** | Formulario Multipart POST | `/insertEviCoti` | Transmisión de importes económicos y binario de sustento técnico |
| **Controlador Orquestador** | PHP CodeIgniter | `C_registrar_cotizacion -> getInfoCotizacion` | Evaluación de reglas de negocio de costos automáticos y gerencia |
| **Controlador Orquestador** | PHP CodeIgniter | `C_registrar_cotizacion -> insertEvidenciaByItemplan` | Validación de datos, depósito de archivo en disco y delegación |
| **Almacenamiento Local** | Sistema de Archivos | `./uploads/cotizacion/{itemplan}/` | Custodia física estructurada del expediente digital de sustento |
| **Modelo de Cotización** | Actualización Relacional | `m_registrar_cotizacion -> updateCotizacion` | Persistencia de importes MO/MAT, ruta del PDF y estado `CON EVIDENCIA` |
| **Auditoría** | Inserción Relacional | `m_log_cotizacion -> insertLog` | Registro del evento de actualización económica y evidencia |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva al interactuar con el formulario | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 114 | Seguridad y Accesos TI | Inhabilita controles de captura y restringe visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Fallo en Extracción de Parámetros** | `MSG-FIJ-086` | Error al consultar datos maestros de la obra | Soporte Técnico / Base de Datos | Emite notificación de advertencia | `"Hubo un error al traer la info del itemplan."` |
| **Nombre de Archivo Inválido** | `MSG-FIJ-087` | Caracteres especiales, tildes o espacios en el nombre | Validación Funcional | Bloquea la subida en el componente de carga | `"Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales o tildes."` |
| **Omisión de Monto de Mano de Obra** | `MSG-FIJ-088` | Campo Mano de Obra vacío en modalidad manual | Validación Funcional | Detiene el procesamiento e indica campo requerido | `"Ingresar monto MO"` |
| **Omisión de Monto de Materiales** | `MSG-FIJ-089` | Campo Materiales vacío en modalidad manual | Validación Funcional | Detiene el procesamiento e indica campo requerido | `"Ingresar monto MAT"` |
| **Falta de Archivo de Evidencia** | `MSG-FIJ-090` | Intento de guardado sin archivo adjunto | Validación Funcional | Detiene la operación y exige adjuntar sustento | `"Ingresar evidencia."` |
| **Guardado de Cotización Exitoso** | `MSG-FIJ-091` | Montos y archivo persistidos satisfactoriamente | Gestión de Cotizaciones | Conmuta a CON EVIDENCIA y habilita botón ENVIAR | `"Se guardó la cotización y la evidencia correctamente."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El guardado exige rol autorizado con Permiso DB `114` en el módulo paquetizado.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Toda modificación económica o carga documental asienta un registro inmutable en `log_cotizacion`.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** Las obras deben conservar su estado de pre-registro durante la formulación de costos.
- **`RN-FIJ-002` (Control de Presupuesto y Baremos de Red):** Los costos declarados son fiscalizados contra los baremos normativos de obra.
- **`RN-COT-01` (Inicialización y Valores por Defecto):** La imputación exitosa conmuta el estado operativo del expediente a `CON EVIDENCIA` (estado `2`).
- **`RN-COT-03` (Automatización vs Captura Manual):** Dictamina que obras de emergencias, monetización o edificios pre-carguen y bloqueen costos de órdenes PO, mientras que obras estándar permitan digitación manual.
- **`RN-COT-04` (Sanitización Estricta de Nombre de Archivo):** Obliga al cumplimiento de la expresión regular alfanumérica `^[a-zA-Z0-9._-]+$`.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 2: Imputación de Costos MO/MAT y Gestión de Evidencias Técnicas [HU-FIJ-040-02]
* **Propósito Operativo:** Capturar, calcular y respaldar la propuesta económica de una obra de Red Fija mediante el registro o pre-cálculo de costos de mano de obra y materiales, la parametrización de plazos y la carga de su evidencia técnica sanitizada.
* **Criterios de Entrada:** Selección de una obra en custodia en la consola `/reCoti`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Determinación Presupuestal Automatizada:** Si pertenece a tipologías especiales (emergencias, monetización, cableado), extrae importes de órdenes presupuestales y bloquea edición manual. En caso contrario, habilita digitación.
  - **Eje 2: Condicionamiento de Cronograma:** Si la obra pertenece a la gerencia de mantenimiento, mantiene visible y exigible el campo de duración en días.
  - **Eje 3: Validación Estructural de Evidencia:** Exige nombre de archivo alfanumérico sin caracteres especiales ni espacios.
  - **Eje 4: Transición Operativa:** Conmuta la obra a estado `CON EVIDENCIA` y habilita el botón de despacho formal a validación.
* **Resultado y Efecto de Negocio:** Cotización formulada, respaldada y blindada contra alteraciones no autorizadas, lista para remisión gerencial.
* 📌 **Traza Legacy de Verificación:** Controlador `C_registrar_cotizacion.php` (`getInfoCotizacion()`, `insertEvidenciaByItemplan()`) y vista `v_registrar_cotizacion.php` (`openUploadFile()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Despacho a Validación:** La presencia de evidencia técnica y la condición `CON EVIDENCIA` son requisitos bloqueantes e indispensables para habilitar el botón de envío formal (`btnEnviarCoti`).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Cotización con Costos Automáticos y Bloqueo de Edición
* **Dado que** la contrata interactúa con una obra perteneciente a proyectos de Emergencia o Subproyectos Monetizados,
* **Cuando** hace clic en el icono de edición de la columna `ACCIÓN`,
* **Entonces** el sistema consulta `/getInfoCoti`, pre-carga automáticamente los montos de Mano de Obra y Materiales desde las órdenes PO asociadas, y bloquea ambos campos impidiendo su modificación manual.

#### Escenario 2: Cotización Manual en Obra Estándar
* **Dado que** la contrata interactúa con una obra de tipología estándar,
* **Cuando** hace clic en el icono de edición,
* **Entonces** el sistema abre el modal `#edi-evidencias` con los campos de Mano de Obra y Materiales habilitados para captura manual y, si la obra no pertenece a la gerencia de mantenimiento, oculta el campo de duración en días.

#### Escenario 3: Bloqueo Preventivo por Nombre de Archivo No Permitido
* **Dado que** el operador intenta adjuntar un archivo denominado `sustento obra civil #1.pdf`,
* **Cuando** el archivo es evaluado por el componente de carga,
* **Entonces** el sistema detecta espacios y caracteres no alfanuméricos, rechaza la carga y despliega la advertencia `"Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales o tildes."`.

#### Escenario 4: Guardado Exitoso y Habilitación de Despacho
* **Dado que** el operador cuenta con montos válidos y un archivo de sustento conforme,
* **Cuando** pulsa el botón *"Guardar"*,
* **Entonces** el sistema deposita el archivo en disco, actualiza la cotización en base de datos, conmuta la situación a `CON EVIDENCIA` y habilita de inmediato el botón de despacho `ENVIAR` en la grilla principal.
