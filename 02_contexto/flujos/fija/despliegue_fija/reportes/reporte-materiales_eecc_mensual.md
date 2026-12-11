---
flow_id: "FL-FIJ-RT-REPXECCMATSAPPO"
name: "Reporte Resumen EECC SAP Materiales PO"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-REP-EECC-MAT-01"
    - "HU-FIJ-REP-EECC-MAT-02"
    - "HU-FIJ-REP-EECC-MAT-03"
legacy_trace:
  route: "repxEECCMatSapPO"
  permission_db_id: 339
  controller: "cf_reportes_v/C_reporte_eecc_proy_mat_sap_po.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repxEECCMatSapPO.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-REP-004"
  - "RN-FIJ-REP-005"
  - "RN-FIJ-REP-006"
---

# Reporte Resumen EECC SAP Materiales PO (`repxEECCMatSapPO`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPXECCMATSAPPO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_reportes_v/C_reporte_eecc_proy_mat_sap_po.php`  
> **Permiso ID:** `339` (`Reporte MAT EECC Mensual`, Permiso Padre: `239` - `Reportes`, Módulo: `2` - `Paquetizado`) | **Ruta:** `repxEECCMatSapPO`  
> **Endpoints Hermanos:** `procesarExcelPEPs2` (carga masiva de PEPs), `getReportexEECCSapMatPO` (filtrar y renderizar grilla evolutiva), `getExcelRepxEECCSapMatPO` (exportación de detalle en formato CSV según origen 1, 2 o 3)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-REP-EECC-MAT-01`, `HU-FIJ-REP-EECC-MAT-02`, `HU-FIJ-REP-EECC-MAT-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-REP-004`, `RN-FIJ-REP-005`, `RN-FIJ-REP-006`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer a la Gerencia de Control de Gestión, Gestores de Red Fija y Empresas Colaboradoras (EECC) una consola analítica de auditoría y conciliación financiera para fiscalizar la evolución del saldo pendiente de contabilización de materiales en SAP asociados a Órdenes de Pedido (PO) y Vales de Reserva.

El módulo permite:
1. Ingestar masivamente un archivo de hoja de cálculo con elementos PEP (código alfanumérico estricto de 20 caracteres) para delimitar el universo de análisis sobre la tabla temporal `listado_pep_reporte_2` y registrar la trazabilidad transaccional en `log_carga_listado_pep`.
2. Proyectar una grilla analítica dinámica (`#tableReporte`) estructurada por Empresa Colaboradora y Proyecto macro, contrastando los saldos acumulados de ejercicios fiscales históricos cerrados (2019, 2020 y 2021) frente a la evolución mes a mes del ejercicio fiscal anual (con visibilidad adaptativa de Enero hasta el mes calendario actual) y sus totales consolidados.
3. Exportar el detalle operacional de materiales valorizados en formato delimitado CSV mediante tres modalidades de extracción técnica según el parámetro de origen (`origen = 1`, `origen = 2` o `origen = 3`), permitiendo auditar ítems, cantidades solicitadas, cantidades retiradas, saldo pendiente por contabilizar y devoluciones pendientes.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | GESTOR VIP (Perfil: 10) | GESTOR B2B (Perfil: 83) | EMPRESA COLABORADORA (Perfil: 5) | ADMINISTRADOR (Perfil: 4) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Validación RBAC (Permiso 339)** | **A / R** | **A / R** | R | **A** | **S** |
| **2. Carga Masiva e Ingesta de Elementos PEP (`procesarExcelPEPs2`)** | **A / R** | R | R | **A** | **S** |
| **3. Consulta y Despliegue de Grilla Dinámica Evolutiva (`getReportexEECCSapMatPO`)** | **A / R** | R | R | **A** | **S** |
| **4. Extracción de Detalle Operacional CSV por Origen 1, 2 o 3 (`getExcelRepxEECCSapMatPO`)** | **A / R** | R | R | **A** | **S** |

*Convenciones RACI:* **R:** Responsable de la Ejecución; **A:** Aprobador / Rendición de Cuentas; **C:** Consultado; **I:** Informado; **S:** Soporte Operativo del Sistema.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Acceso
1. El usuario debe contar con una sesión activa en la plataforma (`RN-GLO-002`) con variables de sesión válidas (`idPersonaSession`, `usernameSession`, `descPerfilSession`).
2. El perfil del usuario debe poseer el Permiso DB `339` (`Reporte MAT EECC Mensual`), dependiente del menú padre `239` (`Reportes`) en el módulo paquetizado (`2`). Perfiles autorizados en catálogo SSOT:
   - **ADMINISTRADOR** (Perfil ID: `4`)
   - **EECC** (Perfil ID: `5`)
   - **GESTOR VIP** (Perfil ID: `10`)
   - **EECC DUO** (Perfil ID: `17`)
   - **CAP** (Perfil ID: `45`)
   - **GESTOR B2B** (Perfil ID: `83`)
   - **SOPORTE** (Perfil ID: `101`)
3. Conexión de lectura operativa con las entidades: `listado_pep_reporte_2`, `log_carga_listado_pep`, `planobra_po`, `log_planobra_po`, `materiales_fija_sap`, `material`, `central` y `pqt_central`.
4. El operador debe cargar previamente un archivo de hoja de cálculo en formato `.xlsx` con elementos PEP válidos de 20 caracteres (`RN-FIJ-REP-004`). Sin dicha ingesta previa, las opciones de filtrado y exportación permanecen bloqueadas (`RN-FIJ-REP-005`).

### 2.2 Catálogos de Dominio Aplicables

#### Catálogo de Modalidades de Extracción de Detalle (Parámetro de Origen)
| Código Valor | Denominación Operativa | Capacidad de Extracción Backend | Alcance de Auditoría |
|:---:|:---|:---|:---|
| `1` | `Descargar Detalle General` | Generación de Detalle Completo de Materiales | Extracción consolidada completa de materiales asociados a las PO del universo PEP ingestado. |
| `2` | `Descargar Detalle 281` | Extracción Especializada Tipología 281 | Extracción especializada de balance de materiales para cuentas y partidas bajo tipología 281. |
| `3` | `Descargar Detalle 282` | Extracción Especializada Tipología 282 | Extracción especializada de balance de materiales para cuentas y partidas bajo tipología 282. |

#### Catálogo de Empresas Colaboradoras (EECC) Evaluadas
| Empresa Colaboradora | Código Homologado | Ámbito Operativo Principal |
|:---|:---:|:---|
| `CAM PERU S.A.` | `CAM` | Red Fija Lima y Provincias |
| `COBRA PERU S.A.` | `COBRA` | Despliegue de Infraestructura y Mantenimiento |
| `COMFICA DEL PERU S.A.C.` | `COMFICA` | Despliegue de Red Fija y Conectividad |
| `DOMINION PERU S.A.C.` | `DOMINION` | Planta Externa y Planta Interna |
| `EZENTIS PERU S.A.C.` | `EZENTIS` | Operaciones de Red Fija y Mantenimiento |
| `LARI CONTRATISTAS S.A.C.` | `LARI` | Proyectos de Expansión Fija |
| `LITEYCA PERU S.A.C.` | `LITEYCA` | Obras Civiles y Redes de Telecomunicaciones |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga Inicial de la Consola
1. **Navegación e Inicialización:** El operador accede a la ruta `repxEECCMatSapPO`. El backend valida sesión y permisos en árbol.
2. **Consulta de Último Log de Carga:** Mediante la consulta al modelo de auditoría de cargas (`flg_listado_pep = 2`), se recupera la fecha y hora de la última carga masiva registrada en el sistema.
   - Si no existen cargas previas, la etiqueta `#tituLogReporte` despliega `"Reporte sin archivo subido..."`.
   - Si existe una carga previa, despliega `"Reporte actualizado al [fecha_registro]"`.
3. **Inicialización de Grilla:** Se genera el encabezado HTML dinámico `#tableReporte` mediante `makeHTLMTablaConsulta('')` y se renderiza la vista `v_reporte_eecc_proy_mat_sap_po.php`.

### 3.2 Ingesta Masiva de Archivo de Elementos PEP
1. **Selección del Archivo:** En el control `#archivo`, el usuario selecciona un archivo local de formato `.xlsx`.
2. **Procesamiento de Carga:** El usuario acciona el botón `"Procesar Data"` (`#btnProcesar`), invocando `procesarExcelPEPs2`.
3. **Validaciones Previas:**
   - Se valida el tipo MIME (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`, `application/vnd.ms-excel`, etc.) y la extensión obligatoria `.xlsx`.
   - Se asegura la existencia del directorio de almacenamiento temporal `./uploads/archivo_listado_pep/`.
   - Se genera un nombre único para el archivo incorporando la marca temporal: `[nombre]_[YYYYMMDDHHIISS]_.xlsx`.
4. **Lectura e Inserción de Elementos PEP:**
   - La librería procesa la primera columna de la hoja.
   - Se valida que cada registro cumpla longitud estricta de 20 caracteres sin espacios en blanco (`RN-FIJ-REP-004`).
   - Se eliminan duplicados en memoria y se inserta el lote depurado en la tabla `listado_pep_reporte_2` mediante inserción masiva por lotes.
5. **Registro de Trazabilidad:** Se registra la transacción en `log_carga_listado_pep` con el usuario, fecha actual y ruta `repxEECCMatSapPO`.
6. **Actualización de Estado en Pantalla:** El sistema retorna el arreglo de PEPs cargados, actualiza `#tituLogReporte` con la nueva fecha de corte y emite notificación de éxito: `"Se cargo correctamente el archivo y la tabla!!"`.

### 3.3 Visualización y Despliegue de la Grilla Dinámica Evolutiva
1. **Acción de Consulta:** El usuario pulsa el botón `"Mostrar Reporte"` (`#btnBuscar`), disparando la petición AJAX hacia `getReportexEECCSapMatPO`.
2. **Verificación de Insumos:** El sistema comprueba mediante el conteo del universo temporal que existan registros activos en `listado_pep_reporte_2`. Si el conteo es cero, interrumpe el flujo y arroja excepción de control (`RN-FIJ-REP-005`).
3. **Construcción Dinámica de la Grilla Mensual:**
   - Se evalúa el mes calendario en curso ($M_{\text{actual}} = \text{intval}(\text{date}("m"))$).
   - La cabecera genera dinámicamente columnas para los totales históricos (`TOTAL 2019`, `TOTAL 2020`, `TOTAL 2021`) y el ejercicio anual actual desagregado de Enero hasta el mes actual, ocultando mediante estilo los meses futuros (`RN-FIJ-REP-006`).
   - Por cada Empresa Colaboradora y Proyecto macro, se calculan las sumatorias horizontales:
     $$\text{Total Meses} = \sum_{m=1}^{12} \text{Monto}_m$$
     $$\text{Total General Anual} = \text{Total Meses} + \text{Año}_{2019} + \text{Año}_{2020} + \text{Año}_{2021}$$
   - Se inyecta una fila final `TOTAL GENERAL` con las sumatorias verticales de todos los ejercicios y meses transcurridos.
4. **Despliegue en Vista:** La tabla resultante se inserta en el contenedor `#contTabla`.

### 3.4 Exportación de Detalle en Formato Delimitado CSV
1. **Disparo de Descarga:** El usuario selecciona cualquiera de los tres botones de exportación disponibles:
   - `"Descargar Detalle"` (`#btnExcel`, atributo `data-origen="1"`).
   - `"Descargar Detalle 281"` (`#btnExcel281`, atributo `data-origen="2"`).
   - `"Descargar Detalle 282"` (`#btnExcel282`, atributo `data-origen="3"`).
2. **Validación de Datos Previos:** Se verifica que `countListadoPEPReporte2() > 0`. Si no hay datos, se bloquea la exportación.
3. **Compilación de Registros:** Según el origen enviado, el backend invoca el método correspondiente del modelo:
   - `origen = 1` $\rightarrow$ `generarExcelDetRepEECCMATPO()`
   - `origen = 2` $\rightarrow$ `getRepMatEECC281()`
   - `origen = 3` $\rightarrow$ `getRepMatEECC282()`
4. **Estructuración Tabular:** Se genera en memoria el flujo CSV delimitado por tabuladores (`\t`) con exactamente 17 columnas de negocio.
5. **Descarga en Cliente:** El archivo se codifica en Base64 (`data:application/csv;base64,...`) y se fuerza la descarga en el navegador con el nombre `resumen_x_eecc.csv`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SubIngesta["Fase 1: Ingesta Masiva de Elementos PEP"]
        A["🟢 Inicio: Ingreso a Consola Resumen EECC SAP PO"] --> B["Verificar Sesión y Permiso de Acceso (Permiso 339)"]
        B --> C["Cargar Última Fecha de Procesamiento de Carga PEP"]
        C --> D["Seleccionar Archivo de Hoja de Cálculo (.xlsx)"]
        D --> E["Accionar Procesar Data"]
        E --> F{"¿Archivo posee Formato .xlsx y PEPs Válidos de 20 Caracteres?"}
        F -- "NO" --> G["Mostrar Notificación de Error y Cancelar Carga"]
        F -- "SÍ" --> H["Guardar Archivo en Repositorio Temporal y Cargar Lote PEP"]
        H --> I["Registrar Auditoría en Log de Carga y Actualizar Pantalla"]
    end

    subgraph SubAnalitica["Fase 2: Visualización de Grilla Dinámica Evolutiva"]
        I --> J{"¿Usuario acciona Mostrar Reporte o Exportar Detalle?"}
        J -- "Mostrar Reporte" --> K{"¿Existen Elementos PEP Registrados en el Sistema?"}
        K -- "NO" --> L["Mostrar Alerta: Debe cargar un archivo excel para generar el reporte"]
        K -- "SÍ" --> M["Consultar Saldos Históricos y Mensuales por Contrata y Proyecto"]
        M --> N["Construir Grilla Dinámica Ocultando Meses Posteriores al Mes Actual"]
        N --> O["Desplegar Matriz de Saldos con Fila de Totales Generales"]
    end

    subgraph SubDescarga["Fase 3: Exportación de Balances de Materiales CSV"]
        J -- "Descargar Detalle (Origen 1, 2 o 3)" --> P{"¿Existen Elementos PEP Registrados en el Sistema?"}
        P -- "NO" --> L
        P -- "SÍ" --> Q["Ejecutar Extracción según Origen (Detalle General, 281 o 282)"]
        Q --> R["Estructurar Archivo CSV Delimitado con 17 Columnas de Negocio"]
        R --> S["Codificar Archivo en Base64 y Disparar Descarga en Navegador"]
        S --> Z["🔴 Fin del Proceso: Archivo resumen_x_eecc.csv Descargado"]
        O --> Z
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Control / EECC
    participant UI as Consola Web (v_reporte_eecc_proy_mat_sap_po)
    participant Ctrl as Controlador (C_reporte_eecc_proy_mat_sap_po)
    participant Model as Modelo (m_consulta)
    participant DB as Base de Datos (Red Fija)

    Operador->>UI: Acceder a ruta repxEECCMatSapPO
    UI->>Ctrl: Iniciar vista y validar permisos RBAC
    Ctrl->>Model: Consultar último log de carga PEP
    Model->>DB: Extraer fecha_registro de log_carga_listado_pep
    DB-->>Model: Registro de última carga
    Model-->>Ctrl: Fecha de corte
    Ctrl-->>UI: Renderizar vista con fecha y controles

    alt Ingesta Masiva de Elementos PEP
        Operador->>UI: Adjuntar archivo .xlsx y pulsar "Procesar Data"
        UI->>Ctrl: Enviar archivo binario (procesarExcelPEPs2)
        Ctrl->>Ctrl: Validar extensión, tamaño y estructura de 20 caracteres PEP
        Ctrl->>Model: Insertar registros en listado_pep_reporte_2
        Model->>DB: Inserción masiva de elementos PEP
        DB-->>Model: Confirmación de guardado
        Ctrl->>Model: Registrar trazabilidad en log_carga_listado_pep
        Model->>DB: Insertar registro de auditoría
        DB-->>Model: Registro exitoso
        Ctrl-->>UI: Retornar lista de PEPs y fecha actualizada
        UI-->>Operador: Notificación: Se cargó correctamente el archivo
    else Visualización de Grilla Dinámica Evolutiva
        Operador->>UI: Pulsar botón "Mostrar Reporte"
        UI->>Ctrl: Solicitar grilla analítica (getReportexEECCSapMatPO)
        Ctrl->>Model: Validar existencia de datos en listado_pep_reporte_2
        Model->>DB: Conteo de PEPs activos
        DB-->>Model: Total de registros
        Ctrl->>Model: Obtener consolidado por EECC y Proyecto
        Model->>DB: Ejecutar agregación por histórico y meses
        DB-->>Model: Dataset analítico
        Ctrl->>Ctrl: Generar HTML dinámico adaptado al mes calendario actual
        Ctrl-->>UI: Respuesta JSON con tabla dinámica
        UI-->>Operador: Desplegar grilla de saldos con totales generales
    else Exportación de Detalle en Formato Delimitado CSV
        Operador->>UI: Pulsar "Descargar Detalle" (Origen 1, 2 o 3)
        UI->>Ctrl: Solicitar extracción (getExcelRepxEECCSapMatPO)
        Ctrl->>Model: Consultar registros detallados según origen
        Model->>DB: Extraer ítems, POs, vales de reserva y cantidades
        DB-->>Model: Detalle de materiales y valorizaciones
        Ctrl->>Ctrl: Estructurar buffer CSV con 17 columnas de negocio
        Ctrl-->>UI: Respuesta JSON con contenido codificado en Base64
        UI-->>Operador: Descarga automática del archivo resumen_x_eecc.csv
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles de Formulario y Acciones
| Selector `#id` | Tipo de Control HTML | Etiqueta / Nombre Visible | Evento Disparado | Función Operativa / Destino Backend |
|---|:---:|---|---|---|
| `#archivo` | `<input type="file">` | Seleccione el archivo de texto a cargar | Selección de archivo | Selector para carga de hoja de cálculo en formato `.xlsx`. |
| `#btnProcesar` | `<button>` | Procesar Data | `onclick="procesarData()"` | Carga asíncrona hacia `procesarExcelPEPs2` con archivo adjunto. |
| `#btnBuscar` | `<button>` | Mostrar Reporte | `onclick="filtrarTabla()"` | Consulta hacia `getReportexEECCSapMatPO` y renderizado de `#contTabla`. |
| `#btnExcel` | `<button>` | Descargar Detalle | `onclick="generarExcel(this)"` | Exportación CSV hacia `getExcelRepxEECCSapMatPO` con `data-origen="1"`. |
| `#btnExcel281` | `<button>` | Descargar Detalle 281 | `onclick="generarExcel(this)"` | Exportación CSV hacia `getExcelRepxEECCSapMatPO` con `data-origen="2"`. |
| `#btnExcel282` | `<button>` | Descargar Detalle 282 | `onclick="generarExcel(this)"` | Exportación CSV hacia `getExcelRepxEECCSapMatPO` con `data-origen="3"`. |
| `#tituLogReporte` | `<h5>` | Título de Estado de Carga | Visualización de texto | Despliega la marca de tiempo de la última carga masiva de PEPs. |
| `#contTabla` | `<div>` | Contenedor de Tabla Dinámica | Renderizado HTML | Contenedor de la grilla analítica `#tableReporte`. |
| `#loadGif1` | `<img>` | Indicador de Carga | Visualización condicional | Indicador visual de espera durante las peticiones asíncronas. |

### 5.2 Estructura de la Grilla Dinámica Analítica (`#tableReporte`)
La grilla se construye dinámicamente en el backend con una cabecera jerárquica de 3 niveles:

| Nivel de Cabecera | Columnas Desplegadas | Comportamiento y Reglas de Negocio |
|---|---|---|
| **Agrupador Superior** | `SUMA PDTE DE CONTABILIZAR` (colspan 3), `AÑO - MES` (colspan dinámico) | Agrupación global del balance pendiente de contabilización. |
| **Agrupador Intermedio** | `TOTAL 2019`, `TOTAL 2020`, `TOTAL 2021`, `2022` (con subcolumnas mensuales), `TOTAL 2022`, `TOTAL GENERAL` | Desglose por ejercicios fiscales históricos y ejercicio en curso. |
| **Detalle de Columnas** | `#`, `EMP. COLABORADORA`, `PROYECTO`, columnas de saldo por año, columnas mensuales `1` a `12`, `TOTAL MESES`, `TOTAL GENERAL` | Las columnas correspondientes a meses posteriores al mes calendario actual se configuran con estilo oculto (`display: none;`). |

### 5.3 Estructura de Campos Exportados (17 Columnas Oficiales en Archivo CSV)
Los tres botones de descarga (`origen = 1`, `origen = 2`, `origen = 3`) generan un archivo plano estructurado con exactamente 17 columnas de negocio delimitadas por tabuladores:

| Nº | Columna de Negocio | Descripción Operativa | Tipo de Dato | Ejemplo de Dato |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código identificador único de la obra en Plan de Obras | Alfanumérico (13) | `FI-10-1234567` |
| 2 | `ESTADOPLAN` | Denominación del estado operativo de la obra en el ciclo de vida | Texto | `EN OBRA` |
| 3 | `PROYECTO` | Denominación del macroproyecto de Red Fija | Texto | `AMPLIACION DE CAPACIDAD` |
| 4 | `EMPRESA COLABORADORA` | Razón social de la Empresa Colaboradora asignada | Texto | `CAM PERU S.A.` |
| 5 | `JEFATURA` | Jefatura zonal responsable de la gestión territorial | Texto | `LIMA METROPOLITANA` |
| 6 | `FECHA DE REGISTRO` | Fecha y hora en que se registró la orden en el sistema | Timestamp | `2024-05-10 14:30:00` |
| 7 | `PEP` | Código del elemento PEP presupuestal de 20 caracteres | Alfanumérico (20) | `P-12345678-01-02-03-04` |
| 8 | `CODIGO PO` | Código único de la Orden de Pedido de material | Alfanumérico (20) | `PO-2024-009871` |
| 9 | `ESTADO PO` | Estado de control y aprobación de la PO en el sistema | Texto | `APROBADA` |
| 10 | `VALE DE RESERVA` | Número del Vale de Reserva emitido en SAP | Alfanumérico | `VR-7821039` |
| 11 | `CODIGO MATERIAL` | Código del material en el catálogo de logística SAP | Alfanumérico (18) | `MAT-FO-00912` |
| 12 | `DESCRIPCION DE MATERIAL` | Nombre técnico y características del material | Texto | `CABLE FIBRA OPTICA 48 FO` |
| 13 | `CANTIDAD SOLICITADA` | Volumen total de material requerido en la Orden de Pedido | Numérico Decimal | `150.00` |
| 14 | `CANTIDAD RETIRADA` | Volumen de material efectivamente despachado desde almacén | Numérico Decimal | `120.00` |
| 15 | `CANTIDAD PDT A CONTABILIZAR` | Volumen de material retirado pendiente de conciliación en SAP | Numérico Decimal | `30.00` |
| 16 | `DEVOLUCION PDT A CONTABILIZAR` | Volumen de material devuelto pendiente de regularización SAP | Numérico Decimal | `0.00` |
| 17 | `PRECIO MATERIAL` | Costo unitario valorizado del material en Moneda Nacional | Numérico Decimal | `45.80` |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Intento de consulta de grilla sin haber cargado previamente archivo de PEPs | `MSG-FIJ-001` | `EXIT_ERROR` | Gestión de Red Fija / EECC | Interrupción de la consulta y alerta modal | "Debe cargar un archivo excel, para generar el reporte!!" |
| Intento de exportación de detalle CSV sin archivo de PEPs activo en sistema | `MSG-FIJ-002` | `EXIT_ERROR` | Gestión de Red Fija / EECC | Interrupción del volcado y alerta modal | "Debe cargar un archivo excel, para generar el reporte!!" |
| Carga de archivo con formato o extensión distinta de hoja de cálculo `.xlsx` | `MSG-FIJ-003` | `EXIT_ERROR` | Gestión de Red Fija / TI | Rechazo del archivo en validación previa | "Sólo puede subir archivos de tipo excel (xlsx)!!" |
| Archivo de hoja de cálculo no contiene elementos PEP válidos de 20 caracteres | `MSG-FIJ-004` | `EXIT_ERROR` | Gestión de Red Fija / Logística | Eliminación del archivo temporal y anulación de carga | "No se cargo el listado de PEPs y se eliminó el archivo cargado!!" |
| Sesión inactiva o credenciales de usuario caducadas | `MSG-FIJ-005` | `EXIT_ERROR` | Seguridad / Control de Acceso | Redirección forzosa al formulario de autenticación | "Su sesión ha expirado, ingrese nuevamente!!" |
| Error del sistema al crear carpeta de almacenamiento temporal en servidor | `MSG-FIJ-006` | `EXIT_ERROR` | Soporte Técnico / TI Infraestructura | Captura de fallo de sistema de archivos | "Hubo un error al crear la carpeta archivo_listado_pep!!" |
| Fallo en la subida física del archivo temporal al servidor | `MSG-FIJ-007` | `EXIT_ERROR` | Soporte Técnico / TI Infraestructura | Cancelación del guardado en disco | "No se pudo subir el archivo: [nombreArchivo]!!" |
| Acceso no autorizado por ausencia de Permiso DB 339 en el perfil del usuario | `MSG-FIJ-008` | `REDIRECT_LOGIN` | Seguridad / Gobernanza RBAC | Denegación de acceso y redirección a login | "Redirección a login por falta de permisos" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** Las órdenes y balances de materiales evaluados en el reporte corresponden a obras registradas formalmente en el ciclo de vida de Red Fija en estados donde se autoriza o concilia la reserva y retiro de insumos técnicos.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** Todo acceso a la consola y consumo de sus servicios analíticos exige validación activa de sesión (`usernameSession`, `idPersonaSession`) y autorización por árbol de permisos (Permiso DB `339` dependiente del agrupador padre `239`).
* **RN-FIJ-REP-004 (Estructura y Validación Estricta de Elementos PEP):** Todo elemento PEP procesado en la carga masiva debe contar con una longitud exacta de 20 caracteres alfanuméricos. Se desestiman automáticamente registros vacíos, incompletos o con caracteres en blanco, asegurando que la tabla `listado_pep_reporte_2` contenga únicamente elementos PEP formalmente homologados con SAP.
* **RN-FIJ-REP-005 (Condición Obligatoria de Poblado de Universo de PEPs):** Para proceder con la renderización de la grilla analítica o con la exportación de cualquier archivo detallado en hoja de cálculo, el conteo de elementos en `listado_pep_reporte_2` debe ser estrictamente mayor a cero (`countListadoPEPReporte2() > 0`). En caso contrario, se bloquea la operación para evitar volcados masivos no delimitados que degraden el rendimiento transaccional.
* **RN-FIJ-REP-006 (Proyección Temporal Adaptativa al Mes Calendario):** La construcción de la grilla mensual en pantalla adapta dinámicamente sus columnas visibles al mes calendario actual del sistema ($M_{\text{actual}}$). Las columnas correspondientes a mensualidades futuras dentro del mismo ejercicio fiscal se ocultan mediante estilos visuales (`display: none;`), computando en la sumatoria anual únicamente los períodos devengados y cerrados.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva y Depuración de Elementos PEP [HU-FIJ-REP-EECC-MAT-01]
* **Propósito Operativo:** Permitir la carga de un archivo de hoja de cálculo en formato `.xlsx` con elementos PEP para poblar el universo temporal de consulta y registrar la auditoría de carga.
* **Criterios de Entrada:** Selección obligatoria de un archivo válido con extensión `.xlsx` a través del control `#archivo` por un usuario autenticado con Permiso DB `339`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar tipo de contenido y extensión `.xlsx`.
  - Crear o comprobar el directorio temporal `./uploads/archivo_listado_pep/`.
  - Recorrer la primera columna descartando registros vacíos y validando que cada código tenga una longitud estricta de 20 caracteres (`RN-FIJ-REP-004`).
  - Filtrar duplicados e insertar el lote resultante en la tabla `listado_pep_reporte_2`.
  - Registrar el log de auditoría en `log_carga_listado_pep` con fecha, usuario y archivo procesado.
* **Resultado y Efecto de Negocio:** Poblado de la tabla de trabajo temporal, actualización de la etiqueta `#tituLogReporte` con la fecha de procesamiento y disponibilidad del conjunto de datos para consulta analítica.
* 📌 *Traza Legacy de Verificación:* Endpoint `procesarExcelPEPs2` (método `leerExcelPEP()`) en `controllers/cf_reportes_v/C_reporte_eecc_proy_mat_sap_po.php`.

#### Capacidad 2: Consulta y Despliegue de Matriz de Saldos Evolutivos por Contrata [HU-FIJ-REP-EECC-MAT-02]
* **Propósito Operativo:** Renderizar una grilla analítica interactiva que consolida los saldos pendientes de contabilización en SAP por Empresa Colaboradora y Proyecto macro a través del tiempo.
* **Criterios de Entrada:** Accionar el botón `"Mostrar Reporte"` con elementos PEP previamente cargados en `listado_pep_reporte_2`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar que existan elementos PEP cargados (`countListadoPEPReporte2() > 0`) bajo `RN-FIJ-REP-005`.
  - Consultar los saldos históricos de los ejercicios cerrados 2019, 2020 y 2021.
  - Consultar la distribución mensual de Enero a Diciembre del ejercicio anual en curso.
  - Aplicar `RN-FIJ-REP-006` para ocultar las columnas de meses posteriores al mes calendario actual.
  - Calcular sumatorias horizontales (`Total Meses` y `Total General Anual`) y totalizadores verticales por contrata.
  - Inyectar fila final de cierre con el gran total consolidado de la red.
* **Resultado y Efecto de Negocio:** Despliegue inmediato en `#contTabla` del tablero financiero de materiales para fiscalización presupuestal de las contratas.
* 📌 *Traza Legacy de Verificación:* Endpoint `getReportexEECCSapMatPO` (métodos `filtrarTabla()` y `makeHTLMTablaConsulta()`) en `controllers/cf_reportes_v/C_reporte_eecc_proy_mat_sap_po.php`.

#### Capacidad 3: Exportación de Balance de Materiales por Tipología en Archivo CSV [HU-FIJ-REP-EECC-MAT-03]
* **Propósito Operativo:** Generar y descargar el detalle individual de materiales de órdenes de pedido y vales de reserva en archivo plano delimitado bajo tres modalidades de origen (`origen = 1`, `origen = 2` o `origen = 3`).
* **Criterios de Entrada:** Pulsar los botones `"Descargar Detalle"`, `"Descargar Detalle 281"` o `"Descargar Detalle 282"` con universo de PEPs activo.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificar existencia de registros en `listado_pep_reporte_2`.
  - Invocar el método del modelo correspondiente según el parámetro `origen`:
    - `origen = 1`: `generarExcelDetRepEECCMATPO()`
    - `origen = 2`: `getRepMatEECC281()`
    - `origen = 3`: `getRepMatEECC282()`
  - Construir buffer CSV estructurado con exactamente 17 columnas de negocio delimitadas por tabuladores.
  - Codificar la salida en Base64 para entrega inmediata al navegador.
* **Resultado y Efecto de Negocio:** Descarga local del archivo `resumen_x_eecc.csv` para auditoría contable y conciliación de cantidades y precios de materiales.
* 📌 *Traza Legacy de Verificación:* Endpoint `getExcelRepxEECCSapMatPO` (método `getExcelReporte()`) en `controllers/cf_reportes_v/C_reporte_eecc_proy_mat_sap_po.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Conciliación Financiera SAP vs PlanObra:** Los saldos exportados permiten cuadrar los montos comprometidos en vales de reserva contra la facturación real emitida por las Empresas Colaboradoras.
2. **Control de Inventarios y Almacenes:** La identificación de cantidades retiradas pendientes de contabilización y devoluciones pendientes (`cant_pdt_contabilizar`, `devo_pdt_contabilizar`) previene mermas y desbalances en la custodia de materiales de Red Fija.
3. **Liquidación y Cierre de Órdenes de Pedido:** Facilita a los gestores de liquidación validar que no existan materiales pendientes de regularización antes de proceder con el cierre contable del Itemplan.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Exitosa de Archivo de Elementos PEP (Happy Path)
* **Dado que** un usuario con Permiso DB `339` accede a la ruta `repxEECCMatSapPO`,
* **Cuando** selecciona un archivo en formato `.xlsx` con elementos PEP de 20 caracteres y pulsa *"Procesar Data"*,
* **Entonces** el sistema valida el formato, inserta los registros depurados en `listado_pep_reporte_2`, guarda la auditoría en `log_carga_listado_pep`, actualiza la etiqueta `#tituLogReporte` con la fecha y hora de la transacción y muestra notificación de confirmación en pantalla.

#### Escenario 2: Bloqueo de Carga por Formato de Archivo No Válido
* **Dado que** el operador intenta cargar un archivo con extensión distinta de `.xlsx` (por ejemplo `.csv` o `.pdf`),
* **Cuando** pulsa el botón *"Procesar Data"*,
* **Entonces** el sistema detiene el procesamiento, no altera la base de datos y emite una alerta indicando el mensaje literal `"Sólo puede subir archivos de tipo excel (xlsx)!!"`.

#### Escenario 3: Generación Exitosa de Grilla Dinámica Evolutiva por Contrata
* **Dado que** existen elementos PEP activos registrados en el sistema,
* **Cuando** el usuario pulsa el botón *"Mostrar Reporte"*,
* **Entonces** el sistema consulta los saldos de los años 2019, 2020 y 2021 junto con los meses del ejercicio actual, oculta las columnas de meses posteriores al mes calendario en curso, calcula sumatorias horizontales y verticales y despliega la tabla `#tableReporte` con la fila de totales generales.

#### Escenario 4: Bloqueo de Consulta y Exportación por Ausencia de Archivo PEP
* **Dado que** no se ha cargado previamente ningún archivo de elementos PEP en la sesión (`countListadoPEPReporte2() == 0`),
* **Cuando** el usuario pulsa el botón *"Mostrar Reporte"* o cualquiera de los botones de descarga,
* **Entonces** el sistema interrumpe la ejecución y despliega una notificación de error con el mensaje literal `"Debe cargar un archivo excel, para generar el reporte!!"`.

#### Escenario 5: Exportación de Detalle de Materiales en Formato Delimitado CSV
* **Dado que** existen registros de PEPs cargados en el sistema,
* **Cuando** el usuario pulsa *"Descargar Detalle"* (`data-origen="1"`), *"Descargar Detalle 281"* (`data-origen="2"`) o *"Descargar Detalle 282"* (`data-origen="3"`),
* **Entonces** el sistema invoca el método correspondiente del repositorio, estructura el archivo plano con las 17 columnas de negocio delimitadas por tabulador y descarga automáticamente en el navegador el archivo `resumen_x_eecc.csv`.
