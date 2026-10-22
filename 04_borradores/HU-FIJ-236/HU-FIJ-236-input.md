---
id: "HU-FIJ-236"
title: "Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADRECON"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-234"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/getGestionObraPublica"
  permission_db_id: 450
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_consulta.php::getGestionObraPublica"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-236`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRECON`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-236` (✅ Entregado)
* **Título de la Historia:** Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Gestión de Obra Pública (`/getGestionObraPublica`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola especializada `/getGestionObraPublica` desde el ícono de edificios en obras en estado "En Certificación" o "Certificado" (evaluando el permiso RBAC 450 "Gestión IP Madre"), para administrar en cinco pestañas secuenciales la actualización de carta oficial, registro histórico de cotizaciones, tramitación de respuestas con compuerta de convenio "SUSCRITO", carga de datos de comprobantes contables con selector "SOLICITADO / EMITIDO" y visualización del balance económico final con semáforo de saldo verde/rojo, (✅ Entregado)
* **Valor / Beneficio (Para):** Asegurar el estricto cumplimiento administrativo y tributario de los convenios de infraestructura celebrados con entidades públicas, garantizando que ninguna obra sea certificada ni facturada sin el respaldo formal de comprobantes válidos y conciliación de costos de mano de obra y materiales. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Titular con plenas facultades para tramitar cotizaciones, convenios y asentar datos de facturación de obras públicas en su jurisdicción.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestor de ingeniería con acceso operativo total a nivel zonal.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`) / `DESPLIEGUE_SOPORTE` (ID `106`) / `TI_SOPORTE` (ID `149`): Soporte y super-usuarios operativos con acceso integral a los 5 paneles de gestión.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** La EECC carece del permiso `450` ("Gestión IP Madre"). No puede visualizar el ícono de edificios ni acceder por ruta directa (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:gestion_ip_madre:write` (Permiso DB `450`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** El botón de acceso a Gestión (ícono de edificios) evalúa la directiva `*hasPermission="'fija:gestion_ip_madre:write'"`. Si un usuario sin este permiso intenta acceder directamente por URL a `/getGestionObraPublica`, es bloqueado y redirigido a la bandeja principal emitiendo `MSG-FIJ-692`.
* **Comportamiento en Backend (Spring Boot 3):** Los endpoints bajo `/api/v1/obras-publicas/gestion/**` están protegidos mediante `@PreAuthorize("hasAuthority('fija:gestion_ip_madre:write')")`. En caso de invocación no autorizada, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Las obras públicas con entidades gubernamentales (Municipalidades, Gobiernos Regionales, MTC) operan bajo convenios contractuales específicos. Antes de la certificación definitiva en HubLean y SAP, se requiere documentar la cotización oficial, formalizar la respuesta estatal mediante convenio suscrito, tramitar el comprobante de pago contable y verificar el saldo financiero entre costos ejecutados y montos pactados (`RN-FIJ-017`).
* **Paso previo en la operación:** La obra macro transiciona al estado `En Certificación` o `Certificado` en la bandeja principal de consulta (`HU-FIJ-234`).
* **Paso posterior en la operación:** Liquidación financiera y cierre contable de la obra pública con registro del código formal de Gestión Económica (GT) en SAP ERP.
* **Premisas de Estado:** El acceso a `/getGestionObraPublica` está restringido exclusivamente a ItemPlan Madre en estado `En Certificación` o `Certificado`.
* 🚫 **Fuera de Alcance:** La búsqueda de obras en bandeja principal (`HU-FIJ-234`), la auditoría de hijos y cancelación (`HU-FIJ-235`), y el visado de firmas electrónicas en actas de certificación.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan obligatoriamente la convención de prefijos Java/.NET (`txt`, `btn`, `tbl`, `cbo`, `lbl`, `bdg`, `tab`, `pnl`, `fup`, `crd`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `tabInformacion` | Pestaña de Contenido | Sí | Despliega datos maestros del ItemPlan Madre (código, CUI, PEP, EECC, fechas, monto) y mapa satelital. | Carga de solo lectura. Permite actualizar carta oficial mediante `fupActualizarCarta`. | ✅ Entregado |
| `fupActualizarCarta` | Cargador de Archivos | No | Carga nueva carta oficial en formato PDF. Evento `onFileSelect`. | Valida formato PDF y peso `<= 40 MB` (`RN-FIJ-019`, error `MSG-FIJ-699`). | ✅ Entregado |
| `btnActualizarCarta` | Botón Secundario | No | Persiste la nueva carta oficial en S3. Evento `onClick`. | Habilitado si se seleccionó archivo válido. Dispara spinner y notificación toast de éxito. | ✅ Entregado |
| `tabCotizacion` | Pestaña de Contenido | Sí | Gestiona el historial y actualización de cartas de cotización. | Grilla histórica superior `tblHistorialCotizacion` y formulario inferior con costos base calculados. | ✅ Entregado |
| `txtNumeroCartaCotizacion` | Cuadro de Texto | Sí | Captura el número formal de la carta de cotización remitida. Evento `onInput`. | Alfanumérico obligatorio. Mínimo 5 caracteres. | ✅ Entregado |
| `fupCartaCotizacion` | Cargador de Archivos | Sí | Carga PDF de la cotización formal. Evento `onFileSelect`. | Obligatorio. Formato PDF, máximo 40 MB (`RN-FIJ-019`). | ✅ Entregado |
| `btnActualizarCotizacion` | Botón Primario | Sí | Registra la nueva cotización. Evento `onClick`. | Dispara diálogo de confirmación: *"¿Está seguro de actualizar Cotización?"*. Al confirmar, persiste y actualiza grilla. | ✅ Entregado |
| `tabRespuestaCotizacion` | Pestaña de Contenido | Sí | Gestiona la recepción de la respuesta y estado del convenio. | Grilla histórica y formulario `frmActualizarRespuesta`. | ✅ Entregado |
| `cboCotizacionEnviada` | Selector Desplegable | Sí | Selecciona la carta de cotización asociada. Evento `onSelect`. | Pobla automáticamente con las cotizaciones registradas en la pestaña previa. | ✅ Entregado |
| `txtNumeroCartaRespuesta` | Cuadro de Texto | Sí | Captura el número formal de la carta de respuesta estatal. Evento `onInput`. | Alfanumérico obligatorio. | ✅ Entregado |
| `cboConvenio` | Selector Desplegable | Sí | Define si la respuesta formaliza un convenio (`SI` / `NO`). Evento `onSelect`. | Opciones binarias. Obligatorio. | ✅ Entregado |
| `cboEstadoGestion` | Selector Desplegable | Sí | Define el estado de la gestión: `EN GESTIÓN`, `SUSCRITO`, `OBSERVADO`. Evento `onChange`. | **Compuerta Crítica:** Solo al marcar `SUSCRITO` se habilita la Pestaña 4 (`RN-FIJ-017`). | ✅ Entregado |
| `fupCartaRespuesta` | Cargador de Archivos | Sí | Carga archivo PDF de respuesta. Evento `onFileSelect`. | Formato PDF, máx. 40 MB. | ✅ Entregado |
| `btnActualizarRespuesta` | Botón Primario | Sí | Persiste la respuesta de cotización. Evento `onClick`. | Guarda datos y desbloquea reactivamente la Pestaña 4 si el estado es `SUSCRITO`. | ✅ Entregado |
| `tabDatosFactura` | Pestaña de Contenido | Sí | Panel de registro financiero y comprobantes contables. | Condicionada a que la respuesta esté en estado `SUSCRITO`. Si no, permanece inactiva (`MSG-FIJ-698`). | ✅ Entregado |
| `cboEstadoFactura` | Selector Desplegable | Sí | Alterna modo de facturación: `SOLICITADO` o `EMITIDO`. Evento `onChange`. | Si es `SOLICITADO`, bloquea campos contables. Si es `EMITIDO`, exige captura de comprobante y montos (`RN-FIJ-018`). | ✅ Entregado |
| `txtNumeroFactura` | Cuadro de Texto | Condicional | Número de comprobante de pago emitido. Evento `onInput`. | Obligatorio si `cboEstadoFactura == 'EMITIDO'`. | ✅ Entregado |
| `txtCpSinIgv` | Cuadro Numérico | Condicional | Monto base imponible del comprobante. Evento `onInput`. | Obligatorio si es `EMITIDO`. Formato numérico con 2 decimales. | ✅ Entregado |
| `txtMontoIgv` | Cuadro Numérico | Condicional | Monto del Impuesto General a las Ventas. Evento `onInput`. | Cálculo reactivo automático o entrada manual validada. | ✅ Entregado |
| `txtCpConIgv` | Cuadro Numérico | Condicional | Monto bruto facturado con IGV. Evento `onInput`. | Sumatoria de base imponible + IGV. | ✅ Entregado |
| `txtImporteTotal` | Cuadro Numérico | Condicional | Importe total liquidado de la factura. Evento `onInput`. | Obligatorio si es `EMITIDO`. | ✅ Entregado |
| `cboModalidadDetraccionDeposito` | Selector Desplegable | Condicional | Define modalidad: `DETRACCIÓN` o `DEPÓSITO`. Evento `onSelect`. | Opciones configuradas. | ✅ Entregado |
| `txtMontoDetraccion` | Cuadro Numérico | Condicional | Monto o porcentaje de detracción tributaria. Evento `onInput`. | Validado según normativa impositiva. | ✅ Entregado |
| `txtMontoDeposito` | Cuadro Numérico | Condicional | Monto de depósito en cuenta bancaria. Evento `onInput`. | Numérico con 2 decimales. | ✅ Entregado |
| `cboAplicaDetraccion` | Selector Desplegable | Condicional | Indicador binario (`SI` / `NO`). Evento `onSelect`. | Obligatorio si es `EMITIDO`. | ✅ Entregado |
| `btnActualizarDatosConvenio` | Botón Primario | Sí | Persiste los datos contables de facturación. Evento `onClick`. | Valida campos requeridos y actualiza la grilla financiera superior. | ✅ Entregado |
| `tabEvaluacionEconomica` | Pestaña de Contenido | Sí | Tablero de balance y liquidación financiera final de la obra. | Despliega tarjetas analíticas y semáforo visual de saldo. | ✅ Entregado |
| `lblCostoTotalMat` | Etiqueta Informativa | Sí | Costo total consolidado de materiales (`crdCostoMateriales`). | Sumatoria acumulada de materiales. | ✅ Entregado |
| `lblCostoTotalMo` | Etiqueta Informativa | Sí | Costo total consolidado de mano de obra (`crdCostoManoObra`). | Sumatoria acumulada de mano de obra. | ✅ Entregado |
| `lblCostoTotalObra` | Etiqueta Informativa | Sí | Costo total integral de la obra pública (`crdCostoTotalObra`). | Sumatoria MO + MAT. | ✅ Entregado |
| `bdgSemaforoSaldo` | Badge Semántico | Sí | Semáforo visual del balance presupuestal de liquidación. | Color **Verde** si existe superávit/conformidad; color **Rojo** si presenta déficit presupuestal. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | El acceso al módulo exige token JWT válido con scope `fija:gestion_ip_madre:write` (Permiso 450). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda actualización de cotización, convenio o factura almacena usuario, fecha y delta en auditoría. | Auditoría / Inmutable |
| `RN-FIJ-001` | Control de Acceso RBAC y Segregación SoD | La EECC (`ID 127`) carece del permiso 450 y tiene prohibido acceder a Gestión de Obra Pública. | Gobernanza / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | El historial de cartas, cotizaciones y comprobantes es inmutable y cronológico. | Trazabilidad |
| `RN-FIJ-017` | Compuertas Secuenciales en Gestión de Obra Pública | La Pestaña 4 (`DATOS DE FACTURA`) permanece bloqueada hasta que la Respuesta de Cotización se registre en estado **`SUSCRITO`**. | Compuerta Operativa |
| `RN-FIJ-018` | Condicionamiento de Campos Contables por Estado de Factura | Si `cboEstadoFactura` es `SOLICITADO`, los campos de factura se bloquean; si es `EMITIDO`, se exige obligatoriamente factura, CP sin/con IGV, detracción y depósito. | Integridad Contable |
| `RN-FIJ-019` | Integridad Documental de Archivos en 40 MB | Todo documento PDF adjuntado en cartas de cotización o respuesta no debe superar el límite estricto de **40 MB**. | Control Documental |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento de acceso a Gestión sin Permiso 450).
  * `MSG-FIJ-698`: `"La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO."` (Intento de acceso a Pestaña 4 sin convenio formal suscrito).
  * `MSG-FIJ-699`: `"El archivo adjunto excede el límite máximo permitido de 40 MB."` (Carga de archivo PDF superior a 40 MB).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`tabCotizacion` y `btnActualizarCotizacion` (Gestión de Cotización Formal):**
  * *Función Operativa:* Permite plasmar la cotización remitida al ente público, respaldada por la desagregación de costos calculados (Diseño, Licencia, MO, Materiales, Costo Total).
  * *Evento / Acción Disparadora:* Clic en `btnActualizarCotizacion`.
  * *Validación y Reglas Asociadas:* Exige `txtNumeroCartaCotizacion` y archivo PDF en `fupCartaCotizacion` con peso `<= 40 MB` (`RN-FIJ-019`). Muestra modal de confirmación antes del envío.
  * *Feedback Visual al Usuario:* Diálogo modal emergente: *"¿Está seguro de actualizar Cotización?"*. Al confirmar, persiste y refresca la grilla histórica.

* **`cboEstadoGestion` y Compuerta de la Pestaña de Facturación (`RN-FIJ-017`):**
  * *Función Operativa:* Controla el ciclo de vida de la negociación del convenio con la entidad pública.
  * *Evento / Acción Disparadora:* Evento `onChange` en `cboEstadoGestion`.
  * *Validación y Reglas Asociadas:* Si el valor es `EN GESTIÓN` u `OBSERVADO`, el selector mantiene deshabilitada la Pestaña 4 (`DATOS DE FACTURA`). Únicamente al seleccionar y guardar el estado **`SUSCRITO`**, la pestaña de facturación se activa operativamente.
  * *Feedback Visual al Usuario:* Pestaña 4 muestra ícono de candado cuando está bloqueada; al suscribirse conmuta a estado habilitado y emite toast de notificación.

* **`cboEstadoFactura` y Matriz Contable Dinámica (`RN-FIJ-018`):**
  * *Función Operativa:* Segrega el registro entre una solicitud administrativa de comprobante y la emisión efectiva de la factura tributaria.
  * *Evento / Acción Disparadora:* Evento `onChange` en `cboEstadoFactura`.
  * *Validación y Reglas Asociadas:*
    - Al seleccionar `SOLICITADO`: Se deshabilitan y limpian los campos `txtNumeroFactura`, `txtCpSinIgv`, `txtMontoIgv`, `txtCpConIgv`, `txtImporteTotal`, detracción y depósito.
    - Al seleccionar `EMITIDO`: Los campos se activan como obligatorios. Se valida que `txtCpConIgv` coincida con la sumatoria de base imponible más IGV.
  * *Feedback Visual al Usuario:* Transición reactiva de campos en el formulario, activando validadores sincrónicos en Angular 18+.

* **`bdgSemaforoSaldo` (Tablero de Balance y Liquidación Económica):**
  * *Función Operativa:* Presenta el balance consolidado entre el costo ejecutado en obra y los importes de convenio/facturación.
  * *Evento / Acción Disparadora:* Apertura de `tabEvaluacionEconomica` o recálculo tras actualizar comprobantes.
  * *Validación y Reglas Asociadas:* Evalúa la diferencia entre montos presupuestados y ejecutados. Si `Saldo >= 0` renderiza badge **Verde** (conformidad); si `Saldo < 0` renderiza badge **Rojo** (déficit financiero).
  * *Feedback Visual al Usuario:* Tarjeta analítica destacada con tipografía de alto contraste y chip semántico de color.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Navegación por pestañas secuenciales mediante `mat-tab-group` con sincronización de estado vía Angular Signals. Cada pestaña contiene una sección de histórico superior (`mat-table`) y una sección inferior con formulario reactivo de captura (`ReactiveFormsModule`).
* **Manejo de Estado Reactivo:** Formularios desacoplados por pestaña gobernados por un servicio central `GestionObraPublicaService`. La reactividad de la Pestaña 4 depende de una Signal derivada `isConvenioSuscrito = computed(() => ...)`.
* **Flujo de Interacción:**
  1. El gestor hace clic en el ícono de edificios desde `/getConsultaItemMadre` para una obra en `En Certificación` o `Certificado`.
  2. El sistema valida el permiso `450`; si es conforme, abre `/getGestionObraPublica` cargando la Pestaña 1 (Información) con datos maestros y mapa satelital.
  3. El gestor navega a Pestaña 2 para auditar o cargar cotizaciones con sustento en PDF.
  4. En Pestaña 3 registra la respuesta de la entidad; al seleccionar `SUSCRITO` y guardar, se desbloquea la Pestaña 4.
  5. En Pestaña 4 selecciona `EMITIDO`, captura los datos contables del comprobante fiscal y guarda.
  6. En Pestaña 5 visualiza el balance integral de la obra pública con el semáforo de saldo verde o rojo.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-236 @smoke @happy_path
Escenario: Acceso a Gestión de Obra Pública y habilitación secuencial de facturación por convenio suscrito
  Dado que el usuario "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" cuenta con scope "fija:gestion_ip_madre:write"
  Y visualiza en consulta una obra pública en estado "En Certificación"
  Cuando hace clic en el ícono de edificios ("Gestión")
  Entonces el sistema valida su permiso y despliega la consola "/getGestionObraPublica" en la pestaña "INFORMACIÓN"
  Y cuando navega a "RESPUESTA DE COTIZACIÓN" y actualiza el campo "cboEstadoGestion" a "SUSCRITO"
  Entonces el sistema desbloquea operativamente la pestaña "DATOS DE FACTURA"

@HU-FIJ-236 @business_rule @gate
Escenario: Bloqueo de la Pestaña de Facturación por convenio no suscrito
  Dado que el usuario se encuentra en la consola de Gestión de Obra Pública
  Y la Respuesta de Cotización se encuentra en estado "EN GESTIÓN" u "OBSERVADO"
  Cuando el usuario intenta hacer clic sobre la pestaña "DATOS DE FACTURA"
  Entonces el sistema mantiene la pestaña deshabilitada con ícono de candado
  Y muestra la alerta oficial "MSG-FIJ-698": "La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO."

@HU-FIJ-236 @business_rule @tax_fields
Escenario: Activación obligatoria de campos contables al marcar factura EMITIDO
  Dado que el usuario tiene habilitada la pestaña "DATOS DE FACTURA"
  Cuando selecciona la opción "EMITIDO" en "cboEstadoFactura"
  Entonces el sistema activa como campos obligatorios:
    | Campo Contable |
    | txtNumeroFactura |
    | txtCpSinIgv |
    | txtMontoIgv |
    | txtCpConIgv |
    | txtImporteTotal |
    | cboModalidadDetraccionDeposito |
    | cboAplicaDetraccion |
  Y bloquea la confirmación mediante "btnActualizarDatosConvenio" si alguno de estos campos permanece vacío

@HU-FIJ-236 @security @rbac
Escenario: Bloqueo de acceso a usuario de Empresa Colaboradora (EECC)
  Dado que el usuario autenticado posee el perfil "TERRITORIO_INGENIERIA_CONTRATAS"
  Cuando intenta acceder por URL directa a la ruta "/getGestionObraPublica"
  Entonces el backend retorna HTTP 403 Forbidden
  Y el frontend redirige al panel inicial mostrando el mensaje "MSG-FIJ-692": "Acceso denegado: No cuenta con el permiso requerido para esta acción."
```
