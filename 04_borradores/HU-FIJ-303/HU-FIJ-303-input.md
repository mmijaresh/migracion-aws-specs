---
id: "HU-FIJ-303"
title: "Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "/reCoti"
  permission_db_id: 114
  endpoint: "controllers/cf_cotizacion/C_registrar_cotizacion.php::getHistorico"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-303`  
> **Flujo Origen:** `FL-FIJ-RT-RECOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-303` (✅ Entregado)
* **Título de la Historia:** Auditoría Cronológica en Modal Historial de Acciones (4 Columnas) de Registrar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Registro Cotización Red (`REGISTRAR COTIZACIÓN`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (14 perfiles SSOT del módulo) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir desde el botón de ojo de la columna `HISTORIAL` de `REGISTRAR COTIZACIÓN` el modal de solo lectura titulado **`Historial de acciones`** con control de cierre `X` y sus **4 columnas exactas** (`FECHA` en formato `dd/mm/aaaa hh:mm:ss AM/PM`, `USUARIO`, `ACCIÓN` y `COMENTARIO`), homologado con `Consulta Cotización Red` e incorporando el nuevo evento TO-BE **`COTIZADO`** al guardar la cotización (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar directamente desde la consola de registro la secuencia completa de derivaciones (`ENVIO A EECC`), actualizaciones (`ACTUALIZACIÓN DE MONTO`), guardados (`COTIZADO` en TO-BE), envíos (`ENVIO DE COTIZACION`) y motivos de devolución registrados sobre el ItemPlan (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP — 14 perfiles):** `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (acotado a ItemPlan de su propia empresa).
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:registro_cotizacion_red:write` (o `fija:admin:soporte`) para TDP y `fija:eecc_registro_cotizacion_red:write` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` y `custom:eecc_id` (validado en servidor para usuarios EECC).
* **Comportamiento en Frontend (Angular 18+):** `btnVerHistorial` visible en todas las filas y etapas de `tblRegistroCotizacionRed`; abre `mdlHistorialAcciones` en modo solo lectura con botón de cierre `X`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-red/{itemplan}/historial` compartido/homologado con `Consulta Cotización Red`, protegido con `@PreAuthorize` y validación ABAC `custom:eecc_id`. Retorna HTTP `401` (`MSG-GLO-001`) y HTTP `403` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante el ciclo de 4 etapas de `REGISTRAR COTIZACIÓN`, ambos perfiles necesitan verificar cuándo fue derivado el ItemPlan a la contrata (`ENVIO A EECC`), si existieron actualizaciones o devoluciones previas y cuándo se envió a revisión (`ENVIO DE COTIZACION`). Este modal comparte la misma estructura de 4 columnas que `Consulta Cotización Red` y refleja además el evento TO-BE **`COTIZADO`** generado al pulsar `Guardar` en `HU-FIJ-300`. (✅ Entregado)
* **Paso previo en la operación:** El usuario visualiza el ItemPlan dentro de la grilla de 16 columnas de `REGISTRAR COTIZACIÓN` (`HU-FIJ-040`). (✅ Entregado)
* **Paso posterior en la operación:** Tras revisar la bitácora, el operador cierra `mdlHistorialAcciones` mediante `X` y retorna a la grilla sin alterar filtros, paginación ni el estado del ItemPlan. (✅ Entregado)
* **Premisas de Estado:** Disponible en las 4 etapas del módulo para todo usuario autorizado sobre el ItemPlan. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la grilla de 16 columnas (`HU-FIJ-040`).
  * Las mutaciones de registro (`HU-FIJ-300`), derivación (`HU-FIJ-301`) o envío a validación (`HU-FIJ-302`). (✅ Entregado)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnVerHistorial` | Botón de Ojo (Col. `HISTORIAL`) | Sí | Disponible en todas las filas y etapas (`onClick`). | Solicita la bitácora del ItemPlan y abre `mdlHistorialAcciones`. | ✅ Entregado |
| `mdlHistorialAcciones` | Ventana Modal Solo Lectura | Sí | Título literal **`Historial de acciones`**. | Bloquea backdrop mientras se consulta; al cerrar conserva los filtros activos de `HU-FIJ-040`. | ✅ Entregado |
| `btnCerrarHistorial` | Botón de Cierre | Sí | Control literal **`X`** (`onClick`). | Cierra `mdlHistorialAcciones` sin persistir cambios. | ✅ Entregado |
| `tblHistorialAcciones` | Grilla Interna (4 Col.) | Sí | Despliega los movimientos cronológicos del ItemPlan. | Exactamente **4 columnas** en orden: `FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`. | ✅ Entregado |
| `lblHistFecha` | Celda Fecha/Hora | Sí | Columna `FECHA`: formato `dd/mm/aaaa hh:mm:ss AM/PM`. | Ordenamiento cronológico descendente (evento más reciente primero). | ✅ Entregado |
| `lblHistUsuario` | Celda Solo Lectura | Sí | Columna `USUARIO`: nombre completo del actor (Gestor TDP o EECC). | Solo lectura; refleja exactamente al autor de cada acción. | ✅ Entregado |
| `lblHistAccion` | Celda Solo Lectura | Sí | Columna `ACCIÓN`: `ENVIO A EECC`, `ACTUALIZACIÓN DE MONTO`, `COTIZADO` (TO-BE), `ENVIO DE COTIZACION`, devoluciones previas. | Solo lectura. | ✅ Entregado |
| `lblHistComentario` | Celda Texto Descriptivo | No | Columna `COMENTARIO`: `"Se cambio de cotizacion a EECC"`, `"Actualizacion de monto MO/MAT y duracion"`, `"Se envio la cotizacion para revision"`, motivos de devolución. | Solo lectura con soporte multilínea. | ✅ Entregado |
| `spnCargaHistorial` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y aviso ante error de consulta (`MSG-FIJ-076`). | Mantiene operativa la grilla principal si falla la petición. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC y Aislamiento EECC | Exige token válido con scope del módulo; para usuarios EECC verifica `custom:eecc_id` sobre el ItemPlan consultado. | Seguridad / ABAC |
| `RN-GLO-002` | Bitácora Inmutable Homologada (Incluye `COTIZADO` TO-BE) | Expone de forma inmutable y solo lectura todos los eventos del ciclo (incluyendo `ENVIO A EECC`, `COTIZADO` al guardar en Etapa 3 y `ENVIO DE COTIZACION` al enviar en Etapa 4), coincidiendo con `Consulta Cotización Red`. | Auditoría / TO-BE |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Error:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
  * `MSG-FIJ-076`: `"No se pudo obtener el historial."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlHistorialAcciones` y `tblHistorialAcciones` (`btnVerHistorial`, `btnCerrarHistorial`):**
  * *Función Operativa:* Despliega en un diálogo modal de solo lectura las 4 columnas exactas (`FECHA`, `USUARIO`, `ACCIÓN`, `COMENTARIO`) homologadas con `Consulta Cotización Red`.
  * *Evento / Acción Disparadora:* `onClick` en `btnVerHistorial` (ícono de ojo en la columna `HISTORIAL`) abre el modal; `onClick` en `btnCerrarHistorial` (`X`) lo cierra.
  * *Validación y Reglas Asociadas:* Valida pertenencia `custom:eecc_id` en sesiones EECC; muestra `MSG-FIJ-076` ante fallo de red sin cerrar la consola principal.
  * *Feedback Visual al Usuario:* Spinner `spnCargaHistorial` y tabla limpia de 4 columnas con el movimiento más reciente en la primera fila.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal reutilizable (`MatDialog`) compartido con `HU-FIJ-299` para garantizar uniformidad exacta entre `REGISTRAR COTIZACIÓN` y `BANDEJA CONSULTA COTIZACION DE RED`.
* **Manejo de Estado Reactivo:** Señales Angular Signals para estado de carga y listado inmutable de eventos sin afectar los filtros activos de `HU-FIJ-040`.
* **Flujo de Interacción:** El operador pulsa el botón de ojo en cualquier fila, audita `FECHA`, `USUARIO`, `ACCIÓN` y `COMENTARIO` (verificando eventos `ENVIO A EECC`, `COTIZADO` y `ENVIO DE COTIZACION`), y cierra el modal con `X`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-303 @smoke @happy_path
Escenario: Visualización exitosa del modal Historial de acciones con sus 4 columnas homologadas
  Dado que un Gestor TDP o usuario EECC visualiza un ItemPlan en "REGISTRAR COTIZACIÓN"
  Cuando pulsa el botón de ojo ("btnVerHistorial") en la columna "HISTORIAL"
  Entonces se abre "mdlHistorialAcciones" titulado "Historial de acciones" con botón de cierre "X"
  Y despliega "tblHistorialAcciones" con las 4 columnas exactas ("FECHA", "USUARIO", "ACCIÓN", "COMENTARIO")
  Y muestra los eventos "ENVIO A EECC", "COTIZADO" (TO-BE) y "ENVIO DE COTIZACION" en formato "dd/mm/aaaa hh:mm:ss AM/PM".

@HU-FIJ-303 @negative @validation
Escenario: Notificación controlada ante error de comunicación al recuperar el historial
  Dado que ocurre un error técnico al consultar la bitácora del ItemPlan
  Cuando el usuario pulsa "btnVerHistorial"
  Entonces el sistema notifica "MSG-FIJ-076": "No se pudo obtener el historial." sin bloquear la grilla principal.

@HU-FIJ-303 @negative @business_rule
Escenario: Bloqueo de consulta de historial de un ItemPlan asignado a otra Empresa Colaboradora
  Dado que un usuario EECC intenta consultar el historial de un ItemPlan perteneciente a otra contrata
  Cuando el servidor evalúa el claim "custom:eecc_id"
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-303 @alternative @cancel
Escenario: Cierre del modal Historial de acciones preservando la grilla de registro
  Dado que el usuario tiene abierto "mdlHistorialAcciones"
  Cuando pulsa el control "X" ("btnCerrarHistorial")
  Entonces el modal se cierra sin ejecutar cambios en servidor y mantiene intactos los filtros activos de la grilla.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `tbl`, `mdl`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-303` en estado `Draft`.
