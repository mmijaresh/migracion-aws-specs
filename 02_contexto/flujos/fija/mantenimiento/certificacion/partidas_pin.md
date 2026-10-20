---
title: "Flujo Operativo de Mantenimiento de Partidas Pin"
domain: "fija"
subdomain: "mantenimiento/certificacion"
route: "regActSubPI"
controller: "controllers/cf_plantaInterna/C_subproyecto_partida_pi.php"
view: "views/vf_plantaInterna/V_subproyecto_partida_pi.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_PARTIDAS_PIN"
parent_flow: "02_contexto/flujos/fija/mantenimiento/certificacion.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 111
fg_modulo: 4
flow_id: "FL-FIJ-MANT-PARTIDAS_PIN"
version: "1.0.0"
status: "IN_REVIEW"
---

# Flujo Operativo de Mantenimiento de Partidas Pin

> **Identificador del Flujo:** `FL-FIJ-MANT-PARTIDAS_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_plantaInterna/C_subproyecto_partida_pi.php`  
> **Vista PHP Real:** `views/vf_plantaInterna/V_subproyecto_partida_pi.php`  
> **Modelo SQL Real:** `models/mf_utils/m_utils.php`  
> **Ruta HTTP Acceso:** `regActSubPI`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Partidas Planta Interna (PIN)** administra el catálogo maestro de partidas operativas, baremos, costos y vinculaciones a subproyectos de infraestructura en el dominio de Planta Interna. Permite a los gestores de certificación registrar nuevas partidas, editar parámetros de costo/kit, asociar subproyectos elegibles y gestionar la activación o inactivación de ítems para garantizar el correcto costeo de las obras PIN.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Partidas PIN"]) --> CargarVista["Cargar Consola de Mantenimiento de Partidas PIN"]
    CargarVista --> ConsultarTabla["Consultar Catálogo de Partidas PIN y Filtros"]
    ConsultarTabla --> DecisionAccion{"¿Qué gestión requiere el operador?"}
    
    DecisionAccion -->|"Editar / Modificar Partida"| AbrirModalEdicion["Cargar Formulario de Edición de Partida PIN (#modal-large)"]
    AbrirModalEdicion --> ModificarCampos["Ajustar Baremo, Costo Material y Subproyectos Elegibles"]
    ModificarCampos --> ConfirmarEdicion["Registrar Cambios de Partida PIN"]
    ConfirmarEdicion --> FinEdicion(["🟢 Partida PIN Actualizada Satisfactoriamente"])
    
    DecisionAccion -->|"Inactivar Partida"| AbrirModalInactivar["Solicitar Confirmación de Desactivación (#inactivar)"]
    AbrirModalInactivar --> DesactivarPartida["Cambiar Estado a INACTIVO"]
    DesactivarPartida --> FinInactivar(["🔴 Partida PIN Inactivada en Sistema"])

    DecisionAccion -->|"Reactivar Partida"| AbrirModalActivar["Solicitar Confirmación de Reactivación (#activar)"]
    AbrirModalActivar --> ReactivarPartida["Cambiar Estado a ACTIVO"]
    ReactivarPartida --> FinActivar(["🟢 Partida PIN Reactivada en Sistema"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Selector de Partida | `#selectPartida` | `change` | Filtra la tabla central por el código o descripción de la partida seleccionada. |
| Selector de Baremo | `#selectBaremo` | `change` | Filtra el catálogo por el baremo operativo asignado. |
| Selector de Estado | `#selectEstado` | `change` | Filtra las partidas según su condición de visibilidad (ACTIVO / INACTIVO). |
| Botón Filtrar | `#btnFiltrar` | `click` | Ejecuta la consulta refinada y recarga la tabla central `#tbSubproyectoPartida`. |
| Tabla Central de Partidas | `#tbSubproyectoPartida` | `render` | Presenta las columnas: `CODIGO`, `PARTIDA`, `BAREMO`, `KIT MATERIAL`, `COSTO MATERIAL`, `SUBPROYECTOS`, `ESTADO` y acciones de control. |
| Botón Editar Partida | `.btnEditPartida` | `click` | Abre el modal `#modal-large` precargando los valores vigentes de la partida seleccionada. |
| Modal Edición Partida | `#modal-large` | `submit` | Valida y actualiza los parámetros operacionales y costos de la partida PIN. |
| Botón Inactivar | `.btnInactivar` | `click` | Muestra la confirmación modal `#inactivar` para suspender temporalmente la partida. |
| Botón Reactivar | `.btnActivar` | `click` | Muestra la confirmación modal `#activar` para restablecer el uso de la partida. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Certificación PIN
    participant Vista as Consola Partidas PIN
    participant Orquestador as Orquestador Backend Partidas PIN
    participant Modelo as Modelo Transaccional PIN
    participant BD as Base de Datos Central (obra2.0)

    Operador->>Vista: Ingresa a la consola de partidas PIN
    Vista->>Orquestador: Solicita la carga de datos iniciales y permisos RBAC
    Orquestador->>Modelo: Consultar catálogo de partidas PIN activas e inactivas
    Modelo->>BD: Obtener lista de partidas, baremos y subproyectos asociados
    BD-->>Modelo: Retorna matriz de datos
    Modelo-->>Orquestador: Entrega colección estructurada
    Orquestador-->>Vista: Renderiza la tabla central #tbSubproyectoPartida

    alt Modificación de Partida
        Operador->>Vista: Selecciona 'Editar Partida' (#modal-large)
        Vista->>Orquestador: Solicita detalle completo de la partida seleccionada
        Orquestador->>Modelo: Consultar atributos y subproyectos vinculados
        Modelo-->>Orquestador: Retorna objeto de partida
        Orquestador-->>Vista: Despliega formulario precargado
        Operador->>Vista: Modifica costos / baremo y presiona 'Guardar Cambios'
        Vista->>Orquestador: Transmite actualización de la partida PIN
        Orquestador->>Modelo: Persistir modificaciones de la partida
        Modelo->>BD: Ejecutar actualización de registro
        BD-->>Modelo: Confirmación de persistencia
        Modelo-->>Orquestador: Retorna estado exitoso
        Orquestador-->>Vista: Notifica actualización correcta y refresca tabla
    end
```

---

## 5. Reglas de Negocio, Validaciones y Excepciones

- **RN-FIJ-015 (Asignación de Partidas PIN):** Toda partida asignada a un subproyecto de Planta Interna debe contar con un baremo válido estrictamente positivo (> 0) y un costo de material regulado según catálogo oficial.
- **RN-FIJ-016 (Inactivación Operativa):** Una partida en estado `INACTIVO` no puede ser seleccionada para nuevas valorizaciones o liquidaciones de obra en el módulo PIN, pero conserva su historial histórico en obras concluidas.
- **Control de Acceso RBAC:** El acceso a la consola de partidas PIN exige el permiso activo `ID_PERMISO_HIJO_BANDEJA_MANT_SUB_ACT` otorgado por el orquestador RBAC de Planta Interna.
