---
flow_id: FLUJO-FIJ-MANT-SUBPROYECTOS
name: "Flujo Oficial de Gestión y Mantenimiento de Subproyectos Fija"
domain: fija
subdomain: mantenimiento
application: "Plan Obra 2.0 / HubLean"
version: 2.0.0
status: APROBADO
participants:
  - Gestor Integratel / Administrador de Red Fija
  - Planificador de Red Fija
  - Empresa Colaboradora (EECC)
  - HubLean Core / Sistema Orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-005
  - RN-GLO-006
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-020
  - RN-FIJ-022
  - RN-FIJ-023
  - RN-FIJ-024
  - RN-FIJ-025
  - RN-FIJ-026
  - RN-FIJ-027
  - RN-FIJ-028
  - RN-FIJ-029
child_stories:
  - "HU-FIJ-001"
  - "HU-FIJ-002"
  - "HU-FIJ-003"
  - "HU-FIJ-004"
  - "HU-FIJ-005"
  - "HU-FIJ-006"
---

# Flujo Oficial de Gestión y Mantenimiento de Subproyectos Fija

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-SUBPROYECTOS`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Cobertura de Historias de Usuario:** `HU-FIJ-001` a `HU-FIJ-006`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-GLO-005, RN-GLO-006, RN-FIJ-001, RN-FIJ-010, RN-FIJ-011, RN-FIJ-020, RN-FIJ-022 a RN-FIJ-029`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Gobernar de extremo a extremo la administración, creación, parametrización técnica de ingeniería, orquestación de banderas robóticas de automatización, control presupuestal de cupos de obra por fase anual y circuito jerárquico de firmas digitales para los **Subproyectos de Red Fija y +Despliegue**.

El módulo centraliza la configuración operativa que condiciona la creación de Itemplans, la exigencia de diseño previo, la asignación de contratas, la gestión de Vales de Reserva (VR), la generación automática de Órdenes de Compra (OC) y la suscripción de Actas de Certificación.

### 1.2 Navegación y Acceso a la Consola
* **Ruta de Acceso:** El usuario inicia sesión en HubLean, ingresa al módulo principal de gestión, selecciona la opción **`SP`** y en el menú lateral izquierdo navega a **`Mantenimiento > SubProyecto`**.
* **Selector de Dominio (Tabs Superiores):** La interfaz presenta dos pestañas principales en la parte superior:
  - **`FIJA`:** Subproyectos pertenecientes a la red de acceso y transporte de Planta Externa / Planta Interna de Red Fija.
  - **`+DESPLIEGUE` (etiquetada como `MOVIL` en la vista):** Subproyectos asociados a despliegue móvil, adecuaciones, transporte celular y proyectos especiales.
* **Filtros de Búsqueda:** Campos de texto para filtrar por **`SUBPROYECTO`** (Nombre del Subproyecto) y **`PROYECTO`**, acompañados del botón de comando azul **`CONSULTAR`**.
* **Botones de Acción Principal:**
  - **`+ NUEVO SUB PROYECTO`:** Abre el modal interactivo de creación de subproyectos en la misma vista.
  - **`MANT. PROYECTO`:** Botón de redirección dinámica hacia el mantenedor de proyectos.
  - ⚠️ **Regla Crítica de Redirección (`MANT. PROYECTO`):**  
    El comportamiento del botón depende estrictamente de la pestaña de dominio que el operador tenga activa:
    * *Si el usuario tiene seleccionado el tab `FIJA`:* Al presionar `MANT. PROYECTO`, el sistema lo redirige a la pantalla **PROYECTOS 2.0** (Red Fija).
    * *Si el usuario tiene seleccionado el tab `+DESPLIEGUE` (`MOVIL`):* Al presionar `MANT. PROYECTO`, el sistema lo redirige a la pantalla **PROYECTOS 2.1** (+Despliegue).

---

## 2. Diagramas de Proceso (Mermaid Nativo Poka-Yoke)

### 2.1 Diagrama de Flujo Operativo y de Navegación (Flowchart TD)

```mermaid
flowchart TD
    subgraph sub_navegacion ["1. Navegación y Filtros (SP > Mantenimiento > SubProyecto)"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento SubProyecto"]) --> act_sel_domain{"❓ Selección de Pestaña de Dominio"}
        act_sel_domain -->|"Tab FIJA"| tab_fija["🏢 Pestaña FIJA (Red Fija 2.0)"]
        act_sel_domain -->|"Tab +DESPLIEGUE (MOVIL)"| tab_desp["🚀 Pestaña +DESPLIEGUE (Móvil 2.1)"]
        
        tab_fija & tab_desp --> act_filtros["🔍 Filtros: SUBPROYECTO y PROYECTO + Botón 'CONSULTAR'"]
        act_filtros --> act_render_grid["📊 Renderizar Tabla de Subproyectos (10 filas/pág, Search, Exportaciones)"]
        
        act_render_grid --> btn_mant_proy{"❓ Clic en 'MANT. PROYECTO'"}
        btn_mant_proy -->|"Tab FIJA Activo"| act_go_proy20["🔀 Redirige a PROYECTOS 2.0"]
        btn_mant_proy -->|"Tab MOVIL Activo"| act_go_proy21["🔀 Redirige a PROYECTOS 2.1"]
    end

    subgraph sub_modal_creacion ["2. Modal 'REGISTRAR SUBPROYECTO' (+ NUEVO SUB PROYECTO)"]
        act_render_grid -->|"Clic '+ NUEVO SUB PROYECTO'"| act_open_modal["🪟 Desplegar Modal 'REGISTRAR SUBPROYECTO'<br>(2 Sub-Pestañas Obligatorias)"]
        
        act_open_modal --> tab1_data["📋 Sub-Pestaña 1: 'Datos del Sub-Proyecto'"]
        tab1_data --> inp_campos["📝 Campos Principales:<br>• Proyecto, Subproyecto, Tipo Planta, Tiempo, Promotor<br>• Capa, Tipo Factor Medición ('OBRA'), Estación"]
        inp_campos --> chk_diseno{"❓ ¿REALIZA DISEÑO? (Checkbox 'NO')"}
        chk_diseno -->|"Marcado (NO)"| act_no_diseno["⚡ Omite fase de diseño (No pasa por Ingeniería)"]
        chk_diseno -->|"Desmarcado"| act_con_diseno["📐 Requiere Diseño: Seleccionar 'TIPO DE COMPLEJIDAD'"]
        
        act_no_diseno & act_con_diseno --> chk_flags["⚙️ 6 Flags de Automatización:<br>1. APROBACIÓN VR AUTOMÁTICA (ROBOT)<br>2. ADJUDICACIÓN AUTOMÁTICA<br>3. PAQUETIZADO?<br>4. OPEX?<br>5. ROBOT OC?<br>6. SIROPE?"]
        
        chk_flags --> tbl_fases["📊 Sección: 'CANTIDAD DE ITEMPLAN POR FASE'<br>Configuración de CANT PLANIFICADA por Fase (ej. 2025, 2026)<br>(Tope máximo de Itemplans RN-FIJ-023)"]
        
        tbl_fases --> tab2_firmas["📋 Sub-Pestaña 2: 'Firmas del Sub-Proyecto'"]
        tab2_firmas --> chk_eecc{"❓ Checkbox 'Permite firma de jefe EECC'"}
        chk_eecc -->|"Desmarcado"| act_skip_eecc["⚡ Omite firma de Jefe EECC en Circuito Digital (RN-FIJ-024)"]
        chk_eecc -->|"Marcado (Default)"| act_req_eecc["✍️ Circuito exige firma obligatoria de Contrata EECC"]
        
        act_skip_eecc & act_req_eecc --> tbl_firmas["👥 Tabla 'FIRMA DIGITAL':<br>Asignación por Rol: GERENTE, JEFE, SUPERVISOR"]
    end

    subgraph sub_guardado ["3. Persistencia y Cierre"]
        tbl_firmas --> btn_guardar["💾 Clic en Botón 'Aceptar'"]
        tbl_firmas --> btn_cerrar["❌ Clic en Botón 'Cerrar' (Descartar)"]
        
        btn_guardar --> val_validaciones{"❓ Validaciones de Integridad"}
        val_validaciones -->|"Conforme"| act_persist_sub["💾 Persistir Subproyecto, Fases, Automatizaciones y Firmas"]
        act_persist_sub --> act_refresh_grid["🔄 Actualizar Grilla Principal"]
    end

    btn_cerrar --> act_render_grid
    act_refresh_grid --> st_end(["🔴 Fin: Subproyecto Registrado"])
```

### 2.2 Diagrama de Secuencia E2E (SequenceDiagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / Planificador
    participant UI as Consola Subproyectos (Angular 18+)
    participant GATEWAY as API Gateway (OAuth2 / Scopes)
    participant CORE as HubLean Core (Spring Boot 3)
    participant DB as Base de Datos Aurora PostgreSQL

    %% 1. Carga Inicial
    Gestor->>UI: 1. Navega a SP > Mantenimiento > SubProyecto (Tab FIJA)
    UI->>GATEWAY: 2. GET /api/v1/subproyectos?dominio=FIJA (Bearer JWT)
    GATEWAY->>CORE: 3. Valida permisos RBAC y sesión (RN-GLO-002)
    CORE->>DB: 4. SELECT subproyectos con métricas de tiempo, capa y paquetizado
    DB-->>CORE: 5. Retorna listado de subproyectos
    CORE-->>UI: 6. Dataset paginado a 10 registros
    UI-->>Gestor: 7. Renderiza tabla con buscador y exportaciones

    %% 2. Redirección Crítica a Mantenimiento Proyecto
    opt Redirección Contextual a MANT. PROYECTO
        Gestor->>UI: 8. Clic en "MANT. PROYECTO"
        alt Pestaña Activa = FIJA
            UI-->>Gestor: 9a. Redirige a ruta PROYECTOS 2.0 (Fija)
        else Pestaña Activa = +DESPLIEGUE (MOVIL)
            UI-->>Gestor: 9b. Redirige a ruta PROYECTOS 2.1 (+Despliegue)
        end
    end

    %% 3. Alta de Subproyecto
    opt Creación de Subproyecto (+ NUEVO SUB PROYECTO)
        Gestor->>UI: 10. Clic en "+ NUEVO SUB PROYECTO"
        UI-->>Gestor: 11. Despliega modal con Sub-Pestaña 1 (Datos) y Sub-Pestaña 2 (Firmas)
        Gestor->>UI: 12. Completa datos, flags de automatización y cupos por fase
        Gestor->>UI: 13. Completa firmantes y regla de firma EECC en Sub-Pestaña 2
        Gestor->>UI: 14. Presiona botón "Aceptar"
        UI->>CORE: 15. POST /api/v1/subproyectos (Payload JSON)
        CORE->>CORE: 16. Valida integridad de cupos (RN-FIJ-023) y circuitos (RN-FIJ-024)
        CORE->>DB: 17. INSERT transaccional en subproyecto, subproyecto_fase, subproyecto_firma
        CORE->>DB: 18. Inserción inmutable en bitácora delta (RN-FIJ-025)
        CORE-->>UI: 19. 201 Created (MSG-FIJ-021: Subproyecto guardado)
        UI-->>Gestor: 20. Cierra modal y refresca la tabla de subproyectos
    end
```

---

## 3. Desglose Operacional y Componentes de Pantalla

### 3.1 Navegación, Bandeja Principal y Exportaciones (`HU-FIJ-001`)
* **Paginación y Rendimiento:** Grilla DataTable configurada a **10 registros por defecto** con selector dinámico de filas.
* **Barra de Búsqueda Rápida:** Control `Search` para filtrado reactivo instantáneo en cliente.
* **Utilidades de Exportación (`RN-GLO-006`):** Barra superior de herramientas con opciones:
  - `Visibilidad de Columna` (muestra u oculta columnas según la necesidad del operador).
  - `PDF`, `Excel (.xlsx)`, `CSV`, `Copiar` (portapapeles) e `Imprimir`.
* **Estructura Oficial de Columnas (8 Columnas):**
  1. **`NRO`:** Correlativo secuencial de fila.
  2. **`PROYECTO`:** Nombre del proyecto padre asociado.
  3. **`SUBPROYECTO`:** Denominación oficial del subproyecto.
  4. **`TIPO PLANTA`:** Clasificación técnica de la red (ej. `PLANTA EXTERNA`, `PLANTA INTERNA`).
  5. **`PAQUETIZADO`:** Modalidad contractual (ej. `NO PAQUETIZADO`, `PAQUETIZADO`).
  6. **`TIEMPO`:** Plazo estándar de ejecución (ej. `60 days`, `30 days`).
  7. **`CAPA`:** Capa de red a la que aplica (ej. `PLANTA EXTERNA`, `MOVIL`).
  8. **`GERENCIA`:** Razón social institucional de la gerencia responsable.

---

### 3.2 Modal "REGISTRAR SUBPROYECTO" (`+ NUEVO SUB PROYECTO`)

El formulario modal se organiza en **dos sub-pestañas obligatorias**:

#### 3.2.1 Sub-Pestaña 1: "Datos del Sub-Proyecto"
Contiene la configuración técnica, paramétrica, de automatización y de cupos:

| Control / Campo | Tipo de Control | Obligatorio | Regla de Negocio / Catálogo Operativo |
| :--- | :--- | :---: | :--- |
| **`PROYECTO`** | Dropdown Select | **Sí** | Lista desplegable para asociar el proyecto padre activo. |
| **`SUBPROYECTO`** | Input Text | **Sí** | Campo de texto para ingresar el nombre oficial del subproyecto. |
| **`TIPO PLANTA`** | Dropdown Select | **Sí** | Opciones: Planta Externa, Planta Interna, etc. |
| **`TIEMPO`** | Dropdown Select | **Sí** | Plazo SLA de ejecución (30, 60, 90 días, etc.). |
| **`PROMOTOR`** | Dropdown Select | **Sí** | Selección del promotor de inversión responsable. |
| **`REALIZA DISEÑO?`** | Checkbox (`NO`) | No | **Regla Crítica:** Se debe marcar esta casilla únicamente si el subproyecto **NO** requiere pasar por la etapa de diseño de ingeniería. |
| **`TIPO DE COMPLEJIDAD`** | Dropdown Select | Condicional | **Regla de Negocio (`RN-FIJ-028`):** Su selección depende directamente del tipo de diseño que ejecuten. Condiciona la inyección de partidas de baremo. |
| **`CAPA`** | Dropdown Select | **Sí** | Capa tecnológica: `PLANTA EXTERNA`, `MOVIL`, etc. |
| **`TIPO FACTOR DE MEDICIÓN`**| Dropdown Select | **Sí** | **Regla Operativa:** Se debe seleccionar y marcar obligatoriamente la opción **`"OBRA"`**. |
| **`ESTACIÓN`** | Multi-Select / Catálogo | **Sí** | Selección de las estaciones técnicas aplicables al subproyecto. |

##### Checkboxes de Automatización y Reglas de Negocio (Flags Operativos `RN-FIJ-026`):
1. **`APROBACIÓN VR AUTOMÁTICA`:** Marcar si el flujo de aprobación de Vales de Reserva lo atiende el **ROBOT**.
2. **`ADJUDICACIÓN AUTOMÁTICA`:** Habilita la adjudicación desatendida y automática de contratas al registrar la obra.
3. **`PAQUETIZADO?`:** Define si las obras del subproyecto se liquidan bajo modelo paquetizado.
4. **`OPEX?`:** Marcar si el financiamiento presupuestal del subproyecto corresponde a gasto operativo (`OPEX`).
5. **`ROBOT OC?`:** Marcar si la generación de la Orden de Compra en SAP ERP la atiende el **ROBOT**.
6. **`SIROPE?`:** Marcar si el subproyecto utiliza integración y validación óptica con el sistema **SIROPE** (`RN-FIJ-029`).

##### Sección "CANTIDAD DE ITEMPLAN POR FASE" (`RN-FIJ-023`):
Tabla inferior que controla y restringe el cupo presupuestal de obras:
* **Estructura de Columnas:**
  - `FASE`: Año de gestión presupuestal (ej. `2025`, `2026`).
  - `CANT PLANIFICADA`: Valor numérico editable que establece el **tope máximo de registros (Itemplans)** que el sistema permitirá crear para esa fase.
  - `CANT REGISTRADA`: Contador dinámico de obras activas creadas en dicha fase (inicia en 0).
  - `ACCIÓN`: Botón con ícono de lápiz para editar la cantidad planificada.
* **Bloqueo Preventivo:** Si `CANT REGISTRADA >= CANT PLANIFICADA`, el sistema bloquea automáticamente la creación de nuevas obras para dicho subproyecto en la fase evaluada.

---

#### 3.2.2 Sub-Pestaña 2: "Firmas del Sub-Proyecto"
Gobierna la jerarquía digital de suscripción de actas de certificación técnica:

* **Control de Flujo de Firma Contratista (`RN-FIJ-024`):**
  - Checkbox **`Permite firma de jefe EECC`** (marcado por defecto, con ícono informativo).
  - ⚠️ **Regla de Negocio Crítica:** Si **NO** se marca esta casilla, el circuito de firmas digitales **omitirá (saltará) el paso de firma del Jefe de la Empresa Colaboradora (EECC)** durante las aprobaciones, iniciando la cadena directamente en la Supervisión.
* **Tabla `FIRMA DIGITAL`:**
  - Asigna los usuarios habilitados para suscribir las actas según el orden jerárquico (`RN-GLO-005`):
    * **`GERENTE`:** Selector desplegable (`Seleccionar Usuario`).
    * **`JEFE`:** Selector desplegable (`Seleccionar Usuario`).
    * **`SUPERVISOR`:** Selector desplegable (`Seleccionar Usuario`).

#### Acciones Finales del Modal:
* **`Aceptar` (`#btnAceptarSubproyecto`):** Botón azul primario que valida la completitud de ambas pestañas, persiste la entidad y actualiza la grilla.
* **`Cerrar` (`#btnCerrarModalSubproyecto`):** Botón gris secundario que cancela y descarta los cambios.

---

### 3.3 Ciclo de Vida, Inactivación Lógica y Auditoría Delta (`HU-FIJ-002`)
* **Inactivación Lógica (`RN-FIJ-022`):** La desactivación conmuta el estado sin eliminar datos físicos para proteger el historial transaccional de obras. Requiere confirmación obligatoria.
* **Bloqueo de Edición:** Un subproyecto en estado `INACTIVO` tiene bloqueada la edición de parámetros hasta que sea reactivado.
* **Bitácora Delta (`RN-FIJ-025`):** Registra cada cambio en la tabla de auditoría con marca temporal UTC, usuario operador, acción ejecutada y snapshot diferencial de valores anteriores y nuevos.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código SSOT | Código Técnico | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- |
| **Acceso no autorizado sin permiso** | `MSG-GLO-002` | `AUTH-403` | Bloqueo de consola y redirección | *"Acceso denegado: no cuenta con privilegios para administrar subproyectos."* |
| **Cupo presupuestal de fase agotado** | `MSG-FIJ-038A`| `ERR_CAP_EXCEEDED`| Bloquea el registro de nueva obra | *"No es posible registrar la obra: el subproyecto ha alcanzado la cantidad planificada para la fase activa."* |
| **Intento de desvincular estación con POs activas** | `MSG-FIJ-027` | `ERR_STATION_IN_USE`| Impide guardar el subproyecto | *"No se puede retirar la estación: mantiene posiciones de orden activas en obras en curso."* |
| **Omisión de campos requeridos en el modal** | `MSG-FIJ-002` | `ERR_EMPTY_FIELDS`| Resalta los campos obligatorios | *"Debe completar todos los campos obligatorios del subproyecto antes de guardar."* |
| **Inconsistencia en selección de complejidad** | `MSG-FIJ-028` | `ERR_COMPLEXITY` | Bloquea el guardado | *"Debe seleccionar un tipo de complejidad válido para el tipo de diseño indicado."* |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

| Código RN | Nombre de la Regla | Descripción y Criterio de Aceptación |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Delta Inmutable** | Toda modificación en los parámetros del subproyecto debe generar un registro histórico en la bitácora (`RN-FIJ-025`). |
| **`RN-GLO-002`** | **Control de Acceso RBAC y JWT** | Operación restringida a roles `GESTOR DE OBRA` y `ADMINISTRADOR HUBLEAN` con scope `fija:core:manage`. |
| **`RN-GLO-005`** | **Circuito Jerárquico de Firmas Digitales** | El circuito de certificación respeta los niveles: Jefe EECC $\rightarrow$ Supervisor $\rightarrow$ Jefe TDP $\rightarrow$ Gerente TDP. |
| **`RN-FIJ-001`** | **Invariante Obra ≡ Itemplan** | Todo Itemplan se asocia a un subproyecto y este a su vez a un proyecto padre único. |
| **`RN-FIJ-022`** | **Inactivación Lógica y Bloqueo de Edición** | Los subproyectos inactivos ocultan la acción de editar y no permiten asignarse a nuevas obras. |
| **`RN-FIJ-023`** | **Control y Bloqueo de Cupo por Fase de Subproyecto** | La `CANT PLANIFICADA` por fase es vinculante. Si `cantRegistrada >= cantPlanificada`, el sistema bloquea nuevas creaciones. |
| **`RN-FIJ-024`** | **Condicionamiento de Firma Jefe EECC** | Si `Permite firma de jefe EECC = false`, el circuito de firma digital omite al firmante de contrata. |
| **`RN-FIJ-026`** | **Banderas de Automatización Operativa y Robótica** | Gobierna el comportamiento de aprobación VR, adjudicación, paquetizado, OPEX, Robot OC y SIROPE. |
| **`RN-FIJ-027`** | **Candado de Protección de Estaciones** | Prohíbe desasociar estaciones técnicas si existen POs abiertas o en liquidación. |
| **`RN-FIJ-028`** | **Asignación Automática de Partidas por Complejidad** | El tipo de complejidad determina la inyección automática del baremo de partidas de diseño. |
| **`RN-FIJ-029`** | **Integración y Validación con Sistema SIROPE** | Si el flag `SIROPE?` está activo, el subproyecto exige la validación óptica de conectores y rutas. |

---

## 6. Criterios de Aceptación para Historias de Usuario (INVEST)

```gherkin
# language: es
@HU-FIJ-001 @smoke @happy_path
Escenario: Consulta y filtrado de subproyectos en el tab FIJA
  Dado que el Gestor Integratel con scope "fija:core:manage" se encuentra en la ruta "SP > Mantenimiento > SubProyecto"
  Y tiene seleccionada la pestaña "FIJA"
  Cuando ingresa el nombre de subproyecto en el filtro y hace clic en "CONSULTAR"
  Entonces el sistema despliega la grilla con las 8 columnas oficiales paginada a 10 registros
  Y habilita las herramientas de exportación (PDF, Excel, CSV, Copiar, Imprimir)

@HU-FIJ-001 @happy_path @redirection
Escenario: Redirección dinámica desde el botón MANT. PROYECTO según la pestaña activa
  Dado que el usuario se encuentra en la consola de Subproyectos
  Cuando tiene seleccionada la pestaña "+DESPLIEGUE (MOVIL)"
  Y hace clic en el botón "MANT. PROYECTO"
  Entonces el sistema lo redirige automáticamente al módulo "PROYECTOS 2.1"
  Y si tuviera seleccionada la pestaña "FIJA" lo redirigiría a "PROYECTOS 2.0"

@HU-FIJ-003 @HU-FIJ-004 @happy_path @modal_subproyecto
Escenario: Registro exitoso de subproyecto con automatizaciones y cupos por fase
  Dado que el usuario hace clic en "+ NUEVO SUB PROYECTO"
  Cuando completa en la Sub-Pestaña 1 los datos del subproyecto con Tipo Factor de Medición "OBRA"
  Y marca los flags de automatización "ROBOT OC?" y "APROBACIÓN VR AUTOMÁTICA"
  Y define una "CANT PLANIFICADA" de 500 para la Fase 2026
  Y en la Sub-Pestaña 2 mantiene marcado "Permite firma de jefe EECC" y asigna los firmantes Gerente, Jefe y Supervisor
  Y presiona el botón "Aceptar"
  Entonces el sistema valida la coherencia técnica y persiste el nuevo subproyecto
  Y cierra el modal emitiendo el mensaje oficial "MSG-FIJ-021"
  Y actualiza la grilla de subproyectos

@HU-FIJ-006 @happy_path @skip_firma_eecc
Escenario: Omisión de firma de contrata cuando el flag Permite firma de jefe EECC está desmarcado
  Dado que un subproyecto fue configurado con la casilla "Permite firma de jefe EECC" desmarcada
  Cuando una obra de dicho subproyecto ingresa a la fase de certificación digital
  Entonces el sistema omite el hito de firma del Jefe de la Empresa Colaboradora
  Y deriva la solicitud directamente al nivel de firma del Supervisor de Integratel conforme a la regla RN-FIJ-024
```
