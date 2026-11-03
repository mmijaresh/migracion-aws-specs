---
flow_id: "FL-FIJ-RT-CARGA-ROBOT-01-CTO-EXTERIOR"
name: "Sub-Flujo de Ingesta Masiva de Cajas Terminales Ópticas (CTO Exterior)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/insertCtoCotizacion"
legacy_controller: "cf_cotizacion/C_carga_archivo_robot"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_cotizacion/m_carga_archivo_robot"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-carga_archivo_robot.md"
child_stories:
  - "HU-FIJ-038-01"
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
  route: "/insertCtoCotizacion"
  controller: "C_carga_archivo_robot"
  method: "insertCtoCotizacion"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Ingesta Masiva de Cajas Terminales Ópticas - CTO Exterior (`/insertCtoCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGA-ROBOT-01-CTO-EXTERIOR`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_carga_archivo_robot.php`  
> **Permiso ID:** `291` (`Carga Cto - Robot`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/insertCtoCotizacion`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-carga_archivo_robot.md`](../cotizacion-carga_archivo_robot.md)  
> **Historias Hijas:** `HU-FIJ-038-01`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y controlar la ingesta masiva de **Cajas Terminales Ópticas en Planta Externa (CTO Exterior)** desde la pestaña `#masivo_cto` de la consola de Carga Archivo Robot. Este subproceso permite a los operadores de RPA y gestores de red cargar planillas estructuradas con el inventario de bornas y terminales exteriores (postes y cámaras), ejecutar la depuración y reemplazo atómico del inventario en `cto_ubicacion`, validar la asignación de tecnología, capacidad de puertos (ocupados/libres) y coordenadas geográficas de precisión (WGS84) para alimentar el motor de cotización automática.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Robot RPA Perfil Operador Robot Ingesta [105] | Administrador [Perfil Administrador] | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Pestaña CTO Exterior (`#masivo_cto`)** | **A / R** | C | I | **S** (Verifica perfil de carga y renderiza formulario) |
| **2. Selección y Carga de Planilla de Terminales** | **A / R** | I | I | **S** (Valida formato CSV/Excel y existencia de archivo) |
| **3. Procesamiento y Depuración de Inventario CTO** | I | **A** | C | **S** (Ejecuta purga y persistencia atómica en `cto_ubicacion`) |
| **4. Notificación y Reporte de Ingesta** | **R** | I | I | **S** (Emite respuesta de éxito y actualiza métricas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Usuario con sesión corporativa vigente y Permiso DB `291` (`Carga Cto - Robot`).
2. **Formato de Insumo:** Archivo tabular con columnas obligatorias: `ID_TERMINAL`, `CODIGO_TERMINAL`, `LONGITUD`, `LATITUD`, `OCUPADOS`, `LIBRES`, `TOTAL`, `UBICACION`.
3. **Coordenadas Geoespaciales:** Coordenadas de longitud y latitud dentro de la cobertura nacional válida.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **DELETE** | `cto_ubicacion` | Purga previa del inventario de CTOs exteriores para reemplazo por lote. |
| **INSERT** | `cto_ubicacion` | Inserción masiva atómica del nuevo lote de terminales ópticos exteriores. |
| **SELECT** | `pqt_central` | Validación relacional de centrales de cabecera asociadas a las coordenadas. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga, Validación e Inserción Masiva de CTO Exterior
1. **Acceso y Selección:** El operador se posiciona en la pestaña `#masivo_cto` del módulo de carga robot.
2. **Carga del Archivo:** Selecciona el archivo tabular de CTOs y acciona el botón de procesamiento.
3. **Validación Previa:** El sistema verifica que el archivo no esté vacío y que contenga las cabeceras requeridas.
4. **Reemplazo Transaccional:** El motor backend ejecuta la depuración del inventario anterior y registra en bloque los nuevos terminales en `cto_ubicacion`.
5. **Confirmación al Usuario:** El sistema retorna la confirmación del número de registros incorporados satisfactoriamente.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Operador selecciona Pestaña CTO Exterior"] --> nodo_valida_sesion{"¿Sesión activa y perfil autorizado?"}
    
    nodo_valida_sesion -- "No" --> nodo_err_auth["🔴 Acceso denegado o sesión expirada"]
    nodo_valida_sesion -- "Sí" --> nodo_carga_archivo["Adjuntar archivo tabular de terminales CTO"]
    
    nodo_carga_archivo --> nodo_eval_archivo{"¿Archivo con formato y peso válido?"}
    nodo_eval_archivo -- "No" --> nodo_err_file["🔴 Error en archivo o estructura vacía"]
    
    nodo_eval_archivo -- "Sí" --> nodo_inicia_tx["Iniciar procesamiento atómico en base de datos"]
    nodo_inicia_tx --> nodo_purga_previo["Depurar inventario previo en cto_ubicacion"]
    nodo_purga_previo --> nodo_inserta_lote["Insertar lote de registros de terminales CTO"]
    
    nodo_inserta_lote --> nodo_eval_resultado{"¿Persistencia en bloque conforme?"}
    nodo_eval_resultado -- "Fallo" --> nodo_err_db["🔴 Error al registrar terminales CTO"]
    nodo_eval_resultado -- "Éxito" --> nodo_confirma_ok["🟢 Notificar carga exitosa de terminales CTO"]
    
    nodo_confirma_ok --> nodo_fin["🟢 Fin: Inventario CTO Exterior actualizado"]
    nodo_err_auth --> nodo_fin_err["🔴 Fin con Observaciones"]
    nodo_err_file --> nodo_fin_err
    nodo_err_db --> nodo_fin_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador RPA / Administrador Perfil Operador Robot Ingesta [105] / Perfil Administrador TDP [4]
    participant UI as Consola Web (#masivo_cto)
    participant BE as Orquestador Backend HubLean
    participant DB as Repositorio Base de Datos

    Operador->>UI: 1. Selecciona pestaña CTO Exterior y adjunta archivo
    Operador->>UI: 2. Pulsa botón de procesamiento masivo
    UI->>BE: 3. Transmitir archivo de terminales CTO
    BE->>BE: 4. Validar sesión activa y formato tabular
    BE->>DB: 5. Depurar inventario previo en cto_ubicacion
    DB-->>BE: 6. Purga confirmada
    BE->>DB: 7. Inserción masiva del lote de terminales CTO
    DB-->>BE: 8. Registros insertados satisfactoriamente
    BE-->>UI: 9. Responder resultado exitoso de la operación
    UI-->>Operador: 10. Desplegar notificación de confirmación de carga
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#fileCto` | Input de Archivo | Seleccionar Archivo CTO | Permite seleccionar el archivo tabular con los terminales exteriores. |
| `#btnUploadCto` | Botón de Acción | Cargar Archivo CTO | Desencadena la transmisión y procesamiento de la planilla. |
| `#progressBarCto` | Barra de Progreso | Progreso de Carga | Informa visualmente el avance porcentual del procesamiento. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_carga_archivo_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_carga_archivo_robot.php`
- **Operaciones:**
  - `insertCtoCotizacion()`: Procesa la ingesta masiva de terminales CTO.
  - `m_carga_archivo_robot -> insertCtoMasivo()`: Ejecuta la depuración y carga por lotes en `cto_ubicacion`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-FIJ-801` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige a pantalla de login | Su sesión ha caducado. Vuelva a iniciar sesión. |
| **Perfil Sin Autorización** | `MSG-FIJ-802` | `Perfil sin autorización para carga CTO` | Seguridad y Accesos | Deniega la ejecución | Acceso denegado: Se requiere perfil autorizado de carga robot. |
| **Archivo No Seleccionado** | `MSG-FIJ-803` | `Sin archivo adjunto` | Validación Funcional | Bloquea el procesamiento | Seleccione un archivo para procesar. |
| **Fallo en Base de Datos** | `MSG-FIJ-804` | `Fallo de persistencia transaccional del lote` | Base de Datos | Emite alerta y cancela carga | ERROR AL INGRESAR LA CTO. |
| **Carga Concluida** | `MSG-FIJ-805` | `Lote de CTO procesado exitosamente` | Gestión de Operaciones | Notifica éxito operativo | Se ingresaron las CTOs correctamente. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** La ingesta masiva de terminales requiere autenticación activa y perfil asignado.
* **`RN-GLO-002` (Auditoría de Ingestas):** Cada carga masiva de terminales debe registrar usuario responsable y fecha de ejecución.
* **`RN-FIJ-001` (Identificación Unívoca de Terminales):** Cada borna o terminal CTO debe tener un identificador alfanumérico irrepetible.
* **`RN-FIJ-015` (Integridad Atómica de Lote):** La persistencia se realiza como un reemplazo integral garantizando coherencia en la red.
* **`RN-FIJ-018` (Consistencia Geoespacial):** Las coordenadas registradas deben localizarse dentro de los límites territoriales operados.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva y Georreferenciación de Cajas Terminales Ópticas (CTO Exterior) [HU-FIJ-038-01]
* **Propósito Operativo:** Administrar la carga masiva y reemplazo del inventario de terminales ópticos exteriores (CTO) en infraestructura aérea y subterránea para alimentar el algoritmo de cotización automática de Red Fija.
* **Criterios de Entrada:** Usuario con perfil Operador RPA o Administrador con permiso asignado. Archivo tabular estructurado de terminales CTO.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Estructural:** Comprueba la presencia de campos mandatorios y consistencia de coordenadas.
  - **Eje 2: Reemplazo Transaccional:** Depura el catálogo activo en `cto_ubicacion` y realiza la inserción en bloque del nuevo dataset.
  - **Eje 3: Confirmación Operativa:** Valida la cantidad de registros insertados y genera el reporte de carga.
* **Resultado y Efecto de Negocio:** Inventario de terminales CTO exterior sincronizado para análisis de cobertura y cálculo inmediato de factibilidad técnica.
* 📌 **Traza Legacy de Verificación:** Método `insertCtoCotizacion()` en `C_carga_archivo_robot.php` y modelo `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Motor de Cotización Automática Robot:** Utiliza `cto_ubicacion` para calcular la distancia al terminal más cercano.
2. **Consola de Cobertura de Red:** Consulta los terminales actualizados para visualización cartográfica en visor.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Exitosa de Lote de Terminales CTO Exterior
* **Dado que** el Operador RPA accede a la pestaña CTO Exterior con un archivo tabular conforme de terminales,
* **Cuando** confirma la carga masiva en el sistema,
* **Entonces** el sistema depura los registros previos, inserta el nuevo inventario en `cto_ubicacion` y notifica: `"Se ingresaron las CTOs correctamente."`.

#### Escenario 2: Bloqueo por Archivo Inexistente o Vacío
* **Dado que** el operador acciona el botón de carga sin haber seleccionado un archivo,
* **Cuando** el sistema procesa la solicitud,
* **Entonces** interrumpe la operación y emite: `"Seleccione un archivo para procesar."`.

---
