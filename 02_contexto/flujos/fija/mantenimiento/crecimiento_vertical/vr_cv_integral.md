---
rbac_permission: "ID_PERMISO_HIJO_VR_CV_INTEGRAL"
parent_flow: "02_contexto/flujos/fija/mantenimiento/crecimiento_vertical.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 112
fg_modulo: 4
flow_id: "FL-FIJ-MANT-VR_CV_INTEGRAL"
version: "1.0.0"
status: "IN_REVIEW"
title: "Flujo Operativo de Mantenimiento de Vale de Reserva - EECC"
domain: "fija"
subdomain: "mantenimiento/crecimiento_vertical"
route: "regVREECC"
controller: "controllers/cf_mantenimiento/C_valereserva_eecc.php"
view: "views/vf_mantenimiento/v_valereserva_eecc.php"
model: "models/mf_mantenimiento/m_valereserva_eecc.php"
---

# Flujo Operativo de Mantenimiento de Vale de Reserva - EECC

> **Identificador del Flujo:** `FL-FIJ-MANT-VR_CV_INTEGRAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_valereserva_eecc.php`  
> **Vista PHP Real:** `views/vf_mantenimiento/v_valereserva_eecc.php`  
> **Modelo SQL Real:** `models/mf_mantenimiento/m_valereserva_eecc.php`  
> **Ruta HTTP Acceso:** `regVREECC`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Vale de Reserva - EECC** regula la asignación y homologación de números de Vale de Reserva (VR) asignados a las Empresas Colaboradoras (EECC). Garantiza que cada número de vale de reserva registrado en la plataforma quede vinculado de forma única y auditable a la contrata correspondiente (ej. CAMPERU, QUANTA), asegurando el correcto control de despachos y reservas de materiales en obras de Crecimiento Vertical y Red Fija.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Vale de Reserva EECC"]) --> CargarVista["Cargar Consola de Mantenimiento de Vales de Reserva"]
    CargarVista --> ConsultarTabla["Consultar Lista de Vales de Reserva Registrados"]
    ConsultarTabla --> DecisionOperacion{"¿Qué gestión requiere el operador?"}

    DecisionOperacion -->|"Registrar Nuevo Vale"| AbrirModalRegistro["Desplegar Formulario de Alta (#modalRegistrarValeReservaEECC)"]
    AbrirModalRegistro --> IngresarDatosVale["Ingresar Número de Vale de Reserva y Seleccionar EECC"]
    IngresarDatosVale --> ValidarExiste{"¿El Vale de Reserva ya existe?"}
    ValidarExiste -->|"Sí"| AlertaExiste["Notificar Vale Duplicado en Sistema"]
    ValidarExiste -->|"No"| GuardarRegistro["Confirmar Registro de Vale de Reserva"]
    GuardarRegistro --> FinRegistro(["🟢 Vale de Reserva Registrado Exitosamente"])

    DecisionOperacion -->|"Editar Empresa Colaboradora"| AbrirModalEdicion["Desplegar Formulario de Edición (#modalEditarValeReservaEECC)"]
    AbrirModalEdicion --> ReasignarEECC["Seleccionar Nueva Empresa Colaboradora Asignada"]
    ReasignarEECC --> GuardarEdicion["Guardar Actualización del Vale de Reserva"]
    GuardarEdicion --> FinEdicion(["🟢 Vale de Reserva Actualizado Exitosamente"])

    DecisionOperacion -->|"Eliminar Registro"| SolicitarBaja["Solicitar Confirmación de Eliminación de Vale"]
    SolicitarBaja --> ConfirmarBaja["Dar de baja Vale de Reserva de la Matriz"]
    ConfirmarBaja --> FinBaja(["🔴 Vale de Reserva Eliminado del Sistema"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Botón Agregar Registro | `.btnAgregar` | `click` | Despliega modal `#modalRegistrarValeReservaEECC` para el alta de un nuevo vale de reserva. |
| Buscador General | `#data-table_filter` | `input` | Filtra dinámicamente las filas de la tabla por número de vale o empresa colaboradora. |
| Tabla Central de Vales | `#data-table` | `render` | Muestra columnas: `Nro Vale Reserva`, `Empresa colaboradora` y acciones de control. |
| Botón Editar | `.btn-warning` | `click` | Abre modal `#modalEditarValeReservaEECC` precargando el vale de reserva seleccionado. |
| Botón Eliminar | `.btn-danger` | `click` | Ejecuta confirmación y elimina la asignación de vale de reserva (`delValeReservaEECC`). |
| Campo Número de Vale (Registro) | `#txtvalereserva` | `input` | Recibe la clave numérica única del vale de reserva a registrar. |
| Selector EECC (Registro) | `#selecteecc` | `change` | Selecciona la Empresa Colaboradora asignada al vale. |
| Botón Guardar Registro | `#formAddValeReservaEECC #btnSave` | `click` | Valida duplicidad (`validaValeReserva`) e inserta la asignación en la base de datos. |
| Campo Número de Vale (Edición) | `#txtvalereserva2` | `display` | Muestra el número de vale de reserva de solo lectura. |
| Selector EECC (Edición) | `#selecteecc2` | `change` | Permite cambiar la Empresa Colaboradora vinculada al vale. |
| Botón Guardar Edición | `#formEditValeReservaEECC #btnSave` | `click` | Actualiza la Empresa Colaboradora asignada al vale en la base de datos. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Logística / Red Fija
    participant Vista as Consola Vale Reserva EECC
    participant Orquestador as Orquestador Backend Vales
    participant Modelo as Modelo Transaccional Vales
    participant BD as Base de Datos Central (obra2.0)

    Operador->>Vista: Ingresa a la consola /regVREECC
    Vista->>Orquestador: Cargar interfaz y verificar permiso RBAC ID 112 (Padre 253)
    Orquestador->>Modelo: Consultar lista completa de Vales de Reserva y EECC
    Modelo->>BD: Ejecutar consulta de vales y empresas colaboradoras
    BD-->>Modelo: Retornar tabla de registros
    Modelo-->>Orquestador: Entrega colección estructurada
    Orquestador-->>Vista: Renderiza la tabla central #data-table

    alt Alta de Nuevo Vale de Reserva
        Operador->>Vista: Presiona 'AGREGAR REGISTRO' (#modalRegistrarValeReservaEECC)
        Vista-->>Operador: Despliega formulario para ingresar Vale y seleccionar EECC
        Operador->>Vista: Ingresa número de vale, selecciona EECC y presiona 'Save changes'
        Vista->>Orquestador: Transmitir datos de registro (createValeReservaEECC)
        Orquestador->>Modelo: Validar existencia previa del vale (validaValeReserva)
        alt Vale no existe
            Modelo->>BD: Insertar nuevo vale de reserva y EECC asignada
            BD-->>Modelo: Confirmación de inserción exitosa
            Modelo-->>Orquestador: Retornar estado conforme
            Orquestador-->>Vista: Cerrar modal y refrescar la tabla #data-table
        else Vale ya registrado
            Modelo-->>Orquestador: Notificar duplicidad de registro
            Orquestador-->>Vista: Mostrar mensaje de alerta al operador
        end
    end
```

---

## 5. Reglas de Negocio, Validaciones y Excepciones

- **RN-FIJ-025 (Unicidad de Vale de Reserva):** Cada número de Vale de Reserva es único en el sistema y no puede ser registrado más de una vez en el catálogo.
- **RN-FIJ-026 (Restricción de Modificación de Código):** Una vez registrado un Vale de Reserva, su número identificador queda inmutable y únicamente se permite actualizar la Empresa Colaboradora asignada.
- **Control de Acceso RBAC:** El acceso a la consola `/regVREECC` requiere el permiso activo `112` asignado bajo la jerarquía del Permiso Padre `253` en el módulo de Mantenimiento (`ID_MODULO_MANTENIMIENTO`).
