# Especificación Funcional: HU-MAS-085

## Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-085`
* **Título:** Consola y Pre-validación Multicriterio de Carga Batch de Solicitudes OC Grupal vía Excel
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra Grupal (Bolsa Móvil)
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Alta
* **Estimación:** 8.00 Story Points (28.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En la gestión operativa de proyectos Más Despliegue, múltiples obras de despliegue móvil (obras hijas) se agrupan en una única estructura financiera denominada **Bolsa Móvil (Itemplan Grupal)**. Esta agrupación permite emitir una sola Orden de Compra (OC) en los sistemas corporativos de SAP ERP que ampara y financia la totalidad de las actividades ejecutadas por la contrata.

Cuando el área de compras de Telefónica o SAP genera la liquidación de las solicitudes emitidas, el Analista de Gestión Económica (GETEC) recibe archivos de hoja de cálculo que contienen los identificadores de liquidación: Cesta de Compras, Número de Orden de Compra y Costo Liquidado por SAP. 

Para procesar estas liquidaciones de forma masiva sin comprometer la integridad financiera ni corromper el estado de las obras, se requiere una **Consola de Ingesta y Pre-validación Multicriterio**. Este módulo ejecuta una verificación no destructiva preliminar que valida:
1. La tipología operativa seleccionada (Creación, Edición o Anulación de OC).
2. La existencia y condición activa de cada solicitud (14 caracteres, estado pendiente y libre de retenciones por quiebre presupuestal).
3. El cumplimiento del margen de tolerancia financiera entre el monto cotizado en la web y el monto liquidado en SAP ERP (`RN-MAS-023`).
4. La estricta unicidad de la Orden de Compra dentro del archivo y contra el historial corporativo de bolsas (`RN-MAS-024`).

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas / Gestión Económica):** Usuario operativo que recepciona las liquidaciones de SAP, carga el archivo batch y analiza las observaciones de la pre-validación.
* **Supervisor de Finanzas:** Audita las discrepancias de costos entre la cotización interna y la liquidación SAP, autorizando excepciones si corresponde.
* **Administrador del Sistema:** Supervisa el rendimiento del motor de pre-validación masiva y gestiona privilegios de acceso.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Selector dinámico de tipología de solicitud (Creación de OC = 1, Edición de OC = 2, Anulación de OC = 4).
  * Control interactivo drag-and-drop con filtro MIME estricto para archivos de hoja de cálculo (`.xlsx`, `.xls` hasta 15 MB).
  * Pre-validación no destructiva que evalúa formato de 14 caracteres, estado pendiente, marcas de quiebre y vigencia de contratos.
  * Verificación de márgenes de tolerancia de costo (diferencia menor o igual a 1.00 PEN o 5% para contratos en soles, y exención automática para contratos en dólares según `RN-MAS-023`).
  * Validación de unicidad de la Orden de Compra en el archivo y en la base de datos (`RN-MAS-024`).
  * Grilla de diagnóstico interactiva con fondos condicionales (verde para registros conformes y rojo/rosado para rechazados con detalle del motivo).
  * Contadores analíticos en tiempo real del lote analizado.
* **Fuera del Alcance:**
  * Persistencia definitiva de las órdenes de compra en la base de datos (atendido en `HU-MAS-086`).
  * Transición automática de obras hijas al estado en obra (atendido en `HU-MAS-087`).
  * Gestión unitaria individual de solicitudes de compra.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador accede a Consola de Atención Masiva"]) --> SeleccionaTipo["Operador selecciona Tipo de Solicitud en cboTipoSolicitudAtencion"]
    SeleccionaTipo --> CargarArchivo["Operador arrastra o selecciona archivo Excel en fupArchivoExcelAtencion"]
    
    CargarArchivo --> ValidaMimeCliente{"¿Archivo válido?<br>(.xlsx / .xls, ≤ 15 MB)"}
    ValidaMimeCliente -- "No" --> AlertaMime["Alerta MSG-MAS-OCG-016 y rechazo de archivo"]
    AlertaMime --> CargarArchivo
    
    ValidaMimeCliente -- "Sí" --> HabilitaProcesar["Muestra nombre de archivo y habilita botón 'Procesar'"]
    HabilitaProcesar --> ClickProcesar["Operador presiona 'btnProcesarArchivoExcel'"]
    
    ClickProcesar --> EnvioBackend["Envía archivo y tipo de solicitud al motor de pre-validación"]
    EnvioBackend --> AnalisisBatch["Backend evalúa sintaxis, estado pendiente, quiebres, unicidad y tolerancias"]
    
    AnalisisBatch --> RenderResultados["Renderiza tblPrevisualizacionAtencion y actualiza contadores"]
    RenderResultados --> EvaluaValidos{"¿Existen registros aptos para atención?"}
    
    EvaluaValidos -- "0 Registros Aptos" --> BloqueoContinuar["Botón de avance permanece deshabilitado"]
    BloqueoContinuar --> AjusteArchivo["Operador corrige archivo Excel y reintenta"]
    
    EvaluaValidos -- "≥ 1 Registro Apto" --> HabilitaContinuar["Habilita botón de avance hacia liquidación transaccional"]
    HabilitaContinuar --> ClickContinuar["Operador presiona 'Continuar a Liquidación' (HU-MAS-086)"]
    ClickContinuar --> Fin(["🔴 Fin de Pre-validación"])
```

### 3.1 Descripción de Etapas del Proceso
1. **Selección de Modalidad:** El operador elige la tipología de atención requerida (`1: Creación OC`, `2: Edición OC` o `4: Anulación OC`). Esta selección configura dinámicamente las validaciones de campos (por ejemplo, Cesta y OC son obligatorias exclusivamente en Creación).
2. **Ingesta del Archivo:** El usuario adjunta la hoja de cálculo generada a partir de las liquidaciones de SAP ERP. El control valida de forma inmediata la extensión y peso permitido.
3. **Análisis y Pre-validación:** Al presionar "Procesar Archivo", el motor analiza en memoria cada tupla:
   * Verifica que el código de solicitud posea exactamente 14 caracteres alfanuméricos (`MSG-MAS-OCG-017`).
   * Constata que la solicitud figure en estado pendiente en el sistema (`MSG-MAS-OCG-019`).
   * Valida que el Itemplan grupal no se encuentre retenido por condición de quiebre presupuestal (`MSG-MAS-OCG-020`).
   * En Creación, valida que la Orden de Compra no se repita dentro del mismo archivo (`MSG-MAS-OCG-023`) ni colisione con una OC previamente asignada en el sistema (`MSG-MAS-OCG-024`).
   * Aplica la regla de tolerancia de costos (`RN-MAS-023`): para moneda nacional (PEN), la diferencia entre el costo cotizado y el liquidado por SAP no debe superar 1.00 PEN ni el 5%; en moneda extranjera (USD), se omite la validación de margen por fluctuación cambiaria.
4. **Inspección Diagnóstica:** La grilla renderiza fila por fila el resultado del análisis:
   * Las filas aptas se presentan en verde con el badge `APTO PARA ATENCIÓN`.
   * Las filas con observaciones se destacan en rojo, indicando el motivo exacto del rechazo.
5. **Transición hacia Liquidación:** El sistema actualiza el contador de resumen (*"Se muestran la cantidad registros a cargar (X de Y)"*) y habilita el botón de paso para continuar con la liquidación transaccional (`HU-MAS-086`).

---

## 4. Matriz de Componentes UI y Controles Funcionales

Todos los identificadores de controles se apegan a la convención canónica de interfaces (`pnl`, `cbo`, `fup`, `lbl`, `btn`, `tbl`, `spn`, `tst`).

| Identificador Control | Tipo de Elemento | Obligatorio | Estado Inicial | Comportamiento y Validación Funcional |
|---|---|:---:|:---:|---|
| `pnlAtencionMasivaGrupal` | Panel Contenedor | Sí | Visible | Contenedor principal estructurado en secciones de selección, carga y diagnóstico. |
| `cboTipoSolicitudAtencion` | Selector Dropdown | Sí | Seleccione | Permite definir la modalidad: `1: Creación OC`, `2: Edición OC`, `4: Anulación OC`. Limpia resultados previos al conmutar. |
| `fupArchivoExcelAtencion` | Control Carga Archivo | Sí | Habilitado | Zona drag-and-drop y explorador. Acepta solo `.xlsx` y `.xls` hasta 15 MB. Emite `MSG-MAS-OCG-016` ante archivos no conformes. |
| `lblNombreArchivoExcel` | Etiqueta de Texto | No | Oculto | Exhibe nombre y tamaño del archivo seleccionado tras superar la validación de formato. |
| `btnProcesarArchivoExcel` | Botón Acción Principal | Sí | Deshabilitado | Se activa una vez cargado un archivo válido y seleccionado el tipo de solicitud. Dispara la pre-validación. |
| `pnlResumenValidacionLote` | Panel de Métricas | No | Oculto | Despliega contadores: Total Leídos, Registros Válidos (verde) e Inconsistencias (rojo). |
| `lblTituloCargaContador` | Etiqueta de Resumen | No | Oculto | Mensaje textual destacado: *"Se muestran la cantidad registros a cargar (X de Y)"*. |
| `lblTotalRegistrosProcesados`| Etiqueta Numérica | No | Oculto | Muestra el recuento total de solicitudes analizadas en el archivo. |
| `lblRegistrosValidos` | Etiqueta Numérica | No | Oculto | Muestra la cantidad de registros aptos que cumplen todas las reglas financieras. |
| `lblRegistrosRechazados` | Etiqueta Numérica | No | Oculto | Muestra la cantidad de registros que presentan observaciones o bloqueos. |
| `tblPrevisualizacionAtencion`| Grilla de Datos | Sí | Oculta | Grilla diagnóstica con paginación que exhibe el resultado pormenorizado fila por fila con código de colores. |
| `lblObservacionValidacionBadge`| Badge en Fila | Sí | Dinámico | Distintivo visual: verde `APTO PARA ATENCIÓN` o rojo con detalle textual del rechazo. |
| `btnContinuarLiquidacion` | Botón de Avance | Sí | Deshabilitado | Se habilita únicamente si existe al menos 1 registro apto. Enruta hacia la liquidación transaccional (`HU-MAS-086`). |
| `spnProcesandoArchivo` | Indicador de Progreso | No | Oculto | Spinner durante el análisis preliminar en el servidor. |
| `tstNotificacionAtencion` | Notificación Flotante | No | Oculto | Alerta temporal ante incidencias o confirmaciones operativas. |

---

## 5. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica y Validación Funcional | Impacto Operativo |
|---|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El lote puede abarcar bolsas de gasto o inversión; la pre-validación asegura la coherencia presupuestaria de la bolsa. | Evita colisiones de cuentas y errores de imputación contable. |
| `RN-MAS-011` | Asociación Jerárquica a Itemplan Grupal | Toda solicitud procesada debe pertenecer formalmente a una bolsa grupal activa en el sistema. | Preserva la estructura jerárquica de bolsas y obras hijas. |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La Orden de Compra ampara el financiamiento global del grupo de obras hijas vinculadas a la bolsa. | Consolidación y control de compras por lote. |
| `RN-MAS-022` | Validación de Disponibilidad y Contrato Marco | La bolsa no puede ser procesada si el contrato marco asociado está inactivo o vencido. | Asegura la legalidad y cobertura contractual de la compra. |
| `RN-MAS-023` | Tolerancia de Costos y Exención de Moneda Extranjera | En contratos en soles (`PEN`), el Costo SAP no debe discrepar en más de 1.00 PEN o 5% respecto al costo cotizado. En contratos en dólares (`USD`), se exime la tolerancia de margen. | Control riguroso de desviaciones presupuestales en moneda local y flexibilidad ante fluctuaciones cambiarias en USD. |
| `RN-MAS-024` | Unicidad de Orden de Compra y Control de Quiebres | La Orden de Compra debe ser estrictamente unívoca en el archivo y en el sistema histórico, y la solicitud debe encontrarse libre de retenciones por quiebre (`flg_quiebre = 0`). | Previene duplicidad de pagos y tramitación de obras retenidas financieramente. |
| `RN-GLO-001` | Auditoría Inmutable y Telemetría | Cada pre-validación registra traza de auditoría de consulta con el usuario y la marca de tiempo. | Trazabilidad y seguimiento de operaciones masivas. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del privilegio formal de atención masiva de compras. | Seguridad y control de acceso basado en roles. |

---

## 6. Catálogo de Mensajes del Sistema (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Desencadenante / Acción Requerida |
|---|:---:|---|---|
| `MSG-MAS-OCG-001` | Error / Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Pérdida de vigencia del token de seguridad. |
| `MSG-MAS-OCG-004` | Error / Validación | `"Tipo de Solicitud inválido."` | Envío de solicitud sin seleccionar una tipología válida en el selector. |
| `MSG-MAS-OCG-015` | Validación / UI | `"Debe seleccionar un archivo para procesar data."` | Pulsar procesar sin adjuntar documento en el control. |
| `MSG-MAS-OCG-016` | Validación / Formato | `"Sólo puede subir archivos de tipo excel (.xls , .xlsx)."` | Selección de archivo con extensión no autorizada. |
| `MSG-MAS-OCG-017` | Error / Fila | `"CÓDIGO DE SOLICITUD INVÁLIDO."` | Código de solicitud no cumple con la longitud fija de 14 caracteres. |
| `MSG-MAS-OCG-018` | Error / Fila | `"NO SE ENCONTRÓ UNA SOLICITUD VÁLIDA."` | Código de solicitud inexistente en el catálogo de solicitudes de bolsa. |
| `MSG-MAS-OCG-019` | Error / Fila | `"LA SOLICITUD NO ESTA PENDIENTE."` | La solicitud ya fue atendida previamente o se encuentra en estado cancelado. |
| `MSG-MAS-OCG-020` | Error / Fila | `"ITEMPLAN GRUPAL EN QUIEBRE."` | La solicitud pertenece a una bolsa retenida por quiebre presupuestal (`flg_quiebre = 1`). |
| `MSG-MAS-OCG-021` | Error / Fila | `"ESTADO DE ITEMPLAN GRUPAL INVÁLIDO."` | Estado de la bolsa incompatible con la modalidad de atención. |
| `MSG-MAS-OCG-022` | Error / Fila | `"CESTA OBLIGATORIA." / "ORDEN DE COMPRA OBLIGATORIA."` | Campos mandatorios vacíos en la modalidad de Creación de OC. |
| `MSG-MAS-OCG-023` | Error / Fila | `"ORDEN COMPRA REPETIDA EN ARCHIVO."` | Dos o más filas dentro del mismo archivo comparten el mismo número de OC. |
| `MSG-MAS-OCG-024` | Error / Fila | `"ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL."` | El número de OC ya se encuentra asignado a otra bolsa en el sistema histórico (`RN-MAS-024`). |
| `MSG-MAS-OCG-025` | Error / Fila | `"COSTO SAP INVÁLIDO." / "COSTO SAP FUERA DE MARGEN."` | Monto SAP no numérico o fuera del margen de tolerancia del 5% / 1.00 PEN (`RN-MAS-023`). |

---

## 7. Casos de Uso y Escenarios de Prueba Gherkin (BDD Exhaustivos)

```gherkin
@HU-MAS-085 @smoke @happy_path @upload
Escenario: Pre-validación exitosa de lote de Creación de OC Grupal 100% válido
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" está autenticado
  Y selecciona la modalidad "Creación OC" en "cboTipoSolicitudAtencion"
  Cuando adjunta un archivo Excel con 25 solicitudes pendientes y sin quiebres
  Y todos los números de OC son unívocos y los costos SAP concuerdan con el margen del 5%
  Y pulsa el botón "btnProcesarArchivoExcel"
  Entonces el sistema procesa el archivo y despliega la grilla "tblPrevisualizacionAtencion"
  Y todas las filas se muestran con badge verde "APTO PARA ATENCIÓN"
  Y el contador "lblTituloCargaContador" indica "Se muestran la cantidad registros a cargar (25 de 25)"
  Y el botón "btnContinuarLiquidacion" queda habilitado

@HU-MAS-085 @negative @tolerance_cost
Escenario: Detección y rechazo de fila con Costo SAP fuera del margen de tolerancia (PEN)
  Dado que el archivo Excel contiene una solicitud en soles con costo web de 10,000.00 PEN
  Y el costo SAP ingresado es de 12,000.00 PEN (discrepancia mayor a 1.00 PEN y al 5%)
  Cuando el analista pulsa "btnProcesarArchivoExcel"
  Entonces el sistema marca dicha fila en color rojo con el mensaje "MSG-MAS-OCG-025"
  Y excluye el registro del lote válido para atención masiva

@HU-MAS-085 @happy_path @usd_tolerance_exemption
Escenario: Exención de tolerancia de costos para contratos en moneda extranjera (USD)
  Dado que la solicitud en evaluación pertenece a un contrato pactado en dólares estadounidenses ("USD")
  Y el costo web cotizado es de 5,000.00 USD y el costo SAP liquidado es de 5,400.00 USD (discrepancia del 8%)
  Cuando el sistema ejecuta la pre-validación aplicando "RN-MAS-023"
  Entonces el sistema exime el control de margen financiero por tratarse de moneda extranjera
  Y califica la fila con badge verde "APTO PARA ATENCIÓN"

@HU-MAS-085 @negative @duplicate_oc
Escenario: Detección de Orden de Compra duplicada en base de datos
  Dado que el archivo Excel contiene el número de OC "4500987654"
  Y dicho número de OC ya se encuentra registrado y activo en la base de datos
  Cuando se procesa el archivo
  Entonces el sistema detecta la colisión mediante "RN-MAS-024"
  Y marca la fila observada con el mensaje "MSG-MAS-OCG-024" ("ORDEN COMPRA YA EXISTE EN UN ITEMPLAN GRUPAL.")
  Y mantiene la fila como no apta para atención

@HU-MAS-085 @negative @quiebre_active
Escenario: Detección de solicitud retenida en quiebre presupuestal
  Dado que una de las solicitudes ingresadas en el archivo tiene "flg_quiebre = 1" en el sistema
  Cuando el sistema ejecuta el análisis
  Entonces la fila se resalta en rojo con el comentario "MSG-MAS-OCG-020" ("ITEMPLAN GRUPAL EN QUIEBRE.")
  Y no permite su procesamiento hasta que sea regularizada en la bandeja de quiebres
```

---

## 8. Interacciones con Otros Módulos y Dependencias

* **Módulo Origen:** `HU-MAS-043` (Bandeja de Órdenes de Compra CAPEX y Solicitudes) y `HU-MAS-047` (Gestión de Órdenes de Compra y Bolsas Móviles). Provee las solicitudes en estado pendiente que serán liquidadas.
* **Módulo Siguiente Inmediato:** `HU-MAS-086` (Liquidación Transaccional Batch de Solicitudes y Conciliación SAP). Recibe el lote de solicitudes pre-validadas y confirmadas para ejecutar la persistencia definitiva y el compromiso de fondos.
* **Módulo Downstream:** `HU-MAS-087` (Despacho y Activación Masiva Fast-Track de Obras Hijas). Recibe la confirmación de la OC para promover masivamente a las obras hijas a estado `EN OBRA`.

---

## 9. Validaciones de Datos y Tratamiento de Errores

| Escenario de Error | Condición Disparadora | Comportamiento del Sistema | Mensaje Mostrado |
|---|---|---|---|
| Archivo no seleccionado | Clic en procesar sin documento adjunto. | Bloqueo en cliente con alerta informativa. | `MSG-MAS-OCG-015` |
| Formato inválido | Selección de archivo no compatible (ej. PDF, CSV). | Rechazo inmediato de carga en cliente. | `MSG-MAS-OCG-016` |
| Longitud errónea | Código de solicitud diferente a 14 caracteres. | Fila diagnosticada con error de longitud. | `MSG-MAS-OCG-017` |
| Solicitud no pendiente | Solicitud ya atendida o cancelada previamente. | Fila rechazada indicando estado no apto. | `MSG-MAS-OCG-019` |
| Quiebre activo | Bolsa en condición de quiebre financiero. | Fila rechazada con indicación de quiebre. | `MSG-MAS-OCG-020` |
| OC repetida en archivo | Dos filas comparten la misma Orden de Compra. | Ambas filas se marcan con error de colisión interna. | `MSG-MAS-OCG-023` |
| OC existente en sistema | Número de OC ya asignado a otra bolsa en BD. | Fila observada por duplicidad histórica. | `MSG-MAS-OCG-024` |
| Desviación de costo (PEN)| Diferencia mayor a 1.00 PEN y 5% en contratos soles. | Fila rechazada por exceso de tolerancia. | `MSG-MAS-OCG-025` |

---

## 10. Glosario de Términos de Negocio

* **Orden de Compra Grupal (Bolsa Móvil):** Instrumento financiero y contractual que consolida el financiamiento de múltiples obras hijas bajo un único número de compromiso en SAP ERP.
* **Pre-validación Multicriterio:** Proceso no destructivo de análisis exhaustivo en memoria que verifica la consistencia sintáctica, operativa y financiera de un archivo antes de la persistencia.
* **Margen de Tolerancia Financiera:** Rango de variación admitido entre el costo cotizado en la plataforma web y el costo liquidado por SAP ERP (hasta 1.00 PEN o 5% en moneda nacional).
* **Quiebre Presupuestal:** Condición de bloqueo operativo impuesta a una obra o bolsa cuando los costos reales superan los techos financieros autorizados o se detectan desviaciones contractuales críticas.
* **Cesta de Compras (SAP):** Identificador intermedio emitido por los sistemas ERP de compras previo a la generación formal de la Orden de Compra definitiva.

