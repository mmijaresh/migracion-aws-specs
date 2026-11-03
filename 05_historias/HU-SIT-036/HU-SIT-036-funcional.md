---
id: HU-SIT-036
title: "Especificación Funcional: Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en Repositorio Reportes"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-036 -- Especificación Funcional: Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes"

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-036
* **Título:** Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes"
* **Épica:** Gestión y Consulta Individual de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Vista de Listado General de Celdas), HU-SIT-035 (Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos)
* **Prioridad:** Media-Alta
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, alineada al catálogo oficial de reglas de negocio y respuestas confirmadas del PO. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
El inventario de red móvil de Sites Inventory administra de forma continua más de 119,000 celdas operativas a nivel nacional. Debido a la constante evolución de la red celular —que incluye planes de optimización de radiofrecuencia (RF), modernización tecnológica (refarming hacia 4G/5G), altas y bajas de sectores y reorientación de antenas (azimuts y tilts)— la base de datos operativa únicamente representa la "fotografía viva" en tiempo real de la infraestructura.

En la operativa diaria de las áreas de ingeniería, planificación y auditoría, se presentaban las siguientes dificultades:
* **Imposibilidad de Reconstruir Estados Históricos:** Cuando un organismo regulador (OSIPTEL o MTC) o un área de auditoría interna requería auditar la cobertura o configuración de red en un mes pasado específico, resultaba inviable o excesivamente costoso recalcular el estado retrospectivo de la red mediante scripts sobre tablas operativas vivas.
* **Sobrecarga de Servidores por Consultas Históricas:** La ejecución ad-hoc de reportes masivos retrospectivos sobre bases transaccionales degradaba severamente el rendimiento general de la plataforma operativa.
* **Riesgo de Alteración o Pérdida de Trazabilidad:** Sin un mecanismo formal de congelamiento e inmutabilidad, existía el riesgo de discrepancias entre los reportes entregados a diferentes entidades fiscalizadoras respecto a un mismo periodo de red.

### 2.2 Solución Propuesta
Digitalizar e incorporar de manera formal en Sites Inventory el **Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes"**:
1. **Generación Desatendida de Fin de Mes (Batch):** Ejecución automática y programada el último día calendario de cada mes a las 23:59:59 (hora de Perú) de un corte nacional consolidado e íntegro de dos archivos maestros:
   - **Reporte de Celdas:** 41 columnas técnicas del parque celular nacional (`RN-SIT-174`).
   - **Reporte Geo:** 58 columnas técnicas, territoriales y de infraestructura de soporte de torre (`RN-SIT-174`).
2. **Inmutabilidad y Protección WORM en la Nube:** Almacenamiento de los archivos planos en un repositorio cloud de objetos bajo estricta política WORM (*Write Once, Read Many*) con bloqueo de modificaciones y borrados, garantizando integridad física y legal (`RN-SIT-180`).
3. **Bandeja Dedicada "Repositorio Reportes":** Provisión de una interfaz de usuario limpia e intuitiva dentro de Cell Inventory para consultar el historial cronológico de cortes mensuales, filtrar por rango de fechas y visualizar el detalle de cada archivo.
4. **Descargas Seguras y Desacopladas mediante Enlaces Temporales:** Generación de enlaces seguros de corta duración (vigencia de 15 minutos / 900 segundos, confirmada por el funcional como suficiente para cualquier velocidad de conexión - `RN-SIT-181`), permitiendo que el navegador transfiera el archivo directamente desde el almacenamiento cloud sin saturar los recursos de memoria del servidor web.
5. **Gobernanza RBAC Unificada:** Control de acceso basado estrictamente en la presencia del permiso oficial `Visualizar Repositorio Reportes`, permitiendo el acceso a todo usuario autorizado (interno o de empresas colaboradoras) que cuente con dicho privilegio en su perfil (`RN-SIT-184`).

### 2.3 Valor de Negocio y Beneficios
* **Conformidad Regulatoria y Respaldo Legal:** Garantía de inmutabilidad y disponibilidad inmediata de la fotografía exacta de la red celular ante cualquier requerimiento de auditoría u organismo supervisor.
* **Eficiencia Operativa:** Eliminación total de tareas manuales de extracción y consolidación mensual de datos de celdas.
* **Arquitectura de Alto Rendimiento:** Descargas directas que no consumen memoria en la plataforma operativa ni degradan la experiencia de otros usuarios en el sistema.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en el Repositorio de Reportes |
| :--- | :--- | :--- |
| **Ingeniero RF / Planificador de Red** | Personal Interno / Autorizado | Consulta y descarga reportes históricos congelados para análisis comparativo de evolución de red. |
| **Auditor de Telecomunicaciones / Regulatorio** | Personal Interno / Autorizado | Extrae respaldos mensuales inmutables como sustento oficial ante fiscalizaciones de OSIPTEL / MTC. |
| **Administrador del Sistema** | Personal Interno | Supervisa la ejecución correcta de los cortes mensuales y gestiona privilegios de acceso. |
| **Usuario Operativo General / Consulta** | Personal Interno / Externo | Accede a la bandeja exclusivamente si su perfil asignado cuenta con el permiso `Visualizar Repositorio Reportes`. |
| **Usuario sin permiso específico** | Sin privilegio asignado | **Acceso Denegado.** No visualiza la opción en el menú y cualquier acceso directo es bloqueado por el sistema (`MSG-SIT-ERR-126`). |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Visualiza "Repositorio Reportes"? | ¿Autorizado a Descargar? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador** | `Visualizar Repositorio Reportes` | **Sí** | **Sí** | Acceso irrestricto a la bandeja, filtros y descarga de respaldos. |
| **Visualizador Repositorio Reportes CU** | `Visualizar Repositorio Reportes` | **Sí** | **Sí** | Acceso completo a consulta y descarga de cortes históricos. |
| **Ingeniero RF (con permiso)** | `Visualizar Repositorio Reportes` | **Sí** | **Sí** | Acceso completo a consulta y descarga de cortes históricos. |
| **Usuario Operativo (sin permiso)** | Ninguno en repositorio | **No** | **No** | Pestaña no visible en menú; intento directo responde con mensaje `MSG-SIT-ERR-126`. |
| **Empresa Colaboradora (EECC sin permiso)**| Ninguno en repositorio | **No** | **No** | Bloqueo absoluto de acceso por control de perfiles. |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Barra de Acceso y Filtros de Cabecera ("Repositorio Reportes")

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Pestaña / Menú de Acceso** | Enlace de Navegación | Barra superior / Menú lateral | Da acceso a la vista dedicada de Repositorio de Reportes dentro de Cell Inventory. |
| **Selector de Rango de Fechas** | Selector Calendario Dual (Date Range Picker) | Cabecera | Permite ingresar o seleccionar un periodo de fechas (ej: `01/09/2026 ~ 31/10/2026`). Valida que la fecha inicial no sea posterior a la fecha final (`RN-SIT-184`). |
| **Botón "FILTRAR"** | Botón de acción secundario | Cabecera | Ejecuta la consulta filtrando los cortes mensuales dentro del intervalo seleccionado. |
| **Botón "LIMPIAR"** | Botón secundario outline | Cabecera | Restablece el selector de fechas y vuelve a listar todo el catálogo histórico disponible (`RN-SIT-182`). |
| **Contador de Respaldos** | Etiqueta informativa | Cabecera de grilla | Muestra el número total de respaldos listados en pantalla (ej: *"Total 24 respaldos disponibles"*). |

### 4.2 Grilla de Respaldos Históricos (Catálogo de Snapshots)

| Columna / Control | Formato / Visualización | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Fecha** | `DD/MM/YYYY hh:mm A` (ej: `30/09/2026 11:12 PM`) | Informa la marca de tiempo exacta en que se cerró y consolidó el corte mensual. |
| **Nombre de Archivo** | Texto monospaciado con enlace/icono de descarga | Presenta el nombre canónico del archivo generado (`report-cells-DD-MM-YYYY.csv` o `report-cells-geo-DD-MM-YYYY.csv`). |
| **Botón "DESCARGAR"** | Botón de acción por fila (`📥 DESCARGAR`) | Al hacer clic: <br>1. Despliega Toast informativo de inicio de descarga (`MSG-SIT-SUC-013`).<br>2. Negocia el enlace seguro de corta duración (15 minutos).<br>3. Inicia la descarga directa del archivo CSV en el navegador web (`RN-SIT-181`). |
| **Paginador Inferior** | Controles de paginación con selector de tamaño | Permite navegar entre páginas de resultados y alternar la visualización en bloques de 10, 25 o 50 registros por página. |

---

## 5. Reglas de Negocio y Lógica de Operación

### `RN-SIT-179`: Ejecución Automática Programada a Cierre de Mes (Snapshot Batch)
* **Periodicidad y Disparador:** El sistema activa de manera desatendida y automática el corte mensual el último día de cada mes a las 23:59:59 (hora de Perú).
* **Cálculo de Fin de Mes:** La lógica determina dinámicamente el último día calendario según el mes en curso y contempla años bisiestos (28 o 29 de febrero, 30 de abril/junio/septiembre/noviembre, 31 de meses restantes).
* **Alcance de Extracción:**
  - Extrae la totalidad del parque celular nacional activo y sin filtros.
  - Genera dos archivos independientes:
    1. **Reporte de Celdas:** 41 columnas técnicas oficiales.
    2. **Reporte Geo:** 58 columnas técnicas, geográficas y de infraestructura.
* **Registro de Auditoría de Ejecución:** Cada proceso completado registra su identificador de corte, periodo contable (`YYYY-MM`), tipo de reporte, nombre de archivo, tamaño en bytes, conteo exacto de registros y fecha/hora de finalización.

### `RN-SIT-180`: Inmutabilidad, Versionado y Protección WORM en Almacenamiento Cloud
* **Destino de Almacenamiento:** Los archivos se depositan directamente en un repositorio cloud de objetos bajo la estructura jerárquica de carpetas por año y mes: `snapshots/cell-inventory/YYYY/MM/`.
* **Protección WORM (*Write Once, Read Many*):** Los archivos quedan protegidos bajo directivas de bloqueo de objetos. Queda estrictamente prohibida su modificación, renombrado o eliminación manual o automatizada.
* **Integridad Criptográfica:** El sistema verifica un código de integridad criptográfica SHA-256 en el momento de creación, garantizando que el archivo descargado por cualquier usuario sea idéntico y sin alteraciones.

### `RN-SIT-181`: Descarga Desacoplada y Segura mediante URLs Prefirmadas (Presigned URLs)
* **Mecanismo de Descarga:** Al accionar el botón `DESCARGAR`, el sistema no transfiere el archivo a través de la memoria del servidor de aplicaciones. En su lugar, emite un enlace seguro temporal firmado digitalmente.
* **Vigencia del Enlace:** El enlace posee una validez estricta de 15 minutos (900 segundos). Esta vigencia ha sido validada y confirmada funcionalmente como suficiente para asegurar descargas completas en enlaces corporativos o conexiones de campo con ancho de banda reducido.
* **Caducidad:** Si un usuario intenta reutilizar un enlace después de los 15 minutos, el sistema deniega la descarga y notifica con el mensaje `MSG-SIT-ERR-124`.

### `RN-SIT-182`: Política de Retención Histórica y Ciclo de Vida de Snapshots
* **Disponibilidad Activa:** Los cortes mensuales permanecen listados y disponibles para descarga inmediata en la bandeja durante un mínimo de 36 meses (3 años).
* **Ciclo de Vida:** Pasados los 36 meses, los archivos pueden pasar a custodia de archivo de largo plazo conforme a las políticas de retención corporativas.

### `RN-SIT-183`: Tolerancia a Fallos, Reintentos Exponenciales y Alertas de Observabilidad
* **Manejo de Errores en Generación:** Si durante la ejecución nocturna ocurre una interrupción técnica, el sistema realiza hasta 3 intentos automáticos de reejecución espaciados en intervalos progresivos (5 minutos, 15 minutos y 30 minutos).
* **Notificación de Contingencia:** Si tras los reintentos no es posible culminar el corte, se marca el respaldo como `FALLIDO` y se dispara una alerta técnica prioritaria al equipo de soporte. Un archivo en estado fallido no permite descarga y notifica `MSG-SIT-ERR-125`.

### `RN-SIT-184`: Control de Acceso y Autorización RBAC a la Bandeja de Repositorio de Reportes
* **Acceso Condicionado a Privilegio:** El acceso a la vista "Repositorio Reportes" y la descarga de sus archivos requiere que el rol del usuario contenga el permiso oficial `Visualizar Repositorio Reportes`.
* **Universalidad sin Distinción de Empresa:** Se autoriza a personal interno y a personal de empresas colaboradoras (EECC / torreras), siempre y cuando su perfil cuente explícitamente con dicho permiso habilitado.
* **Bloqueo y Seguridad:** Los intentos de ingreso de usuarios no autorizados son denegados con el mensaje `MSG-SIT-ERR-126`.

### `RN-SIT-174`: Estándar de Formato, Delimitador y Codificación CSV
* **Codificación:** UTF-8 sin marca de orden de bytes (BOM).
* **Delimitador:** Pleca vertical (`|`).
* **Tratamiento de Textos y Fechas:** Textos protegidos con comillas dobles y fechas en formato canónico peruano `DD/MM/YYYY`.

---

## 6. Diagrama de Flujo del Proceso Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Proceso Batch Nocturno (Último Día de Mes)"]
        A(["🟢 Inicio: 23:59:59 Último Día Mes"]) --> B["Calcular último día calendario y año bisiesto"]
        B --> C["Extraer parque nacional completo de celdas (41 col) y geo (58 col)"]
        C --> D["Generar archivos CSV con delimitador pleca '|' y codificación UTF-8"]
        D --> E["Calcular código de integridad SHA-256"]
        E --> F["Depositar archivos en Almacenamiento Cloud con bloqueo WORM"]
        F --> G{"¿Carga exitosa en Cloud?"}
        G -- "Sí" --> H["Registrar metadatos en estado COMPLETADO"]
        H --> I(["🔴 Fin Proceso Batch: Respaldos Disponibles"])
        G -- "No" --> J{"¿Reintentos agotados? (Máx. 3)"}
        J -- "No" --> K["Reintentar con espera exponencial (5, 15, 30 min)"]
        K --> F
        J -- "Sí" --> L["Marcar respaldo en estado FALLIDO y emitir alerta técnica"]
        L --> M(["🔴 Fin con Error en Proceso Batch"])
    end

    subgraph S2 ["2. Proceso Interactivo del Usuario ('Repositorio Reportes')"]
        N(["🟢 Inicio: Usuario navega a Repositorio Reportes"]) --> O{"¿Posee permiso 'Visualizar Repositorio Reportes'?"}
        O -- "No" --> P["Denegar acceso y mostrar mensaje de error MSG-SIT-ERR-126"]
        P --> Q(["🔴 Fin: Acceso Bloqueado"])
        O -- "Sí" --> R["Presentar grilla con respaldos ordenados cronológicamente"]
        R --> S{"¿Aplica filtro por rango de fechas?"}
        S -- "Sí" --> T{"¿Fecha inicial <= Fecha final?"}
        T -- "No" --> U["Mostrar mensaje de error MSG-SIT-ERR-127"]
        U --> R
        T -- "Sí" --> V["Actualizar grilla con respaldos del rango"]
        V --> W{"¿Existen resultados?"}
        W -- "No" --> X["Mostrar mensaje informativo MSG-SIT-INF-015"]
        W -- "Sí" --> Y["Mostrar listado filtrado de respaldos"]
        S -- "No" --> Y
        Y --> Z["Usuario presiona botón DESCARGAR de una fila"]
        Z --> AA{"¿Estado del respaldo es COMPLETADO?"}
        AA -- "No" --> AB["Mostrar mensaje de error MSG-SIT-ERR-125"]
        AA -- "Sí" --> AC["Emitir notificación de inicio de descarga MSG-SIT-SUC-013"]
        AC --> AD["Generar enlace seguro temporal (vigencia 15 min)"]
        AD --> AE["Iniciar descarga directa del archivo CSV en navegador"]
        AE --> AF(["🔴 Fin: Descarga Exitosa"])
    end
```

---

## 7. Catálogo de Mensajes del Sistema

### 7.1 Mensaje de Éxito / Feedback de Descarga
* **`MSG-SIT-SUC-013`**: *"Iniciando descarga del respaldo correspondiente al periodo {periodo}..."*  
  - **Tipo:** Notificación flotante (Toast verde).  
  - **Detonante:** Al hacer clic sobre el botón `DESCARGAR` de una fila con respaldo completado.

### 7.2 Mensajes de Error y Bloqueo
* **`MSG-SIT-ERR-124`**: *"El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente."*  
  - **Tipo:** Notificación de error (Toast rojo o modal informativo).  
  - **Detonante:** Cuando el enlace temporal supera los 15 minutos de vigencia antes de completar la descarga.
* **`MSG-SIT-ERR-125`**: *"El reporte solicitado se encuentra en proceso de sincronización o no está disponible."*  
  - **Tipo:** Notificación de advertencia/error.  
  - **Detonante:** Al intentar descargar un corte mensual que se encuentra en ejecución o cuyo estado final fue `FALLIDO`.
* **`MSG-SIT-ERR-126`**: *"No cuenta con los permisos necesarios para acceder al repositorio de reportes históricos."*  
  - **Tipo:** Banner o pantalla de acceso denegado.  
  - **Detonante:** Cuando un usuario sin el permiso `Visualizar Repositorio Reportes` intenta ingresar a la sección o solicitar datos.
* **`MSG-SIT-ERR-127`**: *"El rango de fechas seleccionado es inválido. La fecha inicial no puede ser posterior a la fecha final."*  
  - **Tipo:** Mensaje de validación bajo el selector de fechas o Toast de alerta.  
  - **Detonante:** Cuando el usuario define una fecha inicial mayor que la fecha final en el filtro de cabecera.

### 7.3 Mensajes Informativos
* **`MSG-SIT-INF-015`**: *"No se encontraron respaldos históricos que coincidan con los criterios de búsqueda seleccionados."*  
  - **Tipo:** Mensaje central en grilla vacía.  
  - **Detonante:** Cuando la consulta por rango de fechas no arroja cortes disponibles en dicho intervalo.
* **`MSG-SIT-INF-016`**: *"Generando enlace seguro de descarga..."*  
  - **Tipo:** Micro-indicador de carga / spinner temporal en el botón presionado.  
  - **Detonante:** Durante los milisegundos en que el sistema prepara el enlace firmado de descarga.

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-SIT-036 @scheduler @happy_path
Scenario: Ejecución programada exitosa de snapshots de fin de mes
  Given que es el último día calendario del mes a las 23:59:59 (hora de Perú)
  When el sistema ejecuta de forma automática el proceso desatendido de fin de mes
  Then genera el snapshot nacional de "Reporte de Celdas" con 41 columnas delimitadas por pleca "|"
  And genera el snapshot nacional de "Reporte Geo" con 58 columnas delimitadas por pleca "|"
  And almacena ambos archivos en el repositorio cloud bajo la ruta "snapshots/cell-inventory/YYYY/MM/"
  And aplica la política de inmutabilidad y protección WORM para evitar modificaciones
  And registra el estado "COMPLETADO" junto con su código de verificación de integridad

@HU-SIT-036 @ui @consult @happy_path
Scenario: Visualización y navegación en la bandeja "Repositorio Reportes"
  Given que el usuario cuenta con el permiso oficial "Visualizar Repositorio Reportes"
  When ingresa a la opción "Repositorio Reportes" en el módulo Cell Inventory
  Then visualiza la grilla con el catálogo cronológico descendente de cortes mensuales generados
  And cada registro presenta la Fecha y Hora de corte, Nombre de Archivo y el botón de acción "DESCARGAR"
  And el paginador inferior permite ajustar la visualización a 10, 25 o 50 registros por página

@HU-SIT-036 @ui @filter
Scenario: Filtrado de cortes mensuales por rango de fechas
  Given que el usuario se encuentra en la pantalla "Repositorio Reportes"
  When selecciona en el selector de fechas el rango "01/08/2026" al "31/10/2026" y hace clic en "FILTRAR"
  Then la grilla se actualiza mostrando únicamente los cortes mensuales comprendidos en dicho rango
  And si no existen registros dentro del intervalo seleccionado se presenta el mensaje "No se encontraron respaldos históricos que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-015)

@HU-SIT-036 @ui @filter_validation @negative
Scenario: Validación de consistencia temporal en el filtro de fechas
  Given que el usuario abre el selector de fechas en la cabecera
  When selecciona una fecha inicial "30/10/2026" y una fecha final "01/10/2026"
  And presiona el botón "FILTRAR"
  Then el sistema detiene la consulta y despliega la advertencia "El rango de fechas seleccionado es inválido. La fecha inicial no puede ser posterior a la fecha final." (MSG-SIT-ERR-127)

@HU-SIT-036 @download @happy_path
Scenario: Descarga exitosa de un respaldo histórico congelado
  Given que el usuario visualiza en la grilla el corte "report-cells-30-09-2026.csv" con estado completado
  When hace clic sobre el botón "DESCARGAR"
  Then el sistema despliega el mensaje "Iniciando descarga del respaldo correspondiente al periodo 2026-09..." (MSG-SIT-SUC-013)
  And genera un enlace seguro temporal con vigencia de 15 minutos
  And el navegador web inicia la descarga del archivo CSV directamente desde el almacenamiento cloud
  And el archivo descargado conserva la estructura de 41 columnas separadas por "|" en codificación UTF-8 sin BOM

@HU-SIT-036 @download @expired_link @negative
Scenario: Intento de descarga mediante enlace con tiempo expirado
  Given que un enlace de descarga ha sobrepasado los 15 minutos desde su emisión
  When el usuario intenta iniciar la transferencia del archivo mediante dicho enlace
  Then el sistema bloquea la descarga y presenta el mensaje "El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente." (MSG-SIT-ERR-124)

@HU-SIT-036 @security @rbac @negative
Scenario: Bloqueo de acceso a usuario sin privilegios asignados
  Given que el usuario no tiene configurado el permiso "Visualizar Repositorio Reportes" en su perfil
  When intenta acceder a la ruta de "Repositorio Reportes"
  Then el sistema deniega el acceso a la pantalla
  And presenta el mensaje informativo "No cuenta con los permisos necesarios para acceder al repositorio de reportes históricos." (MSG-SIT-ERR-126)
```

---

## 9. Matriz de Trazabilidad de Requerimientos

| Requerimiento Funcional | Componente UI / Proceso | Reglas de Negocio Asociadas | Mensajes Involucrados | Criterio de Aceptación BDD |
| :--- | :--- | :--- | :--- | :--- |
| **Generación automática a fin de mes** | Tarea desatendida programada | `RN-SIT-179`, `RN-SIT-174`, `RN-SIT-180` | N/A (Registro interno) | `Scenario: Ejecución programada exitosa de snapshots de fin de mes` |
| **Protección WORM e Integridad** | Repositorio Cloud de Objetos | `RN-SIT-180` | N/A (Bloqueo en storage) | `Scenario: Ejecución programada exitosa de snapshots de fin de mes` |
| **Listado y Navegación Histórica** | Grilla "Repositorio Reportes" | `RN-SIT-182`, `RN-SIT-184` | `MSG-SIT-INF-015` | `Scenario: Visualización y navegación en la bandeja "Repositorio Reportes"` |
| **Filtrado por Fechas y Consistencia** | Date Range Picker y Botón FILTRAR | `RN-SIT-184` | `MSG-SIT-ERR-127`, `MSG-SIT-INF-015` | `Scenario: Filtrado de cortes mensuales por rango de fechas`, `Scenario: Validación de consistencia temporal...` |
| **Descarga Segura Desacoplada (15 min)** | Botón `DESCARGAR` por fila | `RN-SIT-181` | `MSG-SIT-SUC-013`, `MSG-SIT-ERR-124`, `MSG-SIT-ERR-125` | `Scenario: Descarga exitosa de un respaldo histórico congelado`, `Scenario: Intento de descarga mediante enlace con tiempo expirado` |
| **Gobernanza RBAC Universal** | Menú y Validación de Acceso | `RN-SIT-184`, `RN-SIT-005` | `MSG-SIT-ERR-126` | `Scenario: Bloqueo de acceso a usuario sin privilegios asignados` |

---

## 10. Evidencias Visuales y Referencias de Pantalla

### Referencia Visual 01: Pantalla Principal "Repositorio Reportes"
* **Ubicación:** `assets/vista_listado_repositorio_reportes.png`
* **Descripción:** Muestra la vista general del submódulo en Cell Inventory, con la ruta de navegación (breadcrumb), el filtro de rango de fechas en la cabecera, la grilla de datos con columnas Fecha y Nombre de Archivo conteniendo el botón `DESCARGAR`, y el paginador inferior configurable.

### Referencia Visual 02: Despliegue de Selector de Rango de Fechas
* **Ubicación:** `assets/filtro_fecha_1_repositorio_reportes.png`
* **Descripción:** Muestra el selector de fechas interactivo desplegado en pantalla, permitiendo al usuario navegar entre meses y años para delimitar el intervalo temporal de consulta.

### Referencia Visual 03: Confirmación de Rango Seleccionado
* **Ubicación:** `assets/filtro_fecha_2_repositorio_reportes.png`
* **Descripción:** Detalle visual de la selección de fecha de corte final en el calendario y visualización del rango seleccionado listo para ejecutar el botón `FILTRAR`.

