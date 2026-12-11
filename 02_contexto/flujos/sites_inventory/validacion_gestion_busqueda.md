---
flow_id: FLUJO-SIT-VAL-BUS
name: Flujo Oficial de Validación de Gestión de Búsqueda, Código Único y Celdas (B&S Fase 3.2)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.1.0
status: APROBADO
participants:
  - Validador Integratel / Especialista RF TDP
  - Empresa Colaboradora Asignada (Torrero / Contratista)
  - HubLean (Sistema Orquestador)
  - Maestro Inventario de Códigos Únicos
  - Módulo Siguiente (Gestión de Proyecto / Gestión Administrativa)
---

# Flujo Oficial de Validación de Gestión de Búsqueda, Código Único y Celdas (B&S Fase 3.2)

> **Identificador del Flujo:** `FLUJO-SIT-VAL-BUS`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fase del Ciclo de Vida:** Etapa 3 de 8 (`Gestión de Búsqueda` $\rightarrow$ Sub-fase 3.2: Validación RF, Generación de Código Único y Registro de Celdas) dentro de `FLUJO-SIT-BYS`  
> **Handoff Previo:** `HU-SIT-047` (Registro Técnico EECC en Gestión de Búsqueda)  
> **Historia de Usuario Relacionada:** `HU-SIT-048`  
> **Handoff Posterior:** `HU-SIT-049` (Gestión de Proyecto para Torrero) o `HU-SIT-051` (Gestión Administrativa para Contratista)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Describir de forma exhaustiva el circuito operacional, las compuertas lógicas de evaluación técnica, la creación automática del Código Único en el inventario general y la captura controlada de celdas y sectores físicos de radiofrecuencia (Azimuth, Altura de Antena, Tilt Mecánico, Tilt Eléctrico y Comentarios) gobernados por el Especialista RF de Integratel (TDP), culminando con la bifurcación condicional de flujo hacia la **Etapa 4: Gestión de Proyecto** (si el flujo es Torrero) o hacia la **Etapa 5: Gestión Administrativa** (si el flujo es Contratista).

### 1.2 Alcance
Aplica a los especialistas de ingeniería y validadores RF de Integratel con permisos de evaluación (`Validar RF`) y administradores del sistema, así como a las Empresas Colaboradoras para la consulta de resultados y subsanación de observaciones. Cubre las tres decisiones mandatorias de evaluación:
1. **Aprobar (`Validado`):** Desencadena el nacimiento oficial del Código Único en inventario (en estado Inactivo e Inoperativo) y habilita el registro de celdas físicas.
2. **Observar (`Devuelto`):** Registra el motivo técnico en la bitácora histórica y devuelve el candidato a la contrata para corrección de campo en `HU-SIT-047`.
3. **Rechazar (`Trunco en B&S`):** Registra motivo y fecha de trunco, finalizando de forma no exitosa el candidato e inhabilitando futuras acciones operativas.

### 1.3 Matriz RACI

| Actividad Operativa / Decisión | Validador RF Integratel | Gestor de Despliegue TDP | Torrero / Contratista (EECC) | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **Acceso a Bandeja de Gestión de Búsqueda (Sub-pestaña VALIDACIÓN)** | **A / R** | I | I | C |
| **Consulta de Ficha "Ver Detalle" y Descarga de Expediente FVT/TSS** | **A / R** | I | I | C |
| **Evaluación Técnica: Decisión Observar (Devolver a EECC)** | **A / R** | I | I | **A / R** |
| **Evaluación Técnica: Decisión Truncar / Rechazar Definitivo** | **A / R** | C | I | **A / R** |
| **Evaluación Técnica: Decisión Aprobar Propuesta RF** | **A / R** | I | I | **A / R** |
| **Generación Automática del Código Único en Inventario** | I | I | I | **A / R (Automático)** |
| **Apertura de Drawer "Registrar Celdas" y Selección de Tecnología** | **A / R** | - | **A / R** | C |
| **Captura y Control de Límite de Sectores Físicos (Máx. 3)** | **A / R** | - | **A / R** | **A / R** |
| **Bifurcación de Etapa: Promoción a Proyecto (Torrero) o Licencias (Contratista)** | - | - | - | **A / R (Automático)** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Recepción y Filtro en Bandeja: Sub-pestaña VALIDACIÓN (HU-SIT-048)"]
        StartNode(["🟢 Inicio: Candidato en Pendiente Validación"]) --> AccessValidation["Validador RF accede a Gestión de Búsqueda<br>Sub-pestaña: VALIDACIÓN"]
        AccessValidation --> LoadGrid["Cargar grilla de requerimientos pendientes:<br>Filtrar por Cód. Seguimiento, Estación o Estado RF"]
        LoadGrid --> SelectCandidate["Ubicar candidato y hacer clic en menú (⋮)<br>de la columna 'Estado RF(TSS/FVT)'"]
        SelectCandidate --> InspectDetail{"¿Desea revisar el expediente<br>antes de emitir decisión?"}
        
        InspectDetail -- "Sí" --> OpenDetailDrawer["Seleccionar opción: 'Ver detalle'<br>Abre Drawer de solo lectura"]
        OpenDetailDrawer --> ReviewData["Revisar Ubicación, Coordenadas, Ubigeo, Penal,<br>Tipo de Torre, Alturas y Descargar archivo FVT/TSS"]
        ReviewData --> CloseDetail["Cerrar Drawer de Detalle"] --> ChooseAction
        
        InspectDetail -- "No" --> ChooseAction["Desplegar opciones de evaluación en menú (⋮)"]
    end

    subgraph G2 ["2. Compuerta de Evaluación Técnica de Ingeniería RF"]
        ChooseAction --> DecisionGate{"¿Cuál es la decisión<br>técnica del Validador RF?"}
        
        DecisionGate -- "1. Observar (Devolver)" --> OpenObsModal["Seleccionar opción: 'Observar'<br>Abre Modal / Drawer de Observación"]
        OpenObsModal --> InputObs["Ingresar motivo de observación obligatorio *<br>(detalles técnicos a subsanar por EECC)"]
        InputObs --> SubmitObs["Pulsar botón: 'Registrar'"]
        
        DecisionGate -- "2. Truncar (Rechazar)" --> OpenDeclineModal["Seleccionar opción: 'Truncar'<br>Abre Modal / Drawer de Truncamiento"]
        OpenDeclineModal --> InputDecline["Ingresar Motivo de Trunco * y Fecha de Trunco *"]
        InputDecline --> SubmitDecline["Pulsar botón: 'Registrar'"]
        
        DecisionGate -- "3. Aprobar (Validar)" --> OpenApproveModal["Seleccionar opción: 'Aprobar'<br>Abre Modal de Confirmación"]
        OpenApproveModal --> ConfirmApprove["Confirmar mensaje: '¿Está seguro que desea aprobar?'<br>Pulsar botón: 'Aceptar'"]
    end

    subgraph G3 ["3. Efectos Colaterales: Observación y Truncamiento"]
        SubmitObs --> SaveObs["Registrar observación en bitácora histórica de etapa<br>con fecha, hora y usuario evaluador"]
        SaveObs --> SetStateObs["Actualizar estado de validación RF a: DEVUELTO (id 3)<br>Badge color índigo"]
        SetStateObs --> ReturnToEECC["Notificar y devolver requerimiento a sub-pestaña REGISTRO<br>Habilitado para subsanación de la EECC en HU-SIT-047"]
        ReturnToEECC --> EndObs(["🔴 Fin de Ciclo de Revisión: Candidato Observado"])

        SubmitDecline --> SaveDecline["Registrar motivo y fecha en bitácora de trunco"]
        SaveDecline --> SetStateDecline["Actualizar estado de validación RF a: RECHAZADO (id 4)<br>Conmutar estado general a: TRUNCO EN B&S (id 7)"]
        SetStateDecline --> LockCandidate["Bloquear candidato de forma permanente en el sistema<br>(Habilita re-designación en HU-SIT-046 si aplica)"]
        LockCandidate --> EndDecline(["🔴 Fin de Candidato: Requerimiento Trunco"])
    end

    subgraph G4 ["4. Aprobación y Nacimiento Automático del Código Único"]
        ConfirmApprove --> SetStateApprove["Actualizar estado de validación RF a: VALIDADO (id 2)<br>Badge color teal"]
        SetStateApprove --> TriggerCU["Ejecutar servicio de Generación Automática de Código Único"]
        
        TriggerCU --> CheckExistingCU{"¿El requerimiento ya tiene<br>Código Único asignado?"}
        CheckExistingCU -- "No (Primer alta)" --> GenNewCU["Obtener prefijo y numeración por Departamento<br>Generar nuevo Código Único correlativo"]
        CheckExistingCU -- "Sí (Reubicación/Previo)" --> AssociateCU["Vincular Código Único reservado previamente"]
        
        GenNewCU --> CreateInventoryRecord["Crear registro en Maestro de Inventario:<br>• Código Único generado<br>• Estado de Sitio: INACTIVO (0)<br>• Operatividad: INOPERATIVO (0)<br>• Origen: busqueda-saneamiento<br>• Copia integral de Ubicación, Coordenadas y Torre"]
        AssociateCU --> CreateInventoryRecord
        
        CreateInventoryRecord --> ToastNotifyCU["Emitir Toast de éxito con el Código Único generado:<br>'Se Aprobó El TSS/FVT - Codigo Unico: {codigo_unico}'"]
    end

    subgraph G5 ["5. Grilla de Registro de Celdas y Sectores Físicos"]
        ToastNotifyCU --> OpenCellsOption["Hacer clic en opción: 'Registrar celdas' del menú (⋮)"]
        OpenCellsOption --> RenderCellsDrawer["Abrir Drawer con pestañas por Tecnología-Frecuencia<br>(ej: 3G 850, 4G 700, 4G AWS)"]
        
        RenderCellsDrawer --> SelectTechTab["Seleccionar Pestaña de Tecnología-Frecuencia"]
        SelectTechTab --> CheckCellLimit{"¿Cantidad de sectores físicos<br>en la tecnología es >= 3?"}
        
        CheckCellLimit -- "Sí (Límite alcanzado)" --> LockAddBtn["Bloquear botón 'Agregar'<br>Mostrar alerta: 'Ya ingresó la cantidad máxima de sectores físicos'"]
        CheckCellLimit -- "No (< 3 sectores)" --> ClickAddCell["Pulsar botón azul: '+ Agregar'"]
        
        ClickAddCell --> OpenCellForm["Abrir Drawer secundario: REGISTRAR CELDAS"]
        OpenCellForm --> InputCellFields["Capturar parámetros de ingeniería de radio:<br>• Azimuth * (0° a 360°)<br>• Altura de Antena * (metros decimales)<br>• Tilt Mecánico * (grados decimales)<br>• Tilt Eléctrico * (grados decimales)<br>• Antena * (modelo o comentario de antena)"]
        InputCellFields --> CheckCarrierMeta{"¿La frecuencia maneja<br>portadoras múltiples (metas)?"}
        
        CheckCarrierMeta -- "Sí" --> MultiCarrierInputs["Renderizar filas de captura para cada Portadora (F1, F2...)"] --> SaveCellRow
        CheckCarrierMeta -- "No" --> SaveCellRow["Pulsar botón: 'Registrar'"]
        
        SaveCellRow --> PersistCell["Persistir sector físico correlativo (Sector 1, 2 o 3)<br>y vincular al requerimiento y tecnología"]
        PersistCell --> RefreshCellsTable["Refrescar grilla de sectores y actualizar contador de límite"]
        RefreshCellsTable --> MoreSectors{"¿Desea registrar más<br>sectores o frecuencias?"}
        
        MoreSectors -- "Sí" --> SelectTechTab
        MoreSectors -- "No" --> CompleteCells["Cerrar Drawer de Celdas"]
    end

    subgraph G6 ["6. Promoción de Etapa según Workflow (Compuerta OR)"]
        CompleteCells --> CheckWorkflow{"¿Cuál es el Flujo de Trabajo<br>asignado al candidato?"}
        
        CheckWorkflow -- "Flujo Torrero (id = 1)" --> AdvanceToProject["Promover automáticamente a Etapa 4:<br>GESTIÓN DE PROYECTO (id_etapa_alta = 2)<br>Habilita carga de Anteproyecto en HU-SIT-049"]
        
        CheckWorkflow -- "Flujo Contratista (id = 2)" --> AdvanceToLicencias["Saltar etapa de anteproyecto y promover a Etapa 5:<br>GESTIÓN ADMINISTRATIVA (id_etapa_alta = 4)<br>Habilita carga de Licencias en HU-SIT-051"]
        
        AdvanceToProject --> EndFlowSuccess(["🟢 Fin de Flujo: Candidato promovido a Gestión de Proyecto"])
        AdvanceToLicencias --> EndFlowSuccessContratista(["🟢 Fin de Flujo: Candidato promovido a Gestión Administrativa"])
    end
```

---

## 3. Máquina de Estados y Transiciones de Validación

### 3.1 Transición del Estado de Validación RF (Nivel Micro)

```text
                                +---> [Devuelto] (id: 3) --------> (Retorna a HU-SIT-047 para EECC)
                                |
[Pendiente Validación] (id: 1) -+---> [Rechazado] (id: 4) -------> [Trunco en B&S] (Fin de vida candidato)
                                |
                                +---> [Validado] (id: 2) --------> (Nace Código Único en Inventario)
```

1. **Estado Inicial:** `Pendiente Validación` (id 1, badge color ámbar), establecido tras el pulsado de `FINALIZAR` en `HU-SIT-047`.
2. **Transición a Devuelto:** Al seleccionar `Observar`, conmuta a `Devuelto` (id 3, badge color índigo) y almacena el motivo técnico en la bitácora histórica.
3. **Transición a Rechazado:** Al seleccionar `Truncar`, conmuta a `Rechazado` (id 4, badge color rojo), actualiza el estado general a `Trunco en B&S` (id 7) y finaliza el ciclo operativo del candidato.
4. **Transición a Validado:** Al seleccionar `Aprobar`, conmuta a `Validado` (id 2, badge color teal) y desencadena automáticamente la generación del Código Único en el inventario.

### 3.2 Transición de Etapa de B&S (Nivel Macro)

- Si `workflow_id == 1` (**Torrero**): `id_etapa_alta` cambia de `1` (`Gestion Busqueda`) a **`2` (`Gestion Proyecto`)**.
- Si `workflow_id == 2` (**Contratista**): `id_etapa_alta` cambia de `1` (`Gestion Busqueda`) a **`3` / `4` (`Gestion Licencia` / `Gestion Administrativa`)**, omitiendo la elaboración de Anteproyecto.

---

## 4. Reglas de Negocio Vinculantes del Flujo

1. **`RN-SIT-020` (Nacimiento Oficial del Código Único al Validar RF):** La validación exitosa (`Aprobar`) de la propuesta RF marca el nacimiento oficial del Código Único en el maestro de inventario general, asignando estado de sitio `Inactivo` (0), operatividad `Inoperativo` (0) y fuente `busqueda-saneamiento`.
2. **`RN-SIT-235` (Matriz de Decisiones de Validación RF):** El evaluador dispone exclusivamente de tres decisiones mutuamente excluyentes sobre el candidato: *Aprobar* (con confirmación obligatoria), *Observar* (con registro de observación obligatorio y retorno a la EECC) o *Truncar* (con fecha y motivo de trunco mandatorios, bloqueando el candidato).
3. **`RN-SIT-236` (Generación de Código Único Correlativo por Departamento):** El sistema consulta la tabla paramétrica de numeración por departamento para generar el correlativo alfanumérico oficial, garantizando unicidad global. Si la numeración departamental estuviese próxima a agotarse, el sistema no emite alertas preventivas (idéntico al legacy As-Is).
4. **`RN-SIT-237` (Estructuración, Límite de Sectores y Restricción de Eliminación):** Cada tecnología-frecuencia asociada al requerimiento admite como máximo **3 sectores físicos** correlativos (Sectores 1, 2 y 3). Al alcanzar el tercer sector, el control de adición se bloquea. Únicamente se contempla la edición de parámetros radiantes, no su eliminación individual (idéntico al legacy As-Is).
5. **`RN-SIT-238` (Compuerta de Bifurcación por Flujo Asignado):** Al aprobar la validación RF, el sistema evalúa el tipo de workflow: si es Torrero avanza a Gestión de Proyecto (`HU-SIT-049`); si es Contratista salta directamente a Gestión Administrativa (`HU-SIT-051`).
6. **`RN-GLO-002` (Bitácora Histórica de Observaciones):** Toda devolución por observación queda registrada con sello de tiempo, usuario y texto descriptivo, siendo visible para la contrata en su drawer de atención.
7. **`RN-GLO-005` (Segregación de Permisos de Validación):** Las acciones de aprobar, observar y truncar están restringidas estrictamente a usuarios con permiso `Validar RF` (Especialistas RF de Integratel y Administradores).

---

## 5. Control de Cambios y Versionamiento

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-11-06 | Workflow Architect | Creación y modelado E2E del flujo oficial de Validación de Gestión de Búsqueda, Código Único y Celdas (Fase 3.2) para HU-SIT-048. |
| **1.1.0** | 2026-11-06 | Workflow Architect | Incorporación de acuerdos de clarificación: edición exclusiva de parámetros de sectores físicos sin eliminación individual, comportamiento As-Is de numeración departamental e integración de capturas completas. |
