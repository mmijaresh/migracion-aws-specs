---
flow_id: "FL-FIJ-RT-GETBANDEJAREGCVNEGOCIO"
name: "Flujo Oficial de Registro CV Negocio"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-233"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-062"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getBandejaRegCvNegocio"
  permission_db_id: 69
  controller: "cf_crecimiento_vertical/C_bandeja_reg_cv_negocio"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getBandejaRegCvNegocio.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
  - "RN-FIJ-037"
---

# Flujo Oficial de Registro CV Negocio (`/getBandejaRegCvNegocio`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAREGCVNEGOCIO`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PADRE-233`](../crecimiento_vertical.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_crecimiento_vertical/C_bandeja_reg_cv_negocio.php`  
> **Permiso DB:** `Permiso DB 69: "Registro CV"` (Módulo: `2 - Red Fija`, Menú Padre: `233 - Crecimiento Vertical`). Perfiles autorizados: `ADMINISTRADOR (4)`, `DISENO (9)`, `GESTOR VIP (10)`, `INSPECCION (11)`, `TELEFONICA DUO (16)`, `CUENTAS (20)`, `CAP (45)`  
> **Ruta Endpoint:** `/getBandejaRegCvNegocio`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-062`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`, `RN-FIJ-037`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y especifica el registro, georreferenciación, captura técnica de unidades inmobiliarias (UI) y evaluación de factibilidad comercial para nuevos edificios y condominios del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/getBandejaRegCvNegocio`, el Gestor de Negocio CV captura los datos estructurales del predio (dirección, tipo de vía, número de pisos, bloques, departamentos totales y habitados, estado del edificio y porcentaje de avance constructivo), vincula los datos de la constructora (RUC, razón social y contactos comerciales), selecciona la modalidad operativa (Bucle vs Integral), determina la central MDF de cobertura mediante geolocalización GIS y genera el nuevo código de **Itemplan** en estado **Pre-Registro** (Estado: Pre Diseño [ID: 1]). Si el avance constructivo alcanza o supera el umbral operativo del 50% (`avance >= 50`), el sistema transfiere automáticamente el expediente a la máquina de estados de ejecución adjudicando la obra hacia **Diseño** (Estado: Diseño [ID: 2]).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Negocio CV (GESTOR VIP) | Diseñador de Red (DISENO) | Administrador TI (ADMINISTRADOR) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Registro (`/getBandejaRegCvNegocio`)** | **A / R** | I | C | **S** (Valida Permiso DB 69, Padre 233, Módulo 2) |
| **2. Georreferenciación y Búsqueda GIS del Predio** | **A / R** | I | I | **S** (Centra mapa, consulta ODFs y centrales cercanas) |
| **3. Validación de Constructora por RUC** | **A / R** | I | I | **S** (Autocompleta razón social y contactos en `constructora_cv`) |
| **4. Selección de Central MDF y EECC** | **A / R** | C | I | **S** (Filtra contratas según modalidad Bucle o Integral) |
| **5. Persistencia Transaccional del Predio** | **A / R** | C | **A** | **S** (Genera Itemplan, inserta en `planobra` y `planobra_detalle_cv`) |
| **6. Adjudicación Automática a Diseño (`avance >= 50%`)** | C | **A** | I | **S** (Calcula SLA, crea pre-diseño y conmuta a Estado: Diseño [ID: 2]) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Sesión válida en el sistema con **Permiso DB 69: "Registro CV"** (Menú Padre: `233 - Crecimiento Vertical`, Módulo `2 - Red Fija`). Perfiles autorizados: `ADMINISTRADOR (4)`, `DISENO (9)`, `GESTOR VIP (10)`, `INSPECCION (11)`, `TELEFONICA DUO (16)`, `CUENTAS (20)`, `CAP (45)`.
2. **Subproyectos Habilitados:** El subproyecto seleccionado debe pertenecer a la tipología de Crecimiento Vertical (Proyecto ID: 21) y contar con cuotas disponibles de registro (`flgCountCuotas > 0` en `subproyecto_fases_cant_itemplan`).
3. **Parámetros Mínimos Obligatorios:** Departamento, provincia, distrito, central MDF, zonal, número de departamentos y porcentaje de avance constructivo.
4. **Constructora Formal:** Registro de RUC de la empresa constructora (11 dígitos numéricos) y al menos un contacto comercial operativo.

### 2.2 Catálogos de Dominio Asociados

#### 2.2.1 Subproyectos CV Elegibles para Negocio B2B
| ID Subproyecto | Nombre de Subproyecto | Modalidad de Red | Tipo Factor Medición | Descripción Operativa |
|:---:|---|:---:|:---:|---|
| `96` | CV RESIDENCIAL | Bucle | Departamentos (1) | Despliegue residencial por demanda de unidades |
| `97` | CV RESIDENCIAL INTEGRAL | Integral | Departamentos (1) | Despliegue integral con EECC especializada de CV |
| `98` | CV NEGOCIOS | Bucle | Bloques / UI (1) | Predios corporativos y centros comerciales |
| `99` | CV NEGOCIOS INTEGRAL | Integral | Bloques / UI (1) | Despliegue B2B integral llave en mano |
| `395` | CV EDIFICIOS PRIVADOS | Bucle | Departamentos (1) | Proyectos verticales en condominios cerrados |
| `396` | CV EDIFICIOS PRIVADOS INTEGRAL | Integral | Departamentos (1) | Proyectos verticales privados integrales |
| `463` | CV CONDOMINIOS | Bucle | Departamentos (1) | Conjuntos habitacionales de gran envergadura |
| `464` | CV CONDOMINIOS INTEGRAL | Integral | Departamentos (1) | Conjuntos habitacionales modalidad integral |

#### 2.2.2 Estados Operacionales del Ciclo de Vida CV
| ID Estado Plan | Código Estado | Significado en Negocio | Condición de Entrada / Transición |
|:---:|---|---|---|
| `1` | `PRE-REGISTRO` | Predio registrado comercialmente | Registro inicial con avance constructivo `< 50%` |
| `2` | `DISENO` | Expediente técnico en elaboración | Transición automática cuando el avance constructivo es `>= 50%` |
| `3` | `EN OBRA` | Despliegue físico en campo | Obra con diseño aprobado y contrato asignado |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Captura y Registro de Edificio Comercializable CV

```mermaid
flowchart TD
    subgraph UI_Fase1["Fase 1: Identificación y Ubicación GIS"]
        A1["Acceso a Consola de Registro CV Negocio"] --> A2["Ingresar Dirección o Seleccionar Coordenadas en Mapa"]
        A2 --> A3["Consultar Central MDF Asignada según Coordenadas"]
        A3 --> A4["Selección de Subproyecto CV (Bucle vs Integral)"]
        A4 --> A5["Filtrar Empresa Colaboradora según Central"]
    end

    subgraph UI_Fase2["Fase 2: Datos Estructurales y Constructora"]
        A5 --> B1["Ingresar RUC en Formulario y Consultar Constructora"]
        B1 --> B2{"❓ ¿Constructora Registrada?"}
        B2 -- "Sí" --> B3["Autocompletar Nombre y Teléfonos de Contacto"]
        B2 -- "No" --> B4["Ingreso Manual de Razón Social y Contactos"]
        B3 --> B5["Ingresar Pisos, Bloques, Departamentos Totales y Habitados"]
        B4 --> B5
        B5 --> B6["Seleccionar Porcentaje de Avance Constructivo"]
    end

    subgraph BE_Fase3["Fase 3: Persistencia y Decisión Transaccional"]
        B6 --> C1["Clic en Botón Guardar Edificio"]
        C1 --> C2["Solicitar Registro Transaccional de Edificio"]
        C2 --> C3["Validar Cuotas de Fase en Catálogo de Planificación"]
        C3 --> C4["Generar Código Itemplan Único"]
        C4 --> C5["Registrar Predio en Estado Pre-Registro"]
        C5 --> C6{"❓ ¿Avance Constructivo >= 50%?"}
        C6 -- "No (< 50%)" --> C7["Mantener Obra en Pre-Registro"]
        C6 -- "Sí (>= 50%)" --> C8["Calcular SLA de Adjudicación y Generar Pre-Diseño"]
        C8 --> C9["Conmutar Estado a Diseño Automáticamente"]
        C7 --> C10["Confirmación Exitosa y Despliegue de Código Itemplan"]
        C9 --> C10
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph INICIO["Inicio: Acceso a Consola"]
        node_start(["🟢 Inicio: Gestor accede a consola de registro CV"]) --> node_auth{"❓ ¿Sesión y Permiso DB 69 activos?"}
        node_auth -- "No" --> node_err_auth["🔴 Redirigir a Pantalla de Autenticación"]
        node_auth -- "Sí" --> node_render_form["Cargar Consola de Registro CV Negocio"]
    end

    subgraph CAPTURA["Fase 1: Georreferenciación y Datos de Constructora"]
        node_render_form --> node_user_geo["Gestor ingresa dirección o marca punto en mapa"]
        node_user_geo --> node_cons_mdf["Consultar Central MDF y Zonal más cercana"]
        node_cons_mdf --> node_auto_mdf["Identificar Central MDF y Zonal de cobertura"]
        node_auto_mdf --> node_sel_subp["Seleccionar Subproyecto CV (#cmbSubProyecto)"]
        node_sel_subp --> node_cons_eecc["Consultar Empresa Colaboradora autorizada"]
        node_cons_eecc --> node_filter_eecc["Poblar EECC autorizada (Bucle o Integral)"]
        node_filter_eecc --> node_user_ruc["Ingresar RUC de Constructora en #txt_ruc"]
        node_user_ruc --> node_cons_ruc["Consultar existencia de Constructora en catálogo"]
        node_cons_ruc --> node_eval_ruc{"❓ ¿Existe Constructora en BD?"}
        node_eval_ruc -- "Sí" --> node_fill_ruc["Autopoblar contactos y razón social"]
        node_eval_ruc -- "No" --> node_new_ruc["Habilitar campos para ingreso manual"]
        node_fill_ruc --> node_user_details["Capturar pisos, bloques, dptos y avance (%)"]
        node_new_ruc --> node_user_details
    end

    subgraph PERSISTENCIA["Fase 2: Registro Transaccional y Adjudicación"]
        node_user_details --> node_click_save["Clic en Botón Guardar Edificio"]
        node_click_save --> node_trans_save["Transmitir solicitud de registro transaccional"]
        node_trans_save --> node_eval_rules{"❓ ¿Validaciones obligatorias conformes?"}
        node_eval_rules -- "No" --> node_show_err["Mostrar alerta con motivo de rechazo"]
        node_show_err --> node_end_err["🟡 Corrección requerida en formulario"]
        node_eval_rules -- "Sí" --> node_tx_start["Iniciar persistencia transaccional en base de datos"]
        node_tx_start --> node_gen_ip["Generar Código Itemplan oficial de la obra"]
        node_gen_ip --> node_guarda_db["Registrar datos del predio en plan de obra"]
        node_guarda_db --> node_tx_commit["Consolidar cambios definitivamente en base de datos"]
        node_tx_commit --> node_eval_pct{"❓ ¿Porcentaje de Avance >= 50%?"}
        node_eval_pct -- "No" --> node_keep_prereg["Obra queda en estado Pre-Registro"]
        node_eval_pct -- "Sí" --> node_adj_diseno["Calcular SLA de Adjudicación y crear pre-diseño"]
    end

    subgraph FIN["Cierre del Proceso"]
        node_keep_prereg --> node_notify_ok["Notificar registro exitoso con Código Itemplan"]
        node_adj_diseno --> node_notify_ok
        node_notify_ok --> node_end_ok(["🔴 Fin del Proceso: Edificio CV Registrado"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Negocio CV (GESTOR VIP)
    participant UI as Consola Web de Registro CV
    participant BE as Orquestador Backend CV
    participant MEdit as Gestor de Negocio CV
    participant MUtil as Gestor de Numeración y Cuotas
    participant DB as Base de Datos

    U->>UI: 1. Ingresa coordenadas o busca dirección en el mapa
    UI->>BE: 2. Solicitar central MDF de cobertura por coordenadas
    BE->>DB: 3. Consultar central MDF más cercana a las coordenadas
    DB-->>BE: 4. Retorna identificación de central y zonal
    BE-->>UI: 5. Autopuebla central y zonal en pantalla

    U->>UI: 6. Digita RUC de constructora en formulario
    UI->>BE: 7. Solicitar validación de constructora por RUC
    BE->>MEdit: 8. Consultar ficha de constructora
    BE->>DB: 9. Consultar registro de constructora por RUC
    DB-->>BE: 10. Retorna datos de constructora
    BE-->>UI: 11. Autocompleta razón social, teléfonos y correos

    U->>UI: 12. Completa pisos, dptos, avance constructivo y pulsa Guardar Edificio
    UI->>BE: 13. Transmitir formulario de registro del predio
    BE->>MUtil: 14. Comprobar cuotas disponibles para la fase y subproyecto
    BE->>DB: 15. Consultar saldo de cuotas de registro disponibles
    DB-->>BE: 16. Retorna saldo disponible de cuotas
    
    BE->>DB: 17. Iniciar persistencia atómica en base de datos
    BE->>MUtil: 18. Solicitar generación de nuevo correlativo de Itemplan
    BE->>DB: 19. Obtener siguiente correlativo de obra
    DB-->>BE: 20. Retorna nuevo Itemplan asignado
    
    BE->>DB: 21. Registrar nuevo predio en plan de obra y detalle de crecimiento vertical
    BE->>DB: 22. Consolidar cambios definitivamente en base de datos

    opt Avance Constructivo >= 50%
        BE->>MEdit: 23. Gestionar adjudicación y tránsito automático a Diseño
        BE->>DB: 24. Generar pre-diseño y actualizar estado de obra a Diseño
    end

    BE-->>UI: 25. Confirma registro exitoso con el código de obra generado
    UI-->>U: 26. Muestra confirmación modal con el nuevo Itemplan generado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola de Registro
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#map` | Contenedor GIS (Google Maps) | `Mapa de Ubicación de Predio` | Despliega visualmente la cartografía, ODFs y centrales para geolocalizar el predio. |
| `#search` | Input Text (Autocompletado) | `Buscar Dirección en Mapa` | Permite buscar calles y avenidas invocando el geocodificador de Google Maps. |
| `#cmbSubProyecto` | Selector Dropdown | `Subproyecto CV` | Clasifica la tipología de red vertical (Bucle o Integral) para el cálculo de costos. |
| `#txt_mdf` / `#idCentral` | Input Text / Hidden | `Central MDF Asignada` | Central telefónica que brindará cobertura de red al edificio. |
| `#selectEECC` | Selector Dropdown | `Empresa Colaboradora (EECC)` | Contrata adjudicada según la central y la modalidad operativa seleccionada. |
| `#txt_ruc` | Input Text (Numérico, 11) | `RUC Constructora` | Identificador tributario que activa la consulta AJAX a `constructora_cv`. |
| `#txt_nombre_constru` | Input Text | `Razón Social Constructora` | Nombre legal de la empresa responsable de la edificación. |
| `#txt_blocks` | Input Numérico | `Número de Bloques / Torres` | Cantidad de estructuras verticales independientes del complejo. |
| `#txt_pisos` | Input Numérico | `Número de Pisos` | Altura estructural del predio para dimensionamiento de cableado riser. |
| `#txt_departamentos` | Input Numérico | `Número Departamentos Totales` | Capacidad total de unidades inmobiliarias a conectar. |
| `#txt_dep_habitados` | Input Numérico | `Departamentos Habitados` | Unidades ocupadas que determinan la demanda inmediata del servicio. |
| `#txt_avance` | Selector Porcentaje (0% - 100%) | `Porcentaje de Avance (%)` | Avance constructivo. Si es `>= 50%`, dispara la adjudicación directa a Diseño. |
| `#formRegistrarCV` | Formulario Contenedor | `Formulario de Registro CV` | Agrupa todos los campos para el envío transaccional vía POST. |
| `#btnRegistrarCV` | Botón Acción (Primario) | `Guardar Edificio` | Valida el formulario y dispara la petición AJAX a `/registroCvNegocio`. |
| `#data-table2` | Grilla Dinámica | `Historial de Movimientos` | Tabla que muestra las modificaciones y avances mensuales registrados para el predio. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | La sesión ha expirado, recargue la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |
| **Falta Empresa Colaboradora** | `MSG-FIJ-062A` | `idEECC == null` | Validación de Negocio / UI | Interrupción de registro | ERROR INTERNO, CONTRATA NULO |
| **Falta Subproyecto** | `MSG-FIJ-062B` | `idSubProyecto == null` | Validación de Negocio / UI | Interrupción de registro | ERROR INTERNO, SUBPROYECTO NULO |
| **Falta Central MDF** | `MSG-FIJ-062C` | `idCentral == null` | Validación Geográfica | Interrupción de registro | ERROR INTERNO, CENTRAL NULO |
| **Falta Zonal Geográfica** | `MSG-FIJ-062D` | `idZonal == null` | Validación Geográfica | Interrupción de registro | ERROR INTERNO, ZONAL NULO |
| **Omisión de Departamentos** | `MSG-FIJ-062E` | `num_depa == null` | Integridad de Datos | Validación de Entrada | DEBE INGRESAR EL NRO DE DEPARTAMENTOS. |
| **Sin cuotas en fase activa** | `MSG-FIJ-062F` | `flgCountCuotas == 0` | Capacidad Presupuestal | Bloqueo transaccional | NO SE PERMITE LA CREACION DE ITEMPLAN YA QUE NO HAY MAS CUOTAS DISPONIBLES. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Todo predio CV se crea inicialmente en estado **Pre-Registro [1]**. Si el porcentaje de avance constructivo alcanza o supera el 50% (`avance >= 50`), la obra transita de forma inmediata y automática al estado **Diseño [2]**.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La pantalla y los servicios AJAX requieren sesión activa y Permiso DB `69` (Padre `233`, Módulo `2`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica restrictivamente al proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**.
* **`RN-FIJ-016` (Parametrización de Atributos de Edificación y Constructora en CV):** La caracterización completa del predio (unidades, pisos, avance, constructora) debe almacenarse en `planobra_detalle_cv` y `constructora_cv` para habilitar el seguimiento comercial.
* **`RN-FIJ-037` (Asignación, Restricción y Flexibilidad de Empresa Colaboradora):** La selección de EECC respeta la modalidad: asigna la contrata de planta externa de la central para Bucle (`idEmpresaColab`) o la contrata especializada de Crecimiento Vertical para Integral (`idEmpresaColabCV`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Georreferenciación GIS, Gestión de Constructora y Alta Transaccional de Edificios CV (`HU-FIJ-062`)
* **Propósito Operativo:** Proveer una plataforma unificada para la captura georreferenciada de predios verticales, evaluación de cobertura de red por central MDF, validación y autocompletado de constructoras por RUC, y alta transaccional de Itemplans en el proyecto Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), integrando el control de cuotas anuales por fase y la transición automática hacia Diseño para obras con avance constructivo $\ge 50\%$.
* **Criterios de Entrada:** Usuario autenticado con rol Gestor de Negocio CV (`GESTOR VIP`) o Administrador (`ADMINISTRADOR`) con Permiso DB `69`. Coordenadas WGS84 o dirección en mapa `#map` / `#search`, RUC de constructora `#txt_ruc`, parámetros de estructura (pisos, bloques, departamentos totales y habitados), subproyecto y porcentaje de avance en `#txt_avance`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Georreferenciación GIS y Determinación de Central MDF:** Posiciona el marcador sobre la cartografía digital. Determina la central MDF (`central`, `pqt_central`), zonal y distrito correspondientes. Filtra la Empresa Colaboradora autorizada según la modalidad operativa (contrata natural `idEmpresaColab` para Bucle vs contrata CV `idEmpresaColabCV` para Integral).
  - **Eje 2: Gestión de Constructora y Validación Automática por RUC:** Consulta la tabla `constructora_cv` por RUC. Si la constructora existe, autocompleta en pantalla la razón social, contactos, teléfonos y correos. Si no existe, habilita los campos para el ingreso manual y posterior persistencia de la nueva constructora.
  - **Eje 3: Persistencia Transaccional, Cuotas de Fase y Adjudicación Condicionada:** Valida la disponibilidad de cuotas de registro en `subproyecto_fases_cant_itemplan` mediante `getFlgCuotasReg()`; si no hay saldo, cancela con `MSG-FIJ-062F`. Valida campos obligatorios (`idEECC`, `idSubProyecto`, `idCentral`, `idZonal`, `num_depa`). Genera el código correlativo oficial de Itemplan (`fn_get_itemplan(idZonal, 21)`). Inicia la persistencia atómica en base de datos e inserta en `planobra`, `planobra_detalle_cv` y `constructora_cv` fijando estado inicial **Pre-Registro [1]**. Si el avance constructivo es $\ge 50\%$ (`avance >= PORCENTAJE_MINIMO_CV_TO_OBRA`): calcula la fecha prevista sumando el SLA de adjudicación (`getDiaAdjudicacionBySubProyecto`), crea los registros en `pre_diseno` (Coaxial/FO) y conmutar automáticamente la obra a **Diseño [2]** (`adjudicarItemplanFromCV`). Consolida definitivamente los cambios en base de datos y notifica el nuevo Itemplan.
* **Resultado y Efecto de Negocio:** Incorporación formal del predio en el portafolio comercial y técnico de la compañía, garantizando continuidad inmediata hacia ingeniería y diseño para edificaciones avanzadas.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `getDataCentral()`, `existeConstructora()`, `getEmpresaColabByMdf()`, `registroCvNegocio()`, `getMarkersCV()` y `getODFCV()` en `controllers/cf_crecimiento_vertical/C_bandeja_reg_cv_negocio.php`, vista `views/vf_crecimiento_vertical/v_bandeja_reg_cv_negocio.php`, scripts `public/js/js_crecimiento_vertical/jsBandejaRegCvNegocio.js` y modelos `mf_crecimiento_vertical/m_bandeja_reg_cv_negocio.php`, `mf_crecimiento_vertical/m_edit_crecimiento_vertical_negocio.php` y `mf_pre_diseno/m_bandeja_adjudicacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Aprobación CV (`/getBandejaAprobCv`):** Permite a los gestores revisar los predios pre-registrados para dar visto bueno técnico.
2. **Bandeja de Diseño y Pre-diseño (`/preAprobdi`):** Si el predio superó el 50% de avance, aparece de inmediato en la cola de asignación de diseño de red.
3. **Consola Detalle de Obra (`/detalleObra`):** Centraliza la ficha técnica completa del nuevo Itemplan generado.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro Exitoso de Predio con Avance Inferior al 50% (Pre-Registro)
* **Dado que** un Gestor de Negocio CV (`GESTOR VIP`) con Permiso DB `69` ingresa a `/getBandejaRegCvNegocio`,
* **Cuando** geolocaliza el predio, selecciona el subproyecto `"96"` (CV Residencial - Bucle), asigna `"40"` departamentos y registra un avance constructivo del `"30%"`,
* **Entonces** el sistema valida las cuotas disponibles, genera el código correlativo de Itemplan, inserta los registros en `planobra` y `planobra_detalle_cv` con estado **Pre-Registro [1]**, y despliega la notificación modal con el nuevo código generado.

#### Escenario 2: Registro Exitoso con Avance Mayor o Igual al 50% (Transición Automática a Diseño)
* **Dado que** se registra un predio con avance constructivo del `"65%"` en subproyecto `"97"` (CV Residencial - Integral),
* **Cuando** el usuario confirma el guardado del edificio,
* **Entonces** el sistema genera el Itemplan, calcula la fecha máxima de atención sumando el SLA de adjudicación, genera las estaciones de pre-diseño y conmuta de forma automática el estado de la obra a **Diseño [2]**, registrando el evento en la bitácora.

#### Escenario 3: Bloqueo de Creación por Agotamiento de Cuotas de Planificación
* **Dado que** el subproyecto seleccionado ha alcanzado el límite máximo de obras planificadas para la fase anual en curso (`flgCountCuotas == 0`),
* **Cuando** el usuario pulsa en `"Guardar Edificio"`,
* **Entonces** el sistema cancela la transacción, ejecuta un ROLLBACK y emite el mensaje literal de bloqueo: `"NO SE PERMITE LA CREACION DE ITEMPLAN YA QUE NO HAY MAS CUOTAS DISPONIBLES."`.

#### Escenario 4: Autocompletado de Constructora Existente
* **Dado que** el usuario digita en `#txt_ruc` el número `"20100055201"` correspondiente a una constructora previamente almacenada en `constructora_cv`,
* **Cuando** se pierde el foco del campo o se ejecuta la validación AJAX,
* **Entonces** el sistema puebla automáticamente el nombre de la constructora, teléfonos y correos de contacto en el formulario sin requerir digitación manual adicional.
