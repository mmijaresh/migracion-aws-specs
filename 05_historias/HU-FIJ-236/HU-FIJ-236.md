---
id: HU-FIJ-236
title: "Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-234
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
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatTabs / Angular Signals / Leaflet)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  storage: "Amazon S3 (Documental)"
last_updated: 2026-10-20
---

# HU-FIJ-236 — Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico)

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`) con permiso RBAC 450.
* **Quiero:** Acceder a la consola especializada `/getGestionObraPublica` desde el ícono de edificios en obras en estado "En Certificación" o "Certificado", para administrar en cinco pestañas secuenciales la actualización de carta oficial, registro histórico de cotizaciones, tramitación de respuestas con compuerta de convenio "SUSCRITO", carga de datos de comprobantes contables con selector "SOLICITADO / EMITIDO" y visualización del balance económico final con semáforo de saldo verde/rojo.
* **Para:** Asegurar el estricto cumplimiento administrativo y tributario de los convenios de infraestructura celebrados con entidades públicas, garantizando que ninguna obra sea certificada ni liquidada sin el respaldo formal de comprobantes válidos y conciliación de costos de mano de obra y materiales.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANIMADRECON` ([consulta_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md)), Capacidad 3: Sub-Módulo de Gestión de Obra Pública.
* **Dentro del Alcance:**
  * Acceso condicionado al permiso DB 450 (`fija:gestion_ip_madre:write`) y a estados `En Certificación` o `Certificado`.
  * **Pestaña 1 (INFORMACIÓN):** Datos maestros, geolocalización satelital y actualización de carta oficial PDF (máx. 40 MB).
  * **Pestaña 2 (COTIZACIÓN):** Historial de cotizaciones, formulario con costos base (Diseño, Licencia, MO, Materiales) y carga de carta cotización PDF.
  * **Pestaña 3 (RESPUESTA DE COTIZACIÓN):** Historial de respuestas y formulario con selector de convenio y estado de gestión (`EN GESTIÓN`, `SUSCRITO`, `OBSERVADO`).
  * **Compuerta Operativa (`RN-FIJ-017`):** Activación de la Pestaña 4 exclusivamente si el estado de gestión es `SUSCRITO` (`MSG-FIJ-698`).
  * **Pestaña 4 (DATOS DE FACTURA):** Selector `SOLICITADO / EMITIDO` (`RN-FIJ-018`); si es `EMITIDO`, validación estricta de comprobante fiscal, base imponible, IGV, detracción y depósito.
  * **Pestaña 5 (EVALUACIÓN ECONÓMICA):** Tablero analítico de balance de materiales, mano de obra y semáforo visual de saldo verde (superávit/conformidad) o rojo (déficit).
* **Fuera del Alcance:**
  * Búsqueda inicial de la grilla de consulta (cubierto en `HU-FIJ-234`).
  * Cancelación y auditoría de modales de hijos y OC (cubierto en `HU-FIJ-235`).
  * Procesamiento bancario directo de pagos de detracciones.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Todo acceso a `/getGestionObraPublica` exige sesión activa y scope `fija:gestion_ip_madre:write` (Permiso 450). Si carece del permiso, emite `MSG-FIJ-692` y redirige a la consulta. | Seguridad | `MSG-FIJ-691` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda actualización de cotización, convenio o comprobante de factura genera registro inmutable en auditoría con `user_id`, fecha, hora y delta de campos. | Auditoría | — |
| `RN-FIJ-001` | Control de Acceso RBAC y Segregación SoD | La Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) carece del permiso 450 y tiene prohibido acceder a Gestión de Obra Pública. | Gobernanza / SoD | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Los documentos PDF de cotización, respuesta y actas se versionan en Amazon S3 sin sobreescritura física. | Trazabilidad | — |
| `RN-FIJ-017` | Compuertas Secuenciales en Gestión de Obra Pública | La Pestaña 4 (`DATOS DE FACTURA`) permanece inactiva y bloqueada hasta que la Respuesta de Cotización en la Pestaña 3 se registre formalmente con estado **`SUSCRITO`**. | Compuerta Operativa | `MSG-FIJ-698` |
| `RN-FIJ-018` | Condicionamiento de Campos Contables por Estado de Factura | Si `cboEstadoFactura` es `SOLICITADO`, los campos numéricos y de comprobante se bloquean; si es `EMITIDO`, se exige obligatoriamente factura, base imponible, IGV, detracción y depósito. | Integridad Contable | — |
| `RN-FIJ-019` | Integridad Documental de Archivos en 40 MB | Todo archivo PDF adjuntado en cartas oficiales, cotizaciones o respuestas no debe superar el límite estricto de **40 MB**. | Control Documental | `MSG-FIJ-699` |

### Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-698`: *"La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO."*
* `MSG-FIJ-699`: *"El archivo adjunto excede el límite máximo permitido de 40 MB."*

---

## 3. Especificación Técnica

### 3.1 Seguridad, Roles y Scopes JWT
* **Scope Requerido:** `fija:gestion_ip_madre:write` (Permiso DB Base 450).
* **Perfiles Autorizados:** `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID 130), `TERRITORIO_INGENIERIA_GESTOR` (ID 145), `TERRITORIO_INGENIERIA_SOPORTE` (ID 126), `DESPLIEGUE_SOPORTE` (ID 106), `TI_SOPORTE` (ID 149).
* **Perfil Prohibido:** `TERRITORIO_INGENIERIA_CONTRATAS` (ID 127).

### 3.2 Contratos de Servicio OpenAPI (Spring Boot 3 / Java 21)

#### A. Obtener Estado Consolidado de Gestión
* **Endpoint:** `GET /api/v1/obras-publicas/gestion/{id}`
* **PreAuthorize:** `hasAuthority('fija:gestion_ip_madre:write')`
* **Response 200 OK:**
```json
{
  "itemplanMadre": "M-26-08-067",
  "estado": "En Certificación",
  "informacionGeneral": {
    "cui": "2498112",
    "pep": "P-26-00123-01",
    "eecc": "COBRA PERU S.A.",
    "monto": 145800.50,
    "coordenadas": { "lat": -12.0968, "lng": -77.0354 }
  },
  "cotizacion": {
    "costoDiseno": 12500.00,
    "costoLicencia": 3200.00,
    "costoManoObra": 68000.00,
    "costoMateriales": 62100.50,
    "costoTotal": 145800.50
  },
  "respuestaCotizacion": {
    "numeroCartaCotizacion": "COT-2026-0451",
    "numeroCartaRespuesta": "OF-MSI-2026-088",
    "convenio": true,
    "estadoGestion": "SUSCRITO",
    "fechaEnvio": "2026-04-02"
  },
  "datosFacturaHabilitado": true,
  "balanceEconomico": {
    "costoTotalMat": 62100.50,
    "costoTotalMo": 68000.00,
    "costoTotalObra": 145800.50,
    "montoFacturado": 145800.50,
    "saldo": 0.00,
    "estadoSaldo": "CONFORME_VERDE"
  }
}
```

#### B. Actualizar Respuesta de Cotización (Compuerta SUSCRITO)
* **Endpoint:** `PUT /api/v1/obras-publicas/gestion/{id}/respuesta-cotizacion`
* **Request Body:**
```json
{
  "idCotizacion": 5,
  "numeroCartaRespuesta": "OF-MSI-2026-088",
  "convenio": true,
  "estadoGestion": "SUSCRITO",
  "s3FileKey": "obras_publicas/cartas_respuestas/OF-MSI-2026-088.pdf"
}
```
* **Response 200 OK:**
```json
{
  "itemplanMadre": "M-26-08-067",
  "estadoGestion": "SUSCRITO",
  "pestañaFacturaHabilitada": true,
  "message": "Respuesta de cotización actualizada exitosamente."
}
```

#### C. Registrar Datos de Factura Contable (`RN-FIJ-018`)
* **Endpoint:** `PUT /api/v1/obras-publicas/gestion/{id}/factura`
* **Request Body:**
```json
{
  "estadoFactura": "EMITIDO",
  "numeroFactura": "F001-00045231",
  "cpSinIgv": 123559.75,
  "montoIgv": 22240.75,
  "cpConIgv": 145800.50,
  "importeTotal": 145800.50,
  "modalidadDetraccionDeposito": "DETRACCION",
  "montoDetraccion": 17496.06,
  "montoDeposito": 128304.44,
  "aplicaDetraccion": true
}
```
* **Response 200 OK:** Retorna balance actualizado con semáforo recalculado.

---

## 4. Criterios de Aceptación (BDD Gherkin)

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

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Consistencia Contable:** Verificación matemática estricta de base imponible + IGV = monto con IGV antes de persistir en base de datos.
* **Seguridad y SoD:** Bloqueo absoluto de acceso para contratistas en Gateway y método backend.
* **Integridad Documental:** Validación de límite de 40 MB en S3 Multipart Upload (`RN-FIJ-019`).
* **Usabilidad:** Reactividad de pestañas e indicadores de balance sin recargas de página completa (< 100 ms).

### 5.2 Definition of Ready (DoR)
- [x] Flujo de negocio homologado en `02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md`.
- [x] Reglas de negocio identificadas y catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`).
- [x] Contratos REST OpenAPI y DTOs definidos sin endpoints legacy `php`.
- [x] Criterios BDD Gherkin estructurados en escenarios positivos, negativos y de segregación.

### 5.3 Definition of Done (DoD)
- [ ] Interfaz de 5 pestañas implementada en Angular 18+ con `MatTabs` y Reactive Forms.
- [ ] Compuerta operativa del estado `SUSCRITO` y validadores contables de `EMITIDO` verificados en QA.
- [ ] Endpoints Spring Boot 3 probados con cobertura de pruebas unitarias $\ge 85\%$.
- [ ] Carga documental en Amazon S3 probada con archivos de hasta 40 MB.
- [ ] Aprobación de QA y Product Owner en entorno Staging.
