---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_VALIDACION_REEMBOLSOS"
name: "Flujo Oficial de Validación Reembolsos"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getBandejaReembolsoLicencia"
  permission_db_id: 400
  controller: "cf_certificacion/C_reembolso_licencia.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getBandejaReembolsoLicencia.md"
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

# Flujo Oficial de Validación Reembolsos (`/getBandejaReembolsoLicencia`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_VALIDACION_REEMBOLSOS`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_certificacion/C_reembolso_licencia.php`  
> **Permiso DB:** Permiso DB 400 (`Validación Reembolsos`), Menú Padre `237 - Gestión Integral`. Perfiles autorizados: `ADMINISTRADOR` (4), `GESTOR DE OBRA` (92), `GESTOR GETEC` (97), `SOPORTE` (101), `TERRITORIO_INGENIERIA_SOPORTE` (126), `TERRITORIO_INGENIERIA_GESTOR` (145), `TI_SOPORTE` (149)  
> **Ruta Endpoint:** `/getBandejaReembolsoLicencia`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-028`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, audita y gobierna la fiscalización, control administrativo y validación unitaria de comprobantes de pago y solicitudes de reembolso por concepto de tasas y permisos de licencias asumidos por las Empresas Colaboradoras (EECC) o contratistas durante la fase constructiva en proyectos de Red Fija. A través de la consola unificada `/getBandejaReembolsoLicencia`, los gestores de obra y analistas de certificación revisan individualmente los comprobantes de depósito bancario (vouchers), ratifican montos económicos ante entidades públicas reguladoras, gestionan motivos de rechazo documental o liberan expedientes observados para habilitar la liquidación y posterior emisión de Órdenes de Compra por reembolso presupuestal.

### 1.2 Alcance
Aplica a todos los proyectos y obras de Red Fija sujetas a trámites municipales y gubernamentales (estación técnica `LICENCIA`), asegurando el estricto cumplimiento del control financiero sobre los aranceles y comprobantes emitidos antes de comprometer bolsas presupuestales en el sistema financiero.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | GESTOR DE OBRA | GESTOR GETEC | ADMINISTRADOR | HubLean (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Consulta y Filtrado de Solicitudes de Reembolso** | **A / R** | C | C | **S** (Valida Permiso DB 400) |
| **2. Inspección de Comprobantes y Vouchers en Modal** | **A / R** | C | I | **S** (Renderiza Datos de Entidad) |
| **3. Validación y Ratificación de Reembolso** | **A / R** | **A** | C | **R** (Actualiza Estado de Reembolso) |
| **4. Registro de Rechazo Documental con Sustento** | **A / R** | C | I | **R** (Persiste Historial de Rechazo) |
| **5. Liberación de Entidad Observada** | **A / R** | C | C | **R** (Restaura Estado de Entidad) |
| **6. Exportación de Matriz Consolidada Contable** | **A / R** | I | I | **S** (Genera Archivo Excel Oficial) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
|:---|:---|:---|:---:|:---|
| `sub_gestor` | Gestor de Obra | `GESTOR DE OBRA` (92) | **A / R** | `fija:reembolso:gestionar` |
| `sub_getec` | Gestor GETEC | `GESTOR GETEC` (97) | **A** | `fija:reembolso:aprobar` |
| `sub_admin` | Administrador / Soporte | `ADMINISTRADOR` (4) / `TI_SOPORTE` (149) | **C** | `fija:reembolso:admin` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **S / R** | `fija:reembolso:transaccionar` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 400** (`Validación Reembolsos`), asignado al menú padre `237` (`Gestión Integral`) en el módulo de Red Fija (`2`). Perfiles SSOT habilitados: `ADMINISTRADOR` (4), `GESTOR DE OBRA` (92), `GESTOR GETEC` (97), `SOPORTE` (101), `TERRITORIO_INGENIERIA_SOPORTE` (126), `TERRITORIO_INGENIERIA_GESTOR` (145) y `TI_SOPORTE` (149).
2. **Existencia del Itemplan:** La obra debe encontrarse registrada formalmente en `planobra` y poseer expedientes asociados en `itemplan_estacion_licencia_det`.
3. **Estado de Reembolso Inicial:** Las entidades de licencia deben haber sido registradas previamente por la contrata con sus respectivos comprobantes y encontrarse en estado pendiente de validación (`idEstadoReembolso = 3` o pendiente de verificación de entidades).
4. **Vigencia de PEP Presupuestal:** Para la posterior generación de solicitud de Orden de Compra, el subproyecto debe disponer de saldos en bolsas presupuestales activas en `bolsa_pep` y `sap_detalle`.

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

### 2.3 Catálogo de Estados del Plan de Obra y Estados de Reembolso
* **Estados de Itemplan Relacionados:** `Diseño` (2), `En Obra` (3), `En Licencia` (19), `Terminado` (4), `Cerrado` (5), `Cancelado` (6).
* **Estados del Reembolso:** `Pendiente` (1), `Validado Parcial` (2), `Validado Total` (3), `Aprobado por Gerente` (4), `Aprobado por Director` (5), `Rechazado` (6).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Unificada: Consola de Filtrado y Grilla Operativa de Solicitudes
La consola opera mediante una vista principal sin pestañas horizontales (`v_reembolso_licencia.php`), estructurada en una barra de filtros superior, un panel dinámico de resultados tabulares y modales emergentes para el desensamblado documental:

1. **Parámetros de Búsqueda:** El usuario selecciona Gerencia, Proyecto, Subproyecto, Itemplan específico y Estado de Reembolso (por defecto, estado `Validado Total` / ID: 3 o todos los estados).
2. **Ejecución de Búsqueda:** Al accionar el botón de búsqueda, el sistema invoca de forma asíncrona la consulta en base de datos consolidando importes, EECC asignada y estado documental.
3. **Despliegue de Resultados:** La grilla renderiza las columnas operativas: Itemplan, Subproyecto, EECC, Monto Total Solicitado, Monto Validado, Estado de Reembolso y Acciones.

### 3.2 Modalidad de Interacción Modal: Auditoría y Ratificación de Entidades
Al pulsar la acción de apertura sobre una fila de la grilla, el sistema despliega la modal emergente `#modalDataEntidades` asociada al Itemplan:

1. **Carga Documental:** Se recupera el desglose de todas las entidades públicas asociadas a la estación de licencias (Municipalidades, Ministerios, Entidades Reguladoras).
2. **Inspección de Vouchers:** Por cada entidad, el gestor visualiza:
   - Tipo de Documento (Factura o Boleta).
   - RUC / Razón Social de la Entidad emisora.
   - Número de Comprobante y Fecha de Emisión.
   - Monto Total declarado y Comprobante de Pago escaneado (enlace de descarga / visualización).
   - Historial de rechazos previos (si existen observaciones anteriores).
3. **Decisión Operativa:**
   - **Ratificación:** El operador marca las casillas de verificación de las entidades conformes y pulsa el botón "Ratificar". El sistema persiste la validación individual, actualiza el estado general del Itemplan en `planobra` y refresca la bandeja.
   - **Rechazo / Observación:** Si se detectan inconsistencias en montos o comprobantes no legibles, se selecciona el motivo tipificado en el catálogo y se ingresa la sustentación técnica para registrar el rechazo.
   - **Liberación:** Si un expediente fue previamente rechazado o bloqueado y cuenta con subsanación documental, el analista procede con la liberación formal de la entidad.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Validación Reembolsos"] --> nav_reg["🖥️ Acceso a /getBandejaReembolsoLicencia"]
    nav_reg --> cons_reemb["🔍 Buscar Solicitud de Reembolso por EECC e Itemplan"]
    cons_reemb --> aud_vouchers["📄 Auditar Vouchers y Comprobantes de Pago Municipal"]
    aud_vouchers --> dec_vouch{"¿Vouchers Conformes y Validados?"}
    dec_vouch -->|Sí| app_reemb["✅ Aprobar Reembolso para Liquidación"]
    dec_vouch -->|No| obs_reemb["❌ Observar Reembolso por Inconsistencia"]
    app_reemb --> end_ok["🔴 Fin: Reembolso Aprobado"]
    obs_reemb --> end_ok
```

### 4.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / Usuario
    participant FE as Consola Frontend (v_reembolso_licencia.php)
    participant BE as Controlador Orquestador (C_reembolso_licencia.php)
    participant DB as Modelo SQL (mf_reembolso / Base de Datos Repositorio)

    U->>FE: 1. Navega a /getBandejaReembolsoLicencia e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Procedimientos de Consulta
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Filtrado y Control Superior (Vista Principal)
| Control UI | Identificador (`id` / `name`) | Tipo de Componente | Origen de Datos / Catálogo | Comportamiento Funcional |
|---|---|---|---|---|
| Gerencia | `selectGerencia` / `idGerencia` | Selector desplegable | `gerencia` (Activas) | Filtra proyectos según la gerencia seleccionada. |
| Proyecto | `selectProyecto` / `idProyecto` | Selector desplegable | `proyecto` (Activos) | Desencadena recarga dinámica de subproyectos vía AJAX. |
| Subproyecto | `selectSubProyecto` / `idSubProyecto` | Selector desplegable | `subproyecto` | Segmenta las obras por tipología y subproyecto. |
| Estado Reembolso | `selectEstado` / `estado` | Selector desplegable | `estado_reembolso` | Filtra por estado del flujo (Pendiente, Validado, etc.). |
| Itemplan | `txtItemplan` / `item` | Campo de texto | Entrada manual | Búsqueda directa por código unívoco de obra (13 caracteres). |
| Botón Filtrar | `btnFiltrar` | Botón primario | N/A | Ejecuta la consulta y renderiza la grilla en `#contTabla`. |
| Botón Exportar | `btnDownloadReporte` | Botón de exportación | N/A | Invoca generación de reporte consolidado en hoja de cálculo Excel. |

### 5.2 Controles de Ventana Modal de Entidades (`#modalDataEntidades`)
| Control UI | Identificador (`id` / `name`) | Tipo de Componente | Origen de Datos / Catálogo | Comportamiento Funcional |
|---|---|---|---|---|
| Casilla Seleccionar Todos | `checkBoxAll` | Casilla de verificación | N/A | Marca o desmarca todas las entidades disponibles para validación. |
| Casilla de Entidad | `checkEntidad[]` | Casilla de verificación | `rel_itemplan_estacion_licencia_det_reembolso` | Selecciona entidad específica para su ratificación. |
| Botón Ratificar | `btnUpdate` | Botón de confirmación | N/A | Envía matriz JSON con entidades aprobadas para confirmación transaccional. |
| Botón Historial | `btnLogRechazo` | Botón de auditoría | `historial_reembolso_rechazo` | Abre modal secundaria con el log histórico de rechazos previos. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Intento de ratificación sin seleccionar entidades** | `MSG-FIJ-001` | `EMPTY_ENTITIES_SELECTION` | Gestión de Obra / EECC | Bloqueo de transacción | Debe seleccionar por lo menos una entidad, verificar. |
| **Identificador de Itemplan no remitido o inexistente** | `MSG-FIJ-002` | `NULL_ITEMPLAN_REFERENCE` | Gestión de Obra / Sistema | Interrupción de proceso | No se encuentra el itemplan, verificar. |
| **Error en apertura modal de detalle sin obra válida** | `MSG-FIJ-003` | `INVALID_ITEMPLAN_MODAL` | Gestión de Obra / Control | Cancelación de apertura modal | Error de itemplan |
| **Fallo en persistencia transaccional al actualizar banderas** | `MSG-FIJ-004` | `DB_TRANSACTION_ROLLBACK` | Arquitectura / Base de Datos | Reversión de cambios | Error al actualizar la validación del reembolso de licencia |
| **Petición de subproyectos sin especificar proyecto base** | `MSG-FIJ-005` | `MISSING_PROJECT_PARAM` | Gestión de Obra / Interfaz | Cancelación de recarga | No llego el proyecto, verificar. |
| **Sesión de usuario caducada o no autenticada** | `MSG-GLO-002` | `NO_ACTIVE_SESSION` | Seguridad / Core RBAC | Bloqueo de navegación | La sesión ha expirado, recargue la página |
| **Acceso no autorizado sin Permiso DB 400** | `MSG-GLO-001` | `PERMISSION_DENIED` | Seguridad / Autorización | Denegación de acceso | Acceso denegado: no cuenta con el Permiso DB 400 para Validación Reembolsos |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md) (Secuencia Obligatoria de Estados del Itemplan):** La obra debe respetar la transición autorizada de estados en `planobra`, garantizando que solo expedientes en fases de diseño, licencia u obra puedan gestionar reembolsos económicos.
* **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md) (Prerrequisito de Autenticación y Rol Activo):** El operador debe contar con credenciales válidas y perfil autorizado con Permiso DB `400` para auditar, ratificar comprobantes o liberar entidades observadas.
* **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Ítem Plan y Estado Operativo):** Todo registro sometido a reembolso debe corresponder a un Itemplan preexistente y no revocado en la base central de Red Fija.
* **[`RN-FIJ-028`](../../../../../01_glosario/reglas_negocio/fija.md) (Kit de Licencias y Gobernanza de Permisos):** Al incorporarse la estación técnica de Licencias en el subproyecto, el sistema vincula el catálogo oficial de partidas de aranceles y condiciona la emisión de certificaciones económicas a la previa ratificación de comprobantes de pago.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta, Filtrado y Auditoría Tabular de Solicitudes de Reembolso (`HU-FIJ-001`)
* **Propósito Operativo:** Proveer una consola centralizada para la búsqueda, segmentación territorial y fiscalización de solicitudes de reembolso por licencias municipales asumidas por las contratas en proyectos de Red Fija.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `400` (`GESTOR DE OBRA`, `GESTOR GETEC`, `ADMINISTRADOR`, `TI_SOPORTE`). Parámetros de consulta en `#selectGerencia`, `#selectProyecto`, `#selectSubProyecto`, `#txtItemplan` y `#selectEstado`.
* **Lógica de Decisión:**
  - Valida la existencia del usuario y su rol de certificación.
  - Ejecuta la consulta de obras que registran comprobantes de licencia pendientes de validación o con ratificaciones parciales.
  - Renderiza en `#contTabla` la grilla operativa con el código de obra, EECC responsable, montos liquidados y estado actual del reembolso.
* **Resultado y Efecto:** Visualización completa de los expedientes de aranceles municipales para su evaluación económica por el equipo de supervisión.
* **Traza Legacy:** Endpoints `/getBandejaReembolsoLicencia` y `/filtrarBandejaReembolsoLicencia` en `cf_certificacion/C_reembolso_licencia.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Aprobación de Órdenes de Compra por Reembolso:** Una vez que todas las entidades de un Itemplan son ratificadas (`idEstadoReembolso = 3`), el expediente queda habilitado para la creación y atención masiva de Órdenes de Compra presupuestales.
2. **Conciliación Presupuestal SAP:** La aprobación final del reembolso impacta los saldos disponibles en las bolsas presupuestales PEP de cada subproyecto, garantizando la trazabilidad entre el desembolso a la EECC y el gasto liquidado.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario Exitoso (Happy Path) - Ratificación Conforme de Comprobante
* **Dado que** el Gestor de Obra ha filtrado y localizado un Itemplan con licencias pendientes de validación,
* **Cuando** abre la modal de entidades, verifica que el comprobante y el voucher bancario coinciden en importe con el arancel municipal exigido, selecciona la entidad y pulsa "Ratificar",
* **Entonces** el sistema actualiza el estado de la entidad a validado, registra la fecha y usuario de auditoría, recalcula el estado general de la obra y refresca la bandeja operativa informando la ratificación exitosa.

#### Escenario de Excepción - Rechazo por Inconsistencia Documental
* **Dado que** el voucher adjunto presenta un monto discrepante o no cuenta con sello de recepción municipal legible,
* **Cuando** el analista selecciona el motivo de rechazo en la interfaz e ingresa la justificación técnica,
* **Entonces** el sistema persiste la observación en el historial de movimientos, marca la entidad como rechazada y bloquea la certificación de la obra hasta su correspondiente regularización o liberación formal.
