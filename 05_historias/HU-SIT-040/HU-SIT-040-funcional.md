---
id: HU-SIT-040
title: "Especificación Funcional: Visualización, Búsqueda y Navegación del Listado Maestro de Controladores"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-040 -- Especificación Funcional: Visualización, Búsqueda y Navegación del Listado Maestro de Controladores

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-040
* **Título:** Visualización, Búsqueda y Navegación del Listado Maestro de Controladores
* **Épica:** Gestión de Catálogo Maestro de Controladores de Red Móvil (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Consulta y Edición de Celdas), HU-SIT-037 (Consulta de Modelos de Antenas)
* **Prioridad:** Media
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, incorporando acuerdos de auditoría: control de acceso restrictivo a usuarios con permiso `Editar controladores` o `Crear controladores`, búsqueda disparada exclusivamente por botón FILTRAR (tecla Enter no filtra), orden alfabético ascendente fijo sin sort interactivo y ausencia de advertencias por celdas activas en la navegación base. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la infraestructura de red celular móvil de telecomunicaciones, los controladores de radiofrecuencia actúan como nodos directores de señalización, gestión de portadoras y control de movilidad (handover) entre múltiples estaciones base y celdas del territorio nacional:
* **Controladores BSC (Base Station Controller):** Gestionan las redes 2G / GSM (ejemplos homologados: `BSC05HLV`, `BSC09HLV`, `BSC14HSI`, `BSC01HAR`).
* **Controladores RNC (Radio Network Controller):** Gobiernan las redes 3G / UMTS (ejemplos homologados: `RNC21HTR`, `RNC03HAR`, `RNC15HSI`, `RNCAQP01`).

Para la correcta configuración técnica de celdas en el inventario celular (`Cell Inventory`), los ingenieros de radiofrecuencia y planificadores deben asociar de forma unívoca cada celda operativa a su respectivo controlador maestro. La carencia de un catálogo centralizado, homologado y paginado propiciaba errores de asignación, discrepancias de nomenclatura y pérdida de visibilidad del parque de 181 controladores activos a nivel nacional.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la bandeja de **Visualización, Búsqueda y Navegación del Listado Maestro de Controladores**:
1. **Acceso Seguro RBAC:** Restricción perimetral de acceso exclusivamente a perfiles que cuenten con los permisos oficiales `Editar controladores` o `Crear controladores` (`RN-SIT-206`), protegiendo la información crítica de topología de red.
2. **Búsqueda por Coincidencia Parcial:** Filtro de cabecera por nombre accionado de manera explícita por el botón `FILTRAR` (`RN-SIT-207`), permitiendo ubicar controladores tanto por denominación exacta como por familias tecnológicas o regiones (`BSC`, `RNC`, `HLV`, `HAR`, `HSI`).
3. **Paginación Determinista y Conteo Consolidado:** Grilla de 10 registros por vista con cálculo exacto de páginas y etiqueta de totalizador (ej: `Total 181` en catálogo completo o `Total N` con filtro) (`RN-SIT-208`).
4. **Orden Alfabético Ascendente Fijo:** Ordenamiento predeterminado determinista por denominación técnica sin ordenamiento interactivo por clic en encabezado (`RN-SIT-209`).
5. **Filtro Exclusivo de Equipos Activos:** Presentación estricta de controladores con estado lógico activo (`RN-SIT-210`), garantizando que equipos dados de baja no sean seleccionados.
6. **Menú Contextual de Fila con Auto-Cierre:** Popover de acciones accesible mediante el botón `⋮` con la opción `Editar controlador` y cierre automático al hacer clic externo o presionar la tecla `Escape` (`RN-SIT-211`).
7. **Disparadores a Flujos Conexos:** Acceso directo a la creación de nuevos controladores mediante el botón `CREAR CONTROLADOR` (`HU-SIT-041`) y a la edición individual (`HU-SIT-042`).

### 2.3 Valor de Negocio y Beneficios
* **Calidad del Inventario Celular:** Disponibilidad permanente de los 181 controladores oficiales homologados para la sectorización de red.
* **Agilidad en la Operación:** Localización instantánea de controladores por prefijo o código completo en menos de 1 segundo.
* **Seguridad y Control de Acceso:** Mitigación de riesgos de alteración indebida al reservar el acceso a personal técnico autorizado.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en el Catálogo de Controladores |
| :--- | :--- | :--- |
| **Administrador / Soporte de TI** | Personal Interno | Gestiona el catálogo maestro, audita equipos y cuenta con permisos de creación y edición. |
| **Ingeniero RF / Planificador de Red** | Personal Interno Autorizado | Consulta controladores activos, verifica nomenclaturas y accede a edición si cuenta con el permiso. |
| **Contratista / Empresa Colaboradora (EECC)** | Personal Externo Autorizado | Accede a la bandeja exclusivamente si su perfil tiene asignado el permiso de edición o creación. |
| **Usuario Consulta General / Auditor Externo** | Personal Interno / Externo | No cuenta con acceso a la bandeja de controladores si carece de permisos de creación o edición. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Acceso a Bandeja `/cell-inventory/controllers`? | ¿Visualiza Botón "CREAR CONTROLADOR"? | ¿Opción "Editar controlador" en Menú ⋮? | Comportamiento en UI |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Administrador** | `Editar controladores` y `Crear controladores` | **Sí** | **Sí** | **Sí** | Acceso total a consulta, creación y edición. |
| **Ingeniero RF (Editor)** | `Editar controladores` (código 56) | **Sí** | **No** | **Sí** | Acceso a consulta y edición; botón de creación oculto. |
| **Ingeniero RF (Creador)** | `Crear controladores` (código 13) | **Sí** | **Sí** | **No** | Acceso a consulta y creación; opción de edición oculta. |
| **Contratista EECC (con permiso)** | `Editar controladores` o `Crear controladores` | **Sí** | Condicional | Condicional | Acceso otorgado según permiso explícito en token JWT. |
| **Usuario Consulta (sin permiso)** | Ninguno de controladores | **No** | **No** | **No** | Denegación total `HTTP 403 Forbidden` (`MSG-SIT-ERR-144`). |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Cabecera Superior y Bloque de Búsqueda

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Migas de Pan (Breadcrumbs)** | Enlaces de navegación jerárquica | Esquina superior izquierda | Muestra `Inicio / Cell Inventory`. Permite retorno rápido a la raíz del módulo. |
| **Campo "Nombre"** | Input de texto alfanumérico | Bloque de filtros superior | Placeholder indicativo: *"Nombre"*. Permite ingresar código completo o prefijo (ej: `BSC`, `RNC`, `HLV`). Admite hasta 50 caracteres. La tecla `Enter` no dispara la búsqueda (`RN-SIT-207`). |
| **Botón "FILTRAR"** | Botón Secundario (Azul corporativo) | Junto al input de Nombre | Dispara de forma obligatoria la consulta de filtrado al servidor. Reinicia el paginador a la página 1 y recalcula el totalizador. |
| **Botón "CREAR CONTROLADOR"** | Botón Primario Destacado (Fucsia/Magenta) | Esquina superior derecha | Visible únicamente para perfiles con permiso `Crear controladores`. Abre el modal de creación (`HU-SIT-041`). |

### 4.2 Grilla Principal de Controladores

- **Fondo:** Blanco limpio con bordes sutiles.
- **Cabecera de Tabla:** Fondo en tonalidad lila suave / púrpura claro con tipografía en negrita.
- **Paginación fija:** 10 registros por vista (`pageSize = 10`).

| Columna en Tabla | Tipo de Control | Formato / Visualización | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Acción** | Botón de acción contextual por fila | Botón circular con tres puntos verticales (`⋮`) | Al hacer clic, despliega el popover contextual con las opciones operativas (`RN-SIT-211`). |
| **Nombre** | Texto plano alfanumérico | Texto estándar en mayúsculas (ej: `BSC05HLV`, `RNC21HTR`) | Muestra la denominación técnica oficial del nodo. Encabezado estático; no realiza ordenamiento sort al hacer clic (`RN-SIT-209`). |

### 4.3 Menú Contextual de Fila (Popover de Acciones)

| Opción de Menú | Icono Asociado | Tipo de Disparador | Comportamiento al Accionar |
| :--- | :---: | :--- | :--- |
| **"Editar controlador"** | Lápiz de edición (✏️) | Ítem de menú interactivo | Visible para perfiles con permiso `Editar controladores`. Dispara la apertura del formulario modal de edición individual (`HU-SIT-042`). No emite advertencias sobre celdas activas vinculadas. |

### 4.4 Barra de Paginación y Resumen Inferior

| Control / Elemento | Tipo de Componente | Comportamiento Funcional en Pantalla |
| :--- | :--- | :--- |
| **Botón Anterior (`←`)** | Botón con flecha izquierda | Navega a la página anterior. Se deshabilita en la página 1. |
| **Botones Numéricos de Página** | Botones interactivos numerados (`1`, `2`, `3` ... `19`)| Indican las páginas disponibles. El botón activo resalta en azul con texto blanco. |
| **Separador Elipsis (`...`)** | Indicador visual | Separa el rango visible del botón final cuando el total supera los botones desplegados. |
| **Botón Última Página (ej: `19`)** | Botón numérico terminal | Salto directo a la última página del catálogo. |
| **Botón Siguiente (`→`)** | Botón con flecha derecha | Avanza a la página siguiente. Se deshabilita en la última página. |
| **Etiqueta Informativa de Total** | Microtexto informativo | Formato: `Total {N}` (ej: `Total 181` en catálogo completo; `Total 12` con filtro aplicado). Se ubica en la esquina inferior derecha (`RN-SIT-208`). |

---

## 5. Reglas de Negocio y Lógica de Operación

### `RN-SIT-206`: Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)
* **Condición de Acceso:** La navegación a la ruta `/cell-inventory/controllers` exige que el usuario posea el permiso oficial `Editar controladores` (código 56) o `Crear controladores` (código 13).
* **Restricción Perimetral:** Usuarios sin estos privilegios (incluyendo personal de consulta general o auditores externos no autorizados) no acceden a la vista; la invocación directa responde `HTTP 403 Forbidden` (`MSG-SIT-ERR-144`).
* **Visibilidad Condicional de Controles:**
  - El botón `CREAR CONTROLADOR` solo se renderiza si el usuario tiene `Crear controladores`.
  - La opción `Editar controlador` dentro del popover de fila solo se despliega si el usuario tiene `Editar controladores`.

### `RN-SIT-207`: Criterio de Búsqueda y Filtrado Parcial de Controladores
* **Coincidencia Parcial:** El término ingresado en `Nombre` se evalúa mediante coincidencia parcial insensible a mayúsculas/minúsculas, localizando coincidencias exactas o prefijos (ej: `BSC`, `RNC`, `HLV`, `HAR`, `HSI`).
* **Saneamiento Automático:** Se eliminan espacios en blanco marginales (`trim`). Si se ingresan caracteres especiales no autorizados o patrones de inyección, se emite `MSG-SIT-ERR-148`.
* **Disparo Exclusivo por Botón:** La acción de filtrado exige presionar obligatoriamente el botón `FILTRAR`. Presionar la tecla `Enter` en el campo de texto no dispara la búsqueda.
* **Restauración por Campo Vacío:** Si el campo `Nombre` queda vacío al presionar `FILTRAR`, se restaura el catálogo completo consolidado.
* **Reinicio de Paginador:** Cada búsqueda reinicia la navegación a la página 1. Si no hay coincidencias, la grilla despliega el mensaje central `MSG-SIT-INF-021` y muestra `Total 0`.

### `RN-SIT-208`: Paginación Estándar y Conteo Consolidado de Controladores
* **Tamaño Fijo de Página:** La grilla opera con un tamaño fijo de 10 registros por vista (`pageSize = 10`), garantizando rendimiento óptimo y tiempos de respuesta menores a 500 ms.
* **Resolución Delegada:** La paginación se procesa en el servidor de base de datos (`LIMIT 10 OFFSET :offset`), prohibiendo traer el dataset completo al cliente.
* **Totalizador Consolidado:** El backend retorna los 10 registros y el `totalCount` consolidado para calcular páginas totales y alimentar la etiqueta inferior `Total {N}`.
* **Estados Límite:** Botón `←` deshabilitado en página 1; botón `→` deshabilitado en la última página.
* **Feedback de Carga:** Durante la consulta se despliega indicador skeleton/spinner (`MSG-SIT-INF-022`). Si el servidor falla o excede timeout, emite `MSG-SIT-ERR-147`.

### `RN-SIT-209`: Ordenamiento Predeterminado por Nombre de Controlador
* **Orden Alfabético Ascendente:** El catálogo se lista por defecto ordenado alfabéticamente de forma ascendente sobre el nombre del controlador, asegurando predictibilidad determinista al paginar.
* **Encabezados Estáticos:** La columna `Nombre` presenta encabezado estático sin ordenamiento interactivo (sort) al hacer clic.

### `RN-SIT-210`: Integridad de Catálogo y Consulta Exclusiva de Controladores Activos
* **Filtro de Estado Activo:** La consulta incluye obligatoriamente la condición de vigencia lógica activa (`estado = 'ACTIVO'`).
* **Exclusión de Obsoletos:** Controladores descontinuados o dados de baja quedan excluidos del listado, impidiendo que sean asignados a celdas operativas.

### `RN-SIT-211`: Comportamiento del Menú Contextual de Fila y Cierre Automático (Click-Outside)
* **Despliegue Contextual:** Al pulsar el botón `⋮` se abre el popover flotante anclado a la fila correspondiente.
* **Cierre Automático:** Clic en cualquier área fuera del popover o tecla `Escape` cierra el menú inmediatamente sin disparar acciones.
* **Exclusividad de Menú:** Solo puede existir un menú abierto a la vez. Abrir el menú de otra fila cierra automáticamente el anterior.

### `RN-SIT-005`: Segregación de Datos y Multitenancy Compartido
* El catálogo maestro de controladores es compartido entre Telefónica e Integratel para la cobertura nacional; su acceso y gestión se rige por las políticas corporativas RBAC.

---

## 6. Diagrama de Flujo del Proceso Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Autorización RBAC a la Bandeja de Controladores"]
        A(["🟢 Inicio: Usuario en menú lateral"]) --> B["Desplegar CELL INVENTORY y pulsar 'CONTROLADORES'"]
        B --> C{"¿Posee permiso 'Editar controladores' o 'Crear controladores'?"}
        C -- "No" --> D["Denegar acceso con HTTP 403 y mensaje MSG-SIT-ERR-144"]
        D --> E(["🔴 Fin: Acceso Denegado"])
        C -- "Sí" --> F["Cargar bandeja de Controladores y consultar catálogo activo"]
        F --> G["Renderizar grilla de 10 registros ordenados A-Z con Total 181"]
    end

    subgraph S2 ["2. Búsqueda y Filtrado por Nombre"]
        G --> H{"¿Qué acción realiza el usuario?"}
        H -- "Ingresar texto y presionar Enter" --> I["Tecla Enter no acciona búsqueda; grilla no cambia"]
        I --> H
        H -- "Ingresar texto y pulsar botón FILTRAR" --> J["Validar sintaxis del término ingresado"]
        J --> K{"¿Término contiene caracteres inválidos?"}
        K -- "Sí" --> L["Mostrar error MSG-SIT-ERR-148"]
        L --> H
        K -- "No" --> M{"¿Campo vacío o con espacios?"}
        M -- "Sí" --> N["Restaurar catálogo completo (Total 181) en página 1"]
        N --> G
        M -- "No" --> O["Filtrar en backend por coincidencia parcial insensible a mayúsculas"]
        O --> P{"¿Existen controladores coincidentes?"}
        P -- "No" --> Q["Mostrar mensaje MSG-SIT-INF-021 y Total 0"]
        Q --> H
        P -- "Sí" --> R["Mostrar lista paginada de coincidencias y reiniciar a página 1"]
        R --> H
    end

    subgraph S3 ["3. Navegación Paginada y Acciones Contextuales"]
        H -- "Pulsar botón numérico o flechas de página" --> S["Consultar bloque de 10 registros correspondiente"]
        S --> T["Actualizar grilla manteniendo filtros activos"]
        T --> H
        H -- "Pulsar botón ⋮ en una fila" --> U["Desplegar popover contextual con 'Editar controlador'"]
        U --> V{"¿Acción sobre el popover?"}
        V -- "Clic fuera o pulsar tecla Escape" --> W["Cerrar popover inmediatamente (Click-Outside)"]
        W --> H
        V -- "Pulsar 'Editar controlador'" --> X["Abrir modal de edición individual (HU-SIT-042)"]
        X --> Y(["🔴 Fin: Transición a Edición"])
        H -- "Pulsar botón 'CREAR CONTROLADOR'" --> Z["Abrir modal de creación múltiple (HU-SIT-041)"]
        Z --> AA(["🔴 Fin: Transición a Creación"])
    end
```

---

## 7. Catálogo de Mensajes del Sistema

### 7.1 Mensajes de Error y Bloqueo
* **`MSG-SIT-ERR-144`**: *"No cuenta con los permisos necesarios para acceder al catálogo de controladores."*  
  - **Tipo:** Pantalla o notificación de bloqueo (`HTTP 403 Forbidden`).  
  - **Detonante:** Intento de acceso a la ruta `/cell-inventory/controllers` por un usuario que carece de los permisos `Editar controladores` y `Crear controladores` (`RN-SIT-206`).
* **`MSG-SIT-ERR-145`**: *"No cuenta con los permisos necesarios para crear controladores."*  
  - **Tipo:** Notificación de acceso denegado (`HTTP 403 Forbidden`).  
  - **Detonante:** Invocación de creación sin poseer el permiso `Crear controladores` (`RN-SIT-206`).
* **`MSG-SIT-ERR-146`**: *"No cuenta con los permisos necesarios para editar controladores."*  
  - **Tipo:** Notificación de acceso denegado (`HTTP 403 Forbidden`).  
  - **Detonante:** Invocación de edición sin poseer el permiso `Editar controladores` (`RN-SIT-206`).
* **`MSG-SIT-ERR-147`**: *"No fue posible cargar el catálogo de controladores. Por favor, verifique su conexión o intente nuevamente más tarde."*  
  - **Tipo:** Banner o alerta de error en el cuerpo de la grilla (`HTTP 500 Internal Server Error`).  
  - **Detonante:** Fallo de comunicación con el servicio backend o timeout de base de datos (`RN-SIT-208`).
* **`MSG-SIT-ERR-148`**: *"El término de búsqueda contiene caracteres no válidos."*  
  - **Tipo:** Alerta en línea o toast informativo.  
  - **Detonante:** Ingreso de caracteres no autorizados o susceptibles a inyección en el campo de búsqueda (`RN-SIT-207`).

### 7.2 Mensajes Informativos y Estados de Carga
* **`MSG-SIT-INF-021`**: *"No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado."*  
  - **Tipo:** Mensaje informativo centrado en el cuerpo de la grilla.  
  - **Detonante:** Cuando la consulta con filtros no arroja resultados (`Total 0`) (`RN-SIT-207`).
* **`MSG-SIT-INF-022`**: *"Cargando catálogo de controladores..."*  
  - **Tipo:** Indicador visual de progreso (skeleton o spinner centrado).  
  - **Detonante:** Mostrado mientras se resuelve la consulta asíncrona en el servidor (`RN-SIT-208`).

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-SIT-040 @smoke @read @happy_path
Scenario: Carga inicial exitosa del catálogo de controladores con paginación determinista
  Given que el usuario cuenta con el permiso oficial "Editar controladores" o "Crear controladores"
  When navega a la ruta "/cell-inventory/controllers"
  Then el sistema valida la autorización y consulta los controladores activos
  And renderiza la grilla mostrando los primeros 10 registros ordenados alfabéticamente de forma ascendente
  And la columna "Nombre" presenta encabezado estático sin ordenamiento sort
  And el paginador muestra las páginas disponibles y la etiqueta "Total 181"
  And el botón de retroceso "←" se encuentra deshabilitado por estar en la página 1

@HU-SIT-040 @filter @happy_path
Scenario: Búsqueda exitosa por coincidencia parcial de nombre presionando botón FILTRAR
  Given que el usuario se encuentra en la bandeja principal de Controladores
  When ingresa el término "BSC" en el campo de texto Nombre
  And hace clic sobre el botón "FILTRAR"
  Then el sistema filtra por coincidencia parcial insensible a mayúsculas
  And la grilla se actualiza mostrando únicamente controladores que contienen "BSC"
  And el paginador se reinicia automáticamente a la página 1
  And el totalizador actualiza su conteo reflejando la cantidad de coincidencias

@HU-SIT-040 @filter @enter_key @negative
Scenario: Pulsación de tecla Enter en el input no dispara la búsqueda automáticamente
  Given que el usuario se encuentra en la bandeja de Controladores con el catálogo completo de 181 registros
  When ingresa el término "RNC21HTR" en el campo Nombre y presiona la tecla Enter
  Then el sistema no ejecuta la petición de filtrado al servidor
  And la grilla permanece mostrando los 10 registros originales sin alteraciones
  When hace clic sobre el botón "FILTRAR"
  Then el sistema ejecuta la búsqueda y presenta el controlador "RNC21HTR" con "Total 1"

@HU-SIT-040 @filter @empty_result
Scenario: Búsqueda sin coincidencias presenta mensaje informativo
  Given que el usuario se encuentra en la bandeja de Controladores
  When ingresa el término "CONTROLADOR_INEXISTENTE_999" en el campo Nombre
  And hace clic sobre el botón "FILTRAR"
  Then el sistema reemplaza las filas de la tabla por el mensaje "No se encontraron controladores registrados que coincidan con el criterio de búsqueda especificado." (MSG-SIT-INF-021)
  And el paginador muestra "Total 0" y deshabilita la navegación de páginas

@HU-SIT-040 @filter @reset
Scenario: Restauración del catálogo completo al filtrar con campo vacío
  Given que el usuario tiene un filtro activo que muestra resultados parciales
  When vacía el campo de texto Nombre
  And hace clic sobre el botón "FILTRAR"
  Then el sistema consulta el catálogo sin filtros de nombre
  And la grilla restaura los primeros 10 registros del catálogo consolidado
  And el totalizador vuelve a mostrar "Total 181" y el paginador se sitúa en la página 1

@HU-SIT-040 @ui @popover @click_outside
Scenario: Despliegue y cierre de menú contextual por clic externo
  Given que el usuario se encuentra visualizando la grilla de controladores
  When hace clic en el botón "⋮" de la columna Acción de una fila
  Then se despliega el menú emergente mostrando la opción "Editar controlador" con ícono de lápiz
  When el usuario hace clic en cualquier área fuera del menú o presiona Escape
  Then el menú emergente se cierra de inmediato sin ejecutar ninguna acción

@HU-SIT-040 @security @rbac @negative
Scenario: Bloqueo de acceso a usuario sin permisos oficiales de controladores
  Given que un usuario no tiene configurado "Editar controladores" ni "Crear controladores" en su perfil
  When intenta acceder a la ruta "/cell-inventory/controllers"
  Then el sistema deniega el acceso con la notificación "No cuenta con los permisos necesarios para acceder al catálogo de controladores." (MSG-SIT-ERR-144)
```

---

## 9. Matriz de Trazabilidad de Requerimientos

| Requerimiento Funcional | Componente UI / Proceso | Reglas de Negocio Asociadas | Mensajes Involucrados | Criterio de Aceptación BDD |
| :--- | :--- | :--- | :--- | :--- |
| **Acceso Perimetral y RBAC** | Ruta `/cell-inventory/controllers` | `RN-SIT-206`, `RN-SIT-005` | `MSG-SIT-ERR-144..146` | `Scenario: Bloqueo de acceso a usuario sin permisos...` |
| **Búsqueda por Botón FILTRAR** | Input Nombre y Botón FILTRAR | `RN-SIT-207` | `MSG-SIT-ERR-148`, `MSG-SIT-INF-021` | `Scenario: Búsqueda exitosa por coincidencia...`, `Scenario: Pulsación de tecla Enter no dispara...` |
| **Paginación y Totalizador** | Paginador numérico y Etiqueta Total | `RN-SIT-208` | `MSG-SIT-INF-022`, `MSG-SIT-ERR-147` | `Scenario: Carga inicial exitosa del catálogo...` |
| **Orden Determinista A-Z** | Columna Nombre (Encabezado Estático)| `RN-SIT-209` | N/A | `Scenario: Carga inicial exitosa del catálogo...` |
| **Filtrado de Activos** | Backend Query Service | `RN-SIT-210` | N/A | `Scenario: Carga inicial exitosa del catálogo...` |
| **Menú Contextual Popover** | Botón `⋮` y directiva Click-Outside| `RN-SIT-211` | N/A | `Scenario: Despliegue y cierre de menú contextual...` |

---

## 10. Evidencias Visuales y Referencias de Pantalla

### Referencia Visual 01: Pantalla Principal del Catálogo de Controladores
* **Ubicación:** `assets/vista_listado_controladores.png`
* **Descripción:** Vista general de la bandeja `CONTROLADORES` dentro de `CELL INVENTORY` mostrando el breadcrumb `Inicio / Cell Inventory`, filtro Nombre, botón azul `FILTRAR`, botón fucsia `CREAR CONTROLADOR`, tabla con las columnas `Acción` y `Nombre` (registros BSC y RNC) y paginador inferior con la etiqueta `Total 181`.

### Referencia Visual 02: Menú Contextual de Fila Desplegado
* **Ubicación:** `assets/vista_listado_controladores_con_boton_acciones_desplegado.png`
* **Descripción:** Detalle del popover emergente abierto al pulsar el botón `⋮` de la columna Acción de una fila específica, destacando la opción interactiva `Editar controlador` acompañada del ícono de lápiz de edición.

