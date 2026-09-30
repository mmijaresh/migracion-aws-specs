---
flow_id: "FLUJO-HUB-011"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Mantenimiento de Rangos UIP Paquetizado"
route: "RangoUip/main"
applicable_business_rules:
  - RN-FIJ-015
  - RN-FIJ-016
participants:
  - "Administrador de Preciarios y Tarifas"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-084"
---

# Especificación de Flujo de Proceso: Mantenimiento de Rangos UIP Paquetizado

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, parametrización y control operacional del catálogo maestro de Rangos UIP (Unidades de Importe de Partida) para proyectos paquetizados (`RangoUip/main`). Permite definir los umbrales mínimo y máximo de UIP (`txtRangoInicio`, `txtRangoFin`) y su descripción para el control tarifario y cálculo de liquidaciones.

### 1.2 Alcance
Aplica a la consulta, creación, modificación e inactivación de rangos UIP en la vista física `v_mant_rango_uip.php`, el controlador `C_mant_rango_uip.php` y el modelo `M_rango_uip.php`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador de Preciarios y Tarifas** | Responsable (R) / Aprobador (A) | Define los límites numéricos inicial/final de UIP y la denominación del rango. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Audita la matriz de rangos UIP configurada para validación de valorizaciones. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida no solapamiento de umbrales, actualiza `rango_uip` e inscribe la bitácora `log_rango_uip`. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Físico de Creación y Edición de Rangos UIP
```mermaid
flowchart TD
    A["🟢 Inicio: Consola Mantenimiento de Rangos UIP (RangoUip/main)"] --> B["Consultar Grilla #tblRangoUIP (Rango Inicio, Rango Fin, Descripción, Estado, Acciones)"]
    B --> C{"¿Edición de Umbral de Rango UIP?"}
    
    C -- "Crear Nuevo Rango UIP" --> D1["Desplegar Modal #modalRangoUip Modal de Edición #modalRegistrarRangoUIP"]
    C -- "Editar Rango UIP Existente" --> D2["Seleccionar Fila en Grilla #tblRangoUIP y Cargar Umbrales Actuales en Modal"]
    C -- "Exportar Matriz de Rangos" --> D3["Generar Archivo XLSX de Rangos UIP"]
    
    D1 --> E1["Ingresar Umbral Inicial (txtRangoInicio), Umbral Final (txtRangoFin) y Descripción (txtDescripcion)"]
    D2 --> E2["Modificar Umbral Inicial (txtRangoInicio), Umbral Final (txtRangoFin) o Descripción (txtDescripcion)"]
    
    E1 --> F1["Clic en Botón Guardar (#btnSaveRangoUIP)"]
    E2 --> F1
    
    F1 --> G1{"¿Todos los Campos Obligatorios se Encuentran Completos?"}
    G1 -- "No" --> H1["🔴 Notificación: 'Ingrese valores numéricos válidos para el rango inicio, rango fin y descripción'"]
    G1 -- "Sí" --> G2{"¿Rango Fin es Mayor a Rango Inicio y No Existe Solapamiento en BD?"}
    
    G2 -- "No: Umbrales Inválidos o Solapados" --> H2["🔴 Notificación: 'El rango final debe ser estrictamente mayor al inicial y no solaparse con rangos existentes'"]
    G2 -- "Sí: Umbrales Conformes" --> H3["Persistir Nuevo Rango UIP en Tabla rango_uip e Inscribir Bitácora log_rango_uip"]
    
    H3 --> I1["🟢 Notificación: 'Rango UIP registrado y guardado correctamente'"]
    I1 --> J1["Cerrar Modal e Recargar Grilla Server-Side #tblRangoUIP"]
    D3 --> K1["🟢 Descarga de Matriz XLSX de Rangos UIP Completada"]
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `txtRangoInicio` | Campo de Entrada Numérico | Rango Inicio (UIP) | Valor numérico decimal correspondiente al umbral inferior del rango. |
| `txtRangoFin` | Campo de Entrada Numérico | Rango Fin (UIP) | Valor numérico decimal correspondiente al umbral superior del rango. |
| `txtDescripcion` | Área de Texto | Descripción Rango | Denominación o nombre descriptivo asignado al rango UIP. |
| `btnSaveRangoUIP` | Botón de Acción | Guardar Rango UIP | Transacción de alta o modificación previa validación de no solapamiento. |
| `tblRangoUIP` | Grilla DataTables | Tabla Matriz de Rangos UIP | Muestra la grilla consolidada de rangos configurados con sus límites y estado. |

### 3.2 Campos y Datos de Negocio (Grilla Físicamente Asociada)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `rango_inicio` | RANGO INICIO | Decimal | Umbral inferior del rango UIP (`txtRangoInicio`). |
| `rango_fin` | RANGO FIN | Decimal | Umbral superior del rango UIP (`txtRangoFin`). |
| `descripcion` | DESCRIPCIÓN | Texto | Nombre descriptivo del rango UIP (`txtDescripcion`). |
| `estado` | ESTADO | Texto | Estado operacional del rango (`ACTIVO` / `INACTIVO`). |
| `acciones` | ACCIONES | UI Controls | Botón `Editar` para abrir modal y modificar los límites del rango. |

### 3.3 Estructura de Campos Exportados en Excel (`exportarRangosUIP`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `RANGO_INICIO` | Valor numérico inicial de UIP | `rango_uip.rango_inicio` |
| `RANGO_FIN` | Valor numérico final de UIP | `rango_uip.rango_fin` |
| `DESCRIPCION` | Texto descriptivo del rango | `rango_uip.descripcion` |
| `ESTADO` | Estado del rango UIP (`ACTIVO`/`INACTIVO`) | `rango_uip.estado` |

---

## 4. Puntos de Integración Asíncrona

- **Validación de No Solapamiento:** Consulta asíncrona a `M_rango_uip` comprobando que `txtRangoFin > txtRangoInicio` y que los límites no intersecten con otros rangos activos en la base de datos.
- **Bitácora de Auditoría:** Inserción automática en `log_rango_uip` guardando `id_usuario`, `fecha_registro` y valores de rango anteriores vs actualizados.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-015` | Inviolabilidad de Umbrales Numéricos | `txtRangoFin` debe ser mayor a `txtRangoInicio` y ambos valores deben ser mayores o iguales a cero. | REGISTRO NUEVO | REGISTRADO |
| `RN-FIJ-016` | Prohibición de Solapamiento | No se permite la creación o edición de rangos cuyo intervalo numérico se traslape con un rango activo existente. | VALIDANDO | REGISTRADO |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_hublean_mantenimiento/C_mant_rango_uip.php`
- **Vista Físicamente Asociada:** `application/views/vf_hublean_mantenimiento/v_mant_rango_uip.php`
- **Modelos SQL Asociados:** `application/models/mf_partida/M_rango_uip.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `getAll()`
- **Propósito:** Retorna la información paginada para la grilla `#tblRangoUIP`.

#### Método Físico: `create()`
- **Propósito:** Valida `txtRangoInicio`, `txtRangoFin` y `txtDescripcion`, verifica la regla de no solapamiento e inscribe el nuevo rango en `rango_uip` y `log_rango_uip`.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-084`**: Mantenimiento de Rangos UIP y Umbrales Presupuestales (Estado: Draft)
