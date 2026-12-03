# Especificación Funcional: HU-MAS-087

## Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (RN-MAS-021)

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-087`
* **Título:** Motor de Herencia Presupuestal y Despacho Automático Fast-Track de Obras Hijas (`RN-MAS-021`)
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Despacho Automático de Obras
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_oc_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Alta
* **Estimación:** 6.00 Story Points (34.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En los proyectos de infraestructura de telecomunicaciones bajo la modalidad de Más Despliegue, decenas o cientos de obras de despliegue móvil (obras secundarias u obras hijas) se consolidan operativamente bajo un contenedor presupuestal denominado **Bolsa Móvil (Itemplan Grupal)**. Esta estructura centraliza la gestión contractual y económica, permitiendo emitir una única Orden de Compra (OC) y Cesta en SAP ERP que ampara formalmente el techo presupuestario del grupo de obras.

Una vez que la solicitud de Creación de OC de la bolsa ha sido liquidada exitosamente por el área de Finanzas y Gestión Económica (`HU-MAS-086`), el sistema requiere activar el **Motor de Herencia Presupuestal y Despacho Automático Fast-Track**. 

Este mecanismo implementa la regla de negocio nuclear `RN-MAS-021`, la cual erradica por completo la tramitación burocrática e individualizada de solicitudes de compra para cada una de las obras hijas cotizadas. En lugar de someter a cada obra hija al prolongado circuito de espera de orden de compra (estado `PDT. OC`), el motor Fast-Track:
1. Identifica automáticamente todas las obras hijas vinculadas a la bolsa que cuentan con cotización aprobada y se encuentran en estado **EN APROBACIÓN**.
2. Hereda directamente el número de Orden de Compra y Cesta emitidos para la bolsa contenedora.
3. Genera el correlativo de solicitud hijo y asienta la imputación presupuestaria correspondiente según la naturaleza financiera del proyecto:
   - **Proyectos de Inversión (CAPEX):** Imputación directa del elemento de desglose presupuestal PEP 2.
   - **Proyectos de Gasto Operativo (OPEX):** Imputación de Centro de Costos (CECO), Cuenta Contable, Área Funcional, Línea OPEX y derivación automática obligatoria del Identificador de Producto cuando el contrato marco corresponde a Telefónica del Perú (`RN-MAS-010`).
4. Conmuta de forma inmediata e irreversible el estado de las obras hijas hacia **EN OBRA**, habilitando a las contratas colaboradoras para iniciar trabajos físicos en campo sin demoras administrativas.

### 2.2 Actores y Roles Involucrados
* **Sistema Orquestador HubLean (Proceso Automático):** Disparador en segundo plano que orquesta la herencia presupuestal y mutación masiva de estados tras el commit de la bolsa.
* **Analista GETEC (Finanzas / Gestión Económica):** Supervisa el volumen consolidado de obras despachadas y valida la consistencia de las imputaciones financieras.
* **Gestor Integratel / Gestor Móvil:** Monitorea la habilitación operativa de las obras hijas y coordina el inicio de las actividades en campo con las empresas contratistas.
* **Administrador del Sistema:** Audita las bitácoras del motor Fast-Track y atiende contingencias de cuentas contables sin producto asociado.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Disparo automático del despacho Fast-Track inmediatamente posterior a la liquidación de la bolsa en modalidad Creación de OC (`HU-MAS-086`).
  * Filtrado e identificación de obras hijas activas en estado `EN APROBACIÓN` vinculadas al contenedor macro de bolsa.
  * Herencia sincrónica de la Orden de Compra y Cesta asignadas a la bolsa.
  * Generación del código secuencial de solicitud hijo en estado `ATENDIDO`.
  * Imputación de la estructura financiera CAPEX (PEP 2) u OPEX (CECO, Cuenta, Área Funcional, Línea OPEX e ID Producto derivado).
  * Promoción directa y masiva de las obras hijas al estado `EN OBRA`, omitiendo el estado intermedio `PDT. OC`.
  * Despliegue del panel de resultados `pnlResultadoFastTrack` con resumen cuantitativo y grilla detallada de auditoría.
  * Exportación de la bitácora de ejecución a hoja de cálculo Excel.
* **Fuera del Alcance:**
  * Obras hijas vinculadas a bolsas atendidas en modalidades de Edición o Anulación de OC (el despacho Fast-Track aplica únicamente a Creación de OC).
  * Obras secundarias que no cuenten con cotización previa de Mano de Obra en estado aprobado.
  * Obras ejecutadas bajo el circuito tradicional unitario fuera de bolsa.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Liquidación Exitosa de Creación OC en Bolsa (HU-MAS-086)"]) --> VerificarModalidad{"¿Modalidad es Creación de OC?"}
    
    VerificarModalidad -- No --> FinOmitido(["🔴 Fin: Fast-Track no aplica para Edición ni Anulación"])
    
    VerificarModalidad -- Sí --> RecuperarHijos["Recuperar obras hijas subordinadas al Itemplan Bolsa"]
    RecuperarHijos --> FiltrarEstado{"¿Obra hija en estado 'EN APROBACIÓN'?"}
    
    FiltrarEstado -- No --> OmitirObra["Omitir obra: Mantiene su estado operativo actual"]
    OmitirObra --> SiguienteObra{"¿Quedan obras hijas pendientes?"}
    
    FiltrarEstado -- Sí --> EvaluarPresupuesto{"Evaluar Naturaleza Presupuestal de la Bolsa"}
    
    EvaluarPresupuesto -- CAPEX --> ImputarCapex["Asignar elemento PEP 2 de la bolsa a la obra hija"]
    
    EvaluarPresupuesto -- OPEX --> EvaluarContrato{"¿Contrato Marco corresponde a TDP?"}
    EvaluarContrato -- No --> ImputarOpexStandard["Asignar CECO, Cuenta, Área Funcional y Línea OPEX"]
    
    EvaluarContrato -- Sí --> BuscarProducto{"Consultar catálogo Cuenta x Producto"}
    BuscarProducto -- No Existe --> DispararErrorProducto["Interrumpir obra hija y registrar alerta 'MSG-MAS-OCG-026'"]
    DispararErrorProducto --> RevertirObraHija["Revertir mutación de obra hija específica"]
    RevertirObraHija --> SiguienteObra
    
    BuscarProducto -- Existe --> DerivarProducto["Asignar CECO, Cuenta, Área Funcional, Línea OPEX e ID Producto"]
    
    ImputarCapex --> AsignarDatosBolsa["Heredar Orden de Compra y Cesta de la Bolsa contenedora"]
    ImputarOpexStandard --> AsignarDatosBolsa
    DerivarProducto --> AsignarDatosBolsa
    
    AsignarDatosBolsa --> GenerarSolicitudHijo["Generar nuevo correlativo de solicitud hijo en estado 'ATENDIDO'"]
    GenerarSolicitudHijo --> PromoverEstado["Promover obra hija directamente a estado 'EN OBRA' (Bypass PDT. OC)"]
    PromoverEstado --> RegistrarAuditoria["Persistir trazabilidad inmutable y registrar log de auditoría"]
    
    RegistrarAuditoria --> SiguienteObra
    
    SiguienteObra -- Sí --> FiltrarEstado
    SiguienteObra -- No --> ConsolidarResultados["Consolidar total de obras hijas promovidas"]
    
    ConsolidarResultados --> DesplegarPanel["Desplegar en pantalla panel de resultados 'pnlResultadoFastTrack'"]
    DesplegarPanel --> MostrarNotificacion["Emitir notificación de éxito 'MSG-MAS-SUC-087'"]
    MostrarNotificacion --> OpcionesGestor{"¿Gestor requiere exportar bitácora?"}
    
    OpcionesGestor -- Sí --> ClickExportar["Gestor pulsa 'btnExportarReporteFastTrack'"]
    ClickExportar --> DescargarExcel["Descargar informe consolidado en formato Excel"]
    DescargarExcel --> FinExito(["🟢 Fin: Obras hijas en campo listas para ejecución"])
    
    OpcionesGestor -- No --> FinExito
```

---

## 4. Matriz de Componentes de Interfaz y Controles de Pantalla

| Identificador de Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `pnlResultadoFastTrack` | Panel Contenedor de Resultados | **Sí** | Despliega el resumen analítico y los resultados del despacho masivo de obras hijas. | Se visualiza automáticamente tras la liquidación exitosa de la bolsa contenedora. |
| `lblTotalHijosPromovidos` | Etiqueta Numérica Destacada | **Sí** | Informa el conteo total de obras hijas que fueron promovidas a ejecución en campo. | Muestra el chip con formato: "{X} obras hijas promovidas a EN OBRA exitosamente". |
| `tblDetalleHijosPromovidos` | Grilla de Datos de Auditoría | **Sí** | Presenta la relación pormenorizada de cada obra hija procesada y sus valores heredados. | Grilla interactiva paginada con columnas de código, estados, OC, cesta y financiamiento. |
| `lblFilaHijoNumero` | Etiqueta en Fila de Grilla | **Sí** | Muestra el número ordinal correlativo de la fila. | Índice secuencial ascendente (1, 2, 3...). |
| `lblItemplanHijo` | Etiqueta en Fila de Grilla | **Sí** | Muestra el código único del Itemplan hijo promovido. | Texto resaltado con tipografía monospace (ejemplo: `24-0100000101`). |
| `lblEstadoHijoAnterior` | Indicador de Estado Previo | **Sí** | Visualiza el estado operativo que tenía la obra hija antes del proceso. | Badge en color ámbar: `EN APROBACIÓN`. |
| `lblEstadoHijoNuevo` | Indicador de Nuevo Estado | **Sí** | Visualiza el nuevo estado alcanzado por el bypass de compra. | Badge en color verde esmeralda: `EN OBRA`. |
| `lblOcHeredada` | Etiqueta en Fila de Grilla | **Sí** | Muestra la Orden de Compra heredada de la bolsa contenedora. | Formato formal de diez dígitos numéricos provisto por SAP ERP. |
| `lblCestaHeredada` | Etiqueta en Fila de Grilla | **Sí** | Muestra el código de Cesta SAP heredado de la bolsa contenedora. | Código formal de Cesta de Compras. |
| `lblTipoFinanciamientoImputado` | Etiqueta en Fila de Grilla | **Sí** | Informa la naturaleza presupuestal y la estructura financiera asignada. | Muestra `CAPEX (PEP 2: {pep})` o `OPEX (CECO: {ceco})`. |
| `lblIdProductoDerivado` | Etiqueta en Fila de Grilla | **No** | Visualiza el identificador de producto contable asignado a la obra. | Se visualiza únicamente en obras OPEX con contrato Telefónica del Perú (`RN-MAS-010`). |
| `btnExportarReporteFastTrack` | Botón de Acción de Descarga | **No** | Permite descargar el informe de auditoría en hoja de cálculo Excel. Dispara `onClick`. | Genera y descarga el archivo `.xlsx` con la bitácora completa de las obras despachadas. |
| `tstNotificacionFastTrack` | Componente de Notificación | **No** | Comunica el éxito global de la orquestación Fast-Track. | Despliega el mensaje oficial `MSG-MAS-SUC-087`. |

---

## 5. Reglas de Negocio Funcionales (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** 
  - Si la bolsa es de naturaleza CAPEX (`tipo_presupuesto = 1`), el motor imputa a cada obra hija su elemento PEP 2.
  - Si la bolsa es OPEX (`tipo_presupuesto = 2`), se imputa Centro de Costos, Cuenta Contable, Área Funcional y Línea OPEX. Cuando el contrato marco corresponde a Telefónica del Perú (`id_contrato_padre = 1`), es estrictamente obligatorio derivar el `id_producto` correspondiente desde el catálogo `cuenta_x_producto`.
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal):** Todas las obras promovidas deben pertenecer formalmente a la relación jerárquica madre-hijo del contenedor macro `itemplan_bolsa` procesado.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** Las obras hijas absorben la Orden de Compra y la Cesta de la bolsa, fijando su posición presupuestal individual en `posicion = 1`.
* **`RN-MAS-021` (Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo en Aprobación):** Al liquidarse la Creación de OC de la bolsa, todas las obras hijas en estado `EN APROBACIÓN` heredan directamente la Orden de Compra y transicionan a `EN OBRA`, omitiendo completamente la fase intermedia `PDT. OC`.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal y Contrato Marco):** Las obras hijas heredan la garantía presupuestaria y la vigencia contractual validadas previamente a nivel de la bolsa contenedora.
* **`RN-GLO-001` (Auditoría Inmutable del Sistema):** Cada promoción de obra hija persiste fecha, hora, usuario responsable y genera registros obligatorios de trazabilidad en las tablas de solicitudes y órdenes de compra.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La ejecución automática o manual del motor Fast-Track exige privilegios autorizados en el módulo de compras de Más Despliegue.

---

## 6. Mensajería Oficial del Sistema

| Código de Mensaje | Tipo de Mensaje | Texto Oficial del Sistema | Criterio de Activación |
|---|:---:|---|---|
| `MSG-MAS-SUC-087` | Éxito Operativo | `"Mecanismo Fast-Track ejecutado: {count} obras hijas fueron promovidas exitosamente al estado EN OBRA con su OC heredada."` | Desplegado al concluir satisfactoriamente el procesamiento masivo de obras hijas. |
| `MSG-MAS-OCG-026` | Bloqueo Contable | `"No se encontró el id producto asociado a la cuenta."` | Presentado cuando una obra OPEX con contrato TDP posee una cuenta contable sin equivalencia en el catálogo de productos. |
| `MSG-MAS-ERR-087` | Error de Orquestación | `"Error al ejecutar la orquestación Fast-Track para las obras hijas de la bolsa."` | Disparado ante fallas imprevistas de base de datos o inconsistencias graves en el procesamiento en bloque. |

---

## 7. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-087 @smoke @happy_path @fast_track
Escenario: Ejecución automática exitosa del mecanismo Fast-Track para obras hijas en Creación de OC
  Dado que una solicitud de bolsa de Creación de OC fue atendida exitosamente con OC "4500998877" y Cesta "1002345"
  Y la bolsa contiene 12 obras hijas en estado "EN APROBACIÓN"
  Cuando el motor de orquestación Fast-Track procesa la bolsa mediante "RN-MAS-021"
  Entonces el sistema recupera las 12 obras hijas
  Y genera para cada una un nuevo código correlativo de solicitud hijo
  Y actualiza el maestro de cada hijo transicionándolo directamente al estado "EN OBRA"
  Y asigna a cada hijo la OC "4500998877" y la Cesta "1002345"
  Y crea el registro de solicitud hijo en estado "ATENDIDO"
  Y despliega en pantalla el panel "pnlResultadoFastTrack" informando "12 obras hijas promovidas exitosamente"

@HU-MAS-087 @happy_path @fast_track_capex
Escenario: Imputación estructural en obras hijas bajo financiamiento CAPEX
  Dado que la bolsa atendida corresponde a presupuesto de inversión "CAPEX"
  Cuando el motor Fast-Track promueve a las obras hijas
  Entonces el sistema imputa a cada obra hija el elemento "pep2" asociado a la bolsa según "RN-MAS-010"
  Y no exige imputación de cuentas contables OPEX

@HU-MAS-087 @happy_path @fast_track_opex_tdp
Escenario: Imputación y derivación obligatoria de ID Producto en obras hijas OPEX con contrato TDP
  Dado que la bolsa atendida opera bajo financiamiento "OPEX"
  Y el contrato marco corresponde a Telefónica del Perú ("id_contrato_padre = 1")
  Cuando el motor Fast-Track procesa a las obras hijas
  Entonces el sistema imputa "ceco", "cuenta", "area_funcional" e "idlineaopex"
  Y consulta el catálogo de productos para derivar automáticamente el "id_producto"
  Y persiste el id_producto derivado en el registro de cada obra hija

@HU-MAS-087 @negative @missing_id_producto
Escenario: Detección de cuenta contable sin ID Producto asociado en contrato TDP
  Dado que una obra hija opera bajo OPEX con contrato marco TDP
  Pero la cuenta contable asignada no posee correspondencia en el catálogo de productos
  Cuando el sistema intenta derivar el producto contable
  Entonces el motor interrumpe el procesamiento de esa obra
  Y emite la excepción con el mensaje "MSG-MAS-OCG-026"
  Y revierte la transición de dicha obra para evitar inconsistencias contables

@HU-MAS-087 @alternative @bypass_pdt_oc
Escenario: Verificación de omisión estricta de la fase intermedia PDT. OC
  Dado que las obras hijas se encontraban en estado "EN APROBACIÓN"
  Cuando se ejecuta el Fast-Track tras la liquidación de la bolsa
  Entonces ninguna obra hija transiciona al estado intermedio "PDT. OC"
  Sino que avanzan directamente hacia "EN OBRA"
  Cumpliendo con la optimización de flujo establecida en "RN-MAS-021"
```

---

## 8. Casos Extremos y Condiciones de Borde

1. **Bolsa Contenedora sin Obras Hijas en Estado Aprobación:**
   - *Comportamiento Esperado:* Si la bolsa no registra obras hijas en `EN APROBACIÓN` (por ejemplo, todas ya fueron atendidas o están canceladas), el motor finaliza sin errores, reportando cero obras promovidas y sin generar solicitudes redundantes.
2. **Concurrencia en la Modificación de Obras Hijas:**
   - *Comportamiento Esperado:* Si un gestor intenta cancelar o modificar una obra hija en el mismo milisegundo en que corre el Fast-Track, la consulta transaccional con bloqueo a nivel de fila garantiza que solo se procesen obras en condición íntegra y consistente.
3. **Falla en la Asignación de ID Producto en una Obra de un Grupo Multiobram:**
   - *Comportamiento Esperado:* Si de 15 obras hijas una de ellas carece de ID Producto en OPEX TDP, se interrumpe y revierte únicamente la obra observada con `MSG-MAS-OCG-026`, asegurando que las 14 restantes que cumplen las reglas queden despachadas sin bloquear el proyecto completo.
4. **Reejecución Idempotente del Motor:**
   - *Comportamiento Esperado:* Si el motor es invocado nuevamente para una bolsa ya procesada, el filtro excluye a las obras que ya se encuentran en estado `EN OBRA`, evitando generar dobles solicitudes o alterar correlativos existentes.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Previa Requerida:** `HU-MAS-086` (Liquidación Transaccional Batch de Solicitudes de Bolsa y Conciliación SAP).
* **Módulos Posteriores Conectados:**
  * Módulo de Liquidación y Certificación de Obras Móviles (`HU-MAS-025`, `HU-MAS-026`).
  * Consola de Consulta y Monitoreo de Solicitudes de Orden de Compra Grupal (`HU-MAS-088`).
* **Dependencias de Catálogos:** Requiere la disponibilidad del catálogo maestro de equivalencias de cuentas y productos (`cuenta_x_producto`) para contratos de Telefónica del Perú.

---

## 10. Matriz de Control de Calidad y Criterios de Aceptación (DoD)

| Criterio de Calidad | Verificación Funcional | Estado |
|---|---|:---:|
| **Cumplimiento de Regla Fast-Track** | Verificación estricta de que las obras hijas pasan de `EN APROBACIÓN` a `EN OBRA` sin tocar `PDT. OC` (`RN-MAS-021`). | ✅ Cumple |
| **Herencia de Parámetros de Compra** | Asignación exacta de Orden de Compra y Cesta originarias de la bolsa contenedora. | ✅ Cumple |
| **Imputación Presupuestaria Dual** | Soporte condicional para estructuras CAPEX (PEP 2) y OPEX (CECO/Cuenta/Línea e ID Producto). | ✅ Cumple |
| **Validación de ID Producto en TDP** | Verificación obligatoria de equivalencia en catálogo contable para contratos TDP con alerta `MSG-MAS-OCG-026`. | ✅ Cumple |
| **Trazabilidad Inmutable** | Generación de solicitudes correlativas hijo y persistencia de fechas y usuarios responsables (`RN-GLO-001`). | ✅ Cumple |
| **Presentación y Experiencia de Usuario** | Panel de resultados con grilla paginada, chips informativos y opción de exportación a Excel. | ✅ Cumple |
| **Integridad del Documento** | Redacción en Markdown puro sin HTML ni dependencias técnicas de base de datos. | ✅ Cumple |

