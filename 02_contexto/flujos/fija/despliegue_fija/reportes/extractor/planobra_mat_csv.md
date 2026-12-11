---
title: "Flujo de Proceso - Generación de Dump Offline de Materiales PlanObra (CSV)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-02"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-084"
  applicable_business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/cargaMat"
  permission_db_id: 28
  controller: "controllers/cf_carga_offline/C_carga_po.php"
  method: "cargaMat"
  view: "vf_carga_offline/v_carga_po.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Generación de Dump Offline de Materiales PlanObra (CSV) (`/cargaMat`)

> **Identificador del Flujo:** `FL-FIJ-RT-OFFLINE_DUMP_PLANOBRA_MAT_CSV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_carga_offline/C_carga_po.php`  
> **Permiso DB:** `Permiso DB 28: "Extracción y Dump Offline de Materiales"` (Menú Padre: `19 - Transferencias`, Opción: `21 - Transferencia WU`). Perfiles autorizados: `ADMINISTRADOR [4]`, `GESTOR DE OBRA [92]`, `JEFE DE OBRA EECC [91]`, `VALIDADOR PQT [51]`, `GESTOR VR [78]`.  
> **Ruta Endpoint:** `/cargaMat`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-084`  
> **Reglas Asociadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna la extracción asíncrona y consolidación masiva de materiales asociados a órdenes de pedido (PO) de obras de Red Fija (`/cargaMat`). A través del servicio de extracción offline, el sistema procesa el cruce entre los planes de obra (`planobra`), órdenes de pedido (`planobra_po`), detalle de materiales (`planobra_po_detalle`), catálogo maestro de materiales (`material`), empresas colaboradoras (`empresacolab`), estados de obra (`estadoplan`), estados de PO (`po_estado`), vales de reserva con materiales SAP (`materiales_fija_sap`) y la bitácora de aprobaciones (`view_log_aprob_vr`, `usuario`). Como resultado, genera un volcado persistido tabulado de 21 columnas en el servidor de archivos para análisis presupuestal, auditoría de suministros y control de desviaciones entre cantidades solicitadas, contabilizadas y pendientes de contabilizar.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra (GESTOR_OBRA) | Jefe de Obra EECC (JEFE_OBRA_EECC) | Validador Presupuestal PQT (VALIDADOR_PQT) | Gestor de Vales de Reserva (GESTOR_VR) | Administrador / Soporte TI (ADMINISTRADOR) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Offline de PO** | **A / R** | R | C | C | I | **S** (Valida Permiso DB 28, Menú Padre 19) |
| **2. Disparo de Extracción de Materiales** | **A / R** | R | C | C | I | **S** (Recupera credencial de usuario en sesión) |
| **3. Cruce de Datos de Obras y Materiales SAP** | C | I | **A** | **A** | I | **S** (Ejecuta cruce relacional entre PO y reservas SAP) |
| **4. Compilación y Generación del Archivo Tabulado** | I | I | C | C | **A** | **S** (Formatea 21 columnas tabuladas y escribe archivo) |
| **5. Notificación y Disponibilidad del Archivo** | **A / R** | R | I | I | I | **S** (Retorna estado de finalización y ruta de descarga) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 28** (`Extracción y Dump Offline de Materiales`), vinculado al menú padre `19` (`Transferencias`). Perfiles autorizados: `ADMINISTRADOR [4]`, `GESTOR DE OBRA [92]`, `JEFE DE OBRA EECC [91]`, `VALIDADOR PQT [51]`, `GESTOR VR [78]`.
2. **Existencia de Órdenes de Pedido con Materiales:** Deben existir registros de órdenes de trabajo asociadas a obras en `planobra_po` con detalle de materiales registrados en `planobra_po_detalle`.
3. **Sincronización de Materiales SAP:** Para la liquidación de vales de reserva y cantidades contabilizadas, la tabla `materiales_fija_sap` debe contener los movimientos de reserva correspondientes con clase de movimiento CMV 281 no anulados.
4. **Espacio en Sistema de Archivos:** El directorio de almacenamiento del servidor (`PATH_FILE_UPLOAD_MAT`) debe contar con permisos de escritura y capacidad suficiente para el volcado masivo.

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas (SSOT Red Fija)
El motor de extracción de materiales opera sobre órdenes de trabajo tipificadas según el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija, teniendo como referencia primordial la estación de **DISEÑO** y estaciones constructivas:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|---|---|
| 1 | **DISEÑO** | Especializada / Complementaria |
| 2 | **COAXIAL** | Principal |
| 3 | **OC COAXIAL** | Principal |
| 4 | **FUENTE** | Especializada / Complementaria |
| 5 | **FO** | Principal |
| 6 | **OC FO** | Principal |
| 7 | **ENERGIA** | Especializada / Complementaria |
| 8 | **MULTIPAR** | Especializada / Complementaria |
| 9 | **INST. TROBA** | Especializada / Complementaria |
| 10 | **INTEGRACION TROBA** | Especializada / Complementaria |
| 11 | **PIN** | Especializada / Complementaria |
| 12 | **PART. OPTICA** | Especializada / Complementaria |
| 13 | **UM** | Especializada / Complementaria |
| 14 | **AT. CLIENTE** | Especializada / Complementaria |
| 15 | **FO_ALIM** | FO |
| 16 | **FO_DIST** | FO |
| 17 | **ODF** | Especializada / Complementaria |
| 18 | **RETIRO_CABLE** | Especializada / Complementaria |
| 19 | **RUTA FO** | Ruta |
| 20 | **LICENCIA** | Especializada / Complementaria |
| 21 | **ADICIONALES_EXTRA** | Especializada / Complementaria |
| 22 | **MANTENIMIENTO** | Especializada / Complementaria |
| 23 | **RUTA COAX** | Ruta |
| 24 | **TRANSPORTE** | Especializada / Complementaria |
| 25 | **POSTE** | Especializada / Complementaria |
| 26 | **INFRAESTRUCTURA** | Especializada / Complementaria |
| 27 | **SIN TAPA** | Especializada / Complementaria |
| 28 | **TAPA DAÑADA** | Especializada / Complementaria |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Generación y Dump Offline de Materiales PlanObra
1. **Paso 1 (Acceso y Verificación de Permisos):** El operador autorizado accede a la consola de carga offline. El sistema valida la sesión activa y comprueba que cuente con el Permiso DB 28 para habilitar las opciones de extracción.
2. **Paso 2 (Disparo de Generación del Dump):** Desde la consola operativa, el usuario acciona el comando de generación de materiales offline (`#btnCargaMat` o acción de consola), transmitiendo la solicitud al servicio orquestador backend `/cargaMat`.
3. **Paso 3 (Extracción y Conciliación Multifuente):** El orquestador backend invoca el método de consulta analítica, extrayendo el detalle integral de propuestas de materiales de obras activas. Cruza los registros de órdenes de pedido de materiales con las reservas de materiales SAP (`materiales_fija_sap`) filtrando por clase de movimiento `281` activo y calculando:
   - Cantidad Solicitada (`ctd_nec`).
   - Cantidad Pendiente de Contabilización (`ctd_dif`).
   - Cantidad Contabilizada (`ctd_red`).
   - Costo Contabilizado (`ctd_red * costo_material`).
   - Costo Pendiente de Contabilización (`ctd_dif * costo_material`).
4. **Paso 4 (Escritura Secuencial del Archivo Tabulado):** El backend abre el descriptor del archivo físico de destino en la ruta del servidor (`PATH_FILE_UPLOAD_MAT`). Escribe la fila de cabecera con los 21 encabezados oficiales tabulados con delimitador tabulación (`\t`) y procede a iterar el conjunto de resultados, formateando y decodificando los caracteres a UTF-8 antes de la persistencia.
5. **Paso 5 (Cierre de Archivo y Respuesta de Control):** Tras escribir todos los registros de forma íntegra, el backend cierra el archivo en el sistema de archivos y retorna una estructura de respuesta exitosa con confirmación de operación al cliente. En caso de no existir registros que procesar, interrumpe el flujo y reporta la excepción de carga vacía (`MSG-FIJ-004`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio: Acceso a Consola"]
        node_start(["🟢 Inicio: Acceso a Consola Offline de Materiales"]) --> node_auth{"❓ ¿Sesión y Permiso DB 28 válidos?"}
        node_auth -- "No" --> node_err_auth["🔴 Bloqueo de Acceso (MSG-FIJ-001)"]
        node_auth -- "Sí" --> node_ui["Renderizar Consola de Carga Offline"]
    end

    subgraph EXTRACCION["Fase 1: Extracción y Conciliación"]
        node_ui --> node_trigger["Operador dispara generación de dump de materiales"]
        node_trigger --> node_query["Ejecutar consulta de detalle de propuesta de obra y materiales"]
        node_query --> node_eval_data{"❓ ¿Existen registros de materiales para procesar?"}
        node_eval_data -- "No" --> node_err_empty["🟡 Notificar Ausencia de Datos en la Carga (MSG-FIJ-004)"]
        node_eval_data -- "Sí" --> node_cross_sap["Conciliar con Reservas de Materiales SAP y Aprobaciones"]
    end

    subgraph GENERACION["Fase 2: Compilación y Escritura Tabulada"]
        node_cross_sap --> node_open_file["Abrir descriptor de archivo persistido en servidor"]
        node_open_file --> node_write_header["Escribir fila de cabecera con 21 campos oficiales"]
        node_write_header --> node_write_rows["Escribir registros tabulados con cantidades y costos"]
        node_write_rows --> node_close_file["Cerrar descriptor de archivo físico en servidor"]
    end

    subgraph FIN["Cierre del Proceso"]
        node_close_file --> node_success["Confirmar Generación Exitosa del Dump Offline (MSG-FIJ-002)"]
        node_success --> node_end(["🔴 Fin del Proceso: Archivo Consolidado Disponible"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Obra / Administrador
    participant Consola as Consola Operativa Offline
    participant Orquestador as Servicio Orquestador Backend
    participant Repositorio as Repositorio Maestro de Datos
    participant ServidorArchivos as Servidor de Archivos del Sistema

    Operador->>Consola: 1. Accede a la consola e inicia solicitud de generación de materiales
    Consola->>Orquestador: 2. Transmite solicitud de extracción offline
    Orquestador->>Orquestador: 3. Valida credencial de usuario en sesión y Permiso DB 28
    Orquestador->>Repositorio: 4. Consultar detalle de propuesta de materiales y cruce SAP
    Repositorio-->>Orquestador: 5. Retorna conjunto de registros con costos y cantidades
    alt No existen registros de materiales
        Orquestador-->>Consola: 6. Retorna notificación de ausencia de datos (MSG-FIJ-004)
        Consola-->>Operador: 7. Despliega aviso en pantalla
    else Conjunto de datos válido
        Orquestador->>ServidorArchivos: 8. Crear archivo y escribir cabecera de 21 columnas
        loop Por cada registro de material
            Orquestador->>ServidorArchivos: 9. Escribir fila formateada con delimitador tabulación
        end
        Orquestador->>ServidorArchivos: 10. Cerrar descriptor de archivo
        Orquestador-->>Consola: 11. Responder confirmación de generación exitosa (MSG-FIJ-002)
        Consola-->>Operador: 12. Notificar disponibilidad del archivo consolidado
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores de Pantalla
| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#import_form` | Formulario de Gestión | Control de carga y extracción | Encapsula las acciones de generación y carga offline de órdenes de trabajo. |
| `#fileExcelTab2` | Selector de Archivo | Formato de archivo local | Permite la selección de archivos para procesos complementarios del módulo. |
| `#import` | Botón Acción | Procesamiento de formularios | Dispara el envío de peticiones del módulo offline. |
| `#modalAlerta` | Ventana Modal de Notificación | Mensajes del sistema | Despliega avisos interactivos de confirmación, advertencia o error en la ejecución. |

### 5.2 Estructura Tabulada de los 21 Campos del Archivo Consolidado
El archivo generado mediante el proceso `/cargaMat` se estructura de forma exacta con 21 columnas delimitadas por tabulaciones (`\t`), cuyo contenido y significado de negocio se detallan a continuación:

| N° | Nombre de Cabecera | Columna Origen BD / Expresión | Tipo de Dato | Significado de Negocio y Regla de Cálculo |
|:---:|---|---|:---:|---|
| 01 | `ITEMPLAN` | `tb1.itemplan` | VARCHAR(13) | Código alfanumérico único identificador de la obra en el sistema PlanObra. |
| 02 | `ESTADO PLAN` | `tb1.estadoPlanDesc` | VARCHAR(50) | Denominación del estado operativo del plan de obra (ej. En Obra, Pre Registro). |
| 03 | `CODIGO PO` | `tb1.codigo_po` | VARCHAR(25) | Identificador formal de la orden de pedido de materiales asociada a la obra. |
| 04 | `ESTADO PO` | `tb1.estado_po` | VARCHAR(30) | Situación operativa de la orden de pedido (ej. Aprobado, Validado). |
| 05 | `CODIGO MATERIAL` | `tb1.codigo_material` | VARCHAR(20) | Código de catálogo asignado al material en el inventario maestro de Red Fija. |
| 06 | `DESCRIPCION MATERIAL` | `tb1.descrip_material` | VARCHAR(255) | Glosa descriptiva y especificación técnica del material de telecomunicaciones. |
| 07 | `CANTIDAD INGRESADA` | `tb1.cantidad_ingreso` | INT / DECIMAL | Cantidad física inicialmente registrada o ingresada en la propuesta de obra. |
| 08 | `CANTIDAD FINAL` | `tb1.cantidad_final` | INT / DECIMAL | Cantidad definitiva autorizada y consolidada tras validaciones técnicas. |
| 09 | `AREA` | `tb1.area` | VARCHAR(50) | Área técnica asociada a la estación de trabajo (área clasificada tipo Materiales). |
| 10 | `VALE DE RESERVA` | `tb1.vale_reserva` | VARCHAR(20) | Número oficial del vale de reserva generado para el despacho de materiales. |
| 11 | `PEP 1` | `tb1.pep1` | VARCHAR(30) | Código del elemento PEP nivel 1 para imputación presupuestal y contable. |
| 12 | `PEP 2` | `tb1.pep2` | VARCHAR(30) | Código del elemento PEP nivel 2 asignado a la estructura de desglose de trabajo. |
| 13 | `CANTIDAD SOLICITADA` | `ROUND(maf.ctd_nec, 2)` | DECIMAL(10,2) | Cantidad necesaria requerida según la reserva de materiales registrada en SAP. |
| 14 | `CANTIDAD PDT CONTA.` | `ROUND(maf.ctd_dif, 2)` | DECIMAL(10,2) | Cantidad de material pendiente de contabilizar en el sistema contable corporativo. |
| 15 | `CANTIDAD CONTABILIZADA.` | `ROUND(maf.ctd_red, 2)` | DECIMAL(10,2) | Cantidad de material efectivamente registrada y contabilizada en almacén SAP. |
| 16 | `COSTO CONTABILIZADO.` | `ROUND(maf.ctd_red * tb1.costo_material, 2)` | DECIMAL(12,2) | Valorización económica total del material efectivamente contabilizado. |
| 17 | `COSTO PDT CONTABILIZADO.` | `ROUND(maf.ctd_dif * tb1.costo_material, 2)` | DECIMAL(12,2) | Valorización económica del volumen de material pendiente de contabilización. |
| 18 | `COSTO MATERIAL.` | `ROUND(tb1.costo_material, 2)` | DECIMAL(10,2) | Costo unitario estándar asignado al material de Red Fija. |
| 19 | `EECC REG.` | `tb1.empresaColabDesc` | VARCHAR(100) | Razón social de la Empresa Colaboradora que registró la orden de pedido. |
| 20 | `USUARIO APROB.` | `tb1.usuario_aprob` | VARCHAR(100) | Nombre del usuario responsable que otorgó la aprobación técnica del vale de reserva. |
| 21 | `FECHA APROB.` | `tb1.fecha_aprob` | TIMESTAMP | Fecha y hora en que se registró la aprobación técnica del vale de reserva. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Acceso sin permisos de extracción** | `MSG-FIJ-001` | `PERMISSION_DENIED` | Seguridad / Core RBAC | Bloqueo de acceso y redirección | Acceso denegado: no cuenta con el Permiso DB 28 para extracción offline |
| **Operación completada con éxito** | `MSG-FIJ-002` | `EXIT_SUCCESS` | Operaciones Fija | Confirmación transaccional | Archivo consolidado de materiales generado exitosamente en el servidor |
| **Falla en el servicio de extracción** | `MSG-FIJ-003` | `EXIT_ERROR` | Servicio Orquestador Backend | Notificación de interrupción | Se produjo un error al procesar el volcado de materiales offline |
| **Inexistencia de datos de materiales** | `MSG-FIJ-004` | `NO_DATA_FOUND` | Gestión de Datos / Obras | Cancelación de escritura | no hay data en la carga |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-FIJ-001` (Nomenclatura y Trazabilidad Canónica de Itemplan):** Toda orden de pedido y material vinculado debe asociarse a un código Itemplan válido y vigente en el catálogo maestro de obras de Red Fija.
* **`RN-FIJ-004` (Conciliación Presupuestal de Materiales y Vales de Reserva):** La liquidación económica y cálculo de costos contabilizados vs pendientes de contabilizar se rige obligatoriamente por el cruce del vale de reserva con los movimientos de materiales SAP (clase de movimiento CMV 281 no anulados).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Generación y Consolidación de Volcado Offline de Materiales PlanObra (`HU-FIJ-084`)
* **Propósito Operativo:** Proveer la capacidad de extracción masiva, conciliación de suministros SAP y consolidación tabular en archivo tabulado de los materiales asociados a las propuestas y órdenes de pedido de obras de Red Fija, permitiendo auditar con exactitud las cantidades solicitadas, contabilizadas y los costos pendientes de contabilización.
* **Criterios de Entrada:** Operador autenticado en el sistema con Permiso DB ID 28 (`ADMINISTRADOR [4]`, `GESTOR DE OBRA [92]`, `JEFE DE OBRA EECC [91]`, `VALIDADOR PQT [51]`, `GESTOR VR [78]`). Ejecución de la solicitud de generación desde la consola offline o invocación autorizada al endpoint `/cargaMat`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Verificación de Autorización y Recuperación de Sesión:** Valida que el identificador de usuario en sesión esté activo y habilitado para invocar procesos de transferencia offline.
  - **Eje 2: Consulta Multifuente y Conciliación con Materiales SAP:** Ejecuta la recuperación relacional del detalle de propuesta de obra y materiales. Cruza los registros de órdenes de pedido con las reservas registradas en `materiales_fija_sap` bajo la clase de movimiento `281` activo. Si la consulta devuelve cero registros, aborta la operación y emite la excepción formal `MSG-FIJ-004` (*no hay data en la carga*).
  - **Eje 3: Compilación Tabulada y Formateo de 21 Columnas:** Abre el descriptor del archivo físico de destino en el servidor. Inserta la línea de cabecera con los 21 encabezados oficiales tabulados. Itera secuencialmente cada registro, aplicando decodificación de caracteres a UTF-8 y formateo decimal en cantidades y costos contabilizados y pendientes de contabilizar.
  - **Eje 4: Persistencia Segura y Confirmación:** Cierra el descriptor del archivo en el sistema de almacenamiento del servidor y retorna una respuesta JSON de éxito con bandera de estado favorable.
  - **Eje 5: Auditoría y Monitoreo de Procesos Offline:** Registra la traza del proceso para control de auditoría de transferencias y operaciones masivas.
* **Resultado y Efecto de Negocio:** Generación de un archivo persistido confiable y unificado de materiales de Red Fija, listo para auditoría contable, conciliación con almacenes de contratas y control de desvíos en obras.
* 📌 *Traza Legacy de Verificación:* Método `cargaMat()` en `controllers/cf_carga_offline/C_carga_po.php`, método `getDetallePropuestaObraMaterial()` en `models/mf_extractor/M_extractor.php`, vista `views/vf_carga_offline/v_carga_po.php` y script de interfaz `public/js/js_carga_offline/jsCargaPo.js`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Auditoría Contable y Cierre Presupuestal:** Permite a los gestores financieros contrastar las órdenes emitidas en PlanObra frente a los movimientos de materiales efectivamente liquidados en SAP.
2. **Control de Vales de Reserva y Devoluciones:** Proporciona visibilidad del saldo de materiales pendientes de contabilizar por vale de reserva y contratista.
3. **Reportes Ejecutivos de Suministros:** Facilita la ingesta periódica en plataformas analíticas corporativas y tableros de control gerencial.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación Exitosa del Archivo Tabulado de Materiales (Happy Path)
* **Dado que** un Gestor de Obra (`GESTOR_OBRA`) con Permiso DB `28` accede a la consola de carga offline,
* **Cuando** dispara la acción de generación de dump de materiales a través de la ruta `/cargaMat`,
* **Entonces** el sistema consulta las propuestas de obra y reservas SAP, compila el archivo tabulado con las 21 columnas canónicas en la ruta de almacenamiento del servidor, cierra el archivo y retorna la confirmación de éxito (`MSG-FIJ-002`).

#### Escenario 2: Notificación ante Ausencia de Registros de Materiales
* **Dado que** no existen propuestas de obras ni órdenes de pedido de materiales disponibles para procesar,
* **Cuando** se ejecuta la solicitud de extracción offline `/cargaMat`,
* **Entonces** el sistema detecta que el conjunto de resultados es vacío, detiene el procesamiento sin generar archivos residuales y reporta la excepción de negocio `MSG-FIJ-004` (*no hay data en la carga*).

#### Escenario 3: Bloqueo por Permisos Insuficientes
* **Dado que** un usuario no cuenta con el Permiso DB `28` asignado a su perfil,
* **Cuando** intenta acceder a la consola o invocar el proceso offline,
* **Entonces** el sistema deniega el acceso, impide la ejecución de consultas y emite la respuesta de control de seguridad `MSG-FIJ-001`.
