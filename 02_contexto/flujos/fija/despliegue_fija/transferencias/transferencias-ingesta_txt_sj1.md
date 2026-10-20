---
flow_id: "FL-FIJ-RT-TRANSFERENCIAS_INGESTA_TXT_SJ1"
name: "Flujo de Ingesta y Parsing Jerárquico de Archivo Plano SAP (SJ1)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/transferenciasingestatxtsj1"
controller: "controllers/cf_tranferencias/C_transferencia_siom.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# Flujo de Ingesta y Parsing Jerárquico de Archivo Plano SAP (SJ1)

> **Identificador del Flujo:** `FL-FIJ-RT-TRANSFERENCIAS_INGESTA_TXT_SJ1`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_tranferencias/C_transferencia_siom.php`  
> **Permiso ID:** `100` | **Ruta:** `/transferenciasingestatxtsj1`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo de Ingesta y Parsing Jerárquico de Archivo Plano SAP (SJ1)** (`/transferenciasingestatxtsj1`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_tranferencias/C_transferencia_siom.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/transferenciasingestatxtsj1` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/transferenciasingestatxtsj1)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_tranferencias/C_transferencia_siom.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Ingesta y Normalización SJ1"] --> select_file["🖥️ Seleccionar Archivo Plano SAP Fija"]
    select_file --> upload_file["📤 Cargar Archivo al Servidor"]
    upload_file --> val_structure{"¿El Archivo Cuenta con 17 Columnas Tabuladas?"}
    
    val_structure -- "No" --> err_structure["❌ Notificar Archivo Inválido y Abortar Proceso"]
    val_structure -- "Sí" --> read_lines["🔄 Recorrer Líneas del Archivo Plano"]
    
    read_lines --> check_level{"¿Detecta Nivel 1, 2 o 3?"}
    check_level -- "Nivel 1 (Padre)" --> set_parent["📌 Registrar Nodo Padre y Asignar a Sesión"]
    check_level -- "Nivel 2 (Hijo)" --> set_child["📌 Registrar Nodo Hijo e Heredar Nodo Padre"]
    check_level -- "Nivel 3 (Posición)" --> set_item["📌 Vincular Posición con Nodos Padre e Hijo"]
    
    set_parent --> write_row["💾 Escribir Fila Estandarizada en Archivo Intermedio"]
    set_child --> write_row
    set_item --> write_row
    
    write_row --> has_more{"¿Existen Más Líneas por Procesar?"}
    has_more -- "Sí" --> read_lines
    has_more -- "No" --> end_ok["🔴 Fin: Parsing SJ1 Completado Exitosamente"]


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /transferenciasingestatxtsj1 e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_tranferencias/C_transferencia_siom.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/transferenciasingestatxtsj1)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-TRA-UPSF1V2`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta de Acceso Web Principal:** `/upsf1v2`  
> **Controlador Backend:** `C_tranferencia_sap_fija_v2.php` (`application/controllers/cf_tranferencias/C_tranferencia_sap_fija_v2.php`)  
> **Vista Frontend:** `v_tranferencia_sap_fija_v2.php` (`application/views/vf_tranferencias/v_tranferencia_sap_fija_v2.php`)  
> **Modelo de Datos:** `M_tranferencia_sap_fija_v2.php` (`application/models/mf_tranferencias/M_tranferencia_sap_fija_v2.php`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado 1:1 contra código fuente en `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_tranferencias\C_tranferencia_sap_fija_v2.php`)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Procesar, validar y normalizar la estructura del archivo plano de presupuesto proveniente de SAP ERP (formato `.txt` o `.csv` de 17 columnas tabuladas), garantizando la reconstrucción de la estructura jerárquica de 3 niveles (Padre, Hijo y Posiciones PEP).

### 9.1.2 Alcance
Aplica a la ingesta del insumo inicial SJ1, la verificación del número de columnas, el recorrido de líneas en memoria, la asignación dinámica de nodos contenedores y la generación del archivo intermedio normalizado listo para su inserción en base de datos.

### 9.1.3 Entradas (Insumos de Entrada)
- **Archivo Plano SAP (.txt / .csv):** Estructura de 17 campos separados por tabulaciones.

### 9.1.4 Salidas (Entregables y Resultados)
- **Archivo Jerárquico Normalizado:** Archivo procesado en directorio temporal con la asociación completa de nodos Padre e Hijo por cada posición presupuestaria.

---
#### 9.9.2 Diagrama de Flujo del Proceso (Lenguaje Gerencial 100%)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Ingesta y Normalización SJ1"] --> select_file["🖥️ Seleccionar Archivo Plano SAP Fija"]
    select_file --> upload_file["📤 Cargar Archivo al Servidor"]
    upload_file --> val_structure{"¿El Archivo Cuenta con 17 Columnas Tabuladas?"}
    
    val_structure -- "No" --> err_structure["❌ Notificar Archivo Inválido y Abortar Proceso"]
    val_structure -- "Sí" --> read_lines["🔄 Recorrer Líneas del Archivo Plano"]
    
    read_lines --> check_level{"¿Detecta Nivel 1, 2 o 3?"}
    check_level -- "Nivel 1 (Padre)" --> set_parent["📌 Registrar Nodo Padre y Asignar a Sesión"]
    check_level -- "Nivel 2 (Hijo)" --> set_child["📌 Registrar Nodo Hijo e Heredar Nodo Padre"]
    check_level -- "Nivel 3 (Posición)" --> set_item["📌 Vincular Posición con Nodos Padre e Hijo"]
    
    set_parent --> write_row["💾 Escribir Fila Estandarizada en Archivo Intermedio"]
    set_child --> write_row
    set_item --> write_row
    
    write_row --> has_more{"¿Existen Más Líneas por Procesar?"}
    has_more -- "Sí" --> read_lines
    has_more -- "No" --> end_ok["🔴 Fin: Parsing SJ1 Completado Exitosamente"]
```

---
#### 9.9.3 Descripción Detallada del Proceso Paso a Paso

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `input#csv` | Adjunto de Archivo | Seleccionar Archivo Plano SAP | Carga el archivo `.txt` o `.csv` desde el equipo local. |
| `btnProcesar` | Botón de Acción | Procesar Archivo con Dashboard | Desencadena la subida SJ1, parsing jerárquico y refresco masivo. |
| `div#contProgres` | Indicador de Avance | Porcentaje de Procesamiento | Visualiza en gráfico circular el avance de la ingesta. |

### 9.3.2 Campos y Datos de Negocio

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| 1 | Indicador de Nivel | Numérico (1, 2, 3) | Determina si la fila representa un Padre (1), Hijo (2) o Posición (3). |
| 2 | Código Elemento PEP Padre | Alfanumérico | Identificador del proyecto macro en SAP. |
| 3 | Código Elemento PEP Hijo | Alfanumérico | Identificador de subproyecto o fase en SAP. |
| 4..17 | Posiciones Presupuestarias y Montos | Alfanumérico / Decimal | Importe asignado, grafo, fecha de registro y estado. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
|---|---|---|---|
| `alert_error` | Notificación Modal | Contenido de archivo no válido, valide el contenido y vuelva a intentarlo. | Se activa si el número de columnas tabuladas es diferente a 17. |
| `alert_success` | Notificación Modal | Carga exitosa de archivo SAP. | Confirma la generación del archivo jerárquico normalizado. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| E-01 | Archivo corrupto o sin formato tabulado | Detener el procesamiento y cancelar la importación. | `MSG-ERR-FORMAT-INVALID` |
| E-02 | Falla de permisos de archivo en servidor | Notificar error al administrador de sistema. | `MSG-ERR-FILE-PERMISSION` |

---
#### 9.9.4 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Criterio de Aceptación |
|---|---|---|
| **RN-FIJ-030** | Estructura Estricta SJ1 | Todo archivo de ingesta inicial debe contar exactamente con 17 columnas tabuladas. |
| **RN-FIJ-031** | Reconstrucción de Jerarquía | Los nodos de nivel 3 deben heredar obligatoriamente las claves de nivel 1 y 2 activos. |

---
#### 9.9.5 Especificación Técnica y Backend

- **Endpoint REST:** `POST /upsf1v2`
- **Controlador:** `C_tranferencia_sap_fija_v2::uploadSj1()`
- **Método Parser:** `readFileSapFija($inputFile, $outputFile)`
- **Estructura Interna:** Recorrido `fgets` y `preg_split("/[\t]/")`.

---
#### 9.9.6 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción |
|:---:|:---:|:---:|---|
| `1.0.0` | 2026-09-26 | Especialista CoE Docs-as-Code | Especificación formal 1:1 del flujo de ingesta y parsing SJ1. |