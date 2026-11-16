---
flow_id: "FL-FIJ-RT-BANDPENDIENTES"
name: "Flujo Oficial de Bandeja de PTR Interna Pendiente de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "planta_interna"
application: "HubLean / Plan Obra 2.0"
version: "2.3.0"
status: "APROBADO"
parent_flow: "planta_interna.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-249"
    - "HU-FIJ-250"
    - "HU-FIJ-251"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandPendientes"
  permission_db_id: 65
  permission_name: "Bandeja Pendiente PIN"
  controller: "controllers/cf_plantaInterna/C_bandeja_pendientes.php"
rbac:
  authorized_profiles:
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Redes (TDP)"
    - id: 119
      name: "DESPLIEGUE_REDES_JEFE"
      role: "Jefatura de Despliegue (TDP)"
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Empresa Colaboradora (EECC)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Super-Usuario (TDP)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de PTR Interna Pendiente de Planta Interna (PIN) (`/bandPendientes`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Flujo Macro Maestro:** [planta_interna.md](planta_interna.md) (Monitoreo Pasivo de Obras en Ejecución)  
> **Flujos Relacionados:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md), [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md)  
> **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_bandeja_pendientes.php` (`/bandPendientes`, Permiso ID: 65)  
> **Permiso Oficial RBAC:** `ID 65` — **Bandeja Pendiente PIN** ([fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-249`, `HU-FIJ-250`, `HU-FIJ-251`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional corregida extraída de pruebas reales de producción)  

---

## 1. Identificación, Caracterización y Gobernanza RBAC

### 1.1 Actores y Responsables del Módulo
El presente módulo opera como una consola especializada de consulta y auditoría técnica y económica de las **Peticiones de Trabajo (PTR)** de Planta Interna. En ella interactúan dos actores complementarios:

* **Gestor de Integratel (TDP):** Fiscaliza y monitorea la cartera viva de PTRs en ejecución, audita los acumulados valorizados de materiales y mano de obra por contrata, supervisa el cumplimiento de las fechas previstas de ejecución y detecta desviaciones presupuestales antes de la liquidación.
* **Empresa Colaboradora (EECC):** Consulta el estatus de las PTRs activas asignadas a su razón social, verifica los montos registrados para conciliar con sus liquidaciones internas y hace seguimiento a las fechas límite comprometidas.

### 1.2 Regla de Operación Estricta: Tablero de Solo Consulta (Read-Only)
> [!IMPORTANT] Naturaleza No Mutacional y de Solo Lectura
> La Bandeja de PTR Interna Pendiente es **estrictamente informativa y de solo lectura**.
> 1. **Cero Acciones Operativas:** No permite ejecutar ninguna acción transaccional, aprobación, rechazo, edición ni cambio de estado sobre los registros.
> 2. **Cero Hipervínculos:** La tabla no cuenta con enlaces clickeables de navegación; el código del Itemplan se renderiza en **texto plano**, garantizando la inmutabilidad de la vista durante auditorías de control de gestión.

### 1.3 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme a la matriz oficial de seguridad catalogada en [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la ruta `/bandPendientes` exige contar con el **Permiso DB ID `65` (`Bandeja Pendiente PIN`)**, asignado a **5 perfiles técnicos activos**:

| ID Perfil | Nombre Oficial del Perfil Técnico | Actor / Área Funcional | Scope JWT Requerido | Rol Operativo en la Bandeja |
| :---: | :--- | :--- | :---: | :--- |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Gestor TDP (Redes) | `fija:redes:gestor` | **Gestor de Redes:** Monitoreo y fiscalización económica de PTRs en nodos y salas técnicas. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Jefatura TDP | `fija:jefe:aprobador` | **Jefatura de Despliegue:** Auditoría ejecutiva de avance y montos totales en ejecución. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresa Colaboradora (EECC) | `fija:eecc:operador` | **Operador EECC:** Consulta de PTRs activas y costos valorizados asignados a su contrata. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Técnico TDP | `fija:admin:soporte` | **Soporte de Despliegue:** Seguimiento operativo y soporte de control de gestión. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD TDP | `fija:admin:soporte` | **Soporte TI / Super-Usuario:** Asistencia técnica transversal, auditoría pasiva de logs y resolución de incidencias. |

### 1.4 Objetivo del Módulo
Centralizar, listar y transparentar todas las **Peticiones de Trabajo (PTR)** pendientes de tramitación, ejecución o liquidación en Planta Interna, detallando de forma granular sus importes de materiales (`COSTO MAT`), mano de obra (`COSTO MO`) y costos totales consolidados asociados a cada Itemplan.

### 1.5 Posicionamiento en el Flujo Macro de Planta Interna
En el marco del ciclo de vida general normado en [planta_interna.md](planta_interna.md), este módulo actúa como un tablero de monitoreo transversal durante la fase de ejecución en sala técnica (**Hito 9.5: Atención de Solicitud OC** y tránsito a **`EN OBRA`**), previo a la fase de **Hito 9.6: Liquidación de Obra**.

---

## 2. Filtros Superiores de Búsqueda y Optimización To-Be

La cabecera superior del módulo contiene los filtros relacionales necesarios para acotar la búsqueda de órdenes:

### 2.1 Catálogo de Filtros Superiores Corregidos

| Filtro / Control | Tipo de Control UI | Valores y Origen de Datos | Función Operativa y Comportamiento |
| :--- | :--- | :--- | :--- |
| **PROYECTO** | Menú desplegable (`select`) | Catálogo maestro de proyectos corporativos de red fija. | Filtra las órdenes según el proyecto macro institucional. |
| **SUB PROYECTO** | Menú desplegable con buscador (`select` con autocompletado) | Lista maestra de subproyectos PIN activos (ej. `OBRAS 020 CAPEX C.T.`, `MICROONDAS CAPEX 2026`, `ADECUACIONES VARIAS`, etc.). | Delimita la consulta por la línea técnica de inversión específica. Dispone de caja de texto interna para autocompletar y filtrar opciones. |
| **ITEMPLAN** | Campo de texto libre (`input text`) | Alfanumérico (ej. `26-6993469121`). | Permite la localización unívoca y directa de una obra específica. |

### 2.2 Deprecación y Eliminación del Filtro Legacy "TIPO PLANTA" (Directiva Arquitectónica To-Be)

> [!WARNING] Optimización Arquitectónica y Deprecación Funcional (To-Be)
> En el sistema legacy existía un control denominado `"Combo select - TIPO PLANTA"`.
> * **Diagnóstico Funcional:** Dicho selector **no aportaba valor ni cargaba datos diferenciados**, ya que la totalidad de los registros de esta bandeja corresponden por definición técnica exclusiva a **PLANTA INTERNA**. Dado que en el modelo de dominio únicamente existen dos tipologías (`PLANTA EXTERNA` y `PLANTA INTERNA`), dicho control resultaba redundante e innecesario.
> * **Decisión Arquitectónica To-Be (Angular 18+ / Spring Boot 3):** Se elimina formalmente el control `"TIPO PLANTA"` de la interfaz de usuario. En el backend, el servicio fija de manera transparente e inmutable el parámetro `idTipoPlanta = 2` (Planta Interna).

### 2.3 Controles Utilitarios de la Grilla

* **Buscador Rápido Interno ("Buscar registros..."):** Campo de texto reactivo en la cabecera de la grilla que realiza filtrado instantáneo en memoria sobre cualquiera de las 11 columnas.
* **Selector de Paginación Fija Configurable ("15 Registros"):** Configurado por defecto para desplegar **15 registros por vista**, con controles de paginación numérica (`1`, `2`, `3`...) y flechas de desplazamiento.
* **Botones Utilitarios de Cabecera:**
  * **Pantalla Completa (Full Screen):** Maximiza el área visual de la tabla eliminando márgenes de navegación.
  * **Botón Imprimir:** Genera vista optimizada para reporte físico o guardado en PDF.
  * **Botón Exportación / Descarga:** Exporta la relación filtrada a formatos **Excel (.xlsx)** y **CSV (texto plano delimitado)** conservando la precisión numérica de los costos.

---

## 3. Estructura de la Grilla Principal (11 Columnas de Solo Lectura)

La tabla presenta la relación detallada de órdenes pendientes. Cuenta estrictamente con **11 columnas operativas de solo lectura**:

| N° | Columna | Tipo de Dato | Formato Visual | Especificación Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ITEMPLAN** | Alfanumérico (10 car.) | **Texto plano** (sin hipervínculos) | Identificador unívoco de la obra. Se muestra en texto plano sin enlace de navegación para preservar la naturaleza de solo lectura. |
| **2** | **PTR** | Alfanumérico | Texto estándar | Código identificador de la Petición de Trabajo / Orden de Planta Interna (ej. `2026-0610000001`). |
| **3** | **SUBPROYECTO** | Texto | Texto descriptivo | Subproyecto técnico asociado a la orden (ej. `OBRAS 020 CAPEX C.T.`). |
| **4** | **MDF/NODO** | Texto | Identificador de central/nodo | Identificador o denominación del local o estación donde se ubica la infraestructura técnica conforme a la evidencia de producción (`assets/consulta.png`) (ej. `CUYA-YAURI`, `CA-CALLAO`, `ICPI-PISCO`, `LOIQ-IQUITOS-IQUITOS`, `PICH-CHULUCANAS`, `ARAR-AREQUIPA PRX`, `MAU2-SAN MIGUEL LIM`). |
| **5** | **ZONAL** | Texto | Texto geográfico | Ámbito territorial o zonal asignada (ej. `CUZCO`, `LIMA OESTE`, `ICA`, `IQUITOS`, `PUNO`, `AREQUIPA`, `HUANCAYO`). |
| **6** | **EECC** | Texto | Razón social | Empresa Colaboradora asignada para los trabajos (ej. `LARI`, `DOMINION`, etc.). |
| **7** | **FEC. EJEC.** | Fecha (`YYYY-MM-DD`) | Fecha formal programada | **FECHA PREVISTA DE EJECUCIÓN:** Representa exclusivamente la fecha planificada para el desarrollo de los trabajos. (⚠️ **Regla Crítica:** No corresponde bajo ninguna circunstancia a la fecha de pase o transición al estado "EN OBRA"). |
| **8** | **COSTO MAT** | Decimal Moneda (PEN) | Numérico con decimales | Importe acumulado de materiales asignados y valorizados en la PTR. |
| **9** | **COSTO MO** | Decimal Moneda (PEN) | Numérico con decimales | Importe acumulado de mano de obra según baremos y partidas cotizadas de la PTR. |
| **10** | **TOTAL** | Decimal Moneda (PEN) | Numérico con decimales | Importe total consolidado: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$. |
| **11** | **ESTADO** | Numérico Entero | Identificador numérico de PTR (ej. `1`) | Subestado operativo de la PTR (`estado_ptr = 1`, orden activa/pendiente en `ptr_planta_interna`), mientras el **Itemplan** se encuentra en **`EN OBRA` (`ID 3`)**. |

---

## 4. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 4.1 Diagrama de Flujo Operativo de Solo Consulta (Flowchart Mermaid)

```mermaid
flowchart TD
    subgraph Usuarios ["1. Usuarios Autorizados (Gestor TDP / EECC)"]
        A(["🟢 Inicio: Monitoreo y Auditoría de PTRs PIN"])
        open_page["🖥️ Cargar Bandeja PTR Interna Pendiente (/bandPendientes)"]
        chk_auth{"¿Usuario cuenta con Permiso DB 65 activo?"}
        set_filters["🎛️ Configurar Filtros: Proyecto, Subproyecto autocompletable o Itemplan"]
        quick_search["🔍 Opcional: Filtrado reactivo en barra 'Buscar registros...'"]
        view_grid["📋 Visualizar Grilla Principal (11 Columnas de Solo Lectura | Paginación 15 Reg.)"]
        dec_util{"¿Requiere control utilitario de reporte?"}
    end

    subgraph Utilitarios ["2. Herramientas Utilitarias y Auditoría Pasiva"]
        op_fullscreen["🖥️ Modo Pantalla Completa (Full Screen)"]
        op_print["🖨️ Imprimir Reporte Tabular"]
        op_export["📥 Exportar Set de Datos (Excel .xlsx / CSV texto)"]
        read_only_notice["👁️ Inspección Pasiva: Verificar Costo MAT, Costo MO, Total y Fec. Prevista"]
    end

    subgraph FinProceso ["3. Conclusión"]
        end_ok(["🔴 Fin: Auditoría Económica de Cartera Concluida"])
        end_err(["⚠️ Fin con Error: Acceso Denegado por Seguridad"])
    end

    A --> open_page
    open_page --> chk_auth
    chk_auth -->|No Autorizado| end_err
    chk_auth -->|Autorizado| set_filters
    set_filters --> quick_search
    quick_search --> view_grid
    view_grid --> read_only_notice
    read_only_notice --> dec_util

    dec_util -->|Pantalla Completa| op_fullscreen
    dec_util -->|Imprimir| op_print
    dec_util -->|Exportar Excel/CSV| op_export
    dec_util -->|Solo Consulta| end_ok

    op_fullscreen --> end_ok
    op_print --> end_ok
    op_export --> end_ok
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor TDP / Empresa Colaboradora (EECC)
    participant UI as Consola Web (/bandPendientes)
    participant Core as HubLean Core Backend (Spring Boot 3)
    participant DB as Base de Datos (PostgreSQL)

    Usuario->>UI: Ingresa a Bandeja PTR Interna Pendiente
    UI->>Core: GET /api/v1/fija/planta-interna/pendientes/filtros-iniciales
    Core->>DB: Consultar catálogo de Proyectos y Subproyectos PIN (idTipoPlanta = 2)
    DB-->>Core: Retorna listas de proyectos y subproyectos
    Core-->>UI: Devuelve opciones para combos (sin Tipo Planta)
    UI-->>Usuario: Renderiza cabecera de filtros y grilla vacía / inicial

    Usuario->>UI: Selecciona Proyecto, Subproyecto autocompletable y/o Itemplan
    UI->>Core: GET /api/v1/fija/planta-interna/pendientes?proy=...&subProy=...&itemplan=...
    Note over Core: El backend fija automáticamente idTipoPlanta = 2
    Core->>DB: Consultar ptr_planta_interna y planobra (Costo MAT, Costo MO, Nodo, Fec. Prevista)
    DB-->>Core: Retorna registros coincidentes de solo lectura
    Core-->>UI: Devuelve lista paginada de 15 registros con 11 columnas
    UI-->>Usuario: Despliega tabla (Itemplan en texto plano, sin botones de acción)

    opt Exportación de Reporte de Auditoría
        Usuario->>UI: Clic en botón "Exportar a Excel"
        UI->>Core: POST /api/v1/fija/planta-interna/pendientes/exportar (filtros)
        Core->>DB: Recuperar universo completo filtrado
        DB-->>Core: Retorna dataset
        Core-->>UI: Retorna binario estructurado (.xlsx)
        UI-->>Usuario: Descarga archivo local para control financiero
    end
```

---

## 5. Desensamblado de Acciones Backend y Transiciones de Estado

### 5.1 Endpoints del Servicio Backend
* **GET `/api/v1/fija/planta-interna/pendientes/filtros`:** Recupera catálogos de proyectos marco y subproyectos PIN con soporte de búsqueda autocompletable.
* **GET `/api/v1/fija/planta-interna/pendientes`:** Consulta reactiva de la grilla de pendientes aplicando paginación de 15 registros y ordenamiento por fecha o monto.
* **POST `/api/v1/fija/planta-interna/pendientes/exportar`:** Genera y descarga el archivo consolidado de auditoría en Excel o CSV.

### 5.2 Carácter No Mutacional y Matriz de Transiciones de Estado
Dado que la bandeja opera bajo una gobernanza de **solo lectura e inspección pasiva**, no genera transiciones directas sobre el ciclo de vida del Itemplan ni de la PTR:

| Estado Actual (Itemplan / PTR) | Evento en `/bandPendientes` | Estado Resultante | Impacto en Base de Datos |
| :--- | :--- | :--- | :--- |
| **Itemplan: `EN OBRA` (`ID 3`) \| PTR Activa (`estado_ptr = 1`)** | Consulta, filtrado o exportación en la grilla | **Itemplan: `EN OBRA` (`ID 3`) \| PTR Activa (`estado_ptr = 1`)** | Inmutable. No se alteran registros ni se persisten cambios de estado. |

### 5.3 Matriz SSOT de Excepciones y Mensajes Operativos

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-741` | Seguridad | *"Su sesión ha caducado, recargue la página nuevamente."* | Expiración del token JWT de sesión activa. | Reautenticarse en el portal de acceso unificado. |
| `MSG-FIJ-742` | Seguridad | *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* | Perfil sin el permiso de Bandeja Pendiente PIN. | Solicitar asignación del perfil a través del administrador de seguridad. |
| `MSG-FIJ-743` | Informativo | *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* | Criterios de búsqueda sin coincidencias en la cartera viva. | Verificar los criterios seleccionados o consultar por Itemplan específico. |
| `MSG-FIJ-744` | Error | *"Ocurrió un error al compilar los registros de la bandeja de pendientes."* | Error interno de comunicación con la base de datos relacional. | Reintentar la consulta o reportar la incidencia a Soporte TI. |
| `MSG-FIJ-746` | Éxito | *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* | Recuperación conforme de los datos tabulares. | Continuar con la auditoría pasiva o exportación de datos. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) norman las operaciones de este flujo:

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC):** El acceso exige el **Permiso DB ID `65` (`Bandeja Pendiente PIN`)**, reservado estrictamente a los 5 perfiles autorizados (`DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106] y `TI_SOPORTE` [149]).
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad y Auditoría Pasiva):** Toda consulta y exportación masiva registra una estampa de auditoría en los logs de tracking del sistema para control de accesos a información financiera.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Itemplan y Existencia Operativa):** Las órdenes consultadas deben estar asociadas a Itemplans válidos y formalizados en el maestro de obras.
* **[RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md) (Flujo Directo de Planta Interna PIN):** Las PTRs listadas corresponden a actividades en centrales, nodos y recintos cerrados sin afectación de vía pública.
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Segmentación Estricta de Planta Interna):** Todas las órdenes desplegadas pertenecen exclusivamente a tipología de Planta Interna (`idTipoPlanta = 2`), garantizando la homogeneidad técnica de los datos.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Carácter Estrictamente Informativo y Sin Hipervínculos):** La bandeja actúa como un visor de auditoría pasiva de solo lectura. Queda prohibida la inclusión de botones de acción de fila o hipervínculos en el código del Itemplan.
* **[RN-FIJ-018](../../../../../01_glosario/reglas_negocio/fija.md) (Semántica de la Fecha Prevista de Ejecución):** El campo `FEC. EJEC.` refleja **únicamente la Fecha Prevista de Ejecución programada**. No representa ni debe confundirse con la fecha de transición al estado "EN OBRA".
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Integridad y Formulación Matemática de Totales):** El importe de la columna `TOTAL` debe ser exactamente igual a la suma aritmética:
  $$\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$$

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario INVEST)

Para la implementación en frontend moderno (Angular 18+) y servicios backend (Spring Boot 3 / Java 21+), el módulo se descompone en 3 historias de usuario atómicas:

### 7.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de PTRs en Ejecución [`HU-FIJ-249`]
* **Propósito:** Proveer la interfaz reactiva para consultar y clasificar PTRs de Planta Interna mediante los 3 filtros superiores corregidos (Proyecto, Subproyecto autocompletable, Itemplan), buscador rápido dinámico, paginación fija de 15 registros por vista y sin el selector innecesario de Tipo Planta.
* **Alcance UI/Backend:** Componentes de cabecera, grilla de 11 columnas con paginación de 15 registros y endpoint GET con filtro inmutable de Planta Interna (`idTipoPlanta = 2`).
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_pendientes::index`, `getDataTableItem` y `V_bandeja_pendientes.php`.

#### Capacidad 2: Auditoría Económica y Control de Fechas Previstas [`HU-FIJ-250`]
* **Propósito:** Permitir la fiscalización de los importes acumulados de Costo Materiales (`COSTO MAT`), Costo Mano de Obra (`COSTO MO`) y Total consolidado, visualizando el identificador numérico de estado y garantizando la interpretación de `FEC. EJEC.` como Fecha Prevista de Ejecución.
* **Alcance Backend/UI:** Modelado de datos DTO con importes monetarios formulados y etiquetas de fechas normalizadas.
* 📌 *Traza Legacy:* Reemplaza la lógica de consolidación en `makeHTLMTablaPrincipal`.

#### Capacidad 3: Tablero Read-Only y Exportación de Auditoría PIN [`HU-FIJ-251`]
* **Propósito:** Asegurar la inmutabilidad de la grilla mediante formato de texto plano sin hipervínculos ni botones de fila, dotando al módulo de herramientas utilitarias de exportación (Excel `.xlsx`, CSV) e impresión para auditoría pasiva.
* **Alcance UI:** Controles utilitarios de cabecera y servicio de exportación asíncrona de reportes.
* 📌 *Traza Legacy:* Reemplaza los enlaces y modales de edición del legacy.

### 7.2 Criterios de Aceptación (Formato Gherkin BDD)

```gherkin
Característica: Consulta y Auditoría de PTRs Pendientes de Planta Interna

  Escenario: Filtrado de PTRs por Proyecto y Subproyecto autocompletable
    Dado que el Gestor TDP o usuario de EECC accede con Permiso DB 65 a la Bandeja PTR Interna Pendiente
    Cuando selecciona el Proyecto "PIN" y en el Subproyecto autocompleta "OBRAS 020 CAPEX C.T."
    Entonces el sistema consulta las órdenes activas fijando idTipoPlanta = 2 sin mostrar selector de Tipo Planta
    Y despliega la tabla estructurada en 11 columnas con paginación configurada en 15 registros por vista
    Y muestra el código de Itemplan en formato de texto plano sin hipervínculos.

  Escenario: Verificación de la Fecha Prevista de Ejecución y Consolidación de Costos
    Dado que el usuario visualiza una orden en la grilla principal
    Cuando audita los importes de la fila
    Entonces verifica que la columna "FEC. EJEC." muestra la fecha prevista de ejecución planificada y no la fecha de pase a obra
    Y comprueba que la columna "TOTAL" es exactamente igual a la suma aritmética de "COSTO MAT" más "COSTO MO"
    Y constata que la columna "ESTADO" muestra el identificador numérico interno del registro.

  Escenario: Exportación de datos de auditoría a formato Excel
    Dado que el auditor requiere procesar la cartera de órdenes pendientes fuera de línea
    Cuando pulsa el botón utilitario de exportación y selecciona "Excel (.xlsx)"
    Entonces el sistema genera y descarga el archivo estructurado con las 11 columnas del set de datos filtrado
    Y preserva la exactitud de los valores monetarios y códigos alfanuméricos.
```

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja PTR Interna Pendiente PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md. |
| `2.1.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Actualización y formalización integral con base en pruebas funcionales reales corregidas: formalización del carácter estrictamente informativo de solo consulta (Read-Only) de la grilla sin acciones operativas ni hipervínculos en Itemplan; eliminación explícita del filtro legacy redundante "TIPO PLANTA" en el To-Be; consolidación de los 3 filtros superiores (Proyecto, Subproyecto autocompletable, Itemplan); precisión semántica crítica de que `FEC. EJEC.` es exclusivamente la Fecha Prevista de Ejecución; especificación de la grilla de 11 columnas con paginación fija de 15 registros ("15 Registros"), controles utilitarios de cabecera y visualización de ID numérico en estado; y documentación de la matriz oficial de 5 perfiles autorizados con Permiso DB 65 (`Bandeja Pendiente PIN`). |
| `2.2.0` | 2026-11-09 | Antigravity AI / Analista Funcional | Homologación con evidencia real de producción (`assets/consulta.png`): corrección formal de la cabecera de la columna 4 a `MDF/NODO` (en reemplazo de `NODO/NODO`) e incorporación de registros representativos de centrales técnicas y salas MDF. |
| `2.3.0` | 2026-11-11 | Antigravity AI / Analista Funcional | Alineación con `planta_interna.md`: diferenciación explícita entre el estado canónico del Itemplan (`EN OBRA`, `ID 3`) y el código numérico de PTR activa mostrado en grilla (`estado_ptr = 1`), eliminando la referencia errónea `EN EJECUCIÓN (ID 1)`. |
