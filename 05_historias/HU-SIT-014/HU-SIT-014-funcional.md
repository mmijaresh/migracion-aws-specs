---
id: HU-SIT-014
title: "Motor Transaccional y Asistente Base de Importación Masiva Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-014 -- Especificación Funcional: Motor Transaccional y Asistente Base de Importación Masiva Celdas

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-014
* **Título:** Motor Transaccional y Asistente Base de Importación Masiva Celdas
* **Épica:** Operaciones Masivas y Actualización en Lote de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación y Control de Acceso RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta de Códigos Únicos), HU-SIT-013 (Listado General de Celdas)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-22

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-22 | Antigravity AI / Analista Funcional | Generación limpia inicial de la suite funcional basada en el borrador auditado, flujo de importación masiva y catálogo de reglas de negocio oficial. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En el sistema legacy de *Sites Inventory*, la gestión masiva de celdas celulares presentaba limitaciones críticas que afectaban la continuidad operativa y la confiabilidad de los datos de infraestructura móvil:
1. **Comportamiento Todo o Nada (Falta de Resiliencia):** Un único error tipográfico o de rango en una sola fila provocaba la anulación y aborto de todo el archivo cargado, obligando a los ingenieros a depurar archivos masivos de cientos de registros de manera manual y repetitiva.
2. **Ausencia de Previsualización y Validación Segura:** No existía una fase intermedia de revisión en memoria. Los intentos de validación modificaban directamente la base de datos o emitían fallos genéricos (*"Algo salió mal"*).
3. **Falta de Enrutamiento Reactivo RBAC:** Usuarios con perfiles limitados intentaban ejecutar operaciones de edición técnica que posteriormente eran bloqueadas al guardar, generando confusión y retrabajos operativos.
4. **Carencia de Reportes de Rechazos Estructurados:** Los motivos de error no se presentaban asociados a la columna o valor defectuoso, dificultando la subsanación oportuna de inconsistencias.

### 2.2 Solución Propuesta
Implementar un asistente guiado moderno en 3 pasos (Wizard) bajo arquitectura Angular 17+ y microservicios resilientes en AWS:
1. **Paso 1 (Ingesta y Control RBAC):** Selector dinámico con hasta 18 operaciones masivas habilitadas reactivamente según los permisos del usuario en sesión (`RN-SIT-093`), descarga de plantillas oficiales en formato CSV y validador de subida de archivos (límite máximo 10 MB y cabeceras requeridas según `RN-SIT-092`).
2. **Paso 2 (Mapeo y Validación en Memoria):** Procesamiento del archivo en memoria sin persistir en base de datos. Presentación de una grilla de previsualización con badges visuales ("OK" o "ERROR"), descripción contextual del fallo y cálculo automático de parámetros derivados de radiofrecuencia (PIRE, ganancia y apertura de haz según `RN-SIT-098` y `RN-SIT-100`). El avance al siguiente paso permanece habilitado incluso si existen registros rechazados (`RN-SIT-095`).
3. **Paso 3 (Confirmación y Persistencia Parcial):** Mecanismo de persistencia atómica tolerante a fallos que consolida en base de datos únicamente las filas con estado "OK" (registrando `origen = "carga masiva"` según `RN-SIT-099`), omitiendo las filas observadas y habilitando la exportación de un reporte CSV con el detalle de errores para su corrección.

### 2.3 Valor de Negocio y Beneficios
* **Aceleración Operativa:** Reducción drástica del tiempo de carga de campañas técnicas masivas (reconfiguración de frecuencias, cambios de tilt, despliegue de nuevas tecnologías).
* **Calidad e Integridad de Datos:** Garantía de que solo los registros validados contra los catálogos maestros y límites de ingeniería son persistidos.
* **Experiencia de Usuario Transparente (UX):** Visibilidad clara fila por fila de los registros válidos frente a los rechazados, con retroalimentación inmediata y accionable.

---

## 3. Actores y Permisos (RBAC y Segregación de Operaciones)

De conformidad con el modelo de seguridad y control de acceso del dominio (`01_glosario/dominios/usuarios.md` y `RN-SIT-093`), la disponibilidad de las 18 operaciones masivas en el asistente está gobernada por permisos granulares:

| Permiso RBAC Requerido | Rol Típico | Operaciones Habilitadas en el Selector | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- |
| **`Crear Celda`** (`sites:cells:create`) | Ingeniero RF / Gestor de Despliegue Móvil | - `Crear celdas` (`HU-SIT-015`) | Renderiza la opción en la lista desplegable de importación. |
| **`Crear Frecuencia`** (`sites:frequencies:create`) | Ingeniero RF / Planificador Móvil | - `Crear frecuencias` | Renderiza la opción en la lista desplegable de importación. |
| **`Eliminar Celda`** (`sites:cells:delete`) | Gestor de Operaciones / Administrador | - `Eliminar celdas` (`HU-SIT-022`) | Renderiza la opción en la lista desplegable de importación. |
| **`Editar Celda`** (`sites:cells:edit`) | Ingeniero RF / Gestor de Red / Soporte | - `Editar celdas: Sectores (Físico y Lógico)` (`HU-SIT-017`)<br>- `Editar celdas: Banda de Frecuencia` (`HU-SIT-018`)<br>- `Editar celdas: Tilts, Azimuth y Altura` (`HU-SIT-019`)<br>- `Editar celdas: Longitud y Modelo de Jumper` (`HU-SIT-020`)<br>- `Editar celdas: Pérdida Conector y Potencia` (`HU-SIT-021`)<br>- `Editar celdas: Estado Servicio y Fechas` (`HU-SIT-022`)<br>- *Otras 9 variantes técnicas de edición* | Renderiza las 15 variantes de edición técnica en la lista desplegable. |
| **Sin Permisos de Carga Masiva** | Usuario Consulta / Solo Lectura | Ninguna | La opción de navegación "Carga Masiva" no se muestra en el menú lateral. El acceso directo por URL se deniega con HTTP 403 Forbidden (`MSG-SIT-ERR-069`). |

---

## 4. Comportamiento de Pantalla y Matriz de Campos por Paso (Wizard)

El asistente de Carga Masiva se compone de un flujo guiado de 3 pasos secuenciales:

```
[ Paso 1: Ingesta de Archivo ] ──> [ Paso 2: Mapeo y Validación ] ──> [ Paso 3: Confirmación y Persistencia ]
```

### 4.1 Paso 1: Ingesta de Archivo (Selección de Operación y Carga)

| Componente en Pantalla | Tipo de Control | ¿Obligatorio? | Valores Posibles / Formato | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Importación** | Lista Desplegable (Select) | **Sí** | Catálogo de hasta 18 operaciones masivas. | Filtrado reactivo según permisos RBAC del usuario (`RN-SIT-093`). Al seleccionar una opción, se actualiza el enlace de descarga de plantilla correspondiente. |
| **Descargar Plantilla** | Enlace / Botón de Acción | No | Descarga de archivo `.csv` estructurado. | Descarga la plantilla oficial en CSV con las cabeceras requeridas para la operación seleccionada. Incluye filas de ejemplo. |
| **Área Uploader CSV (Drag & Drop)** | Dropzone interactivo | **Sí** | Archivo con extensión `.csv`, codificación UTF-8, máximo 10 MB. | Admite arrastrar y soltar o exploración de archivos. Valida inmediatamente el peso ($< 10\text{ MB}$) y el formato delimitado por comas (`RN-SIT-092`). Si excede 10 MB, emite `MSG-SIT-ERR-073`. |
| **Fila de Cabeceras** | Verificación interna de archivo | **Sí** | Cabeceras oficiales según la operación. | Verifica que la primera fila del archivo contenga las cabeceras requeridas. Si faltan cabeceras o el archivo está vacío, emite `MSG-SIT-ERR-074`. |
| **Botón Siguiente** | Botón Primario | **Sí** | Habilitado / Deshabilitado. | Se mantiene deshabilitado hasta que se seleccione el tipo de importación y se cargue un archivo CSV válido. Al hacer clic, avanza al Paso 2 y dispara la validación en memoria. |

### 4.2 Paso 2: Mapeo y Validación en Memoria (Backend sin Persistencia)

| Componente en Pantalla | Tipo de Control | Comportamiento Funcional | Reglas Asociadas |
| :--- | :--- | :--- | :--- |
| **Resumen Previo de Lote** | Barra de Resumen / Badges | Despliega contadores inmediatos: Total de registros leídos, Registros Válidos (`OK`) y Registros con Observación (`ERROR`). | `RN-SIT-095` |
| **Grilla de Previsualización** | Tabla de Datos con scroll y congelamiento de cabecera | Presenta el universo completo de filas cargadas con una columna inicial de **Estado de Verificación**: Badge verde `OK` o Badge rojo `ERROR`. En caso de error, una columna adyacente detalla el motivo exacto y la columna defectuosa. | `RN-SIT-094`, `RN-SIT-096`, `RN-SIT-097` |
| **Identificadores Base** | Validación en grilla | Para altas masivas verifica la existencia del `Código Único` en base de datos de sitios; para ediciones y bajas verifica el `Código Celda`. Si no existe, marca `ERROR` (`MSG-SIT-ERR-077` o `MSG-SIT-ERR-078`). | `RN-SIT-094` |
| **Cálculos Derivados de RF** | Columnas calculadas en grilla | Muestra los valores autocalculados de PIRE, Ganancia de Antena y Amplitud de Haz para los registros válidos, enriqueciendo la vista previa antes de persistir. | `RN-SIT-098`, `RN-SIT-100` |
| **Botón Exportar Previsualización** | Botón Secundario | Descarga un archivo CSV o Excel con la grilla de verificación completa, permitiendo al usuario archivar o analizar las observaciones previas. | `RN-SIT-095` |
| **Botón Anterior** | Botón Secundario | Permite retornar al Paso 1 para sustituir el archivo o cambiar la operación sin perder el contexto de sesión. | UX |
| **Botón Confirmar** | Botón Primario | **Permanece habilitado siempre**, incluso si el lote contiene registros con estado `ERROR` (`RN-SIT-095`). Al hacer clic, avanza al Paso 3 para iniciar la persistencia parcial. | `RN-SIT-095` |

### 4.3 Paso 3: Confirmación y Persistencia Parcial (Tolerancia a Fallos)

| Componente en Pantalla | Tipo de Control | Comportamiento Funcional | Reglas Asociadas |
| :--- | :--- | :--- | :--- |
| **Tarjetas KPI de Resumen** | 3 Tarjetas Visuales | - **Total Procesados:** Número total de filas contenidas en el archivo.<br>- **Éxitos:** Cantidad de registros consolidados en base de datos.<br>- **Errores:** Cantidad de registros omitidos por inconsistencias. | `RN-SIT-095` |
| **Persistencia Parcial Automática** | Proceso transaccional en backend | El motor filtra y persiste en base de datos únicamente las filas que obtuvieron badge `OK`. Las filas con `ERROR` se descartan de forma segura sin provocar rollbacks globales. Todo registro persistido se etiqueta con `origen = "carga masiva"`. | `RN-SIT-095`, `RN-SIT-099` |
| **Toast de Éxito** | Notificación emergente | Al completarse la transacción atómica, despliega `MSG-SIT-SUC-011`: *"Archivo procesado con éxito."*. | Mensajería |
| **Botón Exportar Errores** | Botón Primario / Secundario | Si existen registros con error ($> 0$), este botón se presenta destacado para descargar el informe en formato CSV con el detalle de filas rechazadas y observaciones, listo para corrección. Si no hubo errores, se presenta deshabilitado o en estado informativo. | `RN-SIT-095` |
| **Botón Finalizar / Ir al Listado** | Botón de Navegación | Redirige al usuario a la grilla general de *Cell Inventory* (`HU-SIT-013`), donde los nuevos registros o modificaciones ya se encuentran disponibles para consulta y filtrado. | UX / Navegación |

---

## 5. Reglas de Negocio y Validaciones Aplicables

* **`RN-SIT-092`: Validación Estructural y Límite de Archivo CSV**  
  El archivo cargado en el Paso 1 debe ser un archivo de texto con codificación UTF-8, formato delimitado por comas (CSV), tamaño máximo de 10 MB (10,485,760 bytes) y presencia obligatoria de la fila de encabezados oficial. El incumplimiento de peso genera `MSG-SIT-ERR-073` y la ausencia de cabeceras o archivo corrupto genera `MSG-SIT-ERR-074`.
* **`RN-SIT-093`: Enrutamiento Operativo y Permisos de Ejecución (RBAC)**  
  El catálogo de 18 operaciones masivas se filtra de forma reactiva y en tiempo real según los roles y permisos del usuario autenticado (`Crear Celda`, `Crear Frecuencia`, `Eliminar Celda`, `Editar Celda`). Las opciones no autorizadas no se muestran en pantalla (denegación silenciosa).
* **`RN-SIT-094`: Identificadores Principales Obligatorios**  
  Todo registro requiere un identificador raíz preexistente en el inventario:
  - En altas: `Código Único` (sitio físico). Si no existe, se rechaza la fila con `MSG-SIT-ERR-077`.
  - En modificaciones o bajas: `Código Celda`. Si no existe, se rechaza la fila con `MSG-SIT-ERR-077` o `MSG-SIT-ERR-078`.
* **`RN-SIT-095`: Orquestación de Validación y Procesamiento Parcial (Core Engine)**  
  Principio de resiliencia y procesamiento tolerante a fallos: el lote no se bloquea por la presencia de registros inválidos. La validación se realiza en memoria (Paso 2) y la persistencia (Paso 3) consolida de forma atómica únicamente los registros en estado `OK`, aislando las filas defectuosas para corrección vía reporte de exportación.
* **`RN-SIT-096`: Restricciones de Longitud y Rangos Numéricos Estandarizados**  
  Los valores ingresados deben apegarse a los límites técnicos oficiales:
  - Tilts mecánicos y eléctricos: `[-999.99, 999.99]`.
  - Altura de antena: `[-999.99, 999.99]`.
  - Azimuth: `[0, 4294967295]`.
  - Longitud de jumper: `[0, 65535]` (en metros).
  - Pérdida de conector y Potencia: `[-999.99, 999.99]`.
  - Límites de longitud: Código de cruce $< 32$; Nombre de nodo $< 128$; ARFCN $\le 200$.  
  El exceso genera `MSG-SIT-ERR-075`, `MSG-SIT-ERR-076` o `MSG-SIT-ERR-084`.
* **`RN-SIT-097`: Validaciones Condicionales por Tecnología**  
  - Celdas con tecnología **LTE**: Exigen obligatoriamente Sector Lógico, EUTRAN, eNodeB y rango de banda LTE (`MSG-SIT-ERR-080`).
  - Celdas con tecnología **UMTS**: Exigen obligatoriamente Número de Portadora homologada y CI/SAC (`MSG-SIT-ERR-083`).
  - Celdas con tecnología **GSM**: Exigen obligatoriamente CI/SAC.
* **`RN-SIT-098`: Cálculos Derivados Automáticos Post-Validación**  
  Previo a la persistencia, el backend deduce automáticamente la Potencia Efectiva Irradiada (PIRE), la Ganancia de Antena y la Amplitud de Haz a partir de los catálogos técnicos de modelos de antena y frecuencia reportada.
* **`RN-SIT-099`: Atribución de Origen Carga Masiva**  
  Toda entidad persistida a través de este asistente debe grabarse con el metadato de trazabilidad `origen = "carga masiva"`.
* **`RN-SIT-100`: Cálculos Automáticos de Ingeniería RF**  
  El cálculo de PIRE se formaliza bajo la fórmula estándar de telecomunicaciones:  
  $$\text{PIRE} = \text{Potencia} + \text{Ganancia Antena} - \text{Pérdida Conector}$$

---

## 6. Catálogo Oficial de Mensajes del Sistema

| Código | Tipo | Texto Oficial del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-011`** | Éxito | `Archivo procesado con éxito.` | Desplegado al concluir la persistencia parcial de los registros válidos en el Paso 3. |
| **`MSG-SIT-ERR-069`** | Error | `No cuenta con permisos suficientes para acceder al inventario de celdas.` | Intento de acceso directo al asistente sin scopes RBAC autorizados. |
| **`MSG-SIT-ERR-073`** | Error | `El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto.` | Carga de archivo con tamaño superior a 10,485,760 bytes en el Paso 1 (`RN-SIT-092`). |
| **`MSG-SIT-ERR-074`** | Error | `El formato es inválido o carece de fila de encabezados. Asegúrese de cargar un CSV separado por comas.` | Carga de archivo no CSV o sin fila inicial de cabeceras técnicas (`RN-SIT-092`). |
| **`MSG-SIT-ERR-075`** | Error | `{nombre_columna} - El valor excede el rango numérico permitido.` | Parámetro numérico fuera de rango en la fila evaluada (`RN-SIT-096`). |
| **`MSG-SIT-ERR-076`** | Error | `{nombre_columna} - La longitud de texto excede el máximo permitido.` | Cadena de texto que supera la longitud máxima permitida (`RN-SIT-096`). |
| **`MSG-SIT-ERR-077`** | Error | `El identificador base (Código Único / Código de Celda) no existe en la base de datos.` | Inexistencia del sitio o celda en las tablas maestras de inventario (`RN-SIT-094`). |
| **`MSG-SIT-ERR-078`** | Error | `Celda no encontrada: {codigo_celda} no existe en inventario.` | Inexistencia del código de celda informado para edición o baja (`RN-SIT-094`). |
| **`MSG-SIT-ERR-080`** | Error | `Sector Lógico: El sector lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo.` | Registro de celda LTE que carece de sector lógico (`RN-SIT-097`). |
| **`MSG-SIT-ERR-083`** | Error | `Portadora: La portadora es obligatoria para celdas UMTS y no puede ser nula.` | Registro de celda UMTS que carece de portadora (`RN-SIT-097`). |
| **`MSG-SIT-ERR-084`** | Error | `{nombre_campo}: Valor fuera de rango permitido ({rango}): {valor_ingresado}` | Parámetro que viola los límites operativos específicos (`RN-SIT-096`). |

---

## 7. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Ingeniero RF / Gestor de Operaciones"]
        start_node(["🟢 Inicio: Carga Masiva Celdas"])
        act_nav["📋 Navegación: Sidebar > Cell Inventory > Carga Masiva"]
        act_sel_tipo["📋 Seleccionar Tipo de Importación (18 opciones RBAC)"]
        act_subir_csv["📋 Cargar Archivo CSV (Drag & Drop o Explorador)"]
        act_click_sig["📋 Clic en botón 'Siguiente'"]
        
        act_revisar_grilla["📋 Revisar Grilla de Previsualización (Badges OK / ERROR)"]
        decision_export_p2{"¿Desea exportar<br>previsualización?"}
        act_descarga_pre["📋 Clic en 'Exportar Previsualización'"]
        act_click_conf["📋 Clic en botón 'Confirmar' (Habilitado aun con errores)"]
        
        act_ver_resumen["📋 Visualizar Tarjetas KPI (Total, Éxitos, Errores)"]
        decision_descargar_err{"¿Existen filas<br>con error?"}
        act_descargar_err["📋 Clic en 'Exportar Errores' (Descarga CSV observaciones)"]
        end_node(["🔴 Fin: Lote Procesado y Celdas Actualizadas"])
    end

    subgraph sub_frontend ["Microfrontend Angular 17+"]
        ui_check_rbac{"¿Tiene permiso<br>Carga Masiva?"}
        ui_hide_module["🚫 Denegación Silenciosa / Ocultar Opción"]
        ui_render_step1["📋 Renderizar Paso 1 (Selector, Descarga Plantilla, Uploader)"]
        ui_validate_file{"¿Archivo <= 10MB<br>y formato CSV?"}
        ui_show_file_error["⚠️ Emitir Toast Error (MSG-SIT-ERR-073 / 074)"]
        ui_enable_sig["📋 Habilitar botón 'Siguiente'"]
        ui_render_step2["📋 Renderizar Paso 2 (Grilla, Badges OK/ERROR, Autocálculos)"]
        ui_render_step3["📋 Renderizar Paso 3 (Tarjetas KPI, Toast Éxito MSG-SIT-SUC-011)"]
    end

    subgraph sub_backend ["Microservicio ms-cell-inventory"]
        be_eval_memoria["⚙️ Parseo y Validación en Memoria (Sin persistir en BD)"]
        be_check_identificador{"¿Identificador base<br>existe en BD?"}
        be_check_rangos{"¿Tipos y rangos<br>dentro de límites?"}
        be_check_condicional{"¿Cumple reglas de<br>tecnología (LTE/UMTS)?"}
        be_mark_ok["✅ Marcar registro: OK y calcular PIRE/Ganancia"]
        be_mark_error["❌ Marcar registro: ERROR con detalle de columna"]
        be_filter_ok["⚙️ Filtrar exclusivamente registros en estado OK"]
        be_persist_atomic["💾 Persistencia atómica en BD (origen = 'carga masiva')"]
        be_emit_kafka["📡 Emitir evento en Kafka: CellInventoryBatchProcessedEvent"]
    end

    start_node --> act_nav
    act_nav --> ui_check_rbac
    ui_check_rbac -->|"No"| ui_hide_module
    ui_check_rbac -->|"Sí"| ui_render_step1
    ui_render_step1 --> act_sel_tipo
    act_sel_tipo --> act_subir_csv
    act_subir_csv --> ui_validate_file
    ui_validate_file -->|"No"| ui_show_file_error
    ui_validate_file -->|"Sí"| ui_enable_sig
    ui_enable_sig --> act_click_sig
    act_click_sig --> be_eval_memoria
    
    be_eval_memoria --> be_check_identificador
    be_check_identificador -->|"No"| be_mark_error
    be_check_identificador -->|"Sí"| be_check_rangos
    be_check_rangos -->|"No"| be_mark_error
    be_check_rangos -->|"Sí"| be_check_condicional
    be_check_condicional -->|"No"| be_mark_error
    be_check_condicional -->|"Sí"| be_mark_ok
    
    be_mark_ok --> ui_render_step2
    be_mark_error --> ui_render_step2
    ui_render_step2 --> act_revisar_grilla
    act_revisar_grilla --> decision_export_p2
    decision_export_p2 -->|"Sí"| act_descarga_pre
    act_descarga_pre --> act_click_conf
    decision_export_p2 -->|"No"| act_click_conf
    
    act_click_conf --> be_filter_ok
    be_filter_ok --> be_persist_atomic
    be_persist_atomic --> be_emit_kafka
    be_emit_kafka --> ui_render_step3
    ui_render_step3 --> act_ver_resumen
    act_ver_resumen --> decision_descargar_err
    decision_descargar_err -->|"Sí"| act_descargar_err
    act_descargar_err --> end_node
    decision_descargar_err -->|"No"| end_node
```

---

## 8. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Carga Masiva de Nuevas Celdas con Persistencia Parcial
Un ingeniero de radiofrecuencia requiere dar de alta 150 celdas asociadas a una campaña de expansión 4G:
1. El usuario accede al menú "Carga Masiva" y selecciona la opción "Crear celdas" (`HU-SIT-015`).
2. Descarga la plantilla CSV oficial para verificar las columnas requeridas (`Código Único`, `Tecnología`, `Banda Frecuencia`, `Sector Físico`, etc.).
3. Prepara el archivo con los 150 registros y lo carga mediante el área de *drag & drop*.
4. Hace clic en "Siguiente". El backend evalúa el lote en memoria.
5. En el Paso 2, la grilla muestra 142 registros con badge verde `OK` y 8 registros con badge rojo `ERROR` (5 por `Código Único` inexistente en sitios y 3 por falta de `Sector Lógico` en tecnología LTE).
6. Los registros en `OK` muestran sus valores autocalculados de PIRE y Ganancia.
7. El ingeniero observa que las 142 celdas válidas son correctas y decide no detener la operación. Hace clic en "Confirmar".
8. En el Paso 3, el sistema persiste atómicamente las 142 celdas en base de datos con el atributo `origen = "carga masiva"`, omitiendo de forma segura las 8 filas defectuosas.
9. La pantalla despliega las tarjetas KPI (Total: 150, Éxitos: 142, Errores: 8) y el toast `MSG-SIT-SUC-011`.
10. El usuario hace clic en "Exportar Errores", obteniendo un CSV con las 8 filas observadas para coordinar su subsanación con el equipo de infraestructura.

### Caso de Uso 2: Bloqueo Preventivo de Archivo Corrupto o Excedido en Capacidad
Un analista intenta cargar un archivo masivo consolidado de 18 MB:
1. El usuario arrastra el archivo al área de carga en el Paso 1.
2. El validador en el cliente analiza el encabezado del archivo y su tamaño en bytes ($> 10\text{ MB}$).
3. Inmediatamente el dropzone resalta en color rojo de advertencia y emite el mensaje `MSG-SIT-ERR-073`: *"El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto."*.
4. El botón "Siguiente" permanece deshabilitado, impidiendo el envío innecesario de un archivo no permitido al servidor.

---

## 9. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-SIT-014 @smoke @happy_path @wizard_lote_parcial
Scenario: Ejecución exitosa de carga masiva con persistencia parcial y descarga de errores
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Crear Celda"
  And accede al asistente de "Carga Masiva" en el Paso 1
  When selecciona la operación "Crear celdas" y sube el archivo "campana_4g_norte.csv" de 3.2 MB
  And el archivo contiene 80 filas (75 válidas y 5 con inconsistencias)
  And hace clic en el botón primario "Siguiente"
  Then el sistema ejecuta la validación en memoria y transiciona al Paso 2
  And renderiza la grilla de verificación con 75 registros con badge "OK" y 5 con badge "ERROR"
  And los registros válidos exponen calculados los campos "PIRE" y "Ganancia Antena"
  And el botón "Confirmar" se encuentra habilitado para avanzar
  When el usuario pulsa el botón "Confirmar"
  Then el backend persiste en base de datos atómicamente únicamente los 75 registros con badge "OK"
  And registra el valor "carga masiva" en el atributo de auditoría "origen"
  And omite de forma segura los 5 registros rechazados sin generar rollback en los válidos
  And transiciona al Paso 3 mostrando el resumen KPI: "Total: 80", "Éxitos: 75", "Errores: 5"
  And despliega el toast de éxito "MSG-SIT-SUC-011"
  And habilita el botón "Exportar Errores" para descargar el detalle de inconsistencias en CSV

@HU-SIT-014 @negative @validation_limite_tamano
Scenario: Rechazo en Paso 1 de archivo superior al límite de 10 MB
  Given el usuario se encuentra en el Paso 1 de la Carga Masiva
  When selecciona o arrastra un archivo CSV con un peso de 12.8 MB
  Then el validador frontend bloquea la carga del archivo
  And mantiene deshabilitado el botón "Siguiente"
  And emite la notificación de error "MSG-SIT-ERR-073"

@HU-SIT-014 @negative @validation_cabecera_invalida
Scenario: Rechazo de archivo sin fila de encabezados requerida
  Given el usuario carga un archivo CSV de 150 KB cuyos datos inician en la línea 1 sin nombres de columna
  When hace clic en el botón "Siguiente"
  Then el backend detecta la ausencia de encabezados de mapeo
  And cancela la transición al Paso 2
  And despliega el mensaje de error "MSG-SIT-ERR-074"

@HU-SIT-014 @security @rbac_ocultamiento_reactivo
Scenario: Ocultamiento de opciones de importación no autorizadas según roles RBAC
  Given un usuario autenticado posee únicamente el permiso "Editar Celda" y carece de "Crear Celda" y "Eliminar Celda"
  When ingresa al Paso 1 y abre el selector desplegable "Tipo de Importación"
  Then la lista despliega únicamente las 15 operaciones de edición técnica
  And las opciones "Crear celdas", "Crear frecuencias" y "Eliminar celdas" no se renderizan en el catálogo

@HU-SIT-014 @validation @validacion_condicional_lte
Scenario: Detección y marcación de error por ausencia de Sector Lógico en celda LTE
  Given el usuario procesa un archivo donde la fila 14 corresponde a tecnología "LTE" con Sector Lógico nulo o en blanco
  When el sistema evalúa la fila en el Paso 2
  Then asigna a la fila 14 el badge visual "ERROR"
  And la columna de observaciones indica "MSG-SIT-ERR-080: Sector Lógico es mandatorio para celdas con tecnología LTE"
  And dicha fila no es contabilizada dentro del grupo de registros a persistir
```

---

## 10. Evidencias Visuales As-Is, Dependencias y Quality Gates

### 10.1 Evidencias Visuales As-Is
* **Referencia Visual 01:** Paso 1 - Ingesta de archivo y selección de tipo de importación ([`assets/carga_masiva_cell_inventory_1.png`](assets/carga_masiva_cell_inventory_1.png)).
* **Referencia Visual 02:** Paso 1 - Carga exitosa de archivo CSV y validación de cabecera ([`assets/carga_masiva_cell_inventory_2.png`](assets/carga_masiva_cell_inventory_2.png)).
* **Referencia Visual 03:** Paso 2 - Grilla de verificación y previsualización con badges OK / ERROR ([`assets/carga_masiva_cell_inventory_3.png`](assets/carga_masiva_cell_inventory_3.png)).
* **Referencia Visual 04:** Paso 3 - Pantalla de confirmación, tarjetas KPI y persistencia parcial ([`assets/carga_masiva_cell_inventory_4.png`](assets/carga_masiva_cell_inventory_4.png)).
* **Referencia Visual 05:** Paso 3 - Descarga de informe de rechazos y cierre de lote ([`assets/carga_masiva_cell_inventory_5.png`](assets/carga_masiva_cell_inventory_5.png)).

### 10.2 Dependencias e Interacciones Cross-Domain
* **Dominio `usuarios`:** Autenticación por token OAuth2/JWT y extracción de scopes para filtrado reactivo de las 18 operaciones (`RN-SIT-093`).
* **HU Hijas de Creación y Edición (`HL-SIT-002`):**
  - `HU-SIT-015`: Alta Masiva de Celdas (especificación detallada de columnas para creación).
  - `HU-SIT-016`: Reasignación de Código Único en Edición de Celda.
  - `HU-SIT-017`: Edición Masiva de Sectores Físico y Lógico.
  - `HU-SIT-018`: Edición Masiva de Banda de Frecuencia.
  - `HU-SIT-019`: Edición Masiva de Tilts, Azimuth y Altura.
  - `HU-SIT-020`: Edición Masiva de Longitud y Modelo de Jumper.
  - `HU-SIT-021`: Edición Masiva de Pérdida de Conector y Potencia.
  - `HU-SIT-022`: Eliminación Masiva y Ciclo de Vida de Celdas.

### 10.3 Quality Gates Funcionales (Definition of Ready / Done)
* **DoR (Definition of Ready):**
  - [x] Flujo de proceso oficial `FLUJO-SIT-IMPORTACION-MASIVA-CELDAS` formalizado en `02_contexto/flujos/sites_inventory/importacion_masiva_celdas.md`.
  - [x] Reglas de validación numérica, condicionales y fórmulas de RF homologadas (`RN-SIT-092` a `RN-SIT-100`).
  - [x] Catálogo oficial de mensajes sincronizado en `01_glosario/dominios/sites_inventory.md`.
* **DoD (Definition of Done):**
  - [x] 100% de escenarios BDD Gherkin especificados para caminos felices, validaciones y seguridad RBAC.
  - [x] Evidencias visuales locales vinculadas con rutas relativas a `assets/`.
  - [x] Visor interactivo HTML generado y verificado con renderizado Mermaid nativo sin errores sintácticos.
