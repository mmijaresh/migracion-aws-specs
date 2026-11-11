---
id: HU-SIT-060
title: Bandeja Histórica de Seguimiento E2E, Ficha Consolidada, Bitácora de Auditoría por Etapa y Exportación Excel
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-043
  - HU-SIT-044
  - HU-SIT-045
  - HU-SIT-046
  - HU-SIT-047
  - HU-SIT-048
  - HU-SIT-049
  - HU-SIT-050
  - HU-SIT-051
  - HU-SIT-052
  - HU-SIT-053
  - HU-SIT-054
  - HU-SIT-055
  - HU-SIT-056
  - HU-SIT-057
  - HU-SIT-058
  - HU-SIT-059
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-003
  - RN-GLO-006
  - RN-SIT-005
  - RN-SIT-008
  - RN-SIT-011
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-023
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-09  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-060`  
  *(✅ Dato Entregado — correspondiente al Módulo Transversal de Consulta, Ficha Consolidada y Reportería de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` como la consola unificada de control y auditoría posterior a la culminación de cualquiera de las etapas operativas).*
- **Título de la Historia:** Bandeja Histórica de Seguimiento E2E, Ficha Consolidada, Bitácora de Auditoría por Etapa y Exportación Excel  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-SEG-HIS`, en las capturas de pantalla de la bandeja histórica, en la vista compacta/desplegada de la ficha consolidada y en los componentes de exportación).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Submódulo: `HISTÓRICO B&S` $\rightarrow$ Consola principal de seguimiento multicriterio, Grilla de resultados con paginación reactiva, Ficha Consolidada Master-Detail con 8 secciones acordeón colapsables (lectura integral de antecedentes y descarga de expedientes adjuntos), Modal de extracción de Sitios Implementados - Real State (SAP IFRS16), Descargador de Reporte de Auditoría CSV (pipe-delimited) y Exportador Consolidado de Seguimiento Excel multi-hoja (8 pestañas temáticas).  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Despliegue / Planificador / Gestor Integratel**: Con rol de consulta global y supervisión operativa (`isViewerBys`, `isRoleAdmin`, `isViewer`), para localizar rápidamente cualquier candidato de la red nacional mediante filtros avanzados, consultar el expediente integral de las 8 etapas, descargar los archivos adjuntos y exportar los consolidados de seguimiento y auditoría.  
  - Como **Empresa Colaboradora (`Torrero` / `Contratista`)**: Con rol de consulta restringida por empresa asignada (`RN-SIT-005`), para inspeccionar el avance histórico y las fichas técnicas exclusivamente de los candidatos asignados a su respectiva razón social.  
  - Como **Auditor de Procesos / Calidad**: Con permisos para exportar el reporte cronológico de auditoría con las acciones, transiciones de estado, fechas exactas y evaluadores intervinientes por cada etapa.  
  - Como **Analista Financiero / Gestor de Contratos**: Con permisos para extraer el reporte de sitios con puesta en servicio formalizada (`P.E.S.`) para la conciliación contable de arrendamiento en SAP (IFRS16).  
  *(✅ Roles y permisos verificados en el catálogo RBAC y en las reglas de segregación multi-tenant).*
- **Acción / Necesidad (Quiero):**  
  1. Acceder a la bandeja de `Histórico B&S`, visualizar la consola de filtros de cabecera (`Código Req. Alta`, `Código Único [creado en B&S]`, `Nombre Estación`, `Código Seguimiento`, `Estado Req. Alta`, `Etapa Alta` y filtro desplegable `Fecha Creación Req. Alta` en la opción `Más`), pulsar `FILTRAR` para ejecutar búsquedas reactivas paginadas y limpiar selectivamente los criterios mediante botones de cancelación rápida (`X`).  
  2. Visualizar la grilla de resultados con las columnas esenciales (`Acción`, `Código Req. Alta`, `Código Seguimiento`, `Código Único [creado en B&S]`, `Nombre de Estación`, `Estado de Req. Alta`, `Etapa de Alta`), paginación dinámica por lotes de 10 registros y selector de páginas directas.  
  3. Pulsar el icono de visualización (`👁️ Visualizar Histórico`) en una fila específica para navegar a la **Ficha Consolidada E2E** del candidato, visualizando la cabecera contextual de 4 tarjetas (`CÓDIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN`, `ESTADO REQ. ALTA`, `ETAPA ALTA ACTUAL`) y explorando los 8 acordeones colapsables de lectura integral:  
     - **Acordeón 1: Gestión de Requerimiento de Alta:** Datos generales de origen, año, proyecto, código único creado y anterior, motivos de reubicación, tipo de estación, coordenadas probables, radio, vendor RF, fechas/usuarios de creación y botones de descarga de archivos de presentación y datos del sitio.  
     - **Acordeón 2: Recepción y Designación de Sitio:** Tipo de construcción, construcción, razón social de la empresa asignada, fecha y usuario de asignación.  
     - **Acordeón 3: Gestión de Búsqueda:** Datos técnicos de RF (dirección, coordenadas exactas, ubigeo, tipo de zona, MSNM, enlace interactivo a Google Maps), características de la torre (ubicación, clasificación, tipo, altura de torre y edificio, mimetizado), botón de descarga del expediente `FVT/TSS` y paneles históricos de observaciones y truncos.  
     - **Acordeón 4: Gestión de Proyecto:** Expediente de anteproyecto, checklist AP, póliza de seguro, descargas y paneles históricos de observaciones y truncos.  
     - **Acordeón 5: Gestión Administrativa:** Subsecciones de Licencias (FUIT, D.J., Licencia Municipal, certificaciones ambientales), Renta (condiciones de piso, infraestructura, servidumbre, suministro eléctrico, propietarios) y Contratos (descarga de contratos individuales, tercerizados y contratos legalizados), junto con la bitácora de observaciones y truncos.  
     - **Acordeón 6: Gestión de Entrega de Obra:** Acta de culminación física de obra civil, botón de descarga del archivo `LPE` y panel de truncamiento si aplica.  
     - **Acordeón 7: Gestión de Energía:** Suministro de Energía AC (tipo, concesionaria, número de suministro, tarifa, potencia y descarga de Reporte AC `.zip`) y Suministro de Energía DC (rectificadores, baterías y descarga de Reporte DC `.zip`).  
     - **Acordeón 8: Gestión de Implementación:** Expediente de Acta de Aceptación y Carta de Inicio (gestor asignado, vinculación de `Item Plan` o fecha de instalación, fechas calculadas de inicio de pago por periodo de gracia, fecha mandatoria de puesta en servicio `P.E.S.` y código `Real State SAP`).  
  4. Pulsar el botón **`EXPORTAR A EXCEL`** desde la bandeja para descargar el **Reporte Consolidado Excel de B&S** (`Busqueda-saneamiento-historico.xlsx`), estructurado en 8 hojas temáticas (*Resumen, Gestión de Búsqueda, Gestión de Proyecto, Gestión de Licencia, Gestión de Administrativa, Gestión de Entrega de Obra, Gestión de Energía, Gestión de Implementación*), validando la restricción de ventana máxima de consulta de 3 meses.  
  5. Pulsar el botón **`REPORTE DE AUDITORÍA`** para descargar de forma asíncrona/streaming el archivo CSV consolidado (`reporte-auditoria-bys-DD-MM-YYYY.csv`), delimitado por barra vertical (`|`), con el histórico detallado de acciones, etapas, estados, marcas de tiempo y usuarios responsables.  
  6. Pulsar el botón **`SITIOS IMPLEMENTADOS - REAL STATE`** para desplegar el diálogo modal interactivo, seleccionar opcionalmente el `Mes` y el `Año`, y descargar el libro Excel (`sitios-implementados-real-state-DD-MM-YYYY.xlsx`) con los candidatos que cuentan con fecha `P.E.S.` registrada y estado `Finalizado Implementación`, para su conciliación con los registros inmobiliarios y financieros de SAP IFRS16.  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Centralizar y garantizar la gobernanza, trazabilidad y auditoría integral de extremo a extremo de todo el parque de emplazamientos celulares en Búsqueda y Saneamiento, permitiendo a los distintos actores operativos, gerenciales, legales y externos consultar en una única pantalla de alta fidelidad el historial completo del sitio, descargar los expedientes técnicos y contractuales sin fricción, y generar reportes ejecutivos y financieros que eliminen discrepancias contables y aceleren las fiscalizaciones regulatorias del MTC.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Consola Transversal de Seguimiento E2E, Ficha Consolidada y Reportería** de la Épica **`HL-SIT-003` (Gestión de Búsqueda y Saneamiento)**, modelada en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/seguimiento_historico_bys.md`](../../02_contexto/flujos/sites_inventory/seguimiento_historico_bys.md) (`FLUJO-SIT-SEG-HIS`) y complementaria al macro-flujo [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`):  
  1. **Consolidación de Evidencias Multi-Etapa:**  
     A diferencia de las bandejas transaccionales de las Etapas 1 a 8 (`HU-SIT-043` a `HU-SIT-059`) donde los expedientes transicionan de estado (`Pendiente Validación`, `Validado`, `Devuelto`, `Trunco`), la bandeja de Histórico B&S actúa como la **Fuente Única de Verdad de Consulta (Read-Only SSOT)**.  
  2. **Segregación Automática por Rol y Empresa (Multi-Tenant):**  
     Al acceder a la bandeja, el sistema identifica el perfil del usuario autenticado mediante su token de sesión (`RN-GLO-002`). Si el usuario pertenece a una Empresa Colaboradora externa (`Torrero` o `Contratista`), el backend aplica automáticamente la restricción de visibilidad (`RN-SIT-005`), mostrando únicamente los requerimientos donde dicha empresa figure como asignada (`empresa_asignada`). Si el usuario pertenece a Integratel (Planificación, Despliegue, Legal, Energía, Implementación, Administrador), visualiza la totalidad de los requerimientos a nivel nacional.  
  3. **Navegación Master-Detail y Acordeones Temáticos:**  
     Desde la grilla principal, el evaluador selecciona un candidato mediante la acción `Visualizar Histórico` (`👁️`), resolviendo la URL `/searchsanitation/history/:trackingCode`. La pantalla renderiza de inmediato una cabecera contextual de 4 tarjetas informativas y despliega 8 acordeones colapsables correspondientes a las fases del workflow, permitiendo abrir/cerrar secciones de forma independiente sin perder el estado de la vista.  
  4. **Descarga Unificada de Archivos Sustentatorios:**  
     Dentro de cada acordeón, los archivos cargados durante la operación (presentaciones, datos de sitio, expedientes FVT/TSS, planos de anteproyecto, checklist AP, pólizas de seguro, licencias municipales, declaraciones juradas, contratos legalizados, actas de entrega de obra LPE, reportes energéticos AC/DC, actas de aceptación y cartas de inicio) disponen de botones de descarga directa con validación de extensión y peso (`RN-GLO-006`).  
  5. **Triple Canal de Exportación y Reportería:**  
     - **Reporte Consolidado Excel (8 Hojas):** Exportación integral estructurada en pestañas temáticas, restringida a un rango de 3 meses para salvaguardar el rendimiento operativo de la plataforma.  
     - **Reporte de Auditoría CSV (Pipe Delimited):** Generación en tiempo real de la cronología de estados y evaluadores por etapa.  
     - **Reporte Sitios Implementados Real State:** Diálogo modal especializado para el control de devengo de arrendamiento con fecha `P.E.S.` y códigos contables de SAP.  

- **Paso previo en la operación (✅ Entregado):**  
  Cualquier interacción previa en el ciclo de vida de B&S: creación de requerimiento de alta (`HU-SIT-043` / `HU-SIT-044`), asignación de empresa colaboradora (`HU-SIT-046`), o validación técnica en cualquiera de las fases subsiguientes (`HU-SIT-047` a `HU-SIT-059`). Los requerimientos son visibles en esta bandeja desde su nacimiento en estado `Por asignar` hasta su finalización o truncamiento definitivo.  

- **Paso posterior en la operación (✅ Entregado):**  
  Análisis gerencial y operativo del estado de despliegue, auditoría de tiempos de atención por fase, fiscalización documentaria frente a requerimientos del regulador (MTC/OSIPTEL), o transferencia del reporte de Real State al equipo financiero para la gestión contable de pasivos por arrendamiento en SAP (normativa IFRS16).  

- **Premisa de Estado Operativo:**  
  La bandeja histórica no restringe el acceso por estado del candidato: soporta expedientes en estado `Por asignar`, `Asignado`, `En Proceso B&S`, `Finalizado B&S`, `En inicio de implementación`, `En Proceso de Implementación`, `Finalizado Implementación`, `Trunco en B&S` y `Trunco en Implementación`. Es estrictamente una consola de solo lectura; cualquier alteración de expedientes debe canalizarse por los módulos operativos o por Rectificación Documentaria (`HU-SIT-062`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Cabecera y Filtros de Búsqueda (Bandeja Histórica)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Req. Alta** | Input de texto con botón borrar (`X`) | No | Permite ingresar el código formal del requerimiento (ej: `REQ-ALTA-PLAN-202511&13-539`). Dispone de botón `X` para limpiar el campo en un clic. | ✅ Dato entregado. |
| **Código único [creado en B&S]** | Input de texto | No | Búsqueda por el Código Único generado en la etapa de Búsqueda tras la validación RF (ej: `AR00845`, `CU00962`, `LI07394`). | ✅ Dato entregado. |
| **Nombre Estación** | Input de texto con botón borrar (`X`) | No | Filtro por nombre asignado o planning de la estación celular (ej: `H_GOYENECHE`, `HOTEL_PRINCIPE`). | ✅ Dato entregado. |
| **Codigo Seguimiento** | Input de texto con botón borrar (`X`) | No | Filtro por código alfanumérico unívoco de seguimiento generado en la designación (ej: `CSA-TOR-COLO-2026&10-539-6`). | ✅ Dato entregado. |
| **Estado Req. Alta** | Selector Dropdown con botón borrar (`X`) | No | Lista desplegable con los 9 estados oficiales: `Por asignar`, `Asignado`, `En Proceso B&S`, `Finalizado B&S`, `En inicio de implementación`, `En Proceso de Implementación`, `Finalizado Implementación`, `Trunco en B&S`, `Trunco en Implementación`. | ✅ Dato entregado. |
| **Etapa Alta** | Selector Dropdown con botón borrar (`X`) | No | Lista desplegable con las etapas operativas: `Gestion Busqueda`, `Gestion Proyecto`, `Gestion Licencia`, `Gestion Administrativa`, `Gestion Entrega de Obra`, `Gestion Energía`, `Gestion Implementacion`. | ✅ Dato entregado. |
| **Botón MÁS (Filtros Avanzados)** | Menú Popover / Botón con icono de 3 puntos | No | Despliega menú contextual con la opción `Fecha Creacion Req. Alta`. Al marcar el checkbox, expone un control de rango de fechas (`DatePicker`). | ✅ Dato entregado. |
| **Fecha Creación Req. Alta** | Selector de Rango de Fechas (Desde - Hasta) | No | Se activa al marcar el checkbox en el menú `MÁS`. Permite acotar la búsqueda por fecha de registro inicial del requerimiento de alta. | ✅ Dato entregado. |
| **Botón FILTRAR** | Botón Primario (Fucsia/Magenta) | **Sí** | Ejecuta la consulta reactiva con los parámetros ingresados y reinicia la paginación a la página 1. | ✅ Dato entregado. |
| **Botón EXPORTAR A EXCEL** | Botón Primario (Fucsia/Magenta) con Tooltip | No | Dispone de tooltip informativo: *"Solo se exportan datos con un limite de 3 meses"*. Genera y descarga el libro Excel consolidado con 8 hojas temáticas. | ✅ Dato entregado. |
| **Botón REPORTE DE AUDITORÍA** | Botón Secundario (Morado Oscuro) | No | Dispara la descarga asíncrona del archivo CSV con la bitácora de auditoría histórica (`reporte-auditoria-bys-DD-MM-YYYY.csv`). | ✅ Dato entregado. |
| **Botón SITIOS IMPLEMENTADOS - REAL STATE** | Botón Secundario (Morado Oscuro) | No | Abre la ventana modal interactiva para parametrizar y descargar el reporte de conciliación financiera inmobiliaria de SAP. | ✅ Dato entregado. |

---

### 3.2 Grilla de Resultados (HistoryTable)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Acción** | Botón de icono (`👁️ Visualizar Histórico`) | **Sí** | Presenta icono de ojo con tooltip contextual. Al pulsar, navega a la Ficha Consolidada del candidato (`/searchsanitation/history/:trackingCode`). | ✅ Dato entregado. |
| **Código Req. Alta** | Texto plano (Solo lectura) | **Sí** | Muestra el código de requerimiento de alta generado (ej: `REQ-ALTA-PLAN-202511&13-539`). | ✅ Dato entregado. |
| **Código Seguimiento** | Texto plano (Solo lectura) | **Sí** | Muestra el código de seguimiento asignado (`CSA-...` o `CSR-...`). | ✅ Dato entregado. |
| **codigo unico [creado en B&S]** | Texto plano (Solo lectura) | No | Muestra el Código Único de inventario si ya nació en la Etapa 3; si no ha nacido, se visualiza en blanco. | ✅ Dato entregado. |
| **Nombre de Estación** | Texto plano (Solo lectura) | **Sí** | Rótulo formal de la estación base celular. | ✅ Dato entregado. |
| **Estado de req. alta** | Chip / Texto plano | **Sí** | Visualiza el estado actual del requerimiento dentro de la máquina de estados. | ✅ Dato entregado. |
| **Etapa de alta** | Texto plano (Solo lectura) | No | Nombre de la etapa operativa en la que se encuentra el expediente. | ✅ Dato entregado. |
| **Controles de Paginación** | Barra de paginación reactiva | **Sí** | Navegación entre páginas (`<`, números `1, 2, 3...`, `>`, botón última página) y contador total (ej: `Total 1616`). | ✅ Dato entregado. |

---

### 3.3 Ficha Consolidada E2E (Master Detail)

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera: CÓDIGO SEGUIMIENTO** | Tarjeta contextual informativa | **Sí** | Muestra en tipografía destacada el código de seguimiento del sitio consultado. | ✅ Dato entregado. |
| **Cabecera: NOMBRE DE ESTACIÓN** | Tarjeta contextual informativa | **Sí** | Muestra en tipografía destacada el nombre del emplazamiento. | ✅ Dato entregado. |
| **Cabecera: ESTADO REQ. ALTA** | Tarjeta contextual informativa | **Sí** | Visualiza el estado actual del requerimiento (ej: `En Proceso B&S`). | ✅ Dato entregado. |
| **Cabecera: ETAPA ALTA ACTUAL** | Tarjeta contextual informativa | **Sí** | Visualiza la etapa vigente en la que se ubica el candidato (ej: `Gestion Administrativa`). | ✅ Dato entregado. |
| **Acordeón 1: GESTIÓN DE REQUERIMIENTO DE ALTA** | Sección colapsable (Abierta por defecto) | **Sí** | Expone: Origen de alta, Año Proyecto, Nombre Proyecto, Código Único Creado, Código Único Anterior, Motivo y Argumento de Reubicación, Tipo de Estación, Latitud/Longitud Probable, Altura Ideal, Radio (m), Vendor RF, botones de descarga de archivos `Presentación del sitio` y `Datos del sitio`, Fecha y Usuario de creación. | ✅ Dato entregado. |
| **Acordeón 2: RECEPCIÓN Y DESIGNACIÓN DE SITIO** | Sección colapsable (Abierta por defecto) | **Sí** | Expone: Tipo de construcción (`Nuevo` / `Existente`), Construcción (`Coubicación Torrero`, `BTS`, etc.), Razón Social de la Empresa Asignada, Fecha y Usuario de asignación. | ✅ Dato entregado. |
| **Acordeón 3: GESTIÓN DE BÚSQUEDA** | Sección colapsable (Abierta por defecto) | **Sí** | Expone: Contenedor `DATOS DE RF` con Ubicación (Dirección, Coordenadas exactas, Ubigeo, Tipo de zona, MSNM, enlace directo a Google Maps), Contenedor `TORRE` (Ubicación de torre, Clasificación, Tipo de torre, Altura de torre y de edificio, Tipo y nombre de Mimetizado), botón de descarga de archivo `FVT/TSS` y paneles de observaciones/truncos si existieron devoluciones. | ✅ Dato entregado. |
| **Acordeón 4: GESTIÓN DE PROYECTO** | Sección colapsable (Cerrada por defecto) | **Sí** | Expone: Datos del expediente de Anteproyecto (Fotomontaje, Plano de Arquitectura, Plano de Ubicación EBC, Checklist AP, Póliza de Seguro), botones de descarga de documentos y paneles de observaciones/truncos. | ✅ Dato entregado. |
| **Acordeón 5: GESTIÓN ADMINISTRATIVA** | Sección colapsable (Cerrada por defecto) | **Sí** | Expone: 1) `DATOS DE LICENCIA` (FUIT, Declaración Jurada, Licencia Municipal, certificaciones ambientales); 2) `DATOS DE RENTA` (Condiciones contractuales, plazos, tarifa, propietarios de Infraestructura, Piso, Servidumbre y Suministro Eléctrico); 3) `CONTRATOS` (descarga de contratos individuales, tercerizados, legalizados y checklist), junto a bitácoras de observaciones/truncos. | ✅ Dato entregado. |
| **Acordeón 6: GESTIÓN DE ENTREGA DE OBRA** | Sección colapsable (Cerrada por defecto) | **Sí** | Expone: Datos de validación de entrega física de obra civil y botón de descarga del archivo `LPE` (Licencia / Acta de Entrega de Obra). | ✅ Dato entregado. |
| **Acordeón 7: GESTIÓN DE ENERGÍA** | Sección colapsable (Cerrada por defecto) | **Sí** | Expone: 1) `ENERGÍA AC` (Tipo de adquisición, concesionaria eléctrica, número de suministro, tarifa, potencia y descarga de Reporte AC `.zip`); 2) `ENERGÍA DC` (Rectificadores, bancos de baterías, capacidades y descarga de Reporte DC `.zip`). | ✅ Dato entregado. |
| **Acordeón 8: GESTIÓN DE IMPLEMENTACIÓN** | Sección colapsable (Cerrada por defecto) | **Sí** | Expone: Acta de Aceptación (fecha y archivo), Carta de Inicio (gestor asignado, fecha de carta, vinculación de `Item Plan` o fecha de inicio de instalación, cálculo de inicio de pago por periodo de gracia), Fecha mandatoria de puesta en servicio (`P.E.S.`) y Código `Real State SAP` (IFRS16). | ✅ Dato entregado. |

---

### 3.4 Diálogo Modal: Sitios Implementados - Real State

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Título del Modal** | Rótulo de cabecera | **Sí** | Rótulo: *"Sitios Implementados - Real State"*. | ✅ Dato entregado. |
| **Mes** | Selector Dropdown | No | Opciones: `Enero` (`01`) a `Diciembre` (`12`). Permite filtrar por mes de puesta en servicio (`P.E.S.`). Si no se selecciona, extrae todo el año o histórico disponible. | ✅ Dato entregado. |
| **Año** | Selector Dropdown | No | Opciones: Años desde `2010` hasta `2026`. Permite filtrar por año de puesta en servicio (`P.E.S.`). | ✅ Dato entregado. |
| **Botón Cerrar** | Botón de texto (Rojo) | **Sí** | Cierra la ventana modal y reinicia el formulario. | ✅ Dato entregado. |
| **Botón Descargar** | Botón Primario (Azul/Púrpura) | **Sí** | Genera la descarga del archivo Excel `sitios-implementados-real-state-DD-MM-YYYY.xlsx` con los sitios filtrados. | ✅ Dato entregado. |

---

> 🚫 **Fuera de Alcance para esta HU:**  
> 1. Modificación, edición o sobrescritura directa de campos o datos maestros desde la Ficha Consolidada (la pantalla es estrictamente de visualización y consulta; cualquier corrección debe ejecutarse en las bandejas operativas correspondientes de las Etapas 1 a 8 o mediante Rectificación Documentaria `HU-SIT-062`).  
> 2. Transición o cambio de estados en la máquina de estados (el módulo no altera `id_estado_reqalta` ni `id_etapa_alta`).  
> 3. Carga de nuevos archivos adjuntos (los botones de la ficha son exclusivamente de descarga/lectura).  
> 4. Edición o guardado del Código Real State de SAP (esta acción pertenece a la subetapa especializada de finanzas en `HU-SIT-059`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | El acceso a la bandeja histórica, visualización de fichas y descarga de reportes exige sesión activa y token JWT con roles autorizados (`isViewerBys`, `isRoleAdmin`, `isViewer`). Si el usuario no cuenta con privilegios, la interfaz bloquea el renderizado y muestra el mensaje correspondiente. | ✅ Validado. |
| **`RN-GLO-003`** | **Trazabilidad Documental y Evidencias** | Toda descarga de archivo adjunto en la Ficha Consolidada debe resolver la ruta física o almacenamiento seguro del documento vinculado al identificador de la etapa respectiva, garantizando la integridad de las evidencias técnicas, ambientales y contractuales. | ✅ Validado. |
| **`RN-GLO-006`** | **Estándar de Archivos y Límites de Carga** | Los documentos descargables corresponden a los formatos estándar admitidos por la plataforma (`.pdf, .doc, .docx, .xls, .xlsx, .zip`) con límites de hasta 10 MB. | ✅ Validado. |
| **`RN-SIT-005`** | **Segregación de Acceso por Empresa Colaboradora (Multi-Tenant)** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`Torrero` o `Contratista`), el backend filtra de forma mandatoria la consulta para devolver únicamente los requerimientos asignados a su razón social. Los usuarios corporativos de Integratel y administradores acceden a la visión consolidada nacional. | ✅ Validado. |
| **`RN-SIT-008`** | **Hitos Operativos de Puesta en Servicio (P.E.S.)** | Para que un candidato sea incluido en el reporte de `Sitios Implementados - Real State`, debe contar obligatoriamente con la fecha `P.E.S.` registrada y encontrarse en el estado terminal `Finalizado Implementación`. | ✅ Validado. |
| **`RN-SIT-011`** | **Auditoría de Acceso y Consulta de Ficha Técnica** | La apertura de la ficha consolidada y la extracción de reportes masivos deben registrarse en los logs de auditoría de la plataforma para fines de control de seguridad de la información. | ✅ Validado. |
| **`RN-SIT-019`** | **Estructura del Código de Seguimiento** | El Código de Seguimiento visualizado en la cabecera y en la grilla debe cumplir con la estructura canónica oficial: `CSA-TOR-[COLO/NUEVO]-YYYY&MM-ID-CORR` para Sitios Nuevos, o `CSR-TOR-[COLO/NUEVO]-YYYY&MM-ID-CORR` para Reubicaciones. | ✅ Validado. |
| **`RN-SIT-020`** | **Derivación y Exposición de Estados de Requerimiento de Alta** | La bandeja debe reflejar de forma exacta el estado en el que se encuentra el requerimiento dentro de su ciclo de vida, sin retrasos de indexación ni inconsistencias con las tablas maestras. | ✅ Validado. |
| **`RN-SIT-023`** | **Visualización Concurrente de Etapas Finales** | La Ficha Consolidada debe presentar de forma organizada y paralela la información de Entrega de Obra (Etapa 6), Energía (Etapa 7) e Implementación (Etapa 8), reflejando las compuertas concurrentes validadas. | ✅ Validado. |
| **`RN-SIT-060-01`** | **Restricción de Ventana Temporal para Exportación Excel (3 Meses)** | La acción `EXPORTAR A EXCEL` aplica una regla de negocio de rendimiento que limita la exportación a un rango máximo de 3 meses. Si el usuario intenta exportar sin filtros que cumplan esta ventana, la herramienta notifica mediante el tooltip y restringe el volumen de datos para prevenir saturación de memoria. | ⚠️ El funcional debe confirmar si se debe forzar la captura obligatoria de fechas si no se especifica ningún filtro. |
| **`RN-SIT-060-02`** | **Estructura Multi-Hoja del Reporte Excel de B&S** | El archivo generado por `EXPORTAR A EXCEL` (`Busqueda-saneamiento-historico.xlsx`) debe contener obligatoriamente 8 pestañas temáticas perfectamente homologadas: 1. Resumen, 2. Gestión de Búsqueda, 3. Gestión de Proyecto, 4. Gestión de Licencia, 5. Gestión de Administrativa, 6. Gestión de Entrega de Obra, 7. Gestión de Energía, 8. Gestión de Implementación. | ✅ Validado. |
| **`RN-SIT-060-03`** | **Formato Específico del Reporte de Auditoría CSV** | El archivo generado por `REPORTE DE AUDITORÍA` debe generarse en formato CSV con codificación UTF-8 con BOM y delimitador de campo barra vertical, con las 8 columnas obligatorias: `codigo_unico`, `nombre_estacion`, `req_alta_codigo`, `seguimiento_codigo`, `etapa_alta`, `accion`, `fecha_accion`, `usuario_accion`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito y Descarga:**
  - `MSG-SUC-060`: *"Se esta descargando el archivo."* (Notificación toast en verde al inicializar la transmisión del reporte de auditoría o Real State).
  - `MSG-SUC-061`: *"Se descargo el archivo."* (Notificación toast en verde tras la finalización exitosa de la descarga del reporte Excel consolidado o archivo adjunto).
- **Mensajes de Advertencia y Notificación Informativa:**
  - `MSG-INF-060`: *"Solo se exportan datos con un limite de 3 meses"* (Texto expuesto en el tooltip del botón de exportación a Excel).
  - `MSG-INF-061`: *"No se encontraron resultado."* (Rótulo renderizado en el cuerpo de la pantalla si el código de seguimiento consultado no existe o no devuelve registros).
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-060`: *"Udted no tiene permisos para ver esta sección"* (Mensaje de bloqueo en pantalla completa cuando el token del usuario no cumple con los perfiles `isViewerBys`, `isRoleAdmin` o `isViewer`).
  - `MSG-ERR-061`: *"Algo salió mal, por favor intente nuevamente."* (Notificación toast de error ante fallas de conectividad o excepciones no controladas en la descarga del archivo).
  - `MSG-ERR-062`: *"Error al generar reporte codigos unicos, porfavor contacte a soporte"* (Notificación toast de error si la generación de firma criptográfica o token temporal de descarga falla).
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-ERR-063`: *"El rango de fechas seleccionado supera el límite permitido de 3 meses para la exportación a Excel. Por favor ajuste los filtros."* *(⚠️ Recomendado por el Reality Checker para formalizar la restricción de `RN-SIT-060-01`).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Histórica de Seguimiento E2E con Filtros y Grilla
* **Archivo local:** [`assets/listado_historico_busqueda_saneamiento.png`](assets/listado_historico_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada):**  
  Muestra la consola principal de `Búsqueda & Saneamiento` $\rightarrow$ `HISTORICO B&S` con el menú lateral colapsable, la fila de filtros de cabecera (`Código Req. Alta`, `Código unico [creado en B&S]`, `Nombre Estación`, `Codigo Seguimiento`, `Estado Req. Alta`, `Etapa Alta`), botón desplegable `MÁS`, botones de acción `FILTRAR`, `EXPORTAR A EXCEL`, `REPORTE DE AUDITORÍA` y `SITIOS IMPLEMENTADOS - REAL STATE`. En la parte inferior se aprecia la grilla paginada con 10 registros por página, totalizador de 1516 registros y selector de páginas con navegación directa.  
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma distribución limpia y reactiva en Angular 17+, mejorando la responsividad en pantallas compactas y optimizando la velocidad de carga de la grilla.

---

### Referencia Visual 02: Ficha Consolidada E2E - Vista Compacta (Acordeones Colapsados)
* **Archivo local:** [`assets/vista_compacta_ficha_consolidada_busqueda_saneamiento.png`](assets/vista_compacta_ficha_consolidada_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada):**  
  Muestra la consola de detalle `/searchsanitation/history/:trackingCode` tras pulsar el icono de visualización (`👁️`). Se observa la flecha de retorno a la bandeja, el título *"HISTORICO DE CÓDIGO SEGUIMIENTO"*, las 4 tarjetas de cabecera (`CODIGO SEGUIMIENTO: CSA-TOR-COLO-2026&10-539-6`, `NOMBRE DE ESTACIÓN: H_GOYENECHE`, `ESTADO REQ. ALTA: En Proceso B&S`, `ETAPA ALTA ACTUAL: Gestion Administrativa`), y la estructura de acordeones colapsables para las 8 fases: Gestión de Requerimiento de Alta, Recepción y Designación de Sitio, Gestión de Búsqueda, Gestión de Proyecto, Gestión Administrativa, Gestión de Entrega de Obra, Gestión de Energía y Gestión de Implementación.  
* **Comportamiento esperado en el nuevo sistema:** Implementar componentes de acordeón accesibles (WAI-ARIA) con animación suave de apertura/cierre y persistencia de estado durante la sesión de navegación.

---

### Referencia Visual 03: Ficha Consolidada E2E - Vista Desplegada (Atributos Técnicos y Descargas)
* **Archivo local:** [`assets/vista_desplegada_ficha_consolidada_busqueda_saneamiento.png`](assets/vista_desplegada_ficha_consolidada_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada):**  
  Muestra los acordeones en estado expandido:  
  - En `GESTIÓN DE REQUERIMIENTO DE ALTA`: Se observan los valores de Origen (`Plan de Obras`), Año (`2026`), Proyecto (`Plan 2026`), Código Único (`AR00845`), Tipo de Estación (`EBC` / `MACRO-CELDA`), Nombre, Coordenadas probables (`-16.402572`, `-71.527677`), Altura ideal (`30`), Radio (`200`), Vendor (`HUAWEI DEL PERU SAC`), botones de descarga de archivos sustentatorios y fecha/usuario de creación.  
  - En `RECEPCIÓN Y DESIGNACIÓN DE SITIO`: Tipo de construcción (`Existente`), Construcción (`Coubicación Torrero`), Razón Social (`SETELSAT CONSULTING S.A.C`), fecha y usuario de asignación.  
  - En `GESTIÓN DE BÚSQUEDA`: Contenedor `DATOS DE RF` con la dirección física (`Calle Siglo XX N° 229 Cercado Arequipa`) y coordenadas exactas.  
* **Comportamiento esperado en el nuevo sistema:** Preservar la organización de contenedores tipo `LegendContainer` y la descarga segura de archivos adjuntos mediante enlaces firmados temporales (S3 Pre-signed URLs).

---

### Referencia Visual 04: Modal de Bitácora de Acciones y Observaciones por Etapa
* **Archivo local:** [`assets/modal_log_acciones_busqueda_saneamiento.png`](assets/modal_log_acciones_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada):**  
  Muestra la ventana modal de bitácora y trazabilidad de acciones por etapa, donde se listan cronológicamente las transiciones de estado, los usuarios que observaron o devolvieron un expediente, la fecha y hora exacta del movimiento y los comentarios técnicos registrados para fines de auditoría.  
* **Comportamiento esperado en el nuevo sistema:** Renderizar la bitácora histórica en una línea de tiempo (timeline) reactiva y descargable.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (Legacy):** `/searchsanitation/history` y `/searchsanitation/history/:trackingCode` en plataforma Sites Inventory / HubLean.  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/seguimiento_historico_bys.md`](../../02_contexto/flujos/sites_inventory/seguimiento_historico_bys.md) (`FLUJO-SIT-SEG-HIS`).  
- **Macro-Flujo de Búsqueda y Saneamiento:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).  
- **Glosario del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Matriz de Operaciones Macro:** Proceso `HL-140` en [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv).  
- **Jira / Ticket Origen:** `EPICA-HL-SIT-003` (Descomposición de Búsqueda y Saneamiento - Historia 19).  
- **Figma / UX:** `Pendiente de homologación To-Be en Design System Angular 17+`.

