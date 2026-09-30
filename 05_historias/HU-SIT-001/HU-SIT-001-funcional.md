---
id: HU-SIT-001-funcional
title: Especificación Funcional -- Consulta y Listado de Códigos Únicos en Grilla Principal
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
  - empresas
prerequisites: []
applicable_business_rules:
  - RN-GLO-002
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-007
  - RN-SIT-008
status: Ready_for_Development
priority: High
---

# HU-SIT-001 -- Especificación Funcional
## Consulta y Listado de Códigos Únicos en Grilla Principal

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-001`
* **Módulo:** CÓDIGOS ÚNICOS (`Inicio / Código Unicos` - `/uniquecodes/`)
* **Roles Autorizados:** Gestor de Operaciones, Gestor de Implementación, Administrador de Red, Usuario de Contratista (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR`, `ROLE_EECC`, `ROLE_ADMIN`) con permiso `Visualizar Codigo Unico`.
* **Propósito:** Proveer la interfaz central de consulta y visualización del inventario de sitios y estaciones de telecomunicaciones, permitiendo búsquedas rápidas, filtrado dinámico multicriterio en dos modalidades (compacta y expandida), presentación paginada y segregación estricta de visibilidad según la empresa asignada al usuario.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Ingreso al Módulo Códigos Únicos (/uniquecodes)"]) --> ValidaPermiso{"¿Tiene permiso 'Visualizar Codigo Unico'? (RN-SIT-001)"}
    
    ValidaPermiso -- "No" --> AccesoDenegado["Bloqueo de pantalla: HTTP 403 (MSG-SIT-ERR-009)"]
    AccesoDenegado --> FinError(["🔴 Fin: Acceso denegado"])
    
    ValidaPermiso -- "Sí" --> SegregaEmpresa["Aplicar segregación por Empresa (RN-SIT-005)"]
    SegregaEmpresa --> CargaGrilla["Cargar primeros 10 registros y resumen de paginación"]
    CargaGrilla --> ModalidadFiltro{"¿El usuario pulsa ': MÁS' para expandir?"}
    
    ModalidadFiltro -- "No (Modo Compacto)" --> InputCompacto["Buscar por multiselección de Códigos o Nombre de Estación"]
    ModalidadFiltro -- "Sí (Modo Expandido)" --> InputExpandido["Completar filtros: Tipo, Estado, Operatividad, Renta, Fechas Tráfico/PES"]
    
    InputCompacto --> ClicFiltrar["Clic en botón 'FILTRAR'"]
    InputExpandido --> ClicFiltrar
    
    ClicFiltrar --> EvaluaResultados{"¿Existen sitios coincidentes?"}
    
    EvaluaResultados -- "No" --> GrillaVacia["Mostrar fila de estado vacío (MSG-INF-SIT-001)"]
    GrillaVacia --> FinConsulta(["🔴 Fin de consulta"])
    
    EvaluaResultados -- "Sí" --> PresentaData["Presentar tabla paginada con badges de Estado y Operatividad (RN-SIT-002)"]
    PresentaData --> NavegacionPaginada["Navegar entre páginas o abrir menú 'Acción (⋮)' por sitio"]
    NavegacionPaginada --> FinConsulta
```

---

## 3. Dinámica de Pantalla y Controles de Interfaz

### 3.1 Barra de Herramientas y Filtros de Búsqueda
La cabecera superior admite dos modalidades de visualización alternadas mediante el botón **`: MÁS`**:

#### A. Modalidad Compacta (Vista por Defecto)
1. **Códigos Únicos:** Campo con lista desplegable multiselección que permite seleccionar uno o varios códigos de sitio a la vez (ej: `PI00900`, `AR00864`).
2. **Nombre Estación:** Campo de texto libre para buscar por coincidencias parciales del nombre asignado al sitio (ej: `LA_TORRE`, `OCONA`).
3. **Botón `: MÁS`:** Alterna a la vista completa de filtros avanzados.
4. **Botón `FILTRAR`:** Ejecuta la búsqueda aplicando los filtros ingresados y reinicia la paginación a la página 1.
5. **Botones de Cabecera:** Botón `NUEVO` (alta de sitio), botón primario `EXCEL` y botón `...` (exportación CSV).

#### B. Modalidad Expandida (Filtros Avanzados)
Al pulsar `: MÁS`, se despliegan criterios combinatorios adicionales:
1. **Tipo de Estación:** Selector desplegable con el catálogo oficial (`EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`).
2. **Estado Sitio:** Condición administrativa global del sitio (`Activo` / `Inactivo`).
3. **Operatividad Sitio:** Condición técnica del servicio (`Operativo` / `Inoperativo`).
4. **Renta:** Filtro por tipología de canon de arrendamiento (`Con renta[infra]`, `Con renta[piso]`, `Sin renta[infra]`, `Sin renta[piso]`).
5. **Fecha Tráfico y Casilla "Fecha Tráfico (Nulos)":** Selector de calendario para filtrar por fecha de encendido de tráfico. Al activar la casilla de nulos, el calendario se bloquea y se filtran sitios que aún no cursan tráfico (`RN-SIT-008`).
6. **Fecha P.E.S y Casilla "Fecha P.E.S (Nulos)":** Selector de fecha para Puesta en Servicio. La casilla de nulos bloquea el selector y filtra sitios sin fecha P.E.S.
7. **Disolución Contractual:** Selector con catálogo de causales de término (`Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`).
8. **Propietario Servicio:** Selector de entidad prestadora (ej: `TDP`, terceros).

---

## 4. Grilla de Resultados y Navegación Paginada

### 4.1 Columnas de la Tabla
1. **Acción (`⋮`):** Menú contextual por fila que expone las opciones autorizadas para cada sitio:
   * *Ver Detalle:* Abre la ficha técnica completa del sitio (`HU-SIT-002`).
   * *Ver Log de Código:* Historial de auditoría.
   * *Editar Código:* Edición de atributos (`HU-SIT-004`).
2. **Código Únicos:** Identificador nacional unívoco del sitio (ej: `PI00900`).
3. **Tipo de Estación:** Tipología constructiva y funcional (`EBC`, `HBTS`).
4. **Nombre de Estación:** Denominación toponímica asignada (`LA_TORRE_REEM`).
5. **Estado Global:** Indicador visual de condición administrativa (`ACTIVO` en verde / `INACTIVO` en rojo).
6. **Operatividad Global:** Indicador visual de disponibilidad técnica (`OPERATIVO` en verde / `INOPERATIVO` en rojo).
7. **Estado Req. Alta:** Estado del ciclo de vida del alta (`en-proceso-bs`, `por-asignar`, `finalizado-implementacion`).

### 4.2 Controles de Paginación
* Presenta bloques de 10 registros por vista.
* Controles de navegación hacia la izquierda (`←`) y hacia la derecha (`→`).
* Leyenda de paginación que indica página actual frente al total de páginas y número total de sitios coincidentes (ej: *17,898 registros / 1,790 páginas*).

---

## 5. Reglas de Negocio Funcionales

1. **`RN-GLO-002` (Autenticación Obligatoria):** Solo usuarios con credenciales activas acceden a la grilla.
2. **`RN-SIT-001` (Permiso Base `Visualizar Codigo Unico`):** Requerido para consultar la pantalla y cargar los datos.
3. **`RN-SIT-002` (Ortogonalidad de Estados):** `Estado Global` y `Operatividad Global` son dimensiones independientes. Un sitio puede ser válidamente `Activo/Inoperativo` o `Inactivo/Inoperativo`.
4. **`RN-SIT-005` (Segregación por Empresa):** Usuarios de empresas contratistas externas solo visualizan sitios correspondientes a su empresa; usuarios de planta interna visualizan el catálogo completo.
5. **`RN-SIT-006` (Unicidad de Código):** Cada código devuelto identifica un único emplazamiento físico a nivel nacional.
6. **`RN-SIT-007` (Persistencia y Combinatoria de Filtros):** Los filtros aplicados en el panel expandido se combinan con lógica booleana `AND` y preservan su valor durante la paginación.
7. **`RN-SIT-008` (Búsqueda de Fechas Nulas):** El marcado de casillas de fechas nulas excluye automáticamente valores con fecha y deshabilita los calendarios.

---

## 6. Catálogo de Mensajes al Usuario

* `MSG-INF-SIT-001`: *"No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados."*
* `MSG-ERR-SIT-001`: *"Ocurrió un error inesperado al consultar los sitios de inventario. Por favor, reintente en unos instantes."*
* `MSG-INF-SIT-002`: *"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."*
* `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para ejecutar esta acción."*

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD)

### Escenario Funcional 1: Búsqueda combinada con filtros expandidos y fechas nulas
* **Dado que** el gestor pulsa `: MÁS` y activa el panel completo de filtros
* **Cuando** selecciona Tipo = "EBC", Estado = "Activo", Operatividad = "Operativo" y marca "Fecha Tráfico (Nulos)"
* **Y** presiona `FILTRAR`
* **Entonces** el calendario de fecha de tráfico se desactiva
* **Y** la grilla muestra en la página 1 las estaciones coincidentes sin fecha de tráfico registrada.

### Escenario Funcional 2: Búsqueda sin resultados coincidentes
* **Dado que** el usuario ingresa un código inexistente en el filtro (ej: `ZZ99999`)
* **Cuando** hace clic en `FILTRAR`
* **Entonces** la tabla despliega el mensaje informativo `MSG-INF-SIT-001` y el contador de páginas refleja 0.

### Escenario Funcional 3: Segregación automática para contratistas externas
* **Dado que** un usuario de una empresa colaboradora contratista inicia sesión
* **Cuando** visualiza la grilla de Códigos Únicos
* **Entonces** la consulta queda restringida automáticamente a los sitios asociados a su empresa (`RN-SIT-005`).

---

## 8. Evidencias Visuales de Referencia

* **Filtros Expandidos (`: MÁS`):** [`assets/consulta_codigos_unicos_expandido.png`](assets/consulta_codigos_unicos_expandido.png)
* **Filtros Colapsados (Modo Compacto):** [`assets/consulta_codigos_unicos_colapsado.png`](assets/consulta_codigos_unicos_colapsado.png)
* **Menú de Acciones por Sitio (`⋮`):** [`assets/consulta_codigos_unicos_acciones_por_sitio.png`](assets/consulta_codigos_unicos_acciones_por_sitio.png)
