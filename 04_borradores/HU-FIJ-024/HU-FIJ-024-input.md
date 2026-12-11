---
id: HU-FIJ-024
title: Mantenimiento del Catálogo Maestro de Motivos de Quiebre No Robot
epic: PO-001
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_MOTIVOS_QUIEBRE_ROBOT"
bounded_context: Mantenimiento Operativo y Gobernanza NoBot
shared_dependencies:
  - HU-USR-001
  - HU-FIJ-001
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-046
status: Draft
priority: Alta
---

# Borrador de Historia de Usuario: Mantenimiento del Catálogo Maestro de Motivos de Quiebre No Robot

---

## Sección 1: Identificación y Propósito de Negocio

* **Como:** Analista de Red Fija / Gestor de Quiebres Operativos / Administrador del Sistema.
* **Quiero:** Disponer de la consola de mantenimiento para el catálogo maestro de motivos de quiebre manuales NoRobot.
* **Para:** Administrar y parametrizar las causales de interrupción de obras e Itemplans (tales como "Falta presupuesto PEP", "Error en el acta de aceptación", entre otros), asignar el área o rol responsable de la resolución (`GETEC`, `Despliegue`, `Despliegue y GETEC` o la opción de no seleccionar ninguno), definir el estado de visibilidad (`ACTIVO` / `INACTIVO`) y habilitar la bandera de `Liberación Masiva` para el destrabe automático de obras en lote al detectarse disponibilidad de presupuesto.
* **Sistema Origen / Contexto Target:** HubLean Red Fija / Mantenimiento de Quiebres NoBot (Migración AWS Cloud Target: Angular 18+ / Spring Boot 3).
* **Módulo Funcional:** Mantenimiento y Gobernanza NoBot.

---

## Sección 2: Contexto Operativo y Flujo del Proceso

* **Pasos Previos:**
  1. Autenticación exitosa en la plataforma con perfil autorizado (`Gestor de Quiebres` o `Administrador`).
  2. Navegación al módulo de Mantenimiento de Quiebres NoRobot.
* **Flujo Operativo Asociado:** `FLUJO-FIJ-MOTIVOS-QUIEBRE` en `02_contexto/flujos/fija/mantenimiento_motivos_quiebre_robot.md`.
* **Pasos Posteriores:**
  1. Disponibilidad de los motivos activos en los formularios de registro de quiebre de obras e Itemplans.
  2. Destrabe masivo en lote ejecutado por el job de presupuestos para las obras asociadas a motivos marcados con `Liberación Masiva`.

---

## Sección 3: Comportamiento de Pantalla y Matriz de Controles UI

### 3.1 Grilla Principal de Motivos NoBot (DataTable)
* **DataTable Motivos:** Muestra los registros almacenados con las siguientes columnas:
  - `ID Motivo`
  - `Descripción del Motivo` (ej: "Falta presupuesto PEP", "Error en el acta de aceptación")
  - `Estado` (`ACTIVO` / `INACTIVO`)
  - `Liberación Masiva` (Aplica / No Aplica)
  - `Responsable de Quiebre` (`GETEC`, `Despliegue`, `Despliegue y GETEC`, o vacio / Ninguno)
  - `Acciones` (Botones "Editar Motivo" y "Cambiar Estado")
* **Botón "Nuevo Motivo":** Habilita el modal o formulario de alta.

---

### 3.2 Formulario / Modal de Alta y Edición de Motivo NoBot

#### Matriz de Controles:
| Nombre del Control | Tipo de Control UI | Obligatoriedad | Comportamiento y Opciones | Estado Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| `Descripción del Motivo` | Campo de Texto Área | Obligatorio | Texto descriptivo de la causal de quiebre (ej: "Falta presupuesto PEP", "Error en el acta de aceptación"). Sanitización UTF-8. | ✅ [Dato Entregado] |
| `Estado` | Selector Desplegable / Radio | Obligatorio | Opciones seleccionables: `ACTIVO` (1) / `INACTIVO` (0). Si un motivo está en estado `INACTIVO`, no se mostrará a los usuarios en las listas desplegables de quiebre de obras. | ✅ [Dato Entregado] |
| `Responsable de Quiebre` | Selector Desplegable | Opcional | Opciones seleccionables: `GETEC`, `Despliegue`, `Despliegue y GETEC`, o la opción de no seleccionar ninguno (`Ninguno` / Nulo). | ✅ [Dato Entregado] |
| `Liberación Masiva` | Casilla de Verificación (Checkbox) / Toggle | Opcional | Marca activa si el motivo califica para el proceso de liberación masiva automática por presupuesto. | ✅ [Dato Entregado] |
| `Botón Guardar Motivo` | Botón Acción | N/A | Ejecuta validación de entrada y persiste el registro en el catálogo maestro. | ✅ [Dato Entregado] |

---

## Sección 4: Reglas de Negocio Aplicables

* **`RN-GLO-001`**: Control de Acceso basado en Roles (RBAC) y Seguridad JWT.
* **`RN-GLO-002`**: Auditoría Integrada y Trazabilidad Transaccional de Modificaciones.
* **`RN-FIJ-001`**: Definición Inmutable del Dominio Red Fija (Obra $\equiv$ Itemplan).
* **`RN-FIJ-046`**: Parametrización del Catálogo Maestro de Motivos de Quiebre (NoBot) y Regla de Liberación Masiva.

---

## Sección 5: Mensajería del Sistema

| Código Mensaje | Tipo | Texto del Mensaje | Trigger / Condición de Disparo |
| :--- | :--- | :--- | :--- |
| `MSG-SUC-001` | Éxito | "El motivo de quiebre manual se registró correctamente." | Guardado exitoso de nuevo motivo NoBot. |
| `MSG-SUC-002` | Éxito | "El motivo de quiebre se actualizó correctamente." | Edición o cambio de estado exitoso. |
| `MSG-ERR-001` | Error | "Debe ingresar la descripción del motivo de quiebre." | Intento de guardar sin completar la descripción. |
| `MSG-ERR-002` | Error | "Ya existe un motivo de quiebre activo con la misma descripción." | Intento de registrar un motivo duplicado. |

---

## Sección 6: Referencias de Dominio y Auditoría de Brechas

* **Referencias de Dominio:**
  - Matriz de Dominio SSOT: `02_contexto/matrices/matriz_fija.csv` (Fila `HU-FIJ-024`).
  - Diagrama de Proceso: `02_contexto/flujos/fija/mantenimiento_motivos_quiebre_robot.md`.
* **Auditoría de Brechas e Insumos:**
  - `✅ [Dato Entregado]`: Formulario de alta/edición (`Descripción`, `Estado`, `Responsable`, `Liberación Masiva`).
  - `✅ [Dato Entregado]`: Opciones de responsable (`GETEC`, `Despliegue`, `Despliegue y GETEC`, `Ninguno`).
  - `✅ [Dato Entregado]`: Opciones de estado (`ACTIVO` / `INACTIVO`).
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definición de perfiles específicos autorizados para cambiar motivos a estado `INACTIVO`.

---

## Sección 7: Criterios de Aceptación Funcionales BDD (Gherkin)

```gherkin
# language: es
Característica: Mantenimiento del Catálogo Maestro de Motivos de Quiebre No Robot en Red Fija

  @smoke @happy_path
  Escenario: Registro exitoso de un nuevo motivo de quiebre manual con responsable GETEC
    Dado que el gestor de quiebres ha iniciado sesión y se encuentra en la consola de Mantenimiento NoBot
    Cuando presiona el botón "Nuevo Motivo"
    Y ingresa la descripción "Falta presupuesto PEP"
    Y selecciona el estado "ACTIVO"
    Y selecciona el responsable "GETEC"
    Y marca la casilla de "Liberación Masiva"
    Y presiona "Guardar Motivo"
    Entonces el sistema registra el motivo en el catálogo maestro
    Y muestra el mensaje de confirmación "MSG-SUC-001"
    Y la grilla refleja el nuevo motivo en estado activo

  @happy_path
  Escenario: Registro de motivo de quiebre sin seleccionar responsable
    Dado que el gestor se encuentra en el formulario de alta de motivo NoBot
    Cuando ingresa la descripción "Error en el acta de aceptación"
    Y selecciona el estado "ACTIVO"
    Y elige la opción "Ninguno" en el selector de responsable
    Y presiona "Guardar Motivo"
    Entonces el sistema registra el motivo dejando el campo de responsable nulo/vacío
    Y muestra el mensaje de confirmación "MSG-SUC-001"

  @happy_path
  Escenario: Inactivación de un motivo de quiebre para ocultarlo a los usuarios
    Dado que el gestor visualiza un motivo de quiebre en la grilla principal
    Cuando presiona "Editar Motivo" sobre dicho registro
    Y cambia el estado de "ACTIVO" a "INACTIVO"
    Y presiona "Guardar Motivo"
    Entonces el sistema actualiza el estado del motivo en la base de datos
    Y dicho motivo ya no estará disponible en los formularios de quiebre de obras para los usuarios

  @negative @validation
  Escenario: Intentar guardar un motivo de quiebre sin completar la descripción
    Dado que el gestor se encuentra en el modal de alta de motivo NoBot
    Cuando omite ingresar el texto de la descripción
    Y presiona "Guardar Motivo"
    Entonces el sistema bloquea el guardado
    Y muestra el mensaje de error "MSG-ERR-001"
```
