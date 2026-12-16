---
id: HU-TIC-010
title: Dashboard Operativo de Tickets (KPIs, Gráfico Dinámico por Estado/Periodo y Manual de Usuario)
epic: HL-TIC-003 — Dashboard Operativo de Tickets y Manual de Usuario
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-001
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-014
  - RN-GLO-002
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-12-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información verificada a partir de las capturas reales del sistema actual, la matriz del dominio y el catálogo de reglas de negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, ambigüedad operativa o detalle pendiente que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-010`  
  *(✅ Identificado en la matriz oficial del dominio `ticketera` y en la épica `HL-TIC-003`).*
- **Título de la Historia:** Dashboard Operativo de Tickets (KPIs, Gráfico Dinámico por Estado/Periodo y Manual de Usuario)  
  *(✅ Alineado al inventario de historias hijas de `HL-TIC-003`).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas reales del módulo Escritorio).*
- **Módulo Funcional:** Escritorio — Dashboard Operativo de Tickets  
  *(✅ Confirmado en la navegación lateral y cabecera de la pantalla en las capturas reales).*
- **Rol de Usuario (Como):** Solicitante, Analista de Tickets y Especialista de Soporte  
  *(✅ Confirmado en la matriz de procesos y el mapa de historias de `HL-TIC-003`).*
- **Acción / Necesidad (Quiero):** Visualizar en el escritorio principal de Ticketera los indicadores clave de rendimiento (total de tickets, rechazados y atendidos con su variación semanal), un gráfico comparativo de tickets por estado actual con filtro temporal (*Hoy*, *Última semana*, *Último mes*, *Este año*), un acceso directo para crear un nuevo ticket y un visor integrado del Manual de Usuario en formato PDF.  
  *(✅ Verificado en las capturas reales del Escritorio y el catálogo de reglas `RN-TIC-014`).*
- **Valor / Beneficio (Para):** Monitorear en tiempo real la carga operativa y el avance de atención de tickets según mi nivel de autorización, además de contar con autoservicio inmediato para consultar la guía operativa y registrar nuevas solicitudes.  
  *(✅ Alineado al objetivo macro de `HL-TIC-003`).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Al ingresar a la plataforma de Ticketera, los distintos actores operativos (solicitantes, analistas de triaje y especialistas de soporte) necesitan una vista inicial consolidada que les permita conocer el estado de sus solicitudes o de la operación global sin tener que navegar a la bandeja detallada ni exportar reportes manuales, contando además con el manual operativo de uso a la mano y un atajo directo para reportar incidencias o requerimientos.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión correctamente a través del módulo transversal de usuarios (`HU-USR-001`) y accede de forma automática al **Escritorio** o lo selecciona desde el panel de navegación lateral.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras consultar sus indicadores y el manual operativo, el usuario puede cambiar el periodo de análisis del gráfico, hacer clic en la tarjeta de acceso rápido para ir al formulario de registro de ticket (`HU-TIC-002`), o dirigirse a la Bandeja Principal de Tickets (`HU-TIC-001`) desde el menú lateral.
- **Flujo de Proceso Oficial:**  
  Consultar el diagrama y detalle E2E en [`dashboard_operativo_tickets.md`](../../02_contexto/flujos/ticketera/dashboard_operativo_tickets.md) (`FLUJO-TIC-ESC-DASHBOARD`).

- **Premisa de Estado Operativo:**  
  El acceso al Escritorio exige sesión activa y autenticada (`RN-GLO-002`). Las métricas numéricas y las series del gráfico responden al alcance de permisos del usuario: cifras globales si cuenta con permiso de visualización total, o cifras acotadas exclusivamente a los tickets creados por el propio usuario en caso contrario (`RN-TIC-014`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tarjeta de Bienvenida (`Bienvenida/o`)** | Tarjeta Informativa con Botón | No | Muestra avatar con iniciales, título `Bienvenida/o`, nombre completo del usuario autenticado y botón `Salir`. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar si el botón `Salir` se mantiene dentro de esta tarjeta en GESOSIS o si el cierre de sesión se centraliza únicamente en la cabecera global de la plataforma (`HU-USR-001`). |
| **Tarjeta Acceso Rápido (`Crear un nuevo ticket aquí !`)** | Tarjeta Interactiva (Botón de Navegación) | No | Muestra título `Crear un nuevo ticket aquí !`, subtítulo descriptivo e ícono representativo. Al hacer clic, redirige al formulario de creación de ticket (`HU-TIC-002`). | ✅ Dato entregado. |
| **Manual de usuario** | Visor PDF Embebido | No | Presenta el documento guía operativo en formato PDF con panel lateral de miniaturas, contador de páginas, controles de zoom (`-` / `+`), rotación, descarga e impresión. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Precisar qué rol administra o actualiza el archivo PDF del manual en producción y si la descarga/impresión debe estar habilitada para todos los perfiles. |
| **KPI: Total Tickets** | Tarjeta de Indicador Numérico | No | Muestra el conteo acumulado total de tickets y debajo la variación de los últimos 7 días (`X esta semana`). Respeta alcance global vs. propio (`RN-TIC-014`). | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar si el conteo de `Total Tickets` excluye o incluye los tickets en estado `ELIMINADO`, y si `esta semana` corresponde estrictamente a los últimos 7 días corridos o a la semana calendario (lunes a domingo). |
| **KPI: Rechazados** | Tarjeta de Indicador Numérico | No | Muestra el conteo acumulado de tickets en estado rechazado/cerrado y su variación semanal (`X esta semana`). Respeta alcance global vs. propio (`RN-TIC-014`). | ✅ Dato entregado. |
| **KPI: Atendidos** | Tarjeta de Indicador Numérico | No | Muestra el conteo acumulado de tickets en estado `ATENDIDO` y su variación semanal (`X esta semana`). Respeta alcance global vs. propio (`RN-TIC-014`). | ✅ Dato entregado. |
| **Selector de Periodo del Gráfico** | Lista Desplegable | No | Ubicado en la esquina superior derecha del bloque `Tickets por estado actual`. Por defecto selecciona `Hoy`; permite elegir `Hoy`, `Última semana`, `Último mes` y `Este año`. | ✅ Dato entregado. |
| **Gráfico `Tickets por estado actual`** | Gráfico de Barras Verticales con Leyenda | No | Muestra la cantidad de tickets por estado agrupada según el periodo seleccionado en zona horaria `America/Lima` (`00:00` a `23:00` para `Hoy`; días de la semana para `Última semana`; días del mes para `Último mes`; meses para `Este año`). Leyenda observada: `Tickets Solicitados`, `Tickets Asignados`, `Tickets en Atencion`, `Tickets en Soporte`, `Tickets Atendidos`, `Tickets en Revision`, `Tickets eliminados`. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: 1) Confirmar si deben agregarse al gráfico las series de estados `Observados` y `Rechazados (Cerrados)`, ausentes en la captura actual; 2) Confirmar si el agrupamiento temporal toma la fecha de creación del ticket o la fecha de último cambio de estado; 3) Confirmar que el gráfico aplica el mismo filtro de alcance por usuario que las tarjetas KPI (`RN-TIC-014`). |

> 🚫 **Fuera de Alcance para esta HU:** La gestión de sesión, perfil de usuario y cierre de sesión corporativo (`HU-USR-001`), el formulario de creación de tickets (`HU-TIC-002`), el detalle operativo de la Bandeja Principal (`HU-TIC-001`) y los dashboards de control de obras de Fija o +Despliegue (`HL-DASH-001` a `HL-DASH-003`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-014`** | **Alcance de Métricas del Dashboard Operativo y Agrupación Temporal en Zona Horaria Local** | Las tarjetas KPI y el gráfico comparativo muestran cifras globales únicamente si el usuario posee permiso de visualización total; de lo contrario, calculan las métricas exclusivamente sobre los tickets creados por el propio usuario. Las series del gráfico se agrupan en zona horaria `America/Lima` según el periodo elegido (*Hoy*, *Última semana*, *Último mes*, *Este año*). | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar si la agrupación temporal del gráfico utiliza la fecha de creación del ticket y si los estados `Observados` y `Rechazados` deben incorporarse como series visibles en el gráfico. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | El acceso al Escritorio y la resolución del alcance de métricas exigen sesión activa y permisos vigentes validados por el módulo transversal de usuarios. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica en pantalla de solo consulta (los datos se renderizan directamente en las tarjetas y gráfico).
- **Mensaje de Confirmación (Modal):** No aplica (salvo que se mantenga el botón `Salir` en la tarjeta de bienvenida, sujeto a definición con `HU-USR-001`).
- **Mensajes de Error y Bloqueo:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir el mensaje informativo cuando el usuario no registra tickets en el periodo seleccionado para el gráfico (estado vacío del gráfico).
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir el mensaje de respaldo en el bloque `Manual de usuario` en caso el documento PDF no se encuentre disponible temporalmente en almacenamiento cloud.
- ⚠️ **Mensajes sugeridos faltantes:**  
  - Se sugiere asociar un mensaje informativo estándar del dominio (`MSG-TIC-XXX`) cuando no existan tickets para el periodo filtrado y un aviso no bloqueante si el visor PDF falla al cargar.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Vista Superior del Escritorio (Bienvenida, Acceso Rápido, Manual PDF y Tarjetas KPI)
* **Archivo local:** [`assets/dashboard_principal_1_ticketera.png`](assets/dashboard_principal_1_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra la pantalla `Escritorio` con la tarjeta de bienvenida (`Bienvenida/o`, nombre de usuario y botón `Salir`), la tarjeta de acceso rápido `Crear un nuevo ticket aquí !`, el bloque `Manual de usuario` con el visor PDF embebido (`manual-spboard.pdf`, barra de zoom, paginación y descarga) y la fila de tres tarjetas KPI (`Total Tickets`, `Rechazados`, `Atendidos`) con sus respectivos conteos totales y variación semanal (`esta semana`).
* **Comportamiento esperado en el nuevo sistema:** Mantener la disposición modular del escritorio con respuesta en tiempo real según permisos del usuario (`RN-TIC-014`) y carga fluida del manual operativo.

### Referencia Visual 02: Gráfico Comparativo de Tickets por Estado Actual y Selector de Periodo
* **Archivo local:** [`assets/dashboard_principal_2_ticketera.png`](assets/dashboard_principal_2_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra el bloque `Tickets por estado actual` (*Cantidad de tickets por estado actual*) con el selector temporal `Hoy` en la esquina superior derecha, el eje horario `00:00` a `23:00` y la leyenda de series (`Tickets Solicitados`, `Tickets Asignados`, `Tickets en Atencion`, `Tickets en Soporte`, `Tickets Atendidos`, `Tickets en Revision`, `Tickets eliminados`).
* **Comportamiento esperado en el nuevo sistema:** Preservar el gráfico interactivo por estado y periodo con agrupación exacta en zona horaria `America/Lima` (`RN-TIC-014`).

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Adjuntar mockups To-Be en caso el equipo de UX/UI defina ajustes visuales para la nueva interfaz en GESOSIS.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/panel`
- **Flujo de Proceso Oficial:** [`dashboard_operativo_tickets.md`](../../02_contexto/flujos/ticketera/dashboard_operativo_tickets.md)
- **Matriz del Dominio:** [`matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv)
- **Glosario del Dominio:** [`ticketera.md`](../../01_glosario/dominios/ticketera.md)
- **Catálogo de Reglas de Negocio:** [`ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md)
- **Jira / Ticket Origen:** ⚠️ **[FALTA AGREGAR / POR DEFINIR]**
- **Figma / UX:** ⚠️ **[FALTA AGREGAR / POR DEFINIR]**
