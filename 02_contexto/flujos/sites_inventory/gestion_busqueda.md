---
flow_id: FLUJO-SIT-GES-BUS
name: Flujo Oficial de Gestión de Búsqueda (B&S Fase 3 - Registro Técnico EECC)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.1.0
status: APROBADO
participants:
  - Empresa Colaboradora Asignada (Torrero / Contratista)
  - Gestor de Campo / Especialista RF EECC
  - HubLean (Sistema Orquestador)
  - Validador Integratel / Especialista RF TDP (Handoff a HU-SIT-048)
---

# Flujo Oficial de Gestión de Búsqueda (B&S Fase 3 - Registro Técnico EECC)

> **Identificador del Flujo:** `FLUJO-SIT-GES-BUS`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fase del Ciclo de Vida:** Etapa 3 de 8 (`Gestión de Búsqueda` $\rightarrow$ Sub-fase 3.1: Registro Técnico EECC) dentro de `FLUJO-SIT-BYS`  
> **Historia de Usuario Relacionada:** `HU-SIT-047`  
> **Handoff Posterior:** `HU-SIT-048` (Validación de Gestión de Búsqueda, Código Único y Celdas)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Describir de forma exhaustiva el circuito operacional, las validaciones técnicas de interfaz y backend, y las transiciones de estado que gobiernan la **captura de la propuesta técnica del candidato por parte de la Empresa Colaboradora (Torrero o Contratista)**: registro de dirección, georreferenciación híbrida (digitación manual por defecto o mapa interactivo asistido con PIN arrastrable que sincroniza coordenadas y sugiere el centro poblado más próximo, ubigeo y M.S.N.M.), control manual de advertencia penitenciaria, parametrización de torre (ubicación, clasificación Greenfield/Rooftop, tipo estructural, mimetizado y alturas) y la carga obligatoria del expediente de estudio técnico de campo (**`FVT/TSS`**) almacenando exclusivamente la última versión activa, habilitando la transición del requerimiento a `En Proceso B&S` y situando la etapa en `Pendiente Validación` para la aprobación de ingeniería por parte de Integratel.

### 1.2 Alcance
Aplica a los usuarios de empresas colaboradoras externas (**Torrero** y **Contratista**) con los roles y permisos de operación técnica (`Registrar RF`, `Editar RF`) que gestionan requerimientos asignados formalmente en la Etapa 2 (`HU-SIT-046`). Cubre tanto el **primer registro técnico** de un candidato nuevo como la **subsanación de observaciones** cuando el candidato ha sido devuelto por Integratel.

### 1.3 Matriz RACI

| Actividad Operativa / Hito | Torrero / Contratista (EECC) | Gestor RF / Campo EECC | HubLean (Sistema Orquestador) | Validador RF Integratel |
| :--- | :---: | :---: | :---: | :---: |
| **Acceso a Bandeja de Gestión de Búsqueda (Registro)** | I | **A / R** | C | - |
| **Apertura de Drawer "ATENDER" por Código de Seguimiento** | I | **A / R** | C | - |
| **Revisión de Observaciones Previas (si fue Devuelto)** | I | **A / R** | C | - |
| **Captura de Coordenadas (Manual o Mapa con PIN Arrastrable)** | I | **A / R** | C | - |
| **Selección de Cascada de Ubigeo y Autocompletado** | I | **A / R** | **A / R** | - |
| **Control Manual de Switch Centro Penitenciario** | I | **A / R** | C | - |
| **Parametrización de Ubicación, Clasificación y Torre** | I | **A / R** | C | - |
| **Validación Reactiva de Alturas (Greenfield vs Rooftop)** | I | I | **A / R** | - |
| **Carga de Archivo FVT/TSS (Última versión activa, máx. 5 MB)** | I | **A / R** | C | - |
| **Pulsado de "FINALIZAR" y Validación de Reglas** | I | **A / R** | **A / R** | - |
| **Transición a "En Proceso B&S" y "Pendiente Validación"** | - | - | **A / R** | I |
| **Emisión de Notificación en Sistema (Campana)** | - | - | **A / R** | I |
| **Recepción en Sub-pestaña "VALIDACIÓN" (HU-SIT-048)** | - | - | C | **A / R** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Bandeja de Entrada: Gestión de Búsqueda - Registro (HU-SIT-047)"]
        StartNode(["🟢 Inicio: Acceso a Gestión de Búsqueda"]) --> FilterCompany["Aplicar filtro de visibilidad por empresa colaboradora<br>(visibleForUser: Solo candidatos asignados a su EECC)"]
        FilterCompany --> CheckList["Cargar listado en sub-pestaña REGISTRO:<br>Requerimientos con id_etapa_alta = 1"]
        CheckList --> ApplyFilters{"¿Usuario aplica filtros<br>en la grilla?"}
        ApplyFilters -- "Sí" --> FilterGrid["Filtrar por Cód. Seguimiento,<br>Nombre Estación o Estado RF"] --> ViewGrid["Visualizar grilla de candidatos"]
        ApplyFilters -- "No" --> ViewGrid
        
        ViewGrid --> SelectRow["Hacer clic en acción de fila (⋮)<br>del candidato a gestionar"]
        SelectRow --> OpenDrawer["Abrir Drawer lateral: ATENDER"]
    end

    subgraph G2 ["2. Carga Inicial y Ficha de Cabecera en Drawer"]
        OpenDrawer --> RenderHeader["Mostrar cabecera en solo lectura:<br>• CODIGO SEGUIMIENTO<br>• NOMBRE DE ESTACIÓN<br>• ESTADO VALIDACIÓN"]
        RenderHeader --> CheckPrevStatus{"¿Estado de validación<br>previo es DEVUELTO?"}
        CheckPrevStatus -- "Sí (Subsanación)" --> ShowObservations["Desplegar acordeón de observaciones:<br>Mostrar motivos de rechazo emitidos por Validador RF"]
        CheckPrevStatus -- "No (Primer registro)" --> LoadFormFields["Inicializar formulario en blanco<br>(o con datos del requerimiento base)"]
        ShowObservations --> LoadFormFields
    end

    subgraph G3 ["3. Formulario: Ubicación, Georreferenciación y Ubigeo"]
        LoadFormFields --> InputAddress["Ingresar Dirección * (texto descriptivo)"]
        InputAddress --> ChoiceCoords{"¿Modalidad de captura<br>de coordenadas?"}
        
        ChoiceCoords -- "Manual (Default)" --> InputManual["Digitar Latitud * y Longitud * por teclado"]
        ChoiceCoords -- "Mapa Interactivo" --> OpenMap["Abrir Mapa Interactivo y arrastrar PIN marcador"]
        
        OpenMap --> SyncCoords["PIN actualiza Latitud * y Longitud * en tiempo real<br>y sugiere Centro Poblado más cercano"]
        InputManual --> CheckOrigin{"¿Requerimiento proviene<br>de Reubicación?"}
        SyncCoords --> CheckOrigin
        
        CheckOrigin -- "Sí" --> LockDept["Departamento bloqueado con valor<br>del sitio origen a reubicar"] --> SelProv["Seleccionar Provincia ** (reactivo)"]
        CheckOrigin -- "No" --> SelDept["Seleccionar Departamento *<br>(búsqueda reactiva)"] --> SelProv
        
        SelProv --> SelDist["Seleccionar Distrito ** (reactivo)"]
        SelDist --> SelCP["Seleccionar Centro Poblado **<br>(manual o sugerido por PIN de mapa)"]
        
        SelCP --> AutoUbigeo["Autocompletar en solo lectura:<br>• Código Ubigeo **<br>• Tipo de zona ** (Urbano / Rural)"]
        AutoUbigeo --> InputMSNM["Ingresar M.S.N.M * (numérico)"]
        InputMSNM --> SwitchPrison["Control Manual: Configurar switch opcional<br>Alrededor centro penitenciario? (Sí/No As-Is)"]
    end

    subgraph G4 ["4. Formulario: Estructura de Torre y Mimetizado"]
        SwitchPrison --> SelTowerLoc["Seleccionar Ubicación de torre *<br>('INDOOR' | 'OUTDOOR')"]
        SelTowerLoc --> CheckTowerLoc{"¿Ubicación es INDOOR?"}
        
        CheckTowerLoc -- "Sí (Indoor)" --> LockTowerExt["Deshabilitar y limpiar controles:<br>• Clasificación de torre (no requerida)<br>• Tipo de torre (no requerido)<br>• Altura de edificio (no requerida)"]
        CheckTowerLoc -- "No (Outdoor)" --> SelTowerClass["Seleccionar Clasificación de torre **<br>('GREENFIELD' | 'ROOFTOP' | 'MOVIL')"]
        
        SelTowerClass --> CheckTowerClass{"¿Clasificación es<br>GREENFIELD?"}
        CheckTowerClass -- "Sí (Greenfield)" --> GreenRules["• Altura de edificio: Bloqueada y limpia (0 m)<br>• Altura de torre: Obligatoria (>= 1.00 m)"]
        CheckTowerClass -- "No (Rooftop / Movil)" --> RoofRules["• Altura de edificio: OBLIGATORIA (>= 2.00 m)<br>• Altura de torre: OBLIGATORIA (decimal en m)"]
        
        LockTowerExt --> SelMimeType["Seleccionar Mimetizado tipo *<br>(NO REQUIERE, 2 A 5 M, etc.)"]
        GreenRules --> SelTowerType["Seleccionar Tipo de torre **<br>(Autosoportada, Monopolo, etc.)"] --> SelMimeType
        RoofRules --> SelTowerType
        
        SelMimeType --> SelMime["Seleccionar Mimetizado *<br>(opciones dependientes del tipo seleccionado)"]
    end

    subgraph G5 ["5. Expediente Técnico FVT/TSS: Almacenamiento Última Versión Activa"]
        SelMime --> CheckExistingFile{"¿Existe archivo FVT/TSS<br>cargado previamente?"}
        CheckExistingFile -- "Sí (Subsanación)" --> ShowDownloadBtn["Mostrar botón de descarga de versión vigente<br>y permitir reemplazo directo"]
        CheckExistingFile -- "No (Primer registro)" --> UploadFVT["Cargar archivo de estudio técnico FVT/TSS *<br>(Formatos: .pdf, .doc, .docx, .xls, .xlsx, .zip, .csv<br>Tamaño máximo: 5 MB)"]
        ShowDownloadBtn --> UploadFVT
        
        UploadFVT --> ClickFinalizar["Pulsar botón primario: FINALIZAR"]
    end

    subgraph G6 ["6. Procesamiento Backend y Transiciones de Estado"]
        ClickFinalizar --> ValidateClient{"¿Validación de campos<br>y reglas locales superada?"}
        ValidateClient -- "No" --> ShowClientErr["Desplegar alertas de validación en pantalla:<br>Marcar campos faltantes con borde rojo"] --> InputAddress
        
        ValidateClient -- "Sí" --> SendPayload["Enviar solicitud multipart/form-data<br>a endpoint /bs/storegestionbusquedarf"]
        SendPayload --> ValidateServer{"¿Validación de backend<br>y archivo válida?"}
        
        ValidateServer -- "No (Error o File > 5MB)" --> ReturnError["Retornar error 422 o 413:<br>Notificar motivo exacto mediante Toast"] --> UploadFVT
        
        ValidateServer -- "Sí" --> SaveFile["Almacenar archivo FVT/TSS (sobrescribe versión previa:<br>solo se conserva la última versión activa)"]
        SaveFile --> PersistRF["Guardar registro técnico del candidato:<br>Dirección, Coordenadas, Ubigeo, Torre y Mimetizado"]
        
        PersistRF --> CheckReqStatus{"¿Estado actual del requerimiento<br>es Asignado (id = 2)?"}
        CheckReqStatus -- "Sí" --> TransEnProceso["Conmutar estado del Requerimiento de Alta:<br>id_estado_reqalta = 3 ('En Proceso B&S')"]
        CheckReqStatus -- "No (Ya en proceso)" --> KeepEnProceso["Mantener estado 'En Proceso B&S'"]
        
        TransEnProceso --> UpdateValidationState["Establecer estado de validación de la etapa:<br>id_etapa_alta = 1 ('Gestion Busqueda')<br>id_estado_validacion = 1 ('Pendiente Validación')"]
        KeepEnProceso --> UpdateValidationState
        
        UpdateValidationState --> PushNotification["Registrar notificación interna en sistema:<br>'TSS/FVT pendiente de validacion -<br>Se registro la informacion de {seguimiento_codigo}'"]
        PushNotification --> CloseDrawer["Emitir Toast de éxito: 'Los datos se han guardado correctamente.'<br>Cerrar Drawer lateral y refrescar bandeja"]
        CloseDrawer --> EndHandoff(["🔴 Handoff: Candidato disponible para Validador RF en HU-SIT-048"])
    end
```

---

## 3. Máquina de Estados y Transiciones de Gestión de Búsqueda

### 3.1 Transición del Requerimiento de Alta (Nivel Macro)

```text
[Asignado] (id: 2)  -- (Finalizar en HU-SIT-047) -->  [En Proceso B&S] (id: 3)
```

- Si el requerimiento se encontraba en estado **`Asignado`** (tras la designación en `HU-SIT-046`), el guardado exitoso de la propuesta técnica conmuta su estado general a **`En Proceso B&S`**.
- Si el requerimiento ya se encontraba en **`En Proceso B&S`** (habiendo sido devuelto con observaciones previas), permanece en **`En Proceso B&S`** actualizando la versión de sus datos y archivo.

### 3.2 Transición del Estado de Validación de Etapa (Nivel Micro - Etapa 1)

```text
[Por atender EECC] (id: 5)  -----------------------------\
                                                          +-->  [Pendiente Validación] (id: 1)
[Devuelto / Observado] (id: 3) -- (Subsanar en HU-SIT-047) /
```

- **Al crearse el requerimiento en la etapa:** El estado inicial de validación se presenta como `Por atender EECC` (o sin registro de validación previa).
- **Al presionar `FINALIZAR`:** El estado de validación de RF conmuta estrictamente a **`Pendiente Validación`** (badge en color ámbar), retirando temporalmente el registro de la cola de edición activa y trasladándolo a la bandeja del Validador RF de Integratel (`HU-SIT-048`).

---

## 4. Reglas de Negocio Vinculantes del Flujo

1. **`RN-SIT-020` (Transición a En Proceso B&S):** El registro y finalización de la propuesta de campo marca formalmente el inicio de actividades de ingeniería, cambiando el estado del requerimiento de alta a `En Proceso B&S`.
2. **`RN-SIT-025` (Comportamiento Reactivo Indoor vs. Outdoor):** Si la ubicación de la torre se define como `INDOOR`, la clasificación y tipo de torre quedan inhabilitados y exentos de obligatoriedad. Si es `OUTDOOR`, ambos campos son estrictamente requeridos.
3. **`RN-SIT-026` (Validación Condicional de Alturas Greenfield vs. Rooftop):**
   - Para torres `GREENFIELD`: La altura de edificio no aplica (se fuerza a 0 m y permanece bloqueada). La altura de torre es mandatoria y debe ser $\ge 1.00\text{ m}$.
   - Para torres `ROOFTOP` o `MOVIL`: La altura de edificio es estrictamente obligatoria y debe ser $\ge 2.00\text{ m}$. La altura de torre es obligatoria.
4. **`RN-SIT-034` (Georreferenciación Híbrida y Sugerencia de Ubigeo):** Se conserva por defecto la digitación manual directa de coordenadas decimales y se incorpora como asistencia visual el mapa interactivo con PIN arrastrable que actualiza Latitud/Longitud y sugiere el centro poblado más próximo.
5. **`RN-SIT-036` (Control Manual Penitenciario):** El interruptor `Alrededor centro penitenciario?` se mantiene como switch manual idéntico a legacy, sin automatismos de geofencing.
6. **`RN-GLO-004` (Almacenamiento Exclusivo de Última Versión Activa FVT/TSS):** La carga del archivo `FVT/TSS` es obligatoria (máx. 5 MB, formatos permitidos). En caso de subsanaciones, la nueva carga sustituye el archivo anterior, almacenándose exclusivamente la última versión activa.
7. **`RN-GLO-005` (Segregación por Empresa Colaboradora):** Cada empresa colaboradora visualiza y gestiona únicamente los candidatos cuyo Código de Seguimiento le fue formalmente asignado en la Etapa 2.

---

## 5. Control de Cambios y Versionamiento

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-11-06 | Workflow Architect | Creación y modelado E2E del flujo oficial de Gestión de Búsqueda (Fase 3.1) para la historia HU-SIT-047. |
| **1.1.0** | 2026-11-06 | Workflow Architect | Incorporación de acuerdos de clarificación: georreferenciación híbrida con mapa interactivo y PIN arrastrable conservando entrada manual por defecto, switch penitenciario manual As-Is y almacenamiento exclusivo de la última versión activa de FVT/TSS. |
