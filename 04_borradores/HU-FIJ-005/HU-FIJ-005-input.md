---
id: HU-FIJ-005
title: Control de Capacidad y Cupos de Obra por Fase Anual con Bloqueo Preventivo
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Requerimiento y comportamiento funcional especificado por el negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definiciones o acuerdos de integración funcional pendientes por confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-005` ✅ **[Dato Entregado]**
- **Título de la Historia:** Control de Capacidad y Cupos de Obra por Fase Anual con Bloqueo Preventivo ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** HubLean / Plan de Obras ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> Reportes -> Mantenimiento -> Subproyecto (Fija) -> Modal Tab 1: Tabla "Cantidad de Itemplan por Fase" ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Parametrizar la cuota planificada de obras para la fase anual activa (2026+), consultar el histórico inmutable de fases pasadas (2017 a 2025) y bloquear automáticamente la creación de nuevas obras cuando el conteo de obras registradas alcance el límite planificado ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Garantizar el cumplimiento estricto del presupuesto anual de obras asignado al subproyecto, impidiendo sobrecostos o creaciones descontroladas de proyectos de red fija ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Telefónica asigna un volumen anual de obras por subproyecto. Para evitar exceder las metas presupuestadas, el sistema monitorea en tiempo real la cantidad de obras creadas (excluyendo aquellas canceladas o anuladas). Al crear una nueva obra en el sistema, se valida la disponibilidad de cupo; si el cupo fue alcanzado, el sistema bloquea el alta hasta que un gestor autorizado incremente la meta planificada.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario visualiza la tabla "Cantidad de Itemplan por Fase" en la parte inferior del Tab 1 de configuración.
- **Paso posterior en la operación (✅ Entregado):**  
  - Al crear un subproyecto, la fase activa se inicializa automáticamente con la cuota asignada.
  - Al editar, el gestor actualiza el cupo planificado y confirma el guardado general.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - Fases pasadas (2017 a 2025): Solo lectura histórica. No permiten modificaciones.
  - Fase activa (2026+): Permite editar la Cantidad Planificada. La Cantidad Registrada es un contador automático de solo lectura.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Tabla "Cantidad de Itemplan por Fase"

| Fase Anual | Cantidad Planificada | Cantidad Registrada | Modo de Visualización y Comportamiento | Estado / Auditoría |
| :---: | :---: | :---: | :--- | :--- |
| **2017** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2018** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2019** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2020** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2021** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2022** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2023** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2024** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2025** | Valor numérico histórico | Conteo de obras ejecutadas | **Solo lectura:** Fila histórica cerrada. | ✅ **[Dato Entregado]** |
| **2026 (Activa)** | **Campo numérico editable** (entero >= 0) | **Conteo automático en tiempo real** (obras activas no canceladas) | **Editable:** En creación se inicializa automáticamente. En edición permite incrementar el cupo. Si la cantidad registrada alcanza la planificada, bloquea nuevas obras (`RN-FIJ-023`). | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios autenticados con perfil de planificación o administración pueden modificar cuotas por fase. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-001`** | **Validación de Ítem Plan y Estado Operativo** | Contar con cupo disponible en la fase anual es condición obligatoria para registrar una nueva obra. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-023`** | **Control Bloqueante de Cupos de Obra por Fase Anual** | Si la Cantidad Registrada alcanza o supera la Cantidad Planificada para el año activo, el sistema rechaza la creación de obras emitiendo `MSG-FIJ-023`. | ✅ **[Dato Entregado]** |

---

## 5. Mensajería del Sistema

- **Mensaje de Error (Cupo Excedido en Creación de Obra):** `MSG-FIJ-023`  
  *Texto oficial:* `"Cupo de Itemplan excedido para la fase {fase}. Cantidad registrada ({cant_reg}) ha alcanzado el límite planificado ({cant_plan})."`
- **Mensaje de Error (Planificación Menor a lo Registrado):** `MSG-FIJ-ERR-006`  
  *Texto oficial:* `"La cantidad planificada no puede ser inferior a la cantidad de obras actualmente registradas ({cant_reg})."`

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Ruta de Evidencias:** `04_borradores/HU-FIJ-005/assets/`
- **Descripción de Pantalla:** Tabla integrada en el formulario con histórico de fases en gris y fila del año en curso editable con indicador de capacidad.
- **Auditoría de Brechas:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Definir si el sistema debe emitir una advertencia preventiva cuando el cupo consumido alcance el 90%.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_subproyectos_fija
Característica: Gestión de Cupos Anuales por Fase Operativa en Subproyectos Fija

  @smoke @happy_path
  Escenario: Asignación de cupo de obras para la fase anual activa
    Dado que el gestor asigna un cupo planificado de 200 obras para la fase "2026"
    Cuando guarda la configuración del subproyecto
    Entonces el sistema registra el cupo para la fase 2026
    Y permite el alta de obras hasta dicho volumen

  @validation @negative
  Escenario: Bloqueo de creación de obra al agotarse el cupo de la fase activa
    Dado un subproyecto con un cupo de 100 obras para la fase 2026 y 100 obras registradas
    Cuando un gestor intenta registrar la obra 101
    Entonces el sistema detiene la transacción emitiendo la alerta de cupo agotado MSG-FIJ-023
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 154 (`HU-FIJ-005`)
- **Jira / Requerimiento:** `REQ-FIJ-005 / HU-FIJ-005`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_subproyectos.md`
