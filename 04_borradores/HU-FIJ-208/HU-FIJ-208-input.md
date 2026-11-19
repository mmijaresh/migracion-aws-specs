---
id: "HU-FIJ-208"
title: "Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-207"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-025"
legacy_reference:
  route: "/liquiOpex"
  permission_db_id: 296
  endpoint: "controllers/cf_gestion_vr/C_gestion_vr.php::exportarMaterialesOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-208`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-208` (✅ Entregado)
* **Título de la Historia:** Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02 (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación OPEX (`/liquiOpex`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados con Permiso DB ID 296) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Presionar el botón inferior de la columna ACCIÓN (icono de evidencias/descarga) para generar y descargar inmediatamente en el navegador una hoja de cálculo en formato Excel (`.xlsx`) que consolide los materiales valorizados de la PTR seleccionada con 12 columnas estandarizadas y Centro logístico fijo `PR02`, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar exhaustivamente la cuantía de materiales, validar el cruce de almacén por Jefatura y EECC, y verificar que los costos totales concuerden con las partidas autorizadas antes de comprometer el presupuesto y asignar el Vale de Reserva. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 296 (`fija:opex:approve`, `fija:materiales:audit`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145)
  * `TERRITORIO_PEX_GESTOR` (ID: 124)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126)
  * `DESPLIEGUE_SOPORTE` (ID: 106)
  * `TI_SOPORTE` (ID: 149)
* **Segregación de Funciones (SoD):** Contratistas EECC estrictamente excluidos de la generación de reportes de auditoría interna de materiales.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:materiales:audit`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Control `btnDescargarMateriales` habilitado únicamente si el usuario cuenta con el scope `fija:materiales:audit`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/opex/po/{codigoPo}/materiales/exportar` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:materiales:audit')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La auditoría previa de materiales es un paso crítico en la gestión de Planta Fija. Las órdenes OPEX involucran materiales que serán despachados desde almacenes centrales bajo el Centro Logístico `PR02`. El gestor debe descargar el archivo Excel para corroborar códigos SAP, descripciones, cantidades y montos totales formulados.
* **Paso previo en la operación:** El gestor localizó la orden de trabajo en la grilla principal de la bandeja OPEX (`HU-FIJ-207`).
* **Paso posterior en la operación:** Con la confirmación de materiales auditados, el gestor procede a la apertura del modal para ingresar el Vale de Reserva (`HU-FIJ-209`).
* **Premisas de Estado:** La orden debe contar con detalle de partidas de materiales registrado en base de datos.
* 🚫 **Fuera de Alcance:** La modificación de cantidades o partidas en el Excel (es un reporte de solo lectura), la edición de materiales en plataforma y la emisión del Vale de Reserva.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnDescargarMateriales` | Botón Interactivo en Fila | Sí | Dispara solicitud de descarga Excel, onClick | Emite petición asíncrona al backend, muestra spinner en fila y descarga archivo | ✅ Entregado |
| `lblItemPlan` | Columna Reporte Excel | Sí | Identificador de la obra auditada | 13 caracteres alfanuméricos | ✅ Entregado |
| `lblEstadoPlan` | Columna Reporte Excel | Sí | Estado del ItemPlan matriz | Valor `En Aprobación` | ✅ Entregado |
| `lblProyecto` | Columna Reporte Excel | Sí | Macroproyecto de inversión | Solo lectura | ✅ Entregado |
| `lblSubProyecto` | Columna Reporte Excel | Sí | Subproyecto técnico | Solo lectura | ✅ Entregado |
| `lblFase` | Columna Reporte Excel | Sí | Año operativo en curso | 4 dígitos numéricos (ej. 2026) | ✅ Entregado |
| `lblPtr` | Columna Reporte Excel | Sí | Código de la orden PTR | Alfanumérico unívoco | ✅ Entregado |
| `lblCodigoMaterial` | Columna Reporte Excel | Sí | Código SAP oficial del material | Numérico / alfanumérico SAP | ✅ Entregado |
| `lblDescMaterial` | Columna Reporte Excel | Sí | Descripción técnica homologada | Texto descriptivo | ✅ Entregado |
| `lblCostoMaterial` | Columna Reporte Excel | Sí | Precio unitario del material | Numérico decimal con 2 decimales | ✅ Entregado |
| `lblCantIngresada` | Columna Reporte Excel | Sí | Unidades requeridas de material | Numérico entero o decimal según unidad de medida | ✅ Entregado |
| `lblTotalFormulado` | Columna Reporte Excel | Sí | Costo total del ítem | Campo formulado: `CANTIDAD * COSTO_UNITARIO` | ✅ Entregado |
| `lblCentroLogistico` | Columna Reporte Excel | Sí | Centro de distribución logístico | **Fijo operacional: `PR02`** (Catálogo de Almacenes) | ✅ Entregado |
| `tstErrorDescarga` | Notificación Flotante | No | Alerta ante fallas de generación | Muestra mensaje de error sin recargar la página | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan y PTR exportados en el Excel son inmutables y corresponden fielmente a los registros en base de datos. | Integridad |
| `RN-GLO-002` | Autenticación y Autorización RBAC | La invocación al endpoint de exportación exige token JWT con scope `fija:materiales:audit`. | Bloqueante |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Solo se permite la exportación de órdenes activas asociadas a obras válidas. | Bloqueante |
| `RN-FIJ-025` | Trazabilidad y Auditoría Transaccional | El evento de descarga de evidencias de materiales puede ser registrado en la bitácora de observabilidad técnica. | Auditoría |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-601`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-FIJ-608`: `"Error al generar el reporte de materiales de la orden seleccionada."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnDescargarMateriales` (Botón Inferior de ACCIÓN en Grilla):**
  * *Función Operativa:* Solicita al microservicio de liquidaciones la generación al vuelo del reporte binario de materiales vinculado a la orden de trabajo de la fila pulsada.
  * *Evento Disparador:* `onClick`. Pasa los identificadores `{codigoPo, itemplan, idEmpresaColab}` en la cabecera de la petición.
  * *Comportamiento Reactivo:* Despliega un micro-spinner en el propio botón durante la generación del stream binario. Una vez recibido el blob, dispara la descarga nativa mediante `window.URL.createObjectURL` asignando el nombre `Materiales_PTR_[CODIGO_PO].xlsx`.
  * *Manejo de Errores:* Si el servidor responde con error HTTP (500/504), captura la excepción y presenta la notificación Toast `MSG-FIJ-608` sin afectar la continuidad operativa en la grilla.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Generación sin Recarga de Página:** La descarga ocurre de forma totalmente asíncrona mediante un servicio Angular HttpClient configurado con `responseType: 'blob'`. La tabla principal permanece interactiva sin congelar la navegación del gestor.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-208 @smoke @happy_path
Escenario: Descarga exitosa del reporte de materiales en formato Excel (.xlsx)
  Dado que el Gestor TDP visualiza una orden PTR en la grilla "/liquiOpex"
  Cuando hace clic en el botón inferior "btnDescargarMateriales" de la fila
  Entonces el sistema procesa la exportación y descarga automáticamente el archivo "Materiales_PTR_[CODIGO_PO].xlsx"
  Y el archivo contiene exactamente las 12 columnas oficiales de auditoría
  Y la columna CENTRO refleja el valor constante "PR02"
  Y la columna TOTAL refleja la multiplicación exacta de CANT. INGRESADA por COSTO MATERIAL.

@HU-FIJ-208 @negative @error_backend
Escenario: Manejo de error por falla en la generación del archivo Excel
  Dado que el servicio backend experimenta una interrupción transitoria o timeout
  Cuando el gestor presiona "btnDescargarMateriales"
  Entonces el sistema intercepta la excepción HTTP
  Y despliega la notificación Toast con el mensaje oficial "MSG-FIJ-608"
  Y la grilla principal permanece inalterada y operable.

@HU-FIJ-208 @security @sod
Escenario: Intento de invocación no autorizada desde rol sin scope
  Dado que una petición HTTP al endpoint de exportación no incluye el scope "fija:materiales:audit"
  Cuando el API Gateway evalúa el token JWT
  Entonces rechaza la petición con código HTTP 403 Forbidden
  Y bloquea la descarga del stream binario.
```
