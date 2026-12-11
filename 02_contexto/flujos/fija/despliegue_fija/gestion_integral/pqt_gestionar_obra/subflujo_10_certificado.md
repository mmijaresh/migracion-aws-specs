---
flow_id: "FL-FIJ-RT-OBT-FORM-CERTIFICADO"
name: "Sub-Flujo Estación Certificado de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-031"
  antecessor_stories:
    - "HU-FIJ-030"
  successor_stories: []
legacy_trace:
  route: "/obtFormularioCertificado"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_certificado/C_certificado.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-003"
  - "RN-FIJ-004"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación Certificado de Obra (`/obtFormularioCertificado`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-CERTIFICADO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_certificado/C_certificado.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioCertificado`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-031`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-003`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el estado final del ciclo de vida del Itemplan, correspondiente a la confirmación de la hoja de entrada de servicios (HES SAP), recepción del número oficial de certificación contable generado por el robot SAP y cierre patrimonial definitivo de la infraestructura de Red Fija desde la consola de Gestión de Obra. La estación congela inmutablemente todo el expediente de la obra, garantizando la trazabilidad histórica de costos, planos, licencias y actas de recepción.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Auditor Financiero [110] | Jefe de Despliegue [92] | Robot SAP ERP | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Recepción de número de certificación contable | **I** | **I** | **R** | **A** (Integración WS) |
| Validación de montos y cierre de activo | **R** | **C** | **I** | **A** (Conciliación Contable) |
| Cierre inmutable de expediente en PlanObra | **A** | **R** | **I** | **A** (Transición Definitiva) |
| Consulta de constancia histórica de certificación | **R** | **R** | **I** | **A** (Generación de PDF) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** Disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el árbol de seguridad.
3. **Solicitud de Certificación Procesada:** La obra debe contar con solicitud de certificación tramitada en la estación previa (`subflujo_09_en_certificacion.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Respuestas Robot SAP:** Certificación Aprobada, Hoja de Entrada Generada, Error de Saldo, Transacción Bloqueada.
- **Tipos de Cierre Contable:** Capitalización en Activo Fijo (Capex), Gasto Operativo Liquidado (Opex).
- **Indicadores Históricos:** Fecha oficial de cierre, número de HES, costo final consolidado de la obra.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta de Constancia de Certificación
1. **Acceso al Hito Final:** El operador selecciona el hito *"Certificado"* en la barra de gestión del Itemplan.
2. **Recuperación de Datos SAP:** El sistema extrae el número de certificación contable asignado, la fecha de aprobación de la HES y el importe total pagado.
3. **Despliegue de Resumen Histórico:** Se presenta la vista inmutable con el resumen completo de todas las 10 estaciones de la obra.

### 3.2 Emisión de Constancia y Archivo Definitivo
1. **Verificación de Cierre:** El auditor comprueba que los importes certificados concuerden exactamente con las valorizaciones finales.
2. **Descarga de Expediente Integral:** Se habilita la descarga de la constancia de certificación contable y el archivo comprimido con todos los documentos sustentatorios.
3. **Sellado Inmutable:** El Itemplan queda marcado como cerrado de forma irrevocable en el repositorio de Red Fija.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Auditor Financiero [110]
    actor Jefe as Jefe de Despliegue [92]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Certificado (C_certificado)
    participant Model as Modelo Certificado (m_pqt_consulta)
    participant RobotSAP as Servicio Robot SAP ERP
    participant Repositorio as Almacen de Datos Transaccional

    RobotSAP->>Model: Retorna numero oficial de certificacion y fecha HES
    Model->>Repositorio: Registrar certificacion contable y sellar expediente
    Repositorio-->>Model: Confirmacion de actualizacion final
    
    Auditor->>UI: Accede a la estacion Certificado del Itemplan
    UI->>Ctrl: Solicitar resumen inmutable y constancia de certificacion
    Ctrl->>Model: Consultar expediente completo certificado
    Model->>Repositorio: Extraer numero de certificacion, costos y fechas
    Repositorio-->>Model: Retorna dataset historico inmutable
    Model-->>Ctrl: Informacion integral
    Ctrl-->>UI: Desplegar constancia de certificacion y resumen definitivo
    UI-->>Auditor: Visualizar obra 100% certificada y cerrada contablemente
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#lblNroCertificacionSAP` | Etiqueta Informativa | Número oficial de la certificación contable expedida en SAP ERP | Alfanumérico provisto por el robot SAP |
| `#lblFechaCertificacion` | Etiqueta Informativa | Fecha y hora en que se procesó la certificación contable en SAP | Marca temporal inmutable |
| `#lblMontoTotalCertificado` | Etiqueta Informativa | Importe total liquidado y certificado de la infraestructura | Moneda nacional (Soles) inmutable |
| `#btnDescargarConstancia` | Botón Acción | Genera y descarga la constancia oficial de certificación en PDF | Disparador de reporte digital |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Obra sin respuesta de certificación del robot SAP | `MSG-FIJ-031A` | `PENDING_ROBOT` | Soporte Técnico / TI | Muestra etiqueta de procesamiento | "La certificación se encuentra en proceso de sincronización con SAP ERP." |
| Intento de edición sobre expediente certificado | `MSG-FIJ-031B` | `RECORD_LOCKED` | Seguridad / Auditoría | Bloquea controles y notifica | "El expediente se encuentra certificado y cerrado. No admite modificaciones." |
| Error al generar constancia en formato digital | `MSG-FIJ-031C` | `PDF_GENERATION_ERROR` | Soporte Técnico / TI | Notifica alerta técnica | "Error al generar la constancia oficial de certificación." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-031D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo acceso a la constancia de certificación o descarga del expediente definitivo debe registrarse en la bitácora con usuario y marca temporal.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación Certificado solo puede alcanzarse tras la confirmación exitosa de la trama de certificación en el sistema SAP ERP.
* **RN-FIJ-003 (Correspondencia de Baremos y Precios Unitarios):** El monto final certificado debe corresponder de manera exacta con el valor liquidado en la Orden de Compra.
* **RN-FIJ-004 (Inmutabilidad del Expediente Certificado):** Una vez alcanzada la estación Certificado, el Itemplan y sus órdenes asociadas quedan bloqueadas contra cualquier alteración física o financiera.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Cierre Definitivo y Certificación Contable de Obra [HU-FIJ-031]
* **Propósito Operativo:** Administrar la recepción de certificaciones SAP, la visualización de constancias contables y el cierre inmutable de expedientes de Red Fija.
* **Criterios de Entrada:** Selección de la estación Certificado sobre una obra con tramitación SAP exitosa.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Verificar presencia de número oficial de certificación y fecha HES.
  - Sellar inmutablemente todas las estaciones de la obra en la base de datos.
  - Habilitar la emisión y descarga de la constancia digital en PDF.
* **Resultado y Efecto de Negocio:** Cierre contable y patrimonial completo de la inversión en infraestructura de Red Fija.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioCertificado` en `controllers/cf_pqt_gestion_obra_certificado/C_certificado.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comité de Cierre Patrimonial:** Incorporación definitiva del activo a los balances corporativos y activación de pólizas de seguro.
2. **Módulo de Mantenimiento Correctivo:** Transferencia formal de la infraestructura al equipo de operaciones y mantenimiento de planta.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Visualización y Descarga de Certificación Contable (Happy Path)
* **Dado que** un Auditor Financiero con Permiso DB `201` accede a la estación Certificado de una obra con certificación SAP aprobada,
* **Cuando** carga la pantalla final y solicita la descarga de la constancia,
* **Entonces** el sistema despliega el número de certificación oficial, la fecha HES y genera la constancia digital en formato `.pdf`.

#### Escenario 2: Protección contra Modificaciones Posteriores al Cierre
* **Dado que** un usuario intenta modificar partidas o datos sobre una obra en estado Certificado,
* **Cuando** ejecuta cualquier intento de persistencia,
* **Entonces** el sistema bloquea la transacción y muestra el mensaje `"El expediente se encuentra certificado y cerrado. No admite modificaciones."`.
