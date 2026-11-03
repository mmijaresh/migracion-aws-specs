---
flow_id: "FL-FIJ-RT-CARGA-ROBOT-03-EBC-CELULAR"
name: "Sub-Flujo de Ingesta Masiva de Estaciones Base Celular (EBC)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/insertEbcCotizacion"
legacy_controller: "cf_cotizacion/C_carga_archivo_robot"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_cotizacion/m_carga_archivo_robot"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-carga_archivo_robot.md"
child_stories:
  - "HU-FIJ-038-03"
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
  route: "/insertEbcCotizacion"
  controller: "C_carga_archivo_robot"
  method: "insertEbcCotizacion"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Ingesta Masiva de Estaciones Base Celular - EBC (`/insertEbcCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGA-ROBOT-03-EBC-CELULAR`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_carga_archivo_robot.php`  
> **Permiso ID:** `291` (`Carga Cto - Robot`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/insertEbcCotizacion`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-carga_archivo_robot.md`](../cotizacion-carga_archivo_robot.md)  
> **Historias Hijas:** `HU-FIJ-038-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y controlar la ingesta masiva de **Estaciones Base Celular (EBC)** desde la pestaña `#masivo_ebc` de la consola de Carga Archivo Robot. Este subproceso permite registrar y mantener actualizado el inventario geoespacial de sitios móviles, torres y nodos celulares interconectados con la red fija, facilitando la depuración y persistencia por lotes en `ebc_ubicacion` para viabilizar cotizaciones de enlaces de transmisión, fibra óptica de transporte y coubicación de infraestructura móvil.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Robot RPA Perfil Operador Robot Ingesta [105] | Administrador [Perfil Administrador] | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Pestaña EBC Celular (`#masivo_ebc`)** | **A / R** | C | I | **S** (Verifica autorización y renderiza vista) |
| **2. Carga de Archivo de Nodos EBC** | **A / R** | I | I | **S** (Valida formato y campos requeridos) |
| **3. Procesamiento y Depuración de Inventario EBC** | I | **A** | C | **S** (Ejecuta depuración previa e inserción en `ebc_ubicacion`) |
| **4. Confirmación y Reporte Operativo** | **R** | I | I | **S** (Emite mensaje de éxito y actualiza métricas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Usuario con perfil Operador RPA o Administrador con Permiso DB `291`.
2. **Estructura de Archivo:** Formato tabular con campos obligatorios: `CODIGO_EBC`, `NOMBRE_ESTACION`, `LONGITUD`, `LATITUD`, `TIPO_TORRE`, `CENTRAL_ENLACE`.
3. **Coordenadas de Precisión:** Longitud y latitud consistentes con la demarcación de zonales de red.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **DELETE** | `ebc_ubicacion` | Depuración del inventario previo de estaciones base celular para reemplazo por lote. |
| **INSERT** | `ebc_ubicacion` | Inserción masiva atómica del nuevo catálogo de estaciones base celular. |
| **SELECT** | `pqt_central` | Validación de la central MDF o cabecera a la que tributa la estación móvil. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga, Validación e Inserción Masiva de EBC
1. **Acceso a Consola:** El operador ingresa a la pestaña `#masivo_ebc`.
2. **Selección del Archivo:** Carga el archivo tabular que contiene las estaciones base celular a sincronizar.
3. **Validación de Estructura:** El sistema confirma la presencia de identificadores y coordenadas válidas.
4. **Reemplazo Transaccional:** Ejecuta la purga previa en `ebc_ubicacion` y realiza la inserción en bloque de las estaciones.
5. **Notificación Final:** Retorna el resultado del procesamiento y la cantidad de nodos actualizados.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Operador selecciona Pestaña EBC Celular"] --> nodo_valida_sesion{"¿Sesión activa y perfil autorizado?"}
    
    nodo_valida_sesion -- "No" --> nodo_err_auth["🔴 Acceso denegado o sesión expirada"]
    nodo_valida_sesion -- "Sí" --> nodo_carga_archivo["Adjuntar archivo tabular de estaciones base celular"]
    
    nodo_carga_archivo --> nodo_eval_archivo{"¿Archivo con estructura y peso válido?"}
    nodo_eval_archivo -- "No" --> nodo_err_file["🔴 Archivo no seleccionado o estructura corrupta"]
    
    nodo_eval_archivo -- "Sí" --> nodo_purga_previo["Depurar catálogo previo en ebc_ubicacion"]
    nodo_purga_previo --> nodo_inserta_lote["Insertar lote de registros de estaciones EBC"]
    
    nodo_inserta_lote --> nodo_eval_resultado{"¿Persistencia en base de datos conforme?"}
    nodo_eval_resultado -- "Fallo" --> nodo_err_db["🔴 Error al registrar estaciones EBC"]
    nodo_eval_resultado -- "Éxito" --> nodo_notifica_ok["🟢 Confirmar carga exitosa de estaciones EBC"]
    
    nodo_notifica_ok --> nodo_fin["🟢 Fin: Inventario EBC Celular actualizado"]
    nodo_err_auth --> nodo_fin_err["🔴 Fin con Observaciones"]
    nodo_err_file --> nodo_fin_err
    nodo_err_db --> nodo_fin_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador RPA / Administrador Perfil Operador Robot Ingesta [105] / Perfil Administrador TDP [4]
    participant UI as Consola Web (#masivo_ebc)
    participant BE as Orquestador Backend HubLean
    participant DB as Repositorio Base de Datos

    Operador->>UI: 1. Selecciona pestaña EBC y adjunta archivo tabular
    Operador->>UI: 2. Confirma carga masiva
    UI->>BE: 3. Transmitir archivo de estaciones EBC
    BE->>BE: 4. Validar sesión activa y contenido tabular
    BE->>DB: 5. Depurar catálogo previo en ebc_ubicacion
    DB-->>BE: 6. Purga confirmada
    BE->>DB: 7. Inserción masiva de estaciones base celular
    DB-->>BE: 8. Registros insertados
    BE-->>UI: 9. Responder confirmación de proceso exitoso
    UI-->>Operador: 10. Desplegar notificación de actualización de EBC
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#fileEbc` | Input de Archivo | Seleccionar Archivo EBC | Permite seleccionar el archivo con las estaciones celulares a registrar. |
| `#btnUploadEbc` | Botón de Acción | Cargar Archivo EBC | Inicia la validación e inserción en base de datos. |
| `#progressBarEbc` | Barra de Progreso | Progreso de Ingesta | Informa el avance porcentual del procesamiento. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_carga_archivo_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_carga_archivo_robot.php`
- **Operaciones:**
  - `insertEbcCotizacion()`: Maneja la recepción del archivo de estaciones celulares.
  - `m_carga_archivo_robot -> insertEbcEdifMasivo()`: Ejecuta la depuración y carga por lotes en `ebc_ubicacion`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-FIJ-801` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones | Su sesión ha caducado. Vuelva a iniciar sesión. |
| **Archivo No Informado** | `MSG-FIJ-807` | `Sin archivo adjunto` | Validación Funcional | Bloquea la ejecución | Seleccione un archivo válido para procesar. |
| **Fallo en Base de Datos** | `MSG-FIJ-810` | `Fallo de persistencia transaccional del lote` | Base de Datos | Emite alerta y revierte lote | ERROR AL INGRESAR LA EBC. |
| **Ingesta Exitosa** | `MSG-FIJ-811` | `Lote de EBC procesado exitosamente` | Gestión de Operaciones | Notifica éxito operacional | Se ingresaron las EBCs correctamente. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exige autenticación activa y perfil asignado.
* **`RN-GLO-002` (Auditoría de Ingestas):** Cada carga masiva debe registrar usuario y fecha.
* **`RN-FIJ-001` (Identificación Unívoca de Estaciones):** Cada código de EBC debe corresponder unívocamente a un nodo de red celular.
* **`RN-FIJ-015` (Integridad Atómica de Lote):** La persistencia reemplaza íntegramente el inventario de estaciones.
* **`RN-FIJ-018` (Consistencia Geoespacial):** Las coordenadas deben asociarse a centrales operativas válidas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva y Enlace Territorial de Estaciones Base Celular (EBC) [HU-FIJ-038-03]
* **Propósito Operativo:** Administrar la carga masiva y sincronización del inventario de estaciones base celular en la red fija para viabilizar la cotización automatizada de enlaces de transmisión y transporte.
* **Criterios de Entrada:** Usuario con perfil Operador RPA o Administrador con permiso asignado. Archivo tabular estructurado de estaciones celulares.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Estructural:** Verifica cabeceras, códigos EBC y coordenadas geográficas.
  - **Eje 2: Reemplazo Transaccional:** Limpia el catálogo en `ebc_ubicacion` y ejecuta la inserción masiva.
  - **Eje 3: Confirmación Operativa:** Cuantifica los registros persistidos y notifica el resultado.
* **Resultado y Efecto de Negocio:** Nodos móviles y estaciones base celular disponibles para cruces de factibilidad y tendido de fibra hacia sitios celulares.
* 📌 **Traza Legacy de Verificación:** Método `insertEbcCotizacion()` en `C_carga_archivo_robot.php` y modelo `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Cotización de Enlaces Móviles / Transporte:** Provee la ubicación exacta de estaciones base para calcular la ruta óptica de acceso.
2. **Consola de Gestión de Proyectos Móviles:** Consulta el inventario de EBCs para planificar coubicaciones.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Exitosa de Estaciones Base Celular
* **Dado que** el Operador RPA selecciona un archivo tabular de estaciones base celular en la pestaña correspondiente,
* **Cuando** confirma el procesamiento masivo,
* **Entonces** el sistema actualiza `ebc_ubicacion` y notifica: `"Se ingresaron las EBCs correctamente."`.

#### Escenario 2: Bloqueo por Archivo No Adjuntado
* **Dado que** el operador intenta cargar sin haber seleccionado un archivo,
* **Cuando** el sistema procesa la petición,
* **Entonces** interrumpe el flujo y emite: `"Seleccione un archivo válido para procesar."`.

---
