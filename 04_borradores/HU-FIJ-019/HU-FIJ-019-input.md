---
id: HU-FIJ-019
title: "Registro Individual de Itemplan O&M: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación"
epic: Dominio Fija / Operaciones y Mantenimiento (PO-001)
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-042
status: Draft
priority: High
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-017
  - HU-FIJ-018
  - HU-FIJ-020
---

# [INPUT BRIEF AVANZADO] HU-FIJ-019: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación

> **Estado del Documento:** Borrador Funcional - Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0 / HubLean)  
> **Fecha de Ingesta:** 2026-09-14  
> **Macro-Proceso:** `PO-001` Plan Obra 2.0 / Despliegue Fija -> Gestión O&M -> Registro de Itemplan OIM  
> **Flujo de Proceso Asociado:** `02_contexto/flujos/fija/registro_itemplan_oim.md`  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Comportamiento confirmado desde análisis funcional de la máquina de estados O&M.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Contrato REST target Spring Boot 3 pendiente de definición técnica.  

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-019` ✅ **[Dato Entregado]**
- **Título:** Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación ✅ **[Dato Entregado]**
- **Sistema Origen:** Plan Obra 2.0 / HubLean (Máquina de Estados O&M) ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> División -> Plan de Obras -> Operaciones y Mantenimiento -> Registro Obra OIM -> Máquina de Estados ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Registrador Averías / Gestor Mantenimiento ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Determinar automáticamente el estado inicial del Itemplan O&M y ejecutar la transición desatendida inmediata al estado `EN OBRA` para subproyectos de restitución de servicio urgente, o procesar la auto-adjudicación automática a la contrata para obras ordinarias sin cotización previo análisis de días de SLA ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Garantizar la atención inmediata de caídas de red y cortes de fibra sin cuellos de botella administrativos, permitiendo el ingreso inmediato de las cuadrillas a campo ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual (✅ Entregado):** Ante una avería masiva o corte de fibra, la prioridad operativa es restablecer el servicio de telecomunicaciones. El sistema cuenta con subproyectos parametrizados con bandera de pase automático. En estos casos, la obra se crea y pasa de inmediato a `EN OBRA` en la misma transacción atómica.
- **Paso previo en la operación (✅ Entregado):** Definición de la tipificación operativa y validación de reglas de cotización (`HU-FIJ-018`).
- **Paso posterior en la operación (✅ Entregado):** Establecido el estado inicial, el sistema procede a la evaluación del umbral de OC (> S/ 30.00), gestión de quiebres presupuestales SAP y auditoría zonal (`HU-FIJ-020`).
- **Premisa de Estado Operativo (✅ Entregado):** La transición desatendida a `EN OBRA` escribe directamente en la bitácora histórica de trazabilidad del Itemplan.

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Matriz de Determinación de Estado Inicial y Transiciones (`RN-FIJ-042`)

| Condición del Subproyecto | Pase Automático a Obra | Cotización Requerida | Estado Inicial Creado | Transición Inmediata Desatendida | Estado Final en Alta | Estado Auditoría |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Restitución Urgente de Servicio** | **ACTIVO** | Indiferente | `PRE-DISEÑO` | **SÍ (Directo a Obra)** | **`EN OBRA`** | ✅ **[Dato Entregado]** |
| **Proyectos Especiales con Cotización** | INACTIVO | SÍ | `PRE-REGISTRO` | NO | `PRE-REGISTRO` | ✅ **[Dato Entregado]** |
| **Ordinarios / Rutas sin Cotización** | INACTIVO | NO | `PRE-DISEÑO` | **Auto-adjudicación por SLA** | `PRE-DISEÑO` | ✅ **[Dato Entregado]** |

### 3.2 Lógica de Auto-Adjudicación a Contrata

| Paso Operativo | Acción del Sistema | Estado Auditoría |
| :--- | :--- | :---: |
| **Verificación de Estaciones** | Consulta la presencia de estaciones de FO y Coaxial (`countFOAndCoaxByItemplan`). | ✅ **[Dato Entregado]** |
| **Cálculo de Días SLA** | Obtiene los días calendario de adjudicación configurados para el subproyecto (`getDiaAdjudicacionBySubProyecto`). | ✅ **[Dato Entregado]** |
| **Adjudicación Transaccional** | Asigna la obra formalmente a la EECC resuelta por el territorio (`adjudicarItemplan`) en estado `PRE-DISEÑO` para inicio inmediato de ingeniería/campo. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio Específicas (`01_glosario/reglas_negocio/fija.md`)

- **`RN-FIJ-042` - Máquina de Estados O&M y Pase Automático Desatendido a EN OBRA para Restitución de Servicio:** El estado inicial de todo Itemplan O&M se gobierna automáticamente:
  - *Restitución de Servicio (Pase Automático):* Si el subproyecto tiene activa la bandera de pase automático (`getIdEstadoPlanCambio`), la obra nace en estado `PRE-DISEÑO` y transiciona de forma inmediata y desatendida al estado `EN OBRA` en la misma transacción atómica, registrando la bitácora de auditoría correspondiente.
  - *Obras con Cotización Previa:* Nacen en estado `PRE-REGISTRO` a la espera de aprobación formal.
  - *Obras sin Cotización Previa:* Nacen en estado `PRE-DISEÑO` y ejecutan la auto-adjudicación automática a la EECC según los días de SLA parametrizados.

---

## 5. Mensajes de Sistema (`01_glosario/dominios/fija.md`)

- **`MSG-FIJ-042`:** "Pase automático ejecutado: El Itemplan {itemplan} ha sido derivado directamente a estado EN OBRA para la restitución del servicio."
- **`MSG-FIJ-042A`:** "Auto-adjudicación completada: Obra adjudicada a la contratista {eecc} en estado PRE-DISEÑO con SLA de {dias} días."

---

## 6. Integraciones y Servicios (Target REST / OpenAPI)

| Servicio Target | Método REST | Descripción Funcional | Estado |
| :--- | :---: | :--- | :--- |
| `/api/v1/fija/oim/itemplans/{itemplan}/pase-en-obra` | `POST` | Dispara la transición desatendida a estado EN OBRA registrando la bitácora de auditoría. | ⚠️ **[FALTA AGREGAR / POR DEFINIR]** |

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
Característica: Máquina de Estados O&M, Salto Directo a EN OBRA y Auto-Adjudicación

  Escenario: Transición desatendida e inmediata a EN OBRA por avería urgente
    Dado que el gestor registra una obra para un subproyecto de restitución urgente con pase automático activo
    Cuando confirma el formulario de alta
    Entonces el sistema crea el Itemplan en estado PRE-DISEÑO
    Y ejecuta inmediatamente la transición a estado "EN OBRA" en la misma transacción
    Y emite la notificación MSG-FIJ-042 registrando el log de auditoría

  Escenario: Auto-adjudicación en estado PRE-DISENO para mantenimiento rutinario
    Dado que el subproyecto seleccionado no tiene pase automático a obra y está exento de cotización
    Cuando el sistema procesa el alta del Itemplan
    Entonces asigna el estado inicial "PRE-DISEÑO"
    Y ejecuta la auto-adjudicación automática a la contratista seleccionada calculando los días de SLA
```
