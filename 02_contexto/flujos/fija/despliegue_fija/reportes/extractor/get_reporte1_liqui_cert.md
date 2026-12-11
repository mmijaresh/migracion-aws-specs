---
title: "Flujo de Proceso - Extractor Reporte de Obras Certificadas y Liquidadas"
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
    - "HU-FIJ-079"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/getReporte1LiquiCert"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarReproteNum1Certificacion"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Obras Certificadas y Liquidadas (`/getReporte1LiquiCert`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_OBRAS_CERTIFICADAS`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generarReproteNum1Certificacion`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getReporteNum1Certificados`)  
> **Ruta Canónica:** `/getReporte1LiquiCert` | **Permiso DB Vinculado:** Extractor (`extrac` [Permiso DB: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-079` (Generación y Descarga de Reporte CSV de Obras Certificadas y Liquidadas)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso de negocio y de extracción masiva en streaming del reporte consolidado de obras certificadas y liquidadas en formato CSV delimitado por tabulaciones (`reporte_certi_liquidado.csv`).

El servicio consolida y concilia las órdenes de trabajo y partidas liquidadas a través de tres modalidades contractuales y operativas:
1. **Flujo de Hoja de Gestión Tradicional (Web Unificada y Mano de Obra Histórica):** Cruce entre certificaciones de mano de obra (`certificacion_mo`), partidas de detalle (`detalleplan`) y plataformas de liquidación externa (`web_unificada`).
2. **Flujo de Órdenes PO Modernas:** Validación cruzada de certificaciones de mano de obra con órdenes de compra de despliegue (`planobra_po`), asociadas a sus estaciones técnicas, estados de orden (`po_estado`) y centros de gestión centralizados (`central` y `pqt_central`).
3. **Flujo de Certificación por Órdenes de Compra (CAPEX y OPEX):** Conciliación directa con el módulo de órdenes de compra (`solicitud_orden_compra` e `itemplan_solicitud_orden_compra`), auditando solicitudes atendidas, números de certificación oficial y fechas de registro de liquidación.

El extractor integra un mecanismo de segmentación multi-tenant que restringe automáticamente la visibilidad de datos para los usuarios pertenecientes a Empresas Colaboradoras (EECC), garantizando que visualicen única y exclusivamente las obras bajo su asignación contractual.

### 1.2 Matriz RACI
La gobernanza y ejecución de este reporte involucra los siguientes perfiles operativos formalmente traducidos según el catálogo SSOT de Red Fija:

| Actividad Operativa / Fase | Gestor de Obra [Perfil: 92] | Jefe de Obra EECC [Perfil: 91] | Validador PQT [Perfil: 51] | Gestor VR [Perfil: 78] | Perfiles EECC Asignados [Perfiles: 5, 13, 17, 19, 22, 48, 58] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción (`/getReporte1LiquiCert`)** | **A / R** | C | I | I | **R** | **S** |
| **2. Verificación RBAC (Permiso DB: 28)** | I | I | I | I | I | **A / R** |
| **3. Filtro Multi-Tenant por Empresa Colaboradora** | I | I | I | I | C | **A / R** |
| **4. Consolidación de Liquidaciones (Aurora)** | I | I | I | I | I | **A / R** |
| **5. Generación de Stream Tabulado y Descarga CSV** | **A / R** | I | I | I | **A / R** | **A / R** |
| **6. Trazabilidad y Registro de Auditoría** | I | I | I | I | I | **A / R** |

* **R (Responsible):** Gestor de Obra o usuario de contratista EECC que ejecuta la descarga; HubLean ejecuta la extracción y transmite los datos tabulados.
* **A (Accountable):** Gestor de Obra responde por la conciliación y auditoría de los expedientes de certificación emitidos.
* **S (Support):** HubLean provee el motor transaccional; Jefe de Obra EECC sustenta las partidas y órdenes ejecutadas en campo.
* **C (Consulted):** Perfiles EECC consultados para conciliar diferencias en números de certificación o estados de hoja de gestión.
* **I (Informed):** Roles informados de los cortes y cierres de certificación.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Sesión Activa y Autenticada:** El usuario debe disponer de una sesión válida en la plataforma con credenciales vigentes (`RN-GLO-001`).
2. **Autorización RBAC:** Disponer del Permiso DB `28` (`extrac` / Extractor de Reportes) asignado en su matriz de privilegios (`RN-GLO-002`).
3. **Filtro Multi-Tenant para Contratistas:** Si el usuario pertenece a un perfil de contrata (`EECC [Perfil: 5]`, `EECC PIN [Perfil: 13]`, `EECC DUO [Perfil: 17]`, `EECC DISENO [Perfil: 19]`, `EECC BUSCADOR [Perfil: 22]`, `EECC MANTENIMIENTO [Perfil: 48]` o `EECC INTEGRAL [Perfil: 58]`), el sistema obtiene su identificador de empresa colaboradora de la sesión activa y restringe estrictamente la consulta a sus obras asignadas. Si el usuario pertenece a la operadora Telefónica (ej. `GESTOR DE OBRA [Perfil: 92]`), la extracción abarca el universo completo de contratistas.
4. **Ventana Temporal de Certificación:** Se extraen registros cuya fecha de certificación de obra se ubique entre el `2024-01-01` y la fecha actual de consulta.
5. **Filtro de Proyectos Excluidos:** Se excluyen del reporte las iniciativas pertenecientes a proyectos especiales no sujetos a este régimen de liquidación ordinaria (IDs de Proyecto: 24, 53, 60, 1003, 1004).

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción consolida las obras que transitan por las etapas de ejecución, liquidación y cierre contable:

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
Las órdenes y partidas certificadas corresponden a las 28 estaciones técnicas estandarizadas de Red Fija:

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

### 3.1 Modalidad Única: Extracción Masiva en Streaming y Descarga Directa CSV
La ejecución del reporte opera mediante un mecanismo optimizado de transmisión en flujo hacia el cliente:

1. **Paso 1: Solicitud de Extracción:** El operador selecciona el enlace del Reporte N° 1 de Obras Certificadas y Liquidadas desde la consola central de extractores (`/extrac`), invocando el endpoint `/getReporte1LiquiCert`.
2. **Paso 2: Validación de Identidad y Privilegios:** El orquestador backend valida la sesión activa y verifica que el usuario posea el Permiso DB `28` asignado.
3. **Paso 3: Evaluación de Entorno Multi-Tenant:**
   - El sistema analiza la lista de perfiles asignados al usuario en su sesión (`idPerfilSession`).
   - Si detecta pertenencia a un perfil de contrata (`5`, `13`, `17`, `19`, `22`, `48`, `58`), recupera el identificador de su empresa colaboradora (`eeccSession`) y lo vincula como filtro restrictivo.
   - Si no pertenece a contratas, el parámetro de empresa colaboradora se establece como nulo (`COALESCE`), permitiendo la extracción de todas las contratistas a nivel nacional.
4. **Paso 4: Configuración de Parámetros de Descarga y Stream:**
   - Se configuran las cabeceras HTTP de transferencia binaria con nombre de archivo `reporte_certi_liquidado.csv`.
   - Se habilita el descriptor de salida directa a memoria `php://output` para iniciar la transmisión en tiempo real sin recargar la memoria RAM del servidor.
5. **Paso 5: Consulta Consolidada al Repositorio de Datos:**
   - El sistema invoca al modelo de reportes ejecutando la consulta unificada que integra las tres fuentes de liquidación (Hoja de Gestión legacy, Órdenes PO modernas y Solicitudes de Certificación OC CAPEX/OPEX).
   - Se aplican los filtros de fecha de certificación (`2024-01-01` a fecha actual) y de exclusión de proyectos especiales.
6. **Paso 6: Escritura Tabulada y Registro de Auditoría:**
   - Si la consulta retorna tuplas, se imprime la cabecera canónica de 21 columnas con separador tabulado (`\t`).
   - Se itera el cursor de datos decodificando caracteres y transmitiendo cada registro directamente hacia el navegador del usuario.
   - Al concluir, se cierra el descriptor de memoria y se registra el evento en la bitácora de trazabilidad y auditoría corporativa (`EXTRACTOR/DETALLE OBRAS PDT CERTIFICACION`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SG_ACCESO [" FASE 1: Control de Acceso y Evaluación de Perfil "]
        Inicio(["🟢 Inicio: Solicitud de Extracción (/getReporte1LiquiCert)"]) --> ValSesion["Validar Sesión Corporativa y Permiso DB 28"]
        ValSesion --> EvalPermiso{"¿Usuario Autorizado con Permiso DB 28?"}
        EvalPermiso -- "No" --> DenegarAcceso["🔴 Denegar Acceso y Redirigir a Login con MSG-FIJ-001"]
        EvalPermiso -- "Sí" --> EvalEECC{"¿Perfil Pertenece a Contratista EECC?"}
        EvalEECC -- "Sí" --> SetFiltroEECC["Asignar Filtro Restrictivo por Empresa Colaboradora"]
        EvalEECC -- "No" --> SetFiltroNacional["Habilitar Extracción Global Multicontratista"]
    end

    subgraph SG_STREAMING [" FASE 2: Preparación de Canal y Consulta Unificada "]
        SetFiltroEECC --> PrepHeaders["Configurar Cabeceras HTTP y Abrir Buffer de Salida"]
        SetFiltroNacional --> PrepHeaders
        PrepHeaders --> ConsultarLiquidaciones["Consultar Liquidaciones y Certificaciones en Repositorio"]
        ConsultarLiquidaciones --> EvalRegistros{"¿Existen Registros para la Extracción?"}
        EvalRegistros -- "No" --> FinSinDatos["Emitir Archivo Vacío y Cerrar Conexión"]
        FinSinDatos --> ConcluirVacio(["🔴 Conclusión sin Registros"])
    end

    subgraph SG_DESCARGA [" FASE 3: Transmisión Tabulada y Trazabilidad "]
        EvalRegistros -- "Sí" --> EscribirCabecera["Escribir Cabecera Canónica de 21 Columnas"]
        EscribirCabecera --> IterarTuplas["Procesar y Transmitir Registros Tabulados"]
        IterarTuplas --> CerrarBuffer["Cerrar Descriptor de Salida y Liberar Recursos"]
        CerrarBuffer --> RegistrarAuditoria["Registrar Evento de Trazabilidad en Bitácora"]
        RegistrarAuditoria --> FinDescarga(["🟢 Descarga Exitosa de reporte_certi_liquidado.csv"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor de Obra / Usuario EECC
    participant UI as Consola Web HubLean (/extrac)
    participant Ctrl as Controlador de Extracción
    participant Repo as Repositorio Maestro de Datos
    participant Bitacora as Servicio de Trazabilidad y Logs

    Usuario ->> UI: 1. Selecciona descarga de Reporte N° 1 de Obras Certificadas
    UI ->> Ctrl: 2. Petición de generación (/getReporte1LiquiCert)
    Ctrl ->> Ctrl: 3. Valida credenciales de sesión activa y Permiso DB 28
    Ctrl ->> Ctrl: 4. Evalúa perfil y determina ámbito multi-tenant
    Ctrl ->> Ctrl: 5. Inicializa cabeceras HTTP de archivo reporte_certi_liquidado.csv
    Ctrl ->> Ctrl: 6. Abre descriptor de salida continua en memoria
    Ctrl ->> Repo: 7. Ejecuta consulta unificada de liquidaciones y certificaciones
    Repo -->> Ctrl: 8. Retorna cursor con conjunto consolidado de registros
    alt Existen Registros Certificados
        Ctrl ->> UI: 9. Transmite fila de cabecera con 21 columnas delimitadas por tabulación
        loop Por cada registro obtenido
            Ctrl ->> UI: 10. Transmite tupla formateada al flujo de descarga
        end
        Ctrl ->> Ctrl: 11. Cierra descriptor de memoria
        Ctrl ->> Bitacora: 12. Registra evento de auditoría de descarga
        Bitacora -->> Ctrl: 13. Confirmación de registro de auditoría
        UI -->> Usuario: 14. Descarga finalizada en el equipo local
    else Sin Registros Disponibles
        Ctrl ->> Ctrl: 15. Cierra descriptor de salida sin tuplas de datos
        UI -->> Usuario: 16. Descarga de archivo sin filas de contenido
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación HTTP
El endpoint `/getReporte1LiquiCert` opera como un servicio de extracción consolidada que genera la descarga directa del archivo sin requerir parámetros de formulario en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /getReporte1LiquiCert` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del reporte `reporte_certi_liquidado.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos asignados (`RN-GLO-001`, `RN-GLO-002`). |
| `idPerfilSession` | Variable de Sesión | Contexto Auth | Obligatorio | Determina si aplica restricción multi-tenant por perfil de empresa colaboradora. |
| `eeccSession` | Variable de Sesión | Contexto Auth | Condicional | Identificador de la contratista para acotar los datos en perfiles de contrata. |

### 5.2 Estructura y Especificación de las 21 Columnas del Archivo CSV Generado
El archivo `reporte_certi_liquidado.csv` contiene exactamente las 21 columnas oficiales emitidas por el servicio en la línea de salida:

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `ITEMPLAN` | `row->itemplan` | Alfanumérico (13) | Código identificador único de la obra en Red Fija (`RN-FIJ-001`). |
| 02 | `CODIGO PO` | `row->codigo_po` | Alfanumérico (25) | Código de la Orden de Pedido o identificador de paquete liquidado. |
| 03 | `ESTACION` | `row->estacionDesc` | Texto (50) | Nombre descriptivo de la estación técnica operativa asignada. |
| 04 | `ESTADO PO` | `row->estado` | Texto (30) | Estado operativo de la orden o estado de liquidación de la partida. |
| 05 | `TIPO CERTIFICACION` | `row->tipoCert` | Texto (30) | Tipología de certificación (`HOJA GESTION`, `SOLICITUD OC CAPEX`, `SOLICITUD OC OPEX`, `OPEX`). |
| 06 | `PROYECTO` | `row->proyectoDesc` | Texto (100) | Macro-proyecto de inversión de telecomunicaciones asociado. |
| 07 | `SUB PROYECTO` | `row->subProyectoDesc` | Texto (100) | Subproyecto específico de ingeniería o despliegue. |
| 08 | `ESTADO ITEMPLAN` | `row->estadoPlanDesc` | Texto (50) | Estado administrativo actual de la obra (Diseño, En Obra, Pre Liquidado, etc.). |
| 09 | `EECC` | `row->empresaColabDesc` | Texto (100) | Razón social de la Empresa Colaboradora responsable de la ejecución. |
| 10 | `JEFATURA` | `row->jefatura` | Texto (50) | Jefatura zonal responsable de la supervisión de la obra. |
| 11 | `HOJA GESTION` | `row->hoja_gestion` | Alfanumérico (25) | Número de Hoja de Gestión formal emitida para la liquidación. |
| 12 | `COSTO PO` | `row->monto_mo` / `row->costo_total` | Numérico Decimal | Monto valorizado de mano de obra o costo total de la orden. |
| 13 | `ESTADO HOJA GESTION` | `row->esta_hg` | Texto (20) | Estado de tramitación de la Hoja de Gestión (`CERTIFICADO`). |
| 14 | `OC HOJA GESTION` | `row->orden_compra` / `row->oc` | Alfanumérico (20) | Número de Orden de Compra asociada a la Hoja de Gestión. |
| 15 | `NRO CERT HOJA GESTION` | `row->nro_certificacion` / `row->ncert` | Alfanumérico (20) | Número correlativo de certificación asignado a la Hoja de Gestión. |
| 16 | `SOLICITUD OC CERTIFICACION` | `row->codigo_solicitud` | Alfanumérico (25) | Código de solicitud tramitado en el circuito de órdenes de compra. |
| 17 | `ESTADO OC CERTIFICACION` | `row->estado_solicitud` | Texto (20) | Estado de atención de la solicitud de certificación (`ATENDIDO`). |
| 18 | `ORDEN COMPRA OC CERTIFICACION` | `row->orden_compra_sol` | Alfanumérico (20) | Orden de compra emitida a través de la solicitud de certificación. |
| 19 | `NRO CERT OC CERTIFICACION` | `row->orden_nro_cert_sol` | Alfanumérico (20) | Número de certificación oficial generado en el circuito de OC. |
| 20 | `COSTO OBRA OC CERTIFICACION` | `row->costo_unitario_mo_certi` | Numérico Decimal | Costo unitario de mano de obra certificado por el circuito de orden de compra. |
| 21 | `FECHA CERTIFICACION` | `row->fec_reg_oc` / `row->fecha_valida` | Timestamp / Fecha | Fecha y hora en que se registró o validó la certificación. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección inmediata a pantalla de inicio de sesión | Su sesión ha expirado o no cuenta con autorización para acceder al extractor. |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de advertencia | No dispone de los privilegios requeridos para descargar el reporte de obras certificadas. |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | Error interno al consultar las liquidaciones de obra. Reintente en unos minutos. |
| No se encontraron registros de obras certificadas | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de detalle | No existen registros de obras certificadas disponibles para el periodo consultado. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Sesión de Usuario):** El acceso al extractor exige que el usuario disponga de una sesión activa y autenticada en la plataforma.
* **`RN-GLO-002` (Autorización por Perfiles y Permisos RBAC):** Requiere que el usuario cuente con el Permiso DB `28` (`extrac` / Extractor de Reportes) habilitado en su matriz de privilegios.
* **`RN-FIJ-001` (Estructura Canónica de Itemplan):** Las obras reportadas deben apegarse estrictamente a la nomenclatura estándar de Itemplan de Red Fija (13 dígitos alfanuméricos).
* **`RN-FIJ-004` (Gobierno de Descargas Masivas y Multi-Tenant):** La extracción masiva de información operacional debe garantizar la segregación de datos por Empresa Colaboradora cuando el operador pertenezca a una contrata, registrar bitácora para auditoría y proteger el consumo de memoria mediante flujos de transmisión continua.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga Masiva de Obras Certificadas y Liquidadas [HU-FIJ-079]
* **Propósito Operativo:** Proveer a los analistas de control de gestión, auditores y contratistas una funcionalidad de alto rendimiento para descargar en un archivo CSV consolidado el historial completo de obras certificadas y órdenes de trabajo liquidadas, permitiendo auditar números de certificación, órdenes de compra y hojas de gestión.
* **Criterios de Entrada:** Invocación del servicio `/getReporte1LiquiCert` por parte de un usuario con sesión activa y Permiso DB `28` habilitado en la plataforma.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Evaluar la lista de perfiles asignados; si el operador pertenece a una contratista EECC, fijar el parámetro de su empresa colaboradora para restringir la consulta (`RN-FIJ-004`).
  - Consultar en el repositorio maestro las obras certificadas entre el `2024-01-01` y la fecha de consulta, excluyendo proyectos especiales.
  - Inicializar las cabeceras HTTP de descarga binaria con el nombre `reporte_certi_liquidado.csv` y abrir el descriptor `php://output`.
  - Escribir la cabecera canónica de 21 columnas con separador tabulado y transmitir de forma continua cada tupla con codificación normalizada.
  - Registrar la transacción en la bitácora de auditoría operacional (`EXTRACTOR/DETALLE OBRAS PDT CERTIFICACION`).
* **Resultado y Efecto de Negocio:** Entrega exitosa del archivo `reporte_certi_liquidado.csv` en el navegador del operador conteniendo las 21 columnas requeridas para conciliación y auditoría contable.
* 📌 *Traza Legacy de Verificación:* Método `generarReproteNum1Certificacion()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getReporteNum1Certificados()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Conciliación Financiera y Cierre de Actas:** Suministra el insumo fundamental para que las áreas de finanzas y liquidación validen los montos valorizados frente a las órdenes de compra emitidas en SAP.
- **Auditoría de Pagos a Contratistas:** Permite contrastar las certificaciones emitidas con los pagos efectivamente procesados a las empresas colaboradoras.
- **Seguimiento de Metas y Despliegue:** Alimenta los comités de operaciones para la evaluación de avance en obras paquetizadas y tradicionales de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte para Usuario de Telefónica (Happy Path Global)
* **Dado que** un Gestor de Obra de Telefónica con Permiso DB `28` ha iniciado sesión en la plataforma,
* **Cuando** solicita la extracción del reporte a través de la ruta `/getReporte1LiquiCert`,
* **Entonces** el sistema genera y descarga el archivo `reporte_certi_liquidado.csv` conteniendo la información de todas las contratistas a nivel nacional con su cabecera canónica de 21 columnas delimitadas por tabulación y registra el evento en auditoría.

#### Escenario 2: Descarga Restringida para Usuario de Empresa Colaboradora (Multi-Tenant)
* **Dado que** un usuario con perfil de Contratista (`EECC [Perfil: 5]`) y Permiso DB `28` accede a la ruta `/getReporte1LiquiCert`,
* **Cuando** el sistema procesa la solicitud de extracción,
* **Entonces** restringe automáticamente la consulta al identificador de su empresa colaboradora y emite el archivo `reporte_certi_liquidado.csv` conteniendo exclusivamente las obras asignadas a su empresa.

#### Escenario 3: Bloqueo de Acceso por Falta de Permisos (Control de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/getReporte1LiquiCert` sin contar con el Permiso DB `28`,
* **Cuando** el orquestador backend valida los privilegios de la sesión,
* **Entonces** bloquea la descarga, no emite ningún archivo de datos y retorna el mensaje formal de error `MSG-FIJ-002`.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción del Cambio |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-11-02 | CoE Arquitectura & Desarrollo | Creación y homologación formal del flujo Docs-as-Code de acuerdo con los estándares canónicos de 8 secciones: tabulación de las 21 columnas exactas emitidas por backend, integración de la lógica multi-tenant de contratistas EECC, especificación de las 28 estaciones técnicas de Red Fija, diagramas Mermaid con lenguaje 100% gerencial y alineación con la Historia de Usuario `HU-FIJ-079`. |
