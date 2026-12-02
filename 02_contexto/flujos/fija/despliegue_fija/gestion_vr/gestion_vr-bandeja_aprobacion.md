---
flow_id: "FL-FIJ-RT-LIQUI"
name: "Flujo Oficial de Proceso: Bandeja de Aprobación CAPEX (liqui)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-211"
    - "HU-FIJ-212"
    - "HU-FIJ-213"
    - "HU-FIJ-214"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories: []
legacy_trace:
  route: "liqui"
  permission_db_id: 11
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_liquidacion.php"
  view: "views/vf_liquidacion/v_liquidacion.php"
  comment: "Asignación de VR para PO_MAT (Usuario/Robot)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-024"
  - "RN-FIJ-025"
  - "RN-FIJ-037"
---

# Flujo Oficial de Proceso: Bandeja de Aprobación CAPEX (`liqui`)

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUI`  
> **Propósito Operativo:** Consola central de auditoría técnica y certificación presupuestal para órdenes de trabajo (PTR/PO) de materiales en proyectos CAPEX, asignación de Vale de Reserva (VR) de 7 dígitos numéricos, orquestación de la transición a "En Obra", despacho asíncrono a SIOM/SISEGO y auditoría en bitácora.  
> **Ruta Canónica de Entrada:** `liqui` (Permiso DB: `11` - Bandeja Aprobación PO / VR, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  
> **Glosarios y Catálogos Relacionados:** [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md) | [Catálogo Maestro de Perfiles y Permisos](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md) | [Glosario Dominio Fija](../../../../../01_glosario/dominios/fija.md) | [Reglas de Negocio Fija](../../../../../01_glosario/reglas_negocio/fija.md) | [Glosario Usuarios y Roles](../../../../../01_glosario/dominios/usuarios.md)

---

## 1. Identificación, Gobernanza RACI y Coexistencia Operativa (Humano & RPA)

### 1.1 Rol Responsable Exclusivo del Módulo (Operador Humano)
La auditoría de las PO de materiales y la asignación manual del Vale de Reserva (VR) en proyectos CAPEX recae de forma exclusiva sobre el **Gestor de Integratel (TDP)**:
* **Facultad Operativa Única:** Es el único operador humano facultado para examinar los materiales cargados en las órdenes de trabajo, validar la consistencia técnica y presupuestal, capturar el código de Vale de Reserva y aprobar formalmente la orden para habilitar el abastecimiento en almacén y el inicio de trabajos en campo.
* **Segregación Estricta con Contratas (SoD):** Las Empresas Colaboradoras (EE.CC.) **no operan ni tienen visibilidad** sobre esta consola (`SOD-FIJ-001`). Su interacción se restringe a consultar el estado resultante en sus respectivas bandejas de consulta.

### 1.2 Actor Automatizado Complementario: Robot RPA (Procesamiento Desatendido)
En coexistencia con los operadores humanos de Integratel (TDP), el sistema incorpora un componente automatizado tipo **Robot RPA (Robotic Process Automation)** debidamente autenticado con credenciales de servicio:
* **Misión Operativa del Robot:** Procesar lotes de órdenes de materiales elegibles en horarios de alta demanda o ventanas nocturnas, asignando el Vale de Reserva de forma desatendida tras validar la reserva en SAP.
* **Trazabilidad y Monitoreo en Grilla:** La consola refleja de manera transparente la actividad del robot mediante dos columnas de diagnóstico integradas en la grilla principal:
  1. `F. ENVÍO ROBOT`: Marca temporal (fecha y hora) en que el agente RPA procesó o intentó atender el registro.
  2. `ÚLTIMO MENSAJE ROBOT`: Traza descriptiva del resultado retornado por el motor RPA (ej. `"No se encontró el elemento. Descripción: ..."` o `"Asignación procesada correctamente"`), permitiendo al Gestor TDP identificar quiebres y ejecutar la intervención manual correctiva.

---

### 1.3 Matriz Oficial de Perfiles Activos con Acceso a `liqui` (Permiso DB 11 - SSOT)
Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 11` (`Bandeja Aprob` / ruta `liqui`) está habilitado estrictamente para los siguientes **perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol RACI | Alcance Operativo en `liqui` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | **A / R (Operador Principal)** | Gestor de Integratel (TDP). Auditoría de materiales, captura de VR (7 dígitos) y aprobación de órdenes CAPEX. | `fija:capex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | **A / R (Gestor Territorial)** | Gestión territorial PEX. Aprobación y asignación de VR sobre proyectos CAPEX a su cargo. | `fija:capex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | **A / R (Certificador PEX)** | Certificación técnica. Validación previa de metrados y auditoría de materiales en layout logístico. | `fija:capex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | **A / R (Operaciones HFC)** | Gestión de operaciones y mantenimiento de infraestructura coaxial y de fibra (HFC/FTTH). Aprobación y asignación de VR. | `fija:capex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | **S (Soporte Especializado)** | Soporte técnico zonal. Asistencia operativa y resolución de órdenes con quiebre de asignación. | `fija:capex:approve`, `fija:vr:assign`, `fija:materiales:audit`, `fija:support:manage` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija y Móvil | **S (Soporte Despliegue)** | Soporte transversal de despliegue. Intervención en órdenes complejas o incidencias de interfaz SIOM. | `fija:capex:approve`, `fija:vr:assign`, `fija:support:manage` |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | **S (Super-Usuario Operativo)** | Soporte TI nivel 2. Monitoreo de tramas, resolución de inconsistencias y contingencias técnicas. | `fija:admin:soporte`, `fija:capex:approve`, `fija:vr:assign` |
| `4` | **`ADMINISTRADOR`** | Administración y Seguridad | **C (Gobierno Global)** | Control de gobernanza, auditoría global y parametrización de catálogos maestros. | `fija:admin:global`, `fija:system:audit` |

---

> [!NOTE]
> **Identidad del Agente Automatizado RPA (`RPASAPUSER`):**
> - **Inexistencia de Perfil Web / Permiso RBAC:** En la matriz RBAC no existe el permiso `SVC-RPA` ni el perfil `SERVICE_RPA_PLANOBRA`. El usuario técnico (`RPASAPUSER` / `RPA SAP USER`) se encuentra registrado en base de datos en estado **INACTIVO** y **sin perfiles asociados** en el catálogo de seguridad.
> - **Consumo Directo por API (Sin Login Interactivo):** El robot opera de manera desatendida consumiendo directamente APIs backend de integración con SAP ERP sin requerir inicio de sesión web ni token de sesión de usuario humano.
> - **Asiento de Trazabilidad en Logs e Itemplan:** A pesar de su estado inactivo y carencia de perfiles web, el sistema estampa a `RPASAPUSER` en los logs de atención de VR, en el Detalle del ItemPlan y en la bitácora `LOG PO` como el ejecutor que envía la PO/PTR de materiales a estado *"En Aprobación"* o registra el número de VR tras la gestión en SAP.
> - **Modelo Target AWS (Spring Boot 3 / M2M):** En la nube AWS, la integración se estructura mediante autenticación Machine-to-Machine (M2M) con scopes de servicio o eventos Kafka, conservando el identificador `RPASAPUSER` en las bitácoras de auditoría para garantizar la trazabilidad de extremo a extremo.

### 1.4 Matriz de Segregación de Funciones (SoD) y Perfiles Excluidos
El diseño de seguridad del módulo `liqui` aplica estrictamente las políticas de Segregación de Funciones (Separation of Duties - SoD):

| Perfil / Rol Excluido | Justificación de Riesgo y Regla SoD | Comportamiento del Sistema ante Intento de Acceso |
|:---|:---|:---|
| **`JEFE DE OBRA EECC`** (ID: 91 / 92) | **Conflicto de Interés:** Las empresas colaboradoras no pueden auditar ni aprobar sus propios materiales cargados. | Bloqueo perimetral HTTP 403 Forbidden. Registro de evento de seguridad y redirección al portal de contratas. |
| **`TECNICO EECC`** (ID: 37 / 62) | **Violación de Privilegio:** Cuadrillas operativas de campo carecen de competencias de certificación financiera. | Bloqueo perimetral HTTP 403 Forbidden sin exposición de datos ni contratos backend. |
| **`CONSULTOR COTIZACIONES`** (ID: 35) | **Separación de Ciclo de Vida:** El cotizador solo formula presupuestos en fase previa; no certifica ejecución. | Acceso denegado a nivel de API Gateway (`MSG-FIJ-617`). |

---

## 2. Objetivo y Condiciones de Ingreso (Reglas de Visibilidad Obligatorias)

### 2.1 Objetivo del Módulo
Auditar las Peticiones de Trabajo / Órdenes (PO) de materiales pertenecientes a proyectos CAPEX y asignar formalmente el Vale de Reserva (VR) compuesto exactamente por 7 dígitos numéricos, habilitando el despacho logístico en almacén y la ejecución física en terreno.

### 2.2 Triple Condición Obligatoria de Visibilidad (Requisitos Simultáneos)
Para que una orden PO sea listada en la grilla interactiva de esta bandeja, debe satisfacer **obligatoriamente y de forma simultánea tres condiciones de negocio**:

```
Condición de Visibilidad = (PEP 2 Asociada) AND (Grafo Asociado) AND (Estado PO == "Pre-aprobado")
```

1. **Condición 1: PEP 2 (Elemento PEP) Asociada:** La orden debe contar con un código de Elemento PEP de segundo nivel formalmente vinculado (`po.pep2 IS NOT NULL AND po.pep2 != ''` y no encontrarse en valor `"SIN CONFIGURACIÓN"`). Garantiza la bolsa presupuestal CAPEX de imputación.
2. **Condición 2: Grafo SAP Asociado:** La orden debe contar con un código de Grafo técnico asignado (`po.grafo IS NOT NULL AND po.grafo != ''`). Garantiza la correspondencia con la estructura de red del proyecto.
3. **Condición 3: Estado "Pre-aprobado" (`Pre`):** La PO debe encontrarse en estado operativo `Pre-aprobado` (`estado_po = 'Pre'` / código `2`).

> **Regla Poka-Yoke de Filtrado:** Si un registro no cumple cualquiera de estas 3 condiciones, el motor de consultas lo excluye automáticamente del dataset resultante, impidiendo asignaciones huérfanas o sin respaldo financiero en SAP.  
> **Variabilidad del Estado del ItemPlan (NO confundir con estado de PTR/PO):** A diferencia de la PO (cuyo estado en esta bandeja debe ser mandatoriamente **`Pre-aprobado`** sí o sí), el **ItemPlan** asociado **NO está obligado a encontrarse en estado `En Aprobación`**; puede encontrarse en **cualquier estado operativo que no sea posterior a `En Obra`** (`Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`), ya que el estado **`Pre-Liquidado`** valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación. Su estado vigente se refleja en la columna `ESTADO PLAN`.

---

## 3. Filtros Superiores de Búsqueda (Depuración AS IS vs. TO BE)

El panel superior de control permite acotar la búsqueda operativa sobre el universo de órdenes elegibles. En el modelo objetivo (TO BE) se depuran los filtros redundantes del sistema heredado para agilizar la interacción.

### 3.1 Filtros Vigentes en el Modelo Objetivo (TO BE)

| N° | Control de Filtro | Tipo de Control UI | Fuente de Datos / Opciones | Comportamiento y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`SUB PROYECTO`** | Menú Desplegable (`Select2`) | Catálogo oficial de Subproyectos activos | Permite seleccionar un subproyecto técnico específico de Planta Fija. |
| **2** | **`EECC`** | Menú Desplegable (`Select2`) | Catálogo de 13 Empresas Colaboradoras | Filtra las órdenes asignadas a una contrata específica (ej. COBRA, LARI, DOMINION). |
| **3** | **`FASE`** | Menú Desplegable (`Select2`) | Años operativos vigentes (ej. 2026) | Filtra por el año presupuestal / fase de la obra. |
| **4** | **`ZONAL`** | Menú Desplegable (`Select2`) | Catálogo de Zonales territoriales | Filtra por demarcación territorial técnica (ej. Lima Norte, Arequipa, Chiclayo). |
| **5** | **`MES PREVISTO EJECUCIÓN`** | Menú Desplegable (`Select2`) | Meses del año (`ENE` a `DIC`) | Acota la consulta según el mes de ejecución programado de la obra. |
| **6** | **`AÑO`** | Menú Desplegable (`Select2`) | Serie cronológica anual | Filtra por el año de creación / registro del ItemPlan. |
| **7** | **Botón Azul `"Buscar"`** | Botón de Acción Principal | Disparador HTTP / AJAX | Ejecuta la consulta aplicando los filtros seleccionados. Requiere pulsarse para actualizar la grilla y refrescar el conteo consolidado. |

---

### 3.2 Filtros Eliminados en el TO BE (Obsoletos y Redundantes del AS IS)

La modernización de la bandeja depura tres selectores heredados que resultaban innecesarios:

| Filtro AS IS Eliminado | Opciones AS IS | Causa de Obsolescencia y Justificación de Depuración (TO BE) |
|:---|:---:|:---|
| **`CON ITEM PLAN`** | `SÍ` / `NO` | **Redundante:** Toda PO gestionada en esta bandeja pertenece de forma obligatoria a un ItemPlan formalmente registrado. No existen órdenes huérfanas en este circuito. |
| **`ESTADO`** | `01` / `003` | **Redundante:** Todas las órdenes que ingresan a esta bandeja cumplen estrictamente la condición de entrada de encontrarse en estado `Pre-aprobado` (`Pre`). No existe variabilidad de estado en la consulta inicial. |
| **`ÁREA`** | `MAT` / `MO` | **Redundante:** Esta bandeja gestiona única y exclusivamente órdenes de **Materiales (`MAT`)**. La mano de obra (`MO`) cuenta con su propio circuito operativo en módulos independientes. |

---

## 4. Estructura de la Grilla Principal (`liqui`)

### 4.1 Controles Superiores de la Tabla
La tabla principal cuenta con herramientas de productividad integradas:
* **Buscador Rápido Interno (`Buscar registros...`):** Caja de texto interactiva para filtrado instantáneo en tiempo real (búsqueda reactiva sobre cualquier columna).
* **Selector de Paginación Fija:** Paginador desplegable configurable por el usuario. Valor por defecto: **`15 Filas`** (opciones ampliables a 30, 45 o Todo).
* **Botones Utilitarios de Cabecera:**
  - **Pantalla Completa (Full Screen):** Maximiza el área de visualización de la grilla ocultando paneles laterales.
  - **Imprimir:** Genera la vista de impresión normalizada del listado.
  - **Exportar Excel (`.xlsx`):** Descarga directa de la vista consolidada de la grilla en hoja de cálculo.

---

### 4.2 Especificación Integral de Columnas de la Tabla Principal (25 Columnas)

| N° | Columna de la Grilla | Tipo de Dato | Valor / Formato | Justificación Operativa y Clasificación (AS IS vs TO BE) |
|:---:|:---|:---|:---|:---|
| **1** | **`ACCIÓN`** | Botones Interactivos | Dos controles tácticos | En el sistema AS IS la cabecera se mostraba vacía (sin texto o rótulo identificador); en el TO BE se titula formalmente como **"ACCIÓN"**. **Botón Superior:** Asignación de Vale de Reserva (VR) / Aprobación (abre modal de captura de VR). **Botón Inferior:** Descarga de evidencias de materiales cargados (genera archivo Excel en layout SAP). |
| **2** | **`PTR`** | Alfanumérico | Código correlativo | Identificador unívoco de la Petición de Trabajo / PO de materiales. |
| **3** | **`ITEMPLAN`** | Alfanumérico | 13 caracteres | Código unívoco del proyecto / obra asociada en PlanObra. |
| **4** | **`ESTADO PLAN`** | Texto | Estado oficial | Estado operativo vigente del ItemPlan (cualquier estado no posterior a `En Obra`: ej. `Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`). |
| **5** | **`PEP 2`** | Alfanumérico | Código PEP SAP | Elemento PEP de segundo nivel asignado (o indicador `"SIN CONFIGURACIÓN"` cuando está pendiente de mapeo). |
| **6** | **`GRAFO`** | Alfanumérico | Código numérico SAP | Código de grafo técnico SAP asociado a la orden. |
| **7** | **`SUB PROYECTO`** | Alfanumérico | Nombre técnico | Subproyecto específico al que pertenece la obra. |
| **8** | **`ZONAL`** | Alfanumérico | Nombre territorial | Ámbito geográfico / demarcación zonal asignada. |
| **9** | **`EECC`** | Alfanumérico | Razón social | Empresa Colaboradora (contratista) asignada a la orden. |
| **10** | **`FASE`** | Alfanumérico | Año calendario (ej. 2026) | Año operativo y presupuestal de ejecución. |
| **11** | **`PER`** | Alfanumérico | Código de plan | Dato heredado no mapeado funcionalmente (refleja códigos técnicos o nombre de plan de obra). |
| **12** | **`FEC. SOL.`** | Fecha y Hora | `DD/MM/AAAA HH:MM` | Marca temporal oficial de solicitud y registro de la PO. |
| **13** | **`TIPO ESP.`** | Alfanumérico | Código técnico | Dato heredado no mapeado funcionalmente en el legado. |
| **14** | **`MES PREVISTO`** | Alfanumérico | Mes calendario (`ENE` a `DIC`) | Mes programado para la ejecución física en terreno. |
| **15** | **`AÑO PREVISTO`** | Alfanumérico | Año numérico (ej. 2026) | Año programado para la ejecución de los trabajos. |
| **16** | **`ÁREA`** | Alfanumérico | Código de área (ej. `MAT_FO`) | Código técnico de especialidad de materiales de la orden. |
| **17** | **`TIPO`** | Alfanumérico | Valor fijo: `MAT` | Tipificación del recurso asociado a la orden (Materiales). |
| **18** | **`VALOR MAT.`** | Numérico Decimal | Formato moneda (S/.) | Importe económico acumulado de los materiales cargados en la PO. |
| **19** | **`VALOR MO`** | Numérico Decimal | S/. 0.00 | **Depuración TO BE:** Columna heredada obsoleta. Al operar la bandeja exclusivamente sobre materiales, este campo carece de sentido y se elimina en el TO BE. |
| **20** | **`ESTADO`** | Texto | Valor fijo: `Pre` | **Nota TO BE (Redundante):** Refleja `Pre-aprobado`. En el TO BE se mantiene únicamente como referencia visual de entrada. |
| **21** | **`PRIORIZADO`** | Booleano | `SÍ` / `NO` | Indicador de urgencia comercial o prioridad estratégica de atención. |
| **22** | **`NUEVO MODELO`** | Booleano | `SÍ` / `NO` | Identificador de metodología de costeo y gestión de obra. |
| **23** | **`CON LICENCIA`** | Booleano | `SÍ` / `NO` | Indicador de requerimiento y aprobación de permisos municipales. |
| **24** | **`F. ENVÍO ROBOT`** | Fecha y Hora | `DD/MM/AAAA HH:MM:SS` | Marca temporal de último procesamiento por el robot RPA. |
| **25** | **`ÚLTIMO MENSAJE ROBOT`** | Texto Libre | Traza del Bot | Log o mensaje descriptivo retornado por el RPA (ej. `"No se encontró el elemento. Descripción: ..."`). |

---

## 5. Acción 1: Descarga y Auditoría del Detalle de Materiales (Botón Inferior)

### 5.1 Mecánica Operativa y Disparo
1. El Gestor de Integratel (TDP) hace clic en el **botón inferior de la columna ACCIÓN** de la orden seleccionada.
2. El frontend captura los identificadores contextuales de la orden (`itemplan`, `codigo_po`, `idEmpresaColab`).
3. El backend procesa la consulta de materiales vinculados a la PO en el catálogo maestro y genera en memoria un archivo de hoja de cálculo en formato Excel (`.xlsx`).
4. El archivo se descarga automáticamente en el navegador del operador para su auditoría y eventual carga a SAP.

---

### 5.2 Layout Oficial de Columnas del Archivo Excel Descargado (Layout Logístico SAP)

El archivo exportado implementa una estructura normalizada de **16 columnas (A hasta P)** en la hoja **`ValeDatos`**, diseñada para mantener compatibilidad con las plantillas de aprovisionamiento de materiales de SAP ERP:

| Posición | Columna Excel | Nombre del Campo | Tipo de Dato | Ejemplo / Formato | Regla de Negocio y Gobernanza Logística |
|:---:|:---:|:---|:---|:---|:---|
| **1** | **A** | **`MATERIAL`** | Numérico / Texto | `10400000000` (o `1,04E+10`) | Código numérico SAP maestro homologado del material solicitado. |
| **2** | **B** | **`CENTRO`** | Alfanumérico | **`PR02`** | Centro logístico único mandatorio de Planta Fija nacional en SAP ERP. |
| **3** | **C** | **`CTD`** | Numérico Entero/Decimal | `1`, `25.5` | Cantidad física requerida de unidades del material. |
| **4** | **D** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para compatibilidad de carga de tramas SAP. |
| **5** | **E** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para compatibilidad de carga de tramas SAP. |
| **6** | **F** | **`T`** | Alfanumérico (1 char) | `L` | Tipo de imputación / movimiento logístico de material en almacén. |
| **7** | **G** | **`R`** | Alfanumérico (1 char) | *(En blanco por defecto)* | Indicador logístico auxiliar del movimiento de reserva. |
| **8** | **H** | **`ALMACEN`** | Alfanumérico | `BM11`, `BP12` | Código del almacén físico/lógico determinado determinísticamente cruzando Jefatura y EE.CC. según el [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md). |
| **9** | **I** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para interfaz SAP. |
| **10** | **J** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para interfaz SAP. |
| **11** | **K** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para interfaz SAP. |
| **12** | **L** | **`FECHA`** | Fecha | `16.11.2026` | Fecha de generación y descarga del reporte en formato estricto `DD.MM.AAAA`. |
| **13** | **M** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para interfaz SAP. |
| **14** | **N** | **`OBSERV`** | Texto Libre | *(En blanco por defecto)* | Campo de notas y observaciones logísticas de la orden. |
| **15** | **O** | *(En Blanco)* | Vacío | *(Sin valor)* | Columna reservada en blanco para interfaz SAP. |
| **16** | **P** | **`CODIGO PO`** | Alfanumérico | `2020-012000402` | Código correlativo de la Petición de Trabajo / PO de materiales auditada. |

---

## 6. Acción 2: Flujo de Aprobación y Asignación de Vale de Reserva (VR) (Botón Superior)

El proceso de aprobación transaccional y asignación del Vale de Reserva se ejecuta a través de tres pasos operativos estrictamente secuenciales:

```
[Grilla liqui - PO Pre-aprobada] 
        │
        ▼ (Clic en Botón Superior ACCIÓN)
┌────────────────────────────────────────────────────────┐
│ PASO 1: Modal "Ingrese vale de reserva"                │
│ • Input numérico: ejm: 0101013                         │
│ • Validación estricta: Máscara 7 dígitos (RN-FIJ-023)  │
│ • Controles: "CONTINUAR" / "CANCELAR"                  │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Validación exitosa 7 dígitos + Clic en CONTINUAR)
┌────────────────────────────────────────────────────────┐
│ PASO 2: Pop-up Modal de Confirmación (Corrección TO BE) │
│ • Texto corregido: "¿Está seguro de asignar el vale de │
│   reserva?"                                            │
│ • Botón Confirmación: "Si, Asignar VR" (AS-IS: Grafo)  │
│ • Botón Cancelación: "Cancelar"                        │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Clic en "Si, Asignar VR")
┌────────────────────────────────────────────────────────┐
│ PASO 3: Transición Atómica y Cierre Limpio (TO BE)     │
│ 1. Transacción ACID: planobra_po -> Aprobado [ID: 3]   │
│ 2. Obra: planobra -> En Obra [ID: 4]                   │
│ 3. Sincronización de enlaces PEP-Grafo                 │
│ 4. Despacho asíncrono a API SIOM y notificación SISEGO │
│ 5. Inserción de bitácora en log_planobra_po            │
│ 6. Mensaje definitivo de éxito + Cierre de modal       │
│ 7. Remoción reactiva de la fila en la grilla           │
└────────────────────────────────────────────────────────┘
```

### 6.1 Paso 1: Apertura de Modal e Ingreso del Vale de Reserva (VR)
1. **Disparador:** El Gestor TDP presiona el **botón superior de la columna ACCIÓN** de la orden seleccionada.
2. **Despliegue de Interfaz:** Se abre la ventana modal con el título oficial: `"Ingrese vale de reserva"`.
3. **Controles y Reglas de Entrada:**
   * **Campo de Captura:** Input numérico asistido con texto de ejemplo en pantalla: `"ejm: 0000000"`.
   * **Regla de Validación de Formato (`RN-FIJ-023`):** El valor ingresado debe contener **estrictamente 7 dígitos numéricos** (expresión regular `^[0-9]{7}$`). El sistema restringe la entrada únicamente a números del 0 al 9 e impide caracteres alfabéticos, espacios o signos.
   * **Botón "CONTINUAR":** Valida el cumplimiento de la máscara y la disponibilidad inicial. Si el campo está incompleto o no contiene exactamente 7 dígitos, se bloquea el avance emitiendo la advertencia `"El vale de reserva debe tener 7 dígitos."` (`MSG-FIJ-602`).
   * **Botón "CANCELAR":** Cierra la ventana modal, limpia el valor capturado y retorna a la grilla sin alterar el estado del registro.

---

### 6.2 Paso 2: Pop-up Modal de Confirmación (Corrección AS IS vs. TO BE)
1. **Disparador:** El usuario presiona el botón `"CONTINUAR"` tras ingresar un código de VR que satisface los 7 dígitos numéricos.
2. **Despliegue de Pop-up de Advertencia:** Se despliega una ventana modal secundaria de confirmación de seguridad.
3. **Corrección de Etiqueta Poka-Yoke (Alineación AS IS vs. TO BE):**
   * **Versión AS IS (Legacy Desalineado):** La ventana mostraba erróneamente el texto anacrónico: *"¿Está seguro de asignar al grafo? Recuerde que luego tendrá que asignar el grafo en SAP"* y el botón azul *"Si, Asignar Grafo"*.
   * **Versión TO BE (Estándar Oficial Corregido):** La interfaz corrige íntegramente la terminología hacia el objeto de negocio real:
     * Mensaje Oficial: **"¿Está seguro de asignar el vale de reserva?"**.
     * Botón de Confirmación: **"Si, Asignar VR"**.
     * Botón de Rechazo: **"Cancelar"** (retorna al paso 1 para modificar o revisar el código).

---

### 6.3 Paso 3: Transición Atómica, Cierre Limpio y Mensaje Definitivo (Mejora TO BE)
Al hacer clic en el botón `"Si, Asignar VR"`, el backend ejecuta una transacción atómica segura (ACID) bajo las siguientes directivas:

1. **Validación de Unicidad de Vale de Reserva:** Verifica que el código ingresado no exista previamente en `planobra_po` ni en `web_unificada_det` (`existVROnAprobacion`). Si existe colisión, revierte la transacción emitiendo `MSG-FIJ-611`: `"El vale de Reserva ya se encuentra registrado."`.
2. **Actualización de la PO (`planobra_po`):**
   * `estado_po = 3` (`Aprobado`).
   * `vale_reserva = [código VR de 7 dígitos]`.
3. **Actualización de la Obra (`planobra`):**
   * Transiciona el estado del ItemPlan a `EN OBRA (4)` (o `DISEÑO PARCIAL (10)` si el subproyecto mantiene ingeniería abierta).
4. **Sincronización de Enlaces PEP y Grafo:** Actualiza las tablas relacionales `itemplan_pep2_grafo`, `pep2_grafo` y `sisego_pep2_grafo`.
5. **Orquestación Externa Asíncrona SIOM / SISEGO:**
   * Verifica la existencia de Orden de Servicio previa en SIOM (`getCountSiom`). De no existir, resuelve el nodo central (`getEmplazamientoIdSiomByidCentral`), despacha la Orden de Servicio vía API PUT (`sendDataToSiom`) y persiste la traza en `siom_obra` y `log_tramas_siom`.
   * Emite la notificación de diseño a SISEGO (`recibir_dis`).
6. **Inserción de Auditoría:** Registra el evento en `log_planobra_po` identificando el controlador `'BANDEJA APROB'`, usuario de sesión (o credencial del robot RPA) y marca temporal exacta.
7. **Resolución de la Interfaz y Cierre Limpio (Requerimiento TO BE):**
   * **Problema AS IS Resuelto:** En el sistema anterior, tras confirmar la asignación del VR el sistema mostraba la alerta *"Operación fue realizada: Se actualizó la PO Material"* pero reabría o retornaba al modal anterior sin un cierre limpio ni feedback consolidado.
   * **Comportamiento Objetivo (TO BE):**
     * Muestra una notificación Toast de éxito definitivo: **"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."** (`MSG-FIJ-618`).
     * **Cierra automáticamente y de forma definitiva** la ventana modal sin reabrir formularios previos.
     * **Remueve reactivamente la fila** aprobada de la grilla sin necesidad de recargar la página completa.

---

### 6.4 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de la descomposición nuclear del flujo `FL-FIJ-RT-LIQUI` conforme a los estándares IEEE 29148 e INVEST, se formalizan las siguientes **4 Historias de Usuario atómicas**, gestionadas en `04_borradores/` y catalogadas en `matriz_fija.csv`:

| ID Historia | Capacidad Operativa Atómica | Alcance y Responsabilidad Funcional | Tipo de Flujo | Estado |
|:---:|---|---|---|:---:|
| **`HU-FIJ-211`** | **Consulta y Filtrado Multicriterio en Bandeja CAPEX con Triple Condición** | Acceso por roles autorizados (Permiso DB 11 / `fija:capex:approve`), carga de grilla de 24 columnas TO BE bajo la triple condición simultánea obligatoria (PEP 2, Grafo y estado Pre-aprobado), panel de filtros superiores TO BE (Subproyecto, EECC, Fase, Zonal, Mes, Año), buscador rápido (`txtBuscarRegistros`), paginación (`cboPaginacion`) y diagnóstico del robot RPA (`RPASAPUSER`). | Frontend / Operativo | `Draft` |
| **`HU-FIJ-212`** | **Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP** | Acción 1 sobre la fila (`btnDescargarMateriales`): generación y descarga directa de archivo `.xlsx` de 16 columnas (A hasta P) respetando el layout logístico de SAP ERP, con Centro mandatorio fijo `PR02` y código de almacén determinado por el Catálogo Maestro SSOT (`RN-FIJ-037`). | Frontend / Operativo | `Draft` |
| **`HU-FIJ-213`** | **Modal de Captura y Validación de Máscara de Vale de Reserva y Diálogo TO BE** | Acción 2 (Pasos 1 y 2): despliegue de modal `mdlIngresoVr`, validación reactiva estricta de máscara de 7 dígitos numéricos (`^[0-9]{7}$`) con alerta bloqueante `MSG-FIJ-602` y diálogo confirmatorio corregido TO BE (*"¿Está seguro de asignar el vale de reserva?"* / `MSG-FIJ-CNF-601`). | Frontend / Operativo | `Draft` |
| **`HU-FIJ-214`** | **Aprobación Transaccional de PO CAPEX, Asignación de VR, Pase a En Obra y SIOM** | Acción 2 (Paso 3): confirmación transaccional ACID en backend que valida unicidad del VR, conmuta la PO a `"Aprobado"`, transiciona el ItemPlan a `"En Obra"`, sincroniza enlaces PEP-Grafo, orquesta la Orden de Servicio en SIOM y notificación a SISEGO, estampa bitácora en `log_planobra_po`, publica evento Kafka, emite `MSG-FIJ-618`, cierra limpiamente modales y remueve reactivamente la fila en grilla. | Frontend / Transaccional | `Draft` |

---

## 7. Diagramas de Proceso (Mermaid Nativo)

### 7.1 Diagrama de Navegación y Flujo Operativo (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph G1 ["1. Acceso, Filtros y Validación de Condiciones"]
        A(["🟢 Inicio: Acceso a Consola /liqui"]) --> rbac{"¿Cuenta con Permiso DB 11?"}
        rbac -- "No" --> blk_sod["🔴 Bloqueo SoD: HTTP 403 Forbidden"]
        rbac -- "Sí" --> chk_actor{"¿Tipo de Operador?"}
        chk_actor -- "Humano" --> op_tdp["👤 Gestor de Integratel (TDP)"]
        chk_actor -- "Bot" --> op_rpa["🤖 Robot RPA (Batch Desatendido)"]
        op_tdp --> query_po["🔍 Consultar POs Elegibles en Base de Datos"]
        op_rpa --> query_po
        query_po --> eval_cond{"¿Cumple Triple Condición: PEP 2 + Grafo + Pre-aprobado?"}
        eval_cond -- "Falta alguna condición" --> hide_po["🚫 Excluir de la Grilla (No Elegible)"]
        eval_cond -- "Cumple las 3" --> show_grid["📋 Cargar Grilla de POs Elegibles (#data-table)"]
        show_grid --> apply_filters["⚙️ Aplicar Filtros TO BE: Subproyecto, EECC, Fase, Zonal, Mes, Año"]
        apply_filters --> btn_search["🔍 Clic en Botón Buscar -> Actualizar Grilla"]
        btn_search --> show_grid
    end

    subgraph G2 ["2. Acción 1: Auditoría y Descarga de Materiales"]
        show_grid --> click_down["📄 Clic en Botón Inferior de ACCIÓN (Descarga)"]
        click_down --> fetch_mat["📦 Consultar Catálogo de Materiales y Almacén SSOT"]
        gen_xls --> down_xls["📥 Descarga Directa en Navegador del Archivo"]
        fetch_mat --> gen_xls["💾 Construir Archivo Excel (.xlsx) con Layout SAP (Cols A a P)"]
    end

    subgraph G3 ["3. Acción 2: Aprobación y Asignación de Vale de Reserva"]
        show_grid --> click_vr["✏️ Clic en Botón Superior de ACCIÓN (Aprobación)"]
        click_vr --> modal_step1["📝 Modal Paso 1: Ingrese vale de reserva"]
        modal_step1 --> input_vr["🔢 Capturar Código VR (ejm: 0101013)"]
        input_vr --> btn_cont["⚡ Clic en Botón CONTINUAR"]
        btn_cont --> val_mask{"¿Código VR cumple exactamente 7 dígitos numéricos?"}
        val_mask -- "No" --> warn_mask["⚠️ Alerta: El vale de reserva debe tener 7 dígitos (MSG-FIJ-602)"]
        warn_mask --> modal_step1
        val_mask -- "Sí" --> modal_step2["❓ Modal Paso 2: ¿Está seguro de asignar el vale de reserva?"]
        modal_step2 -- "Cancelar" --> modal_step1
        modal_step2 -- "Si, Asignar VR" --> tx_start["💾 Iniciar Transacción ACID en Backend"]
        tx_start --> chk_dup{"¿VR ya se encuentra registrado previamente?"}
        chk_dup -- "Duplicado" --> err_dup["🔴 Error: El vale de Reserva ya se encuentra registrado (MSG-FIJ-611)"]
        err_dup --> tx_rb["↩️ Revertir Transacción (Rollback)"]
        tx_rb --> modal_step1
        chk_dup -- "Disponible" --> upd_db["⚙️ Actualizar planobra_po, planobra (EN OBRA), PEP-Grafo y log_planobra_po"]
        upd_db --> int_siom{"¿Requiere registro en SIOM / SISEGO?"}
        int_siom -- "Sí" --> call_siom["📡 Despachar Orden de Servicio a API SIOM y notificar SISEGO"]
        int_siom -- "No / Registrado" --> tx_commit["✅ Confirmar Transacción (Commit)"]
        call_siom --> tx_commit
    end

    subgraph G4 ["4. Cierre Definitivo TO BE"]
        tx_commit --> close_clean["✨ Toast de Éxito MSG-FIJ-618, Cierre de Modales y Remoción de Fila"]
        close_clean --> end_flow(["🔴 Fin del Flujo Operativo"])
        down_xls --> end_flow
        blk_sod --> end_flow
    end
```

---

### 7.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / Bot RPA
    participant UI as Consola Web (/liqui - Angular 18)
    participant GW as API Gateway / Auth (Spring Boot 3)
    participant Svc as Servicio Liquidación CAPEX
    participant Cat as Catálogo Almacenes SSOT
    participant DB as Repositorio BD (Aurora PostgreSQL)
    participant SIOM as API Externa SIOM
    participant Kafka as AWS MSK (fija.vr.capex_aprobado)

    Operador->>UI: 1. Accede a /liqui con credenciales autorizadas
    UI->>GW: 2. GET /api/v1/fija/capex/ordenes (Filtros: subproyecto, eecc, fase, zonal)
    GW->>GW: 3. Validar Permiso DB 11 y Scopes JWT (fija:capex:approve)
    GW->>Svc: 4. Delegar consulta de órdenes CAPEX
    Svc->>DB: 5. SELECT * FROM web_unificada_det WHERE pep2 IS NOT NULL AND grafo IS NOT NULL AND estado_po = 'Pre'
    DB-->>Svc: 6. Retorna dataset de órdenes elegibles (triple condición)
    Svc-->>UI: 7. Renderiza grilla con 25 columnas y controles de tabla

    alt Descarga de Materiales (Acción Inferior)
        Operador->>UI: 8. Clic en Botón Inferior ACCIÓN (Descarga Materiales)
        UI->>GW: 9. GET /api/v1/fija/capex/ordenes/{codigo_po}/materiales/export
        GW->>Svc: 10. Procesar solicitud de exportación
        Svc->>Cat: 11. Resolver almacén por cruce Jefatura x EECC (Centro PR02)
        Cat-->>Svc: 12. Retorna código de almacén homologado (ej. BM11)
        Svc-->>UI: 13. Genera y descarga archivo Excel .xlsx (Columnas A a P Layout SAP)
    else Asignación de Vale de Reserva (Acción Superior)
        Operador->>UI: 14. Clic en Botón Superior ACCIÓN (Asignar VR)
        UI->>UI: 15. Despliega Modal Paso 1: "Ingrese vale de reserva"
        Operador->>UI: 16. Digita código VR (ej. 0101013) y presiona "CONTINUAR"
        UI->>UI: 17. Valida máscara de exactamente 7 dígitos numéricos (RN-FIJ-023)
        UI->>UI: 18. Despliega Modal Paso 2: "¿Está seguro de asignar el vale de reserva?"
        Operador->>UI: 19. Clic en "Si, Asignar VR"
        UI->>GW: 20. POST /api/v1/fija/capex/ordenes/{codigo_po}/asignar-vr (payload: vale_reserva, 7d)
        GW->>Svc: 21. Iniciar Transacción ACID de Aprobación
        Svc->>DB: 22. Validar no colisión del VR (existVROnAprobacion)
        alt VR ya existe en Base de Datos
            DB-->>Svc: Registro colisionado
            Svc-->>UI: Retorna Error MSG-FIJ-611: "El vale de Reserva ya se encuentra registrado."
            UI-->>Operador: Alerta de colisión y mantiene modal abierta
        else VR disponible y válido
            Svc->>DB: 23. UPDATE planobra_po SET estado_po = 3, vale_reserva = '0101013'
            Svc->>DB: 24. UPDATE planobra SET idEstadoPlan = 4 (EN OBRA)
            Svc->>DB: 25. UPDATE itemplan_pep2_grafo y pep2_grafo
            Svc->>DB: 26. INSERT INTO log_planobra_po (controlador: 'BANDEJA APROB', usuario, timestamp)
            opt Despacho Externo a SIOM
                Svc->>SIOM: 27. PUT /api/siom/orden-servicio (envío de trama OS)
                SIOM-->>Svc: 28. Confirma recepción OS (codigo_siom)
                Svc->>DB: 29. INSERT INTO siom_obra / log_tramas_siom
            end
            Svc->>Kafka: 30. Publicar evento de dominio 'fija.vr.capex_aprobado'
            Svc->>DB: 31. COMMIT Transacción
            Svc-->>UI: 32. HTTP 200 OK { status: 'SUCCESS', mensaje: 'Vale de Reserva asignado y PO aprobada correctamente' }
            UI->>UI: 33. Cierre automático y limpio del modal TO BE
            UI->>UI: 34. Remueve la fila aprobada de la grilla interactiva
            UI-->>Operador: 35. Muestra Toast de éxito consolidado (MSG-FIJ-618)
        end
    end
```

---

## 8. Reglas de Negocio Vinculadas y Mensajería Oficial (SSOT)

### 8.1 Reglas de Negocio Aplicables
* **`RN-GLO-001` (Inmutabilidad de Identificadores):** Los identificadores de ItemPlan, PTR/PO, Grafo y PEP 2 son inmutables durante todo el ciclo de vida de la auditoría y asignación de VR.
* **`RN-GLO-002` (Control de Acceso y Segregación SoD):** Acceso restringido exclusivamente a usuarios autenticados con Permiso DB `11` y roles autorizados de Integratel (TDP). Bloqueo perimetral a empresas colaboradoras (`SOD-FIJ-001`).
* **`RN-FIJ-005` (Verificación Presupuestal para Vales de Reserva):** Toda asignación de VR exige la existencia de una PEP 2 con disponibilidad y un Grafo técnico válido asignado previamente.
* **`RN-FIJ-023` (Formato y Longitud del Vale de Reserva):** El código de Vale de Reserva debe estar constituido **obligatoriamente por una cadena de exactamente 7 dígitos numéricos** (expresión regular `^[0-9]{7}$`).
* **`RN-FIJ-024` (Integración Automática de Orden de Servicio a SIOM):** Toda PO de materiales aprobada orquesta el despacho de la Orden de Servicio hacia la plataforma SIOM para visibilidad de los técnicos en campo.
* **`RN-FIJ-025` (Trazabilidad y Auditoría de Movimientos VR):** Cada aprobación persiste un registro inmutable en `log_planobra_po` con traza del usuario o robot, hora oficial y actualización de estado en `planobra` a `EN OBRA (4)`.
* **`RN-FIJ-037` (Determinación de Almacén de Despacho):** El almacén físico/lógico del material se resuelve de manera determinística consultando el [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md) bajo el centro fijo `PR02` cruzado con la Jefatura territorial y la EE.CC.

---

### 8.2 Catálogo Oficial de Mensajes de Interfaz (SSOT)

| Código Mensaje | Tipo | Texto Literal en Interfaz | Condición de Disparo |
|:---:|:---:|:---|:---|
| **`MSG-FIJ-602`** | Advertencia | `"El vale de reserva debe tener 7 dígitos."` | El usuario ingresa un código con longitud menor o mayor a 7 dígitos o caracteres no numéricos. |
| **`MSG-FIJ-611`** | Error | `"El vale de Reserva ya se encuentra registrado."` | El código de VR ingresado ya existe previamente en `planobra_po` o `web_unificada_det`. |
| **`MSG-FIJ-612`** | Error | `"Su sesión ha caducado, actualizar la página"` | Expiración del token JWT de sesión durante la operación. |
| **`MSG-FIJ-615`** | Error | `"No se puede generar OS SIOM, la EECC no pertenece al mdf asignado."` | Quiebre de asignación territorial entre la EE.CC. y el nodo central en SIOM. |
| **`MSG-FIJ-617`** | Seguridad | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación."` | Intento de acceso sin Permiso DB `11` o por parte de una contrata. |
| **`MSG-FIJ-618`** | Éxito | `"Operación exitosa: Vale de Reserva asignado y PO aprobada correctamente."` | Confirmación transaccional exitosa y cierre limpio en el modelo TO BE. |

---

## 9. Criterios de Aceptación para Historias de Usuario (INVEST - Formato Gherkin)

### Escenario 1: Filtrado de Órdenes Bajo la Triple Condición de Visibilidad
```gherkin
@visibilidad @triple_condicion
Escenario: Listado exclusivo de órdenes CAPEX con PEP 2, Grafo y estado Pre-aprobado
  Dado que el Gestor de Integratel (TDP) se autentica con Permiso DB 11 en la bandeja "/liqui"
  Cuando el sistema ejecuta la consulta de órdenes de trabajo para renderizar la grilla
  Entonces el dataset despliega únicamente las POs que cumplen simultáneamente:
    | Condicion | Regla de Negocio |
    | PEP 2 | Cuenta con Elemento PEP asignado (distinto a 'SIN CONFIGURACIÓN') |
    | Grafo | Cuenta con código de Grafo técnico SAP asociado |
    | Estado | Se encuentra en estado operativo 'Pre-aprobado' ('Pre') |
  Y excluye cualquier orden que carezca de alguno de estos tres atributos.
```

### Escenario 2: Asignación Exitosa de Vale de Reserva con Cierre Limpio (TO BE)
```gherkin
@aprobacion @asignacion_vr @cierre_limpio_tobe
Escenario: Captura de VR de 7 dígitos, confirmación y cierre automático de ventana modal
  Dado que el Gestor TDP localiza una PO en estado "Pre" en la grilla "/liqui"
  Cuando hace clic en el botón superior de la columna ACCIÓN
  Y se despliega la modal "Ingrese vale de reserva"
  Y digita un código numérico conforme de 7 dígitos como "0101013" y presiona "CONTINUAR"
  Entonces el sistema despliega el pop-up corregido "¿Está seguro de asignar el vale de reserva?"
  Cuando el gestor pulsa "Si, Asignar VR"
  Entonces el sistema procesa la transacción atómica
  Y actualiza la PO a estado "Aprobado" y el ItemPlan a "En Obra"
  Y despacha la Orden de Servicio a la API SIOM
  Y registra el movimiento en "log_planobra_po"
  Y emite el mensaje Toast de éxito "MSG-FIJ-618"
  Y cierra automáticamente y de forma definitiva la ventana modal sin reabrir formularios previos
  Y remueve reactivamente la fila de la grilla sin recargar la página.
```

### Escenario 3: Bloqueo de Aprobación por Máscara Inválida o Código Duplicado
```gherkin
@excepcion @validacion_vr @duplicidad
Escenario: Restricción de avance por código incompleto o previamente registrado
  Dado que el operador se encuentra en el modal "Ingrese vale de reserva"
  Cuando ingresa un código de 5 dígitos "12345" y presiona "CONTINUAR"
  Entonces el sistema bloquea el paso emitiendo la advertencia "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
  Cuando el operador ingresa un código de 7 dígitos "7654321" pero que ya existe en base de datos
  Y confirma la asignación en el diálogo secundario
  Entonces el backend revierte la transacción emitiendo "MSG-FIJ-611": "El vale de Reserva ya se encuentra registrado."
  Y mantiene la modal abierta para la rectificación del dato.
```

### Escenario 4: Descarga del Layout Logístico de Materiales para SAP (Columnas A a P)
```gherkin
@auditoria @exportacion_excel_sap
Escenario: Descarga del archivo Excel con layout logístico exacto de 16 columnas
  Dado que el Gestor TDP localiza una orden en la grilla "/liqui"
  Cuando hace clic en el botón inferior de la columna ACCIÓN
  Entonces el sistema consulta los materiales asociados y resuelve el almacén según el Catálogo Maestro
  Y genera y descarga un archivo en formato Excel (".xlsx")
  Y el archivo contiene exactamente la estructura de 16 columnas desde la A hasta la P:
    | Columna | Campo | Valor / Formato |
    | A | MATERIAL | Código numérico SAP del material |
    | B | CENTRO | Valor fijo 'PR02' |
    | C | CTD | Cantidad de unidades requeridas |
    | D, E | (Vacías) | En blanco para compatibilidad SAP |
    | F | T | Tipo de movimiento 'L' |
    | G | R | Indicador en blanco |
    | H | ALMACEN | Código de almacén (ej. BM11) |
    | I, J, K | (Vacías) | En blanco para compatibilidad SAP |
    | L | FECHA | Fecha de reporte en formato DD.MM.AAAA |
    | M | (Vacía) | En blanco para compatibilidad SAP |
    | N | OBSERV | Observaciones en blanco |
    | O | (Vacía) | En blanco para compatibilidad SAP |
    | P | CODIGO PO | Identificador correlativo de la PO |
```

### Escenario 5: Coexistencia con Robot RPA y Diagnóstico en Grilla
```gherkin
@rpa @automatizacion_batch
Escenario: Registro y visibilidad de logs de procesamiento desatendido por el robot
  Dado que el robot RPA procesa un lote de órdenes en la bandeja "/liqui"
  Cuando el bot atiende o quiebra la asignación de una orden
  Entonces el sistema actualiza en la base de datos la fecha de ejecución y el mensaje de resultado
  Y cuando el Gestor TDP consulta la grilla interactiva
  Entonces visualiza en la columna "F. ENVÍO ROBOT" la fecha/hora exacta del procesamiento
  Y en la columna "ÚLTIMO MENSAJE ROBOT" la traza detallada del robot permitiendo auditar la operación.
```

### Escenario 6: Segregación SoD para Empresas Colaboradoras (EE.CC.)
```gherkin
@seguridad @sod @bloqueo_eecc
Escenario: Bloqueo de acceso perimetral a contratas colaboradoras
  Dado que un usuario autenticado con perfil "Jefe de Obra EECC" intenta navegar a "/liqui"
  O emite una petición directa a la API "/api/v1/fija/capex/ordenes"
  Entonces el API Gateway intercepta la solicitud
  Y verifica la ausencia del Permiso DB 11 y el scope "fija:capex:approve"
  Y rechaza el acceso emitiendo HTTP 403 Forbidden y la alerta "MSG-FIJ-617"
  Y redirige al usuario a su consola autorizada sin revelar información operativa.
```

---

## 10. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|:---:|:---:|:---:|---|
| **1.0.0** | 2026-11-05 | Equipo de Arquitectura | Borrador inicial del flujo heredado sobre ruta `/liqui`. |
| **2.0.0** | 2026-11-16 | Equipo de Arquitectura & Antigravity | Reestructuración integral y normalización a estándar oficial TO BE: (1) Delimitación exclusiva del rol Gestor de Integratel (TDP) y formalización de la coexistencia operativa con el Robot RPA; (2) Definición formal de la triple condición simultánea de visibilidad (PEP 2, Grafo y estado Pre-aprobado); (3) Depuración funcional de filtros obsoletos en el TO BE (eliminación de 'Con Item Plan', 'Estado' y 'Área'); (4) Especificación completa de la grilla de 25 columnas, controles de tabla y retiro de 'Valor MO'; (5) Especificación del layout exacto de descarga de materiales de 16 columnas (A a P) para SAP con Centro fijo PR02 y almacén del Catálogo Maestro; (6) Corrección terminológica Poka-Yoke en modal de confirmación sustituyendo 'grafo' por 'vale de reserva'; (7) Corrección de cierre limpio en TO BE con mensaje definitivo y remoción reactiva sin reabrir modales; (8) Incorporación de diagramas Mermaid nativos (Flowchart y Sequence) y matriz de perfiles DB 11. |
