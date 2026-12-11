---
flow_id: FLUJO-SIT-GES-ENE
name: Flujo Oficial de Gestión de Energía (B&S Fase 7 - Suministro AC y Respaldo DC)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Empresa Colaboradora Torrero / Contratista (EECC)
  - Gestor de Energía Integratel
  - Gestor de Obra Integratel (Frente Concurrente)
  - Motor de Inventario y Workflows (HubLean)
---

# Flujo Oficial de Gestión de Energía (B&S Fase 7 - Suministro AC y Respaldo DC)

> **Identificador del Flujo:** `FLUJO-SIT-GES-ENE`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean` (`ms-0001-site_inventory` / `fe-0001-site_inventory`)  
> **Fase del Ciclo de Vida:** Etapa 7 de 8 (`Gestión de Energía` $\rightarrow$ Suministro Eléctrico AC y Respaldo DC) dentro de `FLUJO-SIT-BYS`  
> **Handoff Previo:** `HU-SIT-053` (Validación Legal de Saneamiento y Contratos, conmutación a macro-estado `Finalizado B&S` e instanciación en paralelo de Etapa 6 `Gestión de Entrega de Obra` y Etapa 7 `Gestión de Energía`)  
> **Historias de Usuario Relacionadas:**  
> - `HU-SIT-055` (Registro Independiente de Suministro de Energía AC y Energía DC)  
> - `HU-SIT-056` (Validación Dual Independiente de Energía AC y DC y Compuerta Concurrente hacia Implementación)  
> **Handoff Posterior:** `HU-SIT-057` (Gestión de Implementación - Acta de Aceptación) tras sincronización concurrente con `HU-SIT-054` (Entrega Física de Obra - LPE)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo operativo, documental y de aseguramiento técnico para la **Etapa 7: Gestión de Energía**, regulando el levantamiento y registro independiente por la Empresa Colaboradora (`Torrero` o `Contratista`) de los expedientes de **Suministro Eléctrico en Corriente Alterna (Energía AC)** y de **Equipamiento de Fuerza y Respaldo en Corriente Continua (Energía DC)**, la transición del macro-estado del candidato a `En inicio de implementación`, y la posterior evaluación técnica dual por el Especialista de Energía de Integratel, resolviendo la compuerta concurrente AND con Entrega de Obra (LPE) para habilitar el avance a la fase de implementación.

### 1.2 Alcance
Aplica a:
- Ingenieros y cuadrillas de energía de las Empresas Colaboradoras con permisos de `Registrar AC`, `Editar AC`, `Registrar DC` y `Editar DC`.
- Supervisores y especialistas de energía de Integratel con permisos de `Validar AC` y `Validar DC`.
- Planificadores de red para consulta de bitácoras de auditoría histórica (`Ver Log AC` / `Ver Log DC`).
- El flujo abarca:
  1. **Sub-fase 7.1 (Registro EECC - HU-SIT-055):**
     - Acceso a la consola en la sub-pestaña `REGISTRO` de `GESTIÓN DE ENERGÍA`.
     - Búsqueda y filtrado multicriterio por `Codigo Seguimiento`, `Nombre Estación`, `Estado AC` y `Estado DC`.
     - **Registro de Energía AC:** Formulario lateral Drawer `SearchSanitationEnergyACForm`: captura de propiedad de suministro (Propio vs. Tercero con clasificación y contactos), concesionaria eléctrica, N° de suministro, tarifa técnica, local, potencia contratada, tipo de energía (*Definitiva* vs. *Provisional* con potencia entregada y fecha de cierre), comentarios y carga mandatoria de Reporte AC (.zip/.rar máx. 20 MB).
     - **Registro de Energía DC:** Formulario lateral Drawer `SearchSanitationEnergyDCForm`: captura de marca, modelo, cantidad de rectificadores instalados, capacidad instalada y máxima (kW), tipo de banco de baterías (Ninguno, Litio, Plomo Ácido), cantidad de bancos instalados, capacidad total (Ah) y carga mandatoria de Reporte DC (.zip/.rar máx. 20 MB).
     - Persistencia e impacto: transición del componente atendido a `Pendiente Validación` y conmutación del requerimiento a macro-estado `En inicio de implementación`.
  2. **Sub-fase 7.2 (Validación Integratel - HU-SIT-056):**
     - Acceso a la sub-pestaña `VALIDACIÓN` con visualización de detalle y dictámenes independientes para AC y DC:
       - **Aprobar (`Validado`):** Certificación técnica del componente evaluado.
       - **Observar (`Devuelto`):** Registro de no conformidad técnica en bitácora y reactivación inmediata en la sub-pestaña `REGISTRO` para la EECC.
       - **Truncar (`Rechazado`):** Cancelación definitiva con macro-estado `Trunco en B&S` y cascada a obra e inventario.
     - **Compuerta Concurrente AND (`RN-SIT-262`):** Verificación sincrónica: solo cuando Energía AC = `Validado`, Energía DC = `Validado` y Entrega de Obra (LPE) = `Validado`, el candidato es promovido a la Etapa 8: `Gestión de Implementación` en macro-estado `En Proceso de Implementación`.

### 1.3 Matriz RACI

| Actividad Operativa / Decisión | Empresa Colaboradora (EECC) | Gestor de Energía Integratel | Gestor de Obra Integratel | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **Acceso a Bandeja de Energía (`REGISTRO`)** | **A / R** | I | I | C |
| **Atención / Edición de Energía AC** | **A / R** | - | - | C |
| **Carga Mandatoria de Reporte AC (.zip/.rar $\le$ 20MB)** | **A / R** | - | - | **A / R (Auto)** |
| **Transición de Requerimiento a "En inicio de implementación"** | - | - | - | **A / R (Auto)** |
| **Atención / Edición de Energía DC** | **A / R** | - | - | C |
| **Carga Mandatoria de Reporte DC (.zip/.rar $\le$ 20MB)** | **A / R** | - | - | **A / R (Auto)** |
| **Consulta de Bitácora Histórica (Log AC / Log DC)** | I | I | I | C |
| **Evaluación en Sub-pestaña `VALIDACIÓN` (AC y DC)** | I | **A / R** | - | C |
| **Dictamen de Observación (Devuelto con motivo)** | I | **A / R** | - | C |
| **Dictamen de Trunco (Cancelación y cierre de sitio)** | I | **A / R** | - | **A / R (Auto)** |
| **Dictamen de Aprobación de Energía AC y DC** | - | **A / R** | - | C |
| **Evaluación de Compuerta Concurrente con Obra (LPE)** | - | I | I | **A / R (Auto)** |
| **Promoción a "En Proceso de Implementación"** | - | I | I | **A / R (Auto)** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Bandeja de Operación: Sub-pestaña REGISTRO (EECC)"]
        StartNode(["🟢 Inicio: Saneamiento Aprobado (HU-SIT-053) en 'Finalizado B&S'"]) --> AccessReg["Empresa Colaboradora accede a Gestión de Energía<br>Sub-pestaña: REGISTRO"]
        AccessReg --> FilterReg["Filtrar candidatos por Cód. Seguimiento, Estación, Estado AC o Estado DC"]
        FilterReg --> GridReg["Localizar fila del candidato en grilla de registro"]
        GridReg --> SplitFronts{"¿Qué frente de energía<br>se desea atender?"}
    end

    subgraph G2 ["2. Atención y Registro de Energía AC (EECC - HU-SIT-055)"]
        SplitFronts -- "Columna AC" --> CheckStateAC{"¿Estado de<br>Energía AC?"}
        CheckStateAC -- "Por atender EECC (Sin registro)" --> ClickAtenderAC["Pulsar icono Documento: 'Atender AC'"]
        CheckStateAC -- "Devuelto con observaciones" --> ClickEditAC["Pulsar icono Lápiz: 'Editar'"]
        CheckStateAC -- "Validado o Rechazado" --> ClickViewAC["Pulsar icono Ojo: 'Visualizar detalle'"] --> ViewAC(["👁️ Modo Lectura AC"])
        ClickAtenderAC & ClickEditAC --> OpenDrawerAC["Abre Drawer lateral 'SearchSanitationEnergyACForm'<br>Cabecera: Cód. Seguimiento, Estación, Estado"]
        OpenDrawerAC --> CheckObsAC{"¿Tiene observaciones<br>previas de AC?"}
        CheckObsAC -- "Sí (Devuelto)" --> ShowObsAC["Desplegar panel 'OBSERVACIONES'<br>con comentarios previos de Integratel"]
        CheckObsAC -- "No" --> FieldsAC
        ShowObsAC --> FieldsAC["Completar datos técnicos de AC:<br>Propiedad de suministro, Concesionaria, N° Suministro, Tarifa, Local, Potencia"]
        FieldsAC --> CheckPropAC{"¿Propiedad de Suministro<br>es 'Tercero'?"}
        CheckPropAC -- "Sí" --> FieldsTercero["Seleccionar Clasificación Tercero (Natural/Jurídica)<br>Agregar dinámicamente datos de contacto de propietarios"]
        CheckPropAC -- "No" --> FieldsTitularidad["Seleccionar Titularidad dependiente"]
        FieldsTercero & FieldsTitularidad --> CheckTipoAC{"¿Tipo de Energía AC?"}
        CheckTipoAC -- "Provisional (1)" --> ReqProvFields["Ingresar mandatoriamente:<br>Potencia Entregada AC * y Fecha tentativa de cierre AC *"]
        CheckTipoAC -- "Definitiva (2)" --> SkipProvFields["Ocultar y anular potencia entregada y fecha tentativa"]
        ReqProvFields & SkipProvFields --> UploadAC["Adjuntar Reporte AC * (.zip/.rar, máx. 20 MB)<br>Ingresar comentario de energía"]
        UploadAC --> SaveAC["Pulsar botón primario: 'Guardar'"]
        SaveAC --> PersistAC["Persistir datos en backend<br>Conmutar componente AC a 'Pendiente Validación' (ámbar)<br>Actualizar macro-estado a 'En inicio de implementación'"]
        PersistAC --> CloseDrawerAC(["Cierre de Drawer AC"])
    end

    subgraph G3 ["3. Atención y Registro de Energía DC (EECC - HU-SIT-055)"]
        SplitFronts -- "Columna DC" --> CheckStateDC{"¿Estado de<br>Energía DC?"}
        CheckStateDC -- "Por atender EECC (Sin registro)" --> ClickAtenderDC["Pulsar icono Documento: 'Atender DC'"]
        CheckStateDC -- "Devuelto con observaciones" --> ClickEditDC["Pulsar icono Lápiz: 'Editar'"]
        CheckStateDC -- "Validado o Rechazado" --> ClickViewDC["Pulsar icono Ojo: 'Visualizar detalle'"] --> ViewDC(["👁️ Modo Lectura DC"])
        ClickAtenderDC & ClickEditDC --> OpenDrawerDC["Abre Drawer lateral 'SearchSanitationEnergyDCForm'<br>Cabecera: Cód. Seguimiento, Estación, Estado"]
        OpenDrawerDC --> CheckObsDC{"¿Tiene observaciones<br>previas de DC?"}
        CheckObsDC -- "Sí (Devuelto)" --> ShowObsDC["Desplegar panel 'OBSERVACIONES'<br>con comentarios previos de Integratel"]
        CheckObsDC -- "No" --> FieldsDC
        ShowObsDC --> FieldsDC["Completar datos técnicos de DC:<br>Marca, Modelo, Rectificadores instalados, Capacidad instalada y máxima (kW)"]
        FieldsDC --> BatteryBankFields["Seleccionar Tipo Banco de Baterías (Ninguno, Litio, Plomo Ácido)<br>Ingresar Bancos instalados y Capacidad total (Ah)"]
        BatteryBankFields --> UploadDC["Adjuntar Reporte DC * (.zip/.rar, máx. 20 MB)"]
        UploadDC --> SaveDC["Pulsar botón primario: 'Guardar'"]
        SaveDC --> PersistDC["Persistir datos en backend<br>Conmutar componente DC a 'Pendiente Validación' (ámbar)<br>Actualizar macro-estado a 'En inicio de implementación'"]
        PersistDC --> CloseDrawerDC(["Cierre de Drawer DC"])
    end

    subgraph G4 ["4. Consola de Evaluación y Compuerta Concurrente: Sub-pestaña VALIDACIÓN (HU-SIT-056)"]
        CloseDrawerAC & CloseDrawerDC --> AccessVal["Gestor de Energía accede a Entrega de Energía<br>Sub-pestaña: VALIDACIÓN"]
        AccessVal --> EvalFronts{"Dictamen técnico<br>por componente"}
        EvalFronts -- "Observar (AC o DC)" --> DevueltoAction["Ingresar observación mandatoria<br>Conmutar componente a 'Devuelto' (índigo)<br>Reactivar edición en REGISTRO para EECC"]
        EvalFronts -- "Truncar (AC o DC)" --> TruncoAction["Registrar fecha y motivo de trunco<br>Conmutar a 'Rechazado' y 'Trunco en B&S'<br>Propagar cancelación en cascada"] --> TruncoEnd(["🔴 Trunco en B&S"])
        EvalFronts -- "Aprobar (AC o DC)" --> ApproveFront["Conmutar componente evaluado a 'Validado' (teal)"]
        ApproveFront --> GateEnergy{"¿Ambos frentes (AC y DC)<br>se encuentran en estado 'Validado'?"}
        GateEnergy -- "No (Uno pendiente)" --> WaitOtherFront["Mantener etapa de Energía en evaluación parcial"]
        GateEnergy -- "Sí (Ambos Validados)" --> ValidateEnergyEtapa["Conmutar movimiento de Gestión de Energía a 'Validado'"]
        ValidateEnergyEtapa --> GateConcurrent{"¿Gestión de Entrega de Obra (LPE)<br>se encuentra en estado 'Validado'?"}
        GateConcurrent -- "No (Obra en curso)" --> WaitObra["Energía validada a la espera de la resolución de LPE<br>Candidato permanece en 'Finalizado B&S'"]
        GateConcurrent -- "Sí (Obra Validada)" --> PromoteSuccess["🎉 Promoción a Etapa 8: 'Gestión de Implementación'<br>Macro-estado: 'En Proceso de Implementación'<br>Actualización de inventario maestro de Códigos Únicos"]
        PromoteSuccess --> EndSuccess(["🟢 Fin de Fase 7: Handoff a HU-SIT-057 (Acta de Aceptación)"])
    end
```

---

## 3. Puntos de Control y Reglas de Transición

### 3.1 Precondición de Ingreso
1. El candidato debe haber completado la Etapa 5 de Gestión Administrativa (`HU-SIT-053`).
2. El macro-estado del requerimiento debe ser `Finalizado B&S` (`id_estado_reqalta = 4`), con movimiento aperturado en `Gestión de Energía` (`id_etapa_alta = 10`).

### 3.2 Independencia de los Formularios AC y DC
- El levantamiento de Suministro Eléctrico AC y Respaldo DC es **asíncrono y desacoplado**: la EECC puede registrar cualquiera de los dos formularios primero sin forzar una secuencia rígida.
- Cada componente maneja su propio estado de validación independiente (`valida_ac` y `valida_dc`).
- Al guardar exitosamente el primer formulario (sea AC o DC), el macro-estado del requerimiento avanza automáticamente a **`En inicio de implementación`** (`id_estado_reqalta = 8`).

### 3.3 Regla de la Compuerta Concurrente AND (`RN-SIT-262`)
- La etapa de Gestión de Energía se considera satisfecha únicamente cuando **ambos** frentes técnicos (Energía AC y Energía DC) se encuentran en estado `Validado`.
- Para transicionar el candidato a la Etapa 8 (`Gestión de Implementación`) en macro-estado `En Proceso de Implementación` (`id_estado_reqalta = 5`), el sistema valida en simultáneo que la Etapa 6 de `Gestión de Entrega de Obra` (Archivo LPE / `HU-SIT-054`) también haya alcanzado el estado `Validado`.

