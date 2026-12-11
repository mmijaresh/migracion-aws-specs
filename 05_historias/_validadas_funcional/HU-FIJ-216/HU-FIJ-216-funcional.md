---
id: "HU-FIJ-216"
title: "Especificación Funcional: Modal de Consulta y Auditoría Granular de Materiales por Solicitud de VR"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-215"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-216 — Especificación Funcional: Modal de Consulta y Auditoría Granular de Materiales por Solicitud de VR

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja Atención Solicitud VR (`/getBandejaAtencionSolicitud`)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) acreditado,
* **Quiero:** Hacer clic en el botón de acción de una solicitud en la grilla principal (ícono de herramienta / llave inglesa en columna ACCIÓN), abrir la ventana modal interactiva "CONSULTA" con el subtítulo dinámico del ItemPlan y examinar la tabla interna de 9 columnas que detalla el código de la PO/PTR, el código de la solicitud de VR (`CÓDIGO`), el código SAP y descripción del material, las cantidades solicitadas y finales, el tipo de movimiento, el sustento técnico de rechazo en la columna DESCRIPCIÓN y el veredicto individual (VALIDADO, PENDIENTE, RECHAZADO),
* **Para:** Auditar minuciosamente partida por partida la resolución tomada sobre cada material, permitiendo a la contrata conocer la justificación formal ante ítems denegados y a Integratel validar la consistencia de los metrados aprobados sin alterar datos de la orden.

---

## 2. Contexto Operativo y Alcance de Negocio

Una solicitud de Vale de Reserva puede agrupar múltiples materiales y operaciones distintas (ej. adicionar metraje de fibra óptica y devolver herrajes sobrantes). Para comprender por qué una solicitud resultó con estado consolidado de `ATENCIÓN PARCIAL` o `ATENCIÓN RECHAZADA`, el usuario requiere una vista granular donde cada partida exponga su veredicto individual y la justificación explícita ingresada por el validador de Integratel.

### 2.1 Premisas Operativas de Estado y Gobernanza
* **Naturaleza Estrictamente Read-Only:** El modal `mdlConsultaDetalle` no expone inputs editables, botones de guardar, validar ni rechazar. Su función es 100% de inspección, consulta y auditoría.
* **Trazabilidad Obligatoria de Rechazos (`RN-FIJ-027`):** Todo ítem que haya recibido el veredicto `RECHAZADO` debe contener en la columna `DESCRIPCIÓN` el sustento técnico registrado por el validador (ej. *"Excede metrado de ingeniería aprobado"*), garantizando transparencia hacia la contrata.
* **Segregación de Tenencia:** Si el usuario es de contrata, la solicitud auditada debe pertenecer forzosamente a su empresa colaboradora (`idEmpresaColabSession`).

### 2.2 Alcance de la Microhistoria `HU-FIJ-216`:
* **Dentro del Alcance:**
  * Disparo de la apertura modal al hacer clic en el botón de la columna ACCIÓN (`btnConsultarDetalle`, ícono de llave inglesa / herramienta) en la grilla `/getBandejaAtencionSolicitud` (`HU-FIJ-215`).
  * Despliegue de la ventana modal centrada `mdlConsultaDetalle` con backdrop atenuado y bloqueo de interacción con la grilla de fondo.
  * Encabezado institucional con título principal `"CONSULTA"` y subtítulo dinámico `"Itemplan: [CÓDIGO_ITEMPLAN]"` (ej. `Itemplan: 26-9425212545`).
  * Barra de herramientas internas con buscador reactivo rápido (`txtBuscarRegistrosModal`), selector de filas (15 por defecto, 30, 45, Todo) y botones de exportación a Excel, CSV e impresión.
  * Despliegue de la tabla interna de **9 columnas oficiales** (`tblDetalleMateriales` corroborada en `assets/Consulta.png`):
    1. `PTR`: Código de la orden asociada (ej. `2026-1951300004`).
    2. `CÓDIGO`: Identificador correlativo unívoco de la solicitud de Vale de Reserva (ej. `201936016`).
    3. `CÓDIGO MATERIAL`: Código maestro de catálogo SAP (ej. `10402530107`).
    4. `MATERIAL`: Denominación técnica normalizada del material.
    5. `CANTIDAD SOLICITUD`: Volumen físico registrado en la solicitud original.
    6. `CANTIDAD FINAL`: Volumen físico autorizado o resultante tras la evaluación.
    7. `TIPO SOLICITUD`: Operación específica del ítem (`ADICIONAR`, `DEVOLUCION`, `MODIFICAR`).
    8. `DESCRIPCIÓN`: Sustento técnico del validador para ítems rechazados (`RN-FIJ-027`).
    9. `VALIDADO`: Badge de veredicto individual (`VALIDADO`, `PENDIENTE`, `RECHAZADO`).
  * Botón inferior `"Cerrar"` (`btnCerrarModal`) o tecla `ESC` para cierre limpio y retorno del foco a la grilla principal sin mutaciones de estado.
* **Fuera del Alcance:**
  * La alteración de cantidades o veredictos de los materiales (gobernada en la Bandeja Solicitud VR).
  * La edición de la solicitud de Vale de Reserva.
  * La imputación presupuestal en SAP.

---

## 3. Gobernanza, Perfilamiento SoD y Matriz de Roles

La consulta granular de materiales está habilitada para perfiles de contrata e Integratel bajo el Permiso DB ID 129.

### 3.1 Perfiles Oficiales Autorizados (Permiso DB 129 - SSOT)

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia Funcional | Nivel de Visibilidad | Scopes JWT Target |
|:---:|:---|:---|:---:|---|
| `127` | `TERRITORIO_INGENIERIA_CONTRATAS` | Contratistas EECC | Restringido a solicitudes de su contrata | `fija:materiales:read` |
| `145` | `TERRITORIO_INGENIERIA_GESTOR` | Territorio e Ingeniería PEX | Nacional / Multi-contrata | `fija:materiales:read` |
| `126` | `TERRITORIO_INGENIERIA_SOPORTE` | Territorio e Ingeniería PEX | Zonal / Territorial TDP | `fija:materiales:read` |
| `106` | `DESPLIEGUE_SOPORTE` | Despliegue Red Fija y Móvil | Nacional TDP | `fija:materiales:read` |
| `149` | `TI_SOPORTE` | Soporte, Auditoría y SoD | Global / Auditoría TI | `fija:materiales:read`, `fija:system:audit` |
| `4` | `ADMINISTRADOR` | Administración y Seguridad | Global Irrestricto | `fija:materiales:read`, `fija:admin:global` |
| `45` | `CAP` | Control Presupuestal / Auditoría | Nacional de Consulta | `fija:materiales:read` |

---

## 4. Diagrama de Navegación e Interacción Operativa

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo desde Grilla Principal (/getBandejaAtencionSolicitud)"]
        A(["🟢 Usuario localiza solicitud en grilla principal (HU-FIJ-215)"]) --> B["Clic en botón con ícono de llave inglesa en ACCIÓN (btnConsultarDetalle)"]
        B --> C["Frontend captura codigo_solicitud e itemplan"]
    end

    subgraph S2 ["2. Carga y Despliegue de Modal de Consulta"]
        C --> D["Petición GET /api/v1/fija/gestion-vr/atencion-solicitudes/{codigo_solicitud}/materiales"]
        D --> E{"¿Petición exitosa 200 OK?"}
        E -- "No" --> F["Muestra Toast de error MSG-FIJ-626: 'Error al cargar el detalle'"]
        E -- "Sí" --> G["Abre modal mdlConsultaDetalle con título 'CONSULTA'"]
        G --> H["Exhibe subtítulo dinámico 'Itemplan: [CÓDIGO_ITEMPLAN]'"]
        H --> I["Puebla tabla interna tblDetalleMateriales con 9 columnas (Consulta.png)"]
    end

    subgraph S3 ["3. Auditoría y Cierre Limpio"]
        I --> J["Operador audita veredicto individual (VALIDADO, PENDIENTE, RECHAZADO)"]
        J --> K["Si ítem es RECHAZADO: inspecciona sustento en columna DESCRIPCIÓN"]
        K --> L{"¿Acción de Cierre?"}
        L -- "Clic en Cerrar o ESC" --> M["btnCerrarModal: Cierra modal limpiamente"]
        M --> N(["🟢 Retorno a grilla principal sin alteración de datos"])
    end
```

---

## 5. Descripción del Requerimiento y Matriz de Controles UI

### 5.1 Catálogo de Elementos e Identificadores de Pantalla

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `mdlConsultaDetalle` | Diálogo Modal Emergente | Sí | Contenedor principal de consulta de materiales. | Modal centrado con fondo atenuado y scroll interno independiente. |
| `lblTituloModal` | Etiqueta / Texto | Sí | Título estático de cabecera. | Muestra texto fijo: **`"CONSULTA"`**. |
| `lblSubtituloItemplan` | Etiqueta / Texto | Sí | Subtítulo dinámico con código de obra. | Formato: **`"Itemplan: [CÓDIGO_ITEMPLAN]"`** (ej. `Itemplan: 26-9425212545`). |
| `txtBuscarRegistrosModal` | Cuadro de Texto / Input | No | Buscador rápido interno, dispara `onInput`. | Filtra partidas de materiales en memoria cliente con debounce 300 ms. |
| `cboPaginacionModal` | Selector Desplegable | Sí | Cambia filas visibles, dispara `onChange`. | Opciones: 15 (defecto), 30, 45, Todo. |
| `btnPrintModal` | Botón de Acción | No | Imprime grilla interna, dispara `onClick`. | Abre diálogo de impresión del navegador enfocado en el contenido modal. |
| `btnFullScreenModal` | Botón de Acción | No | Maximiza modal, dispara `onClick`. | Alterna tamaño completo del modal en pantalla. |
| `btnExportExcelModal` | Botón de Acción | No | Exporta detalle a Excel, dispara `onClick`. | Genera y descarga archivo `.xlsx` con las partidas visibles. |
| `btnExportCsvModal` | Botón de Acción | No | Exporta detalle a CSV, dispara `onClick`. | Genera y descarga archivo `.csv` con las partidas. |
| `tblDetalleMateriales` | Grilla DataTable Interna | Sí | Despliega partidas de la solicitud, ordenamiento reactivo. | Tabla interactiva de 9 columnas en solo lectura (`assets/Consulta.png`). |
| `btnCerrarModal` | Botón de Acción Secundario | Sí | Cierra ventana modal, dispara `onClick`. | Cierra `mdlConsultaDetalle` y retorna a la grilla principal sin cambios. |

### 5.2 Estructura Integral de Columnas de la Tabla Interna (9 Columnas)

| N° | Columna del Modal | Tipo de Dato | Valor / Ejemplo | Justificación y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`PTR`** | Alfanumérico | `2026-1951300004` | Código correlativo de la orden asociada (`lblPtr`). |
| **2** | **`CÓDIGO`** | Alfanumérico | `201936016` | Identificador unívoco de la solicitud de Vale de Reserva (`lblCodigo`, corroborado en `assets/Consulta.png`). |
| **3** | **`CÓDIGO MATERIAL`** | Alfanumérico (SAP) | `10402530107` | Código de catálogo maestro SAP del material (`lblCodigoMaterial`). |
| **4** | **`MATERIAL`** | Texto descriptivo | `cable f.opt.monomodo kp 32 fibras` | Descripción técnica normalizada del material (`lblMaterial`). |
| **5** | **`CANTIDAD SOLICITUD`** | Numérico Decimal | `450` | Volumen físico registrado en la solicitud original (`lblCantidadSolicitada`). |
| **6** | **`CANTIDAD FINAL`** | Numérico Decimal | `1200` | Volumen físico resultante tras la evaluación técnica (`lblCantidadFinal`). |
| **7** | **`TIPO SOLICITUD`** | Texto | `ADICIONAR`, `DEVOLUCION`, `MODIFICAR` | Movimiento específico correspondiente al ítem individual (`lblTipoSolicitud`). |
| **8** | **`DESCRIPCIÓN`** | Texto (Solo lectura) | Sustento de rechazo o notas | **Exhibe obligatoriamente el motivo técnico ingresado por el validador para ítems rechazados (`lblDescripcion`, `RN-FIJ-027`).** |
| **9** | **`VALIDADO`** | Badge de Texto | `VALIDADO`, `PENDIENTE`, `RECHAZADO` | **Veredicto individual del material (`bdgValidado`, `RN-FIJ-026`).** |

---

## 6. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Integridad | **Inmutabilidad de Identificadores:** Los códigos de PTR, solicitud de VR y código de material son réplicas inmutables en solo lectura. | N/A |
| `RN-GLO-002` | Seguridad / SoD | **Segregación SoD:** Modal de lectura pura. Cero capacidad de edición, mutación o cambio de veredictos desde esta interfaz. | `MSG-FIJ-622` |
| `RN-FIJ-026` | Lógica de Negocio | **Veredicto Individual de Material:** Cada partida refleja de forma determinística uno de los tres estados: `VALIDADO`, `PENDIENTE` o `RECHAZADO`. | N/A |
| `RN-FIJ-027` | Auditoría | **Trazabilidad y Sustento de Rechazo:** Si el ítem es `RECHAZADO`, la columna `DESCRIPCIÓN` exhibe de forma obligatoria y visible el sustento ingresado por el validador TDP. | N/A |

---

## 7. Catálogo Oficial de Mensajes del Sistema

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Contexto de Despliegue |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-621` | Sesión | *"Su sesión ha caducado, actualizar la página"* | Expiración del token JWT durante la visualización del modal. |
| `MSG-FIJ-622` | Seguridad | *"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Atención de Solicitudes VR."* | Intento no autorizado de consultar el detalle de una solicitud ajena. |
| `MSG-FIJ-626` | Error | *"Error al cargar el detalle de materiales de la solicitud."* | Falla de conectividad o excepción al consultar las partidas del backend. |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-FIJ-216 @smoke @happy_path
Escenario: Apertura exitosa de modal CONSULTA con desglose de 9 columnas de materiales
  Dado que el usuario localiza una solicitud en la grilla principal "/getBandejaAtencionSolicitud"
  Cuando hace clic en el botón "btnConsultarDetalle" de la columna ACCIÓN
  Entonces el sistema despliega la ventana modal "mdlConsultaDetalle"
  Y exhibe en la cabecera el título "CONSULTA" y el subtítulo dinámico "Itemplan: [CÓDIGO_ITEMPLAN]"
  Y carga en la tabla "tblDetalleMateriales" exactamente las 9 columnas oficiales:
    | Columna | Control UI |
    | PTR | lblPtr |
    | CÓDIGO | lblCodigo |
    | CÓDIGO MATERIAL | lblCodigoMaterial |
    | MATERIAL | lblMaterial |
    | CANTIDAD SOLICITUD | lblCantidadSolicitada |
    | CANTIDAD FINAL | lblCantidadFinal |
    | TIPO SOLICITUD | lblTipoSolicitud |
    | DESCRIPCIÓN | lblDescripcion |
    | VALIDADO | bdgValidado |

@HU-FIJ-216 @auditoria @motivo_rechazo
Escenario: Auditoría y visualización del sustento técnico para ítems rechazados
  Dado que el modal despliega partidas pertenecientes a una solicitud con atención parcial o rechazada
  Cuando el usuario identifica una partida con badge "RECHAZADO" en la columna "VALIDADO"
  Entonces el campo "lblDescripcion" exhibe de forma visible el motivo técnico de rechazo ingresado por el validador
  Permitiendo a la contrata e Integratel conocer el sustento formal de la denegación.

@HU-FIJ-216 @alternative @cierre_limpio
Escenario: Cierre limpio del modal sin alteraciones de estado
  Dado que el usuario ha culminado de auditar las partidas dentro del modal
  Cuando hace clic en el botón "btnCerrarModal" o presiona la tecla ESC
  Entonces el sistema cierra la ventana emergente
  Y retorna el foco a la grilla principal preservando la posición y filtros seleccionados.

@HU-FIJ-216 @negative @error_carga
Escenario: Manejo de error al consultar partidas de la solicitud
  Dado que ocurre una interrupción de conectividad al solicitar el detalle de materiales al backend
  Cuando el sistema procesa la respuesta
  Entonces emite la notificación Toast de error "MSG-FIJ-626": "Error al cargar el detalle de materiales de la solicitud."
  Y mantiene la estabilidad de la bandeja principal.
```

---

## 9. Evidencias Visuales y Referencias de Pantalla

### 9.1 Botón de Acción en Grilla Principal (Ícono Llave Inglesa)
En la columna ACCIÓN de la grilla principal `/getBandejaAtencionSolicitud`, el botón interactivo con ícono de herramienta/llave inglesa (`btnConsultarDetalle`) dispara la apertura del modal.

![Botón de Acción](assets/Boton%20Grilla%20principal.png)

### 9.2 Modal "CONSULTA" con Grilla de 9 Columnas de Materiales
Ventana emergente interactiva con título `"CONSULTA"`, subtítulo `"Itemplan: [CÓDIGO_ITEMPLAN]"` y grilla interna de 9 columnas desglosando `PTR`, `CÓDIGO`, `CÓDIGO MATERIAL`, `MATERIAL`, `CANTIDAD SOLICITUD`, `CANTIDAD FINAL`, `TIPO SOLICITUD`, `DESCRIPCIÓN` y `VALIDADO`.

![Modal Consulta](assets/Consulta.png)

---

## 10. Control de Cambios y Trazabilidad

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| `1.0.0` | 2026-11-30 | Equipo de Migración AWS Specs | Generación inicial de la especificación funcional para el modal de consulta y auditoría granular de materiales (`HU-FIJ-216`). Inclusión de la estructura oficial de 9 columnas, subtítulo dinámico con Itemplan, reglas de trazabilidad de rechazos (`RN-FIJ-027`), veredictos individuales (`RN-FIJ-026`) y corroboración visual con los assets `Boton Grilla principal.png` y `Consulta.png`. |
