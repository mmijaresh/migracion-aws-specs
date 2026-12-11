---
id: HU-PAN-018
title: Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto
epic: HL-PAN-005 Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-002
  - HU-PAN-004
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-011
  - RN-PAN-012
  - RN-GLO-001
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra Madre - Aprobación de Acta)  
> **Fecha de Traspaso:** 2026-11-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-018`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en la Ficha de Descomposición de la Épica Madre `HL-PAN-005`: Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre).*
- **Título de la Historia:** Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto  
  *(✅ Título validado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el levantamiento funcional y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Aprobación Acta / Bandeja Aprobación Acta (`APROBACIÓN DE ACTA - ITEM MADRE`)  
  *(✅ Módulo indicado en el menú lateral de navegación principal).*
- **Rol de Usuario (Como):**  
  - Como **Administrador Pangea / Auditor de Gobernanza**: Para consultar de forma global todas las solicitudes de certificación de Obras Madre (`CERTIFICACION OC`) junto con la etapa alcanzada en su circuito de firma digital (`Estado Firma`: `PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO SUPERVISOR`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`), verificando sus datos contables (`Orden Compra`, `Costo Total`, `Ceco`, `Cuenta`, `Área Funcional`), sus obras hijas vinculadas y el archivo PDF del acta sin restricción de subproyecto.  
  - Como **Aprobador por Rol en Subproyecto (Jefe EECC / Jefe de Obra / Gerente)**: Para consultar el historial de actas de certificación de los subproyectos asignados a mi rol y etapa de firma (`RN-PAN-011`), verificando el sustento de obras hijas y descargando el documento PDF del acta en modalidad de solo lectura.  
  *(✅ Roles validados en la Matriz de Actores y Visibilidad por Etapa de Firma del dominio).*
- **Acción / Necesidad (Quiero):** Visualizar la consola tabular `APROBACIÓN DE ACTA - ITEM MADRE` estructurada en 14 columnas técnico-contables y de gobernanza de firmas, disponer de un buscador rápido en tabla, un modal de filtrado multicriterio, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y botones de acción por fila para consultar las Obras Hijas (`HU-PAN-002`) —con acceso a sus Evidencias de Campo (`HU-PAN-010`)— y descargar el archivo PDF del Acta Oficial (`HU-PAN-006`); operando al 100% en modo de solo lectura y eliminando cualquier acción de firma digital o cambio de estado.  
  *(✅ Elicitado a partir de la bandeja actual de aprobación de actas y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Auditar el cumplimiento del circuito multinivel de firmas digitales de las actas de certificación de Obras Madre en la nueva plataforma cloud, garantizando la visibilidad segmentada según la matriz de gobernanza por rol y subproyecto y asegurando la inmutabilidad absoluta de las firmas históricas.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En PangeaCo, antes de que una solicitud de `CERTIFICACION OC` de Obra Madre pueda ser atendida financieramente en SAP (`HU-PAN-015` y `HU-PAN-016`), su Acta de Obra Madre debe superar un circuito secuencial de firmas digitales (`RN-PAN-003`): inicia en la Etapa 1 (`PENDIENTE EECC`, a cargo del representante de la Empresa Colaboradora con Rol 3), avanza a la Etapa 2 (`ATENDIDO EECC` / pendiente de revisión del Jefe de Obra con Rol 2), luego a la Etapa 4 (`ATENDIDO JEFE OBRA` / pendiente de firma del Gerente con Rol 1) y culmina en la Etapa 5 (`ATENDIDO GERENTE` / Firma Completada). En el sistema anterior, la bandeja `APROBACIÓN DE ACTA - ITEM MADRE` permitía a cada aprobador visualizar las solicitudes asignadas a su rol y subproyecto y presionar el botón de validación para estampar su firma digital. En el nuevo módulo histórico en AWS, esta bandeja se preserva como consola de auditoría de gobernanza 100% de solo lectura (`RN-PAN-005`), permitiendo a los administradores auditar la totalidad de actas y etapas (corrigiendo la restricción del legado que dejaba vacía la tabla si un administrador no figuraba en la tabla operativa de roles por subproyecto) y a los roles operativos consultar los subproyectos de su jurisdicción (`RN-PAN-011`), suprimiendo todo botón de firma individual o masiva.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en la plataforma con sus credenciales institucionales (`HU-USR-001`) y accede desde el menú lateral izquierdo a la opción `Aprobación Acta > Bandeja Aprobación Acta`.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la grilla de 14 columnas, el usuario puede filtrar registros mediante el buscador rápido o el modal `Filtrar`, exportar la tabla a `PDF`, `Excel`, `CSV`, `Copiar` o `Imprimir`, presionar el botón `Ver itemplans hijos` (ícono de almacén) para abrir el modal de Obras Hijas (`HU-PAN-002`) y desde allí consultar sus Evidencias de Campo (`HU-PAN-010`), o presionar el botón `Descargar acta` (ícono de descarga) para obtener el PDF del Acta Oficial desde el almacenamiento cloud (`HU-PAN-006`).
- **Premisa de Estado Operativo:**  
  La bandeja consulta exclusivamente solicitudes cuya transacción es `CERTIFICACION OC`. La visibilidad se rige por `RN-PAN-011`: los usuarios con perfil **Administrador** (o Auditoría Global) visualizan el 100% de los registros en cualquier etapa de firma y subproyecto; los demás perfiles visualizan las solicitudes cuyos subproyectos estén vinculados a su rol en la etapa correspondiente (`Jefe EECC` $\rightarrow$ Etapa 1; `Jefe de Obra` $\rightarrow$ Etapa 2; `Gerente` $\rightarrow$ Etapa 4, además de poder consultar el histórico firmado de sus subproyectos). Toda interacción es 100% de solo lectura e idempotente (`RN-PAN-005`).

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md`](../../02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera: "APROBACIÓN DE ACTA - ITEM MADRE"** | Título principal y miga de pan (`Bienvenido / Aprobación de acta`) | **Sí** | Identifica visualmente la consola histórica de gobernanza y aprobación de actas de Obra Madre. | ✅ Dato entregado. |
| **Aviso de Orientación de Filtrado** | Banner informativo superior | No | Muestra la indicación: *"Podrá filtrar la tabla haciendo clic al botón en la parte inferior derecha, 'filtrar'"*. | ✅ Dato entregado. |
| **Buscador Rápido en Tabla** | Campo de texto libre (`Buscar registros...`) | No | Filtra dinámicamente en tiempo real las filas visibles de la grilla por código de Obra Madre, código de solicitud, proyecto, subproyecto, orden de compra, estado de firma o CeCo. | ✅ Dato entregado. |
| **Selector "Visibilidad de Columna"** | Botón desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente cualquiera de las 14 columnas de la tabla. | ✅ Dato entregado. |
| **Botones de Exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`)** | Barra de herramientas de exportación | No | Permite exportar o copiar los registros de la bandeja con sus 14 columnas de gobernanza y contabilidad. | ✅ Dato entregado. |
| **Botón Flotante "Filtrar" y Modal de Filtros** | Botón circular inferior derecho y diálogo modal | No | Abre la ventana modal de filtrado que permite acotar la consulta por código de Obra Madre (`Itemplan`), `Proyecto` / `Subproyecto` y `Estado de Firma`, con botones `Aceptar` y `Cerrar`. | ✅ Dato entregado. |
| **Columna 01: Columna de Acciones** (Encabezado sin texto / Iconos de acción) | Contenedor de botones de acción por fila | **Sí** | Agrupa exclusivamente las acciones de auditoría de solo lectura: 1) Botón `Ver itemplans hijos` (ícono de almacén, `HU-PAN-002`) y 2) Botón `Descargar acta` (ícono de descarga, visible cuando la Obra Madre cuenta con archivo de acta registrado, `HU-PAN-006`). Se suprime el botón legacy de check de validación/firma. | ✅ Dato entregado. (Solo lectura). |
| **Columna 02: "Itemplan"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código único de la Obra Madre (ej. `M-EXT-24-06-001`, `M-EXT-24-10-002`). | ✅ Dato entregado. |
| **Columna 03: "Solicitud"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código único de la solicitud de certificación de OC (ej. `OP-2024-11-00010`, `OP-2025-03-00002`). | ✅ Dato entregado. |
| **Columna 04: "Proyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el nombre del proyecto al que pertenece la Obra Madre (ej. `PLAN 2024`). | ✅ Dato entregado. |
| **Columna 05: "Subproyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la descripción del subproyecto asociado a la Obra Madre (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). | ✅ Dato entregado. |
| **Columna 06: "EECC"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la razón social o nombre de la Empresa Colaboradora responsable (ej. `PANGEA`). | ✅ Dato entregado. |
| **Columna 07: "Orden Compra"** | Columna tabular / Código SAP | No | Muestra el número de Orden de Compra SAP asociado a la solicitud (ej. `9405409490`, `9405619703`). | ✅ Dato entregado. |
| **Columna 08: "Costo Total"** | Columna tabular / Importe numérico formateado | **Sí** | Muestra la sumatoria del costo unitario de mano de obra de las posiciones vinculadas a la solicitud de certificación formateada a dos decimales (ej. `72,581.52`, `954,534.10`). | ✅ Dato entregado. |
| **Columna 09: "Estado Firma"** | Columna tabular / Etiqueta de etapa de firma | **Sí** | Muestra la descripción oficial de la etapa de firma digital alcanzada por el acta (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO SUPERVISOR`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`). | ✅ Dato entregado. |
| **Columna 10: "Transaccion"** | Columna tabular / Etiqueta textual | **Sí** | Muestra el tipo de transacción (siempre `CERTIFICACION OC` en esta bandeja). | ✅ Dato entregado. |
| **Columna 11: "Estado Sol."** | Columna tabular / Etiqueta de estado | **Sí** | Muestra el estado administrativo de la solicitud de orden de compra (`EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`, `PENDIENTE`, `ATENDIDO`, `CANCELADO`). | ✅ Dato entregado. |
| **Columna 12: "Ceco"** | Columna tabular / Código contable | No | Muestra el Centro de Costo asociado a la solicitud (ej. `55005151`). | ✅ Dato entregado. |
| **Columna 13: "Cuenta"** | Columna tabular / Código contable | No | Muestra el número de Cuenta Contable asociado a la solicitud (ej. `6220104000`). | ✅ Dato entregado. |
| **Columna 14: "Área Funcional"** | Columna tabular / Código contable | No | Muestra el código de Área Funcional asociado a la solicitud (ej. `90030030`). | ✅ Dato entregado. |
| **Estado Vacío de la Tabla** | Mensaje centrado en cuerpo de grilla | No | Cuando no existen registros para los filtros seleccionados o para los subproyectos asignados al rol del usuario, muestra el estado vacío informativo (`MSG-PAN-025`). | ✅ Dato entregado. |
| **Paginación e Indicador de Registros** | Controles de paginación inferior | **Sí** | Muestra el contador (`Mostrando X de Y de un total de Z registros`) y los controles de navegación entre páginas. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Botón de acción "Validar" (ícono de check en fila) para ejecutar la firma digital del acta, avanzar de etapa de firma o cambiar el estado de la Obra Madre a `En Certificación` y la solicitud a `Pendiente`.
> - Botón o acción de "Validación Masiva Automática de Firmas" (`Validar all`).
> - Acción de rechazo o cancelación de firma digital.
> - Especificación interna de los modales reutilizados de Obras Hijas (`HU-PAN-002`), Evidencias de Campo (`HU-PAN-010`), Log de Aprobación de Acta (`HU-PAN-004`) y Descarga de Acta Oficial (`HU-PAN-006`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Desde cada fila de aprobación de acta de Obra Madre se provee acceso directo al desglose de sus Obras Hijas (`HU-PAN-002`) y sus evidencias técnicas (`HU-PAN-010`). | ✅ Validado. |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | La bandeja expone los datos financieros consolidados a nivel de la Obra Madre (`Orden Compra`, `Costo Total`, `Ceco`, `Cuenta`, `Área Funcional`). | ✅ Validado. |
| **`RN-PAN-003`** | **Aprobación Multinivel para Acta IP MADRE** | El campo `Estado Firma` refleja la progresión jerárquica en las etapas de firma digital (EECC $\rightarrow$ Jefe de Obra $\rightarrow$ Gerente). | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La consulta de la bandeja de aprobación de actas es 100% de solo lectura e idempotente; se suprimen todos los controles de firma y transiciones de estado. | ✅ Validado. |
| **`RN-PAN-008`** | **Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa** | Articula la relación entre esta bandeja (que permite auditar las solicitudes de `CERTIFICACION OC` en todas sus etapas de firma, incluidas las pendientes o completas) y las bandejas de Solicitudes OC (`HU-PAN-015` y `016`), donde solo ingresan una vez completada la firma del Gerente. | ✅ Validado. |
| **`RN-PAN-011`** | **Enrutamiento y Visibilidad de Bandeja de Aprobación de Acta por Rol, Subproyecto y Etapa de Firma** | El perfil Administrador visualiza la totalidad de solicitudes de `CERTIFICACION OC` sin requerir asignación individual en la tabla de roles por subproyecto; los perfiles operativos visualizan los subproyectos asignados a su rol (`Jefe EECC` en Etapa 1, `Jefe de Obra` en Etapa 2, `Gerente` en Etapa 4, más el histórico de sus subproyectos asignados). | ✅ Validado. |
| **`RN-PAN-012`** | **Disponibilidad y Descarga Segura de Documento de Acta Oficial de Obra Madre** | El botón de descarga directa del PDF del acta se muestra cuando la Obra Madre cuenta con archivo de acta registrado en almacenamiento cloud y ejecuta su descarga mediante enlace seguro de solo lectura. | ✅ Validado. |
| **`RN-GLO-001`** | **Transición Observable de Estados** | Tanto el `Estado Firma` como el `Estado Sol.` se presentan como etiquetas de auditoría histórica sin permitir cambios manuales. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-PAN-007`: *"Iniciando descarga segura del documento de acta oficial..."* (Al presionar el botón de descarga del PDF del acta).
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación transaccional por ser una bandeja 100% de solo lectura).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-025`: *"No existen actas de certificación registradas para los criterios o subproyectos asignados a su rol."* (Estado vacío informativo en la grilla).
  - `MSG-PAN-008`: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Aprobación de Acta - Item Madre en Sistema Legacy
* **Archivo local:** [`assets/administrativo_aprobacion_acta_bandeja_pangeaco.png`](assets/administrativo_aprobacion_acta_bandeja_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla real de la vista `APROBACIÓN DE ACTA - ITEM MADRE` accedida desde el menú lateral `APROBACION ACTA > BANDEJA APROBACION ACTA`. Se observa la barra superior con el buscador `Buscar registros...`, el selector `Visibilidad de Columna` y los botones `PDF`, `Excel`, `CSV`, `Copiar` e `Imprimir`, así como la cabecera morada con las 14 columnas exactas: `(Acción)`, `Itemplan`, `Solicitud`, `Proyecto`, `Subproyecto`, `EECC`, `Orden Compra`, `Costo Total`, `Estado Firma`, `Transaccion`, `Estado Sol.`, `Ceco`, `Cuenta` y `Área Funcional`, junto con el estado vacío de la tabla y el paginador inferior.
* **Comportamiento esperado en el nuevo sistema:** Implementar la bandeja en Angular 17+ y Java 21 (Framework GENESIS / Spring Boot 3) respetando las 14 columnas y corrigiendo la consulta para que el perfil Administrador visualice de inmediato todas las solicitudes de certificación y etapas de firma sin depender de estar inscrito como aprobador operativo en un subproyecto, manteniendo los accesos a Obras Hijas (`HU-PAN-002`) y descarga de Acta (`HU-PAN-006`) en modo 100% de solo lectura.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/getAprobacionActa` y `/dashboard/getAdmFirmaDigital`  
- **Jira / Ticket Origen:** `HL-PAN-005 / HU-PAN-018`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md`](../../02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md) (`FLUJO-PAN-005`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 18, `HU-PAN-018`).  
- **Historias Pre-requisito Relacionadas:** [`04_borradores/HU-PAN-001/HU-PAN-001-input.md`](../HU-PAN-001/HU-PAN-001-input.md), [`04_borradores/HU-PAN-002/HU-PAN-002-input.md`](../HU-PAN-002/HU-PAN-002-input.md), [`04_borradores/HU-PAN-004/HU-PAN-004-input.md`](../HU-PAN-004/HU-PAN-004-input.md) y [`04_borradores/HU-PAN-006/HU-PAN-006-input.md`](../HU-PAN-006/HU-PAN-006-input.md).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).
