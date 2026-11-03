---
flow_id: "FL-FIJ-MANT-PRECIARIO_BUCLE_2019"
name: "Mantenimiento de Preciario Bucle Tradicional 2019"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-027"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getPreciario2019"
  permission_db_id: 284
  controller: "controllers/cf_mantenimiento/C_preciario_2019.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Operativo de Mantenimiento de Preciario Bucle 2019

> **Identificador del Flujo:** `FL-FIJ-MANT-PRECIARIO_BUCLE_2019`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_preciario_2019.php`  
> **Vista PHP Real:** `views/vf_mantenimiento/v_preciario_2019.php`  
> **Modelo SQL Real:** `models/mf_utils/m_utils.php`  
> **Ruta HTTP Acceso:** `getPreciario2019`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Preciarios Bucle 2019** gestiona la matriz histórica y maestra de tarifas para contratos de Bucle y certificación 2019. Administra la asignación tarifaria por Empresa Colaboradora (EECC), Zonal geográfica, Estación de trabajo y Tipo de Precio (ej. Celador, Canalizador, Empalmador, PIN, Empalmador FO). Permite a los analistas de liquidación consultar precios de referencia, incorporar nuevas tarifas contractuales y modificar costos unitarios vigentes en el esquema Bucle 2019.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Preciarios Bucle 2019"]) --> CargarVista["Cargar Consola de Mantenimiento de Preciarios 2019"]
    CargarVista --> SeleccionarFiltros["Seleccionar EECC, Zonal, Estaciones y Tipo de Precio"]
    SeleccionarFiltros --> ConsultarTabla["Ejecutar Consulta de Preciarios 2019"]
    ConsultarTabla --> DecisionGestion{"¿Qué acción requiere el operador?"}

    DecisionGestion -->|"Registrar Nueva Tarifa 2019"| AbrirModalRegistro["Desplegar Formulario de Nuevo Preciario 2019 (#modalRegPreciario)"]
    AbrirModalRegistro --> IngresarDatosTarifa["Ingresar EECC, Zonal, Estación, Categoría y Costo Unitario"]
    IngresarDatosTarifa --> GuardarRegistro["Guardar Registro de Tarifa 2019"]
    GuardarRegistro --> FinRegistro(["🟢 Nueva Tarifa 2019 Registrada Satisfactoriamente"])

    DecisionGestion -->|"Editar Tarifa Existente"| AbrirModalEdicion["Desplegar Formulario de Edición (#modalEditPreciario)"]
    AbrirModalEdicion --> ActualizarMonto["Ajustar Monto de Costo Bucle 2019 (#costo2)"]
    ActualizarMonto --> GuardarCambios["Confirmar Modificación de Preciario"]
    GuardarCambios --> FinEdicion(["🟢 Tarifa 2019 Modificada Satisfactoriamente"])

    DecisionGestion -->|"Desactivar / Eliminar Tarifa"| ConfirmarBaja["Confirmar Eliminación de Tarifa Bucle"]
    ConfirmarBaja --> EliminarRegistro["Dar de Baja Tarifa de la Matriz 2019"]
    EliminarRegistro --> FinBaja(["🔴 Tarifa 2019 Inactivada del Sistema"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Selector EECC | `#selecteecc` | `change` | Filtra el catálogo maestro por la Empresa Colaboradora elegida. |
| Selector Zonal Múltiple | `#selectZonal` | `change` | Selecciona una o múltiples zonales para delimitar la búsqueda tarifaria. |
| Selector Estación Múltiple | `#selectEstacion` | `change` | Filtra las tarifas asociadas a las estaciones de trabajo seleccionadas. |
| Selector Tipo Precio | `#selectTipoPrecio` | `change` | Permite filtrar por tipo de trabajo (Celador, Canalizador, Empalmador, PIN, FO). |
| Botón Buscar | `#btnFiltrar` | `click` | Ejecuta la consulta refinada y actualiza el contenedor `#contTabla`. |
| Botón Nuevo Preciario | `.btnNuevoPreciario` | `click` | Abre el modal `#modalRegPreciario` para dar de alta una nueva tarifa Bucle 2019. |
| Tabla Central de Preciarios | `#data-table` | `render` | Presenta la grilla con columnas: `#`, `EECC`, `ZONAL`, `ESTACION`, `TIPO PRECIO` y `COSTO`. |
| Botón Editar Tarifa | `.btnEditPreciario` | `click` | Desplegar modal `#modalEditPreciario` precargado con la tarifa seleccionada. |
| Campo Costo (Nuevo) | `#costo` | `input` | Recibe la tarifa unitaria propuesta para la nueva entrada del preciario 2019. |
| Campo Costo (Edición) | `#costo2` | `input` | Permite modificar la tarifa unitaria en el modal de edición. |
| Botón Guardar Alta | `#btnSaveMat` | `click` | Transmite e inserta el nuevo preciario 2019 en el repositorio central. |
| Botón Guardar Edición | `#btnSaveEdit` | `click` | Persiste los cambios de la tarifa en la matriz de precios. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Liquidación Bucle
    participant Vista as Consola Preciarios 2019
    participant Orquestador as Orquestador Backend Preciarios 2019
    participant Modelo as Modelo Transaccional Bucle
    participant BD as Base de Datos Central (obra2.0)

    Operador->>Vista: Accede a la ruta /getPreciario2019
    Vista->>Orquestador: Cargar interfaz y validar permiso RBAC ID_PERMISO_HIJO_MANT_PRECIARIOS
    Orquestador->>Modelo: Consultar combos de EECC, Zonales, Estaciones y Precios
    Modelo->>BD: Ejecutar consultas de catálogos maestras
    BD-->>Modelo: Retornar arreglos de datos
    Modelo-->>Orquestador: Entrega listas estructuradas
    Orquestador-->>Vista: Despliega la interfaz con filtros y grilla inicial #contTabla

    alt Filtrado y Consulta de Tarifas
        Operador->>Vista: Selecciona Tipo de Precio (ej. CELADOR, CANALIZADOR) y presiona 'Buscar'
        Vista->>Orquestador: Transmitir parámetros de filtrado
        Orquestador->>Modelo: Consultar preciarios 2019 coincidentes
        Modelo->>BD: Ejecutar filtro sobre la matriz de precios 2019
        BD-->>Modelo: Retornar conjunto de tarifas
        Modelo-->>Orquestador: Entrega lista filtrada
        Orquestador-->>Vista: Re-renderiza la grilla #data-table
    end
```

---

## 5. Reglas de Negocio, Validaciones y Excepciones

- **RN-FIJ-019 (Integridad de Matriz Bucle 2019):** Las tarifas registradas en la matriz 2019 aplican como valor base para valorizaciones retroactivas de contratos Bucle y no pueden ser eliminadas si cuentan con obras vinculadas.
- **RN-FIJ-020 (Validación de Costo Mayor a Cero):** El costo asignado a un tipo de precio en el esquema 2019 debe ser estrictamente un valor numérico positivo (> 0.00).
- **Control de Acceso RBAC:** El ingreso a la consola `/getPreciario2019` requiere el permiso `ID_PERMISO_HIJO_MANT_PRECIARIOS` dentro del módulo `ID_MODULO_MANTENIMIENTO`.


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

#### Capacidad 1: Consola de Mantenimiento de Preciario Bucle Tradicional 2019 [HU-FIJ-027]
* **Propósito Operativo:** Administrar la parametrización, consulta, edición y control de baremos, precios o kits de obra garantizando consistencia presupuestal.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `284`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de campos obligatorios, prevención de registros duplicados y auditoría de modificaciones.
* **Resultado y Efecto de Negocio:** Baremos y tablas de mantenimiento actualizadas para el cálculo automático de partidas y certificaciones.
* 📌 *Traza Legacy de Verificación:* Módulo `getPreciario2019` (`controllers/cf_mantenimiento/C_preciario_2019.php`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Certificación y Liquidación:** Liquidación de actas Capex y Opex bajo costos normados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Actualización Exitosa de Registro**
  - *Dado* que el gestor ingresa a la consola con permisos vigentes.
  - *Cuando* completa los campos requeridos y presiona guardar.
  - *Entonces* el sistema valida la transacción y refresca la grilla de consulta.
