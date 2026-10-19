---
flow_id: "FL-FIJ-RT-BANIMADRECON"
name: "Flujo Oficial de Consulta de Itemplan Madre y Gestión de Obra Pública"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-234"
    - "HU-FIJ-235"
    - "HU-FIJ-236"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getConsultaItemMadre"
  related_routes:
    - "/banIMadreCon"
    - "/getGestionObraPublica"
    - "/getAnalisisEconomico"
  permission_db_id: 292
  permission_name: "Consulta Itemplan Madre"
  sub_permissions:
    gestion_ip_madre: 450
    analisis_economico: 449
  controller: "controllers/cf_itemplan_madre/C_bandeja_consulta.php"
rbac:
  authorized_profiles:
    - id: 130
      name: "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
    - id: 149
      name: "TI_SOPORTE"
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
  deprecated_profiles:
    - "ADMINISTRADOR (4)"
    - "CAP (45)"
    - "TELEFONICA (3)"
    - "DISENO (9)"
    - "GESTOR VIP (10)"
    - "EECC (5)"
    - "CONSULTOR (21)"
    - "GESTOR OO.PP (100)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Consulta de Itemplan Madre y Gestión de Obra Pública (`/getConsultaItemMadre`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADRECON`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `controllers/cf_itemplan_madre/C_bandeja_consulta.php`  
> **Permiso ID:** `292` | **Rutas del Módulo:** `/getConsultaItemMadre`, `/getGestionObraPublica`, `/banIMadreCon`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-234`, `HU-FIJ-235`, `HU-FIJ-236`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `APROBADO (Homologado con Especificación Funcional v2.0)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la consulta integral, trazabilidad 360°, auditoría de Itemplans Madre, inspección financiera de obras hijas vinculadas, control de quiebres operativos, cancelación controlada bajo reglas de integridad presupuestal y la administración integral de convenios, cotizaciones y facturación en el sub-módulo dependiente de **Gestión de Obra Pública** (`/getGestionObraPublica`) para proyectos de **Obras Públicas** (`OBRAS PUBLICAS`).

* **Rutas Técnicas del Módulo:**
  * **Bandeja Principal de Consulta:** `getConsultaItemMadre` (`/getConsultaItemMadre` / traza legacy `/banIMadreCon`).
  * **Sub-Módulo de Gestión de Obra Pública:** `getGestionObraPublica` (`/getGestionObraPublica`).
  * **Vista Especializada de Desglose Económico:** `getAnalisisEconomico` (`/getAnalisisEconomico`).
* **Identificador de Permiso RBAC Base:** `ID_PERMISO_HIJO_CONSULTA_MADRE = 292`.
* **Objetivo de Negocio:** Proveer al Gestor de Integratel y a las áreas de ingeniería y finanzas una consola interactiva para auditar el ciclo de vida de los ItemPlan Madre (`M-AA-MM-XXX`), controlar las acciones dinámicas según su estado operativo, tramitar cancelaciones bloqueantes contra órdenes de compra no quebradas y gestionar el ciclo integral de cotización formal, convenios, facturación contable y liquidación económica final.

### 1.1 Actores, Perfiles Técnicos y Permisos RBAC (`SSOT`)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la consulta general (`/getConsultaItemMadre` / `banIMadreCon`, Permiso DB `292`) y sus submódulos dependientes está gobernado por la siguiente matriz de roles y permisos específicos:

| Actor Funcional (Swimlane) | Perfil Técnico Oficial | ID Perfil | Scope JWT Requerido | Permisos DB Habilitados | Nivel de Acceso y Atribuciones |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Gestor de Integratel (TDP)** | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` | `130` | `fija:op:gestor` | `292`, `450`, `449` | **Operativo Total:** Búsqueda individual y masiva (hasta 15 códigos), auditoría de hijos, solicitud de cancelación, acceso a *Gestión IP Madre* (`450`) y *Análisis Económico* (`449`). |
| **Gestor General de Ingeniería** | `TERRITORIO_INGENIERIA_GESTOR` | `145` | `fija:op:gestor` | `292`, `450`, `449` | **Operativo Total:** Consulta, auditoría jerárquica y acceso a los submódulos de gestión económica y convenios. |
| **Soporte de Ingeniería** | `TERRITORIO_INGENIERIA_SOPORTE` | `126` | `fija:admin:soporte` | `292`, `450`, `449` | **Soporte Técnico:** Diagnóstico de expedientes, consulta de logs y soporte integral de gestión de obras públicas. |
| **Operaciones PEX / HFC** | `TERRITORIO_PEX_HFC_OPERACIONES` | `151` | `fija:op:gestor` | `292` | **Consulta Avanzada:** Auditoría de Itemplan Madre y visualización de obras hijas asociadas a planta externa y redes HFC. |
| **Soporte TI / Despliegue** | `TI_SOPORTE` / `DESPLIEGUE_SOPORTE` | `149` / `106` | `fija:admin:soporte` | `292`, `450`, `449` | **Super-Usuario Operativo:** Acceso irrestricto de consulta, auditoría de cancelaciones y administración documental. |
| **Empresa Colaboradora (EECC)** | `TERRITORIO_INGENIERIA_CONTRATAS` | `127` | `fija:eecc:operador` | `292` (Exclusivo) | **Consulta Restringida:** Visualiza exclusivamente las obras madre donde la contrata figura asignada. **Bloqueo SoD:** Carece de permisos `450` (Gestión IP Madre) y `449` (Análisis Económico), no pudiendo cancelar obras ni registrar facturas. |

> [!IMPORTANT]
> **Control de Acceso Dinámico a Submódulos:**
> - El botón **"Gestión"** (ícono de edificios) evalúa en tiempo de ejecución la presencia del permiso `450` (`Gestion IP Madre`). Si el token carece de este claim, el sistema bloquea la acción y emite el mensaje `MSG-FIJ-403`.
> - El botón **"Análisis Económico"** evalúa el permiso `449` (`Analisis Economico`). Sin este permiso, el acceso queda revocado de forma inmediata.

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Bandeja Principal de Consulta (`/getConsultaItemMadre`)

#### A. Cabecera y Filtro de Búsqueda
* **Campo de texto `ITEMPLAN MADRE` (`#inputItemplanMadre`):** Permite ingresar un único código de ItemPlan Madre o una lista de **hasta un máximo de 15 códigos separados por coma** (ej: `M-26-08-067, M-26-07-081, M-26-10-053, M-26-09-064, M-26-10-054`).
* **Botón `CONSULTAR` (`#btnConsultar`):** Ejecuta la consulta.  
  * **Regla de Carga Inicial:** La grilla carga inicialmente vacía (*"Showing 0 to 0 of 0 entries"*) hasta accionar la búsqueda manual.

#### B. Controles de Tabla y Grilla
* **Buscador interno en grilla:** Input `Buscar registros...` para filtrado reactivo del lado cliente.
* **Selector de visualización:** Paginación fija de 15 registros por vista (`15 Filas` por defecto).
* **Botones utilitarios:** Imprimir, Pantalla completa y Descargar reporte.

#### C. Columnas de la Grilla Principal (18 Columnas Oficiales)

| N° | Columna | Tipo de Control / Dato | Descripción Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | Íconos Operativos | Barra de acciones dinámicas habilitadas según la matriz de estados del Itemplan Madre. |
| **2** | **`ITEMPLAN MADRE`** | Alfanumérico | Código identificador canónico único de la obra macro (`M-AA-MM-XXX`). |
| **3** | **`CUI`** | Alfanumérico | Código Único de Inversión emitido por el Estado Peruano. |
| **4** | **`ITEMPLAN HIJOS`** | Numérico / Badge | Cantidad total de obras hijas (`planobra`) vinculadas al Itemplan Madre. |
| **5** | **`ORDEN COMPRA`** | Alfanumérico | Número oficial de la Orden de Compra tramitada ante SAP ERP. |
| **6** | **`ESTADO OC`** | Badge de Estado | Estado actual de la OC (ej: `PENDIENTE`, `ATENDIDA`, `CANCELADA`). |
| **7** | **`NOMBRE`** | Texto | Denominación o nombre descriptivo de la obra pública (ej: `PRUEBAS 01`). |
| **8** | **`PEP`** | Alfanumérico | Código del Elemento PEP financiero imputado. |
| **9** | **`PROYECTO`** | Texto | Proyecto corporativo; fijado estrictamente en `OBRAS PUBLICAS`. |
| **10** | **`SUBPROYECTO`** | Texto | Subproyecto específico (Municipalidades, Gobiernos Regionales, etc.). |
| **11** | **`PRIORIDAD`** | Badge (`SI` / `NO`) | Indicador de prioridad presupuestal. |
| **12** | **`MONTO`** | Moneda (S/) | Monto económico referencial o contractual de la obra pública. |
| **13** | **`SOLICITUD`** | Alfanumérico | Identificador de la solicitud de Orden de Compra asociada. |
| **14** | **`EECC`** | Texto | Empresa Colaboradora asignada para la ejecución técnica. |
| **15** | **`ENCARGADO`** | Texto | Nombre o usuario del Gestor de Integratel responsable del Itemplan Madre. |
| **16** | **`NÚMERO DE CARTA`** | Texto | Número oficial del oficio o carta remitida por la entidad solicitante. |
| **17** | **`FECHA DE RECEPCIÓN`** | Fecha (`YYYY-MM-DD`) | Fecha formal de recepción física o digital de la carta oficial. |
| **18** | **`ESTADO`** | Badge de Estado | Estado del ItemPlan Madre (ej: `Registrado`, `Diseño`, `Terminado`, `Certificado`, etc.). |

---

### 2.2 Matriz de Acciones Dinámicas por Estado

La visualización de acciones operativas en la columna `ACCIÓN` es estrictamente gobernada por el estado del ItemPlan Madre:

```mermaid
stateDiagram-v2
    [*] --> Registrado: Alta de Obra
    Registrado --> Diseno: Atención de OC
    Diseno --> Terminado: Ejecución y Cierre Técnico
    Terminado --> EnCertificacion: Solicitud de Certificación
    EnCertificacion --> Certificado: Conformidad Económica (GT)
    
    Registrado --> Cancelado: Cancelación (Sin OC activa y con Hijos Cancelados)
    Diseno --> Cancelado: Cancelación en Quiebre
    
    note right of Cancelado
      Bloqueo Operativo:
      Solo 4 botones visibles
    end note
```

#### A. Estado `Registrado`
* **Descargar Carta:** Ícono de hoja/flecha para descargar el PDF original de sustento.
* **Ver ItemPlan Hijos:** Ícono de organigrama que abre el modal `Detalle Itemplan Hijos`.
* **Ver Log OC:** Ícono de lista para auditar el historial de solicitudes de OC.
* **Ver Log de Movimientos:** Ícono de historial para auditar cambios de estado (`Log OP`) y firmas digitales (`Log Firmas`).
* **Cancelar ItemPlan Madre:** Ícono rojo de tacho/bloqueo.
  * **Regla de Negocio Crítica de Cancelación (`RN-FIJ-020`):** La cancelación está estrictamente condicionada a:
    1. Que la totalidad de los Itemplans hijos asociados se encuentren en estado `Cancelado`.
    2. Que el ItemPlan Madre no cuente con solicitudes de Orden de Compra (OC) activas fuera de quiebre (en trámite normal o aprobadas). Solo se permite cancelar si no tiene solicitudes OC activas o si todas están en quiebre/canceladas.
  * **Modal de Cancelación (`#modalCancelarIPM`):** Solicita obligatoriamente:
    - `Seleccione Motivo`: Menú desplegable con el catálogo maestro de motivos de cancelación (`MSG-FIJ-695`).
    - `Ingrese Comentario`: Campo de texto libre para la fundamentación operativa.

#### B. Estado `CANCELADO`
Al transicionar al estado Cancelado, el sistema bloquea cualquier modificación operativa y **ÚNICAMENTE muestra los siguientes 4 botones de acción**:
1. **Descargar Carta** (PDF original).
2. **Ver Log OC** (auditoría de solicitudes).
3. **Ver Log de Movimientos** (`Log OP` y `Log Firmas`).
4. **Ver ItemPlan Hijos** (inspección de obras hijas canceladas).

#### C. Estado `Diseño` / `Diseño Ejecutado`
* Mantiene visibles los botones de Descargar Carta, Ver ItemPlan Hijos, Ver Log OC y Ver Log de Movimientos, reflejando el número formal de Orden de Compra asignado.

#### D. Estado `TERMINADO`
Habilita los botones operativos y reportes técnicos de cierre (**NO incluye el botón de Gestión**):
1. **Descargar Carta:** PDF oficial de solicitud.
2. **Descarga de Reporte Compilado de Diseños:** Ícono de descarga para exportar el consolidado técnico Excel de los diseños de los hijos.
3. **Ver ItemPlan Hijos:** Abre el modal de hijos (desde donde se accede al botón de Análisis Económico).
4. **Ver Log OC:** Historial de transacciones de OC.
5. **Ver Log de Movimientos:** Historial de estados y firmas (`Log OP` / `Log Firmas`).
6. **Botón Celeste `REPORTES ITEMPLAN HIJO` (ícono de hoja azul con `+`):** Abre el modal `Reporte IP Madre`, permitiendo cargar archivos Excel (`.xls`, `.xlsx`, con tamaño máximo de 40 MB) para asociar sustentos y reportes a los Itemplan hijos.
7. **Botón `DESCARGAR` (Ícono de rejilla/matriz verde):** Exporta un reporte detallado con el desglose de montos y partidas de los Itemplans hijos asociados.

#### E. Estado `En Certificación`
* **Ver Acta de Certificación:** Ícono de documento para visualizar el archivo PDF formal del Acta de Certificación suscrita.
* Mantiene la totalidad de accesos de consulta, logs, detalle de hijos y los reportes habilitados en `TERMINADO`.
* **Botón `Gestión` (Ícono de edificios):**  
  * **Control RBAC:** Requiere obligatoriamente el permiso *"Gestión IP Madre"*.
  * **Comportamiento:** Redirige a la vista completa `/getGestionObraPublica` para tramitar la cotización formal, convenios de respuesta y facturación contable necesarios para completar la certificación.

#### F. Estado `CERTIFICADO`
Representa el cierre total del ItemPlan Madre tras el registro formal del código emitido por Gestión Económica (GT).  
* **Regla de Visualización:** Posee **EXACTAMENTE la totalidad de los botones habilitados en `TERMINADO` más las acciones de certificación**:
  1. Descargar Carta (PDF original).
  2. Descarga de Reporte Compilado de Diseños (Excel).
  3. Ver ItemPlan Hijos (con acceso al Análisis Económico).
  4. Ver Log OC.
  5. Ver Log de Movimientos (`Log OP` / `Log Firmas`).
  6. Botón Celeste `REPORTES ITEMPLAN HIJO` (carga de archivos Excel de hasta 40 MB).
  7. Botón `DESCARGAR` (Rejilla verde con desglose de montos de IP hijos).
  8. Ver Acta de Certificación (PDF formal firmado).
  9. Botón `Gestión` (Ícono de edificios con acceso completo al módulo de convenios y facturación).

---

### 2.3 Sub-Módulo de Gestión de Obra Pública (`/getGestionObraPublica`)

Disponible exclusivamente para los estados `En Certificación` y `Certificado` al presionar el ícono de edificios (con permiso *"Gestión IP Madre"*). Se estructura en 5 pestañas secuenciales:

#### Pestaña 1: `INFORMACIÓN`
* **Contenido Informativo:** Resumen completo del ItemPlan Madre: Código Itemplan (`M-AA-MM-XXX`), Proyecto (`OBRAS PUBLICAS`), Subproyecto, EECC, Departamento, Provincia, Distrito, Fecha de Recepción, Nombre del Cliente, Número de Carta, Elemento PEP, CUI, Monto y visualizador cartográfico satelital.
* **Acción de Actualización:** Permite reemplazar el archivo de la carta oficial en PDF (tamaño máximo 40 MB) mediante el botón `Actualizar`.

#### Pestaña 2: `COTIZACIÓN`
* **Grilla Histórica Superior:** Muestra el registro cronológico con `NÚMERO CARTA`, `FECHA ENVÍO`, `USUARIO ENVÍO` y descarga de `PDF`.
* **Formulario Inferior `ACTUALIZAR CARTA COTIZACIÓN`:**
  * Despliega los costos base calculados: `DISEÑO`, `LICENCIA`, `COSTO MANO DE OBRA`, `COSTO MATERIAL` y `COSTO TOTAL`.
  * Inputs obligatorios: `NÚMERO CARTA COTIZACIÓN` (campo de texto alfanumérico) y `Subir Carta Cotización (PDF)` (archivo PDF, máx. 40 MB).
  * Botón `ACTUALIZAR`: Dispara pop-up de confirmación: *"¿Está seguro de actualizar Cotización?"* y persiste el nuevo registro en la grilla histórica.

#### Pestaña 3: `RESPUESTA DE COTIZACIÓN`
* **Grilla Histórica Superior:** Visualiza `NÚMERO CARTA COTIZACIÓN`, `NÚMERO CARTA RESPUESTA`, `FECHA ENVÍO`, `USUARIO ENVÍO`, `CONVENIO`, `ESTADO DE GESTIÓN` y descarga de `PDF`.
* **Formulario Inferior `ACTUALIZAR CARTA RESPUESTA`:**
  * `NÚMERO CARTA COTIZACIÓN`: Selector automático dependiente de la cotización enviada en la pestaña anterior.
  * `NÚMERO CARTA RESPUESTA`: Input alfanumérico libre para ingresar el número formal del documento de respuesta estatal.
  * `CONVENIO`: Menú desplegable (`SI` / `NO`).
  * `ESTADO DE GESTIÓN`: Selector con estados: `EN GESTIÓN`, `SUSCRITO`, `OBSERVADO`.
  * `Subir Carta Respuesta (PDF)`: Control de carga de archivo PDF (máx. 40 MB).
  * **Regla de Compuerta Secuencial:** Para habilitar operativamente la Pestaña 4 (`DATOS DE FACTURA`), el `ESTADO DE GESTIÓN` debe haber sido actualizado obligatoriamente al estado **`SUSCRITO`**.

#### Pestaña 4: `DATOS DE FACTURA`
* **Condición de Activación:** Se activa operativamente una vez que la Respuesta de Cotización se encuentra en estado `SUSCRITO`.
* **Grilla Superior Financiera:** Despliega `CP GENERADA SIN IGV`, `CP GENERADA CON IGV`, `COSTO DE LA OBRA CON IGV`, `TOTAL IGV`, `DETRACCIÓN O DEPÓSITO`, `USUARIO REG`, `FEC. REG CONVENIO`.
* **Formulario Inferior `ACTUALIZAR DATOS CONVENIO`:**
  * Selector `ESTADO FACTURA`: Opciones `SOLICITADO` y `EMITIDO`.
    * **Regla Crítica de Control Contable:** Si se marca `SOLICITADO`, el sistema bloquea los campos de factura y únicamente registra la solicitud administrativa.
    * Si se selecciona `EMITIDO`, se habilitan obligatoriamente los siguientes campos contables:
      1. `FACTURA`: Número de comprobante de pago emitido.
      2. `CP GENERADA SIN IGV`: Monto base imponible.
      3. `IGV`: Cálculo del impuesto general a las ventas.
      4. `CP GENERADA CON IGV`: Monto bruto facturado.
      5. `IMPORTE TOTAL`: Total liquidado.
      6. `DETRACCIÓN O DEPÓSITO`: Selector de modalidad.
      7. `DETRACCIÓN`: Monto específico de detracción tributaria.
      8. `DEPÓSITO`: Monto o porcentaje de depósito bancario.
      9. `DETRACCIÓN / DEPÓSITO`: Selector binario (`SI` / `NO`).
  * Botón `ACTUALIZAR`: Confirma la operación contable y actualiza la grilla financiera de facturación.

#### Pestaña 5: `EVALUACIÓN ECONÓMICA`
* **Panel de Balance y Liquidación Final:** Presenta un tablero con tarjetas analíticas y barras comparativas mostrando:
  * `COSTO TOTAL MAT` (Materiales).
  * `COSTO TOTAL MO` (Mano de Obra).
  * `COSTO TOTAL DE LA OBRA`.
  * **Semáforo Indicador de `SALDO`:** Destacado en **verde** si existe superávit o conformidad financiera, o en **rojo** si presenta déficit presupuestal.

---

### 2.4 Modales y Navegación Secundaria en Consulta

* **Modal `Detalle Itemplan Hijos` (Acción Ver Hijos):**
  * Presenta una grilla interactiva con paginación fija de 15 filas mostrando: `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EECC`, `ESTADO`, `COSTO MATERIALES`, `COSTO MANO DE OBRA` y fila final de Totales acumulados.
  * **Botón `$` (Análisis Económico):** Ubicado dentro de cada fila del modal de hijos. Evalúa que el usuario posea el permiso *"Analisis Economico"*; de contar con él, abre la vista especializada `/getAnalisisEconomico?itemplan=[codigo]` mostrando el desglose pormenorizado por Estación técnica, POs asignadas, costos MO/MAT y Elementos PEP vinculados.
* **Modal `LOG SOLICITUD OC`:**
  * Grilla histórica de auditoría de órdenes de compra con tipos de solicitud: Creación (1), Edición (2), Certificación (3) y Anulación (4). Incluye un ícono de ojo para visualizar la bitácora y causales de quiebres operativos o rechazos SAP.
* **Modal de Auditoría con Pestañas (`Log OP` y `Log Firmas`):**
  * **Pestaña `LOG OP`:** Muestra la trazabilidad cronológica de transiciones de estado del ItemPlan Madre (`Registrado` -> `Diseño` -> `Diseño Ejecutado` -> `Terminado` -> `En Certificación` -> `Certificado`), con usuario y estampa temporal.
  * **Pestaña `LOG FIRMAS`:** Despliega la matriz del circuito universal de cuatro niveles de firmas digitales para el Acta de Certificación:  
    **Nivel 1: Jefe EECC** → **Nivel 2: Supervisor Integratel** → **Nivel 3: Jefe TDP** → **Nivel 4: Gerente TDP**  
    con indicación explícita de fecha, hora, usuario firmante y estado del visado electrónico.

---

## 3. Diagramas de Proceso (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de Consulta y Gestión (Flowchart Mermaid)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor accede a /getConsultaItemMadre"]) --> AuthCheck{"¿Usuario posee Permiso 292?"}
    
    AuthCheck -- No --> DenyBase["🔴 Error 403: Acceso Denegado"]
    DenyBase --> EndDenied(["🔴 Fin: Redirección al Login"])
    
    AuthCheck -- Sí --> LoadView["Cargar Bandeja getConsultaItemMadre con Grilla Vacía (0 entries)"]
    LoadView --> InputCodes["Ingresar código individual o hasta 15 códigos separados por coma"]
    InputCodes --> ClickSearch["Presionar botón 'CONSULTAR'"]
    
    ClickSearch --> ExecQuery["Consultar base de datos y compilar grilla de 18 Columnas"]
    ExecQuery --> RenderGrid["Renderizar Grilla (#data-table) paginada a 15 Filas"]
    
    RenderGrid --> StateSwitch{"¿Qué estado tiene el ItemPlan Madre consultado?"}
    
    %% Estado Registrado
    StateSwitch -- "Registrado" --> ActReg["Habilitar: Descargar Carta, Ver Hijos, Log OC, Log Movimientos y Cancelar"]
    ActReg --> ClickCancel{"¿Gestor solicita Cancelar?"}
    ClickCancel -- No --> KeepBrowsing["Continuar navegando"]
    ClickCancel -- Sí --> CheckChildren{"¿Todos los Itemplan Hijos están en estado Cancelado?"}
    CheckChildren -- No --> BlockCancelHijos["🔴 Abortar: No se puede cancelar, existen hijos activos (MSG-FIJ-694)"]
    CheckChildren -- Sí --> CheckOcActive{"¿Tiene solicitudes OC activas fuera de quiebre?"}
    CheckOcActive -- Sí --> BlockCancelOc["🔴 Abortar: Solicitud OC pendiente en trámite (MSG-FIJ-693)"]
    CheckOcActive -- No --> OpenModalCancel["Abrir Modal Cancelar: Seleccionar Motivo e Ingresar Comentario"]
    OpenModalCancel --> ConfirmCancel["Confirmar Cancelación: Transicionar a CANCELADO (6) y registrar anulación"]
    ConfirmCancel --> RefreshGrid["Recargar Grilla"]
    
    %% Estado Cancelado
    StateSwitch -- "CANCELADO" --> ActCancelado["Mostrar ÚNICAMENTE 4 botones: Descargar Carta, Log OC, Log Movimientos y Ver Hijos"]
    ActCancelado --> KeepBrowsing
    
    %% Estado Terminado
    StateSwitch -- "TERMINADO" --> ActTerminado["Habilitar: Carta, Reporte Diseños Excel, Ver Hijos, Log OC, Log Movimientos, Botón Celeste Reportes IP Hijo y Botón Verde DESCARGAR"]
    ActTerminado --> KeepBrowsing
    
    %% Estado En Certificación o Certificado
    StateSwitch -- "En Certificación / Certificado" --> ActCert["Habilitar acciones de Terminado + Ver Acta PDF + Botón Gestión (Edificios)"]
    ActCert --> ClickGestion{"¿Gestor hace clic en ícono de Gestión?"}
    ClickGestion -- No --> KeepBrowsing
    ClickGestion -- Sí --> CheckPermGestion{"¿Posee permiso 'Gestión IP Madre'?"}
    CheckPermGestion -- No --> RedirectHome["🔴 Permiso denegado: Redirigir a panel inicial"]
    CheckPermGestion -- Sí --> OpenGestionOP["Abrir Vista /getGestionObraPublica con 5 Pestañas"]
    
    %% Sub-módulo Gestión OP
    OpenGestionOP --> Tab1["Pestaña 1: INFORMACIÓN (Datos base, mapa, actualizar carta PDF máx. 40 MB)"]
    Tab1 --> Tab2["Pestaña 2: COTIZACIÓN (Grilla histórica, formulario con costos base y carta PDF máx. 40 MB)"]
    Tab2 --> Tab3["Pestaña 3: RESPUESTA DE COTIZACIÓN (Formulario con número respuesta, convenio y estado de gestión)"]
    Tab3 --> CheckSuscrito{"¿Estado de Gestión == 'SUSCRITO'?"}
    CheckSuscrito -- No --> BlockFactura["Pestaña Factura deshabilitada hasta suscripción formal"]
    CheckSuscrito -- Sí --> Tab4["Pestaña 4: DATOS DE FACTURA (Selector Solicitado / Emitido)"]
    Tab4 --> FacturaEmitida{"¿Estado Factura == 'EMITIDO'?"}
    FacturaEmitida -- No --> RegSolicitud["Registrar solo solicitud de factura"]
    FacturaEmitida -- Sí --> RegContable["Cargar Factura, CP sin/con IGV, Detracción, Depósito e Importe Total"]
    RegSolicitud --> Tab5["Pestaña 5: EVALUACIÓN ECONÓMICA (Dashboard de Balance MAT, MO y Saldo Verde/Rojo)"]
    RegContable --> Tab5
    
    Tab5 --> EndFlow(["🟢 Fin del Flujo Operativo"])
    KeepBrowsing --> EndFlow
    RefreshGrid --> EndFlow
    BlockCancelHijos --> EndFlow
    BlockCancelOc --> EndFlow
    RedirectHome --> EndFlow
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant UI as Frontend Angular (HubLean)
    participant Backend as Backend Spring Boot (Genesis)
    participant DB as Base de Datos (PostgreSQL / Aurora)
    participant S3 as Almacenamiento S3 (Documental)
    participant SAP as SAP ERP (Órdenes de Compra)

    %% Escenario 1: Búsqueda Multicriterio (hasta 15 códigos)
    Note over Gestor,SAP: ESCENARIO 1: Consulta Multicriterio con Grilla Inicial Vacía
    Gestor->>UI: Accede a /getConsultaItemMadre
    UI->>UI: Renderiza cabecera con grilla vacía ("Showing 0 to 0 of 0 entries")
    Gestor->>UI: Ingresa lista de códigos ("M-26-08-067, M-26-07-081...") y pulsa "CONSULTAR"
    UI->>Backend: POST /api/v1/obras-publicas/consulta-madre (JSON: { codigos: [...], page: 0, size: 15 })
    Backend->>Backend: Validar sesión RBAC y límite de hasta 15 códigos
    Backend->>DB: SELECT * FROM itemplan_madre WHERE itemplan_madre IN (...)
    DB-->>Backend: Dataset de ItemPlan Madre
    Backend-->>UI: 200 OK { content: [ itemplanMadre ], totalElements: N }
    UI-->>Gestor: Renderiza grilla de 18 columnas con acciones dinámicas según estado

    %% Escenario 2: Cancelación Controlada con Validación de Reglas
    Note over Gestor,SAP: ESCENARIO 2: Cancelación Controlada de ItemPlan Madre
    Gestor->>UI: Clic en ícono de cancelar (Registrado)
    UI->>Backend: GET /api/v1/obras-publicas/itemplan-madre/{id}/validar-cancelacion
    Backend->>DB: Consultar si existen hijos con estado != 'CANCELADO'
    Backend->>DB: Consultar si existen solicitudes OC activas no quebradas
    alt Existen Hijos Activos o Solicitudes OC Pendientes
        Backend-->>UI: 409 Conflict { error: "MSG-FIJ-694 / MSG-FIJ-693" }
        UI-->>Gestor: Muestra alerta bloqueante de rechazo
    else Cumple Reglas de Cancelación
        Backend-->>UI: 200 OK { elegible: true }
        UI-->>Gestor: Abre modal #modalCancelarIPM solicitando Motivo y Comentario
        Gestor->>UI: Selecciona motivo, redacta comentario y confirma cancelación
        UI->>Backend: POST /api/v1/obras-publicas/itemplan-madre/{id}/cancelar
        Backend->>DB: UPDATE itemplan_madre SET estado = 'CANCELADO', fecha_upd = NOW()
        Backend->>SAP: Si tenía OC aprobada, generar Solicitud de Anulación Tipo 4
        DB-->>Backend: Confirmación de actualización
        Backend-->>UI: 200 OK { mensaje: "MSG-FIJ-696" }
        UI-->>Gestor: Notificación de éxito y actualiza fila a CANCELADO (mostrando solo 4 botones)
    end

    %% Escenario 3: Acceso y Flujo de Gestión de Obra Pública
    Note over Gestor,SAP: ESCENARIO 3: Gestión de Obra Pública (Convenio y Facturación)
    Gestor->>UI: Clic en ícono de edificios ("Gestión") en fila En Certificación
    UI->>UI: Validar permiso "Gestión IP Madre"
    alt No cuenta con Permiso
        UI-->>Gestor: Bloquea navegación y redirige a pantalla principal
    else Cuenta con Permiso
        UI->>Backend: GET /api/v1/obras-publicas/gestion/{id}
        Backend->>DB: Obtener datos de cotización, convenios y balances
        DB-->>Backend: Dataset de gestión
        Backend-->>UI: 200 OK
        UI-->>Gestor: Despliega vista /getGestionObraPublica en 5 pestañas
        Gestor->>UI: Carga datos en Pestaña 3 y marca estado "SUSCRITO"
        UI->>Backend: PUT /api/v1/obras-publicas/gestion/{id}/respuesta-cotizacion
        Backend-->>UI: 200 OK
        UI-->>Gestor: Habilita Pestaña 4 ("DATOS DE FACTURA")
        Gestor->>UI: Selecciona "EMITIDO", completa comprobante contable y guarda
        UI->>Backend: PUT /api/v1/obras-publicas/gestion/{id}/factura
        Backend->>DB: UPDATE datos_factura_madre
        Backend-->>UI: 200 OK
        UI-->>Gestor: Muestra balance consolidado en Pestaña 5 con semáforo de saldo
    end
```

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario en Pantalla | Causa Raíz Operativa | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Pérdida o caducidad del token de autenticación. | Reautenticarse en el portal unificado. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceder a Gestión sin *"Gestión IP Madre"* o a Análisis Económico sin *"Analisis Economico"*. | Solicitar la asignación del rol RBAC correspondiente al administrador. |
| `MSG-FIJ-693` | Bloqueante | *"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."* | Intento de cancelar un ItemPlan Madre con solicitudes de OC activas fuera de quiebre. | Atender, anular o liquidar previamente las solicitudes de compra en trámite. |
| `MSG-FIJ-694` | Bloqueante | *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"* | Intento de cancelar el ItemPlan Madre existiendo obras hijas en estado diferente a `Cancelado`. | Tramitar y confirmar la cancelación individual de cada una de las obras hijas. |
| `MSG-FIJ-695` | Error | *"Debe seleccionar un motivo e ingresar un comentario para cancelar el ItemPlan Madre."* | Omisión de campos obligatorios en el modal `#modalCancelarIPM`. | Seleccionar un motivo del catálogo maestro y registrar la fundamentación técnica. |
| `MSG-FIJ-696` | Éxito | *"El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."* | Cancelación confirmada en base de datos y transmisión de anulación ante SAP. | Continuar con la auditoría en la bandeja de consulta. |
| `MSG-FIJ-697` | Advertencia | *"Solo se permite la búsqueda de hasta 15 códigos de ItemPlan Madre simultáneos."* | Ingreso de más de 15 códigos separados por coma en el filtro de búsqueda. | Limitar la lista de consulta a un máximo de 15 registros. |
| `MSG-FIJ-698` | Bloqueante | *"La Pestaña de Facturación requiere que la Respuesta de Cotización esté en estado SUSCRITO."* | Intento de cargar facturas sin haber formalizado el convenio en estado `SUSCRITO`. | Actualizar el estado de gestión de la respuesta a `SUSCRITO`. |
| `MSG-FIJ-699` | Error | *"El archivo adjunto excede el límite máximo permitido de 40 MB."* | Carga de archivo PDF o Excel con peso superior a 40 MB en cualquier modal o formulario. | Optimizar o comprimir el archivo antes de subirlo. |

---

## 6. Reglas de Negocio Vinculadas

* **RN-FIJ-001 (Control de Acceso RBAC y Segregación de Roles):** El acceso a la consulta general requiere Permiso DB 292. El acceso al sub-módulo de Gestión exige el permiso *"Gestión IP Madre"*, y el acceso al Análisis Económico exige el permiso *"Analisis Economico"*. La EECC tiene acceso exclusivo de solo lectura sobre sus obras asignadas.
* **RN-FIJ-002 (Trazabilidad y Auditoría Transaccional):** Toda consulta, descarga de reporte, actualización de cotización o cancelación genera registros inmutables en bitácoras de auditoría (`Log OP`, `Log Firmas`, `Log OC`).
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos en Grilla y Modales):** Los costos consolidados de materiales y mano de obra mostrados en la grilla y en el modal de hijos integran la sumatoria de todas las partidas ejecutadas en `planobra_po`.
* **RN-FIJ-016 (Límite de Parámetros Masivos en Consulta):** El filtro de búsqueda rápida acepta un máximo estricto de hasta **15 códigos de ItemPlan Madre** (`M-AA-MM-XXX`) separados por coma para resguardar la latencia de la base de datos.
* **RN-FIJ-017 (Compuertas Secuenciales en Gestión de Obra Pública):** Para avanzar hacia la carga contable en la Pestaña 4 (`DATOS DE FACTURA`), la cotización debe haber sido respondida con convenio formal y el estado de gestión debe registrarse obligatoriamente como **`SUSCRITO`**.
* **RN-FIJ-018 (Condicionamiento de Campos Contables por Estado de Factura):** Si el estado de factura es `SOLICITADO`, los campos numéricos de facturación se bloquean; únicamente al marcar `EMITIDO` es exigible la captura del comprobante, base imponible, IGV, detracción y depósito.
* **RN-FIJ-019 (Integridad Documental de Archivos en 40 MB):** Todo reporte Excel cargado en el botón celeste de hijos o carta contractual en PDF cargada en Gestión tiene un tamaño máximo permitido de **40 MB**.
* **RN-FIJ-020 (Doble Candado de Cancelación de Obra Madre):** No se permite la cancelación de un ItemPlan Madre si: (a) existen obras hijas en estado diferente a `Cancelado`, o (b) existen solicitudes de Orden de Compra activas en SAP que no estén catalogadas en estado de quiebre.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio y Grilla de ItemPlan Madre [HU-FIJ-234]
* **Propósito Operativo:** Proveer la consola `/getConsultaItemMadre` con grilla inicialmente vacía, búsqueda de hasta 15 códigos por coma, controles a 15 filas y visualización de las 18 columnas oficiales con habilitación dinámica de acciones por estado.
* **Criterios de Entrada:** Usuario autenticado con rol TDP o EECC y Permiso DB 292. Código(s) de obra madre (`M-AA-MM-XXX`).
* **Lógica de Decisión:** Valida sesión y límite de 15 códigos. Consulta `itemplan_madre`. Si el usuario es EECC, filtra solo sus obras asignadas y oculta botones de cancelación y gestión. En estado Cancelado, restringe la grilla a solo 4 botones.
* **Resultado y Efecto:** Despliegue de la grilla de 18 columnas con paginación reactiva.
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_consulta/index`, `consultaTablaItemplanMadre` y `v_bandeja_consulta.php`.

#### Capacidad 2: Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada [HU-FIJ-235]
* **Propósito Operativo:** Permitir la inspección en modales de Itemplans Hijos (con acceso al botón `$`), logs de solicitudes OC y bitácoras de estados y firmas (`Log OP` / `Log Firmas`), así como la cancelación controlada con validación de doble candado (hijos cancelados y sin OC activa fuera de quiebre).
* **Criterios de Entrada:** Selección de íconos de auditoría o ícono de cancelación en la fila de la grilla principal.
* **Lógica de Decisión:** Al solicitar cancelación, valida que todos los hijos estén cancelados y no existan solicitudes OC en trámite; si la OC fue aprobada, tramita anulación Tipo 4 ante SAP.
* **Resultado y Efecto:** Apertura de modales de auditoría o cancelación atómica del ItemPlan Madre a estado `CANCELADO`.
* 📌 *Traza Legacy:* Reemplaza `hijosItemMadre`, `openModalLogOP`, `openModalLogOcObraPub`, `cancelarIPM` y modales asociados.

#### Capacidad 3: Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre) [HU-FIJ-236]
* **Propósito Operativo:** Proveer la interfaz `/getGestionObraPublica` en 5 pestañas secuenciales para ItemPlan Madre en `En Certificación` o `Certificado` (requiriendo permiso *"Gestión IP Madre"*), tramitando cotizaciones, respuestas de convenio, facturas contables emitidas y balance de saldos.
* **Criterios de Entrada:** Clic en ícono de edificios, permiso *"Gestión IP Madre"* activo e ItemPlan Madre en estado permitido.
* **Lógica de Decisión:** Evalúa permisos. En Pestaña 3, exige estado `SUSCRITO` para habilitar Pestaña 4. En Pestaña 4, valida campos según selector `SOLICITADO` / `EMITIDO`. En Pestaña 5, calcula saldo y renderiza indicador visual verde o rojo.
* **Resultado y Efecto:** Registro de convenios, facturas contables auditadas y liquidación final de la obra pública.
* 📌 *Traza Legacy:* Reemplaza controladores y vistas de gestión de convenios y facturación de obra pública.

---

### 7.2 Criterios de Aceptación para Historias de Usuario (INVEST / BDD Gherkin)

#### Escenario 1: Consulta Masiva de hasta 15 Códigos de ItemPlan Madre (Happy Path - HU-FIJ-234)
* **Dado que** el Gestor de Integratel accede a `/getConsultaItemMadre` con Permiso DB 292,
* **Cuando** ingresa en `#inputItemplanMadre` los códigos `M-26-08-067, M-26-07-081, M-26-10-053` y pulsa "CONSULTAR",
* **Entonces** el sistema valida que no exceda 15 códigos, consulta en base de datos y renderiza la grilla de 18 columnas paginada a 15 registros mostrando las obras consultadas con sus acciones dinámicas.

#### Escenario 2: Bloqueo de Cancelación por Obras Hijas Activas (Excepción - HU-FIJ-235)
* **Dado que** el Gestor TDP intenta cancelar un ItemPlan Madre en estado `Registrado`,
* **Cuando** presiona el ícono rojo de cancelación en una obra que tiene un Itemplan hijo en estado `En Obra`,
* **Entonces** el sistema aborta la operación emitiendo el mensaje `MSG-FIJ-694`: *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"*, manteniendo el ItemPlan Madre en su estado original.

#### Escenario 3: Acceso a Gestión de Obra Pública y Compuerta de Facturación (HU-FIJ-236)
* **Dado que** el Gestor TDP cuenta con el permiso *"Gestión IP Madre"* y visualiza una obra en estado `En Certificación`,
* **Cuando** presiona el ícono de edificios, accede a `/getGestionObraPublica` y registra la respuesta de cotización en estado `SUSCRITO`,
* **Entonces** el sistema habilita la Pestaña 4 (`DATOS DE FACTURA`), y al seleccionar `EMITIDO`, activa los campos para capturar el comprobante de factura, CP sin/con IGV, detracción y depósito, calculando el saldo final en la Pestaña 5.

### 7.3 Trazabilidad de Historias de Usuario Derivadas

| Código Historia | Capacidad Operativa | Estado | Archivo Borrador |
| :---: | :--- | :---: | :--- |
| `HU-FIJ-234` | Consulta Multicriterio y Grilla Principal de ItemPlan Madre | `Draft` | [HU-FIJ-234-input.md](../../../../04_borradores/HU-FIJ-234/HU-FIJ-234-input.md) |
| `HU-FIJ-235` | Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre | `Draft` | [HU-FIJ-235-input.md](../../../../04_borradores/HU-FIJ-235/HU-FIJ-235-input.md) |
| `HU-FIJ-236` | Sub-Módulo de Gestión de Obra Pública (Convenios, Facturación y Cierre Económico) | `Draft` | [HU-FIJ-236-input.md](../../../../04_borradores/HU-FIJ-236/HU-FIJ-236-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo Arquitectura CoE | Creación inicial de la especificación técnica base. |
| `1.1.0` | 2026-10-05 | Equipo Arquitectura CoE | Reestructuración funcional y desensamblado de scripts legacy. |
| `2.0.0` | 2026-10-16 | Antigravity AI / Gestor TDP | **Actualización canónica integral y aprobación oficial:**<br>1. Estado del flujo formalizado en **`APROBADO`**.<br>2. Definición exhaustiva de permisos RBAC: segregación de Gestor TDP y EECC, y reglas de redirección para permisos *"Gestión IP Madre"* y *"Analisis Economico"*.<br>3. Especificación del filtro multicriterio de **hasta 15 códigos de ItemPlan Madre por coma** (`M-AA-MM-XXX`) y grilla inicialmente vacía.<br>4. Estandarización de la grilla principal a **18 columnas exactas** con paginación a 15 filas, ajustando la descripción de la columna ACCIÓN a la matriz de estados del Itemplan Madre y depurando el término 'expediente' en todo el documento.<br>5. Detalle de la matriz de acciones dinámicas: doble candado de cancelación (hijos cancelados y sin OC activa fuera de quiebre), los 4 botones únicos en estado `CANCELADO`, botón celeste `REPORTES ITEMPLAN HIJO` (Excel máx. 40 MB), botón verde `DESCARGAR` y botón de `Gestión` exclusivo de `En Certificación` y `CERTIFICADO`.<br>6. Especificación integral del sub-módulo **`GESTION DE OBRA PUBLICA`** en 5 pestañas secuenciales (`INFORMACIÓN`, `COTIZACIÓN`, `RESPUESTA DE COTIZACIÓN` con compuerta `SUSCRITO`, `DATOS DE FACTURA` con selector `SOLICITADO`/`EMITIDO`, y `EVALUACIÓN ECONÓMICA`).<br>7. Actualización de diagramas Mermaid (Flowchart y Secuencia) y alineación INVEST a 3 historias de usuario (`HU-FIJ-234`, `HU-FIJ-235`, `HU-FIJ-236`). |
