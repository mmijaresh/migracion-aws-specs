# Flujo de Negocio: Mantenimiento de Políticas de SLA y Catálogo de Estados de Ticket

> **Código de Flujo:** `FLUJO-TIC-GES-SLA-ESTADOS`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-004` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-012`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-16  
> **Estado:** `Review`

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela de extremo a extremo la administración de dos catálogos maestros críticos del dominio **Ticketera** (`HU-TIC-012`): las **Políticas de SLA** (Acuerdos de Nivel de Servicio) y el **Catálogo de Estados de Ticket**. Su objetivo es gobernar los tiempos objetivo de respuesta y resolución expresados en minutos que rigen la atención de los tickets (`RN-TIC-001`), así como la denominación e identidad visual (color de fondo y color de texto) de cada uno de los estados operativos que componen el ciclo de vida del ticket (`RN-TIC-005`).

El proceso abarca ambos catálogos bajo el grupo de menú **Gestión**:

1. **Políticas de SLA (`Sla`):** Listado paginado con filtro de registros eliminados, alta individual (con opción *Crear y crear otro*), edición y baja lógica/restauración. Permite configurar el `Nombre` de la política (ej. *Nivel A*, *Nivel B*, *Nivel C*), el `Tiempo de respuesta` en minutos y el `Tiempo de resolución` en minutos.
2. **Catálogo de Estados (`Estados`):** Listado paginado con filtro de registros eliminados, alta individual (con opción *Crear y crear otro*), edición y baja lógica/restauración. Permite configurar el `Nombre` del estado operativo (ej. *SOLICITADO*, *EN ATENCIÓN*, *ATENDIDO*) y sus atributos visuales (`Color de fondo` y `Color de texto` en formato hexadecimal) utilizados en los indicadores de la bandeja principal, historial de movimientos y gráficos del dashboard.

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Administrador Funcional de Soporte** | Humano (Gobernanza) | Navega a los catálogos de `Sla` o `Estados`; consulta, filtra (incluyendo registros eliminados), crea, edita, da de baja lógica o restaura políticas de SLA y configuraciones de estado. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada y verifica que el usuario cuente con permisos vigentes de administración de catálogos maestros (`RN-GLO-002`, `HU-USR-001`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Despliega los catálogos activos o eliminados según filtro, valida los campos obligatorios y formatos (tiempos numéricos en minutos y códigos hexadecimales de color), persiste los cambios y los refleja de inmediato en submódulos (`HU-TIC-011`), bandejas (`HU-TIC-001`) y tableros (`HU-TIC-010`). |

---

## 3. Prerrequisitos y Condiciones Previas

- El Administrador Funcional de Soporte debe contar con una sesión autenticada y permisos vigentes para administrar catálogos maestros del módulo Ticketera (`HU-USR-001`, `RN-GLO-002`).
- Las Políticas de SLA base (en particular la política por defecto `Nivel C`) y los 9 Estados operativos del ciclo de vida del ticket deben preservarse íntegros para no afectar la operación de triaje y atención (`RN-TIC-001`, `RN-TIC-005`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Acceso a Catálogo):** Selección de **Gestión $\rightarrow$ Sla** o **Gestión $\rightarrow$ Estados** en el menú lateral.
- **Disparador 2 (Alta de Registro):** Clic en **Crear Sla** o **Crear Estados** en la cabecera de la bandeja respectiva.
- **Disparador 3 (Edición, Baja Lógica o Restauración):** Clic en **Editar** o **Borrar** sobre una fila de la tabla (o en **Borrar** desde la esquina superior derecha del formulario de edición), o activación del filtro de eliminados para consultar/restaurar registros dados de baja lógica.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Mantenimiento de SLA y Estados"])
    end_ok(["🔴 Fin: Catálogo Actualizado Correctamente"])
    end_cancel(["🔴 Fin: Operación Cancelada sin Cambios"])
    end_deny(["🔴 Fin: Acceso Denegado por Falta de Permisos"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Administrador Funcional de Soporte"]
            start_node --> step_nav["Ingresar a Gestión > Sla o Gestión > Estados"]
            step_bandeja["Consultar listado paginado, aplicar filtro de eliminados o elegir acción"]
            dec_accion{"¿Qué operación<br>desea realizar?"}

            step_form["Completar formulario según catálogo:<br>SLA: Nombre, Tiempo respuesta y resolución (min)<br>Estado: Nombre, Color de fondo y Color de texto"]
            dec_guardar{"¿Crear, Guardar<br>o Crear y crear otro?"}
            step_confirm_del["Confirmar acción en modal de borrado"]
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

            dec_accion -- "Crear / Editar" --> step_prep_form["Cargar formulario con valores por defecto o datos actuales"]
            step_prep_form --> step_form
            step_form --> dec_val{"¿Campos obligatorios y<br>formatos válidos?"}
            dec_val -- "No" --> step_err_val["Mostrar alertas de validación en los campos requeridos"]
            step_err_val --> step_form
            dec_val -- "Sí" --> dec_guardar

            dec_guardar -- "Cancelar" --> end_cancel
            dec_guardar -- "Crear / Guardar cambios" --> step_save["Persistir cambios y reflejar en submódulos, bandejas y dashboard"]
            dec_guardar -- "Crear y crear otro" --> step_save_next["Persistir registro, mostrar confirmación y limpiar formulario"]
            step_save_next --> step_form
            step_save --> end_ok

            dec_accion -- "Borrar (Baja Lógica)" --> step_modal_del["Mostrar modal de confirmación de baja lógica"]
            step_modal_del --> step_confirm_del
            step_confirm_del --> dec_del{"¿Confirmó<br>baja lógica?"}
            dec_del -- "No (Cancelar)" --> end_cancel
            dec_del -- "Sí (Borrar)" --> step_soft_del["Ejecutar baja lógica preservando integridad con tickets y submódulos"]
            step_soft_del --> end_ok

            dec_accion -- "Restaurar Eliminado" --> step_restore["Reactivar registro dado de baja lógica desde filtro de eliminados"]
            step_restore --> end_ok
        end
    end
```

---

## 6. Paso a Paso Operativo del Proceso

1. **Ingreso y Validación de Acceso:** El Administrador Funcional de Soporte accede desde el menú lateral **Gestión** a **Sla** o **Estados**. El Módulo Transversal de Usuarios valida la sesión y el permiso administrativo (`RN-GLO-002`).
2. **Consulta y Filtrado:** El sistema despliega el listado paginado correspondiente (`Id`, `Nombre`, `Tiempo de respuesta`, `Tiempo de resolucion` para SLA; `Id`, `Nombre` para Estados), junto con el filtro de registros eliminados (icono de embudo) y selector de cantidad de registros por página.
3. **Alta o Edición de Política de SLA:** El administrador ingresa o actualiza el `Nombre` de la política, el `Tiempo de respuesta` (en minutos) y el `Tiempo de resolución` (en minutos), y selecciona **Crear**, **Crear y crear otro** o **Guardar cambios** (`RN-TIC-001`).
4. **Alta o Edición de Estado de Ticket:** El administrador ingresa o actualiza el `Nombre` del estado y selecciona mediante selector visual o código hexadecimal el `Color de fondo` y el `Color de texto` del indicador visual (`RN-TIC-005`).
5. **Baja Lógica y Restauración:** Al pulsar **Borrar** (desde la fila en SLA o desde el formulario de edición en ambos catálogos) y confirmar en el modal, el sistema ejecuta una baja lógica preservando la integridad referencial con tickets históricos y submódulos. Mediante el filtro de registros eliminados es posible consultar y restaurar registros dados de baja.
6. **Impacto Inmediato en el Ecosistema:** Los cambios en Políticas de SLA quedan disponibles para su asociación en Submódulos (`HU-TIC-011`) y asignación en tickets (`HU-TIC-002`), mientras que los colores y nombres de Estados actualizan automáticamente los indicadores visuales en la bandeja principal (`HU-TIC-001`), log de movimientos (`HU-TIC-008`) y gráfico del dashboard (`HU-TIC-010`).

---

## 7. Reglas de Negocio y Excepciones Asociadas

- **`RN-TIC-001`:** SLA de Primer Contacto y Asociación por Submódulo (política base por defecto `Nivel C`).
- **`RN-TIC-005`:** Máquina de Estados de Triaje, Aprobación, Rechazo y Asignación (los 9 estados operativos oficiales gobiernan las transiciones válidas).
- **`RN-GLO-002`:** Prerrequisito de Autenticación y Rol Activo para acceso y modificación de catálogos maestros.
