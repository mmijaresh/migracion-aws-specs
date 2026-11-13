# HU-MAS-055 -- Especificación Funcional: Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel

> **Identificador:** `HU-MAS-055-funcional`  
> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación y Compras CAPEX  
> **Módulo:** Gestión Masiva de Solicitudes OC CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-SOL-MAS-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md)  
> **Historia Relacionada:** [`HU-MAS-055.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-055/HU-MAS-055.md)  
> **Estado:** Generado  

---

## 1. Identificación y Control del Documento

| Atributo | Detalle |
|---|---|
| **Código de Requerimiento** | `HU-MAS-055` |
| **Nombre Funcional** | Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX vía Archivo Excel |
| **Sistema / Aplicativo** | Plan Obra 2.1 / HubLean / Más Despliegue |
| **Épica Principal** | `HL-134` (Mantenimiento de Proyectos y Presupuesto) |
| **Prerrequisitos Funcionales** | `HU-MAS-053` (Consola Hub), `HU-MAS-054` (Selector y Despacho) |
| **Historia Sucesora** | `HU-MAS-010` (Bandeja de Atención y Vinculación de OC en GETEC) |
| **Responsable Funcional** | Gestor de Red Móvil Telefónica / Integratel |
| **Fecha de Especificación** | 2026-11-11 |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Propósito Operativo
Permitir a los gestores de red móvil (Telefónica e Integratel) cargar de manera masiva un listado de obras (Itemplans) mediante un archivo Excel estructurado para generar en bloque sus solicitudes contractuales iniciales de Orden de Compra (**OC**) bajo la modalidad de inversión de capital (**CAPEX**). El sistema audita la elegibilidad de cada obra en una grilla de previsualización antes de autorizar la creación formal de las solicitudes en estado pendiente para su posterior atención por parte de GETEC y SAP ERP.

### 2.2 Beneficios de Negocio
1. **Reducción del Esfuerzo Operativo:** Disminuye en más del 90% el tiempo requerido para tramitar expedientes de compra, consolidando cientos de obras cotizadas en una única transacción batch.
2. **Auditoría Previa y Diagnóstico Visual:** El gestor visualiza exactamente qué obras cumplen los requisitos de negocio y cuáles son rechazadas (con el motivo explícito), permitiendo confirmar selectivamente solo el lote válido.
3. **Cumplimiento Presupuestal Estricto:** Previene la emisión de órdenes de compra sin cobertura económica, auditando en caliente los saldos en los elementos PEP 1 y PEP 2 asignados.

---

## 3. Actores, Roles y Permisos en la Interfaz (OAuth2 / ABAC)

| Rol de Usuario | Permisos Funcionales | Nivel de Acceso | Condición de Negocio |
|---|---|---|---|
| **Gestor Móvil Telefónica** | Descargar plantilla oficial, subir archivo Excel, auditar grilla de previsualización y confirmar la generación masiva de órdenes. | Operativo / Tramitador | Asignado al segmento Más Despliegue con perfil móvil activo. |
| **Gestor Integratel** | Carga y procesamiento masivo de obras móviles asignadas a su empresa contratista aliada. | Operativo Aliado | Cuenta con permisos para gestionar solicitudes de compra en lote. |
| **Administrador / Gestor Presupuestal** | Auditoría y procesamiento integral de cualquier lote de solicitudes CAPEX. | Supervisión / Control | Perfil con atribuciones de gobierno financiero. |

---

## 4. Diagrama del Flujo de Interacción Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Gestor en Sub-Consola Creación Masiva"]) --> check_template{"❓ ¿Dispone de la Plantilla Oficial?"}
    
    check_template -- "No" --> click_download["📥 Clic en Descargar Plantilla"]
    click_download --> download_excel["📄 Descarga de plantilla_creacion_oc_capex.xlsx"]
    download_excel --> fill_itemplans["📝 Diligenciar columna Itemplan con códigos de obra"]
    fill_itemplans --> upload_file
    
    check_template -- "Sí" --> upload_file["📂 Arrastrar o Seleccionar Archivo Excel en fupPlantillaCreacionOc"]
    upload_file --> validate_client{"❓ ¿Archivo Válido (.xlsx y <= 10MB)?"}
    
    validate_client -- "No" --> alert_format["⚠️ Alerta en Pantalla: Formato no admitido o peso excedido"]
    alert_format --> upload_file
    
    validate_client -- "Sí" --> click_process["👆 Clic en Procesar Archivo (btnProcesarArchivoCreacion)"]
    click_process --> show_spinner["⏳ Desplegar indicador: Validando Itemplans y saldos..."]
    show_spinner --> backend_eval["⚙️ Servidor evalúa estado PDT. OC, cotización aprobada y saldos PEP"]
    
    backend_eval --> render_grid["📋 Desplegar Grilla tblPrevisualizacionCreacionOc con Diagnósticos"]
    render_grid --> show_summary["📊 Desplegar Resumen: Total, Aptos, Rechazados y Monto S/"]
    
    show_summary --> check_aptos{"❓ ¿Existen Obras en Estado APTO?"}
    check_aptos -- "No (0 Aptos)" --> block_confirm["🔒 Botón de Confirmación deshabilitado"]
    block_confirm --> click_discard["❌ Clic en Descartar Lote y reintentar"]
    click_discard --> upload_file
    
    check_aptos -- "Sí (>= 1 Apto)" --> click_confirm["👆 Clic en Confirmar Generación"]
    click_confirm --> open_modal["🪟 Desplegar Modal de Confirmación mdlConfirmacionCreacion"]
    open_modal --> accept_modal["✅ Aceptar Generación de Solicitudes"]
    accept_modal --> persist_db["⚡ Persistir Solicitudes en Estado PENDIENTE (tipo = 1)"]
    persist_db --> show_success["🎉 Toast Verde MSG-MAS-SUC-055: N solicitudes generadas"]
    show_success --> reset_view["🔄 Limpiar vista y dejar lista para nuevo lote"]
    reset_view --> end_ok(["🔴 Fin: Solicitudes Encoladas para GETEC"])
```

---

## 5. Especificación Detallada de Componentes de Interfaz de Usuario (UI)

### 5.1 Panel Contenedor Principal (`pnlCargaMasivaCreacionOc`)
* **Ubicación:** Ruta `/solicitudes-oc-capex/creacion-masiva`.
* **Diseño:** Tarjeta de trabajo estructurada en 3 secciones funcionales:
  1. *Zona de Carga y Plantilla:* Botón de descarga y área de subida de archivo.
  2. *Zona de Auditoría y Grilla:* Tabla de resultados detallados fila por fila.
  3. *Zona de Consolidación y Acciones:* Barra inferior de resumen cuantitativo y botones de acción.

### 5.2 Botón de Descarga de Plantilla (`btnDescargarPlantillaCreacion`)
* **Etiqueta:** "Descargar Plantilla Oficial" con icono de Excel.
* **Comportamiento:** Descarga el archivo estructurado `plantilla_creacion_oc_capex.xlsx` con una sola columna cabecera: `Itemplan`.

### 5.3 Cargador de Archivos (`fupPlantillaCreacionOc`)
* **Tipo:** Área Drag & Drop con botón para examinar carpetas locales.
* **Restricciones:** Acepta únicamente archivos con formato `.xlsx`. Tamaño máximo permitido: 10 MB.
* **Feedback:** Muestra el nombre del archivo cargado, tamaño formateado y un botón contextual para remover el archivo.

### 5.4 Grilla de Previsualización y Diagnóstico (`tblPrevisualizacionCreacionOc`)
* **Columnas:**
  1. *Itemplan:* Código identificador de la obra (ej. `26-0001234567`).
  2. *Proyecto:* Nombre descriptivo del macroproyecto de inversión.
  3. *Subproyecto:* Nombre del subproyecto móvil.
  4. *Costo Cotizado (S/):* Monto aprobado de la orden de mano de obra.
  5. *PEP 1:* Código del elemento PEP principal.
  6. *PEP 2:* Código del elemento PEP secundario.
  7. *Estado Actual:* Estado operativo de la obra (debe ser `PDT. OC`).
  8. *Diagnóstico de Validación:* Motivo del resultado (ej. *"Apto para generación"*, *"Obra en estado REGISTRADO sin cotización"*, *"Saldo PEP insuficiente"*).
  9. *Estado:* Badge verde `APTO` o badge rojo `NO APTO`.
* **Comportamiento:** Paginación interactiva (10, 25, 50 registros por página) y ordenamiento por columnas. Filas no aptas resaltadas sutilmente en color de advertencia.

### 5.5 Etiqueta Informativa de Resumen (`lblResumenLoteCreacion`)
* **Contenido:** Exhibe de forma destacada:
  * Total de obras evaluadas.
  * Total de obras aprobadas (`Aptos`).
  * Total de obras rechazadas (`Rechazados`).
  * Monto presupuestal acumulado (S/) correspondiente a las obras aptas.

### 5.6 Botón de Confirmación Transaccional (`btnConfirmarGeneracionCreacion`)
* **Etiqueta:** "Generar Solicitudes de OC".
* **Comportamiento Reactivo:** Se habilita únicamente si el lote contiene al menos una obra en estado `APTO`. Al presionarse, abre el diálogo modal de confirmación `mdlConfirmacionCreacion`.

### 5.7 Botón de Descarte (`btnDescartarLoteCreacion`)
* **Etiqueta:** "Descartar Lote".
* **Acción:** Limpia el archivo cargado en memoria, resetea la grilla de previsualización y retorna el formulario a su estado inicial sin alterar ninguna base de datos.

### 5.8 Diálogo Modal de Confirmación (`mdlConfirmacionCreacion`)
* **Contenido:** Muestra el texto oficial `MSG-MAS-CNF-055`: *"¿Está seguro de generar las solicitudes de creación de OC para los {total_aptos} Itemplans válidos procesados?"*. Requiere confirmación explícita para proceder a la persistencia.

---

## 6. Matriz de Comportamiento Dinámico y Validaciones de Entrada

| Control / Elemento UI | Evento | Condición / Validación | Comportamiento y Feedback en Pantalla |
|---|---|---|---|
| `btnDescargarPlantillaCreacion` | Clic | Ninguna restricción. | Descarga local del archivo `plantilla_creacion_oc_capex.xlsx`. |
| `fupPlantillaCreacionOc` | Drop / Selección | Valida extensión `.xlsx` y peso $\le 10$ MB. | Muestra tarjeta con nombre y peso del archivo; habilita `btnProcesarArchivoCreacion`. |
| `btnProcesarArchivoCreacion` | Clic | Archivo presente en memoria. | Muestra overlay de carga y procesa validación en backend; puebla grilla y resumen. |
| `tblPrevisualizacionCreacionOc` | Renderizado | Obra en estado `PDT. OC` con cotización aprobada y saldo PEP. | Badge verde `APTO`. |
| `tblPrevisualizacionCreacionOc` | Renderizado | Obra no en `PDT. OC`, sin cotización o sin saldo PEP. | Badge rojo `NO APTO` y texto explicativo en columna Diagnóstico. |
| `btnConfirmarGeneracionCreacion` | Clic | `totalAptos > 0`. | Abre diálogo modal `mdlConfirmacionCreacion` con el conteo de obras válidas. |
| `mdlConfirmacionCreacion` | Confirmación | Clic en "Aceptar". | Envía lote al servidor, persiste en estado `PENDIENTE`, emite toast verde `MSG-MAS-SUC-055` y resetea vista. |
| `btnDescartarLoteCreacion` | Clic | Grilla poblada. | Limpia archivo, resetea la grilla y cancela el lote sin impacto en base de datos. |

---

## 7. Reglas de Negocio Funcionales y Políticas de Operación

* **`RN-MAS-001` (Condición Exclusiva para Creación de OC):** Solo se permite generar solicitud de creación de OC para aquellas obras que se encuentren en estado `PDT. OC` (`idEstadoPlan = 24`) y cuenten con su cotización técnica y económica de mano de obra formalmente aprobada. Obras en cualquier otro estado son rechazadas en el diagnóstico.
* **`RN-MAS-010` (Clasificación Presupuestaria CAPEX Exclusiva):** Toda solicitud generada se imputa a proyectos de inversión de capital vinculados a elementos `PEP 1` y `PEP 2` y producto estándar `5000045046` (`config_id_producto_capex`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1 / PEP 2):** El sistema audita concurrentemente que la sumatoria de los costos cotizados de las obras no supere el saldo disponible en los elementos PEP asociados en SAP ERP. Si el saldo es insuficiente, las obras excedentes son marcadas como `NO APTO`.
* **`RN-MAS-024` (Unicidad y Estado de Solicitud de Compra):** Cada orden generada en lote se da de alta en la entidad de solicitudes en estado inicial **`PENDIENTE`** (`estado = 1`, `tipo_solicitud = 1`) y vinculada unívocamente a su Itemplan, impidiendo que una misma obra tenga dos solicitudes de compra activas en simultáneo.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda solicitud generada persiste el identificador del gestor que procesó el lote y el timestamp exacto del sistema.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Exige sesión activa y posesión del permiso de creación masiva de órdenes de compra CAPEX.

---

## 8. Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Literal Oficial | Contexto de Aparición |
|---|:---:|---|---|
| `MSG-MAS-SUC-055` | Éxito | `"Se generaron exitosamente {total} solicitudes de creación de OC en estado PENDIENTE."` | Toast verde tras persistir satisfactoriamente las solicitudes en base de datos. |
| `MSG-MAS-GMC-005` | Error / Formato | `"El archivo cargado no cumple con el formato estructurado requerido."` | El archivo no contiene la columna `Itemplan` o presenta estructura corrupta. |
| `MSG-MAS-ERR-055` | Advertencia | `"El archivo contiene Itemplans no válidos o que no se encuentran en estado PDT. OC con cotización aprobada."` | Se detectan filas no aptas durante la previsualización del lote. |
| `MSG-MAS-PEP-003` | Error / Bloqueo | `"Saldo presupuestal insuficiente en los elementos PEP asociados para autorizar la emisión de OC."` | El costo acumulado sobrepasa el saldo presupuestal disponible en SAP ERP. |
| `MSG-MAS-CNF-055` | Confirmación | `"¿Está seguro de generar las solicitudes de creación de OC para los {total_aptos} Itemplans válidos procesados?"` | Mensaje dentro del diálogo modal antes de persistir las órdenes. |

---

## 9. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-MAS-055 @funcional @bdd
Característica: Carga y Procesamiento Masivo de Solicitudes de Creación de OC CAPEX

  Criterio 1: Carga, validación conforme y persistencia masiva exitosa (Happy Path)
    Dado que el gestor de red móvil accede a la sub-consola de creación masiva
    Y carga un archivo Excel con 15 Itemplans en estado "PDT. OC" con cotización aprobada y saldo PEP
    Cuando presiona el botón "btnProcesarArchivoCreacion"
    Entonces el sistema valida el lote y despliega las 15 filas en la grilla con badge verde "APTO"
    Y el resumen indica "Total: 15 | Aptos: 15 | Rechazados: 0"
    Cuando el gestor pulsa "btnConfirmarGeneracionCreacion" y confirma el diálogo modal
    Entonces el sistema persiste 15 solicitudes en estado "PENDIENTE" vinculadas a cada Itemplan
    Y muestra el mensaje de éxito oficial "MSG-MAS-SUC-055" con el total de 15 órdenes generadas

  Criterio 2: Detección y exclusión de obras no aptas en el lote
    Dado que el archivo Excel contiene 8 Itemplans, donde 6 están en "PDT. OC" y 2 en estado "REGISTRADO"
    Cuando el gestor procesa el archivo
    Entonces la grilla previsualiza 6 obras con badge "APTO" y 2 obras con badge "NO APTO" y diagnóstico explicativo
    Y el resumen señala "Aptos: 6 | Rechazados: 2"
    Y el botón de confirmación permite generar exclusivamente las 6 solicitudes válidas

  Criterio 3: Bloqueo de obras por insuficiencia de saldo en elemento PEP
    Dado que el costo acumulado de los Itemplans evaluados sobrepasa el saldo presupuestal disponible en su PEP 1
    Cuando el sistema audita concurrentemente la regla "RN-MAS-022"
    Entonces clasifica las obras excedentes con badge "NO APTO" y diagnóstico "Saldo PEP insuficiente"
    Y emite la alerta oficial "MSG-MAS-PEP-003" impidiendo la generación de dichas órdenes

  Criterio 4: Descarte voluntario del lote procesado
    Dado que el gestor visualiza la grilla de previsualización con resultados del análisis
    Cuando pulsa el botón "btnDescartarLoteCreacion"
    Entonces el sistema limpia el archivo en memoria y vacía la grilla de previsualización
    Y no realiza ninguna alteración en la base de datos
```

---

## 10. Matriz de Trazabilidad Funcional

| Código de Requerimiento | Componente UI | Regla de Negocio | Mensaje del Sistema | Escenario BDD |
|---|---|---|---|---|
| `HU-MAS-055-REQ-01` | `btnDescargarPlantillaCreacion` | Catálogo Oficial | N/A | Criterio 1 (Descarga plantilla) |
| `HU-MAS-055-REQ-02` | `fupPlantillaCreacionOc` | `RN-GLO-002` | `MSG-MAS-GMC-005` | Criterio 1 (Carga archivo) |
| `HU-MAS-055-REQ-03` | `tblPrevisualizacionCreacionOc` | `RN-MAS-001` | `MSG-MAS-ERR-055` | Criterio 2 (Validación estado y PO) |
| `HU-MAS-055-REQ-04` | `tblPrevisualizacionCreacionOc` | `RN-MAS-022` | `MSG-MAS-PEP-003` | Criterio 3 (Saldo PEP insuficiente) |
| `HU-MAS-055-REQ-05` | `btnConfirmarGeneracionCreacion` | `RN-MAS-010`, `RN-MAS-024` | `MSG-MAS-CNF-055` | Criterio 1 (Persistencia PENDIENTE) |
| `HU-MAS-055-REQ-06` | `pnlCargaMasivaCreacionOc` | `RN-GLO-001` | `MSG-MAS-SUC-055` | Criterio 1 (Éxito y auditoría) |
| `HU-MAS-055-REQ-07` | `btnDescartarLoteCreacion` | Descarte Cliente | N/A | Criterio 4 (Descarte voluntario) |

