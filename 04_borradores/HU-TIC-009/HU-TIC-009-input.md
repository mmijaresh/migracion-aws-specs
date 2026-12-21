---
id: HU-TIC-009
title: Gestión de Reglas de Visibilidad de Tickets por Usuario y Jerarquía (Individual y Masiva)
epic: HL-TIC-002 — Trazabilidad de Movimientos y Reglas de Visibilidad de Tickets
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-011
  - HU-USR-001
applicable_business_rules:
  - RN-TIC-004
  - RN-TIC-010
  - RN-GLO-002
status: Draft
priority: High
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

- **Código / ID de Historia:** `HU-TIC-009`  
  *(✅ Identificado en la matriz oficial del dominio `ticketera` y en la épica `HL-TIC-002`).*
- **Título de la Historia:** Gestión de Reglas de Visibilidad de Tickets por Usuario y Jerarquía (Individual y Masiva)  
  *(✅ Alineado al inventario de historias hijas de `HL-TIC-002`).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del módulo Soporte).*
- **Módulo Funcional:** Soporte — Reglas Visibilidad Tickets  
  *(✅ Confirmado en la navegación lateral y cabecera de la bandeja en las capturas reales).*
- **Rol de Usuario (Como):** Administrador Funcional de Soporte  
  *(✅ Confirmado en la matriz de procesos y el mapa de historias de la épica).*
- **Acción / Necesidad (Quiero):** Consultar, crear, editar, activar o desactivar y eliminar reglas de visibilidad de tickets —tanto de forma individual como masiva por usuario mediante un panel lateral deslizable— asociando a cada usuario con la jerarquía de Panel, Módulo y Submódulo correspondiente.  
  *(✅ Verificado en las pantallas de listado, creación, edición, borrado y edición masiva por usuario).*
- **Valor / Beneficio (Para):** Gobernar con precisión qué tickets visualiza y gestiona cada operador o especialista en la Bandeja Principal de Tickets, asegurando el aislamiento operativo por jurisdicción sin intervención técnica.  
  *(✅ Alineado al objetivo de `HL-TIC-002` y a la regla `RN-TIC-010`).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la operación diaria de soporte existen múltiples plataformas (*Paneles*), procesos (*Módulos*) y casuísticas (*Submódulos*). Para evitar que los operadores y especialistas visualicen tickets ajenos a su frente de atención, el Administrador Funcional de Soporte requiere una consola centralizada donde administrar qué combinación de *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo* tiene habilitada cada usuario, tanto mediante registro puntual como mediante la gestión consolidada de todas las reglas de un usuario en una sola vista lateral.
- **Paso previo en la operación (✅ Entregado):**  
  El catálogo maestro de *Paneles*, *Módulos* y *Submódulos* debe estar creado y activo (`HU-TIC-011`), y los usuarios destinatarios deben existir activos en el módulo transversal de usuarios (`HU-USR-001`). El administrador autenticado ingresa desde el menú lateral **Soporte $\rightarrow$ Reglas Visibilidad Tickets**.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez guardadas o eliminadas las reglas activas de un usuario, el nuevo alcance de visibilidad entra en vigor de forma inmediata sobre la Bandeja Principal de Tickets (`HU-TIC-001`) y la Ficha Detallada del Ticket (`HU-TIC-003`) conforme a `RN-TIC-010`.
- **Flujo de Proceso Oficial:**  
  Consultar el diagrama y detalle E2E en [`reglas_visibilidad_tickets.md`](../../02_contexto/flujos/ticketera/reglas_visibilidad_tickets.md) (`FLUJO-TIC-SOP-VISIBILIDAD`).

- **Premisa de Estado Operativo:**  
  Únicamente las reglas marcadas con el interruptor **Activo** encendido restringen o habilitan el alcance de visibilidad en la Bandeja Principal de Tickets. El acceso al módulo exige sesión activa y permiso administrativo vigente (`RN-GLO-002`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón Crear Reglas Visibilidad Tickets** | Botón Primario (Cabecera) | No | Abre el formulario individual de creación de regla de visibilidad. | ✅ Dato entregado. |
| **Botón Crear varias por usuario** | Botón Primario (Cabecera) | No | Abre el panel lateral deslizable para asignar múltiples reglas en cascada a un mismo usuario en un solo guardado. | ✅ Dato entregado. |
| **Bandeja: Filtro y Columnas configurables** | Panel de Filtros / Selector de Columnas | No | En la cabecera de la grilla se muestra el ícono de filtro con contador de filtros activos y el selector de columnas visibles. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Precisar exactamente qué campos componen el panel de filtros de la bandeja (ej. Usuario, Panel, Módulo, Submódulo, Activo). |
| **Bandeja: Grilla de Reglas** | Tabla Paginada con Selección Múltiple | No | Muestra casilla de selección por fila y columnas `Usuario`, `Panel`, `Modulo`, `Sub Modulo` y `Activo` (ícono de verificación). Paginación configurable (`por página: 10`) y contador de resultados. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar ordenamiento por defecto de la grilla y si soporta búsqueda global por texto. |
| **Bandeja: Acción Editar (Fila)** | Enlace de Acción por Fila | No | Abre el formulario de edición individual para la regla seleccionada. | ✅ Dato entregado. |
| **Bandeja: Acción Editar por usuario (Fila)** | Enlace de Acción por Fila | No | Abre el panel lateral deslizable `Editar reglas por usuario` precargando el usuario de la fila y todas sus reglas configuradas. | ✅ Dato entregado. |
| **Bandeja: Abrir acciones $\rightarrow$ Borrar seleccionados** | Menú de Acciones Masivas | No | Se habilita al seleccionar una o más filas (incluye `Selecciona todos` / `Deselecciona todos`). Abre modal de confirmación para eliminar en lote. | ✅ Dato entregado. |
| **Usuario** | Lista Desplegable con Búsqueda y Limpieza (`x`) | **Sí** | Presente en creación individual, edición individual y cabecera del panel lateral masivo. Permite buscar y seleccionar al usuario destino. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar si en la pantalla de creación/edición se requiere también asignar reglas por **Rol** o **Permiso** (como contempla `RN-TIC-010`) o si en la interfaz se mantiene exclusivamente por **Usuario**. |
| **Panel** | Lista Desplegable con Búsqueda y Limpieza (`x`) | **Sí** | Selecciona el Panel de nivel 1 (ej. `BUCLE - PEXT`, `+DESPLIEGUE`). Al cambiar, limpia y recarga los módulos dependientes (`RN-TIC-004`). | ✅ Dato entregado. |
| **Modulo** | Lista Desplegable con Búsqueda y Limpieza (`x`) | No | Selecciona el Módulo de nivel 2 perteneciente al Panel elegido (ej. `ACCESO Y CREDENCIALES`). Al cambiar, limpia y recarga los submódulos dependientes (`RN-TIC-004`). | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar comportamiento cuando se deja vacío: si aplica visibilidad sobre todo el Panel o si debe exigirse al menos Módulo. |
| **Submodulo** | Lista Desplegable con Búsqueda y Limpieza (`x`) | No | Selecciona el Submódulo de nivel 3 perteneciente al Módulo elegido (ej. `ALTA DE USUARIO`, `BAJA DE USUARIO`). Si se deja vacío, habilita todos los submódulos del Módulo. | ✅ Dato entregado. |
| **Activo** | Interruptor (Toggle Switch) | **Sí** | Indica si la regla de visibilidad se encuentra vigente (encendido por defecto al crear). | ✅ Dato entregado. |
| **Reglas permitidas (Panel Lateral)** | Lista Repetible de Tarjetas Colapsables | **Sí** (en modo masivo) | Permite gestionar múltiples tarjetas para un usuario con acciones `Contraer todo`, `Expandir todo`, eliminar tarjeta (ícono papelera) y agregar nueva tarjeta. Cada tarjeta contiene `Panel*`, `Modulo`, `Submodulo` y `Activo*`. | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Confirmar si el sistema debe impedir guardar tarjetas duplicadas (mismo Usuario + Panel + Módulo + Submódulo). |
| **Botones Crear / Crear y crear otro / Guardar cambios / Cancelar / Borrar** | Botones de Acción de Formulario | **Sí** | En creación individual: `Crear`, `Crear y crear otro` y `Cancelar`. En edición individual: `Guardar cambios`, `Cancelar` y botón superior `Borrar`. En panel lateral: `Guardar cambios` y `Cancelar`. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:** La creación o edición de usuarios, roles y permisos (gestionados en `HU-USR-001`), el mantenimiento del catálogo de Paneles, Módulos y Submódulos (`HU-TIC-011`) y la aplicación del filtro en la Bandeja Principal de Tickets (`HU-TIC-001`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-004`** | **Dependencia Jerárquica Estricta en Cascada (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`)** | Tanto en el formulario individual como dentro de cada tarjeta del panel lateral masivo, al seleccionar un `Panel` se limpian y recargan únicamente los `Módulos` activos de ese panel; al seleccionar un `Módulo` se limpian y recargan únicamente los `Submódulos` activos de ese módulo. | ✅ Validado. |
| **`RN-TIC-010`** | **Filtrado de Visibilidad de Bandeja de Tickets por Creador y por Reglas de Alcance Jerárquico** | Las reglas activas configuradas en este módulo determinan los submódulos autorizados para el usuario en la Bandeja Principal de Tickets (incluyendo todos los submódulos hijos cuando se configura a nivel de Módulo). | ⚠️ [FALTA AGREGAR / POR DEFINIR]: Precisar si la interfaz debe permitir configurar reglas por `Rol` o `Permiso` además de por `Usuario`, y si debe existir validación de unicidad para evitar reglas duplicadas. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | El acceso a la bandeja y a todas las operaciones de creación, edición, sincronización masiva y eliminación exige sesión activa y permiso administrativo autorizado. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-TIC-010`  
  *Texto oficial:* *"Las reglas de visibilidad del usuario han sido actualizadas correctamente."*
- **Mensaje de Confirmación (Modal):**  
  *Texto observado en captura:* *"Borrar Reglas Visibilidad Tickets seleccionados — ¿Está segura/o de hacer esto?"* (con botones `Cancelar` y `Borrar`).  
  *(⚠️ [FALTA AGREGAR / POR DEFINIR]: Asignar código oficial de catálogo `MSG-TIC-XXX` para el modal de confirmación de borrado individual y masivo).*
- **Mensajes de Error y Bloqueo:**  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir el mensaje oficial ante intento de guardar una regla sin `Usuario` o sin `Panel`.  
  - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definir el mensaje oficial ante intento de registrar una regla duplicada para la misma combinación de usuario y jerarquía (si aplica bloqueo de duplicidad).
- ⚠️ **Mensajes sugeridos faltantes:**  
  - Se sugiere formalizar un mensaje de confirmación de eliminación exitosa tras confirmar el borrado individual o masivo.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Principal de Reglas de Visibilidad
* **Archivo local:** [`assets/soporte_reglas_visibilidad_listado_ticketera.png`](assets/soporte_reglas_visibilidad_listado_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra la navegación lateral en `Soporte > Reglas Visibilidad Tickets`, los botones de cabecera `Crear Reglas Visibilidad Tickets` y `Crear varias por usuario`, la grilla paginada con las columnas `Usuario`, `Panel`, `Modulo`, `Sub Modulo`, `Activo`, controles de filtro y columnas, y las acciones por fila `Editar` y `Editar por usuario`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la bandeja paginada, filtros configurables, acciones por fila y acceso directo a la gestión individual y masiva por usuario.

### Referencia Visual 02: Formulario de Creación Individual
* **Archivo local:** [`assets/soporte_reglas_visibilidad_crear_ticketera.png`](assets/soporte_reglas_visibilidad_crear_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra el formulario `Crear Reglas Visibilidad Tickets` con los selectores `Usuario*`, `Panel*`, `Modulo`, `Submodulo`, el interruptor `Activo*` y los botones `Crear`, `Crear y crear otro` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Conservar la carga en cascada estricta entre Panel, Módulo y Submódulo (`RN-TIC-004`) y la opción de creación continua.

### Referencia Visual 03: Formulario de Edición Individual
* **Archivo local:** [`assets/soporte_reglas_visibilidad_editar_ticketera.png`](assets/soporte_reglas_visibilidad_editar_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra la pantalla `Editar Reglas Visibilidad Tickets` con los campos precargados, el botón `Borrar` en la esquina superior derecha y los botones `Guardar cambios` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Permitir actualizar la jerarquía o el estado `Activo` de la regla, o iniciar su eliminación con confirmación previa.

### Referencia Visual 04: Modal de Confirmación de Eliminación Masiva
* **Archivo local:** [`assets/soporte_reglas_visibilidad_modal_borrar_ticketera.png`](assets/soporte_reglas_visibilidad_modal_borrar_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra la selección múltiple de filas en la grilla con `Abrir acciones > Borrar seleccionados`, enlaces `Selecciona todos` / `Deselecciona todos` y el modal de advertencia *"Borrar Reglas Visibilidad Tickets seleccionados — ¿Está segura/o de hacer esto?"* con botones `Cancelar` y `Borrar`.
* **Comportamiento esperado en el nuevo sistema:** Exigir confirmación explícita antes de eliminar reglas de visibilidad de forma individual o masiva.

### Referencia Visual 05: Panel Lateral Deslizable de Edición Masiva por Usuario
* **Archivo local:** [`assets/soporte_reglas_visibilidad_modal_editar_por_usuario_ticketera.png`](assets/soporte_reglas_visibilidad_modal_editar_por_usuario_ticketera.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por evidencia real):**  
  Muestra el panel lateral `Editar reglas por usuario` con el selector `Usuario*`, la sección `Reglas permitidas`, los controles `Contraer todo` / `Expandir todo`, tarjetas repetibles con `Panel*`, `Modulo`, `Submodulo`, `Activo*` e ícono de papelera para retirar tarjetas, y los botones `Guardar cambios` y `Cancelar`.
* **Comportamiento esperado en el nuevo sistema:** Sincronizar en una sola transacción las reglas creadas, actualizadas y retiradas para el usuario seleccionado.

### Referencia Visual 06: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Adjuntar mockups To-Be en caso el equipo de UX/UI defina ajustes visuales para la nueva interfaz.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/panel/ticket/ticket-visibility-rules`
- **Flujo de Proceso Oficial:** [`reglas_visibilidad_tickets.md`](../../02_contexto/flujos/ticketera/reglas_visibilidad_tickets.md)
- **Matriz del Dominio:** [`matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv)
- **Glosario del Dominio:** [`ticketera.md`](../../01_glosario/dominios/ticketera.md)
- **Catálogo de Reglas de Negocio:** [`ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md)
- **Jira / Ticket Origen:** ⚠️ **[FALTA AGREGAR / POR DEFINIR]**
- **Figma / UX:** ⚠️ **[FALTA AGREGAR / POR DEFINIR]**
