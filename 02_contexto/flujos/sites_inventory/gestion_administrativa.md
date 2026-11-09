---
flow_id: FLUJO-SIT-GES-ADM
name: Flujo Oficial de Gestión Administrativa (B&S Fase 5 - Licencias, Renta y Contratos)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Empresa Colaboradora Torrero / Contratista (EECC)
  - Área Legal y Saneamiento Integratel / TDP
  - Motor de Inventario y Numeración (HubLean)
  - Módulos Siguientes (Gestión de Entrega de Obra y Gestión de Energía)
---

# Flujo Oficial de Gestión Administrativa (B&S Fase 5 - Licencias, Renta y Contratos)

> **Identificador del Flujo:** `FLUJO-SIT-GES-ADM`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fase del Ciclo de Vida:** Etapa 5 de 8 (`Gestión Administrativa` $\rightarrow$ Sub-fase 5.1: Registro de Licencias Municipales, Ambientales y D.J.; Sub-fase 5.2: Registro de Renta y Contratos; Sub-fase 5.3: Validación Legal) dentro de `FLUJO-SIT-BYS`  
> **Handoff Previo:** `HU-SIT-050` (Aprobación de Anteproyecto para Flujo Torrero) o `HU-SIT-048` (Aprobación de Búsqueda para Flujo Contratista)  
> **Historias de Usuario Relacionadas:** `HU-SIT-051` (Registro de Licencias y D.J.), `HU-SIT-052` (Registro de Renta y Contratos) y `HU-SIT-053` (Validación Legal)  
> **Handoff Posterior:** `HU-SIT-054` (Gestión de Entrega de Obra) y `HU-SIT-055` (Gestión de Energía) en paralelo concurrente tras aprobación legal

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo operativo y documental para la gestión integral de la **Etapa 5: Gestión Administrativa**, asegurando la viabilidad municipal, ambiental y contractual del nuevo sitio. Gobierna la carga reglamentaria de licencias y autorizaciones ante gobiernos locales y ministerios, la suscripción mandatoria de la Declaración Jurada (D.J.), la parametrización de condiciones económicas de renta con propietarios y la certificación legal para promover el candidato hacia las obras civiles y la energización.

### 1.2 Alcance
Aplica a los coordinadores de permisología y gestores prediales de las Empresas Colaboradoras (`Torreros` y `Contratistas`) con permisos de `Registrar Licencia`, `Editar Licencia`, `Registrar Renta` y `Registrar Contratos`, y a los especialistas de Saneamiento y Asesoría Legal de Integratel/Telefónica con permisos de `Validar Contratos`. Se divide en tres fases funcionales:
1. **Sub-fase 5.1: Registro de Licencias y Declaración Jurada (`HU-SIT-051`):** Filtrado de candidatos en la sub-pestaña `REGISTRO`, apertura del Drawer de Licencia, carga obligatoria de `FUIT *` y `Declaración Jurada *`, carga facultativa de expedientes ambientales, arqueológicos y aeronáuticos, generación transaccional del Código Único definitivo si aún no existía (`RN-SIT-247`), y transición automática e inmediata a estado `Validado` (`RN-SIT-248`) sin intervención de revisores manuales.
2. **Sub-fase 5.2: Registro de Renta y Contratos (`HU-SIT-052`):** Parametrización económica de infraestructura (con autocompletado desde Preciario de Contrato Marco), piso, servidumbre de paso y suministro eléctrico, carga de contratos individuales, acuerdos con terceros y checklist legal.
3. **Sub-fase 5.3: Evaluación Legal y Bifurcación Paralela (`HU-SIT-053`):** Revisión por el Gestor Legal de Integratel en la sub-pestaña `VALIDACIÓN`, dictamen de aprobación que conmuta el macro-estado a `Finalizado B&S` y habilita de forma concurrente la Etapa 6 (`Entrega de Obra`) y la Etapa 7 (`Energía`).

> [!NOTE]
> **Aclaración Oficial sobre Licencias vs. Contratos:**  
> La sub-fase de Licencias (`HU-SIT-051`) opera exclusivamente como un **registro documental** de carga de FUIT y Declaración Jurada. No existe validación ni observación manual separada para la licencia; al momento en que la EECC guarda los documentos obligatorios, el sistema conmuta automáticamente el componente a `Validado` (`RN-SIT-248`), habilitando inmediatamente la opción de registrar Contratos (`HU-SIT-052`). La única evaluación manual colegiada ocurre en la sub-fase 5.3 (`HU-SIT-053`) sobre el expediente integral.

### 1.3 Matriz RACI

| Actividad Operativa / Decisión | Empresa Colaboradora (EECC) | Gestor Legal Integratel | HubLean (Sistema) |
| :--- | :---: | :---: | :---: |
| **Acceso a Bandeja de Gestión Administrativa (`REGISTRO`)** | **A / R** | I | C |
| **Apertura de Formulario "Atender / Licencia"** | **A / R** | - | C |
| **Carga Obligatoria de FUIT y Declaración Jurada (D.J.)** | **A / R** | - | C |
| **Carga Facultativa de Documentos Ambientales, CIRA, DGAC, etc.** | **A / R** | - | C |
| **Validación de Formatos (.pdf, .doc, .docx, .xls, .xlsx) y Máx. 10 MB** | I | - | **A / R (Automático)** |
| **Generación / Aseguramiento de Código Único ante D.J.** | - | - | **A / R (Automático)** |
| **Transición Inmediata de Licencia a "Validado"** | - | - | **A / R (Automático)** |
| **Desbloqueo de Sub-módulo de Renta y Contratos** | - | - | **A / R (Automático)** |
| **Registro de Propietarios, Renta y Contratos (`HU-SIT-052`)** | **A / R** | - | C |
| **Evaluación Legal Integral en Sub-pestaña `VALIDACIÓN` (`HU-SIT-053`)** | I | **A / R** | C |
| **Pase a "Finalizado B&S" y Apertura Concurrente de Obra y Energía** | - | I | **A / R (Automático)** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Recepción en Bandeja: Sub-pestaña REGISTRO (HU-SIT-051)"]
        StartNode(["🟢 Inicio: Candidato promovido desde Anteproyecto o Búsqueda"]) --> AccessRegistry["Empresa Colaboradora accede a Gestión Administrativa<br>Sub-pestaña: REGISTRO"]
        AccessRegistry --> LoadGrid["Cargar grilla de candidatos:<br>Filtrar por Cód. Seguimiento, Estación, Estado o Carga Licencia"]
        LoadGrid --> InspectRow["Ubicar fila del candidato en grilla"]
        InspectRow --> CheckLicState{"¿Estado actual<br>de la Licencia?"}
        CheckLicState -- "Sin registrar (crud 2)" --> ClickNew["Pulsar icono Documento: 'Registrar Licencia'"]
        CheckLicState -- "Validado / Registrado (crud 3)" --> ClickEdit["Pulsar icono Lápiz: 'Editar'"]
        CheckLicState -- "Rechazado o Trunco (crud 1)" --> ClickView["Pulsar icono Ojo: 'Visualizar detalle'"] --> ViewOnly(["👁️ Solo Lectura"])
    end

    subgraph G2 ["2. Formulario de Captura de Expediente de Licencias (HU-SIT-051)"]
        ClickNew & ClickEdit --> OpenDrawer["Abre Drawer lateral 'ATENDER'<br>Cabecera: Cód. Seguimiento, Estación, Estado"]
        OpenDrawer --> CheckObsPrev{"¿Existen observaciones<br>técnicas previas?"}
        CheckObsPrev -- "Sí (Devuelto)" --> ShowObs["Desplegar panel 'OBSERVACIONES'<br>con historial y detalle ingresado por Integratel"]
        CheckObsPrev -- "No" --> DisplaySections
        ShowObs --> DisplaySections["Desplegar secciones del formulario de licencias"]

        DisplaySections --> SecArq["1. ARQUEOLÓGICOS (Opcionales):<br>PMA, CIRA, PEA"]
        DisplaySections --> SecAero["2. AERONÁUTICO (Opcional):<br>DGAC"]
        DisplaySections --> SecAmb["3. INSTRUMENTO AMBIENTAL (Opcionales):<br>Ficha EIA, IGA, EVAP, SEIA Semi, SEIA Desarr., DIA, ITS, PAMA"]
        DisplaySections --> SecOtros["4. OTROS (Mandatorios y Opcionales):<br>FUIT * (Obligatorio)<br>Declaración Jurada * (Obligatorio)<br>Licencia Municipal (Opcional)<br>Derecho de Vías MTC (Opcional)"]

        SecArq & SecAero & SecAmb & SecOtros --> SubmitForm["Pulsar botón: 'GUARDAR'"]
    end

    subgraph G3 ["3. Reglas de Validación, Código Único y Persistencia (HU-SIT-051)"]
        SubmitForm --> ValidateMandatory{"¿Se adjuntaron FUIT * y Declaración Jurada *?<br>¿Formatos admitidos (.pdf/.doc/.xls) y máx. 10MB?"}
        ValidateMandatory -- "No" --> ShowErrors["Bloquear guardado y mostrar alerta:<br>'Porfavor cargue/suba su archivo' / 'Formato no soportado'"] --> DisplaySections
        ValidateMandatory -- "Sí" --> SaveFiles["Transferir archivos a almacenamiento seguro en la nube"]

        SaveFiles --> CheckUniqueCode{"¿El requerimiento proviene de<br>Plan de Obras o Plan Regulatorio?"}
        CheckUniqueCode -- "Sí" --> CheckExistsCU{"¿Ya tiene Código Único<br>instanciado en inventario?"}
        CheckExistsCU -- "No existe" --> GenCU["Generar Código Único definitivo oficial<br>Incrementar correlativo departamental<br>Asociar atributos de estación y origen"]
        GenCU --> NotifyCU["Emitir Toast Banner en pantalla:<br>Header: 'Codigo Unico' | Body: '{codigo_unico}'"]
        CheckExistsCU -- "Ya existe" --> SetImmediateValid
        CheckUniqueCode -- "No (Reubicación / Otros)" --> SetImmediateValid
        NotifyCU --> SetImmediateValid

        SetImmediateValid["Conmutar estado de Licencia a:<br>VALIDADO (id 2, badge verde)"] --> CloseDrawer["Emitir Toast: 'Los datos se han guardado correctamente'<br>Cerrar Drawer y refrescar grilla"]
    end

    subgraph G4 ["4. Formulario de Renta, Preciario y Contratos (HU-SIT-052)"]
        CloseDrawer --> EnableContracts["Habilitar columna y formulario de<br>Renta y Contratos (HU-SIT-052)"]
        EnableContracts --> OpenContractDrawer["Abre Drawer lateral 'ATENDER'<br>Cabecera: Cód. Seguimiento, Estación, Estado"]
        OpenContractDrawer --> CheckContractObs{"¿Existen observaciones<br>legales previas?"}
        CheckContractObs -- "Sí (Devuelto)" --> ShowContractObs["Desplegar panel 'OBSERVACIONES'<br>con historial y detalle ingresado por Área Legal"]
        CheckContractObs -- "No" --> DisplayContractSecs
        ShowContractObs --> DisplayContractSecs["Desplegar secciones del formulario de Renta y Contratos"]

        DisplayContractSecs --> SecTerminos["1. TÉRMINOS CONTRACTUALES:<br>Tipo de Plazo (Plazo forzoso), Plazo (5/10 años),<br>Límite de días, Checks Vía Pública / Equipos Torrero"]
        DisplayContractSecs --> SecInfra["2. PROPIETARIO - INFRAESTRUCTURA:<br>Indicativo Renta, Moneda, Tipo Adquisición,<br>Autocompletado de Tarifa desde Preciario Contrato Marco"]
        DisplayContractSecs --> SecPiso["3. PROPIETARIO - PISO:<br>Indicativo Renta, Moneda, Monto, N Coubicados,<br>Monto Neto TDP (Fórmula), Periodicidad,<br>Titularidad (Torrero/Tercero) y Subarrendamiento"]
        DisplayContractSecs --> SecServi["4. PROPIETARIO - SERVICIO (SERVIDUMBRE):<br>Tipo Servicio y Empresa de Suministro/Servidumbre"]
        DisplayContractSecs --> SecContratos["5. CONTRATOS (Documentos en .pdf máx. 10MB):<br>Contrato Individual * (Mandatorio)<br>Contrato Tercero ** (Si aplica)<br>Checklist Torrero * (Mandatorio si Flujo Torrero)"]

        SecTerminos & SecInfra & SecPiso & SecServi & SecContratos --> SubmitContractForm["Pulsar botón: 'FINALIZAR'"]
        SubmitContractForm --> ValidateContractMandatory{"¿Se adjuntaron Contrato Individual y Checklist Torrero?<br>¿Fórmula Monto Neto TDP válida y Propietarios conformes?"}
        ValidateContractMandatory -- "No" --> ShowContractErrors["Bloquear envío y mostrar Toast de validación:<br>'Porfavor cargue el contrato' / Inconsistencia de campos"] --> DisplayContractSecs
        ValidateContractMandatory -- "Sí" --> SaveContractFiles["Transferir contratos a almacenamiento seguro en la nube"]
        SaveContractFiles --> SetContractPendingValid["Conmutar estado de Renta/Contratos a:<br>PENDIENTE VALIDACIÓN (id 1, badge ámbar)"]
        SetContractPendingValid --> NotifyContractSuccess["Emitir Toast verde: 'Los datos se han guardado correctamente'<br>ToastNotify: 'Contrato(s) pendiente de validacion'<br>Cerrar Drawer y actualizar movimiento de etapa"]
    end

    subgraph G5 ["5. Evaluación Legal Integral, Dictamen Tripartito y Bifurcación Concurrente (HU-SIT-053)"]
        NotifyContractSuccess --> AccessValidation["Gestor Legal accede a Gestión Administrativa<br>Sub-pestaña: VALIDACIÓN"]
        AccessValidation --> FilterValidation["Filtrar grilla por Cód. Seguimiento, Estación,<br>Etapa Alta o Estado Contratos"]
        FilterValidation --> InspectValRow["Ubicar fila del candidato en grilla de validación"]
        InspectValRow --> RowMenuOption{"¿Opción de Menú?"}

        RowMenuOption -- "Menú Principal (⋮)" --> PlanifCheck{"¿Rol Planificador?"}
        PlanifCheck -- "Sí" --> OpenLogModal["Pulsar 'Ver Log': Abre diálogo histórico<br>con bitácora de transiciones y observaciones"]
        PlanifCheck -- "No" --> ViewValCol

        RowMenuOption -- "Columna Estado Contratos (⋮)" --> ViewValCol["Evaluar acciones por Estado Contratos"]
        ViewValCol --> OptionDetail["Pulsar 'Ver detalle': Abre Drawer lateral<br>con Términos Contractuales, Propietarios y Contrato individual"]
        
        ViewValCol --> CheckValDecision{"¿Decisión del Gestor Legal?"}

        CheckValDecision -- "1. Aprobar (Si Pendiente Validación)" --> ModalApprove["Abre modal confirmación:<br>'¿Esta seguro que desea aprobar?'"]
        ModalApprove --> ConfirmApprove["Pulsar 'Aceptar'"]
        ConfirmApprove --> PromoteFinal["Conmutar estado a VALIDADO (id 2, badge verde)<br>Macro-estado a: 'Finalizado B&S' (id 4)<br>Inventario a: 'finalizado-bs' (RN-SIT-256)"]
        PromoteFinal --> ForkParallel["Bifurcación Concurrente en Paralelo"]
        ForkParallel --> StageObra["Etapa 6: Gestión de Entrega de Obra (HU-SIT-054)<br>Inicializa movimiento etapa 9"]
        ForkParallel --> StageEnergia["Etapa 7: Gestión de Energía AC/DC (HU-SIT-055)<br>Inicializa movimiento etapa 10"]
        StageObra & StageEnergia --> EndFlow(["🟢 Fin de Gestión Administrativa"])

        CheckValDecision -- "2. Observar (Si != Validado)" --> DrawerObservar["Abre Drawer lateral: 'OBSERVAR'<br>Cabecera informativa + Campo 'Observación' * (RN-SIT-257)"]
        DrawerObservar --> SubmitObservar["Pulsar 'Guardar' / 'Enviar'"]
        SubmitObservar --> ReturnEECC["Conmutar estado a DEVUELTO (id 3, badge morado)<br>Persistir en tabla observaciones_bs<br>Reactivar botón 'Editar' en sub-pestaña REGISTRO"] --> EndDevuelto(["🔄 Retorno a EECC para Subsanación"])

        CheckValDecision -- "3. Rechazar / Truncar (id_etapa_alta == 4)" --> DrawerTruncar["Abre Drawer lateral: 'TRUNCAR / RECHAZAR'<br>Campos mandatorios: 'Fecha Trunco' * y 'Motivo de trunco' * (RN-SIT-258)"]
        DrawerTruncar --> SubmitTruncar["Pulsar 'Guardar' / 'Enviar'"]
        SubmitTruncar --> TruncateSite["Conmutar estado a RECHAZADO (id 4, badge rojo)<br>Macro-estado a 'Trunco en B&S' (id 7)<br>Persistir en tabla trunco_bs e inventario 'trunco-bs'"] --> EndTrunco(["🔴 Fin por Trunco"])

        InspectValRow -. "Acción de Contingencia (Solo Administrador)" .-> RollbackAdmin["Invocación Rollback Administrativo (RN-SIT-259):<br>Revertir macro-estado a 'En Proceso B&S'<br>Resetear validación a null y purgar registros"]
        RollbackAdmin -.-> AccessRegistry
    end
```

---

## 3. Matriz de Estados de la Licencia en Gestión Administrativa

| ID Estado | Nombre de Estado | Color de Badge / Chip | Comportamiento e Interacción en Pantalla |
| :---: | :--- | :--- | :--- |
| `0` | **Sin Registro** | Sin chip (Icono Documento) | El candidato no cuenta con expediente de licencias cargado. Se muestra el botón con icono de documento para abrir el formulario en modo registro (`CRUD_REGISTRAR`). |
| `1` | **Pendiente Validación** | Ámbar (`yellow`) | Estado transitorio legacy. En el flujo unificado actual se conmuta directamente a Validado tras el guardado del formulario. |
| `2` | **Validado** | Verde / Teal (`green`) | Expediente de licencias guardado y conforme. Muestra el botón con icono de lápiz para edición (`CRUD_EDITAR`) de documentos opcionales o sustitución voluntaria. |
| `3` | **Devuelto** | Índigo / Morado (`indigo`) | El expediente fue observado durante la revisión legal integral. Muestra el contenedor de `OBSERVACIONES` en el drawer de atención para subsanación. |
| `4` | **Rechazado** | Rojo (`red`) | Expediente rechazado. Bloquea la edición y muestra únicamente el icono de ojo para consulta (`CRUD_VISUALIZAR`). |

---

## 4. Matriz de Estados de Contratos en Gestión Administrativa

| ID Estado | Nombre de Estado | Color de Badge / Chip | Comportamiento e Interacción en Pantalla |
| :---: | :--- | :--- | :--- |
| `0` | **Sin Registro / Bloqueado** | Sin chip / Punto gris | Si la Licencia aún no está validada (`RN-SIT-250`), la columna Contratos permanece inhabilitada. Al validarse la Licencia, se activa el botón para registrar (`CRUD_REGISTRAR`). |
| `1` | **Pendiente Validación** | Ámbar (`yellow`) | Expediente de Renta y Contratos finalizado por la EECC (`HU-SIT-052`). Encola el candidato para la revisión del Gestor Legal en la sub-pestaña `VALIDACIÓN`. |
| `2` | **Validado** | Verde / Teal (`green`) | Expediente contractual aprobado por el Gestor Legal (`HU-SIT-053`). Dispara el macro-estado a `Finalizado B&S` y desbloquea Entrega de Obra y Energía. |
| `3` | **Devuelto** | Índigo / Morado (`indigo`) | Expediente contractual devuelto con observaciones legales. Permite a la EECC reabrir el formulario y corregir condiciones o documentos. |
| `4` | **Rechazado** | Rojo (`red`) | Candidato trunco o desestimado legalmente. Deshabilita la edición y se visualiza en modo de solo lectura (`CRUD_VISUALIZAR`). |

---

## 5. Trazabilidad y Normativa

* **Reglas de Negocio Asociadas:** `RN-SIT-019`, `RN-SIT-245`, `RN-SIT-246`, `RN-SIT-247`, `RN-SIT-248`, `RN-SIT-249`, `RN-SIT-250`, `RN-SIT-251`, `RN-SIT-252`, `RN-SIT-253`, `RN-SIT-254`, `RN-SIT-255`, `RN-SIT-256`, `RN-SIT-257`, `RN-SIT-258`, `RN-SIT-259`, `RN-GLO-002`, `RN-GLO-004`.
* **Glosario de Dominio:** `01_glosario/dominios/sites_inventory.md` (Sección 2.3).
* **Plantilla Base:** `03_plantillas/template-input-brief-avanzado.md`.

