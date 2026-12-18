---
id: "HU-FIJ-304"
title: "Revisión y Descarga de Evidencia Adjunta Remitida por EECC en Validar Cotización Red"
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
status: "Draft"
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
* **Título de la Historia:** Revisión y Descarga de Evidencia Adjunta Remitida por EECC en Validar Cotización Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Red (`VALIDAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (17 perfiles TDP SSOT del módulo) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar desde la primera columna (`EVIDENCIA` en TO-BE) de la grilla `VALIDAR COTIZACION` el botón de archivo de evidencia para abrir o descargar de forma segura el sustento técnico-económico cargado por la Empresa Colaboradora (EECC), validando su existencia en el repositorio documental sin exponer páginas de error `404` sin manejo (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar la concordancia entre las partidas/metrados documentados y los montos `MONTO MO` / `MONTO MAT` cotizados antes de aprobar, devolver o rechazar el expediente (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * Los 17 perfiles TDP autorizados en el módulo (0 perfiles EECC).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validar_cotizacion_red:write` (o `fija:admin:soporte` / `fija:sod_validar_cotizacion:audit`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`.
* **Comportamiento en Frontend (Angular 18+):** `btnVerEvidencia` se ubica en la Columna 1 (`EVIDENCIA`) de cada fila de `tblValidarCotizacionRed`; invoca al servicio documental mostrando `spnDescargaEvidencia` y abre/descarga el archivo validado o muestra `MSG-FIJ-078` ante ausencia.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-red/validacion/{itemplan}/evidencia` protegido con `@PreAuthorize` (`custom:tipo_actor == 'TDP'`), verifica existencia en repositorio S3 y entrega URL prefirmada o stream binario seguro. Retorna HTTP `401` (`MSG-FIJ-841`), HTTP `403` (`MSG-FIJ-842`) y HTTP `404` controlado (`MSG-FIJ-078`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda cotización remitida por la EECC llega a `VALIDAR COTIZACION` respaldada por un archivo de evidencia cargado en `REGISTRAR COTIZACIÓN` (`HU-FIJ-300`). El Gestor TDP necesita inspeccionar dicho archivo desde la primera columna (`EVIDENCIA` en TO-BE) antes de emitir un dictamen vinculante. (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP consulta y localiza el expediente pendiente en la grilla de 14 columnas de `VALIDAR COTIZACION` (`HU-FIJ-042`). (✅ Entregado)
* **Paso posterior en la operación:** Una vez revisado el archivo de evidencia, el Gestor TDP permanece en la grilla sin perder filtros y ejecuta el dictamen correspondiente (`HU-FIJ-305`, `HU-FIJ-306` o `HU-FIJ-307`). (✅ Entregado)
* **Premisas de Estado:** El expediente figura pendiente en `VALIDAR COTIZACION` con archivo de evidencia asociado desde `HU-FIJ-300`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la grilla (`HU-FIJ-042`) y los 3 dictámenes resolutivos (`HU-FIJ-305`, `HU-FIJ-306`, `HU-FIJ-307`).
  * La carga o modificación de archivos adjuntos (exclusivo de `REGISTRAR COTIZACIÓN`). (✅ Entregado)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`btn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerEvidencia` | Botón de Fila (Col. `EVIDENCIA`) | Sí | Botón de archivo/documento en la primera columna de la grilla (`onClick`). | Consulta disponibilidad del binario en S3, muestra `spnDescargaEvidencia` y abre/descarga el sustento documental (PDF, imagen, ZIP/Excel) sin alterar el estado del expediente. | ✅ Entregado |
| `spnDescargaEvidencia` | Spinner de Carga | No | Indicador de descarga en progreso sobre la fila accionada. | Previene clics duplicados mientras responde el servicio documental. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa falta de disponibilidad del archivo o error de acceso. | Despliega `MSG-FIJ-841`, `MSG-FIJ-842` o `MSG-FIJ-078`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Acceso Documental Exclusivo TDP | Solo usuarios con `custom:tipo_actor == "TDP"` y scope válido pueden descargar evidencias desde la bandeja de validación. | Seguridad / Bloqueante |
| `RN-VAL-04` | Revisión Previa Segura de Evidencias (Sin `404` No Controlado) | Expone el botón documental bajo la columna `EVIDENCIA` (TO-BE), verificando existencia en S3 antes de entregar el archivo y emitiendo `MSG-FIJ-078` si no se encuentra disponible. | Integridad / Negocio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Error Documental:**
  * `MSG-FIJ-841`: `"Su sesión ha expirado, ingrese nuevamente!!"`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."`
  * `MSG-FIJ-078`: `"El archivo de evidencia de cotización no se encuentra disponible en el servidor."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnVerEvidencia` (`spnDescargaEvidencia`, `tstNotificacionAlerta`):**
  * *Función Operativa:* Permite al Gestor TDP auditar el documento técnico-económico enviado por la EECC directamente desde la Columna 1 (`EVIDENCIA`) de `tblValidarCotizacionRed`.
  * *Evento / Acción Disparadora:* `onClick` valida autorización TDP y existencia en S3, iniciando descarga o visor en nueva pestaña.
  * *Validación y Reglas Asociadas:* Bloquea acceso EECC (`MSG-FIJ-842`) y controla ausencia del binario (`MSG-FIJ-078`).
  * *Feedback Visual al Usuario:* Spinner breve en la acción y conservación intacta de la pantalla principal.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Botón documental visible en la Columna 1 (`EVIDENCIA`) con tooltip descriptivo del nombre del archivo.
* **Manejo de Estado Reactivo:** Servicio HTTP con manejo estructurado de `404` hacia `tstNotificacionAlerta` sin provocar navegación rota del navegador.
* **Flujo de Interacción:** El Gestor TDP pulsa `btnVerEvidencia`, examina el archivo adjunto, verifica la concordancia con `MONTO MO` y `MONTO MAT`, y continúa hacia el dictamen en `ACCIONES`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-304 @smoke @happy_path
Escenario: Apertura exitosa del archivo de evidencia desde la columna EVIDENCIA
  Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION" cuyo archivo adjunto existe en S3
  Cuando pulsa "btnVerEvidencia" en la columna "EVIDENCIA"
  Entonces el sistema valida la existencia del binario y entrega el archivo de evidencia al navegador sin alterar los filtros activos ni el estado del ItemPlan.

@HU-FIJ-304 @negative @validation
Escenario: Notificación controlada cuando el archivo de evidencia no existe físicamente en el repositorio
  Dado que un expediente carece de archivo físico disponible en el repositorio documental S3
  Cuando el Gestor TDP acciona "btnVerEvidencia"
  Entonces el sistema evita una página 404 sin manejo y despliega "MSG-FIJ-078": "El archivo de evidencia de cotización no se encuentra disponible en el servidor."

@HU-FIJ-304 @negative @business_rule
Escenario: Bloqueo de descarga documental para perfil EECC
  Dado que un usuario con "custom:tipo_actor" igual a "EECC" intenta consumir el endpoint de evidencias de validación
  Cuando el servidor evalúa el token OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842".

@HU-FIJ-304 @alternative @cancel
Escenario: Cierre de la pestaña de visualización documental preservando la bandeja de validación
  Dado que el Gestor TDP abrió la evidencia en una pestaña auxiliar del navegador
  Cuando cierra dicha pestaña y retorna a "VALIDAR COTIZACION"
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
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`btn`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-304` en estado `Draft`.
