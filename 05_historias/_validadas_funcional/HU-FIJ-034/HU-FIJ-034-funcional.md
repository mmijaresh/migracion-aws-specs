---
id: "HU-FIJ-034"
title: "Especificación Funcional: Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-033"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-034 — Especificación Funcional: Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → Formulario de Cotización Individual (`FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-034.md](HU-FIJ-034.md) | [HU-FIJ-034-tecnica.md](HU-FIJ-034-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`),
* **Quiero:** Abrir el formulario de cotización individual desde un Sisego en estado `PDT COTIZACIÓN`, revisar la tabla inferior de detalle técnico de solo lectura (17 columnas), completar los 24 campos técnicos y económicos aplicando automáticamente las reglas de `¿EBC?`, campos bloqueados (`REQUIERE SEIA`, `REQUIERE APROBACION MML, MTC`), `REQUIERE APROBACION INC(PMA)` (cálculo de `105`/`210` días y recargo automático de `25,000` en zona rural), selección de una de las 13 opciones de `TIPO DISEÑO`, selector restringido a `0` en `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` y sumatoria automática en `COSTO TOTAL S./`, cargar los 3 archivos adjuntos obligatorios de hasta `40 MB` (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), registrar `COMENTARIO` y confirmar `"Sí, guardar los datos"` al pulsar `ENVIAR COTIZACION`,
* **Para:** Formalizar con precisión técnica, económica y documental la cotización individual del Sisego y enviarla a estado `PDT CONFIRMACIÓN` hacia la *Bandeja Validación Cotización Sisegos* del Gestor TDP antes de su transmisión a Web Smart.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Cada solicitud Sisego asignada en estado `PDT COTIZACIÓN` exige que la Empresa Colaboradora (EECC) formule su propuesta técnica (tipo de red, nodos MDF principal y de respaldo, uso de Estación Base Celular, facilidades de red, metrados de tendido, canalización, cámaras y postes, tipo de diseño), su valorización presupuestal y los 3 sustentos documentales obligatorios (`PERFIL`, `SISEGO COTIZADO` y `RUTAS (KMZ)`). Las selecciones de `REQUIERE APROBACION INC(PMA)` y `TIPO DISEÑO` gobiernan de forma determinística el plazo de ejecución, los recargos adicionales de zona rural y las variaciones posteriores del ciclo de vida del Sisego (restricción de materiales del LMCM, requerimiento de licencias, presencia de fibra óptica o ejecución acotada a obra civil).

* **Secuencia Operativa (Corroborada en Pantallas Reales):**
  * **Paso previo:** Desde la bandeja `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`), la EECC filtra sus expedientes en `PDT COTIZACIÓN` y acciona el control de edición (`btnEditarCotizacion`) en la columna `ACCIÓN` (ej. `CL-480672` / `2025-05-359071`).
  * **Diligenciamiento del formulario:** Se despliega la vista `FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)` con los 24 campos distribuidos en 4 columnas, 3 cargadores de archivos con leyenda individual `Tamaño Máximo por un archivo 40 MB`, campo `COMENTARIO`, botón de acción principal `ENVIAR COTIZACION` y tabla inferior de detalle técnico inmutable de 17 columnas.
  * **Confirmación y paso posterior:** Al accionar `ENVIAR COTIZACION`, el sistema valida la completitud del formulario y los 3 adjuntos y despliega el diálogo confirmatorio (`MSG-FIJ-769`) con la acción literal `"Sí, guardar los datos"`. Al confirmar, guarda la propuesta, transiciona el estado a **`PDT CONFIRMACIÓN`**, despliega el diálogo de éxito (`MSG-FIJ-770`) y al pulsar `"OK"` redirige a la bandeja inicial `COTIZACIÓN INDIVIDUAL` (donde desaparece el control de edición y `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` permanecen vacías hasta la revisión del Gestor TDP en la *Bandeja Validación Cotización Sisegos*).
* **Dentro del Alcance:**
  * Control de acceso exclusivo para la Empresa Colaboradora (EECC) asignada al código `CL` en estado `PDT COTIZACIÓN`.
  * Renderizado de la cabecera literal y de los 24 campos exactos con comportamiento condicional (`¿EBC?` → `cboEstacionBase`), bloqueos automáticos (`REQUIERE SEIA`, `REQUIERE APROBACION MML, MTC`), reglas de cálculo `INC(PMA)` (`105`/`210` días y `25,000`/`0` en zona rural), 13 opciones de `TIPO DISEÑO`, restricción en `0` de `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` y recálculo reactivo de `COSTO TOTAL S./`.
  * Carga obligatoria de 3 archivos adjuntos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) con límite individual de `40 MB` y campo `COMENTARIO`.
  * Visualización en solo lectura de la tabla inferior `tblDetalleTecnicoSisego` (17 columnas exactas con desplazamiento horizontal).
  * Confirmación explícita `"Sí, guardar los datos"`, transición a `PDT CONFIRMACIÓN` y retorno a la bandeja inicial tras `"OK"`.
* **Fuera del Alcance:**
  * La consulta general de la bandeja de 19 columnas y sus 5 filtros superiores (cubierta en `HU-FIJ-033`).
  * La confirmación hacia Web Smart o el rechazo con observación ejecutados por el Gestor TDP en la *Bandeja Validación Cotización Sisegos* (`HU-FIJ-037` / `HU-FIJ-297` / `HU-FIJ-298`).
  * La recepción de respuesta final de Web Smart (`Aprobado` con generación de `ItemPlan` o `Rechazado`).

### 2.2 Matriz de Controles del Formulario Principal (24 Campos Exactos, Adjuntos y Acciones)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Nombre Literal / Función Operativa | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `lblTituloFormulario` | Etiqueta de Cabecera | Sí | `FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)` | Solo lectura; identifica el código `CL` y la tipología (`PRINCIPAL` o `RESPALDO`) del Sisego (ej. `FORMULARIO - CL-480672 (SISEGO RESPALDO)`). |
| `frmCotizacionIndividual` | Formulario Reactivo | Sí | Contenedor de los 24 campos, 3 adjuntos y comentario (`onSubmit`) | Orquesta validaciones cruzadas y recálculos automáticos en tiempo real sin recargar la página. |
| `cboTipoRed` | Selector Desplegable | Sí | `TIPO RED` (`onChange`) | Placeholder `"Seleccionar Tipo de Red"`. |
| `cboNodoPrincipal` | Selector Desplegable | Sí | `NODO PRINCIPAL` (`onChange`) | Alimentado por el catálogo oficial de centrales / nodos MDF. |
| `cboNodoRespaldo` | Selector Desplegable | No | `NODO RESPALDO` (`onChange`) | Permite elegir el nodo de respaldo cercano cuando el principal no esté disponible. |
| `cboEsEbc` | Selector Desplegable | Sí | `¿EBC?` (`onChange`) | Placeholder `"Seleccionar SI/NO"`. Al elegir **`SI`**, habilita `cboEstacionBase`; al elegir `NO`, lo oculta y limpia. |
| `cboEstacionBase` | Selector Condicional | Condicional | Selección de Estación Base Celular (`onChange`) | Visible y obligatorio únicamente cuando `cboEsEbc == "SI"`. |
| `txtFacilidadesRed` | Cuadro de Texto | No | `FACILIDADES DE RED` (`onInput`) | Texto libre editable para describir facilidades técnicas disponibles en red. |
| `txtCantidadCto` | Campo Numérico | Sí | `CANTIDAD CTO` (`onInput`) | Numérico entero `>= 0`; cantidad de Cajas Terminales Ópticas proyectadas. |
| `txtMetrosTendidoAereo` | Campo Numérico | Sí | `METROS TENDIDO AÉREO` (`onInput`) | Numérico decimal `>= 0`; metraje de tendido aéreo proyectado. |
| `txtMetrosTendidoSubterraneo` | Campo Numérico | Sí | `METROS TENDIDO SUBTERRANEO` (`onInput`) | Numérico decimal `>= 0`; metraje de tendido subterráneo proyectado. |
| `txtMetrosNuevaCanalizacion` | Campo Numérico | Sí | `METROS NUEVA CANALIZACIÓN` (`onInput`) | Numérico decimal `>= 0`; metraje de nueva canalización requerida. |
| `txtCantCamarasNuevas` | Campo Numérico | Sí | `CANT. CAMARAS NUEVAS` (`onInput`) | Numérico entero `>= 0`; cantidad de cámaras nuevas a construir. |
| `txtCantPostesNuevos` | Campo Numérico | Sí | `CANT. POSTES NUEVOS` (`onInput`) | Numérico entero `>= 0`; cantidad de postes nuevos proyectados. |
| `txtCantPostesApoyo` | Campo Numérico | Sí | `CANT. POSTES DE APOYO` (`onInput`) | Numérico entero `>= 0`; cantidad de postes de apoyo requeridos. |
| `txtCantAperturaCamara` | Campo Numérico | Sí | `CANT. APERTURA DE CÁMARA` (`onInput`) | Numérico entero `>= 0`; cantidad de aperturas de cámara requeridas. |
| `cboRequiereSeia` | Selector Bloqueado | No | `REQUIERE SEIA` (placeholder `Seleccionar`) | **Bloqueado automáticamente** por el sistema en solo lectura. |
| `txtRequiereAprobMmlMtc` | Cuadro de Texto Bloqueado | No | `REQUIERE APROBACION MML, MTC` | **Campo de texto bloqueado automáticamente** (sin desplegable; motivo de bloqueo aún no documentado funcionalmente). |
| `cboRequiereAprobIncPma` | Selector Desplegable | Sí | `REQUIERE APROBACION INC(PMA)` (`Seleccionar`: `SI` / `NO`, `onChange`) | **Dispara 2 reglas automáticas (`RN-FIJ-019`):** si **`SI`**, ajusta `txtDuracionDias` a **`105`** días y autocompleta `txtCostoAdicionalesZonaRural` con **`25,000`**; si **`NO`**, ajusta `txtDuracionDias` hasta **`210`** días y fija el recargo rural en `0`. Recalcula `txtCostoTotal`. |
| `txtDuracionDias` | Campo Numérico Calculado | Sí | `DURACIÓN (DÍAS)` | Calculado y bloqueado inicialmente según `REQUIERE APROBACION INC(PMA)` (`105` días si `SI`, hasta `210` días si `NO`, con regla de ajuste cuando aplique). |
| `cboTipoDiseno` | Selector Crítico | Sí | `TIPO DISEÑO` (`onChange`) | **13 opciones exactas:** `AP`, `Creación AP`, `Traslado`, `Fibra Oscura`, `Clúster`, `Clúster de Edificio`, `Habilitación`, `Estudio de Campo`, `UM`, `UM Edificio`, `Obra Civil`, `Media Potencia`, `Estudio KTB` (`RN-FIJ-013`). |
| `txtCostoObraCivil` | Campo Numérico Moneda | Sí | `COSTO OBRA CIVIL` (`onInput`) | Numérico decimal `>= 0`; dispara recálculo inmediato de `txtCostoTotal`. |
| `txtCostoMateriales` | Campo Numérico Moneda | Sí | `COSTO MATERIALES` (`onInput`) | Numérico decimal `>= 0`; dispara recálculo inmediato de `txtCostoTotal`. |
| `txtCostoManoObra` | Campo Numérico Moneda | Sí | `COSTO MANO DE OBRA` (`onInput`) | Numérico decimal `>= 0`; dispara recálculo inmediato de `txtCostoTotal`. |
| `cboCostoExpedienteEiaCiraPmea` | Selector Restringido | Sí | `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` (`onChange`) | Precargado y restringido exclusivamente al valor **`0`** (no permite digitar otro importe). |
| `txtCostoAdicionalesZonaRural` | Campo Numérico Automático | Sí | `COSTO ADICIONALES ZONA RURAL S./` | Autocompletado con **`25,000`** cuando `cboRequiereAprobIncPma == "SI"`; permanece en `0` cuando es `NO`. Integra `txtCostoTotal`. |
| `txtCostoTotal` | Campo Numérico Solo Lectura | Sí | `COSTO TOTAL S./` | Sumatoria automática no editable (`txtCostoManoObra + txtCostoMateriales + txtCostoObraCivil + txtCostoAdicionalesZonaRural`). |
| `fupPerfil` | Cargador de Archivo | Sí | `PERFIL` (`Elegir archivo` / `"No se eligió ningún archivo"`, `onChange`) | Obligatorio; exhibe leyenda individual `Tamaño Máximo por un archivo 40 MB` y valida tope **`40 MB`** (`MSG-FIJ-768`). |
| `fupSisegoCotizado` | Cargador de Archivo | Sí | `SISEGO COTIZADO` (`Elegir archivo` / `"No se eligió ningún archivo"`, `onChange`) | Obligatorio; exhibe leyenda individual `Tamaño Máximo por un archivo 40 MB` y valida tope **`40 MB`** (`MSG-FIJ-768`). |
| `fupRutasKmz` | Cargador de Archivo | Sí | `RUTAS (KMZ)` (`Elegir archivo` / `"No se eligió ningún archivo"`, `onChange`) | Obligatorio; exhibe leyenda individual `Tamaño Máximo por un archivo 40 MB` y valida tope **`40 MB`** (`MSG-FIJ-768`). |
| `txtComentario` | Área de Texto | No | `COMENTARIO` (`onInput`) | Observaciones adicionales opcionales de la EECC sobre su propuesta. |
| `btnEnviarCotizacion` | Botón de Acción Principal | Sí | `ENVIAR COTIZACION` (`onClick`) | Valida campos obligatorios y presencia de los 3 adjuntos (`MSG-FIJ-764`); si todo es válido, abre `dlgConfirmarEnvioCotizacion`. |
| `dlgConfirmarEnvioCotizacion` | Diálogo de Confirmación | Sí | Confirmación previa de envío (`MSG-FIJ-769`) | Presenta botón de confirmación literal **`"Sí, guardar los datos"`** (`btnConfirmarGuardar`) y botón cancelar (`btnCancelarEnvio`). |
| `dlgEnvioExitoso` | Diálogo de Éxito | Sí | Confirmación tras persistencia exitosa (`MSG-FIJ-770`) | Presenta botón **`"OK"`** (`btnAceptarExito`) que redirige a la bandeja inicial `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`). |
| `spnCargaEnvio` | Indicador de Carga | No | Feedback durante transmisión de datos y archivos | Bloquea clics duplicados mientras se transfieren los 3 archivos y se guarda la cotización. |
| `tstNotificacionAlerta` | Notificación Toast | No | Alertas de validación, peso de archivo o autorización | Despliega `MSG-FIJ-761`, `MSG-FIJ-762`, `MSG-FIJ-764` o `MSG-FIJ-768`. |

### 2.3 Matriz de Columnas de la Tabla Técnica Inferior (`tblDetalleTecnicoSisego` — Solo Lectura, 17 Columnas Exactas)

| N° | Cabecera Oficial | Identificador Control | Ejemplo Real Corroborado | Regla de Presentación |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`SISEGO`** | `lblDetalleSisego` | `2025-05-359071` | Identificador oficial del Sisego (solo lectura). |
| **2** | **`ID`** | `lblDetalleId` | `359071` | Identificador numérico de origen de la solicitud. |
| **3** | **`CLIENTE`** | `lblDetalleCliente` | `CLINICA SAN PABLO S.A.C.` | Razón social del cliente corporativo solicitante. |
| **4** | **`DESCRIPCION`** | `lblDetalleDescripcion` | `ALTAS NUEVAS EN DATACENTER TEMPORAL UBICADO EN LA SEDE DEL CLIENTE...` | Detalle comercial y técnico del requerimiento recibido. |
| **5** | **`ACCESO CLIENTE`** | `lblDetalleAccesoCliente` | `Canalizado` | Modalidad de acceso físico al predio del cliente. |
| **6** | **`TENDIDO EXTERNO`** | `lblDetalleTendidoExterno` | `Canalizado 100%` | Condición del tendido externo del enlace. |
| **7** | **`TIPO CLIENTE`** | `lblDetalleTipoCliente` | `Edificio Monocliente` | Clasificación del tipo de edificación o cliente. |
| **8** | **`NRO PISOS`** | `lblDetalleNroPisos` | `1` | Número de pisos del inmueble. |
| **9** | **`DEPARTAMENTO`** | `lblDetalleDepartamento` | `Lima` | Departamento geográfico de ubicación. |
| **10** | **`PROVINCIA`** | `lblDetalleProvincia` | `Lima` | Provincia geográfica de ubicación. |
| **11** | **`DISTRITO`** | `lblDetalleDistrito` | `SANTIAGO DE SURCO` | Distrito geográfico de ubicación. |
| **12** | **`DIRECCION`** | `lblDetalleDireccion` | `AVENIDA EL POLO 789 URB EL DERBY DE MONTERRICO . SANTIAGO DE SURCO, LIMA, LIMA,` | Dirección exacta del punto de instalación. |
| **13** | **`PISO`** | `lblDetallePiso` | `1` | Piso de ubicación del cliente dentro del inmueble. |
| **14** | **`INTERIOR`** | `lblDetalleInterior` | *(Vacío)* | Oficina o interior; tolera valor vacío sin error. |
| **15** | **`LATITUD`** | `lblDetalleLatitud` | `-12.100155487816` | Coordenada geográfica de latitud WGS84 de referencia. |
| **16** | **`LONGITUD`** | `lblDetalleLongitud` | `-76.971334812037` | Coordenada geográfica de longitud WGS84 de referencia. |
| **17** | **`NOMBRE ESTUDIO`** | `lblDetalleNombreEstudio` | `Estudio FO Respaldo` | Denominación técnica del estudio asociado al Sisego. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados y Restringidos (SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el flujo `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL` (Permiso DB `182`), el registro y envío en el formulario de cotización individual es atribución exclusiva de la Empresa Colaboradora (EECC):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en el Formulario |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC (Único Operador)** | `fija:cotizacion_sisego:write` | **Operador Exclusivo:** Abre el formulario únicamente para códigos `CL` asignados a su empresa en estado `PDT COTIZACIÓN`, diligencia los 24 campos, carga los 3 adjuntos obligatorios y envía la cotización a estado `PDT CONFIRMACIÓN`. |
| `131`, `111`, `145`, `126`, `132` | **Gestores, Soporte y Jefatura TDP** (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`) | Territorio e Ingeniería / Implantación | Gestor TDP *(Sin edición)* | `fija:cotizacion_sisego:read` | **Segregados de la formulación (SoD):** No acceden a la edición ni al envío en este formulario; consultan estados en `HU-FIJ-033` y emiten confirmación o rechazo exclusivamente en la *Bandeja Validación Cotización Sisegos*. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI *(Sin edición)* | `fija:admin:soporte` | **Sin permiso de envío comercial:** Auditoría transversal en bandeja (`HU-FIJ-033`), sin facultad de registrar ni enviar propuestas económicas de contratas. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusividad de Formulación por EECC (`RN-GLO-002`):** Únicamente el perfil `TERRITORIO_INGENIERIA_CONTRATAS` (con atributo de actor `EECC` y scope `fija:cotizacion_sisego:write`) puede registrar y enviar la cotización individual. Queda estrictamente prohibida la auto-confirmación hacia Web Smart desde este formulario.
* **Aislamiento Estricto por Empresa Colaboradora (`RN-FIJ-017`):** Ninguna EECC puede abrir o enviar cotizaciones correspondientes a códigos `CL` asignados a otra contratista; cualquier intento resulta bloqueado con `MSG-FIJ-762`.
* **Separación Formulación vs. Dictamen (`RN-FIJ-002`):** Al confirmarse `"Sí, guardar los datos"`, la propuesta pasa automáticamente a `PDT CONFIRMACIÓN` y entra a la *Bandeja Validación Cotización Sisegos* donde el Gestor TDP ejecuta la revisión independiente previa al envío a Web Smart.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC e Inmutabilidad de Datos de Origen | Exige sesión vigente, scope `fija:cotizacion_sisego:write` y pertenencia de la EECC al expediente. La cabecera `CL` y las 17 columnas de `tblDetalleTecnicoSisego` son estrictamente de solo lectura. | Seguridad / Integridad |
| `RN-GLO-002` | Auditoría y Segregación de Confirmación | Registra el envío de la EECC y transiciona a `PDT CONFIRMACIÓN` sin autorizar auto-aprobación; la confirmación o rechazo compete al Gestor TDP en la bandeja de validación. | Seguridad / SoD |
| `RN-FIJ-001` | Precondición `PDT COTIZACIÓN` y Transición a `PDT CONFIRMACIÓN` | Solo permite cotizar registros en `PDT COTIZACIÓN`. Al confirmar `"Sí, guardar los datos"`, transiciona a `PDT CONFIRMACIÓN`, retira el control de edición en `HU-FIJ-033` y mantiene vacías `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`. | Transición / Bloqueante |
| `RN-FIJ-002` | Paso Obligatorio por Bandeja de Confirmación | Ninguna cotización individual viaja directamente a Web Smart desde este formulario; toda propuesta ingresa obligatoriamente a la *Bandeja Validación Cotización Sisegos*. | Integración / Flujo |
| `RN-FIJ-013` | Impacto Operativo de las 13 Opciones de `TIPO DISEÑO` | `cboTipoDiseno` exige elegir una de las 13 opciones oficiales (`AP`, `Creación AP`, `Traslado`, `Fibra Oscura`, `Clúster`, `Clúster de Edificio`, `Habilitación`, `Estudio de Campo`, `UM`, `UM Edificio`, `Obra Civil`, `Media Potencia`, `Estudio KTB`), gobernando restricciones aguas abajo (materiales del LMCM, licencias, presencia de fibra óptica o trabajo exclusivo de obra civil). | Validación / Negocio |
| `RN-FIJ-015` | Adjuntos Obligatorios y Tope de `40 MB` | Exige obligatoriamente la carga de los 3 sustentos (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`), cada uno con tamaño `<= 40 MB`. | Bloqueante |
| `RN-FIJ-017` | Aislamiento por Empresa Colaboradora | Bloquea el acceso y el envío de cotizaciones para códigos `CL` asignados a una EECC distinta de la autenticada. | Seguridad / ABAC |
| `RN-FIJ-019` | Cálculos Automáticos `INC(PMA)`, Zona Rural, Expediente y Total | Si `INC(PMA) = SI`, fija `105` días en `DURACIÓN (DÍAS)` y `25,000` en `COSTO ADICIONALES ZONA RURAL S./`; si `INC(PMA) = NO`, fija hasta `210` días y `0` en zona rural. `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` admite solo `0`. `REQUIERE SEIA` y `REQUIERE APROBACION MML, MTC` permanecen bloqueados. `COSTO TOTAL S./` es la sumatoria automática de `MO + MAT + OBRA CIVIL + ZONA RURAL`. | Cálculo / Bloqueante |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-761` | Seguridad | `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."` | Expiración de sesión al abrir el formulario o intentar enviar la cotización. |
| `MSG-FIJ-762` | Seguridad | `"Acceso denegado: No cuenta con permisos para registrar o enviar esta cotización individual."` | Acceso sin scope `write`, perfil no EECC o intento sobre un `CL` asignado a otra contrata. |
| `MSG-FIJ-764` | Validación | `"Debe completar los campos obligatorios y adjuntar los archivos PERFIL, SISEGO COTIZADO y RUTAS (KMZ)."` | Al pulsar `ENVIAR COTIZACION` faltando campos requeridos o cualquiera de los 3 archivos obligatorios. |
| `MSG-FIJ-768` | Validación | `"El archivo seleccionado supera el tamaño máximo permitido de 40 MB por archivo."` | Al seleccionar en `PERFIL`, `SISEGO COTIZADO` o `RUTAS (KMZ)` un archivo mayor a `40 MB`. |
| `MSG-FIJ-769` | Confirmación | `"¿Está seguro de enviar la cotización individual?"` | Diálogo confirmatorio previo al guardado con botón literal `"Sí, guardar los datos"`. |
| `MSG-FIJ-770` | Éxito | `"Cotización enviada exitosamente a la Bandeja de Confirmación."` | Tras persistir la propuesta y transicionar a `PDT CONFIRMACIÓN` (botón `"OK"` retorna a `HU-FIJ-033`). |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Ingreso y Validación de Seguridad (EECC)"]
        A(["🟢 Inicio: EECC acciona edición en HU-FIJ-033 sobre PDT COTIZACIÓN"]) --> B{"¿Sesión activa, scope write, EECC asignada y estado PDT COTIZACIÓN?"}
        B -- "No" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-761 o MSG-FIJ-762"]
        B -- "Sí" --> D["Desplegar FORMULARIO - CÓDIGO_CL con 24 campos, 3 adjuntos y tabla técnica inferior de 17 columnas"]
    end

    subgraph S2 ["2. Captura Técnica, Reglas Automáticas y Costos"]
        D --> E["Completar TIPO RED, NODOS, ¿EBC? (habilita EBC si SI), facilidades y metrados"]
        E --> F{"¿REQUIERE APROBACION INC(PMA)?"}
        F -- "SI" --> G["Ajustar DURACIÓN = 105 días y ZONA RURAL = 25,000"]
        F -- "NO" --> H["Ajustar DURACIÓN = hasta 210 días y ZONA RURAL = 0"]
        G --> I["Seleccionar 1 de las 13 opciones de TIPO DISEÑO e ingresar Obra Civil, Materiales y Mano de Obra"]
        H --> I
        I --> J["Mantener EXPEDIENTE en 0, SEIA y MML/MTC bloqueados; recalcular COSTO TOTAL S./ automáticamente"]
    end

    subgraph S3 ["3. Adjuntos Obligatorios, Confirmación y Transición"]
        J --> K["Cargar PERFIL, SISEGO COTIZADO y RUTAS (KMZ) y registrar COMENTARIO opcional"]
        K --> L{"¿Cada archivo pesa <= 40 MB?"}
        L -- "No" --> M["Rechazar archivo y mostrar MSG-FIJ-768"]
        M --> K
        L -- "Sí" --> N["Accionar botón principal ENVIAR COTIZACION"]
        N --> O{"¿Campos obligatorios y 3 adjuntos completos?"}
        O -- "No" --> P["Bloquear envío y mostrar MSG-FIJ-764"]
        P --> K
        O -- "Sí" --> Q{"Confirmar diálogo MSG-FIJ-769: ¿Sí, guardar los datos?"}
        Q -- "Cancelar" --> K
        Q -- "Sí, guardar los datos" --> R["Persistir propuesta y adjuntos; transicionar a PDT CONFIRMACIÓN"]
        R --> S["Mostrar diálogo de éxito MSG-FIJ-770 -> Pulsar OK -> Retornar a COTIZACIÓN INDIVIDUAL"]
        S --> T(["🔴 Fin: Expediente enviado a Bandeja Validación Cotización Sisegos"])
    end

    C --> U(["🔴 Fin: Operación Bloqueada"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estructura de Layout (4 Bloques Verticales):**
  1. **Cabecera de Identificación:** Título literal `FORMULARIO - [CÓDIGO_CL] (SISEGO PRINCIPAL / RESPALDO)`.
  2. **Grilla de Captura en 4 Columnas (24 Campos):** Agrupa parámetros técnicos de red y nodos, metrados físicos, permisos (con `REQUIERE SEIA` y `REQUIERE APROBACION MML, MTC` en solo lectura bloqueada), `REQUIERE APROBACION INC(PMA)`, `DURACIÓN (DÍAS)`, `TIPO DISEÑO` (13 opciones) y bloque económico (`COSTO OBRA CIVIL`, `COSTO MATERIALES`, `COSTO MANO DE OBRA`, `COSTO EXPEDIENTE EIA,CIRA,PMEA S./` fijo en `0`, `COSTO ADICIONALES ZONA RURAL S./` automático y `COSTO TOTAL S./` en solo lectura).
  3. **Bloque Documental y Acción de Envío:** Tres controles de carga independientes (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) cada uno acompañado de la leyenda `Tamaño Máximo por un archivo 40 MB`, área de texto `COMENTARIO` y botón principal centrado `ENVIAR COTIZACION`.
  4. **Panel Técnico de Referencia (Solo Lectura):** Tabla inferior `tblDetalleTecnicoSisego` con las 17 columnas exactas del cliente y predio, provista de barra de desplazamiento horizontal propia y sin controles editables.
* **Estados Interactivos:**
  * **Estado Recálculo Reactivo:** Al cambiar `cboRequiereAprobIncPma` o digitar cualquier componente de costo, el formulario actualiza instantáneamente `txtDuracionDias`, `txtCostoAdicionalesZonaRural` y `txtCostoTotal`.
  * **Estado Condicional EBC:** Al seleccionar `SI` en `cboEsEbc`, despliega y exige `cboEstacionBase`; al elegir `NO`, oculta y limpia la selección.
  * **Estado Confirmación y Carga:** Al pulsar `btnEnviarCotizacion` con datos válidos, despliega `dlgConfirmarEnvioCotizacion` (`MSG-FIJ-769`); tras pulsar `"Sí, guardar los datos"`, activa `spnCargaEnvio` bloqueando reenvíos duplicados hasta desplegar `dlgEnvioExitoso` (`MSG-FIJ-770`).

---

## 7. Escenarios Operativos de Referencia

1. **Cotización en Zona Rural con `INC(PMA) = SI`:** Un operador de `COBRA` abre `FORMULARIO - CL-480672 (SISEGO RESPALDO)` desde `HU-FIJ-033`, verifica los datos de `CLINICA SAN PABLO S.A.C.` en la tabla inferior de 17 columnas, selecciona `TIPO RED`, `NODO PRINCIPAL`, `¿EBC? = NO`, ingresa metrados, marca `REQUIERE APROBACION INC(PMA) = SI` (verificando el ajuste automático a `105` días y `25,000` en zona rural), elige `UM Edificio` en `TIPO DISEÑO`, digita costos de obra civil, materiales y mano de obra (verificando la sumatoria automática en `COSTO TOTAL S./` con `COSTO EXPEDIENTE` en `0`), carga los 3 archivos `<= 40 MB`, pulsa `ENVIAR COTIZACION`, confirma `"Sí, guardar los datos"` y pulsa `"OK"` retornando a la bandeja donde `CL-480672` figura ahora en `PDT CONFIRMACIÓN`.
2. **Cotización Estándar con `INC(PMA) = NO` y Uso de EBC:** La EECC selecciona `¿EBC? = SI`, elige la estación base celular en `cboEstacionBase`, marca `REQUIERE APROBACION INC(PMA) = NO` (plazo hasta `210` días y `0` de recargo rural), completa sus costos, adjunta los 3 sustentos obligatorios y envía la cotización.
3. **Subsanación tras Rechazo del Gestor TDP:** Después de revisar la observación en `ACCIÓN` dentro de `HU-FIJ-033` para un Sisego retornado a `PDT COTIZACIÓN`, la EECC reingresa al formulario, corrige los metrados o el archivo `RUTAS (KMZ)` y reenvía la cotización hacia la *Bandeja Validación Cotización Sisegos*.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-034 @cotizacion @cotizacion_individual
Característica: Registro y Envío de Cotización Individual de Sisegos con Cálculos Automáticos y Adjuntos
  Como Empresa Colaboradora (EECC) autorizada
  Quiero diligenciar el formulario de cotización individual con sus reglas automáticas y 3 archivos obligatorios
  Para formalizar la propuesta técnica-económica y enviarla a estado PDT CONFIRMACIÓN para revisión del Gestor TDP

  @smoke @happy_path
  Escenario: Registro y envío exitoso con regla INC(PMA)=SI, recálculo automático y 3 adjuntos válidos
    Dado que la EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" y scope "fija:cotizacion_sisego:write" abre "FORMULARIO - CL-480672 (SISEGO PRINCIPAL / RESPALDO)" desde un registro en "PDT COTIZACIÓN"
    Y visualiza la tabla técnica inferior "tblDetalleTecnicoSisego" con las 17 columnas en solo lectura
    Cuando selecciona "SI" en "cboRequiereAprobIncPma"
    Entonces "txtDuracionDias" se ajusta automáticamente a "105" y "txtCostoAdicionalesZonaRural" se autocompleta con "25,000"
    Cuando completa los campos obligatorios, selecciona una de las 13 opciones de "cboTipoDiseno", ingresa "COSTO OBRA CIVIL", "COSTO MATERIALES" y "COSTO MANO DE OBRA"
    Entonces "txtCostoTotal" suma automáticamente obra civil, materiales, mano de obra y "25,000" de zona rural
    Cuando adjunta "fupPerfil", "fupSisegoCotizado" y "fupRutasKmz" menores o iguales a 40 MB, pulsa "btnEnviarCotizacion" y confirma "Sí, guardar los datos"
    Entonces el sistema guarda la cotización, transiciona el estado a "PDT CONFIRMACIÓN", muestra "MSG-FIJ-770" y al pulsar "OK" redirige a la bandeja inicial.

  @negative @validation
  Escenario: Bloqueo por archivo adjunto que supera 40 MB o ausencia de adjuntos obligatorios
    Dado que la EECC completa el formulario de cotización individual
    Cuando intenta cargar en "fupRutasKmz" un archivo de 45 MB
    Entonces el sistema rechaza el archivo y muestra "MSG-FIJ-768"
    Cuando intenta pulsar "btnEnviarCotizacion" sin haber adjuntado los 3 archivos obligatorios
    Entonces el sistema bloquea el envío y muestra "MSG-FIJ-764".

  @negative @business_rule
  Escenario: Verificación de reglas automáticas INC(PMA)=NO, campos bloqueados y restricción de Expediente en 0
    Dado que la EECC abre el formulario de cotización individual
    Entonces los campos "cboRequiereSeia" y "txtRequiereAprobMmlMtc" se encuentran bloqueados automáticamente
    Y "cboCostoExpedienteEiaCiraPmea" solo permite seleccionar el valor "0"
    Cuando selecciona "NO" en "cboRequiereAprobIncPma"
    Entonces "txtDuracionDias" se ajusta hasta "210" días y "txtCostoAdicionalesZonaRural" no agrega el recargo de "25,000"
    Y si el usuario intenta enviar una cotización cuyo estado ya no es "PDT COTIZACIÓN" o pertenece a otra EECC, el sistema bloquea la operación con "MSG-FIJ-762".

  @happy_path @conditional
  Escenario: Habilitación condicional de selección de Estación Base Celular al marcar EBC en SI
    Dado que la EECC se encuentra en el formulario de cotización individual
    Cuando selecciona "SI" en "cboEsEbc"
    Entonces el sistema habilita y exige la selección de "cboEstacionBase"
    Cuando cambia "cboEsEbc" a "NO"
    Entonces el sistema oculta y limpia el valor de "cboEstacionBase".

  @alternative @cancel
  Escenario: Cancelación del diálogo de confirmación preservando el estado PDT COTIZACIÓN
    Dado que la EECC completó el formulario, adjuntó los 3 archivos obligatorios y pulsó "btnEnviarCotizacion"
    Cuando se despliega "dlgConfirmarEnvioCotizacion" ("MSG-FIJ-769") y el usuario presiona cancelar ("btnCancelarEnvio")
    Entonces el sistema cierra el diálogo sin enviar ni persistir la cotización
    Y mantiene el registro en estado "PDT COTIZACIÓN" permitiendo seguir editando el formulario.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Acceso al Formulario desde la Bandeja (`PDT COTIZACIÓN`)
![Acceso al Formulario desde la Bandeja PDT COTIZACIÓN](assets/Boton%20Lapiz.png)

### 9.2 Formulario Principal (24 Campos Exactos, 3 Adjuntos de 40 MB y Comentario)
![Formulario Principal de Cotización Individual](assets/Formulario.png)

### 9.3 Botón `ENVIAR COTIZACION` y Tabla Técnica Inferior (Columnas 1 a 13)
![Botón ENVIAR COTIZACION y Tabla Inferior Columnas 1 a 13](assets/Boton%20Enviar%20Cotizaci%C3%B3n%20y%20tabla.png)

### 9.4 Tabla Técnica Inferior (Columnas 6 a 17)
![Tabla Técnica Inferior Columnas 6 a 17](assets/Campos%20tabla.png)

* **Hallazgos Corroborados en las 4 Capturas:**
  * Acceso desde el control de edición en la columna `ACCIÓN` de la bandeja `COTIZACIÓN INDIVIDUAL` sobre registros en `PDT COTIZACIÓN` (ej. `CL-480672` / `2025-05-359071`).
  * Cabecera literal `FORMULARIO - CL-480672 (SISEGO RESPALDO)`, distribución en 4 columnas de los 24 campos, estado bloqueado en `REQUIERE SEIA`, `REQUIERE APROBACION MML, MTC` y `DURACIÓN (DÍAS)`, valor `0` precargado en `COSTO EXPEDIENTE EIA,CIRA,PMEA S./`, los 3 cargadores (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) con leyenda individual `Tamaño Máximo por un archivo 40 MB` y campo `COMENTARIO`.
  * Botón principal `ENVIAR COTIZACION` posicionado sobre la tabla técnica inferior `tblDetalleTecnicoSisego` de 17 columnas en solo lectura con desplazamiento horizontal propio (`SISEGO` hasta `NOMBRE ESTUDIO`, confirmando el manejo de `INTERIOR` vacío y coordenadas decimales WGS84).

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC), `HU-FIJ-033` (Bandeja `COTIZACIÓN INDIVIDUAL` donde se selecciona el Sisego en `PDT COTIZACIÓN`).
* **Historias Relacionadas:** `HU-FIJ-033` (Bandeja Cotización Individual), `HU-FIJ-037` / `HU-FIJ-297` / `HU-FIJ-298` (Bandeja Validación Cotización Sisegos `/getBandejaValidCotizacion`).
* **Flujo Origen y Downstream:** [bandeja_cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md) y [cotizacion-bandeja_validacion_cotizacion_sisegos.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Operación exclusiva de EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) y segregación de funciones (SoD `RN-GLO-002`) documentadas en la Sección 3.
- [x] 24 campos exactos del formulario, reglas automáticas de `¿EBC?`, `INC(PMA)` (`105`/`210` días y `25,000`/`0`), 13 opciones de `TIPO DISEÑO`, `COSTO EXPEDIENTE = 0`, 3 adjuntos `<= 40 MB` y tabla inferior de 17 columnas corroborados contra las 4 evidencias visuales reales.
- [x] Cero referencias a estructuras físicas de persistencia, esquemas técnicos de almacenamiento, código legacy o atributos estéticos de interfaz.
- [x] Cero rutas absolutas; las 4 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-034` basada en `HU-FIJ-034-input.md`, flujo `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL` y las 4 evidencias corroboradas (`Boton Lapiz.png`, `Formulario.png`, `Boton Enviar Cotización y tabla.png`, `Campos tabla.png`). |
