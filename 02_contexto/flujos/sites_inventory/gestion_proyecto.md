---
flow_id: FLUJO-SIT-GES-PROY
name: Flujo Oficial de Gestión de Proyecto y Expediente de Anteproyecto (B&S Fase 4 - Flujo Torrero)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Empresa Colaboradora Torrero (EECC)
  - Gestor de Proyecto Integratel / Evaluador Técnico TDP
  - HubLean (Sistema Orquestador)
  - Módulo Siguiente (Gestión Administrativa - Licencias y Contratos)
---

# Flujo Oficial de Gestión de Proyecto y Expediente de Anteproyecto (B&S Fase 4 - Flujo Torrero)

> **Identificador del Flujo:** `FLUJO-SIT-GES-PROY`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fase del Ciclo de Vida:** Etapa 4 de 8 (`Gestión de Proyecto` $\rightarrow$ Sub-fase 4.1: Registro de Expediente de Anteproyecto y Sub-fase 4.2: Evaluación Técnica de Anteproyecto) dentro de `FLUJO-SIT-BYS`  
> **Handoff Previo:** `HU-SIT-048` (Validación de Búsqueda RF, Generación de Código Único y Registro de Celdas)  
> **Historias de Usuario Relacionadas:** `HU-SIT-049` (Registro EECC) y `HU-SIT-050` (Validación Integratel)  
> **Handoff Posterior:** `HU-SIT-051` (Gestión Administrativa: Licencias Municipales, Ambientales y Declaración Jurada)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo operativo y de control de calidad documental para la conformación, carga, subsanación y validación del **Expediente Técnico de Anteproyecto** en la **Etapa 4: Gestión de Proyecto**. Esta fase es aplicable con exclusividad técnica al **Flujo Torrero** (`workflow_id == 1`), garantizando que los diseños arquitectónicos, planos estructurales, listas de verificación (Checklist AP), fotomontajes paisajísticos y pólizas de seguro sean entregados y certificados técnicamente antes de avanzar hacia los trámites municipales, regulatorios y contractuales de la Gestión Administrativa.

### 1.2 Alcance
Aplica a los coordinadores y técnicos de diseño de las Empresas Colaboradoras Torreras (`ATC`, `SITES DEL PERU`, `GLOBAL TOWER`, `SETELSAT`, etc.) con permisos de `Registrar Anteproyecto` y `Editar Anteproyecto`, y a los Gestores de Proyecto / Ingenieros de Planta Externa de Integratel/Telefónica con permisos de `Validar Anteproyecto`. Cubre las dos sub-etapas operativas:
1. **Sub-etapa 4.1 (Registro - `HU-SIT-049`):** Búsqueda y filtrado de candidatos en la sub-pestaña `REGISTRO`, apertura del formulario/drawer modal de atención, carga obligatoria de los planos de anteproyecto y checklist AP, carga opcional de fotomontaje y póliza, persistencia y transición del estado de validación a `Pendiente Validación`.
2. **Sub-etapa 4.2 (Validación - `HU-SIT-050`):** Revisión colegiada en la sub-pestaña `VALIDACIÓN`, evaluación del expediente con tres posibles compuertas:
   - **Aprobar (`Validado`):** Promueve de inmediato el candidato hacia la Etapa 5 (`Gestión Administrativa`).
   - **Observar (`Devuelto`):** Registra el motivo técnico en la bitácora histórica y reactiva el formulario en `REGISTRO` con el panel destacado de observaciones.
   - **Truncar (`Trunco en B&S`):** Cierra el candidato definitivamente por inviabilidad estructural o contractual.

### 1.3 Matriz RACI

| Actividad Operativa / Decisión | Empresa Torrera (EECC) | Gestor Proyecto Integratel | HubLean (Sistema) |
| :--- | :---: | :---: | :---: |
| **Acceso a Bandeja de Gestión de Proyecto (Sub-pestaña REGISTRO)** | **A / R** | I | C |
| **Apertura de Formulario "Atender" y Carga de Planos y Checklist AP** | **A / R** | - | C |
| **Carga de Archivo de Fotomontaje y Póliza de Seguro (Opcionales)** | **A / R** | - | C |
| **Validación de Formatos (.pdf, .doc, .docx, .xls, .xlsx) y Límite 10 MB** | I | - | **A / R (Automático)** |
| **Transición a "Pendiente Validación" y Bloqueo de Formulario** | - | - | **A / R (Automático)** |
| **Consulta de Expediente en Vista de Detalle y Descarga de Archivos** | C | **A / R** | C |
| **Evaluación Técnica: Decisión Observar (Devolver a Torrero)** | I | **A / R** | **A / R** |
| **Evaluación Técnica: Decisión Truncar / Rechazar Definitivo** | I | **A / R** | **A / R** |
| **Evaluación Técnica: Decisión Aprobar Anteproyecto** | I | **A / R** | **A / R** |
| **Handoff a Etapa 5: Promoción Automática a Gestión Administrativa** | - | - | **A / R (Automático)** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Recepción en Bandeja: Sub-pestaña REGISTRO (HU-SIT-049)"]
        StartNode(["🟢 Inicio: Candidato promovido desde Gestión de Búsqueda"]) --> AccessRegistry["Torrero accede a Gestión de Proyecto<br>Sub-pestaña: REGISTRO"]
        AccessRegistry --> CheckWorkflow{"¿El candidato pertenece<br>al Flujo Torrero?"}
        CheckWorkflow -- "No (Contratista)" --> SkipStage["Omitir Etapa 4<br>Avanza directo a Gestión Administrativa"] --> EndSkip(["🔴 No Aplica"])
        CheckWorkflow -- "Sí (Torrero)" --> LoadGrid["Cargar grilla de proyectos:<br>Filtrar por Cód. Seguimiento, Estación o Estado"]
        LoadGrid --> SelectRow["Ubicar fila del candidato y pulsar botón 'Atender' (Lápiz)"]
    end

    subgraph G2 ["2. Formulario de Captura de Expediente de Anteproyecto (HU-SIT-049)"]
        SelectRow --> OpenDrawer["Abre Drawer lateral 'ATENDER'<br>Muestra Cabecera: Cód. Seguimiento, Estación, Estado"]
        OpenDrawer --> CheckObsPrev{"¿Tiene observaciones<br>técnicas previas?"}
        CheckObsPrev -- "Sí (Devuelto)" --> ShowObsPanel["Desplegar contenedor 'OBSERVACIONES'<br>con historial y detalle ingresado por Integratel"]
        CheckObsPrev -- "No (Primera Carga)" --> FormFiles
        ShowObsPanel --> FormFiles["Desplegar bloque 'DATOS' para carga de archivos"]
        
        FormFiles --> UploadPlanos["Adjuntar Archivo de Anteproyecto * (OBLIGATORIO)<br>Planos de arquitectura / distribución"]
        FormFiles --> UploadChecklist["Adjuntar Archivo Checklist AP * (OBLIGATORIO)<br>Lista de verificación de diseño"]
        FormFiles --> UploadFotomontaje["Adjuntar Archivo para Fotomontaje (Opcional)<br>Simulación de impacto visual / mimetizado"]
        FormFiles --> UploadPoliza["Adjuntar Póliza de Seguro (Opcional)<br>Póliza CAR / Responsabilidad civil"]
        
        UploadPlanos & UploadChecklist & UploadFotomontaje & UploadPoliza --> SubmitForm["Pulsar botón: 'FINALIZAR'"]
    end

    subgraph G3 ["3. Validación de Archivos y Transición de Estado (HU-SIT-049)"]
        SubmitForm --> ValidateClient{"¿Cumple validaciones?<br>Archivos obligatorios presentes,<br>formatos admitidos y máx. 10MB"}
        ValidateClient -- "No" --> ShowErrors["Bloquear envío y resaltar campos infractores:<br>'Por favor cargue/suba su archivo'"] --> FormFiles
        ValidateClient -- "Yes" --> ProcessPayload["Transferir archivos a almacenamiento seguro<br>Asociar rutas en expediente de anteproyecto"]
        ProcessPayload --> SetPendingState["Actualizar Estado de Validación a:<br>PENDIENTE VALIDACIÓN (id 1, badge ámbar)"]
        SetPendingState --> LockUI["Inhabilitar botón 'FINALIZAR' para evitar duplicados<br>Emitir Toast: 'Los datos se han guardado correctamente'"]
        LockUI --> CloseDrawer["Cerrar Drawer lateral y refrescar grilla de REGISTRO"]
    end

    subgraph G4 ["4. Evaluación Técnica por Integratel: Sub-pestaña VALIDACIÓN (HU-SIT-050)"]
        CloseDrawer --> GoToValidation["Gestor de Proyecto Integratel accede a sub-pestaña VALIDACIÓN"]
        GoToValidation --> InspectDrawer["Pulsar 'Ver detalle' (Modal DETALLE)<br>Descargar y revisar planos, checklist, fotomontaje y póliza"]
        InspectDrawer --> EvaluateGate{"¿Cuál es el dictamen técnico<br>del Gestor de Proyecto?"}
        
        EvaluateGate -- "1. Observar (Devolver)" --> InputObsReason["Ingresar motivo técnico de observación *<br>Pulsar 'Registrar'"]
        InputObsReason --> SetStateReturned["Actualizar estado a: DEVUELTO (id 3, badge índigo)<br>Registrar en bitácora histórica"]
        SetStateReturned --> ReturnToTorrero["Reactivar candidato en sub-pestaña REGISTRO<br>Habilitado para subsanación del Torrero"] --> SelectRow

        EvaluateGate -- "2. Truncar (Rechazar)" --> InputDeclineReason["Ingresar Motivo y Fecha de Trunco *<br>Pulsar 'Registrar'"]
        InputDeclineReason --> SetStateDeclined["Actualizar estado a: RECHAZADO (id 4, badge rojo)<br>Conmutar requerimiento a: TRUNCO EN B&S (id 7)"]
        SetStateDeclined --> EndTrunco(["🔴 Fin de Candidato: Anteproyecto Trunco"])

        EvaluateGate -- "3. Aprobar (Validar)" --> ConfirmApprove["Confirmar aprobación en modal<br>Pulsar 'Aceptar'"]
        ConfirmApprove --> SetStateApproved["Actualizar estado a: VALIDADO (id 2, badge teal)<br>Emitir Toast de éxito"]
        SetStateApproved --> PromoteToAdmin["Promover automáticamente el candidato a:<br>ETAPA 5: GESTIÓN ADMINISTRATIVA (Licencias y Contratos)"]
        PromoteToAdmin --> EndSuccess(["🟢 Fin Etapa 4: Handoff a HU-SIT-051"])
    end
```

---

## 3. Matriz de Estados de Validación en Gestión de Proyecto

| ID Estado | Nombre de Estado | Color Visual | Significado Operativo | Acción Habilitante / Siguiente Paso |
| :---: | :--- | :---: | :--- | :--- |
| **`1`** | **Pendiente Validación** | Ámbar (`amber`) | Expediente técnico cargado por el Torrero; a la espera de dictamen técnico por Integratel. | Torrero bloqueado para reenvío; Gestor Integratel habilitado para emitir dictamen en `HU-SIT-050`. |
| **`2`** | **Validado** | Teal / Verde (`teal`) | Expediente de Anteproyecto aprobado técnicamente sin observaciones. | Cierre de Etapa 4. Desbloquea e inicializa la Etapa 5 (`Gestión Administrativa` en `HU-SIT-051`). |
| **`3`** | **Devuelto** | Índigo / Morado (`indigo`) | Expediente observado por discrepancias en planos, checklist o cálculos estructurales. | Reabre el formulario en sub-pestaña `REGISTRO` (`HU-SIT-049`) mostrando el panel de `OBSERVACIONES` para subsanación. |
| **`4`** | **Rechazado** | Rojo (`red`) | Anteproyecto inviable técnicamente; el candidato se descarta de forma definitiva. | Conmuta el estado macro a `Trunco en B&S` (`id_estado_reqalta = 7`). Habilita re-designación en `HU-SIT-046` si aplica. |
| **`5`** | **Por atender EECC** | Gris (`gray`) | Requerimiento recién promovido desde Búsqueda RF que aún no cuenta con primer registro. | Torrero habilitado para ingresar al formulario y adjuntar el expediente inicial (`HU-SIT-049`). |

---

## 4. Trazabilidad con Reglas de Negocio

- **`RN-SIT-019`:** Identificación unívoca del candidato mediante el Código de Seguimiento (`CSA-TOR-...` o `CSR-TOR-...`).
- **`RN-SIT-238`:** Compuerta de avance de etapa que promueve automáticamente el requerimiento a Gestión de Proyecto únicamente cuando proviene de flujo Torrero.
- **`RN-SIT-239`:** Exclusividad de la Etapa de Gestión de Proyecto para el Flujo Torrero (`workflow_id == 1`).
- **`RN-SIT-240`:** Composición documental obligatoria del Anteproyecto (Planos de arquitectura y Checklist AP) y especificaciones técnicas (máx. 10 MB, formatos `.pdf, .doc, .docx, .xls, .xlsx`).
- **`RN-SIT-241`:** Transición inmediata a estado `Pendiente Validación` y bloqueo de botón de envío para evitar concurrencia.
- **`RN-SIT-242`:** Reactivación controlada y visualización del contenedor histórico de `OBSERVACIONES` ante devoluciones técnicas.
- **`RN-SIT-243`:** Evaluación Técnica de Anteproyecto y Dictámenes Operativos (Aprobar, Observar, Truncar).
- **`RN-SIT-244`:** Matriz de Disponibilidad de Acciones según Estado de Validación de Anteproyecto.
- **`RN-SIT-245`:** Promoción Automática hacia Etapa 5 (Gestión Administrativa) tras aprobación técnica.
- **`RN-GLO-002`:** Control de acceso y autorización RBAC bajo roles con permisos `Registrar Anteproyecto`, `Editar Anteproyecto` y `Validar Anteproyecto`.
- **`RN-GLO-003`:** Trazabilidad y Bitácora de Auditoría de Dictámenes Técnicos.
- **`RN-GLO-004`:** Estándar corporativo de almacenamiento seguro y límites de archivos adjuntos.

