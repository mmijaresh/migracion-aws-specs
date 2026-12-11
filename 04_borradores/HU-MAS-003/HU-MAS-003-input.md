---
id: HU-MAS-003
title: Gestión del Ciclo de Vida Móvil, Inactivación Lógica (Soft Delete), Reactivación y Auditoría de Movimientos
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-006
status: Validado_Funcional
priority: High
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

- **Código / ID de Historia:** `HU-MAS-003` ✅ [Dato Entregado]
- **Título de la Historia:** Gestión del Ciclo de Vida Móvil, Inactivación Lógica (Soft Delete), Reactivación y Auditoría de Movimientos ✅ [Dato Entregado]
- **Sistema Origen (Legacy):** HubLean Legacy - Módulo Mantenimiento Subproyecto ✅ [Dato Entregado]
- **Módulo Funcional:** Mantenimiento de Subproyectos / Pestaña "MÓVIL" / Ciclo de Vida y Auditoría ✅ [Dato Entregado]
- **Rol de Usuario (Como):** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE` / `idRol = 1`) ✅ [Dato Entregado]
- **Acción / Necesidad (Quiero):** Inactivar lógicamente subproyectos móviles obsoletos, reactivarlos cuando sea requerido y consultar la traza histórica completa de cambios en el modal de log. ✅ [Dato Entregado]
- **Valor / Beneficio (Para):** Prevenir la eliminación física accidental de subproyectos históricos, asegurar la inmutabilidad de la información operativa y auditar en tiempo real quién modificó cada parámetro. ✅ [Dato Entregado]

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Los subproyectos móviles están vinculados a obras históricas y órdenes de compra en ejecución; por ende, está estrictamente prohibido el borrado físico (`DELETE`) en base de datos. Se requiere un mecanismo de soft delete que inhabilite el subproyecto para nuevas asignaciones pero preserve la integridad referencial histórica, con un registro delta de auditoría.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario visualiza la bandeja de subproyectos móviles (`HU-MAS-002`) e identifica el registro a gestionar en la columna `Acciones`.
- **Paso posterior en la operación (✅ Entregado):**  
  Si se inactiva, el registro cambia su estado a `INACTIVO` y conmuta sus botones de acción. Si se reactiva, vuelve a `ACTIVO` y habilita el botón "Editar". Si se abre "Ver Log", se despliega el modal con la tabla de auditoría.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - Si `Estado = ACTIVO`: Se muestran los botones: "Ver Log", "Editar" (abre modal de configuración) e "Inactivar" (soft delete con confirmación).
  - Si `Estado = INACTIVO`: Se muestran los botones: "Ver Log" y "Reactivar" (con confirmación). **Bloqueo de edición directa**: No se permite editar un subproyecto en estado inactivo sin haberlo reactivado previamente.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Matriz de Acciones por Estado
| Estado del Registro | Botón / Acción | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- | :--- |
| **ACTIVO** | **Ver Log** | Botón Icono / Texto | Abre modal con la lista cronológica de movimientos y cambios delta del subproyecto. | ✅ [Dato Entregado] |
| **ACTIVO** | **Editar** | Botón Primario | Abre el modal de configuración técnica en modo edición (Tabs: Datos, Firmas, Opciones). | ✅ [Dato Entregado] |
| **ACTIVO** | **Inactivar** | Botón Peligro / Warning | Abre modal de confirmación `MSG-MAS-CNF-003`. Al confirmar, ejecuta la inactivación lógica (Estado: `INACTIVO`). | ✅ [Dato Entregado] |
| **INACTIVO** | **Ver Log** | Botón Icono / Texto | Abre modal de auditoría histórica para consulta de trazabilidad. | ✅ [Dato Entregado] |
| **INACTIVO** | **Reactivar** | Botón Éxito / Info | Abre modal de confirmación `MSG-MAS-CNF-004`. Al confirmar, reactiva el registro (Estado: `ACTIVO`). | ✅ [Dato Entregado] |
| **INACTIVO** | **Editar** | *Deshabilitado / Oculto* | Bloqueado completamente. Requiere reactivación previa obligatoria para ser editado. | ✅ [Dato Entregado] |

### 3.2 Modal de Auditoría ("Ver Log")
| Campo en Modal de Log | Tipo de Dato | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Fecha y Hora** | Timestamp (ISO 8601) | **Sí** | Fecha y hora exacta en la que se efectuó el cambio (`DD/MM/YYYY HH:mm:ss`). | ✅ [Dato Entregado] |
| **Usuario Responsable** | Texto (Username/Email)| **Sí** | Identificador o nombre del usuario autenticado que ejecutó la modificación. | ✅ [Dato Entregado] |
| **Acción Realizada** | Texto / Badge | **Sí** | Tipo de operación: `CREACIÓN`, `EDICIÓN`, `INACTIVACIÓN`, `REACTIVACIÓN`. | ✅ [Dato Entregado] |
| **Campo Modificado** | Texto (String) | **Sí** | Nombre del atributo o parámetro que sufrió variación. | ✅ [Dato Entregado] |
| **Valor Anterior** | Texto (String) | No | Valor previo del campo antes de la confirmación de la mutación. | ✅ [Dato Entregado] |
| **Valor Nuevo** | Texto (String) | **Sí** | Nuevo valor persistido en el subproyecto. | ✅ [Dato Entregado] |

> 🚫 **Fuera de Alcance para esta HU:** La modificación de los campos funcionales dentro del formulario de edición (se especifican en `HU-MAS-004`, `HU-MAS-005`, `HU-MAS-006`, `HU-MAS-007`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Inmutabilidad y Auditoría** | Ningún subproyecto puede ser eliminado físicamente de la base de datos (`DELETE` restringido). | ✅ [Validado] |
| **`RN-GLO-002`** | **Permisos de Ciclo de Vida** | Solo usuarios con rol administrativo pueden inactivar o reactivar subproyectos. | ✅ [Validado] |
| **`RN-GLO-006`** | **Consistencia Transaccional** | Al inactivar un subproyecto, las obras ya creadas continúan su flujo pero no se permite crear nuevos Itemplans bajo dicho subproyecto. | ✅ [Validado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Confirmación (Modal):**
  - `MSG-MAS-CNF-003`: *"¿Está seguro de que desea inactivar el subproyecto {nombre_subproyecto}? El subproyecto no estará disponible para nuevas obras."*
  - `MSG-MAS-CNF-004`: *"¿Está seguro de que desea reactivar el subproyecto {nombre_subproyecto}? Volverá a estar habilitado para la operación."*
- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-003`: *"El subproyecto {nombre_subproyecto} ha sido inactivado exitosamente."*
  - `MSG-MAS-SUC-004`: *"El subproyecto {nombre_subproyecto} ha sido reactivado exitosamente."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-ERR-003`: *"No se puede editar un subproyecto en estado INACTIVO. Debe reactivarlo previamente."*
  - `MSG-MAS-ERR-004`: *"Error al recuperar el registro de log de auditoría para el subproyecto seleccionado."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Botones de Acción y Modal de Log As-Is
* **Archivo local:** [`assets/modal_log_auditoria_subproyectos.png`](assets/modal_log_auditoria_subproyectos.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Captura del modal "Ver Log" que despliega la tabla delta con fecha, usuario, campo, valor anterior y nuevo valor, así como el comportamiento de los botones Inactivar/Reactivar en grilla.
* **Comportamiento esperado en el nuevo sistema:** Implementar componente modal responsivo con paginación interna de eventos de auditoría y confirmaciones mediante dialogs accesibles.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @mantenimiento_subproyectos_movil
Característica: Ciclo de Vida Móvil, Soft Delete, Reactivación y Bitácora Delta

  @happy_path
  Escenario: Inactivación lógica controlada de un subproyecto móvil
    Dado un subproyecto móvil en estado "ACTIVO"
    Cuando el usuario presiona "Inactivar" y confirma en el diálogo MSG-MAS-CNF-003
    Entonces el subproyecto pasa a estado "INACTIVO"
    Y bloquea y oculta la acción de edición directa hasta su reactivación
    Y registra el evento en la bitácora delta de auditoría

  @validation @negative
  Escenario: Bloqueo de edición directa en registro inactivo
    Dado un subproyecto móvil en estado "INACTIVO"
    Cuando el usuario intenta invocar la edición del registro
    Entonces el sistema rechaza la acción con el mensaje MSG-MAS-ERR-003
    Y exige reactivarlo previamente para modificar sus parámetros
```

---

## 8. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://hublean.telefonica.com.pe/mantenimiento/subproyecto#log`
- **Jira / Ticket Origen:** `MAS-REQ-003`
- **Módulo Origen:** Módulo de Mantenimiento Subproyectos (Más Despliegue)
