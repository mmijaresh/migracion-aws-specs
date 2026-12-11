---
flow_id: "FL-FIJ-RT-REEMBOLSO_ATENCIONMASIVAOC"
name: "Flujo Oficial de Validación y Atención Masiva de Solicitudes OC Reembolso"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
    - "HU-FIJ-002"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "Reembolso/AtencionMasivaOC"
  permission_db_id: 402
  controller: "cf_certificacion/C_bandeja_oc_reembolso.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_Reembolso_AtencionMasivaOC.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-028"
---

# Flujo Oficial de Validación y Atención Masiva de Solicitudes OC Reembolso (`Reembolso/AtencionMasivaOC`)

> **Identificador del Flujo:** `FL-FIJ-RT-REEMBOLSO_ATENCIONMASIVAOC`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_certificacion/C_bandeja_oc_reembolso.php`  
> **Permiso DB:** Permiso DB 402 (`Validación Masiva Reembolsos`), Menú Padre `237 - Gestión Integral`. Perfiles autorizados: `ADMINISTRADOR (4)`, `GESTOR DE OBRA (92)`, `GESTOR GETEC (97)`, `SOPORTE (101)`  
> **Ruta Endpoint:** `Reembolso/AtencionMasivaOC`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** , `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-028`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, audita y gobierna el procesamiento y atención masiva de solicitudes de Órdenes de Compra (OC) por concepto de reembolsos de derechos municipales, licencias y trámites arancelarios de obras de Red Fija. A través de la consola unificada `Reembolso/AtencionMasivaOC`, los validadores de certificación procesan la carga masiva mediante planilla de cálculo estandarizada (formato Excel de 9 columnas obligatorias), validan la correspondencia monetaria y presupuestal de los importes contra la base de datos de PlanObra y los registros del sistema ERP financiero (con una tolerancia máxima de S/. 1.00), registran los dictámenes jerárquicos de Director y Gerente, e imputan de manera masiva los números de Orden de Compra, Cesta, Certificación y Fechas de Depósito Bancario en las solicitudes liquidadas.

### 1.2 Alcance
Aplica transversalmente a todas las obras de Red Fija con expedientes arancelarios de la estación técnica `LICENCIA` que cuenten con solicitudes de reembolso registradas formalmente, vinculando a los analistas presupuestales de certificación, directores y gerentes aprobadores y supervisores financieros.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | GESTOR DE OBRA | GESTOR GETEC | ADMINISTRADOR | HubLean (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Descarga de Plantilla Masiva** | **A / R** | C | C | **S** (Valida Permiso DB 402) |
| **2. Carga y Validación Estructural del Archivo Excel (9 Columnas)** | **A / R** | C | I | **S** (Parsea Planilla y Comprueba Cabeceras) |
| **3. Comprobación de Importes SAP y Tolerancia Presupuestal** | **A / R** | **A** | C | **R** (Evalúa Margen S/. 1.00 vs Monto Solicitud) |
| **4. Validación Jerárquica de Gerente y Director** | **A / R** | **A** | C | **R** (Verifica Banderas de Aprobación Jerárquica) |
| **5. Ejecución Masiva de Atención de Solicitudes e Imputación OC** | **A / R** | **A** | C | **R** (Actualiza OC, Cesta, Certificación y Depósito) |
| **6. Notificación y Despliegue de Resultados Operativos** | **A / R** | I | I | **S** (Emite Resumen de Procesados y Errores) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
|:---|:---|:---|:---:|:---|
| `sub_gestor` | Gestor de Obra | `GESTOR DE OBRA (92)` | **A / R** | `fija:reembolso:gestionar` |
| `sub_getec` | Gestor GETEC | `GESTOR GETEC (97)` | **A** | `fija:reembolso:aprobar` |
| `sub_admin` | Administrador / Soporte | `ADMINISTRADOR (4)` / `SOPORTE (101)` | **C** | `fija:reembolso:admin` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **S / R** | `fija:reembolso:transaccionar` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 402** (`Validación Masiva Reembolsos`), asignado al menú padre `237` (`Gestión Integral`) en el módulo de Red Fija (`2`). Perfiles SSOT habilitados: `ADMINISTRADOR (4)`, `GESTOR DE OBRA (92)`, `GESTOR GETEC (97)` y `SOPORTE (101)`.
2. **Existencia de Solicitudes de Reembolso:** Las solicitudes ingresadas en la planilla deben existir previamente en la base de datos de PlanObra (`solicitud_orden_compra_reembolso` e `itemplan_x_solicitud_oc_reembolso`).
3. **Estructura Estricta de 9 Columnas en Planilla:** El archivo cargado debe contener con exactitud las 9 columnas obligatorias del catálogo de carga masiva: `Codigo de solicitud`, `Orden de compra`, `validado por director`, `validado por gerente`, `Cesta`, `Monto`, `Costo SAP`, `Código certificacion` y `Fecha de deposito`.
4. **Tolerancia Presupuestal de Costo SAP:** La diferencia monetaria en valor absoluto entre el importe total registrado en la solicitud y el costo consignado en el sistema contable no debe exceder de S/. 1.00 (`|monto_total - costo_sap| <= 1.00`).
5. **Regla de Validación de Director:** Para solicitudes con importe económico superior a S/. 9,999.00, se exige la confirmación expresa de validación por Director (`valida_director = 1`).

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas de Red Fija
A continuación se tabula el Catálogo Maestro de 28 Estaciones de Red Fija conforme al estándar SSOT del sistema, gobernado de manera especializada por la estación técnica `LICENCIA` (`ID: 20`):

| ID Estación | Descripción Estación | Rol y Alcance Operativo en Red Fija |
|:---:|---|---|
| `1` | DISEÑO | Levantamiento técnico inicial, ingeniería básica y planos constructivos de red. |
| `2` | COAXIAL | Infraestructura física y tendido de cable coaxial en planta externa. |
| `3` | OC COAXIAL | Obras civiles asociadas a canalización y postería para red coaxial. |
| `4` | FUENTE | Instalación y balanceo de fuentes de poder y respaldo de energía. |
| `5` | FO | Despliegue de cable de fibra óptica para distribución y alimentación. |
| `6` | OC FO | Canalizaciones subterráneas, zanjado y cámaras para tendido de fibra óptica. |
| `7` | ENERGIA | Acometidas eléctricas, tableros de protección y sistemas de energía de red. |
| `8` | MULTIPAR | Red de telefonía convencional basada en cables de pares de cobre. |
| `9` | INST. TROBA | Montaje electromecánico de nodos ópticos y trobas en campo. |
| `10` | INTEGRACION TROBA | Pruebas de encendido, calibración de señal e integración de troba a la red. |
| `11` | PIN | Despliegue técnico y equipamiento en Planta Interna / Centrales telefónicas. |
| `12` | PART. OPTICA | Instalación de divisores ópticos pasivos (splitters) y derivadores de señal. |
| `13` | UM | Construcción de última milla y conexiones de enlace directo a clientes. |
| `14` | AT. CLIENTE | Habilitación de infraestructura para entrega final y soporte a usuarios. |
| `15` | FO_ALIM | Red troncal de alimentación primaria de fibra óptica desde la central. |
| `16` | FO_DIST | Red secundaria de dispersión y distribución capilar de fibra óptica. |
| `17` | ODF | Bastidores y distribuidores generales de fibra óptica en estaciones cabecera. |
| `18` | RETIRO_CABLE | Desmantelamiento y desmontaje de cables en desuso o reordenamiento aéreo. |
| `19` | RUTA FO | Fiscalización y trazado de ruta de tendido de fibra en vía pública. |
| `20` | LICENCIA | **Estación Eje de este Proceso:** Gestión de permisos municipales, pago de tasas, aranceles y fiscalización de comprobantes para reembolso a EECC. |
| `21` | ADICIONALES_EXTRA | Trabajos técnicos no tipificados ejecutados bajo requerimiento justificado. |
| `22` | MANTENIMIENTO | Acciones correctivas y preventivas sobre infraestructura ya operativa. |
| `23` | RUTA COAX | Verificación de trayectoria y postación para cableado coaxial. |
| `24` | TRANSPORTE | Enlaces troncales de transporte y transmisión de alta capacidad. |
| `25` | POSTE | Habilitación, plantado y reforzamiento de postes de soporte aéreo. |
| `26` | INFRAESTRUCTURA | Cámaras subterráneas, ductos maestros y canalizaciones compartidas. |
| `27` | SIN TAPA | Mantenimiento preventivo por sustitución de tapas en cámaras de registro. |
| `28` | TAPA DAÑADA | Reparación urgente de cámaras públicas por rotura o deterioro de tapas. |

### 2.3 Catálogo de Estados del Plan de Obra y Estados de Solicitud de Reembolso
* **Estados de Itemplan Relacionados:** `Diseño (2)`, `En Obra (3)`, `En Licencia (19)`, `Terminado (4)`, `Cerrado (5)`, `Cancelado (6)`.
* **Estados de Solicitud de Reembolso:** `Pendiente (1)`, `Atendido (2)`, `Cancelado (3)`, `Rechazado (4)`.
* **Estados de Certificación:** `Pendiente de Certificación`, `Certificado`, `Pago Conforme`.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Atención y Validación Masiva de Reembolsos
La interfaz interactiva opera bajo una modalidad operativa de procesamiento por lotes estructurada en las siguientes fases secuenciales:

1. **Paso 1 (Descarga de Plantilla Oficial y Solicitudes Pendientes):**  
   El operador ingresa a la bandeja de atención masiva y activa el botón de descarga masiva de solicitudes. El sistema compila y exporta la relación de solicitudes de reembolso pendientes de atención junto con las 9 columnas normalizadas de cabecera.

2. **Paso 2 (Carga y Validación de Archivo Excel):**  
   El validador selecciona el archivo en formato `.xls` o `.xlsx` mediante el selector de archivos `#filePartida`.  
   Al seleccionarse el documento, el motor frontend dispara la transmisión del archivo hacia el servicio de análisis de datos. El servidor verifica:
   - Integridad del archivo y carga en memoria de las hojas de cálculo.
   - Presencia de la columna clave identificadora `Codigo de solicitud`.
   - Correspondencia exacta de las 9 columnas obligatorias.
   - Existencia de cada solicitud en la base de datos de reembolsos.
   - Evaluación de alertas: discrepancia entre monto total y costo SAP (tolerancia S/. 1.00) y verificación de duplicados.
   El sistema devuelve el conjunto de registros validados y renderiza dinámicamente la grilla `#data-table` en el contenedor `#contTabla`, marcando con alerta visual aquellas filas que presenten inconsistencias.

3. **Paso 3 (Revisión de Grilla Previa y Filtrado de Ítems Habilitados):**  
   El operador inspecciona en pantalla la tabla preliminar. Los registros que presentan condición conforme (`alert = 0`) quedan automáticamente seleccionados para ser procesados. Se muestra el botón de acción "Atender (N) items", indicando el total de expedientes listos para imputación.

4. **Paso 4 (Ejecución y Persistencia de la Atención Masiva):**  
   Al pulsar el botón de atención masiva, se transmiten los registros confirmados en formato estructurado. Para cada registro:
   - Se ratifica la aprobación de Gerente y la validación de Director (obligatoria si el monto excede S/. 9,999.00).
   - Se actualizan los datos de Orden de Compra, Cesta y Costo SAP en la solicitud y en sus licencias asociadas.
   - Se actualiza el número de certificación contable.
   - Se registra la fecha efectiva de depósito bancario.
   - Se emite la notificación de resultado con el conteo de solicitudes atendidas exitosamente y la relación de errores detectados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_validador ["1. Validador de Certificación / Reembolsos"]
        node_start["🟢 Inicio: Acceso a Consola de Atención Masiva"] --> node_auth{"¿Cuenta con Sesión Activa de Validador?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_req["Solicitar Ingreso a Módulo de Atención Masiva"]
    end

    subgraph sub_controlador ["2. Motor de Certificación y Reembolsos"]
        node_req --> node_combos["Construir Filtros de Consulta: Contratas, Promotores, Entidades"]
        node_combos --> node_view["Generar Consola de Carga Masiva"]
    end

    subgraph sub_excel ["3. Procesamiento Masivo de Solicitudes"]
        node_view --> node_upload["Subir Planilla Excel de Solicitudes de Reembolso"]
        node_upload --> node_parse{"¿Cumple con la Estructura de 9 Columnas Obligatorias?"}
        node_parse -- "No" --> node_err["Notificar Error de Estructura de Columnas"]
        node_parse -- "Sí" --> node_preview["Desplegar Grilla Previa de Validación de Reembolsos"]
        node_preview --> node_save["Ejecutar Atención Masiva de Solicitudes"]
        node_save --> node_end["🔴 Fin: Solicitudes de Reembolso Atendidas Exitosamente"]
        node_err --> node_end
        node_login --> node_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Validador de Certificación
    participant FE as Consola Frontend (v_atencion_masiva.php)
    participant BE as Controlador Orquestador (C_bandeja_oc_reembolso.php)
    participant EX as Servicio Procesador de Hojas de Calculo
    participant DB as Repositorio Base de Datos PlanObra

    U->>FE: 1. Ingresa a la consola de Atencion Masiva de Reembolsos
    FE->>BE: 2. Solicita inicializacion de bandeja y combos de consulta
    BE->>BE: 3. Comprueba permisos RBAC de usuario (Permiso DB 402)
    BE-->>FE: 4. Despliega interfaz de carga masiva y opcion de descarga de plantilla
    U->>FE: 5. Selecciona archivo Excel de reembolsos para carga
    FE->>BE: 6. Envia archivo de solicitudes para procesamiento preliminar
    BE->>EX: 7. Lee contenido del archivo y extrae matriz de datos
    EX-->>BE: 8. Retorna cabeceras y filas de solicitudes
    BE->>DB: 9. Consulta existencia de solicitudes y valida importes contra Costo SAP
    DB-->>BE: 10. Retorna informacion de validacion y tolerancias
    BE-->>FE: 11. Renderiza grilla de previsualizacion indicando registros conformes y alertas
    U->>FE: 12. Confirma procesamiento de solicitudes seleccionadas
    FE->>BE: 13. Envia lote de solicitudes aprobadas para imputacion
    BE->>DB: 14. Ejecuta persistencia de OC, Cesta, Certificacion, Deposito y Vistos Buenos
    DB-->>BE: 15. Confirma actualizacion exitosa de expedientes
    BE-->>FE: 16. Muestra notificacion de proceso masivo completado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#filePartida` | Selector de Archivo (`input[type=file]`) | Archivo Excel con extensión `.xls` o `.xlsx` | Control de selección de la plantilla de solicitudes de reembolso; dispara la lectura y carga automática al detectar el cambio de archivo. |
| `#downloadMasivo` | Enlace / Botón de Acción | Catálogo de Solicitudes Pendientes de Reembolso | Descarga la planilla consolidada con la relación de expedientes listos para atención y las 9 cabeceras oficiales. |
| `#btnLimpiarFile` | Botón de Acción (`btn-danger`) | Estado de carga del componente Vue | Limpia el archivo seleccionado, restablece los arreglos de ítems en memoria y vacía el contenedor tabular. |
| `#btnProcesarItems` | Botón de Acción (`btn-success`) | Lista de ítems conformes sin alerta (`alert = 0`) | Envía el lote de solicitudes para su actualización transaccional masiva de Órdenes de Compra, Cesta y depósitos. |
| `#contTabla` | Contenedor Dinámico (`div`) | Grilla HTML pre-renderizada por el backend | Contenedor donde se inyecta la grilla `#data-table` con las filas parseadas del archivo Excel. |
| `#data-table` | Tabla de Datos (`table-bordered`) | Columnas obligatorias de carga masiva | Visualiza el código de solicitud, orden de compra, aprobaciones de director/gerente, montos, costo SAP, código de certificación y fecha de depósito. |
| `#modalDetalleSolReembolso` | Ventana Modal | Detalle de ítems de la solicitud seleccionada | Despliega el detalle específico de la solicitud de reembolso y las licencias asociadas al expediente. |
| `#modalEnProceso` | Ventana Modal | Formulario de control de estado operativo | Permite gestionar el paso de solicitudes hacia etapas en proceso o revisión complementaria. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Discrepancia entre Monto de Solicitud y Costo SAP mayor a S/. 1.00** | `MSG-FIJ-001` | `MONTO_DISCREPANCIA_SAP` | Control Financiero / Certificación | Marca alerta en fila y excluye de lote | El importe que desea ingresar es diferente al de la solicitud. (margen permitido S./1)!! |
| **Código de Solicitud no registrado en el sistema** | `MSG-FIJ-002` | `SOLICITUD_NO_ENCONTRADA` | Integridad de Datos | Marca error en fila y bloquea atención | No se encontro la solicitud [CODIGO_SOLICITUD] |
| **Cabecera de planilla no incluye columna identificadora** | `MSG-FIJ-003` | `COLUMNA_IDENTIFICADOR_FALTANTE` | Control de Carga Masiva | Interrupción de parseo de archivo | Formato de archivo no contiene la columna Codigo de solicitud |
| **Fallo en recepción o carga temporal del archivo Excel** | `MSG-FIJ-004` | `UPLOAD_FILE_ERROR` | Infraestructura / Almacenamiento | Bloqueo de procesamiento | Error al subir el archivo al servidor para procesamiento |
| **Sesión de usuario caducada o no autenticada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Redirección a pantalla de autenticación | La sesión ha expirado, recargue la página |
| **Acceso no autorizado sin Permiso DB 402** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Denegación de acceso | Acceso denegado: no cuenta con el Permiso DB 402 para Validación Masiva Reembolsos |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md) (Secuencia Obligatoria de Estados del Itemplan):** Las obras a las que pertenecen las solicitudes de reembolso deben encontrarse en etapas activas del ciclo de vida (`Diseño`, `En Obra`, `En Licencia`), validando que no se encuentren anuladas o en estados terminales incompatibles.
* **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md) (Prerrequisito de Autenticación y Rol Activo):** El usuario debe contar con credenciales válidas y perfil autorizado con Permiso DB `402` para ingresar a la consola, parsear planillas y ejecutar la confirmación masiva de reembolsos.
* **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Ítem Plan y Estado Operativo):** Toda solicitud de reembolso procesada masivamente debe estar sustentada en un Itemplan formal de Red Fija con detalle arancelario en la estación técnica `LICENCIA`.
* **[`RN-FIJ-028`](../../../../../01_glosario/reglas_negocio/fija.md) (Kit de Licencias y Gobernanza de Permisos):** La atención económica de las órdenes de compra por reembolso exige la verificación de importes de aranceles y la ratificación de las partidas de licencias previamente declaradas ante los entes municipales.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga, Validación de Planilla Excel y Previsualización de Solicitudes (`HU-FIJ-001`)
* **Propósito Operativo:** Brindar a los validadores de certificación la funcionalidad de recepción, verificación sintáctica y auditoría preliminar de planillas masivas de órdenes de compra de reembolso, contrastando importes SAP contra montos solicitados.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `402` (`ADMINISTRADOR`, `GESTOR DE OBRA`, `GESTOR GETEC`, `SOPORTE`). Archivo en formato `.xls` o `.xlsx` seleccionado en `#filePartida` con las 9 columnas obligatorias: `Codigo de solicitud`, `Orden de compra`, `validado por director`, `validado por gerente`, `Cesta`, `Monto`, `Costo SAP`, `Código certificacion` y `Fecha de deposito`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Inspecciona el archivo y valida la existencia de la cabecera `Codigo de solicitud`.
  - Contrasta cada fila contra la tabla de solicitudes de reembolso en base de datos.
  - Computa la diferencia absoluta entre el monto total de la solicitud y el costo SAP (`|monto_total - costo_sap|`). Si supera S/. 1.00, asigna bandera de alerta (`alert = 1`) y mensaje descriptivo.
  - Verifica duplicidad de solicitudes dentro del mismo lote de carga.
  - Despliega en `#contTabla` la grilla interactiva y selecciona automáticamente para atención solo los registros conformes (`alert = 0`).
* **Resultado y Efecto de Negocio:** Previsualización estructurada del lote de reembolsos con discriminación visual de inconsistencias antes de comprometer la base de datos presupuestal.
* 📌 *Traza Legacy de Verificación:* Métodos `moduloAtencionMasiva` y `uploadAtencionMasiva` en el controlador `cf_certificacion/C_bandeja_oc_reembolso.php`.

#### Capacidad 2: Confirmación Masiva de Solicitudes e Imputación de Órdenes de Compra (`HU-FIJ-001`)
* **Propósito Operativo:** Ejecutar la persistencia transaccional del lote de solicitudes aprobadas, actualizando en bloque las órdenes de compra, cestas presupuestales, certificaciones contables y fechas de depósito bancario.
* **Criterios de Entrada:** Arreglo estructurado de solicitudes de reembolso validadas sin alertas pendientes, con números de Orden de Compra, Cesta y Costo SAP informados.
* **Lógica de Decisión y Reglas de Negocio:**
  - Valida la existencia de aprobaciones jerárquicas: registra visto bueno de Gerente y valida visto bueno de Director para montos superiores a S/. 9,999.00.
  - Actualiza la orden de compra, código de certificación contable y fecha de depósito en la solicitud de reembolso y en las entidades de licencia vinculadas.
  - Cambia el estado de atención de la solicitud hacia atendido y sincroniza el expediente económico.
  - Emite la confirmación de registros atendidos y reporta las excepciones identificadas.
* **Resultado y Efecto de Negocio:** Cierre del ciclo de reembolso con imputación contable y financiera completa de las órdenes de compra en el ecosistema de Red Fija.
* 📌 *Traza Legacy de Verificación:* Método `saveAtencionMasiva` en el controlador `cf_certificacion/C_bandeja_oc_reembolso.php` y llamadas al modelo `mf_bandeja_certi_reembolso`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Conciliación y Liquidación Financiera:** Al asignarse la Orden de Compra, certificación y depósito, las solicitudes de reembolso pasan a estado atendido, permitiendo el cruce y liquidación de cuentas por pagar en los sistemas contables centrales.
2. **Historial de Auditoría de Licencias:** Cada expediente de reembolso registra la trazabilidad del usuario validador, fecha de depósito y visto bueno jerárquico, garantizando la auditoría de pagos de tasas municipales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario Exitoso (Happy Path) - Carga y Atención Masiva Conforme
* **Dado que** el Validador de Certificación cuenta con Permiso DB `402` y dispone de la planilla Excel con 9 columnas obligatorias y datos consistentes,
* **Cuando** carga el archivo en la consola y presiona "Atender ítems",
* **Entonces** el sistema valida que las diferencias con Costo SAP sean menores o iguales a S/. 1.00, procesa las aprobaciones jerárquicas requeridas, actualiza las Órdenes de Compra, Cestas, Certificaciones y Fechas de Depósito, y notifica en pantalla la atención masiva exitosa del lote.

#### Escenario de Excepción - Discrepancia de Monto Superior a Tolerancia
* **Dado que** una fila de la planilla consigna un Costo SAP que difiere en más de S/. 1.00 respecto al monto original de la solicitud de reembolso,
* **Cuando** el sistema procesa el archivo Excel,
* **Entonces** marca la fila con alerta visual en la grilla de previsualización, emite el mensaje `MSG-FIJ-001` ("El importe que desea ingresar es diferente al de la solicitud. (margen permitido S./1)!!") y excluye automáticamente dicha solicitud del lote para evitar imputaciones erróneas.
