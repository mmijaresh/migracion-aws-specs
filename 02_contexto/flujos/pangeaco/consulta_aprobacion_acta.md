---
flow_id: FLUJO-PAN-005
name: Flujo Oficial de Consulta Histórica de Bandeja de Aprobación de Actas y Etapa de Firma Digital de Obra Madre
domain: pangeaco
application: PangeaCo / Gestión de Obra Madre - Aprobación de Acta
version: 1.0.0
status: APROBADO
participants:
  - Jefe EECC / Jefe de Obra / Gerente / Administrador (Usuario RBAC)
  - Microfrontend Angular (Módulo Aprobación de Acta - Item Madre)
  - Backend ms-pangeaco-query (Spring Boot 3 en AWS)
  - Base de Datos Histórica (pangea_db_dev)
  - Repositorio Cloud Storage (AWS S3)
---

# Flujo Oficial de Consulta Histórica de Bandeja de Aprobación de Actas y Etapa de Firma Digital de Obra Madre

> **Identificador del Flujo:** `FLUJO-PAN-005`  
> **Dominio de Negocio:** `pangeaco`  
> **Módulo Funcional:** Gestión de Obra Madre / `Aprobación de Acta - Item Madre`  
> **Microservicio Destino:** `ms-pangeaco-query` (Spring Boot 3 en AWS - Modo Solo Lectura)  
> **Base de Datos:** `pangea_db_dev`  
> **Servicios Relacionados:** AWS S3 (Descarga de Actas en PDF y Evidencias de Obras Hijas)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Especificar el flujo de consulta y auditoría de gobernanza para la **Bandeja de Aprobación de Acta - Item Madre**, permitiendo visualizar las solicitudes de certificación de Obras Madre (`CERTIFICACION OC`), la etapa exacta en que se encuentra su circuito de firma digital (`Estado Firma`), sus datos contables y financieros (`Orden Compra`, `Costo Total`, `CeCo`, `Cuenta`, `Área Funcional`), así como el acceso a sus Itemplans Hijos y al archivo PDF del acta en modalidad 100% de solo lectura.

### 1.2 Alcance Funcional (Solo Lectura)
1. **Bandeja de Aprobación de Actas (14 Columnas):** Visualización tabular con `Itemplan` (Madre), `Solicitud`, `Proyecto`, `Subproyecto`, `EECC`, `Orden Compra`, `Costo Total`, `Estado Firma`, `Transacción`, `Estado Sol.`, `CeCo`, `Cuenta` y `Área Funcional`.
2. **Segregación por Rol, Subproyecto y Etapa de Firma (`RN-PAN-011`):** Filtrado automático según el perfil del usuario (visibilidad global para Administrador; visibilidad por rol en el subproyecto y etapa de firma para Jefe EECC, Jefe de Obra y Gerente).
3. **Filtrado Multicriterio:** Búsqueda por código de Itemplan Madre, Subproyecto y Estado de Firma.
4. **Inspección de Sustentos (Reutilización Transversal):** Apertura del modal de `Itemplans Hijas` (`HU-PAN-002`), visualización de `Evidencias de Campo` (`HU-PAN-010`) y descarga directa del PDF del `Acta` (`HU-PAN-006`).

### 1.3 Matriz RACI

| Actividad Operativa | Jefe EECC / Jefe Obra / Gerente | Administrador Pangea | Frontend Angular (UI) | ms-pangeaco-query | Cloud Storage (S3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Acceso y Filtrado por Rol/Etapa (`RN-PAN-011`)** | **R** | **R** | C | **A / R** | - |
| **Búsqueda por Código Itemplan / Subproyecto** | **R** | **R** | C | **R** | - |
| **Consulta de Itemplans Hijas y Evidencias** | **R** | **R** | C | **R** | **A / R** |
| **Descarga de Documento PDF de Acta** | **R** | **R** | C | **R** | **A / R** |
| **Exportación de Bandeja (Excel / CSV / PDF)** | **R** | **R** | C | **R** | - |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo Poka-Yoke)

```mermaid
flowchart TD
    subgraph S1 ["1. Bandeja de Aprobación de Acta - Item Madre"]
        start_node(["🟢 Inicio: Acceso a Aprobación de Acta"])
        act_nav["Navegar a: Menú Principal > Aprobación de Acta"]
        decision_perfil{"¿Cuál es el perfil del<br>usuario autenticado?"}
        act_carga_admin["Perfil Administrador: Cargar todas las solicitudes de Certificación OC y etapas de firma"]
        act_carga_rol["Perfil Operativo: Filtrar por Rol en Subproyecto y Etapa de Firma asignada"]
        act_render_tabla["Renderizar grilla de 14 columnas con Costo Total y Estado Firma"]
        decision_filtrar{"¿Desea aplicar<br>filtros de búsqueda?"}
        act_modal_filtro["Abrir modal Filtrar: Seleccionar Itemplan Madre, Subproyecto o Estado Firma"]
        act_ejecutar_filtro["Presionar botón: Aceptar y actualizar grilla"]
        decision_hay_registros{"¿Se encontraron<br>actas en bandeja?"}
        act_empty_state["Mostrar mensaje: No existen actas de certificación para los criterios consultados"]
        decision_accion_fila{"¿Qué sustento<br>desea consultar?"}
    end

    subgraph S2 ["2. Inspección de Sustentos e Hijos (Solo Lectura)"]
        act_btn_hijas["Clic en botón: Ver Itemplans Hijos"]
        act_modal_hijas["Desplegar modal Itemplans Hijas con cantidades, precios, montos y total terminado"]
        act_btn_evidencia["Clic en icono: Evidencia de Obra Hija"]
        act_modal_evidencia["Desplegar modal Evidencias y descargar archivos desde Cloud Storage"]

        act_btn_descargar_acta["Clic en botón: Descargar Acta"]
        act_descarga_pdf["Obtener archivo PDF del Acta desde Cloud Storage y descargar al navegador"]
    end

    subgraph S3 ["3. Exportación y Cierre"]
        act_exportar["Seleccionar exportación: Excel, CSV, PDF o Copiar"]
        end_node(["🔴 Fin: Consulta de Aprobación de Acta Completada"])
    end

    start_node --> act_nav --> decision_perfil
    decision_perfil -- "Administrador" --> act_carga_admin --> act_render_tabla
    decision_perfil -- "Jefe EECC / Jefe Obra / Gerente" --> act_carga_rol --> act_render_tabla
    act_render_tabla --> decision_filtrar

    decision_filtrar -- "Sí" --> act_modal_filtro --> act_ejecutar_filtro --> decision_hay_registros
    decision_filtrar -- "No" --> decision_hay_registros

    decision_hay_registros -- "No" --> act_empty_state --> act_modal_filtro
    decision_hay_registros -- "Sí" --> decision_accion_fila

    decision_accion_fila -- "Ver Obras Hijas" --> act_btn_hijas --> act_modal_hijas --> act_btn_evidencia --> act_modal_evidencia --> act_exportar
    decision_accion_fila -- "Descargar Acta PDF" --> act_btn_descargar_acta --> act_descarga_pdf --> act_exportar
    decision_accion_fila -- "Exportar Grilla" --> act_exportar

    act_exportar --> end_node
```

---

## 3. Máquina de Estados del Circuito de Firma Digital (`Estado Firma`)

El campo `Estado Firma` (`idEstadoFirma`) refleja la progresión jerárquica de validación del acta de certificación de la Obra Madre:

```mermaid
stateDiagram-v2
    [*] --> PENDIENTE_JEFE_EECC: Solicitud de Certificación generada (Etapa 1 - Rol 3)
    PENDIENTE_JEFE_EECC --> PENDIENTE_JEFE_OBRA: Firma registrada por Jefe EECC (Etapa 2 - Rol 2)
    PENDIENTE_JEFE_OBRA --> PENDIENTE_GERENTE: Firma registrada por Jefe de Obra / Supervisor (Etapa 3 - Rol 1)
    PENDIENTE_GERENTE --> FIRMA_COMPLETADA: Firma registrada por Gerente (Etapa 5 - Habilita OC)
    FIRMA_COMPLETADA --> [*]
```

| Código Etapa | Estado de Firma Observable | Rol Responsable en Subproyecto | Efecto en el Flujo Administrativo |
| :---: | :--- | :--- | :--- |
| **`1`** | Pendiente Firma Jefe EECC | Rol `3` (Representante EECC) | Primera instancia de conformidad de la contrata. |
| **`2` / `3`** | Pendiente Firma Jefe de Obra / Supervisor | Rol `2` (Jefe de Obra TOP) | Segunda instancia de revisión técnica de obra. |
| **`4`** | Pendiente Firma Gerente | Rol `1` (Gerente TOP) | Instancia ejecutiva de aprobación de certificación. |
| **`5`** | Firma Completada / Aprobada | Todos (Histórico Consolidado) | Habilita la visibilidad en la Bandeja de Solicitud OC (`RN-PAN-008`). |

---

## 4. Matriz de Caminos E2E (7 Dimensiones)

| Dimensión de Camino | Escenario Operativo | Comportamiento del Sistema (Frontend / Backend) | Estado Observable |
| :--- | :--- | :--- | :--- |
| **1. Camino Feliz (Consulta por Administrador)** | Usuario con perfil Administrador ingresa a la bandeja. | Backend retorna el universo de solicitudes de certificación de acta con sus 14 columnas y enlaces de sustento. | Grilla completa con filtros y exportación activos. |
| **2. Consulta Segmentada por Rol y Subproyecto** | Usuario con rol Jefe EECC, Jefe de Obra o Gerente ingresa a la bandeja. | Backend cruza `rol_x_subproyecto` y `usuario_x_rol` mostrando únicamente los subproyectos y etapas de firma correspondientes a su rol (`RN-PAN-011`). | Bandeja acotada a la jurisdicción del actor. |
| **3. Búsqueda sin Resultados** | Filtro por código de Itemplan Madre que no tiene solicitud de certificación de acta o no pertenece al subproyecto del usuario. | Backend responde HTTP 200 con lista vacía; Frontend presenta estado vacío informativo. | Mensaje: *"No existen actas de certificación para los criterios consultados"*. |
| **4. Solicitud sin Archivo PDF Cargado** | Registro histórico en el cual `path_acta` es nulo o vacío. | La columna de acciones omite el botón de descarga de acta, manteniendo habilitado el botón de `Ver Itemplans Hijos`. | Interfaz limpia sin botones rotos. |
| **5. Inspección de Evidencias de Hija en Cascada** | Usuario abre el modal `Itemplans Hijas` y desde allí selecciona `Evidencia` de una hija específica. | El sistema gestiona la superposición limpia de modales (`#modalItemplanHijas` $\rightarrow$ `#modalEvidencias`) sin perder el contexto de la bandeja principal. | Navegación fluida en 2 niveles de profundidad. |
| **6. Control de Permisos RBAC** | Usuario sin rol asignado en ningún subproyecto consulta la bandeja. | La consulta devuelve 0 registros de forma segura sin exponer información financiera de otras áreas. | Bandeja vacía protegida por diseño. |
| **7. Supresión de Botones de Firma (Read-Only)** | Visualización de actas que quedaron en etapas `1`, `2` o `4` al cierre del legacy. | No se renderiza el check de validación individual ni el botón de validación masiva automática. | Inmutabilidad total del estado de firma histórico. |

---

## 5. Contratos Conceptuales de Integración (APIs de Solo Lectura)

### 5.1. Consulta de Bandeja de Aprobación de Acta - Item Madre
* **Método y Ruta:** `GET /api/v1/pangeaco/aprobaciones-acta-madre`
* **Parámetros de Consulta (Query Params):**
  - `itemplanMadre` (opcional, string)
  - `idProyecto` (opcional, integer)
  - `idSubProyecto` (opcional, integer)
  - `idEstadoFirma` (opcional, integer: `1`, `2`, `4`, `5`)
  - `page` (integer, default: `0`)
  - `size` (integer, default: `20`)
* **Respuesta Esperada (HTTP 200):** Lista paginada con: `itemplanMadre`, `codigoSolicitud`, `proyecto`, `subproyecto`, `empresaColab`, `ordenCompra`, `costoTotal`, `idEstadoFirma`, `etapaFirmaDesc`, `tipoSolicitudDesc`, `estadoSolicitudDesc`, `ceco`, `cuenta`, `areaFuncional`, `tieneActa`.

---

## 6. Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/pangeaco.md`)

* **`RN-PAN-011` (Enrutamiento y Visibilidad de Bandeja de Aprobación de Acta por Rol, Subproyecto y Etapa de Firma):** La visibilidad de registros se determina por el perfil Administrador (acceso total) o por la asignación del usuario a un rol específico dentro del subproyecto (`Jefe EECC` $\rightarrow$ Etapa 1, `Jefe de Obra` $\rightarrow$ Etapa 2, `Gerente` $\rightarrow$ Etapa 4).
* **`RN-PAN-003` (Aprobación Multinivel para Acta IP Madre):** Cumplimiento y trazabilidad de las 3 instancias de firma (EECC, Jefe de Obra, Gerente).
* **`RN-PAN-008` (Visibilidad de Certificación OC Condicionada a Firma Completa):** Articulación directa entre el cierre de firma en esta bandeja (`idEstadoFirma = 5`) y su aparición en las bandejas de Solicitudes OC OPEX/CAPEX.
* **`RN-PAN-005` (Inmutabilidad Estricta en Consulta Histórica):** Desactivación total de firmas individuales o masivas en el entorno migrado.

