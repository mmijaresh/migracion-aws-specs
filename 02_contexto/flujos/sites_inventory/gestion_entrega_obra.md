---
flow_id: FLUJO-SIT-GES-ENT-OBR
name: Flujo Oficial de Gestión de Entrega de Obra (B&S Fase 6 - Archivo LPE)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Empresa Colaboradora Torrero / Contratista (EECC)
  - Gestor de Obra Integratel
  - Gestor de Energía Integratel (Frente Concurrente)
  - Motor de Inventario y Workflows (HubLean)
---

# Flujo Oficial de Gestión de Entrega de Obra (B&S Fase 6 - Archivo LPE)

> **Identificador del Flujo:** `FLUJO-SIT-GES-ENT-OBR`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean` (`ms-0001-site_inventory` / `fe-0001-site_inventory`)  
> **Fase del Ciclo de Vida:** Etapa 6 de 8 (`Gestión de Entrega de Obra` $\rightarrow$ Carga y Validación de Archivo LPE) dentro de `FLUJO-SIT-BYS`  
> **Handoff Previo:** `HU-SIT-053` (Validación Legal de Saneamiento y Contratos, conmutación a macro-estado `Finalizado B&S` y apertura concurrente de Etapa 6 y Etapa 7)  
> **Historia de Usuario Relacionada:** `HU-SIT-054` (Registro y Validación de Entrega Física de Obra - Archivo LPE)  
> **Handoff Posterior:** `HU-SIT-057` (Gestión de Implementación - Acta de Aceptación) tras sincronización concurrente con `HU-SIT-056` (Validación Dual de Energía AC/DC)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo operativo, documental y de control de calidad para la **Etapa 6: Gestión de Entrega de Obra**, gobernando la presentación por parte de la Empresa Colaboradora (`Torrero` o `Contratista`) de la Licencia/Acta de Entrega de Obra (`LPE *`) que certifica la culminación física de la infraestructura civil y montaje de torre, y su posterior dictamen técnico por el Gestor de Obra de Integratel, evaluando la compuerta lógica concurrente con el frente paralelo de Energía para la promoción del sitio a la fase de implementación.

### 1.2 Alcance
Aplica a:
- Coordinadores de obra y residentes de las Empresas Colaboradoras con permisos de `Registrar LPE` y `Editar LPE`.
- Inspectores técnicos y Gestores de Obra de Integratel con permiso de `Validar LPE`.
- El flujo abarca:
  1. **Sub-fase 6.1 (Registro EECC):** Acceso a la consola en la sub-pestaña `REGISTRO`, apertura del Drawer `SearchSanitationDeliveryWorkFormLpe`, consulta de observaciones previas si el expediente fue devuelto, carga obligatoria del archivo `LPE *` (.pdf, .doc, .docx, .xls, .xlsx $\le$ 10MB) y guardado, transicionando a `Pendiente Validación`.
  2. **Sub-fase 6.2 (Validación Integratel):** Inspección en la sub-pestaña `VALIDACIÓN`, visualización de detalle con descarga del archivo LPE (`SearchSanitationDeliveryWorkDetail`), y emisión del dictamen resolutivo:
     - **Aprobar (`Validado`):** Conmuta a validado y evalúa la compuerta concurrente AND (`RN-SIT-262`). Si Gestión de Energía ya está validada, promueve el candidato a `Gestión de Implementación` (`En Proceso de Implementación`).
     - **Observar (`Devuelto`):** Registra observación técnica obligatoria (`RN-SIT-261`) y reactiva la edición en `REGISTRO` para la EECC.
     - **Truncar (`Rechazado`):** Registra fecha y motivo de trunco, conmuta el macro-estado a `Trunco en B&S` y propaga en cascada la cancelación hacia el frente de Energía y el inventario maestro (`RN-SIT-263`).

### 1.3 Matriz RACI

| Actividad Operativa / Decisión | Empresa Colaboradora (EECC) | Gestor de Obra Integratel | HubLean (Sistema) |
| :--- | :---: | :---: | :---: |
| **Acceso a Bandeja de Entrega de Obra (`REGISTRO`)** | **A / R** | I | C |
| **Apertura de Formulario "Atender LPE / Editar"** | **A / R** | - | C |
| **Carga Obligatoria de Archivo LPE (.pdf, .doc, etc. $\le$ 10MB)** | **A / R** | - | C |
| **Validación de Tamaño y Formatos Permitidos** | I | - | **A / R (Automático)** |
| **Transición de Obra a "Pendiente Validación"** | - | - | **A / R (Automático)** |
| **Evaluación en Sub-pestaña `VALIDACIÓN`** | I | **A / R** | C |
| **Consulta de Detalle y Descarga de Archivo LPE** | I | **A / R** | C |
| **Dictamen de Observación (Devuelto con motivo)** | I | **A / R** | C |
| **Dictamen de Trunco (Cancelación y cascada a Energía)** | I | **A / R** | **A / R (Automático)** |
| **Dictamen de Aprobación (Validado)** | - | **A / R** | C |
| **Evaluación de Compuerta Concurrente con Energía** | - | I | **A / R (Automático)** |
| **Promoción a "En Proceso de Implementación"** | - | I | **A / R (Automático)** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Recepción en Bandeja: Sub-pestaña REGISTRO (EECC)"]
        StartNode(["🟢 Inicio: Saneamiento Aprobado (HU-SIT-053) en 'Finalizado B&S'"]) --> AccessReg["Empresa Colaboradora accede a Gestión de Entrega de Obra<br>Sub-pestaña: REGISTRO"]
        AccessReg --> FilterReg["Filtrar candidatos por Cód. Seguimiento, Nombre Estación o Estado LPE"]
        FilterReg --> SelectRow["Localizar candidato en grilla de registro"]
        SelectRow --> CheckStateLpe{"¿Estado del<br>componente LPE?"}
        CheckStateLpe -- "Sin atender (Por atender EECC)" --> ClickAtender["Pulsar icono Documento: 'Atender LPE'"]
        CheckStateLpe -- "Devuelto con observaciones" --> ClickEdit["Pulsar icono Lápiz: 'Editar'"]
        CheckStateLpe -- "Validado o Trunco" --> ClickViewReg["Pulsar icono Ojo: 'Visualizar detalle'"] --> ViewModeReg(["👁️ Solo Lectura"])
    end

    subgraph G2 ["2. Carga y Subsanación del Archivo LPE (EECC)"]
        ClickAtender & ClickEdit --> OpenDrawerReg["Abre Drawer lateral 'SearchSanitationDeliveryWorkFormLpe'<br>Cabecera: Cód. Seguimiento, Estación, Estado"]
        OpenDrawerReg --> CheckHasObs{"¿Tiene observaciones<br>previas registradas?"}
        CheckHasObs -- "Sí (Devuelto)" --> ShowObsPanel["Desplegar panel 'OBSERVACIONES'<br>con historial y detalle formulado por Integratel"]
        CheckHasObs -- "No" --> FileUploadSection
        ShowObsPanel --> FileUploadSection["Sección DATOS: Uploader 'formFile_lpe'<br>Etiqueta: 'LPE * (pdf,doc,docx,xls,xlsx)'"]
        FileUploadSection --> AttachFile["Adjuntar archivo de Entrega de Obra<br>(Formatos admitidos, máx. 10 MB)"]
        AttachFile --> ClickGuardar["Pulsar botón primario: 'Guardar'"]
        ClickGuardar --> ValidateUpload{"¿Archivo adjunto válido<br>y tamaño <= 10MB?"}
        ValidateUpload -- "No" --> ShowUploadErr["Mostrar error: 'Porfavor cargue/suba su archivo'<br>o 'El archivo supera el tamaño máximo de 10MB'"] --> FileUploadSection
        ValidateUpload -- "Sí" --> PersistLpe["Transferir archivo a almacenamiento en la nube<br>Actualizar 'valida_lpe' y 'detalle_movimiento_bs'<br>Estado: 'Pendiente Validación' (id 1)"]
        PersistLpe --> NotifySave["Toast: 'Los datos se han guardado correctamente'"] --> CloseDrawerReg(["Cierre de Drawer"])
    end

    subgraph G3 ["3. Consola de Evaluación: Sub-pestaña VALIDACIÓN (Integratel)"]
        CloseDrawerReg --> AccessVal["Gestor de Obra Integratel accede a Entrega de Obra<br>Sub-pestaña: VALIDACIÓN"]
        AccessVal --> FilterVal["Filtrar por Cód. Seguimiento, Nombre Estación o Estado LPE"]
        FilterVal --> GridVal["Visualizar grilla con chip de estado:<br>'Pendiente Validación' (ámbar), 'Validado' (teal), 'Devuelto' (indigo)"]
        GridVal --> MenuAction["Desplegar menú contextual de fila (tres puntos)"]
        MenuAction --> ViewDetailOpt["Opción: 'Ver detalle'"]
        ViewDetailOpt --> DrawerDetail["Abre Drawer 'SearchSanitationDeliveryWorkDetail'<br>Muestra enlace 'ARCHIVO SUBIDO' para descargar LPE"]
        MenuAction --> ChooseResolution{"Dictamen resolutivo<br>del Gestor de Obra"}
    end

    subgraph G4 ["4. Decisiones Resolutivas de Validación"]
        ChooseResolution -- "1. Observar (Inconsistencias)" --> FormObserve["Abre Drawer 'SearchSanitationDeliveryWorkFormObserve'"]
        FormObserve --> InputObs["Ingresar mandatoriamente 'Observación' (txtobservacion)"]
        InputObs --> SubmitObs["Pulsar botón: 'Aceptar'"]
        SubmitObs --> PersistObs["Actualizar estado a 'Devuelto' (id 3)<br>Persistir en 'observaciones_bs' (tipo: ValidaLpe)<br>Toast: 'Se devolvió el LPE con código: {código}'"]
        PersistObs --> ReturnToEECC(["Reactivar edición en REGISTRO para EECC"])

        ChooseResolution -- "2. Truncar (Inviabilidad civil)" --> FormTruncate["Abre Drawer 'SearchSanitationDeliveryWorkFormTruncate'"]
        FormTruncate --> InputTrunc["Ingresar 'Fecha Trunco' (no futura) y 'Motivo de trunco'"]
        InputTrunc --> SubmitTrunc["Pulsar botón: 'Aceptar'"]
        SubmitTrunc --> PersistTrunc["Actualizar LPE a 'Rechazado' (id 4)<br>Macro-estado a 'Trunco en B&S' (id 7)<br>Propagar en cascada rechazo a Energía AC/DC<br>Actualizar fecha trunco en inventario"]
        PersistTrunc --> TruncatedEnd(["🔴 Requerimiento Trunco en B&S"])

        ChooseResolution -- "3. Aprobar (Conformidad técnica)" --> FormApprove["Abre Modal '¿Esta seguro que desea aprobar?'"]
        FormApprove --> ConfirmApprove["Pulsar botón primario: 'Aceptar'"]
        ConfirmApprove --> PersistApprove["Actualizar LPE a 'Validado' (id 2)<br>Toast: 'Se Aprobo el LPE con código: {código}'"]
    end

    subgraph G5 ["5. Compuerta Concurrente AND hacia Implementación (RN-SIT-262)"]
        PersistApprove --> CheckEnergyGate{"¿Frente concurrente de<br>Gestión de Energía está 'Validado'?"}
        CheckEnergyGate -- "No (Energía en curso o devuelta)" --> WaitEnergy(["Obra 'Validado' consolidada<br>A la espera de resolución de Energía"])
        CheckEnergyGate -- "Sí (Energía AC/DC Validada)" --> PromoteImplement["Promover etapa a 'Gestión Implementación' (id 5)<br>Macro-estado a 'En Proceso de Implementación' (id 5)<br>Crear movimiento de Etapa 5 en seguimiento<br>Actualizar inventario maestro a 'en-proceso-implementacion'"]
        PromoteImplement --> NextPhase(["🔵 Pase a Fase 8: Gestión de Implementación (HU-SIT-057)"])
    end
```

---

## 3. Descripción Detallada de Actividades del Flujo

### 3.1 Actividad 1: Carga y Envío del Expediente LPE (EECC)
- **Actor:** Empresa Colaboradora (`Torrero` o `Contratista`).
- **Precondición:** El candidato cuenta con Gestión Administrativa aprobada (`Finalizado B&S`, `HU-SIT-053`).
- **Descripción:**
  1. El usuario accede a la pestaña `GESTIÓN DE ENTREGA DE OBRA` y sub-pestaña `REGISTRO`.
  2. Localiza al candidato mediante los filtros superiores (`Codigo Seguimiento`, `Nombre Estación`, `Estado LPE`).
  3. Hace clic sobre el botón de acción en la columna `LPE`:
     - Icono documento si está pendiente de carga (`CRUD_REGISTRAR`).
     - Icono lápiz si fue devuelto con observaciones (`CRUD_EDITAR`).
  4. En el drawer lateral, si el candidato fue devuelto, visualiza el panel `OBSERVACIONES` con el feedback del inspector de Integratel.
  5. En el control `LPE *`, selecciona el archivo sustentatorio (`.pdf, .doc, .docx, .xls, .xlsx` hasta 10 MB).
  6. Pulsa `Guardar`. El sistema almacena el archivo y conmuta el estado de la entrega de obra a `Pendiente Validación`.

### 3.2 Actividad 2: Consulta y Evaluación del Expediente LPE (Integratel)
- **Actor:** Gestor de Obra de Integratel.
- **Descripción:**
  1. Accede a la sub-pestaña `VALIDACIÓN`.
  2. Localiza el registro con chip ámbar `Pendiente Validación`.
  3. Despliega el menú de acciones (`⋮`) y selecciona `Ver detalle` para revisar el documento cargado mediante el enlace `ARCHIVO SUBIDO`.
  4. Evalúa la conformidad técnica de los planos conforme a obra, pruebas de torque, verticalidad de torre y acta de entrega.

### 3.3 Actividad 3: Dictamen Resolutivo y Compuerta Concurrente
- **Actor:** Gestor de Obra de Integratel.
- **Acciones Resolutivas:**
  - **Aprobar:** Selecciona `Aprobar`, confirma el diálogo modal y actualiza el estado a `Validado`. El sistema evalúa en tiempo real si el movimiento paralelo de `Gestión de Energía` (`id_etapa_alta = 10`) ya se encuentra formalmente certificado:
    - **Regla To-Be Definida:** Exige mandatoriamente que **ambos** frentes de energía (**Energía AC** y **Energía DC**) alcancen el estado `Validado`.
    - **Premisa y Salvedad As-Is:** En el sistema legacy As-Is (`UniqueCodeBsController.php#L4671-4680`), existe la salvedad temporal donde no se exige obligatorio el formulario de DC hasta diciembre de 2026 (bastando AC validado). Para la migración To-Be se establece la exigencia mandatoria de ambos frentes (AC y DC en `Validado`); si el negocio requiere mantener la salvedad temporal, deberá ser confirmado en el refinamiento técnico.
    - **Si la compuerta se satisface (Energía Validada):** Promueve automáticamente a la Etapa 8: `Gestión de Implementación` (`id_etapa_alta = 5`) en macro-estado `En Proceso de Implementación` (`id_estado_reqalta = 5`), inicializa el movimiento de implementación y actualiza el inventario maestro de Códigos Únicos.
    - **Si Energía aún no está validada:** Entrega de Obra consolida su estado en `Validado`, manteniéndose a la espera de la resolución de Energía.
  - **Observar:** Selecciona `Observar`, ingresa mandatoriamente el motivo de la no conformidad en el drawer y conmuta a `Devuelto`, permitiendo a la EECC reingresar a `REGISTRO` y subsanar el archivo.
  - **Truncar:** Selecciona `Truncar` (abriendo directamente el drawer lateral sin diálogo modal de advertencia previa, preservando la UX del sistema As-Is), ingresa la fecha y el motivo formal del desistimiento de obra, cancelando en cascada el requerimiento, la energía y actualizando el inventario maestro a `Trunco en B&S`.

### 3.4 Actividad 4: Política de Reversión y Ausencia de Rollback Administrativo
- **Preservación As-Is:** En Gestión de Entrega de Obra **no existe mecanismo de rollback transaccional directo** tras la validación de obra.
- **Canal Oficial de Rectificación:** Cualquier sustitución de planos o acta LPE con posterioridad a la aprobación de la etapa se canaliza obligatoriamente a través del módulo transversal de **Rectificación Documentaria (`HU-SIT-062`)**.

