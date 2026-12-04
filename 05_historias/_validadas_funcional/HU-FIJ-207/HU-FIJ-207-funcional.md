---
id: "HU-FIJ-207"
title: "Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (liquiOpex)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-207 — Especificación Funcional: Consulta y Filtrado Multicriterio en Bandeja de Aprobación OPEX (`liquiOpex`)

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Gestión VR → Bandeja de Aprobación OPEX (`/liquiOpex`)  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribuciones asignadas para la administración de proyectos OPEX,
* **Quiero:** Visualizar de manera centralizada la grilla interactiva de 14 columnas (iniciando con la columna normalizada "ACCIÓN" que contiene los accesos operativos para asignación de Vale de Reserva y descarga de detalle de materiales en Excel) con todas las órdenes de trabajo (PTR/PO) de materiales pertenecientes a proyectos OPEX en estado estrictamente "Pre-aprobado" vinculadas a ItemPlans en cualquier estado operativo no posterior a "En Obra", aplicando filtros en tiempo real mediante el buscador dinámico, configurando el volumen de paginación y utilizando controles utilitarios de impresión y exportación,
* **Para:** Priorizar, auditar y fiscalizar de forma inmediata las órdenes de materiales que requieren aprobación financiera y técnica antes de su ejecución física en campo, evitando cuellos de botella en la asignación de recursos operativos.

---

## 2. Contexto Operativo y Alcance de Negocio

Las obras financiadas bajo gasto operativo (OPEX) requieren un control riguroso de imputación a Centros de Costo (CECO), Cuentas Contables y Áreas Funcionales. Esta bandeja centraliza las órdenes de trabajo (PTR/PO) de materiales que ya completaron su diseño o dimensionamiento y se encuentran a la espera de la auditoría técnica y financiera de Integratel para autorizar el pase a ejecución en campo ("En Obra").

### Alcance de la Microhistoria `HU-FIJ-207`:

* **Dentro del Alcance:**
  * Acceso seguro a la bandeja principal `/liquiOpex` condicionado a perfiles autorizados de Integratel (TDP) con permiso DB 296 (`fija:opex:approve`).
  * Despliegue de la grilla principal de 14 columnas de datos con ordenamiento dinámico por cabecera.
  * Normalización obligatoria de la primera columna bajo la denominación formal **"ACCIÓN"** (sustituyendo la cabecera vacía del sistema legacy AS-IS).
  * Renderizado del componente dual de botones en la columna ACCIÓN: botón superior para iniciar la aprobación (`btnAprobarVr`) y botón inferior para descargar el detalle de materiales (`btnDescargarEvidencia`).
  * Controles utilitarios superiores: buscador rápido en memoria cliente con filtrado en tiempo real, selector de paginación configurable (15 por defecto, 30, 45, Todo), botón de impresión y botones de exportación a Excel y CSV.
  * Bloqueo perimetral estricto (HTTP 403 Forbidden) para usuarios de Empresas Colaboradoras (EECC).
* **Fuera del Alcance:**
  * La descarga y generación asíncrona del archivo Excel con el detalle de 12 columnas de materiales (cubierto en `HU-FIJ-208`).
  * La apertura del modal de captura y validación de la máscara de 7 dígitos del Vale de Reserva (cubierto en `HU-FIJ-209`).
  * La transacción atómica de aprobación definitiva, débito presupuestal en cuenta OPEX y pase del ItemPlan a "En Obra" (cubierto en `HU-FIJ-210`).
  * La gestión de proyectos con financiamiento de capital (CAPEX).

---

## 3. Descripción del Requerimiento y Matriz de Controles UI

La interfaz adopta el estándar corporativo de controles web con nomenclatura canónica de prefijos (`txt`, `btn`, `cbo`, `tbl`, `pnl`, `lbl`, `bdg`).

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `txtBuscarRegistros` | Cuadro de Texto | No | Captura texto libre para filtrado rápido. Evento `onInput` con `debounceTime(300)`. | Filtra en memoria del cliente en tiempo real sobre cualquiera de las 14 columnas visibles. Si no hay coincidencias, despliega mensaje informativo. |
| `cboPaginacion` | Selector Desplegable | Sí | Selector de filas por vista. Evento `onChange`. | Opciones permitidas: 15 (defecto), 30, 45, Todo. Recalcula dinámicamente la paginación activa y el contador de registros. |
| `btnPrint` | Botón Utilitario | No | Prepara la grilla para impresión física o PDF. Evento `onClick`. | Invoca el cuadro de diálogo de impresión del navegador con estilos optimizados de hoja de estilo para reporte. |
| `btnFullScreen` | Botón Utilitario | No | Alterna el modo de pantalla completa. Evento `onClick`. | Maximiza el contenedor de la grilla ocultando barras laterales y menús superiores. |
| `btnExportExcel` | Botón Utilitario | No | Exporta los registros filtrados a Excel. Evento `onClick`. | Descarga inmediata de archivo `.xlsx` con los registros coincidentes en la vista activa. |
| `btnExportCsv` | Botón Utilitario | No | Exporta los registros filtrados a CSV. Evento `onClick`. | Descarga inmediata de archivo de texto plano delimitado por comas (`.csv`). |
| `tblAprobacionOpex` | Grilla DataTable | Sí | Despliega los expedientes OPEX pendientes. | Grilla interactiva de 14 columnas con scroll horizontal, filas alternadas y sorting dinámico por cabecera. |
| `pnlAccion` / `colAccion` | Columna de Tabla / Celda | Sí | Columna 1 de la tabla. Cabecera formalizada como **"ACCIÓN"**. | Celda fija anclada a la izquierda que aloja dos botones operativos interactivos por fila (`btnAprobarVr` superior y `btnDescargarEvidencia` inferior). |
| `btnAprobarVr` | Botón de Acción / Ícono | Sí | Botón superior de la columna ACCIÓN: Dispara apertura de modal de VR. Evento `onClick`. | Abre la ventana modal de captura del Vale de Reserva de 7 dígitos numéricos (`HU-FIJ-209`). Reservado para gestores TDP. |
| `btnDescargarEvidencia` | Botón de Acción / Ícono | Sí | Botón inferior de la columna ACCIÓN: Dispara descarga de materiales. Evento `onClick`. | Ejecuta la extracción y descarga del archivo Excel de 12 columnas con Centro logístico fijo `PR02` (`HU-FIJ-208`). |
| `spnCargaBandeja` | Indicador de Carga | No | Indicador visual de espera durante la consulta asíncrona. | Bloquea la interacción del usuario mientras se recuperan los datos desde el servidor. |

---

## 4. Detalle de las 14 Columnas Oficiales de la Grilla Principal

Conforme al estándar del proceso homologado en producción, la grilla `tblAprobacionOpex` se compone exactamente de las siguientes 14 columnas:

| N° Columna | Nombre de Cabecera | Tipo de Dato | Formato Visual | Descripción Funcional y Regla Operativa |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ACCIÓN** | Componente Interactivo | Celda Dual Anclada | **Normalización TO-BE:** En el sistema AS-IS la cabecera se mostraba vacía. En el modelo TO-BE se titula formalmente como **"ACCIÓN"**. Contiene dos botones operativos interactivos: (1) Botón Superior para Aprobación y Asignación de VR (`btnAprobarVr`), y (2) Botón Inferior para Descarga de Detalle de Materiales (`btnDescargarEvidencia`). |
| **2** | **PROYECTO** | Texto | Texto Libre | Denominación del macroproyecto financiero o programa operativo (ej. `HFC`, `SISGOS`, `DESPLIEGUE FTTH 2026`). |
| **3** | **SUB PROYECTO** | Texto | Texto Libre | Nombre del subproyecto técnico específico de red o mantenimiento. |
| **4** | **ITEMPLAN** | Alfanumérico | `XX-XXXXXXXXXX` | Código identificador único del expediente de obra (13 caracteres). |
| **5** | **PTR** | Alfanumérico | Código Correlativo | Código de la Petición de Trabajo / Orden de Trabajo (PO) de materiales asociada. |
| **6** | **COSTO TOTAL** | Numérico Decimal | `S/ #,##0.00` | Importe económico total acumulado de los materiales valorizados en la orden. |
| **7** | **ESTADO PO** | Estado / Badge | `Pre-aprobado` | Estado operativo de la orden: estrictamente en estado **"Pre-aprobado"**. |
| **8** | **ESTACIÓN** | Texto | Texto Libre | Tipología técnica o infraestructura de red intervenida (ej. `COAXIAL`, `FO / Fibra Óptica`, `FUENTE`). |
| **9** | **EECC** | Texto | Razón Social | Razón social de la Empresa Colaboradora responsable asignada a la obra (ej. `TECHTRONIC`, `COBRA`, `LARI`). |
| **10** | **FASE** | Numérico | 4 Dígitos | Año operativo en curso en que se ejecuta la obra (ej. `2026`). |
| **11** | **SITUACIÓN** | Estado / Badge | Badge Informativo | Situación presupuestal y de validación (ej. `CON PRESUPUESTO`, `SIN PRESUPUESTO`, `SIN ADJUNTO`). |
| **12** | **CECO** | Alfanumérico | Código Alfanumérico | Código de Centro de Costo presupuestal OPEX asociado a la obra. |
| **13** | **CUENTA** | Alfanumérico | Código Numérico | Cuenta contable financiera imputada para el gasto operativo OPEX. |
| **14** | **ÁREA FUNCIONAL** | Alfanumérico | Código Alfanumérico | Código de Área Funcional presupuestal OPEX asignada en la bolsa de gasto. |

---

## 5. Reglas de Negocio Oficiales y Validación Algorítmica

### `RN-GLO-001`: Inmutabilidad de Identificadores y Secuencia de Estados
* **Condición Lógica:** La consulta recupera órdenes vinculadas a ItemPlans cuyo estado operativo no sea posterior a "En Obra". Los identificadores de ItemPlan, PTR/PO y montos económicos son inmutables durante la consulta.
* **Tipo:** Bloqueante / Integridad de Datos.

### `RN-GLO-002`: Autenticación y Autorización RBAC / JWT
* **Condición Lógica:** El acceso a la consola `/liquiOpex` está estrictamente reservado para usuarios activos con rol Gestor TDP y posesión del permiso DB `296` (`fija:opex:approve`).
* **Segregación SoD (`SOD-FIJ-001`):** Se aplica bloqueo perimetral automático a cualquier perfil perteneciente a Empresas Colaboradoras (contratistas), emitiendo `MSG-FIJ-607`.
* **Tipo:** Seguridad / Segregación de Funciones.

### `RN-FIJ-001`: Validación de Itemplan y Estado Operativo
* **Condición Lógica:** Toda orden listada debe satisfacer simultáneamente dos premisas operativas (sin confundir el estado de la PTR/PO con el estado del ItemPlan):
  1. La orden de trabajo (PTR/PO) de materiales debe encontrarse estrictamente en estado "Pre-aprobado".
  2. El ItemPlan matriz puede encontrarse en cualquier estado operativo que no sea posterior a "En Obra" (ej. "Pre Registro", "Diseño", "En Licencia", "En Aprobación" o "En Obra"). El estado "En Aprobación" NO es obligatorio para el ItemPlan; el límite natural se aplica al pasar el ItemPlan a "Pre-Liquidado", donde el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
* **Tipo:** Bloqueante / Ciclo de Vida.

### `RN-FIJ-005`: Verificación y Reserva Presupuestal OPEX
* **Condición Lógica:** La bandeja presenta exclusivamente órdenes pertenecientes al recurso materiales (`MAT`) imputadas a proyectos de financiamiento operativo (OPEX) con asignación de CECO, Cuenta Contable y Área Funcional válidos.
* **Tipo:** Control Presupuestal / Filtro de Consulta.

---

## 6. Mensajería Oficial del Sistema (SSOT)

| Código Mensaje | Canal / Componente | Tipo | Texto Literal Oficial | Justificación y Acción del Sistema |
| :--- | :--- | :---: | :--- | :--- |
| `MSG-FIJ-601` | Pantalla Completa | Seguridad | *"Su sesión ha expirado, ingrese nuevamente."* | Sesión inactiva o token caducado. Intercepta la navegación y redirige al login centralizado. |
| `MSG-FIJ-607` | Pantalla / Toast | Seguridad | *"Acceso denegado: El usuario no cuenta con atribuciones para operar la Bandeja de Aprobación OPEX."* | Usuario de contrata o sin permiso DB 296 intenta acceder a `/liquiOpex`. Bloquea la vista. |

---

## 7. Flujo Operativo Funcional

El siguiente diagrama detalla la interacción del usuario al acceder a la bandeja y utilizar los controles de búsqueda, paginación y acciones:

```mermaid
flowchart TD
    subgraph S1 ["1. Control de Acceso y Autorización"]
        A(["🟢 Inicio: Usuario accede a /liquiOpex"]) --> B{"¿Sesión activa y Permiso DB 296 (Gestor TDP)?"}
        B -- "No / Perfil Contrata" --> C["🔴 Bloqueo SoD: MSG-FIJ-607 Acceso Denegado"]
        B -- "Sí" --> D["Consultar órdenes OPEX en estado Pre-aprobado e ItemPlan en estado no posterior a En Obra"]
    end

    subgraph S2 ["2. Renderizado de Grilla y Controles"]
        D --> E["Renderizar Grilla de 14 Columnas con cabecera ACCIÓN"]
        E --> F["Inicializar Paginador en 15 Registros por defecto"]
        F --> G{"¿Acción del Gestor TDP?"}
    end

    subgraph S3 ["3. Filtros y Utilidades"]
        G -- "Digitar en Buscador" --> H["txtBuscarRegistros: Filtrar en tiempo real sobre 14 columnas"]
        H --> E
        G -- "Cambiar Paginación" --> I["cboPaginacion: 15, 30, 45 o Todo"]
        I --> E
        G -- "Exportar o Imprimir" --> J["btnExportExcel / btnExportCsv / btnPrint"]
        J --> E
    end

    subgraph S4 ["4. Derivación Operativa en Columna ACCIÓN"]
        G -- "Clic Botón Inferior ACCIÓN" --> K["Descarga de Materiales en Excel (HU-FIJ-208)"]
        G -- "Clic Botón Superior ACCIÓN" --> L["Apertura Modal Captura Vale de Reserva (HU-FIJ-209)"]
    end

    C --> M(["🔴 Fin: Navegación Interrumpida"])
    K --> E
    L --> N(["🔵 Continuación en HU-FIJ-209 / HU-FIJ-210"])
```

---

## 8. Experiencia de Usuario y Prototipos TO-BE

* **Distribución de Pantalla:**
  * **Barra de Herramientas Superior:** Contiene el buscador reactivo `txtBuscarRegistros` a la izquierda, y a la derecha el selector de paginación `cboPaginacion` junto a los botones de acción utilitaria (`btnPrint`, `btnFullScreen`, `btnExportExcel`, `btnExportCsv`).
  * **Grilla Central:** Tabla responsive basada en Angular Material (`mat-table`) con scroll horizontal suave, encabezados estables y columna 1 anclada (*sticky*) para mantener siempre visibles los botones de acción.
  * **Normalización de Cabecera:** La columna 1 exhibe el título formal **"ACCIÓN"** con contraste tipográfico adecuado, eliminando la cabecera vacía del sistema legacy.
  * **Feedback Inmediato:** El filtrado en cliente responde con `debounceTime(300)` milisegundos, recalculando automáticamente el contador de filas visibles en el pie de página.

---

## 9. Evidencias Visuales del Sistema (AS-IS vs TO-BE)

![Bandeja de Aprobación OPEX](assets/Bandeja de Aprobación OPEX.png)

* **Análisis de la Evidencia Visual (`Bandeja de Aprobación OPEX.png`):**
  * **Hallazgo 1 (Cabecera Vacía AS-IS):** En la imagen del sistema en producción se evidencia que la primera columna de la grilla no cuenta con título o etiqueta en su cabecera. En el modelo TO-BE se corrige y formaliza con el rótulo **`ACCIÓN`**.
  * **Hallazgo 2 (Diseño Dual de Botones en Columna 1):** Cada fila presenta dos botones operativos:
    * Botón superior interactivo: Inicia la aprobación desplegando el modal de Vale de Reserva (`HU-FIJ-209`).
    * Botón inferior interactivo: Dispara la descarga del reporte de materiales en Excel (`HU-FIJ-208`).
  * **Hallazgo 3 (14 Columnas Visibles):** Se comprueba la existencia de las columnas operativas: `PROYECTO`, `SUB PROYECTO`, `ITEMPLAN`, `PTR`, `COSTO TOTAL`, `ESTADO PO` (todas con badge `Pre-aprobado`), `ESTACIÓN`, `EECC`, `FASE` (ej. `2026`), `SITUACIÓN` (`CON PRESUPUESTO`), `CECO`, `CUENTA` y `ÁREA FUNCIONAL`.
  * **Hallazgo 4 (Controles Superiores):** Se valida el input de búsqueda rápida con placeholder `"Buscar registros..."`, el selector de paginación inicializado en `"15 Registros"` y los cuatro botones utilitarios a la derecha (`Imprimir`, `Pantalla completa`, `Excel` y `CSV`).

---

## 10. Criterios de Aceptación BDD (INVEST / Gherkin)

```gherkin
@HU-FIJ-207 @smoke @happy_path
Escenario: Carga y renderizado exitoso de la grilla de aprobación OPEX con cabecera ACCIÓN
  Dado que un Gestor de Integratel (TDP) con permiso DB 296 y scope "fija:opex:approve" accede a la ruta "/liquiOpex"
  Cuando la bandeja finaliza su consulta asíncrona al backend
  Entonces el sistema renderiza la grilla "tblAprobacionOpex" con exactamente 14 columnas
  Y la primera columna se titula formalmente como "ACCIÓN" (sustituyendo la cabecera vacía del AS IS)
  Y cada fila presenta los dos botones operativos interactivos "btnAprobarVr" y "btnDescargarEvidencia"
  Y presenta las órdenes en estado estrictamente "Pre-aprobado" pertenecientes a ItemPlans en cualquier estado operativo no posterior a "En Obra"
  Y el selector "cboPaginacion" se inicializa en "15 Registros".

@HU-FIJ-207 @happy_path @search
Escenario: Filtrado en tiempo real con buscador dinámico
  Dado que la bandeja muestra múltiples registros en la grilla
  Cuando el gestor digita "26-00012345678" en el campo "txtBuscarRegistros"
  Entonces la tabla filtra de manera inmediata en memoria cliente mostrando únicamente las filas que coincidan con dicho ItemPlan
  Y recalcula el total de filas visibles sin realizar peticiones de recarga al servidor.

@HU-FIJ-207 @negative @security
Escenario: Bloqueo de acceso perimetral para usuarios de contratas (EECC)
  Dado que un usuario perteneciente a una Empresa Colaboradora intenta ingresar a "/liquiOpex"
  Cuando el sistema valida sus credenciales y scopes JWT
  Entonces el API Gateway intercepta la petición retornando HTTP 403 Forbidden
  Y el frontend redirige a la vista de error mostrando el mensaje oficial "MSG-FIJ-607".

@HU-FIJ-207 @alternative @pagination
Escenario: Modificación del tamaño de página a renderizado completo
  Dado que el gestor visualiza la grilla paginada a 15 registros
  Cuando selecciona la opción "Todo" en el combo "cboPaginacion"
  Entonces la grilla expande la visualización renderizando la totalidad de registros coincidentes sin paginador.
```
