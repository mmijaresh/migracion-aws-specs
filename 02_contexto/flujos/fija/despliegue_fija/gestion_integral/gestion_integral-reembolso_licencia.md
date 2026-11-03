---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REEMBOLSO_LICENCIA"
name: "Flujo Oficial de Validación y Gestión de Reembolso Licencia"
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

# Flujo Oficial de Validación y Gestión de Reembolso Licencia (`/getBandejaReembolsoLicencia`)

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REEMBOLSO_LICENCIA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_certificacion/C_reembolso_licencia.php`  
> **Permiso DB:** Permiso DB 400 (`Validación Reembolsos`), Menú Padre `237 - Gestión Integral`. Perfiles autorizados: `ADMINISTRADOR (4)`, `GESTOR DE OBRA (92)`, `GESTOR GETEC (97)`, `SOPORTE (101)`, `TERRITORIO_INGENIERIA_SOPORTE (126)`, `TERRITORIO_INGENIERIA_GESTOR (145)`, `TI_SOPORTE (149)`  
> **Ruta Endpoint:** `/getBandejaReembolsoLicencia`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-028`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, audita y gobierna la gestión, fiscalización y validación administrativa de las solicitudes de reembolso por pagos de derechos municipales, licencias de obra civil y permisos gubernamentales asumidos por las Empresas Colaboradoras (EECC) durante la fase de ejecución de la obra en Red Fija. A través de la consola unificada `/getBandejaReembolsoLicencia`, los gestores de obra y analistas de certificación verifican la autenticidad de los comprobantes de depósito bancario (vouchers), ratifican montos económicos ante entidades públicas reguladoras, gestionan motivos de rechazo documental o liberan expedientes observados para habilitar la liquidación y emisión de Órdenes de Compra por reembolso presupuestal.

### 1.2 Alcance
Aplica transversalmente a todas las obras de Red Fija que cuenten con estaciones técnicas sujetas a trámite municipal (en particular, la estación `LICENCIA`), asegurando el estricto cumplimiento del control financiero sobre los aranceles y comprobantes emitidos antes de comprometer bolsas presupuestales PEP en el sistema financiero.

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
| `sub_gestor` | Gestor de Obra | `GESTOR DE OBRA (92)` | **A / R** | `fija:reembolso:gestionar` |
| `sub_getec` | Gestor GETEC | `GESTOR GETEC (97)` | **A** | `fija:reembolso:aprobar` |
| `sub_admin` | Administrador / Soporte | `ADMINISTRADOR (4)` / `TI_SOPORTE (149)` | **C** | `fija:reembolso:admin` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **S / R** | `fija:reembolso:transaccionar` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 400** (`Validación Reembolsos`), asignado al menú padre `237` (`Gestión Integral`) en el módulo de Red Fija (`2`). Perfiles SSOT habilitados: `ADMINISTRADOR (4)`, `GESTOR DE OBRA (92)`, `GESTOR GETEC (97)`, `SOPORTE (101)`, `TERRITORIO_INGENIERIA_SOPORTE (126)`, `TERRITORIO_INGENIERIA_GESTOR (145)` y `TI_SOPORTE (149)`.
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
* **Estados de Itemplan Relacionados:** `Diseño (2)`, `En Obra (3)`, `En Licencia (19)`, `Terminado (4)`, `Cerrado (5)`, `Cancelado (6)`.
* **Estados del Reembolso:** `Pendiente (1)`, `Validado Parcial (2)`, `Validado Total (3)`, `Aprobado por Gerente (4)`, `Aprobado por Director (5)`, `Rechazado (6)`.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Auditoría y Validación de Reembolsos
La interfaz opera bajo una modalidad única de control y fiscalización estructurada en las siguientes fases operativas:

1. **Paso 1 (Contextualización y Filtrado Operativo):**  
   El gestor ingresa a la bandeja `/getBandejaReembolsoLicencia`. El sistema inicializa los criterios de búsqueda:
   - Gerencia Operativa (`#selectGerencia`).
   - Proyecto de Inversión (`#selectProyecto`).
   - Subproyecto en cascada (`#selectSubProyecto`), actualizado reactivamente al seleccionar un proyecto.
   - Código específico de obra (`#txtItemplan`).
   - Estado de Gestión de Reembolso (`#selectEstado`).
   Al accionar el botón de búsqueda, el sistema procesa los criterios y renderiza el contenedor tabular `#contTabla` con la relación de expedientes que requieren revisión.

2. **Paso 2 (Inspección Detallada de Entidades y Comprobantes):**  
   Al interactuar con una fila específica de la grilla de reembolsos, el operador abre la ventana modal de auditoría `#modalDataEntidades`.  
   En dicha ventana se presenta el desglose pormenorizado de las entidades municipales asociadas al Itemplan:
   - RUC y razón social de la entidad pública o proveedor municipal.
   - Tipo de comprobante, número de serie y número de documento acreditado.
   - Fecha de emisión y fecha de pago bancario según voucher.
   - Montos económicos declarados (Monto Total EECC, Monto Gravamen y Monto Neto).
   - Acceso al enlace de visualización y descarga del archivo digitalizado del comprobante de pago.

3. **Paso 3 (Resolución Operativa: Ratificación, Rechazo o Liberación):**  
   Dependiendo del análisis documental realizado por el Gestor, se derivan tres alternativas de gestión:
   - **Ratificación / Aprobación:** El gestor selecciona una o varias entidades conformes y pulsa el botón `#btnUpdate` ("Ratificar"). El sistema valida que al menos una entidad haya sido marcada, computa la fecha y usuario auditor, actualiza el estado de validación en el detalle de licencias y sincroniza el estado integral de la obra.
   - **Rechazo Documental:** Si el voucher es ilegible, presenta inconsistencias de montos o carece de sustento formal, se selecciona el motivo de rechazo estandarizado y se ingresa el comentario sustentador, dejando constancia en el historial de auditoría.
   - **Liberación de Entidad:** Para expedientes previamente observados que han sido regularizados, el operador invoca la liberación de la entidad, restaurando su elegibilidad en el ciclo de certificación.

4. **Paso 4 (Consolidación y Exportación Contable):**  
   Mediante la acción del control `#btnDownloadReporte`, el usuario solicita la emisión del consolidado general de reembolsos en formato Excel, obteniendo la sábana maestra de 27 columnas contables para conciliación financiera con los sistemas de tesorería y SAP.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Reembolso Licencia"] --> B["Cargar Filtros: Gerencia, Proyecto, Subproyecto, Estado Reembolso e Itemplan"]
    B --> C["Ejecutar Consulta de Registros de Reembolso"]
    C --> D["Desplegar Grilla Principal de Reembolsos"]

    D --> E{"Seleccionar Accion Operativa en Grilla"}

    E -- "Ver Entidades y Comprobantes" --> F["Abrir Modal Entidades y Comprobantes"]
    F --> G["Inspeccionar Proveedor, RUC, Comprobante y Montos Neto/TDP"]
    G --> H{"¿Operador Autorizado para Aprobacion/Ratificacion?"}
    
    H -- "Aprobar / Ratificar Reembolso" --> I["Otorgar Visto Bueno (Gerente / Director)"]
    I --> J["Actualizar Estado de Reembolso e Integracion Presupuestal PEP"]
    J --> D

    H -- "Rechazar Solicitud" --> K["Seleccionar Motivo de Rechazo e Ingresar Sustentacion"]
    K --> L["Registrar Rechazo en Historial Reembolso"]
    L --> D

    E -- "Descargar Detalle Excel" --> M["Generar y Exportar Matriz Consolidada de Reembolsos en Hoja de Calculo"]
    M --> Z["🔴 Fin del Proceso"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / Analista Certificación
    participant FE as Consola Frontend (v_reembolso_licencia.php)
    participant BE as Controlador Orquestador (C_reembolso_licencia.php)
    participant DB as Repositorio Base de Datos PlanObra

    U->>FE: 1. Ingresa a /getBandejaReembolsoLicencia y define filtros
    FE->>BE: 2. Solicita filtrado de registros de reembolso
    BE->>DB: 3. Consulta solicitudes de reembolso y licencias por subproyecto
    DB-->>BE: 4. Retorna matriz de expedientes con importes y estados
    BE-->>FE: 5. Renderiza tabla de solicitudes en pantalla
    U->>FE: 6. Selecciona obra y pulsa Ver Entidades
    FE->>BE: 7. Solicita detalle de entidades y comprobantes por Itemplan
    BE->>DB: 8. Consulta detalle de comprobantes, vouchers y montos
    DB-->>BE: 9. Retorna desglose documental por entidad
    BE-->>FE: 10. Despliega modal de verificación de comprobantes
    U->>FE: 11. Valida entidades y confirma Ratificación de Reembolso
    FE->>BE: 12. Envía confirmación de validación de entidades
    BE->>DB: 13. Actualiza estado de validación y marca de auditoría en licencias
    DB-->>BE: 14. Confirma persistencia exitosa
    BE-->>FE: 15. Notifica ratificación conforme y refresca bandeja
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#selectGerencia` | Dropdown Select | Catálogo institucional de Gerencias de Red Fija | Permite segmentar las obras bajo supervisión territorial de la gerencia seleccionada. |
| `#selectProyecto` | Dropdown Select | Catálogo maestro de Proyectos de Red Fija | Dispara la carga dinámica del combo dependiente de subproyectos. |
| `#selectSubProyecto` | Dropdown Select | Subproyectos vinculados al proyecto seleccionado | Filtra obras adscritas a despliegues específicos que tramitan licencias municipales. |
| `#txtItemplan` | Input Alfanumérico | Código unívoco del plan de obra (13 caracteres) | Búsqueda puntual y directa del expediente técnico y sus derechos arancelarios. |
| `#selectEstado` | Dropdown Select | Catálogo maestro de Estados de Reembolso | Filtra por etapa de tramitación (Pendiente, Validado Parcial, Validado Total, Rechazado). |
| `#contTabla` | Contenedor Dinámico | Registros consolidados de reembolso | Despliega la grilla operativa principal con indicadores de montos y enlaces a modales. |
| `#modalDataEntidades` | Ventana Modal | Detalle de entidades municipales por Itemplan | Muestra RUC, razón social, número de comprobante, voucher y montos económicos. |
| `#btnUpdate` | Botón de Acción | Disparador de validación y ratificación | Valida la selección de al menos una entidad y actualiza el estado formal de reembolso. |
| `#modalLogMovimientoReembolso` | Ventana Modal | Historial de rechazos y observaciones | Permite auditar el histórico cronológico de rechazos y justificaciones ingresadas. |
| `#btnDownloadReporte` | Botón de Acción | Extractor multiformato | Genera la descarga de la matriz consolidada en formato Excel para conciliación contable. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Intento de ratificar sin seleccionar entidades** | `MSG-FIJ-001` | `Debe seleccionar por lo menos una entidad, verificar.` | Operaciones / Certificación | Bloqueo de validación | Debe seleccionar por lo menos una entidad, verificar. |
| **Código de Itemplan no especificado o inexistente** | `MSG-FIJ-002` | `No se encuentra el itemplan, verificar.` | Integridad de Datos | Bloqueo transaccional | No se encuentra el itemplan, verificar. |
| **Error en código de Itemplan al abrir modal** | `MSG-FIJ-003` | `Error de itemplan` | Frontend / Validación | Cancelación de apertura | Error de itemplan |
| **Petición de subproyectos sin remitir proyecto** | `MSG-FIJ-004` | `No llego el proyecto, verificar.` | Control de Interfaz | Cancelación de recarga | No llego el proyecto, verificar. |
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
* **Lógica de Decisión y Reglas de Negocio:**
  - Valida la existencia del usuario y su rol de certificación.
  - Ejecuta la consulta de obras que registran comprobantes de licencia pendientes de validación o con ratificaciones parciales.
  - Renderiza en `#contTabla` la grilla operativa con el código de obra, EECC responsable, montos liquidados y estado actual del reembolso.
* **Resultado y Efecto de Negocio:** Visualización completa de los expedientes de aranceles municipales para su evaluación económica por el equipo de supervisión.
* 📌 *Traza Legacy de Verificación:* Endpoints `/getBandejaReembolsoLicencia` y `/filtrarBandejaReembolsoLicencia` en `cf_certificacion/C_reembolso_licencia.php`.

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
