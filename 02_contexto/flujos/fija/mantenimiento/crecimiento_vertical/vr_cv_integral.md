---
flow_id: "FL-FIJ-MANT-VR-CV-INTEGRAL"
name: "Flujo Operativo de Mantenimiento de Vale de Reserva - EECC"
domain: "fija"
subdomain: "mantenimiento/crecimiento_vertical"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-057"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "regVREECC"
  permission_db_id: 112
  controller: "controllers/cf_mantenimiento/C_valereserva_eecc.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-025"
  - "RN-FIJ-026"
---

# Flujo Operativo de Mantenimiento de Vale de Reserva - EECC (`regVREECC`)

> **Identificador del Flujo:** `FL-FIJ-MANT-VR-CV-INTEGRAL`  
> **Propósito:** Administración, homologación y control de vales de reserva vinculados a empresas colaboradoras para materiales en obras de Crecimiento Vertical y Red Fija.  
> **Ruta Legacy de Acceso:** `regVREECC` (Permiso DB: 112 - VR-CV Integral, Módulo Padre 253: Crecimiento Vertical)  
> **Dominio:** Red Fija / Crecimiento Vertical (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
El flujo de **Mantenimiento de Vale de Reserva - EECC** regula la asignación y homologación de números identificadores de Vales de Reserva (VR) asignados a las Empresas Colaboradoras (EECC). Garantiza que cada número de vale registrado en la plataforma quede vinculado de forma unívoca y auditable a la contrata correspondiente, asegurando el correcto control de despachos y reservas de materiales en obras de Crecimiento Vertical y Red Fija.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Almacén / Red Fija | Supervisor EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta y Búsqueda de Vales Asignados** | **A / R** | I | **S** |
| **2. Registro y Homologación de Nuevo Vale de Reserva** | **A / R** | I | **R** |
| **3. Reasignación / Edición de Contrata Vinculada** | **A / R** | I | **R** |
| **4. Baja / Eliminación de Asignación de Vale** | **A / R** | I | **R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Técnicas
* **Autenticación y Perfil:** El usuario debe poseer una sesión válida y el permiso correspondiente habilitado en el catálogo RBAC (`RN-GLO-001`, Permiso DB `112` con Permiso Padre `253`).
* **Empresas Colaboradoras Activas:** Catálogo de contratistas debidamente homologadas en el sistema para la asignación de vales de materiales.

### 2.2 Catálogos de Dominio
* **Catálogo de Contratistas Habilitadas para Vales de Reserva:**
  - `CAMPERU`
  - `QUANTA`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Consulta y Búsqueda de Vales
1. **Acceso a la Consola:** El operador ingresa a la consola mediante la ruta `regVREECC` con Permiso DB `112`.
2. **Carga de Catálogo Central:** El sistema recupera la lista completa de vales de reserva asociados a sus respectivas empresas colaboradoras.
3. **Filtrado Dinámico:** El operador utiliza la barra de filtrado rápido para ubicar un vale específico o consultar la carga asignada a una contrata.

### 3.2 Operativa de Registro de Nuevo Vale de Reserva
1. **Apertura de Formulario de Alta:** El operador acciona el comando para agregar un nuevo registro en la grilla principal.
2. **Captura de Parámetros:** Se ingresa el número identificador de Vale de Reserva y se selecciona la Empresa Colaboradora de la lista desplegable.
3. **Validación de Unicidad:** El sistema verifica que el número de vale no exista previamente en la base de datos central (`RN-FIJ-025`).
4. **Confirmación de Inserción:** Tras la validación conforme, se persiste la asignación y se actualiza la grilla de consulta.

### 3.3 Operativa de Edición y Reasignación de Empresa Colaboradora
1. **Selección del Registro:** El operador selecciona la opción de edición sobre la fila correspondiente en la tabla.
2. **Modificación de Parámetros:** El sistema bloquea la alteración del número de vale (`RN-FIJ-026`) y permite modificar la Empresa Colaboradora asignada.
3. **Actualización:** El operador confirma el cambio, persistiendo la nueva relación en el catálogo operacional.

### 3.4 Operativa de Eliminación de Registro
1. **Solicitud de Baja:** El operador acciona la opción de eliminación sobre el registro seleccionado.
2. **Confirmación:** El operador valida la desvinculación definitiva del vale de reserva respecto a la contrata.
3. **Cierre:** El sistema remueve la asignación y refresca el catálogo en pantalla.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_operador ["Actor: Gestor de Almacén / Red Fija"]
        A(["🟢 Inicio: Consola de Vales de Reserva"]) --> act_cargar["Cargar Consola de Mantenimiento (/regVREECC)"]
        act_cargar --> act_tabla["Visualizar Tabla de Vales de Reserva (#data-table)"]
        act_tabla --> act_decision{"¿Qué gestión requiere el operador?"}

        act_decision -- "Registrar Nuevo Vale" --> act_abrir_reg["Accionar Agregar Registro (#modalRegistrarValeReservaEECC)"]
        act_abrir_reg --> act_datos_reg["Ingresar Número de Vale y Seleccionar Contrata"]
        act_datos_reg --> act_guardar_reg["Confirmar Registro de Vale"]

        act_decision -- "Editar Contrata" --> act_abrir_edit["Accionar Edición de Registro (#modalEditarValeReservaEECC)"]
        act_abrir_edit --> act_datos_edit["Reasignar Empresa Colaboradora"]
        act_datos_edit --> act_guardar_edit["Guardar Actualización"]

        act_decision -- "Eliminar Registro" --> act_confirmar_baja["Confirmar Eliminación de Registro"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Orquestador)"]
        act_cargar --> val_rbac{"Validación Permiso RBAC 112"}
        val_rbac -- "Sin Permiso" --> err_auth["Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> proc_lista["Consultar Catálogo de Vales y Contratas"]
        proc_lista --> act_tabla

        act_guardar_reg --> val_unicidad{"¿El Vale de Reserva ya existe?"}
        val_unicidad -- "Sí" --> err_duplicado["Notificar Vale Duplicado en Sistema"]
        val_unicidad -- "No" --> proc_insert["Registrar Nueva Asignación de Vale"]
        proc_insert --> act_tabla

        act_guardar_edit --> proc_update["Actualizar Contrata Asignada al Vale"]
        proc_update --> act_tabla

        act_confirmar_baja --> proc_delete["Remover Asignación del Catálogo"]
        proc_delete --> act_tabla
    end

    subgraph sub_fin ["Cierre de Transacción"]
        proc_insert --> F1(["🟢 Vale Registrado Conforme"])
        proc_update --> F2(["🟢 Vale Actualizado Conforme"])
        proc_delete --> F3(["🔴 Asignación Eliminada Conforme"])
        err_duplicado --> F4(["⚠️ Operación Interrumpida por Duplicidad"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Almacén / Red Fija
    participant Vista as Consola Web (v_valereserva_eecc)
    participant Orquestador as Orquestador Backend (C_valereserva_eecc)
    participant Modelo as Modelo Transaccional (m_valereserva_eecc)
    participant BD as Base de Datos Central (obra2.0)

    Operador->>Vista: Ingresa a la consola /regVREECC
    Vista->>Orquestador: Cargar interfaz y validar Permiso RBAC 112 (Padre 253)
    alt Sin Permiso RBAC
        Orquestador-->>Vista: Redirección forzada a Login
    else Con Permiso RBAC
        Orquestador->>Modelo: Consultar lista de Vales y Empresas Colaboradoras
        Modelo->>BD: Ejecutar consulta en valereserva_x_empresacolab y empresacolab
        BD-->>Modelo: Retornar registros de vales y contratas
        Modelo-->>Orquestador: Entrega colección estructurada
        Orquestador-->>Vista: Renderiza tabla central #data-table
    end

    alt Registro de Nuevo Vale de Reserva
        Operador->>Vista: Presiona botón para registrar nuevo vale
        Vista-->>Operador: Despliega formulario modal #modalRegistrarValeReservaEECC
        Operador->>Vista: Ingresa número de vale y selecciona Empresa Colaboradora
        Vista->>Orquestador: Petición de registro de nuevo vale
        Orquestador->>Modelo: Validar duplicidad de código de vale
        Modelo->>BD: Consultar existencia de vale en catálogo
        BD-->>Modelo: Conteo de coincidencias
        alt Vale no existe en sistema
            Orquestador->>Modelo: Registrar asignación de vale
            Modelo->>BD: Registrar asignación en catálogo
            BD-->>Modelo: Confirmación de registro conforme
            Modelo-->>Orquestador: Estado exitoso
            Orquestador-->>Vista: Cerrar modal y refrescar tabla central
        else Vale ya registrado
            Orquestador-->>Vista: Notificar duplicidad y rechazar registro
        end
    else Edición de Contrata Vinculada al Vale
        Operador->>Vista: Presiona opción editar sobre la fila seleccionada
        Vista->>Orquestador: Consultar datos del vale seleccionado
        Orquestador->>Modelo: Obtener detalle por código de vale
        Modelo->>BD: Consultar datos del vale en catálogo
        BD-->>Modelo: Registro del vale
        Modelo-->>Orquestador: Detalle de asignación
        Orquestador-->>Vista: Despliega modal #modalEditarValeReservaEECC con contrata actual
        Operador->>Vista: Selecciona nueva Empresa Colaboradora y confirma guardado
        Vista->>Orquestador: Petición de actualización de contrata
        Orquestador->>Modelo: Actualizar contrata asignada
        Modelo->>BD: Guardar cambio de contrata en catálogo
        BD-->>Modelo: Confirmación de actualización
        Modelo-->>Orquestador: Estado exitoso
        Orquestador-->>Vista: Cerrar modal y refrescar tabla central
    else Eliminación de Asignación de Vale
        Operador->>Vista: Presiona opción eliminar sobre la fila seleccionada
        Operador->>Vista: Confirma eliminación de registro
        Vista->>Orquestador: Petición de eliminación de asignación
        Orquestador->>Modelo: Ejecutar baja de asignación
        Modelo->>BD: Remover asignación en catálogo
        BD-->>Modelo: Confirmación de baja
        Modelo-->>Orquestador: Estado exitoso
        Orquestador-->>Vista: Refrescar tabla central
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#data-table` | Grilla Central | Dataset `getAllVREmpresaCC()` | Visualiza columnas: Nro Vale Reserva, Empresa colaboradora y opciones de control |
| `#data-table_filter` | Campo de Filtro | Texto libre de búsqueda | Filtrado interactivo en grilla por número de vale o nombre de contrata |
| `.btnAgregar` | Botón Acción | Apertura de modal | Despliega modal `#modalRegistrarValeReservaEECC` para el alta de un nuevo vale |
| `#modalRegistrarValeReservaEECC` | Ventana Modal | Formulario de alta | Contenedor interactivo para la captura de nuevo vale y contrata asignada |
| `#txtvalereserva` | Campo de Texto | Entrada numérica obligatoria | Identificador numérico del vale de reserva; validación de unicidad |
| `#selecteecc` | Lista Desplegable | Catálogo `getAllVREECC()` | Selección de Empresa Colaboradora autorizada |
| `#formAddValeReservaEECC #btnSave` | Botón Guardar | Comando de confirmación | Ejecuta validación y persistencia de nuevo vale de reserva |
| `#modalEditarValeReservaEECC` | Ventana Modal | Formulario de edición | Contenedor interactivo para reasignación de contrata a un vale |
| `#txtvalereserva2` | Campo de Texto | Modo solo lectura | Presenta el código de vale seleccionado de manera inmutable |
| `#selecteecc2` | Lista Desplegable | Catálogo `getAllVREECC()` | Permite seleccionar la nueva Empresa Colaboradora vinculada |
| `#formEditValeReservaEECC #btnSave` | Botón Guardar | Comando de actualización | Persiste la modificación de contrata en la base de datos |
| `.btn-warning` | Botón Grilla | Fila seleccionada | Abre modal de edición precargando los datos del vale de reserva |
| `.btn-danger` | Botón Grilla | Fila seleccionada | Ejecuta confirmación y solicita la eliminación de la asignación del vale |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 112 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada al portal de autenticación | Redirección automática a Login (`redirect('login')`) |
| Código de Vale Duplicado en Registro | `MSG-FIJ-025` | `validaValeReserva == 1` | Logística / Materiales | Bloqueo de inserción y advertencia en pantalla | `"El Vale de Reserva ya se encuentra registrado en el sistema."` |
| Fallo en la Inserción de Asignación | `MSG-FIJ-026` | `EXIT_ERROR` en creación | Soporte de Sistemas / BD | Captura de excepción y mantenimiento de modal activo | `"Error al registrar el Vale de Reserva para la Empresa Colaboradora."` |
| Fallo en la Actualización de Contrata | `MSG-FIJ-027` | `EXIT_ERROR` en edición | Soporte de Sistemas / BD | Captura de excepción y mantenimiento de modal activo | `"Error al actualizar la Empresa Colaboradora del Vale de Reserva."` |
| Fallo en la Eliminación de Asignación | `MSG-FIJ-028` | `EXIT_ERROR` en baja | Soporte de Sistemas / BD | Captura de excepción y notificación de error | `"Error al eliminar la asignación del Vale de Reserva."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-025 - Unicidad de Vale de Reserva:** Cada número de Vale de Reserva es único en el sistema y no puede ser registrado más de una vez en el catálogo.
* **RN-FIJ-026 - Inmutabilidad de Identificador de Vale:** Una vez registrado un Vale de Reserva, su identificador queda inmutable y únicamente se permite actualizar la Empresa Colaboradora asignada.
* **RN-GLO-001 - Autorización por Rol RBAC:** Restringe el acceso a la consola exclusivamente a usuarios autorizados con el Permiso DB `112` bajo el módulo de Crecimiento Vertical (Padre `253`).
* **RN-GLO-002 - Auditoría de Movimientos y Catálogos:** Todo registro, edición o baja de asignación de vales de reserva a empresas colaboradoras genera una traza auditable en la bitácora del sistema.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión y Homologación Integral de Vales de Reserva por Empresa Colaboradora [HU-FIJ-057]
* **Propósito Operativo:** Administrar de manera centralizada la asignación, homologación, consulta, modificación y desvinculación de Vales de Reserva (VR) asignados a Empresas Colaboradoras para obras de Crecimiento Vertical y Red Fija.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `112`. Número de vale de reserva válido y selección de empresa colaboradora homologada.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación estricta de permisos RBAC para el acceso a la consola (`RN-GLO-001`).
  - Validación de duplicidad previa en base de datos para impedir claves repetidas (`RN-FIJ-025`).
  - Bloqueo de edición del identificador de vale una vez creado, permitiendo únicamente el cambio de contrata (`RN-FIJ-026`).
  - Registro auditable de las operaciones de alta, edición y baja de asignaciones (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Matriz unificada y confiable de vales de reserva asignados por contrata, garantizando la trazabilidad de materiales y previniendo consumos indebidos en obras.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_mantenimiento/C_valereserva_eecc.php` (`index`, `makeHTMLTablaCentral`, `createValeReservaEECC`, `getInfoValeReservaEECC`, `editValeReservaEECC`, `delValeReservaEECC`, `validaValeReserva`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las asignaciones de Vales de Reserva configuradas en este módulo son consumidas directamente por los flujos de liquidación de obras, despacho de materiales en almacén y control presupuestal de Crecimiento Vertical y Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - Registro de Vale):** *Dado que* el gestor de almacén cuenta con Permiso DB `112` y dispone de un número de vale no registrado previamente, *cuando* ingresa el número de vale, selecciona la empresa colaboradora y confirma el registro, *entonces* el sistema almacena la asignación, cierra el modal y actualiza la grilla mostrando el nuevo registro.
* **Escenario de Excepción / Bloqueo (Vale Duplicado):** *Dado que* el identificador de vale ya existe en la base de datos, *cuando* el operador intenta registrarlo, *entonces* el sistema detecta la duplicidad, bloquea la inserción y presenta el mensaje informativo `MSG-FIJ-025`.
