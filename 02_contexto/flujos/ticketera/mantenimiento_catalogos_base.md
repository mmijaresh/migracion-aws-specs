# Flujo de Negocio: Mantenimiento de Catálogos Base (Naturalezas, Prioridades y Departamentos)

> **Código de Flujo:** `FLUJO-TIC-GES-CATALOGOS-BASE`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-004` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-013`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-16  
> **Estado:** `Review`

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela de extremo a extremo la administración de los tres catálogos maestros base que gobiernan la tipificación y enrutamiento inicial de los tickets en el dominio **Ticketera** (`HU-TIC-013`):

1. **Naturalezas / Tipos (`Tipos`):** Clasificación primaria del ticket (`INCIDENCIA`, `REQUERIMIENTO`, etc.) cuya selección durante la creación del ticket está gobernada por los permisos del usuario (`RN-TIC-003`).
2. **Prioridades (`Prioridades`):** Escala de criticidad asignada al ticket (`MUY ALTA`, `ALTA`, `MEDIA`, `BAJA`, `MUY BAJA`), inicializada por defecto en `MEDIA` al momento de la apertura (`RN-TIC-002`).
3. **Departamentos (`Departamentos`):** Unidad o área organizacional responsable de la atención (ej. `sistemas` - *Sistemas*), inicializada con el departamento base al crearse el ticket (`RN-TIC-002`).

Cada catálogo cuenta con bandeja paginada, filtro de registros eliminados (baja lógica), alta individual (con opción *Crear y crear otro*), edición y baja lógica/restauración preservando la integridad referencial con los tickets activos e históricos.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Administrador Funcional de Soporte** | Humano (Gobernanza) | Navega a los catálogos de `Tipos`, `Prioridades` o `Departamentos` bajo el menú `Gestión`; consulta, filtra (incluyendo registros eliminados), crea, edita, da de baja lógica o restaura registros maestros. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada y verifica que el usuario cuente con permisos vigentes de administración de catálogos maestros (`RN-GLO-002`, `HU-USR-001`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Despliega los listados paginados activos o eliminados según filtro, valida los campos obligatorios, ejecuta la persistencia o baja lógica y refleja los catálogos vigentes en el formulario de tickets (`HU-TIC-002`) y filtros de bandeja (`HU-TIC-001`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El Administrador Funcional de Soporte debe contar con sesión autenticada y permisos vigentes para administrar catálogos maestros del módulo Ticketera (`HU-USR-001`, `RN-GLO-002`).
- Los valores base indispensables para la inicialización de tickets (`INCIDENCIA`, `REQUERIMIENTO`, prioridad `MEDIA` y departamento base `sistemas`) deben preservarse activos para no interrumpir la creación de tickets (`RN-TIC-002`, `RN-TIC-003`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Acceso a Catálogo):** Selección de **Gestión $\rightarrow$ Tipos**, **Gestión $\rightarrow$ Prioridades** o **Gestión $\rightarrow$ Departamentos** en el menú lateral.
- **Disparador 2 (Alta de Registro):** Clic en **Crear Tipos**, **Crear Prioridades** o **Crear Departamentos** en la cabecera de la bandeja respectiva.
- **Disparador 3 (Edición, Baja Lógica o Restauración):** Clic en **Editar** sobre una fila de la tabla para modificar o ejecutar baja lógica desde el formulario de edición, o activación del filtro de eliminados para consultar y restaurar registros dados de baja lógica.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Mantenimiento de Catálogos Base"])
    end_ok(["🔴 Fin: Catálogo Base Actualizado"])
    end_cancel(["🔴 Fin: Operación Cancelada sin Cambios"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Administrador Funcional de Soporte"]
            start_node --> step_nav["Ingresar a Gestión > Tipos, Prioridades o Departamentos"]
            step_bandeja["Consultar listado paginado, aplicar filtro de eliminados o elegir acción"]
            dec_accion{"¿Qué operación<br>desea realizar?"}

            step_form["Completar formulario según catálogo:<br>Tipos/Prioridades: Nombre<br>Departamentos: Nombre y Descripción"]
            dec_guardar{"¿Crear, Guardar<br>o Crear y crear otro?"}
            step_confirm_del["Confirmar acción en modal de baja lógica"]
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y RBAC)"]
            step_nav --> dec_auth{"¿Sesión activa y permiso<br>de administración?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización y denegar acceso"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Módulo Ticketera)"]
            dec_auth -- "Sí" --> step_load_grid["Cargar bandeja paginada del catálogo seleccionado"]
            step_load_grid --> step_bandeja
            step_bandeja --> dec_accion

            dec_accion -- "Crear / Editar" --> step_prep_form["Cargar formulario vacío o con datos del registro"]
            step_prep_form --> step_form
            step_form --> dec_val{"¿Campos obligatorios<br>completos y válidos?"}
            dec_val -- "No" --> step_err_val["Mostrar alertas de validación en campos requeridos"]
            step_err_val --> step_form
            dec_val -- "Sí" --> dec_guardar

            dec_guardar -- "Cancelar" --> end_cancel
            dec_guardar -- "Crear / Guardar cambios" --> step_save["Persistir cambios y reflejar en formularios y filtros de tickets"]
            dec_guardar -- "Crear y crear otro" --> step_save_next["Persistir registro, confirmar y limpiar formulario"]
            step_save_next --> step_form
            step_save --> end_ok

            dec_accion -- "Borrar (Baja Lógica)" --> step_modal_del["Mostrar modal de confirmación de baja lógica"]
            step_modal_del --> step_confirm_del
            step_confirm_del --> dec_del{"¿Confirmó<br>baja lógica?"}
            dec_del -- "No (Cancelar)" --> end_cancel
            dec_del -- "Sí (Confirmar)" --> step_soft_del["Ejecutar baja lógica preservando integridad con tickets históricos"]
            step_soft_del --> end_ok

            dec_accion -- "Restaurar (Desde filtro eliminados)" --> step_restore["Reactivar registro dado de baja lógica"]
            step_restore --> end_ok
        end
    end
```

---

## 6. Matriz de Reglas de Negocio y Transiciones Críticas

| Paso / Compuerta | Regla de Negocio Aplicable | Comportamiento Esperado |
| :--- | :--- | :--- |
| Validación de acceso al menú **Gestión** | `RN-GLO-002` | Solo usuarios con sesión autenticada y permiso vigente de administración de catálogos pueden consultar o modificar estos maestros. |
| Creación de Ticket — Naturaleza (`Tipos`) | `RN-TIC-003` | Los valores del catálogo `Tipos` (`INCIDENCIA`, `REQUERIMIENTO`) alimentan el selector de Naturaleza del ticket, restringido según permiso del usuario creador. |
| Creación de Ticket — Valores Iniciales (`Prioridades` y `Departamentos`) | `RN-TIC-002` | Al abrirse un nuevo ticket, el sistema inicializa por defecto la prioridad `MEDIA` y el departamento base (`sistemas`) desde estos catálogos. |
| Baja Lógica y Restauración | `RN-GLO-001` | La eliminación no borra físicamente registros referenciados por tickets; aplica baja lógica reversible mediante filtro de eliminados. |
