# Flujo de Negocio: Gestión de Reglas de Visibilidad de Tickets por Usuario y Jerarquía (Individual y Masiva)

> **Código de Flujo:** `FLUJO-TIC-SOP-VISIBILIDAD`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-002` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-009`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-16  
> **Estado:** `Review`  

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela de extremo a extremo la administración de las **Reglas de Visibilidad de Tickets** dentro del dominio **Ticketera** (`HU-TIC-009`). Su objetivo es gobernar de forma centralizada y flexible qué tickets puede visualizar cada operador o especialista de soporte en la Bandeja Principal de Tickets (`HU-TIC-001`), acotando su alcance según la jerarquía taxonómica **Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo**.

El proceso cubre dos modalidades complementarias de operación para el Administrador Funcional de Soporte:

1. **Gestión Individual de Reglas de Visibilidad:** Consulta de la bandeja paginada con filtros, creación de una regla puntual (con opción de creación continua), edición individual, activación/desactivación mediante interruptor y eliminación individual o masiva con confirmación previa.
2. **Gestión Masiva por Usuario (Panel Lateral Deslizable):** Creación múltiple (*Crear varias por usuario*) y edición consolidada (*Editar por usuario*) de todas las reglas permitidas de un usuario en un solo acto transaccional, permitiendo agregar, reordenar/colapsar o quitar tarjetas de reglas en cascada (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`) y sincronizarlas al guardar.

En concordancia con **`RN-TIC-004`** y **`RN-TIC-010`**, cada modificación en las reglas de visibilidad impacta de forma inmediata en el alcance de visualización aplicado en la Bandeja Principal de Tickets (`HU-TIC-001`) y en la vista detallada del ticket (`HU-TIC-003`).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Administrador Funcional de Soporte** | Humano (Gobernanza) | Consulta la bandeja de reglas de visibilidad, crea o edita reglas individuales, gestiona reglas múltiples por usuario desde el panel lateral y ejecuta bajas individuales o masivas. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada, el rol autorizado para administrar reglas de visibilidad (`RN-GLO-002`) y provee el catálogo de usuarios activos disponibles (`HU-USR-001`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Aplica la carga en cascada `Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo` (`RN-TIC-004`), valida obligatoriedad, sincroniza las reglas activas por usuario (`RN-TIC-010`) y emite la confirmación (`MSG-TIC-010`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario administrador debe contar con una sesión activa y autenticada, con permisos vigentes para gestionar Reglas de Visibilidad de Tickets (`HU-USR-001`, `RN-GLO-002`).
- Debe existir el catálogo jerárquico maestro de **Paneles**, **Módulos** y **Submódulos** debidamente configurado y activo (`HU-TIC-011`).
- Deben existir usuarios registrados en el Módulo Transversal de Usuarios (`HU-USR-001`) sobre los cuales asignar alcance de visibilidad.

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Acceso a Bandeja):** Selección de la opción **Reglas Visibilidad Tickets** dentro del grupo de menú **Soporte** en el panel de navegación lateral.
- **Disparador 2 (Alta Individual):** Clic en el botón **Crear Reglas Visibilidad Tickets** desde la cabecera de la bandeja.
- **Disparador 3 (Alta Masiva por Usuario):** Clic en el botón **Crear varias por usuario** desde la cabecera de la bandeja.
- **Disparador 4 (Edición Individual / por Usuario / Eliminación):** Selección de **Editar**, **Editar por usuario** en una fila de la bandeja, o **Abrir acciones $\rightarrow$ Borrar seleccionados** tras marcar una o más filas.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Gestión de Reglas de Visibilidad"])
    end_ok(["🔴 Fin: Operación Completada y Visibilidad Actualizada"])
    end_cancel(["🔴 Fin: Operación Cancelada sin Cambios"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Administrador Funcional de Soporte"]
            start_node --> step_nav["Ingresar a Soporte > Reglas Visibilidad Tickets"]
            step_bandeja["Visualizar bandeja de reglas, filtrar o seleccionar filas"]
            dec_accion{"¿Qué acción desea<br>ejecutar?"}

            step_form_ind["Completar Usuario, Panel, Módulo opcional, Submódulo opcional y Activo"]
            dec_guardar_ind{"¿Guardar o Crear<br>y crear otro?"}
            step_form_masivo["Seleccionar Usuario y gestionar tarjetas de reglas en panel lateral"]
            step_confirm_del["Confirmar eliminación en modal de advertencia"]
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y Catálogo)"]
            step_nav --> dec_auth{"¿Sesión activa y permiso<br>de administración?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización y denegar acceso"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Módulo Ticketera)"]
            dec_auth -- "Sí" --> step_load_grid["Cargar listado de reglas (Usuario, Panel, Módulo, Submódulo, Activo)"]
            step_load_grid --> step_bandeja
            step_bandeja --> dec_accion

            dec_accion -- "Crear / Editar Individual" --> step_cascada_ind["Cargar catálogos en cascada Panel > Módulo > Submódulo (RN-TIC-004)"]
            step_cascada_ind --> step_form_ind
            step_form_ind --> dec_val_ind{"¿Usuario, Panel y Activo<br>válidos?"}
            dec_val_ind -- "No" --> step_err_val["Mostrar validación de campos obligatorios"]
            step_err_val --> step_form_ind
            dec_val_ind -- "Sí" --> dec_guardar_ind
            dec_guardar_ind -- "Cancelar" --> end_cancel
            dec_guardar_ind -- "Crear / Guardar cambios" --> step_save_ind["Persistir regla y actualizar alcance (RN-TIC-010 / MSG-TIC-010)"]
            dec_guardar_ind -- "Crear y crear otro" --> step_save_next["Persistir regla, notificar (MSG-TIC-010) y limpiar formulario"]
            step_save_next --> step_form_ind
            step_save_ind --> end_ok

            dec_accion -- "Crear varias / Editar por usuario" --> step_load_slide["Abrir panel lateral y cargar reglas existentes del usuario"]
            step_load_slide --> step_form_masivo
            step_form_masivo --> dec_val_mas{"¿Usuario y tarjetas con<br>Panel y Activo válidos?"}
            dec_val_mas -- "No" --> step_err_mas["Resaltar tarjeta con campos obligatorios faltantes"]
            step_err_mas --> step_form_masivo
            dec_val_mas -- "Sí (Cancelar)" --> end_cancel
            dec_val_mas -- "Sí (Guardar cambios)" --> step_sync_mas["Sincronizar reglas del usuario (crear, actualizar y retirar removidas) (RN-TIC-010)"]
            step_sync_mas --> step_msg_ok["Emitir notificación MSG-TIC-010"]
            step_msg_ok --> end_ok

            dec_accion -- "Borrar (Individual o Masivo)" --> step_modal_del["Mostrar modal de confirmación: ¿Está segura/o de hacer esto?"]
            step_modal_del --> step_confirm_del
            step_confirm_del --> dec_del{"¿Confirmó<br>eliminación?"}
            dec_del -- "No (Cancelar)" --> end_cancel
            dec_del -- "Sí (Borrar)" --> step_exec_del["Eliminar reglas seleccionadas y recalcular visibilidad (RN-TIC-010)"]
            step_exec_del --> end_ok
        end
    end
```

---

## 6. Paso a Paso Operativo del Proceso

1. **Acceso y Validación de Seguridad:** El Administrador Funcional de Soporte ingresa a **Soporte $\rightarrow$ Reglas Visibilidad Tickets**. El Módulo Transversal de Usuarios verifica la sesión y permisos vigentes (`RN-GLO-002`).
2. **Consulta de la Bandeja:** El sistema despliega la grilla paginada (10 registros por defecto) con las columnas `Usuario`, `Panel`, `Módulo`, `Sub Módulo` y `Activo`, controles de filtro, selección de columnas y acciones por fila (`Editar`, `Editar por usuario`).
3. **Alta o Edición Individual:**
   - Al pulsar **Crear Reglas Visibilidad Tickets** o **Editar**, se abre el formulario con selección obligatoria de `Usuario` y `Panel`, selección opcional en cascada de `Módulo` y `Submódulo` (`RN-TIC-004`), e interruptor `Activo`.
   - Al guardar (**Crear**, **Crear y crear otro** o **Guardar cambios**), el sistema valida los campos obligatorios, persiste la regla, actualiza el alcance efectivo del usuario (`RN-TIC-010`) y muestra la confirmación (`MSG-TIC-010`).
4. **Gestión Masiva por Usuario (Panel Lateral Deslizable):**
   - Al pulsar **Crear varias por usuario** o **Editar por usuario**, se abre un panel lateral deslizable con el selector `Usuario` y el bloque repetible **Reglas permitidas** (con controles `Contraer todo`, `Expandir todo`, eliminación de tarjeta y agregado de nuevas tarjetas).
   - Al pulsar **Guardar cambios**, el sistema sincroniza las reglas del usuario: actualiza las existentes conservadas, registra las nuevas tarjetas y retira las tarjetas eliminadas de la lista, notificando el resultado (`MSG-TIC-010`).
5. **Eliminación Individual o Masiva:**
   - Desde la edición individual (**Borrar**) o desde la bandeja (**Abrir acciones $\rightarrow$ Borrar seleccionados**), el sistema solicita confirmación mediante modal. Al confirmar, elimina la(s) regla(s) y recalcula inmediatamente la visibilidad en la bandeja de tickets (`HU-TIC-001`).

---

## 7. Matriz de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Cascada Taxonómica Estricta - `RN-TIC-004`):**
  - La selección de `Panel` filtra exclusivamente los `Módulos` activos de ese panel; la selección de `Módulo` filtra exclusivamente los `Submódulos` activos de ese módulo. Cambiar un nivel superior limpia los niveles inferiores.
- **Compuerta D2 (Granularidad de Alcance por Panel/Módulo vs Submódulo - `RN-TIC-010`):**
  - Cuando se configura una regla a nivel de `Módulo` sin especificar `Submódulo`, el usuario visualiza todos los submódulos pertenecientes a dicho módulo. Si se especifica `Submódulo`, el alcance se acota a ese submódulo puntual.
- **Compuerta D3 (Sincronización Masiva por Usuario):**
  - En el modo *Editar por usuario*, retirar una tarjeta de la lista y guardar implica eliminar dicha regla para el usuario seleccionado.

---

## 8. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Validación de Identidad y Catálogo de Usuarios** | Módulo Transversal de Usuarios (`HU-USR-001`) | Sesión del administrador y búsqueda de usuario destino | Permiso validado y lista de usuarios activos | Acceso denegado por falta de rol/permiso | Bloqueo de acceso y mensaje de autorización |
| **Consulta de Taxonomía Jerárquica** | Catálogos Maestros de Ticketera (`HU-TIC-011`) | Panel seleccionado / Módulo seleccionado | Lista ordenada de Módulos o Submódulos activos | Catálogo sin elementos activos | Mostrar selector vacío sin permitir selección inválida |
| **Aplicación de Alcance en Bandeja de Tickets** | Bandeja Principal de Tickets (`HU-TIC-001`) | Identificador del usuario autenticado y sus reglas activas | Conjunto de submódulos autorizados para filtrar tickets | Sin reglas configuradas | Aplicar comportamiento por defecto de `RN-TIC-010` |

---

## 9. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Alta Individual con Cascada` | Administrador pulsa `Crear Reglas Visibilidad Tickets`, elige `Usuario`, `Panel`, `Módulo` y `Submódulo`, mantiene `Activo` y guarda. | Filtra selectores en cascada (`RN-TIC-004`), guarda la regla y muestra `MSG-TIC-010`. | Regla visible en bandeja y aplicada en `HU-TIC-001`. |
| `TC-02: Alta Continua (Crear y crear otro)` | Administrador pulsa `Crear y crear otro` con datos válidos. | Guarda la regla, notifica `MSG-TIC-010` y mantiene el formulario listo para la siguiente regla. | Permite carga secuencial sin volver a la bandeja. |
| `TC-03: Sincronización Masiva por Usuario` | Administrador abre `Editar por usuario`, agrega una tarjeta, desactiva otra y elimina una tercera, luego pulsa `Guardar cambios`. | Sincroniza el conjunto completo de reglas del usuario y notifica `MSG-TIC-010`. | Estado final de reglas del usuario coincide con las tarjetas guardadas. |
| `TC-04: Eliminación Masiva con Confirmación` | Administrador marca múltiples filas, selecciona `Abrir acciones > Borrar seleccionados` y confirma en el modal. | Elimina las reglas seleccionadas y actualiza la bandeja. | Reglas eliminadas dejan de aplicar en `HU-TIC-001`. |

---

## 10. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-12-16 | 1.0.0 | Creación del flujo oficial de Gestión de Reglas de Visibilidad de Tickets por Usuario y Jerarquía (Individual y Masiva) (`HU-TIC-009`), alineado a las capturas reales del módulo y a las reglas `RN-TIC-004` y `RN-TIC-010`. | Workflow Architect (`pipeline-borradores`) |
