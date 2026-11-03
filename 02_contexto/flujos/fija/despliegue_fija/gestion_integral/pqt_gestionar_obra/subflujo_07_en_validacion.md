---
flow_id: "FL-FIJ-RT-OBT-FORM-EN-VALIDACION"
name: "Sub-Flujo Estación En Validación de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-028"
  antecessor_stories:
    - "HU-FIJ-027"
  successor_stories:
    - "HU-FIJ-029"
legacy_trace:
  route: "/obtFormularioEnValidacion"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_en_validacion/C_en_validacion.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-011"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación En Validación de Obra (`/obtFormularioEnValidacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-EN-VALIDACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_en_validacion/C_en_validacion.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioEnValidacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-028`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-011`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento de auditoría técnica integral, inspección de calidad de entregables, verificación de evidencias fotográficas en almacenamiento cloud (AWS S3) y validación en dos niveles (Nivel 1: Gabinete / Nivel 2: Calidad en Campo) para obras de Red Fija desde la consola de Gestión de Obra. La estación permite a los auditores de calidad y supervisores corporativos dictaminar la conformidad técnica del expediente o emitir observaciones fundadas, habilitando el pase de la obra a la fase de Terminado.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Auditor de Calidad / Validador [51] | Supervisor Técnico [92] | Liquidador EECC [91] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Auditoría de gabinete y evidencias AWS S3 | **R** | **C** | **I** | **A** (Repositorio Cloud) |
| Validación de segundo nivel en campo | **R** | **A** | **C** | **A** (Muestreo Técnico) |
| Dictamen de aprobación y pase a Terminado | **R** | **A** | **I** | **A** (Transición de Estado) |
| Emisión de pliego de observaciones técnicas | **R** | **I** | **I** | **A** (Reversión a Pre-Liquidado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el perfil activo.
3. **Pre-Liquidación Aprobada:** La obra debe encontrarse debidamente pre-liquidada en la estación previa (`subflujo_06_pre_liquidado.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Dictámenes de Validación:** Aprobado Nivel 1 (Gabinete), Aprobado Nivel 2 (Calidad Campo), Observado por Evidencias, Rechazado por Metrado.
- **Tipos de Evidencia Fotográfica:** Antes, Durante, Después, Rotulación de Postes, Potencia Óptica en Mufa/CTO.
- **Catálogo de Motivos de Observación:** Deficiencia de rotulado, potencia fuera de norma, falta de acta firmada.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Inspección de Evidencias y Metrados
1. **Invocación Asíncrona:** El auditor selecciona el hito *"En Validación"* en la barra de gestión del Itemplan.
2. **Carga de Evidencias:** El sistema extrae el visor fotográfico con las imágenes de obra alojadas en AWS S3.
3. **Cotejo Documentario:** Se contrastan los planos As-Built contra los metrados de mano de obra declarados.

### 3.2 Dictamen de Validación o Devolución
1. **Evaluación de Calidad:** El auditor califica cada ítem de control según los estándares de ingeniería de Red Fija.
2. **Emisión de Dictamen:** Se suscribe la aprobación de validación técnica o se documentan los hallazgos en el formulario de observaciones.
3. **Persistencia y Actualización:** El sistema actualiza el ciclo de vida, avanzando la obra a Terminado o retornándola a Pre-Liquidado.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Validador de Calidad [51]
    actor Supervisor as Supervisor Tecnico [92]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Validacion (C_en_validacion)
    participant Model as Modelo Validacion (m_pqt_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Auditor->>UI: Accede a la estacion En Validacion del Itemplan
    UI->>Ctrl: Solicitar formulario de auditoria y evidencias
    Ctrl->>Model: Consultar expediente pre-liquidado y enlaces S3
    Model->>Repositorio: Extraer metrados, actas y fotos registradas
    Repositorio-->>Model: Retorna expediente integral
    Model-->>Ctrl: Informacion consolidada
    Ctrl-->>UI: Renderizar formulario con visor de fotos y partidas
    
    alt Auditoria Tecnica Conforme
        Auditor->>UI: Dictamina aprobacion tecnica de validacion
        UI->>Ctrl: Remitir aprobacion de validacion
        Ctrl->>Model: Actualizar estado de estacion hacia Terminado
        Model->>Repositorio: Actualizar ciclo de vida de obra en base de datos
        Repositorio-->>Model: Confirmacion de actualizacion
        Model-->>Ctrl: Notificacion de transicion
        Ctrl-->>UI: Desplegar confirmacion y avanzar barra de gestion
        UI-->>Supervisor: Visualizar obra habilitada para recepcion definitiva
    else Observacion Tecnica
        Auditor->>UI: Registra pliego de observaciones y devuelve obra
        UI->>Ctrl: Remitir devolucion con observaciones
        Ctrl->>Model: Revertir hito a Pre-Liquidado
        Model->>Repositorio: Registrar hallazgos en bitacora
        Repositorio-->>Model: Confirmacion de reversion
        Model-->>Ctrl: Devolucion asentada
        Ctrl-->>UI: Notificar que la obra fue devuelta a subsanacion
        UI-->>Auditor: Visualizar estado de observacion registrado
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#btnVerFotosAWS` | Botón Acción | Despliega el modal interactivo con evidencias fotográficas | Enlaces firmados de almacenamiento AWS S3 |
| `#selectResultadoValidacion` | Dropdown Select | Selección del dictamen de auditoría (Aprobado / Observado) | Catálogo de dictámenes técnicos |
| `#txtObservacionTecnica` | Área de Texto | Detalle descriptivo de no conformidades técnicas observadas | Obligatorio si el resultado es Observado |
| `#btnAprobarValidacion` | Botón Éxito | Confirma la validación técnica y transfiere la obra a Terminado | Disparador de avance de estado |
| `#btnObservarValidacion` | Botón Warning | Devuelve el expediente a Pre-Liquidado para subsanación | Disparador de reversión con comentarios |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Devolución de obra sin registrar observaciones | `MSG-FIJ-028A` | `COMMENT_REQUIRED` | Calidad y Validación | Bloquea la acción y exige comentarios | "Debe ingresar el detalle de la observación técnica para devolver la obra." |
| Inconsistencia entre fotos y metrados de mufas | `MSG-FIJ-028B` | `AUDIT_MISMATCH` | Supervisión Técnica | Notifica al auditor y bloquea cierre | "Las evidencias fotográficas no sustentan el total de partidas valorizadas." |
| Fallo en la persistencia del dictamen | `MSG-FIJ-028C` | `DB_ERROR` | Soporte Técnico / TI | Reversa la transacción y alerta al usuario | "Error al registrar el dictamen de validación de obra." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-028D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al formulario de autenticación | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo dictamen de validación técnica, informe de no conformidad o aprobación debe consignar usuario, marca de tiempo y metadatos en la bitácora del sistema.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación En Validación solo puede operar sobre obras que cuenten con pre-liquidación debidamente aprobada.
* **RN-FIJ-010 (Registro de Actas de Recepción):** La validación técnica final exige la comprobación de que el protocolo de pruebas reflectométricas se encuentre suscrito por personal acreditado.
* **RN-FIJ-011 (Segregación de Funciones en Validación):** El auditor que emite el dictamen de validación de calidad debe pertenecer a un área independiente de la supervisión que ejecutó los trabajos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría Técnica y Validación de Entregables [HU-FIJ-028]
* **Propósito Operativo:** Administrar la inspección de evidencias de campo, verificación de metrados de obra y dictamen de calidad para autorizar el pase a Terminado.
* **Criterios de Entrada:** Selección de la estación En Validación sobre una obra debidamente pre-liquidada.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Comprobar que las fotos de obra respalden las partidas declaradas.
  - Registrar el dictamen de validación técnica conforme en la base de datos.
  - Actualizar el estado del Itemplan hacia la estación Terminado.
* **Resultado y Efecto de Negocio:** Infraestructura formalmente auditada y aprobada para cierre operativo y recepción definitiva.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioEnValidacion` en `controllers/cf_pqt_gestion_obra_en_validacion/C_en_validacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 8: Terminado (`subflujo_08_terminado.md` / `HU-FIJ-029`):** Consolidación del expediente As-Built definitivo para entrega comercial.
2. **Comité de Calidad de Red Fija:** Evaluación de métricas de rechazo por contratista y ranking de desempeño operativo.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Validación Técnica Aprobada Exitosamente (Happy Path)
* **Dado que** un Validador de Calidad con Permiso DB `201` accede a la estación En Validación de una obra pre-liquidada,
* **Cuando** comprueba las fotos en AWS S3, valida los metrados de mano de obra y emite el dictamen de aprobación técnica,
* **Entonces** el sistema registra la conformidad de calidad y avanza el estado del Itemplan a Terminado.

#### Escenario 2: Devolución Técnica por Observaciones en Evidencias
* **Dado que** el auditor detecta deficiencias en las fotos o metrados no justificados,
* **Cuando** ingresa el detalle de observaciones y confirma la devolución,
* **Entonces** el sistema registra el motivo en la bitácora y retrocede la obra a Pre-Liquidado para subsanación.
