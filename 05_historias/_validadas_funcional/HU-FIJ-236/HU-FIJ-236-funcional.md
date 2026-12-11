---
id: HU-FIJ-236
title: "Especificación Funcional: Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-017
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Funcional: HU-FIJ-236 — Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`) con permiso de Gestión de Obra Pública.
* **Quiero:** Acceder a la consola especializada `/getGestionObraPublica` desde el ícono de edificios en obras en estado "En Certificación" o "Certificado", para administrar en cinco pestañas secuenciales la actualización de carta oficial, registro histórico de cotizaciones, tramitación de respuestas con compuerta de convenio "SUSCRITO", carga de datos de comprobantes contables con selector "SOLICITADO / EMITIDO" y visualización del balance económico final con semáforo de saldo verde/rojo.
* **Para:** Asegurar el estricto cumplimiento administrativo y tributario de los convenios de infraestructura celebrados con entidades públicas, garantizando que ninguna obra sea certificada ni liquidada sin el respaldo formal de comprobantes válidos y conciliación de costos de mano de obra y materiales.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Las obras macro de infraestructura de red fija ejecutadas para entidades estatales (Municipalidades, Gobiernos Regionales, Ministerios) operan bajo convenios formales de cooperación o reubicación de infraestructura. Para proceder con el cierre de la obra y su certificación contable definitiva, es indispensable vincular documentalmente la cotización inicial, formalizar la recepción de la carta de respuesta de la entidad con indicación de convenio suscrito, registrar los comprobantes tributarios emitidos con sus respectivas detracciones o depósitos bancarios, y auditar el balance económico de liquidación frente a los costos reales de mano de obra y materiales ejecutados en campo.

### 2.1 Matriz de Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `tabInformacion` | Pestaña de Contenido | Sí | Despliega datos maestros de la obra macro (código, CUI, PEP, EECC, fechas, monto) y mapa satelital. | Carga de solo lectura. Permite actualizar carta oficial mediante `fupActualizarCarta`. |
| `fupActualizarCarta` | Cargador de Archivos | No | Carga nueva carta oficial en formato PDF. Evento `onFileSelect`. | Valida formato PDF y peso `<= 40 MB` (`RN-FIJ-019`, error `MSG-FIJ-699`). |
| `btnActualizarCarta` | Botón Secundario | No | Persiste la nueva carta oficial de sustento. Evento `onClick`. | Habilitado si se seleccionó archivo válido. Muestra indicador de progreso y notificación toast de éxito. |
| `tabCotizacion` | Pestaña de Contenido | Sí | Gestiona el historial y actualización de cartas de cotización. | Grilla histórica superior `tblHistorialCotizacion` y formulario inferior con costos base calculados. |
| `txtNumeroCartaCotizacion` | Cuadro de Texto | Sí | Captura el número formal de la carta de cotización remitida. Evento `onInput`. | Alfanumérico obligatorio. Mínimo 5 caracteres. |
| `fupCartaCotizacion` | Cargador de Archivos | Sí | Carga PDF de la cotización formal. Evento `onFileSelect`. | Obligatorio. Formato PDF, máximo 40 MB (`RN-FIJ-019`). |
| `btnActualizarCotizacion` | Botón Primario | Sí | Registra la nueva cotización. Evento `onClick`. | Dispara diálogo de confirmación: *"¿Está seguro de actualizar Cotización?"*. Al confirmar, persiste y actualiza grilla. |
| `tabRespuestaCotizacion` | Pestaña de Contenido | Sí | Gestiona la recepción de la respuesta y estado del convenio. | Grilla histórica y formulario `frmActualizarRespuesta`. |
| `cboCotizacionEnviada` | Selector Desplegable | Sí | Selecciona la carta de cotización asociada. Evento `onSelect`. | Pobla automáticamente con las cotizaciones registradas en la pestaña previa. |
| `txtNumeroCartaRespuesta` | Cuadro de Texto | Sí | Captura el número formal de la carta de respuesta estatal. Evento `onInput`. | Alfanumérico obligatorio. |
| `cboConvenio` | Selector Desplegable | Sí | Define si la respuesta formaliza un convenio (`SI` / `NO`). Evento `onSelect`. | Opciones binarias. Obligatorio. |
| `cboEstadoGestion` | Selector Desplegable | Sí | Define el estado de la gestión: `EN GESTIÓN`, `SUSCRITO`, `OBSERVADO`. Evento `onChange`. | **Compuerta Crítica:** Solo al marcar `SUSCRITO` se habilita la Pestaña 4 (`RN-FIJ-017`). |
| `fupCartaRespuesta` | Cargador de Archivos | Sí | Carga archivo PDF de respuesta. Evento `onFileSelect`. | Formato PDF, máx. 40 MB. |
| `btnActualizarRespuesta` | Botón Primario | Sí | Persiste la respuesta de cotización. Evento `onClick`. | Guarda datos y desbloquea reactivamente la Pestaña 4 si el estado es `SUSCRITO`. |
| `tabDatosFactura` | Pestaña de Contenido | Sí | Panel de registro financiero y comprobantes contables. | Condicionada a que la respuesta esté en estado `SUSCRITO`. Si no, permanece inactiva (`MSG-FIJ-698`). |
| `cboEstadoFactura` | Selector Desplegable | Sí | Alterna modo de facturación: `SOLICITADO` o `EMITIDO`. Evento `onChange`. | Si es `SOLICITADO`, bloquea campos contables. Si es `EMITIDO`, exige captura de comprobante y montos (`RN-FIJ-018`). |
| `txtNumeroFactura` | Cuadro de Texto | Condicional | Número de comprobante de pago emitido. Evento `onInput`. | Obligatorio si `cboEstadoFactura == 'EMITIDO'`. |
| `txtCpSinIgv` | Cuadro Numérico | Condicional | Monto base imponible del comprobante. Evento `onInput`. | Obligatorio si es `EMITIDO`. Formato numérico con 2 decimales. |
| `txtMontoIgv` | Cuadro Numérico | Condicional | Monto del Impuesto General a las Ventas. Evento `onInput`. | Cálculo reactivo automático o entrada manual validada. |
| `txtCpConIgv` | Cuadro Numérico | Condicional | Monto bruto facturado con IGV. Evento `onInput`. | Sumatoria de base imponible + IGV. |
| `txtImporteTotal` | Cuadro Numérico | Condicional | Importe total liquidado de la factura. Evento `onInput`. | Obligatorio si es `EMITIDO`. |
| `cboModalidadDetraccionDeposito` | Selector Desplegable | Condicional | Define modalidad: `DETRACCIÓN` o `DEPÓSITO`. Evento `onSelect`. | Opciones configuradas. |
| `txtMontoDetraccion` | Cuadro Numérico | Condicional | Monto o porcentaje de detracción tributaria. Evento `onInput`. | Validado según normativa impositiva. |
| `txtMontoDeposito` | Cuadro Numérico | Condicional | Monto de depósito en cuenta bancaria. Evento `onInput`. | Numérico con 2 decimales. |
| `cboAplicaDetraccion` | Selector Desplegable | Condicional | Indicador binario (`SI` / `NO`). Evento `onSelect`. | Obligatorio si es `EMITIDO`. |
| `btnActualizarDatosConvenio` | Botón Primario | Sí | Persiste los datos contables de facturación. Evento `onClick`. | Valida campos requeridos y actualiza la grilla financiera superior. |
| `tabEvaluacionEconomica` | Pestaña de Contenido | Sí | Tablero de balance y liquidación financiera final de la obra. | Despliega tarjetas analíticas y semáforo visual de saldo. |
| `lblCostoTotalMat` | Etiqueta Informativa | Sí | Costo total consolidado de materiales (`crdCostoMateriales`). | Sumatoria acumulada de materiales. |
| `lblCostoTotalMo` | Etiqueta Informativa | Sí | Costo total consolidado de mano de obra (`crdCostoManoObra`). | Sumatoria acumulada de mano de obra. |
| `lblCostoTotalObra` | Etiqueta Informativa | Sí | Costo total integral de la obra pública (`crdCostoTotalObra`). | Sumatoria MO + MAT. |
| `bdgSemaforoSaldo` | Badge Semántico | Sí | Semáforo visual del balance presupuestal de liquidación. | Color **Verde** si existe superávit/conformidad; color **Rojo** si presenta déficit presupuestal. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Autenticación y Autorización Centralizada):** El acceso al sub-módulo `/getGestionObraPublica` requiere una sesión activa con el permiso de Gestión de Obra Pública (Permiso Base 450). Si el usuario carece de dicho permiso, el sistema bloquea el renderizado y emite `MSG-FIJ-692`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda actualización de cotización, convenio o comprobante de factura almacena en bitácora inmutable el usuario operador, marca temporal y valores diferenciales.
* **`RN-FIJ-001` (Control de Acceso RBAC y Segregación SoD):** La Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) tiene estrictamente prohibido acceder al sub-módulo de Gestión de Obra Pública y carece del permiso 450.
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** El historial de cartas remitidas, cotizaciones formales y comprobantes de facturación se preserva cronológicamente sin sobreescrituras físicas.
* **`RN-FIJ-017` (Compuertas Secuenciales en Gestión de Obra Pública):** Para habilitar operativamente la Pestaña 4 (`DATOS DE FACTURA`), la cotización debe haber sido formalizada con respuesta y el estado de gestión debe registrarse obligatoriamente como **`SUSCRITO`**. Si se intenta acceder antes de dicha suscripción, el sistema bloquea la interacción emitiendo `MSG-FIJ-698`.
* **`RN-FIJ-018` (Condicionamiento de Campos Contables por Estado de Factura):**
  - Si `cboEstadoFactura` es marcado como `SOLICITADO`, los campos numéricos de facturación permanecen bloqueados y únicamente se registra la solicitud administrativa.
  - Si se selecciona `EMITIDO`, se tornan de captura obligatoria el número de comprobante, base imponible sin IGV, IGV, monto total con IGV, importe total, modalidad de detracción/depósito y montos asociados.
* **`RN-FIJ-019` (Integridad Documental de Archivos en 40 MB):** Todo archivo PDF adjuntado en cartas oficiales, cotizaciones o respuestas no debe superar el límite máximo de **40 MB**. Si se sobrepasa, el sistema emite el error `MSG-FIJ-699`.

### 3.2 Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-698`: *"La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO."*
* `MSG-FIJ-699`: *"El archivo adjunto excede el límite máximo permitido de 40 MB."*

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Navegación Secuencial y Compuertas (5 Pestañas)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor hace clic en ícono de Edificios (Gestión)"]) --> CheckAuth{"¿Posee permiso 'Gestión IP Madre' (450)?"}
    
    CheckAuth -- No --> DenyAccess["🔴 Acceso Denegado: MSG-FIJ-692"]
    DenyAccess --> RedirectConsult["Redirigir a bandeja de consulta"]
    RedirectConsult --> EndDenied(["🔴 Fin: Acceso Revocado"])
    
    CheckAuth -- Sí --> LoadGestion["Cargar /getGestionObraPublica"]
    LoadGestion --> Tab1["Pestaña 1: INFORMACIÓN (Datos base, mapa, actualizar carta PDF)"]
    
    Tab1 --> Tab2["Pestaña 2: COTIZACIÓN (Historial y registro de costos base MO/MAT con PDF)"]
    Tab2 --> Tab3["Pestaña 3: RESPUESTA DE COTIZACIÓN (Formulario de convenio)"]
    
    Tab3 --> CheckSuscrito{"¿Estado de Gestión == 'SUSCRITO'?"}
    
    CheckSuscrito -- No --> BlockFactura["🔴 Pestaña 4 bloqueada con ícono de candado (MSG-FIJ-698)"]
    BlockFactura --> StayTab3["Permanecer en Pestaña 3 hasta suscripción formal"]
    
    CheckSuscrito -- Sí --> EnableTab4["🟢 Habilitar Pestaña 4: DATOS DE FACTURA"]
    EnableTab4 --> Tab4["Pestaña 4: DATOS DE FACTURA"]
    
    Tab4 --> CheckModoFactura{"¿Estado Factura en selector?"}
    
    CheckModoFactura -- "SOLICITADO" --> RegSolicitud["Bloquear campos contables y registrar solo solicitud administrativa"]
    CheckModoFactura -- "EMITIDO" --> RegFacturaEmitida["Exigir Factura, CP sin IGV, IGV, CP con IGV, Detracción y Depósito"]
    
    RegSolicitud --> Tab5["Pestaña 5: EVALUACIÓN ECONÓMICA"]
    RegFacturaEmitida --> Tab5
    
    Tab5 --> CalcBalance["Calcular Balance: Costo MAT + Costo MO vs Facturado"]
    CalcBalance --> CheckSaldo{"¿Saldo >= 0?"}
    
    CheckSaldo -- Sí --> SemaforoVerde["🟢 Semáforo en VERDE: Conformidad y Superávit Presupuestal"]
    CheckSaldo -- No --> SemaforoRojo["🔴 Semáforo en ROJO: Déficit Presupuestal"]
    
    SemaforoVerde --> EndSuccess(["🟢 Fin del Flujo de Gestión"])
    SemaforoRojo --> EndSuccess
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura General de `/getGestionObraPublica`
La pantalla se organiza en un contenedor principal con cabecera identificadora (*"Gestión de Obra Pública — ItemPlan Madre [Código]"*) y un grupo de 5 pestañas secuenciales:

#### Pestaña 1: `INFORMACIÓN`
* **Bloque de Datos Maestros:** Cuadrícula con campos de solo lectura: `ITEMPLAN MADRE`, `PROYECTO` (`OBRAS PUBLICAS`), `SUBPROYECTO`, `EECC`, `DEPARTAMENTO`, `PROVINCIA`, `DISTRITO`, `FECHA RECEPCIÓN`, `CLIENTE`, `N° CARTA`, `PEP`, `CUI` y `MONTO`.
* **Visualizador Cartográfico:** Panel interactivo integrado con mapa satelital mostrando la georreferenciación de la obra pública.
* **Actualización de Carta Oficial:** Sección inferior con cargador `fupActualizarCarta` (PDF, máx. 40 MB) y botón `btnActualizarCarta` para sustituir el sustento inicial si hubo adendas.

#### Pestaña 2: `COTIZACIÓN`
* **Grilla Histórica Superior:** Tabla con `NÚMERO CARTA`, `FECHA ENVÍO`, `USUARIO ENVÍO` y botón de descarga de `PDF`.
* **Formulario Inferior `ACTUALIZAR CARTA COTIZACIÓN`:**
  * Tarjetas de costos calculados: `DISEÑO`, `LICENCIA`, `COSTO MANO DE OBRA`, `COSTO MATERIAL` y `COSTO TOTAL`.
  * Campo obligatorio `txtNumeroCartaCotizacion` y cargador `fupCartaCotizacion` (PDF, máx. 40 MB).
  * Botón `btnActualizarCotizacion`: Despliega diálogo de confirmación: *"¿Está seguro de actualizar Cotización?"*.

#### Pestaña 3: `RESPUESTA DE COTIZACIÓN`
* **Grilla Histórica Superior:** Tabla con `N° CARTA COTIZACIÓN`, `N° CARTA RESPUESTA`, `FECHA ENVÍO`, `USUARIO ENVÍO`, `CONVENIO`, `ESTADO DE GESTIÓN` y descarga de `PDF`.
* **Formulario Inferior `ACTUALIZAR CARTA RESPUESTA`:**
  * Selector `cboCotizacionEnviada` (asocia la cotización correspondiente).
  * Campo obligatorio `txtNumeroCartaRespuesta`.
  * Menú desplegable `cboConvenio` (`SI` / `NO`).
  * Menú desplegable `cboEstadoGestion` con opciones: `EN GESTIÓN`, `SUSCRITO`, `OBSERVADO`.
  * Cargador `fupCartaRespuesta` (PDF, máx. 40 MB).
  * **Compuerta Operativa (`RN-FIJ-017`):** Solo si se guarda en estado `SUSCRITO`, la Pestaña 4 se habilita.

#### Pestaña 4: `DATOS DE FACTURA`
* **Condición de Activación:** Requiere convenio en estado `SUSCRITO`. Si no, se muestra deshabilitada con ícono de candado.
* **Grilla Superior Financiera:** Despliega `CP SIN IGV`, `CP CON IGV`, `COSTO OBRA CON IGV`, `TOTAL IGV`, `DETRACCIÓN / DEPÓSITO`, `USUARIO REGISTRO` y `FECHA REGISTRO`.
* **Formulario Inferior `ACTUALIZAR DATOS CONVENIO`:**
  * Selector `cboEstadoFactura` (`SOLICITADO` / `EMITIDO`):
    - Si es `SOLICITADO`: Se inhabilitan los campos numéricos de comprobante.
    - Si es `EMITIDO` (`RN-FIJ-018`): Se activan como obligatorios `txtNumeroFactura`, `txtCpSinIgv`, `txtMontoIgv`, `txtCpConIgv` (validando base + IGV = con IGV), `txtImporteTotal`, modalidad detracción/depósito, montos y selector de aplicación.
  * Botón `btnActualizarDatosConvenio`: Guarda la transacción contable.

#### Pestaña 5: `EVALUACIÓN ECONÓMICA`
* **Panel de Balance Financiero:**
  * Tarjeta `crdCostoMateriales`: Muestra `COSTO TOTAL MAT`.
  * Tarjeta `crdCostoManoObra`: Muestra `COSTO TOTAL MO`.
  * Tarjeta `crdCostoTotalObra`: Muestra `COSTO TOTAL DE LA OBRA`.
  * Tarjeta Destacada de `SALDO`: Presenta la diferencia matemática y el semáforo `bdgSemaforoSaldo` en **Verde** (superávit / conformidad) o en **Rojo** (déficit presupuestal).

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Flujo Exitoso de Cotización, Suscripción de Convenio y Carga de Factura
1. El gestor accede a `/getGestionObraPublica` para una obra en estado `En Certificación`.
2. En la Pestaña 2 (Cotización), ingresa el número formal de cotización, adjunta el PDF y confirma el envío.
3. En la Pestaña 3 (Respuesta), selecciona la cotización enviada, ingresa el número de oficio de respuesta de la municipalidad, marca convenio `SI` y selecciona estado de gestión `SUSCRITO`, adjuntando el PDF del convenio.
4. Al guardar, el sistema valida la suscripción formal y desbloquea reactivamente la Pestaña 4.
5. El gestor se posiciona en la Pestaña 4, selecciona estado de factura `EMITIDO`, completa los datos del comprobante fiscal (número, base imponible, IGV, detracción) y confirma.
6. En la Pestaña 5, visualiza el semáforo en verde confirmando la conciliación financiera de la obra.

### Escenario 2: Intento de Acceso a Facturación con Convenio No Suscrito
1. La obra tiene registrada una respuesta de cotización con estado de gestión `EN GESTIÓN`.
2. El gestor intenta hacer clic sobre la Pestaña 4 (`DATOS DE FACTURA`).
3. El sistema intercepta el clic, mantiene la pestaña inactiva con ícono de candado y despliega el toast oficial `MSG-FIJ-698`: *"La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO."*.

### Escenario 3: Condicionamiento de Factura en Modo SOLICITADO
1. El usuario tiene habilitada la Pestaña 4 y selecciona `SOLICITADO` en `cboEstadoFactura`.
2. Los campos de número de factura, base imponible e IGV se bloquean y atenúan visualmente.
3. El sistema únicamente registra la solicitud administrativa de comprobante ante el área de cuentas por cobrar.

### Escenario 4: Bloqueo de Acceso para Contratista (EECC)
1. Un usuario con perfil de contrata intenta ingresar a la ruta `/getGestionObraPublica`.
2. El sistema detecta la carencia del permiso 450, bloquea la navegación y redirige al usuario a la vista principal emitiendo `MSG-FIJ-692`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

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

---

## 8. Evidencias Visuales y Referencias As-Is

* **Módulo Legacy:** `/getGestionObraPublica` (Controlador `controllers/cf_itemplan_madre/C_bandeja_consulta.php::getGestionObraPublica`, Permiso DB `450`).
* **Comportamiento As-Is Identificado:**
  * La navegación entre pestañas carecía de compuertas de validación sincrónicas, permitiendo en versiones antiguas registrar facturas sin verificar que el convenio estuviese formalmente suscrito.
  * Los campos de comprobantes tributarios no contaban con validación reactiva de cuadre aritmético entre base imponible e IGV.
* **Mejora To-Be Implementada:**
  * Estructura modular en 5 pestañas secuenciales con sincronización reactiva vía Signals.
  * Compuerta obligatoria `SUSCRITO` (`RN-FIJ-017`) y selector condicional contable `SOLICITADO / EMITIDO` (`RN-FIJ-018`).
  * Tablero analítico en Pestaña 5 con semáforo de saldo verde o rojo.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-BANIMADRECON` (Consulta de Itemplan Madre y Gestión de Obra Pública).
* **Historias Relacionadas:**
  * `HU-FIJ-234` (Prerrequisito): Búsqueda de obras y grilla de 18 columnas con botón de gestión habilitado en `En Certificación` y `CERTIFICADO`.
  * `HU-FIJ-235`: Auditoría de hijos y bitácoras de órdenes de compra.
* **Dependencias Transversales:**
  * Módulo `usuarios` para la verificación del permiso RBAC 450.
  * Repositorio documental Amazon S3 para almacenamiento de cartas y convenios en PDF (máx. 40 MB).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:**
  - [x] Especificación de componentes de las 5 pestañas y formularios con nomenclatura Java/.NET.
  - [x] Catálogo de reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019` incorporados.
  - [x] Diagramas Mermaid nativos validados con sintaxis poka-yoke.
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación.

* **DoD Funcional:**
  - [ ] Consola de 5 pestañas implementada en Angular 18+ con `MatTabs` y Reactive Forms.
  - [ ] Compuerta del estado `SUSCRITO` y validadores contables de `EMITIDO` verificados por QA.
  - [ ] Semáforo verde/rojo de saldo financiero verificado con escenarios de superávit y déficit.
  - [ ] Aislamiento SoD para el perfil de contratistas verificado en pruebas de integración.
