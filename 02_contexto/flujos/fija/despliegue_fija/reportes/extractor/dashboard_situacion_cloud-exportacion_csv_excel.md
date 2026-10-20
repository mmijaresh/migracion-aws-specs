---
flow_id: "FL-FIJ-RT-DASHBOARD_EXPORTACION_CSV_EXCEL"
name: "Flujo Oficial de Sub-Proceso: Exportación Masiva CSV y Excel BI"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 410
route: "/getDetalleSituacionFijaCsv"
controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"
view: "vf_hublean_presupuestal/v_dashboard_situacion.php"
model: "mf_hublean_presupuestal/m_reporte_situacion_fija.php"
parent_flow: "FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-067"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Sub-Proceso: Exportación Masiva CSV y Excel BI

> **Identificador del Flujo:** `FL-FIJ-RT-DASHBOARD_EXPORTACION_CSV_EXCEL`  
> **Flujo Padre (Macro):** `FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD`  
> **Dominio de Negocio:** `fija` (Red Fija y Despliegue Móvil)  
> **Controlador Backend:** `cf_hublean_presupuestal/C_dashboard_situacion.php`  
> **Permiso ID:** `410` | **Rutas:** `/getDetalleSituacionFijaCsv`, `/getDetalleSituacionFija`, `/getDetalleSituacionMovilCsv`, `/getDetalleSituacionMovil`  
> **Estado:** `IN_REVIEW (100% Verificado 1:1 en Código Fuente obra2.0/application/)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Sub-proceso atómico disparado desde la interfaz frontend por las funciones JavaScript `descargarDetalleSituacionFijaCsv()`, `descargarDetalleSituacionFija()`, `descargarDetalleSituacionMovilCsv()` y `descargarDetalleSituacionMovil()`. Su objetivo es consultar el repositorio presupuestal de PlanObra y generar un flujo de datos estructurado en formato plano binario (.csv en Base64 o descarga directa de hoja .xlsx) que contiene la radiografía completa 1:1 de los proyectos, solicitudes, quiebres, órdenes de compra y partidas presupuestales de Red Fija y Móvil para consumo en herramientas BI (PowerBI, Excel).

### 1.2 Alcance
Aplica a los usuarios autorizados con Permiso DB `410` (Gestor de Obra, Jefe de Obra EECC, Validador PQT, Administrador Presupuestal) en el módulo HubLean Presupuestal.

---

## 2. Arquitectura e Interacción de Componentes

```mermaid
flowchart TD
    subgraph Swimlane_Usuario [" Consola de Usuario HubLean "]
        U1["🟢 Inicio: Clic en 'Detalle CSV' o 'Detalle XLSX'"] --> U2["Captura de Filtros (Gerencia, EECC, Presupuesto, Quiebres)"]
        U2 --> U3["Petición Asíncrona Servicio Backend a Servicio Orquestador"]
    end

    subgraph Swimlane_Backend [" Orquestador Presupuestal Backend "]
        U3 --> B1["Validación RBAC Permiso ID 410"]
        B1 --> B2["Invoca Obtención de Datos de Reporte"]
        B2 --> B3["Ejecuta Consulta a Repositorio Presupuestal"]
    end

    subgraph Swimlane_Salida [" Generación Binaria y Salida "]
        B3 --> S1["Construcción de Matriz de Encabezados (78 Columnas)"]
        S1 --> S2["Transformación UTF-8 y Codificación Binaria"]
        S2 --> S3["🔴 Fin: Descarga Automática de Archivo CSV"]
    end
```

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Usuario / Gestor Presupuestal
    actor JS as Cliente JS Frontend
    participant Ctrl as Servicio Orquestador Backend
    participant Mdl as Modelo Repositorio Presupuestal
    participant DB as Repositorio de Datos MySQL

    Gestor->>JS: Clic en botón "Detalle CSV"
    JS->>Ctrl: Solicitud Registrar Transacción de Negocio descarga CSV
    Ctrl->>Ctrl: Valida Permiso DB 410 y Sesión Activa
    Ctrl->>Mdl: Invocación de obtención de datos de reporte
    Mdl->>DB: Consulta SQL a tablas de planobra, expedientes y quiebres
    DB-->>Mdl: Retorna filas de obras con detalle presupuestal
    Mdl-->>Ctrl: Matriz de datos estructurados
    Ctrl->>Ctrl: Mapea claves a Encabezados Oficiales
    Ctrl->>Ctrl: Convierte a stream UTF-8 y codifica en Base64
    Ctrl-->>JS: Respuesta con datos del archivo binario
    JS-->>Gestor: Dispara descarga automática del archivo binario CSV
```

---

## 3. Estructura Detallada de Campos y Columnas Exportadas (CSV / Excel)

Conforme al código fuente físico del controlador `C_dashboard_situacion.php` (métodos `getDataSituacionFija` y `getDataSituacionDespliegue`), las exportaciones generan las siguientes matrices completas de columnas:

### 3.1 Estructura del Reporte CSV/Excel Red Fija (`getDataSituacionFija` - 78 Columnas Oficiales)

| N° | Encabezado CSV (`columnas`) | Campo Backend / Clave SQL | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `FASE` | `faseDesc` | Texto | Descripción de la Fase de despliegue de la obra. |
| 2 | `PLANTA` | `tipoPlantaDesc` | Texto | Tipo de Planta de Telecomunicaciones (Interna / Externa). |
| 3 | `PROMOTOR` | `promotor` | Texto | Promotor o entidad responsable del proyecto. |
| 4 | `GERENCIA` | `gerenciaDesc` | Texto | Gerencia corporativa a la que pertenece el presupuesto. |
| 5 | `CAPA` | `capa` | Texto | Capa de red de infraestructura. |
| 6 | `GESTOR` | `usuario_gestor` | Texto | Nombre de usuario del gestor asignado al Itemplan. |
| 7 | `PAQ` | `paquetizado` | Texto | Indicador si la obra pertenece a un paquete presupuestal. |
| 8 | `UIP` | `uip` | Texto | Unidad de Inversión / Presupuesto asignada. |
| 9 | `TERRITORIO` | `territorio` | Texto | Territorio geográfico de la obra. |
| 10 | `Sin Rest. Zona` | `fromZona` | Flag (0/1) | Indicador de exención de restricciones por zonificación. |
| 11 | `TIPO PRESUP` | `tipo_presupuesto` | Texto | Clasificación del Presupuesto (CAPEX / OPEX). |
| 12 | `FECHA CREACIÓN` | `fecha_creacion_fmt` | Fecha (DD/MM/YYYY) | Fecha oficial de registro del Itemplan en el sistema. |
| 13 | `IP MADRE` | `itemplan_m` | Texto (13 car.) | Código de Itemplan Madre (Proyecto principal). |
| 14 | `ITEMPLAN` | `itemplan` | Texto (13 car.) | Código único identificador de la obra en PlanObra. |
| 15 | `SITUACION` | `situacion` | Texto | Estado o situación presupuestal de la obra. |
| 16 | `ESTADO PLAN` | `estadoPlanDesc` | Texto | Estado operativo de la obra (En Aprobación, En Licencia, etc.). |
| 17 | `SUBEST TRUNCO` | `sub_estado_trunco` | Texto | Sub-estado explicativo cuando la obra está en estado Trunco. |
| 18 | `EST EXPEDIENTE` | `estado_expediente` | Texto | Estado de aprobación del expediente de diseño/obra. |
| 19 | `ESTADO FIRMA` | `estado_firma` | Texto | Estado del flujo de firmas de aprobación. |
| 20 | `GESTOR FIRMA` | `usuario_firma` | Texto | Usuario gestor asignado al flujo de firma. |
| 21 | `COD SOLICITUD` | `codigo_solicitud` | Texto | Código identificador de la última solicitud presupuestal. |
| 22 | `TIPO SOLICITUD` | `tipo_solicitud` | Texto | Tipo de solicitud (Creación, Edición Monto, Anulación OC). |
| 23 | `EST SOLICITUD` | `estado_solicitud` | Texto | Estado actual de la solicitud (Pendiente, Aprobada, Rechazada). |
| 24 | `FECHA SOLICITUD INICIAL` | `fecha_solicitud_inicial_fmt` | Fecha | Fecha de registro inicial de la primera solicitud. |
| 25 | `F.CREACION SOL` | `fecha_solicitud` | Fecha | Fecha de creación de la solicitud actual. |
| 26 | `F.ATENCION SOL` | `fecha_validacion_solicitud` | Fecha | Fecha en que la solicitud fue atendida o validada. |
| 27 | `DIAS SOL` | `dias` | Numérico | Número de días transcurridos desde el registro de la solicitud. |
| 28 | `RANGO SOL` | `rango` | Texto | Rango de días de antigüedad de la solicitud (0-15 días, >30 días). |
| 29 | `PROYECTO` | `proyectoDesc` | Texto | Descripción del Macro-Proyecto. |
| 30 | `SUBPROYECTO` | `subProyectoDesc` | Texto | Nombre del Subproyecto específico. |
| 31 | `CM` | `contratoMarco` | Texto | Código del Contrato Marco asociado. |
| 32 | `PROVEEDOR` | `empresaColabDesc` | Texto | Empresa Colaboradora / Contratista (EECC). |
| 33 | `PEP1` | `pep1` | Texto | Código Elemento PEP Nivel 1 de SAP. |
| 34 | `PEP2` | `pep2` | Texto | Código Elemento PEP Nivel 2 de SAP. |
| 35 | `OC` | `orden_compra_solicitud` | Texto | Número de Orden de Compra SAP generada. |
| 36 | `NOMBRE PROYECTO` | `nombreProyecto` | Texto | Nombre o descripción del cliente/sitio del proyecto. |
| 37 | `SISEGO` | `indicador` | Texto | Código identificador del proyecto en SISEGO. |
| 38 | `IMPORTE INICIAL` | `costo_inicial` | Decimal (2 dec.) | Monto presupuestado inicial (S/). |
| 39 | `IMPORTE FINAL` | `costo_solicitud` | Decimal (2 dec.) | Monto presupuestado final / actualizado (S/). |
| 40 | `NRO MATERIAL` | `nro_material_opex` | Texto | Código del material SAP para partidas OPEX. |
| 41 | `PRECIO` | `precio_opex` | Decimal (2 dec.) | Precio unitario del material OPEX. |
| 42 | `Q=COSTO/PRECIO` | `Q` | Decimal | Cantidad calculada de unidades (Costo / Precio). |
| 43 | `LINEA OPEX` | `linea_opex` | Texto | Línea presupuestal OPEX. |
| 44 | `CECO` | `ceco` | Texto | Centro de Costos SAP. |
| 45 | `CUENTA` | `cuenta` | Texto | Cuenta contable contabilidad SAP. |
| 46 | `AF` | `area_funcional` | Texto | Área Funcional asignada en SAP. |
| 47 | `DISPONIBLE` | `disponible` | Decimal | Presupuesto disponible en la bolsa asignada (S/). |
| 48 | `DISP PROYECTADO` | `disponible_proyectado` | Decimal | Presupuesto proyectado disponible (S/). |
| 49 | `REQUIERE` | `requiere` | Decimal | Monto presupuestal requerido adicional (S/). |
| 50 | `QUIEBRE` | `quiebres` | Texto | Estado o motivo de Quiebre de Obra registrado. |
| 51 | `USUARIO QUIEBRE` | `usuario_quiebre` | Texto | Usuario que declaró el quiebre. |
| 52 | `F.QUIEBRE` | `fecha_quiebre` | Fecha | Fecha exacta en que se registró el quiebre. |
| 53 | `MOTIVO` | `motivoQuiebre` | Texto | Descripción del motivo principal del quiebre. |
| 54 | `COMENTARIO` | `comentarioQuiebre` | Texto | Observaciones o comentarios detallados del quiebre. |
| 55 | `DIAS QUIEBRE` | `dias_quiebre` | Numérico | Días transcurridos en situación de quiebre. |
| 56 | `RANGO QUIEBRE` | `rango_quiebre` | Texto | Agrupación por rango de días en quiebre. |
| 57 | `CANT QUIEBRE` | `cant_quiebres` | Numérico | Contador total de quiebres sufridos por la obra. |
| 58 | `TIPI CODER` | `tipi_coder` | Texto | Tipificación Coder asignada para resolución. |
| 59 | `RESPONSABLE` | `responsable` | Texto | Actor o área responsable de destrabar el quiebre. |
| 60 | `RESP. MOTIVO` | `responsable_quiebre` | Texto | Responsable específico asignado al motivo del quiebre. |
| 61 | `F.Ult.Robot` | `fecha_ultima_robot_oc` | Fecha/Hora | Fecha y hora del último intento del Robot SAP. |
| 62 | `F.Rsp Robot` | `fechaRobot` | Fecha/Hora | Fecha de respuesta procesada por el Robot SAP. |
| 63 | `RspTA Robot` | `comentarioRobot` | Texto | Mensaje de éxito o error devuelto por la interfaz Robot SAP. |
| 64 | `NRO CERT` | `nro_certificacion` | Texto | Número de Hoja de Certificación SAP. |
| 65 | `F. LIQUIDACIÓN` | `fecha_liquidacion` | Fecha | Fecha de liquidación técnica de la obra. |
| 66 | `F. VALIDACIÓN` | `fecha_validacion` | Fecha | Fecha de validación por la supervisión. |
| 67 | `F. CERTIFICACIÓN` | `fecha_certificacion` | Fecha | Fecha de registro de certificación presupuestal. |
| 68 | `TIENE OC` | `tiene_oc` | Texto (SI/NO) | Indicador de si la obra cuenta con Orden de Compra liberada. |
| 69 | `TIENE SOL OC` | `tiene_sol_oc` | Texto (SI/NO) | Indicador de si existe solicitud de OC en trámite. |
| 70 | `F. TRUNCO` | `fecha_trunco_fmt` | Fecha | Fecha en que la obra pasó a estado Trunco. |
| 71 | `IMPORTE PO MO VALIDADO` | `costo_po_validado` | Decimal | Monto total validado de POs de Mano de Obra (S/). |
| 72 | `MesPrevEjecución` | `mes_previo_ejecucion` | Texto | Indicador de mes previo proyectado para ejecución. |
| 73 | `CLASE IP` | `clase_ip` | Texto | Clase o categoría operacional del Itemplan. |
| 74 | `F. ULT. CARGA EXP.` | `f_registro_exp` | Fecha | Fecha del último expediente cargado al sistema. |
| 75 | `TIPO RECHAZO EXP.` | `e_rechazo_exp` | Texto | Categoría o tipo de rechazo registrado en el expediente. |
| 76 | `F. RECHAZO EXP` | `f_rechazo_exp` | Fecha | Fecha en que se notificó el rechazo del expediente. |
| 77 | `USUARIO RECHAZO EXP.` | `u_rechazo_exp` | Texto | Usuario auditor que rechazó el expediente. |
| 78 | `MOTIVO RECHAZO EXP.` | `m_rechazo_exp` | Texto | Motivo o justificación del rechazo del expediente. |

---

### 3.2 Estructura del Reporte CSV/Excel Red Móvil (`getDataSituacionDespliegue` - 60 Columnas Oficiales)

| N° | Encabezado CSV (`columnas`) | Campo Backend / Clave SQL | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `FASE` | `faseDesc` | Texto | Descripción de la Fase de despliegue móvil. |
| 2 | `PROMOTOR` | `promotor` | Texto | Promotor del proyecto móvil. |
| 3 | `GERENCIA` | `gerencia` | Texto | Gerencia responsable del despliegue móvil. |
| 4 | `CAPA` | `tipoPlantaDesc` | Texto | Capa de red móvil / Tipo de infraestructura. |
| 5 | `GESTOR` | `usuario_gestor` | Texto | Gestor asignado a la obra móvil. |
| 6 | `TIPO PRESUP` | `tipo_presupuesto` | Texto | Presupuesto CAPEX / OPEX. |
| 7 | `F.CREACION IP` | `fecha_creacion_fmt` | Fecha | Fecha de creación del Itemplan Móvil. |
| 8 | `ITEMPLAN` | `itemplan` | Texto (13 car.) | Código único de la obra móvil. |
| 9 | `SITUACION` | `situacion` | Texto | Situación presupuestal. |
| 10 | `ESTADO PLAN` | `estado_plan` | Texto | Estado del plan de obra. |
| 11 | `ESTADO EVIDENCIA` | `estado_evidencia` | Texto | Estado de carga de evidencias de sitio. |
| 12 | `ESTADO FIRMA` | `estado_firma` | Texto | Estado del flujo de aprobación de firma. |
| 13 | `GESTOR FIRMA` | `usuario_firma` | Texto | Usuario gestor de firma. |
| 14 | `COD SOLICITUD` | `ult_codigo_solicitud` | Texto | Código de última solicitud registrada. |
| 15 | `TIPO SOLICITUD` | `ult_tipo_solicitud` | Texto | Tipo de la última solicitud. |
| 16 | `EST SOLICITUD` | `ult_estado_solicitud` | Texto | Estado de la última solicitud. |
| 17 | `FECHA SOLICITUD INICIAL` | `fecha_solicitud_inicial_fmt` | Fecha | Fecha de solicitud inicial. |
| 18 | `F.CREACION SOL` | `ult_fecha_solicitud` | Fecha | Fecha de creación de última solicitud. |
| 19 | `F.ATENCION SOL` | `ult_fecha_val_solicitud` | Fecha | Fecha de atención/validación de la solicitud. |
| 20 | `DIAS SOL` | `dias` | Numérico | Días transcurridos en trámite. |
| 21 | `RANGO SOL` | `rango` | Texto | Rango de antigüedad de la solicitud. |
| 22 | `PROYECTO` | `proyecto` | Texto | Nombre del Macro-Proyecto Móvil. |
| 23 | `SUBPROYECTO` | `subproyecto` | Texto | Subproyecto de infraestructura móvil. |
| 24 | `C.PADRE` | `contrato_padre` | Texto | Contrato Padre asociado. |
| 25 | `CM` | `contrato_marco` | Texto | Contrato Marco. |
| 26 | `Proveedor` | `proveedor` | Texto | EECC / Contratista responsable del sitio. |
| 27 | `PEP1` | `ult_pep1` | Texto | Elemento PEP Nivel 1. |
| 28 | `PEP2` | `ult_pep2` | Texto | Elemento PEP Nivel 2. |
| 29 | `OC` | `ult_orden_compra_sol` | Texto | Número de Orden de Compra. |
| 30 | `DESCRIPCION OBRA` | `nombreCliente` | Texto | Descripción o nombre de la obra móvil. |
| 31 | `INDICADOR` | `indicador` | Texto | Indicador / Código de proyecto SISEGO o Sitio. |
| 32 | `MON` | `tipo_moneda` | Texto | Moneda del presupuesto (PEN / USD). |
| 33 | `IMPORTE INICIAL` | `ult_costo_ini` | Decimal | Monto inicial asignado (S/). |
| 34 | `IMPORTE FINAL` | `ult_costo_solicitud` | Decimal | Monto final aprobado (S/). |
| 35 | `LINEA OPEX` | `linea_opex` | Texto | Línea presupuestal OPEX. |
| 36 | `CECO` | `ult_ceco` | Texto | Centro de Costos SAP. |
| 37 | `CUENTA` | `ult_cuenta` | Texto | Cuenta contable SAP. |
| 38 | `AF` | `ult_area_funcional` | Texto | Área Funcional SAP. |
| 39 | `CODIGO SITIO` | `codigo_sitio` | Texto | Código de Estación Base / Sitio Móvil (B&S). |
| 40 | `NOMBRE SITIO` | `nombre_sitio` | Texto | Nombre común de la estación base / torre. |
| 41 | `DISPONIBLE` | `disponible` | Decimal | Presupuesto disponible (S/). |
| 42 | `DISP PROYECTADO` | `disponible_proyectado` | Decimal | Presupuesto proyectado disponible (S/). |
| 43 | `REQUIERE` | `requiere` | Decimal | Monto requerido adicional (S/). |
| 44 | `QUIEBRE` | `quiebres` | Texto | Motivo o estado de quiebre en sitio móvil. |
| 45 | `USUARIO QUIEBRE` | `usuario_quiebre` | Texto | Usuario declarante del quiebre. |
| 46 | `F.QUIEBRE` | `fecha_quiebre` | Fecha | Fecha de registro de quiebre. |
| 47 | `MOTIVO` | `motivoQuiebre` | Texto | Descripción del motivo de quiebre. |
| 48 | `COMENTARIO` | `comentarioQuiebre` | Texto | Comentarios adicionales del quiebre. |
| 49 | `DIAS QUIEBRE` | `dias_quiebre` | Numérico | Días acumulados en quiebre. |
| 50 | `RANGO QUIEBRE` | `rango_quiebre` | Texto | Rango de días en quiebre. |
| 51 | `CANT QUIEBRE` | `cant_quiebres` | Numérico | Número total de quiebres en la obra. |
| 52 | `TIPI CODER` | `tipi_coder` | Texto | Tipificación Coder. |
| 53 | `RESPONSABLE` | `responsable` | Texto | Actor responsable de resolución. |
| 54 | `RESP. MOTIVO` | `responsable_quiebre` | Texto | Responsable del motivo del quiebre. |
| 55 | `NRO CERT` | `codigo_certificacion` | Texto | Código de certificación SAP. |
| 56 | `F. LIQUIDACIÓN` | `fecha_liquidacion_fmt` | Fecha | Fecha de liquidación de la obra. |
| 57 | `F. VALIDACIÓN` | `fecha_validacion_fmt` | Fecha | Fecha de validación técnica. |
| 58 | `F. CERTIFICACIÓN` | `fecha_certificacion_fmt` | Fecha | Fecha de certificación presupuestal. |
| 59 | `TIENE OC` | `tiene_oc` | Texto (SI/NO) | Indicador de posesión de Orden de Compra. |
| 60 | `TIENE SOLICITUD` | `tiene_sol_oc` | Texto (SI/NO) | Indicador de posesión de Solicitud de OC. |

---

## 4. Lógica de Negocio y Transiciones de Estado

```mermaid
stateDiagram-v2
    [*] --> RecepcionFiltros: Filtros Seleccionados en Pantalla
    RecepcionFiltros --> ValidarRBAC: Verificación Permiso ID 410
    ValidarRBAC --> ConsultaBaseDatos: Permiso Válido (HTTP 200)
    ConsultaBaseDatos --> MapeoEncabezados: Extracción de Filas SQL
    MapeoEncabezados --> GeneracionCSV: Aplicación de Array 'columnas' (UTF-8)
    GeneracionCSV --> EncodeBase64: Stream php://temp -> Base64
    EncodeBase64 --> DescargaCliente: Envío de Payload Respuesta Backend
    DescargaCliente --> [*]: Descarga de REPORTE_PLAN_DE_OBRA.csv
```

---

## 5. Integraciones y Servicios

- **Endpoints Backend:**
  - `/getDetalleSituacionFijaCsv` (Descarga CSV Red Fija)
  - `/getDetalleSituacionFija` (Descarga XLSX Red Fija)
  - `/getDetalleSituacionMovilCsv` (Descarga CSV Red Móvil)
  - `/getDetalleSituacionMovil` (Descarga XLSX Red Móvil)
- **Controlador PHP:** `cf_hublean_presupuestal/C_dashboard_situacion.php`
- **Vista Frontend:** `vf_hublean_presupuestal/v_dashboard_situacion.php`
- **Modelos SQL:** `mf_hublean_presupuestal/m_reporte_situacion_fija.php` / `m_reporte_situacion_movil.php`

---

## 6. Matriz RACI y Permisos

| Rol / Actor | ID Perfil DB | Responsable (R) | Aprobador (A) | Permiso DB |
| :--- | :---: | :---: | :---: | :--- |
| **GESTOR DE OBRA** | 92 | **R** | **A** | Permiso DB `410` |
| **JEFE DE OBRA EECC** | 91 | **R** | **C** | Permiso DB `410` |
| **VALIDADOR PQT** | 51 | **C** | **I** | Permiso DB `410` |

---

## 7. Entidades de Base de Datos Afliccionadas

- `planobra`: Identificador de obra, estado plan, fecha de creación, promotor, empresa colaboradora.
- `detalleplan`: Partidas presupuestales, importes inicial y final.
- `subproyecto`: Vinculación con contratos marco, pep1, pep2 y tipo de planta.
- `situacion_mes`: Snapshot mensual de situaciones presupuestales.
- `itemplan_quiebre`: Registro histórico de quiebres, motivos, comentarios y usuarios.
- `itemplan_expediente`: Tracking de expedientes cargados, aprobados y rechazados.

---

## 8. Trazabilidad a Reglas de Negocio

- **`RN-GLO-001`:** Autenticación de sesión y JWT.
- **`RN-GLO-002`:** Control de acceso mediante Permiso RBAC `410`.
- **`RN-FIJ-001`:** Formato canónico de Código Itemplan de 13 caracteres.
- **`RN-REP-001`:** Exportación fiel 1:1 de datos presupuestales sin alteración de montos.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Sub-Proceso: Exportación Masiva CSV y Excel BI (/getDetalleSituacionFijaCsv)"] --> act_init["Invocación C_dashboard_situacion.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_dashboard_situacion.php"]
    
    act_render --> gw_eval{"❓ ¿Acción de Usuario?"}
    
    gw_eval -- "Exportar a CSV / Excel" --> act_export["Invocación de Método de Descarga de Archivo"]
    act_export --> end_export["🔴 Exportación Finalizada Exitosamente"]
    
    gw_eval -- "Consultar en Pantalla" --> act_det["Desplegar Datos en Grilla"]
    act_det --> end_det["🔴 Visualización Completada"]
```

## 9. Detalle Empírico del Sistema Legacy (AS-IS)

```yaml
flow_id: "FL-FIJ-RT-DASHBOARD_EXPORTACION_CSV_EXCEL"
name: "Flujo Oficial de Sub-Proceso: Exportación Masiva CSV y Excel BI"
domain: "fija"
application: "Plan Obra 2.0 / CodeIgniter"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 410
route: "/getDetalleSituacionFijaCsv"
controller: "controllers/cf_hublean_presupuestal/C_dashboard_situacion.php"
view: "vf_hublean_presupuestal/v_dashboard_situacion.php"
model: "mf_hublean_presupuestal/m_reporte_situacion_fija.php"
parent_flow: "FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD"
db_tables:
  - "planobra"
  - "detalleplan"
  - "subproyecto"
  - "situacion_mes"
  - "itemplan_quiebre"
  - "itemplan_expediente"
exported_columns_count_fija: 78
exported_columns_count_movil: 60
```
