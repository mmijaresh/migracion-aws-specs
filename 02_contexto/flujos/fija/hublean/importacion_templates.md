---
flow_id: "FLUJO-HUB-007"
name: "Flujo Oficial de Negocio: Ingesta e Importación Masiva de Templates Excel"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-082"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "registrar_presupuestal"
  permission_db_id: 394
  controller: "controllers/cf_hublean_presupuestal/C_hublean_presupuestal_registrar.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-010"
---

# Flujo Oficial de Negocio: Ingesta e Importación Masiva de Templates Excel (`registrar_presupuestal`)

> **Identificador del Flujo:** `FLUJO-HUB-007`  
> **Propósito:** Gestión, validación estructural e ingesta masiva de archivos y plantillas Excel de control presupuestal y órdenes de compra en la plataforma HubLean.  
> **Ruta Legacy de Acceso:** `registrar_presupuestal` (Permiso DB: 394 - Importación de Templates Presupuestales)  
> **Dominio:** Red Fija / Gestión Presupuestal HubLean (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Permitir a los analistas de **Presupuesto y Control Operacional** procesar la ingesta y carga masiva de archivos de plantillas Excel para la inicialización y actualización de expedientes presupuestales, órdenes de compra y validaciones de datos en la plataforma HubLean.

### 1.2 Alcance
Aplica a la selección, verificación sintáctica de estructura de columnas, carga de archivos y generación de tablas resumen de resultados procesados desde la consola `registrar_presupuestal`.

### 1.3 Matriz RACI

| Actividad Operativa / Fase | Administrador Presupuestal | Supervisor de Obra / Coordinador | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Selección y Carga de Archivo Excel** | **A / R** | I | **S** |
| **2. Validación de Formato y Estructura de Plantilla** | I | I | **A / R** |
| **3. Procesamiento Transaccional de Registros** | I | I | **A / R** |
| **4. Visualización de Grilla de Resultados** | **A / R** | C | **S** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `394` (Importación de Templates Presupuestales) asignado en su rol RBAC.
* **Formato de Archivo:** Libros de trabajo en formato Microsoft Excel (.xlsx / .xls) conformes con la distribución de cabeceras requerida.

### 2.2 Catálogos de Dominio
* **Catálogo de Estados de Procesamiento:**
  - `PROCESADO CONFORME`
  - `OBSERVADO / CON ERRORES`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Carga de Templates Presupuestales
1. **Acceso a la Consola:** El operador ingresa a través de la ruta `registrar_presupuestal` con Permiso DB `394`.
2. **Selección de Archivo:** En el panel de carga, el usuario adjunta el archivo Excel correspondiente mediante el control de selección.
3. **Validación de Estructura:** El sistema inspecciona que las columnas obligatorias del libro de cálculo cumplan estrictamente con la plantilla oficial (`RN-FIJ-010`).
4. **Ejecución de Ingesta:** El operador pulsa `#btnProcesarPresupuestal` para procesar la transacción y alimentar las tablas operativas correspondientes.
5. **Presentación de Resultados:** El sistema renderiza una grilla resumen con el desglose de registros procesados satisfactoriamente y los errores u observaciones detectados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_user ["Actor: Administrador Presupuestal"]
        A(["🟢 Inicio: Consola de Carga de Templates"]) --> act_cargar["📋 Carga de Vista Central (/registrar_presupuestal)"]
        act_cargar --> sel_archivo["📁 Seleccionar Archivo Excel a Ingestar (#fileArchivo)"]
        sel_archivo --> btn_procesar["⚙️ Ejecutar Procesamiento de Plantilla (#btnProcesarPresupuestal)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Backend & Motor de Ingesta)"]
        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 394"}
        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]
        val_rbac -- "Autorizado" --> form_ready["📄 Despliegue de Panel de Carga"]
        form_ready --> sel_archivo

        btn_procesar --> val_file{"❓ ¿Archivo Presente y Formato Válido?"}
        val_file -- "No" --> err_file["⚠️ Alerta: Seleccione un archivo Excel válido"]
        val_file -- "Sí" --> val_cols{"❓ ¿Estructura de Columnas Conforme?"}
        val_cols -- "Discrepancia" --> err_cols["🔴 Notificación: Estructura de columnas no coincide"]
        val_cols -- "Conforme" --> proc_ingesta["💾 Ingesta y Persistencia de Registros en Base de Datos"]
        proc_ingesta --> render_res["📊 Presentar Tabla Resumen de Resultados"]
        render_res --> proc_audit["📝 Registro de Auditoría Transaccional"]
    end

    proc_audit --> F(["🔴 Fin de Operación"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Administrador Presupuestal
    participant UI as Consola Web (v_hublean_presupuestal_registrar)
    participant CTRL as Controlador C_hublean_presupuestal_registrar
    participant MDL as Modelo Presupuestal Registrar
    participant DB as Base de Datos Aurora

    U->>UI: 1. Navega a registrar_presupuestal
    UI->>CTRL: 2. Petición de acceso a consola
    CTRL->>CTRL: 3. Valida Permiso DB 394 asignado
    alt Sin Permiso RBAC 394
        CTRL-->>UI: Bloqueo y redirección a login
    else Con Permiso RBAC 394
        CTRL-->>UI: Renderiza vista de importación de templates
    end

    U->>UI: 4. Adjunta archivo Excel y pulsa Procesar (#btnProcesarPresupuestal)
    UI->>CTRL: 5. Envía archivo de plantilla para ingesta
    CTRL->>CTRL: 6. Validar extensión y estructura de cabeceras
    alt Archivo inválido o columnas no conformes
        CTRL-->>UI: Notifica mensaje de error estructural
    else Estructura Válida
        CTRL->>MDL: 7. Ingestar y persistir registros de la plantilla
        MDL->>DB: 8. Persistencia masiva en tablas de control
        DB-->>MDL: 9. Confirmación de guardado
        MDL-->>CTRL: 10. Resumen de registros insertados y omitidos
        CTRL-->>UI: 11. Renderiza grilla con resultados de la carga
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#fileArchivo` | Selector de Archivo | Input File | Permite seleccionar el archivo de plantilla Excel local. |
| `#btnProcesarPresupuestal` | Botón de Acción | Disparador de Carga | Valida el archivo adjunto y dispara la ingesta masiva. |
| `#tblResultados` | Grilla de Resultados | Resumen de Carga | Muestra los registros procesados, alertas y estado de ingesta. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado sin Permiso DB 394 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a inicio de sesión | Redirección automática a Login (`redirect('login')`) |
| Archivo de plantilla no seleccionado | `MSG-FIJ-002` | `Missing Required File` | Presupuesto / Operaciones | Bloqueo en interfaz con alerta | "Debe seleccionar un archivo Excel para continuar" |
| Estructura de columnas no coincide con plantilla oficial | `MSG-FIJ-003` | `Invalid Columns Template` | Presupuesto / Operaciones | Cancelación de procesamiento | "El archivo cargado no coincide con el formato oficial de columnas" |
| Sesión de usuario expirada | `MSG-FIJ-004` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 394 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Auditoría Delta de Parámetros | Toda ingesta masiva de archivos genera un registro de auditoría. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-010` | Validación Estructural de Plantillas | El archivo Excel debe respetar rigurosamente la secuencia y nombre de columnas. | CARGADO | VALIDADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta e Importación Masiva de Templates Excel [HU-FIJ-082]
* **Propósito Operativo:** Administrar, validar y procesar la importación masiva de plantillas de cálculo en formato Excel para la gestión presupuestal y control de órdenes de compra en HubLean, garantizando la verificación estructural de cabeceras y reportando el balance de procesamiento.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `394`. Archivo Excel cargado a través de `#fileArchivo` y confirmación de procesamiento.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `394` para acceso y procesamiento (`RN-GLO-001`).
  - Inspección de cabeceras y estructura de columnas obligatorias (`RN-FIJ-010`).
  - Ingesta transaccional en base de datos.
  - Registro de auditoría transaccional con usuario, nombre de archivo y fecha (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Base de datos presupuestal alimentada masivamente y visualización de la grilla de balance con el detalle de registros conformes y observados.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_hublean_presupuestal/C_hublean_presupuestal_registrar.php` (`index`, `registrarPresupuestal`, `cargarExcelDashboardOc`, `tablaResultado`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos cargados a través de estos templates alimentan directamente los tableros ejecutivos de control presupuestal, monitoreo de órdenes de compra y valorizaciones de obras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el administrador cuenta con Permiso DB `394`, *cuando* adjunta una plantilla Excel conforme y pulsa Procesar, *entonces* el sistema ingesta los registros, almacena la auditoría y despliega la tabla resumen con el balance satisfactorio.
* **Escenario de Excepción / Bloqueo:** *Dado que* el archivo cargado no contiene las columnas esperadas, *cuando* el usuario presiona Procesar, *entonces* el sistema bloquea la ingesta y notifica la incompatibilidad de formato sin alterar los registros existentes.
