---
id: "HU-FIJ-207"
title: "Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (liquiOpex)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
legacy_reference:
  route: "/liquiOpex"
  permission_db_id: 296
  endpoint: "controllers/cf_gestion_vr/C_gestion_vr.php::liquiOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-207`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-207` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (`liquiOpex`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación OPEX (`/liquiOpex`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Visualizar de manera centralizada la grilla interactiva de 14 columnas (iniciando con la columna normalizada "ACCIÓN" que contiene los accesos directos para aprobación con Vale de Reserva y descarga de detalle de materiales en Excel) con todas las órdenes de trabajo (PTR/PO) de materiales pertenecientes a proyectos OPEX en estado estrictamente "Pre-aprobado" (`estado_po = 2`) vinculadas a ItemPlans en cualquier estado operativo no posterior a "En Obra", aplicando filtros en tiempo real mediante el buscador dinámico, configurando el volumen de paginación y utilizando controles utilitarios de impresión y exportación, (✅ Entregado)
* **Valor / Beneficio (Para):** Priorizar, auditar y fiscalizar de forma inmediata las órdenes de materiales que requieren aprobación financiera y técnica antes de su ejecución física en campo, evitando cuellos de botella en la asignación de recursos operativos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles autorizados con Permiso DB ID 296 (`fija:opex:approve`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145 - Operador Principal)
  * `TERRITORIO_PEX_GESTOR` (ID: 124 - Gestor Territorial)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150 - Certificador PEX)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151 - Operaciones HFC)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126 - Soporte Zonal)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
* **Segregación de Funciones (SoD):** Bloqueo perimetral HTTP 403 Forbidden para usuarios de Empresas Colaboradoras (ej. `TERRITORIO_INGENIERIA_CONTRATAS` ID 127). Las contratas tienen prohibida la visualización de esta bandeja.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:opex:approve`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:jefatura` (restringe a órdenes de su demarcación territorial territorial si aplica).
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado mediante directiva `*hasPermission="'fija:opex:approve'"`. Si no cuenta con el permiso, redirige a la vista de acceso denegado mostrando `MSG-FIJ-607`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PreAuthorize("hasAuthority('SCOPE_fija:opex:approve')")`. Retorna HTTP 403 ante token no autorizado.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Las obras financiadas bajo gasto operativo (OPEX) requieren un control riguroso de imputación a Centros de Costo (CECO), Cuentas Contables y Áreas Funcionales. Esta bandeja centraliza las PTRs de materiales que ya fueron generadas por diseño o contratas y aguardan la auditoría de Integratel para liberar su pase a obra.
* **Paso previo en la operación:** La orden de materiales (PTR) vinculada al ItemPlan OPEX (en cualquier estado no posterior a `"En Obra"`) completó satisfactoriamente su pre-aprobación en la bandeja correspondiente, alcanzando el estado "Pre-aprobado" (`estado_po = 2`).
* **Paso posterior en la operación:** El gestor audita los materiales descargando el Excel (`HU-FIJ-208`) o procede a capturar el Vale de Reserva (`HU-FIJ-209`) para aprobar formalmente la orden (`HU-FIJ-210`).
* **Premisas de Estado (NO confundir estado de PTR/PO con estado de ItemPlan):**
  * Estado de la PTR/PO: estrictamente `Pre-aprobado` (`estado_po = 2`), siendo la condición mandatoria de elegibilidad para la aprobación y asignación de Vale de Reserva.
  * Estado del ItemPlan matriz: **cualquier estado operativo que no sea posterior a `"En Obra"`** (ej. `Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`). El estado `"En Aprobación"` **NO es obligatorio**, dado que recién al pasar el ItemPlan a **`"Pre-Liquidado"`** el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
  * Tipo de área de la orden: Materiales (`MAT` / `flg_tipo_area = 1`).
* 🚫 **Fuera de Alcance:** La aprobación transaccional del Vale de Reserva (cubierta en `HU-FIJ-209` y `HU-FIJ-210`), la descarga del detalle de materiales en Excel (cubierta en `HU-FIJ-208`), y la gestión de proyectos de inversión CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Captura texto libre, dispara onInput / debounce 300ms | Filtra en memoria del cliente en tiempo real sobre las 14 columnas de la tabla | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Selector de filas por vista, dispara onChange | Opciones: 15 (defecto), 30, 45, Todo. Recalcula la paginación activa | ✅ Entregado |
| `btnPrint` | Botón de Acción | No | Genera vista de impresión, dispara onClick | Abre el cuadro de diálogo de impresión del navegador con estilos CSS de reporte | ✅ Entregado |
| `btnFullScreen` | Botón de Acción | No | Alterna modo pantalla completa, dispara onClick | Maximiza el contenedor de la grilla ocultando barras laterales | ✅ Entregado |
| `btnExportExcel` | Botón de Acción | No | Exporta grilla activa, dispara onClick | Descarga archivo `.xlsx` con los registros filtrados en la vista actual | ✅ Entregado |
| `btnExportCsv` | Botón de Acción | No | Exporta grilla activa, dispara onClick | Descarga archivo `.csv` delimitado por comas con los registros visibles | ✅ Entregado |
| `tblAprobacionOpex` | Grilla DataTable | Sí | Despliega registros de órdenes OPEX, ordenamiento reactivo | Grilla interactiva de 14 columnas con scroll horizontal y sorting por cabecera | ✅ Entregado |
| `colAccion` / `pnlAccion` | Columna de Tabla / Celda | Sí | Columna 1 de la tabla. En el AS IS la cabecera se mostraba vacía; en el TO BE se titula formalmente como **"ACCIÓN"**. Contiene dos botones operativos interactivos por registro | Columna fija anclada a la izquierda con diseño dual de botones (`btnAprobarVr` superior y `btnDescargarEvidencia` inferior) | ✅ Entregado |
| `btnAprobarVr` | Botón de Acción / Ícono | Sí | Botón superior de la columna ACCIÓN: Inicia el flujo de aprobación formal de la orden OPEX. Dispara `onClick` | Abre la ventana modal `mdlIngresoVR` para captura y validación del Vale de Reserva de 7 dígitos numéricos (`HU-FIJ-209`). Disponible para gestores TDP | ✅ Entregado |
| `btnDescargarEvidencia` | Botón de Acción / Ícono | Sí | Botón inferior de la columna ACCIÓN: Dispara la descarga del reporte de materiales de la PTR en Excel. Dispara `onClick` | Ejecuta llamada asíncrona al backend y descarga archivo `.xlsx` de 12 columnas con Centro logístico fijo `PR02` (`HU-FIJ-208`) | ✅ Entregado |
| `lblProyecto` | Etiqueta / Texto | Sí | Muestra el nombre del macroproyecto | Columna 2 de la tabla: Solo lectura | ✅ Entregado |
| `lblSubProyecto` | Etiqueta / Texto | Sí | Muestra el nombre del subproyecto técnico | Columna 3 de la tabla: Solo lectura | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra el código de obra (13 car.) | Columna 4 de la tabla: Solo lectura, formato `XX-XXXXXXXXXX` | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Muestra el código correlativo de PTR/PO | Columna 5 de la tabla: Solo lectura | ✅ Entregado |
| `lblCostoTotal` | Etiqueta / Moneda | Sí | Muestra el importe económico total | Columna 6 de la tabla: Formateado en moneda nacional (`S/ #,##0.00`) | ✅ Entregado |
| `bdgEstadoPo` | Badge de Estado | Sí | Presenta el estado de la PTR | Columna 7: Badge distintivo (`Pre-aprobado` / `estado_po = 2`) | ✅ Entregado |
| `lblEstacion` | Etiqueta / Texto | Sí | Tipología de infraestructura intervenida | Columna 8: FO, COAXIAL, FUENTE, etc. | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Razón social de la contratista | Columna 9: Solo lectura | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Año operativo en curso | Columna 10: Solo lectura (ej. 2026) | ✅ Entregado |
| `bdgSituacion` | Badge Informativo | Sí | Situación presupuestal de la orden | Columna 11: `CON PRESUPUESTO`, `SIN PRESUPUESTO` | ✅ Entregado |
| `lblCeco` | Etiqueta / Texto | Sí | Código de Centro de Costo OPEX | Columna 12: Solo lectura | ✅ Entregado |
| `lblCuenta` | Etiqueta / Texto | Sí | Cuenta contable financiera imputada | Columna 13: Solo lectura | ✅ Entregado |
| `lblAreaFuncional` | Etiqueta / Texto | Sí | Código de Área Funcional OPEX | Columna 14: Solo lectura | ✅ Entregado |
| `spnCargaBandeja` | Indicador de Carga | No | Muestra spinner mientras consulta el backend | Bloquea la interacción durante la carga asíncrona de datos | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores y Secuencia de Estados | La consulta recupera órdenes vinculadas a ItemPlans cuyo estado operativo no sea posterior a "En Obra". Los códigos de ItemPlan y PTR/PO son inmutables. | Bloqueante |
| `RN-GLO-002` | Autenticación y Autorización RBAC / JWT | Acceso restringido exclusivamente a usuarios con rol TDP y scope `fija:opex:approve`. | Bloqueante |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden PTR/PO asociada debe encontrarse estrictamente en estado "Pre-aprobado" (`2`) y el ItemPlan matriz en cualquier estado operativo no posterior a "En Obra" (no es obligatorio que el ItemPlan esté en "En Aprobación"; "Pre-Liquidado" valida que no existan VR ni materiales pendientes). | Bloqueante |
| `RN-FIJ-005` | Verificación y Reserva Presupuestal OPEX | Solo se listan órdenes del tipo materiales (`MAT`) imputadas a bolsas financieras OPEX. | Visualización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-601`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-FIJ-607`: `"Acceso denegado: El usuario no cuenta con atribuciones para operar la Bandeja de Aprobación OPEX."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`colAccion` / Columna 1 de la Grilla (Normalización de Cabecera "ACCIÓN"):**
  * *Contexto AS IS vs TO BE:* En la interfaz legacy (AS IS), la cabecera de la primera columna se encontraba visualmente vacía (sin texto identificador). Para el modelo objetivo (TO BE), se estandariza obligatoriamente con el título formal **`"ACCIÓN"`**, garantizando accesibilidad y consistencia con las directivas de diseño de Angular Material.
  * *Disposición UI:* Celda fija anclada a la izquierda que aloja dos botones operativos interactivos (`btnAprobarVr` superior y `btnDescargarEvidencia` inferior).
* **`btnAprobarVr` (Botón de Aprobación y Asignación de VR - Superior):**
  * *Función Operativa:* Iniciar el trámite de validación y pase a obra de la orden de materiales OPEX seleccionada.
  * *Evento Disparador:* `onClick`.
  * *Validación y Reglas Asociadas:* Permite abrir el modal `mdlIngresoVR` para el ingreso del Vale de Reserva de exactamente 7 dígitos numéricos (`RN-FIJ-023` / `HU-FIJ-209`).
  * *Feedback Visual:* Ícono interactivo representativo con tooltip explicativo *"Aprobar y Asignar Vale de Reserva"*.
* **`btnDescargarEvidencia` (Botón de Descarga de Evidencias de Materiales - Inferior):**
  * *Función Operativa:* Solicitar al backend la extracción y generación asíncrona del detalle consolidado de materiales y partidas asociados a la PTR/PO seleccionada.
  * *Evento Disparador:* `onClick`.
  * *Validación y Reglas Asociadas:* Despacha la descarga automática del archivo Excel (`.xlsx`) estructurado con 12 columnas normalizadas y Centro logístico fijo `PR02` (`HU-FIJ-208`).
  * *Feedback Visual:* Ícono interactivo de descarga con tooltip *"Descargar Detalle de Materiales (.xlsx)"*, mostrando micro-spinner en el botón durante la generación del stream binario.
* **`txtBuscarRegistros` (Input de Búsqueda Rápida):**
  * *Función Operativa:* Permite al gestor filtrar dinámicamente cualquier registro visible por coincidencia de texto en Itemplan, PTR, EECC, CECO o Subproyecto.
  * *Evento Disparador:* `onInput` con operador reactivo `debounceTime(300)` para optimizar el rendimiento.
  * *Feedback Visual:* Si no existen coincidencias, la tabla despliega la fila informativa con el texto: *"No se encontraron registros coincidentes"*.
* **`cboPaginacion` (Selector de Filas por Página):**
  * *Función Operativa:* Alterna el tamaño de página entre 15, 30, 45 filas o renderizado completo ("Todo").
  * *Evento Disparador:* `onChange`. Actualiza dinámicamente la vista y la numeración del pie de página.
* **`tblAprobacionOpex` (Grilla DataTable de 14 Columnas):**
  * *Función Operativa:* Matriz central que presenta el expediente completo de cada orden OPEX pendiente de asignación de Vale de Reserva.
  * *Comportamiento Reactivo:* Permite ordenamiento ascendente/descendente en cabeceras de columnas numéricas y alfanuméricas. La primera columna (`ACCIÓN`) mantiene anclados los botones operativos de descarga y aprobación.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Contenedor principal responsive basado en Angular Material (`mat-card`), con barra de herramientas superior para búsqueda y utilitarios, grilla central paginada (`mat-table`) y pie de tabla informativo con contador de registros totales.
* **Manejo de Estado Reactivo:** Implementación mediante `Signals` y `BehaviorSubject` para almacenar el dataset cargado y aplicar transformaciones de filtrado y ordenamiento en cliente sin llamadas redundantes al servidor.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-207 @smoke @happy_path
Escenario: Carga y renderizado exitoso de la grilla de aprobación OPEX con cabecera ACCIÓN
  Dado que un Gestor de Integratel (TDP) con permiso DB 296 y scope "fija:opex:approve" accede a la ruta "/liquiOpex"
  Cuando la bandeja finaliza su consulta asíncrona al backend
  Entonces el sistema renderiza la grilla "tblAprobacionOpex" con exactamente 14 columnas
  Y la primera columna se titula formalmente como "ACCIÓN" (sustituyendo la cabecera vacía del AS IS)
  Y cada fila presenta los dos botones operativos interactivos "btnAprobarVr" y "btnDescargarEvidencia"
  Y presenta las órdenes en estado estrictamente "Pre-aprobado" (`estado_po = 2`) pertenecientes a ItemPlans en cualquier estado operativo no posterior a "En Obra"
  Y el selector "cboPaginacion" se inicializa en "15 Registros".

@HU-FIJ-207 @happy_path @search
Escenario: Filtrado en tiempo real con buscador dinámico
  Dado que la bandeja muestra múltiples registros en la grilla
  Cuando el gestor digita "26-00012345678" en el campo "txtBuscarRegistros"
  Entonces la tabla filtra de manera inmediata mostrando únicamente las filas que coincidan con dicho ItemPlan
  Y recalcula el total de filas visibles.

@HU-FIJ-207 @negative @security
Escenario: Bloqueo de acceso perimetral para usuarios de contratas (EECC)
  Dado que un usuario perteneciente a una Empresa Colaboradora intenta ingresar a "/liquiOpex"
  Cuando el sistema valida sus credenciales y scopes JWT
  Entonces el API Gateway intercepta la petición retornando HTTP 403 Forbidden
  Y el frontend redirige a la vista de error mostrando el mensaje oficial "MSG-FIJ-607".

@HU-FIJ-207 @alternative @pagination
Escenario: Modificación del tamaño de página a renderizado completo
  Dado que el gestor visualiza la grilla paginada a 15 registros
  Cuando selecciona la opción "Todo" en el combo "cboPaginacion"
  Entonces la grilla expande la visualización renderizando la totalidad de registros coincidentes sin paginador.
```
