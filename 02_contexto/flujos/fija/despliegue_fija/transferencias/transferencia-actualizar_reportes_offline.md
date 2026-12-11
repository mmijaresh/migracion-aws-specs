---
flow_id: "FL-FIJ-RT-RELOADALLREPORT"
name: "Flujo Oficial de Actualización de Reportes Off-Line"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-255"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories: []
child_flows:
  - "transferencia_actualizar_reportes_offline/subflujo_01_procesar_file_postes.md"
  - "transferencia_actualizar_reportes_offline/subflujo_02_subir_archivo_acometida.md"
  - "transferencia_actualizar_reportes_offline/subflujo_03_subir_archivo_cto_externo.md"
  - "transferencia_actualizar_reportes_offline/subflujo_04_subir_archivo_cto_dentro.md"
  - "transferencia_actualizar_reportes_offline/subflujo_05_subir_archivo_cableado_pkp.md"
  - "transferencia_actualizar_reportes_offline/subflujo_06_procesar_file_camaras.md"
  - "transferencia_actualizar_reportes_offline/subflujo_07_procesar_file_ductos.md"
  - "transferencia_actualizar_reportes_offline/subflujo_08_procesar_file_cto_construido.md"
  - "transferencia_actualizar_reportes_offline/subflujo_09_procesar_file_ot.md"
  - "transferencia_actualizar_reportes_offline/subflujo_10_procesar_file_uips.md"
  - "transferencia_actualizar_reportes_offline/subflujo_11_carga_edificio.md"
  - "transferencia_actualizar_reportes_offline/subflujo_12_up7.md"
  - "transferencia_actualizar_reportes_offline/subflujo_13_up9.md"
  - "transferencia_actualizar_reportes_offline/subflujo_14_up10.md"
  - "transferencia_actualizar_reportes_offline/subflujo_15_up20.md"
  - "transferencia_actualizar_reportes_offline/subflujo_16_carga_mo.md"
  - "transferencia_actualizar_reportes_offline/subflujo_17_carga_mat.md"
  - "transferencia_actualizar_reportes_offline/subflujo_18_carga_mat_pan.md"
  - "transferencia_actualizar_reportes_offline/subflujo_19_get_carga_mo_pangeaco.md"
  - "transferencia_actualizar_reportes_offline/subflujo_20_rep_diag_pep_sisego.md"
  - "transferencia_actualizar_reportes_offline/subflujo_21_update_reservas.md"
legacy_trace:
  route: "/reloadAllReport"
  permission_db_id: 280
  controller: "controllers/cf_tranferencias/C_tranferencia_wu_reload_reports.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Actualización de Reportes Off-Line (`/reloadAllReport`)

> **Identificador del Flujo:** `FL-FIJ-RT-RELOADALLREPORT`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_tranferencias/C_tranferencia_wu_reload_reports.php`  
> **Permiso ID:** `280` (`Actualizar Reportes OFF LINE`, Padre `231` - `Transferencias`, Módulo Paquetizado: `2`) | **Ruta:** `/reloadAllReport`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-255`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (Flujo de Proceso Oficial Homologado y Verificado)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna el disparo, sincronización por lotes, consolidación y regeneración secuencial bajo demanda de los reportes estáticos, vistas intermedias, datasets CSV y archivos consolidados off-line de PlanObra y SIROPE. A través de la consola operacional `/reloadAllReport`, los administradores de infraestructura y analistas de control de gestión disparan una cadena orquestada de **21 paquetes de datos asíncronos** (extracciones FTP de postes, acometidas, ductos, cámaras, cableados PKP, terminales CTO construidos/internos/externos, órdenes de trabajo, UIP FTTH, edificios, detalle de obra, mano de obra, materiales convencionales y PangeaCo, diagnósticos PEP Sisego y reservas presupuestales). Esto actualiza los repositorios de descarga masiva sin esperar la ejecución cron nocturna, garantizando coherencia de datos para auditorías financieras, operativas y comités ejecutivos.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Administrador de Sistema [Perfil Administrador] | Soporte TI / Control de Gestión [Perfil Soporte] | Consultor / Auditor [Perfil Consultor] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Reportes Off-Line (`/reloadAllReport`)** | **A / R** | C | I | **S** (Valida Permiso DB 280, Padre 231, Módulo 2) |
| **2. Confirmación y Disparo de Pipeline Batch (`#btnGenerarArchivos`)** | **A / R** | C | I | **S** (Inicializa indicador circular de avance y limpia grilla) |
| **3. Procesamiento Secuencial de Ingestas FTP SIROPE (Lotes 1 al 10)** | I | **A / R** | I | **S** (Consume archivos SFTP de planta externa y actualiza tablas) |
| **4. Regeneración y Volcado de Datasets Consolidados (Lotes 11 al 19)** | I | **A / R** | I | **S** (Genera archivos CSV en `download/` y actualiza tablas log) |
| **5. Cierre Transaccional, Diagnóstico PEP y Reservas (Lotes 20 y 21)** | **A / R** | C | I | **S** (Liquida diagnósticos Sisego y actualiza reservas presupuestales) |
| **6. Notificación Final y Auditoría de Sincronización** | I | I | **A** | **S** (Despliega diálogo SweetAlert y escribe en `log_tramas_wu`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones del Proceso
1. **Autenticación y Sesión Activa:** El usuario debe contar con credenciales corporativas validadas en sesión (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** Disponer estrictamente del Permiso DB `280` (`Actualizar Reportes OFF LINE`) dentro del árbol de permisos del Módulo Paquetizado (`idModulo = 2`).
3. **Disponibilidad de Repositorios:** Directorios locales y servidores SFTP `/data/SFTP_LMCM/SIROPE_MATERIALES/` y `download/planobra/` con permisos de lectura/escritura (`0777`).
4. **Exclusividad Operativa:** Se exige al usuario mantener abierta la pestaña activa durante los 20 a 30 minutos estimados del pipeline secuencial, absteniéndose de realizar mutaciones concurrentes sobre la plataforma.

### 2.2 Catálogo Cerrado de Paquetes de Datos del Pipeline Secuencial (21 Lotes)

| N° Lote | Endpoint AJAX | Dataset / Archivo Involucrado | Progreso Acumulado | Subflujo Atómico Detallado |
|:---:|:---|:---|:---:|:---|
| 01 | `/procesarFilePostes` | `5_Postes_Tipo_x_OT-*.csv` | 1% | [Subflujo 01: Ingesta SFTP Postes](transferencia_actualizar_reportes_offline/subflujo_01_procesar_file_postes.md) |
| 02 | `/subirArchivoAcometida` | `Acometida-*.csv` | 5% | [Subflujo 02: Ingesta SFTP Acometidas](transferencia_actualizar_reportes_offline/subflujo_02_subir_archivo_acometida.md) |
| 03 | `/subirArchivoCtoExterno` | `CTO_EXTERNO-*.csv` | 10% | [Subflujo 03: Ingesta SFTP CTO Externo](transferencia_actualizar_reportes_offline/subflujo_03_subir_archivo_cto_externo.md) |
| 04 | `/subirArchivoCtoDentro` | `CTO_INTERNO-*.csv` | 15% | [Subflujo 04: Ingesta SFTP CTO Interno](transferencia_actualizar_reportes_offline/subflujo_04_subir_archivo_cto_dentro.md) |
| 05 | `/subirArchivoCableadoPkp` | `CABLEADO_PKP-*.csv` | 20% | [Subflujo 05: Ingesta SFTP Cableado PKP](transferencia_actualizar_reportes_offline/subflujo_05_subir_archivo_cableado_pkp.md) |
| 06 | `/procesarFileCamaras` | `6_Camaras_Tipo_x_OT-*.csv` | 25% | [Subflujo 06: Ingesta SFTP Cámaras](transferencia_actualizar_reportes_offline/subflujo_06_procesar_file_camaras.md) |
| 07 | `/procesarFileDuctos` | `7_Ductos_Tipo_x_OT-*.csv` | 30% | [Subflujo 07: Ingesta SFTP Canalizaciones](transferencia_actualizar_reportes_offline/subflujo_07_procesar_file_ductos.md) |
| 08 | `/procesarFileCtoConstruido` | `CTO_CONSTRUIDO-*.csv` | 35% | [Subflujo 08: Ingesta SFTP CTO Construido](transferencia_actualizar_reportes_offline/subflujo_08_procesar_file_cto_construido.md) |
| 09 | `/procesarFileOT` | `Listado_OT_Itemplan_vers2-*.csv` | 40% | [Subflujo 09: Vinculación SFTP OT / Itemplan](transferencia_actualizar_reportes_offline/subflujo_09_procesar_file_ot.md) |
| 10 | `/procesarFileUips` | `UIPS_FTTX_CUADRA-*.csv` | 45% | [Subflujo 10: Ingesta SFTP UIP FTTH](transferencia_actualizar_reportes_offline/subflujo_10_procesar_file_uips.md) |
| 11 | `/cargaEdificio` | `CTOS_EDIFICIOS-*.csv` | 50% | [Subflujo 11: Ingesta SFTP CTO Edificios CV](transferencia_actualizar_reportes_offline/subflujo_11_carga_edificio.md) |
| 12 | `/up7` | Consolidación Base PlanObra | 55% | [Subflujo 12: Consolidación Base PlanObra](transferencia_actualizar_reportes_offline/subflujo_12_up7.md) |
| 13 | `/up9` | Detalleplan Bloque 1 | 60% | [Subflujo 13: Extracción Detalleplan Bloque 1](transferencia_actualizar_reportes_offline/subflujo_13_up9.md) |
| 14 | `/up10` | Detalleplan Bloque 2 y 3 | 65% | [Subflujo 14: Extracción Detalleplan Bloque 2 y 3](transferencia_actualizar_reportes_offline/subflujo_14_up10.md) |
| 15 | `/up20` | PlanObra 2.0 General | 70% | [Subflujo 15: Dataset Maestro PlanObra CSV](transferencia_actualizar_reportes_offline/subflujo_15_up20.md) |
| 16 | `/cargaMo` | Mano de Obra (MO) | 75% | [Subflujo 16: Consolidación Mano de Obra (MO)](transferencia_actualizar_reportes_offline/subflujo_16_carga_mo.md) |
| 17 | `/cargaMat` | Materiales Ordinarios (MAT) | 80% | [Subflujo 17: Consolidación Materiales (MAT)](transferencia_actualizar_reportes_offline/subflujo_17_carga_mat.md) |
| 18 | `/cargaMatPan` | Materiales PangeaCo | 85% | [Subflujo 18: Consolidación Materiales PangeaCo](transferencia_actualizar_reportes_offline/subflujo_18_carga_mat_pan.md) |
| 19 | `/getCargaMoPangeaco` | Mano de Obra PangeaCo | 90% | [Subflujo 19: Reporte MO PangeaCo](transferencia_actualizar_reportes_offline/subflujo_19_get_carga_mo_pangeaco.md) |
| 20 | `/repDiagPEPSisego` | Diagnóstico PEP Sisego | 95% | [Subflujo 20: Diagnóstico PEP Sisego](transferencia_actualizar_reportes_offline/subflujo_20_rep_diag_pep_sisego.md) |
| 21 | `/updateReservas` | Cierre y Reservas SAP | 100% | [Subflujo 21: Cierre Transaccional y Reservas](transferencia_actualizar_reportes_offline/subflujo_21_update_reservas.md) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Disparo y Pipeline Batch Secuencial Orquestado
1. **Fase 1: Contextualización y Acceso:**
   - El Administrador ingresa a `/reloadAllReport`. El sistema verifica sesión y Permiso DB `280`.
   - Se renderiza la consola visual mostrando la advertencia de duración (20 a 30 minutos), el gráfico de progreso EasyPieChart en 0% (`#valuePie`), el botón `#btnGenerarArchivos` y la tabla de bitácora vacía (`#tablaMensajesAcciones`).
2. **Fase 2: Disparo del Pipeline Batch:**
   - El operador presiona `#btnGenerarArchivos`, invocando la función JavaScript `generarArchivosCSV2()`.
   - Se inicializa el total de 21 acciones con `progreso: 1%` y mensaje `Empezó la carga de los archivos...`.
3. **Fase 3: Ejecución Secuencial y Monitoreo Reactivo:**
   - El motor JavaScript ejecuta recursivamente `ejecutarAccionesSecuenciales()`, despachando una solicitud HTTP POST asíncrona hacia el endpoint de cada lote.
   - En cada iteración:
     - `beforeSend`: Actualiza el widget visual `#valuePie` y la etiqueta `#respuesta`.
     - `done`: Parsea la respuesta JSON. Si `error == 0`, añade una fila con el resultado en `#tablaMensajesAcciones` y desencadena el siguiente lote.
     - Si `error == 1` o falla la comunicación de red: Interrumpe la cadena, despliega mensaje de error en `#respuesta` y mantiene la bitácora con los pasos completados hasta el punto de falla.
4. **Fase 4: Cierre Exitoso:**
   - Al completar el lote 21 (`/updateReservas`), el progreso alcanza el 100%.
   - Se despliega un diálogo SweetAlert confirmando la finalización exitosa.
   - Al aceptar el modal, la página se recarga automáticamente dejando los reportes disponibles para descarga.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SG_AUT["Fase 1: Control de Acceso y Contextualización"]
        Inicio(["🟢 Inicio: Administrador solicita acceso a /reloadAllReport"]) --> EvalSesion{"¿Sesión activa y Permiso DB 280?"}
        EvalSesion -- "No" --> DenegarAcceso["🔴 Bloquear petición y redirigir a Login (MSG-GLO-001)"]
        EvalSesion -- "Sí" --> CargarConsola["Renderizar Consola de Reportes Off-Line con progreso en 0%"]
    end

    subgraph SG_DISPARO["Fase 2: Disparo Operativo del Pipeline"]
        CargarConsola --> EsperarAccion["Operador verifica estabilidad y presiona Actualizar Reportes (#btnGenerarArchivos)"]
        EsperarAccion --> InitPipeline["Inicializar cola de 21 lotes y gráfico circular (#contProgres)"]
    end

    subgraph SG_FTP["Fase 3: Ingesta Masiva SFTP SIROPE (Lotes 1 al 10)"]
        InitPipeline --> LoteFTP["Procesar archivos SFTP (Postes, Acometida, CTO, Cámaras, Ductos, OT, UIP)"]
        LoteFTP --> EvalFTP{"¿Lote SFTP procesado correctamente?"}
        EvalFTP -- "No" --> DetenerError["Registrar fallo en bitácora y suspender secuencia batch"]
        EvalFTP -- "Sí" --> LogFilaFTP["Registrar fila en bitácora (#tablaMensajesAcciones) y avanzar progreso a 45%"]
    end

    subgraph SG_CONSOLIDA["Fase 4: Consolidación y Extracción de Datasets (Lotes 11 al 19)"]
        LogFilaFTP --> LoteConsolida["Generar datasets PlanObra, Detalleplan, MO, MAT ordinarios y PangeaCo"]
        LoteConsolida --> EvalConsolida{"¿Lote consolidado con éxito?"}
        EvalConsolida -- "No" --> DetenerError
        EvalConsolida -- "Sí" --> LogFilaConsolida["Registrar fila en bitácora y avanzar progreso a 90%"]
    end

    subgraph SG_CIERRE["Fase 5: Cierre, Reservas y Notificación (Lotes 20 y 21)"]
        LogFilaConsolida --> LoteCierre["Ejecutar Diagnóstico PEP Sisego y actualizar Reservas presupuestales"]
        LoteCierre --> EvalCierre{"¿Cierre completado al 100%?"}
        EvalCierre -- "No" --> DetenerError
        EvalCierre -- "Sí" --> ModalExito["Desplegar SweetAlert modal de éxito y recargar consola"]
    end

    DetenerError --> FinError(["🔴 Fin con Incidencia: Pipeline interrumpido"])
    ModalExito --> FinExitoso(["🟢 Fin Conforme: Repositorios y reportes actualizados"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador de Sistema
    participant UI as Consola Web (/reloadAllReport)
    participant Ctrl as C_tranferencia_wu_reload_reports
    participant BatchCtrl as C_carga_archivo_robot_reload / C_tranferencia_wu
    participant SFTP as Servidor SFTP SIROPE (/data/SFTP_LMCM/)
    participant BD as Base de Datos PlanObra

    Admin ->> UI: 1. Ingresa a /reloadAllReport
    UI ->> Ctrl: 2. Solicitar carga de reporte y validación de perfil
    Ctrl ->> BD: 3. Valida sesión y Permiso DB 280 (lib_utils->getHTMLPermisos)
    BD -->> Ctrl: 4. Permiso confirmado
    Ctrl -->> UI: 5. Renderiza vista v_tranferencia_wu_reload_reports (Progreso: 0%)

    Admin ->> UI: 6. Presiona Botón Actualizar Reportes (#btnGenerarArchivos)
    UI ->> UI: 7. Inicializa cola de 21 lotes (generarArchivosCSV2)

    loop Para cada Lote N del Pipeline (1 al 21)
        UI ->> UI: 8. Actualiza gráfico circular (#valuePie) con progreso acumulado
        UI ->> BatchCtrl: 9. POST /{endpoint_lote}
        alt Lote de Ingesta SFTP (Lotes 1 a 11)
            BatchCtrl ->> SFTP: 10. Lee último archivo CSV según patrón temporal
            SFTP -->> BatchCtrl: 11. Retorna contenido del archivo
            BatchCtrl ->> BD: 12. Carga en tablas maestras y registra log de carga
        else Lote de Extracción y Consolidación (Lotes 12 a 19)
            BatchCtrl ->> BD: 13. Ejecuta queries masivas de consolidación y escribe en download/*.csv
        else Lote de Cierre y Reservas (Lotes 20 y 21)
            BatchCtrl ->> BD: 14. Actualiza diagnósticos PEP Sisego y sincroniza reservas SAP
        end
        BD -->> BatchCtrl: 15. Confirma operación exitosa
        BatchCtrl -->> UI: 16. Confirmar procesamiento exitoso y actualizar grilla operativa
        UI ->> UI: 17. Inscribe fila en tabla de bitácora (#tablaMensajesAcciones)
    end

    UI ->> Admin: 18. Despliega modal SweetAlert de operación exitosa
    Admin ->> UI: 19. Presiona botón OK
    UI ->> UI: 20. Recarga de página (location.reload) con reportes listos
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola Operativa
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#btnGenerarArchivos` | Botón de Acción (Primario) | `Actualizar Reportes` | Dispara la ejecución del pipeline batch de los 21 paquetes de datos asíncronos. |
| `#contProgres` | Contenedor Gráfico | Widget EasyPieChart | Componente visual circular que renderiza dinámicamente el porcentaje de avance acumulado. |
| `#valuePie` | Etiqueta de Texto (`span`) | `0` a `100` | Muestra el valor numérico en tiempo real del porcentaje de avance del proceso. |
| `#respuesta` | Contenedor de Estado (`td`) | Texto Dinámico | Despliega la descripción operativa del paquete de datos en procesamiento activo. |
| `#tablaMensajesAcciones` | Tabla DataTables | `Mensaje / Detalle` | Bitácora en pantalla que lista cada lote procesado con su confirmación de servidor. |
| `#subida` | Formulario HTML | `Contenedor de Controles` | Encapsula la botonera y los disparadores de eventos asíncronos. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / Core RBAC | Bloqueo transaccional | La sesión ha expirado, recargue la página para continuar. |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false [Permiso: Actualizar Reportes OFF LINE]` | Seguridad / Autorización | Bloqueo de acceso | Acceso denegado: no cuenta con privilegios para actualizar reportes off-line. |
| **Fallo en solicitud asíncrona AJAX** | `MSG-FIJ-280A` | `$.ajax.fail()` | Infraestructura / Red | Interrupción de pipeline | Error en la solicitud AJAX al procesar el lote de reportes. |
| **Respuesta con formato no JSON** | `MSG-FIJ-280B` | `JSON.parse(data) catch` | Servidor / Backend | Interrupción de pipeline | Error de formato en la respuesta del servidor al actualizar reportes. |
| **Archivo SFTP no disponible** | `MSG-FIJ-280C` | `!file_exists($path)` | Integración / SIROPE | Interrupción de lote | No se encontró el archivo en el servidor SFTP para el lote especificado. |
| **Error en procedimiento de consolidación** | `MSG-FIJ-280D` | `data.error == 1` | Base de Datos / Extractor | Detención controlada | Error interno en la consolidación del paquete de datos off-line. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Sesión de Usuario):** Todo requerimiento de actualización o lectura de la consola off-line exige una sesión corporativa activa y válida.
* **`RN-GLO-002` (Autorización por Perfil y Permisos RBAC):** El acceso al módulo `/reloadAllReport` y a los endpoints del pipeline batch está estrictamente restringido a usuarios con Permiso DB `280` (`Actualizar Reportes OFF LINE`).
* **`RN-FIJ-001` (Exclusividad y Secuencialidad del Pipeline Batch):** Los 21 paquetes de datos deben ejecutarse estrictamente en el orden programado para evitar condiciones de carrera, garantizando que las tablas intermedias estén pobladas antes de generar los archivos CSV finales.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación y Monitoreo del Pipeline Batch de Reportes Off-Line [HU-FIJ-255]
* **Propósito Operativo:** Brindar a los administradores una consola centralizada para disparar y supervisar en tiempo real la ejecución de los 21 lotes de datos que componen los reportes estáticos y datasets off-line de la compañía, evitando desalineaciones con las fuentes externas de SIROPE y SAP.
* **Criterios de Entrada:** Operador autenticado con Permiso DB `280` que activa el botón de disparo `#btnGenerarArchivos`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar disponibilidad de sesión activa y privilegios de acceso.
  - Inicializar acumulador de porcentaje en 1% y despachar las llamadas AJAX recursivas en orden estricto (1 al 21).
  - Verificar código `error == 0` en cada respuesta antes de proceder al siguiente lote.
  - Interrumpir la secuencia inmediatamente si cualquier lote devuelve error, preservando la bitácora visible para diagnóstico.
  - Al completar el lote 21, registrar el log de auditoría final y lanzar la notificación SweetAlert de éxito.
* **Resultado y Efecto de Negocio:** Repositorios de archivos CSV (`download/planobra/`) y tablas consolidadas 100% actualizadas, listas para consumo en módulos de consulta ejecutiva y extractores masivos.
* 📌 *Traza Legacy de Verificación:* Controlador `C_tranferencia_wu_reload_reports.php` (método `index`), endpoints en `C_carga_archivo_robot_reload.php` (`procesarArchivoPostes`, etc.) y `C_tranferencia_wu.php` (`up7`, `up9`, `up10`, `up20`, `cargaMo`, `cargaMat`, `updateReservas`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Extractor General de Reportes (`/extrac`):** Los archivos CSV generados (`planobraCSV.csv`, `detalleplan.csv`, etc.) son descargados directamente por los usuarios desde la consola de reportes generales.
2. **Tableros de Mando y Situación (`/dashboardSituacion`):** Los reportes off-line alimentan las métricas agregadas de avance de despliegue y cumplimiento de contratistas.
3. **Auditoría Financiera y Certificación:** Proporciona los cortes de datos consolidados para cuadratura contra órdenes de compra y facturación en SAP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Ejecución Exitosa del Pipeline Completo (Happy Path)
* **Dado que** un Administrador con Permiso DB `280` accede a la ruta `/reloadAllReport`,
* **Cuando** hace clic en el botón `"Actualizar Reportes"`,
* **Entonces** el sistema inicializa el widget de progreso en 1%, ejecuta consecutivamente los 21 lotes del pipeline batch, registra cada confirmación en `#tablaMensajesAcciones`, alcanza el 100% de avance y despliega el mensaje de confirmación `"Se realizo correctamente la transferencia de WU!!"`.

#### Escenario 2: Detección y Contención ante Fallo en un Lote Secuencial
* **Dado que** el pipeline batch se encuentra en ejecución y ha completado satisfactoriamente los lotes 1 al 5,
* **Cuando** el lote 6 (`/procesarFileCamaras`) devuelve una respuesta con error de lectura SFTP o excepción de base de datos,
* **Entonces** el sistema suspende inmediatamente el avance de los lotes subsiguientes, mantiene visible en pantalla la bitácora de los pasos completados, muestra la descripción literal del error en `#respuesta` y no incrementa el porcentaje acumulado.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Permiso RBAC
* **Dado que** un usuario que no tiene asignado el Permiso DB `280` intenta invocar directamente `/reloadAllReport`,
* **Cuando** el controlador backend procesa la petición en el método `index()`,
* **Entonces** la verificación `getHTMLPermisos` retorna `hasPermiso == false`, bloqueando la visualización de la vista y redirigiendo al usuario al formulario de autenticación con el mensaje formal `MSG-GLO-001`.

---
