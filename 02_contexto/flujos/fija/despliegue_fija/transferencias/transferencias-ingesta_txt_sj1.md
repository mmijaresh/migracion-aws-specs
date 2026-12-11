---
flow_id: "FL-FIJ-RT-UPSF1V2"
name: "Ingesta y Parsing Jerárquico de Archivo Plano SAP SJ1"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-231"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-FIJ-254"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/upsf1v2"
  permission_db_id: 279
  controller: "cf_tranferencias/C_tranferencia_sap_fija_v2/uploadSj1"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_sapfiv2.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Ingesta y Parsing Jerárquico de Archivo Plano SAP SJ1 (`/upsf1v2`)

> **Identificador del Flujo:** `FL-FIJ-RT-UPSF1V2`  
> **Flujo Orquestador Padre:** `FL-FIJ-PADRE-231` (Transferencias y Cargas Masivas de Red Fija)  
> **Dominio de Negocio:** `fija` (Red Fija - Parsing y Normalización Presupuestal SAP V2)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_tranferencias/C_tranferencia_sap_fija_v2.php` -> `index()`, `uploadSj1()`, `readFileSapFija()`  
> **Ruta Endpoint AJAX:** `/upsf1v2` | **Permiso DB:** `279` (`Transferencias SAP V2`)  
> **Módulo:** `2` (Módulo Paquetizado) | **Visibilidad Menú:** `1`  
> **Archivo de Salida Generado:** `PATH_FILE_UPLOAD_SAP_FIJA_EDIT`  
> **Estado:** `VALIDATED (Flujo Maestro Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/upsf1v2` conforma la fase **SJ1 (Ingesta, Validación Estructural y Parsing Jerárquico)** de la consola de Transferencias SAP Fija V2 (`/sapfiv2`).  
Su objetivo operacional y de negocio consiste en recibir el archivo de texto plano tabulado exportado directamente desde SAP ERP vía multipart (`userfile`), almacenarlo en el directorio local `./uploads/sap/`, validar que cumpla estrictamente con la estructura canónica de 17 columnas (`NUM_COLUM_TXT_SAP_FIJA`), recorrer secuencialmente las líneas mediante `readFileSapFija()` y reconstruir en streaming hacia el archivo normalizado `PATH_FILE_UPLOAD_SAP_FIJA_EDIT` la jerarquía de 3 niveles:
- **Nivel 1:** Proyecto Macro Padre (Cabecera financiera).
- **Nivel 2:** Subproyecto Hijo (Estación / Obra).
- **Nivel 3:** Posición PEP y Detalle Económico (Asociando los identificadores de sesión de los niveles superiores).

Concluido el procesamiento exitoso de SJ1, se habilita en la interfaz la fase subsiguiente de ingesta a base de datos (SJ2 en `/upsf2v2`).

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de perfiles de Red Fija para el Permiso ID `279`:

| Actividad Operativa / Fase | Operador Soporte (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | Control Gestión / CAP (ID: 45 CAP) | Despliegue Soporte (ID: 106) | TI Soporte (ID: 149) | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola y Selección de Archivo .txt** | **A / R** | C | C | C | C | **S** |
| **2. Transmisión Multipart hacia /upsf1v2** | **R** | I | I | I | I | **A / S** |
| **3. Validación de 17 Columnas (NUM_COLUM_TXT_SAP_FIJA)** | I | I | I | I | I | **A / R** |
| **4. Parsing Jerárquico en Streaming (readFileSapFija)** | I | I | I | I | I | **A / R** |
| **5. Generación de PATH_FILE_UPLOAD_SAP_FIJA_EDIT** | I | I | I | I | I | **A / R** |
| **6. Notificación y Habilitación de Fase SJ2** | I | I | I | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** El usuario debe contar con autenticación activa en el sistema (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** El perfil del usuario debe poseer asignado el Permiso DB `279` (autorizado para `ADMINISTRADOR` [ID: 4], `CAP` [ID: 45], `SOPORTE` [ID: 101], `DESPLIEGUE_SOPORTE` [ID: 106] y `TI_SOPORTE` [ID: 149]).
3. **Estructura Estricta de Entrada:** Archivo de texto plano delimitado por tabulaciones (`\t`) con exactamente 17 columnas tabuladas por línea.
4. **Permisos en Filesystem:** Permisos de escritura en `./uploads/sap/` y sobre la ruta configurada en la constante `PATH_FILE_UPLOAD_SAP_FIJA_EDIT`.

### 2.2 Estructura y Validación de Columnas Tabuladas (17 Columnas)
La función `readFileSapFija()` descompone cada línea mediante `preg_split("/[\\t]/", $linea)` y valida contra la constante `NUM_COLUM_TXT_SAP_FIJA` (17):

| Nro. | Campo / Columna Evaluada | Rol en la Jerarquía de Presupuesto SAP |
|:---:|---|---|
| 01 | Nivel de Jerarquía / Flag Disparador | Determina el nivel del registro: 1 = Padre Macro, 2 = Subproyecto, 3 = Detalle PEP. |
| 02 | Código de Proyecto / Identificador PEP | Elemento identificador de la imputación contable. |
| 03 | Denominación del Objeto Presupuestal | Glosa descriptiva del activo u obra. |
| 04 | Moneda Origen | Clave de divisa (PEN, USD, EUR). |
| 05 | Presupuesto Asignado | Monto de inversión inicial aprobado en SAP. |
| 06 | Presupuesto Actual / Vigente | Monto acumulado con ampliaciones o transferencias. |
| 07 | Compromisos / Órdenes de Compra | Monto comprometido formalmente en OCs. |
| 08 | Real / Facturado | Importe económico ejecutado y recibido. |
| 09 | Disponible | Saldo libre (`Presupuesto Actual - Compromisos - Real`). |
| 10 | Solicitudes de Pedido | Monto en solicitudes previas a OC. |
| 11 | Planificado / Proyectado | Importe en fase de estudio o planificación. |
| 12 | Remanente | Saldo remanente de ejercicios anteriores. |
| 13 | Centro Gestor | Dependencia operativa responsable del gasto. |
| 14 | Fondo / Financiador | Fuente de financiamiento del presupuesto. |
| 15 | Posición Presupuestaria | Partida presupuestaria formal de imputación. |
| 16 | Estado Contable | Condición contable del elemento PEP. |
| 17 | Clave de Control / Auditoría | Marca técnica de consistencia en SAP ERP. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Subida y Parsing Jerárquico SJ1
1. **Paso 1 (Acceso a la Consola):** El operador ingresa a `/sapfiv2` o `/upsf1v2`. El método `index()` verifica la sesión y el Permiso DB `279`, renderizando la vista `v_tranferencia_sap_fija_v2.php`.
2. **Paso 2 (Selección del Archivo):** El operador selecciona el archivo plano `.txt` exportado de SAP mediante el input `#csv`.
3. **Paso 3 (Disparo de Ingesta SJ1):** Al hacer clic en `#btnSubirSj1`, se inicia la transmisión multipart mediante AJAX POST hacia `/upsf1v2`, visualizando el avance en `#contProgres`.
4. **Paso 4 (Recepción y Almacenamiento en uploads/sap/):**
   - El método `uploadSj1()` extrae el nombre del archivo (`$_FILES['userfile']['name']`).
   - Se mueve el archivo con `move_uploaded_file()` a `uploads/sap/<fileName>`.
   - Se registra log técnico en `$this->fileLogName`.
5. **Paso 5 (Parsing Jerárquico en Streaming):**
   - Se invoca `readFileSapFija($uploadfile, PATH_FILE_UPLOAD_SAP_FIJA_EDIT)`.
   - Se abre el archivo de entrada con `fopen(..., "r")` y el de salida con `fopen(..., "w")`.
   - Se lee línea por línea con `fgets()`.
   - Se descompone la línea por tabulaciones (`preg_split("/[\t]/")`).
   - Si la línea no contiene exactamente 17 columnas (`count($comp) != NUM_COLUM_TXT_SAP_FIJA`), se aborta el ciclo y se lanza la excepción `"Contenido de archivo no valido, valide el contenido y vuelva a intentarlo."`.
   - Se identifica el nivel jerárquico (Niveles 0 a 3) y se invoca `addRow($initPos, $comp, $file2)` escribiendo la tupla normalizada.
   - Concluido el archivo, se cierran ambos descriptores mediante `fclose()`.
6. **Paso 6 (Respuesta y Habilitación de SJ2):**
   - Retorna `{error: 0, msj: 'Carga exitosa'}`.
   - El frontend despliega la confirmación en `#respuesta`, oculta `#contProgres` y habilita el botón `#btnSubirSj2` para ejecutar la fase SJ2 (`/upsf2v2`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Proceso con Subgrafos
```mermaid
flowchart TD
    subgraph UI_INGRESO["Interacción Inicial en Consola SAP Fija V2"]
        A["Acceder a /upsf1v2 o /sapfiv2"] --> B{"¿Sesión activa y Permiso DB 279?"}
        B -- "No" --> C["Redireccionar a Login"]
        B -- "Sí" --> D["Cargar Consola v_tranferencia_sap_fija_v2"]
        D --> E["Seleccionar Archivo Plano SAP .txt (#csv)"]
        E --> F["Hacer Clic en Subir Archivo SJ1 (#btnSubirSj1)"]
    end

    subgraph BACKEND_RECEPCION["Recepción y Filesystem en Servidor"]
        F --> G["Transmitir Multipart POST hacia /upsf1v2 (uploadSj1)"]
        G --> H["move_uploaded_file() hacia uploads/sap/<fileName>"]
        H --> I{"¿Archivo Almacenado Exitosamente?"}
        I -- "No" --> J["Retornar Excepción: Hubo un problema con la carga del archivo..."]
    end

    subgraph PARSING_STREAM["Validación de Columnas y Parsing Jerárquico"]
        I -- "Sí" --> K["Invocar readFileSapFija() en Streaming"]
        K --> L["fopen() Archivo Entrada (r) y Salida (w)"]
        L --> M["Leer Línea a Línea con fgets()"]
        M --> N{"¿count(columnas) == 17 (NUM_COLUM_TXT_SAP_FIJA)?"}
        N -- "No" --> O["Lanzar Excepción: Contenido de archivo no valido..."]
        N -- "Sí" --> P["Evaluar Nivel de Jerarquía (1, 2 o 3)"]
        P --> Q["addRow() con Herencia de Claves y Escribir en file2"]
        Q --> R{"¿Fin de Archivo (feof)?"}
        R -- "No" --> M
        R -- "Sí" --> S["fclose() Descriptores de Archivo"]
    end

    subgraph CIERRE["Cierre y Notificación"]
        S --> T["Retornar JSON error = 0, msj = 'Carga exitosa'"]
        O --> U["fclose() y Retornar JSON error = 1"]
        J --> U
        T --> V["Desplegar Confirmación en #respuesta"]
        V --> W["Habilitar Control Ingesta SJ2 (#btnSubirSj2)"]
        U --> X["Desplegar Alerta de Formato Inválido en #respuesta"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista Presupuestal (ID: 101)
    participant UI as Consola Web (#btnSubirSj1)
    participant Ctrl as C_tranferencia_sap_fija_v2 (uploadSj1)
    participant FS as Servidor Filesystem (uploads/sap/)
    participant Parser as Parser Streaming (readFileSapFija)

    Operador->>UI: Accede a /upsf1v2
    UI->>Ctrl: GET /upsf1v2 (index)
    Ctrl->>Ctrl: Validar sesión y Permiso DB 279
    Ctrl-->>UI: Renderiza vista vf_tranferencias/v_tranferencia_sap_fija_v2

    Operador->>UI: Selecciona archivo .txt y pulsa #btnSubirSj1
    UI->>UI: Muestra barra de avance #contProgres
    UI->>Ctrl: POST /upsf1v2 (FormData Multipart userfile)
    activate Ctrl

    Ctrl->>FS: move_uploaded_file(uploads/sap/archivo.txt)
    alt Fallo al mover archivo
        FS-->>Ctrl: Error de escritura
        Ctrl-->>UI: Retorna JSON {error: 1, msj: 'Hubo un problema con la carga...'}
        UI-->>Operador: Alerta de fallo en servidor
    else Archivo Guardado Exitosamente
        Ctrl->>Parser: readFileSapFija(uploadfile, PATH_FILE_UPLOAD_SAP_FIJA_EDIT)
        activate Parser
        Parser->>FS: fopen(uploadfile, "r") & fopen(output, "w")
        
        loop Línea por Línea
            Parser->>Parser: preg_split(/\t/, linea)
            alt Columnas != 17
                Parser->>FS: fclose() descriptores
                Parser-->>Ctrl: Retorna {error: 1, msj: 'Contenido de archivo no valido...'}
                Ctrl-->>UI: Retorna JSON Error
                UI-->>Operador: Alerta: Estructura de archivo inválida
            else Columnas == 17
                Parser->>Parser: addRow(initPos, comp, file2)
            end
        end

        Parser->>FS: fclose() descriptores
        Parser-->>Ctrl: Retorna {error: 0, msj: 'Lectura de archivo exitosa'}
        deactivate Parser
        Ctrl-->>UI: Retorna JSON {error: 0, msj: 'Carga exitosa'}
        UI->>UI: Oculta #contProgres y despliega éxito en #respuesta
        UI->>UI: Habilita botón #btnSubirSj2 (Fase SJ2)
        UI-->>Operador: Archivo normalizado listo para ingesta
    end
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| ID / Selector HTML | Nombre / Etiqueta Funcional | Tipo de Control | Rol Operativo y Regla de Validación |
|---|---|---|---|
| `#csv` | Selector de Archivo Plano SAP | Input File (`type="file"`, `name="userfile"`) | Permite seleccionar el archivo de texto plano tabulado (.txt). |
| `#btnSubirSj1` | Botón Cargar Archivo SJ1 | Botón de Acción (`onclick`) | Inicia la subida multipart y el parsing jerárquico hacia `/upsf1v2`. |
| `#contProgres` | Indicador de Progreso | Barra de Progreso Dinámica | Despliega visualmente el porcentaje de subida y procesamiento en curso. |
| `#respuesta` | Panel de Notificación | Contenedor Alerta HTML | Muestra el mensaje de confirmación o alerta de error retornado por el backend. |
| `#btnSubirSj2` | Botón Ingesta SJ2 | Botón de Acción | Permanece inhabilitado hasta que la fase SJ1 concluya con éxito. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-003` | `hasPermiso == false` (Permiso 279) | Seguridad / RBAC | Redirección inmediata a login | "No cuenta con privilegios para acceder a este módulo." |
| **Fallo al Mover Archivo** | `MSG-FIJ-SJ1-001` | `!move_uploaded_file(...)` | Infraestructura / Servidor | Aborto y captura de excepción | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| **Estructura Inválida (Distinta a 17 Columnas)** | `MSG-FIJ-SJ1-002` | `count($comp) != NUM_COLUM_TXT_SAP_FIJA` | Control Presupuestal / SAP | Interrupción de parsing | "Contenido de archivo no valido, valide el contenido y vuelva a intentarlo." |
| **Error en Apertura de Archivo** | `MSG-FIJ-SJ1-003` | `fopen() === false` | Servidor / Filesystem | Aborto de ejecución | "Unable to open file!" |
| **Fallo en Procesamiento General** | `MSG-FIJ-SJ1-004` | `$prossFile['error'] == EXIT_ERROR` | Motor Backend / TI | Registro en log y reporte | "No pudo cargarse el archivo | [fileName]" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de parsing y carga de archivos presupuestales debe registrarse en las bitácoras del servidor (`fileLogName`), auditando el inicio de lectura, nombre de archivo y resultado de la normalización.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún usuario puede interactuar con la consola de transferencias ni desencadenar el parsing jerárquico sin contar con credenciales válidas y perfil autorizado bajo el Permiso DB `279`.
* **RN-FIJ-001 (Estructura Estricta de Presupuesto SAP y Normalización Jerárquica):** El archivo plano emitido por SAP debe contener estrictamente 17 columnas tabuladas por registro. Durante el parsing en streaming, cada posición PEP (Nivel 3) debe heredar obligatoriamente las claves activas del Proyecto Macro (Nivel 1) y Subproyecto (Nivel 2) para generar el archivo normalizado `PATH_FILE_UPLOAD_SAP_FIJA_EDIT` requerido por la fase de ingesta SJ2.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Recepción, Validación de Estructura y Parsing Jerárquico SJ1 (`HU-FIJ-255`)
* **Propósito Operativo:** Proporcionar al analista presupuestal y operador de soporte una interfaz para subir archivos planos de SAP ERP, verificar la presencia exacta de 17 columnas tabuladas y transformar en streaming las relaciones de jerarquía presupuestal en un archivo normalizado intermedio.
* **Criterios de Entrada:**
  - Operador autenticado con Permiso DB `279`.
  - Archivo de texto plano delimitado por tabulaciones (`.txt`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Almacenar archivo temporal en `./uploads/sap/`.
  - Ejecutar `readFileSapFija()`.
  - Validar que cada línea contenga exactamente 17 columnas tabuladas.
  - Parsear y reconstruir la jerarquía de 3 niveles con `addRow()`.
  - Escribir registros en `PATH_FILE_UPLOAD_SAP_FIJA_EDIT`.
  - Si no hay errores, retornar `{error: 0}` y habilitar en la interfaz el control `#btnSubirSj2`.
* **Resultado y Efecto de Negocio:**
  - Archivo normalizado generado en el servidor listo para la fase de persistencia a base de datos.
  - Mitigación de errores de corrupción de datos previo a la carga masiva en `sap_fija`.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `uploadSj1()` y `readFileSapFija()` en `C_tranferencia_sap_fija_v2.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
El archivo `PATH_FILE_UPLOAD_SAP_FIJA_EDIT` producido por esta capacidad es el insumo físico obligatorio para la fase SJ2 (`/upsf2v2` - `uploadSj2`).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):**  
  *Dado que* el analista cuenta con sesión activa y un archivo plano de presupuesto SAP de 17 columnas,  
  *cuando* selecciona el archivo en `#csv` y presiona `#btnSubirSj1`,  
  *entonces* el sistema guarda el archivo en `./uploads/sap/`, genera `PATH_FILE_UPLOAD_SAP_FIJA_EDIT` con la jerarquía normalizada, retorna `{error: 0}` y habilita el botón `#btnSubirSj2`.

* **Escenario de Excepción (Archivo con Número de Columnas Inválido):**  
  *Dado que* el archivo cargado presenta una cantidad de columnas distinta a 17,  
  *cuando* se procesa en `readFileSapFija()`,  
  *entonces* el sistema interrumpe la lectura, elimina los descriptores, retorna el mensaje `"Contenido de archivo no valido, valide el contenido y vuelva a intentarlo."` y mantiene deshabilitada la fase SJ2.
