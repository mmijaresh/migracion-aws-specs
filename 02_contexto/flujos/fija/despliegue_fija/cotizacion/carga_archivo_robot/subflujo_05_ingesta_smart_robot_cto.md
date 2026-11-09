---
flow_id: "FL-FIJ-RT-CARGA-ROBOT-05-SMART-ROBOT-CTO"
name: "Sub-Flujo de Cruce Inteligente y Fusión Smart Robot CTO"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/insert_smart_cto"
legacy_controller: "cf_cotizacion/C_carga_archivo_robot"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_cotizacion/m_carga_archivo_robot"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-carga_archivo_robot.md"
child_stories:
  - "HU-FIJ-038-05"
participants:
  - "OPERADOR ROBOT RPA Perfil Operador Robot Ingesta [105]"
  - "ADMINISTRADOR [Perfil Administrador]"
  - "GESTOR DE OBRA Perfil Gestor de Cotizaciones / TDP [92]"
  - "VALIDADOR PQT Perfil Jefatura Regional [51]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-018"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "carga_masiva", "robot"]
legacy_trace:
  route: "/insert_smart_cto"
  controller: "C_carga_archivo_robot"
  method: "insert_smart_cto"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Cruce Inteligente y Fusión Smart Robot CTO (`/insert_smart_cto`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGA-ROBOT-05-SMART-ROBOT-CTO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_carga_archivo_robot.php`  
> **Permiso ID:** `291` (`Carga Cto - Robot`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/insert_smart_cto`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-carga_archivo_robot.md`](../cotizacion-carga_archivo_robot.md)  
> **Historias Hijas:** `HU-FIJ-038-05`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar el procesamiento algorítmico y fusión de datos de terminales ópticos inteligentes (**Smart Robot CTO**) desde la pestaña `#masivo_cto_edif_prueba` de la consola de Carga Archivo Robot. Este subproceso permite a los operadores de RPA ejecutar simulaciones avanzadas de factibilidad técnica, limpiando la mesa de trabajo temporal (`/MesaTrabajo/LimpiarSmart`), cargando planillas de detalle de hilos, cables y estados de ocupación en `a_carga_ftp_smart`, y fusionando los resultados hacia `a_carga_ftp_fusion` para alimentar el motor de auto-cotización de enlaces y acometidas de alta complejidad.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Robot RPA Perfil Operador Robot Ingesta [105] | Administrador [Perfil Administrador] | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Smart Robot (`#masivo_cto_edif_prueba`)** | **A / R** | C | I | **S** (Verifica perfil y renderiza mesa de trabajo) |
| **2. Limpieza de Mesa de Trabajo (`/MesaTrabajo/LimpiarSmart`)** | **A / R** | I | I | **S** (Depura datasets temporales en base de datos) |
| **3. Carga y Parseo de Planilla Smart CTO** | **A / R** | I | I | **S** (Descarta cabeceras e inserta en `a_carga_ftp_smart`) |
| **4. Fusión Algorítmica y Consolidación en `a_carga_ftp_fusion`** | I | **A** | C | **S** (Calcula ocupación, puertos libres y consolida) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Usuario con perfil Operador RPA o Administrador y Permiso DB `291`.
2. **Estructura Tabular Smart:** Archivo CSV o plano estructurado con información detallada de hilos, cables, estados y coordenadas geográficas.
3. **Depuración Previa Obligatoria:** Ejecución de la limpieza de la mesa de trabajo antes de iniciar un nuevo ciclo de fusión.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **DELETE** | `a_carga_ftp_smart` | Purga del buffer temporal de ingesta de hilos y terminales smart. |
| **INSERT** | `a_carga_ftp_smart` | Ingesta masiva del insumo tabular omitiendo las cabeceras de metadatos. |
| **INSERT / SELECT** | `a_carga_ftp_fusion` | Fusión algorítmica consolidada de terminales, ocupación y capacidad total. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Limpieza, Carga y Fusión Smart Robot CTO
1. **Acceso:** El operador ingresa a la pestaña `#masivo_cto_edif_prueba`.
2. **Depuración de Mesa:** Acciona el comando de limpieza para vaciar tablas intermedias (`/MesaTrabajo/LimpiarSmart`).
3. **Carga de Archivo Smart:** Selecciona y sube el archivo de detalle de hilos y terminales.
4. **Parseo y Carga en Buffer:** El sistema descarta las líneas iniciales de cabecera y puebla `a_carga_ftp_smart`.
5. **Fusión Algorítmica:** El motor de base de datos consolida la información calculando puertos libres, ocupación y tecnología hacia `a_carga_ftp_fusion`.
6. **Notificación Final:** Emite confirmación de procesamiento exitoso con el resumen de la fusión.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Operador accede a Pestaña Smart Robot CTO"] --> nodo_valida_sesion{"¿Sesión activa y perfil autorizado?"}
    
    nodo_valida_sesion -- "No" --> nodo_err_auth["🔴 Acceso denegado o sesión expirada"]
    nodo_valida_sesion -- "Sí" --> nodo_limpia_mesa["Ejecutar limpieza de mesa de trabajo temporal"]
    
    nodo_limpia_mesa --> nodo_carga_archivo["Adjuntar archivo tabular Smart CTO"]
    nodo_carga_archivo --> nodo_eval_archivo{"¿Archivo conforme con estructura de hilos?"}
    nodo_eval_archivo -- "No" --> nodo_err_file["🔴 Archivo corrupto o no seleccionado"]
    
    nodo_eval_archivo -- "Sí" --> nodo_inserta_smart["Cargar datos tabulares en tabla intermedia a_carga_ftp_smart"]
    nodo_inserta_smart --> nodo_fusiona_datos["Ejecutar procedimiento de consolidación en a_carga_ftp_fusion"]
    
    nodo_fusiona_datos --> nodo_eval_fusion{"¿Fusión y cruce algorítmico conforme?"}
    nodo_eval_fusion -- "Fallo" --> nodo_err_db["🔴 Error en procedimiento de fusión"]
    nodo_eval_fusion -- "Éxito" --> nodo_notifica_ok["🟢 Confirmar fusión Smart Robot CTO exitosa"]
    
    nodo_notifica_ok --> nodo_fin["🟢 Fin: Fusión de terminales completada"]
    nodo_err_auth --> nodo_fin_err["🔴 Fin con Observaciones"]
    nodo_err_file --> nodo_fin_err
    nodo_err_db --> nodo_fin_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador RPA / Administrador Perfil Operador Robot Ingesta [105] / Perfil Administrador TDP [4]
    participant UI as Consola Web (#masivo_cto_edif_prueba)
    participant BE as Orquestador Backend HubLean
    participant DB as Repositorio Base de Datos

    Operador->>UI: 1. Selecciona pestaña Smart Robot CTO y solicita limpiar mesa
    UI->>BE: 2. Petición de limpieza de datos temporales
    BE->>DB: 3. Depurar tablas de trabajo smart
    DB-->>BE: 4. Limpieza confirmada
    BE-->>UI: 5. Mesa de trabajo lista para nueva ingesta
    Operador->>UI: 6. Adjunta archivo Smart CTO y confirma procesamiento
    UI->>BE: 7. Transmitir archivo tabular
    BE->>DB: 8. Cargar datos en tabla intermedia a_carga_ftp_smart
    DB-->>BE: 9. Registros cargados
    BE->>DB: 10. Ejecutar consolidación hacia a_carga_ftp_fusion
    DB-->>BE: 11. Fusión completada
    BE-->>UI: 12. Responder resultado exitoso
    UI-->>Operador: 13. Mostrar confirmación de fusión Smart CTO
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#fileSmartCto` | Input de Archivo | Seleccionar Archivo Smart | Permite seleccionar el archivo con el detalle de hilos y CTOs. |
| `#btnClearSmart` | Botón de Acción | Limpiar Mesa de Trabajo | Ejecuta la purga de los datasets temporales en base de datos. |
| `#btnUploadSmart` | Botón de Acción | Procesar Smart Robot CTO | Inicia la carga en buffer y la posterior fusión algorítmica. |
| `#progressBarSmart` | Barra de Progreso | Progreso de Fusión | Muestra visualmente el estado del cruce de datos. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_carga_archivo_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_carga_archivo_robot.php`
- **Operaciones:**
  - `clear_smart_cto()`: Orquesta la purga de datos intermedios.
  - `insert_smart_cto()`: Carga el archivo en `a_carga_ftp_smart`.
  - `m_carga_archivo_robot -> clearSmartData()`: Realiza la consolidación cruzada hacia `a_carga_ftp_fusion`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-FIJ-801` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones | Su sesión ha caducado. Vuelva a iniciar sesión. |
| **Archivo No Seleccionado** | `MSG-FIJ-807` | `Sin archivo adjunto` | Validación Funcional | Bloquea la ejecución | Seleccione un archivo válido para procesar. |
| **Fallo en Limpieza** | `MSG-FIJ-814` | `Fallo en depuración de mesa de trabajo` | Base de Datos | Emite alerta preventiva | No se pudo inicializar la mesa de trabajo temporal. |
| **Fallo en Fusión** | `MSG-FIJ-815` | `Fallo en procedimiento de consolidación` | Base de Datos | Revierte transacción y emite alerta | ERROR AL FUSIONAR DATOS SMART CTO. |
| **Fusión Exitosa** | `MSG-FIJ-816` | `Fusión algorítmica concluida exitosamente` | Gestión de Operaciones | Notifica éxito operativo | Proceso Smart Robot CTO completado exitosamente. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exige autenticación activa y perfil autorizado.
* **`RN-GLO-002` (Trazabilidad y Auditoría):** Asienta registro de usuario y fecha en cada corrida de fusión.
* **`RN-FIJ-001` (Identificación Unívoca de Terminales):** Preserva la coherencia entre el código de terminal y sus hilos ópticos.
* **`RN-FIJ-015` (Integridad Atómica de Lote):** La consolidación hacia la tabla de fusión se ejecuta de forma consistente y atómica.
* **`RN-FIJ-018` (Consistencia Geoespacial):** Verifica la correspondencia de coordenadas y centrales en cada punto de fusión.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Fusión y Cruce Inteligente Algorítmico Smart Robot CTO [HU-FIJ-038-05]
* **Propósito Operativo:** Administrar la depuración temporal, ingesta masiva de hilos y terminales, y ejecución del algoritmo de fusión de red para simular disponibilidad y costos automáticos de fibra óptica.
* **Criterios de Entrada:** Usuario con perfil Operador RPA o Administrador con permiso asignado. Archivo tabular estructurado Smart CTO.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Preparación y Limpieza de Mesa:** Ejecuta la purga previa de datasets intermedios en base de datos.
  - **Eje 2: Ingesta en Buffer Intermedio:** Carga los registros descartando metadatos irrelevantes en `a_carga_ftp_smart`.
  - **Eje 3: Consolidación y Fusión de Capacidad:** Calcula disponibilidad neta de puertos y consolida hacia `a_carga_ftp_fusion`.
* **Resultado y Efecto de Negocio:** Base de datos consolidada con capacidades reales de bornas para decisiones automatizadas de factibilidad y cotización expedita.
* 📌 **Traza Legacy de Verificación:** Métodos `insert_smart_cto()` y `clear_smart_cto()` en `C_carga_archivo_robot.php`, modelo `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Motor de Cotización Sisegos / Corporativo:** Utiliza `a_carga_ftp_fusion` para responder cotizaciones en segundos sin requerir visita de campo.
2. **Algoritmos de Calibración RPA:** Emplean los datos consolidados para afinar la precisión del auto-costeo.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Limpieza y Fusión Smart Exitosa
* **Dado que** el Operador RPA limpia la mesa de trabajo y carga una planilla conforme de Smart CTO,
* **Cuando** confirma el procesamiento de fusión en el sistema,
* **Entonces** el sistema puebla `a_carga_ftp_smart`, consolida en `a_carga_ftp_fusion` y notifica: `"Proceso Smart Robot CTO completado exitosamente."`.

#### Escenario 2: Bloqueo por Archivo Inexistente
* **Dado que** el operador intenta ejecutar el cruce sin adjuntar un archivo,
* **Cuando** el sistema procesa la solicitud,
* **Entonces** interrumpe el flujo y muestra: `"Seleccione un archivo válido para procesar."`.

---
