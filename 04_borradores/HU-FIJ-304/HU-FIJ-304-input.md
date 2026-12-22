---
id: "HU-FIJ-304"
title: "Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-VAL-04"
legacy_reference:
  route: "/valCoti/evidencias"
  permission_db_id: 115
  endpoint: "controllers/cf_cotizacion/C_validar_cotizacion.php::evidencias"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-304`  
> **Flujo Origen:** `FL-FIJ-RT-VALCOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-304` (✅ Entregado)
* **Título de la Historia:** Descarga de Evidencias en ZIP Remitidas por EECC desde Columna EVIDENCIA en Validar Cotización Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Red (`VALIDAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (17 perfiles TDP SSOT del módulo) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar desde la primera columna (`EVIDENCIA` en TO-BE, sin encabezado en AS-IS) de la grilla `VALIDAR COTIZACION` el botón de evidencia para **descargar en un archivo comprimido `.zip`** todos los archivos de sustento técnico-económico subidos por la Empresa Colaboradora (EECC), con validación controlada de disponibilidad en S3 (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar íntegramente los archivos remitidos por la EECC y contrastar su concordancia con los montos `MONTO MO` y `MONTO MAT` cotizados antes de aprobar, devolver o rechazar el expediente (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * Los 17 perfiles TDP autorizados en el módulo (0 perfiles EECC).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validar_cotizacion_red:write` (o `fija:admin:soporte` / `fija:sod_validar_cotizacion:audit`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`.
* **Comportamiento en Frontend (Angular 18+):** `btnVerEvidencia` se ubica en la Columna 1 (`EVIDENCIA`) de cada fila de `tblValidarCotizacionRed`; invoca al servicio documental mostrando `spnDescargaEvidencia` y dispara la descarga directa del archivo comprimido `.zip` o muestra `MSG-FIJ-078` ante ausencia excepcional.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencia-zip` protegido con `@PreAuthorize` (`custom:tipo_actor == 'TDP'`), empaqueta y transmite en `application/zip` los archivos subidos por la EECC desde el repositorio S3 verificando disponibilidad previa. Retorna HTTP `401` (`MSG-FIJ-841`), HTTP `403` (`MSG-FIJ-842`) y HTTP `404` controlado (`MSG-FIJ-078`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda cotización remitida por la EECC llega a `VALIDAR COTIZACION` respaldada por las evidencias cargadas en `REGISTRAR COTIZACION` (`HU-FIJ-300`). En **producción y en el modelo objetivo TO-BE**, al accionar la primera columna (`EVIDENCIA` en TO-BE, sin encabezado en AS-IS), el sistema **descarga en un archivo comprimido `.zip`** todos los archivos subidos por la contrata/EECC para que el Gestor TDP los audite antes de emitir un dictamen vinculante. *(Aclaración sobre pruebas en ambiente `dev`: el HTTP `404` observado en desarrollo ocurría únicamente porque ese ambiente no tiene archivos físicos guardados/replicados; en TO-BE se empaquetan los archivos desde S3 y se controla cualquier ausencia excepcional mediante `MSG-FIJ-078`).* (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP consulta y localiza el expediente pendiente en la grilla de 14 columnas de `VALIDAR COTIZACION` (`HU-FIJ-042`). (✅ Entregado)
* **Paso posterior en la operación:** Una vez descargado y revisado el paquete `.zip` de evidencias, el Gestor TDP permanece en la grilla sin perder filtros ni paginación y ejecuta el dictamen correspondiente (`HU-FIJ-305`, `HU-FIJ-306` o `HU-FIJ-307`). (✅ Entregado)
* **Premisas de Estado:** El expediente figura pendiente en `VALIDAR COTIZACION` con evidencias asociadas desde `HU-FIJ-300`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la grilla (`HU-FIJ-042`) y los 3 dictámenes resolutivos (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`).
  * La carga o modificación de archivos adjuntos (exclusivo de `REGISTRAR COTIZACION`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Primera Columna de Evidencias en `VALIDAR COTIZACION` | [Evidencia primera columna.png](assets/Evidencia%20primera%20columna.png) | Corrobora la presencia del botón de descarga documental `btnVerEvidencia` en la primera columna (sin encabezado en As-Is; renombrada `EVIDENCIA` en To-Be) sobre todas las filas pendientes de `VALIDAR COTIZACION` (ej. `25-1112420249`, `25-1365196657`). |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`btn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerEvidencia` | Botón de Fila (Col. `EVIDENCIA`) | Sí | Acción de descarga documental en la primera columna de la grilla (`onClick`). | Consulta disponibilidad en S3, muestra `spnDescargaEvidencia` y descarga en un archivo comprimido **`.zip`** los archivos subidos por la EECC sin alterar el estado del expediente. | ✅ Entregado |
| `spnDescargaEvidencia` | Spinner de Carga | No | Indicador de descarga en progreso sobre la fila accionada. | Previene clics duplicados mientras responde el servicio documental. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa falta de disponibilidad del archivo o error de acceso. | Despliega `MSG-FIJ-841`, `MSG-FIJ-842` o `MSG-FIJ-078`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Acceso Documental Exclusivo TDP | Solo usuarios con `custom:tipo_actor == "TDP"` y scope válido pueden descargar evidencias desde la bandeja de validación. | Seguridad / Bloqueante |
| `RN-VAL-04` | Descarga en `.zip` desde Columna `EVIDENCIA` y Control de Disponibilidad | Expone el botón documental bajo la columna `EVIDENCIA` (TO-BE), empaquetando y descargando en `.zip` los archivos subidos por la EECC desde S3 y emitiendo `MSG-FIJ-078` si excepcionalmente no se encuentran disponibles (sin página `404` sin manejo). | Integridad / Negocio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Error Documental:**
  * `MSG-FIJ-841`: `"Su sesión ha expirado, ingrese nuevamente!!"`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."`
  * `MSG-FIJ-078`: `"El archivo de evidencia de cotización no se encuentra disponible en el servidor."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de columna.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnVerEvidencia` (`spnDescargaEvidencia`, `tstNotificacionAlerta`):**
  * *Función Operativa:* Permite al Gestor TDP descargar en un archivo comprimido `.zip` todos los documentos técnico-económicos subidos por la EECC directamente desde la Columna 1 (`EVIDENCIA`) de `tblValidarCotizacionRed`.
  * *Evento / Acción Disparadora:* `onClick` valida autorización TDP y disponibilidad en S3, iniciando la descarga directa del paquete `application/zip`.
  * *Validación y Reglas Asociadas:* Bloquea acceso EECC (`MSG-FIJ-842`) y controla ausencia excepcional de binarios (`MSG-FIJ-078`).
  * *Feedback Visual al Usuario:* Spinner breve en la fila accionada, descarga directa del `.zip` y conservación intacta de la pantalla principal.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Botón documental visible en la Columna 1 (`EVIDENCIA`) con tooltip descriptivo de descarga de evidencias `.zip`.
* **Manejo de Estado Reactivo:** Servicio HTTP con descarga streaming `application/zip` y manejo estructurado de ausencia (`MSG-FIJ-078`) hacia `tstNotificacionAlerta` sin provocar navegación rota del navegador.
* **Flujo de Interacción:** El Gestor TDP pulsa `btnVerEvidencia`, descarga y revisa los archivos contenidos en el `.zip`, verifica la concordancia con `MONTO MO` y `MONTO MAT`, y continúa hacia el dictamen en `ACCIONES`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-304 @smoke @happy_path
Escenario: Descarga exitosa en archivo ZIP de evidencias desde la columna EVIDENCIA
  Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION" cuyas evidencias existen en S3
  Cuando pulsa "btnVerEvidencia" en la columna "EVIDENCIA"
  Entonces el sistema valida la disponibilidad y descarga un archivo comprimido ".zip" con los archivos subidos por la EECC sin alterar los filtros activos ni el estado del ItemPlan.

@HU-FIJ-304 @negative @validation
Escenario: Notificación controlada cuando no existen archivos de evidencia disponibles en el repositorio
  Dado que un expediente carece de archivos físicos disponibles en el repositorio documental S3
  Cuando el Gestor TDP acciona "btnVerEvidencia"
  Entonces el sistema evita una página 404 sin manejo y despliega "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

@HU-FIJ-304 @negative @business_rule
Escenario: Bloqueo de descarga documental para perfil EECC
  Dado que un usuario con "custom:tipo_actor" igual a "EECC" intenta consumir el endpoint de evidencias de validación
  Cuando el servidor evalúa el token OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842".

@HU-FIJ-304 @alternative @cancel
Escenario: Preservación de filtros y paginación tras descargar o cancelar la descarga local del paquete ZIP
  Dado que el Gestor TDP aplicó filtros en "VALIDAR COTIZACION" y accionó "btnVerEvidencia"
  Cuando completa o cancela el guardado local del archivo ".zip" en el navegador
  Entonces la grilla conserva intactos los filtros, página y expediente seleccionado en estado pendiente.
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`btn`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-304` en estado `Draft`.
