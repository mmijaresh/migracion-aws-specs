---
flow_id: "FL-FIJ-RT-OBT-FORM-PRE-LIQUIDADO"
name: "Sub-Flujo Estación Pre-Liquidado de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-027"
  antecessor_stories:
    - "HU-FIJ-026"
  successor_stories:
    - "HU-FIJ-028"
legacy_trace:
  route: "/obtFormularioPreLiquidado"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_pre_liquidado/C_pre_liquidacion.php"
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

# Sub-Flujo Estación Pre-Liquidado de Obra (`/obtFormularioPreLiquidado`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-PRE-LIQUIDADO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_pre_liquidado/C_pre_liquidacion.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioPreLiquidado`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-027`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-011`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento de rendición de cuentas, liquidación de partidas de mano de obra (PO MO), conciliación de metrados reales ejecutados y pre-liquidación técnica de obras de Red Fija desde la consola de Gestión de Obra. La estación permite a los liquidadores de las empresas colaboradoras remitir los metrados finales de campo y adjuntar las actas de terminación, facilitando al equipo de auditoría interna comprobar que las partidas valorizadas concuerden con los baremos autorizados antes de avanzar a la fase de validación.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Liquidador EECC [91] | Supervisor de Liquidaciones [110] | Jefe de Despliegue [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Registro de metrados ejecutados y partidas PO MO | **R** | **C** | **I** | **A** (Validación de Baremos) |
| Carga de acta de culminación y protocolo de pruebas | **R** | **C** | **A** | **A** (Control Documentario) |
| Revisión y aprobación de la pre-liquidación técnica | **I** | **R** | **A** | **A** (Transición de Estado) |
| Rechazo por inconsistencias en metrados o montos | **I** | **R** | **I** | **A** (Reapertura de Rendición) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el árbol de seguridad.
3. **Culminación Física Conforme:** La obra debe encontrarse en estado de culminación física al 100% en la estación En Obra SIOM (`subflujo_05_en_obra_siom.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Partidas de Mano de Obra (MO):** Baremos contractuales de tendido, empalmes, pruebas y obras civiles.
- **Tipos de Acta de Culminación:** Acta de recepción provisional, acta de replanteo final, protocolos reflectométricos.
- **Estados de Pre-Liquidación:** Registrado, En Revisión Técnica, Conforme, Observado.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga del Formulario de Pre-Liquidación
1. **Acceso al Hito:** El operador selecciona el hito *"Pre-Liquidado"* en la barra de gestión del Itemplan.
2. **Extracción de Partidas Autorizadas:** El sistema compila las partidas de mano de obra proyectadas y saldos disponibles.
3. **Despliegue de Grilla de Metrados:** Se visualizan los campos para ingreso de cantidades ejecutadas por cada código de baremo.

### 3.2 Registro de Cantidades y Carga de Expediente
1. **Ingreso de Metrados Finales:** El liquidador consigna las cantidades reales ejecutadas en campo.
2. **Adjunto de Actas y Protocolos:** Se sube el archivo digital con las firmas de aceptación técnica y reportes OTDR.
3. **Cálculo Económico y Persistencia:** El sistema liquida el valor monetario de la mano de obra y guarda la solicitud para revisión.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Liquidador as Liquidador EECC [91]
    actor Supervisor as Supervisor Liquidaciones [110]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Pre-Liquidacion (C_pre_liquidacion)
    participant Model as Modelo Liquidacion (m_pqt_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Liquidador->>UI: Accede a la estacion Pre-Liquidado del Itemplan
    UI->>Ctrl: Solicitar formulario de pre-liquidacion
    Ctrl->>Model: Consultar partidas autorizadas y montos PO MO
    Model->>Repositorio: Extraer partidas asignadas y baremos
    Repositorio-->>Model: Retorna catalogo de partidas y limites
    Model-->>Ctrl: Informacion consolidada
    Ctrl-->>UI: Renderizar formulario con grilla de metrados
    
    Liquidador->>UI: Ingresa cantidades ejecutadas y adjunta acta final
    UI->>Ctrl: Remitir metrados y expediente digital
    Ctrl->>Model: Validar techos presupuestales y liquidar montos MO
    Model->>Repositorio: Registrar pre-liquidacion y generar PO MO
    Repositorio-->>Model: Confirmacion de almacenamiento
    Model-->>Ctrl: Notificacion de registro
    Ctrl-->>UI: Notificar que la pre-liquidacion fue remitida
    
    Supervisor->>UI: Audita metrados y aprueba pre-liquidacion tecnica
    UI->>Ctrl: Remitir aprobacion de pre-liquidacion
    Ctrl->>Model: Actualizar estado de estacion hacia En Validacion
    Model->>Repositorio: Registrar avance de ciclo en base de datos
    Repositorio-->>Model: Confirmacion de actualizacion
    Model-->>Ctrl: Aprobacion sellada
    Ctrl-->>UI: Desplegar confirmacion y avanzar barra de gestion
    UI-->>Supervisor: Visualizar obra en estado En Validacion
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#tblPartidasMO` | Grilla Dinámica | Grilla editable para ingreso de metrados ejecutados por partida | Catálogo de partidas de mano de obra |
| `#lblTotalMontoMO` | Etiqueta Informativa | Sumatoria total valorizada de mano de obra calculada en tiempo real | Moneda nacional (Soles) calculada por baremos |
| `#filActaCulminacion` | Selector de Archivo | Permite adjuntar el acta de recepción final y pruebas reflectométricas | Obligatorio; extensiones: `.pdf`, `.zip` |
| `#btnGuardarPreLiquidacion` | Botón Primario | Guarda y remite los metrados ejecutados para revisión de auditoría | Disparador de persistencia transaccional |
| `#btnAprobarPreLiquidacion` | Botón Éxito | Concede la conformidad técnica y avanza a En Validación | Disparador de avance de estación |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Falta adjuntar acta de culminación técnica | `MSG-FIJ-027A` | `FILE_REQUIRED` | Liquidaciones EECC | Bloquea la acción y exige el archivo | "Debe adjuntar el acta de culminación física de la obra." |
| Monto valorizado excede techo de Mano de Obra | `MSG-FIJ-027B` | `OVER_BUDGET` | Control Presupuestal | Alerta al usuario y bloquea aprobación | "El importe de liquidación de MO excede el presupuesto autorizado." |
| Metrado en valor cero o negativo | `MSG-FIJ-027C` | `VALUE_ERROR` | Liquidaciones EECC | Resalta la celda y previene persistencia | "Las cantidades ejecutadas deben ser valores numéricos positivos." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-027D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo registro de metrados, aprobación o rechazo de liquidación debe consignar usuario, marca de tiempo y metadatos en la bitácora del sistema.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación de Pre-Liquidado solo puede habilitarse sobre obras que hayan alcanzado el 100% de ejecución física en la estación En Obra SIOM.
* **RN-FIJ-010 (Registro de Actas de Recepción):** La pre-liquidación técnica requiere de forma obligatoria la suscripción digital o escaneada del acta de recepción provisional por parte de la supervisión de campo.
* **RN-FIJ-011 (Segregación de Funciones en Liquidación):** El auditor que aprueba la pre-liquidación no puede haber sido el mismo usuario que registró las cantidades de metrado.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Pre-Liquidación y Conformación de Partidas PO MO [HU-FIJ-027]
* **Propósito Operativo:** Administrar la rendición de metrados finales de mano de obra, el cálculo de valorizaciones de baremos y la aprobación técnica previa a la validación de expedientes.
* **Criterios de Entrada:** Selección de la estación Pre-Liquidado sobre una obra con cierre físico al 100%.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Verificar presencia de metrados positivos y adjunto de acta de culminación válida.
  - Liquidar los montos de mano de obra respetando techos contractuales.
  - Avanzar el estado del Itemplan hacia la estación En Validación.
* **Resultado y Efecto de Negocio:** Expediente técnico liquidado y cálculo oficial de costos para comités de fiscalización de pagos.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioPreLiquidado` en `controllers/cf_pqt_gestion_obra_pre_liquidado/C_pre_liquidacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 7: En Validación (`subflujo_07_en_validacion.md` / `HU-FIJ-028`):** Revisión documental de segundo nivel para dictamen definitivo de terminación.
2. **Control Financiero:** Generación de provisiones de pago de mano de obra en sistemas contables.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Aprobación Exitosa de Pre-Liquidación Técnica (Happy Path)
* **Dado que** un Supervisor de Liquidaciones con Permiso DB `201` accede a la estación Pre-Liquidado de una obra con cierre físico de campo,
* **Cuando** valida los metrados de mano de obra, comprueba el acta de culminación adjunta y aprueba la pre-liquidación,
* **Entonces** el sistema registra la conformidad técnica, genera la orden de pago de MO y transfiere el Itemplan a la estación En Validación.

#### Escenario 2: Rechazo por Falta de Acta de Culminación
* **Dado que** el liquidador intenta confirmar la rendición sin adjuntar el documento de acta,
* **Cuando** acciona el botón de guardar,
* **Entonces** el sistema cancela la operación y despliega el mensaje `"Debe adjuntar el acta de culminación física de la obra."`.
