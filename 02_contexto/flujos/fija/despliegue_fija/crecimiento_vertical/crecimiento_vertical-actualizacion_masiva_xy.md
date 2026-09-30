---
flow_id: "FL-FIJ-RT-CRECIMIENTO_VERTICAL_ACTUALIZACION_MASIVA_XY"
name: "Flujo Oficial de Actualización Masiva de Coordenadas XY - Crecimiento Vertical"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 349
route: "/cargarCoordXY"
controller: "controllers/cf_tranferencias/C_cargar_archivo_coordenada.php"
view: "vf_tranferencias/v_cargar_archivo_coordenada.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-047"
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
---

# Flujo Oficial de Actualización Masiva de Coordenadas XY - Crecimiento Vertical

> **Identificador del Flujo:** `FL-FIJ-RT-CRECIMIENTO_VERTICAL_ACTUALIZACION_MASIVA_XY`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_tranferencias/C_cargar_archivo_coordenada.php`  
> **Permiso ID:** `349` | **Ruta:** `/cargarCoordXY`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Actualización Masiva de Coordenadas XY - Crecimiento Vertical** (`/cargarCoordXY`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_tranferencias/C_cargar_archivo_coordenada.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/cargarCoordXY` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/cargarCoordXY)** | **A / R** | C | I | **C** (Valida Permiso 349) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_tranferencias/C_cargar_archivo_coordenada.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_tranferencias/v_cargar_archivo_coordenada.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |


## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Carga Masiva de Coordenadas (Permiso DB 349)"] --> B["Descargar Plantilla de Ejemplo de Coordenadas (.xlsx)"]
    B --> C["Seleccionar y Cargar Archivo de Coordenadas"]
    C --> D["Acción: Procesar Data de Coordenadas"]
    
    D --> E{"¿Pasa Validaciones de Formato y Dominio?"}
    E -- No --> F["⚠️ Presentar Registros con Error (Coordenada Fuera de Rango / No es CV o OP)"]
    E -- Sí --> G["✅ Presentar Vista Previa de Registros Válidos a Actualizar"]
    
    G --> H["Acción: Confirmar y Actualizar Coordenadas"]
    H --> I["Asignación Automática de Central Cercana e Inyección de Coordenadas XY"]
    I --> J["🔴 Fin de Actualización Masiva"]


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_tranferencias/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_tranferencias/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /cargarCoordXY e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_tranferencias/C_cargar_archivo_coordenada.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/cargarCoordXY)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/cargarCoordXY`  
> **ID Permiso DB:** `349` (`Actualizacion Masiva XY`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_cargar_archivo_coordenada.php` (`application/controllers/cf_tranferencias/`)  
> **Vista Física UI:** `v_cargar_archivo_coordenada.php` (`application/views/vf_tranferencias/`)  
> **Estado Operativo:** `DISPONIBLE EN MENÚ / CLASIFICADO LEGACY`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente línea a línea en controlador y vista physical)

#### 9.9.1 Objetivo y Alcance

Permitir la actualización masiva de coordenadas geográficas de precisión (Longitud X, Latitud Y WGS84) para Obras de **Cableado de Edificios (Crecimiento Vertical - Proyecto 4)** y **Obras Públicas (Proyecto 21)** mediante la carga de un archivo en formato hoja de cálculo (.xls / .xlsx).

Aunque la georreferenciación también puede realizarse interactivamente predio por predio en la Consola de Gestión (`/banEditCV`), esta opción se mantiene accesible en el menú de navegación para el procesamiento de lotes masivos de obras.

#### 9.9.2 Diagrama de Flujo de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Carga Masiva de Coordenadas (Permiso DB 349)"] --> B["Descargar Plantilla de Ejemplo de Coordenadas (.xlsx)"]
    B --> C["Seleccionar y Cargar Archivo de Coordenadas"]
    C --> D["Acción: Procesar Data de Coordenadas"]
    
    D --> E{"¿Pasa Validaciones de Formato y Dominio?"}
    E -- No --> F["⚠️ Presentar Registros con Error (Coordenada Fuera de Rango / No es CV o OP)"]
    E -- Sí --> G["✅ Presentar Vista Previa de Registros Válidos a Actualizar"]
    
    G --> H["Acción: Confirmar y Actualizar Coordenadas"]
    H --> I["Asignación Automática de Central Cercana e Inyección de Coordenadas XY"]
    I --> J["🔴 Fin de Actualización Masiva"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `download/modelos/ejemplo_coord_x_y.xlsx` | Enlace / Descarga | `Aquí (Ejemplo de Estructura)` | Permite descargar la plantilla oficial con la plantilla de columnas (`ITEMPLAN`, `LONGITUD`, `LATITUD`). |
| `#archivo` | Selector de Archivo | `Seleccione el archivo de excel a cargar` | Permite adjuntar el archivo local en formato `.xls` o `.xlsx`. |
| `#btnProcesar` | Botón de Acción | `Procesar Data` | Inicia la validación del contenido del archivo y genera la tabla de vista previa. |
| `#btnUpdate` | Botón de Acción | `Actualizar` | Confirma y aplica la inyección masiva de coordenadas en las obras válidas. |
| `#loadGif1` | Indicador Visual | `Indicador de Carga` | Muestra la animación de procesamiento durante la validación o actualización. |

### 9.3.2 Campos y Datos de Negocio (Grilla de Previsualización `#data-table`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| Columna 1 | `#` | Numérico | Correlativo consecutivo del registro analizado en la hoja de cálculo. |
| Columna 2 | `ITEMPLAN` | Texto (Código) | Código único identificador del Itemplan de la obra. |
| Columna 3 | `LONGITUD (x)` | Numérico Decimal | Coordenada X WGS84. Debe estar comprendida en el rango de cobertura peruana (`-68` a `-81`). |
| Columna 4 | `LATITUD (y)` | Numérico Decimal | Coordenada Y WGS84 del predio o punto de acceso. |
| Columna 5 | `ESTADO` | Texto (Estado) | Resultado de la validación: `ok` (Válido) o `error` (Rechazado). |
| Columna 6 | `COMENTARIO` | Texto (Detalle) | Motivo de aprobación (`CABLEADO EDIFICIOS (CV)`) o causa de rechazo de la fila. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
|---|---|---|---|
| `#divTablaResult` | Panel / Contenedor | `Se muestran la cantidad de registros a actualizar (N)` | Muestra el resumen cuantitativo de registros aptos para actualización. |
| Alert Excepción | Alerta de Sistema | `Se actualizó correctamente Coordenadas !!` | Confirmación exitosa de la inyección de coordenadas en la base de datos. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-XY-001` | El Itemplan no corresponde a Cableado Edificios (Proyecto 4) ni Obras Públicas (Proyecto 21). | Fila marcada en estado `error`. | `NO ES CABLEADO EDIFICIO(CV) O OBRA PUBLICA` |
| `EXC-XY-002` | La coordenada X (Longitud) se encuentra fuera del rango geográfico `-68` a `-81`. | Fila marcada en estado `error`. | `COORDENADA FUERA DE RANGO` |
| `EXC-XY-003` | Campos de Longitud (X) o Latitud (Y) vacíos o nulos. | Fila marcada en estado `error`. | `COORDENADA INVALIDA` |
| `EXC-XY-004` | Código de Itemplan inexistente o no proporcionado en la fila. | Fila marcada en estado `error`. | `ITERMPLAN INVALIDO` |

#### 9.9.4 Puntos de Integración y Reglas de Negocio Vinculadas

1. **Restricción de Dominio de Proyecto:**  
   La actualización masiva de coordenadas XY aplica exclusivamente a obras asociadas a los proyectos de **Cableado Edificios (CV - ID 4)** y **Obras Públicas (OP - ID 21)**.

2. **Cálculo de Central Cercana Geográfica:**  
   Al confirmar la actualización de coordenadas (`/updateCoordenada`), el sistema calcula automáticamente la nodo/central más cercana al punto $(X, Y)$ para asociar la infraestructura de red adecuada a la obra.

#### 9.9.5 Reglas de Negocio Catalogadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso y Autorización por Perfil RBAC (Permiso DB `349`).
- `RN-FIJ-035`: Validación Geográfica de Coordenadas WGS84 e Inyección de Nodo Central Cercano.