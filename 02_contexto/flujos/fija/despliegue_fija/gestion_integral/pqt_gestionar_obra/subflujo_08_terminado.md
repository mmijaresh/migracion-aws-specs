---
flow_id: "FL-FIJ-RT-OBT-FORM-TERMINADO"
name: "Sub-Flujo Estación Terminado de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-029"
  antecessor_stories:
    - "HU-FIJ-028"
  successor_stories:
    - "HU-FIJ-030"
legacy_trace:
  route: "/obtFormularioTerminado"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_terminado/C_terminado_v2.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-012"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación Terminado de Obra (`/obtFormularioTerminado`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-TERMINADO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_terminado/C_terminado_v2.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioTerminado`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-029`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-012`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Especificar el procedimiento de recepción formal definitiva, registro de la fecha oficial de término de despliegue (`fechaEjecucion`), consolidación del expediente As-Built y habilitación de la obra para el proceso de certificación presupuestal desde la consola de Gestión de Obra. La estación sella la culminación constructiva de la infraestructura de Red Fija y activa las etapas financieras y contables de cierre de proyecto.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Jefe de Despliegue [92] | Gestor de Certificación [110] | Auditor de Calidad [51] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Verificación de validación técnica previa | **C** | **I** | **R** | **A** (Control de Requisitos) |
| Registro de fecha oficial de término de obra | **R** | **C** | **I** | **A** (Fijación de Plazos) |
| Emisión de acta de recepción definitiva | **R** | **A** | **C** | **A** (Generación Documental) |
| Pase de estación hacia En Certificación | **A** | **R** | **I** | **A** (Transición de Estado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el perfil activo.
3. **Validación Técnica Conforme:** La obra debe contar con aprobación formal en la estación En Validación (`subflujo_07_en_validacion.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Fechas Operativas:** Fecha de adjudicación, fecha de inicio físico, fecha de culminación, fecha de término oficial.
- **Tipos de Acta Definitiva:** Acta de recepción con observaciones subsanadas, acta de entrega de infraestructura activa.
- **Catálogo de Indicadores de Cumplimiento:** Días brutos de despliegue, días netos de SLA, cumplimiento de calendario contractual.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta de Expediente As-Built
1. **Acceso al Formulario:** El operador selecciona el hito *"Terminado"* en la barra de gestión del Itemplan.
2. **Compilación de Antecedentes:** El sistema recupera el historial integral de la obra: pre-diseño, diseño, licencias, avance SIOM y validación de calidad.
3. **Despliegue de Resumen de Término:** Se muestra el panel ejecutivo con los costos finales valorizados y la fecha propuesta de culminación.

### 3.2 Formalización de Término y Pase a Certificación
1. **Fijación de Fecha Oficial:** El jefe de despliegue valida y suscribe la fecha efectiva de término de los trabajos.
2. **Emisión de Conformidad:** Se adjunta el acta de recepción definitiva firmada entre la supervisión y la empresa colaboradora.
3. **Transición a Certificación:** El sistema actualiza el estado del Itemplan hacia En Certificación, notificando al equipo contable.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as Jefe de Despliegue [92]
    actor Certificador as Gestor de Certificacion [110]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Terminado (C_terminado_v2)
    participant Model as Modelo Terminado (m_pqt_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Supervisor->>UI: Accede a la estacion Terminado del Itemplan
    UI->>Ctrl: Solicitar formulario de culminacion y resumen
    Ctrl->>Model: Consultar antecedentes de validacion y fecha ejecucion
    Model->>Repositorio: Extraer estado tecnico y partidas liquidadas
    Repositorio-->>Model: Retorna resumen de obra
    Model-->>Ctrl: Informacion consolidada
    Ctrl-->>UI: Renderizar formulario con fecha de termino y costos
    
    Supervisor->>UI: Confirma fecha oficial de termino y adjunta acta final
    UI->>Ctrl: Remitir conformidad de termino
    Ctrl->>Model: Registrar fecha oficial de culminacion y sella obra
    Model->>Repositorio: Actualizar estado de ciclo hacia En Certificacion
    Repositorio-->>Model: Confirmacion de actualizacion
    Model-->>Ctrl: Transicion exitosa
    Ctrl-->>UI: Desplegar confirmacion y avanzar barra de gestion
    UI-->>Certificador: Notificar obra habilitada para certificacion financiera
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#txtFechaTerminoOficial` | Selector de Fecha | Fecha efectiva de culminación física de la infraestructura | Fecha calendario no futura |
| `#lblCostoFinalMO` | Etiqueta Informativa | Costo total liquidado de mano de obra para certificación | Monto en moneda nacional (Soles) |
| `#lblCostoFinalMAT` | Etiqueta Informativa | Costo total contabilizado de materiales imputados | Monto en moneda nacional (Soles) |
| `#filActaRecepcionDefinitiva` | Selector de Archivo | Permite cargar el acta de recepción final y As-Built definitivo | Extensiones admitidas: `.pdf`, `.zip` |
| `#btnConfirmarTerminado` | Botón Éxito | Sella la finalización de obra y avanza a En Certificación | Disparador de transición de estado |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Fecha de término posterior a la fecha actual | `MSG-FIJ-029A` | `FUTURE_DATE` | Jefatura de Despliegue | Bloquea la acción y exige fecha válida | "La fecha oficial de término no puede ser posterior a la fecha actual." |
| Falta adjuntar acta de recepción definitiva | `MSG-FIJ-029B` | `DOCUMENT_MISSING` | Control Documentario | Bloquea el guardado y resalta campo | "Debe adjuntar el acta de recepción definitiva de la obra." |
| Obra sin validación técnica aprobada | `MSG-FIJ-029C` | `INVALID_PRECONDITION` | Calidad y Validación | Impide el acceso a la estación | "La obra no cuenta con validación técnica conforme para ser terminada." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-029D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo registro de fecha de término, adjunto de actas definitivas o transición a certificación debe registrarse en la bitácora con usuario y marca temporal.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación Terminado solo puede procesarse sobre obras que hayan superado satisfactoriamente la validación técnica en gabinete y campo.
* **RN-FIJ-010 (Registro de Actas de Recepción):** El acta de recepción definitiva constituye el título legal de entrega de la red física para fines de aseguramiento y activación de garantías.
* **RN-FIJ-012 (Condición de Pase a Certificación):** La fijación de la fecha oficial de término detiene de forma definitiva el cómputo de plazos y congela las valorizaciones para auditoría contable.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Recepción Definitiva y Término Oficial de Obra [HU-FIJ-029]
* **Propósito Operativo:** Administrar la recepción final de obras de Red Fija, consolidar el expediente As-Built y habilitar el pase a certificación presupuestal.
* **Criterios de Entrada:** Selección de la estación Terminado en una obra validada técnicamente.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Verificar presencia de fecha de término coherente y acta definitiva adjunta.
  - Registrar la fecha oficial de culminación y congelar costos finales de MO y MAT.
  - Actualizar el estado del Itemplan hacia la estación En Certificación.
* **Resultado y Efecto de Negocio:** Infraestructura formalmente recibida y transferida a gestión comercial y certificación de pagos.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioTerminado` en `controllers/cf_pqt_gestion_obra_terminado/C_terminado_v2.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 9: En Certificación (`subflujo_09_en_certificacion.md` / `HU-FIJ-030`):** Emisión de actas de liquidación económica y fiscalización presupuestal.
2. **Módulo de Mantenimiento y Operaciones:** Incorporación de la red física al inventario activo para atención de averías.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Término Formal de Obra Aprobado Exitosamente (Happy Path)
* **Dado que** un Jefe de Despliegue con Permiso DB `201` accede a la estación Terminado de una obra validada,
* **Cuando** consigna la fecha oficial de culminación, adjunta el acta de recepción definitiva y confirma la terminación,
* **Entonces** el sistema registra el término oficial, congela los costos finales y avanza el estado del Itemplan a En Certificación.

#### Escenario 2: Bloqueo por Fecha de Término Futura
* **Dado que** el operador ingresa una fecha posterior al día en curso,
* **Cuando** intenta guardar la conformidad,
* **Entonces** el sistema cancela la operación y muestra la notificación `"La fecha oficial de término no puede ser posterior a la fecha actual."`.
