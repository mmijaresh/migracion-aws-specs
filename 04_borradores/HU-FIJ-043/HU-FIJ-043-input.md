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
status: "Draft"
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
* **Acción / Necesidad (Quiero):** Acceder de forma exclusiva como Gestor TDP a `VALIDAR COTIZACIÓN MAYORISTA`, cargar directamente la grilla de 15 columnas **sin panel superior de filtros** listando todas las obras pendientes del proyecto **`MAYORISTA`** (tanto CAPEX como OPEX, incorporando la columna `DURACIÓN` y los encabezados TO-BE **`EVIDENCIA`** y **`ACCIONES`**), operar el buscador `"Buscar registros..."`, selector `"15 Filas"`, impresión, pantalla completa y descarga, auditar la evidencia adjunta y ejecutar las acciones heredadas de devolución (rollback a `REGISTRAR COTIZACIÓN`) y rechazo con mensajes estandarizados incluyendo el código `ITEMPLAN` (✅ Entregado)
* **Valor / Beneficio (Para):** Centralizar de forma dedicada y expedita todas las cotizaciones de obras del proyecto `MAYORISTA` con segregación exclusiva TDP, manteniendo coherencia de interfaz y trazabilidad unificada de `FECHA ENVIO` y `USUARIO ENVIO` respecto a `Validar Cotización Red` y `Consulta Cotización Red` (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP, 7 perfiles):**
  * `MAYORISTA_GESTOR` (Operador Principal), `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Exclusión Mandatoria:** Las Empresas Colaboradoras (EECC) **no tienen acceso** a este módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:validar_cotizacion_mayorista:write` (o `fija:admin:soporte`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida por `PermissionGuard` y `*hasPermission="['fija:validar_cotizacion_mayorista:write', 'fija:admin:soporte']"`. Al montar la vista carga directamente `tblValidarCotizacionMayorista` sin renderizar panel superior de filtros ni botón `BUSCAR`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-mayorista/validacion`, `GET /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/evidencia`, `POST .../devolver` y `POST .../rechazar` protegidos con `@PreAuthorize` validando `custom:tipo_actor == 'TDP'` y enrutamiento exclusivo `PROYECTO == "MAYORISTA"`. Retorna HTTP `401` (`MSG-FIJ-841`) y HTTP `403` (`MSG-FIJ-842`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Todas las obras pertenecientes al proyecto **`MAYORISTA`** (subproyectos CAPEX y OPEX) remitidas desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) viajan automáticamente a **`VALIDAR COTIZACIÓN MAYORISTA`** en lugar de `Validar Cotización Red`. Comparte la estructura y acciones heredadas de devolución y rechazo de `Validar Cotización Red` (`HU-FIJ-306` / `HU-FIJ-307`), diferenciándose en la **ausencia de panel superior de filtros**, la presencia de la columna **`DURACIÓN`** (15 columnas) y el comportamiento del botón de aprobación (`HU-FIJ-308`). *(Nota de alcance de pruebas: en las pruebas registradas no se abrieron los modales de devolución/rechazo, por lo que mantienen el comportamiento base heredado de `Validar Cotización Red` con estandarización TO-BE de mensajes incluyendo `ITEMPLAN`).* (✅ Entregado)
* **Paso previo en la operación:** La EECC envió formalmente desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`) una cotización perteneciente a un subproyecto de `PROYECTO = MAYORISTA`. (✅ Entregado)
* **Paso posterior en la operación:** Desde la columna `ACCIONES`, el Gestor TDP puede devolver el expediente a `REGISTRAR COTIZACIÓN` (rollback), rechazarlo (retiro definitivo y registro en `Consulta Cotización Red`), o abrir el modal `APROBAR COTIZACIÓN` para asociar directamente los datos presupuestales CAPEX u OPEX (`HU-FIJ-308`). (✅ Entregado)
* **Premisas de Estado:**
  * Solo ingresan obras de `PROYECTO = MAYORISTA` en `ESTADO PLAN = Pre Registro` pendientes de validación.
  * `FECHA ENVIO` y `USUARIO ENVIO` deben coincidir exactamente con `Historial de acciones` y `Consulta Cotización Red`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El flujo del modal `APROBAR COTIZACIÓN` en sus modos CAPEX (`PEP 2`/`GRAFO` + `LISTA DE PEPS`) y OPEX (`LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL` + `LISTA DE COMBINATORIAS` con autocompletado), cubierto de forma nuclear en `HU-FIJ-308`.
  * Obras de proyectos distintos a `MAYORISTA` (gestionadas en `Validar Cotización Red` — `HU-FIJ-042`). (✅ Entregado)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). Único control de búsqueda al no existir panel superior de filtros. | Filtrado dinámico en vivo (debounce 300 ms) sobre las 15 columnas visibles. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas visibles por página (`onChange`). | Inicializado por defecto en **`15 Filas`**. | ✅ Entregado |
| `btnImprimir` / `btnPantallaCompleta` / `btnExportar` | Botones Utilitarios | No | Imprimir, Pantalla Completa y Descarga / Exportación (`onClick`). | Operan sobre los registros `MAYORISTA` filtrados en la grilla. | ✅ Entregado |
| `tblValidarCotizacionMayorista` | Grilla DataTable (15 Col.) | Sí | Carga directa sin panel de filtros listando exclusivamente `PROYECTO = MAYORISTA` (CAPEX y OPEX). | Orden exacto con normalización TO-BE: `EVIDENCIA` (Col. 1), `ITEMPLAN`, `MONTO MO`, `MONTO MAT`, `MONTO TOTAL`, `DURACIÓN`, `PROYECTO`, `SUBPROYECTO`, `EECC`, `JEFATURA`, `REGION`, `ESTADO PLAN`, `FECHA ENVIO`, `USUARIO ENVIO`, `ACCIONES` (Col. 15). Muestra `"Ningún dato disponible en esta tabla"` cuando está vacía. | ✅ Entregado |
| `btnVerEvidencia` | Botón de Fila (Col. `EVIDENCIA`) | Sí | Abre/descarga el archivo de evidencia cargado por la EECC (`onClick`). | Columna 1 renombrada explícitamente como `EVIDENCIA` en TO-BE. | ✅ Entregado |
| `lblItemplan` / `lblMontoMo` / `lblMontoMat` / `lblMontoTotal` / `lblDuracion` | Celdas Solo Lectura | Sí | `ITEMPLAN`, `MONTO MO`, `MONTO MAT`, `MONTO TOTAL` (`MO + MAT`) y `DURACIÓN` (observada como `0.00`). | Valores numéricos formateados a 2 decimales. | ✅ Entregado |
| `lblProyecto` / `lblSubproyecto` / `lblEecc` / `lblJefatura` / `lblRegion` / `lblEstadoPlan` | Celdas Solo Lectura | Sí | `PROYECTO` (siempre `MAYORISTA`), `SUBPROYECTO` (diferencia CAPEX vs. OPEX), `EECC` (`LARI`, `TECHTRONIC`, `COMFICA`), `JEFATURA` (`LIMA`, `PUNO`, `HUARAZ`, `HUANUCO`), `REGION` (`NOR ORIENTE`, `LIMA`, `SUR`), `ESTADO PLAN` (`Pre Registro`). | Valores solo lectura. | ✅ Entregado |
| `lblFechaEnvio` / `lblUsuarioEnvio` | Celdas Trazabilidad | Sí | `FECHA ENVIO` (`DD/MM/YYYY`) y `USUARIO ENVIO` (usuario EECC). | Trazabilidad unificada con `Historial de acciones` y `Consulta Cotización Red`. | ✅ Entregado |
| `btnDevolverCotizacion` / `btnAprobarCotizacion` / `btnRechazarCotizacion` | 3 Botones de Fila (Col. `ACCIONES`) | Sí | Columna 15 renombrada `ACCIONES` en TO-BE (`onClick`). | `btnDevolverCotizacion` (heredado `/valCoti`, motivo obligatorio `MSG-FIJ-845`, rollback a `/reCoti`), `btnAprobarCotizacion` (abre modal `APROBAR COTIZACIÓN` → `HU-FIJ-308`), `btnRechazarCotizacion` (heredado `/valCoti`, motivo obligatorio `MSG-FIJ-845`). | ✅ Entregado |
| `mdlMotivoDevolucionRechazo` / `txtMotivo` / `dlgConfirmacionExito` | Modales Heredados | Condicional | Captura motivo obligatorio en devolución/rechazo y muestra éxito estandarizado TO-BE (`MSG-FIJ-847`) incluyendo código `ITEMPLAN`. | Bloquea confirmación si `txtMotivo` está vacío (`MSG-FIJ-845`). | ✅ Entregado |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga directa y alertas de sesión/acceso (`MSG-FIJ-841`, `MSG-FIJ-842`). | Activo durante carga y dictámenes. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige `custom:tipo_actor == "TDP"` y scope `fija:validar_cotizacion_mayorista:write` (7 perfiles SSOT); bloquea todo perfil EECC con HTTP `403` (`MSG-FIJ-842`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Trazabilidad Unificada de `FECHA ENVIO` y `USUARIO ENVIO` | Garantiza coincidencia exacta de `FECHA ENVIO` y `USUARIO ENVIO` con `Historial de acciones` y módulos de consulta. | Auditoría |
| `RN-FIJ-001` | Ingreso Automático Exclusivo de `MAYORISTA` sin Panel de Filtros | Todas las obras con `PROYECTO = MAYORISTA` (CAPEX y OPEX) cargan directamente en la grilla sin panel superior de filtros ni botón `BUSCAR`. | Negocio |
| `RN-FIJ-015` | Encabezados TO-BE `EVIDENCIA` y `ACCIONES` | Incorpora los títulos literales `EVIDENCIA` (Col. 1) y `ACCIONES` (Col. 15) alineados con `Validar Cotización Red`. | Usabilidad / TO-BE |
| `RN-FIJ-017` | Herencia de Devolución (Rollback) y Rechazo desde `Validar Cotización Red` | Exige motivo obligatorio (`MSG-FIJ-845`) para devolver a `REGISTRAR COTIZACIÓN` o rechazar definitivamente. | Transición |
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

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`tblValidarCotizacionMayorista` (Grilla Directa de 15 Columnas sin Panel Superior de Filtros):**
  * *Función Operativa:* Despliega directamente todos los expedientes pendientes de `PROYECTO = MAYORISTA` (CAPEX y OPEX), incorporando `DURACIÓN`, encabezados TO-BE `EVIDENCIA` y `ACCIONES`, buscador `"Buscar registros..."` (`txtBuscarRegistros`), paginador `"15 Filas"` (`cboPaginacion`), impresión, pantalla completa y descarga.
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
  Y presenta exactamente 15 columnas incluyendo "DURACIÓN" (Columna 6) y los encabezados TO-BE "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 15) paginadas en "15 Filas"
  Y todas las filas corresponden a "PROYECTO" igual a "MAYORISTA" (CAPEX y OPEX) con "FECHA ENVIO" y "USUARIO ENVIO" consistentes con el historial.

@HU-FIJ-043 @negative @validation
Escenario: Bloqueo de devolución o rechazo cuando el motivo obligatorio se deja vacío
  Dado que el Gestor TDP acciona "btnDevolverCotizacion" o "btnRechazarCotizacion"
  Cuando deja vacío el campo de motivo ("txtMotivo") e intenta confirmar
  Entonces el sistema bloquea la operación y muestra "MSG-FIJ-845": "Debe ingresar un motivo."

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
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `dlg`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-043` en estado `Draft`.
