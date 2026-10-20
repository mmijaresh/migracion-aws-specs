---
flow_id: FLUJO-FIJ-MANT-PROYECTOS
name: "Flujo Oficial de Gestión y Mantenimiento de Proyectos Fija"
domain: fija
subdomain: mantenimiento
application: "Plan Obra 2.0 / HubLean"
version: 2.0.0
status: APROBADO
participants:
  - Gestor Integratel / Administrador de Red Fija
  - Planificador de Red Fija
  - HubLean Core / Sistema Orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-023
  - RN-FIJ-030
  - RN-FIJ-031
child_stories:
  - "HU-FIJ-007"
  - "HU-FIJ-008"
---

# Flujo Oficial de Gestión y Mantenimiento de Proyectos Fija

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-PROYECTOS`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-007`, `HU-FIJ-008`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-023, RN-FIJ-030, RN-FIJ-031`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Gobernar la creación, edición, parametrización estructural y consulta del catálogo maestro de **Proyectos**, entidad raíz de la jerarquía organizativa y presupuestal tanto para el dominio de **Red Fija (Entorno 2.0)** como de **+Despliegue (Entorno 2.1)**. 

El módulo permite definir la tipología de red (`Tipo Central`), la clasificación técnica (`Tipo Label`), la adscripción institucional a nivel de gerencia responsable y el estado de vigencia operativa, garantizando la consistencia relacional con los subproyectos hijos y las obras asociadas.

### 1.2 Contexto Operativo y Navegación
El acceso al mantenedor de proyectos se realiza desde la consola principal de Subproyectos mediante el botón de acción **`MANT. PROYECTO`**, el cual aplica una **regla crítica de redirección contextual dependiente de la pestaña activa**:
* **Si el usuario se encuentra en el tab `FIJA`:** El botón `MANT. PROYECTO` lo redirige automáticamente a la pantalla **PROYECTOS 2.0** (`MANTENIMIENTO PROYECTO - SUBPROYECTO` de Red Fija).
* **Si el usuario se encuentra en el tab `+DESPLIEGUE` (etiquetado como `MOVIL`):** El botón `MANT. PROYECTO` lo redirige a la pantalla **PROYECTOS 2.1** (+Despliegue / Transporte y Móvil).

### 1.3 Estructura de la Vista "MANTENIMIENTO PROYECTO - SUBPROYECTO"
La vista centralizada de proyectos cuenta con 4 sub-pestañas superiores de navegación:
1. **`PROYECTO`:** Catálogo y mantenimiento de proyectos padres (foco de este flujo).
2. **`MANT SUBPROYECTO`:** Gestión y configuración de subproyectos hijos.
3. **`ACTIVIDAD POR SUBPROYECTO`:** Matriz de partidas y baremos vinculados por subproyecto.
4. **`FIRMA EECC`:** Parametrización de firmas de contratas y circuitos de aprobación digital.

---

## 2. Diagramas de Proceso (Mermaid Nativo Poka-Yoke)

### 2.1 Diagrama de Flujo Operativo y de Navegación (Flowchart TD)

```mermaid
flowchart TD
    subgraph sub_acceso ["1. Origen y Redirección Contextual"]
        st_start(["🟢 Inicio: Consola de Subproyectos"]) --> gw_tab_dominio{"❓ ¿Pestaña de Dominio Activa?"}
        gw_tab_dominio -->|"Tab FIJA"| btn_mant_fija["🖱️ Clic en 'MANT. PROYECTO'"]
        gw_tab_dominio -->|"Tab +DESPLIEGUE (MOVIL)"| btn_mant_desp["🖱️ Clic en 'MANT. PROYECTO'"]
        
        btn_mant_fija --> act_redir_20["🔀 Redirección a PROYECTOS 2.0 (Fija)"]
        btn_mant_desp --> act_redir_21["🔀 Redirección a PROYECTOS 2.1 (+Despliegue)"]
    end

    subgraph sub_vista_proy ["2. Vista 'MANTENIMIENTO PROYECTO - SUBPROYECTO'"]
        act_redir_20 & act_redir_21 --> act_load_view["📋 Carga de Consola con 4 Sub-Pestañas:<br>PROYECTO, MANT SUBPROYECTO, ACTIVIDAD POR SUBPROYECTO, FIRMA EECC"]
        act_load_view --> act_tab_proy["📁 Seleccionar Pestaña 'PROYECTO'"]
        act_tab_proy --> act_render_tbl["📊 Renderizar Tabla de Proyectos (15 Filas/página)<br>Columnas: PROYECTO, TIPO CENTRAL, TIPO LABEL, GERENCIA, ESTADO, ACCIÓN"]
        act_render_tbl --> act_choice{"❓ Acción a Realizar"}
    end

    subgraph sub_creacion ["3. Creación de Proyecto (Modal + NUEVO PROYECTO)"]
        act_choice -->|"Clic '+ NUEVO PROYECTO'"| act_open_modal["🪟 Desplegar Modal 'NUEVO PROYECTO'"]
        act_open_modal --> inp_form["📝 Ingreso de Campos Obligatorios:<br>• DESCRIPCION: Texto libre (ej. 'PROYECTO PRUEBAS')<br>• TIPO CENTRAL: MDF / NODO / EBC<br>• TIPO LABEL: Troba / Central<br>• GERENCIA: Catálogo Oficial de 5 Gerencias"]
        inp_form --> btn_save["💾 Clic en 'Save changes'"]
        inp_form --> btn_close["❌ Clic en 'Close' (Cancelar)"]
        
        btn_save --> val_duplicidad{"❓ ¿Nombre Único y Válido?<br>(RN-FIJ-030)"}
        val_duplicidad -->|"Duplicado"| err_dup["⚠️ Alerta MSG-FIJ-030: Nombre de proyecto ya existe"]
        val_duplicidad -->|"Conforme"| act_persist["💾 Persistir en BD y Actualizar Grilla"]
        err_dup --> inp_form
    end

    subgraph sub_acciones_fila ["4. Acciones por Fila"]
        act_choice -->|"Ícono Lápiz"| act_editar_proy["✏️ Abrir Modal 'EDITAR PROYECTO'<br>(Modificar Descripción, Central, Label, Gerencia o Estado)"]
        act_choice -->|"Ícono 'P'"| act_inspect_sub["🔍 Inspección de Subproyectos Asociados<br>(Listado de Subproyectos hijos y cupos por fase RN-FIJ-023)"]
        act_editar_proy --> act_persist
    end

    btn_close --> act_render_tbl
    act_persist --> act_render_tbl
    act_inspect_sub --> st_end(["🔴 Fin: Operación de Proyectos Finalizada"])
```

### 2.2 Diagrama de Secuencia E2E (SequenceDiagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / Planificador
    participant UI as Consola Mantenimiento Proyecto
    participant GATEWAY as API Gateway (OAuth2 / Scopes)
    participant CORE as HubLean Core (Spring Boot 3)
    participant DB as Base de Datos Aurora PostgreSQL

    Gestor->>UI: 1. Presiona botón "MANT. PROYECTO" desde Subproyectos
    UI->>GATEWAY: 2. GET /api/v1/proyectos (Bearer JWT, contexto dominio 2.0/2.1)
    GATEWAY->>GATEWAY: 3. Valida sesión y scope 'fija:core:manage' (RN-GLO-002)
    GATEWAY->>CORE: 4. Petición autenticada
    CORE->>DB: 5. SELECT proyectos, tipos_central, tipos_label, gerencias
    DB-->>CORE: 6. Datasets de proyectos activos e inactivos
    CORE-->>UI: 7. DTO paginado a 15 registros
    UI-->>Gestor: 8. Renderiza vista con 4 sub-pestañas y grilla de Proyectos

    opt Creación de Proyecto (+ NUEVO PROYECTO)
        Gestor->>UI: 9. Clic en "+ NUEVO PROYECTO" y completa formulario
        Gestor->>UI: 10. Clic en "Save changes"
        UI->>CORE: 11. POST /api/v1/proyectos (Payload JSON)
        CORE->>CORE: 12. Valida unicidad (RN-FIJ-030) y asignaciones (RN-FIJ-031)
        CORE->>DB: 13. INSERT INTO proyecto (...)
        CORE->>DB: 14. Registro en log de auditoría delta (RN-GLO-001)
        CORE-->>UI: 15. 201 Created (MSG-FIJ-031: Guardado exitoso)
        UI-->>Gestor: 16. Cierra modal y actualiza tabla de proyectos
    end

    opt Inspección de Subproyectos (Ícono P)
        Gestor->>UI: 17. Clic en ícono "P" de una fila de proyecto
        UI->>CORE: 18. GET /api/v1/proyectos/{id}/subproyectos-fase
        CORE->>DB: 19. SELECT subproyectos y cupos planificados/registrados por fase
        DB-->>CORE: 20. Registros de fases
        CORE-->>UI: 21. Despliega modal informativo de subproyectos y cupos (RN-FIJ-023)
        UI-->>Gestor: 22. Visualización de balance de cupos por fase anual
    end
```

---

## 3. Desglose Operacional y Componentes de Pantalla

### 3.1 Estructura de Navegación de la Vista
La pantalla **"MANTENIMIENTO PROYECTO - SUBPROYECTO"** organiza la administración en 4 pestañas:
* **`PROYECTO`:** Administración del catálogo maestro de proyectos.
* **`MANT SUBPROYECTO`:** Configuración integral de parámetros de subproyectos hijos.
* **`ACTIVIDAD POR SUBPROYECTO`:** Configuración de partidas de baremo (MO y MAT).
* **`FIRMA EECC`:** Asignación de firmantes y circuitos de firma digital.

### 3.2 Tabla Principal de Proyectos (Pestaña `PROYECTO`)
* **Paginación:** Selector de cantidad de registros con **15 filas por página por defecto**.
* **Buscador General:** Entrada reactiva `Buscar registros...` para filtrado en tiempo real.
* **Estructura de Columnas:**
  1. **`PROYECTO`:** Nombre o denominación del proyecto (ej. `ANILLOS`, `CRECIMIENTO VERTICAL`, `OBRA PUBLICA`).
  2. **`TIPO CENTRAL`:** Tipología de infraestructura central asignada (ej. `MDF`, `NODO`, `EBC`).
  3. **`TIPO LABEL`:** Clasificación de etiquetado de red (`Central` o `Troba`).
  4. **`GERENCIA`:** Razón social institucional de la gerencia responsable.
  5. **`ESTADO`:** Badge de condición operativa (`ACTIVO` / `INACTIVO`).
  6. **`ACCIÓN`:** Controles operacionales por fila:
     - **Ícono Lápiz (`Editar`):** Despliega el modal de edición con los datos precargados para modificar descripción, central, label, gerencia o conmutar estado.
     - **Ícono `P` (`Inspección de Subproyectos`):** Despliega la ventana modal que desglosa los subproyectos hijos vinculados y el balance de cupos por fase anual (`RN-FIJ-023`).

---

### 3.3 Modal "+ NUEVO PROYECTO" (`#modalNuevoProyecto`)

Desplegado al pulsar el botón **`+ NUEVO PROYECTO`** en la cabecera de la grilla:

| Campo en Pantalla | Selector / Control UI | Tipo de Control | Obligatorio | Catálogo Oficial de Opciones / Regla de Validación |
| :--- | :--- | :--- | :---: | :--- |
| **`DESCRIPCION`** | `#txtDescripcionProyecto` | Cuadro de Texto | **Sí** | Nombre del nuevo proyecto (ej. *"PROYECTO PRUEBAS"*). Validación estricta UTF-8, `trim()` y unicidad en BD (`RN-FIJ-030`). |
| **`TIPO CENTRAL`** | `#cboTipoCentral` | Dropdown Select | **Sí** | Opciones del catálogo:<br>• `MDF`<br>• `NODO`<br>• `EBC` |
| **`TIPO LABEL`** | `#cboTipoLabel` | Dropdown Select | **Sí** | Opciones del catálogo:<br>• `Troba`<br>• `Central` |
| **`GERENCIA`** | `#cboGerencia` | Dropdown Select | **Sí** | **Catálogo Oficial de las 5 Gerencias Responsables:**<br>1. `GERENCIA DE DESPLIEGUE, MODERNIZACIÓN Y REPLIEGUES DE REDES`<br>2. `GERENCIA DE TERRITORIO STC LIMA`<br>3. `GESTION DE CALIDAD DE REDES`<br>4. `GERENCIA DE TERRITORIO STC PROVINCIAS`<br>5. `GERENCIA OPERACIONES Y MANTENIMIENTO PEX` |

#### Acciones del Modal:
* **`Save changes` (`#btnGuardarProyecto`):** Botón primario azul que valida la obligatoriedad de los 4 campos, comprueba que el nombre no se encuentre duplicado y persiste el nuevo proyecto en la base de datos con estado inicial `ACTIVO`.
* **`Close` (`#btnCerrarModalProyecto`):** Botón secundario gris que cierra la ventana emergente descartando cualquier dato ingresado.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código SSOT | Código Técnico | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| **Acceso sin autenticación o sin permisos** | `MSG-GLO-002` | `AUTH-403` | Deniega el acceso a la vista | *"Acceso denegado: no cuenta con privilegios para administrar proyectos."* |
| **Intento de registrar proyecto con nombre duplicado** | `MSG-FIJ-030` | `ERR_DUP_PROJ` | Bloquea el guardado y mantiene el modal abierto | *"El nombre de proyecto ingresado ya existe o no cumple con el formato requerido."* |
| **Omisión de campos obligatorios en el modal** | `MSG-FIJ-002` | `ERR_EMPTY_FIELDS`| Resalta los selectores no completados | *"Debe completar todos los campos obligatorios del proyecto antes de guardar."* |
| **Intento de inactivar proyecto con subproyectos activos** | `MSG-FIJ-030B`| `ERR_PROJ_IN_USE` | Emite alerta preventiva exigiendo confirmación | *"El proyecto posee subproyectos con obras activas. ¿Está seguro de inactivarlo?"* |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

| Código RN | Nombre de la Regla | Descripción y Criterio de Aceptación |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría y Trazabilidad Inmutable** | Toda alta, modificación de atributos o cambio de estado de un proyecto debe registrarse en la bitácora de auditoría con fecha, usuario y detalle delta. |
| **`RN-GLO-002`** | **Control de Acceso RBAC y Token JWT** | La administración de proyectos está restringida a usuarios con rol `GESTOR DE OBRA` o `ADMINISTRADOR HUBLEAN` y scope `fija:core:manage`. |
| **`RN-FIJ-001`** | **Invariante Jerárquica Proyecto ➔ Subproyecto ➔ Itemplan** | Ningún subproyecto u obra puede existir sin un proyecto padre formalmente catalogado y activo. |
| **`RN-FIJ-023`** | **Inspección de Cupos Planificados por Fase** | Al pulsar el ícono `P`, el sistema consolida por cada fase la `Cantidad Planificada` vs. `Cantidad Registrada` de los subproyectos asociados. |
| **`RN-FIJ-030`** | **Validación de Nomenclatura y Unicidad de Proyectos** | El campo `DESCRIPCION` no permite cadenas vacías, se sanitiza en UTF-8 y no debe colisionar con proyectos preexistentes. |
| **`RN-FIJ-031`** | **Parametrización Estructural Obligatoria** | Todo proyecto debe tener obligatoriamente asignado un `Tipo Central` (MDF/NODO/EBC), un `Tipo Label` (Troba/Central) y una de las 5 `Gerencias` oficiales. |

---

## 6. Criterios de Aceptación para Historias de Usuario (INVEST)

```gherkin
# language: es
@HU-FIJ-007 @smoke @happy_path
Escenario: Registro exitoso de un nuevo proyecto desde el modal
  Dado que el Gestor Integratel con scope "fija:core:manage" se encuentra en la pestaña "PROYECTO"
  Cuando presiona el botón "+ NUEVO PROYECTO"
  Y completa el campo "DESCRIPCION" con "PROYECTO FIBRA NORTE"
  Y selecciona el Tipo Central "MDF", el Tipo Label "Central" y la Gerencia "GERENCIA DE TERRITORIO STC LIMA"
  Y hace clic en el botón "Save changes"
  Entonces el sistema valida la no duplicidad del nombre
  Y persiste el nuevo proyecto en estado "ACTIVO"
  Y cierra el modal mostrando el mensaje "MSG-FIJ-031: Proyecto registrado con éxito"
  Y actualiza la grilla de proyectos mostrando el nuevo registro

@HU-FIJ-007 @negative @validation
Escenario: Bloqueo de registro por duplicidad de nombre de proyecto
  Dado que ya existe un proyecto registrado con el nombre "PROYECTO FIBRA NORTE"
  Cuando el usuario intenta crear otro proyecto con la misma descripción "PROYECTO FIBRA NORTE"
  Y presiona "Save changes"
  Entonces el sistema bloquea la persistencia
  Y muestra la alerta oficial "MSG-FIJ-030"
  Y mantiene el modal abierto conservando los datos seleccionados

@HU-FIJ-008 @happy_path @inspect_fases
Escenario: Inspección de subproyectos asociados y cupos por fase mediante ícono P
  Dado que el usuario visualiza la grilla de proyectos
  Cuando hace clic en el ícono "P" de la fila del proyecto "ANILLOS"
  Entonces el sistema consulta los subproyectos hijos vinculados
  Y despliega la ventana modal "Subproyectos por Fase"
  Y presenta la tabla consolidada con las columnas Fase, Cantidad Planificada y Cantidad Registrada
```
