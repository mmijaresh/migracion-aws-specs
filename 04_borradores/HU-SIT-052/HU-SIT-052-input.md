---
id: HU-SIT-052
title: Registro de Saneamiento Legal, Condiciones Económicas de Renta (Preciario, Piso, Servidumbre, Suministro) y Contratos
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
  - HU-SIT-063
prerequisites:
  - HU-SIT-051
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-250
  - RN-SIT-251
  - RN-SIT-252
  - RN-SIT-253
  - RN-SIT-254
  - RN-GLO-002
  - RN-GLO-004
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

- **Código / ID de Historia:** `HU-SIT-052`  
  *(✅ Dato Entregado — correspondiente a la Fase 5.2 de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` y correlativa a `HU-SIT-051` y `HU-SIT-053`).*
- **Título de la Historia:** Registro de Saneamiento Legal, Condiciones Económicas de Renta (Preciario, Piso, Servidumbre, Suministro) y Contratos  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-GES-ADM` y en la grabación interactiva E2E).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 5: `Gestión Administrativa` $\rightarrow$ Sub-pestaña `REGISTRO` $\rightarrow$ Columna `Contratos` $\rightarrow$ Panel lateral drawer de Atención de Saneamiento y Contratos  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Empresa Colaboradora (`Torrero` / `Contratista` con permisos `Registrar Renta`, `Registrar Contratos`, `Editar Renta`, `Editar Contratos`, o rol `Administrador`)  
  *(✅ Roles y permisos verificados en el catálogo RBAC y en la base de datos).*
- **Acción / Necesidad (Quiero):** Acceder a la bandeja de Gestión Administrativa dentro de la sub-pestaña `REGISTRO`, filtrar y localizar el candidato asignado cuyo registro de Licencias se encuentre completado (conmutado automática e inmediatamente a estado `Validado` al guardar el FUIT y Declaración Jurada en `HU-SIT-051` según `RN-SIT-248`, sin requerir validación ni observación manual previa), presionar el botón de acción en la columna `Contratos` para desplegar el formulario drawer lateral de atención, consultar la cabecera del candidato y el panel de observaciones previas en caso de devoluciones legales, parametrizar los términos contractuales (tipo de plazo forzoso, plazo automático de 5 años para Coubicación o 10 años para Sitio Nuevo, límite de días de preaviso de desocupación, indicadores de instalación en vía pública e instalación de equipos por torrero), registrar las condiciones económicas y propietarios de **Infraestructura** (con autocompletado y fijación de tarifa desde el Preciario oficial del Contrato Marco según tipo/altura de torre, zona y co-localizados, preservando las excepciones para sitios singulares), **Piso** (indicativo de renta, moneda, monto, cantidad de co-ubicados, cálculo proporcional de Monto Neto TDP con tolerancia As-Is $\pm 0.05\%$, periodicidad de pago, titularidad torrero/tercero y opción de subarrendamiento con sus respectivas personas naturales o jurídicas asociadas), **Servicio** (servidumbre de paso) y **Suministro Eléctrico**, adjuntar obligatoriamente el archivo sustentatorio de **Contrato Individual (\*)** en formato `.pdf`, incorporar de forma mandatoria el **Contrato Tercero (\*\*)** en `.pdf` cuando exista subarrendamiento o predio de terceros, adjuntar el **Checklist Torrero (\*)** en `.pdf` para candidatos del flujo Torrero, y presionar el botón **FINALIZAR** para transferir los documentos a almacenamiento seguro, conmutar el estado del componente de Contratos a **`Pendiente Validación`** (`RN-SIT-254`) y encolar el expediente para la evaluación y certificación por parte del Gestor Legal de Integratel (`HU-SIT-053`)  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Garantizar la estricta seguridad jurídica, la titularidad predial indiscutible y el alineamiento económico con las matrices tarifarias corporativas pactadas en los Contratos Marco con las empresas torreras y contratistas, asegurando que los compromisos de renta y servidumbre cuenten con expedientes contractuales idóneos antes del desembolso de fondos, la ejecución de obras civiles y la energización de la estación  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 5.2: Registro de Saneamiento Legal, Condiciones Económicas de Renta y Contratos**, correspondiente a la Etapa 5 del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)** y detallada formalmente en el flujo oficial de proceso [`02_contexto/flujos/sites_inventory/gestion_administrativa.md`](../../02_contexto/flujos/sites_inventory/gestion_administrativa.md) (`FLUJO-SIT-GES-ADM`):
  1. **Handoff y Precondición de Habilitación Inmediata (`RN-SIT-250`):**
     - El componente de Licencias (`HU-SIT-051`) opera hoy en día estrictamente como un **registro documental** de FUIT y Declaración Jurada. Ya no existe un flujo de validación, observación ni aprobación manual separada para licencias.
     - En cuanto el usuario de la Empresa Colaboradora registra y guarda la Licencia en `HU-SIT-051`, el sistema conmuta de forma automática e inmediata su estado a **`Validado`** conforme a `RN-SIT-248`.
     - Esta conmutación automática es la que desbloquea al instante la columna `Contratos` en la grilla (`RN-SIT-250`), permitiendo el despliegue del panel lateral drawer de atención para formalizar las condiciones de renta y contratos.
     - Si la licencia aún no cuenta con registro previo, la columna `Contratos` permanece bloqueada con un indicador inactivo para evitar compromisos contractuales sobre sitios sin expediente municipal base.
  2. **Acceso a la Sub-pestaña "REGISTRO" y Barra de Filtros:**
     - El usuario de la Empresa Colaboradora accede a la consola de `GESTIÓN ADMINISTRATIVA` en la sub-pestaña por defecto **`REGISTRO`** (seleccionada como activa).
     - Utiliza la barra superior de filtros multicriterio para ubicar su candidato:
       - `Codigo Seguimiento`: Búsqueda unívoca (ej. `CSA-TOR-COLO-2026&09-1123-2`, `CSA-TOR-NUEVO-2026&11-1133-1`).
       - `Nombre Estación`: Coincidencia por nombre planificado (ej. `LOS_HUERTOS`, `AEROPUERTO_JPLANTA`).
       - `Etapa Alta`: Selector por etapa del flujo.
       - `Estado Contratos`: Selector de estado contractual (`Pendiente Validación`, `Validado`, `Devuelto`, `Rechazado`).
       - `Carga de Licencia`: Selector por estado de validación de licencias.
       - Botón `FILTRAR`: Ejecuta la búsqueda reactiva.
  3. **Grilla Operativa e Interacción en la Columna "Contratos":**
     - Muestra las columnas: `Menú` (`⋮`), `Código Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación` (`EBC` / `HBTS`), `Empresa responsable`, `Estado de req. alta` (`En Proceso B&S`), `Etapa de alta` (`Gestion Administrativa`), `Licencia` y `Contratos`.
     - En la columna **`Contratos`**, la interacción se adapta al estado del candidato:
       - Si Licencia está validada y Contratos no tiene registro previo: Se habilita el botón con icono de documento para iniciar el registro (Acción *"Registrar Contratos"*).
       - Si ya cuenta con registro previo o fue devuelto con observaciones: Muestra la etiqueta de estado (`Pendiente Validación` o `Devuelto`) junto con el botón con icono de lápiz para edición (Acción *"Editar Contratos"*), permitiendo subsanar o complementar datos.
       - Si el candidato está cerrado o trunco (`Trunco en B&S`): Muestra la etiqueta de estado Rechazado con el botón con icono de ojo (Acción *"Visualizar detalle"*) en modo de solo lectura.
  4. **Panel Lateral Drawer de Atención:**
     - Al presionar el botón de la columna `Contratos`, se despliega un panel lateral drawer desde la derecha (`ATENDER`), compuesto por:
       - **Cabecera informativa:** Tres tarjetas informativas de solo lectura: `CODIGO SEGUIMIENTO`, `NOMBRE DE ESTACIÓN` y `ESTADO VALIDACIÓN`.
       - **Panel de Observaciones Legales (Condicional):** Si el estado de validación previo fue devuelto/observado, se renderiza un panel destacado (`OBSERVACIONES`) listando el detalle histórico de cada observación formulada por el Área Legal de Integratel.
       - **Acceso Directo al Catálogo de Rentas:** Si no se identifica un contrato marco vigente para la empresa torrera y tipo de construcción, se muestra un banner de alerta con enlace directo para consultar el catálogo de contratos.
       - **Bloque 1 — TÉRMINOS CONTRACTUALES:**
         - `Tipo de Plazo *`: Selector bloqueado por defecto en `Plazo forzoso` (`RN-SIT-251`).
         - `Plazo del Contrato *`: Autocompletado de vigencia según la modalidad de construcción asignada al candidato: **5 años** para Coubicación (`TOR-COLO`) o **10 años** para Sitio Nuevo (`TOR-NUEVO`), o el plazo pactado en el Contrato Marco.
         - `Limite de días`: Campo numérico con texto de ayuda contextual (*"Número de dias anticipados con que se debe informar la intención de desalojo del sitio"*).
         - `Tipo de instalación`: Casillas de verificación para `Instalación en Vía Pública` e `Instalación Equipos por Torrero` (exclusivo para Flujo Torrero).
       - **Bloque 2 — PROPIETARIO Y CONDICIONES DE RENTA:**
         - **Sub-bloque INFRAESTRUCTURA:**
           - `Indicativo Renta *`: Selector desplegable (`Con renta` / `Sin renta`).
           - `Tipo Moneda **`: Selector (`PEN` / `USD`), obligatorio si es con renta.
           - `Monto **`: Si el tipo de adquisición es `Torrero`, el sistema consulta el Preciario oficial del Contrato Marco cruzando empresa, tipo/altura de torre, altura de edificio y clasificación (`Greenfield`/`Rooftop`), autocompletando la tarifa contractual y bloqueando su edición discrecional (`RN-SIT-252`). Excepciones para sitios especiales (ej. `AEROPUERTOJC`, `MEGACENTRO_LAMBAYEQUE`).
           - `Tipo de Adquisición *`: Selector (`Propio`, `Torrero`, `OIMR`, `Operador`, `Tercero`, `Contratista`).
           - `Razón Social de la Empresa **`: Selector de empresa registrada si la adquisición no es Tercero. Si es `Tercero`, despliega selector de clasificación (`Persona Natural`, `Persona Jurídica`, etc.) y grilla dinámica para agregar propietarios con Nombre, Apellido y Teléfono.
         - **Sub-bloque PISO:**
           - `Indicativo Renta *`: Selector (`Con renta` / `Sin renta`).
           - `Tipo Moneda **` y `Monto **`: Moneda y monto bruto de renta predial.
           - `N Coubicados **`: Campo numérico (entero entre 0 y 3).
           - `Monto Neto TDP **`: Validado aritméticamente mediante la fórmula $\text{Monto Neto TDP} = \frac{\text{Monto Piso}}{\text{N Coubicados} + 1} \pm 0.05\%$ (`RN-SIT-253`).
           - `Periodicidad de Pago`: Selector desplegable (`Mensual`, `Bimestral`, `Trimestral`, `Semestral`, `Anual`, `Bianual`).
           - `Tipo de Adquisición *` y `Razón Social de la Empresa **`: Parametrización de titularidad.
           - `Propietario sitio`: Botones de opción (Radio buttons) de selección mutua: `Propietario sitio: Torrero` o `Propietario sitio: Tercero`.
           - **Regla Vía Pública:** Si se marcó `Instalación en Vía Pública`, en Piso el tipo de adquisición DEBE ser obligatoriamente `Tercero`, la clasificación NO debe ser `Persona Natural` (debe ser Persona Jurídica / Organismo Gubernamental / Municipalidad), y se debe registrar al menos un representante o entidad pública.
           - **Opción de Subarrendamiento de Piso:** Interruptor (switch) interactivo que habilita el formulario complementario de subarrendamiento (indicativo de renta, moneda, monto, adquisición, vigencia de contrato y propietarios). Regla de complementariedad: no pueden ser ambos con renta ni ambos sin renta.
         - **Sub-bloque SERVICIO (SERVIDUMBRE DE PASO):**
           - `Tipo Servicio`: Selector desplegable (`Propio`, `OIMR`, `Tercero`).
           - `Servicio`: Selector de la razón social de la empresa concesionaria o prestadora del servicio.
         - **Sub-bloque SUMINISTRO ELÉCTRICO (SE):**
           - Captura opcional de la empresa concesionaria eléctrica y propietarios del suministro en caso de contratación directa con terceros.
       - **Bloque 3 — CONTRATOS:**
         - `Contrato individual *`: Control de carga mandatorio de archivo `.pdf` (máx. 10 MB).
         - `Contrato Tercero **`: Control de carga en `.pdf` (máx. 10 MB), obligatorio si opera subarrendamiento o predio de terceros fuera de vía pública. Si es `Instalación en Vía Pública`, el control se limpia y se deshabilita.
         - `Checklist Torrero *`: Control de carga en `.pdf` (máx. 10 MB), obligatorio con carácter estricto si el candidato corresponde al **Flujo Torrero**.
         - Botones condicionales de descarga sobre cada control de carga si el expediente ya cuenta con archivos persistidos.
  5. **Mecanismo de Envío y Conmutación a 'Pendiente Validación' (`RN-SIT-254`):**
     - Al presionar el botón principal **`FINALIZAR`**:
       - El sistema valida en la interfaz y el backend la completitud de campos obligatorios, la consistencia aritmética del Monto Neto TDP, la presencia de propietarios en adquisiciones de terceros y los archivos mandatorios.
       - Envía la solicitud transaccional de registro y validación del expediente.
       - Conmuta de forma inmediata el estado del componente de Contratos a **`Pendiente Validación`** y actualiza el estado de la etapa en el seguimiento del candidato.
       - Emite las notificaciones Toast de éxito *"Los datos se han guardado correctamente."* y notificación destacada de cabecera *"Contrato(s) pendiente de validacion: Se registro la informacion de {seguimiento_codigo}"*.
       - Cierra el panel lateral y refresca la grilla, quedando el candidato formalmente encolado para la revisión y dictamen legal en la sub-pestaña `VALIDACIÓN` (`HU-SIT-053`).

- **Paso previo en la operación (✅ Entregado):**  
  - Registro documental de Licencias Municipales, Ambientales y Declaración Jurada en `HU-SIT-051`, el cual, al guardarse, adquiere automáticamente el estado `Validado` por sistema (`RN-SIT-248`) sin intervención de revisores manuales, desbloqueando de inmediato la columna de Contratos.
  
- **Paso posterior en la operación (✅ Entregado):**  
  - El Gestor Legal y de Saneamiento de Integratel accede a la sub-pestaña `VALIDACIÓN` de Gestión Administrativa para evaluar de forma integral las Licencias y los Contratos en `HU-SIT-053`, emitiendo dictamen de aprobación (conmutando a `Finalizado B&S` y abriendo en paralelo Obra y Energía), devolución con observaciones o truncamiento.

- **Premisa de Estado Operativo:**  
  - El requerimiento de alta debe encontrarse en macro-estado **`En Proceso B&S`**.
  - La sub-etapa de Licencias debe encontrarse formalmente en estado **`Validado`**.
  - Si el candidato se encuentra en macro-estado `Trunco en B&S` o `Rechazado`, el formulario se apertura exclusivamente en modo de solo lectura, bloqueando los campos y deshabilitando el botón `FINALIZAR`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Seguimiento (Cabecera)** | Campo de solo lectura | **Sí** | Muestra el código unívoco del candidato (ej. `CSA-TOR-COLO-2026&09-1123-2`). No editable. | ✅ Dato entregado. |
| **Nombre de Estación (Cabecera)** | Campo de solo lectura | **Sí** | Muestra el nombre oficial de la estación planificada (ej. `LOS_HUERTOS`). No editable. | ✅ Dato entregado. |
| **Estado Validación (Cabecera)** | Campo de solo lectura | No | Muestra el estado de validación actual del componente de contratos. No editable. | ✅ Dato entregado. |
| **Panel de Observaciones Legales** | Panel destacado de observaciones | No | Se visualiza únicamente si el expediente fue devuelto. Lista el número de observación y el detalle ingresado por el Área Legal. | ✅ Dato entregado. |
| **Banner Catálogo de Rentas** | Enlace / Alerta informativa | No | Se muestra de forma condicional si la empresa no cuenta con contrato marco vigente, permitiendo consultar el catálogo de contratos. | ✅ Dato entregado. |
| **Tipo de Plazo \*** | Lista desplegable (Selector) | **Sí** | Se inicializa por defecto en `Plazo forzoso` y permanece bloqueado contra edición discrecional (`RN-SIT-251`). | ✅ Dato entregado. |
| **Plazo del Contrato \*** | Campo numérico | **Sí** | Autocompleta la vigencia según la modalidad: **5 años** para Coubicación (`TOR-COLO`) o **10 años** para Sitio Nuevo (`TOR-NUEVO`), o el plazo pactado en el Contrato Marco. Bloqueado si proviene de contrato marco. | ✅ Dato entregado. |
| **Limite de días ⓘ** | Campo numérico | No | Captura los días anticipados de preaviso para desocupación del sitio. Incluye texto de ayuda contextual informativo. | ✅ Dato entregado. |
| **Instalación en Vía Pública** | Casilla de verificación (Checkbox) | No | Indicador de ocupación de dominio público. Al marcarse, restringe las opciones de piso para exigir adquisición `Tercero` no natural y desactiva el contrato de terceros (`RN-SIT-253`). | ✅ Dato entregado. |
| **Instalación Equipos por Torrero** | Casilla de verificación (Checkbox) | No | Visible y editable exclusivamente para el Flujo Torrero. Define la responsabilidad de montaje e impacta en la etapa de implementación (`HU-SIT-058`). | ✅ Dato entregado. |
| **Infraestructura — Indicativo Renta \*** | Lista desplegable (Selector) | **Sí** | Opciones: `Con renta` o `Sin renta`. Si es `Sin renta`, limpia moneda y monto. | ✅ Dato entregado. |
| **Infraestructura — Tipo Moneda \*\*** | Lista desplegable (Selector) | Condicional | Obligatorio si el indicativo es `Con renta`. Opciones: `PEN` o `USD`. | ✅ Dato entregado. |
| **Infraestructura — Monto \*\*** | Campo numérico | Condicional | Obligatorio si es `Con renta`. Si la adquisición es `Torrero`, se autocompleta automáticamente desde el Preciario de Contrato Marco (`RN-SIT-252`) y queda protegido contra edición. | ✅ Dato entregado. |
| **Infraestructura — Tipo de Adquisición \*** | Lista desplegable (Selector) | **Sí** | Opciones filtradas según flujo: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`, `Contratista`. | ✅ Dato entregado. |
| **Infraestructura — Razón Social \*\*** | Lista desplegable (Selector) | Condicional | Obligatorio si el tipo de adquisición no es `Tercero`. Lista las empresas habilitadas del catálogo. | ✅ Dato entregado. |
| **Infraestructura — Clasificación Propietario \*\*** | Lista desplegable (Selector) | Condicional | Obligatorio si el tipo de adquisición es `Tercero`. Opciones: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`. | ✅ Dato entregado. |
| **Infraestructura — Grilla de Propietarios** | Grilla dinámica con botón `Agregar` | Condicional | Permite agregar $N$ propietarios con campos `Nombre *`, `Apellido` y `Teléfono` si la adquisición es `Tercero`. | ✅ Dato entregado. |
| **Piso — Indicativo Renta \*** | Lista desplegable (Selector) | **Sí** | Opciones: `Con renta` o `Sin renta`. Si es `Sin renta`, limpia moneda, monto y co-ubicados. | ✅ Dato entregado. |
| **Piso — Tipo Moneda \*\*** | Lista desplegable (Selector) | Condicional | Obligatorio si es `Con renta`. Opciones: `PEN` o `USD`. | ✅ Dato entregado. |
| **Piso — Monto \*\*** | Campo numérico | Condicional | Obligatorio si es `Con renta`. Formato moneda con dos decimales. | ✅ Dato entregado. |
| **Piso — N Coubicados \*\* ⓘ** | Campo numérico | Condicional | Obligatorio si es `Con renta`. Rango válido: entero entre 0 y 3. Texto de ayuda contextual. | ✅ Dato entregado. |
| **Piso — Monto Neto TDP \*\* ⓘ** | Campo numérico | Condicional | Obligatorio si es `Con renta`. Validado con tolerancia $\pm 0.05\%$ respecto a $\text{Monto Piso} / (\text{Coubicados} + 1)$ (`RN-SIT-253`). | ✅ Dato entregado. |
| **Piso — Periodicidad de Pago** | Lista desplegable (Selector) | **Sí** | Opciones: `Mensual`, `Bimestral`, `Trimestral`, `Semestral`, `Anual`, `Bianual`. | ✅ Dato entregado. |
| **Piso — Tipo de Adquisición \*** | Lista desplegable (Selector) | **Sí** | Opciones: `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`, `Contratista`. Si es Vía Pública, forzado a `Tercero`. | ✅ Dato entregado. |
| **Piso — Razón Social \*\*** | Lista desplegable (Selector) | Condicional | Obligatorio si el tipo de adquisición no es `Tercero`. | ✅ Dato entregado. |
| **Piso — Clasificación Propietario \*\*** | Lista desplegable (Selector) | Condicional | Obligatorio si la adquisición es `Tercero`. Si es Vía Pública, prohibido `Persona Natural`. | ✅ Dato entregado. |
| **Piso — Grilla de Propietarios** | Grilla dinámica con botón `Agregar` | Condicional | Obligatorio agregar al menos una persona/entidad si la adquisición es `Tercero`. | ✅ Dato entregado. |
| **Piso — Propietario Sitio** | Botones de opción (Radio buttons) | **Sí** | Opciones: `Propietario sitio: Torrero` o `Propietario sitio: Tercero`. | ✅ Dato entregado. |
| **Piso — Switch Subarrendamiento** | Interruptor (switch) interactivo | No | Habilita el bloque de captura de Subarrendamiento de Piso (`RN-SIT-253`). Se desactiva si es Vía Pública. | ✅ Dato entregado. |
| **Piso Subarrendamiento — Campos** | Conjunto de controles condicionales | Condicional | Indicativo de renta, moneda, monto, adquisición, vigencia de contrato y grilla de propietarios de subarrendamiento. | ✅ Dato entregado. |
| **Servicio — Tipo Servicio** | Lista desplegable (Selector) | **Sí** | Opciones: `Propio`, `OIMR`. | ✅ Dato entregado. |
| **Servicio — Servicio (Razón Social)** | Lista desplegable (Selector) | **Sí** | Razón social de la empresa de servidumbre (ej. `INTEGRATEL PERU S.A.A.`). | ✅ Dato entregado. |
| **Contrato individual \*** | Control de carga de archivo (Uploader) | **Sí** | Adjunta el contrato individual suscrito. Formato: `.pdf`. Tamaño máx.: **10 MB**. Obligatorio para registrar (`RN-SIT-254`). | ✅ Dato entregado. |
| **Contrato Tercero \*\*** | Control de carga de archivo (Uploader) | Condicional | Adjunta el contrato con terceros. Formato: `.pdf`. Máx.: **10 MB**. Obligatorio si hay subarrendamiento o si la adquisición de piso es tercero en propiedad privada. Deshabilitado si es Vía Pública. | ✅ Dato entregado. |
| **Checklist Torrero \*** | Control de carga de archivo (Uploader) | Condicional | Adjunta la lista de chequeo del torrero. Formato: `.pdf`. Máx.: **10 MB**. Obligatorio con carácter estricto para el Flujo Torrero. | ✅ Dato entregado. |
| **Botón Descargar Archivo** | Botón de acción con icono | No | Se presenta de forma condicional arriba de cada control de carga si el campo ya cuenta con un archivo almacenado, permitiendo su descarga directa. | ✅ Dato entregado. |
| **Botón FINALIZAR** | Botón de acción principal | **Sí** | Ejecuta las validaciones de campos económicos, aritméticos y documentales, transfiere los archivos y conmuta a `Pendiente Validación`. Muestra indicador de espera durante el procesamiento. | ✅ Dato entregado. |
| **Botón Cerrar ('X')** | Botón de cabecera | No | Cierra el panel lateral de atención sin persistir los cambios pendientes. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> 1. La revisión y dictamen colegiado (Aprobar, Devolver con observaciones, Truncar) o rollback administrativo por parte del Gestor Legal de Integratel en la sub-pestaña `VALIDACIÓN` corresponde a `HU-SIT-053`.
> 2. La carga y validación de licencias municipales, expedientes ambientales y Declaración Jurada corresponde a `HU-SIT-051`.
> 3. El mantenimiento y alta de Contratos Marco y la configuración del Preciario de Renta por empresa torrera corresponde a `HU-SIT-063`.
> 4. La importación masiva de valores de renta mediante hojas de cálculo Excel corresponde a `HU-SIT-061`.
> 5. La rectificación documental sobre contratos ya validados legalmente corresponde a `HU-SIT-062`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Estructura y Trazabilidad del Código de Seguimiento** | El candidato debe contar con un código de seguimiento formalmente generado (`CSA-...` o `CSR-...`) derivado de la designación previa de sitio (`HU-SIT-046`). | ✅ Validado. |
| **`RN-SIT-250`** | **Habilitación Condicionada del Registro de Renta y Contratos en Gestión Administrativa** | El acceso y despliegue del drawer de Contratos exige que la Licencia esté registrada (`HU-SIT-051`). El registro de licencias es un mero trámite documental que al guardarse queda automática e inmediatamente validado por sistema (`RN-SIT-248`), sin requerir evaluación ni observación manual, desbloqueando al instante la opción de registrar Contratos. | ✅ Confirmado por el analista funcional: Licencias es exclusivamente un registro documental (FUIT y D.J.) que valida automáticamente al guardar por sistema sin requerir validación ni observación manual, habilitando de inmediato el formulario de contratos. |
| **`RN-SIT-251`** | **Parametrización de Términos Contractuales, Plazos por Modalidad y Vía Pública** | El tipo de plazo se establece por defecto en `Plazo forzoso`. El plazo del contrato se autocompleta en **5 años** para Coubicación (`TOR-COLO`) o **10 años** para Sitio Nuevo (`TOR-NUEVO`), heredando el plazo del Contrato Marco si existe. Para Reubicaciones (`HU-SIT-044`), se mantiene tal cual opera en el legacy As-Is. Captura opcional de límite de días e indicadores de vía pública y equipos por torrero. | ✅ Confirmado por el analista funcional: Se mantienen las reglas de plazos fijos por modalidad As-Is para todos los requerimientos incluyendo Reubicaciones tal como opera en el legacy. |
| **`RN-SIT-252`** | **Autocompletado y Gobernanza de Tarifa de Infraestructura desde Preciario de Contrato Marco** | Si el indicativo de infraestructura es `Con renta` y la adquisición es `Torrero`, el sistema consulta la tarifa oficial en el catálogo de preciarios del Contrato Marco según empresa, contrato marco, tipo/altura de torre, edificio y clasificación Greenfield/Rooftop, autocompletando el monto y bloqueando su edición manual. Se mantienen de forma expresa las excepciones de tarifas preacordadas para sitios singulares (ej. estaciones `AEROPUERTOJC` y `MEGACENTRO_LAMBAYEQUE`). Alerta si no existe contrato marco o preciario vigente. | ✅ Confirmado por el analista funcional: Se confirman y mantienen las excepciones de tarifas singulares en preciarios preacordadas en contratos específicos (ej. AEROPUERTOJC, MEGACENTRO_LAMBAYEQUE). |
| **`RN-SIT-253`** | **Estructuración Económica de Piso, N Coubicados, Monto Neto TDP y Subarrendamiento** | En Piso con renta, se exige moneda, monto, periodicidad y cantidad de co-ubicados (0 a 3). Valida estrictamente en cliente y servidor que $\text{Monto Neto TDP} = \frac{\text{Monto Piso}}{\text{Coubicados} + 1} \pm 0.05\%$ tal como opera en el legacy As-Is. Si es Vía Pública, la adquisición en Piso debe ser Tercero institucional (no persona natural) con al menos una persona/entidad. En subarrendamiento, prohíbe que ambos sean con renta o ambos sin renta y exige adjuntar Contrato Tercero. | ✅ Confirmado por el analista funcional: Se mantiene la validación As-Is de tolerancia del Monto Neto TDP (+- 0.05%) digitada por el usuario tal cual opera en el legacy. |
| **`RN-SIT-254`** | **Carga Documental Mandatoria, Checklist Torrero y Conmutación a 'Pendiente Validación'** | Es estrictamente obligatorio adjuntar el archivo de `Contrato individual *` (.pdf máx. 10MB) y, para el Flujo Torrero, el `Checklist Torrero *` (.pdf máx. 10MB). El `Contrato Tercero **` es obligatorio en subarrendamientos o predios privados de terceros. Al presionar `FINALIZAR`, el componente conmuta a estado `Pendiente Validación` y actualiza el movimiento de etapa. | ✅ Confirmado por el analista funcional: La acción 'FINALIZAR' envía el expediente a revisión legal con estado Pendiente Validación. |
| **`RN-GLO-002`** | **Trazabilidad y Bitácora de Observaciones** | Si la etapa fue devuelta previamente por el área legal, se preserva el rastro histórico en la bitácora y se exhibe en el panel destacado de observaciones en el formulario. | ✅ Validado. |
| **`RN-GLO-004`** | **Validación de Carga Documental** | Todos los controles de carga admiten exclusivamente extensiones `.pdf` con un tamaño máximo individual de **10 MB** (10,485,760 bytes). Se prohíben ejecutables o scripts. Cada archivo se renombra unívocamente antes de su persistencia en el almacenamiento en la nube. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-054`: *"Los datos se han guardado correctamente."*  
    *(Notificación Toast de éxito emitida al persistir exitosamente el formulario de renta y contratos).*
  - `MSG-SIT-SUC-055`: Header: *"Contrato(s) pendiente de validacion"*, Body: *"Se registro la informacion de {seguimiento_codigo}"*  
    *(Notificación ToastNotify de cabecera emitida al conmutar el expediente a estado Pendiente Validación tras pulsar FINALIZAR).*
  - `MSG-SIT-SUC-056`: *"Se descargo el archivo."*  
    *(Notificación Toast de éxito emitida tras pulsar el botón de descarga de un contrato previamente almacenado).*

- **Mensaje de Confirmación (Modal):** No aplica.  
  *(✅ Confirmado por el analista funcional: Se preserva fielmente el comportamiento del sistema legacy As-Is, realizando el guardado transaccional y la conmutación a Pendiente Validación directamente al hacer clic en `FINALIZAR` sin interponer un modal de confirmación intermedio).*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-060`: *"Porfavor cargue/suba su archivo"*  
    *(Alerta de validación en campo emitida cuando no se adjunta el archivo obligatorio de Contrato Individual o Checklist Torrero).*
  - `MSG-SIT-ERR-061`: *"Porfavor cargue el contrato tercero"*  
    *(Alerta emitida cuando opera subarrendamiento de piso o adquisición de terceros y no se adjunta el archivo de Contrato Tercero).*
  - `MSG-SIT-ERR-062`: *"Formato no soportado"*  
    *(Alerta en campo emitida cuando el archivo adjuntado no corresponde a extensión .pdf).*
  - `MSG-SIT-ERR-063`: *"El archivo es muy grande"*  
    *(Alerta en campo emitida cuando el tamaño del archivo supera los 10 MB / 10,485,760 bytes).*
  - `MSG-SIT-ERR-064`: *"No existe contrato vigente para la empresa seleccionada"*  
    *(Alerta Toast tipo Warning emitida cuando la empresa torrera asignada no cuenta con un Contrato Marco vigente registrado en el catálogo).*
  - `MSG-SIT-ERR-065`: *"No existe contrato para la empresa seleccionada"*  
    *(Alerta Toast tipo Warning emitida cuando no se encuentra ningún registro contractual para la empresa torrera en el catálogo).*
  - `MSG-SIT-ERR-066`: *"No existe preciario de renta(infraestructura) para este codigo de seguimiento"*  
    *(Alerta Toast tipo Warning emitida cuando la matriz de valores de renta no cuenta con una tarifa parametrizada para las dimensiones y clasificación del candidato).*
  - `MSG-SIT-ERR-067`: *"EN PISO: Eliga el tipo de moneda"* / *"EN PISO: Ingrese un monto de renta"*  
    *(Alertas de validación emitidas cuando Piso está marcado con renta pero no se definió la moneda o el monto).*
  - `MSG-SIT-ERR-068`: *"Monto Neto TDP debe estar en un rango de piso_monto / (piso_coubicados + 1) +- 0.05%"*  
    *(Alerta de validación matemática emitida cuando el Monto Neto TDP no coincide con la fórmula proporcional de co-ubicados).*
  - `MSG-SIT-ERR-069`: *"EN PISO: Para la instalación en via pública el tipo de adquisición debe ser TERCERO"*  
    *(Alerta de control emitida cuando se activa Vía Pública pero la adquisición de piso es distinta de Tercero).*
  - `MSG-SIT-ERR-070`: *"EN PISO: Para la instalación en via pública la clasificación tercero no debe ser PERSONA NATURAL"*  
    *(Alerta de control emitida cuando se activa Vía Pública pero la clasificación de propietario de piso se fijó como Persona Natural).*
  - `MSG-SIT-ERR-071`: *"El piso y el piso subarrendamiento no pueden ser ambos con renta"* / *"El piso y el piso subarrendamiento no pueden ser ambos sin renta"*  
    *(Alertas de consistencia emitidas cuando la combinación de indicativos de renta en piso y subarrendamiento no respeta la complementariedad).*
  - `MSG-SIT-ERR-072`: *"EN PISO: cuando es clasificacion TERCERO, debe agregar una persona"*  
    *(Alerta emitida cuando la adquisición es Tercero pero la grilla de propietarios se encuentra vacía).*
  - `MSG-SIT-ERR-073`: *"Algo salió mal, por favor intente nuevamente."*  
    *(Alerta Toast roja genérica emitida ante errores no controlados de red o excepciones transaccionales del servidor).*

- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-074`: *"La sub-etapa de Licencias no se encuentra validada para este candidato. Debe completar y validar el expediente municipal antes de registrar contratos."* (Recomendado para validación temprana de precondiciones).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Gestión Administrativa - Sub-pestaña REGISTRO y Columna Contratos
* **Archivo local:** [`assets/gestion_administrativa_registro_listado_busqueda_saneamiento.png`](assets/gestion_administrativa_registro_listado_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola principal de la etapa `GESTIÓN ADMINISTRATIVA` en la sub-pestaña `REGISTRO`. Se observan los filtros superiores multicriterio, la leyenda oficial de estados (`PENDIENTE VALIDACIÓN`, `VALIDADO`, `DEVUELTO`, `RECHAZADO`, `POR ATENDER EECC`), y la grilla de candidatos donde la columna de `Contratos` exhibe su indicador reactivo según la validación previa de la columna `Licencia`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma grilla reactiva con paginación optimizada, ordenamiento por columnas y bloqueo preventivo del botón de contratos si la licencia no está validada (`RN-SIT-250`).

### Referencia Visual 02: Formulario Drawer de Renta y Contratos - Términos Contractuales, Infraestructura, Piso y Servicio
* **Archivo local:** [`assets/gestion_administrativa_formulario_contrato_1_busqueda_saneamiento.png`](assets/gestion_administrativa_formulario_contrato_1_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la mitad superior del drawer lateral `ATENDER`. Se aprecian las tarjetas de solo lectura de la cabecera (`CODIGO SEGUIMIENTO: CSA-TOR-COLO-2026&09-1123-2`, `NOMBRE DE ESTACIÓN: LOS_HUERTOS`, `ESTADO VALIDACIÓN`), el contenedor de **`TERMINOS CONTRACTUALES`** (Tipo de Plazo: `Plazo forzoso`, Plazo del Contrato: `5` años por ser Coubicación, Límite de días, casillas de verificación de `Instalación en Vía Pública` e `Instalación Equipos por Torrero`), y el inicio del contenedor **`PROPIETARIO`** con los bloques de **`INFRAESTRUCTURA`** (Indicativo Renta: `Con renta`, Moneda: `PEN`, Monto autocompletado desde preciario, Tipo de Adquisición: `Torrero`, Razón Social: `SITES DEL PERU S.A.C`), **`PISO`** (Indicativo, Moneda, Monto, N Coubicados, Monto Neto TDP, Tipo Adquisición, Razón Social, Periodicidad de Pago y botones de opción `Propietario sitio: Torrero` / `Tercero`) y **`SERVICIO`** (Tipo Servicio: `Propio`, Servicio: `INTEGRATEL PERU S.A.A.`).
* **Comportamiento esperado en el nuevo sistema:** Replicar la distribución en contenedores semánticos con autocompletado reactivo de tarifas desde el catálogo de preciarios.

### Referencia Visual 03: Formulario Drawer de Renta y Contratos - Contratos Individual, Tercero, Checklist y Botón Finalizar
* **Archivo local:** [`assets/gestion_administrativa_formulario_contrato_2_busqueda_saneamiento.png`](assets/gestion_administrativa_formulario_contrato_2_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la mitad inferior del drawer lateral `ATENDER`. Detalla el contenedor de **`CONTRATOS`** con los controles de carga para **`Contrato individual *`** (.pdf máx. 10MB) y **`Contrato Tercero **`** (.pdf máx. 10MB), y en la esquina inferior derecha el botón principal de acción **`FINALIZAR`** que ejecuta la validación integral y conmuta el expediente a estado `Pendiente Validación`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la validación en tiempo real de archivos adjuntos (.pdf $\le$ 10MB), asegurar la presencia mandatoria del `Checklist Torrero *` para flujos torreros, y desplegar indicador de progreso durante la transferencia hacia el almacenamiento en la nube.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH Sistema Actual (si aplica):** `search-sanitation/administrative-management` (Ruta módulo B&S legacy).
- **Jira / Épica Origen:** `HL-SIT-003` (Gestión E2E de Búsqueda y Saneamiento de Sitios / Fase 5.2: Sub-módulo Renta y Contratos).
- **Macro-Proceso Operacional:** Proceso `HL-140` en `02_contexto/matriz_procesos_operaciones.csv`.
- **Flujo Oficial de Proceso Digitalizado:** [`02_contexto/flujos/sites_inventory/gestion_administrativa.md`](../../02_contexto/flujos/sites_inventory/gestion_administrativa.md) (`FLUJO-SIT-GES-ADM`) y [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (Sección 2.3: Documentos Técnicos, Legales y Administrativos).
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-019`, `RN-SIT-250`, `RN-SIT-251`, `RN-SIT-252`, `RN-SIT-253`, `RN-SIT-254`).
- **Catálogo Transversal de Reglas Globales:** [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-002`, `RN-GLO-004`).
- **Catálogo de Roles y Actores RBAC:** [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md) (Permisos `Registrar Renta`, `Registrar Contratos`, `Editar Renta`, `Editar Contratos`, roles `Torrero`, `Contratista`, `Administrador`).
- **Plantilla Oficial Aplicada:** [`03_plantillas/template-input-brief-avanzado.md`](../../03_plantillas/template-input-brief-avanzado.md).
