---
flow_id: "FLUJO-HUB-012"
name: "Flujo Oficial de Negocio: Mantenimiento Rango UIP de Partidas"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-085"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "PartidaXRangoUip/main"
  permission_db_id: 442
  controller: "controllers/cf_pqt_mantenimiento/C_mant_partida_x_rango_uip.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
---

# Flujo Oficial de Negocio: Mantenimiento Rango UIP de Partidas (`PartidaXRangoUip/main`)

> **Identificador del Flujo:** `FLUJO-HUB-012`  
> **Propósito:** Gestión, parametrización y control operacional de la asignación entre el catálogo maestro de partidas de mano de obra y los rangos UIP para proyectos paquetizados de Red Fija.  
> **Ruta Legacy de Acceso:** `PartidaXRangoUip/main` (Permiso DB: 442 - Mantenimiento Rango UIP de partidas)  
> **Dominio:** Red Fija / Mantenimiento y Preciarios (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Gestión, parametrización y control operacional de la vinculación entre el catálogo maestro de partidas de mano de obra y los rangos de Unidades de Importe de Partida (UIP). El proceso garantiza que las partidas de obra cuenten con topes y rangos de valuación vigentes para la liquidación tarifaria y control presupuestal de obras fijas.

### 1.2 Alcance
Aplica a la consulta, creación, actualización y eliminación de la relación Partida x Rango UIP desde la consola de mantenimiento `PartidaXRangoUip/main`, abarcando la validación de no duplicidad, selección de catálogos y auditoría de cambios.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Especialista en Costos y Partidas | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Vinculación de Partida a Rango UIP Objetivo** | **A / R** | C | **S** |
| **2. Consulta de Asignaciones y Catálogo Vigente** | I | **A / R** | **S** |
| **3. Validación de Unicidad y Ausencia de Duplicados** | I | I | **A / R** |
| **4. Desvinculación e Inactivación Auditada** | **A / R** | C | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `442` (Mantenimiento Rango UIP de partidas) asignado en su rol RBAC.
* **Existencia de Insumos Base:** Existencia previa de catálogo de partidas de mano de obra y catálogo maestro de rangos UIP activos (`FLUJO-HUB-011`).

### 2.2 Catálogos de Dominio
* **Catálogo de Estados Operacionales:**
  - `ACTIVO [1]`
  - `INACTIVO [0]`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Asignación de Partidas a Rangos UIP
1. **Acceso a la Consola:** El usuario accede a la consola de administración mediante la ruta `PartidaXRangoUip/main` con Permiso DB `442`.
2. **Carga de Matriz de Asignaciones:** El sistema despliega la relación consolidada de partidas de obra vinculadas a sus respectivos rangos UIP, con código, descripción, denominación de rango y estado.
3. **Registro / Modificación de Asociación:** El operador abre el formulario modal `#mdlPartidaXRangoUIP`, selecciona la partida (`cmbPartida`) y el rango UIP objetivo (`cmbRango`).
4. **Validación y Persistencia:** El sistema valida la selección de ambos parámetros obligatorios y comprueba la regla de no duplicidad (`RN-FIJ-017`). Si no existe traslape ni duplicado previo, persiste la vinculación en el catálogo maestro y refresca la bandeja.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_user ["Actor: Especialista en Costos y Partidas"]
        A(["🟢 Inicio: Acceso a Consola Partida x Rango UIP (PartidaXRangoUip/main)"]) --> act_cargar["📋 Consultar Matriz de Partidas y Rangos UIP Asignados"]
        act_cargar --> act_decision{"❓ Acción Seleccionada"}
        
        act_decision -- "Registrar Nueva Vinculación" --> form_crear["📝 Abrir Modal de Vinculación (#mdlPartidaXRangoUIP)"]
        act_decision -- "Modificar Rango Asignado" --> form_editar["📝 Cargar Asignación Existente en Modal"]
        act_decision -- "Retirar Vinculación" --> act_baja["🗑️ Confirmar Retiro de Asignación"]
        
        form_crear --> sel_datos["✏️ Seleccionar Código de Partida y Rango UIP Objetivo"]
        form_editar --> sel_datos
        sel_datos --> cmd_guardar["💾 Ejecutar Guardado (#btnSavePartidaXRangoUIP)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Servicios Transaccionales)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 442"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_load["📊 Carga Inicial de Registros"]

        cmd_guardar --> val_req{"❓ ¿Partida y Rango Seleccionados?"}
        val_req -- "No" --> err_req["🔴 Notificación: Seleccione partida y rango UIP obligatorios"]
        val_req -- "Sí" --> val_dup{"❓ ¿Asociación Partida-Rango Duplicada?"}
        val_dup -- "Sí" --> err_dup["🔴 Notificación: La partida ya cuenta con este rango UIP asignado"]
        val_dup -- "No" --> proc_save["💾 Registrar Asociación en Catálogo Maestro"]
        proc_save --> ok_save["🟢 Notificación: Asociación de Partida y Rango guardada con éxito"]
        ok_save --> proc_load
        
        act_baja --> proc_baja["🔄 Inactivación de Asignación Partida-Rango en BD"]
        proc_baja --> proc_load
    end

    proc_load --> F(["🔴 Fin de Operación"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Especialista en Costos
    participant UI as Consola Web (v_mant_partida_x_rango_uip)
    participant CTRL as Controlador C_mant_partida_x_rango_uip
    participant MDL as Modelo Partida x Rango UIP
    participant DB as Base de Datos Aurora

    U->>UI: 1. Navega a PartidaXRangoUip/main
    UI->>CTRL: 2. Petición de carga de consola
    CTRL->>CTRL: 3. Valida Permiso DB 442 asignado
    alt Sin Permiso RBAC 442
        CTRL-->>UI: Redirige a Login
    else Con Permiso RBAC 442
        CTRL-->>UI: Renderiza vista de mantenimiento
    end

    UI->>CTRL: 4. Solicitar listado de asociaciones y catálogos
    CTRL->>MDL: 5. Consultar asignaciones vigentes y catálogos
    MDL->>DB: 6. Consulta de registros de partidas y rangos
    DB-->>MDL: 7. Dataset consolidado
    MDL-->>CTRL: 8. Relación consolidada
    CTRL-->>UI: 9. Responde datos para grilla y combos selectores

    U->>UI: 10. Selecciona partida, rango y pulsa Guardar (#btnSavePartidaXRangoUIP)
    UI->>CTRL: 11. Solicitar registro de asociación (partida, rango)
    CTRL->>CTRL: 12. Validar campos requeridos y regla de unicidad
    alt Parámetros inválidos o asignación duplicada
        CTRL-->>UI: Notifica mensaje de error de validación
    else Validación Conforme
        CTRL->>MDL: 13. Persistir relación partida x rango
        MDL->>DB: 14. Guardar registro en base de datos
        DB-->>MDL: 15. Confirmación de persistencia
        MDL-->>CTRL: 16. Transacción completada con éxito
        CTRL-->>UI: 17. Confirmación de guardado y recarga de grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `cmbPartida` | Selector Desplegable | Catálogo Maestro de Partidas | Permite seleccionar la partida de mano de obra a vincular. Obligatorio. |
| `cmbRango` | Selector Desplegable | Catálogo Maestro de Rangos UIP | Permite seleccionar el rango tarifario UIP objetivo. Obligatorio. |
| `#btnSavePartidaXRangoUIP` | Botón de Acción | Disparador de Guardado | Valida selección y ejecuta la persistencia de la asociación. |
| `tblPartidasXRangoUIP` | Grilla Datatable | Catálogo Partida x Rango | Despliega registros de asignación con código, descripción, rango y acciones. |
| `#mdlPartidaXRangoUIP` | Ventana Modal | Diálogo Emergente | Contenedor para parametrizar la relación partida x rango UIP. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 442 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Selección de partida o rango ausente | `MSG-FIJ-002` | `Validation JS / Missing Selection` | Mantenimiento / Partidas | Bloqueo preventivo en formulario y alerta | "Seleccione una partida y un rango UIP obligatorios" |
| Vinculación partida-rango ya existente | `MSG-FIJ-003` | `Duplicate Association Conflict` | Mantenimiento / Partidas | Rechazo transaccional | "La partida seleccionada ya cuenta con una vinculación activa a este rango UIP" |
| Sesión de usuario expirada | `MSG-FIJ-004` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 442 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Trazabilidad y Auditoría Transaccional | Todo registro o desvinculación de partida x rango almacena usuario y marca temporal. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-017` | Unicidad de Vinculación Partida-Rango | Una partida de mano de obra no puede tener más de una vinculación activa con el mismo rango UIP. | REGISTRO NUEVO | ASIGNADO |
| `RN-FIJ-018` | Inactivación Auditada de Rangos | La desvinculación de un rango UIP inhabilita la partida para valorización por dicho tramo. | ACTIVO | INACTIVO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Mantenimiento de Partidas asociadas a Rangos UIP [HU-FIJ-085]
* **Propósito Operativo:** Parametrizar, consultar y mantener la vinculación operativa entre partidas de mano de obra y rangos tarifarios UIP para proyectos de Red Fija paquetizados, garantizando unicidad y reglas de baremación.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `442`. Selección de partida (`cmbPartida`) y rango UIP (`cmbRango`) en formulario modal.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `442` para acceso y modificación (`RN-GLO-001`).
  - Validación de que la partida seleccionada no posea duplicidad en el rango indicado (`RN-FIJ-017`).
  - Registro de auditoría transaccional de usuario y fecha de asignación (`RN-GLO-002`).
  - Control de desvinculación o baja lógica auditada (`RN-FIJ-018`).
* **Resultado y Efecto de Negocio:** Asignaciones operacionales vigentes y consistentes entre partidas y rangos tarifarios UIP, permitiendo una valorización transparente.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_mant_partida_x_rango_uip.php` (`index`, `getPartidasXRangoUIP`, `savePartidaXRangoUIP`, `deletePartidaXRangoUIP`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las vinculaciones de partida x rango son consumidas directamente por los módulos de cálculo de valorización paquetizada, cotización Sisego y generación de actas de certificación de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el especialista cuenta con Permiso DB `442`, *cuando* selecciona una partida válida y un rango UIP sin conflicto y pulsa Guardar, *entonces* el sistema registra la asociación, la presenta en la grilla y confirma el guardado.
* **Escenario de Excepción / Bloqueo:** *Dado que* el usuario intenta asociar una partida a un rango al que ya está vinculada, *cuando* pulsa Guardar, *entonces* el sistema bloquea la operación y notifica la duplicidad sin modificar la base de datos.
