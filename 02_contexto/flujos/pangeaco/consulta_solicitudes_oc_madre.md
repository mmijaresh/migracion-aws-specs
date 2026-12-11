---
flow_id: FLUJO-PAN-004
name: Flujo Oficial de Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
application: PangeaCo / Gestión Administrativa - Solicitudes OC
version: 1.0.0
status: APROBADO
participants:
  - Gestor Administrativo / Analista Finanzas OPEX-CAPEX / Auditor (Usuario RBAC)
  - Microfrontend Angular (Módulo Gestión Administrativa OC)
  - Backend ms-pangeaco-query (Spring Boot 3 en AWS)
  - Base de Datos Histórica (pangea_db_dev)
  - Repositorio Cloud Storage (AWS S3)
---

# Flujo Oficial de Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre

> **Identificador del Flujo:** `FLUJO-PAN-004`  
> **Dominio de Negocio:** `pangeaco`  
> **Módulo Funcional:** Gestión Administrativa / `Solicitud OC Item Madre (OPEX)` y `Solicitud OC Item Madre (CAPEX)`  
> **Microservicio Destino:** `ms-pangeaco-query` (Spring Boot 3 en AWS - Modo Solo Lectura)  
> **Base de Datos:** `pangea_db_dev`  
> **Servicios Relacionados:** AWS S3 (Descarga de documentos de Actas de Certificación)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer el flujo de consulta y auditoría financiera-contable para las bandejas administrativas de **Solicitud OC Item Madre OPEX** y **Solicitud OC Item Madre CAPEX**, permitiendo consultar todas las transacciones de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`), sus imputaciones presupuestarias específicas, sus datos SAP (`SolPed`, `Orden Compra`, `Código de Certificación`, `Contrato Marco`, `Material`, cálculo `P * Q`) y el modal de detalle de posiciones, operando al 100% en modo de solo lectura.

### 1.2 Alcance Funcional (Solo Lectura)
1. **Bandeja OPEX (28 Columnas):** Consulta de solicitudes de subproyectos OPEX exhibiendo `CeCo`, `Cuenta`, `Área Funcional` y `Línea OPEX`.
2. **Bandeja CAPEX (26 Columnas):** Consulta de solicitudes de subproyectos CAPEX exhibiendo los elementos de inversión `PEP1` y `PEP2` bajo control de permisos RBAC.
3. **Filtrado por Obra Madre:** Modal de búsqueda puntual por código de Itemplan Madre (`M-EXT-YY-MM-XXX`) y filtro rápido sobre la grilla.
4. **Modal Detalle de Posiciones de Solicitud OC:** Desglose tabular de la solicitud con `Itemplan Madre`, `Subproyecto`, `Nombre Proyecto`, `Costo MO`, `SolPed`, `OC` y `Posición`.
5. **Acciones Contextuales en Transacciones de Certificación:** Para las filas de tipo `CERTIFICACION OC`, acceso directo al modal de `Ver Itemplans Hijos` (`HU-PAN-002`) y descarga del documento de `Acta` en PDF (`HU-PAN-006`).

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Administrativo / Finanzas | Auditor SAP | Frontend Angular (UI) | ms-pangeaco-query | Cloud Storage (S3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Acceso a Bandeja OC OPEX / CAPEX** | **R** | **R** | C | **A / R** | - |
| **Filtrado por Código Itemplan Madre** | **R** | **R** | C | **R** | - |
| **Consulta de Detalle de Posiciones SAP** | **R** | **R** | C | **R** | - |
| **Consulta de Itemplans Hijos en Certificación** | **R** | **R** | C | **R** | - |
| **Descarga de Acta en Certificación OC** | **R** | **R** | C | **R** | **A / R** |
| **Exportación Contable (Excel / CSV / PDF)** | **R** | **R** | C | **R** | - |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo Poka-Yoke)

```mermaid
flowchart TD
    subgraph S1 ["1. Selección de Bandeja Presupuestaria y Filtrado"]
        start_node(["🟢 Inicio: Acceso a Gestión Administrativa OC"])
        decision_presupuesto{"¿Qué tipo de presupuesto<br>desea auditar?"}
        act_nav_opex["Navegar a: Solicitud OC Item Madre OPEX"]
        act_nav_capex["Navegar a: Solicitud OC Item Madre CAPEX (Validar Permiso CAPEX)"]
        act_abrir_filtro["Abrir modal Filtrar: Ingresar Código Itemplan Madre (Opcional)"]
        act_ejecutar_filtro["Presionar botón: Aceptar para consultar solicitudes"]
        decision_resultados{"¿Se encontraron<br>solicitudes OC?"}
        act_sin_resultados["Mostrar mensaje: No se encontraron solicitudes OC para el criterio ingresado"]
        act_render_opex["Renderizar grilla OPEX (28 col): CeCo, Cuenta, Área Funcional, Línea OPEX y P*Q"]
        act_render_capex["Renderizar grilla CAPEX (26 col): PEP1, PEP2, SolPed, OC y P*Q"]
        decision_accion_fila{"¿Qué acción de auditoría<br>desea realizar en la fila?"}
    end

    subgraph S2 ["2. Desglose de Posiciones SAP y Sustentos de Certificación"]
        act_btn_detalle["Clic en botón: Ver Detalle de Solicitud"]
        act_modal_detalle["Desplegar modal Detalle Solicitud: Itemplan, Subproyecto, Costo MO, SolPed, OC y Posición"]

        decision_es_certi{"¿La transacción es<br>CERTIFICACIÓN OC?"}
        act_btn_hijos["Clic en botón: Ver Itemplans Hijos"]
        act_modal_hijos["Desplegar modal de Itemplans Hijas vinculadas y montos liquidados"]
        act_btn_acta["Clic en botón: Descargar Acta"]
        act_descarga_s3["Obtener PDF del Acta firmada desde Cloud Storage"]
    end

    subgraph S3 ["3. Exportación Financiera y Cierre"]
        act_exportar["Seleccionar exportación: Excel, CSV, PDF o Copiar"]
        act_descargar_reporte["Generar archivo con la totalidad de columnas contables y SAP"]
        end_node(["🔴 Fin: Consulta Administrativa OC Completada"])
    end

    start_node --> decision_presupuesto
    decision_presupuesto -- "OPEX" --> act_nav_opex --> act_abrir_filtro
    decision_presupuesto -- "CAPEX" --> act_nav_capex --> act_abrir_filtro
    act_abrir_filtro --> act_ejecutar_filtro --> decision_resultados

    decision_resultados -- "No" --> act_sin_resultados --> act_abrir_filtro
    decision_resultados -- "Sí (OPEX)" --> act_render_opex --> decision_accion_fila
    decision_resultados -- "Sí (CAPEX)" --> act_render_capex --> decision_accion_fila

    decision_accion_fila -- "Ver Posiciones SAP" --> act_btn_detalle --> act_modal_detalle --> act_exportar
    decision_accion_fila -- "Sustentos Certificación" --> decision_es_certi
    decision_es_certi -- "Ver Hijos" --> act_btn_hijos --> act_modal_hijos --> act_exportar
    decision_es_certi -- "Descargar Acta" --> act_btn_acta --> act_descarga_s3 --> act_exportar
    decision_accion_fila -- "Exportar Tabla" --> act_exportar

    act_exportar --> act_descargar_reporte --> end_node
```

---

## 3. Tipos de Transacción y Estados de la Solicitud OC

### 3.1. Clasificación de Transacciones (`Transacción`)
1. **`CREACION OC`**: Solicitud inicial para la emisión de la Cesta (`SolPed`) y la Orden de Compra al aperturar la Obra Madre.
2. **`EDICION OC`**: Solicitud de ajuste presupuestario (`Costo SAP`) por variación de metrados o montos de las obras hijas.
3. **`CERTIFICACION OC`**: Solicitud de liberación de pago/certificación una vez concluida la obra y completado el circuito de firmas del acta.
4. **`ANULACION POS. OC`**: Solicitud de baja o anulación de posición de orden de compra.

### 3.2. Máquina de Estados Observables de la Solicitud OC

```mermaid
stateDiagram-v2
    [*] --> PENDIENTE_FIRMA: Solicitud de Certificación generada (En circuito de firmas)
    PENDIENTE_FIRMA --> PENDIENTE_ATENCION: Circuito de firmas completado (Acta aprobada)
    [*] --> PENDIENTE_ATENCION: Solicitud de Creación o Edición emitida
    PENDIENTE_ATENCION --> ATENDIDO: Validada con SolPed, OC o Código de Certificación SAP
    PENDIENTE_ATENCION --> CANCELADO: Solicitud anulada o rechazada
    ATENDIDO --> [*]
    CANCELADO --> [*]
```

---

## 4. Matriz de Caminos E2E (7 Dimensiones)

| Dimensión de Camino | Escenario Operativo | Comportamiento del Sistema (Frontend / Backend) | Estado Observable |
| :--- | :--- | :--- | :--- |
| **1. Camino Feliz (Consulta OPEX / CAPEX)** | Usuario filtra por un código de Obra Madre o consulta el listado general. | Backend filtra por tipo de presupuesto (`OPEX` o `CAPEX`), calcula `Q` y `P*Q` y retorna las columnas contables respectivas. | Grilla renderizada con scroll horizontal fluido y controles de exportación. |
| **2. Filtro sin Coincidencias** | Usuario ingresa un código de Itemplan Madre que no pertenece al tipo de presupuesto de la bandeja actual (ej. busca una obra CAPEX en la bandeja OPEX). | Backend retorna lista vacía (`[]`); Frontend informa que no existen solicitudes para ese criterio en el tipo de presupuesto actual. | Mensaje claro en tabla sin errores de ejecución. |
| **3. Exclusión de Certificaciones sin Firma Completa** | Existe una solicitud de `CERTIFICACION OC` cuyo circuito de firmas de acta quedó incompleto. | En cumplimiento de `RN-PAN-008`, la consulta solo proyecta en bandeja aquellas certificaciones con firma multinivel completada. | Consistencia con las reglas de gobernanza administrativa. |
| **4. Prevención de División por Cero en Cálculo `Q`** | Registro histórico atípico donde el `preciario` (`P`) de la obra madre es `0` o `NULL`. | Backend aplica cláusula de seguridad (`NULLIF(preciario, 0)`) retornando `0.00` en `Q` sin producir excepción aritmética. | Celda `Q` mostrada como `0.00` mantendo la estabilidad de la grilla. |
| **5. Control de Acceso RBAC a Bandeja CAPEX** | Usuario sin el permiso específico de gestión CAPEX intenta acceder a la vista o API de CAPEX. | Guard de Angular y filtro de autorización en Spring Boot bloquean la petición con HTTP 403 Forbidden. | Acceso denegado y registro en bitácora de seguridad. |
| **6. Obra en Certificación sin Archivo de Acta en S3** | Fila de `CERTIFICACION OC` carece de ruta de archivo de acta o el objeto no se halla en S3. | El botón de descarga de acta no se renderiza si la ruta es vacía, o muestra aviso controlado (`MSG-PAN-003`) al intentar descargar. | Experiencia de usuario protegida contra enlaces rotos. |
| **7. Inmutabilidad Financiera (Zero Mutation)** | Usuario consulta solicitudes que quedaron en estado `PENDIENTE`. | A diferencia del legacy, no se renderizan los botones de validación ni los modales de ingreso de `SolPed`, `OC`, `Costo SAP` ni carga de Excel. | Datos financieros e históricos 100% protegidos contra alteraciones. |

---

## 5. Contratos Conceptuales de Integración (APIs de Solo Lectura)

### 5.1. Consulta de Solicitudes OC de Obra Madre (OPEX y CAPEX)
* **Método y Ruta:** `GET /api/v1/pangeaco/solicitudes-oc-madre`
* **Parámetros de Consulta (Query Params):**
  - `tipoPresupuesto` (obligatorio, enum: `OPEX` | `CAPEX`)
  - `itemplanMadre` (opcional, string, ej: `"M-EXT-24-12-001"`)
  - `codigoSolicitud` (opcional, string, ej: `"OP-2024-12-00001"`)
  - `page` (integer, default: `0`)
  - `size` (integer, default: `20`)
* **Respuesta Esperada (HTTP 200):** Lista paginada con:
  - **Campos Comunes:** `itemplanMadre`, `codigoSolicitud`, `tipoSolicitudId`, `tipoSolicitudDesc`, `proyecto`, `subproyecto`, `empresaColab`, `estadoSolicitud`, `costoTotal`, `costoSap`, `plan`, `fechaCreacion`, `usuarioValida`, `fechaValida`, `solpedCesta`, `ordenCompra`, `codigoCertificacion`, `fechaCancelacion`, `situacionEstatus`, `contratoMarco`, `codigoMaterial`, `precioUnitarioP`, `cantidadEquivalenteQ`, `montoTotalPQ`, `tieneActa`.
  - **Campos Exclusivos OPEX:** `ceco`, `cuenta`, `areaFuncional`, `lineaOpex`.
  - **Campos Exclusivos CAPEX:** `pep1`, `pep2`.

### 5.2. Consulta de Detalle de Posiciones de una Solicitud OC
* **Método y Ruta:** `GET /api/v1/pangeaco/solicitudes-oc-madre/{codigoSolicitud}/posiciones`
* **Respuesta Esperada (HTTP 200):** Lista de posiciones con: `itemplanMadre`, `subproyecto`, `nombrePlan`, `costoMo`, `solpedCesta`, `ordenCompra`, `posicion`.

---

## 6. Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/pangeaco.md`)

* **`RN-PAN-008` (Visibilidad de Certificación OC Condicionada a Firma Completa):** Las solicitudes de tipo `CERTIFICACION OC` exigen contar con el estado de firma digital completado para mostrarse en las bandejas administrativas OPEX y CAPEX.
* **`RN-PAN-009` (Cálculo de Equivalencia `P`, `Q` y `P*Q`):** El monto `Costo Total` (`P*Q`) suma los costos unitarios de mano de obra asociados a la solicitud, `P` representa el preciario del contrato de la Obra Madre, y `Q` se obtiene como el cociente redondeado a 2 decimales (`Costo Total / P`).
* **`RN-PAN-010` (Imputación Presupuestaria Diferenciada OPEX vs. CAPEX):** Separación estricta de vistas y columnas contables según el tipo de presupuesto del subproyecto (`OPEX`: CeCo, Cuenta, Área Funcional, Línea OPEX; `CAPEX`: PEP1 y PEP2).

