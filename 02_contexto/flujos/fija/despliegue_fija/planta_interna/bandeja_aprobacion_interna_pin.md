---
flow_id: "FL-FIJ-RT-APROBINTERNA"
name: "Flujo Oficial de Bandeja de Aprobación PIN (Planta Interna) y Dictamen de Cotización"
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
    - "HU-FIJ-240"
    - "HU-FIJ-241"
    - "HU-FIJ-242"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/aprobInterna"
  permission_db_id: 59
  permission_name: "Bandeja Aprobación - PIN"
  controller: "controllers/cf_plantaInterna/C_aprobacion_interna.php"
rbac:
  authorized_profiles:
    - id: 144
      name: "TERRITORIO_INGENIERIA_PIN_GESTOR"
      role: "Gestor Titular PIN"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
      role: "Gestor Territorial"
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Redes"
    - id: 113
      name: "MAYORISTA_GESTOR"
      role: "Gestor Mayorista"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
      role: "Jefatura de Ingeniería TDP"
    - id: 119
      name: "DESPLIEGUE_REDES_JEFE"
      role: "Jefatura de Despliegue TDP"
    - id: 158
      name: "CALIDAD_JEFE"
      role: "Jefatura de Calidad"
    - id: 154
      name: "CALIDAD_BUCLE_GESTOR"
      role: "Gestor de Calidad Bucle"
    - id: 156
      name: "CALIDAD_BUCLE_GESTOR_APROBADOR"
      role: "Aprobador de Calidad Bucle"
    - id: 155
      name: "CALIDAD_SBEFLM_GESTOR"
      role: "Gestor de Calidad SBE/FLM"
    - id: 157
      name: "CALIDAD_SBEFLM_GESTOR_APROBADOR"
      role: "Aprobador de Calidad SBE/FLM"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
      role: "Soporte de Ingeniería"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue"
    - id: 149
      name: "TI_SOPORTE"
      role: "Soporte TI / Super-Usuario"
  forbidden_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "Contratista / EECC (Ingeniería y Obras)"
    - id: 107
      name: "DESPLIEGUE_REDES_CONTRATAS"
      role: "Contratista / EECC (Redes)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de Aprobación PIN (Planta Interna) y Dictamen de Cotización (`/aprobInterna`)

> **Identificador del Flujo:** `FL-FIJ-RT-APROBINTERNA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Flujo Macro Maestro:** [planta_interna.md](planta_interna.md) (Hito 9.3: Validación de Cotización)  
> **Flujo Previo / Devolución:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md) (Hito 9.2: Cotización de Obra)  
> **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_aprobacion_interna.php` (`/aprobInterna`, Permiso ID: 59)  
> **Permiso Oficial RBAC:** `ID 59` — **Bandeja Aprobación - PIN** ([fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-240`, `HU-FIJ-241`, `HU-FIJ-242`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `APROBADO` (Especificación funcional basada en pruebas reales de producción)  

---

## 1. Identificación, Objetivo y Responsabilidad Exclusiva

### 1.1 Actor y Responsable Exclusivo del Módulo
* **Rol Responsable:** **Gestor de Integratel (TDP)**.
* **Atribución Exclusiva:** Es el actor único encargado de evaluar, auditar económicamente, validar y dictaminar (aprobar o rechazar) las cotizaciones de Planta Interna enviadas por las contratistas.
* **Aislamiento Operativo:** La Empresa Colaboradora (**EECC**) **NO opera ni tiene acceso de dictamen sobre esta bandeja de aprobación**. La EECC gestiona sus cotizaciones exclusivamente a través de la [Bandeja de Cotización Planta Interna](bandeja_cotizacion_pin.md).

### 1.2 Matriz de Gobernanza RBAC y Perfiles Autorizados con Permiso "BANDEJA APROBACIÓN - PIN" (SSOT)

Conforme a la matriz oficial de seguridad y gobierno de identidades catalogada en [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la ruta `/aprobInterna` exige contar con el **Permiso DB ID `59` (`Bandeja Aprobación - PIN`)**. Dicho permiso se encuentra habilitado para un universo cerrado de **14 perfiles técnicos activos**, agrupados según su competencia funcional:

| ID Perfil | Nombre Oficial del Perfil Técnico | Categoría / Área | Scope JWT Requerido | Rol Operativo y Atribuciones en la Bandeja |
| :---: | :--- | :--- | :---: | :--- |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería | `fija:pin:gestor` | **Gestor Titular PIN:** Evaluador y dictaminador principal de cotizaciones de Planta Interna y salas técnicas. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería | `fija:pin:gestor` | **Gestor Territorial:** Auditor integral y aprobador de cotizaciones en centrales zonales. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Redes:** Control técnico de cotizaciones de ampliación y adecuación de nodos. |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista | `fija:mayorista:gestor` | **Gestor Mayorista:** Evaluación de cotizaciones de infraestructura y coubicación para operadores B2B. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería | `fija:jefe:aprobador` | **Jefatura de Ingeniería TDP:** Supervisión ejecutiva, dirimencia y dictamen de cotizaciones estratégicas. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija | `fija:jefe:aprobador` | **Jefatura de Despliegue TDP:** Aprobación resolutiva de propuestas económicas de alta envergadura. |
| `158` | **`CALIDAD_JEFE`** | Aseguramiento de Calidad | `fija:jefe:aprobador` | **Jefatura de Calidad:** Fiscalización de cumplimiento de tarifas contractuales y matriz de baremos. |
| `154` | **`CALIDAD_BUCLE_GESTOR`** | Aseguramiento de Calidad | `fija:calidad:gestor` | **Gestor de Calidad Bucle:** Auditoría técnica de actividades, metrados y partidas baremadas. |
| `156` | **`CALIDAD_BUCLE_GESTOR_APROBADOR`** | Aseguramiento de Calidad | `fija:calidad:aprobador` | **Aprobador de Calidad Bucle:** Validación y conformidad de costos unitarios de mano de obra. |
| `155` | **`CALIDAD_SBEFLM_GESTOR`** | Aseguramiento de Calidad | `fija:calidad:gestor` | **Gestor de Calidad SBE/FLM:** Control y auditoría de partidas de mantenimiento y adecuación PIN. |
| `157` | **`CALIDAD_SBEFLM_GESTOR_APROBADOR`** | Aseguramiento de Calidad | `fija:calidad:aprobador` | **Aprobador de Calidad SBE/FLM:** Visto bueno técnico-económico de cotizaciones complejas. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería | `fija:admin:soporte` | **Soporte de Ingeniería:** Monitoreo operativo de la cola de cotizaciones y asistencia técnica. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija | `fija:admin:soporte` | **Soporte de Despliegue:** Soporte a gestores y seguimiento al disparo de solicitudes de OC. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | `fija:admin:soporte` | **Soporte TI / Super-Usuario:** Asistencia de segundo nivel, depuración de contingencias y auditoría. |

#### Política Estricta de Segregación de Funciones (Segregation of Duties - SoD)

> [!CAUTION] Prohibición Expresa de Acceso para Empresas Colaboradoras (EECC)
> Conforme a la regla de segregación de funciones (SoD), los perfiles asociados a contratas tienen estrictamente denegado el acceso a este módulo:
> * `127` — **`TERRITORIO_INGENIERIA_CONTRATAS`** (`fija:eecc:operador`): **ACCESO PROHIBIDO**.
> * `107` — **`DESPLIEGUE_REDES_CONTRATAS`** (`fija:eecc:redes`): **ACCESO PROHIBIDO**.
> 
> Las contratistas actúan exclusivamente como **solicitantes/cotizadores** y operan a través de la [Bandeja de Cotización Planta Interna](bandeja_cotizacion_pin.md), garantizando que quien formula el presupuesto nunca pueda auto-aprobarse la cotización económica ni disparar la creación de su propia Orden de Compra.

### 1.3 Objetivo del Módulo
Auditar, controlar económicamente y aprobar las cotizaciones de **Mano de Obra (MO)** y **Materiales (MAT)** formuladas por la Empresa Colaboradora para trabajos e instalaciones de **Planta Interna (PIN)** en centrales telefónicas, salas de datos, MDFs y racks.

La aprobación conforme en este módulo dispara automáticamente la generación de la **Solicitud de Creación de Orden de Compra (OC)** en estado `PENDIENTE` ante SAP ERP/ROBOTOC, mientras que el rechazo devuelve la cotización directamente a la bandeja de la EECC para su inmediata reformulación técnica o corrección económica.

### 1.4 Posicionamiento en el Flujo Macro de Planta Interna
Dentro de la máquina de estados y etapas gobernadas en [planta_interna.md](planta_interna.md), el módulo de Bandeja de Aprobación PIN ejecuta el **Hito 9.3: Validación de Cotización**, actuando como compuerta de control financiero previa a la creación formal de la OC:

$$\text{9.2 Cotización EECC (bandeja\_cotizacion\_pin.md)} \longrightarrow \mathbf{9.3\text{ Validación Gestor TDP (bandeja\_aprobacion\_interna\_pin.md)}} \longrightarrow \begin{cases} \mathbf{Aprobar:} \text{ 9.4 Generación Solicitud Creación OC (PENDIENTE)} \\ \mathbf{Rechazar:} \text{ Retorno a 9.2 Cotización EECC} \end{cases}$$

---

## 2. Filtros Superiores de Búsqueda y Herramientas Utilitarias

La cabecera superior del módulo proporciona filtros combinables y controles utilitarios que permiten al Gestor de Integratel delimitar la carga de trabajo y auditar expedientes de forma eficiente:

### 2.1 Catálogo de Filtros de Búsqueda Superior

| Filtro / Control | Tipo de Control UI | Valores / Opciones | Comportamiento y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Subproyecto** | Menú desplegable (`select`) | Catálogo maestro de subproyectos activos de Planta Interna. | Delimita las obras según la línea técnica o tipología de intervención en PIN. |
| **Empresa Colaboradora** | Menú desplegable (`select`) | Lista maestra de Empresas Colaboradoras (EECC). | Permite al Gestor auditar la cartera cotizada por una contrata específica. |
| **Zonal** | Menú desplegable (`select`) | Demarcaciones zonales operativas (ej. Lima Metropolitana, Zonales Norte, Sur, etc.). | Filtra los expedientes según la región geográfica de la central técnica. |
| **Mes Previsto de Ejecución** | Menú desplegable (`select`) | 12 meses cronológicos: `Enero`, `Febrero`, `Marzo`, `Abril`, `Mayo`, `Junio`, `Julio`, `Agosto`, `Setiembre`, `Octubre`, `Noviembre`, `Diciembre`. | Filtra las cotizaciones programadas para ejecución en el periodo mensual seleccionado. |
| **Área** | Menú desplegable (`select`) | `MAT` (Materiales), `MO` (Mano de Obra). | Permite segmentar el análisis económico entre partidas de suministro y actividades de mano de obra. |
| **Usuario** | Menú desplegable (`select`) | Subconjunto específico de usuarios configurados en el sistema pertenecientes a los 14 perfiles técnicos autorizados con permiso de gestión y aprobación PIN (`aprobInterna`). | Filtra los registros según el usuario creador o asignado al expediente. |
| **Buscador Rápido** | Campo de texto interactivo (`input text`) | Texto libre con placeholder: *"Buscar registros..."*. | Realiza filtrado dinámico en tiempo real sobre la grilla buscando coincidencias por ItemPlan, Proyecto, Subproyecto, PTR o EECC. |

### 2.2 Controles Utilitarios de la Grilla

* **Paginación Configurable:** Selector de tamaño de página (10, 25, 50, 100 registros por vista) con navegación entre páginas (`Anterior`, `1`, `2`, ..., `Siguiente`).
* **Botón Imprimir:** Abre el diálogo de impresión del navegador formateado para reporte tabular limpio.
* **Botón Pantalla Completa (Full Screen):** Maximiza el área visual de la grilla ocultando barras laterales para auditorías exhaustivas de metrados.
* **Botones de Exportación / Descarga:**
  * **Exportar a Excel (.xlsx):** Descarga el set de datos filtrado con formato numérico y financiero íntegro.
  * **Exportar a CSV (.csv):** Genera archivo delimitado por comas codificado en UTF-8 para procesamiento analítico.

---

## 3. Estructura y Especificación de la Grilla Principal

La grilla presenta el inventario consolidado de cotizaciones remitidas por las contratistas para su respectiva auditoría. Cuenta estrictamente con **13 columnas operativas**:

### 3.1 Catálogo de Columnas de la Tabla

| N° | Columna | Tipo de Dato | Descripción y Función Operativa |
| :---: | :--- | :--- | :--- |
| **1** | **Acción** | Componente UI / Íconos | Contiene dos botones operativos de acción inmediata: (1) **Botón "$" (Cotización):** Abre modal con desglose financiero de partidas cotizadas. (2) **Botón "Validación" (Ícono Check):** En la arquitectura To-Be se denomina formalmente **'Validación'** (As-Is legado: 'Aprobación'). Abre el modal de dictamen resolutivo (`SELECCIONAR UNA OPCIÓN`). |
| **2** | **PTR** | Alfanumérico | Código identificador de la PTR (Petición de Trabajo / Registro Técnico asociado a la obra). |
| **3** | **Itemplan** | Alfanumérico (10 car.) | Código unívoco identificador de la obra en el sistema (ej. `26-6993469121`). |
| **4** | **Proyecto** | Texto | Nombre o código del proyecto macro de red fija asignado. |
| **5** | **Subproyecto** | Texto | Nombre específico de la línea técnica o subproyecto de Planta Interna. |
| **6** | **Zonal** | Texto | Zona operativa o demarcación territorial donde se ubica la central o sala de datos. |
| **7** | **Empresa Colaboradora** | Texto | Razón social o nombre comercial de la contrata (EECC) que formula la cotización. |
| **8** | **Área** | Código (`MAT` / `MO`) | Clasificación técnica del presupuesto evaluado: `MAT` (Materiales) o `MO` (Mano de Obra). |
| **9** | **Fecha Prevista** | Fecha (`YYYY-MM-DD`) | Fecha programada para el inicio de la ejecución física de las labores. |
| **10** | **Valor MAT** | Numérico Decimal (PEN) | Monto acumulado de materiales cotizados en la propuesta técnica (ej. `S/ 1,450.00`). |
| **11** | **Valor MO** | Numérico Decimal (PEN) | Monto acumulado de mano de obra calculado a través del baremo de partidas (ej. `S/ 2,830.00`). |
| **12** | **Total** | Numérico Decimal (PEN) | Importe total cotizado de la propuesta. Cumple la fórmula: $\text{Total} = \text{Valor MAT} + \text{Valor MO}$. |
| **13** | **Estado** | Numérico / Alfanumérico | Estado de la cotización / obra en el sistema. *(Ver sección 3.2 para hallazgo técnico y directiva de normalización)*. |

### 3.2 Hallazgo Técnico y Directiva de Normalización de Estado (As-Is vs To-Be)

> [!WARNING] Hallazgo Técnico de Auditoría Funcional (Comportamiento As-Is)
> En el sistema legacy actual, la columna **Estado** de la grilla renderiza directamente el **código numérico interno de la cotización / PTR** (ej. `01` en pruebas reales de producción, correspondiente al subestado de cotización *Pendiente de evaluación*), mientras el **Itemplan** asociado se encuentra en estado canónico **`DISEÑO` (`ID 2`)**.

* **Comportamiento As-Is (Legacy):** Visualización del código numérico crudo (`01`) correspondiente a la etapa/subestado de cotización dentro de `ptr_planta_interna`.
* **Directiva de Normalización To-Be (Arquitectura Target):** Para la versión en Angular 18+ y microservicios, los 7 únicos estados válidos del **Itemplan** de Planta Interna (`PRE-DISEÑO` [1], `DISEÑO` [2], `EN OBRA` [3], `PRE-LIQUIDADO` [9], `TERMINADO` [4], `EN CERTIFICACIÓN` [22], `CERTIFICADO` [23]) permanecen estrictamente gobernados por [planta_interna.md](planta_interna.md). En esta bandeja el **Itemplan está en `DISEÑO` (`ID 2`)**, y el frontend traduce el código crudo `01` mediante un componente de insignia (*badge*) que identifica el **subestado del proceso de cotización**:
  * Código cotización/PTR `01` (Itemplan en **`DISEÑO` [`ID 2`]**) $\longrightarrow$ Badge: **`Pendiente de Validación`** *(o `Cotización Pendiente`)*
  * **Nota de Dominio:** No existen estados de Itemplan denominados `"COTIZADO"`, `"PENDIENTE OC"` ni `"RECHAZADO"`; al aprobar la cotización el Itemplan **permanece en `DISEÑO` (`ID 2`)** mientras la *Solicitud Creación OC* nace en estado `PENDIENTE`, transicionando el Itemplan a **`EN OBRA` (`ID 3`)** recién cuando ROBOTOC/GETEC atiende la OC en SAP (Hito 9.5).
  * *(El DTO backend expone `idEstadoPlan = 2`, `estadoItemplan = "DISEÑO"`, el identificador numérico crudo de cotización/PTR `01` y `descripcionEstado` para presentación reactiva).*

---

## 4. Modal: Detalle de Cotización (Acción "$")

Al presionar el botón con ícono de dólar (**`$`**) ubicado en la columna **Acción**, el sistema despliega una ventana modal interactiva con la auditoría analítica y el desglose financiero de cada una de las partidas cotizadas por la contrata.

### 4.1 Estructura del Desglose Financiero de Partidas

El modal presenta una tabla detallada con las siguientes columnas y formulaciones matemáticas obligatorias:

| Campo / Columna | Tipo de Dato | Descripción y Lógica de Cálculo |
| :--- | :--- | :--- |
| **Actividad** | Texto Descriptivo | Descripción normalizada de la partida técnica o tarea de planta interna (ej. *"Tendido de cable UTP Cat6 en canaleta"*). |
| **Precio** | Decimal Moneda (PEN) | Tarifa unitaria base aprobada para la actividad en el tarifario contractual. |
| **Baremo** | Decimal Factor | Factor multiplicador técnico de complejidad/tiempo asignado a la partida según la matriz de baremos. |
| **Cantidad** | Numérico Entero/Decimal | Unidades de metrado solicitadas por la contratista para la obra. |
| **Costo MO Total** | Decimal Moneda (PEN) | Importe formulado de mano de obra: $\text{Costo MO Total} = \text{Precio} \times \text{Baremo} \times \text{Cantidad}$. |
| **Precio Kit** | Decimal Moneda (PEN) | Tarifa unitaria del paquete o kit de materiales complementarios asociados a la partida. |
| **Costo Material** | Decimal Moneda (PEN) | Importe formulado de materiales: $\text{Costo Material} = \text{Precio Kit} \times \text{Cantidad}$. |
| **Total** | Decimal Moneda (PEN) | Suma consolidada de la partida económica: $\text{Total} = \text{Costo MO Total} + \text{Costo Material}$. |

### 4.2 Consolidado Totalizador al Pie del Modal

Al pie de la tabla del modal se calcula y muestra el resumen financiero consolidado de la obra:
* $\sum \text{Costo MO Total}$: Importe total acumulado de Mano de Obra (se refleja en la columna **Valor MO** de la grilla principal).
* $\sum \text{Costo Material}$: Importe total acumulado de Materiales (se refleja en la columna **Valor MAT** de la grilla principal).
* $\mathbf{\text{Importe Total General}}$: Suma total de la cotización auditada:
  $$\text{Importe Total General} = \sum \text{Costo MO Total} + \sum \text{Costo Material}$$

---

## 5. Modal y Reglas de Negocio de Validación (Aprobación / Rechazo)

Al hacer clic en el botón de **Validación** (ícono check `[✔]`) de la columna **Acción**, se despliega la ventana modal interactiva **"SELECCIONAR UNA OPCIÓN"**, que presenta al Gestor de Integratel tres caminos operativos:

```mermaid
flowchart TD
    start_modal(["🟡 Clic en Botón 'Validación' (Check en Columna Acción)"]) --> open_sel["Modal: SELECCIONAR UNA OPCIÓN"]
    open_sel --> sel_opt{"¿Selección del Gestor TDP?"}

    sel_opt -->|"Opción 1: Botón 'Aprobar'"| confirm_aprob["Modal Confirmación: '¿Desea aprobar la cotizacion?'<br>Subtítulo: 'Asegurese de validar la informacion!'<br>Botones: [SI] [NO]"]
    confirm_aprob -->|Clic en SI| act_aprobar["✅ Aprobar Cotización:<br>Mano de Obra y Materiales Conformes"]
    confirm_aprob -->|Clic en NO| open_sel
    act_aprobar --> gen_oc["⚙️ Sistema Genera Solicitud de Creación OC<br>Estado: PENDIENTE (Monto Total)"]
    gen_oc --> fin_oc(["🟢 Fin: En cola para atención en SAP ERP (ROBOTOC/GETEC)"])

    sel_opt -->|"Opción 2: Botón 'Rechazar'"| confirm_rech["Modal Confirmación: '¿Desea rechazar la cotizacion?'<br>Subtítulo: 'Asegurese de validar la informacion!'<br>Botones: [SI] [NO] (Sin motivos ni comentarios)"]
    confirm_rech -->|Clic en SI| act_rechazar["❌ Rechazar Cotización:<br>Desestimación Directa de la Propuesta"]
    confirm_rech -->|Clic en NO| open_sel
    act_rechazar --> ret_cot["🔄 Retorno Automático a Bandeja Cotización PIN<br>(bandeja_cotizacion_pin.md)"]
    ret_cot --> fin_eecc(["🟠 Fin: Disponible en bandeja para consulta y reajuste de EECC"])

    sel_opt -->|"Opción 3: Botón 'Cancelar'"| act_cancel["🚫 Cancelar Acción:<br>Cerrar modal sin persistencia"]
    act_cancel --> fin_idle(["⚪ Fin: Registro sin cambios en la grilla"])
```

### 5.1 Opción 1: Botón "Aprobar" (As-Is Legado: "validar")
* **Acción Operativa:** En el diseño To-Be, el botón interno del modal se denomina **"Aprobar"** (en el sistema legado se rotulaba como *"validar"*). Al pulsarlo, el sistema despliega el modal de confirmación con ícono `?`, título *"¿Desea aprobar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y botones `[SI]` y `[NO]`.
* **Efectos de Negocio Inmediatos (al pulsar "SI"):**
  1. **Aprobación Formal Económica:** El sistema marca como validados y congelados los importes de Mano de Obra y Materiales cotizados.
  2. **Disparo Automático de Solicitud de Orden de Compra (OC):** HubLean genera de forma inmediata y automática el registro en la entidad de solicitudes de compra (`solicitud_orden_compra` e `itemplan_x_solicitud_oc`), asignando un código correlativo cronológico único bajo estándar (ej. `2026-06-02159`).
  3. **Monto Imputado:** La Solicitud de OC se crea por el **Monto Total** de la cotización validada ($\text{Valor MAT} + \text{Valor MO}$).
  4. **Estado de la Solicitud:** Queda en estado **`PENDIENTE`**, quedando lista para ser consumida y procesada por el equipo de Gestión Económica (**GETEC**) o el robot de automatización (**ROBOTOC**) ante SAP ERP (conforme a los hitos 9.4 y 9.5 de [planta_interna.md](planta_interna.md)).
  5. **Trazabilidad y Log:** Se genera la entrada de auditoría en la bitácora transaccional (`log_planobra`) con el ID del Gestor, fecha, hora y montos aprobados.

### 5.2 Opción 2: Botón "Rechazar"
* **Acción Operativa:** El Gestor de Integratel pulsa el botón **"Rechazar"**. El sistema despliega directamente un diálogo modal de confirmación con ícono `?`, título *"¿Desea rechazar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y botones `[SI]` y `[NO]`.
* **Regla de Diseño Estricta:** **En este modal de confirmación NO se colocan motivos ni comentarios/observaciones.** Se trata de una confirmación directa e inmediata sin campos de texto adicionales.
* **Efectos de Negocio Inmediatos (al pulsar "SI"):**
  1. **Rechazo de la Cotización:** La propuesta actual queda desestimada de forma inmediata.
  2. **Retorno Automático a la EECC:** El sistema devuelve de forma automática el Itemplan y su cotización a la bandeja operativa de la contrata denominada **“Bandeja de Cotización Planta Interna”** ([bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md)).
  3. **Habilitación de Reajuste:** La EECC recupera el control de edición de la cotización en su bandeja para recalcular o ajustar las actividades, cantidades o kits de materiales y someter nuevamente el expediente a revisión.
  4. **Trazabilidad:** Se registra el rechazo en `log_planobra` preservando el historial para auditorías posteriores.

### 5.3 Control Utilitario: Botón "Cancelar"
* Cierra la ventana emergente de opciones de forma inmediata.
* **Efecto:** No aplica ningún cambio de estado ni persiste transacciones en la base de datos, manteniendo el registro en su estado original en la grilla.

---

## 6. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 6.1 Diagrama de Flujo Operativo y de Decisión (Flowchart Mermaid)

```mermaid
flowchart TD
    subgraph Gestor ["1. Gestor de Integratel (TDP) - Rol Exclusivo"]
        A(["🟢 Inicio: Auditoría de Cotización PIN"])
        f_consult["🔍 Consultar Bandeja de Aprobación PIN (/aprobInterna)"]
        f_filter["🎛️ Aplicar Filtros: Subproyecto, EECC, Zonal, Mes, Área o Buscador"]
        grid_view["📋 Visualizar Grilla Principal (13 Columnas)"]
        btn_modal_cot["💵 Clic en Botón '$' (Desglose de Cotización)"]
        modal_cot["📊 Auditar Desglose: Actividad, Precio, Baremo, Cantidad, MO, MAT y Total"]
        btn_modal_dict["⚖️ Clic en Botón 'Validación' (Check en Columna Acción)"]
        modal_dict{"Modal: SELECCIONAR UNA OPCIÓN"}
    end

    subgraph HubLean ["2. Sistema HubLean Core"]
        act_val["✅ Opción 'Aprobar' (As-Is: validar)"]
        confirm_val["❓ Modal Confirmación: '¿Desea aprobar la cotizacion?'<br>[SI] / [NO]"]
        save_val["💾 Congelar Montos Validados (Valor MO + Valor MAT)"]
        gen_sol_oc["📄 Generar Automáticamente Solicitud de Creación OC<br>Estado: PENDIENTE | Correlativo: 2026-XX-XXXXX"]
        log_approve["📝 Registrar Bitácora de Aprobación en log_planobra"]
        
        act_rej["❌ Opción 'Rechazar'"]
        confirm_rej["❓ Modal Confirmación: '¿Desea rechazar la cotizacion?'<br>[SI] / [NO] (Sin motivos ni comentarios)"]
        ret_bandeja["🔄 Devolver Cotización a Bandeja de Cotización PIN"]
        log_reject["📝 Registrar Bitácora de Rechazo en log_planobra"]
        
        act_cancel["🚫 Clic en 'Cancelar'"]
        close_modal["Cerrar Modal sin cambios"]
    end

    subgraph Destinos ["3. Siguientes Etapas / Bandejas"]
        end_aprob(["🔴 Fin: Solicitud OC Pendiente para ROBOTOC / SAP ERP"])
        end_rech(["🟠 Fin: Cotización en Bandeja EECC para Reajuste"])
        end_idle(["⚪ Fin: Registro mantiene estado actual"])
    end

    A --> f_consult
    f_consult --> f_filter
    f_filter --> grid_view
    grid_view --> btn_modal_cot
    btn_modal_cot --> modal_cot
    modal_cot --> btn_modal_dict
    grid_view --> btn_modal_dict
    
    btn_modal_dict --> modal_dict
    modal_dict -->|Aprobar| act_val
    act_val --> confirm_val
    confirm_val -->|Clic en SI| save_val
    confirm_val -->|Clic en NO| modal_dict

    modal_dict -->|Rechazar| act_rej
    act_rej --> confirm_rej
    confirm_rej -->|Clic en SI| ret_bandeja
    confirm_rej -->|Clic en NO| modal_dict

    modal_dict -->|Cancelar| act_cancel
    
    save_val --> gen_sol_oc
    gen_sol_oc --> log_approve
    log_approve --> end_aprob
    
    ret_bandeja --> log_reject
    log_reject --> end_rech
    
    act_cancel --> close_modal
    close_modal --> end_idle
```

### 6.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Bandeja Aprobación PIN (UI)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PostgreSQL)
    participant SAP as SAP ERP / ROBOTOC
    actor EECC as Empresa Colaboradora (EECC)

    Note over Gestor,UI: 1. Consulta y Auditoría de Cotización
    Gestor->>UI: Ingresa a Bandeja Aprobación PIN y aplica filtros
    UI->>Core: GET /api/v1/fija/planta-interna/cotizaciones-pendientes (filtros)
    Core->>DB: Consultar cotizaciones con ID estado correspondiente
    DB-->>Core: Retorna registros (PTR, Itemplan, EECC, Valores MO/MAT)
    Core-->>UI: Devuelve lista (13 columnas)
    UI-->>Gestor: Renderiza tabla con botones '$' y Aprobación

    opt Inspección Analítica de Partidas
        Gestor->>UI: Clic en botón "$" (Detalle de Cotización)
        UI->>Core: GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/detalle
        Core->>DB: Consultar partidas (Actividad, Tarifa, Baremo, Metrado, Kits)
        DB-->>Core: Retorna partidas detalladas
        Core-->>UI: Devuelve array de partidas con cálculos formulados
        UI-->>Gestor: Despliega modal con desglose financiero y totales
    end

    Note over Gestor,UI: 2. Dictamen Operativo (Validación: Aprobar / Rechazar)
    Gestor->>UI: Clic en botón "Validación" ([✔]) de la grilla
    UI-->>Gestor: Abre modal "SELECCIONAR UNA OPCIÓN" (Aprobar / Rechazar / Cancelar)

    alt Caso 1: Botón "Aprobar" (To-Be)
        Gestor->>UI: Clic en botón "Aprobar" (As-Is: validar)
        UI-->>Gestor: Abre modal confirmación: "¿Desea aprobar la cotizacion?" [SI] [NO]
        Gestor->>UI: Clic en botón "SI"
        UI->>Core: POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen (accion: "APROBAR")
        Core->>DB: Validar no existencia de solicitud OC pendiente previa
        Core->>DB: Obtener siguiente correlativo solicitud OC (ej. 2026-06-02159)
        Core->>DB: INSERT INTO solicitud_orden_compra (estado: 'PENDIENTE', monto_total)
        Core->>DB: INSERT INTO itemplan_x_solicitud_oc (itemplan, id_solicitud)
        Core->>DB: Mantener Itemplan en DISEÑO (ID 2) y marcar cotización/PTR como Aprobada
        Core->>DB: Registrar bitácora de aprobación en log_planobra
        DB-->>Core: Confirmación de persistencia transaccional
        Core-->>UI: Retorna confirmación HTTP 200 (MSG-FIJ-716)
        UI-->>Gestor: Muestra alerta de éxito y refresca grilla
        Note over Core,SAP: La Solicitud OC queda lista para descarga y atención por ROBOTOC/SAP

    else Caso 2: Botón "Rechazar" (Devolución Inmediata a EECC)
        Gestor->>UI: Clic en botón "Rechazar"
        UI-->>Gestor: Abre modal confirmación: "¿Desea rechazar la cotizacion?" [SI] [NO] (sin motivos ni comentarios)
        Gestor->>UI: Clic en botón "SI"
        UI->>Core: POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen (accion: "RECHAZAR")
        Core->>DB: Marcar cotización/PTR como rechazada y editable para la EECC
        Core->>DB: Conservar Itemplan en estado DISEÑO (ID 2) habilitado en Bandeja Cotización PIN
        Core->>DB: Registrar bitácora de rechazo en log_planobra
        DB-->>Core: Transacción confirmada
        Core-->>UI: Retorna confirmación HTTP 200 (MSG-FIJ-717)
        UI-->>Gestor: Refresca grilla (registro sale de bandeja de aprobación)
        Note over Core,EECC: Sin notificaciones automáticas: la EECC consulta la devolución en Bandeja de Cotización PIN para reajuste

    else Caso 3: Botón "Cancelar"
        Gestor->>UI: Clic en "Cancelar" (o en "NO" dentro del diálogo de confirmación)
        UI-->>Gestor: Cierra modal sin enviar solicitud al servidor
    end
```

---

## 7. Reglas de Negocio Vinculadas y Matriz de Transiciones

### 7.1 Reglas de Negocio del Catálogo Oficial Aplicables

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC y Segregación de Funciones):** El acceso a la Bandeja de Aprobación PIN (`/aprobInterna`) exige contar con el **Permiso DB ID `59` (`Bandeja Aprobación - PIN`)**. Este permiso se encuentra formalmente restringido al universo cerrado de **14 perfiles técnicos autorizados de Telefónica / Integratel** (titular principal: `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], gestores territoriales [145], redes [110], mayorista [113], jefaturas TDP [132, 119, 158], analistas de calidad [154, 156, 155, 157] y soporte [126, 106, 149]). Las empresas colaboradoras (EECC: perfiles `127` y `107`) tienen el acceso denegado por diseño bajo la política de Segregación de Funciones (SoD).
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad y Auditoría Transaccional):** Toda resolución de cotización (sea validada o rechazada) debe registrar de forma obligatoria e inmutable la estampa de tiempo, usuario gestor, montos evaluados y estado resultante en `log_planobra`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Itemplan y Estado Operativo):** El Itemplan debe encontrarse activo en estado canónico `DISEÑO` (`ID 2`) con su cotización/PTR en etapa de evaluación pendiente (`01`) para poder ser auditado.
* **[RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md) (Aprobación Obligatoria de Cotización por Integratel):** Queda estrictamente prohibido generar una Solicitud de Creación de OC en HubLean si la cotización de la contrata no cuenta con la aprobación expresa del Gestor TDP en esta bandeja.
* **[RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md) (Flujo Directo de Planta Interna PIN):** Al ser una obra en central o recinto cerrado (sin vía pública), una vez aprobada la cotización y atendida la OC en SAP, el flujo no requiere licencias municipales y transiciona directamente a la fase `EN OBRA`.

### 7.2 Matriz de Transiciones de Estado

| Estado Origen (Itemplan / Subestado) | Evento / Acción | Estado Destino (Itemplan / Subestado) | Entidad Afectada | Efecto en Flujos Downstream |
| :--- | :--- | :--- | :--- | :--- |
| **`DISEÑO` (`ID 2`)** *(cotización/PTR `01` Pendiente de evaluación)* | Gestor TDP pulsa **Validación → Aprobar** en modal | **`DISEÑO` (`ID 2`)** *(cotización Aprobada \| Solicitud Creación OC: `PENDIENTE`)* | `planobra` / `ptr_planta_interna` / `solicitud_orden_compra` | Dispara creación de Solicitud de OC en estado `PENDIENTE`. El Itemplan conserva `DISEÑO` (`ID 2`) hasta que ROBOTOC/GETEC atienda la OC en SAP, momento en que pasa a **`EN OBRA` (`ID 3`)** ([Hito 9.4](planta_interna.md#94-generacion-de-solicitud-creacion-orden-de-compra)). |
| **`DISEÑO` (`ID 2`)** *(cotización/PTR `01` Pendiente de evaluación)* | Gestor TDP pulsa **Validación → Rechazar** en modal | **`DISEÑO` (`ID 2`)** *(cotización/PTR Rechazada \| Editable en Cotización PIN)* | `ptr_planta_interna` / `planobra` | El Itemplan conserva el estado `DISEÑO` (`ID 2`) y la cotización/PTR retorna habilitada a la [Bandeja de Cotización Planta Interna](bandeja_cotizacion_pin.md) para ajuste por la EECC. |
| **Cualquiera** | Clic en **Cancelar** | Sin cambio | Ninguna | Cierra la interfaz modal sin persistir transacciones. |

### 7.3 Matriz SSOT de Excepciones y Mensajes Operativos

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-711` | Seguridad | *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."* | Usuario con perfil de contrata (EECC) o sin permiso intentando acceder a la ruta. | Iniciar sesión con credenciales autorizadas de Gestor TDP. |
| `MSG-FIJ-713` | Bloqueante | *"El Itemplan ya cuenta con una solicitud de creación de OC previa en trámite."* | Intento de registrar una segunda Solicitud OC activa sobre la misma obra. | Monitorear el estado de la solicitud activa existente en el módulo de compras. |
| `MSG-FIJ-716` | Éxito | *"Cotización de Planta Interna aprobada con éxito. Solicitud de OC generada: {cod_solicitud}."* | Aprobación exitosa y registro conforme de la solicitud de compra ante SAP ERP. | La obra queda en cola para atención de orden de compra por ROBOTOC/GETEC. |
| `MSG-FIJ-717` | Informativo | *"La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC."* | Dictamen de rechazo emitido por el Gestor TDP. | La contratista debe revisar y subsanar las observaciones en su bandeja técnica. |

---

## 8. Desacoplamiento de Capacidades Funcionales (Historias de Usuario INVEST)

Para la implementación desacoplada en el frontend moderno (Angular 18+) y servicios backend (Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 historias de usuario atómicas:

### 8.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN [`HU-FIJ-240`]
* **Propósito:** Proveer la interfaz reactiva que permita al Gestor de Integratel buscar cotizaciones mediante los 6 filtros superiores y el buscador rápido, inspeccionar la grilla principal de 13 columnas y auditar el modal de detalle de cotización ("$") con las fórmulas de Mano de Obra y Materiales.
* **Alcance UI:** Cabecera con 6 filtros (Subproyecto, EECC, Zonal, Mes, Área, Usuario), Buscador Rápido, Herramientas (Paginación, Imprimir, Pantalla Completa, Exportación Excel/CSV), Grilla de 13 columnas con normalización del ID de estado y Modal de detalle con cálculos automáticos.
* 📌 *Traza Legacy:* Reemplaza `C_aprobacion_interna::index`, `makeHTLMTablaasignarGrafoInterna` y `V_aprobacion_interna.php`.

#### Capacidad 2: Dictamen Aprobatorio de Cotización PIN y Disparo de Solicitud de Creación OC [`HU-FIJ-241`]
* **Propósito:** Permitir al Gestor TDP formalizar la aprobación de los montos evaluados en el modal de dictamen, generando de forma automática la Solicitud de Creación de Orden de Compra por el valor consolidado de la obra en estado `PENDIENTE`.
* **Alcance Backend:** Transacción atómica que valida no duplicidad, congela montos cotizados, genera el correlativo de solicitud OC, inserta registros de cabecera y detalle de solicitud, mantiene el Itemplan en `DISEÑO` (`ID 2`) con la cotización/PTR aprobada y registra auditoría en `log_planobra`.
* 📌 *Traza Legacy:* Reemplaza `C_aprobacion_interna::asignarGrafoInterna` (rama `estado = 1`).

#### Capacidad 3: Dictamen de Rechazo de Cotización PIN y Retorno Automático a la EECC [`HU-FIJ-242`]
* **Propósito:** Facilitar la desestimación directa (mediante diálogo de confirmación sin campos de motivos ni comentarios) de cotizaciones con sobrecostos o partidas discordantes, devolviendo automáticamente la cotización/PTR a la Bandeja de Cotización de la contrata.
* **Alcance Backend:** Transacción que marca la cotización/PTR como rechazada habilitando su edición para la EECC (conservando el Itemplan en `DISEÑO` [`ID 2`]) y registra la bitácora correspondiente en `log_planobra`.
* 📌 *Traza Legacy:* Reemplaza `C_aprobacion_interna::asignarGrafoInterna` (rama `estado = 2`).

### 8.2 Criterios de Aceptación (Formato Gherkin BDD)

```gherkin
Característica: Dictamen y Gestión de Cotizaciones en Bandeja de Aprobación PIN

  Escenario: Aprobación conforme de cotización y generación de Solicitud de OC (Happy Path)
    Dado que el Gestor de Integratel ha iniciado sesión con perfil autorizado en la Bandeja de Aprobación PIN
    Y visualiza una cotización en la grilla para el Itemplan "26-6993469121" con Valor MAT S/ 1,450.00 y Valor MO S/ 2,830.00 (Total S/ 4,280.00)
    Cuando pulsa el botón "Validación" en la columna Acción
    Y en el modal "SELECCIONAR UNA OPCIÓN" pulsa el botón "Aprobar"
    Y confirma la operación pulsando "SI" en el diálogo "¿Desea aprobar la cotizacion?"
    Entonces el sistema registra la aprobación congelando los montos económicos
    Y genera automáticamente una Solicitud de Creación de OC en estado "PENDIENTE" por el importe de S/ 4,280.00
    Y registra la estampa de tiempo y usuario en la bitácora "log_planobra"
    Y muestra el mensaje de éxito "MSG-FIJ-716" retirando la obra de la bandeja de pendientes.

  Escenario: Rechazo de cotización y devolución automática a la EECC
    Dado que el Gestor de Integratel identifica sobrecostos o metrados no procedentes en el modal de detalle "$"
    Cuando pulsa el botón "Validación" en la columna Acción
    Y en el modal "SELECCIONAR UNA OPCIÓN" pulsa el botón "Rechazar"
    Y confirma la operación pulsando "SI" en el diálogo "¿Desea rechazar la cotizacion?" (sin requerir motivos ni comentarios)
    Entonces el sistema marca la cotización como rechazada
    Y devuelve de forma inmediata el expediente a la "Bandeja de Cotización Planta Interna" de la EECC
    Y registra la bitácora transaccional del rechazo en "log_planobra"
    Y muestra el mensaje informativo "MSG-FIJ-717".

  Escenario: Cancelación de operación en modal de dictamen
    Dado que el Gestor de Integratel abrió el modal de dictamen sobre una cotización
    Cuando hace clic en el botón "Cancelar"
    Entonces el sistema cierra la ventana emergente de inmediato
    Y no persiste ningún cambio en la base de datos
    Y la cotización permanece inalterada en la grilla principal.
```

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Aprobación Interna PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md. |
| `2.1.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Actualización y formalización integral con base en pruebas funcionales reales: formalización del rol Gestor TDP exclusivo e incorporación de la matriz oficial de 14 perfiles técnicos con Permiso DB 59 ("BANDEJA APROBACIÓN - PIN") y política SoD contra contratas; parametrización de los 6 filtros superiores y controles utilitarios; definición exacta de las 13 columnas de la grilla con hallazgo As-Is de ID de estado; especificación del modal de detalle de cotización ("$") con cálculos matemáticos formulados de MO y MAT; y modelado detallado de las transiciones de Aprobación (disparo automático de Solicitud de OC) y Rechazo (retorno automático a Bandeja de Cotización PIN de la EECC). |
| `2.2.0` | 2026-11-09 | Antigravity AI / Analista Funcional | Homologación UI To-Be de controles resolutivos: el botón de la grilla (check) se formaliza como 'Validación'; el botón interno del modal de selección se renombra de 'validar' a 'Aprobar'; y el botón 'Rechazar' abre directamente un diálogo de confirmación ('¿Desea rechazar la cotizacion?') con botones [SI] y [NO] sin campos de motivos ni comentarios. |
| `2.3.0` | 2026-11-11 | Antigravity AI / Analista Funcional | Alineación estricta de estados con `planta_interna.md`: el Itemplan permanece en `DISEÑO` (`ID 2`) tanto tras aprobar cotización (crea Solicitud Creación OC `PENDIENTE`) como tras rechazarla (cotización/PTR editable para la EECC); eliminación de estados inexistentes (`PENDIENTE OC` ID `8`, `DISEÑO / COTIZADO`, `PRE-DISEÑO / RE-COTIZAR`) y corrección del código `01` como subestado de cotización/PTR. |
