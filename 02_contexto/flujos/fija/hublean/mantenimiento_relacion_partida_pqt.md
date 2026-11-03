---
flow_id: "FLUJO-HUB-013"
name: "Flujo Oficial de Negocio: Mantenimiento Relación por Partida Pqt"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-086"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "RelacionXPartidaPqt/main"
  permission_db_id: 441
  controller: "controllers/cf_pqt_mantenimiento/C_mant_relacion_partida_pqt.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-019"
---

# Flujo Oficial de Negocio: Mantenimiento Relación por Partida Pqt (`RelacionXPartidaPqt/main`)

> **Identificador del Flujo:** `FLUJO-HUB-013`  
> **Propósito:** Gestión, homologación y control operacional de la relación entre partidas de mano de obra y los paquetes de mantenimiento por proyecto y subproyecto para obras paquetizadas.  
> **Ruta Legacy de Acceso:** `RelacionXPartidaPqt/main` (Permiso DB: 441 - Mantenimiento Relacion por Partida Pqt)  
> **Dominio:** Red Fija / Mantenimiento y Preciarios (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Gestión, homologación y control operacional de la relación entre partidas de mano de obra y los paquetes de mantenimiento por proyecto y subproyecto. El proceso parametriza la asignación de partidas a paquetes de actividades, garantizando la correcta homologación tarifaria y la valorización automatizada de proyectos paquetizados.

### 1.2 Alcance
Aplica a la consulta, vinculación en cascada, actualización y desvinculación o inactivación de partidas por paquete de subproyecto desde la consola `RelacionXPartidaPqt/main`, abarcando la validación de combinatoria, selección de catálogos y trazabilidad operacional.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Gestor de Homologación de Partidas | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Parametrización en Cascada Proyecto/Subproyecto/Partida** | **A / R** | C | **S** |
| **2. Consulta de Matriz de Homologación Vigente** | I | **A / R** | **S** |
| **3. Validación de Combinatoria y No Duplicidad** | I | I | **A / R** |
| **4. Modificación de Estado e Inactivación Auditada** | **A / R** | C | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `441` (Mantenimiento Relacion por Partida Pqt) asignado en su rol RBAC.
* **Existencia de Insumos Base:** Existencia de proyectos y subproyectos registrados en el catálogo maestro (`FLUJO-HUB-017`) y partidas paquetizadas activas.

### 2.2 Catálogos de Dominio
* **Catálogo de Estados Operacionales:**
  - `ACTIVO [1]`
  - `INACTIVO [0]`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Configuración de Relaciones Partida-Paquete
1. **Acceso a la Consola:** El usuario accede a la consola a través de la ruta `RelacionXPartidaPqt/main` con Permiso DB `441`.
2. **Carga de Matriz de Relaciones:** El sistema despliega la grilla consolidada de partidas asociadas a paquetes por proyecto y subproyecto.
3. **Selección en Cascada y Asociación:** El operador abre `#mdlRelacionXPartidaPQT`, selecciona el Proyecto (`selectProyecto`), lo cual filtra en cascada los Subproyectos (`selectSubproyecto`), selecciona la actividad (`txtIdActividad`) y la partida.
4. **Validación y Persistencia:** El sistema valida la selección de todos los catálogos y comprueba la regla de combinatoria única (`RN-FIJ-019`). Si no existe registro duplicado para la tripleta proyecto-subproyecto-partida, persiste la asignación y actualiza la grilla.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_user ["Actor: Gestor de Homologación de Partidas"]
        A(["🟢 Inicio: Consola de Relación Partida Paquetizada (RelacionXPartidaPqt/main)"]) --> act_cargar["📋 Consultar Matriz de Partidas Vinculadas a Paquetes"]
        act_cargar --> act_decision{"❓ Acción Seleccionada"}
        
        act_decision -- "Vincular Partida a Paquete" --> form_crear["📝 Abrir Modal de Homologación (#mdlRelacionXPartidaPQT)"]
        act_decision -- "Modificar o Inactivar" --> form_editar["📝 Cargar Asignación Existente en Modal"]
        act_decision -- "Retirar Vinculación" --> act_baja["🗑️ Confirmar Desvinculación de Partida"]
        
        form_crear --> sel_cascada["✏️ Seleccionar Proyecto, Subproyecto en Cascada y Partida"]
        form_editar --> sel_cascada
        sel_cascada --> cmd_guardar["💾 Ejecutar Guardado (#btnSaveRelacionXPartidaPQT)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Servicios Transaccionales)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 441"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_load["📊 Carga Inicial de Registros"]

        cmd_guardar --> val_req{"❓ ¿Proyecto, Subproyecto y Partida Completos?"}
        val_req -- "No" --> err_req["🔴 Notificación: Seleccione proyecto, subproyecto y partida válidos"]
        val_req -- "Sí" --> val_dup{"❓ ¿Combinatoria ya Existente en Subproyecto?"}
        val_dup -- "Sí" --> err_dup["🔴 Notificación: La partida ya se encuentra vinculada a este paquete"]
        val_dup -- "No" --> proc_save["💾 Registrar Asociación en Catálogo Maestro"]
        proc_save --> ok_save["🟢 Notificación: Relación guardada exitosamente"]
        ok_save --> proc_load
        
        act_baja --> proc_baja["🔄 Inactivación de Asignación en BD"]
        proc_baja --> proc_load
    end

    proc_load --> F(["🔴 Fin de Operación"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Homologación
    participant UI as Consola Web (v_mant_relacion_partida_pqt)
    participant CTRL as Controlador C_mant_relacion_partida_pqt
    participant MDL as Modelo de Relación Partida Pqt
    participant DB as Base de Datos Aurora

    U->>UI: 1. Navega a RelacionXPartidaPqt/main
    UI->>CTRL: 2. Petición de acceso al módulo de homologación
    CTRL->>CTRL: 3. Valida Permiso DB 441 asignado
    alt Sin Permiso RBAC 441
        CTRL-->>UI: Redirige a Login
    else Con Permiso RBAC 441
        CTRL-->>UI: Renderiza vista de mantenimiento
    end

    UI->>CTRL: 4. Solicitar datos de proyectos y relaciones activas
    CTRL->>MDL: 5. Consultar matriz de relaciones y proyectos
    MDL->>DB: 6. Consulta de registros vigentes
    DB-->>MDL: 7. Dataset consolidado
    MDL-->>CTRL: 8. Relación consolidada
    CTRL-->>UI: 9. Responde datos para grilla y selector de proyectos

    U->>UI: 10. Selecciona proyecto para filtro en cascada
    UI->>CTRL: 11. Solicitar subproyectos asociados al proyecto
    CTRL->>MDL: 12. Consultar subproyectos por proyecto
    MDL->>DB: 13. Filtrar subproyectos vigentes
    DB-->>MDL: 14. Lista de subproyectos
    MDL-->>CTRL: 15. Subproyectos filtrados
    CTRL-->>UI: 16. Poblar selector desplegable selectSubproyecto

    U->>UI: 17. Selecciona partida, actividad y pulsa Guardar (#btnSaveRelacionXPartidaPQT)
    UI->>CTRL: 18. Solicitar guardado de relación partida-paquete
    CTRL->>CTRL: 19. Validar consistencia y regla de no duplicidad
    alt Parámetros incompletos o combinatoria duplicada
        CTRL-->>UI: Notifica mensaje de error de validación
    else Validación Conforme
        CTRL->>MDL: 20. Persistir relación en catálogo maestro
        MDL->>DB: 21. Guardar registro en base de datos
        DB-->>MDL: 22. Confirmación de persistencia
        MDL-->>CTRL: 23. Transacción completada con éxito
        CTRL-->>UI: 24. Confirmación de guardado y actualización de grilla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `selectProyecto` | Selector Desplegable | Catálogo Maestro de Proyectos | Filtra y carga dinámicamente los subproyectos asociados en cascada. |
| `selectSubproyecto` | Selector Desplegable | Catálogo Maestro de Subproyectos | Depende de la selección de proyecto. Obligatorio. |
| `txtIdActividad` | Selector / Entrada | Catálogo de Actividades Pqt | Identificador del paquete de actividad técnica. Obligatorio. |
| `#btnSaveRelacionXPartidaPQT` | Botón de Acción | Disparador de Guardado | Valida parámetros y ejecuta la persistencia de la relación. |
| `tblRelacionXPartidaPQT` | Grilla Datatable | Catálogo Partida x Paquete | Despliega relaciones vigentes con proyecto, subproyecto, partida y acciones. |
| `#mdlRelacionXPartidaPQT` | Ventana Modal | Diálogo Emergente | Contenedor para asociar la partida al paquete de mantenimiento. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 441 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Proyecto o subproyecto no seleccionados | `MSG-FIJ-002` | `Validation JS / Missing Hierarchy` | Mantenimiento / Partidas | Bloqueo preventivo en formulario y alerta | "Seleccione proyecto, subproyecto, paquete de actividad y partida válidos" |
| Relación partida-paquete ya existente | `MSG-FIJ-003` | `Duplicate Combination Conflict` | Mantenimiento / Partidas | Rechazo transaccional | "La partida seleccionada ya se encuentra vinculada a este paquete de mantenimiento" |
| Sesión de usuario expirada | `MSG-FIJ-004` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 441 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Trazabilidad y Auditoría Transaccional | Todo registro o modificación de relación partida-paquete registra usuario y marca temporal. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-019` | Unicidad de Partida por Paquete | Una partida no puede tener más de una vinculación activa en el mismo paquete de mantenimiento de un subproyecto. | REGISTRO NUEVO | ASIGNADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Configuración de Relación de Partidas a Paquetes [HU-FIJ-086]
* **Propósito Operativo:** Parametrizar, consultar y mantener la homologación entre partidas de mano de obra y paquetes de mantenimiento por proyecto y subproyecto de Red Fija, validando consistencia en cascada y unicidad de combinatoria.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `441`. Selección en cascada de proyecto (`selectProyecto`), subproyecto (`selectSubproyecto`), actividad y partida.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `441` para acceso y modificación (`RN-GLO-001`).
  - Filtrado relacional en cascada de subproyectos dependientes del proyecto seleccionado.
  - Validación de combinatoria única para evitar registros duplicados (`RN-FIJ-019`).
  - Registro de auditoría transaccional de usuario y marca de tiempo (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Matriz de homologación de partidas por paquete de mantenimiento actualizada, asegurando la valorización precisa en obras paquetizadas.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_mant_relacion_partida_pqt.php` (`index`, `getRelacionXPartidaPQT`, `saveRelacionXPartidaPQT`, `deleteRelacionXPartidaPQT`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las homologaciones de partida x paquete alimentan directamente la generación de presupuestos de mantenimiento, certificación de actas paquetizadas y control de liquidaciones O&M.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el gestor cuenta con Permiso DB `441`, *cuando* selecciona proyecto, subproyecto, actividad y partida sin duplicidad previa y pulsa Guardar, *entonces* el sistema registra la relación, la agrega a la grilla y confirma el guardado.
* **Escenario de Excepción / Bloqueo:** *Dado que* el usuario intenta asociar una partida ya vinculada al mismo paquete y subproyecto, *cuando* pulsa Guardar, *entonces* el sistema bloquea la operación y notifica la advertencia de duplicidad sin alterar la BD.
