---
flow_id: "FL-FIJ-RT-LIQUIOPEX"
name: "Flujo Oficial de Proceso: Bandeja de Aprobación OPEX (liquiOpex)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-207"
    - "HU-FIJ-208"
    - "HU-FIJ-209"
    - "HU-FIJ-210"
  antecessor_stories:
    - "HU-USR-001"
  successor_stories: []
legacy_trace:
  route: "liquiOpex"
  permission_db_id: 296
  parent_permission_id: 229
  controller: "controllers/cf_gestion_vr/C_gestion_vr.php"
  method: "liquiOpex"
  legacy_controller: "controllers/cf_liquidacion/C_liquidacion_opex.php"
  primary_view: "views/vf_gestion_vr/v_bandeja_aprobacion_opex.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-023"
  - "RN-FIJ-025"
---

# Flujo Oficial de Proceso: Bandeja de Aprobación OPEX (`liquiOpex`)

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUIOPEX`  
> **Propósito Operativo:** Consola de auditoría técnica y financiera para la revisión de materiales y aprobación formal de órdenes de trabajo (PTR/PO) en proyectos de financiamiento OPEX, mediante la asignación obligatoria de un Vale de Reserva (VR) de 7 dígitos numéricos, habilitando la transición atómica del ItemPlan a ejecución en campo ("En Obra").  
> **Ruta Canónica de Entrada:** `liquiOpex` (Permiso DB: `296` - Bandeja Aprobación OPEX, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  
> **Glosarios y Reglas Relacionadas:** [Glosario Dominio Fija](../../../../../01_glosario/dominios/fija.md) | [Reglas de Negocio Fija](../../../../../01_glosario/reglas_negocio/fija.md) | [Glosario Usuarios y Roles](../../../../../01_glosario/dominios/usuarios.md) | [Catálogo Maestro SSOT de Perfiles y Permisos](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md) | [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md)

---

## 1. Identificación, Gobernanza RACI y Matriz de Perfiles (SoD)

### 1.1 Actor Responsable Principal del Módulo
La operación de la **Bandeja de Aprobación OPEX (`liquiOpex`)** está gobernada por el **Gestor de Integratel (TDP)** como actor de negocio responsable de auditar los materiales cargados en las PTR/PO de proyectos OPEX, asignar el Vale de Reserva (VR) de 7 dígitos y ejecutar la aprobación formal de la solicitud para transicionar la obra al estado "En Obra".

### 1.2 Matriz Oficial de Perfiles Activos con Acceso a liquiOpex (Permiso DB 296 - SSOT)
Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 296` (`Bandeja Aprob (OPEX)` / ruta `liquiOpex`) está habilitado estrictamente para los siguientes **7 perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol en el Proceso | Alcance Operativo en `liquiOpex` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | **A / R (Operador Principal)** | Gestor de Integratel (TDP). Acceso operativo completo a nivel de su jefatura territorial para auditar materiales, capturar VR de 7 dígitos y aprobar solicitudes. | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | **A / R (Gestor Territorial)** | Gestión territorial PEX. Auditoría y aprobación de órdenes de materiales en proyectos de planta externa a su cargo. | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | **A / R (Certificador PEX)** | Certificación técnica. Validación de metrados y auditoría de materiales en la descarga Excel previo a la aprobación definitiva. | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | **A / R (Operaciones HFC)** | Gestión de operaciones y mantenimiento de infraestructura coaxial y de fibra (HFC/FTTH). Aprobación y asignación de VR. | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | **S (Soporte Especializado)** | Soporte técnico de ingeniería zonal. Asistencia operativa, atención de quiebres y validación concurrente de órdenes complejas. | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit`, `fija:support:manage` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija y Móvil | **S (Soporte Despliegue)** | Soporte transversal de despliegue. Intervención en órdenes con quiebre de asignación o contingencias operativas. | `fija:opex:approve`, `fija:vr:assign`, `fija:support:manage` |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | **S (Super-Usuario Operativo)** | Soporte TI central nivel 2. Acceso para reprocesamiento de tramas, resolución de inconsistencias y contingencias técnicas. | `fija:admin:soporte`, `fija:opex:approve`, `fija:vr:assign` |

### 1.3 Matriz de Segregación de Funciones (SoD) y Perfiles Excluidos
El diseño de seguridad del módulo `liquiOpex` aplica estrictamente las políticas de Segregación de Funciones (Separation of Duties - SoD) definidas en el Catálogo Maestro:

| Perfil / Actor Excluido | Perfiles Técnicos Representativos | Estado en Módulo | Justificación SoD y Regla de Seguridad |
|:---|---|:---:|---|
| **Empresas Colaboradoras (EECC)** | `TERRITORIO_INGENIERIA_CONTRATAS` (`127`), `DESPLIEGUE_REDES_CONTRATAS` (`136`), `DESPLIEGUE_MOVIL_CONTRATAS` (`109`), `DESPLIEGUE_ENERGIA_CONTRATAS` (`107`), Jefaturas EECC. | **DENEGADO (Bloqueo SoD)** | `SOD-FIJ-001`: La contrata es la ejecutora de los trabajos; tiene prohibido auditarse a sí misma, auto-asignarse Vales de Reserva o auto-aprobar órdenes de materiales. |
| **Auditoría de Seguridad y SoD** | `SEGOPE_SOD_ANALISTA` (`161`), `AUDITORIA_CONSULTOR` (`147`). | **SOLO LECTURA DE LOGS** | `SOD-FIJ-005`: Los analistas SoD no participan en la aprobación operativa para preservar la imparcialidad en la auditoría de accesos. |
| **Control Presupuestal / FinOps** | `PLANESTRATEGICA_CONTROLADOR` (`112`). | **CONSULTA / FINOPS** | Monitoreo del saldo presupuestal en `cuenta_opex_pex` sin intervención en la aprobación individual de PTRs en esta bandeja. |
| **Perfiles Legados Deprecados** | `ADMINISTRADOR` (`4`), `CAP` (`45`), `GESTOR VIP` (`10`), `EECC` (`5`), etc. | **BLOQUEADO (Inactivo)** | Prohibición absoluta de acceso para perfiles legados desactivados, mitigando riesgos de sobre-privilegio. |

### 1.4 Matriz RACI Detallada por Operación del Módulo liquiOpex
| Operación Funcional del Módulo `liquiOpex` | Gestor Integratel TDP (`145`, `124`, `150`, `151`) | Soporte Zonal / Despliegue (`126`, `106`) | Soporte TI Central (`149`) | Empresa Colaboradora (EECC) | Control Presupuestal (GETEC) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Carga y Visualización de la Grilla (14 Columnas)** | **A / R** | **R** | **R** | - | I |
| **2. Búsqueda y Filtrado Reactivo en Tiempo Real** | **A / R** | **R** | **R** | - | - |
| **3. Acción 1: Auditoría y Descarga Excel de Materiales (.xlsx)** | **A / R** | **R** | **R** | - | I |
| **4. Acción 2 - Paso 1: Apertura de Modal e Ingreso de VR (7 dígitos)** | **A / R** | **R** | **R** | - | - |
| **5. Acción 2 - Paso 2: Confirmación TO BE ("vale de reserva")** | **A / R** | **R** | **R** | - | - |
| **6. Acción 2 - Paso 3: Aprobación Atómica (PO a Aprobado, Itemplan a En Obra)** | **A / R** | **R** (Asistencia) | **R** (Contingencia) | - | C (Débito Cuenta) |
| **7. Trazabilidad Transaccional en `log_planobra_po`** | I | I | I | - | I |

### 1.5 Mapeo RBAC y Scopes JWT Target (Spring Boot 3)
| Perfil Técnico Oficial | Rol en Gobernanza | Permiso DB Legacy | Scopes JWT Target | Nivel de Privilegio |
|---|:---:|:---:|---|:---:|
| `TERRITORIO_INGENIERIA_GESTOR` (`145`) | **Responsable / Aprobador (R / A)** | `ID: 296` (Padre `229`) | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` | Tier 1 (Gestor Especialidad) |
| `TERRITORIO_PEX_GESTOR` (`124`) | **Responsable / Aprobador (R / A)** | `ID: 296` (Padre `229`) | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` | Tier 1 (Gestor Especialidad) |
| `TERRITORIO_PEX_CERTIFICADOR` (`150`) | **Responsable / Aprobador (R / A)** | `ID: 296` (Padre `229`) | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` | Tier 2 (Certificación) |
| `TERRITORIO_PEX_HFC_OPERACIONES` (`151`) | **Responsable / Aprobador (R / A)** | `ID: 296` (Padre `229`) | `fija:opex:approve`, `fija:vr:assign`, `fija:materiales:audit` | Tier 1 (Gestor Operaciones) |
| `TERRITORIO_INGENIERIA_SOPORTE` (`126`) | **Soporte Zonal (S)** | `ID: 296` (Padre `229`) | `fija:opex:approve`, `fija:vr:assign`, `fija:support:manage` | Tier 6 (Soporte Especializado) |
| `DESPLIEGUE_SOPORTE` (`106`) | **Soporte Despliegue (S)** | `ID: 296` (Padre `229`) | `fija:opex:approve`, `fija:vr:assign`, `fija:support:manage` | Tier 6 (Soporte Despliegue) |
| `TI_SOPORTE` (`149`) | **Soporte TI Central (S)** | `ID: 296` (Padre `229`) | `fija:admin:soporte`, `fija:opex:approve`, `fija:vr:assign` | Tier 6 (Super-Usuario Operativo) |
| `PLANESTRATEGICA_CONTROLADOR` (`112`) | **Consultor FinOps (C)** | `ID: 97` | `fija:presupuesto:read`, `fija:cuenta_opex:read` | Tier 5 (Control Estratégico) |
| `SEGOPE_SOD_ANALISTA` (`161`) | **Auditor SoD (I)** | `ID: 296` (Auditoría) | `fija:security:sod`, `fija:system:audit` | Tier 6 (Auditoría de Accesos) |
| `TERRITORIO_INGENIERIA_CONTRATAS` (`127`) | **Excluido (-)** | Sin Permiso en Módulo | `fija:eecc:operador` | Tier 0 (Bloqueo Total SoD) |

---

## 2. Objetivo Operativo y Condiciones de Entrada al Módulo

### 2.1 Objetivo del Módulo
Auditar la carga y dimensionamiento de materiales de las órdenes de trabajo (PTR/PO) pertenecientes a proyectos con financiamiento operativo (OPEX) y ejecutar su aprobación formal mediante la asignación validada de un Vale de Reserva (VR), habilitando el pase de la obra al estado "En Obra" para el inicio inmediato de las labores de campo.

### 2.2 Condición de Entrada e Ingesta de Registros
La bandeja procesa y lista exclusivamente aquellos registros que satisfagan de manera copulativa los siguientes criterios de consulta en base de datos:

1. **Estado de la Orden de Trabajo (PTR / PO):** La orden debe encontrarse obligatoriamente en estado operativo **"Pre-aprobado"** (`estado_po = 2`) como condición indispensable de entrada a la bandeja (NO confundir con el estado del ItemPlan).
2. **Estado del ItemPlan Asociado:** El ItemPlan matriz debe pertenecer a un proyecto/subproyecto tipificado como OPEX y encontrarse en **cualquier estado operativo que no sea posterior a `"En Obra"`** (ej. `"Pre Registro"`, `"Diseño"`, `"En Licencia"`, `"En Aprobación"`, `"En Obra"`). **El estado `"En Aprobación"` NO es obligatorio para el ItemPlan**; el límite natural ocurre al pasar el ItemPlan a **`"Pre-Liquidado"`** (o posterior), donde el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
3. **Tipología de Área:** Aplica a órdenes de materiales (`flg_tipo_area = 1` / `MAT`) vinculadas a la ejecución de infraestructura de red fija.

### 2.3 Matriz de Hallazgos y Directivas de Normalización (AS IS vs TO BE)
A partir de la auditoría funcional en entornos de prueba reales, se establecen las siguientes directivas de normalización entre el modelo heredado y la arquitectura objetivo:

| Elemento / Control | Comportamiento AS IS (Heredado / Desalineado) | Especificación TO BE (Estándar Oficial) | Impacto y Justificación |
|---|---|---|---|
| **Formato del Vale de Reserva (VR)** | Validaciones dispersas en scripts cliente; riesgo de aceptar longitudes variables o texto alfanumérico. | Validación estricta de **exactamente 7 dígitos numéricos** (`^[0-9]{7}$`) tanto en frontend reactivo como en bean validation backend. | Cumplimiento estricto del estándar SAP y la regla de negocio `RN-FIJ-023`. |
| **Etiqueta en Diálogo de Confirmación** | Muestra erróneamente la palabra **"grafo"**: *"¿Está seguro de asignar al grafo?"* y botón *"Si, Asignar Grafo"*. | Corrección integral de etiqueta a **"vale de reserva"**: *"¿Está seguro de asignar el vale de reserva?"* y botón *"Si, Asignar VR"*. | Poka-Yoke terminológico: en proyectos OPEX se gestiona Vale de Reserva de materiales y no grafos de inversión CAPEX. |
| **Cabecera de Primera Columna de Grilla** | En el sistema AS IS la cabecera se mostraba vacía (sin texto o rótulo identificador). | En el modelo TO BE la columna se titula formalmente como **"ACCIÓN"**, alojando los dos botones operativos: aprobación (ingreso de VR) y descarga de evidencias de materiales en Excel. | Mejora de usabilidad, accesibilidad y estandarización de interfaz de usuario. |
| **Centro Logístico por Defecto en Materiales** | Asignación implícita en scripts de exportación. | Parámetro formalizado y constante con el valor fijo **`PR02`** en la extracción de materiales. | Estandarización de aprovisionamiento logístico para contratas de red fija. |
| **Transición de Estado del ItemPlan** | Disparada mediante lógica acoplada en base de datos. | Si el ItemPlan se encuentra en un estado previo a **"En Obra"** (no es obligatorio que sea **"En Aprobación"**), transiciona atómicamente a **"En Obra"** con auditoría en `log_planobra_po`; si ya se encuentra en **"En Obra"**, permanece en dicho estado. | Habilitación formal de cuadrillas en campo sin exigir un estado previo único de ItemPlan. |

---

## 3. Controles Superiores y Estructura de la Grilla Principal (`liquiOpex`)

### 3.1 Controles Superiores de la Consola
En la cabecera superior de la bandeja se ubican los siguientes controles utilitarios interactivos:

* **Buscador Rápido en Tiempo Real (`txtBuscarRegistros`):**
  * Etiqueta / Placeholder: `"Buscar registros..."`.
  * Comportamiento: Filtro reactivo en memoria que evalúa en tiempo real cada coincidencia sobre las 14 columnas de la grilla conforme el operador digita.
* **Selector de Paginación Configurable:**
  * Valor por Defecto: **`15 Registros`**.
  * Opciones Desplegables Disponibles: `15`, `30`, `45` y `Todo` (renderizado completo sin paginación).
* **Botones Utilitarios de Cabecera:**
  * **Imprimir (`btnPrint`):** Genera la vista optimizada para impresión en formato de documento tabular.
  * **Pantalla Completa (`btnFullScreen`):** Maximiza el área de trabajo ocultando menús superiores y laterales.
  * **Exportación Excel (`btnExportExcel`):** Descarga inmediata en formato `.xlsx` del listado completo de registros resultantes del filtro activo en la grilla.
  * **Exportación CSV (`btnExportCsv`):** Descarga del listado estructurado en archivo de texto plano separado por comas (`.csv`).

### 3.2 Estructura de Columnas de la Tabla Principal
La grilla principal presenta exactamente las siguientes **14 columnas informativas y transaccionales**:

| N° | Columna Oficial | Tipo de Dato | Origen / Campo Técnico | Descripción Funcional y Regla Operativa |
|:---:|---|---|---|---|
| **1** | **ACCIÓN** | Interactiva / Botones | Componente UI Dual | Contiene dos botones operativos interactivos por registro: (1) Botón Superior para Aprobación y Asignación de VR (abre modal de captura), y (2) Botón Inferior para Descarga de Evidencia de Materiales (descarga archivo Excel). En el AS IS la cabecera se mostraba vacía; en el TO BE se titula formalmente como "ACCIÓN". |
| **2** | **PROYECTO** | Alfanumérico | `proyectoDesc` | Denominación del proyecto macro (ej. `HFC`, `SISGOS`, `DESPLIEGUE FTTH 2026`). |
| **3** | **SUB PROYECTO** | Alfanumérico | `subProyectoDesc` | Nombre del subproyecto técnico específico de despliegue o mantenimiento. |
| **4** | **ITEMPLAN** | Alfanumérico (13 car.) | `itemplan` | Código identificador unívoco de la obra en el sistema. |
| **5** | **PTR** | Alfanumérico | `codigo_po` / `ptr` | Código correlativo de la Petición de Trabajo / Orden de Trabajo (PO). |
| **6** | **COSTO TOTAL** | Numérico Decimal | `costo_total` | Importe económico total acumulado de la orden (expresado en Soles S/.). |
| **7** | **ESTADO PO** | Texto Estado | `estadoPoDesc` | Estado actual de la orden: estrictamente `"Pre-aprobado"` (`estado_po = 2`). |
| **8** | **ESTACIÓN** | Alfanumérico | `estacionDesc` | Tipología técnica o infraestructura intervenida (ej. `COAXIAL`, `FO / Fibra Óptica`, `FUENTE`). |
| **9** | **EECC** | Alfanumérico | `empresaColabDesc` | Razón social de la Empresa Colaboradora asignada a la obra (ej. `COBRA`, `TECHTRONIC`, `CONFICA`, `LARI`, `DOMINION`). |
| **10** | **FASE** | Numérico (4 car.) | `faseDesc` | Año operativo en curso en que se ejecuta la obra (ej. `2026`). |
| **11** | **SITUACIÓN** | Alfanumérico | `situacion` | Tipificación presupuestal y documental de la obra (ej. `CON PRESUPUESTO`, `SIN PRESUPUESTO`, `SIN ADJUNTO`). |
| **12** | **CECO** | Alfanumérico | `ceco` | Código de Centro de Costo presupuestal OPEX asociado a la obra. |
| **13** | **CUENTA** | Alfanumérico | `cuentaContable` | Cuenta contable financiera imputada para el gasto operativo OPEX. |
| **14** | **ÁREA FUNCIONAL** | Alfanumérico | `areaFuncional` | Código de área funcional presupuestal OPEX asignado en la bolsa de gasto. |

---

## 4. Acción 1: Descarga y Auditoría de Materiales (Botón Evidencias PO)

### 4.1 Mecánica Operativa y Disparo
1. El Gestor de Integratel (TDP) hace clic en el **botón inferior de la columna ACCIÓN** de la fila correspondiente.
2. El sistema captura de manera contextual los identificadores del registro (`itemplan`, `codigo_po`, `idEmpresaColab`).
3. El frontend emite una solicitud asíncrona hacia el servicio de exportación de materiales.
4. El servidor genera en tiempo de ejecución y descarga automáticamente en el navegador un archivo de hoja de cálculo en formato Excel (`.xlsx`) sin necesidad de recargar la página.

### 4.2 Estructura del Reporte Descargado de Materiales
El archivo Excel descargado se estructura bajo la pestaña o libro **`"ValeDatos"`** y contiene una estructura tabular normalizada compuesta por **12 campos de detalle**:

| N° | Columna del Reporte Excel | Tipo de Dato | Valor / Regla de Formato | Descripción de Negocio |
|:---:|---|---|---|---|
| **1** | **ITEMPLAN** | Alfanumérico | 13 caracteres | Código identificador del ItemPlan auditado (ej. `26-1351322590`). |
| **2** | **ESTADOPLAN** | Texto | Valor vigente (ej. `En Obra`, `En Aprobación`) | Estado operativo actual en que se encuentra el expediente de obra. |
| **3** | **CODIGO PO** | Alfanumérico | Código correlativo | Identificador unívoco de la PTR / PO de materiales (ej. `2026-030300015`). |
| **4** | **ESTADO PO** | Texto | `Pre-aprobado` | Estado operativo de la orden previo a la asignación de VR (estrictamente Pre-aprobado). |
| **5** | **CODIGO MATERIAL** | Alfanumérico | Código SAP maestro | Código de catálogo homologado de material en SAP ERP (ej. `10407900138`). |
| **6** | **MATERIAL** | Alfanumérico | Texto descriptivo | Descripción técnica normalizada del material (ej. `CABLE F.OPT.MONOMODO KP 32 FIBRAS NOMCT`). |
| **7** | **EECC** | Alfanumérico | Razón social | Empresa Colaboradora responsable asignada a la orden (ej. `TECHTRONIC`). |
| **8** | **CENTRO** | Alfanumérico | Valor fijo: **`PR02`** | Centro logístico de aprovisionamiento asociado al almacén de red fija. |
| **9** | **ALMACEN** | Alfanumérico | Código de 4 caracteres | Almacén asignado determinísticamente según el [Catálogo Maestro de Almacenes](../../../../../01_glosario/insumos/fija/fija_catalogo_almacenes.md) cruzando Jefatura y EE.CC. bajo el Centro logístico `PR02` (ej. `BF12`). |
| **10** | **COSTO MAT** | Numérico Decimal | Formato moneda (S/.) | Precio unitario oficial vigente asignado al material en el catálogo (ej. `1,76`). |
| **11** | **CANT. INGRESADA** | Numérico Entero/Decimal | Cantidad solicitada | Unidades físicas solicitadas y cargadas en la orden de trabajo (ej. `700`). |
| **12** | **TOTAL** | Numérico Calculado | Formato moneda (S/.) | Importe formulado: $\text{TOTAL} = \text{COSTO MAT} \times \text{CANT. INGRESADA}$ (ej. `1232`). |

---

## 5. Acción 2: Flujo Operativo de Aprobación y Asignación de Vale de Reserva (VR)

El proceso de aprobación transaccional y asignación del Vale de Reserva se ejecuta a través de tres pasos operativos estrictamente secuenciales:

```
[Grilla liquiOpex] 
        │
        ▼ (Clic en Botón Superior ACCIÓN)
┌────────────────────────────────────────────────────────┐
│ PASO 1: Modal "Ingrese vale de reserva"                 │
│ • Input obligatorio con máscara de 7 dígitos numéricos │
│ • Placeholder: "ejm: 0000000"                          │
│ • Botones: [CONTINUAR] y [CANCELAR]                    │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Validación exitosa 7 dígitos + Clic en CONTINUAR)
┌────────────────────────────────────────────────────────┐
│ PASO 2: Modal de Confirmación (Corrección TO BE)       │
│ • "¿Está seguro de asignar el vale de reserva?"       │
│ • Botón Confirmación: "Si, Asignar VR" (AS-IS: Grafo)  │
│ • Botón Cancelación: "Cancelar"                        │
└────────────────────────────────────────────────────────┘
        │
        ▼ (Clic en "Si, Asignar VR")
┌────────────────────────────────────────────────────────┐
│ PASO 3: Transición Atómica y Cierre                    │
│ 1. PTR / PO: "Pre-aprobado" -> "Aprobado" (+ VR 7d)    │
│ 2. ItemPlan OPEX (no posterior a En Obra) -> "En Obra" │
│ 3. Débito en cuenta OPEX + Auditoría log_planobra_po   │
│ 4. Mensaje Toast de éxito + Remoción de fila en grilla │
└────────────────────────────────────────────────────────┘
```

### 5.1 Paso 1: Apertura de Modal e Ingreso del Vale de Reserva (VR)
1. **Disparador:** El Gestor TDP hace clic en el **botón superior de la columna ACCIÓN** de la orden seleccionada.
2. **Despliegue de Interfaz:** Se abre la ventana modal con el título oficial: `"Ingrese vale de reserva"`.
3. **Controles del Modal:**
   * **Campo de Captura:** Input numérico con texto de ayuda / ejemplo en pantalla: `"ejm: 0000000"`.
   * **Regla de Validación de Formato (`RN-FIJ-023`):** El valor ingresado debe contener **estrictamente 7 dígitos numéricos** (expresión regular `^[0-9]{7}$`). El sistema impide el ingreso de caracteres alfabéticos, espacios o caracteres especiales.
   * **Botón "CONTINUAR":** Valida el cumplimiento de la máscara y habilita el paso siguiente. Si el campo está vacío o no cumple con exactamente 7 dígitos, el sistema bloquea el avance y despliega la notificación de advertencia correspondiente.
   * **Botón "CANCELAR":** Cierra la ventana modal, limpia los datos ingresados y retorna a la grilla sin alterar el estado del registro.

### 5.2 Paso 2: Diálogo Modal de Confirmación (Directiva de Corrección AS IS vs TO BE)
1. **Disparador:** El usuario presiona el botón `"CONTINUAR"` tras ingresar un código de VR válido.
2. **Despliegue del Diálogo:** Se muestra una alerta modal de seguridad y confirmación explícita.
3. **Corrección de Etiqueta (Poka-Yoke Terminológico):**
   * **Versión AS IS (Legacy Desalineado):** El modal mostraba de forma anacrónica la palabra "grafo" (*"¿Está seguro de asignar al grafo?"* y botón *"Si, Asignar Grafo"*).
   * **Versión TO BE (Estándar Oficial):** La interfaz muestra el texto corregido de forma inequívoca:
     * Mensaje: **"¿Está seguro de asignar el vale de reserva?"**.
     * Botón de Aceptación: **"Si, Asignar VR"**.
     * Botón de Rechazo: **"Cancelar"** (retorna al modal de captura para rectificación).

### 5.3 Paso 3: Transición Atómica de Estados, Débito y Cierre Transaccional
Al pulsar `"Si, Asignar VR"`, el backend ejecuta una transacción atómica bajo control transaccional estricto (ACID), materializando las siguientes operaciones:

1. **Mutación de Estado de la Orden (PTR / PO):**
   * La orden cambia formalmente de `"Pre-aprobado"` (`estado_po = 2`) al estado definitivo **`"Aprobado"`** (`estado_po = 3`).
   * Se almacena y persiste el código de Vale de Reserva de 7 dígitos en el campo `vale_reserva` de la orden de trabajo.
2. **Mutación de Estado del ItemPlan OPEX:**
   * Si el ItemPlan vinculado se encontraba en un estado previo a `"En Obra"` (ej. `"En Licencia"`, `"En Aprobación"`), transiciona al estado operativo **`"En Obra"`** (`idEstadoPlan = 4`); si ya se encontraba en **`"En Obra"`**, mantiene su estado vigente. Se valida únicamente que el ItemPlan **no se encuentre en un estado posterior a `"En Obra"`** (ej. `"Pre-Liquidado"` o posterior).
3. **Débito Presupuestal OPEX:**
   * Se debita el importe de `costo_total` de la orden sobre el saldo disponible de la bolsa presupuestal `cuenta_opex_pex`.
4. **Registro Inmutable de Auditoría:**
   * Se inserta un registro histórico en la tabla de bitácora `log_planobra_po`, documentando: identificador de orden, fecha y hora exacta, usuario Gestor TDP autenticado, controlador de origen (`'BANDEJA APROB OPEX'`), código de VR de 7 dígitos y transición de estado.
5. **Cierre en Interfaz de Usuario:**
   * Se presenta el mensaje de confirmación de operación exitosa (`MSG-FIJ-600`: `"Operación exitosa: Vale de Reserva asignado y obra en estado En Obra."`).
   * Se cierran automáticamente las ventanas modales abiertas.
   * La grilla principal se actualiza dinámicamente, retirando la fila procesada de la vista activa para evitar duplicidad operativa.

---

## 6. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_carga ["1. Carga y Filtros en Tiempo Real (liquiOpex)"]
        A(["🟢 Inicio: Carga de Bandeja liquiOpex"]) --> chk_auth{"¿Usuario es Gestor TDP con Permiso DB 296?"}
        chk_auth -- "No" --> err_sod["🔴 Bloqueo SoD: Acceso Denegado (EECC o Perfil no Autorizado)"]
        chk_auth -- "Sí" --> load_records["Cargar registros: PO estrictamente en 'Pre-aprobado' e ItemPlan en estado no posterior a 'En Obra'"]
        load_records --> render_grid["Renderizar Grilla de 14 Columnas con Controles Superiores"]
        render_grid --> usr_search["🔍 Uso de Buscador Rápido / Paginador (15, 30, 45, Todo) / Exportar"]
        usr_search --> render_grid
    end

    subgraph sub_materiales ["2. Acción 1: Auditoría y Descarga de Materiales"]
        render_grid --> click_down["📄 Clic en Botón Inferior de ACCIÓN (Descarga Materiales)"]
        click_down --> req_excel["Solicitar exportación de materiales a backend"]
        req_excel --> gen_excel["Construir reporte con 12 columnas y Centro PR02"]
        gen_excel --> download_xlsx["📥 Descarga automática de archivo Excel (.xlsx)"]
        download_xlsx --> render_grid
    end

    subgraph sub_vr_step1 ["3. Acción 2 - Paso 1: Ingreso de Vale de Reserva"]
        render_grid --> click_aprob["✏️ Clic en Botón Superior de ACCIÓN (Aprobación)"]
        click_aprob --> open_modal_vr["Abrir modal 'Ingrese vale de reserva'"]
        open_modal_vr --> input_vr["Digitar código VR (Placeholder: 'ejm: 0000000')"]
        input_vr --> click_cont["Pulsar botón CONTINUAR"]
        click_cont --> val_7d{"¿Cumple exactamente 7 dígitos numéricos?"}
        val_7d -- "No" --> alert_vr["⚠️ Notificación: 'El vale de reserva debe tener 7 dígitos.'"]
        alert_vr --> open_modal_vr
    end

    subgraph sub_vr_step2 ["4. Acción 2 - Paso 2: Confirmación TO BE"]
        val_7d -- "Sí" --> open_modal_conf["Desplegar modal de confirmación corregido (TO BE)"]
        open_modal_conf --> prompt_conf{"¿Está seguro de asignar el vale de reserva?"}
        prompt_conf -- "Cancelar" --> open_modal_vr
    end

    subgraph sub_transicion ["5. Acción 2 - Paso 3: Transición Atómica y Cierre"]
        prompt_conf -- "Si, Asignar VR" --> start_tx["💾 Iniciar Transacción ACID en Base de Datos"]
        start_tx --> upd_po["Actualizar PTR/PO: estado = 'Aprobado' y persistir VR de 7 dígitos"]
        upd_po --> upd_plan["Actualizar ItemPlan: estado = 'En Obra'"]
        upd_plan --> debit_opex["Debitar monto de PTR en cuenta_opex_pex"]
        debit_opex --> log_audit["Registrar bitácora en log_planobra_po"]
        log_audit --> commit_tx["✅ Confirmar Transacción (Commit)"]
        commit_tx --> toast_ok["Mostrar Toast: Operación exitosa"]
        toast_ok --> refresh_grid["Actualizar grilla y remover fila procesada"]
    end

    refresh_grid --> fin_ok(["🔴 Fin: PTR Aprobada e ItemPlan En Obra"])
    err_sod --> fin_error(["🔴 Fin: Acceso Bloqueado"])
```

### 6.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Consola Web (/liquiOpex)
    participant Gateway as API Gateway / Security
    participant Backend as Backend Spring Boot 3
    participant DB as Aurora PostgreSQL

    Note over Gestor,DB: Fase 1: Carga y Consulta de la Bandeja OPEX
    Gestor->>UI: 1. Ingresa a la Bandeja de Aprobación OPEX
    UI->>Gateway: 2. GET /api/v1/opex/aprobaciones/pendientes (JWT Token)
    Gateway->>Gateway: 3. Validar Rol Gestor TDP y Scope fija:opex:approve
    Gateway->>Backend: 4. Reenviar petición autorizada
    Backend->>DB: 5. SELECT órdenes (estado_po = 2 AND estado ItemPlan no posterior a EN OBRA)
    DB-->>Backend: 6. Retorna conjunto de órdenes OPEX con presupuesto
    Backend-->>UI: 7. Retorna JSON con 14 atributos por registro
    UI-->>Gestor: 8. Renderiza Grilla de 14 columnas y controles superiores

    opt Acción 1: Auditoría y Descarga de Materiales
        Gestor->>UI: 9. Clic en botón inferior ACCIÓN (Descarga)
        UI->>Backend: 10. GET /api/v1/opex/po/{codigoPo}/materiales/exportar
        Backend->>DB: 11. Consultar materiales con Centro logístico PR02
        DB-->>Backend: 12. Retorna lista de materiales y costos formulados
        Backend-->>UI: 13. Retorna stream binario de archivo Excel (.xlsx)
        UI-->>Gestor: 14. Descarga automática del reporte con 12 columnas
    end

    Note over Gestor,DB: Acción 2: Aprobación y Asignación de Vale de Reserva (VR)
    Gestor->>UI: 15. Clic en botón superior ACCIÓN (Aprobación)
    UI-->>Gestor: 16. Muestra modal "Ingrese vale de reserva"
    Gestor->>UI: 17. Digita VR de 7 dígitos y presiona "CONTINUAR"
    UI->>UI: 18. Validar máscara ^[0-9]{7}$
    UI-->>Gestor: 19. Muestra alerta confirmación TO BE: "¿Está seguro de asignar el vale de reserva?"
    Gestor->>UI: 20. Clic en "Si, Asignar VR"
    
    UI->>Backend: 21. POST /api/v1/opex/po/{codigoPo}/asignar-vr (Body: vr_codigo, itemplan)
    Backend->>DB: 22. Iniciar transacción segura (@Transactional)
    Backend->>DB: 23. UPDATE planobra_po SET estado_po = 3, vale_reserva = :vr WHERE codigo_po = :codigoPo
    Backend->>DB: 24. UPDATE planobra SET idEstadoPlan = 4 WHERE itemplan = :itemplan
    Backend->>DB: 25. UPDATE cuenta_opex_pex SET monto_real = monto_real - :costoTotal WHERE ceco = :ceco
    Backend->>DB: 26. INSERT INTO log_planobra_po (itemplan, codigo_po, accion, usuario, fecha) VALUES (...)
    Backend->>DB: 27. Commit de transacción
    DB-->>Backend: 28. Transacción exitosa confirmada
    Backend-->>UI: 29. Retorna HTTP 200 { status: "SUCCESS", message: "Operación exitosa" }
    UI-->>Gestor: 30. Cierra modales, muestra mensaje de éxito y retira registro de la grilla
```

---

### 6.3 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de la descomposición nuclear del flujo `FL-FIJ-RT-LIQUIOPEX`, se formalizan las siguientes **4 Historias de Usuario atómicas (INVEST)**, gestionadas en `04_borradores/` y catalogadas en `matriz_fija.csv`:

| ID Historia | Capacidad Operativa Atómica | Alcance y Responsabilidad Funcional | Tipo de Flujo | Estado |
|:---:|---|---|---|:---:|
| **`HU-FIJ-207`** | **Consulta y Filtrado Multicriterio en Bandeja OPEX** | Carga de la grilla principal de 14 columnas, buscador rápido en tiempo real (`txtBuscarRegistros`), selector de paginación (`cboPaginacion`: 15, 30, 45, Todo) y controles utilitarios de exportación e impresión. | Frontend / Operativo | `Draft` |
| **`HU-FIJ-208`** | **Descarga y Auditoría de Evidencias de Materiales en Excel** | Acción 1 sobre la fila: generación asíncrona y descarga de hoja de cálculo `.xlsx` con 12 columnas normalizadas, Centro logístico fijo `PR02` y cálculo formulado de costos totales para control previo de cantidades. | Frontend / Operativo | `Draft` |
| **`HU-FIJ-209`** | **Modal de Captura y Validación de Formato de Vale de Reserva** | Acción 2 (Pasos 1 y 2): despliegue de modal `mdlIngresoVR`, validación estricta de máscara de 7 dígitos numéricos (`^[0-9]{7}$`) con advertencia bloqueante y modal confirmatorio corregido TO BE (*"¿Está seguro de asignar el vale de reserva?"*). | Frontend / Operativo | `Draft` |
| **`HU-FIJ-210`** | **Aprobación Transaccional de PO OPEX, Débito y Pase a En Obra** | Acción 2 (Paso 3): transacción atómica ACID que conmuta la PTR a `"Aprobado"` con persistencia del VR de 7 dígitos, pasa el ItemPlan a `"En Obra"`, debita el saldo de `cuenta_opex_pex`, asienta la bitácora en `log_planobra_po` y remueve la fila de la grilla con feedback visual. | Frontend / Transaccional | `Draft` |

---

## 7. Matriz de Estados, Transiciones y Reglas de Negocio (SSOT)

### 7.1 Matriz de Transiciones de Estado
| Entidad | Estado Inicial | Evento / Acción Disparadora | Estado Final | Efecto de Negocio y Sistema |
|---|---|---|---|---|
| **Orden de Trabajo (`planobra_po`)** | `"Pre-aprobado"` (`2`) | Asignación confirmada de Vale de Reserva de 7 dígitos | **`"Aprobado"` (`3`)** | La orden queda formalmente autorizada y provista de su código VR para despacho de materiales. |
| **Expediente de Obra (`planobra`)** | Cualquier estado no posterior a `"En Obra"` (ej. `"En Licencia"`, `"En Aprobación"`, `"En Obra"`) | Aprobación de la orden de materiales OPEX | **`"En Obra"` (`4`)** (si estaba en estado previo; o se mantiene en `"En Obra"`) | El ItemPlan habilita o continúa la intervención física en campo. Nunca procede si el ItemPlan está en `"Pre-Liquidado"` o posterior. |
| **Cuenta Presupuestal (`cuenta_opex_pex`)** | Saldo disponible inicial | Deducción por costo acumulado de la orden | Saldo deducido | Se reserva y debita el presupuesto operativo vinculado a la combinación CECO / Cuenta / Área Funcional. |

### 7.2 Reglas de Negocio Aplicables (Catálogo Oficial)
* **`RN-GLO-001` (Inmutabilidad de Identificadores y Secuencia de Estados):** Los códigos correlativos de ItemPlan y PTR/PO son inmutables. La aprobación de la orden respeta la secuencia de estados de la PTR/PO (`Pre-aprobado` a `Aprobado`) y solo procede sobre ItemPlans cuyo estado no sea posterior a `"En Obra"`.
* **`RN-GLO-002` (Autenticación y Autorización RBAC / JWT):** Solo los usuarios con sesión activa, claim institucional TDP y permiso específico asignado (`fija:opex:approve`) pueden ejecutar la aprobación y asignación de VR. Las contratas carecen de atribuciones de escritura sobre este módulo.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** Toda aprobación exige que la **orden de trabajo (PTR/PO)** de materiales se encuentre obligatoriamente en estado operativo `"Pre-aprobado"` (`estado_po = 2`) y que el **ItemPlan** matriz se encuentre en **cualquier estado operativo no posterior a `"En Obra"`** (no es obligatorio que el ItemPlan esté en `"En Aprobación"`, dado que recién al pasar a `"Pre-Liquidado"` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación).
* **`RN-FIJ-005` (Verificación y Reserva Presupuestal OPEX):** La aprobación debita automáticamente el costo total de la orden contra la bolsa financiera asignada a la cuenta de gasto operativo correspondiente.
* **`RN-FIJ-023` (Formato Estricto de Vale de Reserva de 7 Dígitos):** El código de Vale de Reserva (VR) debe estar conformado obligatoriamente por una secuencia numérica de exactamente 7 dígitos (`^[0-9]{7}$`). Cualquier intento de registro con longitud menor, mayor o que incluya caracteres alfanuméricos debe ser rechazado de forma bloqueante.
* **`RN-FIJ-025` (Trazabilidad y Auditoría Transaccional):** Toda asignación de Vale de Reserva genera un registro de auditoría en `log_planobra_po` con estampado de tiempo, usuario y controlador, garantizando no repudio.

---

## 8. Matriz de Excepciones y Mensajes Oficiales (SSOT)

| Disparador / Causa de la Excepción | Código SSOT | Tipo de Evento | Comportamiento del Sistema | Mensaje Literal en Pantalla / Toast |
|---|:---:|:---:|---|---|
| Aprobación y asignación de VR culminada exitosamente | **`MSG-FIJ-600`** | Éxito | Cierra modales, debita cuenta, actualiza estados y refresca grilla | `"Operación exitosa: Vale de Reserva asignado y obra transicionada a En Obra."` |
| Sesión de usuario expirada al momento de interactuar | **`MSG-FIJ-601`** | Bloqueo | Intercepta solicitud y redirige a pantalla de login | `"Su sesión ha expirado, ingrese nuevamente."` |
| Ingreso de código VR con longitud o caracteres diferentes a 7 dígitos | **`MSG-FIJ-602`** | Advertencia | Bloquea el botón CONTINUAR y mantiene abierto el modal | `"El vale de reserva debe tener 7 dígitos."` |
| Error en la transacción de base de datos durante la asignación | **`MSG-FIJ-604`** | Error Transaccional | Ejecuta rollback atómico y mantiene el estado inicial | `"Error al asociar Vale de Reserva. La transacción no se completó."` |
| Intento de acceso sin permisos o desde rol no autorizado (EECC) | **`MSG-FIJ-607`** | Seguridad | Bloqueo de navegación y redirección | `"Acceso denegado: El usuario no cuenta con atribuciones para operar la Bandeja de Aprobación OPEX."` |
| Falla al generar o descargar el archivo de materiales Excel | **`MSG-FIJ-608`** | Error Operativo | Muestra notificación toast de error sin afectar la grilla | `"Error al generar el reporte de materiales de la orden seleccionada."` |

---

## 9. Criterios de Aceptación BDD (INVEST / Gherkin)

### Escenario 1: Asignación Exitosa de Vale de Reserva y Transición a En Obra (Happy Path)
```gherkin
@happy_path @aprobacion_vr_opex
Escenario: Aprobación formal de PTR OPEX con asignación de Vale de Reserva de 7 dígitos
  Dado que el Gestor de Integratel (TDP) se encuentra autenticado en la consola "/liquiOpex"
  Y visualiza en la grilla una orden PTR "PTR-2026-00891" vinculada al ItemPlan "26-00012345678"
  Y la orden se encuentra en estado "Pre-aprobado" y el ItemPlan en un estado operativo no posterior a "En Obra" (ej. "En Aprobación" o "En Obra")
  Cuando hace clic en el botón superior de la columna ACCIÓN correspondiente a la orden
  Y se despliega el modal "Ingrese vale de reserva"
  Y el gestor ingresa el código numérico "7654321" y presiona el botón "CONTINUAR"
  Y el sistema despliega el diálogo confirmatorio con la etiqueta "¿Está seguro de asignar el vale de reserva?"
  Y el gestor confirma la operación presionando "Si, Asignar VR"
  Entonces el sistema actualiza la orden "PTR-2026-00891" al estado "Aprobado" asociando el VR "7654321"
  Y actualiza simultáneamente el ItemPlan "26-00012345678" al estado "En Obra"
  Y debita el costo acumulado de la PTR de la bolsa presupuestal "cuenta_opex_pex"
  Y registra el movimiento en la bitácora "log_planobra_po"
  Y presenta la notificación de éxito "MSG-FIJ-600" retirando la fila de la grilla principal.
```

### Escenario 2: Bloqueo por Formato Inválido de Vale de Reserva (Validación 7 Dígitos)
```gherkin
@validation @error_formato_vr
Escenario: Validación estricta de longitud y máscara de 7 dígitos numéricos en Vale de Reserva
  Dado que el Gestor de Integratel (TDP) ha abierto el modal "Ingrese vale de reserva" para una PTR
  Cuando ingresa una cadena no conforme como "12345" o "VR-1234" o deja el campo vacío
  Y presiona el botón "CONTINUAR"
  Entonces el sistema intercepta el avance y bloquea la apertura del diálogo de confirmación
  Y emite el mensaje de advertencia "MSG-FIJ-602": "El vale de reserva debe tener 7 dígitos."
  Y mantiene la ventana modal abierta permitiendo la rectificación inmediata del dato.
```

### Escenario 3: Descarga y Auditoría del Detalle de Materiales en Excel
```gherkin
@auditoria @descarga_materiales_excel
Escenario: Descarga automática de evidencias de materiales con Centro logístico PR02
  Dado que el Gestor de Integratel (TDP) localiza una orden PTR en la grilla "/liquiOpex"
  Cuando hace clic en el botón inferior de la columna ACCIÓN correspondiente a la orden
  Entonces el sistema procesa la consulta de materiales de la orden
  Y descarga en el navegador un archivo de hoja de cálculo con la pestaña "ValeDatos"
  Y el archivo contiene exactamente las 12 columnas oficiales de auditoría:
    | ITEMPLAN | ESTADOPLAN | CODIGO PO | ESTADO PO | CODIGO MATERIAL | MATERIAL | EECC | CENTRO | ALMACEN | COSTO MAT | CANT. INGRESADA | TOTAL |
  Y la columna CENTRO refleja el valor fijo operacional "PR02"
  Y la columna TOTAL refleja el cálculo formulado de COSTO MAT multiplicado por CANT. INGRESADA.
```

### Escenario 4: Segregación de Funciones e Inaccesibilidad para Contratas (SoD)
```gherkin
@seguridad @sod @bloqueo_eecc
Escenario: Restricción de acceso y operación para usuarios de Empresas Colaboradoras (EECC)
  Dado que un usuario con rol "Jefe de Obra EECC" o "Supervisor EECC" inicia sesión en la plataforma
  Cuando intenta navegar directamente hacia la ruta "/liquiOpex" o invocar su API de aprobación
  Entonces el sistema valida la ausencia del permiso DB 296 y del scope "fija:opex:approve"
  Y bloquea el acceso emitiendo el mensaje de seguridad "MSG-FIJ-607"
  Y redirige al usuario a su panel de gestión autorizado sin exponer datos ni operaciones OPEX.
```

---

## 10. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|:---:|:---:|:---:|---|
| **1.0.0** | 2026-11-05 | Equipo de Arquitectura | Borrador inicial del flujo heredado sobre ruta `/liquiOpex`. |
| **2.0.0** | 2026-11-16 | Equipo de Arquitectura & Antigravity | Reestructuración integral y normalización a estándar oficial: (1) Delimitación exclusiva del rol Gestor de Integratel (TDP) y segregación estricta SoD para EECC; (2) Especificación completa de la grilla de 14 columnas con filtros superiores y botones utilitarios; (3) Formalización de la Acción 1 de auditoría y descarga de materiales en Excel (.xlsx) con 12 columnas y Centro fijo PR02; (4) Formalización de la Acción 2 con validación de Vale de Reserva de exactamente 7 dígitos numéricos (RN-FIJ-023); (5) Corrección terminológica Poka-Yoke en modal de confirmación TO BE sustituyendo 'grafo' por 'vale de reserva'; (6) Transición atómica de estados: PO a 'Aprobado' e ItemPlan a 'En Obra' con débito presupuestal y registro de bitácora. |
