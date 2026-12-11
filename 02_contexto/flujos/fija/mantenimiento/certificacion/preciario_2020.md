---
flow_id: "FL-FIJ-MANT-PRECIARIO_2020"
name: "Mantenimiento de Preciarios y Tarifarios 2020"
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
  route: "mantPreciario"
  permission_db_id: 283
  controller: "controllers/cf_mantenimiento/C_preciario.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Operativo de Mantenimiento de Preciario 2020

> **Identificador del Flujo:** `FL-FIJ-MANT-PRECIARIO_2020`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_preciario.php`  
> **Vista PHP Real:** `views/vf_mantenimiento/v_preciario.php`  
> **Modelo SQL Real:** `models/mf_utils/m_utils.php`  
> **Ruta HTTP Acceso:** `mantPreciario`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Preciarios 2020** gestiona el catálogo maestro de costos y tarifas asignadas a las Empresas Colaboradoras (EECC), Zonales geográficas, Estaciones de trabajo y Tipos de Precio (ej. Celador, Canalizador, Diseño). Permite a los gestores de certificación registrar nuevas tarifas en la matriz de preciarios 2020, actualizar montos vigentes y auditar la estructura de precios para la correcta valorización de liquidaciones de obra en Red Fija.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Preciarios 2020"]) --> CargarVista["Cargar Consola de Mantenimiento de Preciarios"]
    CargarVista --> AplicarFiltros["Definir Filtros por EECC, Zonal, Estación y Tipo de Precio"]
    AplicarFiltros --> ConsultarMatriz["Consultar Tarifas Vigentes en Matriz Central"]
    ConsultarMatriz --> DecisionGestion{"¿Qué acción requiere el gestor?"}

    DecisionGestion -->|"Registrar Nueva Tarifa"| AbrirModalRegistro["Desplegar Formulario de Nuevo Preciario (#modalRegPreciario)"]
    AbrirModalRegistro --> IngresarDatosNuevo["Ingresar EECC, Zonal, Estaciones, Tipo de Precio y Costo"]
    IngresarDatosNuevo --> GuardarNuevo["Confirmar Registro de Preciario"]
    GuardarNuevo --> FinRegistro(["🟢 Nueva Tarifa Registrada Satisfactoriamente"])

    DecisionGestion -->|"Modificar Costo Vigente"| AbrirModalEdicion["Desplegar Formulario de Edición de Tarifa (#modalEditPreciario)"]
    AbrirModalEdicion --> ActualizarCosto["Ajustar Monto Unitario de la Tarifa"]
    ActualizarCosto --> GuardarEdit["Guardar Actualización de Preciario"]
    GuardarEdit --> FinEdicion(["🟢 Tarifa Modificada Satisfactoriamente"])

    DecisionGestion -->|"Eliminar Registro"| SolicitarConfirmacion["Solicitar Confirmación de Eliminación de Tarifa"]
    SolicitarConfirmacion --> EliminarTarifa["Dar de Baja Registro de Preciario"]
    EliminarTarifa --> FinEliminar(["🔴 Tarifa Eliminada de la Matriz"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Desplegable EECC | `#selecteecc` | `change` | Filtra el catálogo por la Empresa Colaboradora (EECC) seleccionada. |
| Selector Zonal Múltiple | `#selectZonal` | `change` | Permite seleccionar una o más Zonales geográficas para refinar la búsqueda. |
| Selector Estación Múltiple | `#selectEstacion` | `change` | Filtra los preciarios por las estaciones de trabajo seleccionadas. |
| Selector Tipo Precio | `#selectTipoPrecio` | `change` | Selecciona la categoría tarifaria (ej. Celador, Canalizador, Diseño). |
| Botón Buscar | `#btnFiltrar` | `click` | Ejecuta la consulta de tarifas filtradas y actualiza el contenedor `#contTabla`. |
| Botón Nuevo Preciario | `.btnNuevoPreciario` | `click` | Abre el modal `#modalRegPreciario` para alta de una nueva tarifa de precios. |
| Tabla Central de Preciarios | `#data-table` | `render` | Muestra columnas: `#`, `EECC`, `ZONAL`, `ESTACION`, `TIPO PRECIO`, `COSTO` y `ACCIÓN`. |
| Botón Editar Costo | `.btnEditPreciario` | `click` | Abre `#modalEditPreciario` precargando la EECC, Zonal, Estación y Tipo de Precio. |
| Campo Costo (Nuevo) | `#costo` | `input` | Recibe el valor numérico decimal del costo unitario asignado a la tarifa. |
| Campo Costo (Edición) | `#costo2` | `input` | Permite modificar el costo unitario de una tarifa existente. |
| Botón Guardar Registro | `#btnSaveMat` | `click` | Persiste el nuevo preciario e inyecta la traza en el log de auditoría. |
| Botón Guardar Edición | `#btnSaveEdit` | `click` | Actualiza la tarifa existente en la base de datos central. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Certificación / Tarifas
    participant Vista as Consola Preciarios 2020
    participant Orquestador as Orquestador Backend Preciarios
    participant Modelo as Modelo Transaccional de Tarifas
    participant BD as Base de Datos Central (obra2.0)

    Gestor->>Vista: Ingresa a la consola /mantPreciario
    Vista->>Orquestador: Cargar interfaz inicial y verificar permiso RBAC 287
    Orquestador->>Modelo: Consultar catálogos de EECC, Zonales, Estaciones y Precios
    Modelo->>BD: Ejecutar consultas de parámetros de preciarios
    BD-->>Modelo: Retornar listas maestras
    Modelo-->>Orquestador: Entrega estructuras de datos
    Orquestador-->>Vista: Despliega selectores de filtro y grilla inicial #contTabla

    alt Registro de Nuevo Preciario
        Gestor->>Vista: Presiona 'Nuevo Preciario' (#modalRegPreciario)
        Vista->>Orquestador: Solicitar combos para formulario de alta
        Orquestador-->>Vista: Despliega modal con opciones de EECC, Zonal y Estaciones
        Gestor->>Vista: Completa selección, ingresa costo (#costo) y presiona 'Guardar'
        Vista->>Orquestador: Transmitir datos de la nueva tarifa
        Orquestador->>Modelo: Registrar tarifa e inyectar log de auditoría
        Modelo->>BD: Guardar registro de preciario y log delta
        BD-->>Modelo: Confirmar inserción exitosa
        Modelo-->>Orquestador: Retornar estado conforme
        Orquestador-->>Vista: Cerrar modal, notificar éxito y recargar grilla #contTabla
    end
```

---

## 5. Reglas de Negocio, Validaciones y Excepciones

- **RN-FIJ-017 (Tarifación Única por Combinación):** No se permite duplicar una tarifa activa para la misma combinación de EECC, Zonal, Estación y Tipo de Precio en el catálogo 2020.
- **RN-FIJ-018 (Auditoría de Cambios Tarifarios):** Todo cambio o actualización de costo unitario genera automáticamente un registro inmutable en el historial de auditoría de preciarios.
- **Control de Acceso RBAC:** El acceso a la consola `/mantPreciario` requiere el permiso explícito `287` dentro del módulo de Mantenimiento de Certificación (`ID_PERMISO_PADRE_MANTENIMIENTO_CERTIFICACION`).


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

#### Capacidad 1: Consola de Mantenimiento de Preciarios y Tarifarios 2020 [HU-FIJ-027]
* **Propósito Operativo:** Administrar la parametrización, consulta, edición y control de baremos, precios o kits de obra garantizando consistencia presupuestal.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `283`.
* **Lógica de Decisión y Reglas de Negocio:** Validación de campos obligatorios, prevención de registros duplicados y auditoría de modificaciones.
* **Resultado y Efecto de Negocio:** Baremos y tablas de mantenimiento actualizadas para el cálculo automático de partidas y certificaciones.
* 📌 *Traza Legacy de Verificación:* Módulo `mantPreciario` (`controllers/cf_mantenimiento/C_preciario.php`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Certificación y Liquidación:** Liquidación de actas Capex y Opex bajo costos normados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Actualización Exitosa de Registro**
  - *Dado* que el gestor ingresa a la consola con permisos vigentes.
  - *Cuando* completa los campos requeridos y presiona guardar.
  - *Entonces* el sistema valida la transacción y refresca la grilla de consulta.
