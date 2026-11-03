---
flow_id: "FL-FIJ-MANT-PARTIDAS_PIN"
name: "Mantenimiento de Partidas de Planta Interna"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-003"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "regActSubPI"
  permission_db_id: 282
  controller: "controllers/cf_plantaInterna/C_subproyecto_partida_pi.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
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


## 6. Matriz de Excepciones y Respuestas de Control

| Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Parámetros incompletos en formulario | `MSG-FIJ-060` | `ERR_INVALID_INPUT` | Operaciones | Bloqueo de guardado | `"Debe completar todos los campos obligatorios del registro."` |
| Intento de duplicidad de código o registro | `MSG-FIJ-061` | `ERR_DUPLICATE_KEY` | Calidad y Datos | Notificación de alerta | `"El registro ya existe para la combinación seleccionada."` |
| Expiración de sesión durante la edición | `MSG-FIJ-062` | `ERR_AUTH_TIMEOUT` | Seguridad RBAC | Redirección al login | `"Sesión vencida. Ingrese nuevamente para continuar."` |

---



## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` - Secuencia Obligatoria de Estados del Itemplan:** Asegura la correspondencia entre los costos y las fases de la obra.
* **`RN-GLO-002` - Prerrequisito de Autenticación y Rol Activo:** Exige validación RBAC para modificar baremos y precios.
* **`RN-FIJ-001` - Invariante Obra ≡ Itemplan:** Trazabilidad unívoca de liquidaciones de materiales y mano de obra.

---



## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Partidas de Planta Interna [HU-FIJ-003]
* **Propósito Operativo:** Administrar la parametrización, consulta, edición y control de baremos, precios o kits de obra garantizando consistencia presupuestal.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `282`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de campos obligatorios, prevención de registros duplicados y auditoría de modificaciones.
* **Resultado y Efecto de Negocio:** Baremos y tablas de mantenimiento actualizadas para el cálculo automático de partidas y certificaciones.
* 📌 *Traza Legacy de Verificación:* Módulo `regActSubPI` (`controllers/cf_plantaInterna/C_subproyecto_partida_pi.php`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Certificación y Liquidación:** Liquidación de actas Capex y Opex bajo costos normados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Actualización Exitosa de Registro**
  - *Dado* que el gestor ingresa a la consola con permisos vigentes.
  - *Cuando* completa los campos requeridos y presiona guardar.
  - *Entonces* el sistema valida la transacción y refresca la grilla de consulta.
