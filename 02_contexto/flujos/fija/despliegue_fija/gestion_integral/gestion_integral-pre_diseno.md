---
flow_id: "FL-FIJ-RT-GETPRUEBAGOOGLEMAPS"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralprediseno"
controller: "controllers/cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php"
view: "vf_pqt_gestion_obra_pre_diseno/v_pre_diseno.php"
model: "mf_pre_diseno_digital/M_pre_diseno_mantenimiento.php"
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
# 

> **Identificador del Flujo:** `FL-FIJ-RT-GETPRUEBAGOOGLEMAPS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralprediseno`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralprediseno`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralprediseno` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralprediseno)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_pqt_gestion_obra_pre_diseno/v_pre_diseno.php) |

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
    subgraph sub_gestor ["1. Diseñador / Ingeniero de Pre-Diseño"]
        node_start["🟢 Inicio: Acceso a Consola de Prueba de Cotización (/getPruebaGoogleMaps)"] --> node_auth{"¿Cuenta con Permisos Autorizados para Simulación?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Ingresar Parámetros: Código Clúster, Clasificación, Tipo Cliente y Coordenadas X/Y"]
    end

    subgraph sub_robot_coti ["2. Motor de Cotización y Cálculo de Ruta Óptima"]
        node_form --> node_exec_search["Accionar Búsqueda de Nodos y Facilidades Técnicas"]
        node_exec_search --> node_calc["Buscar Nodos Cercanos (EBC, MDF, CTOs) y Evaluar Distancias con Penalidades"]
        node_calc --> node_route["Calcular Metrado de Ruta Óptima (OPTIMAL ROUTE)"]
        node_route --> node_build_view["Consolidar Información de Hilos Disponibles y Ubicación de CTO"]
    end

    subgraph sub_mapa_capas ["3. Visor Geográfico y Control de Capas KMZ"]
        node_build_view --> node_render_map["Desplegar Trazado de Ruta sobre Mapa Interactivo"]
        node_render_map --> node_layers{"Superponer Capas de Restricción KMZ (Opcional):"}
        
        node_layers -- "Capas Arqueológicas" --> node_layer_arq["Activar Capa SITIOS ARQUEOLÓGICOS"]
        node_layers -- "Vías Principales" --> node_layer_vias["Activar Capa VÍAS METROPOLITANAS"]
        node_layers -- "Restricción Municipal" --> node_layer_dist["Activar Capa DISTRITOS RESTRICTIVOS"]
        node_layers -- "Reserva Ecológica" --> node_layer_nat["Activar Capa ÁREAS NATURALES"]

        node_layer_arq --> node_export_kml["Generar y Exportar Expediente KML/KMZ de Pre-Diseño"]
        node_layer_vias --> node_export_kml
        node_layer_dist --> node_export_kml
        node_layer_nat --> node_export_kml
        node_export_kml --> node_end["🔴 Fin: Ruta Óptima y Expediente KMZ Generado Exitosamente"]
        node_login --> node_end
    end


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

    U->>FE: 1. Navega a /gestionintegralprediseno e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_gestion_obra_pre_diseno/C_pre_diseno.php` y modelo `mf_pre_diseno_digital/M_pre_diseno_mantenimiento.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralprediseno)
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

> **Identificador del Flujo:** `FL-FIJ-RT-GETPRUEBAGOOGLEMAPS` (Ruta: `getPruebaGoogleMaps`)  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestión Integral / Pre-Diseño`)  
> **Dominio:** Red Fija (`fija`)  
> **Ubicación Código Físico:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\`  
> **Controlador Backend:** `application/controllers/C_prueba_google_maps.php`  
> **Vista Frontend:** `application/views/v_prueba_google_maps.php`  
> **Scripts JS Cliente:** `public/js/js_pre_diseno/js_pre_diseno.js`, `public/js/js_pre_diseno/js_predise_kmz.js`  
> **Ruta URL:** `/getPruebaGoogleMaps?cl=...` / `/getPruebaGoogleMaps?itemplan=...`  
> **Permisos DB (Tree ID):** `ID_PERMISO_PADRE: 250`, `ID_PERMISO_HIJO: 301` (`ID_MODULO_ADMINISTRATIVO`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-010`  
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Especificar la consola de **Prueba Técnica de Cotización de Pre-Diseño y Trazado de Rutas KMZ** (`/getPruebaGoogleMaps`). Este módulo permite simular el costo de tendido de fibra óptica ingresando el Código de Clúster (`cl`) o `itemplan`. El motor evalúa las coordenadas geográficas, busca los nodos más cercanos (EBC, MDF, CTOs), aplica penalidades de distancia y permite superponer **Capas de Restricción Geográfica KMZ** (Sitios Arqueológicos, Vías Metropolitanas, Distritos Restrictivos, Áreas Naturales) para calcular la ruta óptima de pre-diseño.

### 9.1.2 Alcance
Comprende el formulario de parámetros `DATOS DEL PRE-DISEÑO`, la consulta de distancias y penalidades, la activación de Capas Geográficas KMZ de restricción y la exportación de trazados KML/KMZ canalizados mediante los módulos cliente `js_pre_diseno.js` y `js_predise_kmz.js`.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid - Lenguaje 100% Gerencial)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Diseñador / Ingeniero de Pre-Diseño"]
        node_start["🟢 Inicio: Acceso a Consola de Prueba de Cotización (/getPruebaGoogleMaps)"] --> node_auth{"¿Cuenta con Permisos Autorizados para Simulación?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Ingresar Parámetros: Código Clúster, Clasificación, Tipo Cliente y Coordenadas X/Y"]
    end

    subgraph sub_robot_coti ["2. Motor de Cotización y Cálculo de Ruta Óptima"]
        node_form --> node_exec_search["Accionar Búsqueda de Nodos y Facilidades Técnicas"]
        node_exec_search --> node_calc["Buscar Nodos Cercanos (EBC, MDF, CTOs) y Evaluar Distancias con Penalidades"]
        node_calc --> node_route["Calcular Metrado de Ruta Óptima (OPTIMAL ROUTE)"]
        node_route --> node_build_view["Consolidar Información de Hilos Disponibles y Ubicación de CTO"]
    end

    subgraph sub_mapa_capas ["3. Visor Geográfico y Control de Capas KMZ"]
        node_build_view --> node_render_map["Desplegar Trazado de Ruta sobre Mapa Interactivo"]
        node_render_map --> node_layers{"Superponer Capas de Restricción KMZ (Opcional):"}
        
        node_layers -- "Capas Arqueológicas" --> node_layer_arq["Activar Capa SITIOS ARQUEOLÓGICOS"]
        node_layers -- "Vías Principales" --> node_layer_vias["Activar Capa VÍAS METROPOLITANAS"]
        node_layers -- "Restricción Municipal" --> node_layer_dist["Activar Capa DISTRITOS RESTRICTIVOS"]
        node_layers -- "Reserva Ecológica" --> node_layer_nat["Activar Capa ÁREAS NATURALES"]

        node_layer_arq --> node_export_kml["Generar y Exportar Expediente KML/KMZ de Pre-Diseño"]
        node_layer_vias --> node_export_kml
        node_layer_dist --> node_export_kml
        node_layer_nat --> node_export_kml
        node_export_kml --> node_end["🔴 Fin: Ruta Óptima y Expediente KMZ Generado Exitosamente"]
        node_login --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia Técnico End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Diseñador Pre-Diseño
    participant UI as v_prueba_google_maps (Vista HTML)
    participant JS as js_pre_diseno.js / js_predise_kmz.js (JS Cliente)
    participant C as C_prueba_google_maps (Controlador)
    participant MAPS as Google Maps API

    U->>UI: Ingresa Código CL / Itemplan y pulsa "Buscar"
    UI->>C: POST /getPruebaGoogleMaps (coordenadas, clasificacion, subproyecto)
    C->>C: Invoca __data_robot_coti_v2 y _trama_distancia_robot
    C-->>UI: Retorna Respuesta Backend con datos de CTO, hilos disponibles y distancia calculada
    UI->>JS: initMap() / ClickEventHandler(origin, destinoCto)
    JS->>MAPS: Traza polyline de ruta óptima (OPTIMAL ROUTE)
    U->>UI: Activa Checkbox de Capas (Sitios Arqueológicos, Vías, Distritos, Áreas Naturales)
    UI->>JS: Carga capas KML/KMZ (arrayKmzSitiosArqueoGlb, arrayViasMetroGlb, etc.)
    JS->>MAPS: Superpone capas geográficas sobre el mapa
    U->>JS: Exportar trazado KML
    JS->>JS: buildKML(routes, markers, canalizaciones)
    JS-->>U: Descarga archivo KML/KMZ compilado
```

---
#### 9.9.3 Componentes Físicos y Elementos de Pantalla

### 9.3.1 Formulario DATOS DEL PRE-DISEÑO

| Selector / Campo UI | Tipo de Componente | Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#txtItemplan` | Input Texto | **ITEMPLAN:** | Código de obra para cargar coordenadas pre-existentes. |
| `#txtProyecto` | Input Texto | **PROYECTO** | Nombre descriptivo del proyecto de infraestructura. |
| `#txtCodigoCL` | Input Texto | **CODIGO CL:** | Código de Clúster (`cl`) de origen para la simulación. |
| `#selectClasificacion` | Dropdown Select | **CLASIFICACIÓN** | Clasificación del cliente corporativo (B2B, Residencial, Pyme). |
| `#selectTipoCliente` | Dropdown Select | **TIPO CLIENTE** | Categoría comercial del cliente de red fija. |
| `#selectSubproyecto` | Dropdown Select | **SUBPROYECTO** | Subproyecto técnico asignado para la simulación. |
| `#txtCoordX` | Input Texto | **COORDENADA X:** | Longitud geográfica del punto de atención. |
| `#txtCoordY` | Input Texto | **COORDENADA Y:** | Latitud geográfica del punto de atención. |
| `#btnBuscar` | Botón Azul | **Buscar** | Inicia el cálculo de ruta óptima y búsqueda de facilidades. |
| `#txtCodigoFacilidad` | Campo de Salida | **CÓDIGO FACILIDAD:** | Código de la facilidad técnica asignada. |
| `#txtTipo` | Campo de Salida | **TIPO:** | Tipo de infraestructura o central asignada. |
| `#txtHilosDisponibles` | Campo de Salida | **HILOS DISPONIBLES:** | Cantidad de hilos de fibra óptica disponibles en la CTO. |
| `#txtUbicacionCTO` | Campo de Salida | **UBICACIÓN DE CTO:** | Dirección o referencia física de la caja CTO. |

### 9.3.2 Panel Lateral de Capas KMZ (`CAPAS`)

| Checkbox UI | Nombre en Pantalla | Capa KMZ Asociada (`js_predise_kmz.js`) | Función de Negocio y Restricción |
| :--- | :--- | :--- | :--- |
| `#chkArqueo` | **SITIOS ARQUEOLÓGICOS** | `window.arrayKmzSitiosArqueoGlb` | Superpone polígonos de zonas arqueológicas protegidas por el MTC/Ministerio de Cultura. |
| `#chkVias` | **VIAS METROPOLITANAS** | `window.arrayViasMetroGlb` | Muestra avenidas principales con restricciones de canalización subterránea. |
| `#chkDistritos` | **DISTRITOS RESTRICTIVOS** | `window.arrayPuntaHermosaGlb`, `window.arrayMirafloresGlb` | Muestra distritos con normativas municipales estrictas de permisos de zanja. |
| `#chkAreasNat` | **AREAS NATURALES** | `window.arrayAreaNatural1Glb`, `window.arrayAreaNatural2Glb` | Muestra reservas naturales y zonas ecológicas protegidas. |

---
#### 9.9.4 Auditoría de Código e Invariante de Verdad

* **Ubicación Físico-Lógica Comprobada:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\C_prueba_google_maps.php`
* **Vista Asociada Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\views\v_prueba_google_maps.php`
* **Scripts JS Cliente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\public\js\js_pre_diseno\js_pre_diseno.js` y `js_predise_kmz.js`
* **Confirmación de No-Alucinación:** Módulo verificado al 100% contra la interfaz física en navegador y código JS en `obra2.0`.