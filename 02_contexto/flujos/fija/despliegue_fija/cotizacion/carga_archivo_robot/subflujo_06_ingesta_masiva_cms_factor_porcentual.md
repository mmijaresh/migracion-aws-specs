---
flow_id: "FL-FIJ-RT-CARGA-ROBOT-06-CMS-FACTOR-PORCENTUAL"
name: "Sub-Flujo de Ingesta Masiva CMS y Factor Porcentual"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/procesarDataCMS"
legacy_controller: "cf_tranferencias/C_cargar_archivo_cms"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_tranferencias/M_tranferencia_cms"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-carga_archivo_robot.md"
child_stories:
  - "HU-FIJ-038-06"
participants:
  - "OPERADOR ROBOT RPA Perfil Operador Robot Ingesta [105]"
  - "ADMINISTRADOR [Perfil Administrador]"
  - "GESTOR DE OBRA Perfil Gestor de Cotizaciones / TDP [92]"
  - "VALIDADOR PQT Perfil Jefatura Regional [51]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-018"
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
  route: "/procesarDataCMS"
  controller: "C_carga_archivo_robot"
  method: "procesarDataCMS"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Ingesta Masiva CMS y Factor Porcentual (`/procesarDataCMS`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGA-ROBOT-06-CMS-FACTOR-PORCENTUAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_tranferencias/C_cargar_archivo_cms.php`  
> **Permiso ID:** `291` (`Carga Cto - Robot`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/procesarDataCMS`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-carga_archivo_robot.md`](../cotizacion-carga_archivo_robot.md)  
> **Historias Hijas:** `HU-FIJ-038-06`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Estandarizar y auditar la ingesta masiva del inventario de infraestructura de telecomunicaciones proveniente del sistema CMS (Cable Management System) y la parametrización de factores porcentuales de costos desde la pestaña `#masivo_cto_edif_cms` de la consola de Carga Archivo Robot. Este subproceso permite cargar archivos de texto plano estructurado (`.txt` delimitado por barras verticales `|`), poblar la tabla maestra de CMS `a_carga_ftp_edificios_cms`, fusionar y clasificar los terminales ópticos en edificaciones dentro de `cto_ubicacion_edificio` combinando bases RFP1 y RFP2, y registrar la trazabilidad operacional en el libro contable de auditoría `log_registro_archivos_ot`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Robot RPA Perfil Operador Robot Ingesta [105] | Administrador [Perfil Administrador] | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Selección de Archivo CMS (`#masivo_cto_edif_cms`)** | **A / R** | C | I | **S** (Valida formato y extensión .txt) |
| **2. Transmisión y Procesamiento (`procesarDataCMS`)** | **A / R** | I | I | **S** (Almacena temporalmente e inicia ingesta por lotes) |
| **3. Carga Masiva a Base de Datos (`uploadDataCMS`)** | I | **A** | C | **S** (Ejecuta carga en bloque a `a_carga_ftp_edificios_cms`) |
| **4. Fusión de Edificaciones y Parametrización Porcentual** | I | **A** | C | **S** (Consolida en `cto_ubicacion_edificio` y registra log tipo 9) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Usuario con perfil Operador RPA o Administrador y Permiso DB `291`.
2. **Estructura del Archivo CMS:** Archivo de texto plano con codificación UTF-8 / ANSI, delimitado por tuberías (`|`), conteniendo códigos de nodo, códigos de terminal, tecnología, número de bornes totales y ocupados (`codnod`, `codtrtrn`, `codlex`, `codtap`, `tiptap`, `numbor`, `numborocu`, `tipotecno`, `codsirope`).
3. **Módulo de Cotización Activo:** Tablas maestras de edificaciones (`a_carga_ftp_edificios` y `a_carga_ftp_fusion`) previamente cargadas para permitir la unión y resolución unívoca de terminales.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Carga del Archivo de Texto CMS
1. El usuario se posiciona en la pestaña `#masivo_cto_edif_cms`.
2. El sistema muestra la advertencia: `"- La estructura del archivo debe estar en formato .txt"`.
3. El operador presiona el selector de archivo `#archivo` y selecciona la exportación oficial de CMS (ej. `glteasg001_17052021.txt`).
4. Al pulsar el botón `#btnProcesar` (`procesarData()`), el sistema despliega un diálogo de confirmación SweetAlert solicitando validar los datos antes de continuar.

### 3.2 Procesamiento en Servidor y Carga Masiva a Base de Datos
1. La consola transmite el archivo vía FormData a `/procesarDataCMS` (`cf_tranferencias/C_cargar_archivo_cms/procesarCMS`).
2. Se activa el indicador visual `#loadGif1` y se inhabilita temporalmente el botón `#btnProcesar`.
3. El backend verifica y crea si no existe la carpeta física `./uploads/file_listado_edificios_cms/`.
4. El archivo se guarda localmente y se invoca `uploadDataCMS($rutaDestinoArchivo, $nombreArchivo)` en el modelo `M_tranferencia_cms`.
5. Se inicia una transacción atómica:
   - Se trunca la tabla receptora `a_carga_ftp_edificios_cms`.
   - Se ejecuta la instrucción masiva de base de datos (`LOAD DATA LOCAL INFILE`) mapeando las columnas correspondientes del archivo de texto.
   - Ante fallas en la carga del archivo, se ejecuta rollback y se asienta el evento en `log_registro_archivos_ot` con tipo 9.

### 3.3 Consolidación en el Catálogo de Edificaciones y Parametrización
1. Habiendo cargado el archivo CMS exitosamente, el sistema trunca la tabla `cto_ubicacion_edificio`.
2. Se ejecuta la sentencia de consolidación atómica que agrupa terminales de dos fuentes maestras:
   - **Fuente RFP2:** Terminales resultantes del cruce entre `a_carga_ftp_edificios` y la vista analítica `view_carga_ftp_cms` por código de terminal.
   - **Fuente RFP1:** Terminales registrados en `a_carga_ftp_fusion` cuya ubicación corresponda a Edificios, Centro Comercial, Site Holder o Edificio.
   - Se filtran terminales únicos mediante agrupación por código (`HAVING isValue = 1`).
3. Se confirma la transacción en base de datos de manera atómica y definitiva.
4. Se registra en `log_registro_archivos_ot` el evento de éxito para auditoría gerencial con `tipo_archivo = 9`.
5. Si se requiere ajustar el factor porcentual de los kits de materiales asociados, el operador interactúa con el componente modal `#modalCantValorPorcentual` ingresando `#cantidadKit` y `#factorPorcentual`.
6. El frontend recibe `{error: 0, msj: 'Se cargo correctamente la tabla a_carga_ftp_edificios_cms!!'}` y recarga la vista para reflejar el nuevo estado.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Consola de Ingesta Masiva CMS]) --> Auth["Verificar Autenticación y Perfil de Operador RPA"]
    Auth --> AccesoPestana["Acceder a Pestaña Ingesta CMS (#masivo_cto_edif_cms)"]
    AccesoPestana --> SeleccionarTxt["Seleccionar Archivo de Texto Plano (#archivo)"]
    SeleccionarTxt --> ClickProcesar["Accionar Botón Procesar Data (#btnProcesar)"]
    ClickProcesar --> ConfirmarModal{"¿Confirma Procesamiento del Archivo de Texto?"}
    
    ConfirmarModal -- "No" --> Cancelar["Cancelar Carga y Mantener Estado"]
    ConfirmarModal -- "Sí" --> EnviarArchivo["Cargar y Transmitir Archivo Tabular a procesarDataCMS"]
    
    EnviarArchivo --> VerificarDirectorio{"¿Existe Directorio de Carga en Servidor?"}
    VerificarDirectorio -- "No" --> CrearCarpeta["Crear Carpeta Local file_listado_edificios_cms"]
    VerificarDirectorio -- "Sí" --> MoverArchivo["Mover Archivo a Directorio Destino"]
    CrearCarpeta --> MoverArchivo
    
    MoverArchivo --> IniciarTransaccion["Iniciar Transacción Atómica de Base de Datos"]
    IniciarTransaccion --> TruncarCMS["Limpiar Tabla a_carga_ftp_edificios_cms"]
    TruncarCMS --> IngestaBloque["Ejecutar Carga Masiva Directa de Texto"]
    
    IngestaBloque --> EvaluarIngesta{"¿Carga Masiva Exitosa?"}
    EvaluarIngesta -- "No" --> RollbackCMS["Revertir Cambios y Registrar Auditoría de Fallo"]
    RollbackCMS --> NotificarError["Notificar Error de Carga al Operador"]
    
    EvaluarIngesta -- "Sí" --> ConsolidarEdificios["Truncar y Repoblar cto_ubicacion_edificio (RFP1 + RFP2)"]
    ConsolidarEdificios --> EvaluarConsolidacion{"¿Consolidación Exitosa?"}
    
    EvaluarConsolidacion -- "No" --> RollbackEdif["Revertir Cambios y Registrar Falla en Auditoría"]
    RollbackEdif --> NotificarError
    
    EvaluarConsolidacion -- "Sí" --> CommitBD["Confirmar Transacción y Registrar Auditoría Exitosa"]
    CommitBD --> NotificarExito["Desplegar Alerta de Éxito y Recargar Vista"]
    NotificarExito --> Fin([🔴 Fin: Inventario CMS y Factores Actualizados])
    NotificarError --> Fin
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador Robot RPA
    participant UI as Consola Web (/getCargaArchivoRobot)
    participant Backend as Controlador C_cargar_archivo_cms
    participant FS as Servidor de Archivos Local
    participant DB as Modelo M_tranferencia_cms

    Operador->>UI: Accede a pestaña #masivo_cto_edif_cms y selecciona archivo .txt
    Operador->>UI: Clic en botón "Procesar Data"
    UI->>UI: Solicita confirmación mediante alerta SweetAlert
    Operador->>UI: Confirma operación
    UI->>UI: Activa indicador de espera y bloquea botón
    UI->>Backend: Transmite archivo multipart a /procesarDataCMS
    
    Backend->>FS: Verifica directorio ./uploads/file_listado_edificios_cms/
    alt Directorio no existe
        Backend->>FS: Crea directorio localmente
    end
    Backend->>FS: Almacena archivo físico en disco
    
    Backend->>DB: Invoca uploadDataCMS(rutaDestinoArchivo, nombreArchivo)
    DB->>DB: Inicia transacción atómica
    DB->>DB: Trunca tabla a_carga_ftp_edificios_cms
    DB->>DB: Ejecuta carga masiva de texto delimitado por tuberías
    
    alt Error en carga masiva de texto
        DB->>DB: Ejecuta rollback
        DB->>DB: Registra evento en log_registro_archivos_ot (tipo 9)
        DB-->>Backend: Retorna error de carga de tabla CMS
        Backend-->>UI: Retorna JSON de error
        UI->>Operador: Muestra notificación de error
    else Carga de texto exitosa
        DB->>DB: Trunca tabla cto_ubicacion_edificio
        DB->>DB: Ejecuta fusión unificada de terminales (RFP1 + RFP2)
        alt Error en fusión de terminales
            DB->>DB: Ejecuta rollback
            DB->>DB: Registra error en log_registro_archivos_ot (tipo 9)
            DB-->>Backend: Retorna error de consolidación
            Backend-->>UI: Retorna JSON de error
            UI->>Operador: Muestra notificación de error
        else Fusión completada exitosamente
            DB->>DB: Confirma transacción atómica (commit)
            DB->>DB: Registra asiento exitoso en log_registro_archivos_ot (tipo 9)
            DB-->>Backend: Retorna éxito operacional
            Backend-->>UI: Retorna mensaje formal de éxito
            UI->>Operador: Muestra alerta de éxito y recarga pantalla
        end
    end
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Formulario Multipart / AJAX | `/procesarDataCMS` | Envío de archivo de texto estructurado de CMS |
| **Controlador** | PHP CodeIgniter | `C_cargar_archivo_cms -> procesarCMS` | Recepción, validación en disco y delegación al modelo |
| **Almacenamiento Local** | Sistema de Archivos | `./uploads/file_listado_edificios_cms/` | Depósito temporal para lectura por lotes |
| **Modelo de Datos** | Motor Relacional MariaDB / MySQL | `M_tranferencia_cms -> uploadDataCMS` | Ejecución masiva de texto, fusión de tablas y auditoría |
| **Catálogo de Auditoría** | Registro Transaccional | `log_registro_archivos_ot` | Registro de trazabilidad y resultado de ingestas con tipo 9 |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva o expirada al intentar procesar | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol de Operador RPA ni permiso 291 | Seguridad y Accesos TI | Inhabilita controles de carga y restringe visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Falla en Carpeta de Almacenamiento** | `MSG-FIJ-058` | Imposibilidad de crear o escribir en el directorio de carga | Infraestructura y Soporte TI | Interrumpe la operación y retorna código de fallo al cliente | `"Hubo un error al crear la carpeta file_listado_edificios_cms!!"` |
| **Fallo en Carga Masiva de Texto** | `MSG-FIJ-059` | Estructura no válida o error en carga a tabla CMS | Mesa de Control de Datos | Revierte la transacción y asienta registro de fallo en auditoría | `"Error al cargar la tabla a_carga_ftp_edificios_cms"` |
| **Error en Consolidación de Terminales** | `MSG-FIJ-060` | Inconsistencia de claves al fusionar RFP1 y RFP2 | Operaciones de Red y Cotización | Ejecuta rollback completo y registra incidencia en bitácora | `"Error al Insertar la tabla a_carga_ftp_edificios_fr2"` |
| **Procesamiento Exitoso** | `MSG-FIJ-061` | Ingesta masiva y cruce completados con éxito | Operaciones RPA / Cotizaciones | Confirma transacción atómica y recarga la consola | `"Se cargo correctamente la tabla a_carga_ftp_edificios_cms!!"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Autenticación y Perfilamiento):** Toda solicitud de carga masiva debe autenticarse validando el rol de Operador RPA o Administrador y el permiso `291`.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo intento de ingesta masiva (exitoso o fallido) debe persistirse de forma inmutable en `log_registro_archivos_ot` con identificador de tipo `9`.
- **`RN-FIJ-001` (Unicidad y Normalización de Terminales de Red):** La consolidación en `cto_ubicacion_edificio` debe garantizar unicidad por código de terminal mediante agregación y filtrado unívoco (`HAVING isValue = 1`).
- **`RN-FIJ-015` (Integridad Transaccional de Ingestas Masivas):** Las operaciones de vaciado y repoblado de tablas operativas deben ejecutarse dentro de transacciones atómicas con rollback automático ante cualquier excepción.
- **`RN-FIJ-018` (Ponderación de Factores Porcentuales en Costos):** La parametrización de factores en materiales y kits de despliegue debe asociarse unívocamente a los esquemas de cotización vigentes.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 6: Ingesta Masiva CMS y Factor Porcentual [HU-FIJ-038-06]
* **Propósito Operativo:** Administrar la carga masiva y homologación del inventario de cableado y terminales CMS en edificaciones e integrar la parametrización de factores porcentuales de costos para el algoritmo de cotización.
* **Criterios de Entrada:** Usuario con perfil Operador RPA o Administrador y permiso DB `291`. Archivo de texto plano delimitado por tuberías (`|`) con estructura oficial CMS.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Estructural de Texto:** Verifica formato de texto plano y existencia del directorio local `./uploads/file_listado_edificios_cms/`.
  - **Eje 2: Ingesta Transaccional por Lotes:** Trunca `a_carga_ftp_edificios_cms` e inserta el lote mediante instrucción masiva de base de datos directa.
  - **Eje 3: Fusión y Consolidación Unificada:** Trunca `cto_ubicacion_edificio` y consolida terminales integrando fuentes RFP2 (`a_carga_ftp_edificios` + `view_carga_ftp_cms`) y RFP1 (`a_carga_ftp_fusion`) garantizando unicidad de códigos.
  - **Eje 4: Auditoría e Historial Inmutable:** Registra el evento transaccional en `log_registro_archivos_ot` con identificador de tipo 9.
* **Resultado y Efecto de Negocio:** Catálogo de terminales en edificaciones (`cto_ubicacion_edificio`) 100% sincronizado y listo para alimentar cotizaciones de despliegue vertical y proyectos especiales.
* 📌 **Traza Legacy de Verificación:** Controlador `C_cargar_archivo_cms.php` (`procesarCMS()`), modelo `M_tranferencia_cms.php` (`uploadDataCMS()`) y vista `v_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Motor de Cotización Automática Robot:** Consulta `cto_ubicacion_edificio` para calcular factibilidad técnica y costos de acometida interna en edificios y condominios.
2. **Bandeja de Aprobación de Cotizaciones:** Aplica factores porcentuales parametrizados a los kits de materiales y mano de obra cotizados.
3. **Módulo de Transferencias y Auditoría de Red:** Utiliza los registros en `log_registro_archivos_ot` (tipo 9) para conciliar inventario físico de planta externa y CMS.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga y Consolidación Exitosa del Archivo de Texto CMS
* **Dado que** el Operador RPA accede a la pestaña `#masivo_cto_edif_cms` con un archivo de texto conforme delimitado por tuberías (`|`),
* **Cuando** confirma el procesamiento mediante el botón `#btnProcesar`,
* **Entonces** el sistema trunca `a_carga_ftp_edificios_cms`, carga los datos masivos, consolida la tabla `cto_ubicacion_edificio`, asienta la auditoría con tipo 9 en `log_registro_archivos_ot` y notifica: `"Se cargo correctamente la tabla a_carga_ftp_edificios_cms!!"`.

#### Escenario 2: Reversión Atómica ante Errores de Base de Datos
* **Dado que** se procesa un archivo con inconsistencias de delimitador o fallo en motor relacional,
* **Cuando** se suscita una excepción en la carga o en la consulta consolidada,
* **Entonces** el sistema cancela la transacción (`rollback`), asienta la falla en `log_registro_archivos_ot` con tipo 9 y emite: `"Error al cargar la tabla a_carga_ftp_edificios_cms"`.

---
