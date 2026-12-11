---
id: "HU-FIJ-217"
title: "Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-029"
legacy_reference:
  route: "/preAprob"
  permission_db_id: 12
  endpoint: "controllers/cf_liquidacion/C_bandeja_pre_aprob.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-217`  
> **Flujo Origen:** `FL-FIJ-RT-PREAPROB`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-217` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (`preAprob`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Pre-Aprobación (`/preAprob`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`, `GESTOR DE OBRA`, `CAP`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola `/preAprob`, filtrar órdenes de trabajo (PTR/PO) de materiales que se encuentran pendientes de certificación o con rezago presupuestal mediante selectores superiores TO BE (Subproyecto, EECC, Fase con año en curso 2026, Zonal, Mes Previsto y Año), visualizar la grilla interactiva de 14 columnas TO BE (habiendo depurado las columnas redundantes del AS IS `MONTO MO` y `TIPO`, ya que en esta consola se procesan exclusivamente órdenes de materiales y nunca Mano de Obra) con el importe acumulado de materiales y la acción de pre-aprobación, utilizando buscador rápido reactivo y utilitarios de exportación, (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar, priorizar y examinar con rapidez las órdenes de materiales que requieren ser elevadas a estado "PRE-APROBADO" para reasignarles estructura financiera en SAP y permitir su posterior aprobación en la Bandeja CAPEX sin riesgo de cuellos de botella operativos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles activos con Permiso DB ID 12 (`Bandeja Pre Aprob`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145 - Operador Principal)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126 - Soporte Técnico Zonal)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
  * `ADMINISTRADOR` (ID: 4 - Gobierno Global)
  * `GESTOR DE OBRA` (ID: 92 - Gestor Obra)
  * `CAP` (ID: 45 - Auditor Presupuestal)
* **Segregación de Funciones Estricta (SoD):** Bloqueo perimetral HTTP 403 Forbidden para usuarios de Empresas Colaboradoras (`JEFE DE OBRA EECC` ID 91, `TECNICO EECC` ID 37/62) y `CONSULTOR COTIZACIONES` (ID 35) bajo regla `SOD-FIJ-001`. Las contratas no tienen acceso ni visualización sobre esta consola de certificación interna.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:preaprob:execute`, `fija:materiales:audit`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:jefatura` (restringe a demarcaciones territoriales permitidas si aplica).
* **Comportamiento en Frontend (Angular 18+):** Control de acceso por directiva `*hasPermission="'fija:preaprob:execute'"`. Redirige a vista 403 con mensaje `MSG-FIJ-632` si carece de atribución.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@GetMapping("/api/v1/fija/gestion-vr/pre-aprob/ordenes")` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:preaprob:execute')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Existen órdenes de materiales que, tras su registro o modificación técnica, quedan pendientes de vinculación presupuestal o sin Elemento PEP / Grafo asignados. Esta bandeja sirve como antecámara técnica para que Integratel certifique la procedencia de la orden antes de forzar su enrutamiento financiero.
* **Paso previo en la operación:** La orden de materiales fue creada y se encuentra en estado pendiente o registrado sin haber satisfecho la triple condición de la Bandeja CAPEX.
* **Paso posterior en la operación:** El gestor acciona el botón de pre-aprobación en la primera columna (`HU-FIJ-218`), mutando el estado a "PRE-APROBADO" y reasignando PEP 2 y Grafo SAP para que pase automáticamente a la Bandeja de Aprobación CAPEX (`/liqui`).
* **Premisas de Estado:**
  * Órdenes exclusivas de Materiales: La bandeja procesa únicamente POs de materiales (`MAT`). Por tanto, en la arquitectura TO BE se depuran y eliminan las columnas redundantes `TIPO` y `MONTO MO`, ya que al no existir órdenes de Mano de Obra (`MO`) en este flujo, dicha tipificación no aporta valor operativo.
  * La orden no debe encontrarse previamente aprobada ni liquidada.
* 🚫 **Fuera de Alcance:** La asignación formal del Vale de Reserva (7 dígitos) y pase a "EN OBRA" (cubiertos en `HU-FIJ-213` y `HU-FIJ-214` en `/liqui`), la descarga del layout logístico SAP de 16 columnas (cubierta en `HU-FIJ-212`) y las órdenes de mano de obra (`MO`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboSubProyecto` | Selector Desplegable (`Select2`) | No | Filtra por subproyecto técnico, dispara onChange | Despliega catálogo maestro de subproyectos activos de Planta Fija | ✅ Entregado |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara onChange | Despliega catálogo de EECC activas (COBRA, DOMINION, LARI, etc.) | ✅ Entregado |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por año presupuestal, dispara onChange | Preselecciona por defecto la fase en curso (ej. `2026`) | ✅ Entregado |
| `cboZonal` | Selector Desplegable (`Select2`) | No | Filtra por demarcación zonal, dispara onChange | Catálogo de zonales territoriales técnicas (LIMA OESTE, TRUJILLO, etc.) | ✅ Entregado |
| `cboMesPrevisto` | Selector Desplegable (`Select2`) | No | Filtra por mes de ejecución, dispara onChange | Despliega meses del año (`ENE` a `DIC`) | ✅ Entregado |
| `cboAnio` | Selector Desplegable (`Select2`) | No | Filtra por año de creación de obra, dispara onChange | Serie cronológica anual | ✅ Entregado |
| `btnBuscar` | Botón de Acción Principal | Sí | Ejecuta consulta HTTP GET, dispara onClick | Aplica combinación de filtros y recarga la grilla `tblBandejaPreAprob` | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Buscador dinámico en tiempo real, dispara onInput / debounce 300ms | Filtra en caliente sobre todas las columnas visibles de la grilla | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia filas por vista, dispara onChange | Opciones: 15 (defecto), 30, 45, Todo | ✅ Entregado |
| `btnPrint` | Botón de Acción | No | Genera vista de impresión, dispara onClick | Abre diálogo de impresión del navegador con estilos optimizados | ✅ Entregado |
| `btnFullScreen` | Botón de Acción | No | Alterna pantalla completa, dispara onClick | Maximiza la tabla ocultando paneles superiores | ✅ Entregado |
| `btnExportExcel` | Botón de Acción | No | Exporta grilla activa, dispara onClick | Genera y descarga archivo `.xlsx` con los registros filtrados | ✅ Entregado |
| `tblBandejaPreAprob` | Grilla DataTable | Sí | Despliega órdenes pendientes, ordenamiento reactivo | Tabla interactiva de 14 columnas TO BE con ordenamiento en cabeceras (depuradas columnas AS IS `MONTO MO` y `TIPO`) | ✅ Entregado |
| `btnAccionPreAprobar` | Botón de Fila (Icono Circular con Check) | Sí | Inicia pre-aprobación formal, dispara onClick | Columna 1 (ACCIÓN): Captura `id_ptr`, `itemplan` y emite evento a `HU-FIJ-218` | ✅ Entregado |
| `lblPo` | Etiqueta / Texto | Sí | Muestra código de la orden (ej. `2020-011301193`) | Columna 2: Identificador correlativo de la PO | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra código de obra (13 car.) | Columna 3: Código unívoco del proyecto en PlanObra | ✅ Entregado |
| `lblMontoMat` | Etiqueta / Moneda | Sí | Importe valorizado acumulado | Columna 4: Formato moneda (`S/ #,##0.00`) | ✅ Entregado |
| `lblSubProy` | Etiqueta / Texto | Sí | Nombre del subproyecto técnico | Columna 5: Solo lectura | ✅ Entregado |
| `lblZonal` | Etiqueta / Texto | Sí | Demarcación zonal territorial | Columna 6: Solo lectura | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Razón social de la contrata | Columna 7: Solo lectura | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Año operativo de la obra | Columna 8: Solo lectura (ej. `2026`) | ✅ Entregado |
| `lblFecSol` | Etiqueta / Fecha y Hora | Sí | Marca temporal de solicitud | Columna 9: Formato `DD/MM/AAAA HH:MM:SS` | ✅ Entregado |
| `lblTpoEsp` | Etiqueta / Texto | No | Tiempo de espera acumulado | Columna 10: Horas transcurridas (ej. `838:59`) | ✅ Entregado |
| `lblMesPrevisto` | Etiqueta / Texto | Sí | Mes programado de ejecución | Columna 11: Mes del calendario (`ENE` a `DIC`) | ✅ Entregado |
| `lblAnioPrevisto` | Etiqueta / Numérico | Sí | Año programado de ejecución | Columna 12: Cabecera corregida TO BE (`AÑO. PREVISTO`) | ✅ Entregado |
| `lblArea` | Etiqueta / Texto | Sí | Especialidad de materiales | Columna 13: `MAT_COAX`, `MAT_FO`, etc. | ✅ Entregado |
| `bdgEstado` | Badge de Estado | Sí | Estado operativo actual | Columna 14: Estado en bandeja (`Pendiente` / `Registrado`) | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de PO e ItemPlan son inmutables durante la consulta. | Integridad |
| `RN-GLO-002` | Autorización RBAC y Segregación SoD | Acceso exclusivo con Permiso DB 12. Bloqueo total a contratas. | Seguridad / SoD |
| `RN-FIJ-005` | Verificación Presupuestal | Permite auditar que la orden cuenta con respaldo antes de su pre-aprobación. | Financiero |
| `RN-FIJ-029` | Precondición de Orden de Compra | Las órdenes elegibles cuentan con solicitud de OC atendida y sin bloqueos. | Operativo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Seguridad:**  
  * `MSG-FIJ-632`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Pre Aprobación."`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-631`: `"Su sesión ha caducado, actualizar la página"`
* **Mensaje Informativo de Búsqueda sin Resultados:**  
  * `MSG-FIJ-INF-001`: `"No se encontraron órdenes de materiales que cumplan con los criterios de búsqueda seleccionados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosPreAprob` (Panel Superior de Filtros):**
  * *Función Operativa:* Acota la consulta por Subproyecto, EECC, Fase, Zonal, Mes y Año.
  * *Depuración TO BE:* Elimina los selectores redundantes del AS IS (`CON ITEM PLAN`, `ESTADO`, `ÁREA`).
* **`tblBandejaPreAprob` (Grilla Principal de 14 Columnas TO BE):**
  * *Depuración TO BE:* Elimina formalmente las columnas obsoletas `MONTO MO` (que mostraba un guion `"-"`) y `TIPO` (que mostraba el valor fijo `MAT`). Al tratarse de una consola exclusiva de órdenes de materiales donde nunca se procesa Mano de Obra (`MO`), dichas columnas resultan redundantes.
  * *Corrección Léxica Poka-Yoke (`lblAnioPrevisto`):* Corrige el defecto de codificación heredado que mostraba `"AÃ±O. PREVISTO"` hacia el texto limpio `"AÑO. PREVISTO"`.
* **`btnAccionPreAprobar` (Botón de Fila en Columna 1):**
  * *Función Operativa:* Icono circular con check. Al pulsarse, no muta directamente la base de datos, sino que emite evento hacia el modal de advertencia (`HU-FIJ-218`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Layout:** Consistente con la Bandeja de Aprobación CAPEX para uniformidad visual, con tabla reactiva, scroll horizontal fluido y feedback mediante spinner de carga `spnCargaGrilla`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-217 @smoke @happy_path
Escenario: Consulta exitosa de órdenes de materiales pendientes con filtros depurados
  Dado que el Gestor TDP con Permiso DB 12 y scope "fija:preaprob:execute" accede a "/preAprob"
  Cuando el sistema inicializa la consola
  Entonces preselecciona el año actual "2026" en "cboFase"
  Y excluye de la interfaz los filtros obsoletos "Con Item Plan", "Estado" y "Área"
  Cuando el gestor selecciona un subproyecto en "cboSubProyecto" y hace clic en "btnBuscar"
  Entonces despliega la grilla "tblBandejaPreAprob" con 14 columnas operativas TO BE (sin las columnas redundantes "MONTO MO" ni "TIPO")
  Y la columna 1 presenta el botón circular con check de pre-aprobación
  Y la columna "AÑO. PREVISTO" se muestra sin errores de codificación léxica.

@HU-FIJ-217 @filtering @busqueda_rapida
Escenario: Filtrado en tiempo real en memoria cliente
  Dado que la grilla principal contiene órdenes pendientes
  Cuando el gestor escribe "COBRA" en "txtBuscarRegistros"
  Entonces la tabla filtra en caliente mostrando únicamente las órdenes asignadas a dicha contrata sin recargar la página.

@HU-FIJ-217 @negative @security_sod
Escenario: Bloqueo perimetral a empresas colaboradoras (SoD)
  Dado que un usuario con rol contratista ("JEFE DE OBRA EECC" o "TECNICO EECC") intenta acceder a "/preAprob"
  Cuando el sistema valida sus credenciales
  Entonces el API Gateway rechaza la petición retornando HTTP 403 Forbidden
  Y despliega la alerta "MSG-FIJ-632" impidiendo la carga de la vista y contratos backend.
```\n