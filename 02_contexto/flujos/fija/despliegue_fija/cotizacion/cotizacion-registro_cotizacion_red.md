---
flow_id: "FL-FIJ-RT-RECOTI"
name: "Flujo Oficial de Registro de Cotización RED"
domain: fija
bounded_context: cotizacion
application: Plan Obra 2.0 / HubLean
version: "2.0.0"
status: "APROBADO"
permission_db_id: 114
route: "/reCoti"
controller: "controllers/cf_cotizacion/C_registrar_cotizacion.php"
view: "vf_cotizacion/v_registrar_cotizacion.php"
model: "mf_cotizacion/m_registrar_cotizacion.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-040"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP (ID: 92)"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-02"
  - "RN-COT-03"
  - "RN-COT-04"
  - "RN-COT-05"
---

# Flujo Oficial de Registro de Cotización RED

> **Identificador del Flujo:** `FL-FIJ-RT-RECOTI` (Alias Operativo: `getRegistrarCotizacion`)  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `cotizacion`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso ID:** `114` (`REGISTRO DE COTIZACION RED`) | **Ruta:** `/reCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-040`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-COT-01`, `RN-COT-02`, `RN-COT-03`, `RN-COT-04`, `RN-COT-05`  
> **Estado:** `APROBADO (Homologado con Entorno 2.0 y Pruebas Reales de Campo)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa, funcional y técnica oficial para la capacidad de negocio **Registro de Cotización RED** (`/reCoti`). Gobierna la consola compartida entre la operadora y las contratas para la consulta de obras en formulación económica, la derivación de expedientes (automática según subproyecto o manual con confirmación modal), la carga de importes de Mano de Obra (MO) y Materiales (MAT) mediante ingreso directo o cálculo de partidas PO, la validación estricta del nombre de archivo de sustento (bloqueo por tildes y caracteres especiales), la transición de situación técnica (`SIN EVIDENCIA` $\rightarrow$ `CON EVIDENCIA`), el despacho a la bandeja de validación de cotización, y la auditoría cronológica en la bitácora de historial de acciones.

### 1.2 Actores y Responsabilidades Operativas

El módulo opera bajo una consola única y compartida pero con permisos y capacidades de acción diferenciadas según el rol del usuario conectado:

1. **Gestor de Integratel (TDP - ID: 92):**
   - Visualiza en tiempo real el universo de cotizaciones de obras asignadas a las contratas.
   - En subproyectos con modalidad directa: puede cotizar él mismo cargando importes y archivo de evidencia sin intervención de la EECC.
   - En subproyectos con derivación manual: evalúa los Itemplans y los transfiere a la contrata ejecutando la acción `ENVIAR EECC` tras confirmar el modal de advertencia.
   - Consulta el historial cronológico y las evidencias adjuntas.

2. **Empresa Colaboradora (EECC / Contrata):**
   - Recibe los expedientes de Itemplan derivados (por automatismo de subproyecto o por transferencia manual de TDP).
   - Accede al modal `REGISTRAR COTIZACIÓN` para ingresar montos de Mano de Obra y Materiales, y adjuntar la evidencia técnica de sustento.
   - Ejecuta el envío formal de la cotización (`ENVIAR`) hacia la bandeja de validación de Integratel una vez que el registro cuenta con montos y evidencia aprobada.
   - Gestiona las devoluciones u observaciones notificadas por Integratel.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/dominios/usuarios.md`](../../../../01_glosario/dominios/usuarios.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR INTEGRATEL (TDP - ID: 92) | EMPRESA COLABORADORA (EECC) | HubLean Core / Backend |
| :--- | :---: | :---: | :---: |
| **1. Consulta y Filtrado de Bandeja** | **A / R** | **A / R** | **C** (Valida Permiso DB 114 y filtra por EECC del usuario) |
| **2. Derivación Manual a Contrata (ENVIAR EECC)** | **A / R** | **I** (Recibe obra para cotizar) | **A / R** (Emite modal, conmuta bandera y registra log) |
| **3. Registro de Montos MO / MAT y Carga Evidencia** | **R** (Subproyectos TDP directo) | **A / R** (Subproyectos asignados) | **A / R** (Valida caracteres especiales y actualiza a CON EVIDENCIA) |
| **4. Despacho a Validación (Botón ENVIAR)** | - | **A / R** | **A / R** (Transiciona a bandeja de validación y escribe historial) |
| **5. Consulta de Historial y Descarga de Evidencias** | **A / R** | **A / R** | **A** (Despliega modal de auditoría y descarga archivo) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Integratel (TDP) | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:cotizacion:manage` |
| `sub_eecc` | Contratista | `EECC / JEFE DE OBRA` | **A / R** | `fija:cotizacion:submit` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:cotizacion:orchestrate` |

---

## 2. Componentes de Interfaz y Grilla de Registros

### 2.1 Filtros Superiores de Búsqueda
Permiten acotar el listado de expedientes en formulación:
- **`ItemPlan`:** Campo de texto libre para localizar una obra específica por su código unívoco (ej: `26-6610200259`).
- **`EECC`:** Selector desplegable para filtrar por Empresa Colaboradora adjudicada (restringido a su propia empresa en caso de usuarios de contrata).
- **`Proyecto`:** Selector desplegable del catálogo maestro de proyectos (ej: `CABLEADO DE EDIFICIOS`, `PLANTA EXTERNA`).
- **`SubProyecto`:** Selector desplegable en cascada dependiente reactivamente del `Proyecto` seleccionado.
- **Botón `BUSCAR`:** Dispara la consulta asíncrona hacia el backend y refresca los resultados en la grilla inferior.

### 2.2 Controles de Tabla DataTables
- **Buscador Rápido:** Input reactivo `Buscar registros...` que filtra en tiempo real sobre cualquier columna mostrada.
- **Selector de Paginación:** Menú desplegable configurado por defecto en `15 Filas` (opciones: 15, 30, 50, 100).
- **Botones de Utilidad:** `Imprimir` (formato de impresión directa), `Pantalla completa` (expansión visual completa) y `Descargar` (exportación a Excel / CSV).

### 2.3 Matriz Canónica de Columnas de la Grilla de Registros (16 Columnas Exactas)

| Nro. | Nombre de Columna | Tipo de Componente | Significado Funcional y Lógica de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `ENVIAR` | Botón Action / Texto | Ícono de avión de papel habilitado únicamente cuando la cotización está `CON EVIDENCIA` y montos cargados para despachar el expediente a la bandeja de validación TDP. Si la obra está asignada a la contrata, para el Gestor TDP muestra la etiqueta literal `EECC`. |
| **2** | `ACCIÓN` | Botón Action / Texto | Ícono de lápiz para desplegar el modal `REGISTRAR COTIZACIÓN` (ingreso de montos y sustento). Al registrarse evidencia, suma un ícono de descarga del archivo. Si está en poder de la contrata, para el Gestor TDP muestra la etiqueta literal `EECC`. |
| **3** | `ITEMPLAN` | Texto | Código identificador único del proyecto en Red Fija (ej. `26-6610200259`). |
| **4** | `MONTO MO` | Moneda (S/.) | Importe de Mano de Obra cotizado. Nace por defecto en `0.00`. |
| **5** | `MONTO MAT` | Moneda (S/.) | Importe de Materiales cotizado. Nace por defecto en `0.00`. |
| **6** | `TOTAL` | Moneda (S/.) | Importe total acumulado (`MONTO MO + MONTO MAT`). Nace en `0.00`. |
| **7** | `PROYECTO` | Texto | Nombre descriptivo del macroproyecto al que pertenece el Itemplan. |
| **8** | `SUB PROYECTO` | Texto | Denominación del subproyecto específico. |
| **9** | `EECC` | Texto | Razón social o sigla de la Empresa Colaboradora responsable de la cotización. |
| **10** | `JEFATURA` | Texto | Demarcación zonal territorial a la que pertenece la obra. |
| **11** | `REGIÓN` | Texto | Clasificación geográfica operativa: `LIMA` o `PROVINCIA`. |
| **12** | `ESTADO PLAN` | Badge / Texto | Estado actual de avance del Itemplan en el ciclo de vida (ej. `Pre Registro`). |
| **13** | `FECHA CREACIÓN` | Timestamp | Fecha y hora en la que se dio de alta el expediente (`YYYY-MM-DD HH:MM:SS`). |
| **14** | `SITUACIÓN` | Badge de Estado | Estado operativo de la cotización: `SIN EVIDENCIA`, `CON EVIDENCIA`, `APROBADO`, `DEVUELTO`. |
| **15** | `HISTORIAL` | Botón Modal | Ícono de información (`i`) que despliega la ventana modal con la bitácora de eventos del expediente. |
| **16** | `ENVIAR EECC` | Botón Action | Ícono de avión de papel visible para el Gestor TDP en obras no auto-derivadas. Permite transferir manualmente la obra a la contrata tras confirmar el modal de advertencia. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo de Proceso de Negocio E2E (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_tdp ["1. Gestor Integratel (TDP)"]
        st_start(["🟢 Inicio: Obra Creada en PRE-REGISTRO"]) --> act_filtro["Aplicar Filtros de Búsqueda (ItemPlan, EECC, Proyecto, SubProyecto)"]
        act_filtro --> act_consulta["Consultar Bandeja Principal"]
        act_consulta --> gw_tipo_subp{"❓ ¿Tipo de Derivación del Subproyecto?<br>(RN-COT-02)"}

        gw_tipo_subp -- "Casuística 1: Automática<br>(Ej. Cableado de Edificios CV)" --> act_auto["Auto-asignar a EECC<br>(Columnas ENVIAR y ACCIÓN muestran 'EECC' para TDP)"]
        
        gw_tipo_subp -- "Casuística 2: Manual o Directa<br>(Otros Subproyectos)" --> gw_opcion_tdp{"❓ Decisión del Gestor TDP"}
        
        gw_opcion_tdp -- "Opción A: Cotizar Directamente" --> act_open_modal_tdp["Clic en ícono lápiz (ACCIÓN)<br>Abrir Modal 'REGISTRAR COTIZACIÓN'"]
        gw_opcion_tdp -- "Opción B: Derivar a Contrata" --> act_click_eecc["Clic en ícono avión (ENVIAR EECC)"]
        
        act_click_eecc --> modal_conf{"❓ Modal de Confirmación:<br>¿Está seguro de enviar la Cotización a la contrata EECC?"}
        modal_conf -- "Cancel" --> act_consulta
        modal_conf -- "Sí, enviar!" --> act_transf["Transferir Expediente a la EECC<br>(Registra log de transferencia)"]
    end

    subgraph sub_eecc ["2. Empresa Colaboradora (EECC)"]
        act_auto --> act_bandeja_eecc["Visualizar Itemplan en Bandeja<br>(SITUACIÓN = SIN EVIDENCIA, Montos = 0.00)"]
        act_transf --> act_bandeja_eecc
        
        act_bandeja_eecc --> act_open_modal_eecc["Clic en ícono lápiz (ACCIÓN)<br>Abrir Modal 'REGISTRAR COTIZACIÓN'"]
        
        act_open_modal_tdp --> act_form_coti["Formular Montos (MO y MAT)<br>y Adjuntar Archivo de Evidencia"]
        act_open_modal_eecc --> act_form_coti
        
        act_form_coti --> gw_val_nombre{"❓ Validación de Archivo:<br>¿Nombre contiene tildes o caracteres especiales?<br>(RN-COT-04)"}
        
        gw_val_nombre -- "Sí Contiene (Inválido)" --> act_bloq_arch["⚠️ Bloquear Guardado<br>Mostrar Advertencia de Nombre Inválido"]
        act_bloq_arch --> act_form_coti
        
        gw_val_nombre -- "No Contiene (Válido)" --> act_save_coti["Clic en Botón 'Guardar'"]
        act_save_coti --> act_upd_sit["Actualizar SITUACIÓN a 'CON EVIDENCIA'<br>Habilitar ícono Descarga y Botón ENVIAR"]
        
        act_upd_sit --> act_send_val["Clic en Botón Avión (ENVIAR)"]
    end

    subgraph sub_backend ["3. HubLean Core / Backend"]
        act_transacc_send["Persistir Cotización en BD<br>Transicionar a Bandeja Validación de Cotización RED<br>Registrar Evento en Historial (RN-COT-05)"]
        end_ok(["🔴 Cotización Enviada a Validación TDP"])
    end

    act_send_val --> act_transacc_send
    act_transacc_send --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor TDP as Gestor Integratel (TDP)
    actor EECC as Empresa Colaboradora (EECC)
    participant UI as Vista Bandeja (v_registrar_cotizacion)
    participant MOD as Modal Registro (REGISTRAR COTIZACIÓN)
    participant HIS as Modal Historial (Historial de acciones)
    participant BE as Backend Controller (C_registrar_cotizacion)
    participant DB as Base de Datos (cotizacion_analisis / log)

    TDP->>UI: 1. Consulta bandeja aplicando filtros (ItemPlan, EECC, Proyecto, SubProyecto)
    UI->>BE: 2. GET /reCoti con parámetros de búsqueda
    BE->>DB: 3. Consulta Itemplans en PRE-REGISTRO
    DB-->>BE: 4. Retorna listado de obras
    BE-->>UI: 5. Renderiza grilla de 16 columnas con SITUACIÓN 'SIN EVIDENCIA'

    alt Casuística 2B: Derivación Manual por Gestor TDP
        TDP->>UI: 6. Clic en ícono avión en columna 'ENVIAR EECC'
        UI->>TDP: 7. Despliega modal de confirmación con advertencia de espera
        TDP->>UI: 8. Confirma 'Sí, enviar!'
        UI->>BE: 9. POST /derivarEECC (itemplan, idEmpresaColab)
        BE->>DB: 10. Actualiza asignación y marca log 'DERIVACION A EECC'
        BE-->>UI: 11. Refresca grilla (muestra 'EECC' en columnas de acción para TDP)
    end

    EECC->>UI: 12. Accede a su bandeja y localiza el Itemplan asignado
    EECC->>MOD: 13. Clic en ícono lápiz en columna 'ACCIÓN'
    MOD->>EECC: 14. Despliega modal con Itemplan en rojo, campos MO/MAT y dropzone
    
    EECC->>MOD: 15. Digita Montos MO/MAT y arrastra archivo de sustento
    MOD->>MOD: 16. Valida que el nombre de archivo no contenga tildes ni caracteres especiales
    
    alt Archivo con Caracteres Especiales
        MOD->>EECC: 17. Rechaza subida y notifica error en nombre de archivo
    else Archivo Válido
        EECC->>MOD: 18. Clic en botón 'Guardar'
        MOD->>BE: 19. POST Multipart /guardarCotizacion (montos + file)
        BE->>DB: 20. Almacena cotización y evidencia técnica
        BE-->>UI: 21. Actualiza fila: SITUACIÓN 'CON EVIDENCIA' y activa botón 'ENVIAR'
    end

    EECC->>UI: 22. Clic en botón avión en columna 'ENVIAR'
    UI->>BE: 23. POST /enviarValidacionCotizacion (itemplan)
    BE->>DB: 24. Registra evento 'ENVIO DE COTIZACION' en historial y despacha a validación
    BE-->>UI: 25. Cotización sale de la bandeja de registro hacia validación

    opt Consulta de Historial
        TDP->>HIS: 26. Clic en ícono 'i' en columna 'HISTORIAL'
        HIS->>BE: 27. GET /getHistorialCotizacion (itemplan)
        BE->>DB: 28. Consulta traza cronológica
        DB-->>BE: 29. Retorna eventos (FECHA, USUARIO, ACCIÓN, COMENTARIO)
        BE-->>HIS: 30. Renderiza tabla de auditoría
    end
```

---

## 4. Casuísticas de Flujo y Reglas de Negocio Específicas

### 4.1 Casuísticas de Asignación y Derivación por Subproyecto (`RN-COT-02`)

La disponibilidad de las acciones en la grilla y la responsabilidad de cotización varían según la parametrización del subproyecto:

#### Casuística 1: Derivación Automática a la EECC (Ej. Proyecto Cableado de Edificios - CV)
- Al originarse el Itemplan desde el Registro Masivo CV u orígenes análogos, el expediente transiciona desatendidamente a la bandeja de la Empresa Colaboradora adjudicada.
- **Vista del Gestor TDP:** Para salvaguardar la autoría de la contrata, las columnas `ENVIAR` y `ACCIÓN` muestran de forma fija el texto descriptivo literal:
  $$\text{EECC}$$
  Esto indica al supervisor de TDP que la obra se encuentra en poder de la contrata para su costeo y armado de expediente.
- **Vista de la EECC:** La contrata visualiza activo el ícono de edición (lápiz en `ACCIÓN`) para ingresar montos y adjuntar su sustento.

#### Casuística 2: Derivación Manual o Cotización Directa por Integratel (TDP)
Aplica a subproyectos que no cuentan con regla de auto-derivación (cuya matriz de parametrización integral se encuentra en proceso de homologación por el negocio):
- El Itemplan nace en la bandeja compartida con las columnas de acción plenamente operativas para el Gestor TDP.
- **Opción A (Cotización Directa por TDP):** El gestor presiona el ícono de lápiz en la columna `ACCIÓN`, digita los montos de Mano de Obra y Materiales, adjunta la evidencia técnica y guarda el expediente sin transferirlo a la contrata.
- **Opción B (Derivación Manual a la Contrata):** El gestor hace clic en el ícono de avión de papel en la columna `ENVIAR EECC`. El sistema despliega un modal bloqueante de confirmación con el siguiente mensaje literal:
  > *"¿Está seguro de enviar la Cotización a la contrata EECC? Recuerde que luego de enviar tendrá que esperar que la contrata cargue la cotización."*  
  > **Botones de Decisión:** `[ Sí, enviar! ]` / `[ Cancel ]`
- Al confirmar (`Sí, enviar!`), el expediente viaja a la bandeja de la contrata seleccionada, las columnas de acción para TDP conmutan al texto `EECC` y se genera el registro correspondiente en la bitácora de auditoría.

---

### 4.2 Modal de Carga de Cotización (`REGISTRAR COTIZACIÓN`)

Al presionar el ícono de edición (lápiz en la columna `ACCIÓN`), se abre la ventana modal interactiva para la formulación económica del expediente:

1. **Encabezado y Datos de Control:**
   - Muestra el identificador del `Itemplan` formateado en color rojo para validación visual inmediata.
   - Despliega metadatos de solo lectura: Subproyecto, Empresa Colaboradora y Zonal.

2. **Modalidades de Imputación de Montos (`MONTO MO` y `MONTO MAT`) (`RN-COT-03`):**
   - **Modalidad A (Ingreso Numérico Manual):** Para subproyectos regulares, los campos de texto permiten al usuario digitar de forma directa los valores numéricos decimales correspondientes a Mano de Obra y Materiales.
   - **Modalidad B (Consolidación Automática por Partidas PO - Pendiente de Definición):** Para subproyectos específicos de alta complejidad (ej. Cableado de Edificios), los campos de monto se presentan bloqueados (solo lectura), calculándose automáticamente a partir de la sumatoria consolidada de las partidas técnicas cargadas previamente en la Orden de Pedido de Mano de Obra (`PO MO`) y Materiales (`PO MAT`).

3. **Carga de Evidencia Técnica (`Drop files here to upload`):**
   - Zona interactiva (*drag and drop*) que permite adjuntar el archivo de respaldo técnico (expediente en formato `.pdf`, `.zip`, `.rar` o `.xlsx`).

4. **Regla Bloqueante de Validación de Nombre de Archivo (`RN-COT-04`):**
   - El modal despliega la instrucción obligatoria:
     > *"Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales"*
   - **Validación Estricta:** Si el archivo seleccionado contiene tildes (`á, é, í, ó, ú`), eñes (`ñ, Ñ`), espacios en blanco irregulares o caracteres especiales (`#`, `$`, `%`, `&`, `/`, `\`, `?`, `*`), **el sistema interrumpe el guardado**, no sube el archivo al servidor y rechaza la actualización de la cotización, emitiendo la advertencia de corrección.

5. **Guardado y Transición a `CON EVIDENCIA`:**
   - Al cumplirse la validación de montos y archivo con nombre sanitizado, el usuario presiona el botón `Guardar`.
   - La columna `SITUACIÓN` en la grilla principal conmuta de `SIN EVIDENCIA` a:
     $$\text{CON EVIDENCIA}$$
   - En la columna `ACCIÓN` se incorpora el ícono de descarga directa para auditoría del documento subido.
   - En la columna `ENVIAR` se activa el botón de despacho (ícono de avión de papel).

---

### 4.3 Despacho a Validación de Cotización RED (`RN-COT-05`)

- Estando el registro en situación `CON EVIDENCIA` y con montos válidos mayores a cero, la Empresa Colaboradora presiona el botón de avión de papel en la columna `ENVIAR`.
- El sistema solicita confirmación del envío. Al confirmar:
  1. Se actualiza el estado de tramitación de la cotización.
  2. El expediente **sale automáticamente de la bandeja de registro** (`/reCoti`).
  3. Ingresa de forma inmediata a la bandeja de **Validación de Cotización RED** (`/validaCoti`), quedando bajo la responsabilidad de revisión del Gestor de Integratel (TDP).
  4. Se inyecta el evento `ENVIO DE COTIZACION` en la bitácora de auditoría.

---

## 5. Trazabilidad e Historial de Acciones

### 5.1 Ciclo de Estados de la Columna `SITUACIÓN`

La columna `SITUACIÓN` refleja la evolución técnica del expediente:

```text
┌─────────────────┐       Carga de Archivo + Montos       ┌─────────────────┐
│  SIN EVIDENCIA  │  ─────────────────────────────────►   │  CON EVIDENCIA  │
└─────────────────┘                                       └─────────────────┘
         ▲                                                         │
         │                Devolución por Gestor TDP                │  Envío a Validación
         │               (Requiere Subsanar Sustento)              ▼
┌─────────────────┐                                       ┌─────────────────┐
│    DEVUELTO     │  ◄─────────────────────────────────   │    EN REVISIÓN  │
└─────────────────┘                                       └─────────────────┘
                                                                   │
                                                          Aprobación TDP
                                                                   ▼
                                                          ┌─────────────────┐
                                                          │    APROBADO     │
                                                          └─────────────────┘
```

- **`SIN EVIDENCIA`:** Estado inicial por defecto de toda obra recién creada. Montos en `0.00`.
- **`CON EVIDENCIA`:** Cuenta con archivo técnico de respaldo adjunto y montos asignados. Habilita el botón de envío.
- **`APROBADO`:** La cotización fue validada y aprobada formalmente por el Gestor de Integratel (TDP), habilitando la generación de la Solicitud de Creación de Orden de Compra (OC).
- **`DEVUELTO`:** La cotización fue observada o rechazada por el Gestor TDP en la bandeja de validación, retornando a la bandeja de registro para que la EECC subsane los montos o la ingeniería.

### 5.2 Estructura y Eventos del Modal `Historial de acciones`

Al presionar el ícono de información (`i`) en la columna `HISTORIAL`, se despliega una ventana modal con la bitácora cronológica inmutable de la cotización:

| Columna del Modal | Tipo de Dato | Descripción del Contenido |
| :--- | :--- | :--- |
| `FECHA` | Timestamp | Marca temporal del servidor en formato estandarizado `YYYY-MM-DD HH:MM:SS`. |
| `USUARIO` | Texto | Código y nombre del usuario que ejecutó la acción (Gestor TDP o Contrata). |
| `ACCIÓN` | Texto | Tipología del evento registrado en la plataforma. |
| `COMENTARIO` | Texto | Detalle descriptivo o motivo registrado por el operador. |

#### Eventos Clave Tipificados en la Bitácora:
1. **`ENVIO DE COTIZACION`:**
   - Disparado por: Empresa Colaboradora al hacer clic en `ENVIAR`.
   - Comentario estándar: *"Se envía la cotización para revisión"*.
2. **`APROBACION DE COTIZACION`:**
   - Disparado por: Gestor de Integratel (TDP) en la bandeja de validación.
   - Comentario estándar: *"Aprobado"*.
3. **`DEVOLUCION DE COTIZACION`:**
   - Disparado por: Gestor de Integratel (TDP) al rechazar una propuesta.
   - Comentario: Texto obligatorio ingresado por el gestor explicando la causal técnica o económica del rechazo (ej. *"Metrado de fibra excede el diseño preliminar"* o *"Partidas de canalización no corresponden al baremo"*).

---

## 6. Reglas de Negocio Vinculadas

### `RN-COT-01`: Estado Inicial y Valores por Defecto en Bandeja de Cotización
- **Descripción:** Todo Itemplan que ingrese al módulo de Registro de Cotización RED nace de forma obligatoria con los campos `MONTO MO`, `MONTO MAT` y `TOTAL` fijados en `0.00`, el `ESTADO PLAN` en `Pre Registro` y la columna `SITUACIÓN` en el valor inicial `SIN EVIDENCIA`.
- **Tipo:** Regla de Inicialización / Integridad de Datos.
- **Mensaje:** `MSG-COT-001`.

### `RN-COT-02`: Casuísticas de Asignación y Derivación por Subproyecto
- **Descripción:** La potestad de tramitación del expediente se rige por la modalidad configurada en el subproyecto:
  1. *Subproyectos con Auto-derivación (CV / Cableado de Edificios):* El expediente se adjudica automáticamente a la EECC; el Gestor TDP ve la etiqueta `EECC` en las columnas de acción.
  2. *Subproyectos con Derivación Manual / Directa:* El Gestor TDP puede formular directamente la cotización o derivarla a la contrata mediante la acción `ENVIAR EECC`, exigiendo la confirmación explícita del modal de advertencia antes de ejecutar el cambio de asignación.
- **Tipo:** Gobernanza de Flujo / Enrutamiento Operativo.
- **Mensaje:** `MSG-COT-002`.

### `RN-COT-03`: Modalidades de Imputación Económica de Cotización
- **Descripción:** La carga de valores económicos en el modal `REGISTRAR COTIZACIÓN` opera bajo dos esquemas según el subproyecto:
  - *Ingreso Manual:* Digitación libre de valores numéricos decimales en los campos `MONTO MO` y `MONTO MAT`.
  - *Cálculo por Partidas PO:* Bloqueo de campos de texto y consolidación automática a partir de las partidas baremadas registradas previamente en las órdenes de pedido asociadas al Itemplan.
- **Tipo:** Control Financiero / Cálculo de Preciario.
- **Mensaje:** `MSG-COT-003`.

### `RN-COT-04`: Validación Bloqueante de Caracteres Especiales y Tildes en Evidencias
- **Descripción:** Al adjuntar el archivo de sustento en el modal de cotización, el sistema aplica una validación estricta sobre la cadena de texto del nombre de archivo. Si el nombre contiene tildes, caracteres no ASCII, eñes o símbolos especiales, el sistema deniega la subida, cancela la persistencia y emite la advertencia correspondiente. El archivo debe nombrarse exclusivamente con caracteres alfanuméricos simples, guiones y guiones bajos (`[a-zA-Z0-9_-]`).
- **Tipo:** Integridad de Almacenamiento / Poka-Yoke Técnico.
- **Mensaje:** `MSG-COT-004` (*"El nombre del archivo contiene caracteres especiales o tildes no permitidos"*).

### `RN-COT-05`: Despacho Mandatorio a Bandeja de Validación de Cotización RED
- **Descripción:** La activación de la acción `ENVIAR` exige que el Itemplan se encuentre en situación `CON EVIDENCIA` y presente montos totales mayores a cero (`TOTAL > 0.00`). La confirmación del despacho retira el expediente de la bandeja de registro (`/reCoti`) y lo transiciona a la bandeja de validación (`/validaCoti`), registrando de forma inmutable el evento `ENVIO DE COTIZACION` en el historial.
- **Tipo:** Compuerta Transaccional / Máquina de Estados.
- **Mensaje:** `MSG-COT-005`.

### `RN-GLO-001`: Control de Acceso RBAC y Permiso 114
- **Descripción:** El acceso al controlador y vistas del módulo exige la presencia activa del Permiso DB `114` (`REGISTRO DE COTIZACION RED`, subordinado al Permiso Padre `224` - Módulo Paquetizado `2`).
- **Tipo:** Seguridad y Autorización.
- **Mensaje:** `MSG-GLO-001`.

### `RN-GLO-002`: Autenticación y Token JWT
- **Descripción:** Toda invocación asíncrona debe portar el token JWT válido del usuario o sesión activa en Plan Obra 2.0.
- **Tipo:** Autenticación.
- **Mensaje:** `MSG-GLO-002`.

### `RN-FIJ-001`: Validación de Ítem Plan y Estado Operativo
- **Descripción:** El Itemplan debe encontrarse en estado inicial `PRE-REGISTRO` para admitir la formulación y registro de cotizaciones.
- **Tipo:** Ciclo de Vida del Itemplan.
- **Mensaje:** `MSG-FIJ-001`.

### `RN-FIJ-002`: Aprobación Obligatoria de Cotización por Integratel
- **Descripción:** Ningún Itemplan puede avanzar a la emisión de Solicitud de Creación de OC en SAP si su cotización no ha completado el circuito de validación y aprobación por parte de Integratel TDP (`RN-FIJ-002`).
- **Tipo:** Control Financiero / Bloqueante.
- **Mensaje:** `MSG-FIJ-002`.

---

## 7. Integración Asíncrona y Sistemas Externos

- **Servicio de Almacenamiento de Evidencias:** Los documentos de sustento validados se persisten en el directorio de evidencias del servidor (`/uploads/evidencias/[itemplan]/`), registrando el enlace relativo en la tabla `evidencias_cotizacion`.
- **Sincronización con FastData / Kafka (Arquitectura Target):** Al despachar la cotización mediante el botón `ENVIAR`, se emite el evento `fija.cotizacion.submitted.v1` conteniendo el Itemplan, los montos cotizados (MO y MAT), la contrata ejecutante y la URI del expediente documental para consumo de la célula de validación TDP y sistemas analíticos.

---

## 8. Especificación Transaccional, Consultas SQL y Entidades de Base de Datos

### 8.1 Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas / Consultadas | Descripción del Impacto |
| :--- | :---: | :--- | :--- |
| `planobra` | `UPDATE` | `monto_mo`, `monto_mat`, `idEstadoPlan`, `situacion_cotizacion` | Actualización de montos y bandera de situación (`SIN EVIDENCIA` / `CON EVIDENCIA`). |
| `cotizacion_analisis` | `INSERT / UPDATE` | `itemplan`, `monto_mo`, `monto_mat`, `fecha_registro`, `idUsuario` | Registro maestro de la propuesta económica de cotización. |
| `evidencias_cotizacion` | `INSERT` | `itemplan`, `nombre_archivo`, `ruta_archivo`, `fecha_registro`, `idUsuario` | Repositorio de trazabilidad del archivo documental de sustento. |
| `log_cotizacion` | `INSERT` | `itemplan`, `fecha_registro`, `idUsuario`, `accion`, `comentario` | Bitácora inmutable de eventos consultada en el modal de Historial. |
| `subproyecto` | `SELECT` | `idSubProyecto`, `flg_auto_eecc`, `flg_tipo_costeo` | Parametrización de auto-derivación y modalidad de cálculo. |

### 8.2 Consultas SQL Clave y Bitácora de Historial

```sql
-- 1. Consulta de Bandeja Principal con Filtros Dinámicos (/reCoti)
SELECT 
    po.itemplan,
    COALESCE(ca.monto_mo, 0.00) AS monto_mo,
    COALESCE(ca.monto_mat, 0.00) AS monto_mat,
    (COALESCE(ca.monto_mo, 0.00) + COALESCE(ca.monto_mat, 0.00)) AS total,
    p.proyectoDesc AS proyecto,
    sp.subProyectoDesc AS sub_proyecto,
    ec.empresaColabDesc AS eecc,
    c.jefatura,
    c.region,
    ep.estadoPlanDesc AS estado_plan,
    po.fecha_registro AS fecha_creacion,
    CASE 
        WHEN ec_ev.idEvidencia IS NOT NULL THEN 'CON EVIDENCIA'
        WHEN ca.idEstadoCotizacion = 3 THEN 'DEVUELTO'
        WHEN ca.idEstadoCotizacion = 2 THEN 'APROBADO'
        ELSE 'SIN EVIDENCIA'
    END AS situacion
FROM planobra po
INNER JOIN subproyecto sp ON sp.idSubProyecto = po.idSubProyecto
INNER JOIN proyecto p ON p.idProyecto = sp.idProyecto
INNER JOIN empresacolab ec ON ec.idEmpresaColab = po.idEmpresaColab
INNER JOIN central c ON c.idCentral = po.idCentral
INNER JOIN estadoplan ep ON ep.idEstadoPlan = po.idEstadoPlan
LEFT JOIN cotizacion_analisis ca ON ca.itemplan = po.itemplan
LEFT JOIN evidencias_cotizacion ec_ev ON ec_ev.itemplan = po.itemplan
WHERE po.idEstadoPlan = 1 -- PRE-REGISTRO
  AND (:itemplanFilter IS NULL OR po.itemplan = :itemplanFilter)
  AND (:idEmpresaColabFilter IS NULL OR po.idEmpresaColab = :idEmpresaColabFilter)
  AND (:idProyectoFilter IS NULL OR p.idProyecto = :idProyectoFilter)
  AND (:idSubProyectoFilter IS NULL OR sp.idSubProyecto = :idSubProyectoFilter);

-- 2. Guardado de Cotización y Evidencia Sanitizada
INSERT INTO cotizacion_analisis (
    itemplan,
    monto_mo,
    monto_mat,
    fecha_registro,
    idUsuario,
    idEstadoCotizacion
) VALUES (
    :itemplan,
    :montoMo,
    :montoMat,
    NOW(),
    :idUsuarioSesion,
    1 -- En Formulación / Con Evidencia
) ON DUPLICATE KEY UPDATE
    monto_mo = VALUES(monto_mo),
    monto_mat = VALUES(monto_mat),
    fecha_registro = NOW(),
    idUsuario = VALUES(idUsuario);

-- 3. Inserción de Evento en Bitácora de Historial de Acciones
INSERT INTO log_cotizacion (
    itemplan,
    fecha_registro,
    idUsuario,
    accion,
    comentario
) VALUES (
    :itemplan,
    NOW(),
    :idUsuarioSesion,
    :tipoAccion, -- 'ENVIO DE COTIZACION', 'APROBACION DE COTIZACION', 'DEVOLUCION DE COTIZACION'
    :comentarioSustento
);
```

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar la correspondencia físico-lógica con el sistema legacy PlanObra 2.0 (AS-IS), garantizando que los equipos de ingeniería y arquitectura target dispongan de los identificadores exactos extraídos del código fuente de producción.

- **Ruta HTTP Real:** `http://po.localhost/obra2.0/reCoti` (Método: `getRegistrarCotizacion`)
- **ID Permiso DB:** `114` (`REGISTRO DE COTIZACION RED`, Padre ID: `224`, Módulo Paquetizado: `2`)
- **Controlador Backend:** `C_registrar_cotizacion.php` (`application/controllers/cf_cotizacion/`)
- **Vista Física UI:** `v_registrar_cotizacion.php` (`application/views/vf_cotizacion/`)
- **Modelo SQL Backend:** `m_registrar_cotizacion.php` (`application/models/mf_cotizacion/`)
- **Mapeo de Métodos y Funciones del Controlador Legacy:**
  * `getRegistrarCotizacion()`: Carga la vista principal evaluando el perfil y renderizando filtros superiores y grilla DataTables.
  * `makeHTMLTablaEvidencias()`: Renderiza el componente de carga y visualización de archivos adjuntos.
  * `enviarCotizacion()`: Procesa la transición de despacho hacia la bandeja de validación.
  * `enviarEECC()`: Procesa la transferencia manual de la cotización a la contrata con registro de auditoría.
  * `getHistorialCotizacion()`: Recupera la traza de eventos para poblar el modal de Historial.
- **Componentes Javascript del Cliente:**
  * Inicialización DataTables sobre `#data-table` con ordenamiento por fecha y paginación de 15 filas.
  * Modal SweetAlert / Bootstrap Modal para la confirmación de `ENVIAR EECC` (*"¿Está seguro de enviar la Cotización a la contrata EECC?"*).
  * Dropzone JS configurado con evento `accept` para validar regex `^[a-zA-Z0-9._-]+$` y bloquear archivos con caracteres especiales.