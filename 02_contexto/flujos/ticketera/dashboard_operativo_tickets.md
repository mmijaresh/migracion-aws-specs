# Flujo de Negocio: Dashboard Operativo de Tickets y Manual de Usuario

> **Código de Flujo:** `FLUJO-TIC-ESC-DASHBOARD`  
> **Dominio:** `ticketera`  
> **Macro-Proceso:** `HL-TIC-003` (según `02_contexto/matriz_procesos_operaciones.csv` y `02_contexto/matrices/matriz_ticketera.csv`)  
> **Historias Asociadas:** `HU-TIC-010`  
> **Versión:** 1.0.0 (Docs-as-Code)  
> **Última Actualización:** 2026-12-16  
> **Estado:** `Review`

---

## 1. Descripción General y Objetivos de Negocio

El presente flujo modela de extremo a extremo la operación del **Escritorio / Dashboard Operativo de Tickets** dentro del dominio **Ticketera** (`HU-TIC-010`). Provee a todos los actores del sistema un punto de entrada unificado que combina:

1. **Tarjetas de Bienvenida y Acceso Rápido:** Saludo personalizado con identidad del usuario autenticado y acceso directo para iniciar el registro de un nuevo ticket (`HU-TIC-002`).
2. **Visor Integrado de Manual de Usuario:** Documento guía en formato PDF embebido directamente en el escritorio para autoservicio y consulta operativa inmediata.
3. **Tarjetas de Indicadores Clave (KPIs):** Métricas acumuladas y variación de los últimos 7 días para *Total Tickets*, *Rechazados* y *Atendidos*, calculadas según el alcance autorizado del usuario (`RN-TIC-014`).
4. **Gráfico Comparativo Dinámico por Estado y Periodo:** Visualización en barras de la distribución de tickets por estado actual (*Solicitados*, *Asignados*, *En Atención*, *En Soporte*, *Atendidos*, *En Revisión*, *Eliminados*) agrupada en zona horaria local (`America/Lima`) según el filtro temporal seleccionado (*Hoy*, *Última semana*, *Último mes*, *Este año*).

---

## 2. Actores y Roles Participantes (Swimlanes)

| Actor / Swimlane | Tipo de Actor | Rol y Responsabilidad en el Flujo |
| :--- | :--- | :--- |
| **Usuario Operativo (Solicitante / Analista / Especialista)** | Humano (Operación y Control) | Accede al Escritorio principal, consulta el manual operativo en PDF, revisa los indicadores KPI y el gráfico por estado según su alcance, cambia el filtro temporal o inicia la creación de un nuevo ticket. |
| **Módulo Transversal de Usuarios** | Sistema Interno Integrado | Valida la sesión autenticada, resuelve la identidad del usuario y verifica si posee permiso de visualización global de métricas o únicamente alcance sobre sus propios tickets (`RN-GLO-002`, `RN-TIC-014`). |
| **Sistema Central (Módulo Ticketera)** | Sistema Automatizado | Calcula los KPIs acumulados y semanales, agrupa las series del gráfico en zona horaria `America/Lima`, obtiene el manual PDF desde almacenamiento cloud y redirige al formulario de creación cuando se activa el acceso rápido. |

---

## 3. Prerrequisitos y Condiciones Previas

- El usuario debe contar con una sesión activa y autenticada en la plataforma (`HU-USR-001`, `RN-GLO-002`).
- El documento oficial del Manual de Usuario debe encontrarse disponible en el repositorio de almacenamiento cloud corporativo.
- Para que el acceso rápido de creación de ticket opere con normalidad, el usuario debe contar con los permisos correspondientes de registro en Ticketera (`HU-TIC-002`).

---

## 4. Disparadores Oficiales (Triggers)

- **Disparador 1 (Ingreso Inicial / Navegación):** Inicio de sesión exitoso en el módulo Ticketera o selección de la opción **Escritorio** en el panel de navegación lateral.
- **Disparador 2 (Cambio de Filtro Temporal):** Selección de una opción en el selector de periodo del gráfico (*Hoy*, *Última semana*, *Último mes*, *Este año*).
- **Disparador 3 (Acceso Rápido a Creación):** Clic en la tarjeta **Crear un nuevo ticket aquí !**.

---

## 5. Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales (Sintaxis Poka-Yoke Estricta)
    start_node(["🟢 Inicio: Acceso al Escritorio de Ticketera"])
    end_view(["🔴 Fin: Dashboard Consultado"])
    end_create(["🔴 Fin: Redirección a Creación de Ticket HU-TIC-002"])
    end_deny(["🔴 Fin: Acceso Denegado por Sesión Inválida"])

    subgraph Actores ["Swimlanes Operativos del Proceso"]
        subgraph S1 ["1. Usuario Operativo (Solicitante / Analista / Especialista)"]
            start_node --> step_open["Ingresar al Escritorio de Ticketera"]
            step_render["Visualizar tarjeta de bienvenida, Manual PDF, 3 KPIs y gráfico"]
            dec_accion{"¿Qué acción desea<br>realizar en el Escritorio?"}
            step_ver_manual["Consultar, hacer zoom o descargar Manual de Usuario PDF"]
            step_cambiar_periodo["Cambiar filtro temporal del gráfico<br>(Hoy / Última semana / Último mes / Este año)"]
            step_click_nuevo["Clic en tarjeta Crear un nuevo ticket aquí !"]
        end

        subgraph S2 ["2. Módulo Transversal de Usuarios (Sesión y Permisos)"]
            step_open --> dec_auth{"¿Sesión activa y<br>autenticada (RN-GLO-002)?"}
            dec_auth -- "No" --> err_auth["Denegar acceso y redirigir a inicio de sesión"]
            err_auth --> end_deny
            dec_auth -- "Sí" --> dec_scope{"¿Usuario posee permiso de<br>visualización global (RN-TIC-014)?"}
        end

        subgraph S3 ["3. Sistema Central (Módulo Ticketera)"]
            dec_scope -- "Sí" --> step_calc_global["Calcular KPIs y series del gráfico sobre el universo global de tickets"]
            dec_scope -- "No" --> step_calc_propio["Calcular KPIs y series del gráfico solo sobre tickets creados por el usuario"]

            step_calc_global --> step_load_pdf["Cargar Manual de Usuario PDF y renderizar gráfico por defecto (Hoy, America/Lima)"]
            step_calc_propio --> step_load_pdf
            step_load_pdf --> step_render

            step_render --> dec_accion
            dec_accion -- "Consultar Manual PDF" --> step_ver_manual
            step_ver_manual --> end_view

            dec_accion -- "Filtrar periodo del gráfico" --> step_cambiar_periodo
            step_cambiar_periodo --> step_recalc_chart["Recalcular agrupación en zona horaria America/Lima según periodo elegido"]
            step_recalc_chart --> step_render

            dec_accion -- "Crear nuevo ticket" --> step_click_nuevo
            step_click_nuevo --> end_create

            dec_accion -- "Solo consultar" --> end_view
        end
    end
```

---

## 6. Paso a Paso Operativo del Proceso

1. **Ingreso al Escritorio:** El usuario autenticado accede al módulo Ticketera o selecciona **Escritorio** en el menú lateral.
2. **Validación de Sesión y Alcance (`RN-GLO-002`, `RN-TIC-014`):** El Módulo Transversal de Usuarios verifica la sesión activa y evalúa si el usuario posee el permiso de visualización total de métricas del escritorio.
   - Si **posee permiso global**, las métricas se calculan sobre la totalidad de tickets del sistema.
   - Si **no posee permiso global**, las métricas se restringen exclusivamente a los tickets creados por el propio usuario.
3. **Carga Inicial de Componentes:** El Sistema Central presenta:
   - Tarjeta de bienvenida con iniciales, nombre del usuario y acción de salida.
   - Tarjeta de acceso rápido **Crear un nuevo ticket aquí !**.
   - Bloque **Manual de usuario** con el visor PDF embebido.
   - Tres tarjetas KPI (*Total Tickets*, *Rechazados* y *Atendidos*) con su cifra acumulada y variación de los últimos 7 días.
   - Gráfico de barras **Tickets por estado actual** inicializado en el filtro **Hoy** (eje horario `00:00` a `23:00` en zona horaria `America/Lima`).
4. **Interacción con Filtro Temporal:** Cuando el usuario cambia el selector de periodo (*Hoy*, *Última semana*, *Último mes*, *Este año*), el sistema recalcula las series por estado agrupando por horas del día, días de la semana, días del mes o meses del año en zona horaria `America/Lima` (`RN-TIC-014`).
5. **Autoservicio y Navegación:** El usuario puede navegar las páginas, acercar/alejar o descargar el Manual de Usuario en PDF, o hacer clic en **Crear un nuevo ticket aquí !** para pasar directamente al formulario de creación (`HU-TIC-002`).

---

## 7. Matriz de Decisiones, Reglas de Negocio y Excepciones

- **Compuerta D1 (Alcance de Métricas - `RN-TIC-014`):**
  - Los usuarios con permiso global visualizan los totales de toda la operación; los usuarios sin dicho permiso visualizan únicamente sus propios tickets creados.
- **Compuerta D2 (Agrupación Temporal en Zona Horaria Local - `RN-TIC-014`):**
  - Todas las agrupaciones del gráfico (*Hoy*: `00:00`–`23:00`, *Última semana*: *Lunes*–*Domingo*, *Último mes*: día `1`–`28/31`, *Este año*: *Enero*–*Diciembre*) se calculan en la zona horaria oficial `America/Lima` para evitar desfases nocturnos.
- **Excepción E1 (Manual PDF No Disponible):**
  - Si el documento del manual no se encuentra temporalmente disponible en almacenamiento cloud, el escritorio debe mantener operativos los KPIs, el gráfico y el acceso rápido, mostrando un aviso informativo en el bloque del manual.

---

## 8. Contratos de Handoff e Integraciones E2E

| Handoff / Interfaz | Módulo / Flujo Destino | Datos Transmitidos (Payload Conceptual) | Respuesta Esperada | Código de Error ante Fallo | Acción de Recuperación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Validación de Sesión y Permiso Global** | Módulo Transversal de Usuarios (`HU-USR-001`) | Sesión activa del usuario autenticado | Identidad del usuario y confirmación de permiso de alcance global en dashboard | Sesión expirada o inválida | Redirección al inicio de sesión |
| **Acceso Rápido a Nuevo Ticket** | Registro y Edición de Ticket (`HU-TIC-002`) | Acción de navegación del usuario autenticado | Apertura del formulario de creación de ticket | Bloqueo si el usuario no tiene permiso de creación | Mostrar aviso de autorización |
| **Obtención de Manual PDF** | Almacenamiento Cloud Corporativo | Solicitud de documento oficial de manual operativo | Flujo del documento PDF embebido en visor | Archivo temporalmente no disponible | Mostrar aviso sin bloquear el resto del escritorio |

---

## 9. Casos de Prueba Derivados (Test Cases para QA)

| ID Caso de Prueba | Disparador / Condición Evaluada | Comportamiento Esperado del Sistema | Criterio de Aceptación / Verificación |
| :--- | :--- | :--- | :--- |
| `TC-01: Carga de Dashboard con Alcance Global` | Usuario con permiso de visualización total ingresa al **Escritorio**. | Las 3 tarjetas KPI y el gráfico muestran cifras globales de toda la plataforma y su variación de los últimos 7 días. | Conteos coinciden con el universo total autorizado (`RN-TIC-014`). |
| `TC-02: Carga de Dashboard con Alcance Propio` | Usuario solicitante sin permiso global ingresa al **Escritorio**. | Las 3 tarjetas KPI y el gráfico muestran exclusivamente métricas de los tickets creados por dicho usuario. | Aislamiento estricto de cifras por creador. |
| `TC-03: Cambio de Periodo del Gráfico` | Usuario cambia selector de `Hoy` a `Última semana`, `Último mes` o `Este año`. | El gráfico actualiza el eje X (horas, días de semana, días del mes o meses) respetando zona horaria `America/Lima`. | Etiquetas y conteos exactos sin desfase horario. |
| `TC-04: Acceso Rápido a Nuevo Ticket` | Usuario hace clic en la tarjeta `Crear un nuevo ticket aquí !`. | Redirige directamente al formulario de creación de ticket (`HU-TIC-002`). | Navegación fluida al flujo de registro. |
| `TC-05: Consulta de Manual de Usuario PDF` | Usuario navega páginas, aplica zoom o descarga en el visor `Manual de usuario`. | El visor PDF muestra las páginas del manual correctamente sin afectar el rendimiento del escritorio. | Documento legible y controles operativos. |

---

## 10. Bitácora de Auditoría y Evolución (Spec vs Reality Audit Log)

| Fecha | Versión | Hallazgo / Cambio Realizado | Autor / Rol |
| :--- | :--- | :--- | :--- |
| 2026-12-16 | 1.0.0 | Creación del flujo oficial del Dashboard Operativo de Tickets y Manual de Usuario (`HU-TIC-010`, `HL-TIC-003`) aplicando `RN-TIC-014` y `RN-GLO-002`. | Workflow Architect (`pipeline-borradores`) |
