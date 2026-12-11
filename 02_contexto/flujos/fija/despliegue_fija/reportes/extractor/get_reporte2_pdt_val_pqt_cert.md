---
title: "Flujo de Proceso - Extractor Reporte de Obras Pendientes de Certificación y Validación Paquetizada"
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
    - "HU-FIJ-080"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/getReporte2pdtValPqtCert"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarReproteNum2CertificacionBanPdtValPqt"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/M_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de Obras Pendientes de Certificación y Validación Paquetizada (`/getReporte2pdtValPqtCert`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_OBRAS_PDT_CERTIFICACION_PQT`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción de Datos  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `generarReproteNum2CertificacionBanPdtValPqt`)  
> **Modelo de Datos:** `models/mf_extractor/M_extractor.php` (Método: `getReporteNum2CertificacionBandejaValidacionPqt`)  
> **Ruta Canónica:** `/getReporte2pdtValPqtCert` | **Permiso DB Vinculado:** Extractor (`extrac` [Permiso DB: 28])  
> **Épica Madre:** `HL-133` (Mantenimiento de Proyectos y Despliegue de Red Fija)  
> **Historia Hija Asignada:** `HU-FIJ-080` (Generación y Descarga de Reporte CSV de Obras Pendientes de Certificación y Validación Paquetizada)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`, `RN-GLO-001`, `RN-GLO-002`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo formaliza el proceso de extracción masiva en streaming del Reporte N° 2 de obras paquetizadas en formato CSV delimitado por tabulaciones (`reporte_pdt_validar_cert.csv`), correspondiente al seguimiento de obras en estados de cierre técnico y liquidación pendientes de validación de expediente y emisión de orden de compra de certificación.

El servicio audita y consolida de forma unificada:
1. **Obras Paquetizadas en Estados de Cierre:** Registros de obras bajo la modalidad paquetizada (`po.paquetizado_fg IN (1, 2)`) que transitan en los estados operativos de **Terminado [Estado ID: 4]**, **Pre-Liquidado [Estado ID: 21]** o **Terminado Incompleto [Estado ID: 22]**.
2. **Trazabilidad de Expedientes y Niveles de Validación Paquetizada:** Cruce con la gestión de expedientes y partidas adicionales (`pqt_solicitud_aprob_partidas_adicionales`), determinando la situación documental de la obra:
   - `PDT DE EXPEDIENTE`: Obras sin solicitud registrada o pendiente de envío de expediente por la contrata.
   - `CON EXPEDIENTE`: Solicitud ingresada por la contrata pendiente de dictamen técnico.
   - `VALIDADO NIVEL 1`: Expediente revisado y aprobado por la jefatura técnica de primer escalón.
   - `VALIDADO NIVEL 2`: Expediente con validación definitiva y conformidad técnica final.
   - Fechas de hitos operacionales: fecha de envío de expediente por la contratista (`fec_envio_eecc`), fecha de validación de primer nivel (`fec_val_nivel_1`) y fecha de validación de segundo nivel (`fec_val_nivel_2`).
3. **Control y Enlace con Órdenes de Compra de Certificación:** Conciliación con las solicitudes de orden de compra (`solicitud_orden_compra`) para tipo de solicitud de certificación (`soc.tipo_solicitud = 3`), auditando código de solicitud, estado de atención (`PENDIENTE`, `ATENDIDO`, `CANCELADO`), número de orden de compra generada en SAP y costo total de certificación de mano de obra.
4. **Segmentación Multi-Tenant Estricta:** Restricción automática de la consulta por empresa colaboradora (`eeccSession`) cuando la transacción es ejecutada por personal perteneciente a contratas, garantizando aislamiento de datos contractuales.

### 1.2 Matriz RACI
La gobernanza y ejecución de este reporte involucra los siguientes perfiles operativos formalmente traducidos según el catálogo SSOT de Red Fija:

| Actividad Operativa / Fase | Gestor de Obra [Perfil ID: 92] | Jefe de Obra EECC [Perfil ID: 91] | Validador PQT [Perfil ID: 51] | Gestor VR [Perfil ID: 78] | Perfiles EECC Asignados [Perfiles ID: 5, 13, 17, 19, 22, 48, 58] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción (`/getReporte2pdtValPqtCert`)** | **A / R** | C | I | I | **R** | **S** |
| **2. Verificación RBAC (Permiso DB: 28)** | I | I | I | I | I | **A / R** |
| **3. Filtro Multi-Tenant por Empresa Colaboradora** | I | I | I | I | C | **A / R** |
| **4. Consolidación de Liquidaciones Paquetizadas (Aurora)** | I | I | I | I | I | **A / R** |
| **5. Generación de Stream Tabulado y Descarga CSV** | **A / R** | I | I | I | **A / R** | **A / R** |
| **6. Trazabilidad y Registro de Auditoría** | I | I | I | I | I | **A / R** |

* **R (Responsible):** Gestor de Obra o usuario de contratista EECC que ejecuta la solicitud de descarga; HubLean ejecuta la extracción y transmite los datos tabulados.
* **A (Accountable):** Gestor de Obra responde por la conciliación y auditoría de los expedientes y estados de certificación reportados.
* **S (Support):** HubLean provee el motor transaccional; Validador PQT asegura la dictaminación de expedientes Nivel 1 y Nivel 2.
* **C (Consulted):** Jefe de Obra EECC y usuarios de contrata consultados ante inconsistencias en fechas de envío de expediente o costos de obra.
* **I (Informed):** Gestor VR y áreas de control informados sobre volúmenes de obra pendientes de certificación.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Sesión Activa y Autenticada:** El usuario debe disponer de una sesión válida en la plataforma corporativa con credenciales vigentes (`RN-GLO-001`).
2. **Autorización RBAC:** Disponer del Permiso DB `28` (`extrac` / Extractor de Reportes) asignado en su matriz de privilegios (`RN-GLO-002`).
3. **Filtro Multi-Tenant para Contratistas:** Si el usuario pertenece a un perfil de contrata (`EECC [Perfil ID: 5]`, `EECC PIN [Perfil ID: 13]`, `EECC DUO [Perfil ID: 17]`, `EECC DISENO [Perfil ID: 19]`, `EECC BUSCADOR [Perfil ID: 22]`, `EECC MANTENIMIENTO [Perfil ID: 48]` o `EECC INTEGRAL [Perfil ID: 58]`), el sistema obtiene su identificador de empresa colaboradora de la sesión activa (`eeccSession`) y restringe la consulta estrictamente a sus obras asignadas (`po.idEmpresaColab = COALESCE(?, po.idEmpresaColab)`). Si el usuario pertenece a la operadora Telefónica (ej. `GESTOR DE OBRA [Perfil ID: 92]`), la extracción abarca el universo completo de contratistas a nivel nacional.
4. **Criterio de Modalidad Paquetizada:** Aplica únicamente a obras marcadas con bandera de paquetizado (`po.paquetizado_fg IN (1, 2)`).
5. **Filtro de Estados de Plan Operativo:** Aplica exclusivamente a obras que se encuentren en **Terminado [Estado ID: 4]**, **Pre-Liquidado [Estado ID: 21]** o **Terminado Incompleto [Estado ID: 22]**.

### 2.2 Catálogo Maestro de Estados de Plan de Obra Involucrados
El proceso de extracción consolida las obras que transitan por las etapas finales de ejecución y certificación paquetizada:

| ID Estado | Nombre del Estado Operativo | Descripción y Alcance de Negocio |
|:---:|:---|:---|
| 01 | `Pre Diseño` | Registro preliminar del Itemplan previo a asignación técnica. |
| 02 | `Diseño` | Etapa de formulación de ingeniería y dimensionamiento de red. |
| 03 | `En Obra` | Ejecución física de obra civil y tendido de cableado en campo. |
| 04 | `Terminado` | Conclusión de actividades operativas en campo por parte de la contrata (Filtro Activo de Extracción). |
| 05 | `Cerrado` | Liquidación contable, financiera y administrativa total. |
| 06 | `Cancelado` | Obra anulada sin ejecución de actividades ni devengo de costos. |
| 07 | `Diseño Ejecutado` | Aprobación de expediente técnico de ingeniería de red. |
| 08 | `Pre Registro` | Registro preliminar de obra en fase de viabilidad técnica. |
| 09 | `Pre Liquidado` | Obras con verificación técnica aprobada pendientes de acta y pago. |
| 10 | `Trunco` | Obras paralizadas o suspendidas por factores externos o municipales. |
| 11 | `Diseño Parcial` | Formulación parcial de entregables de diseño técnico. |
| 19 | `En Licencia` | Tramitación de autorizaciones y permisos municipales de interferencia. |
| 20 | `En Aprobación` | Evaluación técnica de presupuestos y partidas ante Telefónica. |
| 21 | `En Verificación` / `Pre-Liquidado` | Auditoría técnica e inspección de liquidación de obra (Filtro Activo de Extracción). |
| 22 | `En Certificación` / `Terminado Incompleto` | Circuito de validación documental y certificación paquetizada (Filtro Activo de Extracción). |
| 23 | `Certificado` | Certificación final emitida y remitida para generación de orden de compra. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija (28 Estaciones)
Las obras paquetizadas reportadas involucran componentes integrales en las 28 estaciones técnicas estandarizadas de Red Fija:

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

1. **Paso 1: Solicitud de Extracción:** El operador selecciona el enlace del Reporte N° 2 de Certificación y Validación Paquetizada desde la consola central de extractores (`/extrac`), invocando el endpoint `/getReporte2pdtValPqtCert`.
2. **Paso 2: Validación de Identidad y Privilegios:** El orquestador backend valida la sesión activa y verifica que el usuario posea el Permiso DB `28` asignado.
3. **Paso 3: Evaluación de Entorno Multi-Tenant:**
   - El sistema analiza la lista de perfiles asignados al usuario en su sesión (`idPerfilSession`).
   - Si detecta pertenencia a un perfil de contrata (`5`, `13`, `17`, `19`, `22`, `48`, `58`), recupera el identificador de su empresa colaboradora (`eeccSession`) y lo vincula como filtro restrictivo en la consulta.
   - Si no pertenece a contratas, el parámetro de empresa colaboradora se establece como nulo (`COALESCE`), permitiendo la extracción de todas las contratistas a nivel nacional.
4. **Paso 4: Configuración de Parámetros de Descarga y Stream:**
   - Se configuran las cabeceras HTTP de transferencia binaria con nombre de archivo `reporte_pdt_validar_cert.csv`.
   - Se habilita el descriptor de salida directa a memoria `php://output` para iniciar la transmisión en tiempo real sin recargar la memoria RAM del servidor.
5. **Paso 5: Consulta Consolidada al Repositorio de Datos:**
   - El sistema invoca al modelo de reportes ejecutando la consulta unificada sobre `planobra`, `subproyecto`, `proyecto`, `estadoplan`, `pqt_central` y `empresacolab`.
   - Se filtran obras paquetizadas (`po.paquetizado_fg IN (1, 2)`) en estados de cierre (**Terminado [Estado ID: 4]**, **Pre-Liquidado [Estado ID: 21]**, **Terminado Incompleto [Estado ID: 22]**).
   - Se realizan los cruces analíticos (`LEFT JOIN`) con `pqt_solicitud_aprob_partidas_adicionales` para determinar la situación documental y fechas de validación Nivel 1 y Nivel 2, y con `solicitud_orden_compra` para determinar estado, código de solicitud y número de orden de compra de certificación.
6. **Paso 6: Escritura Tabulada y Registro de Auditoría:**
   - Si la consulta retorna registros, se escribe la fila de cabecera canónica de 14 columnas con separador tabulado (`\t`).
   - Se itera el cursor de datos decodificando caracteres y transmitiendo cada registro directamente hacia el navegador del usuario.
   - Al concluir, se cierra el descriptor de memoria y se registra el evento en la bitácora de trazabilidad y auditoría corporativa (`EXTRACTOR/REPORTE NUM2 BANDEJA VALIDACION`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SG_ACCESO [" FASE 1: Control de Acceso y Evaluación de Perfil "]
        Inicio(["🟢 Inicio: Solicitud de Extracción (/getReporte2pdtValPqtCert)"]) --> ValSesion["Validar Sesión Corporativa y Permiso DB 28"]
        ValSesion --> EvalPermiso{"¿Usuario Autorizado con Permiso DB 28?"}
        EvalPermiso -- "No" --> DenegarAcceso["🔴 Denegar Acceso y Redirigir a Login con MSG-FIJ-001"]
        EvalPermiso -- "Sí" --> EvalEECC{"¿Perfil Pertenece a Contratista EECC?"}
        EvalEECC -- "Sí" --> SetFiltroEECC["Asignar Filtro Restrictivo por Empresa Colaboradora"]
        EvalEECC -- "No" --> SetFiltroNacional["Habilitar Extracción Global Multicontratista"]
    end

    subgraph SG_STREAMING [" FASE 2: Preparación de Canal y Consulta Unificada "]
        SetFiltroEECC --> PrepHeaders["Configurar Cabeceras HTTP y Abrir Buffer de Salida"]
        SetFiltroNacional --> PrepHeaders
        PrepHeaders --> ConsultarValidaciones["Consultar Validación Paquetizada y Certificaciones en Repositorio"]
        ConsultarValidaciones --> EvalRegistros{"¿Existen Registros para la Extracción?"}
        EvalRegistros -- "No" --> FinSinDatos["Emitir Archivo Vacío y Cerrar Conexión"]
        FinSinDatos --> ConcluirVacio(["🔴 Conclusión sin Registros"])
    end

    subgraph SG_DESCARGA [" FASE 3: Transmisión Tabulada y Trazabilidad "]
        EvalRegistros -- "Sí" --> EscribirCabecera["Escribir Cabecera Canónica de 14 Columnas"]
        EscribirCabecera --> IterarTuplas["Procesar y Transmitir Registros Tabulados"]
        IterarTuplas --> CerrarBuffer["Cerrar Descriptor de Salida y Liberar Recursos"]
        CerrarBuffer --> RegistrarAuditoria["Registrar Evento de Trazabilidad en Bitácora"]
        RegistrarAuditoria --> FinDescarga(["🟢 Descarga Exitosa de reporte_pdt_validar_cert.csv"])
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

    Usuario ->> UI: 1. Selecciona descarga de Reporte N° 2 de Validación Paquetizada
    UI ->> Ctrl: 2. Petición de generación (/getReporte2pdtValPqtCert)
    Ctrl ->> Ctrl: 3. Valida credenciales de sesión activa y Permiso DB 28
    Ctrl ->> Ctrl: 4. Evalúa perfil y determina ámbito multi-tenant
    Ctrl ->> Ctrl: 5. Inicializa cabeceras HTTP de archivo reporte_pdt_validar_cert.csv
    Ctrl ->> Ctrl: 6. Abre descriptor de salida continua en memoria
    Ctrl ->> Repo: 7. Ejecuta consulta unificada de validación paquetizada y certificaciones
    Repo -->> Ctrl: 8. Retorna cursor con conjunto consolidado de registros
    alt Existen Registros Paquetizados
        Ctrl ->> UI: 9. Transmite fila de cabecera con 14 columnas delimitadas por tabulación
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
El endpoint `/getReporte2pdtValPqtCert` opera como un servicio de extracción que genera la descarga directa del archivo sin requerir parámetros de formulario en la URL:

| Parámetro / Componente | Tipo de Parámetro | Método HTTP | Obligatoriedad | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| `Ruta /getReporte2pdtValPqtCert` | Endpoint URL | `GET / POST` | Obligatorio | Invoca la generación directa del reporte `reporte_pdt_validar_cert.csv`. |
| `Sesión de Usuario` | Cookie de Sesión / JWT | Cabecera HTTP | Obligatorio | Valida que el usuario tenga privilegios operativos asignados (`RN-GLO-001`, `RN-GLO-002`). |
| `idPerfilSession` | Variable de Sesión | Contexto Auth | Obligatorio | Determina si aplica restricción multi-tenant por perfil de empresa colaboradora. |
| `eeccSession` | Variable de Sesión | Contexto Auth | Condicional | Identificador de la contratista para acotar los datos en perfiles de contrata. |

### 5.2 Estructura y Especificación de las 14 Columnas del Archivo CSV Generado
El archivo `reporte_pdt_validar_cert.csv` contiene exactamente las 14 columnas oficiales emitidas por el servicio en la línea de salida:

| N° | Columna en Archivo CSV | Campo Origen en Base de Datos | Tipo de Dato | Significado Funcional y Regla de Negocio |
|:---:|---|---|---|---|
| 01 | `PROYECTO` | `row->proyectoDesc` | Texto (100) | Macro-proyecto de inversión de telecomunicaciones asociado. |
| 02 | `SUB PROYECTO` | `row->subProyectoDesc` | Texto (100) | Subproyecto específico de ingeniería o despliegue paquetizado. |
| 03 | `ITEMPLAN` | `row->itemplan` | Alfanumérico (13) | Código identificador único de la obra en Red Fija (`RN-FIJ-001`). |
| 04 | `ESTADO ITEMPLAN` | `row->estadoPlanDesc` | Texto (50) | Estado administrativo de la obra (Terminado, Pre-Liquidado, Terminado Incompleto). |
| 05 | `JEFATURA` | `row->jefatura` | Texto (50) | Jefatura zonal responsable de la supervisión de la obra en central paquetizada. |
| 06 | `EECC` | `row->empresaColabDesc` | Texto (100) | Razón social de la Empresa Colaboradora responsable de la ejecución. |
| 07 | `SITUACION` | `row->estado_sol_val` | Texto (30) | Estado de validación del expediente (`PDT DE EXPEDIENTE`, `CON EXPEDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`). |
| 08 | `FEC. ENVIO EECC` | `row->fec_envio_eecc` | Timestamp / Fecha | Fecha y hora en que la contratista cargó y remitió el expediente técnico. |
| 09 | `FEC. VAL NIVEL 1` | `row->fec_val_nivel_1` | Timestamp / Fecha | Fecha y hora de aprobación por la jefatura técnica de primer escalón. |
| 10 | `FEC. VAL NIVEL 2` | `row->fec_val_nivel_2` | Timestamp / Fecha | Fecha y hora de conformidad técnica definitiva del expediente. |
| 11 | `SOLICITUD CERTI` | `row->codigo_solicitud` | Alfanumérico (25) | Código de solicitud tramitado en el circuito de órdenes de compra de certificación. |
| 12 | `ESTADO SOLICITUD` | `row->estado_solicitud_cert` | Texto (20) | Estado de la solicitud de certificación (`PENDIENTE`, `ATENDIDO`, `CANCELADO`). |
| 13 | `ORDEN DE COMPRA` | `row->orden_compra` | Alfanumérico (20) | Número correlativo de Orden de Compra emitida en SAP. |
| 14 | `COSTO CERTI OBRA` | `row->costo_unitario_mo_certi` | Numérico Decimal | Costo unitario de mano de obra certificado para la obra paquetizada. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no válida o expirada | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Redirección inmediata a pantalla de inicio de sesión | Su sesión ha expirado o no cuenta con autorización para acceder al extractor. |
| Privilegios insuficientes para extracción de datos | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Bloqueo de acceso al recurso y registro de advertencia | No dispone de los privilegios requeridos para descargar el reporte de validación paquetizada. |
| Falla de comunicación con el repositorio de datos | `MSG-FIJ-003` | `DB_CONN_TIMEOUT` | Infraestructura y Base de Datos | Interrupción controlada de la descarga y emisión de estado de error | Error interno al consultar las validaciones paquetizadas de obra. Reintente en unos minutos. |
| No se encontraron registros de obras paquetizadas | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Operaciones de Red Fija | Emisión de archivo con cabecera sin filas de detalle | No existen registros de obras paquetizadas pendientes de certificación para el criterio seleccionado. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Sesión de Usuario):** El acceso al extractor exige que el usuario disponga de una sesión activa y autenticada en la plataforma.
* **`RN-GLO-002` (Autorización por Perfiles y Permisos RBAC):** Requiere que el usuario cuente con el Permiso DB `28` (`extrac` / Extractor de Reportes) habilitado en su matriz de privilegios.
* **`RN-FIJ-001` (Estructura Canónica de Itemplan):** Las obras reportadas deben apegarse estrictamente a la nomenclatura estándar de Itemplan de Red Fija (13 dígitos alfanuméricos).
* **`RN-FIJ-004` (Gobierno de Descargas Masivas y Multi-Tenant):** La extracción masiva de información operacional debe garantizar la segregación de datos por Empresa Colaboradora cuando el operador pertenezca a una contrata, registrar bitácora para auditoría y proteger el consumo de memoria mediante flujos de transmisión continua.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga Masiva de Obras Pendientes de Certificación Paquetizada [HU-FIJ-080]
* **Propósito Operativo:** Proveer a los analistas de control de gestión, validadores técnicos paquetizados y empresas colaboradoras una funcionalidad de alto rendimiento para descargar en un archivo CSV consolidado las obras paquetizadas en estados de cierre (Terminado, Pre-Liquidado, Terminado Incompleto), auditando la situación de expedientes técnicos (Nivel 1 y Nivel 2), códigos de solicitud de certificación, números de orden de compra y costos de mano de obra.
* **Criterios de Entrada:** Invocación del servicio `/getReporte2pdtValPqtCert` por parte de un usuario con sesión activa y Permiso DB `28` habilitado en la plataforma.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa del operador (`RN-GLO-001`, `RN-GLO-002`).
  - Evaluar la lista de perfiles asignados; si el operador pertenece a una contratista EECC, fijar el parámetro de su empresa colaboradora para restringir la consulta (`RN-FIJ-004`).
  - Consultar en el repositorio maestro las obras paquetizadas (`po.paquetizado_fg IN (1, 2)`) en estados **Terminado [Estado ID: 4]**, **Pre-Liquidado [Estado ID: 21]** o **Terminado Incompleto [Estado ID: 22]**.
  - Realizar el cruce analítico con `pqt_solicitud_aprob_partidas_adicionales` para clasificar la situación documental del expediente (`PDT DE EXPEDIENTE`, `CON EXPEDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`) y extraer fechas operativas.
  - Realizar el cruce analítico con `solicitud_orden_compra` para asociar código de solicitud de certificación, estado de atención (`PENDIENTE`, `ATENDIDO`, `CANCELADO`) y orden de compra.
  - Inicializar las cabeceras HTTP de descarga binaria con el nombre `reporte_pdt_validar_cert.csv` y abrir el descriptor `php://output`.
  - Escribir la cabecera canónica de 14 columnas con separador tabulado y transmitir de forma continua cada tupla con codificación normalizada.
  - Registrar la transacción en la bitácora de auditoría operacional (`EXTRACTOR/REPORTE NUM2 BANDEJA VALIDACION`).
* **Resultado y Efecto de Negocio:** Entrega exitosa del archivo `reporte_pdt_validar_cert.csv` en el navegador del operador conteniendo las 14 columnas requeridas para conciliación y auditoría de validación paquetizada.
* 📌 *Traza Legacy de Verificación:* Método `generarReproteNum2CertificacionBanPdtValPqt()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getReporteNum2CertificacionBandejaValidacionPqt()` en `models/mf_extractor/M_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Bandeja de Validación de Expedientes Paquetizados:** Permite a los validadores de primer y segundo nivel detectar cuellos de botella en obras concluidas en campo pendientes de expediente técnico.
- **Gestión de Órdenes de Compra de Certificación:** Facilita el seguimiento de solicitudes de certificación en estado pendiente para la oportuna emisión de órdenes de compra en SAP.
- **Control Financiero de Contratistas:** Permite contrastar las valorizaciones y costos unitarios de mano de obra devengados en obras paquetizadas frente a los presupuestos de inversión aprobados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Descarga Exitosa del Reporte para Usuario de Telefónica (Happy Path Global)
* **Dado que** un Gestor de Obra de Telefónica con Permiso DB `28` ha iniciado sesión en la plataforma,
* **Cuando** solicita la extracción del reporte a través de la ruta `/getReporte2pdtValPqtCert`,
* **Entonces** el sistema genera y descarga el archivo `reporte_pdt_validar_cert.csv` conteniendo la información de todas las contratistas a nivel nacional con su cabecera canónica de 14 columnas delimitadas por tabulación y registra el evento en auditoría.

#### Escenario 2: Descarga Restringida para Usuario de Empresa Colaboradora (Multi-Tenant)
* **Dado que** un usuario con perfil de Contratista (`EECC [Perfil ID: 5]`) y Permiso DB `28` accede a la ruta `/getReporte2pdtValPqtCert`,
* **Cuando** el sistema procesa la solicitud de extracción,
* **Entonces** restringe automáticamente la consulta al identificador de su empresa colaboradora y emite el archivo `reporte_pdt_validar_cert.csv` conteniendo exclusivamente las obras paquetizadas asignadas a su empresa.

#### Escenario 3: Bloqueo de Acceso por Falta de Permisos (Control de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/getReporte2pdtValPqtCert` sin contar con el Permiso DB `28`,
* **Cuando** el orquestador backend valida los privilegios de la sesión,
* **Entonces** bloquea la descarga, no emite ningún archivo de datos y retorna el mensaje formal de error `MSG-FIJ-002`.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción del Cambio |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-11-02 | CoE Arquitectura & Desarrollo | Creación y homologación formal del flujo Docs-as-Code de acuerdo con los estándares canónicos de 8 secciones: tabulación de las 14 columnas exactas emitidas por backend, cruce con expedientes de validación Nivel 1/2 y órdenes de compra de certificación, integración de la lógica multi-tenant de contratistas EECC, especificación de las 28 estaciones técnicas de Red Fija, diagramas Mermaid con lenguaje 100% gerencial y alineación con la Historia de Usuario `HU-FIJ-080`. |
