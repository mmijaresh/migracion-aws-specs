---
id: "HU-FIJ-246"
title: "Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJARECHAZADOS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
legacy_reference:
  route: "/bandejaRechazados"
  permission_db_id: 103
  endpoint: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-246`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-246` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Rechazadas (`/bandejaRechazados`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de PTRs rechazadas, filtrar órdenes mediante 6 selectores relacionales superiores y un buscador reactivo en tiempo real, visualizar una grilla paginada de 12 columnas operativas con eliminación total del input disfuncional en blanco y disponer de un botón claro para iniciar la edición de la orden, (✅ Entregado)
* **Valor / Beneficio (Para):** Localizar de forma precisa las peticiones de trabajo desestimadas de Planta Interna que requieren corrección técnica de partidas y montos, garantizando una interfaz depurada y sin controles obsoletos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de mantenimiento correctivo de redes.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo de despliegue.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): Acceso estrictamente denegado. Aunque figuraba en tablas legacy por inconsistencia histórica, las empresas colaboradoras no operan esta bandeja bajo la política de Segregación de Funciones (`RN-GLO-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po_rechazadas:read` (homologado con Permiso DB ID `103`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso a la ruta condicionado mediante la directiva `*hasPermission="'fija:po_rechazadas:read'"`. En caso de token no autorizado, bloquea la vista y emite la alerta `MSG-FIJ-731`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/rechazadas` protegido con `@PreAuthorize("hasAuthority('fija:po_rechazadas:read')")`. Retorna `HTTP 403 Forbidden` ante solicitudes no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La Bandeja de PO Rechazadas actúa como una consola de mantenimiento técnico/económico excepcional para órdenes de trabajo (PTR) que fueron rechazadas en Planta Interna. Esta historia implementa la interfaz de consulta, clasificación y visualización limpia de los registros.
* **Paso previo en la operación:** Una PTR u orden de trabajo de Planta Interna es rechazada durante el ciclo de vida operativo.
* **Paso posterior en la operación:** El gestor selecciona una orden en la grilla y presiona el botón "Editar PTR" (`btnEditarPtr`) para reconfigurar partidas y adjuntar sustentos (`HU-FIJ-247`).
* **Premisas de Estado:** La grilla lista registros en estado de rechazo (As-Is estado `02`).
* 🚫 **Fuera de Alcance:** La modificación de partidas, adición/eliminación de actividades o recálculo de montos (cubierto en `HU-FIJ-247`), el disparo de solicitudes de exceso y la salvaguarda anti-orfandad (cubierto en `HU-FIJ-248`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `bdg`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboSubproyecto` | Selector Desplegable | No | Filtra por subproyecto técnico de Planta Interna. Dispara `onChange`. | Carga catálogo de subproyectos activos de PIN. Actualiza la consulta reactiva. | ✅ Entregado |
| `cboEmpresaColaboradora` | Selector Desplegable | No | Filtra por contrata asignada a la orden. Dispara `onChange`. | Carga lista maestra de Empresas Colaboradoras de Red Fija. | ✅ Entregado |
| `cboZonal` | Selector Desplegable | No | Filtra por demarcación territorial de la central. Dispara `onChange`. | Despliega zonales operativas (Lima y zonales provinciales). | ✅ Entregado |
| `cboMesPrevisto` | Selector Desplegable | No | Filtra por mes previsto de ejecución programado. Dispara `onChange`. | 12 meses cronológicos (Enero a Diciembre). | ✅ Entregado |
| `cboArea` | Selector Desplegable | No | Discrimina órdenes por área presupuestal (`MAT` o `MO`). Dispara `onChange`. | Opciones: `TODOS`, `MAT` (Materiales), `MO` (Mano de Obra). | ✅ Entregado |
| `cboUsuario` | Selector Desplegable | No | Filtra por usuario asignado a la orden. Dispara `onChange`. | Despliega catálogo de cuentas autorizadas en el sistema. | ✅ Entregado |
| `txtBuscadorRapido` | Cuadro de Texto | No | Filtrado dinámico en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Placeholder "Buscar registros...". Filtra por coincidencia parcial en Itemplan, PTR, Subproyecto o EECC. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control de registros por vista. Dispara `onChange`. | Por defecto en "15 Registros". Opciones configurables: 15, 30, 45, Todos. | ✅ Entregado |
| `btnImprimir` | Botón de Acción | No | Genera vista de impresión de la tabla filtrada. Dispara `onClick`. | Lanza diálogo de impresión del navegador formateado para reporte tabular. | ✅ Entregado |
| `btnPantallaCompleta` | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Expande la grilla ocultando barras laterales para auditoría intensiva. | ✅ Entregado |
| `btnExportarExcel` | Botón de Acción | No | Exporta los registros a archivo `.xlsx`. Dispara `onClick`. | Descarga archivo Excel preservando formatos numéricos y financieros. | ✅ Entregado |
| `btnExportarCsv` | Botón de Acción | No | Exporta los datos a archivo `.csv` en UTF-8. Dispara `onClick`. | Descarga masiva estructurada para procesamiento analítico. | ✅ Entregado |
| `tblPtrsRechazadas` | Grilla DataTable | Sí | Grilla principal de 12 columnas operativas. Soporta ordenamiento y selección. | Columnas: ACCIÓN, PTR, ITEMPLAN, SUBPROYECTO, ZONAL, EECC, ÁREA, FECHA PREVISTA, VALOR MAT, VALOR MO, TOTAL, ESTADO. | ✅ Entregado |
| `btnEditarPtr` | Botón de Acción | Sí | Botón en columna ACCIÓN de cada fila. Dispara `onClick`. | Abre el diálogo modal o pantalla de edición de partidas de la PTR (`HU-FIJ-247`). | ✅ Entregado |
| `bdgEstadoPtr` | Insignia / Badge | Sí | Visualización del estado operativo de la PTR. | Renderiza insignia descriptiva del estado de rechazo de la orden. | ✅ Entregado |
| `spnCargaRechazadas` | Spinner de Progreso | No | Indicador de espera durante la descarga de registros. | Se activa mientras el microservicio procesa la consulta de grilla. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso restringido exclusivamente a personal TDP con Permiso DB ID 103. Prohibición tajante a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría preservan la estampa de tiempo y usuario gestor sin alterar estados. | Trazabilidad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Las órdenes deben pertenecer a Itemplans registrados de Red Fija. | Integridad de Entidad |
| `RN-FIJ-015` | Segmentación PIN | La bandeja lista exclusivamente peticiones de trabajo correspondientes a Planta Interna (`idTipoPlanta = 2`). | Dominio Operativo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Acceso:**
  * `MSG-FIJ-731`: `"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."` (Intento de acceso por perfil de contrata o sin permiso DB 103).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Falta de scope `fija:po_rechazadas:read`).
* **Mensaje Informativo de Grilla:**
  * `MSG-GLO-004`: `"No se encontraron PTRs rechazadas que coincidan con los criterios de búsqueda aplicados."` (Búsqueda sin coincidencias).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboSubproyecto`, `cboEmpresaColaboradora`, `cboZonal`, `cboMesPrevisto`, `cboArea`, `cboUsuario` (Cabecera de Filtros):**
  * *Función Operativa:* Delimitar la cola de órdenes rechazadas por subproyecto técnico, contrata asignada, ámbito territorial, mes programado, área técnica o usuario.
  * *Evento / Acción Disparadora:* Evento `onChange` en cualquiera de los selectores.
  * *Validación y Reglas Asociadas:* Filtros no excluyentes combinados mediante operadores lógicos en la consulta backend.
  * *Feedback Visual al Usuario:* Bloqueo reactivo de la grilla mostrando `spnCargaRechazadas` y actualización inmediata de resultados.

* **`txtBuscadorRapido` (Buscador Dinámico):**
  * *Función Operativa:* Filtrado instantáneo por texto sobre los registros cargados.
  * *Evento / Acción Disparadora:* Evento `onInput` con `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Búsqueda por coincidencia parcial en Itemplan, PTR, Subproyecto y EECC.
  * *Feedback Visual al Usuario:* Depuración fluida de filas; si no hay coincidencias muestra la alerta `MSG-GLO-004`.

* **`tblPtrsRechazadas` y Eliminación del Input en Blanco (Dictamen To-Be):**
  * *Función Operativa:* Presentar la grilla de 12 columnas operativas en formato limpio.
  * *Evento / Acción Disparadora:* Carga de vista y paginación.
  * *Validación y Reglas Asociadas:* En la columna ACCIÓN **se erradica definitivamente el campo de texto en blanco disfuncional del sistema legacy**, manteniendo únicamente el botón operativo `btnEditarPtr`.
  * *Feedback Visual al Usuario:* Grilla estructurada, filas alternadas con hover, montos numéricos alineados a la derecha y formateados en moneda nacional (`S/ #,##0.00`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera institucional con tarjeta de filtros `mat-card`, barra de herramientas de exportación y grilla reactiva `mat-table` con paginador `MatPaginator` configurable en [15, 30, 45, Todos].
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` para los filtros con Angular Signals administrando el estado de la grilla (`ptrsSignal`).
* **Flujo de Interacción:**
  1. El gestor TDP accede a la ruta `/bandejaRechazados`.
  2. El sistema valida el scope `fija:po_rechazadas:read` y descarga las PTRs en estado rechazado.
  3. El usuario aplica filtros (ej. Subproyecto: `PIN MODERNIZACION CENTRALES`, Zonal: `LIMA`).
  4. La grilla actualiza las 12 columnas mostrando las órdenes filtradas sin inputs residuales.
  5. El gestor presiona el botón "Editar PTR" (`btnEditarPtr`) para proceder con el mantenimiento correctivo de partidas (`HU-FIJ-247`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-246 @smoke @happy_path
Escenario: Filtrado de PTRs rechazadas y visualización limpia de grilla To-Be
  Dado que el Gestor de Integratel con scope "fija:po_rechazadas:read" accede a "/bandejaRechazados"
  Cuando aplica filtros por Subproyecto "PIN MODERNIZACION CENTRALES" y Zonal "LIMA"
  Entonces el sistema consulta las órdenes en estado rechazado que cumplen ambos criterios
  Y renderiza la tabla "tblPtrsRechazadas" estructurada en 12 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN presenta únicamente el botón "Editar PTR" sin ningún input de texto en blanco
  Y los montos de Materiales, Mano de Obra y Total se muestran formateados en moneda nacional.

@HU-FIJ-246 @negative @security
Escenario: Bloqueo de acceso para empresas colaboradoras (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/bandejaRechazados"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-731".

@HU-FIJ-246 @alternative @export
Escenario: Exportación de datos de PTRs rechazadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de órdenes en la grilla
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 12 columnas y la integridad de metadatos
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```\n