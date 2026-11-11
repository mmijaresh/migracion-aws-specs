---
id: "HU-FIJ-251"
title: "Tablero Read-Only y Exportación de Auditoría Económica PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDPENDIENTES"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-249"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-017"
legacy_reference:
  route: "/bandPendientes"
  permission_db_id: 65
  endpoint: "controllers/cf_plantaInterna/C_bandeja_pendientes.php::exportar"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-251`  
> **Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-251` (✅ Entregado)
* **Título de la Historia:** Tablero Read-Only y Exportación de Auditoría Económica PIN (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Interna Pendiente (`/bandPendientes`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) (Perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Disponer de un tablero estrictamente inmutable de solo lectura (sin hipervínculos ni botones de fila), maximizar la grilla en modo pantalla completa, imprimir reportes limpios y exportar el universo de órdenes filtradas a formatos Excel (.xlsx) y CSV texto plano, (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la inalterabilidad de los expedientes durante auditorías de control interno y facilitar la conciliación contable y económica fuera de línea entre Integratel y las contratistas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:ptr_pendiente_pin:read` (Permiso DB ID `65`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`.
* **Comportamiento en Frontend (Angular 18+):** Los botones utilitarios de cabecera solo se habilitan para sesiones autorizadas con el scope.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/pendientes/exportar` asegurado con `@PreAuthorize("hasAuthority('fija:ptr_pendiente_pin:read')")`. Registra bitácora pasiva de exportación en los logs de seguridad (`RN-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La gobernanza del módulo prohíbe taxativamente cualquier mutación de datos (`RN-FIJ-017`). Para soportar comités de control de obra y conciliaciones financieras con las EECC, el sistema debe proveer utilitarios de exportación de alto rendimiento que preserven los metadatos y precisión decimal sin alterar el estado operativo.
* **Paso previo en la operación:** El auditor aplica filtros y verifica los datos de la grilla (`HU-FIJ-249` y `HU-FIJ-250`).
* **Paso posterior en la operación:** El set de datos descargado es procesado en herramientas analíticas externas o presentado en reportes de gestión.
* **Premisas de Estado:** La grilla se encuentra poblada con los registros de órdenes en ejecución.
* 🚫 **Fuera de Alcance:** La inclusión de hipervínculos clickeables de navegación o botones de mutación en las filas de la tabla.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización a pantalla completa. Dispara `onClick`. | Maximiza el contenedor de la grilla ocultando barras laterales y de navegación. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista de impresión de la tabla filtrada. Dispara `onClick`. | Abre el diálogo del navegador con estilos optimizados para impresión física o PDF. | ✅ Entregado |
| `btnExportarExcel` | Botón Utilitario | No | Exporta el universo filtrado a archivo `.xlsx`. Dispara `onClick`. | Invoca microservicio de exportación generando documento Excel con 11 columnas. | ✅ Entregado |
| `btnExportarCsv` | Botón Utilitario | No | Exporta los registros a archivo `.csv` en UTF-8. Dispara `onClick`. | Genera archivo de texto plano delimitado por comas sin truncamiento de datos. | ✅ Entregado |
| `spnExportacionReporte` | Spinner de Progreso | No | Indicador durante la compilación del archivo binario. | Se muestra activo en la cabecera mientras se genera la descarga. | ✅ Entregado |
| `tstNotificacionDescarga` | Notificación Toast | No | Alerta flotante informando la generación exitosa. | Muestra confirmación al completarse la descarga del reporte. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Exportación y visualización restringida a perfiles autorizados con Permiso DB ID 65. | Seguridad |
| `RN-GLO-002` | Trazabilidad y Auditoría Pasiva | Toda exportación masiva registra estampa de auditoría (usuario, timestamp, filtros). | Auditoría Pasiva |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja opera como un tablero de solo lectura sin botones de fila ni hipervínculos. | Poka-Yoke de Interfaz |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Auditoría:**
  * `MSG-FIJ-742`: `"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."` (Falta de permiso).
  * `MSG-FIJ-746`: `"Consulta de órdenes de Planta Interna en ejecución completada con éxito."` (Recuperación conforme).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnPantallaCompleta` (Modo Pantalla Completa):**
  * *Función Operativa:* Maximizar el espacio útil en pantalla para auditorías con múltiples columnas.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Alterna dinámicamente entre modo pantalla completa y vista estándar mediante la API Fullscreen del navegador.
  * *Feedback Visual al Usuario:* Alterna el ícono entre expandir y contraer.

* **`btnExportarExcel` y `btnExportarCsv` (Exportación Masiva de Datos):**
  * *Función Operativa:* Proveer archivos estructurados con las 11 columnas operativas para conciliación contable.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el botón correspondiente.
  * *Validación y Reglas Asociadas:* Exporta el set completo filtrado (no solo la página activa de 15 registros). Registra estampa de auditoría en backend.
  * *Feedback Visual al Usuario:* Muestra spinner `spnExportacionReporte` y genera la descarga directa del archivo en el navegador.

* **Blindaje de la Tabla (Cero Hipervínculos):**
  * *Función Operativa:* Asegurar que la grilla funcione estrictamente como visor de consulta pasiva.
  * *Validación y Reglas Asociadas:* No existen botones de acción en las celdas ni enlaces clickeables en el código de Itemplan (`RN-FIJ-017`).
  * *Feedback Visual al Usuario:* Cursors de texto estándar, sin resaltados interactivos en las filas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Barra de herramientas de cabecera alineada a la derecha con botones utilitarios compactos (`mat-icon-button`).
* **Manejo de Estado Reactivo:** Servicio `ExportacionService` gestiona la llamada `Blob` hacia el endpoint backend transmitiendo los parámetros de filtrado actuales.
* **Flujo de Interacción:**
  1. El gestor o auditor visualiza la grilla con 15 registros por página.
  2. Pulsa `btnPantallaCompleta` para auditar holgadamente todas las columnas.
  3. Hace clic en `btnExportarExcel`.
  4. El sistema compila el universo completo de registros filtrados y descarga el archivo `.xlsx`.
  5. El usuario abre el archivo localmente para su control y conciliación financiera.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-251 @smoke @happy_path
Escenario: Exportación exitosa de órdenes de auditoría a formato Excel
  Dado que el auditor visualiza 45 registros filtrados en la Bandeja PTR Interna Pendiente
  Cuando presiona el botón "btnExportarExcel"
  Entonces el sistema compila los 45 registros correspondientes al universo filtrado
  Y genera y descarga un archivo ".xlsx" conteniendo las 11 columnas operativas de la grilla
  Y preserva la exactitud de los importes decimales de COSTO MAT, COSTO MO y TOTAL
  Y registra la estampa de auditoría pasiva en los logs de seguridad.

@HU-FIJ-251 @happy_path @csv_export
Escenario: Exportación a archivo delimitado por comas (CSV)
  Dado que el usuario requiere procesar los datos en una herramienta analítica externa
  Cuando pulsa "btnExportarCsv"
  Entonces el sistema descarga el archivo ".csv" con codificación UTF-8 sin pérdida de tildes ni caracteres especiales.

@HU-FIJ-251 @alternative @fullscreen
Escenario: Alternancia a modo pantalla completa
  Dado que el usuario se encuentra en la vista estándar de la bandeja
  Cuando hace clic en "btnPantallaCompleta"
  Entonces el contenedor de la grilla se expande a la resolución completa del monitor
  Y al hacer clic nuevamente retorna a la vista original.
```\n