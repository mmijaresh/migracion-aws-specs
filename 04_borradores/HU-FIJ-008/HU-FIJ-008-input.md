---
id: HU-FIJ-008
title: Inspección y Trazabilidad de Subproyectos y Capacidad por Fase asociados a Proyecto
epic: Fija / Mantenimiento de Proyectos
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_proyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-007
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-031
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información complementaria para análisis analítico.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-008` ✅ **[Dato Entregado]**
- **Título de la Historia:** Inspección y Trazabilidad de Subproyectos y Capacidad por Fase asociados a Proyecto ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** Plan de Obras / HubLean Fija ✅ **[Dato Entregado]**
- **Módulo Funcional:** Mantenimiento de Proyectos / Modal "Ver Subproyectos por Fase" ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Planificador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Consultar en una ventana modal dedicada la relación completa de subproyectos vinculados a un proyecto seleccionado, desglosados por fase anual junto con su volumen de obras planificadas y registradas ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Auditar el avance del consumo de cupos de obra por subproyecto y fase presupuestal sin salir del contexto de administración del proyecto ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Dentro de la gestión de proyectos, los planificadores necesitan verificar rápidamente cuántos subproyectos dependen de un proyecto matriz y cuál es el estado de ocupación de sus cuotas por fase anual (históricas y vigentes).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario visualiza la bandeja principal de proyectos (`HU-FIJ-007`) y presiona el botón de acción con icono de lupa/inspección en la fila deseada.
- **Paso posterior en la operación (✅ Entregado):**  
  El gestor revisa el balance planificado vs. registrado. Si detecta cuotas saturadas, puede dirigirse al módulo de subproyectos (`HU-FIJ-005`) para gestionar la ampliación de cupos.
- **Premisa de Estado Operativo (✅ Entregado):**  
  La consulta es de solo lectura (read-only) y refleja el estado consolidado de obras activas por cada subproyecto y fase.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Modal de Inspección "SUBPROYECTOS POR FASE"
- **Activación:** Se dispara desde el botón de acción "Ver Subproyectos por Fase" (icono lupa) en la grilla de proyectos.
- **Cabecera del Modal:** Muestra el nombre del Proyecto inspeccionado.
- **Grilla de Detalle (Tabla de Consulta):**
  - Buscador rápido dentro del modal para filtrar subproyectos por texto.
  - Columnas de la tabla:
    1. `ID SUBPROYECTO`: Identificador único correlativo del subproyecto hijo.
    2. `NOMBRE SUBPROYECTO`: Denominación oficial del subproyecto.
    3. `FASE`: Identificador de la fase anual (ej. 2017, 2018, ..., 2026+).
    4. `CANTIDAD PLANIFICADA`: Cupo total de obras asignadas al subproyecto en dicha fase.
    5. `CANTIDAD REGISTRADA`: Cantidad de obras efectivamente creadas y en ejecución (excluyendo canceladas).
- **Controles de Cierre:** Botón "Cerrar" / Icono de aspa (X) en cabecera para retornar a la grilla principal.

| Columna en Modal | Tipo de Dato | Comportamiento en Pantalla | Estado |
| :--- | :--- | :--- | :--- |
| **ID Subproyecto** | Numérico / Código | Solo lectura. Identificador del subproyecto. | ✅ [Dato Entregado] |
| **Nombre Subproyecto** | Texto | Solo lectura. Nombre descriptivo completo. | ✅ [Dato Entregado] |
| **Fase** | Texto / Año | Solo lectura. Año de la fase presupuestal. | ✅ [Dato Entregado] |
| **Cantidad Planificada** | Numérico Entero | Solo lectura. Meta o cupo autorizado. | ✅ [Dato Entregado] |
| **Cantidad Registrada** | Numérico Entero | Solo lectura. Obras en curso activas. Si `cantRegistrada >= cantPlanificada`, se destaca visualmente para advertir saturación de cupo. | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Consulta restringida a usuarios autenticados con rol de consulta o administración de red fija. | ✅ Validado |
| **`RN-FIJ-001`** | **Validación de Ítem Plan y Estado Operativo** | La cantidad registrada contabiliza exclusivamente obras activas en ejecución, omitiendo obras anuladas o canceladas. | ✅ Validado |
| **`RN-FIJ-023`** | **Control Bloqueante de Cupos de Obra por Fase Anual** | Muestra el estado del límite presupuestal anual que rige la creación de nuevos Itemplans. | ✅ Validado |
| **`RN-FIJ-031`** | **Parametrización Multi-Atributo de Infraestructura y Gerencia** | Solo lista subproyectos formalmente vinculados al proyecto matriz seleccionado. | ✅ Validado |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje Informativo (Sin registros):**  
  *Texto:* `"No se encontraron subproyectos asociados al proyecto seleccionado."`
- **Mensaje de Error de Carga:**  
  *Texto:* `"Error al recuperar el desglose de subproyectos y fases del proyecto. Intente nuevamente."`

---

## 6. Evidencias Visuales y Referencias

- **Disparador:** Botón lupa en la grilla de proyectos (`HU-FIJ-007`).
- **Vista:** Modal responsivo flotante con grilla de 5 columnas.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_proyectos_fija
Característica: Visor Modal de Subproyectos Asociados por Fase en Proyecto Fija

  @smoke @happy_path
  Escenario: Apertura del visor modal de subproyectos desde la grilla de proyectos
    Dado que el usuario navega en el Maestro de Proyectos Fija
    Cuando presiona el icono "Ver Subproyectos" en una fila de proyecto
    Entonces el sistema abre un modal responsivo listando los subproyectos vinculados y sus fases activas

  @happy_path
  Escenario: Visualización del estado y fases anuales de cada subproyecto hijo
    Dado el modal de subproyectos abierto para el proyecto seleccionado
    Cuando el usuario revisa el desglose tabular
    Entonces la grilla muestra el nombre del subproyecto, estado activo/inactivo y cupos asignados por fase
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 157 (`HU-FIJ-008`)
- **Jira / Requerimiento:** `REQ-FIJ-008 / HU-FIJ-008`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_proyectos.md`
