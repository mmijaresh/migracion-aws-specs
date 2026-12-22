---
id: "HU-FIJ-043"
title: "Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-020"
legacy_reference:
  route: "/getValidarCotizacionPex"
  permission_db_id: 420
  endpoint: "controllers/cf_cotizacion_smart/C_validar_cotizacion_pex.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-043`  
> **Flujo Origen:** `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-043` (✅ Entregado)
* **Título de la Historia:** Bandeja Directa Exclusiva TDP de Validación Mayorista (Sin Filtros Superiores, 15 Columnas con DURACIÓN) y Acciones Heredadas (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Mayorista (`VALIDAR COTIZACIÓN MAYORISTA`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder de forma exclusiva como Gestor TDP a `VALIDAR COTIZACIÓN MAYORISTA`, cargar directamente la grilla de 15 columnas **sin panel superior de filtros** listando todas las obras pendientes del proyecto **`MAYORISTA`** (subproyectos `HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`, incorporando la columna `DURACION` / `DURACIÓN` y los encabezados TO-BE **`EVIDENCIA`** y **`ACCIONES`**), operar el buscador `"Buscar registros..."`, selector **`15 Registros`**, impresión, pantalla completa y descarga, descargar en `.zip` las evidencias adjuntas y ejecutar las acciones heredadas de devolución (rollback a `REGISTRAR COTIZACION`) y rechazo con mensajes estandarizados incluyendo el código `ITEM PLAN` (✅ Entregado)
* **Valor / Beneficio (Para):** Centralizar de forma dedicada y expedita todas las cotizaciones de obras del proyecto `MAYORISTA` con segregación exclusiva TDP, manteniendo coherencia de interfaz y trazabilidad unificada de `FECHA ENVIO` y `USUARIO ENVIO` respecto a `Validar Cotización Red` y `Consulta Cotización Red` (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP, 7 perfiles):**
  * `MAYORISTA_GESTOR` (Operador Principal), `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Exclusión Mandatoria:** Las Empresas Colaboradoras (EECC) **no tienen acceso** a este módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:validar_cotizacion_mayorista:write` (o `fija:admin:soporte`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida por `PermissionGuard` y `*hasPermission="['fija:validar_cotizacion_mayorista:write', 'fija:admin:soporte']"`. Al montar la vista carga directamente `tblValidarCotizacionMayorista` sin renderizar panel superior de filtros ni botón `BUSCAR`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-mayorista/validacion`, `GET /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/evidencia-zip`, `POST .../devolver` y `POST .../rechazar` protegidos con `@PreAuthorize` validando `custom:tipo_actor == 'TDP'` y enrutamiento exclusivo `PROYECTO == "MAYORISTA"`. Retorna HTTP `401` (`MSG-FIJ-841`) y HTTP `403` (`MSG-FIJ-842`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Todas las obras pertenecientes al proyecto **`MAYORISTA`** (subproyectos `HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`) remitidas desde `REGISTRAR COTIZACION` (`HU-FIJ-302`) viajan automáticamente a **`VALIDAR COTIZACIÓN MAYORISTA`** en lugar de `Validar Cotización Red`. Se diferencia de `/valCoti` por la **ausencia de panel superior de filtros**, la presencia de la columna **`DURACION`** (15 columnas) y el comportamiento del botón de aprobación (`HU-FIJ-308`). **Brecha AS-IS vs. Requerimiento Mandatorio TO-BE en Devolución y Rechazo:** en el AS-IS de `/getValidarCotizacionPex` (corroborado en `Devolver.png` y `Rechazar.png`), ambas acciones muestran únicamente un diálogo de confirmación simple sin campo de comentario (`"Esta seguro de Devolver la Cotizacion?"` con botón erróneo `"Si, rechazar!"` y `"Esta seguro de Cancelar la Cotizacion?"` con `"Si, rechazar!"`). En el **TO-BE**, ambos flujos **deben homologarse obligatoriamente con `Validar Cotización Red` (`HU-FIJ-306` y `HU-FIJ-307`)**, exigiendo registrar un **comentario/motivo obligatorio** tanto en la devolución (`Motivo de devolución`, botón **`Sí, devolver!`**) como en el rechazo (`Motivo de rechazo`, botón **`Sí, rechazar!`**), quedando asentados en `Historial de acciones` y con mensajes finales estandarizados incluyendo el código `ITEM PLAN`. (✅ Entregado)
* **Paso previo en la operación:** La EECC envió formalmente desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) una cotización perteneciente a un subproyecto de `PROYECTO = MAYORISTA`. (✅ Entregado)
* **Paso posterior en la operación:** Desde la columna `ACCIONES`, el Gestor TDP puede devolver el expediente a `REGISTRAR COTIZACIÓN` (rollback), rechazarlo (retiro definitivo y registro en `Consulta Cotización Red`), o abrir el modal `APROBAR COTIZACIÓN` para asociar directamente los datos presupuestales CAPEX u OPEX (`HU-FIJ-308`). (✅ Entregado)
* **Premisas de Estado:**
  * Solo ingresan obras de `PROYECTO = MAYORISTA` en `ESTADO PLAN = Pre Registro` pendientes de validación.
  * `FECHA ENVIO` y `USUARIO ENVIO` deben coincidir exactamente con `Historial de acciones` y `Consulta Cotización Red`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El flujo del modal `APROBAR COTIZACIÓN` en sus modos CAPEX (`PEP 2`/`GRAFO` + `LISTA DE PEPS`) y OPEX (`LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL` + `LISTA DE COMBINATORIAS` con autocompletado), cubierto de forma nuclear en `HU-FIJ-308`.
  * Obras de proyectos distintos a `MAYORISTA` (gestionadas en `Validar Cotización Red` — `HU-FIJ-042`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Grilla Principal Directa (`MAYORISTA`) | [Grilla principal.png](assets/Grilla%20principal.png) | Corrobora título `VALIDAR COTIZACIÓN MAYORISTA`, ausencia total de panel superior de filtros, buscador `"Buscar registros..."`, selector `15 Registros`, 3 utilitarios (Imprimir, Pantalla Completa, Descarga), las 15 columnas exactas (confirmando ausencia de encabezado en Col. 1 y Col. 15 en As-Is, literales `ITEM PLAN`, `DURACION`, `SUB PROYECTO`, `FECHA ENVIO.`, `USUARIO ENVIO.`), exclusividad de `PROYECTO = MAYORISTA` con subproyectos `HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`, formato monetario con `,` y 2 decimales `.` (ej. `20,089.00` + `11,195.00` = `31,284.00`) y 3 acciones operativas por fila. |
| Modal Devolución As-Is (Brecha sin Comentario) | [Devolver.png](assets/Devolver.png) | Evidencia que en As-Is el botón Devolver abre solo un diálogo simple `"Esta seguro de Devolver la Cotizacion?"` / `"Recuerde que luego tendra que esperar una nueva cotizacion!"` con botones `"Si, rechazar!"` (etiqueta errónea) y `"Cancel"`, **sin campo de comentario** — motivando la homologación TO-BE con `Validar Cotización Red` (`Motivo de devolución` obligatorio y botón `"Sí, devolver!"`). |
| Modal Rechazo As-Is (Brecha sin Comentario) | [Rechazar.png](assets/Rechazar.png) | Evidencia que en As-Is el botón Rechazar abre solo un diálogo simple `"Esta seguro de Cancelar la Cotizacion?"` / `"Recuerde que luego tendra que esperar una nueva cotizacion!"` con botones `"Si, rechazar!"` y `"Cancel"`, **sin campo de comentario** — motivando la homologación TO-BE con `Validar Cotización Red` (`Motivo de rechazo` obligatorio). |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). Único control de búsqueda al no existir panel superior de filtros. | Filtrado dinámico en vivo (debounce 300 ms) sobre las 15 columnas visibles. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas visibles por página (`onChange`). | Inicializado por defecto en **`15 Registros`** (ampliable a `30`, `45` o `Todo`). | ✅ Entregado |
| `btnImprimir` / `btnPantallaCompleta` / `btnExportar` | Botones Utilitarios | No | Imprimir, Pantalla Completa y Descarga / Exportación (`onClick`). | Operan sobre los registros `MAYORISTA` filtrados en la grilla. | ✅ Entregado |
| `tblValidarCotizacionMayorista` | Grilla DataTable (15 Col.) | Sí | Carga directa sin panel de filtros listando exclusivamente `PROYECTO = MAYORISTA` (CAPEX y OPEX). | Orden exacto con normalización TO-BE (en As-Is Col. 1 y Col. 15 sin encabezado; literales `ITEM PLAN`, `DURACION`, `SUB PROYECTO`, `FECHA ENVIO.`, `USUARIO ENVIO.`): `EVIDENCIA` (Col. 1), `ITEM PLAN`, `MONTO MO`, `MONTO MAT`, `MONTO TOTAL`, `DURACIÓN`, `PROYECTO`, `SUB PROYECTO`, `EECC`, `JEFATURA`, `REGION`, `ESTADO PLAN`, `FECHA ENVIO`, `USUARIO ENVIO`, `ACCIONES` (Col. 15). Muestra `"Ningún dato disponible en esta tabla"` cuando está vacía. | ✅ Entregado |
| `btnVerEvidencia` | Botón de Fila (Col. `EVIDENCIA`) | Sí | Descarga en `.zip` los archivos de evidencia subidos por la EECC (`onClick`). | Columna 1 renombrada explícitamente como `EVIDENCIA` en TO-BE. | ✅ Entregado |
| `lblItemplan` / `lblMontoMo` / `lblMontoMat` / `lblMontoTotal` / `lblDuracion` | Celdas Solo Lectura | Sí | `ITEM PLAN` (ej. `26-1232225098`), `MONTO MO`, `MONTO MAT`, `MONTO TOTAL` (`MO + MAT`) y `DURACION` (observada como `0.00`). | Formato numérico con separador de miles `,` y 2 decimales `.` (ej. `20,089.00` + `11,195.00` = `31,284.00`). | ✅ Entregado |
| `lblProyecto` / `lblSubproyecto` / `lblEecc` / `lblJefatura` / `lblRegion` / `lblEstadoPlan` | Celdas Solo Lectura | Sí | `PROYECTO` (siempre `MAYORISTA`), `SUB PROYECTO` (`HL MAYORISTA CAPEX` / `HL MAYORISTA OPEX`), `EECC` (`LARI`, `TECHTRONIC`, `COMFICA`), `JEFATURA` (`CHIMBOTE`, `TARAPOTO`, `PUCALLPA`, `HUANCAYO`, `LIMA`, `PIURA`, `AYACUCHO`, `PUNO`), `REGION` (`NOR CENTRO`, `NOR ORIENTE`, `LIMA`, `SUR`), `ESTADO PLAN` (`Pre Registro`). | Valores solo lectura. | ✅ Entregado |
| `lblFechaEnvio` / `lblUsuarioEnvio` | Celdas Trazabilidad | Sí | As-Is `FECHA ENVIO.` (`DD/MM/YYYY`, ej. `04/11/2026`, `04/08/2026`) y `USUARIO ENVIO.` (usuario EECC, ej. `grodriguez`, `CGUTIERREZ4`, `cminaya`). | Normalizar encabezados sin punto en To-Be; trazabilidad unificada con `Historial de acciones` y `Consulta Cotización Red`. | ✅ Entregado |
| `btnDevolverCotizacion` / `btnAprobarCotizacion` / `btnRechazarCotizacion` | 3 Botones de Fila (Col. `ACCIONES`) | Sí | Columna 15 renombrada `ACCIONES` en TO-BE (`onClick`). | `btnDevolverCotizacion` (TO-BE homologado con `/valCoti`: exige comentario obligatorio en `Motivo de devolución`, botón `Sí, devolver!`, rollback a `/reCoti`), `btnAprobarCotizacion` (abre modal `APROBAR COTIZACIÓN` → `HU-FIJ-308`), `btnRechazarCotizacion` (TO-BE homologado con `/valCoti`: exige comentario obligatorio en `Motivo de rechazo`, botón `Sí, rechazar!`). | ✅ Entregado |
| `mdlMotivoDevolucionRechazo` / `txtMotivo` / `btnConfirmarDevolver` / `btnConfirmarRechazar` / `dlgConfirmacionExito` | Modales TO-BE Homologados con `/valCoti` | Condicional | **Corrección TO-BE sobre brecha AS-IS:** reemplaza los diálogos simples sin comentario de AS-IS (`Devolver.png`, `Rechazar.png`) por modales con `textarea` obligatorio (`txtMotivo`: `"Motivo de devolución"` / `"Motivo de rechazo"`), botones corregidos **`Sí, devolver!`** / **`Sí, rechazar!`** y **`Cancel`**, y éxito estandarizado (`MSG-FIJ-847`) con código `ITEM PLAN`. | Bloquea confirmación si `txtMotivo` está vacío (`MSG-FIJ-845`); registra el comentario en `Historial de acciones` (`Consulta Cotización Red`). | ✅ Entregado |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga directa y alertas de sesión/acceso (`MSG-FIJ-841`, `MSG-FIJ-842`). | Activo durante carga y dictámenes. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige `custom:tipo_actor == "TDP"` y scope `fija:validar_cotizacion_mayorista:write` (7 perfiles SSOT); bloquea todo perfil EECC con HTTP `403` (`MSG-FIJ-842`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Trazabilidad Unificada de `FECHA ENVIO` y `USUARIO ENVIO` | Garantiza coincidencia exacta de `FECHA ENVIO` y `USUARIO ENVIO` con `Historial de acciones` y módulos de consulta. | Auditoría |
| `RN-FIJ-001` | Ingreso Automático Exclusivo de `MAYORISTA` sin Panel de Filtros | Todas las obras con `PROYECTO = MAYORISTA` (CAPEX y OPEX) cargan directamente en la grilla sin panel superior de filtros ni botón `BUSCAR`. | Negocio |
| `RN-FIJ-015` | Encabezados TO-BE `EVIDENCIA` y `ACCIONES` | Incorpora los títulos literales `EVIDENCIA` (Col. 1) y `ACCIONES` (Col. 15) alineados con `Validar Cotización Red`. | Usabilidad / TO-BE |
| `RN-FIJ-017` | Homologación TO-BE de Devolución y Rechazo con Comentario Obligatorio (Igual a `/valCoti`) | Corrige la brecha AS-IS (donde ambos modales carecían de caja de texto y Devolver rotulaba el botón como `Si, rechazar!`): en TO-BE exige registrar comentario obligatorio (`MSG-FIJ-845`) tanto al devolver (`Motivo de devolución`, botón `Sí, devolver!`, rollback a `/reCoti`) como al rechazar (`Motivo de rechazo`, botón `Sí, rechazar!`), persistiendo el motivo en `Historial de acciones`. | Transición / TO-BE |
| `RN-FIJ-018` | Integridad Económica | `MONTO TOTAL` equivale exactamente a `MONTO MO` + `MONTO MAT`. | Integridad |
| `RN-FIJ-020` | Confirmaciones Estandarizadas con Código `ITEMPLAN` (TO-BE) | Todo mensaje final de devolución o rechazo indica explícitamente el `ITEMPLAN` procesado y la acción ejecutada (`MSG-FIJ-847`). | Usabilidad / TO-BE |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito (Devolución / Rechazo):** `MSG-FIJ-847`  
  *Texto oficial TO-BE:* `"Operación Exitosa: Se registró la acción sobre el ItemPlan [ITEMPLAN]."`
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-841`: `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista."`
  * `MSG-FIJ-843`: `"Ningún dato disponible en esta tabla"`
  * `MSG-FIJ-845`: `"Debe ingresar un motivo."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de columnas y estructura sin filtros.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`tblValidarCotizacionMayorista` (Grilla Directa de 15 Columnas sin Panel Superior de Filtros):**
  * *Función Operativa:* Despliega directamente todos los expedientes pendientes de `PROYECTO = MAYORISTA` (`HL MAYORISTA CAPEX` y `HL MAYORISTA OPEX`), incorporando `DURACIÓN`, encabezados TO-BE `EVIDENCIA` y `ACCIONES`, buscador `"Buscar registros..."` (`txtBuscarRegistros`), paginador **`15 Registros`** (`cboPaginacion`), impresión, pantalla completa y descarga.
  * *Evento / Acción Disparadora:* `onInit` dispara la carga directa sin botón `BUSCAR`; `onInput` en `txtBuscarRegistros` filtra en tiempo real; `onClick` en `btnVerEvidencia`, `btnDevolverCotizacion`, `btnAprobarCotizacion` (`HU-FIJ-308`) y `btnRechazarCotizacion`.
  * *Validación y Reglas Asociadas:* Bloqueo absoluto a EECC (`MSG-FIJ-842`); motivo obligatorio en devolución y rechazo (`MSG-FIJ-845`).
  * *Feedback Visual al Usuario:* Estado vacío `"Ningún dato disponible en esta tabla"` (`MSG-FIJ-843`), confirmación estandarizada TO-BE con `ITEMPLAN` (`MSG-FIJ-847`) y retiro reactivo de filas devueltas o rechazadas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Página titulada `VALIDAR COTIZACIÓN MAYORISTA` sin tarjeta superior de filtros; presenta directamente la tarjeta principal con barra utilitaria y tabla responsiva de 15 columnas.
* **Manejo de Estado Reactivo:** Angular Signals para carga directa automática, filtrado instantáneo con `txtBuscarRegistros` y actualización in-place al retirar expedientes procesados.
* **Flujo de Interacción:** El Gestor TDP ingresa, visualiza de inmediato la cartera `MAYORISTA`, filtra localmente si lo requiere, abre la evidencia en `EVIDENCIA` y elige devolver, rechazar o aprobar (`HU-FIJ-308`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-043 @smoke @happy_path
Escenario: Carga directa de grilla de 15 columnas sin panel de filtros listando exclusivamente obras MAYORISTA
  Dado que un Gestor de Integratel (TDP) con scope "fija:validar_cotizacion_mayorista:write" ingresa a "VALIDAR COTIZACIÓN MAYORISTA"
  Entonces la vista carga directamente "tblValidarCotizacionMayorista" sin mostrar panel superior de filtros ni botón "BUSCAR"
  Y presenta exactamente 15 columnas incluyendo "DURACIÓN" (Columna 6) y los encabezados TO-BE "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 15) paginadas en "15 Registros"
  Y todas las filas corresponden a "PROYECTO" igual a "MAYORISTA" ("HL MAYORISTA CAPEX" y "HL MAYORISTA OPEX") con "FECHA ENVIO" y "USUARIO ENVIO" consistentes con el historial.

@HU-FIJ-043 @negative @validation
Escenario: Homologación TO-BE de comentario obligatorio tanto en devolución como en rechazo
  Dado que el Gestor TDP acciona "btnDevolverCotizacion" ("Motivo de devolución") o "btnRechazarCotizacion" ("Motivo de rechazo")
  Cuando deja vacío el campo de comentario obligatorio ("txtMotivo") y pulsa "Sí, devolver!" o "Sí, rechazar!"
  Entonces el sistema bloquea la operación y muestra "MSG-FIJ-845": "Debe ingresar un motivo."
  Y al ingresar un comentario válido y confirmar, persiste el sustento en "Historial de acciones" y muestra "MSG-FIJ-847" con el código "ITEM PLAN".

@HU-FIJ-043 @negative @business_rule
Escenario: Bloqueo absoluto de acceso para perfiles de Empresa Colaboradora (EECC)
  Dado que un usuario autenticado posee "custom:tipo_actor" igual a "EECC"
  Cuando intenta acceder a "VALIDAR COTIZACIÓN MAYORISTA" o invocar su endpoint
  Entonces el sistema deniega el acceso con HTTP 403 Forbidden y despliega "MSG-FIJ-842".

@HU-FIJ-043 @alternative @cancel
Escenario: Cancelación de devolución/rechazo o limpieza del buscador preservando la grilla MAYORISTA
  Dado que el Gestor TDP abrió el modal de devolución o filtró localmente con "txtBuscarRegistros"
  Cuando cancela el modal o borra el texto de "txtBuscarRegistros"
  Entonces el sistema preserva sin alteraciones todos los registros pendientes de "MAYORISTA".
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `dlg`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-043` en estado `Draft`.
