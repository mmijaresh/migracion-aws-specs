---
id: HU-SIT-053
title: Validación Legal de Saneamiento y Contratos, Pase a Finalizado B&S y Rollback Administrativo
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-052
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-021
  - RN-SIT-022
  - RN-SIT-255
  - RN-SIT-256
  - RN-SIT-257
  - RN-SIT-258
  - RN-SIT-259
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-06  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-053`  
  *(✅ Dato Entregado — correspondiente a la Fase 5.3 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` y correlativa a `HU-SIT-052` y `HU-SIT-054`).*
- **Título de la Historia:** Validación Legal de Saneamiento y Contratos, Pase a Finalizado B&S y Rollback Administrativo  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-ADM` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 5: `Gestión Administrativa` $\rightarrow$ Sub-pestaña `VALIDACIÓN` $\rightarrow$ Columna `Estado Contratos` $\rightarrow$ Diálogo modal y paneles laterales de Validación de Saneamiento y Contratos  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Gestor Legal / Especialista de Saneamiento de Integratel (con permiso de `Validar Contratos`, roles RBAC `Legal` o `Administrador`, y rol `Planificador` para visualización del log)  
  *(✅ Roles y permisos verificados en el catálogo RBAC y en la configuración de seguridad).*
- **Acción / Necesidad (Quiero):** Acceder a la bandeja de Gestión Administrativa dentro de la sub-pestaña `VALIDACIÓN`, filtrar y localizar el candidato asignado cuyo expediente contractual fue registrado y finalizado por la Empresa Colaboradora (`HU-SIT-052`) encontrándose en estado `Pendiente Validación`, consultar en modo de solo lectura la vista de detalle con los términos contractuales, propietarios, condiciones de renta e hipervínculos de contratos adjuntos, evaluar la conformidad legal del expediente y emitir un dictamen formal seleccionando una de las tres acciones resolutivas:
  1) **Aprobar:** Desplegar el modal de confirmación (*"¿Esta seguro que desea aprobar?"*) para conmutar el estado del componente de Contratos a **`Validado`** (`RN-SIT-255`), actualizar el macro-estado del requerimiento a **`Finalizado B&S`** (`RN-SIT-256`), registrar en el inventario el estado `finalizado-bs` (manteniendo la situación de sitio `Inactivo` e `Inoperativo` hasta la culminación de obras y energización conforme a `RN-SIT-020`), y disparar en paralelo concurrente la apertura de la **Etapa 6: Gestión de Entrega de Obra (`HU-SIT-054`)** y la **Etapa 7: Gestión de Energía (`HU-SIT-055`)**;
  2) **Observar:** En caso de inconsistencias o requisitos no satisfechos, desplegar el panel lateral de devolución e ingresar obligatoriamente el motivo u observaciones legales (`RN-SIT-257`) para conmutar a **`Devuelto`**, registrar en la bitácora histórica de auditoría y reactivar la edición para la Empresa Colaboradora en la sub-pestaña `REGISTRO`;
  3) **Rechazar / Truncar:** En caso de inviabilidad jurídica sobrevenida o desistimiento de la negociación, desplegar el panel lateral de trunco e ingresar mandatoriamente la `Fecha Trunco` y el `Motivo de trunco` (`RN-SIT-258`) para conmutar a **`Rechazado`** y macro-estado **`Trunco en B&S`**, actualizando la fecha y estado de trunco en el inventario de sitios;
  Disponiendo asimismo de la acción excepcional de **Rollback Administrativo** (`RN-SIT-259`) reservada para el rol Administrador a fin de revertir transaccionalmente el requerimiento a `En Proceso B&S` ante errores materiales  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Blindar jurídicamente la titularidad y ocupación predial de la estación base de telecomunicaciones, garantizando que ninguna obra civil ni energización comience sin la validación rigurosa de los acuerdos de renta, servidumbre y contratos legalizados, optimizando los tiempos del despliegue al habilitar en simultáneo los frentes de obra y energía  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 5.3: Validación Legal de Saneamiento y Contratos, Pase a Finalizado B&S y Rollback Administrativo**, tercera sub-fase de la Etapa 5 del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)** y modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_administrativa.md`](../../02_contexto/flujos/sites_inventory/gestion_administrativa.md) (`FLUJO-SIT-GES-ADM`):
  1. **Handoff y Precondición de Validación:**
     - La Empresa Colaboradora completó la carga de Licencias en `HU-SIT-051` (conmutada automática e inmediatamente a estado `Validado` al registrar FUIT y Declaración Jurada según `RN-SIT-248`).
     - Posteriormente, la EECC estructuró las condiciones de renta de infraestructura (preciario del Contrato Marco), piso, servidumbre y suministro, adjuntó el Contrato Individual y Checklist Torrero en `HU-SIT-052`, y pulsó el botón `FINALIZAR`.
     - Dicha acción colocó el componente contractual en estado **`Pendiente Validación`** (`RN-SIT-254`), encolando al candidato en la sub-pestaña `VALIDACIÓN` para la revisión colegiada del Área Legal de Integratel.
  2. **Acceso a la Sub-pestaña "VALIDACIÓN" y Filtros Multicriterio:**
     - El Gestor Legal o Administrador accede a la consola de `GESTIÓN ADMINISTRATIVA` e interactúa sobre la sub-pestaña **`VALIDACIÓN`** (seleccionada como activa).
     - La consola presenta una barra de filtros multicriterio para localizar candidatos:
       - `Codigo Seguimiento`: Campo de texto para búsqueda unívoca (ej. `CSA-TOR-COLO-2026&10-539-6`, `CSR-TOR-COLO-2026&10-694-2`).
       - `Nombre Estación`: Campo de texto para filtrar por nombre planificado (ej. `H_GOYENECHE`, `HOTEL_PRINCIPE`).
       - `Etapa Alta`: Selector desplegable de etapas del flujo (ej. `Gestion Administrativa`, `Gestion Entrega de Obra`).
       - `Estado Contratos`: Selector desplegable por estado de validación (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`).
       - Botón `FILTRAR`: Ejecuta la consulta reactiva y refresca la tabla paginada.
  3. **Grilla Operativa e Interacciones Disponibles:**
     - La tabla de validación despliega las columnas: `Menú` (`⋮`), `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación` (`EBC` / `HBTS`), `Empresa responsable`, `Estado de req. alta` (`En Proceso B&S`, `Finalizado B&S`, `Trunco en B&S`), `Etapa de alta` y `Estado Contratos`.
     - **Interacción en Columna `Menú` (`⋮`):**
       - Si el usuario cuenta con rol `Planificador`, despliega la opción `Ver Log` (icono de reloj). Al hacer clic, abre el diálogo modal de historial de auditoría con la bitácora de transiciones y observaciones de la estación.
     - **Interacción en Columna `Estado Contratos`:**
       - Presenta la etiqueta de estado de validación:
         - `Pendiente Validación`
         - `Validado`
         - `Devuelto`
         - `Rechazado`
       - Para perfiles con permiso `Validar Contratos` (roles `Legal` o `Administrador`), junto a la etiqueta se presenta el botón de menú contextual (`⋮`) con las opciones habilitadas según la regla `RN-SIT-255`:
         - **`Ver detalle`:** Disponible siempre (salvo que esté rechazado/trunco). Despliega el panel lateral drawer en modo de solo lectura mostrando: Términos Contractuales, Propietarios (Infraestructura, Piso, Servicio) y enlaces de descarga de los contratos cargados.
         - **`Aprobar`:** Habilitado únicamente cuando el estado es `Pendiente Validación`. Abre el diálogo modal de confirmación (*"¿Esta seguro que desea aprobar?"*). Al pulsar `Aceptar`, actualiza el estado a `Validado`, promueve el requerimiento a `Finalizado B&S` y dispara la bifurcación paralela (`RN-SIT-256`).
         - **`Observar`:** Habilitado siempre que el estado sea diferente de `Validado`. Abre el panel lateral drawer de observación para ingresar el texto mandatorio de la observación. Al confirmar, conmuta a `Devuelto`, guarda en bitácora (`RN-SIT-257`) y reactiva la edición en la sub-pestaña `REGISTRO` para la EECC.
         - **`Rechazar` / `Truncar`:**
           - Si la etapa es `Gestión Administrativa` y el estado es `Pendiente Validación`: Muestra la etiqueta `Rechazar`.
           - Si la etapa es `Gestión Administrativa` y el estado es `Validado`: Muestra la etiqueta `Truncar`.
           Abre el panel lateral drawer de truncamiento requiriendo obligatoriamente `Fecha Trunco` y `Motivo de trunco`. Conmuta a `Rechazado`, macro-estado a `Trunco en B&S`, y actualiza el inventario (`RN-SIT-258`).
  4. **Bifurcación Concurrente hacia Obras y Energía (`RN-SIT-256`):**
     - La aprobación legal es el hito que clausura la fase de saneamiento predial e inicializa en paralelo dos frentes operativos totalmente independientes y concurrentes:
       1) **Gestión de Entrega de Obra (Etapa 6 / `HU-SIT-054`):** Creación del movimiento para carga y validación de la Licencia/Acta de Entrega de Obra (LPE).
       2) **Gestión de Energía (Etapa 7 / `HU-SIT-055`):** Creación del movimiento para la gestión dual de Suministro de Energía AC y Rectificadores/Baterías DC.
  5. **Mecanismo de Rollback Administrativo (`RN-SIT-259`):**
     - Permite al usuario con rol `Administrador` retrotraer un candidato validado o en curso hacia `Gestión Administrativa`, reseteando el estado de validación y eliminando los registros posteriores para reiniciar la etapa en caso de contingencias mayores.

- **Paso previo en la operación (✅ Entregado):**  
  `HU-SIT-052` (Registro de Saneamiento Legal, Condiciones Económicas de Renta y Contratos), donde la Empresa Colaboradora finalizó la parametrización de términos contractuales, rentas, propietarios y contratos en la sub-pestaña `REGISTRO`, dejando el expediente en `Pendiente Validación`.
- **Paso posterior en la operación (✅ Entregado):**  
  - **Camino de Éxito (Aprobado):** Bifurcación en paralelo hacia dos caminos concurrentes:
    1) `HU-SIT-054` (Registro y Validación de Entrega Física de Obra - Archivo LPE).
    2) `HU-SIT-055` (Registro Independiente de Suministro de Energía AC y Energía DC).
  - **Camino Alternativo (Devuelto / Observado):** Retorno a `HU-SIT-052` en la sub-pestaña `REGISTRO` de la Empresa Colaboradora para subsanación documental o ajuste de condiciones.
  - **Camino Terminal (Rechazado / Trunco):** Finalización del ciclo de vida del candidato en estado `Trunco en B&S`.

- **Premisa de Estado Operativo:**  
  El requerimiento de alta debe encontrarse en estado `En Proceso B&S`, en etapa activa `Gestión Administrativa`, con el componente de Licencia en estado `Validado` y el componente de Contratos en estado `Pendiente Validación`. En el inventario de Códigos Únicos, el registro mantiene situación de `Inactivo` e `Inoperativo` conforme a `RN-SIT-020`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Sub-pestaña VALIDACIÓN** | Tab / Pestaña interactiva | **Sí** | Permite acceder a la consola de validación legal de candidatos. | ✅ Dato entregado. |
| **Filtro: Codigo Seguimiento** | Campo de texto | No | Permite filtrar coincidencias parciales o exactas por el código del candidato (ej. `CSA-...`, `CSR-...`). | ✅ Dato entregado. |
| **Filtro: Nombre Estación** | Campo de texto | No | Permite filtrar por nombre planificado del sitio (ej. `H_GOYENECHE`). | ✅ Dato entregado. |
| **Filtro: Etapa Alta** | Lista desplegable (Selector) | No | Permite filtrar candidatos por etapa (ej. `Gestion Administrativa`, `Gestion Entrega de Obra`). | ✅ Dato entregado. |
| **Filtro: Estado Contratos** | Lista desplegable (Selector) | No | Permite filtrar por estado de validación (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`). | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón de acción secundaria | **Sí** | Ejecuta la consulta reactiva con los filtros digitados y reinicia la paginación a la página 1. | ✅ Dato entregado. |
| **Menú Principal de Fila (`⋮`)** | Menú desplegable contextual | No | Despliega la opción `Ver Log` (solo visible si el usuario tiene rol `Planificador`). | ✅ Dato entregado. |
| **Columna Código Seguimiento** | Texto (solo lectura) | **Sí** | Muestra el código alfanumérico unívoco del candidato de sitio. | ✅ Dato entregado. |
| **Columna Código Req. Alta** | Texto (solo lectura) | **Sí** | Muestra el código oficial del requerimiento de origen (ej. `REQ-ALTA-PLAN-...`, `REQ-ALTA-REUB-...`). | ✅ Dato entregado. |
| **Columna Nombre de Estación** | Texto (solo lectura) | **Sí** | Muestra el nombre oficial de la estación planificada. | ✅ Dato entregado. |
| **Columna Tipo de estación** | Texto (solo lectura) | **Sí** | Muestra la tipología celular del sitio (`EBC` / `HBTS`). | ✅ Dato entregado. |
| **Columna Empresa responsable** | Texto (solo lectura) | **Sí** | Muestra la razón social de la Empresa Colaboradora (Torrero o Contratista) asignada al candidato. | ✅ Dato entregado. |
| **Columna Estado de req. alta** | Texto (solo lectura) | **Sí** | Muestra el macro-estado actual del requerimiento (`En Proceso B&S`, `Finalizado B&S`, `Trunco en B&S`). | ✅ Dato entregado. |
| **Columna Etapa de alta** | Texto (solo lectura) | **Sí** | Muestra la etapa activa del flujo (`Gestion Administrativa`). | ✅ Dato entregado. |
| **Etiqueta Estado Contratos** | Etiqueta de estado | **Sí** | Muestra el estado actual de la validación: `Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`. | ✅ Dato entregado. |
| **Menú Opciones Estado Contratos (`⋮`)** | Menú desplegable contextual | **Sí** | Menú contextual con las acciones según el estado de la validación (`Ver detalle`, `Aprobar`, `Observar`, `Rechazar`/`Truncar`). | ✅ Dato entregado. |
| **Diálogo modal: Texto de Confirmación de Aprobación** | Microtexto informativo | **Sí** | Texto en modal: *"¿Esta seguro que desea aprobar?"*. | ✅ Dato entregado. |
| **Diálogo modal: Botón Aceptar (Aprobar)** | Botón de acción principal | **Sí** | Conmuta el estado a `Validado`, macro-estado a `Finalizado B&S` e instancía los movimientos de Obra y Energía (`RN-SIT-256`). Muestra indicador de procesamiento. | ✅ Dato entregado. |
| **Panel lateral de Observación: Cabecera Informativa** | Panel informativo (3 tarjetas) | **Sí** | Muestra `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN` en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral de Observación: Campo de Observación** | Campo de texto multilínea | **Sí** | Campo obligatorio para detallar la observación legal o técnica que motiva la devolución (máx. 500 caracteres). | ✅ Dato entregado. |
| **Panel lateral de Observación: Botón Enviar / Guardar** | Botón de acción principal | **Sí** | Conmuta el estado a `Devuelto`, persiste en bitácora y reactiva la edición en la sub-pestaña `REGISTRO` (`RN-SIT-257`). Muestra indicador de procesamiento. | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Cabecera Informativa** | Panel informativo (3 tarjetas) | **Sí** | Muestra `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN` en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Selector de Fecha de Trunco** | Selector interactivo de fecha (Calendario) | **Sí** | Fecha calendario obligatoria del trunco. No puede ser posterior a la fecha actual (`RN-SIT-258`). | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Campo Motivo de trunco** | Campo de texto multilínea | **Sí** | Justificación detallada obligatoria del desistimiento o imposibilidad del sitio (`RN-SIT-258`). | ✅ Dato entregado. |
| **Panel lateral de Truncamiento: Botón Enviar / Guardar** | Botón de acción principal | **Sí** | Conmuta a `Rechazado` y macro-estado `Trunco en B&S`, actualizando inventario. Muestra indicador de procesamiento. *(Nota As-Is vs To-Be: En As-Is se envía directamente; en To-Be se intercala el diálogo de confirmación reforzado `MSG-SIT-WRN-053`).* | ✅ Dato entregado. |
| **Panel lateral de Detalle: Bloque Términos Contractuales** | Tarjetas de información | No | Muestra Tipo de Plazo, Plazo del Contrato (años), Límite de días y opciones de Vía Pública / Equipos por Torrero en modo de solo lectura. | ✅ Dato entregado. |
| **Panel lateral de Detalle: Bloque Propietario (Infraestructura, Piso, Servicio)** | Tarjetas de información | No | Muestra indicativo de renta, moneda, montos, razón social de empresas/propietarios y tipo de adquisición en modo de solo lectura para el Gestor Legal. | ✅ Dato entregado. |
| **Panel lateral de Detalle: Bloque Contratos Adjuntos** | Botón / Enlace de descarga | No | Enlaces interactivos con icono de adjunto para descargar Contrato Individual y documentos anexos. | ✅ Dato entregado. |
| **Diálogo modal de Historial de Acciones (`Ver Log`)** | Ventana modal / Diálogo | No | Lista cronológica con fecha, usuario, etapa y texto de observaciones formuladas a lo largo del flujo. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> 1. No incluye la edición de montos de renta, fechas de inicio de pago, datos de propietarios ni sustitución de archivos contractuales desde la sub-pestaña `VALIDACIÓN` (el Gestor Legal opera estrictamente en modo de solo lectura; cualquier corrección o ajuste debe ser canalizado devolviendo el expediente a la EECC mediante `Observar`).
> 2. No incluye la validación de obra civil (archivo LPE) ni validación de energía (AC/DC), las cuales corresponden a las historias `HU-SIT-054` y `HU-SIT-056`.
> 3. No incluye la conmutación del sitio a estado `Activo` ni `Operativo` en el inventario general; el sitio permanece `Inactivo` e `Inoperativo` hasta el registro mandatorio de la Fecha P.E.S. en la Etapa 8 (`HU-SIT-059`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Máquina de Estados del Requerimiento de Alta en B&S** | El requerimiento se encuentra en macro-estado `En Proceso B&S` y al ser aprobado legalmente transiciona formalmente a `Finalizado B&S`, o a `Trunco en B&S` en caso de rechazo. | ✅ Validado. |
| **`RN-SIT-020`** | **Comportamiento Reactivo y Derivación de Estados por Req. de Alta** | Al transicionar a `Finalizado B&S`, el Código Único en el inventario actualiza su requerimiento a finalizado, pero mantiene invariablemente su condición de `Inactivo` e `Inoperativo` con fechas P.E.S. y tráfico deshabilitadas. | ✅ Validado. |
| **`RN-SIT-021`** | **Saneamiento Legal, Condiciones de Renta y Expediente Contractual** | La evaluación legal recae sobre el expediente integral de licencias municipales, Declaración Jurada, preciarios de Contrato Marco, propietarios y contratos suscritos registrados en `HU-SIT-051` y `HU-SIT-052`. | ✅ Validado. |
| **`RN-SIT-022`** | **Compuerta Concurrente y Paralelismo de Obra y Energía** | La aprobación de saneamiento y contratos desbloquea de forma inmediata y en paralelo dos frentes operativos: `Gestión de Entrega de Obra` y `Gestión de Energía`, exigiendo que ambos culminen en `Validado` para avanzar a Implementación. | ✅ Validado. |
| **`RN-SIT-255`** | **Dictamen Legal Tripartito en Validación de Saneamiento y Contratos** | El especialista legal puede dictaminar: `Aprobar` (conmuta a `Validado` y promueve macro-estado), `Observar` (conmuta a `Devuelto` y registra en bitácora) o `Rechazar`/`Truncar` (conmuta a `Rechazado` y macro-estado `Trunco en B&S`). | ✅ Validado. |
| **`RN-SIT-256`** | **Conmutación a 'Finalizado B&S' y Bifurcación Concurrente Paralela hacia Entrega de Obra y Energía** | Al validar, el sistema actualiza el requerimiento a `Finalizado B&S`, actualiza inventario e inicializa en paralelo las etapas operativas concurrentes de `Entrega de Obra` y `Gestión de Energía`. | ✅ Validado. |
| **`RN-SIT-257`** | **Registro Mandatorio de Observaciones y Reactivación en Bandeja de Registro** | Si el dictamen es `Observar`, el campo de observación es estrictamente obligatorio. Se persiste en la bitácora de observaciones y se reactiva la acción de edición en la sub-pestaña `REGISTRO` de la EECC mostrando el panel destacado de observaciones. | ✅ Validado. |
| **`RN-SIT-258`** | **Registro Mandatorio de Fecha y Motivo de Trunco para Desistimiento en Saneamiento** | Si el dictamen es `Rechazar` o `Truncar`, son estrictamente obligatorios `Fecha Trunco` (no futura) y `Motivo de trunco`. Se actualiza inventario y macro-estado a `Trunco en B&S`. *(Comportamiento As-Is vs To-Be: En el sistema As-Is actual, la acción 'Truncar' abre directamente el formulario sin advertencia previa. Para el sistema To-Be en AWS, se incorpora un diálogo modal de confirmación reforzado previo `MSG-SIT-WRN-053` que advierte explícitamente que truncar un candidato validado cancelará las etapas concurrentes de Obra y Energía).* | ✅ Validado (As-Is documentado y requerimiento To-Be precisado con confirmación reforzada). |
| **`RN-SIT-259`** | **Rollback Administrativo de Contingencia para Reversión Controlada de Saneamiento** | Operación de uso administrativo interno reservada exclusivamente a perfiles Administradores de TI para regularizaciones operativas excepcionales. Reestablece el requerimiento al estado `En Proceso B&S` y etapa `Gestión Administrativa`, resetea la validación a estado inicial y purga registros posteriores. No envía notificaciones ni correos a las Empresas Colaboradoras. | ✅ Validado (Confirmado: uso interno exclusivo para Administrador/Dev en regularizaciones puntuales, sin notificaciones a EECC). |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Auditoría en Operaciones Transaccionales** | Toda acción resolutiva (aprobación, devolución u observación, trunco o rollback) debe registrarse con usuario, fecha/hora y detalle circunstanciado en las bitácoras de auditoría. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-053A` (Aprobación):  
    *Texto oficial:* *"Se Aprobo el contrato inicial con codigo: {seguimiento_codigo}"*  
    *(Notificación toast informativa).*
  - `MSG-SIT-SUC-053B` (Devolución / Observación):  
    *Texto oficial:* *"Se devolvio los contratos con codigo: {seguimiento_codigo}"*  
    *(Notificación toast informativa).*
  - `MSG-SIT-SUC-053C` (Rechazo / Trunco):  
    *Texto oficial:* *"Se rechazo el contrato inicial con codigo: {seguimiento_codigo}"*  
    *(Notificación toast informativa).*
  - `MSG-SIT-SUC-053D` (Rollback Administrativo):  
    *Texto oficial:* *"El proceso administrativo ha sido retrotraído satisfactoriamente para el candidato {seguimiento_codigo}."*  
    *(Notificación informativa en consola).*

- **Mensaje de Confirmación (Modal):**
  - `MSG-SIT-CNF-053`:  
    *Texto oficial:* *"¿Esta seguro que desea aprobar?"*  
    *(Diálogo modal emergente con opciones "Cancelar" y "Aceptar").*

- **Mensaje de Advertencia Reforzada (Modal To-Be - Requerimiento Nuevo):**
  - `MSG-SIT-WRN-053` (Alerta Reforzada en Truncamiento Post-Validación - Exclusivo To-Be):  
    *Texto oficial To-Be:* *"Advertencia: Está a punto de truncar un candidato que ya cuenta con expediente de saneamiento validado. Esta acción cancelará las etapas concurrentes de obra civil y energía en curso. ¿Desea continuar?"*  
    *(Diálogo modal con opciones "Cancelar" y "Continuar con el trunco". [Nota As-Is vs To-Be]: En el sistema As-Is actual no existe esta alerta previa y la acción abre directamente el panel lateral; se incorpora formalmente en el To-Be para salvaguardar la integridad de obras y contratos en ejecución).*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-053A` (Observación Vacía):  
    *Texto oficial:* *"La observación es obligatoria. Por favor ingrese el motivo de devolución."*  
    *(Bloqueo reactivo en interfaz y validación de campo).*
  - `MSG-SIT-ERR-053B` (Fecha de Trunco Vacía):  
    *Texto oficial:* *"La fecha trunco es obligatoria. Agregue una fecha, por favor."*  
    *(Validación en interfaz y mensaje toast de advertencia).*
  - `MSG-SIT-ERR-053C` (Motivo de Trunco Vacío):  
    *Texto oficial:* *"Porfavor ingrese el motivo de trunco."*  
    *(Validación de obligatoriedad en panel lateral de trunco).*
  - `MSG-SIT-ERR-053D` (Fecha de Trunco Futura):  
    *Texto oficial:* *"La fecha de trunco no puede ser posterior a la fecha actual del sistema."*  
    *(Validación cronológica de consistencia).*
  - `MSG-SIT-ERR-053E` (Falla Genérica de Procesamiento):  
    *Texto oficial:* *"Algo salió mal, por favor intente nuevamente."*  
    *(Notificación toast de alerta ante excepciones no controladas).*
  - `MSG-SIT-ERR-053F` (Recurso No Encontrado):  
    *Texto oficial:* *"No se encontró el recurso de seguimiento o código único para procesar la validación."*  
    *(Notificación informativa de error en interfaz).*

- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-WRN-053`: *"Advertencia: Está a punto de truncar un candidato que ya cuenta con expediente de saneamiento validado. Esta acción cancelará las etapas posteriores de obra y energía. ¿Desea continuar?"* (Recomendado para la confirmación de la acción Truncar post-validación).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Gestión Administrativa — Sub-pestaña VALIDACIÓN y Filtros
* **Archivo local:** [`assets/gestion_administrativa_validacion_listado_busqueda_saneamiento.png`](assets/gestion_administrativa_validacion_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola de Gestión Administrativa con la sub-pestaña `VALIDACIÓN` activa, la barra superior de filtros (`Codigo Seguimiento`, `Nombre Estación`, `Etapa Alta`, `Estado Contratos` y botón `FILTRAR`), y la tabla de resultados con las columnas de seguimiento, estación (`H_GOYENECHE`, `HOTEL_PRINCIPE`, etc.), tipo de estación (`EBC`), empresa colaboradora (`SETELSAT CONSULTING S.A.C`, `SITES DEL PERU S.A.C`), estado del requerimiento (`En Proceso B&S`), etapa (`Gestion Administrativa`) y la columna de etiquetas `Estado Contratos` destacando `PENDIENTE VALIDACIÓN` y `VALIDADO`, junto con el botón de menú de opciones contextuales (`⋮`).
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma distribución intuitiva, diseño responsive y paginación estándar.

### Referencia Visual 02: Vista de Detalle de Términos Contractuales, Propietarios y Contrato
* **Archivo local:** [`assets/gestion_administrativa_vista_detalle_busqueda_saneamiento.png`](assets/gestion_administrativa_vista_detalle_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral de detalle desplegado al pulsar `Ver detalle`:
  1) Cabecera superior con `CODIGO SEGUIMIENTO` (`CSA-TOR-COLO-2026&10-539-6`), `NOMBRE DE ESTACIÓN` (`H_GOYENECHE`) y etiqueta de `ESTADO VALIDACIÓN` (`PENDIENTE VALIDACIÓN`).
  2) Sección `TERMINOS CONTRACTUALES`: Tipo de Plazo (`Plazo forzoso`), Plazo del Contrato (`5` años), casillas de verificación de `Instalación en Vía Pública` (desmarcada) e `Instalación Equipos por Torrero` (marcada).
  3) Sección `PROPIETARIO`:
     - `INFRAESTRUCTURA`: Indicativo Renta (`Con renta`), Moneda (`PEN`), Monto (`1619.51`), Razón Social (`SETELSAT CONSULTING S.A.C`), Periodo de gracia, Fecha Inicio Pago y Tipo de Adquisición (`Torrero`).
     - `PISO`: Indicativo Renta (`Sin renta`), Razón Social, Periodicidad de pago (`Mensual`) y Tipo de Adquisición (`Torrero`).
     - `SERVICIO`: Razón Social (`INTEGRATEL PERU S.A.A.`) y Tipo de Adquisición (`Propio`).
  4) Sección `CONTRATOS`: Contrato individual con hipervínculo de descarga interactivo (`ARCHIVO SUBIDO 🔗`).
* **Comportamiento esperado en el nuevo sistema:** Presentar un panel lateral responsivo con secciones colapsables y visor de documentos adjuntos.

### Referencia Visual 03: Modal de Formulario para Aprobar Saneamiento y Contratos
* **Archivo local:** [`assets/modal_formulario_aprobar_busqueda_saneamiento.png`](assets/modal_formulario_aprobar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el diálogo modal de confirmación desplegado al seleccionar la acción `Aprobar` desde el menú de la columna `Estado Contratos`. Contiene la cabecera informativa con las 3 tarjetas (`CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y etiqueta de `ESTADO VALIDACIÓN`), la pregunta de confirmación en tipografía destacada (*"¿Esta seguro que desea aprobar?"*) y el botón de acción principal `Aceptar` con soporte para indicador de procesamiento.
* **Comportamiento esperado en el nuevo sistema:** Ventana de diálogo modal accesible con confirmación de dos pasos y bloqueo de botones contra doble clic.

### Referencia Visual 04: Formulario Drawer para Observar / Devolver Contratos
* **Archivo local:** [`assets/modal_formulario_observar_busqueda_saneamiento.png`](assets/modal_formulario_observar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral de formulario desplegado al pulsar la acción `Observar`. Presenta la cabecera informativa con las 3 tarjetas de seguimiento y estación, el contenedor de campo con etiqueta `Observacion`, texto de ayuda sugerido *"Escriba aqui la observacion"*, y el botón de acción principal `Aceptar` para procesar la devolución a la EECC.
* **Comportamiento esperado en el nuevo sistema:** Panel lateral con validación reactiva en tiempo real (mínimo 10 caracteres, contador regresivo de caracteres) y notificación toast al despachar la observación.

### Referencia Visual 05: Formulario Drawer para Truncar / Rechazar en Saneamiento
* **Archivo local:** [`assets/modal_formulario_truncar_busqueda_saneamiento.png`](assets/modal_formulario_truncar_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel lateral desplegado al seleccionar la opción `Rechazar` o `Truncar`. Contiene la cabecera informativa con las 3 tarjetas de estación, el selector de calendario `Fecha Trunco` y el campo de texto `Motivo de trunco` con texto de ayuda *"Escriba aqui el Motivo de trunco"*, rematado por el botón de acción principal `Aceptar`.
* **Comportamiento esperado en el nuevo sistema:** Formulario con selector de fecha delimitado (prohibiendo fechas futuras) y modal de confirmación reforzado antes de conmutar a `Trunco en B&S`.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `search-sanitation/sanitation` (Sub-pestaña `VALIDACIÓN`)  
- **Jira / Ticket Origen:** `REQ-HL-140-SIT-053` / `EPICA-HL-SIT-003` (Fase 5.3)  
- **Figma / UX:** `Pendiente de aprobación por CoE Frontend`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/gestion_administrativa.md`](../../02_contexto/flujos/sites_inventory/gestion_administrativa.md) (`FLUJO-SIT-GES-ADM`)  
- **Glosario de Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-019`, `RN-SIT-020`, `RN-SIT-021`, `RN-SIT-022`, `RN-SIT-255`, `RN-SIT-256`, `RN-SIT-257`, `RN-SIT-258`, `RN-SIT-259`)  
- **Matriz de Operaciones del Dominio:** [`02_contexto/matrices/matriz_sites_inventory.csv`](../../02_contexto/matrices/matriz_sites_inventory.csv) (Fila 53)  
- **Grabación de Navegación E2E:** Grabación interactiva Chrome DevTools As-Is (`Flujo_busqueda_saneamiento_end_to_end_origen_alta_plandeobras_torrero`)

