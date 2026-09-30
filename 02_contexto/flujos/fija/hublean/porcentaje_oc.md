---
flow_id: "FLUJO-HUB-019"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Mantenimiento Porcentaje MO (FIJA / MOVIL)"
route: "getPorcentajeOC"
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-GLO-001
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-091"
---

# Especificación de Flujo de Proceso: Mantenimiento Porcentaje MO (FIJA / MOVIL)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Parametrización y control operacional del porcentaje máximo de Mano de Obra (MO) configurado en la tabla `page_settings` para los dominios FIJA y MOVIL/Transporte desde la consola HubLean (`getPorcentajeOC`).

### 1.2 Alcance y Pestañas Operativas
Aplica a la consulta y actualización de porcentajes de MO en la vista física `v_mant_porcentaje_mo.php`, el controlador `C_mant_porcentaje_mo.php` y el modelo `Módulo de Configuración de Porcentaje.php`. La consola está dividida en **2 pestañas principales (`nav-tabs`)**:

1. **Pestaña FIJA (`#porcentaje_fija` / `#fija-tab`)**:
   - Botón `CONSULTAR` (`filtrarTabla()`) $\rightarrow$ Dispara DataTables server-side `dtPercentFija()` con `isTransporte = false`.
   - Grilla `#tblPorcentajeFija`: Muestra los parámetros de porcentaje de MO para proyectos de Fija almacenados en `db_fija.page_settings`.
   - Acción `Editar`: Despliega el modal `#modalEditPorcentaje` para modificar el valor decimal.
2. **Pestaña MOVIL (`#porcentaje_movil` / `#movil-tab`)**:
   - Botón `CONSULTAR` (`filtrarTabla()`) $\rightarrow$ Dispara DataTables server-side `dtPercentMovil()` con `isTransporte = true`.
   - Grilla `#tblPorcentajeMovil`: Muestra los parámetros de porcentaje de MO para proyectos Móvil/Transporte almacenados en `db_transporte.page_settings`.
   - Acción `Editar`: Despliega el modal `#modalEditPorcentaje` para modificar el valor decimal.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Sistema / Roles RBAC** | Responsable (R) / Aprobador (A) | Consulta y actualiza el valor del porcentaje de MO para Fija y Móvil (Permiso ID `438`). |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta los límites de porcentaje vigentes para validación de solicitudes de liquidación MO. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida credenciales RBAC, ejecuta peticiones DataTables paginadas y persiste en `page_settings`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Mantenimiento Porcentaje MO (FIJA / MOVIL)
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Mantenimiento Porcentaje MO (FIJA / MOVIL)"] --> B["Carga Inicial de Grilla Consola"]
    B --> C{"¿Ajuste de Umbral de Porcentaje de OC?"}
    C -- "Filtrar por Criterios" --> D1["Aplicar Seleccionar Filtros Operativos en Consola"]
    C -- "Gestionar Parámetros" --> D2["Desplegar Formulario Modal de Edición en Formulario y Validar"]
    C -- "Exportar Reporte Excel" --> D3["Ejecutar Exportar Matriz Consolidada Excel Excel"]
    
    D1 --> E1["Actualizar Registros en Tabla UI en Consola"]
    D2 --> E2{"¿Parámetro Valido?"}
    E2 -- "No" --> F1["🔴 Notificar Campo Obligatorio Faltante en Consola"]
    E2 -- "Sí" --> F2["Persistir Registro en Base de Datos en Repositorio de BD"]
    D3 --> G["🟢 Descarga de Archivo Completada"]
    F2 --> H["🟢 Fin: Operación de Mantenimiento Porcentaje MO (FIJA / MOVIL) Completada"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#fija-tab` | Pestaña Nav-Tab | FIJA | Activa el contenedor `#porcentaje_fija` e invoca `dtPercentFija()`. |
| `#movil-tab` | Pestaña Nav-Tab | MOVIL | Activa el contenedor `#porcentaje_movil` e invoca `dtPercentMovil()`. |
| `#tblPorcentajeFija` | Tabla DataGrid | Grilla Porcentaje Fija | Carga de Grilla server-side paginado del porcentaje de MO para Fija. |
| `#tblPorcentajeMovil` | Tabla DataGrid | Grilla Porcentaje Móvil | Carga de Grilla server-side paginado del porcentaje de MO para Móvil/Transporte. |
| `#modalEditPorcentaje` | Formulario Modal | Editar Porcentaje | Formulario emergente para la actualización del porcentaje de MO. |
| `#txtPorcentaje` | Input Text | Porcentaje | Campo numérico para ingresar el nuevo porcentaje (ej. `0.85` o `85%`). |
| `#btnSavePorcentaje` | Botón Submit | Guardar | Invocación asíncrona hacia `savePorcentaje`. |

### 3.2 Campos y Datos de Negocio (Grillas Físicas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `num_fila` | NRO | Entero | Número secuencial de fila generado mediante `ROW_NUMBER() OVER(ORDER BY id)`. |
| `porcentaje` | PORCENTAJE | Porcentaje | Valor formateado de porcentaje `CONCAT(FORMAT(percentage * 100, 2), '%')`. |
| `acciones` | ACCIONES | Componente UI | Botón de acción `Editar` (Lápiz) para abrir modal `#modalEditPorcentaje`. |

### 3.5 Estructura de Campos Exportados (Parámetros de Tolerancia MO)

| Nº | Nombre de Campo / Columna | Tipo de Dato | Valor de Negocio y Regla Asociada |
| :---: | :--- | :--- | :--- |
| 1 | `Dominio Red` | Alfanumérico | Ámbito de aplicación del porcentaje (Red Fija / Red Móvil Transporte). |
| 2 | `ID Configuración` | Entero | Identificador único del parámetro en la tabla `page_settings`. |
| 3 | `Valor Porcentaje Decimal` | Decimal | Valor numérico absoluto del umbral de tolerancia. |
| 4 | `Porcentaje Formateado` | Texto | Representación porcentual visible (% Exceso Tolerado). |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-POR-001` | Falta de Permiso 438 en sesión del usuario | Bloquear acceso y redirigir a Login | `Redirección Login` |
| `ESC-POR-002` | Valor de porcentaje no numérico o negativo | Detener envío y exigir valor válido | `"Ingresar un valor numérico válido"` |
| `ESC-POR-003` | Falla en transacción SQL sobre `page_settings` | Revertir cambios y notificar error | `"No se pudo actualizar el porcentaje"` |

---

## 4. Auditoría y Trazabilidad

Todo cambio en el porcentaje de MO modifica el registro único `id = 1` de la tabla `page_settings` en la base de datos `db_fija` o `db_transporte`, afectando inmediatamente los algoritmos de validación de liquidación de obras para los contratos vigentes.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-091`**: Configuración de Porcentaje de Tolerancia y Umbrales OC (Estado: Draft)
