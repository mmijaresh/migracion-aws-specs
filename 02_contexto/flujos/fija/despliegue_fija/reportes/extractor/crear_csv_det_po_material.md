---
title: "Flujo de Proceso - Extractor CSV Detalle PO Material"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-269"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/csvDetPoMat"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor CSV Detalle PO Material (`/csvDetPoMat`)

> **Identificador del Flujo:** `FL-FIJ-RT-CSV_DET_PO_MATERIAL`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `crearCsvDetPoMaterial`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getDetallePropuestaObraMaterial`)  
> **Ruta Canónica:** `/csvDetPoMat` | **Permiso DB Vinculado:** Extractor (`extrac`)  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-269` (Generación y Descarga de Reporte CSV Detalle PO Material)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso operativo y de negocio correspondiente a la extracción masiva y descarga en streaming del reporte consolidado de detalle de órdenes de compra (PO) de materiales en formato CSV delimitado por tabulaciones (`detalle_po_material.csv`).

El servicio consolida las órdenes de trabajo (`planobra_po`) y su desglose físico de materiales (`planobra_po_detalle`), vinculándolas con la obra principal (`planobra`), la empresa colaboradora asignada (`empresacolab`), el estado del plan de obra (`estadoplan`), el estado de la orden de pedido (`po_estado`), y el catálogo corporativo de materiales (`material`). De forma complementaria, cruza las imputaciones de Vales de Reserva (`vale_reserva`) con las reservas y consumos contabilizados en la base de materiales SAP (`materiales_fija_sap`), permitiendo auditar la consistencia entre las cantidades físicas ingresadas en campo, las cantidades finales aprobadas por supervisión y los registros de necesidad y diferencia presupuestal (`SAP MAF`).

### 1.2 Matriz RACI
La gobernanza del proceso de extracción de detalle de PO de material involucra los siguientes roles y responsabilidades operativas:

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Validador PQT | Gestor VR | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Selección de Módulo y Solicitud de Extracción** | **A / R** | C | I | I | **S** |
| **2. Verificación de Permisos y Control de Sesión** | I | I | I | I | **A / R** |
| **3. Extracción de Órdenes y Cruce Logístico-SAP** | I | I | I | I | **A / R** |
| **4. Generación de Stream y Descarga de Archivo CSV** | **A / R** | I | I | I | **A / R** |
| **5. Auditoría de Conciliación de Materiales y Cantidades** | **A / R** | **S** | C | **S** | I |

* **R (Responsible):** Gestor de Obra ejecuta la extracción y valida las discrepancias; HubLean procesa la extracción y genera el flujo de datos.
* **A (Accountable):** Gestor de Obra responde por la validación técnica y financiera de las cantidades de materiales de la obra.
* **S (Support):** HubLean provee el motor transaccional; Jefe de Obra EECC y Gestor VR proporcionan sustentos ante desvíos de cantidades o vales de reserva.
* **C (Consulted):** Validador PQT ante incidencias de paquetizado o cotizaciones.
* **I (Informed):** Roles informados de los resultados de conciliación de obra.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Válida:** El usuario debe contar con una sesión activa en la plataforma HubLean / PlanObra 2.0 con token de seguridad vigente (`RN-GLO-002`).
2. **Rol y Permisos Autorizados:** El operador debe disponer de los privilegios asignados al módulo de Extractor de Datos (Permiso Extractor).
3. **Existencia de Órdenes PO de Material:** Deben existir registros de órdenes asociadas a obras de Red Fija con detalle en `planobra_po_detalle` vinculadas a un Itemplan activo (`RN-FIJ-001`).
4. **Disponibilidad de Datos SAP MAF:** Las reservas y consumos de materiales deben encontrarse sincronizadas en la tabla `materiales_fija_sap` con código de movimiento 281 para la conciliación cruzada de vales de reserva.

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción abarca las obras en sus distintos estados de avance operativo:

| ID Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Registro preliminar del Itemplan previo a asignación técnica. |
| 02 | `Diseño` | Etapa de formulación de ingeniería y dimensionamiento de red. |
| 03 | `En Obra` | Ejecución física de obra civil y tendido de cableado en campo. |
| 04 | `Terminado` | Conclusión de actividades operativas por parte de la contratista. |
| 05 | `Cerrado` | Liquidación contable, financiera y administrativa total. |
| 06 | `Cancelado` | Obra anulada sin ejecución de actividades ni devengo de costos. |
| 07 | `Diseño Ejecutado` | Aprobación de expediente técnico de ingeniería de red. |
| 08 | `Pre Registro` | Registro preliminar de obra en fase de viabilidad técnica. |
| 09 | `Pre Liquidado` | Obras con verificación técnica aprobada pendientes de acta y pago. |
| 10 | `Trunco` | Obras paralizadas o suspendidas por factores externos o municipales. |
| 11 | `Diseño Parcial` | Formulación parcial de entregables de diseño técnico. |
| 19 | `En Licencia` | Tramitación de autorizaciones y permisos municipales de interferencia. |
| 20 | `En Aprobación` | Evaluación técnica de presupuestos y partidas ante Telefónica. |
| 21 | `En Verificación` | Auditoría de campo e inspección de calidad de tendido. |
| 22 | `En Certificación` | Emisión y circuito de firma de actas de liquidación técnica. |
| 23 | `Certificado` | Certificación final emitida y remitida para generación de orden de compra. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las órdenes de pedido de material se asocian a las estaciones de trabajo de la obra:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas de fibra y planimetría. |
| 02 | `COAXIAL` | Tendido, conectorización y acondicionamiento de red de cable coaxial. |
| 03 | `OC COAXIAL` | Obra civil para tendido de infraestructura coaxial y canalizaciones. |
| 04 | `FUENTE` | Instalación y configuración de fuentes de alimentación de red HFC. |
| 05 | `FO` | Tendido, fusionado y empalmes de fibra óptica de acceso y transporte. |
| 06 | `OC FO` | Obra civil asociada a canalización, zanjado y cámaras para fibra óptica. |
| 07 | `ENERGIA` | Sistemas de energía, bancos de baterías y tableros eléctricos. |
| 08 | `MULTIPAR` | Red de cableado multipar de cobre tradicional. |
| 09 | `INST. TROBA` | Instalación de equipos activos receptores ópticos (Trobas HFC). |
| 10 | `INTEGRACION TROBA` | Ajuste de niveles RF, calibración de señal e integración con cabecera. |
| 11 | `PIN` | Instalaciones y tendidos en Planta Interna (centrales y nodos). |
| 12 | `PART. OPTICA` | Partición y división óptica en derivadores y cajas de distribución. |
| 13 | `UM` | Trabajos en última milla para altas y acometidas de clientes. |
| 14 | `AT. CLIENTE` | Adecuaciones específicas de infraestructura en sedes corporativas. |
| 15 | `FO_ALIM` | Tendido de cables de fibra óptica para rutas de alimentación principal. |
| 16 | `FO_DIST` | Redes de distribución óptica hacia cajas terminales CTO y FAT. |
| 17 | `ODF` | Bastidores de distribución de fibra óptica y ordenamiento de jumpers. |
| 18 | `RETIRO_CABLE` | Desmontaje y recuperación de cables obsoletos en desuso. |
| 19 | `RUTA FO` | Canalizaciones y tendidos de enlaces troncales de larga distancia. |
| 20 | `LICENCIA` | Gestión administrativa de permisos de vía pública ante municipios. |
| 21 | `ADICIONALES_EXTRA` | Trabajos excepcionales no contemplados en el alcance inicial. |
| 22 | `MANTENIMIENTO` | Reparaciones correctivas y preventivas de planta de acceso. |
| 23 | `RUTA COAX` | Infraestructura de transporte y enlaces coaxiales de distribución. |
| 24 | `TRANSPORTE` | Nodos de red dorsal y equipamiento de alta capacidad. |
| 25 | `POSTE` | Plantado, aplomado, retensado y rotulado de postes de soporte aéreo. |
| 26 | `INFRAESTRUCTURA` | Obras civiles mayores, canalizaciones de ductos y cámaras de paso. |
| 27 | `SIN TAPA` | Regularización y reposición de cámaras de registro sin protección. |
| 28 | `TAPA DAÑADA` | Sustitución de tapas deterioradas o con riesgo de hundimiento. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Streaming CSV (Única Modalidad Operativa)
La operativa de extracción de detalle de PO de materiales se ejecuta como un proceso atómico de generación en streaming hacia el cliente:

1. **Paso 1 (Invocación del Extractor):** El usuario gestor de obra selecciona la opción de descarga del reporte de detalle de PO de material desde la consola de extracción o enlace parametrizado, ejecutando la solicitud hacia `/csvDetPoMat`.
2. **Paso 2 (Validación de Seguridad y Autenticación):** El orquestador backend verifica la sesión activa del usuario y los privilegios de acceso para la descarga de reportes operativos de obra.
3. **Paso 3 (Preparación del Stream de Descarga):**
   - El controlador inicializa la respuesta HTTP con cabeceras binarias `Content-Type: application/octet-stream` y `Content-Transfer-Encoding: Binary`.
   - Se fija la cabecera de disposición de archivo `Content-Disposition: attachment; filename="detalle_po_material.csv"`.
   - Se abre el buffer de salida directo de memoria `php://output` en modo de escritura (`'w'`).
4. **Paso 4 (Consulta Masiva al Repositorio de Datos):**
   - El sistema invoca al modelo de extracción ejecutando la consulta consolidada `getDetallePropuestaObraMaterial()`.
   - La consulta realiza el cruce transaccional entre las órdenes de compra de materiales (`planobra_po`), su desglose por material (`planobra_po_detalle`), el catálogo maestro (`material`), la contratista ejecutora (`empresacolab`), el estado de obra (`estadoplan`), y los consumos de reserva SAP (`materiales_fija_sap`) correspondientes al tipo de movimiento de imputación de obra.
5. **Paso 5 (Escritura de Cabecera y Formateo de Registros):**
   - Si la consulta retorna registros (`count > 0`), se escribe en el buffer la cabecera oficial delimitada por tabulaciones (`\t`):
     `ITEMPLAN \t CODIGO PO \t CODIGO MATERIAL \t DESCRIPCION MATERIAL \t CANTIDAD INGRESADA \t CANTIDAD FINAL`
   - Por cada fila del resultado, se sanitiza la cadena mediante decodificación de caracteres para garantizar compatibilidad de acentos y eñes, escribiendo de forma continua las tuplas al stream de descarga.
6. **Paso 6 (Cierre de Transmisión y Finalización):**
   - Se cierra el buffer de salida mediante `fclose()`.
   - El navegador del usuario recibe el flujo continuo de datos y completa la descarga local del archivo `detalle_po_material.csv`.
   - En caso de ocurrir un error inesperado durante el acceso al repositorio o la lectura de registros, el orquestador captura la excepción retornando el estado de falla y el mensaje de control correspondiente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgrafo_Autenticacion [" FASE 1: Verificación de Sesión y Permisos "]
        A["🟢 Inicio: Solicitud de Extracción de Detalle PO Material (/csvDetPoMat)"] --> B["Verificar Credenciales y Permisos de Extracción"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
        C -- "No" --> ERR_AUTH["🔴 Denegar Acceso y Redirigir a Inicio de Sesión"]
    end

    subgraph Subgrafo_Preparacion [" FASE 2: Preparación del Canal de Descarga "]
        C -- "Sí" --> D["Configurar Cabeceras HTTP para Descarga Binaria"]
        D --> E["Abrir Buffer de Salida de Memoria para Transmisión Continua"]
    end

    subgraph Subgrafo_Extraccion [" FASE 3: Consulta Transaccional de Órdenes y Materiales "]
        E --> F["Consultar Órdenes PO de Materiales con Detalle Físico y Cruce SAP"]
        F --> G{"¿Existen Registros para la Extracción?"}
        G -- "No" --> WARN_EMPTY["Emitir Archivo Vacío y Cerrar Conexión"]
        WARN_EMPTY --> END_EMPTY["🔴 Conclusión sin Registros"]
    end

    subgraph Subgrafo_Streaming [" FASE 4: Escritura Tabulada y Descarga en Streaming "]
        G -- "Sí" --> H["Escribir Cabecera de 6 Columnas con Delimitador Tabulación"]
        H --> I["Iterar Conjunto de Registros y Aplicar Normalización de Caracteres"]
        I --> J["Transmitir Tuplas al Stream de Descarga hacia la Consola del Usuario"]
        J --> K["Cerrar Buffer de Salida y Liberar Recursos de Memoria"]
        K --> END_OK["🟢 Descarga Exitosa de detalle_po_material.csv"]
    end
```

### 4.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra
    participant Front as Consola Web HubLean
    participant Ctrl as Controlador de Extracción
    participant Repo as Repositorio de Datos de Obra
    participant SapDb as Vista de Materiales SAP

    Gestor->>Front: 1. Solicita descarga de reporte detalle PO material
    Front->>Ctrl: 2. Petición de generación y descarga (/csvDetPoMat)
    Ctrl->>Ctrl: 3. Valida sesión de usuario y privilegios de extracción
    Ctrl->>Ctrl: 4. Inicializa cabeceras HTTP de adjunto (detalle_po_material.csv)
    Ctrl->>Ctrl: 5. Abre descriptor de salida de transmisión continua
    Ctrl->>Repo: 6. Ejecuta consulta de órdenes de material y desglose físico
    Repo->>SapDb: 7. Realiza cruce con reservas y cantidades contabilizadas SAP
    SapDb-->>Repo: 8. Retorna registros consolidados de material y movimientos
    Repo-->>Ctrl: 9. Entrega conjunto de datos de órdenes de compra
    alt Existen Registros de Materiales
        Ctrl->>Front: 10. Escribe fila de cabecera con delimitadores de tabulación
        loop Por cada registro obtenido
            Ctrl->>Front: 11. Transmite tupla formateada al flujo de descarga
        end
        Ctrl->>Ctrl: 12. Cierra descriptor de salida de datos
        Front-->>Gestor: 13. Completa guardado local de detalle_po_material.csv
    else Sin Registros Disponibles
        Ctrl->>Ctrl: 14. Cierra descriptor sin contenido de datos
        Front-->>Gestor: 15. Descarga de archivo sin filas de detalle
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/csvDetPoMat` opera como un servicio de extracción consolidada que genera la descarga directa del archivo sin requerir parámetros de formulario obligatorios en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /csvDetPoMat` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del archivo consolidado `detalle_po_material.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos para emitir extractores de datos (`RN-GLO-002`). |

### 5.2 Estructura y Especificación de Columnas del Archivo CSV Generado
El archivo `detalle_po_material.csv` contiene exactamente las 6 columnas oficiales emitidas por el método del controlador en la línea de salida de datos:

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `tb1.itemplan` | Alfanumérico (13) | Código unívoco del proyecto o plan de obra en Red Fija (`RN-FIJ-001`). |
| 02 | `CODIGO PO` | `tb1.codigo_po` | Alfanumérico (25) | Identificador formal de la Orden de Pedido (PO) de materiales emitida. |
| 03 | `CODIGO MATERIAL` | `tb1.codigo_material` | Alfanumérico (20) | Código de catálogo del ítem de material homologado en el sistema. |
| 04 | `DESCRIPCION MATERIAL` | `tb1.descrip_material` | Texto (255) | Denominación técnica estandarizada y comercial del material de obra. |
| 05 | `CANTIDAD INGRESADA` | `tb1.cantidad_ingreso` | Numérico Decimal | Cantidad física inicialmente solicitada o ingresada por la empresa colaboradora. |
| 06 | `CANTIDAD FINAL` | `tb1.cantidad_final` | Numérico Decimal | Cantidad neta aprobada y autorizada tras la validación técnica de supervisión. |

### 5.3 Atributos Complementarios del Modelo de Datos (Cruce Logístico SAP)
La consulta SQL subyacente extrae indicadores adicionales que se integran en la vista relacional para auditoría de Vales de Reserva y consumos SAP:

| Atributo Relacional | Origen de Datos | Tipo de Dato | Utilidad Operativa y de Auditoría |
|---|---|---|---|
| `estadoPlanDesc` | `estadoplan.estadoPlanDesc` | Texto | Estado administrativo actual de la obra (Diseño, En Obra, Terminado, etc.). |
| `estado_po` | `po_estado.estado` | Texto | Estado de aprobación de la PO de material en el flujo logístico. |
| `area` | Subconsulta `estacionarea` | Texto | Área técnica operativa asociada a la estación de la obra (`tipoArea = 'MAT'`). |
| `vale_reserva` | `planobra_po.vale_reserva` | Alfanumérico | Código del Vale de Reserva tramitado ante almacén para el retiro de material. |
| `empresaColabDesc` | `empresacolab.empresaColabDesc` | Texto | Razón social de la Empresa Colaboradora responsable de la ejecución. |
| `costo_material` | `planobra_po_detalle.costo_material` | Decimal (12,2) | Costo unitario vigente del material asignado en la orden. |
| `cant_solicitada` | `ROUND(maf.ctd_nec, 2)` | Decimal (10,2) | Cantidad de necesidad registrada en la reserva SAP MAF (Movimiento 281). |
| `cant_pdt_conta` | `ROUND(maf.ctd_dif, 2)` | Decimal (10,2) | Cantidad de material con diferencia pendiente de contabilización en SAP. |
| `cant_contabilizada` | `ROUND(maf.ctd_red, 2)` | Decimal (10,2) | Cantidad física formalmente devengada y contabilizada en almacén. |
| `costo_contabilizado`| `ROUND(ctd_red * costo, 2)` | Decimal (12,2) | Importe valorizado de los materiales contabilizados formalmente. |
| `costo_pdt_contabilizado`| `ROUND(ctd_dif * costo, 2)` | Decimal (12,2) | Importe económico pendiente de regularización contable ante almacén. |
| `pep1` / `pep2` | `planobra_po.pep1`, `pep2` | Alfanumérico | Elementos PEP de imputación financiera y presupuestal de la obra. |
| `usuario_aprob` | `UPPER(usuario.nombre)` | Texto | Nombre del usuario responsable que autorizó la aprobación del vale de reserva. |
| `fecha_aprob` | `view_log_aprob_vr.fecha_registro` | Fecha y Hora | Marca temporal en la que se formalizó la aprobación de materiales. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección a la pantalla de autenticación de usuarios | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de evento en bitácora | "No dispone de los permisos requeridos para generar reportes de órdenes de compra." |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | "Error interno al procesar el reporte de detalle de materiales. Reintente en unos minutos." |
| No se encontraron registros de órdenes para exportar | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de datos | "No existen registros de órdenes de materiales disponibles para los criterios solicitados." |
| Interrupción prematura del flujo de transmisión | `MSG-FIJ-005` | `STREAM_ABORTED` | Redes y Comunicaciones | Cierre forzoso de descriptor y registro de advertencia en logs | "La conexión se interrumpió durante la descarga del archivo. Vuelva a iniciar la operación." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Control de Acceso Basado en Roles:** La ejecución de la ruta `/csvDetPoMat` está restringida a perfiles operativos de gestión de obra y administración centralizada que tengan asignado el permiso de Extractor de Datos (`extrac`).
- **Validación de Identidad:** En la arquitectura moderna, cada solicitud es validada mediante tokens JWT contra el servicio de autenticación central, garantizando que el usuario pertenezca a un perfil organizativo autorizado (`RN-GLO-002`).

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Operación de Solo Lectura:** El flujo de extracción no altera el estado de las órdenes ni modifica registros en la base de datos; la transacción se ejecuta con nivel de aislamiento de lectura no bloqueante.
- **Eficiencia en Uso de Memoria:** El uso del descriptor directo `php://output` evita almacenar en la memoria RAM del servidor el contenido completo del reporte masivo, transmitiendo línea a línea los registros leídos del cursor de base de datos.
- **Protección ante Tiempos de Espera:** Las consultas pesadas cuentan con límites de tiempo de ejecución controlados para prevenir la saturación de los recursos de base de datos durante horas de alta transaccionalidad.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro de Eventos:** Se audita la fecha, hora, identificador de usuario y dirección IP del operador que solicita la generación de extractores de datos masivos.
- **Monitoreo de Extracciones:** Toda descarga completada o interrumpida genera registros en los componentes de observabilidad y auditoría de la plataforma.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción Masiva y Descarga de Detalle de PO Materiales (HU-FIJ-269)
* **Propósito Operativo:** Proveer a los analistas y gestores de obra una funcionalidad centralizada y de alta velocidad para descargar el detalle completo de ítems de materiales asignados a las órdenes de pedido, facilitando la conciliación operativa entre lo solicitado en campo y lo registrado en el sistema.
* **Criterios de Entrada:** Invocación del servicio `/csvDetPoMat` por parte de un usuario con sesión activa y permisos habilitados de extracción de datos de Red Fija.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-002`).
  - Consultar en el repositorio maestro las órdenes de compra de materiales vinculadas a proyectos de Red Fija vigentes (`RN-FIJ-001`).
  - Generar el descriptor binario de salida con nombre de archivo `detalle_po_material.csv`.
  - Escribir la cabecera canónica con delimitador de tabulación e iterar las tuplas de materiales aplicando sanitización de codificación.
  - Concluir la transmisión y liberar el buffer de memoria.
* **Resultado y Efecto de Negocio:** Generación y entrega exitosa en el equipo del usuario del archivo `detalle_po_material.csv` con los datos normalizados de Itemplan, código de PO, código de material, descripción, cantidad ingresada y cantidad final aprobada.
* 📌 *Traza Legacy de Verificación:* Método `crearCsvDetPoMaterial()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getDetallePropuestaObraMaterial()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Conciliación de Materiales de Obra:** Los datos extraídos son utilizados por los supervisores de obra para contrastar las entregas efectivas de materiales realizadas por los almacenes logísticos de Telefónica contra las solicitudes registradas por las contratas.
- **Validación de Liquidación y Pre-Certificación:** La consistencia entre la cantidad ingresada y la cantidad final aprobada es insumo obligatorio antes de autorizar el cierre técnico y la emisión de actas en el módulo de certificación de obra.
- **Reportes Gerenciales y Analítica:** El archivo CSV alimenta tableros externos de control de desviaciones de materiales y seguimiento de consumos por proyecto y subproyecto de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte de Materiales con Datos Existentes (Happy Path)
* **Dado que** un Gestor de Obra con permisos de extracción válidos ha iniciado sesión en la plataforma,
* **Cuando** invoca la generación del reporte a través de la ruta `/csvDetPoMat`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `detalle_po_material.csv` con cabecera de 6 columnas delimitadas por tabulaciones y todas las tuplas de materiales registradas en el repositorio.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción)
* **Dado que** un usuario intenta acceder a la ruta de descarga sin una sesión válida en el sistema,
* **Cuando** se procesa la solicitud en el orquestador,
* **Entonces** el sistema deniega la operación, no emite ningún archivo de datos y redirige al usuario a la interfaz de inicio de sesión con el mensaje `MSG-FIJ-001`.

#### Escenario 3: Ejecución de Extracción sin Registros de Órdenes Disponibles (Control de Vacío)
* **Dado que** no existen órdenes de material registradas en el repositorio que cumplan los criterios de consulta,
* **Cuando** el usuario autorizado solicita la extracción del reporte,
* **Entonces** el sistema emite el archivo `detalle_po_material.csv` vacío o cerrado de forma segura sin interrumpir el servicio ni generar errores de ejecución no controlados.
