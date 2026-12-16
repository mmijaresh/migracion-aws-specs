# Flujo de Negocio: Mantenimiento Jerárquico de Paneles, Módulos y Submódulos con Asociación de SLA y Exportación

> **Código de Flujo:** `FLUJO-TIC-GES-TAXONOMIA`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-004` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-011`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-16  
> **Estado:** `Review`

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela de extremo a extremo la administración de la **taxonomía jerárquica de tres niveles** del dominio **Ticketera** (`HU-TIC-011`): **Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo**. Su objetivo es mantener actualizado el catálogo oficial que clasifica cada ticket creado en la plataforma, define sus acuerdos de nivel de servicio (`Política de SLA`) y habilita el filtrado en cascada tanto en el registro de tickets (`HU-TIC-002`), en la bandeja principal (`HU-TIC-001`) y en las reglas de visibilidad (`HU-TIC-009`).

El proceso abarca los tres niveles de mantenimiento bajo el grupo de menú **Gestión**:

1. **Nivel 1 — Paneles:** Listado paginado con filtro de registros eliminados, alta individual (con opción *Crear y crear otro*), edición y baja lógica con modal de confirmación (y restauración desde el filtro de eliminados).
2. **Nivel 2 — Módulos:** Listado paginado mostrando el Panel asociado, filtro de eliminados, alta y edición vinculando obligatoriamente un **Panel** padre, descripción opcional y baja lógica/restauración.
3. **Nivel 3 — Submódulos:** Listado paginado con buscador, filtro de eliminados y botón **Exportar Sub Modulos**; alta y edición seleccionando en cascada **Panel $\rightarrow$ Módulo** y asignando obligatoriamente una **Política de SLA** (`RN-TIC-001`, `RN-TIC-004`), además de baja lógica/restauración.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Administrador Funcional de Soporte** | Humano (Gobernanza) | Navega a los catálogos de Paneles, Módulos o Submódulos; consulta, filtra, crea, edita, da de baja lógica, restaura o exporta el catálogo de submódulos. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada y verifica que el usuario cuente con permisos vigentes de administración de catálogos maestros (`RN-GLO-002`, `HU-USR-001`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Carga los catálogos activos o eliminados según filtro, ejecuta la carga en cascada `Panel` $\rightarrow$ `Módulo` (`RN-TIC-004`), exige la asociación de `Política de SLA` en submódulos (`RN-TIC-001`), aplica baja lógica preservando integridad referencial y genera el archivo de exportación. |

---

## 3. Prerrequisitos y Condiciones Previas

- El Administrador Funcional de Soporte debe contar con una sesión autenticada y permisos vigentes para administrar catálogos maestros del módulo Ticketera (`HU-USR-001`, `RN-GLO-002`).
- Para crear o editar **Módulos**, debe existir al menos un **Panel** activo registrado.
- Para crear o editar **Submódulos**, debe existir al menos un **Panel** activo con **Módulos** asociados y al menos una **Política de SLA** vigente configurada en el catálogo correspondiente (`HU-TIC-012`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Acceso a Catálogo):** Selección de **Gestión $\rightarrow$ Paneles**, **Gestión $\rightarrow$ Modulos** o **Gestión $\rightarrow$ Sub Modulos** en el menú lateral.
- **Disparador 2 (Alta de Registro):** Clic en **Crear Paneles**, **Crear Modulos** o **Crear Sub Modulos** en la cabecera de la bandeja respectiva.
- **Disparador 3 (Edición o Baja Lógica / Restauración):** Clic en **Editar** o **Borrar** sobre una fila de la tabla (o desde la cabecera del formulario de edición), o uso del filtro de eliminados para consultar/restaurar registros dados de baja.
- **Disparador 4 (Exportación de Submódulos):** Clic en **Exportar Sub Modulos** en la bandeja de Submódulos.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Mantenimiento de Taxonomía"])
    end_ok(["🔴 Fin: Catálogo Actualizado / Exportado"])
    end_cancel(["🔴 Fin: Operación Cancelada sin Cambios"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Administrador Funcional de Soporte"]
            start_node --> step_nav["Ingresar a Gestión > Paneles, Modulos o Sub Modulos"]
            step_bandeja["Consultar listado, buscar, filtrar (incl. eliminados) o seleccionar acción"]
            dec_accion{"¿Qué operación<br>desea realizar?"}

            step_form["Completar formulario según nivel:<br>Nombre, Descripción, Panel, Módulo en cascada y SLA"]
            dec_guardar{"¿Crear, Guardar<br>o Crear y crear otro?"}
            step_confirm_del["Confirmar acción en modal: ¿Está segura/o de hacer esto?"]
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Autenticación y RBAC)"]
            step_nav --> dec_auth{"¿Sesión activa y permiso<br>de administración?"}
            dec_auth -- "No" --> err_auth["Mostrar bloqueo de autorización y denegar acceso"]
            err_auth --> end_deny
        end

        subgraph S3 ["3. Sistema Central (Módulo Ticketera)"]
            dec_auth -- "Sí" --> step_load_grid["Cargar bandeja paginada del nivel seleccionado"]
            step_load_grid --> step_bandeja
            step_bandeja --> dec_accion

            dec_accion -- "Crear / Editar" --> step_prep_form["Cargar formulario; si es Submódulo, habilitar cascada Panel > Módulo y SLA (RN-TIC-001, RN-TIC-004)"]
            step_prep_form --> step_form
            step_form --> dec_val{"¿Campos obligatorios y<br>jerarquía válidos?"}
            dec_val -- "No" --> step_err_val["Mostrar alertas de validación en campos obligatorios"]
            step_err_val --> step_form
            dec_val -- "Sí" --> dec_guardar

            dec_guardar -- "Cancelar" --> end_cancel
            dec_guardar -- "Crear / Guardar cambios" --> step_save["Persistir registro en catálogo y reflejar en cascada"]
            dec_guardar -- "Crear y crear otro" --> step_save_next["Persistir registro, mostrar confirmación y limpiar formulario"]
            step_save_next --> step_form
            step_save --> end_ok

            dec_accion -- "Borrar (Baja Lógica)" --> step_modal_del["Mostrar modal de confirmación de borrado"]
            step_modal_del --> step_confirm_del
            step_confirm_del --> dec_del{"¿Confirmó<br>baja lógica?"}
            dec_del -- "No (Cancelar)" --> end_cancel
            dec_del -- "Sí (Borrar)" --> step_soft_del["Ejecutar baja lógica preservando integridad con tickets históricos"]
            step_soft_del --> end_ok

            dec_accion -- "Restaurar Eliminado" --> step_restore["Reactivar registro dado de baja lógica desde filtro de eliminados"]
            step_restore --> end_ok

            dec_accion -- "Exportar Sub Modulos" --> step_export["Generar archivo tabular con catálogo de submódulos y notificar descarga"]
            step_export --> end_ok
        end
    end
```

---

## 6. Paso a Paso Operativo del Proceso

1. **Ingreso y Validación de Acceso:** El Administrador Funcional de Soporte accede desde el menú lateral **Gestión** a **Paneles**, **Modulos** o **Sub Modulos**. El Módulo Transversal de Usuarios valida la sesión y el permiso administrativo (`RN-GLO-002`).
2. **Consulta y Filtrado:** El sistema despliega el listado paginado correspondiente. El administrador puede utilizar el filtro de registros eliminados (y en Submódulos, además el buscador global y el botón **Exportar Sub Modulos**).
3. **Alta o Edición de Panel (Nivel 1):** El administrador ingresa el `Nombre` del Panel y selecciona **Crear**, **Crear y crear otro** o **Guardar cambios**.
4. **Alta o Edición de Módulo (Nivel 2):** El administrador ingresa `Nombre`, `Descripción` opcional y selecciona obligatoriamente el `Panel` padre al que pertenece el módulo.
5. **Alta o Edición de Submódulo (Nivel 3):** El administrador ingresa `Nombre`, `Descripción` opcional, selecciona el `Panel` padre, luego el `Módulo` filtrado en cascada (`RN-TIC-004`) y asigna obligatoriamente la `Política de SLA` (`RN-TIC-001`). Al editar un submódulo existente, el sistema debe precargar correctamente tanto el `Panel` padre como el `Módulo` asociado.
6. **Baja Lógica y Restauración:** Al hacer clic en **Borrar** (en fila o dentro de la vista de edición), el sistema solicita confirmación mediante modal. Confirmada la acción, aplica baja lógica para no romper la trazabilidad de tickets existentes, permitiendo su consulta y eventual restauración mediante el filtro de registros eliminados.
7. **Exportación:** Desde la bandeja de Submódulos, el botón **Exportar Sub Modulos** genera el archivo descargable del catálogo vigente.

---

## 7. Excepciones y Caminos Alternativos

- **Falta de datos obligatorios:** Si el usuario intenta guardar sin `Nombre`, sin `Panel` (en Módulo o Submódulo), sin `Módulo` (en Submódulo) o sin `SLA` (en Submódulo), el sistema bloquea el guardado e indica los campos requeridos.
- **Cancelación en formulario o modal:** Si el usuario pulsa **Cancelar**, retorna al listado sin aplicar cambios.
- **Acceso no autorizado:** Si el usuario no cuenta con el rol o permiso de administración de catálogos, el sistema deniega el acceso.

---

## 8. Matriz de Trazabilidad del Flujo

| Elemento del Flujo | Referencia Oficial |
| :--- | :--- |
| **Historia de Usuario Asociada** | `HU-TIC-011` (`02_contexto/matrices/matriz_ticketera.csv`) |
| **Épica Madre** | `HL-TIC-004` — Administración de Catálogos Maestros y Políticas SLA de Ticketera |
| **Reglas de Negocio Aplicables** | `RN-TIC-001`, `RN-TIC-004`, `RN-GLO-002` |
| **Glosario del Dominio** | `01_glosario/dominios/ticketera.md` |
| **Borrador Funcional** | `04_borradores/HU-TIC-011/HU-TIC-011-input.md` |
