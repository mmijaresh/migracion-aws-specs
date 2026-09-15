---
flow_id: FLUJO-SIT-CREACION-MANUAL
name: Flujo Oficial de Creación Manual de Código Único de Sitio (Datos Básicos)
domain: sites_inventory
application: Site Inventory / HubLean
module: Unique Codes (Códigos Únicos)
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Operaciones / Gestor de Implementación
  - Frontend HubLean (SPA Angular / Modal 3 Pestañas)
  - Backend ms-sitios-inventory (Spring Boot 3 / AWS)
  - Base de Datos Aurora PostgreSQL / Catálogos Maestros (INEI)
derived_user_stories:
  - HU-SIT-003
referenced_user_stories:
  - HU-SIT-001
  - HU-SIT-002
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-006
  - RN-SIT-012
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
---

# Flujo Oficial de Creación Manual de Código Único de Sitio (Datos Básicos)

> **Identificador del Flujo:** `FLUJO-SIT-CREACION-MANUAL`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Módulo Funcional:** `Códigos Únicos` (Ruta: `/uniquecodes`)  
> **Historia de Usuario Derivada:** [`HU-SIT-003`](../../../04_borradores/HU-SIT-003/HU-SIT-003-input.md)  
> **Catálogo de Reglas Formales:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../../01_glosario/reglas_negocio/sites_inventory.md)  
> **Catálogo de Mensajes:** [`01_glosario/dominios/sites_inventory.md`](../../../01_glosario/dominios/sites_inventory.md#3-catálogo-oficial-de-mensajes)  
> **Catálogo Maestro de Selectores:** [`02_contexto/sites_inventory/catalogo_selectores_formulario_codigos_unicos.md`](../catalogo_selectores_formulario_codigos_unicos.md)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir y estandarizar el ciclo operativo, las compuertas de decisión, la reactividad de interfaz, las validaciones transversales y la persistencia en base de datos para la **creación manual directa de un Código Único de Sitio** con sus datos básicos. Este proceso permite incorporar estaciones al inventario activo de infraestructura celular y fija sin requerir un expediente previo de Búsqueda y Saneamiento (B&S), asegurando integridad territorial, estructural y contractual.

### 1.2 Alcance
* **Aplica a:** Registro de nuevas estaciones base, hotzones, sitios fijos o pasivos derivados de regularizaciones operativas, adquisiciones directas, integración de sitios existentes o despliegues inmediatos.
* **Actores y Sistemas:** Gestor de Operaciones / Gestor de Implementación con permiso explícito `crear codigo unico`, Frontend SPA HubLean (formulario modal interactivo de tres pestañas), Microservicio Backend `ms-sitios-inventory` sobre arquitectura AWS, y los repositorios maestros de UBIGEO y cartografía del INEI.
* **Exclusiones Explícitas:**
  - Creación automatizada originada en expedientes TSS/FVT del proceso de Búsqueda y Saneamiento ([`FLUJO-SIT-BYS`](./busqueda_y_saneamiento.md)).
  - Edición posterior de atributos de un sitio existente ([`RN-SIT-030`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
  - Gestión de desmantelamiento o baja ([`FLUJO-SIT-BAJA-NR`](../../flujos/sites_inventory/baja_sitio_sin_reubicacion.md) y [`FLUJO-SIT-BAJA-R`](../../flujos/sites_inventory/baja_sitio_con_reubicacion.md)).
  - Edición manual directa de `Estado Global` y `Operatividad Global` durante el alta (ambos valores son derivados automáticamente por el sistema según [`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md)).

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Gestor Operativo | Frontend HubLean | Backend ms-sitios-inventory | Maestro INEI / BD |
| :--- | :---: | :---: | :---: | :---: |
| **1. Verificación de Permiso RBAC** | I | **A / R** | C | - |
| **2. Apertura y Navegación de Pestañas** | **A / R** | C | - | - |
| **3. Diligenciamiento Pestaña Resumen** | **A / R** | C | - | - |
| **4. Cascada Territorial y Autocálculo UBIGEO** | C | **A / R** | - | C |
| **5. Diligenciamiento Pestaña Torre** | **A / R** | C | - | - |
| **6. Diligenciamiento Pestaña Propietario** | **A / R** | C | - | - |
| **7. Validación Transversal Multi-pestaña** | I | **A / R** | - | - |
| **8. Control de Cancelación con Datos** | **A / R** | C | - | - |
| **9. Validación de Unicidad y Coordenadas** | I | I | **A / R** | C |
| **10. Generación de Código Único Correlativo** | I | I | **A / R** | C |
| **11. Persistencia y Actualización de Grilla** | I | C | **A / R** | **A / R** |

---

## 2. Arquitectura de Acceso y Precondición de Seguridad

```mermaid
flowchart TD
    subgraph sub_rbac ["Control de Acceso RBAC (RN-SIT-012)"]
        node_login["Usuario autenticado en la plataforma"]
        gw_permiso{"¿Posee permiso explícito<br>'crear codigo unico'?"}
        act_render_btn["Renderizar y habilitar botón 'NUEVO'<br>en barra superior de grilla (/uniquecodes)"]
        act_hide_btn["Ocultar / Inhabilitar botón 'NUEVO'<br>Modo solo lectura de grilla"]
    end

    node_login --> gw_permiso
    gw_permiso -->|Sí| act_render_btn
    gw_permiso -->|No| act_hide_btn
```

1. **Precondición de Seguridad ([`RN-SIT-012`](../../../01_glosario/reglas_negocio/sites_inventory.md)):** El botón de acción primario **"NUEVO"** ubicado en la cabecera de la grilla principal de Códigos Únicos (`HU-SIT-001`, ruta `/uniquecodes`) se renderiza y activa únicamente si el token JWT del usuario contiene el scope o permiso `crear codigo unico`.
2. **Punto de Entrada:** Al presionar el botón "NUEVO", el sistema despliega el formulario modal interactivo posicionado por defecto en la primera pestaña (`Resumen`).
3. **Persistencia de Estado en Sesión ([`RN-SIT-010`](../../../01_glosario/reglas_negocio/sites_inventory.md)):** La navegación entre pestañas (`Resumen` $\leftrightarrow$ `Torre` $\leftrightarrow$ `Propietario`) es reactiva y asíncrona (SPA). Los datos digitados en cada pestaña se mantienen en memoria hasta que el usuario confirme el guardado o cancele la operación.

---

## 3. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_actor ["Actor: Gestor Operativo / Implementación"]
        start_node(["🟢 Inicio: Necesidad de Alta de Sitio"])
        act_click_nuevo["📋 Clic en botón 'NUEVO'"]
        act_fill_resumen["📋 Diligenciar Pestaña 1: Resumen<br>(Situación, General, Móvil, Ubicación)"]
        act_fill_torre["📋 Diligenciar Pestaña 2: Torre<br>(Ubicación, Clasificación, Alturas, Mimetizado)"]
        act_fill_prop["📋 Diligenciar Pestaña 3: Propietario<br>(Términos y 5 Componentes de Adquisición)"]
        act_click_guardar["📋 Clic en botón 'GUARDAR'"]
        act_click_cancelar["📋 Clic en botón 'CANCELAR' o '✖'"]
    end

    subgraph sub_front ["Frontend: HubLean (SPA)"]
        act_open_modal["⚙️ Abrir Formulario Modal (3 Pestañas)<br>Posicionar en pestaña 'Resumen'"]
        
        %% Reactividades en Pestaña Resumen
        gw_tipo_estacion{"❓ Tipo de estación<br>(RN-SIT-024)"}
        act_enable_movil["🔓 Habilitar sección 'Estación Móvil'<br>Selector Requerimiento Alta OBLIGATORIO"]
        act_disable_movil["⛔ Deshabilitar 'Estación Móvil'<br>Limpiar campos (No aplica a fijos)"]
        act_react_fechas["⚙️ Aplicar reactividad de fechas y estados<br>según Req. de Alta (RN-SIT-020)"]
        act_cascada_geo["⚙️ Ejecutar cascada geográfica:<br>Dpto -> Prov -> Dist -> C.Poblado (RN-SIT-014)"]
        act_calc_ubigeo["⚙️ Autocalcular Ubigeo (10 dígitos)<br>y Tipo de Zona (RN-SIT-015)"]

        %% Reactividades en Pestaña Torre
        gw_torre_ubica{"❓ Ubicación de Torre<br>(RN-SIT-025)"}
        act_torre_indoor["⛔ Deshabilitar Clasificación y Tipo<br>Limpiar campos"]
        act_torre_outdoor["🔓 Habilitar Clasificación y Tipo<br>Adquieren carácter OBLIGATORIO"]
        gw_clasif_torre{"❓ Clasificación Torre<br>(RN-SIT-026)"}
        act_h_edif_disable["⛔ Altura edificio (m): Deshabilitada y limpia"]
        act_h_edif_enable["🔓 Altura edificio (m): OBLIGATORIA (decimal)"]
        act_mimetizado_filtro["⚙️ Filtrar opciones de Mimetizado<br>según Mimetizado Tipo (RN-SIT-016)"]

        %% Reactividades en Pestaña Propietario
        act_prop_tercero["⚙️ Si Tipo Adquisición = 'Tercero'<br>Habilitar Clasificación Tercero (RN-SIT-017)"]

        %% Validación Transversal al Guardar
        gw_val_transversal{"❓ Validación Transversal<br>Multi-pestaña (RN-SIT-018)"}
        act_show_err_val["🔴 Mostrar alerta MSG-SIT-ERR-005<br>Resaltar campos infractores en rojo"]
        
        %% Cancelación
        gw_dirty_form{"❓ ¿Existen campos digitados?"}
        act_confirm_cancel["⚠️ Desplegar confirmación MSG-SIT-CNF-001"]
        act_close_modal_discard["Cerrar modal descartando cambios"]

        %% Éxito Frontend
        act_show_success["🟢 Desplegar toast MSG-SIT-SUC-001<br>Cerrar modal y refrescar Grilla"]
    end

    subgraph sub_back ["Backend: ms-sitios-inventory (Spring Boot AWS)"]
        act_recv_payload["📥 Recibir POST /api/v1/sitios<br>DTO consolidado multi-pestaña"]
        gw_val_nombre{"❓ ¿Nombre de Estación único?<br>(RN-SIT-006)"}
        err_colision_nombre["🔴 Retornar 409 Conflict<br>MSG-SIT-ERR-007"]
        gw_val_coord{"❓ Coordenadas con punto decimal<br>(RN-SIT-013)"}
        err_formato_coord["🔴 Retornar 400 Bad Request<br>MSG-SIT-ERR-006"]
        gw_val_pes{"❓ ¿Finalizado implementación<br>con Fecha P.E.S.? (RN-SIT-020)"}
        err_falta_pes["🔴 Retornar 422 Unprocessable Entity<br>MSG-SIT-ERR-008"]
        gw_val_dpto{"❓ ¿Departamento válido en catálogo?<br>(RN-SIT-001)"}
        err_dpto_invalido["🔴 Retornar 400 Bad Request<br>MSG-SIT-ERR-001"]
        act_gen_codigo["⚙️ Generar Código Único Correlativo<br>Prefijo Dpto + Correlativo (ej: LI00012)"]
        act_persist_db["💾 Persistir Sitio en PostgreSQL Aurora<br>Auditoría de Creación y Transacción"]
    end

    subgraph sub_db ["Base de Datos / Grilla"]
        db_record[(Tabla: sitios_inventario)]
        grid_refresh["Tabla de Códigos Únicos Actualizada<br>Nuevo registro visible en fila 1"]
        end_node(["🔴 Fin: Sitio Incorporado al Inventario"])
    end

    %% Secuencia E2E
    start_node --> act_click_nuevo
    act_click_nuevo --> act_open_modal
    act_open_modal --> act_fill_resumen

    %% Pestaña Resumen
    act_fill_resumen --> gw_tipo_estacion
    gw_tipo_estacion -->|EB / EBC / HBTS| act_enable_movil
    gw_tipo_estacion -->|Otras tipologías| act_disable_movil
    act_enable_movil --> act_react_fechas
    act_fill_resumen --> act_cascada_geo
    act_cascada_geo --> act_calc_ubigeo
    act_calc_ubigeo --> act_fill_torre

    %% Pestaña Torre
    act_fill_torre --> gw_torre_ubica
    gw_torre_ubica -->|INDOOR| act_torre_indoor
    gw_torre_ubica -->|OUTDOOR| act_torre_outdoor
    act_torre_outdoor --> gw_clasif_torre
    gw_clasif_torre -->|GREENFIELD| act_h_edif_disable
    gw_clasif_torre -->|ROOFTOP / MOVIL| act_h_edif_enable
    act_fill_torre --> act_mimetizado_filtro
    act_mimetizado_filtro --> act_fill_prop

    %% Pestaña Propietario
    act_fill_prop --> act_prop_tercero

    %% Envío o Cancelación
    act_fill_prop --> act_click_guardar
    act_fill_prop --> act_click_cancelar

    %% Flujo Cancelar
    act_click_cancelar --> gw_dirty_form
    gw_dirty_form -->|Sí| act_confirm_cancel
    gw_dirty_form -->|No| act_close_modal_discard
    act_confirm_cancel -->|Confirmar descarte| act_close_modal_discard
    act_confirm_cancel -->|Continuar editando| act_fill_resumen

    %% Flujo Guardar y Validación Transversal
    act_click_guardar --> gw_val_transversal
    gw_val_transversal -->|Campos vacíos o inválidos| act_show_err_val
    act_show_err_val -.->|Corregir en modal| act_fill_resumen

    gw_val_transversal -->|Validación Frontend Conforme| act_recv_payload

    %% Backend Validaciones
    act_recv_payload --> gw_val_nombre
    gw_val_nombre -->|Nombre ya existe| err_colision_nombre
    err_colision_nombre -.->|Notificar error| act_show_err_val

    gw_val_nombre -->|Nombre unívoco| gw_val_coord
    gw_val_coord -->|Formato coma o inválido| err_formato_coord
    err_formato_coord -.->|Notificar error| act_show_err_val

    gw_val_coord -->|Coordenadas decimales válidas| gw_val_pes
    gw_val_pes -->|Falta Fecha P.E.S. obligatoria| err_falta_pes
    err_falta_pes -.->|Notificar error| act_show_err_val

    gw_val_pes -->|Lógica de fechas conforme| gw_val_dpto
    gw_val_dpto -->|Dpto no reconocido| err_dpto_invalido
    err_dpto_invalido -.->|Notificar error| act_show_err_val

    gw_val_dpto -->|Dpto válido| act_gen_codigo
    act_gen_codigo --> act_persist_db
    act_persist_db --> db_record
    act_persist_db --> act_show_success
    act_show_success --> grid_refresh
    grid_refresh --> end_node
```

---

## 4. Estructura del Formulario Modal y Especificación por Pestañas

El formulario modal se organiza en tres pestañas horizontales independientes:

```text
┌────────────────────────────────────────────────────────────────────────┐
│  NUEVO CÓDIGO ÚNICO DE SITIO                                       [✖] │
├───────────────────┬───────────────────┬────────────────────────────────┤
│  1. RESUMEN (*)   │  2. TORRE (*)     │  3. PROPIETARIO (*)            │
└───────────────────┴───────────────────┴────────────────────────────────┘
```

---

### 4.1 Pestaña 1: RESUMEN

Agrupa la situación administrativa/operativa del sitio, indicadores de tráfico, datos generales de la estación, requerimientos móviles y ubicación territorial completa.

#### A. Sección: Situación Sitio
* **Estado Global:** Switch con indicador circular. **Solo lectura en creación.** El usuario no puede alternarlo manualmente; su valor inicial (`Inactivo` o `Activo`) es derivado automáticamente por el backend/frontend según la regla [`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md).
* **Operatividad Global:** Switch con indicador circular. **Solo lectura en creación.** Su valor inicial (`Inoperativo` u `Operativo`) es derivado automáticamente por el backend/frontend según la regla [`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md).

#### B. Sección: Tráfico Móvil
* **Indicador de Tráfico:** Badge o componente visual informativo que refleja si la estación registra cursado de tráfico de red.

#### C. Sección: Estación General
* **Código único similar:** Switch toggle (`Inactivo` por defecto). Permite documentar si el sitio se basa en un diseño tipo de otra estación.
* **Reubicación:** Switch toggle (`Inactivo` por defecto). Si se activa, aplica la regla [`RN-SIT-004`](../../../01_glosario/reglas_negocio/sites_inventory.md) forzando `Operatividad Global = Inoperativo`.
* **Ran sharing:** Switch toggle (`Inactivo` por defecto). Flag de compartición de infraestructura de red de acceso de radio con otros operadores.
* **Nombre de Estación (*):** Input de texto alfanumérico en mayúsculas obligatorias. Cuenta con botón de asistencia interactiva **"GENERAR NOMBRES"** para sugerir nomenclatura estándar. Su valor es unívoco a nivel nacional ([`RN-SIT-006`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Tipo de estación (*):** Dropdown selector con 9 valores maestros: `EB` (o `EBC`), `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`. Este campo determina de forma vinculante la aplicabilidad de la sección `Estación Móvil` ([`RN-SIT-024`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Código del MTC:** Input de texto opcional para el identificador regulatorio ante el Ministerio de Transportes y Comunicaciones.
* **Medio Tx (*):** Dropdown selector obligatorio con 4 valores: `FIBRA ÓPTICA`, `SATELITAL`, `MICROONDAS`, `SIN PLAN`.
* **Fecha de Baja de Sitio:** Datepicker (`DD/MM/YYYY`). Deshabilitado por defecto en creación; habilitación condicionada por el estado de alta ([`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Tipo de Adquisición (*):** Dropdown selector obligatorio con 2 opciones: `Propio`, `OIMR`.
* **Propietario Servicio (*):** Dropdown selector obligatorio con las razones sociales corporativas habilitadas (ej: `INTEGRATEL PERU S.A.A.`, `TDP`).

#### D. Sección: Estación Móvil (Condicional `RN-SIT-024`)
> ⚠️ **Regla Canónica [`RN-SIT-024`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Esta sección únicamente aplica y es exigible cuando `Tipo de estación` es **`EB`** (o **`EBC`**) o **`HBTS`**. Para cualquier otra tipología (`CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`), la sección completa queda deshabilitada, limpia y exenta de obligatoriedad.

* **Estado de Requerimiento de Alta (* Condicional):** Dropdown selector mandatorio si aplica `RN-SIT-024`. Opciones: `Por asignar`, `Asignado`, `En proceso B&S`, `Finalizado B&S`, `En proceso de implementación`, `Inicio de implementación`, `Finalizado implementación`, `Trunco en B&S`, `Trunco en Implementación`. Controla de forma reactiva las fechas y derivación de situación ([`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Última Fecha de Tráfico registrado:** Datepicker (`DD/MM/YYYY`). Habilitación reactiva regulada por [`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md).
* **Fecha Inicial de Puesta en Servicio (P.E.S.) (* Condicional):** Datepicker (`DD/MM/YYYY`). Si `Estado de Requerimiento de Alta = Finalizado implementación`, es **estrictamente obligatorio** ([`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Fecha Trunco:** Datepicker (`DD/MM/YYYY`). Habilitado exclusivamente en estados de trunco ([`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md)).

#### E. Sección: Ubicación
* **Dirección (*):** Input de texto libre con la dirección predial del sitio.
* **Latitud (*) y Longitud (*):** Inputs numéricos decimales con signo negativo y separador de punto (`.`, ej: `-12.046374`, `-77.042793`). Se rechazan comas y caracteres no numéricos ([`RN-SIT-013`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Departamento (*):** Dropdown selector con 25 departamentos. Inicia la cascada jerárquica ([`RN-SIT-014`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Provincia (*):** Dropdown selector dependiente del departamento (196 provincias a nivel nacional).
* **Distrito (*):** Dropdown selector dependiente de la provincia (1,874 distritos a nivel nacional).
* **Centro Poblado (*):** Dropdown con buscador predictivo dependiente del distrito. Sugiere automáticamente el centro poblado más cercano según proximidad geográfica euclidiana/haversine calculada a partir de las coordenadas ingresadas.
* **Código Ubigeo:** Input de texto de 10 dígitos numéricos en modo solo lectura autocalculado al resolver Centro Poblado ([`RN-SIT-015`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Tipo de zona:** Input de texto en modo solo lectura autocalculado (`URBANA` o `RURAL`) según el Ubigeo ([`RN-SIT-015`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **M.S.N.M (*):** Input numérico entero que representa los metros sobre el nivel del mar.
* **¿Alrededor centro penitenciario?:** Switch toggle informativo con tooltip explicativo sobre potenciales restricciones legales de bloqueo de señal celular.

---

### 4.2 Pestaña 2: TORRE

Gobierna las propiedades estructurales de la torre o soporte físico, las alturas de edificación y torre, y las normativas de mimetizado paisajístico.

```text
┌────────────────────────────────────────────────────────────────────────┐
│ PESTAÑA: TORRE                                                         │
├────────────────────────────────────────────────────────────────────────┤
│ Ubicación de torre (*):  [ OUTDOOR                   ▼ ]               │
│ Clasificación torre (**): [ ROOFTOP                   ▼ ] (Condicional) │
│ Tipo de torre (**):       [ Autosoportada             ▼ ] (Condicional) │
│ Altura de torre (m) (*): [ 30.00                       ] (Decimal)     │
│ Altura edificio (m) (**):[ 12.50                       ] (Condicional) │
│ Mimetizado tipo (*):     [ 5 A 10 METROS             ▼ ]               │
│ Mimetizado (*):          [ Antenas mimetizadas radomo ▼ ] (Filtrado)   │
└────────────────────────────────────────────────────────────────────────┘
```

* **Ubicación de torre (*):** Dropdown con 2 opciones: `INDOOR`, `OUTDOOR`. Dispara la reactividad estructural de la regla [`RN-SIT-025`](../../../01_glosario/reglas_negocio/sites_inventory.md):
  - Si `INDOOR`: `Clasificación de torre` y `Tipo de torre` no aplican; el sistema las deshabilita y limpia sus valores.
  - Si `OUTDOOR`: Se habilitan y pasan a ser **estrictamente obligatorios**.
* **Clasificación de torre (** Condicional):** Dropdown con 3 opciones: `GREENFIELD`, `ROOFTOP`, `MOVIL`. Habilitado y obligatorio únicamente si `Ubicación de torre = OUTDOOR`. Dispara la reactividad de altura según [`RN-SIT-026`](../../../01_glosario/reglas_negocio/sites_inventory.md):
  - Si `GREENFIELD`: `Altura de edificio (m)` se deshabilita y se limpia automáticamente (su valor conceptual es `0.00`).
  - Si `ROOFTOP` o `MOVIL`: `Altura de edificio (m)` se habilita y es **estrictamente obligatoria**.
* **Tipo de torre (** Condicional):** Dropdown con catálogo oficial de 10 opciones: `Autosoportada`, `Mastil`, `Arriostrada`, `Poste`, `Monopolo`, `Ventada`, `Biposte`, `Fast Site`, `Monoposte`, `Templeteada (riendada)`. Obligatorio si `Ubicación de torre = OUTDOOR`.
* **Altura de torre (m) (*):** Input numérico decimal obligatorio con punto como separador (ej: `30.00`).
* **Altura de edificio (m) (** Condicional):** Input numérico decimal obligatorio únicamente para `ROOFTOP` o `MOVIL` ([`RN-SIT-026`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
* **Mimetizado tipo (*):** Dropdown obligatorio con 5 categorías maestras: `NO REQUIERE`, `2 A 5 METROS`, `5 A 10 METROS`, `MAS DE 10 METROS`, `PROVEEDOR DE INFRAESTRUCTURA PASIVA`.
* **Mimetizado (*):** Dropdown selector en cascada subordinado a `Mimetizado tipo` ([`RN-SIT-016`](../../../01_glosario/reglas_negocio/sites_inventory.md)).

---

### 4.3 Pestaña 3: PROPIETARIO

Registra los términos contractuales de arrendamiento y la titularidad desglosada en cinco componentes de infraestructura.

#### A. Sección: Términos Contractuales
* **Tipo de instalación:** Checkboxes múltiples de selección independiente:
  - `[ ] Instalación en Vía Pública`
  - `[ ] Instalación Equipos por Torrero`
* **Tipo de Gerencia:** Dropdown selector opcional (`B2B`, `B2C`).

#### B. Sección: Matriz de Titularidad por Componente
Cada componente gestiona su propia condición jurídica y contractual:

1. **Componente: Infraestructura**
   - *Indicativo Renta (*):* `Con renta`, `Sin renta`.
   - *Tipo de Adquisición (*):* `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`.
   - *Clasificación tercero (** Condicional):* Habilitado y obligatorio únicamente si `Tipo de Adquisición = Tercero` ([`RN-SIT-017`](../../../01_glosario/reglas_negocio/sites_inventory.md)). Opciones: `Persona Natural`, `Persona Jurídica`, `Organismo Gubernamental`, `Sector Defensa`, `Comunidad`.
   - *Razón Social de la Empresa (*):* Dropdown oficial de 30 empresas homologadas (Torreros y operadoras).
2. **Componente: Piso**
   - *Indicativo Renta (*):* `Con renta`, `Sin renta`.
   - *Tipo de Adquisición (*):* `Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`.
   - *Clasificación tercero (** Condicional):* Obligatorio si `Tipo de Adquisición = Tercero` ([`RN-SIT-017`](../../../01_glosario/reglas_negocio/sites_inventory.md)).
   - *Razón Social de la Empresa (*):* Dropdown oficial de empresas y entidades prediales.
   - *Subarrendamiento:* Switch toggle (`Inactivo` por defecto).
3. **Componente: Servidumbre de Paso**
   - *Tipo de Adquisición:* Dropdown opcional (`Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`).
   - *Clasificación tercero (** Condicional):* Habilitado si `Tipo de Adquisición = Tercero`.
4. **Componente: Suministro Eléctrico**
   - *Tipo de Adquisición:* Dropdown opcional (`Propio`, `Torrero`, `OIMR`, `Tercero`, `Operador`).
   - *Razón Social de la Empresa:* Dropdown de empresas proveedoras.
   - *Empresa suministro eléctrico:* Dropdown oficial de 25 empresas concesionarias de distribución eléctrica (ej: `Luz del Sur`, `Enel Distribución Perú`, `SEAL`, `Electrocentro`, `Hidrandina`).
   - *N° de Suministro:* Input de texto con el código de cliente/suministro ante la distribuidora.
   - *Tarifa:* Dropdown con 11 tarifas reguladas (`BT5B`, `BT5`, `BT4`, `MT4`, `MT3`, `BT3`, `MT2`, `BT2`, `CL`, `BT5D`, `BT5A`).
   - *Local S.E.:* Input de texto con la identificación de la subestación eléctrica asociada.
   - *Potencia Contratada:* Input numérico o de texto para la potencia contratada (en kW o kVA).
5. **Componente: Espacio Adicional**
   - *Indicativo Renta:* Dropdown opcional (`Con renta`, `Sin renta`).

---

## 5. Máquina de Estados, Reactividad y Derivaciones

### 5.1 Matriz de Derivación de Situación por Requerimiento de Alta (`RN-SIT-020`)

Esta matriz es vinculante tanto en la reactividad de pantalla del frontend como en la validación de integridad del backend:

| Estado de Requerimiento de Alta | Última Fecha Tráfico | Fecha Inicial P.E.S. | Fecha Trunco | Fecha Baja Sitio *(Sec. Gral)* | Estado Global Resultante | Operatividad Global Resultante |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Por asignar`** | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |
| **`Asignado`** | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |
| **`En proceso B&S`** | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |
| **`Finalizado B&S`** | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |
| **`En proceso de implementación`** | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |
| **`Finalizado implementación`** | 🔓 Opcional | 🔓 **OBLIGATORIO** | ⛔ Bloqueado | ⛔ Bloqueado | `Activo` *(al registrar P.E.S.)* | `Operativo` *(al registrar P.E.S.)* |
| **`Inicio de implementación`** | 🔓 Opcional | 🔓 Opcional | ⛔ Bloqueado | 🔓 Opcional | `Inactivo` | `Inoperativo` |
| **`Trunco en B&S`** | ⛔ Bloqueado | ⛔ Bloqueado | 🔓 Opcional | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |
| **`Trunco en Implementación`** | ⛔ Bloqueado | ⛔ Bloqueado | 🔓 Opcional | ⛔ Bloqueado | `Inactivo` | `Inoperativo` |

### 5.2 Matriz de Reactividad Estructural de Torre (`RN-SIT-025` y `RN-SIT-026`)

| Ubicación de Torre | Clasificación de Torre | Tipo de Torre | Altura de Torre (m) | Altura de Edificio (m) |
| :--- | :--- | :--- | :--- | :--- |
| **`INDOOR`** | ⛔ Deshabilitado / Limpio | ⛔ Deshabilitado / Limpio | 🔓 **Obligatorio** (Decimal) | ⛔ Deshabilitado / Limpio |
| **`OUTDOOR`** | **`GREENFIELD`** | 🔓 **Obligatorio** (10 tipos) | 🔓 **Obligatorio** (Decimal) | ⛔ Deshabilitado / Limpio |
| **`OUTDOOR`** | **`ROOFTOP`** | 🔓 **Obligatorio** (10 tipos) | 🔓 **Obligatorio** (Decimal) | 🔓 **Obligatorio** (Decimal) |
| **`OUTDOOR`** | **`MOVIL`** | 🔓 **Obligatorio** (10 tipos) | 🔓 **Obligatorio** (Decimal) | 🔓 **Obligatorio** (Decimal) |

---

## 6. Reglas de Negocio Vinculadas (Catálogo SSOT)

A continuación se resumen las reglas oficiales que rigen este flujo, centralizadas en [`01_glosario/reglas_negocio/sites_inventory.md`](../../../01_glosario/reglas_negocio/sites_inventory.md):

* **[`RN-SIT-001`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Generación automática de Código Único con prefijo de 2 letras de departamento y número correlativo consecutivo (ej: `LI00012`). Si el departamento no existe, retorna `MSG-SIT-ERR-001`.
* **[`RN-SIT-002`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Situación de un Código Único: Gobernanza de `Estado Global` y `Operatividad Global`. En el alta manual, solo nace activo y operativo si el requerimiento de alta es `Finalizado implementación` con fecha P.E.S. válida.
* **[`RN-SIT-006`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Identificación unívoca de nombre de estación. Si el nombre digitado ya existe en la base de datos, se rechaza la persistencia con `MSG-SIT-ERR-007`.
* **[`RN-SIT-012`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Control de acceso RBAC. La acción de crear un nuevo sitio mediante el botón "NUEVO" requiere el permiso explícito `crear codigo unico`.
* **[`RN-SIT-013`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Formato decimal estricto en coordenadas con separador de punto (`.`). No admite comas ni letras; emite `MSG-SIT-ERR-006` en caso de error.
* **[`RN-SIT-014`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Cascada jerárquica territorial: Departamento $\rightarrow$ Provincia $\rightarrow$ Distrito $\rightarrow$ Centro Poblado. Al cambiar un nivel superior, se limpian los selectores inferiores.
* **[`RN-SIT-015`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Autocálculo territorial de Código Ubigeo de 10 dígitos y Tipo de Zona (`URBANA` o `RURAL`) en modo solo lectura al seleccionar Centro Poblado.
* **[`RN-SIT-016`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Dependencia de Mimetizado: El selector `Mimetizado` filtra sus opciones según el valor de `Mimetizado tipo`. Si es `NO REQUIERE`, se fija en `NO APLICA`.
* **[`RN-SIT-017`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Habilitación condicional de `Clasificación tercero` en componentes de la pestaña Propietario únicamente cuando `Tipo de Adquisición = Tercero`.
* **[`RN-SIT-018`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Validación integral multi-pestaña transversal al presionar "GUARDAR". Si falta algún campo obligatorio en cualquiera de las 3 pestañas, se bloquea el envío y se emite `MSG-SIT-ERR-005`.
* **[`RN-SIT-020`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Comportamiento reactivo de habilitación de fechas y derivación de estados según `Estado de Requerimiento de Alta`.
* **[`RN-SIT-024`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Requerimiento condicional de sección `Estación Móvil` exclusivamente para tipologías celulares (`EB`/`EBC` y `HBTS`).
* **[`RN-SIT-025`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Reactividad de `Clasificación de torre` y `Tipo de torre` según `Ubicación de torre` (`INDOOR` vs `OUTDOOR`).
* **[`RN-SIT-026`](../../../01_glosario/reglas_negocio/sites_inventory.md):** Obligatoriedad condicional de `Altura de edificio (m)` para clasificaciones `ROOFTOP` y `MOVIL`, y formato decimal en metros para alturas.

---

## 7. Catálogo Oficial de Mensajes del Flujo

| Código Oficial | Categoría | Texto Oficial del Mensaje | Evento Disparador / Contexto de Uso |
| :--- | :--- | :--- | :--- |
| **`MSG-SIT-SUC-001`** | Éxito | `El Código Único {nombre_estacion} ha sido registrado exitosamente.` | Persistencia conforme en backend y retorno `201 Created`. Se muestra en toast verde. |
| **`MSG-SIT-ERR-001`** | Error | `El departamento {nombre_departamento} no existe en el maestro de departamentos.` | Validación backend al inferir prefijo para el correlativo de Código Único (`RN-SIT-001`). |
| **`MSG-SIT-ERR-005`** | Validación | `Existen campos obligatorios vacíos o con formato inválido. Por favor, revise las pestañas marcadas en rojo.` | Validación transversal al presionar "GUARDAR" con campos incompletos (`RN-SIT-018`). |
| **`MSG-SIT-ERR-006`** | Validación | `Las coordenadas geográficas deben ser números decimales válidos con punto decimal (ej: -12.046374).` | Coordenadas con formato no admitido (comas, caracteres alfanuméricos) (`RN-SIT-013`). |
| **`MSG-SIT-ERR-007`** | Error | `El nombre de estación {nombre_estacion} ya existe en el inventario. Debe asignar un nombre unívoco.` | Rechazo backend por duplicidad de nombre de estación (`RN-SIT-006`). |
| **`MSG-SIT-ERR-008`** | Validación | `Para el estado Finalizado implementación es obligatorio registrar la Fecha Inicial de Puesta en Servicio (P.E.S.).` | Intento de guardado en estado finalizado sin fecha P.E.S. (`RN-SIT-020`). |
| **`MSG-SIT-CNF-001`** | Confirmación | `¿Está seguro de que desea cancelar? Los datos ingresados en el formulario se perderán.` | Presionar "CANCELAR" o la cruz `✖` habiendo datos digitados en el formulario modal. |

---

## 8. Especificación de Contrato API REST (Arquitectura Target AWS)

### 8.1 Endpoint de Creación
* **Método HTTP:** `POST`
* **Ruta:** `/api/v1/sitios`
* **Microservicio:** `ms-sitios-inventory`
* **Seguridad:** `Authorization: Bearer <JWT>` (Scope requerido: `sitios:crear` o permiso `crear codigo unico`)
* **Cabeceras Obligatorias:**
  - `Content-Type: application/json`
  - `X-Correlation-Id: <UUID>`

### 8.2 Estructura del Payload de Entrada (Request Body)

```json
{
  "resumen": {
    "estacionGeneral": {
      "nombreEstacion": "CIUDAD_BLANCA_1",
      "tipoEstacion": "EBC",
      "codigoMtc": "MTC-AQP-0042",
      "medioTx": "FIBRA ÓPTICA",
      "tipoAdquisicion": "Propio",
      "propietarioServicio": "INTEGRATEL PERU S.A.A.",
      "fechaBajaSitio": null,
      "codigoUnicoSimilar": false,
      "reubicacion": false,
      "ranSharing": false
    },
    "estacionMovil": {
      "estadoRequerimientoAlta": "Finalizado implementación",
      "ultimaFechaTrafico": "2026-09-01",
      "fechaInicialPes": "2026-09-10",
      "fechaTrunco": null
    },
    "ubicacion": {
      "direccion": "Av. Aviación Km 6.5, Cerro Colorado",
      "latitud": -16.354891,
      "longitud": -71.568423,
      "departamentoId": "AREQUIPA",
      "provinciaId": "AREQUIPA",
      "distritoId": "CERRO COLORADO",
      "centroPobladoId": "0401040001",
      "msnm": 2325,
      "alrededorPenal": false
    }
  },
  "torre": {
    "ubicacionTorre": "OUTDOOR",
    "clasificacionTorre": "ROOFTOP",
    "tipoTorre": "Autosoportada",
    "alturaTorreMetros": 30.00,
    "alturaEdificioMetros": 12.50,
    "mimetizadoTipo": "5 A 10 METROS",
    "mimetizado": "Antenas mimetizadas con radomos, tanque de agua, fachada, mástiles tubulares y antenas trisector"
  },
  "propietario": {
    "terminosContractuales": {
      "instalacionViaPublica": false,
      "instalacionEquiposTorrero": true,
      "tipoGerencia": "B2B"
    },
    "componentes": {
      "infraestructura": {
        "indicativoRenta": "Con renta",
        "tipoAdquisicion": "Torrero",
        "clasificacionTercero": null,
        "razonSocialEmpresa": "TORRES ANDINAS S.A.C."
      },
      "piso": {
        "indicativoRenta": "Con renta",
        "tipoAdquisicion": "Tercero",
        "clasificacionTercero": "Persona Natural",
        "razonSocialEmpresa": "INMOBILIARIA DEL SUR S.A.",
        "subarrendamiento": false
      },
      "servidumbrePaso": {
        "tipoAdquisicion": "Tercero",
        "clasificacionTercero": "Comunidad"
      },
      "suministroElectrico": {
        "tipoAdquisicion": "Propio",
        "razonSocialEmpresa": "SEAL",
        "empresaSuministro": "SEAL",
        "numeroSuministro": "74839201",
        "tarifa": "BT5B",
        "localSe": "SE-CONO-NORTE",
        "potenciaContratada": "25.0 kW"
      },
      "espacioAdicional": {
        "indicativoRenta": "Sin renta"
      }
    }
  }
}
```

### 8.3 Respuestas HTTP del Microservicio
* **`201 Created`:** Persistencia exitosa. Retorna el objeto del sitio con su `codigoUnico` generado (ej: `AR00045`), `estadoGlobal: "Activo"`, `operatividadGlobal: "Operativo"` y mensaje `MSG-SIT-SUC-001`.
* **`400 Bad Request`:** Error de validación de sintaxis (coordenadas inválidas `MSG-SIT-ERR-006`, departamento no reconocido `MSG-SIT-ERR-001`).
* **`409 Conflict`:** Colisión de unicidad (nombre de estación ya registrado en base de datos `MSG-SIT-ERR-007`).
* **`422 Unprocessable Entity`:** Inconsistencia de reglas de negocio (ej: `Finalizado implementación` sin fecha P.E.S. obligatoria `MSG-SIT-ERR-008`).

---

## 9. Trazabilidad con Historias de Usuario Derivadas

Este documento de contexto y flujo de proceso constituye la **fuente única de verdad (SSOT)** funcional para las siguientes historias de usuario del framework Docs-as-Code:

1. **[`HU-SIT-003` - Creación manual de Código Único de Sitio desde Formulario](../../../04_borradores/HU-SIT-003/HU-SIT-003-input.md):**  
   Historia de usuario hija de implementación que especifica de forma atómica la experiencia de usuario, validaciones visuales del modal y contratos específicos de frontend para este flujo.
2. **`HU-SIT-001` - Grilla Principal de Códigos Únicos:**  
   Historia antecedente que contiene la barra de acciones superior donde se ubica el botón primario "NUEVO" y la tabla donde se renderiza el registro recién creado.
3. **`HU-SIT-002` - Consulta y Visualización de Ficha de Código Único:**  
   Historia subsecuente que permite inspeccionar en detalle el registro persistido tras su navegación en grilla.
4. **Catálogo Maestro de Selectores:**  
   [`02_contexto/sites_inventory/catalogo_selectores_formulario_codigos_unicos.md`](../catalogo_selectores_formulario_codigos_unicos.md) define los 16 catálogos maestros que alimentan los dropdowns de este flujo.
