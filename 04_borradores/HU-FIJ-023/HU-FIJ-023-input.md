---
id: HU-FIJ-023
title: Mantenimiento y Tipificación de Motivos de Quiebre de Robot RPA
epic: PO-001
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT"
bounded_context: Mantenimiento Operativo y Reglas de Automatización RPA
shared_dependencies:
  - HU-USR-001
  - HU-FIJ-001
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-047
status: Draft
priority: Alta
---

# Borrador de Historia de Usuario: Mantenimiento y Tipificación de Motivos de Quiebre de Robot RPA

---

## Sección 1: Identificación y Propósito de Negocio

* **Como:** Gestor de Automatización RPA / Administrador de Red Fija.
* **Quiero:** Disponer de la consola de mantenimiento para la matriz de equivalencias y tipificaciones de quiebre del robot RPA.
* **Para:** Administrar la vinculación entre la nomenclatura literal emitida por el bot de automatización de OC/GETEC, su motivo de quiebre maestro equivalente, y definir el alcance de la excepción (si gatilla interrupción a nivel de Itemplan o de Orden de Compra OC), garantizando que el bot procese y encause correctamente las obras en quiebre.
* **Sistema Origen / Contexto Target:** HubLean Red Fija / Mantenimiento de Quiebres Robot RPA (Migración AWS Cloud Target: Angular 18+ / Spring Boot 3).
* **Módulo Funcional:** Mantenimiento y Automatización RPA.

---

## Sección 2: Contexto Operativo y Flujo del Proceso

* **Pasos Previos:**
  1. Autenticación exitosa en la plataforma con perfil autorizado (`Gestor de Quiebres` o `Administrador`).
  2. Navegación al módulo de Mantenimiento de Quiebres Robot RPA.
* **Flujo Operativo Asociado:** `FLUJO-FIJ-MOTIVOS-QUIEBRE` en `02_contexto/flujos/fija/mantenimiento_motivos_quiebre_robot.md`.
* **Pasos Posteriores:**
  1. Evaluación automática por el bot RPA para encausar obras e Itemplans en quiebre según la nomenclatura y motivo configurado.
  2. Aplicación de reglas de interrupción en Itemplan u Orden de Compra (OC).

---

## Sección 3: Comportamiento de Pantalla y Matriz de Controles UI

### 3.1 Grilla Principal de Tipificaciones Robot RPA (DataTable)
* **DataTable Robot:** Muestra los registros de equivalencias con las siguientes columnas:
  - `ID Tipificación`
  - `Nomenclatura del Robot` (ej: "El precio unitario de la web no corresponde al del archivo")
  - `Motivo Relacionado` (ej: "Error en precio unitario")
  - `Indicador de Quiebre` (`Quiebre en Itemplan` / `Quiebre en Orden de Compra OC`)
  - `Acciones` (Botones "Editar Tipificación Robot" y "Cambiar Estado")
* **Botón "Crear Tipificación Robot":** Habilita el modal o formulario de alta.

---

### 3.2 Formulario / Modal de Alta y Edición de Tipificación Robot RPA

#### Matriz de Controles:
| Nombre del Control | Tipo de Control UI | Obligatoriedad | Comportamiento y Opciones | Estado Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| `Motivo Relacionado` | Selector Desplegable | Obligatorio | Selección simple del catálogo maestro de motivos de quiebre activos. | ✅ [Dato Entregado] |
| `Indicador de Quiebre` | Radio Buttons / Selector | Obligatorio | Especifica el alcance de la interrupción: `Quiebre en Itemplan` o `Quiebre en Orden de Compra (OC)`. | ✅ [Dato Entregado] |
| `Nomenclatura del Robot` | Campo de Texto Área | Obligatorio | Glosa o expresión exacta emitida por el bot de automatización (ej: "El precio unitario de la web no corresponde al del archivo"). Sanitización UTF-8. | ✅ [Dato Entregado] |
| `Botón Guardar Tipificación` | Botón Acción | N/A | Valida la integridad del mapeo y persiste la equivalencia para el robot RPA. | ✅ [Dato Entregado] |

---

## Sección 4: Reglas de Negocio Aplicables

* **`RN-GLO-001`**: Control de Acceso basado en Roles (RBAC) y Seguridad JWT.
* **`RN-GLO-002`**: Auditoría Integrada y Trazabilidad Transaccional de Modificaciones.
* **`RN-FIJ-001`**: Definición Inmutable del Dominio Red Fija (Obra $\equiv$ Itemplan).
* **`RN-FIJ-047`**: Mapeo de Equivalencias y Nomenclatura Robot RPA vs. Motivo de Quiebre e Indicador de Excepción.

---

## Sección 5: Mensajería del Sistema

| Código Mensaje | Tipo | Texto del Mensaje | Trigger / Condición de Disparo |
| :--- | :--- | :--- | :--- |
| `MSG-SUC-001` | Éxito | "La tipificación de robot se registró correctamente." | Guardado exitoso de nueva regla RPA. |
| `MSG-SUC-002` | Éxito | "La tipificación de robot se actualizó correctamente." | Edición exitosa de equivalencia. |
| `MSG-ERR-001` | Error | "Debe ingresar la nomenclatura del robot y seleccionar un motivo válido." | Intento de guardar sin campos obligatorios. |
| `MSG-ERR-002` | Error | "La nomenclatura del robot ingresada ya se encuentra asociada a otro motivo activo." | Intento de registrar una nomenclatura duplicada. |
| `MSG-ERR-003` | Error | "Debe seleccionar si la tipificación de robot aplica a quiebre de Itemplan o de Orden de Compra." | Omisión del indicador de alcance de quiebre. |

---

## Sección 6: Referencias de Dominio y Auditoría de Brechas

* **Referencias de Dominio:**
  - Matriz de Dominio SSOT: `02_contexto/matrices/matriz_fija.csv` (Fila `HU-FIJ-023`).
  - Diagrama de Proceso: `02_contexto/flujos/fija/mantenimiento_motivos_quiebre_robot.md`.
* **Auditoría de Brechas e Insumos:**
  - `✅ [Dato Entregado]`: Formulario de alta/edición (`Motivo Relacionado`, `Indicador Quiebre Itemplan/OC`, `Nomenclatura Robot`).
  - `✅ [Dato Entregado]`: Indicador de alcance (`Quiebre en Itemplan` / `Quiebre en Orden de Compra`).
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definición de mecanismo de reintento automático para el robot RPA en caso de fallo de red.

---

## Sección 7: Criterios de Aceptación Funcionales BDD (Gherkin)

```gherkin
# language: es
Característica: Mantenimiento y Tipificación de Motivos de Quiebre de Robot RPA

  @smoke @happy_path
  Escenario: Registro exitoso de una nueva tipificación de robot RPA
    Dado que el gestor de quiebres ha iniciado sesión y se encuentra en la consola de Tipificación Robot
    Cuando presiona el botón "Crear Tipificación Robot"
    Y ingresa la nomenclatura "El precio unitario de la web no corresponde al del archivo"
    Y selecciona el motivo relacionado "Error en precio unitario"
    Y selecciona el indicador de quiebre "Quiebre en Orden de Compra (OC)"
    Y presiona "Guardar Tipificación"
    Entonces el sistema registra la regla de equivalencia en la matriz del robot
    Y muestra el mensaje de confirmación "MSG-SUC-001"
    Y la grilla refleja la nueva tipificación activa

  @happy_path
  Escenario: Edición exitosa de una tipificación de robot RPA
    Dado que el gestor visualiza una tipificación de robot en la grilla principal
    Cuando presiona "Editar" en la fila correspondiente
    Y modifica el motivo relacionado seleccionando otro motivo del catálogo
    Y presiona "Guardar Tipificación"
    Entonces el sistema actualiza la matriz de equivalencias del robot RPA
    Y muestra el mensaje de confirmación "MSG-SUC-002"

  @negative @validation
  Escenario: Intentar guardar una tipificación de robot sin seleccionar el alcance de quiebre
    Dado que el gestor se encuentra en el formulario de alta de tipificación de robot
    Cuando ingresa la nomenclatura del robot
    Y selecciona el motivo relacionado
    Pero omite seleccionar el indicador de alcance de quiebre (Itemplan / OC)
    Y presiona "Guardar Tipificación"
    Entonces el sistema bloquea la persistencia
    Y muestra el mensaje de error "MSG-ERR-003"
```
