---
id: HU-SIT-041
title: "Especificación Funcional: Creación Individual y Múltiple Dinámica de Controladores"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-041 -- Especificación Funcional: Creación Individual y Múltiple Dinámica de Controladores

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-041
* **Título:** Creación Individual y Múltiple Dinámica de Controladores
* **Épica:** Gestión de Catálogo Maestro de Controladores de Red Móvil (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Consulta y Edición de Celdas), HU-SIT-040 (Visualización y Búsqueda de Controladores)
* **Prioridad:** Media
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, incorporando acuerdos de auditoría: permiso oficial de creación (ID 119), límite máximo de 50 filas por transacción, botón papelera que limpia el texto en fila única, cierre directo del modal sin confirmación interactiva, soporte de guiones medios y bajos, y persistencia de auditoría de usuario creador. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En las redes móviles de telecomunicaciones (2G, 3G, 4G, 5G), los controladores de red representan los nodos centrales de control radioeléctrico:
* **Nodos BSC (Base Station Controller):** Gestionan canales de radio y handovers en redes 2G / GSM.
* **Nodos RNC (Radio Network Controller):** Administran recursos de espectro y movilidad en redes 3G / UMTS.

Para el despliegue de nuevas estaciones base, ampliaciones de cobertura o modernizaciones zonales, se requiere dar de alta con frecuencia nuevos controladores o lotes completos de nodos en el catálogo maestro. La inexistencia de un mecanismo ágil de carga múltiple dinámica forzaba al usuario a registrar controladores uno por uno o depender de intervenciones manuales por base de datos, incrementando la probabilidad de inconsistencias sintácticas, duplicidades y retrasos en la sectorización de celdas.

### 2.2 Solución Propuesta
Digitalizar e incorporar el componente modal interactivo de **Creación Individual y Múltiple Dinámica de Controladores**:
1. **Acceso Destacado desde la Bandeja:** Botón primario `CREAR CONTROLADOR` en la cabecera de la grilla maestra (`HU-SIT-040`), visible únicamente para perfiles con permiso `Crear controladores` (`RN-SIT-206`).
2. **Modal Interactivo `CREAR CONTROLADOR(ES)`:** Ventana emergente con overlay bloqueante que organiza la captura ágil en lista vertical.
3. **Adición Dinámica de Filas:** Botón `AGREGAR` que inserta nuevas filas editables hasta un límite máximo de **50 filas por lote / transacción** (`RN-SIT-213`), deshabilitándose preventivamente al alcanzar dicho tope.
4. **Ergonomía de Eliminación y Limpieza:** Botón de papelera por fila que elimina el registro en listas de 2 o más elementos, o **limpia el campo de texto** cuando solo queda una fila en pantalla (`RN-SIT-213`).
5. **Cierre Rápido Directo:** Cierre inmediato mediante botón `✕` o clic fuera del modal sin cuadros de diálogo obstructivos, descartando los cambios no guardados.
6. **Flexibilidad Nomenclatural:** Soporte de denominaciones técnicas alfanuméricas, espacios, guiones medios (`-`) y guiones bajos (`_`) de hasta 50 caracteres (ej: `BSC_01-HLV`, `RNC-01_HTR`, `Controlador prueba 1`) (`RN-SIT-216`).
7. **Validación Preventiva y de Unicidad:** Comprobación de no duplicidad intra-modal (`RN-SIT-214`) y unicidad global en catálogo insensible a mayúsculas/minúsculas (`RN-SIT-215`).
8. **Persistencia Atómica con Auditoría y Refresco:** Registro *all-or-nothing* bajo transacción única, guardado del usuario creador para trazabilidad (`created_by`), notificación Toast de éxito (`MSG-SIT-SUC-016`), cierre automático del modal y actualización inmediata de la grilla principal incrementando el totalizador (`RN-SIT-217`).

### 2.3 Valor de Negocio y Beneficios
* **Eficiencia Operativa:** Alta simultánea de hasta 50 controladores en una única interacción sin fricción.
* **Integridad y Trazabilidad:** Nombres unívocos normalizados con registro histórico del usuario que efectuó la creación.
* **Disponibilidad Inmediata:** Los nuevos controladores quedan listos al instante para su asignación en celdas individuales (`HU-SIT-013`) y validación en importadores masivos (`HU-SIT-017` a `HU-SIT-032`).

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en la Creación de Controladores |
| :--- | :--- | :--- |
| **Gestor de Despliegue Móvil** | Personal Interno Autorizado | Registra lotes de controladores asignados a nuevos planes de despliegue. |
| **Administrador Técnico de Inventario** | Personal Interno | Administra el catálogo maestro y audita la homologación de nomenclatura. |
| **Controlador de Red (Planificación)** | Personal Interno Autorizado | Da de alta nodos BSC/RNC en modernizaciones tecnológicas y ampliaciones. |
| **Contratista / Empresa Colaboradora (EECC)** | Personal Externo Autorizado | Registra controladores exclusivamente si su perfil asignado cuenta con el permiso oficial. |
| **Usuario Solo Consulta** | Personal Interno / Externo | No cuenta con permiso de creación; botón oculto y acceso bloqueado. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Visualiza Botón "CREAR CONTROLADOR"? | ¿Autorizado a Guardar? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador / Soporte TI** | `Crear controladores` (ID 119) | **Sí** | **Sí** | Acceso pleno al modal de creación y guardado en lote. |
| **Gestor de Despliegue Móvil** | `Crear controladores` (ID 119) | **Sí** | **Sí** | Acceso pleno al modal de creación y guardado en lote. |
| **Planificador de Red (con permiso)** | `Crear controladores` (ID 119) | **Sí** | **Sí** | Acceso habilitado conforme a la matriz RBAC oficial. |
| **Contratista EECC (con permiso)** | `Crear controladores` (ID 119) | **Sí** | **Sí** | Acceso habilitado por matriz de permisos en token JWT. |
| **Usuario Consulta (sin permiso)** | Ninguno de creación | **No** | **No** | Botón oculto; llamada directa por API responde `HTTP 403` (`MSG-SIT-ERR-145`). |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Barra Superior de la Bandeja (Disparador)

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Botón "CREAR CONTROLADOR"** | Botón Primario Destacado (Fucsia/Magenta) | Esquina superior derecha de la bandeja | Visible únicamente si el usuario posee el permiso `Crear controladores`. Al hacer clic, despliega la ventana modal `CREAR CONTROLADOR(ES)` (`RN-SIT-206`). |

### 4.2 Ventana Modal `CREAR CONTROLADOR(ES)`

| Control / Elemento | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional en Pantalla |
| :--- | :--- | :---: | :--- |
| **Título del Modal** | Encabezado H3 fijo | No | Muestra el texto en negrita: `CREAR CONTROLADOR(ES)`. |
| **Botón Cerrar (`✕`)** | Botón con icono en esquina | No | Cierra el modal directamente descartando cualquier cambio en memoria sin solicitar confirmación interactiva (`RN-SIT-213`). |
| **Subtítulo "Controladores"** | Etiqueta de sección | No | Muestra el título de la sección de filas dinámicas. |
| **Botón "AGREGAR"** | Botón Secundario (Azul) | No | Inserta reactivamente una nueva fila editable al final del listado. Si se alcanzan las **50 filas**, se deshabilita preventivamente (`RN-SIT-213`). |
| **Campo "Nombre controlador"** | Input de texto interactivo | **Sí** | Permite digitar la denominación del controlador (hasta 50 caracteres). Admite caracteres alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`) (`RN-SIT-216`). Si se intenta guardar vacío, resalta en rojo con `MSG-SIT-ERR-149`. |
| **Botón Papelera (`🗑️`)** | Botón de acción por fila | Condicional | Si existen 2 o más filas, remueve inmediatamente la fila seleccionada. Si solo queda 1 fila, **limpia el texto del input** dejándolo vacío (`RN-SIT-213`). |
| **Botón "GUARDAR"** | Botón Primario (Azul con disquete) | **Sí** | Ubicado en la esquina inferior derecha. Dispara la validación preventiva de todas las filas en pantalla y envía el lote al servidor (`RN-SIT-217`). |

---

## 5. Reglas de Negocio y Lógica de Operación

### `RN-SIT-206`: Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC)
* **Permiso Específico:** El registro de nuevos controladores exige que el token JWT del usuario contenga el permiso oficial `Crear controladores` (ID legacy: 119).
* **Visibilidad en Interfaz:** Si el usuario no tiene dicho permiso, el botón `CREAR CONTROLADOR` no se renderiza en la cabecera. Invocaciones directas por API responden `HTTP 403 Forbidden` (`MSG-SIT-ERR-145`).

### `RN-SIT-212`: Obligatoriedad y Limpieza del Nombre de Controlador en Creación
* **No Nulidad:** Ninguna fila enviada al guardar puede tener el campo `Nombre controlador` vacío o compuesto únicamente por espacios en blanco.
* **Limpieza Automática:** El sistema aplica `trim()` eliminando espacios marginales. Si alguna fila queda en blanco, se bloquea el guardado resaltando el control en rojo con `MSG-SIT-ERR-149`: *"El nombre del controlador es obligatorio."*.

### `RN-SIT-213`: Cardinalidad Mínima, Límite de Lote y Gestión Dinámica de Filas en Modal
* **Inicialización:** El modal se inicializa siempre con 1 única fila editable vacía (`controladores.length = 1`).
* **Límite Máximo de Filas (Bulk Limit):** Se autoriza incorporar hasta un tope máximo de **50 filas por lote / transacción**. Al alcanzar 50 filas, el botón `AGREGAR` se deshabilita preventivamente en frontend.
* **Comportamiento de Papelera en Fila Única:** Si solo existe una fila en pantalla (`controladores.length == 1`), el botón de papelera permanece habilitado y al presionarlo **limpia el texto del input** dejándolo en blanco.
* **Eliminación en Múltiples Filas:** Cuando existen 2 o más filas, presionar la papelera remueve exclusivamente dicha fila de la lista en memoria.
* **Cierre Directo sin Confirmación:** Pulsar el botón `✕` o hacer clic en el backdrop descarta los datos y cierra el modal directamente sin desplegar diálogos de confirmación preventiva (`MSG-SIT-CNF-008` queda descartado).
* **Cardinalidad Mínima:** Debe existir al menos un controlador válido para procesar el guardado (`controladores.length >= 1`).

### `RN-SIT-214`: Unicidad Intra-Petición de Controladores en el Modal
* **Prevención de Duplicados en Lote:** No se permite ingresar nombres repetidos dentro del mismo lote del modal.
* **Evaluación en Cliente:** Al presionar `GUARDAR`, el frontend compara los nombres normalizados (`toUpperCase().trim()`). Si se detecta duplicidad, cancela el submit y emite `MSG-SIT-ERR-150`: *"No puede ingresar nombres de controladores duplicados en el mismo registro."*.

### `RN-SIT-215`: Unicidad Global en Catálogo Maestro de Controladores
* **Unicidad en Base de Datos:** La denominación del controlador debe ser unívoca en todo el catálogo maestro (`tbl_controladores`).
* **Insensibilidad a Mayúsculas:** Se evalúa de forma insensible a mayúsculas/minúsculas y espacios extremos (`LOWER(TRIM(nombre))`).
* **Colisión de Nombre:** Si cualquiera de los nombres ya existe en el sistema, el backend rechaza la persistencia con `HTTP 409 Conflict` y despliega `MSG-SIT-ERR-151`: *"El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema."*, conservando la información en el modal.

### `RN-SIT-216`: Restricciones de Formato, Longitud y Sanitización de Nombres
* **Longitud Permitida:** Máximo 50 caracteres (`VARCHAR(50)`).
* **Caracteres Autorizados:** Se admiten caracteres alfanuméricos, espacios, guiones medios (`-`) y guiones bajos (`_`) (ej: `BSC_01-HLV`, `RNC-01_HTR`, `Controlador prueba 1`).
* **Sanitización de Seguridad:** Se sanean secuencias de inyección SQL, etiquetas HTML y comillas no autorizadas. Formato no válido emite `MSG-SIT-ERR-153`.

### `RN-SIT-217`: Atomicidad Transaccional, Auditoría de Usuario, Notificación y Refresco Reactivo
* **Transacción Atómica (All-or-Nothing):** La persistencia de todos los controladores del lote se procesa bajo una única transacción de base de datos relacional `@Transactional`. Si uno falla, se cancela la operación completa.
* **Trazabilidad de Usuario:** Se extrae el username o identificador del usuario autenticado desde el token JWT y se persiste en el campo de auditoría `created_by` de cada registro.
* **Notificación de Éxito:** Al recibir `HTTP 201 Created`, el sistema despliega el Toast flotante superior `MSG-SIT-SUC-016` (*"Controlador(es) guardado exitosamente"*).
* **Cierre y Refresco:** El modal se cierra automáticamente y la grilla principal actualiza su consulta inmediatamente en segundo plano, mostrando los nuevos registros al inicio e incrementando el contador total (ej: de `Total 181` a `Total 183`).
* **Tolerancia a Errores:** Ante fallos de red o base de datos, el modal permanece abierto preservando los datos y se muestra `MSG-SIT-ERR-152`.

### `RN-SIT-005`: Segregación de Datos y Multitenancy Compartido
* El catálogo de controladores constituye un recurso maestro nacional compartido entre Telefónica e Integratel; la facultad de creación se rige por el permiso RBAC `Crear controladores`.

---

## 6. Diagrama de Flujo del Proceso Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo y Apertura del Modal 'CREAR CONTROLADOR(ES)'"]
        A(["🟢 Inicio: Usuario en vista de Controladores"]) --> B{"¿Posee permiso 'Crear controladores'?"}
        B -- "No" --> C["Botón CREAR CONTROLADOR no visible en cabecera"]
        C --> D(["🔴 Fin: Sin Permiso"])
        B -- "Sí" --> E["Usuario hace clic en botón 'CREAR CONTROLADOR'"]
        E --> F["Desplegar modal con overlay y 1 fila editable vacía"]
        F --> G["Usuario ingresa denominación en campo 'Nombre controlador'"]
    end

    subgraph S2 ["2. Gestión Dinámica de Filas y Descarte"]
        G --> H{"¿Requiere agregar más controladores?"}
        H -- "Sí" --> I{"¿Ha alcanzado el límite de 50 filas?"}
        I -- "Sí" --> J["Botón AGREGAR deshabilitado por regla de tope máximo"]
        J --> K{"¿Desea eliminar o limpiar filas?"}
        I -- "No" --> L["Hacer clic en botón 'AGREGAR'"]
        L --> M["Añadir nueva fila editable al final del listado"]
        M --> G
        H -- "No" --> K
        K -- "Presionar papelera en fila única" --> N["Limpiar texto del input dejándolo vacío"]
        N --> G
        K -- "Presionar papelera existiendo 2 o más filas" --> O["Remover la fila seleccionada de la lista"]
        O --> H
        K -- "No / Cierre directo" --> P{"¿Presiona botón ✕ o clic fuera del modal?"}
        P -- "Sí" --> Q["Cerrar modal directamente sin confirmación y descartar cambios"]
        Q --> R(["🔴 Fin: Creación Cancelada"])
        P -- "No" --> S["Usuario hace clic en botón 'GUARDAR'"]
    end

    subgraph S3 ["3. Validación Preventiva y Persistencia Atómica"]
        S --> T{"¿Alguna fila está vacía o con solo espacios?"}
        T -- "Sí" --> U["Resaltar campo en rojo y mostrar MSG-SIT-ERR-149"]
        U --> G
        T -- "No" --> V{"¿Existen nombres duplicados dentro del modal?"}
        V -- "Sí" --> W["Bloquear submit y mostrar MSG-SIT-ERR-150"]
        W --> G
        V -- "No" --> X{"¿Nombres cumplen formato y máx 50 caracteres?"}
        X -- "No" --> Y["Mostrar error MSG-SIT-ERR-153"]
        Y --> G
        X -- "Sí" --> Z["Enviar lote al backend con token JWT"]
        Z --> AA{"¿Algún nombre colisiona con la base de datos?"}
        AA -- "Sí" --> AB["Retornar HTTP 409 y mostrar MSG-SIT-ERR-151"]
        AB --> G
        AA -- "No" --> AC["Persistir atómicamente el lote con auditoría created_by"]
        AC --> AD["Desplegar Toast de éxito MSG-SIT-SUC-016"]
        AD --> AE["Cerrar modal automáticamente"]
        AE --> AF["Refrescar grilla e incrementar contador Total N"]
        AF --> AG(["🔴 Fin: Controladores Registrados con Éxito"])
    end
```

---

## 7. Catálogo de Mensajes del Sistema

### 7.1 Mensaje de Notificación de Éxito
* **`MSG-SIT-SUC-016`**: *"Controlador(es) guardado exitosamente"*  
  - **Tipo:** Toast flotante superior blanco con bordes verdes y check circular verde.  
  - **Detonante:** Tras persistir atómicamente en base de datos la totalidad de controladores del lote (`RN-SIT-217`).

### 7.2 Mensajes de Validación en Línea (Formulario Modal)
* **`MSG-SIT-ERR-149`**: *"El nombre del controlador es obligatorio."*  
  - **Tipo:** Texto de validación en color rojo bajo el input afectado.  
  - **Detonante:** Al intentar presionar `GUARDAR` con campos vacíos o con solo espacios en blanco (`RN-SIT-212`).
* **`MSG-SIT-ERR-150`**: *"No puede ingresar nombres de controladores duplicados en el mismo registro."*  
  - **Tipo:** Alerta en línea o banner dentro del modal.  
  - **Detonante:** Cuando se ingresan dos o más filas con la misma denominación normalizada (`RN-SIT-214`).
* **`MSG-SIT-ERR-153`**: *"El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos)."*  
  - **Tipo:** Texto de validación en color rojo.  
  - **Detonante:** Denominación con longitud mayor a 50 caracteres o caracteres especiales no autorizados (`RN-SIT-216`).

### 7.3 Mensajes de Error y Bloqueo Backend
* **`MSG-SIT-ERR-151`**: *"El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema."*  
  - **Tipo:** Notificación Toast roja o banner de error en el modal (`HTTP 409 Conflict`).  
  - **Detonante:** Respuesta del backend al detectar colisión con un registro preexistente (`RN-SIT-215`).
* **`MSG-SIT-ERR-152`**: *"Ocurrió un error inesperado al intentar guardar los controladores. Por favor, intente nuevamente."*  
  - **Tipo:** Notificación de error transaccional (`HTTP 500 Internal Server Error`).  
  - **Detonante:** Falla de base de datos o indisponibilidad de microservicio (`RN-SIT-217`).
* **`MSG-SIT-ERR-145`**: *"No cuenta con los permisos necesarios para crear controladores."*  
  - **Tipo:** Notificación de acceso denegado (`HTTP 403 Forbidden`).  
  - **Detonante:** Intento no autorizado de invocar el guardado de controladores sin el permiso oficial (`RN-SIT-206`).

> **Nota de Auditoría sobre Mensaje Descartado:**  
> - `MSG-SIT-CNF-008` (Modal de confirmación al cerrar con texto escrito): Descartado formalmente por definición funcional; el modal se cierra directamente descartando cambios sin cuadros de confirmación.

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-SIT-041 @smoke @batch @happy_path
Scenario: Registro exitoso en lote de dos nuevos controladores con refresco reactivo de grilla
  Given que el usuario cuenta con el permiso oficial "Crear controladores"
  And se encuentra en la pantalla de Controladores con "Total 181"
  When hace clic sobre el botón "CREAR CONTROLADOR"
  Then se despliega la ventana modal "CREAR CONTROLADOR(ES)" con una fila inicial editable
  When el usuario ingresa en la primera fila "Controlador prueba 1"
  And hace clic en el botón "AGREGAR"
  And ingresa en la segunda fila "controlador prueba 2"
  And presiona el botón "GUARDAR"
  Then el backend persiste atómicamente ambos registros con estado "ACTIVO" y auditoría created_by
  And el sistema despliega el Toast de éxito "Controlador(es) guardado exitosamente" (MSG-SIT-SUC-016)
  And el modal se cierra automáticamente
  And la grilla principal se refresca mostrando ambos controladores en las primeras filas
  And el contador general de paginación se actualiza a "Total 183"

@HU-SIT-041 @validation @empty_row @negative
Scenario: Bloqueo preventivo al intentar guardar con campos vacíos o con solo espacios
  Given que el usuario tiene abierto el modal "CREAR CONTROLADOR(ES)"
  When deja la fila en blanco y hace clic en el botón "GUARDAR"
  Then el sistema detiene el submit sin invocar al servidor
  And resalta el campo en rojo mostrando "El nombre del controlador es obligatorio." (MSG-SIT-ERR-149)

@HU-SIT-041 @validation @intra_uniqueness @negative
Scenario: Bloqueo preventivo al ingresar nombres duplicados en el mismo modal
  Given que el usuario añade dos filas en el modal "CREAR CONTROLADOR(ES)"
  When ingresa "BSC01_LIM" en la primera fila y "bsc01_lim" en la segunda fila
  And presiona el botón "GUARDAR"
  Then el frontend detecta la colisión case-insensitive dentro del modal
  And cancela el envío mostrando "No puede ingresar nombres de controladores duplicados en el mismo registro." (MSG-SIT-ERR-150)
  And el modal permanece abierto conservando los datos

@HU-SIT-041 @validation @global_uniqueness @negative
Scenario: Rechazo por colisión con un controlador preexistente en base de datos
  Given que ya existe en el catálogo un controlador con nombre "BSC05HLV"
  And el usuario intenta registrar un nuevo controlador ingresando "bsc05hlv"
  When presiona el botón "GUARDAR"
  Then el backend detecta la duplicidad en base de datos y responde HTTP 409 Conflict
  And presenta el mensaje "El controlador 'bsc05hlv' ya se encuentra registrado en el sistema." (MSG-SIT-ERR-151)
  And el modal permanece abierto conservando la información para corrección

@HU-SIT-041 @ui @bulk_limit
Scenario: Deshabilitación del botón AGREGAR al alcanzar el límite de 50 filas
  Given que el usuario tiene abierto el modal "CREAR CONTROLADOR(ES)"
  When adiciona filas mediante el botón "AGREGAR" hasta alcanzar 50 filas
  Then el botón "AGREGAR" se deshabilita visualmente impidiendo superar el límite de lote

@HU-SIT-041 @ui @trash_single_row
Scenario: Limpieza de texto al presionar papelera cuando solo existe una fila
  Given que el usuario se encuentra con una única fila en el modal y ha escrito "CONTROLADOR_TEMP"
  When hace clic sobre el icono de papelera de dicha fila
  Then la fila no se elimina y el campo de texto se vacía quedando completamente en blanco

@HU-SIT-041 @ui @cancellation
Scenario: Cancelación directa del modal sin diálogo de confirmación
  Given que el usuario ha ingresado datos en el modal
  When hace clic en el botón de cierre "✕" o en el fondo bloqueante
  Then el modal se cierra inmediatamente sin mostrar mensajes de confirmación
  And los datos ingresados se descartan sin alterar la base de datos

@HU-SIT-041 @security @rbac @negative
Scenario: Bloqueo de acción para usuario sin permiso de creación
  Given que un usuario no tiene configurado el permiso "Crear controladores" en su perfil
  Then el botón "CREAR CONTROLADOR" no se visualiza en la cabecera
  When intenta invocar directamente el endpoint "POST /api/v1/controladores/batch"
  Then el sistema responde HTTP 403 Forbidden
  And presenta el mensaje "No cuenta con los permisos necesarios para crear controladores." (MSG-SIT-ERR-145)
```

---

## 9. Matriz de Trazabilidad de Requerimientos

| Requerimiento Funcional | Componente UI / Proceso | Reglas de Negocio Asociadas | Mensajes Involucrados | Criterio de Aceptación BDD |
| :--- | :--- | :--- | :--- | :--- |
| **Acceso a Creación** | Botón CREAR CONTROLADOR | `RN-SIT-206`, `RN-SIT-005` | `MSG-SIT-ERR-145` | `Scenario: Registro exitoso en lote...`, `Scenario: Bloqueo de acción para usuario...` |
| **Obligatoriedad de Nombre** | Input Nombre controlador | `RN-SIT-212` | `MSG-SIT-ERR-149` | `Scenario: Bloqueo preventivo al intentar guardar...` |
| **Gestión Dinámica y Límite** | Botón AGREGAR y Papelera | `RN-SIT-213` | N/A | `Scenario: Deshabilitación del botón AGREGAR...`, `Scenario: Limpieza de texto al presionar papelera...` |
| **Unicidad Intra-Modal** | Validador síncrono Frontend | `RN-SIT-214` | `MSG-SIT-ERR-150` | `Scenario: Bloqueo preventivo al ingresar nombres duplicados...` |
| **Unicidad en Base de Datos** | Constraint Backend BD | `RN-SIT-215` | `MSG-SIT-ERR-151` | `Scenario: Rechazo por colisión con un controlador preexistente...` |
| **Formato y Nomenclatura** | Regex alfanumérico con guiones | `RN-SIT-216` | `MSG-SIT-ERR-153` | `Scenario: Registro exitoso en lote...` |
| **Persistencia y Auditoría** | Transacción Backend y Grilla | `RN-SIT-217` | `MSG-SIT-SUC-016`, `MSG-SIT-ERR-152` | `Scenario: Registro exitoso en lote...` |
| **Cancelación Directa** | Botón '✕' y Fondo Bloqueante | Definición funcional | N/A (Descarte directo) | `Scenario: Cancelación directa del modal sin diálogo...` |

---

## 10. Evidencias Visuales y Referencias de Pantalla

### Referencia Visual 01: Botón de Creación en Bandeja Principal
* **Ubicación:** `assets/vista_listado_controladores.png`
* **Descripción:** Pantalla principal de la sección Controladores mostrando el botón destacado `CREAR CONTROLADOR` en color fucsia corporativo en la cabecera superior derecha.

### Referencia Visual 02: Modal Inicial de Creación
* **Ubicación:** `assets/modal_crear_controlador.png`
* **Descripción:** Ventana modal superpuesta `CREAR CONTROLADOR(ES)` mostrando el título, botón de cierre ✕, subtítulo Controladores con botón AGREGAR, una primera fila editable vacía con su botón papelera y el botón GUARDAR.

### Referencia Visual 03: Modal Dinámico con Múltiples Filas Agregadas
* **Ubicación:** `assets/modal_crear_controlador_2.png`
* **Descripción:** Modal expandido con dos filas de controladores activas y diligenciadas: Fila 1 (`Controlador prueba 1`) y Fila 2 (`controlador prueba 2`) con sus botones de papelera respectivos.

### Referencia Visual 04: Guardado Satisfactorio y Refresco de Grilla
* **Ubicación:** `assets/crear_controlador_guardado_satisfactorio.png`
* **Descripción:** Demostración de guardado exitoso mostrando el Toast flotante superior `Controlador(es) guardado exitosamente`, modal cerrado y grilla actualizada con los dos nuevos registros al inicio incrementando el paginador a `Total 183`.

