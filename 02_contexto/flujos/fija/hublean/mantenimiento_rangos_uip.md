---
flow_id: "FLUJO-HUB-011"
name: "Flujo Oficial de Negocio: Mantenimiento de Rangos UIP Paquetizado"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-084"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "RangoUip/main"
  permission_db_id: 443
  controller: "controllers/cf_pqt_mantenimiento/C_mant_rango_uip.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
---

# Flujo Oficial de Negocio: Mantenimiento de Rangos UIP Paquetizado (`RangoUip/main`)

> **Identificador del Flujo:** `FLUJO-HUB-011`  
> **Propósito:** Gestión, parametrización y control operacional del catálogo maestro de Rangos UIP (Unidades de Importe de Partida) para proyectos paquetizados de Red Fija.  
> **Ruta Legacy de Acceso:** `RangoUip/main` (Permiso DB: 443 - Mantenimiento de Rangos UIP Paquetizado)  
> **Dominio:** Red Fija / Mantenimiento y Preciarios (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Gestión, parametrización y control operacional del catálogo maestro de Rangos UIP (Unidades de Importe de Partida) para proyectos paquetizados. El proceso permite establecer los umbrales numéricos de inicio y fin de cada tramo tarifario, garantizando la correcta clasificación y valorización de partidas de obra fija.

### 1.2 Alcance
Aplica a la consulta, creación, actualización y desvinculación o inactivación de los Rangos UIP desde la consola de administración `RangoUip/main`, abarcando la validación de umbrales numéricos, prevención de solapamientos y auditoría transaccional.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Administrador de Preciarios y Tarifas | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Parametrización de Límites Inicial y Final UIP** | **A / R** | C | **S** |
| **2. Consulta de Escala Tarifaria y Rangos Activos** | I | **A / R** | **S** |
| **3. Validación de No Solapamiento y Persistencia** | I | I | **A / R** |
| **4. Inactivación / Modificación de Tramos UIP** | **A / R** | C | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `443` (Mantenimiento de Rangos UIP Paquetizado) asignado en su rol RBAC.
* **Consistencia de Datos:** Umbrales numéricos en moneda nacional (PEN) o unidades estándar de baremación UIP.

### 2.2 Catálogos de Dominio
* **Catálogo de Estados Operacionales:**
  - `ACTIVO [1]`
  - `INACTIVO [0]`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Mantenimiento de Rangos UIP
1. **Acceso a la Consola:** El usuario accede a la consola de administración a través de la ruta `RangoUip/main` con Permiso DB `443`.
2. **Carga del Catálogo Maestro:** El sistema consulta y despliega la matriz consolidada de rangos UIP registrados con sus límites inferior, superior, descripción y estado operacional.
3. **Registro / Edición de Rango:** El operador abre el formulario modal `#mdlRangoUIP`, ingresa o modifica el umbral de inicio (`txtRangoInicio`), umbral de fin (`txtRangoFin`) y descripción (`txtDescripcion`).
4. **Validación y Guardado:** El sistema verifica que los campos obligatorios estén completos, que el rango final sea estrictamente mayor al inicial (`RN-FIJ-015`) y que no exista solapamiento con otros tramos vigentes (`RN-FIJ-016`). Al validar positivamente, persiste la configuración en el catálogo maestro y refresca la bandeja.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_admin ["Actor: Administrador de Preciarios y Tarifas"]
        A(["🟢 Inicio: Consola Mantenimiento de Rangos UIP (RangoUip/main)"]) --> act_cargar["📋 Consultar Matriz Consolidada de Rangos UIP Configurados"]
        act_cargar --> act_decision{"❓ Acción Seleccionada"}
        
        act_decision -- "Crear Nuevo Rango" --> form_crear["📝 Abrir Modal de Registro (#mdlRangoUIP)"]
        act_decision -- "Editar Rango" --> form_editar["📝 Cargar Umbrales Existentes en Modal"]
        act_decision -- "Inactivar Rango" --> act_baja["🗑️ Confirmar Retiro de Rango UIP"]
        
        form_crear --> inp_datos["✏️ Ingresar Umbral Inicial, Umbral Final y Descripción"]
        form_editar --> inp_datos
        inp_datos --> cmd_guardar["💾 Ejecutar Guardado de Rango UIP (#btnSaveRangoUIP)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Servicios Transaccionales)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 443"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_load["📊 Carga Inicial de Registros"]

        cmd_guardar --> val_req{"❓ ¿Campos Obligatorios Completos?"}
        val_req -- "No" --> err_req["🔴 Notificación: Ingrese valores válidos de rango y descripción"]
        val_req -- "Sí" --> val_umbrales{"❓ ¿Rango Fin > Rango Inicio y Sin Solapamiento?"}
        val_umbrales -- "No" --> err_solap["🔴 Notificación: El rango final debe ser mayor y sin solapamientos"]
        val_umbrales -- "Sí" --> proc_save["💾 Registrar Nuevo Rango UIP en Catálogo Maestro"]
        proc_save --> ok_save["🟢 Notificación: Rango UIP guardado correctamente"]
        ok_save --> proc_load
        
        act_baja --> proc_baja["🔄 Inactivación de Rango UIP en BD"]
        proc_baja --> proc_load
    end

    proc_load --> F(["🔴 Fin de Operación"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Administrador de Preciarios
    participant UI as Consola Web (v_mant_rango_uip)
    participant CTRL as Controlador C_mant_rango_uip
    participant MDL as Modelo de Mantenimiento UIP
    participant DB as Base de Datos Aurora

    U->>UI: 1. Navega a RangoUip/main
    UI->>CTRL: 2. Petición de carga inicial de vista
    CTRL->>CTRL: 3. Valida Permiso DB 443 asignado
    alt Sin Permiso RBAC 443
        CTRL-->>UI: Redirige a Login
    else Con Permiso RBAC 443
        CTRL-->>UI: Renderiza vista de mantenimiento
    end

    UI->>CTRL: 4. Solicitar listado maestro de rangos UIP
    CTRL->>MDL: 5. Consultar rangos vigentes
    MDL->>DB: 6. Consulta de registros de rangos configurados
    DB-->>MDL: 7. Dataset de tramos y umbrales
    MDL-->>CTRL: 8. Relación de rangos UIP
    CTRL-->>UI: 9. Responde listado para tabla consolidada

    U->>UI: 10. Ingresa datos de rango y pulsa Guardar (#btnSaveRangoUIP)
    UI->>CTRL: 11. Solicitar guardado de rango UIP (inicio, fin, descripción)
    CTRL->>CTRL: 12. Validar consistencia numérica y ausencia de solapamiento
    alt Umbrales inválidos o solapados
        CTRL-->>UI: Notifica mensaje de error de validación
    else Validación Conforme
        CTRL->>MDL: 13. Persistir rango UIP
        MDL->>DB: 14. Guardar registro en catálogo maestro
        DB-->>MDL: 15. Confirmación de guardado
        MDL-->>CTRL: 16. Transacción completada
        CTRL-->>UI: 17. Confirmación de guardado y actualización de bandeja
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `txtRangoInicio` | Entrada Numérica | Formulario modal `#mdlRangoUIP` | Umbral inferior del rango tarifario UIP. Obligatorio, mayor o igual a cero. |
| `txtRangoFin` | Entrada Numérica | Formulario modal `#mdlRangoUIP` | Umbral superior del rango tarifario UIP. Obligatorio, mayor que `txtRangoInicio`. |
| `txtDescripcion` | Campo de Texto | Formulario modal `#mdlRangoUIP` | Denominación descriptiva del rango tarifario. |
| `#btnSaveRangoUIP` | Botón de Acción | Disparador de Guardado | Valida campos y ejecuta la persistencia del rango tarifario. |
| `tblRangosUIP` | Grilla Datatable | Catálogo Maestro de Rangos | Muestra tramos configurados, estado operacional y opciones de edición/inactivación. |
| `#mdlRangoUIP` | Ventana Modal | Diálogo Emergente | Contenedor para la creación y edición de rangos tarifarios. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 443 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Umbrales requeridos ausentes o vacíos | `MSG-FIJ-002` | `Validation JS / Missing Fields` | Mantenimiento / Tarifas | Bloqueo preventivo en formulario y alerta | "Ingrese valores numéricos válidos para rango inicio, rango fin y descripción" |
| Umbral final menor o igual a inicial | `MSG-FIJ-003` | `Invalid Range Limit` | Mantenimiento / Tarifas | Rechazo de transacción | "El rango final debe ser mayor al rango inicial" |
| Solapamiento de intervalo con rango existente | `MSG-FIJ-004` | `Overlapping Range Conflict` | Mantenimiento / Tarifas | Bloqueo transaccional | "El rango tarifario ingresado se solapa con un rango activo existente" |
| Sesión de usuario expirada | `MSG-FIJ-005` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 443 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Trazabilidad y Auditoría Transaccional | Todo registro o modificación de rangos UIP almacena usuario y marca de tiempo. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-015` | Inviolabilidad de Umbrales Numéricos | `txtRangoFin` debe ser estrictamente mayor a `txtRangoInicio` y ambos mayores o iguales a cero. | REGISTRO NUEVO | VALIDADO |
| `RN-FIJ-016` | Prohibición de Solapamiento | No se permite la creación o edición de rangos cuyo intervalo se traslape con un rango activo. | EN VALIDACIÓN | REGISTRADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Mantenimiento de Rangos UIP y Umbrales Presupuestales [HU-FIJ-084]
* **Propósito Operativo:** Parametrizar, consultar y mantener el catálogo maestro de Rangos UIP (Unidades de Importe de Partida) para contratos paquetizados de Red Fija, validando consistencia de umbrales numéricos y previniendo traslapes tarifarios.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `443`. Entrada de umbral inicial, umbral final y descripción en el formulario modal.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `443` para consulta y edición (`RN-GLO-001`).
  - Validación de que el umbral final sea mayor al inicial (`RN-FIJ-015`).
  - Verificación de ausencia de solapamiento con tramos tarifarios preexistentes (`RN-FIJ-016`).
  - Auditoría de usuario creador y fecha de modificación (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Catálogo maestro de rangos tarifarios actualizado, asegurando correcta clasificación de costos de partidas paquetizadas.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_mant_rango_uip.php` (`index`, `getRangoUIP`, `saveRangoUIP`, `deleteRangoUIP`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las configuraciones de rangos UIP alimentan directamente la asignación de partidas paquetizadas (`FLUJO-HUB-012`), la cotización de proyectos de Red Fija y la valorización de liquidaciones de obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el administrador cuenta con Permiso DB `443`, *cuando* ingresa un rango con inicio 0 y fin 500 y descripción válida, *entonces* el sistema registra el rango, lo muestra en la grilla y confirma el guardado.
* **Escenario de Excepción / Bloqueo:** *Dado que* el usuario ingresa un rango con fin menor al inicio o que traslapa con un rango existente, *cuando* pulsa Guardar, *entonces* el sistema bloquea la persistencia y emite la alerta correspondiente sin alterar la BD.
