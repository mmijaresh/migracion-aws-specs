---
flow_id: "FL-FIJ-RT-CARGA-ROBOT-02-RESERVAS-FO"
name: "Sub-Flujo de Ingesta Masiva de Reservas de Fibra Óptica"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/insertReservasCotizacion"
legacy_controller: "cf_cotizacion/C_carga_archivo_robot"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_cotizacion/m_carga_archivo_robot"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-carga_archivo_robot.md"
child_stories:
  - "HU-FIJ-038-02"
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
  route: "/insertReservasCotizacion"
  controller: "C_carga_archivo_robot"
  method: "insertReservasCotizacion"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Ingesta Masiva de Reservas de Fibra Óptica (`/insertReservasCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGA-ROBOT-02-RESERVAS-FO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_carga_archivo_robot.php`  
> **Permiso ID:** `291` (`Carga Cto - Robot`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/insertReservasCotizacion`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-carga_archivo_robot.md`](../cotizacion-carga_archivo_robot.md)  
> **Historias Hijas:** `HU-FIJ-038-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar la ingesta masiva de **Rollos de Reserva de Fibra Óptica (Reservas FO)** desde la pestaña `#masivo_reserva` de la consola de Carga Archivo Robot. Este subproceso permite a los operadores procesar archivos CSV descargados con el patrón `FP_RESERVADO_SI2-`, extraer geometrías espaciales de reserva (coordenadas POINT de longitud y latitud), calcular los hilos ópticos disponibles y vacantes, depurar el inventario previo en `reservas_ubicacion` y asentar el registro histórico en `log_reserva_masivo` para viabilizar la adjudicación de capacidad en ampliaciones de red.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Robot RPA Perfil Operador Robot Ingesta [105] | Administrador [Perfil Administrador] | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Pestaña Reservas FO (`#masivo_reserva`)** | **A / R** | C | I | **S** (Verifica autorización y renderiza vista) |
| **2. Ingesta de Archivo de Reservas (`FP_RESERVADO_SI2-`)** | **A / R** | I | I | **S** (Valida formato y consistencia de archivo) |
| **3. Extracción de Geometrías y Cálculo de Hilos** | I | **A** | C | **S** (Parsea coordenadas y cuantifica capacidad de reserva) |
| **4. Persistencia en `reservas_ubicacion` y Log** | I | **A** | I | **S** (Ejecuta reemplazo atómico y asienta bitácora) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Usuario con perfil Operador RPA o Administrador y Permiso DB `291`.
2. **Nomenclatura Obligatoria de Archivo:** El archivo a procesar debe coincidir con el patrón de extracción cartográfica `FP_RESERVADO_SI2-*.csv`.
3. **Estructura Geoespacial:** Coordenadas en formato geográfico válido y campos de terminal, cable y capacidad de reserva presentes.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **DELETE** | `reservas_ubicacion` | Limpieza del inventario previo de reservas para actualización integral. |
| **INSERT** | `reservas_ubicacion` | Inserción en bloque de las reservas de fibra óptica validadas. |
| **INSERT** | `log_reserva_masivo` | Registro inmutable de auditoría con fecha, usuario y resultado de la ingesta. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga, Parseo de Geometría y Actualización de Reservas FO
1. **Acceso:** El operador se ubica en la pestaña `#masivo_reserva`.
2. **Selección del Archivo:** Carga el archivo CSV correspondiente al patrón `FP_RESERVADO_SI2-`.
3. **Parseo y Extracción Espacial:** El motor backend lee el insumo, extrae las coordenadas geográficas de los puntos de reserva y cuantifica los hilos disponibles.
4. **Persistencia Atómica:** Depura el repositorio de reservas previas, inserta el nuevo dataset en `reservas_ubicacion` y asienta el evento en `log_reserva_masivo`.
5. **Confirmación:** La plataforma actualiza el porcentaje de avance y emite la notificación de resultado exitoso.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Operador selecciona Pestaña Reservas FO"] --> nodo_valida_sesion{"¿Sesión activa y perfil autorizado?"}
    
    nodo_valida_sesion -- "No" --> nodo_err_auth["🔴 Acceso denegado o sesión expirada"]
    nodo_valida_sesion -- "Sí" --> nodo_adjunta_csv["Adjuntar archivo CSV de reservas"]
    
    nodo_adjunta_csv --> nodo_eval_patron{"¿Archivo cumple patrón FP_RESERVADO_SI2-?"}
    nodo_eval_patron -- "No" --> nodo_err_patron["🔴 Nombre de archivo no reconocido"]
    
    nodo_eval_patron -- "Sí" --> nodo_extrae_geom["Extraer coordenadas geográficas y calcular hilos"]
    nodo_extrae_geom --> nodo_purga_previo["Depurar inventario previo en reservas_ubicacion"]
    
    nodo_purga_previo --> nodo_inserta_lote["Insertar lote de reservas validadas"]
    nodo_inserta_lote --> nodo_registra_log["Asentar registro de auditoría en log_reserva_masivo"]
    
    nodo_registra_log --> nodo_notifica_ok["🟢 Confirmar carga exitosa de reservas de fibra"]
    nodo_notifica_ok --> nodo_fin["🟢 Fin: Inventario de Reservas FO actualizado"]
    
    nodo_err_auth --> nodo_fin_err["🔴 Fin con Observaciones"]
    nodo_err_patron --> nodo_fin_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador RPA / Administrador Perfil Operador Robot Ingesta [105] / Perfil Administrador TDP [4]
    participant UI as Consola Web (#masivo_reserva)
    participant BE as Orquestador Backend HubLean
    participant DB as Repositorio Base de Datos

    Operador->>UI: 1. Selecciona pestaña Reservas FO y adjunta archivo CSV
    Operador->>UI: 2. Confirma procesamiento masivo
    UI->>BE: 3. Transmitir archivo de reservas
    BE->>BE: 4. Validar patrón de nombre y estructura de coordenadas
    BE->>DB: 5. Depurar inventario previo en reservas_ubicacion
    DB-->>BE: 6. Depuración confirmada
    BE->>DB: 7. Inserción masiva de reservas de fibra óptica
    DB-->>BE: 8. Registros insertados
    BE->>DB: 9. Insertar auditoría en log_reserva_masivo
    DB-->>BE: 10. Auditoría guardada
    BE-->>UI: 11. Responder confirmación de proceso exitoso
    UI-->>Operador: 12. Notificar actualización de reservas completada
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#fileReserva` | Input de Archivo | Seleccionar Archivo Reservas | Permite seleccionar el archivo CSV con los rollos de reserva de fibra. |
| `#btnUploadReserva` | Botón de Acción | Cargar Reservas FO | Dispara la validación y procesamiento de las reservas. |
| `#progressBarReserva` | Barra de Progreso | Progreso de Ingesta | Exhibe el avance de parseo y persistencia de las reservas. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_carga_archivo_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_carga_archivo_robot.php`
- **Operaciones:**
  - `insertReservasCotizacion()`: Orquesta la recepción del archivo de reservas.
  - `m_carga_archivo_robot -> insertReservaMasivo()`: Ejecuta la depuración y carga en `reservas_ubicacion`.
  - `m_carga_archivo_robot -> log_reserva_masivo()`: Registra el evento de auditoría de reservas.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-FIJ-801` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones | Su sesión ha caducado. Vuelva a iniciar sesión. |
| **Patrón Inválido** | `MSG-FIJ-806` | `Nombre de archivo no coincide con patrón de reservas` | Validación Funcional | Cancela la carga | No se encontró archivo para actualizar. |
| **Archivo Vacío** | `MSG-FIJ-807` | `Sin archivo adjunto` | Validación Funcional | Bloquea la ejecución | Seleccione un archivo válido de reservas. |
| **Fallo en Base de Datos** | `MSG-FIJ-808` | `Fallo de persistencia transaccional del lote` | Base de Datos | Emite alerta y revierte lote | ERROR AL INGRESAR LA CTO. |
| **Ingesta Exitosa** | `MSG-FIJ-809` | `Lote de reservas procesado exitosamente` | Gestión de Operaciones | Notifica éxito operacional | Se ingresaron las reservas correctamente. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exige autenticación activa y perfil autorizado.
* **`RN-GLO-002` (Trazabilidad y Auditoría):** Asienta obligatoriamente el resultado de cada carga en `log_reserva_masivo`.
* **`RN-FIJ-001` (Inmutabilidad de Red):** Las reservas actualizadas se referencian a los terminales y cables correspondientes.
* **`RN-FIJ-015` (Integridad Atómica de Lote):** La sustitución del catálogo de reservas se ejecuta en bloque.
* **`RN-FIJ-018` (Consistencia Geoespacial):** Las coordenadas de las reservas deben ubicarse en zonas con trazado de red existente.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga Transaccional y Cálculo de Hilos de Reservas de Fibra Óptica [HU-FIJ-038-02]
* **Propósito Operativo:** Procesar e incorporar de manera masiva los puntos de reserva de fibra óptica de la red fija, calculando su capacidad de hilos y georreferencia para viabilizar derivaciones de servicio en cotizaciones automáticas.
* **Criterios de Entrada:** Usuario con perfil Operador RPA o Administrador con permiso asignado. Archivo CSV bajo el patrón `FP_RESERVADO_SI2-`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Nomenclatura y Estructura:** Comprueba el patrón de archivo y la presencia de cabeceras geoespaciales.
  - **Eje 2: Depuración y Persistencia Masiva:** Limpia el catálogo activo en `reservas_ubicacion` e inserta el lote de reservas actualizado.
  - **Eje 3: Registro de Auditoría:** Almacena el resultado y metadatos de la operación en `log_reserva_masivo`.
* **Resultado y Efecto de Negocio:** Disponibilidad de reservas de fibra cuantificadas para optimizar el tendido en nuevas obras sin sobredimensionar infraestructura.
* 📌 **Traza Legacy de Verificación:** Método `insertReservasCotizacion()` en `C_carga_archivo_robot.php` y modelo `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Motor de Cotización de Red Fija:** Evalúa la proximidad a reservas existentes para abaratar costos de empalme.
2. **Módulo de Mantenimiento Preventivo:** Consulta la disponibilidad de hilos de reserva para atención de averías.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Ingesta Exitosa de Reservas de Fibra Óptica
* **Dado que** el Operador RPA selecciona un archivo CSV con patrón `FP_RESERVADO_SI2-` en la pestaña de reservas,
* **Cuando** confirma el procesamiento masivo,
* **Entonces** el sistema actualiza `reservas_ubicacion`, asienta la auditoría en `log_reserva_masivo` y notifica: `"Se ingresaron las reservas correctamente."`.

#### Escenario 2: Rechazo por Nombre de Archivo No Conforme
* **Dado que** el operador intenta subir un archivo cuyo nombre no coincide con el patrón requerido,
* **Cuando** el sistema evalúa la nomenclatura,
* **Entonces** detiene el proceso y emite el mensaje: `"No se encontró archivo para actualizar."`.

---
