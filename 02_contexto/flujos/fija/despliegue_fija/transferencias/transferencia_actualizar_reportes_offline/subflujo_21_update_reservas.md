---
flow_id: "FL-FIJ-SUB-UPDATERESERVAS"
name: "Lote 21: Cierre Transaccional y Actualización de Reservas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-RT-RELOADALLREPORT"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-FIJ-255"
  successor_stories:
    - "HU-FIJ-256"
legacy_trace:
  route: "/updateReservas"
  permission_db_id: 280
  controller: "cf_cotizacion/C_carga_archivo_robot_reload/insertReservasCotizacion"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_updateReservas.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Lote 21: Cierre Transaccional y Actualización de Reservas (`/updateReservas`)

> **Identificador del Subflujo:** `FL-FIJ-SUB-UPDATERESERVAS`  
> **Flujo Orquestador Padre:** [`FL-FIJ-RT-RELOADALLREPORT`](../transferencia-actualizar_reportes_offline.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Reservas Técnicas de Terminales Ópticos)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_cotizacion/C_carga_archivo_robot_reload.php` -> `insertReservasCotizacion()`  
> **Ruta Endpoint AJAX:** `/updateReservas` | **Progreso en Pipeline:** `100% (Cierre Definitivo)`  
> **Dataset Físico Relacionado:** `routeDataSiropeMaterialFpReservadoSi2` (Patrón `FP_RESERVADO_SI2-*.csv`)  
> **Estado:** `VALIDATED (Subflujo Derivado Oficial Atomizado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El endpoint `/updateReservas` conforma el **Lote 21 (100%)** y paso culminante del pipeline secuencial de refresco off-line orquestado desde la consola [`/reloadAllReport`](../transferencia-actualizar_reportes_offline.md).  
Su objetivo operacional y de negocio consiste en ejecutar de forma atómica y asíncrona la ingesta masiva del último archivo de reservas técnicas de red de fibra óptica (`FP_RESERVADO_SI2-*.csv`) ubicado en el directorio SIROPE del servidor (`routeDataSiropeMaterialFpReservadoSi2`), parseando las coordenadas geográficas espaciales (`POINT (longitud latitud)`), terminales ópticos, cables e hilos disponibles, purgando la tabla transaccional `reservas_ubicacion` y realizando la inserción batch de los registros consolidados mediante `insertReservaMasivo()`, alcanzando el 100% de la ejecución y habilitando nuevamente la consola para futuras operaciones.

### 1.2 Matriz RACI
De acuerdo con la matriz oficial de permisos de Red Fija para el Permiso ID `280` (*Actualizar Reportes OFF LINE*):

| Actividad Operativa / Fase | Operador Batch (ID: 101 SOPORTE) | Administrador Sistema (ID: 4 ADMINISTRADOR) | HubLean Core (Spring Boot / CodeIgniter) | Control Gestión / CAP (ID: 45 CAP) |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo Asíncrono de Actualización de Reservas (Paso 100%)** | **A / R** | C | **S** | I |
| **2. Búsqueda y Lectura de Archivo Patrón FP_RESERVADO_SI2-*.csv** | I | I | **A / R** | I |
| **3. Extracción de Coordenadas Espaciales y Parsing de Hilos** | I | I | **A / R** | I |
| **4. Purga Transaccional (DELETE) e Inserción Batch en reservas_ubicacion** | I | I | **A / R** | **S** |
| **5. Respuesta JSON de Cierre y Finalización del Pipeline (100%)** | I | I | **A / R** | I |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Sesión Activa:** La petición HTTP POST requiere credenciales activas del usuario (`idPersonaSession`).
2. **Precedencia en Pipeline:** Conclusión exitosa de los lotes 01 al 20 (específicamente `/repDiagPEPSisego` al 95%).
3. **Disponibilidad de Archivo FTP/SIROPE:** Presencia en el directorio `routeDataSiropeMaterialFpReservadoSi2` del archivo con patrón `FP_RESERVADO_SI2-*.csv` generado por el robot de extracción.
4. **Permisos en Base de Datos:** Privilegios de `DELETE` e `INSERT BATCH` sobre la tabla `reservas_ubicacion`.

### 2.2 Estructura del Archivo de Reservas Técnicas (`FP_RESERVADO_SI2-*.csv`)
El archivo procesado por `insertReservasCotizacion()` contiene registros delimitados por comas con las siguientes columnas canónicas:

| Posición | Columna en Archivo CSV | Campo Destino en reservas_ubicacion | Tipo de Dato | Transformación y Regla de Negocio Aplicada |
|:---:|---|---|---|---|
| 01 | `ID_Terminal` | `id_terminal` | VARCHAR(50) | Identificador técnico del terminal de reserva en red. |
| 02 | `Codigo_Terminal` | `codigo` | VARCHAR(50) | Código alfanumérico operativo del terminal óptico. |
| 03 | `TIPO_PAcceso` | `ubicacion_reserva` | VARCHAR(100) | Tipo de punto de acceso (limpieza de tildes/caracteres especiales). |
| 04 | `X` (POINT WKT) | `longitud` / `latitud` | VARCHAR(50) c/u | Extracción de longitud y latitud desde `POINT (longitud latitud)`. |
| 05 | `CABLE` | `cable` | VARCHAR(50) | Identificador del cable de fibra óptica asociado. |
| 06 | `HILOS` | `hilos_disponibles` | INT | Conteo acumulado de tuplas/hilos disponibles por terminal. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Ejecución Batch del Lote 21 (Cierre 100%)
1. **Paso 1 (Recepción de Disparo):** La consola cliente invoca mediante AJAX POST la ruta `/updateReservas` como el paso índice `20` del pipeline (`i = 20`).
2. **Paso 2 (Validación de Sesión):** Se comprueba la autenticación del usuario mediante `$this->session->userdata('idPersonaSession')`.
3. **Paso 3 (Búsqueda de Archivo SIROPE):** Se invoca `$this->getUltimoArchivoCsvPorPatron(routeDataSiropeMaterialFpReservadoSi2, 'FP_RESERVADO_SI2-')` recuperando el nombre del archivo y ruta física más reciente.
4. **Paso 4 (Validación de Existencia y Parsing de Registros):**
   - Si el archivo existe y su tamaño es mayor a 0 bytes (`filesize > 0`), se lee línea por línea con `file(..., FILE_IGNORE_NEW_LINES)`.
   - Se ignora la cabecera (`ID_Terminal`, `Codigo_Terminal`, etc.) y se agrupan los datos por `ID_Terminal`.
   - Para cada terminal único se extrae la coordenada espacial descomponiendo la cadena `POINT (longitud latitud)` en `longitud` y `latitud`, se normaliza la descripción del acceso y se contabiliza la cantidad de hilos disponibles (`count($value)`).
5. **Paso 5 (Actualización en Base de Datos):**
   - Se invoca `$this->m_carga_archivo_robot->insertReservaMasivo($arrayJson, end($datetime_))`.
   - La rutina ejecuta la purga física `DELETE FROM reservas_ubicacion` y realiza la inserción en bloque `$this->db->insert_batch('reservas_ubicacion', $arrayData)`.
6. **Paso 6 (Caso de Archivo No Encontrado):**
   - Si no se encuentra un archivo nuevo, retorna `{error: 0, msj: 'No se encontro archivo para actualizar'}`, permitiendo culminar el pipeline sin abortar de forma crítica.
7. **Paso 7 (Respuesta JSON y Cierre Exitoso):** Retorna `{error: 0, msj: '...'}` codificado en JSON con `utf8_encode()`. La interfaz web actualiza el EasyPieChart al 100%, inserta la última fila en `#tablaMensajesAcciones`, habilita el botón `#btnProcesar` y concluye el proceso global.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Flujo del Lote 21 con Subgrafos
```mermaid
flowchart TD
    subgraph INICIO["Inicio del Lote 21 (Cierre 100%)"]
        A["Recibir Invocación POST /updateReservas"] --> B["Validar idPersonaSession"]
    end

    subgraph SCAN_FILE["Búsqueda de Archivo SIROPE"]
        B --> C["Invocar getUltimoArchivoCsvPorPatron('FP_RESERVADO_SI2-')"]
        C --> D{"¿Existe Archivo y filesize > 0?"}
    end

    subgraph PARSE_DATA["Transformación y Agrupación Espacial"]
        D -- "Sí" --> E["Leer Archivo CSV con file()"]
        E --> F["Filtrar Cabeceras y Agrupar por ID_Terminal"]
        F --> G["Extraer Coordenadas POINT (longitud latitud)"]
        G --> H["Calcular Hilos Disponibles y Estructurar arrayJson"]
    end

    subgraph DB_BATCH["Persistencia y Cierre Transaccional"]
        H --> I["Invocar m_carga_archivo_robot->insertReservaMasivo()"]
        I --> J["Ejecutar DELETE FROM reservas_ubicacion"]
        J --> K["Ejecutar insert_batch en reservas_ubicacion"]
        K --> L["Preparar Respuesta JSON Exitosa"]
    end

    subgraph NO_FILE["Flujo Alternativo Sin Archivo"]
        D -- "No" --> M["Asignar Mensaje: 'No se encontro archivo para actualizar'"]
        M --> L
    end

    subgraph FIN["Cierre Definitivo del Pipeline (100%)"]
        L --> N["Retornar JSON {error: 0} al Frontend"]
        N --> O["UI Incrementa Barra de Progreso a 100%"]
        O --> P["Habilitar Botón #btnProcesar y Concluir Pipeline"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_carga_archivo_robot_reload (insertReservasCotizacion)
    participant Robot as M_carga_archivo_robot
    participant BD as Base de Datos MySQL (PlanObra)
    participant FS as Servidor SIROPE / Filesystem

    UI->>Ctrl: POST /updateReservas (Disparo Lote 21 - 100%)
    activate Ctrl
    Ctrl->>Ctrl: Validar idPersonaSession
    Ctrl->>Ctrl: getUltimoArchivoCsvPorPatron('FP_RESERVADO_SI2-')
    Ctrl->>FS: file_exists() && filesize() > 0

    alt Archivo Encontrado y Válido
        FS-->>Ctrl: Archivo disponible
        Ctrl->>FS: file(filename, FILE_IGNORE_NEW_LINES)
        FS-->>Ctrl: Array de líneas CSV
        Ctrl->>Ctrl: Agrupar por terminal, extraer POINT y contar hilos
        Ctrl->>Robot: insertReservaMasivo(arrayJson)
        Robot->>BD: DELETE FROM reservas_ubicacion
        Robot->>BD: INSERT_BATCH INTO reservas_ubicacion
        BD-->>Robot: Confirmación de filas insertadas
        Robot-->>Ctrl: Confirmación de carga exitosa
        Ctrl-->>UI: Retorna JSON {error: 0, msj: '...'}
    else Archivo No Encontrado
        Ctrl-->>UI: Retorna JSON {error: 0, msj: 'No se encontro archivo para actualizar'}
    end

    UI->>UI: Actualiza EasyPieChart a 100%
    UI->>UI: Registra fila final en #tablaMensajesAcciones
    UI->>UI: Habilita control #btnProcesar (Fin de Proceso)
    deactivate Ctrl
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Indicador Circular de Progreso | Gráfico Dinámico (`easyPieChart`) | Valor porcentual entero (`100%`) | Se actualiza al 100% concluyendo el ciclo completo de actualización off-line. |
| Tabla de Mensajes y Acciones | Grilla HTML (`#tablaMensajesAcciones`) | Colección en tiempo de ejecución | Inserta la última fila con: Nro. Lote (`21`), Nombre de Acción (`insertReservasCotizacion`), Archivo procesado, Estado (`OK`) y Mensaje final. |
| Botón Ejecutar Pipeline | Botón Acción (`#btnProcesar`) | Control maestro de interfaz | Se reactiva y habilita tras culminar el Lote 21 para permitir nuevos ciclos batch. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `idPersonaSession == null` | Seguridad / TI | Bloqueo transaccional y redirección | "La sesión ha expirado, recargue la página." |
| **Archivo No Encontrado** | `MSG-FIJ-RESERVA-001` | `filesize == 0` / no existe | Operaciones SIROPE / Robot | Culminación controlada sin aborto | "No se encontro archivo para actualizar" |
| **Error en Inserción Batch** | `MSG-FIJ-RESERVA-002` | Error en `$this->db->insert_batch()` | Base de Datos / TI | Detención y reporte en log | "Error al insertar reservas masivas en base de datos" |
| **Interrupción de Red AJAX** | `MSG-GLO-001` | `$.ajax.fail()` | Conectividad / Red | Interrupción de secuencia en consola | "Error en la solicitud AJAX al procesar updateReservas." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo proceso de refresco masivo de reservas técnicas debe registrar trazabilidad de ejecución y tiempo de culminación.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún paso de cierre transaccional batch puede ejecutarse sin sesión válida en la plataforma.
* **RN-FIJ-001 (Consistencia de Reservas de Terminales Ópticos en Red Fija):** Las reservas técnicas deben procesarse a partir del archivo oficial `FP_RESERVADO_SI2`, transformando las geometrías `POINT` a coordenadas latitud/longitud decimales y actualizando atómicamente la tabla `reservas_ubicacion` para reflejar la disponibilidad real de hilos de fibra para el diseño y cotización de obras.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Actualización Masiva de Reservas Técnicas y Cierre del Pipeline (`HU-FIJ-255`)
* **Propósito Operativo:** Ejecutar la ingesta, transformación espacial y actualización batch de reservas técnicas de terminales ópticos en Planta Externa, culminando exitosamente el pipeline offline al 100%.
* **Criterios de Entrada:**
  - Petición HTTP POST autenticada hacia `/updateReservas` con sesión activa.
  - Conclusión exitosa de los lotes previos del pipeline (Lotes 01 al 20 / progreso al 95%).
* **Lógica de Decisión y Reglas de Negocio:**
  - Buscar último archivo patrón `FP_RESERVADO_SI2-*.csv`.
  - Si existe, parsear campos espaciales `POINT`, calcular hilos disponibles por terminal e insertar en bloque en `reservas_ubicacion`.
  - Si no existe, notificar mensaje informativo y continuar.
  - Retornar `{error: 0}` y permitir que el frontend actualice la barra al 100% y reactive los controles de la consola.
* **Resultado y Efecto de Negocio:**
  - Tabla `reservas_ubicacion` actualizada con la última información de disponibilidad de fibra de SIROPE.
  - Pipeline de reportes off-line concluido al 100%.
* 📌 *Traza Legacy de Verificación:* Método `insertReservasCotizacion()` en `C_carga_archivo_robot_reload.php` y método `insertReservaMasivo()` en `M_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información de reservas en `reservas_ubicacion` es consumida por el cotizador automático de obras fijas, validación de factibilidad técnica de diseño y cálculo de recursos ópticos para nuevas acometidas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - Archivo Encontrado):**  
  *Dado que* existe un archivo `FP_RESERVADO_SI2-*.csv` en el directorio de SIROPE,  
  *cuando* el pipeline de actualización offline alcanza el paso índice 20 y ejecuta `/updateReservas`,  
  *entonces* se leen los registros, se extraen las coordenadas de `POINT`, se purga e inserta la data en `reservas_ubicacion` y el sistema retorna `{error: 0}`, completando el progreso al 100% y habilitando el botón de procesamiento.

* **Escenario Alternativo (Sin Archivo Nuevo de Reservas):**  
  *Dado que* no se encuentra un archivo nuevo en el directorio de SIROPE,  
  *cuando* se ejecuta `/updateReservas`,  
  *entonces* el sistema devuelve `{error: 0, msj: 'No se encontro archivo para actualizar'}`, finaliza el pipeline al 100% sin generar fallos críticos en la consola y reactiva la interfaz.
