---
title: "Flujo de Proceso - Extractor Reporte Detallado de Licencias y Reembolsos"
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
    - "HU-FIJ-067"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/makeCSVDetalleLic"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Detallado de Licencias y Reembolsos (`/makeCSVDetalleLic`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_REEMBOLSO_LICENCIAS`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generarExcelDetalleLic`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (Método: `getReporteDetalladoLic`)  
> **Ruta Canónica:** `/makeCSVDetalleLic` | **Permiso DB Vinculado:** Extractor (`extrac`)  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-067` (Consola de Extracción, Filtros Multicriterio y Exportación Masiva de Métricas de Obra)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza las directrices funcionales, de gobernanza y de trazabilidad operacional para la extracción masiva y descarga del **Reporte Detallado de Licencias y Reembolsos de Red Fija** a través del endpoint `/makeCSVDetalleLic`.

El servicio consolida la trazabilidad integral de los permisos municipales, licencias de interferencia de vías y expedientes de impacto ambiental gestionados para las obras de infraestructura de Red Fija (`itemplan_estacion_licencia_det`), vinculando cada trámite con la obra matriz (`planobra`), la empresa colaboradora ejecutora (`empresacolab`), el estado operativo del plan (`estadoplan`), la entidad pública o municipal gestora (`entidad`), el comprobante de pago de reembolso tramitado ante Tesorería (`reembolso`), y el estado de la Solicitud y Orden de Compra de Reembolso emitida en SAP (`solicitud_orden_compra_reembolso`).

### 1.2 Alcance del Proceso
El alcance operacional comprende:
1. La consulta centralizada de los expedientes de licencias asociados a las estaciones de obra técnica autorizadas para gestión municipal.
2. El cruce relacional entre los registros de expedientes de licencias municipales y los comprobantes de reembolso y pago presentados por las empresas colaboradoras.
3. La conciliación del estado de validación técnica, preliquidación administrativa y liquidación definitiva del expediente de licencia.
4. El seguimiento del estado de emisión de vouchers, situación presupuestal asignada (`PEP1`), estado de atención de la orden de compra y código de certificación contable.
5. La generación dinámica y descarga en archivo estructurado delimitado por tabulaciones (`\t`) con codificación limpia UTF-8 y registro de evento en la bitácora institucional de seguimiento.

### 1.3 Matriz RACI Institucional

| Actividad Operativa / Fase | Gestor de Obra | Jefe de Obra EECC | Gestor de Licencias | Control Financiero / Tesorería | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Selección de Módulo y Solicitud de Extracción** | **A / R** | C | C | I | **S** |
| **2. Verificación de Permisos y Control de Sesión** | I | I | I | I | **A / R** |
| **3. Extracción de Licencias, Reembolsos y Órdenes SAP** | I | I | I | I | **A / R** |
| **4. Formateo de 35 Columnas y Transmisión del Archivo** | I | I | I | I | **A / R** |
| **5. Auditoría de Reembolsos y Registro en Bitácora** | **A** | I | **R** | C | **S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Gestor de Obra de Red Fija, responsable final por la conformidad técnica y presupuestal de los expedientes de licencias.
- **R (Responsible):** Gestor de Licencias y Operador analítico, encargados de tramitar, auditar y ejecutar la extracción de información.
- **C (Consulted):** Jefe de Obra EECC y Área de Tesorería, consultados para aclaraciones sobre comprobantes, liquidaciones o pagos municipales.
- **I (Informed):** Roles informados de los resultados de conciliación y avance de trámites ante entidades públicas.
- **S (Support):** Servicio automatizado del backend HubLean que ejecuta la consulta, genera el archivo plano y persiste el registro de auditoría.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Requisitos de Sesión
1. **Autenticación Válida:** El usuario debe contar con una sesión activa y autenticada en la plataforma HubLean / PlanObra 2.0 mediante un token corporativo vigente (`RN-GLO-001`, `RN-GLO-002`).
2. **Rol y Permisos Autorizados:** El operador debe tener asignado el perfil organizativo con permiso para el módulo de Extractor de Datos (`extrac`, Permiso de Seguridad 28).
3. **Existencia de Obras con Detalle de Licencias:** Deben existir expedientes registrados en el sistema vinculados a obras de Red Fija con detalle en `itemplan_estacion_licencia_det` vinculadas a un Itemplan activo (`RN-FIJ-001`).
4. **Filtros de Exclusión Operativa:** La consulta extrae expedientes de obras que no se encuentren en estados preliminares o cancelados (`idEstadoPlan NOT IN (1, 2, 8)`), acotando la extracción a estaciones que gestionan permisos de infraestructura.

### 2.2 Roles Autorizados y Perfiles Organizativos
Conforme a la matriz institucional de privilegios de acceso al módulo extractor, los perfiles autorizados corresponden a:
- **Gestor de Obra:** Responsable de la supervisión técnica y aprobación de expedientes de Planta Externa.
- **Jefe de Obra EECC:** Responsable de la contratista encargado de ingresar evidencias y comprobantes de pago de derechos de vía.
- **Validador de Paquetizados y Licencias:** Responsable de revisar el sustento legal y comprobantes de pago emitidos por municipalidades.
- **Gestor de Control Presupuestal y Reembolsos:** Responsable financiero de conciliar los gastos devengados con las órdenes de compra emitidas en SAP.

### 2.3 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción evalúa y traduce semánticamente los estados operativos de las obras de Red Fija:

| ID Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Registro preliminar de viabilidad técnica (excluido de la extracción de licencias). |
| 02 | `Diseño` | Dimensionamiento e ingeniería técnica (excluido de la extracción de licencias). |
| 03 | `En Obra` | Obra civil y tendido de cableado activo en vía pública con licencia vigente. |
| 04 | `Terminado` | Conclusión física de trabajos y desmontaje de campamento de obra. |
| 05 | `Cerrado` | Liquidación contable, financiera y técnica concluida integralmente. |
| 06 | `Cancelado` | Obra anulada sin ejecución de actividades ni devengo presupuestal. |
| 07 | `Diseño Ejecutado` | Expediente técnico de ingeniería aprobado por supervisión. |
| 08 | `Pre Registro` | Obra en etapa preliminar de formulación (excluida de la extracción de licencias). |
| 09 | `Pre Liquidado` | Obra con verificación en campo aprobada, en proceso de liquidación de permisos. |
| 10 | `Trunco` | Obra suspendida o paralizada por factores municipales o interferencias externas. |
| 11 | `Diseño Parcial` | Formulación parcial de entregables técnicos de diseño. |
| 19 | `En Licencia` | Tramitación activa de permisos de interferencia de vía ante municipios distritales. |
| 20 | `En Aprobación` | Evaluación técnica y económica del presupuesto ante la empresa operadora. |
| 21 | `En Verificación` | Auditoría de campo e inspección de calidad y seguridad de obra. |
| 22 | `En Certificación` | Emisión y circuito de firma de actas de liquidación de obra. |
| 23 | `Certificado` | Certificación final aprobada y remitida para pago de contratista. |

### 2.4 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
El universo de licencias y permisos de vía se vincula a las estaciones técnicas de la infraestructura de Red Fija:

| ID Estación | Estación Técnica | Alcance y Especialidad Operativa |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería de planta externa, rutas de fibra y planimetría. |
| 02 | `COAXIAL` | Tendido, conectorización y acondicionamiento de red coaxial de acceso. |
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

### 3.1 Operativa del Proceso de Extracción Masiva
El proceso de generación y descarga opera bajo una modalidad única de extracción directa por procesamiento de archivo estructurado en disco y transmisión al cliente, estructurándose en las siguientes fases operativas:

1. **Fase 1 (Invocación y Control de Acceso):**
   - El operador interactúa con la opción `Det. Reem.` (Detalle de Reembolso de Licencias) en la consola unificada de extracción (`v_extractor.php`), la cual activa el envío del formulario oculto `formGenerarDetalleLic` dirigido a la ruta `/makeCSVDetalleLic`.
   - El servicio orquestador backend recibe la solicitud y verifica la sesión activa del usuario y los privilegios de acceso para la descarga de reportes analíticos de obra (`RN-GLO-001`, `RN-GLO-002`).

2. **Fase 2 (Consulta Consolidada al Repositorio de Datos):**
   - El servicio orquestador invoca el método `getReporteDetalladoLic()` del modelo de extracción.
   - La consulta realiza una agregación multicapa que integra:
     - Los datos de la obra (`planobra`), la contratista (`empresacolab`), la estación técnica (`estacion`), la entidad municipal (`entidad`) y el distrito geográfico (`distrito`).
     - Los datos del expediente de licencia (`itemplan_estacion_licencia_det`), evaluando el tipo de trámite (Comunicativa, Licencia o EIA), el estado de validación operativa (Gestionada, Concluida o Liquidada), el código de expediente de finalización y las fechas de vigencia.
     - La información financiera del comprobante de reembolso (`reembolso`), montos solicitados, marcas de preliquidación administrativa y validación de evidencias.
     - Los datos de la Solicitud y Orden de Compra de Reembolso (`itemplan_x_solicitud_oc_reembolso`, `solicitud_orden_compra_reembolso`), estado de atención de la orden de compra, elemento `PEP1` y número de certificación contable.

3. **Fase 3 (Construcción del Archivo Plano y Formateo Tabulado):**
   - Si la consulta retorna registros (`count > 0`), el servicio abre el archivo destino en la ruta configurada en el servidor en modo de escritura (`fopen(PATH_FILE_UPLOAD_DET_LIC, 'w')`).
   - Se escribe la cabecera oficial conteniendo exactamente las **35 columnas de negocio** delimitadas por el caracter de tabulación (`\t`):
     `ITEMPLAN \t ESTADO PLAN \t EE.CC. \t ESTACION \t ENTIDAD \t COD. EXPEDIENTE \t TIPO \t DISTRITO \t FECHA INICIO \t FECHA FIN \t USUARIO REG. LIC. \t FECHA REG. LIC. \t ESTADO LIC. \t ID VOUCHER. \t COMPROBANTE \t FECHA EMISION \t MONTO \t MONTO TDP \t FECHA REG. COMPRO. \t ESTADO COMPRO. \t VALIDA COMPROBANTE \t PRELIQUI. ADMINISTRATIVA \t COD. EXPE. FINALIZACION \t FECHA FINAL. \t USUARIO LIQ. FINA \t FEC. LIQUI. \t VALIDACION. REEMBOLSO \t COD. SOLICITUD REEMBOLSO \t ESTADO REEMBOLSO. \t ESTADO ATENCION OC. \t OC REEMBOLSO. \t ESTADO DE EMISION DEL VOUCHER. \t SITUACION PRESUPUESTAL DE EMISION DE VOUCHER. \t PEP1 \t CODIGO DE CERTIFICACION`
   - Se itera sobre cada registro del conjunto de datos aplicando decodificación de texto para normalizar caracteres especiales y eñes, escribiendo las filas formateadas en el archivo físico.
   - Se cierra el archivo mediante `fclose()`.

4. **Fase 4 (Transmisión al Navegador y Descarga Local):**
   - El controlador envía las cabeceras HTTP de respuesta: `Content-Type: text/csv` y `Content-Disposition: attachment; filename="detalle_lic.csv"`.
   - Se transmite el contenido completo del archivo estructurado hacia el navegador del operador mediante lectura de archivo (`readfile()`).

5. **Fase 5 (Registro de Bitácora de Auditoría Corporativa):**
   - Tras completar la transmisión, el servicio orquestador ejecuta el registro en la bitácora de seguimiento institucional (`logTrack`), consignando la clave de evento `'EXTRACTOR/DETALLE LIC'`, asociando el usuario autenticado, la fecha y hora de la descarga.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgrafo_Acceso [" 1. Solicitud y Validación de Acceso "]
        A(["Inicio: Solicitud de Reporte Detalle Licencias y Reembolsos"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Operador Autorizado?"}
        C -- "No" --> D["Rechazar Acceso y Redirigir a Pantalla de Autenticación"]
        D --> Z(["Fin del Proceso con Bloqueo"])
    end

    subgraph Subgrafo_Extraccion [" 2. Consulta y Cruce Multicapa de Licencias y Reembolsos "]
        C -- "Sí" --> E["Consultar Expedientes de Licencias, Comprobantes y Órdenes SAP"]
        E --> F{"¿Se Encontraron Registros?"}
        F -- "No" --> G["Notificar Ausencia de Datos en Repositorio"]
        G --> Z2(["Fin del Proceso sin Registros"])
    end

    subgraph Subgrafo_Generacion [" 3. Compilación de Archivo Plano Tabulado "]
        F -- "Sí" --> H["Abrir Archivo de Extracción en Servidor (detalle_lic.csv)"]
        H --> I["Escribir Cabecera Oficial de 35 Columnas Delimitadas por Tabulación"]
        I --> J["Iterar Conjunto de Expedientes con Normalización de Caracteres"]
        J --> K["Cerrar Descriptor de Archivo en Almacenamiento Local"]
    end

    subgraph Subgrafo_Descarga_Auditoria [" 4. Transmisión al Cliente y Trazabilidad "]
        K --> L["Configurar Encabezados HTTP (Content-Type: text/csv)"]
        L --> M["Transmitir Contenido del Archivo hacia la Consola del Usuario"]
        M --> N["Registrar Evento de Auditoría Corporativa ('EXTRACTOR/DETALLE LIC')"]
        N --> OK(["Fin del Proceso: Descarga Completada por el Operador"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor de Licencias
    participant Consola as Consola Web de Extractor
    participant Orquestador as Servicio Orquestador de Extracción
    participant Repositorio as Repositorio Central de Datos
    participant Almacenamiento as Almacenamiento Local de Archivos
    participant Auditoria as Servicio Central de Auditoría

    Operador->>Consola: 1. Solicita descarga de detalle de reembolsos y licencias (makeCSVDetalleLic)
    Consola->>Orquestador: 2. Transmite petición mediante formulario seguro
    Note over Orquestador: Valida sesión corporativa y permisos del operador
    
    Orquestador->>Repositorio: 3. Ejecuta consulta consolidada de licencias, comprobantes y órdenes SAP
    Repositorio-->>Orquestador: 4. Retorna conjunto de expedientes de licencias de obra
    
    alt Conjunto de datos con registros (count > 0)
        Orquestador->>Almacenamiento: 5. Crea y abre archivo estructurado (detalle_lic.csv)
        Orquestador->>Almacenamiento: 6. Escribe cabecera de 35 columnas con delimitador tabulación
        loop Formateo por cada expediente
            Orquestador->>Almacenamiento: 7. Escribe fila estructurada con limpieza de caracteres
        end
        Orquestador->>Almacenamiento: 8. Cierra archivo en disco
        Orquestador->>Consola: 9. Transmite cabeceras HTTP y contenido de archivo para descarga
        Orquestador->>Auditoria: 10. Registra evento formal (EXTRACTOR/DETALLE LIC)
        Consola-->>Operador: 11. Descarga completada exitosamente en el equipo local
    else Conjunto de datos vacío
        Orquestador-->>Consola: 12. Notifica mensaje: 'No se han encontrado registros'
        Consola-->>Operador: 13. Muestra alerta de consulta vacía
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio
La invocación al proceso de extracción de licencias se realiza desde la consola analítica institucional:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /makeCSVDetalleLic` | Endpoint URL | `POST` | Obligatorio | Invoca la generación del archivo consolidado `detalle_lic.csv`. |
| `Sesión Corporativa` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida la identidad y privilegios del usuario en el sistema (`RN-GLO-001`, `RN-GLO-002`). |
| `formGenerarDetalleLic` | Formulario Oculto | Interfaz Web | Obligatorio | Formulario HTML que transmite la petición de descarga al accionar el botón `Det. Reem.`. |

### 5.2 Estructura Estandarizada de Columnas Exportadas (35 Columnas Oficiales)
El archivo resultante (`detalle_lic.csv`) contiene exactamente las siguientes **35 columnas oficiales**, delimitadas por tabulaciones (`\t`), verificadas en el método del controlador backend:

| N° | Denominación en Cabecera | Identificador Físico de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 01 | `ITEMPLAN` | `row->itemPlan` | Alfanumérico (13) | Código único del proyecto o plan de obra en Red Fija (`RN-FIJ-001`). |
| 02 | `ESTADO PLAN` | `row->estadoPlanDesc` | Texto | Descripción del estado operativo actual de la obra. |
| 03 | `EE.CC.` | `row->empresaColabDesc` | Texto | Razón social de la Empresa Colaboradora responsable de la ejecución. |
| 04 | `ESTACION` | `row->estacionDesc` | Texto | Nombre de la estación técnica de Planta Externa vinculada a la obra. |
| 05 | `ENTIDAD` | `row->desc_entidad` | Texto | Nombre de la municipalidad distrital o entidad pública ante la cual se gestiona. |
| 06 | `COD. EXPEDIENTE` | `row->codigo_expediente` | Alfanumérico | Número correlativo del expediente municipal asignado al trámite. |
| 07 | `TIPO` | `row->tipo_lic` | Texto | Clasificación del trámite: `COMUNICATIVA`, `LICENCIA` o `EIA`. |
| 08 | `DISTRITO` | `row->distritoDesc` | Texto | Distrito geográfico donde se emplaza la infraestructura. |
| 09 | `FECHA INICIO` | `row->fecha_inicio` | Fecha (AAAA-MM-DD) | Fecha de inicio de vigencia de la autorización municipal concedida. |
| 10 | `FECHA FIN` | `row->fecha_fin` | Fecha (AAAA-MM-DD) | Fecha de término de vigencia de la autorización municipal de vía. |
| 11 | `USUARIO REG. LIC.` | `row->id_usuario_reg_lic` | Texto | Nombre del usuario responsable que ingresó el expediente de licencia. |
| 12 | `FECHA REG. LIC.` | `row->fecha_registro_lic` | Timestamp | Marca temporal de ingreso formal del expediente en el sistema. |
| 13 | `ESTADO LIC.` | `row->estado_lic` | Texto | Estado del expediente: `GESTIONADA`, `CONCLUIDA`, `LIQUIDADA` o `PENDIENTE`. |
| 14 | `ID VOUCHER.` | `row->iditemplan_estacion_licencia_det` | Numérico | Identificador correlativo único del detalle de licencia de la obra. |
| 15 | `COMPROBANTE` | `row->desc_reembolso` | Texto | Descripción o número del comprobante de pago emitido por la entidad pública. |
| 16 | `FECHA EMISION` | `row->fecha_emision` | Fecha | Fecha de emisión consignada en el comprobante de pago de derechos de vía. |
| 17 | `MONTO` | `row->monto` | Decimal | Importe dinerario devengado por el trámite de licencia ante la entidad pública. |
| 18 | `MONTO TDP` | `row->monto_fin_reembolso` | Decimal | Monto final autorizado por la empresa operadora para el reembolso a la EECC. |
| 19 | `FECHA REG. COMPRO.` | `row->fecha_registro_compro` | Fecha | Fecha en la cual se cargó el comprobante de pago al módulo de reembolso. |
| 20 | `ESTADO COMPRO.` | `row->estado_reembolso` | Texto | Estado de validación del comprobante: `GESTIONADA`, `CONCLUIDA` o `PENDIENTE`. |
| 21 | `VALIDA COMPROBANTE` | `row->check_validacion` | Caracter (`X` / `-`) | Indicador de visto bueno sobre la evidencia física del comprobante cargado. |
| 22 | `PRELIQUI. ADMINISTRATIVA` | `row->check_preliqui_admin` | Caracter (`X` / `-`) | Indicador de aprobación en la etapa de preliquidación administrativa. |
| 23 | `COD. EXPE. FINALIZACION` | `row->cod_expe_finalizacion` | Alfanumérico | Código del expediente de finalización y conformidad de obra municipal. |
| 24 | `FECHA FINAL.` | `row->fecha_final` | Fecha | Fecha en la que concluyeron los trabajos autorizados en la licencia. |
| 25 | `USUARIO LIQ. FINA` | `row->usuario_liqui_fina` | Texto | Nombre del evaluador que registró la liquidación final del expediente. |
| 26 | `FEC. LIQUI.` | `row->fecha_liquidacion` | Fecha | Fecha en la que se formalizó el cierre y liquidación del trámite municipal. |
| 27 | `VALIDACION. REEMBOLSO` | `row->valida_reembolso` | Texto | Estado de validación técnica de reembolso: `VALIDADO` o `NO VALIDADO`. |
| 28 | `COD. SOLICITUD REEMBOLSO` | `row->codigo_solicitud` | Alfanumérico | Código institucional de la solicitud de reembolso registrada en el sistema. |
| 29 | `ESTADO REEMBOLSO.` | `row->desc_estado_oc_reembolso` | Texto | Estado de la Solicitud de Orden de Compra de Reembolso en el circuito SAP. |
| 30 | `ESTADO ATENCION OC.` | `row->desc_estado_atencion` | Texto | Estado de tramitación y atención de la orden de compra ante Compras/SAP. |
| 31 | `OC REEMBOLSO.` | `row->orden_compra` | Alfanumérico | Número formal de la Orden de Compra de Reembolso generada en SAP. |
| 32 | `ESTADO DE EMISION DEL VOUCHER.` | `row->desc_estado_reembolso` | Texto | Estado del proceso de emisión de voucher para pago por algoritmo financiero. |
| 33 | `SITUACION PRESUPUESTAL DE EMISION DE VOUCHER.` | `row->situacion` | Texto | Situación presupuestal: `EN PROCESO`, `SIN PRESUPUESTO` o `CON PRESUPUESTO`. |
| 34 | `PEP1` | `row->pep1` | Alfanumérico | Código de imputación presupuestal del elemento PEP1 asignado a la obra. |
| 35 | `CODIGO DE CERTIFICACION` | `row->nro_certificacion` | Alfanumérico | Número formal de la certificación contable registrada en SAP para el pago. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida, expirada o inexistente en el entorno corporativo | `MSG-FIJ-001` | `AUTH_REQUIRED_ERR` | Seguridad Informática / Mesa de Ayuda | Interrumpe la invocación, cancela la descarga y redirige a la pantalla de inicio de sesión institucional. | "Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente." |
| Operador autenticado sin permisos asignados para el módulo de extractor | `MSG-FIJ-002` | `FORBIDDEN_ACCESS_ERR` | Gestión de Accesos e Identidades | Deniega la ejecución del servicio y muestra notificación de restricción de privilegios de usuario. | "No cuenta con los privilegios requeridos para descargar el reporte de licencias y reembolsos." |
| Falla imprevista en el repositorio de datos o interrupción durante la consulta | `MSG-FIJ-003` | `SYS_EXTRACTOR_FAIL` | Infraestructura / Arquitectura de Datos | Captura la anomalía, registra la traza de diagnóstico y entrega respuesta controlada al usuario. | "Error interno al procesar el reporte de licencias. Reintente en unos minutos." |
| Consulta consolidada sin registros existentes para el criterio solicitado | `MSG-FIJ-004` | `NO_DATA_RECORDS_WARN` | Operaciones de Planta Externa | Cancela la generación del archivo y emite el mensaje literal informativo en la respuesta del servicio. | "No se han encontrado registros" |
| Falla de escritura o permisos en el almacenamiento local del servidor | `MSG-FIJ-005` | `FILE_IO_WRITE_ERR` | Infraestructura y Sistemas | Interrumpe la creación del archivo en disco y registra alerta crítica en bitácora de sistemas. | "No fue posible generar el archivo de reporte en el almacenamiento temporal." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
El acceso a la ruta `/makeCSVDetalleLic` está gobernado por el modelo corporativo de autorización:
- La validación de credenciales se efectúa contra el catálogo institucional de perfiles de usuario.
- Los privilegios operativos están alineados con los permisos de gestión de obras e informes analíticos (Permiso institucional Extractor `extrac`, ID 28).
- Si un usuario no acreditado intenta invocar el endpoint, la infraestructura de control intercepta y bloquea la solicitud antes de interactuar con la capa de datos (`RN-GLO-002`).

### 7.2 Auditoría y Trazabilidad Institucional
De conformidad con las normas corporativas de auditoría de información sensible:
- Cada ejecución completada registra un evento en la bitácora de seguimiento del sistema (`log_tracking`).
- El registro almacena el identificador del usuario, la fecha y hora exacta, la dirección IP de origen y la glosa formal de auditoría:  
  `'EXTRACTOR/DETALLE LIC'`
- Esta bitácora asegura la no repudiación y permite auditorías periódicas sobre la extracción masiva de expedientes municipales y montos de reembolso devengados.

### 7.3 Transaccionalidad y Resiliencia de Infraestructura
- **Operación de Solo Lectura:** El flujo de extracción opera exclusivamente sobre consultas de lectura analítica (`SELECT`), garantizando que la extracción no altere el estado operativo de los expedientes ni modifique los comprobantes de pago registrados.
- **Manejo Controlado de Almacenamiento:** El archivo estructurado se escribe en la ruta local designada antes de ser transferido al navegador del operador, asegurando integridad en la entrega de grandes volúmenes de datos sin pérdida de conexiones intermedias.
- **Aislamiento de Cargas:** La consulta sobre las tablas de licencias, comprobantes y órdenes SAP utiliza índices optimizados en base de datos para prevenir contención transaccional sobre las operaciones diarias de registro de obras.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte Detallado de Licencias y Reembolsos (HU-FIJ-067)
* **Propósito Operativo:** Proveer a los analistas de gestión de licencias, supervisores de obra y auditores de control presupuestal una herramienta automatizada que extraiga el universo consolidado de expedientes municipales, trámites de impacto ambiental, comprobantes de pago de derechos de vía y órdenes de compra de reembolso en SAP para auditar el cumplimiento regulatorio y la correcta liquidación de fondos devengados.
* **Criterios de Entrada:** Invocación del servicio `/makeCSVDetalleLic` mediante el envío del formulario seguro por parte de un usuario con sesión activa y privilegios operativos autorizados en el Módulo Extractor de Red Fija.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar la vigencia de la sesión y las facultades del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro los expedientes de licencias de obra de Red Fija vinculados a un Itemplan activo (`RN-FIJ-001`), excluyendo obras en fases preliminares o canceladas (`idEstadoPlan NOT IN (1, 2, 8)`).
  - Efectuar el cruce relacional con los comprobantes de pago tramitados ante Tesorería (`reembolso`), órdenes de compra en SAP (`solicitud_orden_compra_reembolso`) y elementos presupuestales PEP1 (`RN-FIJ-004`).
  - Evaluar la existencia de registros: si el conjunto es vacío, emitir la notificación formal `MSG-FIJ-004` (*"No se han encontrado registros"*); si existen datos, inicializar la escritura del archivo plano `detalle_lic.csv`.
  - Escribir la cabecera oficial conteniendo exactamente las 35 columnas de negocio con delimitador tabulación (`\t`) e iterar las tuplas normalizando caracteres especiales.
  - Transmitir el archivo mediante cabeceras binarias `Content-Type: text/csv` y registrar la marca de auditoría `'EXTRACTOR/DETALLE LIC'` en la bitácora institucional.
* **Resultado y Efecto de Negocio:** Generación y descarga directa en el equipo del usuario del archivo `detalle_lic.csv` con las 35 columnas estandarizadas de licencias, comprobantes, montos y órdenes SAP, acompañado del registro de auditoría persistido en el sistema.
* 📌 *Traza Legacy de Verificación:* Método `generarExcelDetalleLic()` en `controllers/cf_extractor/C_extractor.php`, consumiendo el método `getReporteDetalladoLic()` en `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos estructurados descargados a través de este extractor alimentan directamente diversos circuitos organizacionales:
1. **Auditoría de Cumplimiento Municipal y Evidencias de Vía:** Los inspectores de licencias utilizan el detalle para comprobar qué expedientes municipales cuentan con visto bueno de finalización y qué permisos distritales están próximos a vencer.
2. **Conciliación de Reembolsos y Control de Tesorería:** Permite a los supervisores de finanzas verificar que los comprobantes presentados por las empresas colaboradoras coincidan con las solicitudes de reembolso y órdenes de compra emitidas en SAP antes de autorizar nuevos desembolsos.
3. **Cierre Administrativo y Liquidación de Obra:** La finalización técnica de una obra requiere la verificación de que todos los expedientes de interferencia de vía se encuentren formalmente concluidos y liquidados sin deudas ni contingencias legales ante las municipalidades.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga exitosa del archivo de licencias y reembolsos (Happy Path)
- **Dado que** un Gestor de Licencias o Gestor de Obra con sesión activa y privilegios de extractor accede a la consola analítica institucional,
- **cuando** acciona el comando de descarga `Det. Reem.` hacia la ruta `/makeCSVDetalleLic`,
- **entonces** el sistema consulta los expedientes de licencias de obra, escribe el archivo `detalle_lic.csv` con las 35 columnas delimitadas por tabuladores,
- **y** transmite el archivo al cliente registrando el evento de auditoría `'EXTRACTOR/DETALLE LIC'` en la bitácora corporativa.

#### Escenario 2: Intento de extracción sin sesión válida o autenticación expirada (Excepción)
- **Dado que** un usuario intenta acceder a la ruta `/makeCSVDetalleLic` sin una sesión válida en el sistema corporativo,
- **cuando** el servicio orquestador recibe la petición de generación,
- **entonces** el sistema cancela inmediatamente la operación,
- **y** emite el mensaje de control formal `MSG-FIJ-001`: *"Su sesión ha expirado o no cuenta con credenciales válidas. Por favor inicie sesión nuevamente."*, redireccionando al inicio de sesión.

#### Escenario 3: Consulta de licencias sin registros disponibles en el repositorio (Control de Vacío)
- **Dado que** no existen expedientes de licencias que cumplan los criterios de selección de obras y fechas en el repositorio,
- **cuando** el operador solicita la extracción del reporte,
- **entonces** el sistema no genera ningún archivo en disco y emite la respuesta formal `MSG-FIJ-004`: *"No se han encontrado registros"*.
