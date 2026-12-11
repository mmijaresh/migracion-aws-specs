---
flow_id: FLUJO-PAN-001
name: Flujo Oficial de Consulta Integral, Jerarquía Hija y Auditoría Histórica de Obras Madre
domain: pangeaco
application: PangeaCo / Gestión de Obra Madre
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Obras Pangea / EECC / Auditor (Usuario RBAC)
  - Microfrontend Angular (Módulo Gestión Obra Madre)
  - Backend ms-pangeaco-query (Spring Boot 3 en AWS)
  - Base de Datos Histórica (pangea_db_dev)
  - Repositorio Cloud Storage (Huawei OBS / AWS S3)
---

# Flujo Oficial de Consulta Integral, Jerarquía Hija y Auditoría Histórica de Obras Madre

> **Identificador del Flujo:** `FLUJO-PAN-001`  
> **Dominio de Negocio:** `pangeaco`  
> **Módulo Funcional:** Gestión de Obra Madre / `Consulta Itemplan Madre`  
> **Microservicio Destino:** `ms-pangeaco-query` (Spring Boot 3 en AWS - Modo Solo Lectura)  
> **Base de Datos:** `pangea_db_dev` (Tablas históricas de consulta: `itemplan_madre`, `itemplan`, `planobra_log`, `solicitud_orden_compra`, `firma_digital_madre`)  
> **Repositorio de Evidencias:** AWS S3 (Bucket de solo lectura para evidencias fotográficas y actas en PDF)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Estandarizar el flujo de navegación, búsqueda multicriterio, consulta jerárquica de obras hijas, auditoría histórica de transiciones de estado, trazabilidad de aprobaciones de actas y seguimiento financiero de órdenes de compra para el sistema **PangeaCo** migrado a AWS, garantizando una experiencia de consulta rápida, segura y 100% de solo lectura.

### 1.2 Alcance Funcional (Solo Lectura)
1. **Acceso Seguro por RBAC:** Validación de credenciales y segregación de obras por empresa colaboradora (`EECC`).
2. **Carga Base y Filtros Dinámicos:** Búsqueda combinada por código Itemplan Madre (`M-EXT-YY-MM-XXX`), Proyecto, Subproyecto y Estados de Obra.
3. **Consulta de Jerarquía Hija:** Desglose tabular de todos los Itemplans Hijos asociados, cantidades ejecutadas, montos unitarios, totales liquidados y acceso a evidencias de campo.
4. **Visor de Evidencias de Campo:** Visualización de fotografías y documentos técnicos cargados durante la ejecución de las obras hijas.
5. **Auditoría de Estados (Log Histórico):** Visualización cronológica del ciclo de vida de la obra madre (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`), con usuario responsable y comentarios.
6. **Auditoría de Firmas y Actas:** Visualización de la cadena de aprobación multinivel (EECC, Jefatura de Obra, Gerencia) y descarga directa del documento oficial del acta en PDF.
7. **Trazabilidad de Órdenes de Compra (Log OC):** Seguimiento de solicitudes de creación, edición y certificación de OC con montos y códigos de certificación.
8. **Exportación Multiformato:** Descarga de reportes tabulares en Excel, CSV y PDF.

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Pangea | Contratista (EECC) | Frontend Angular (UI) | ms-pangeaco-query | Cloud Storage (S3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Acceso a Consulta Obra Madre** | **R** | **R** | C | **R** | - |
| **Filtrado Multicriterio (Itemplan/Proyecto/Estado)** | **R** | **R** | C | **R** | - |
| **Consulta de Itemplans Hijas** | **R** | **R** | C | **R** | - |
| **Visualización de Evidencias de Campo** | **R** | **R** | C | **R** | **A / R** |
| **Consulta de Log de Estados** | **R** | **R** | C | **R** | - |
| **Auditoría de Firmas de Acta** | **R** | **R** | C | **R** | - |
| **Descarga de Documento de Acta (PDF)** | **R** | **R** | C | **R** | **A / R** |
| **Exportación Tabular (Excel / CSV / PDF)** | **R** | **R** | C | **R** | - |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo Poka-Yoke)

```mermaid
flowchart TD
    subgraph S1 ["1. Consola de Consulta y Búsqueda"]
        start_node(["🟢 Inicio: Acceso a Consulta Obra Madre"])
        act_nav["Navegar a: Menú Principal > Gestión de Obra Madre"]
        act_cargar_bandeja["Cargar Bandeja Principal (Últimas obras registradas)"]
        decision_filtros{"¿Desea aplicar<br>filtros avanzados?"}
        act_abrir_filtro["Abrir modal de filtros multicriterio"]
        act_seleccionar_filtros["Seleccionar: Código Itemplan, Proyecto, Subproyecto y Estados"]
        act_ejecutar_busqueda["Presionar botón: Aceptar Filtros"]
        act_render_grilla["Renderizar grilla de resultados con conteo de registros"]
        decision_resultados{"¿Se encontraron<br>registros?"}
        act_empty_state["Mostrar mensaje: No se encontraron obras con los criterios seleccionados"]
        decision_accion_fila{"¿Qué detalle<br>desea auditar?"}
    end

    subgraph S2 ["2. Auditoría Jerárquica e Histórica (Modales)"]
        act_click_hijas["Clic en botón: Ver Itemplans Hijos"]
        act_cargar_hijas["Consultar listado de Itemplans Hijas vinculadas"]
        act_mostrar_modal_hijas["Desplegar modal con grilla de hijas y sumatoria de montos"]
        decision_ver_evidencia{"¿Desea ver evidencias<br>de campo de la hija?"}
        act_click_evidencia["Clic en icono: Evidencia"]
        act_mostrar_evidencia["Cargar galería de fotos y documentos técnicos desde Cloud Storage"]

        act_click_log_estados["Clic en botón: Ver Log de Estados"]
        act_mostrar_log_estados["Desplegar modal con línea de tiempo cronológica de estados y usuarios"]

        act_click_log_acta["Clic en botón: Ver Log Aprobación de Acta"]
        act_mostrar_log_acta["Desplegar modal con circuito de firmas digitales (EECC, Jefatura, Gerencia)"]

        act_click_log_oc["Clic en botón: Ver Log Solicitudes OC"]
        act_mostrar_log_oc["Desplegar modal con historial de solicitudes de OC y códigos de certificación"]

        act_click_descargar_acta["Clic en botón: Descargar Acta Oficial"]
        act_descargar_pdf["Obtener archivo PDF firmado desde Cloud Storage y descargar al navegador"]
    end

    subgraph S3 ["3. Exportación y Cierre"]
        act_exportar_reporte["Seleccionar botón de exportación: Excel, CSV o PDF"]
        act_generar_archivo["Descargar reporte consolidado de la grilla visible"]
        end_node(["🔴 Fin: Consulta Completada"])
    end

    start_node --> act_nav --> act_cargar_bandeja --> decision_filtros
    decision_filtros -- "Sí" --> act_abrir_filtro --> act_seleccionar_filtros --> act_ejecutar_busqueda --> act_render_grilla
    decision_filtros -- "No (Ver iniciales)" --> act_render_grilla
    act_render_grilla --> decision_resultados
    decision_resultados -- "Sin resultados" --> act_empty_state --> act_abrir_filtro
    decision_resultados -- "Con resultados" --> decision_accion_fila

    decision_accion_fila -- "Itemplans Hijas" --> act_click_hijas --> act_cargar_hijas --> act_mostrar_modal_hijas --> decision_ver_evidencia
    decision_ver_evidencia -- "Sí" --> act_click_evidencia --> act_mostrar_evidencia
    decision_ver_evidencia -- "No" --> act_exportar_reporte

    decision_accion_fila -- "Historial Estados" --> act_click_log_estados --> act_mostrar_log_estados --> act_exportar_reporte
    decision_accion_fila -- "Firmas Acta" --> act_click_log_acta --> act_mostrar_log_acta --> act_exportar_reporte
    decision_accion_fila -- "Historial OC" --> act_click_log_oc --> act_mostrar_log_oc --> act_exportar_reporte
    decision_accion_fila -- "Descargar Acta" --> act_click_descargar_acta --> act_descargar_pdf --> act_exportar_reporte
    decision_accion_fila -- "Exportar Grilla" --> act_exportar_reporte

    act_mostrar_evidencia --> act_exportar_reporte
    act_exportar_reporte --> act_generar_archivo --> end_node
```

---

## 3. Máquina de Estados Observables de la Obra Madre

En el sistema legacy, el ciclo de vida de la Obra Madre transitaba por 5 estados oficiales. En la migración a AWS, estos estados se muestran como insignias (*badges*) informativas de solo lectura:

```mermaid
stateDiagram-v2
    [*] --> REGISTRADO: Obra Madre creada con código M-EXT
    REGISTRADO --> LIQUIDADO: Obras Hijas asociadas y liquidadas
    LIQUIDADO --> TERMINADO: Totalidad de hijas concluidas y validadas
    TERMINADO --> EN_CERTIFICACION: Acta de obra firmada y en revisión multinivel
    EN_CERTIFICACION --> CERTIFICADO: Aprobación final por Jefatura y Gerencia con OC atendida
    CERTIFICADO --> [*]
```

| Estado Observable | Color de Insignia Sugerido | Significado Funcional de Negocio |
| :--- | :---: | :--- |
| **`REGISTRADO`** | Gris / Neutro | Obra aperturada inicialmente; hijas en proceso de asignación o inicio. |
| **`LIQUIDADO`** | Azul | Obras hijas terminadas físicamente por la contrata con montos consolidados. |
| **`TERMINADO`** | Púrpura | Liquidación aprobada técnicamente; sumatoria de montos finalizada. |
| **`EN CERTIFICACIÓN`** | Ámbar / Naranja | Acta emitida en circuito de firmas multinivel (EECC, Jefe TOP, Gerente). |
| **`CERTIFICADO`** | Verde | Certificación económica y técnica completada con Orden de Compra asociada. |

---

## 4. Matriz de Caminos E2E (7 Dimensiones)

| Dimensión de Camino | Escenario Operativo | Comportamiento del Sistema (Frontend / Backend) | Estado Observable |
| :--- | :--- | :--- | :--- |
| **1. Camino Feliz (Búsqueda Estándar)** | Usuario ingresa sin filtros o selecciona Proyecto específico. | Retorna grilla paginada con primeras 50 obras ordenadas cronológicamente. | Grilla con datos y paginación activa. |
| **2. Fallo de Validación (Sin Resultados)** | Filtro con código inexistente o combinación de estados sin coincidencias. | Backend retorna lista vacía (HTTP 200 con `[]`). Frontend muestra panel *Empty State* con recomendación de ajuste de filtros. | Mensaje informativo: *"No se encontraron obras con los criterios seleccionados"*. |
| **3. Timeout / Latencia Alta** | Consulta masiva sin filtros por EECC grande con miles de registros. | Timeout preventivo a los 10 segundos en API Gateway con mensaje amigable de reintento. | Toast informativo: *"La consulta demoró más de lo esperado. Intente acotar los filtros de búsqueda"*. |
| **4. Falla de Recurso Cloud (S3)** | Evidencia fotográfica de obra hija no encontrada en el bucket de almacenamiento. | Backend retorna enlace no disponible (HTTP 404). Frontend muestra marcador de posición *"Archivo no disponible"* sin romper el modal. | Ícono de alerta en la fila de evidencia específica. |
| **5. Acta No Emitida** | Obra en estado `REGISTRADO` o `LIQUIDADO` que aún no cuenta con acta oficial. | Columna de descarga de acta muestra celda deshabilitada (*badge* `"Sin Acta"`). | Botón de descarga oculto o desactivado con tooltip explicativo. |
| **6. Restricción de Visibilidad por Rol (RBAC)** | Usuario contratista (EECC) consulta la bandeja. | Backend inyecta obligatoriamente el `idEmpresaColab` de la sesión en la cláusula de consulta, bloqueando obras de otras contratas. | Filtrado automático transparente al usuario. |
| **7. Concurrencia de Exportación** | Múltiples usuarios solicitan exportación Excel simultáneamente. | Backend genera la salida en streaming optimizado sin bloqueo de base de datos (`READ COMMITTED`). | Descarga de archivo `.xlsx` sin degradación de la UI. |

---

## 5. Contratos Conceptuales de Integración (APIs de Solo Lectura)

### 5.1. Consulta Principal de Obras Madre
* **Método y Ruta:** `GET /api/v1/pangeaco/obras-madre`
* **Parámetros de Consulta (Query Params):**
  - `itemplanMadre` (opcional, string, ej: `"M-EXT-24-12-001"`)
  - `idProyecto` (opcional, integer)
  - `idSubProyecto` (opcional, integer)
  - `estados` (opcional, lista separada por comas, ej: `"4,7,22"`)
  - `page` (integer, default: `0`)
  - `size` (integer, default: `20`)
* **Respuesta Esperada (HTTP 200):** Grilla paginada con campos: `itemplanMadre`, `cantidadHijos`, `ordenCompra`, `estadoOc`, `nombreObra`, `proyecto`, `subproyecto`, `tipoPresupuesto`, `montoTotal`, `solicitudOc`, `empresaColab`, `cliente`, `fechaRecepcion`, `fechaRegistro`, `tieneActa`.

### 5.2. Consulta de Itemplans Hijas
* **Método y Ruta:** `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/hijas`
* **Respuesta Esperada (HTTP 200):** Lista de hijas con: `itemplan`, `fechaRegistro`, `estadoPlan`, `cantidadFinal`, `precioUnitario`, `montoFinal`, `totalTerminadosSumatoria`, `tieneEvidencia`.

### 5.3. Consulta de Log de Estados
* **Método y Ruta:** `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-estados`
* **Respuesta Esperada (HTTP 200):** Lista cronológica con: `estado`, `fechaRegistro`, `nombreUsuario`, `motivo`, `comentario`.

### 5.4. Consulta de Circuito de Aprobación de Acta
* **Método y Ruta:** `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-aprobacion-acta`
* **Respuesta Esperada (HTTP 200):** Historial de firmas con: `codigoSolicitud`, `nombreFirmante`, `estadoFirma` (`ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`), `fechaFirma`.

### 5.5. Consulta de Log de Solicitudes OC
* **Método y Ruta:** `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/log-solicitudes-oc`
* **Respuesta Esperada (HTTP 200):** Lista con: `codigoSolicitud`, `tipoSolicitud` (`CREACION`, `EDICION`, `CERTIFICACION`, `ANULACION`), `estado`, `fechaRegistro`, `fechaValidacion`, `ceco`, `cuenta`, `areaFuncional`, `monto`, `codigoCertificacion`.

### 5.6. Descarga Segura de Documento de Acta
* **Método y Ruta:** `GET /api/v1/pangeaco/obras-madre/{itemplanMadre}/documento-acta`
* **Respuesta Esperada (HTTP 200 o 302 Redirect):** URL prefirmada (Pre-signed S3 URL) temporal con cabeceras `Content-Disposition: attachment; filename="Acta_{itemplanMadre}.pdf"`.

---

## 6. Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/pangeaco.md`)

* **`RN-PAN-001` (Jerarquía Itemplan Madre/Hija):** Todo Itemplan Hija visualizado en el modal debe pertenecer fehacientemente a su Itemplan Madre activo en la base de datos histórica.
* **`RN-PAN-002` (Certificación Económica Centralizada):** Los montos totales de orden de compra y actas se consolidan a nivel de la Obra Madre; los Itemplans Hijas aportan el detalle desglosado pero no certifican de forma independiente.
* **`RN-PAN-003` (Aprobación Multinivel para Acta IP Madre):** El historial de aprobación de actas debe exhibir de manera estricta el cumplimiento de la cadena de firmas (EECC $\rightarrow$ Jefe TOP $\rightarrow$ Gerente TOP).
* **`RN-GLO-002` (Segregación Multitenant por EECC):** Todo usuario asociado a una empresa colaboradora solo puede visualizar las obras madre y sus hijas asignadas a su identificador de empresa colaboradora.
* **`RN-GLO-005` (Circuito Universal Jerárquico de Firmas Digitales):** La suscripción del Acta de Certificación exige el cumplimiento secuencial de las instancias de aprobación autorizadas sin salto de niveles.
* **`RN-GLO-007` (Matriz Estándar de Estados de Firma y Trazabilidad en Certificación):** El ciclo de vida de la firma en certificación sigue la secuencia cronológica de estados (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE` o `RECHAZADO`).
* **`RN-PAN-012` (Disponibilidad y Descarga Segura de Documento de Acta Oficial):** El acceso y descarga del documento de acta oficial en formato PDF está condicionado a la existencia previa del archivo registrado en el repositorio cloud. Si la obra no registra acta emitida (ej. en estados como `REGISTRADO` o `LIQUIDADO`), el control de descarga se expone deshabilitado o con un indicador de estado "Sin Acta" acompañado de un tooltip explicativo.


