---
flow_id: "FL-FIJ-RT-REPMATSAPPOEEECC"
name: "Reporte SAP Materiales PO por Empresa Colaboradora"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Reportes de Materiales"
  priority: "Major"
  labels: ["fija", "reportes", "materiales", "sap", "eecc"]
  child_stories:
    - "HU-FIJ-REP-MPO-01"
legacy_trace:
  route: "/repMatSapPoEEECC"
  permission_db_id: 343
  controller: "cf_reportes_v/C_reporte_proy_pep_mat_sap_po_to_eecc.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repMatSapPoEEECC.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-REP-001"
  - "RN-FIJ-REP-002"
---

# Reporte SAP Materiales PO por Empresa Colaboradora (`/repMatSapPoEEECC`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPMATSAPPOEEECC`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_reportes_v/C_reporte_proy_pep_mat_sap_po_to_eecc.php`  
> **Permiso ID:** `343` (`Reporte SAP Materiales PO`, Permiso Padre: `239` - `Reportes`, Módulo: Paquetizado) | **Ruta:** `/repMatSapPoEEECC`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-REP-MPO-01`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-REP-001`, `RN-FIJ-REP-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer a la Gerencia de Control Presupuestal de Red Fija y Analistas de Gestión Logística una consola analítica de saldos pendientes de contabilización de materiales en órdenes de compra SAP (SAP PO), distribuidos por macroproyecto, elemento PEP y asignación a Empresas Colaboradoras (CAM, Cobra, Comfica, Dominion, Ezentis, Lari, Liteyca). Permite fiscalizar el estado del presupuesto comprometido en materiales y conciliar desfases contables entre las órdenes de compra y los cierres de obra.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Analista de Control Presupuestal (TDP) | Supervisor de Red Fija | Gestor de Contratas | HubLean Core (Sistema Orquestador) |
|---|---|---|---|---|
| Consulta y fiscalización de saldos de materiales | **R** (Responsable) | **C** (Consultado) | **I** (Informado) | **A** (Ejecutor) |
| Conciliación de órdenes de compra pendientes | **R** (Responsable) | **A** (Aprobador) | **C** (Consultado) | **I** (Informado) |
| Auditoría de corte temporal de carga PEP | **A** (Auditor) | **I** (Informado) | **I** (Informado) | **R** (Generador) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** Disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Perfil y Permiso:** Contar con el Permiso ID `343` habilitado en el árbol de seguridad del perfil activo.
3. **Carga Previa de Listado PEP:** Haber ejecutado el proceso de ingesta de elementos PEP en la plataforma analítica.

### 2.2 Catálogos de Dominio Utilizados
- **Empresas Colaboradoras Asignadas:** CAM, Cobra Perú, Comfica, Dominion, Ezentis, Lari, Liteyca.
- **Catálogo de Macroproyectos de Red Fija:** Agrupadores de inversión y despliegue de infraestructura.
- **Códigos PEP de Imputación Contable:** Clave alfanumérica de 20 caracteres estandarizada en SAP.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta Analítica y Despliegue de Saldos
1. **Acceso a la Consola:** El usuario ingresa a la vista del reporte desde el menú principal de reportes de materiales.
2. **Validación de Corte Temporal:** El sistema verifica la fecha y hora de la última carga de elementos PEP registrada en la bitácora y la presenta en el encabezado.
3. **Generación de la Grilla de Saldos:** Se estructura la matriz de proyectos y elementos PEP, calculando los saldos pendientes de contabilizar asignados a cada contratista y el total acumulado.
4. **Inspección Operativa:** El analista evalúa los montos comprometidos por contratista para gestionar las imputaciones contables pendientes.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Control Presupuestal
    participant UI as Consola Web (v_reporte_proy_pep_mat_sap_po_to_eecc)
    participant Ctrl as Controlador (C_reporte_proy_pep_mat_sap_po_to_eecc)
    participant Model as Modelo de Consulta (m_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Operador->>UI: Accede a ruta /repMatSapPoEEECC
    UI->>Ctrl: Iniciar vista y validar permisos RBAC
    Ctrl->>Model: Consultar registro de ultima carga PEP
    Model->>Repositorio: Consultar fecha de corte en bitacora
    Repositorio-->>Model: Retorna fecha y nombre de archivo procesado
    Model-->>Ctrl: Informacion de corte temporal
    Ctrl->>Ctrl: Generar estructura de grilla analitica
    Ctrl-->>UI: Renderizar vista con grilla de saldos y encabezado
    UI-->>Operador: Visualizar consola con montos por contratista y total general
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola
| Componente UI | Identificador DOM | Tipo de Control | Catálogo / Datos | Comportamiento y Validación |
|---|---|---|---|---|
| **Etiqueta Fecha Corte** | `#titleFechaReporte` | Etiqueta Informativa | Bitácora de Carga | Informa la fecha y hora de la última carga procesada o indica que no hay archivo subido. |
| **Grilla de Saldos** | `#tableReporte` | Grilla Dinámica | Saldos por Contratista | Visualiza la matriz analítica de proyectos, elementos PEP y contratistas con subtotales y total general. |

### 5.2 Estructura de la Grilla de Saldos Pendientes (11 Columnas)
| Nº | Columna de la Grilla | Tipo de Dato | Descripción Operativa de Negocio |
|:---:|:---|:---:|:---|
| 1 | `#` | Numérico | Correlativo de ordenación de filas. |
| 2 | `PROYECTO` | Texto | Denominación del macroproyecto de Red Fija. |
| 3 | `PEP` | Texto (20) | Código oficial del Elemento PEP SAP asignado. |
| 4 | `CAM` | Numérico / Moneda | Monto pendiente de contabilizar asignado a CAM. |
| 5 | `COBRA` | Numérico / Moneda | Monto pendiente de contabilizar asignado a Cobra Perú. |
| 6 | `COMFICA` | Numérico / Moneda | Monto pendiente de contabilizar asignado a Comfica. |
| 7 | `DOMINION` | Numérico / Moneda | Monto pendiente de contabilizar asignado a Dominion. |
| 8 | `EZENTIS` | Numérico / Moneda | Monto pendiente de contabilizar asignado a Ezentis. |
| 9 | `LARI` | Numérico / Moneda | Monto pendiente de contabilizar asignado a Lari. |
| 10 | `LITEYCA` | Numérico / Moneda | Monto pendiente de contabilizar asignado a Liteyca. |
| 11 | `TOTAL GENERAL` | Numérico / Moneda | Sumatoria total de saldos pendientes de contabilización por elemento PEP. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-001` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al formulario de autenticación | "Sesión caducada. Por favor inicie sesión nuevamente." |
| Usuario sin Permiso DB 343 asignado | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad / Gobernanza RBAC | Denegación de acceso y redirección a login | "Acceso denegado: No cuenta con permisos para acceder a esta opción." |
| Inexistencia de archivo o registro previo de PEP | `MSG-FIJ-003` | `WARNING_NO_DATA` | Control Presupuestal | Despliegue de etiqueta de advertencia en cabecera | "Reporte sin archivo subido..." |
| Error en consulta de consolidación contable | `MSG-FIJ-004` | `EXIT_ERROR` | Soporte Técnico / TI | Notificación de error en consola de interfaz | "Error al procesar matriz analítica de saldos pendientes." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo acceso a la consola y consumo de sus servicios analíticos debe registrar marca temporal y usuario en la bitácora del sistema.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El ingreso a la pantalla exige sesión activa y posesión del Permiso DB `343` dentro del módulo Paquetizado.
* **RN-FIJ-REP-001 (Validación Estricta de Formato PEP):** Los elementos PEP expuestos en la grilla deben responder al patrón oficial de 20 caracteres alfanuméricos estandarizado en SAP.
* **RN-FIJ-REP-002 (Integridad Temporal de Reportes Contables):** La grilla analítica debe acompañarse obligatoriamente de la marca de tiempo de la última carga de datos procesada.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Analítica de Materiales SAP PO por Contratista [HU-FIJ-REP-MPO-01]
* **Propósito Operativo:** Proporcionar una matriz de fiscalización contable de saldos pendientes de contabilizar por elemento PEP y empresa colaboradora para conciliaciones presupuestales de Red Fija.
* **Criterios de Entrada:** Acceso autorizado con Permiso DB `343` y existencia de datos en la bitácora de carga.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Recuperar el estado de corte de la última carga de elementos PEP.
  - Consolidar la sumatoria horizontal de saldos asignados a las empresas colaboradoras principales (CAM, Cobra, Comfica, Dominion, Ezentis, Lari, Liteyca) por macroproyecto y código PEP.
  - Renderizar la grilla `#tableReporte` con 11 columnas oficiales y fila de sumatoria acumulada.
* **Resultado y Efecto de Negocio:** Visibilidad inmediata de los compromisos presupuestales en materiales por contratista para auditoría contable.
* 📌 *Traza Legacy de Verificación:* Endpoint `/repMatSapPoEEECC` (método `index()`) en `controllers/cf_reportes_v/C_reporte_proy_pep_mat_sap_po_to_eecc.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités de Control Presupuestal:** Detección de desfases en órdenes de compra pendientes de liquidación con contratistas.
2. **Auditoría Financiera Interna:** Conciliación de provisiones de materiales entre el repositorio de gestión de obras y el maestro contable SAP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa de Saldos de Materiales (Happy Path)
* **Dado que** un Analista de Control Presupuestal con Permiso DB `343` accede a la ruta `/repMatSapPoEEECC`,
* **Cuando** el sistema carga la pantalla principal,
* **Entonces** se muestra la fecha del último corte de datos en la cabecera y se renderiza la grilla con las 11 columnas oficiales de proyectos, códigos PEP y empresas colaboradoras.

#### Escenario 2: Notificación de Falta de Carga de Elementos PEP
* **Dado que** no existen registros previos de carga de archivos PEP en la bitácora,
* **Cuando** el usuario ingresa al reporte,
* **Entonces** la cabecera informativa despliega el mensaje `"Reporte sin archivo subido..."` y la grilla se presenta en estado inicial vacía.
