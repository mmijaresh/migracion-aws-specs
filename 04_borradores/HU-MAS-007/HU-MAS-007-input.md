---
id: HU-MAS-007
title: "Opciones Adicionales Móvil: Correlativo Base PEP 2 (001), Forzado de Posición 1 y Exención Sin Contrato"
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
  - HU-MAS-004
applicable_business_rules:
  - RN-GLO-001
  - RN-MAS-016
  - RN-MAS-017
status: Validado_Funcional
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `mas_despliegue` (Más Despliegue / Subproyectos Móvil)  
> **Fecha de Traspaso:** 2026-09-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, catálogos pendientes o definiciones abiertas.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-007` ✅ [Dato Entregado]
- **Título de la Historia:** Opciones Adicionales Móvil: Correlativo Base PEP 2 (001), Forzado de Posición 1 y Exención Sin Contrato ✅ [Dato Entregado]
- **Sistema Origen (Legacy):** HubLean Legacy - Módulo Mantenimiento Subproyecto / Modal Edición ✅ [Dato Entregado]
- **Módulo Funcional:** Mantenimiento de Subproyectos / Modal Configuración / Tab 3 "Opciones Adicionales" ✅ [Dato Entregado]
- **Rol de Usuario (Como):** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE` / `idRol = 1`) ✅ [Dato Entregado]
- **Acción / Necesidad (Quiero):** Parametrizar las configuraciones avanzadas del subproyecto móvil: definir el correlativo base de la estructura presupuestal PEP 2 (fijado inicialmente en `001`), forzar la posición fija de ítems en valor `1` (`PO = 1`) y marcar la opción Sin Contrato cuando aplique. ✅ [Dato Entregado]
- **Valor / Beneficio (Para):** Asegurar la compatibilidad contable con SAP WBS/PEP y permitir la creación de órdenes de compra con estructura fija sin requerir asignación contractual forzada, manteniendo la distinción frente a la gobernanza de firmas. ✅ [Dato Entregado]

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Ciertas obras de despliegue móvil poseen particularidades en la integración con SAP: requieren que la posición de la orden de compra siempre se emita con el ordinal `1` de forma fija, o utilizan una segmentación presupuestal PEP 2 con correlatividad específica que arranca en `001`. Asimismo, existen obras operadas de forma directa o interna que no demandan vinculación con una contrata homologada (`Sin Contrato`), lo cual es conceptualmente independiente de si la contrata firma o no el acta de certificación.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario finaliza la configuración técnica (`HU-MAS-004`), opciones operativas (`HU-MAS-005`) y firmas (`HU-MAS-006`), accediendo al Tab 3 "Opciones Adicionales" para completar el formulario.
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario pulsa el botón "Guardar" global del modal. El sistema valida la totalidad de pestañas, registra el log de auditoría delta y actualiza la fila correspondiente en la grilla principal (`HU-MAS-002`).
- **Premisa de Estado Operativo (✅ Entregado):**  
  - `CORRELATIVO PARA PEP 2`: Campo numérico/alfanumérico parametrizado con valor inicial obligatorio `001` (`RN-MAS-017`). ⚠️ **[PENDIENTE AMPLIACIÓN PRESUPUESTAL PEP 2]**.
  - `POSICIÓN DEL ITEM (PO = 1)`: Checkbox booleano que, al marcarse / activarse, fuerza invariablemente el valor `1` en la posición del ítem en las solicitudes de compra SAP (`RN-MAS-016`).
  - `SIN CONTRATO`: Checkbox booleano para tipificar obras que no requieren vinculación contractual con contrata marco (diferente de la exigencia de firma en el acta). ⚠️ **[PENDIENTE DEFINICIÓN EXTENSIÓN SIN CONTRATO]**.
  - ⚠️ **[ALCANCE DIFERIDO / PENDIENTE DE ACTIVACIÓN]:** El mantenimiento de proyectos macro para Más Despliegue (Tabs: Proyecto y Firmas EECC) queda expresamente fuera del alcance de este ciclo.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Campos del Tab 3: "Opciones Adicionales"
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Valor por Defecto | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **CORRELATIVO PARA PEP 2** | Input de Texto / Numérico | **Sí** | `001` | Define el correlativo base de la estructura WBS/PEP 2 en SAP. Se inicializa en `001`. | ⚠️ **[PENDIENTE AMPLIACIÓN PRESUPUESTAL PEP 2]** |
| **POSICIÓN DEL ITEM (PO = 1)**| Checkbox / Switch | No | Desmarcado | Al estar marcado / activo, fija la posición de la PO invariablemente en `1` para cualquier Itemplan hijo. | ✅ [Dato Entregado] |
| **SIN CONTRATO** | Checkbox / Switch | No | Desmarcado | Al estar marcado / activo, exime la obligatoriedad de asociar un contrato marco o contrata a la obra. | ⚠️ **[PENDIENTE DEFINICIÓN EXTENSIÓN SIN CONTRATO]** |
| **Botón GUARDAR GLOBAL** | Botón Primario (Submit) | **Sí** | - | Valida la totalidad de pestañas (Tabs 1, 2 y 3) y persiste los cambios en base de datos. | ✅ [Dato Entregado] |

> 🚫 **Fuera de Alcance para esta HU:** Mantenimiento de proyectos macro de Más Despliegue (Tabs Proyecto y Firmas EECC a nivel macro), el cual queda marcado formalmente como ⚠️ **[ALCANCE DIFERIDO / PENDIENTE DE ACTIVACIÓN]**.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría de Opciones** | Todo cambio en las opciones adicionales queda registrado en el historial delta. | ✅ [Validado] |
| **`RN-MAS-016`** | **Forzado de Posición de Ítem (`PO = 1`)** | Si la opción está marcada, todas las solicitudes de compra emitidas para este subproyecto fijan la posición en `1`. | ✅ [Validado] |
| **`RN-MAS-017`** | **Inicialización Correlativo PEP 2** | El correlativo base de la estructura presupuestal PEP 2 se inicializa en `001`. | ✅ [Validado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Confirmación:**
  - `MSG-MAS-CNF-005`: *"¿Está seguro de que desea guardar las modificaciones para el subproyecto móvil {nombre_subproyecto}?"*
- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-005`: *"La configuración del subproyecto {nombre_subproyecto} ha sido guardada exitosamente."*
- **Mensajes Informativos:**
  - `MSG-MAS-016`: *"Se ha aplicado la posición fija 1 (PO = 1) para las órdenes de compra asociadas a este subproyecto móvil."*
  - `MSG-MAS-017`: *"Correlativo PEP 2 inicializado en valor base 001 para la estructura presupuestal WBS."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-ERR-011`: *"El valor del correlativo PEP 2 es obligatorio y debe tener un formato numérico de 3 dígitos (ej: 001)."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario Tab 3 Opciones Adicionales As-Is
* **Archivo local:** [`assets/modal_subproyecto_tab3_opciones.png`](assets/modal_subproyecto_tab3_opciones.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Pestaña Tab 3 mostrando el campo de Correlativo PEP 2 (001), los checkboxes "Posición del Ítem (PO = 1)" y "Sin Contrato", junto al botón de guardado global del modal.
* **Comportamiento esperado en el nuevo sistema:** Formulario Angular con validación de máscara numérica `000` para PEP 2 y switches reactivos accesibles.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @mantenimiento_subproyectos_movil
Característica: Opciones Adicionales Móvil: PEP 2, Posición 1 y Exención Sin Contrato

  @happy_path
  Escenario: Aplicación de posición fija de ítem en solicitudes de compra SAP
    Dado que el usuario marca la opción "Posición del Ítem (PO = 1)"
    Cuando se emite una solicitud de compra o PO para este subproyecto
    Entonces el sistema fija automáticamente la posición en valor ordinal 1

  @happy_path
  Escenario: Inicialización y validación del correlativo PEP 2
    Dado que el usuario configura el campo "Correlativo para PEP 2"
    Cuando ingresa el valor base "001"
    Entonces el sistema valida el formato de 3 dígitos y lo asocia a la estructura WBS de SAP
```

---

## 8. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://hublean.telefonica.com.pe/mantenimiento/subproyecto#opciones`
- **Jira / Ticket Origen:** `MAS-REQ-007`
- **Módulo Origen:** Módulo de Mantenimiento Subproyectos (Más Despliegue)
