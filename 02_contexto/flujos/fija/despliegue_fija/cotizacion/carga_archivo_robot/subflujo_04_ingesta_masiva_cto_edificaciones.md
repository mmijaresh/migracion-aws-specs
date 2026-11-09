---
flow_id: "FL-FIJ-RT-CARGA-ROBOT-04-CTO-EDIFICACIONES"
name: "Sub-Flujo de Ingesta Masiva de CTO en Edificaciones"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/insertCtoCotizacionEdif"
legacy_controller: "cf_cotizacion/C_carga_archivo_robot"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_cotizacion/m_carga_archivo_robot"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-carga_archivo_robot.md"
child_stories:
  - "HU-FIJ-038-04"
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
  route: "/insertCtoCotizacionEdif"
  controller: "C_carga_archivo_robot"
  method: "insertCtoCotizacionEdif"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Ingesta Masiva de CTO en Edificaciones (`/insertCtoCotizacionEdif`)

> **Identificador del Flujo:** `FL-FIJ-RT-CARGA-ROBOT-04-CTO-EDIFICACIONES`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_carga_archivo_robot.php`  
> **Permiso ID:** `291` (`Carga Cto - Robot`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/insertCtoCotizacionEdif`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-carga_archivo_robot.md`](../cotizacion-carga_archivo_robot.md)  
> **Historias Hijas:** `HU-FIJ-038-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-015`, `RN-FIJ-018`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar la ingesta masiva de **Cajas Terminales Ópticas en Edificaciones (CTO Edificios / Crecimiento Vertical)** desde la pestaña `#masivo_cto_edif` de la consola de Carga Archivo Robot. Este subproceso permite registrar el inventario de bornas y cajas terminales instaladas en sótanos, montantes o azoteas de inmuebles multifamiliares y condominios comerciales, depurando el inventario previo en `cto_ubicacion_edificio` e incorporando el nuevo lote para viabilizar el cálculo de factibilidad y cotización de acometidas verticales.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Operador Robot RPA Perfil Operador Robot Ingesta [105] | Administrador [Perfil Administrador] | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Pestaña CTO Edificaciones (`#masivo_cto_edif`)** | **A / R** | C | I | **S** (Verifica autorización y despliega formulario) |
| **2. Selección de Planilla de CTOs de Edificios** | **A / R** | I | I | **S** (Valida formato y campos requeridos) |
| **3. Procesamiento y Depuración de Inventario Interno** | I | **A** | C | **S** (Ejecuta purga y carga en `cto_ubicacion_edificio`) |
| **4. Notificación y Reporte de Ingesta** | **R** | I | I | **S** (Emite confirmación y actualiza indicadores) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Usuario con perfil Operador RPA o Administrador y Permiso DB `291`.
2. **Formato Tabular de Edificios:** Archivo con cabeceras requeridas: `CODIGO_EDIFICIO`, `ID_TERMINAL`, `LONGITUD`, `LATITUD`, `NIVEL_PISO`, `CAPACIDAD_TOTAL`, `PUERTOS_LIBRES`.
3. **Validación Catastral:** El código de edificio debe corresponder a un predio registrado en la cartera de Crecimiento Vertical.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **DELETE** | `cto_ubicacion_edificio` | Depuración del inventario previo de CTOs internas en edificaciones. |
| **INSERT** | `cto_ubicacion_edificio` | Inserción en bloque del catálogo de terminales ópticos en edificios. |
| **SELECT** | `pqt_central` | Validación de la central telefónica de alimentación del predio. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga, Validación e Inserción de CTO en Edificaciones
1. **Acceso a Consola:** El operador ingresa a la pestaña `#masivo_cto_edif`.
2. **Carga del Archivo:** Selecciona la planilla con los terminales internos de las edificaciones.
3. **Validación Previa:** Comprueba que el archivo no esté vacío y contenga la parametrización de predios y bornas.
4. **Reemplazo Transaccional:** Ejecuta la purga en `cto_ubicacion_edificio` y registra en bloque las nuevas terminales.
5. **Confirmación Operativa:** Despliega el mensaje con la cantidad de terminales internas incorporadas.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Operador selecciona Pestaña CTO Edificaciones"] --> nodo_valida_sesion{"¿Sesión activa y perfil autorizado?"}
    
    nodo_valida_sesion -- "No" --> nodo_err_auth["🔴 Acceso denegado o sesión expirada"]
    nodo_valida_sesion -- "Sí" --> nodo_carga_archivo["Adjuntar archivo tabular de CTO en edificios"]
    
    nodo_carga_archivo --> nodo_eval_archivo{"¿Archivo con formato y peso válido?"}
    nodo_eval_archivo -- "No" --> nodo_err_file["🔴 Archivo no seleccionado o corrupto"]
    
    nodo_eval_archivo -- "Sí" --> nodo_purga_previo["Depurar catálogo previo en cto_ubicacion_edificio"]
    nodo_purga_previo --> nodo_inserta_lote["Insertar lote de registros de terminales en edificios"]
    
    nodo_inserta_lote --> nodo_eval_resultado{"¿Persistencia en base de datos conforme?"}
    nodo_eval_resultado -- "Fallo" --> nodo_err_db["🔴 Error al registrar CTO en edificio"]
    nodo_eval_resultado -- "Éxito" --> nodo_notifica_ok["🟢 Confirmar carga exitosa de CTO en edificaciones"]
    
    nodo_notifica_ok --> nodo_fin["🟢 Fin: Inventario CTO Edificaciones actualizado"]
    nodo_err_auth --> nodo_fin_err["🔴 Fin con Observaciones"]
    nodo_err_file --> nodo_fin_err
    nodo_err_db --> nodo_fin_err
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador RPA / Administrador Perfil Operador Robot Ingesta [105] / Perfil Administrador TDP [4]
    participant UI as Consola Web (#masivo_cto_edif)
    participant BE as Orquestador Backend HubLean
    participant DB as Repositorio Base de Datos

    Operador->>UI: 1. Selecciona pestaña CTO Edificaciones y adjunta archivo
    Operador->>UI: 2. Confirma carga masiva
    UI->>BE: 3. Transmitir archivo de terminales en predios
    BE->>BE: 4. Validar sesión activa y estructura tabular
    BE->>DB: 5. Depurar inventario previo en cto_ubicacion_edificio
    DB-->>BE: 6. Purga confirmada
    BE->>DB: 7. Inserción masiva de terminales en edificaciones
    DB-->>BE: 8. Registros insertados
    BE-->>UI: 9. Responder confirmación de proceso exitoso
    UI-->>Operador: 10. Desplegar notificación de actualización de CTOs en edificios
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#fileCtoEdif` | Input de Archivo | Seleccionar Archivo CTO Edif | Permite seleccionar el archivo con los terminales en predios. |
| `#btnUploadCtoEdif` | Botón de Acción | Cargar CTO Edificaciones | Dispara la validación y carga en base de datos. |
| `#progressBarCtoEdif` | Barra de Progreso | Progreso de Ingesta | Informa visualmente el avance del procesamiento. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_carga_archivo_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_carga_archivo_robot.php`
- **Operaciones:**
  - `insertCtoCotizacionEdif()`: Procesa la ingesta masiva de terminales en edificios.
  - `m_carga_archivo_robot -> insertCtoEdifMasivo()`: Ejecuta la depuración y carga en `cto_ubicacion_edificio`.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-FIJ-801` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones | Su sesión ha caducado. Vuelva a iniciar sesión. |
| **Archivo No Adjunto** | `MSG-FIJ-807` | `Sin archivo adjunto` | Validación Funcional | Bloquea la ejecución | Seleccione un archivo válido para procesar. |
| **Fallo en Base de Datos** | `MSG-FIJ-812` | `Fallo de persistencia transaccional del lote` | Base de Datos | Emite alerta y cancela lote | ERROR AL INGRESAR LA CTO. |
| **Ingesta Exitosa** | `MSG-FIJ-813` | `Lote de CTO edificios procesado exitosamente` | Gestión de Operaciones | Notifica éxito operacional | Se ingresaron las CTOs de edificios correctamente. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exige autenticación activa y perfil autorizado.
* **`RN-GLO-002` (Trazabilidad y Auditoría):** Asienta registro de usuario y fecha en cada carga masiva.
* **`RN-FIJ-001` (Identificación Unívoca de Terminales):** Cada borna interna se asocia de forma única a su código de edificio.
* **`RN-FIJ-015` (Integridad Atómica de Lote):** La persistencia reemplaza en bloque el inventario de terminales de edificios.
* **`RN-FIJ-018` (Consistencia Geoespacial):** Las coordenadas de las CTOs deben concordar con la georreferencia del predio.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Carga y Validación Catastral de CTO en Edificaciones Multifamiliares [HU-FIJ-038-04]
* **Propósito Operativo:** Administrar la carga masiva y actualización del inventario de cajas terminales ópticas instaladas al interior de predios multifamiliares para viabilizar cotizaciones de verticalización y bucle de abonado.
* **Criterios de Entrada:** Usuario con perfil Operador RPA o Administrador con permiso asignado. Archivo tabular estructurado de terminales en edificaciones.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación Estructural y Predial:** Comprueba campos requeridos y coherencia con el código de edificio.
  - **Eje 2: Reemplazo Transaccional:** Limpia el catálogo en `cto_ubicacion_edificio` e inserta el nuevo dataset.
  - **Eje 3: Confirmación Operativa:** Verifica la cantidad de bornas incorporadas y actualiza el reporte.
* **Resultado y Efecto de Negocio:** Inventario de terminales en predios sincronizado para cálculo de cotización rápida en proyectos de Cableado de Edificios.
* 📌 **Traza Legacy de Verificación:** Método `insertCtoCotizacionEdif()` en `C_carga_archivo_robot.php` y modelo `m_carga_archivo_robot.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Cotización de Crecimiento Vertical:** Consulta `cto_ubicacion_edificio` para determinar si el edificio ya cuenta con CTO interna o si requiere instalación nueva.
2. **Consola de Agenda y Visitas:** Informa al supervisor técnico la existencia de bornas al agendar cita de validación.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Ingesta Exitosa de CTOs en Edificaciones
* **Dado que** el Operador RPA adjunta un archivo tabular de terminales en edificios en la pestaña correspondiente,
* **Cuando** confirma la carga masiva en el sistema,
* **Entonces** el sistema actualiza `cto_ubicacion_edificio` y notifica: `"Se ingresaron las CTOs de edificios correctamente."`.

#### Escenario 2: Bloqueo por Archivo No Proporcionado
* **Dado que** el operador presiona el botón de carga sin adjuntar archivo,
* **Cuando** el sistema evalúa la petición,
* **Entonces** interrumpe el procesamiento y muestra: `"Seleccione un archivo válido para procesar."`.

---
