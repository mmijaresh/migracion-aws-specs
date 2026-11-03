---
id: HU-SIT-034
title: "Especificación Funcional: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-034 -- Especificación Funcional: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-034
* **Título:** Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda
* **Épica:** Gestión y Consulta Individual de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Vista de Listado General de Celdas), HU-SIT-033 (Edición Individual de Parámetros de Celda)
* **Prioridad:** Alta
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado y catálogo oficial de reglas de negocio. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la gestión operativa del inventario de celdas celulares móviles a nivel nacional, los elementos de red sufren reconfiguraciones técnicas continuas (ajustes de orientación angular de azimuth, inclinaciones mecánicas y eléctricas de antenas, variación de potencia de transmisión, cambio de modelos de equipos BBU o recálculos de PIRE). 

En el sistema legacy, los auditores de red, jefaturas de ingeniería y operadores de telecomunicaciones experimentaban los siguientes problemas e incertidumbres:
* **Falta de Trazabilidad Histórica Inmediata:** Cuando surgían degradaciones de cobertura o quejas de tráfico móvil, los ingenieros no disponían de un mecanismo ágil y centralizado para identificar qué parámetro se modificó, quién realizó la intervención y en qué fecha/hora exacta se produjo.
* **Sobrecarga de Información y Dificultad para Detectar Cambios:** Al consultar un historial, se presentaban listados planos de todos los campos sin discriminar cuáles habían cambiado realmente, obligando al operador a comparar visualmente más de 25 campos técnicos uno por uno.
* **Ausencia de Mecanismos de Búsqueda Acotada:** No existía un filtrado independiente que permitiera auditar rápidamente las intervenciones de un usuario específico o las acciones ejecutadas durante una ventana de mantenimiento en una fecha determinada.
* **Riesgo de Fugas de Información hacia Contratistas Externos:** La falta de controles de acceso preventivos en la interfaz exponía información estratégica y bitácoras operativas internas a perfiles externos o colaboradoras que no deben acceder a estos registros.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la consola de **Consulta y Visualización del Log de Auditoría de Celdas** integrada en la grilla principal de *Cell Inventory* (`HU-SIT-013`) bajo arquitectura web moderna en Angular 17+:
1. **Acceso Contextual Seguro:** Habilitación de la opción *"Ver Log"* en el menú contextual de fila (`⋮`) de la tabla de celdas, gobernada estrictamente por el permiso `Visualizar Log Auditoria Cell`.
2. **Línea de Tiempo Cronológica Descendente:** Despliegue de tarjetas de eventos ordenadas del cambio más reciente al más antiguo, con fecha y hora con precisión de segundos (`DD/MM/YYYY HH:mm:ss`), usuario responsable y tipo de acción (`creacion`, `actualizacion`, `eliminacion`).
3. **Cálculo y Visualización Diferencial (Delta):** En eventos de actualización, la interfaz calcula y expone exclusivamente los atributos que sufrieron modificaciones, comparando en dos columnas paralelas "Valores antiguos" vs "Valores nuevos".
4. **Filtros Multicriterio con Limpieza Rápida:** Filtros independientes por nombre exacto de `Usuario` y por `Fecha` (`DD/MM/YYYY`), cada uno provisto de un botón individual `(X)` de limpieza inmediata.
5. **Paginación a Nivel de Servidor:** Navegación en bloques fijos de 10 eventos por página que garantiza tiempos de respuesta óptimos aun en celdas con cientos de eventos históricos.
6. **Exportación Asíncrona Dual:** Capacidad de descargar el historial de cambios completo o filtrado de la celda a formatos estándar CSV y Excel.

### 2.3 Valor de Negocio y Beneficios
* **Garantía de No Repudio y Auditoría Estricta:** Registro inmutable que respalda auditorías regulatorias y técnicas ante incidencias operativas.
* **Eficiencia en la Resolución de Incidencias:** Reducción del tiempo de diagnóstico de fallas de cobertura de horas a minutos mediante la detección visual instantánea del delta modificado.
* **Seguridad y Cumplimiento de Gobernanza:** Exclusión total de empresas colaboradoras externas conforme a las directivas de seguridad corporativas (`RN-SIT-005`).

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en el Log de Celdas |
| :--- | :--- | :--- |
| **Auditor de Red / Ingeniero RF** | Personal Interno Telefónica / Integratel | Consulta el historial de cambios, analiza variaciones técnicas de radio y exporta bitácoras para informes. |
| **Administrador del Sistema** | Personal Interno Telefónica / Integratel | Monitorea la actividad global, audita ejecuciones de cargas masivas y valida la integridad de los registros. |
| **Operador de Inventario Celular** | Personal Interno Telefónica / Integratel | Verifica la correcta aplicación de cambios tras intervenciones manuales o batch. |
| **Contratista / Torrero (EECC)** | Empresa Colaboradora Externa | **Acceso Denegado de forma absoluta.** No posee visibilidad de la opción "Ver Log" ni acceso a la ruta de auditoría. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Asignado | ¿Visualiza Opción "Ver Log"? | ¿Accede a `/cell-inventory/logdetails/:codigoCelda`? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador** | `Visualizar Log Auditoria Cell` | **Sí** | **Sí** | Acceso completo de consulta, filtrado y exportación. |
| **Ingeniero RF / Auditor** | `Visualizar Log Auditoria Cell` | **Sí** | **Sí** | Acceso completo de consulta, filtrado y exportación. |
| **Operador Solo Lectura Celdas** | Solo `Visualizar celdas` | **No** | **No** | Opción oculta en menú de fila; intento directo retorna `HTTP 403 Forbidden` (`MSG-SIT-ERR-121`). |
| **Contratista / Torrero (EECC)** | Ninguno en auditoría | **No** | **No** | Opción oculta; acceso bloqueado preventivamente (`RN-SIT-005`). |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Punto de Entrada: Grilla Principal de Celdas (`HU-SIT-013`)
* **Ubicación:** Menú contextual desplegable (`⋮` o `...`) en la columna "Acción" de cada fila de celda.
* **Opción:** *"Ver Log"* con ícono de historial / reloj.
* **Regla de Visualización Poka-Yoke:** Solo se presenta si el usuario autenticado posee el permiso `Visualizar Log Auditoria Cell` (`RN-SIT-168`). Al seleccionarla, navega hacia la ruta `/cell-inventory/logdetails/{codigoCelda}`.

### 4.2 Cabecera y Barra Superior de la Pantalla de Log
* **Breadcrumb (Migas de Pan):** `Inicio / Cell Inventory` (permite retornar con un clic al listado general de celdas).
* **Título Principal:** Texto destacado en formato `LOG CELDA: {codigo_celda}` (ejemplo: `LOG CELDA: C000193381`).
* **Botón Secundario "EXPORTAR":** Permite descargar el historial consultado en formato CSV o Excel.
* **Botón Primario "FILTRAR":** Dispara la búsqueda en servidor con los criterios diligenciados.

### 4.3 Barra de Filtros de Búsqueda

| Control en Pantalla | Tipo de Componente | Obligatorio | Comportamiento Funcional y Validaciones | Botón de Limpieza |
| :--- | :--- | :---: | :--- | :---: |
| **Usuario** | Campo de texto plano | No | Búsqueda por coincidencia de nombre exacto del usuario responsable de la acción. No dispone de autocompletado reactivo ni sugerencias dinámicas (`RN-SIT-173`). | Botón individual `(X)` |
| **Fecha** | Selector de fecha (Datepicker) | No | Selector calendario con formato `DD/MM/YYYY`. Valida sintaxis estricta de fecha calendario sin restringir fechas futuras (`RN-SIT-173`). Si el formato no coincide, emite `MSG-SIT-ERR-120`. | Botón individual `(X)` |

### 4.4 Tarjetas de Eventos de Auditoría (Timeline)

Cada tarjeta representa un evento de auditoría y se compone de dos secciones claramente diferenciadas:
1. **Encabezado del Evento:**
   - **Ícono del Evento:** Ícono circular que representa modificación o registro histórico.
   - **Marca Temporal:** Fecha y hora exacta de ejecución con precisión de segundos: `DD/MM/YYYY HH:mm:ss` (ej: `12/10/2026 11:22:00`).
   - **Metadatos de Acción y Usuario:** Cadena estructurada en formato:  
     `acción: {tipo_accion} | usuario acción: {nombre_completo_usuario}`  
     Tipos de acción posibles: `actualizacion`, `creacion`, `eliminacion`.
2. **Cuerpo Comparativo del Evento:**
   - **Columna "Valores antiguos":** Muestra la lista de atributos y sus valores previos a la intervención.
   - **Columna "Valores nuevos":** Muestra la lista de atributos y sus valores resultantes tras la intervención.

### 4.5 Reglas de Presentación Comparativa según Tipo de Acción (`RN-SIT-171`)

| Tipo de Acción | Comportamiento en "Valores antiguos" | Comportamiento en "Valores nuevos" | Propósito Funcional |
| :--- | :--- | :--- | :--- |
| **`actualizacion`** | Muestra **únicamente los atributos modificados** con su valor previo a la mutación. | Muestra **únicamente los atributos modificados** con su nuevo valor asignado. | Enfoque Delta: permite al analista ver de inmediato qué cambió sin revisar campos intactos. |
| **`creacion`** | Se presenta vacía o con comillas vacías (`""`). | Muestra la lista completa de los **27 atributos técnicos iniciales** registrados en el alta. | Registrar el estado base fundacional de la celda. |
| **`eliminacion`** | Detalla la totalidad de los atributos técnicos que poseía la celda en su último estado activo. | Se presenta vacía o con etiqueta de estado inactivo/eliminado. | Preservar evidencia del último estado antes de la baja. |

### 4.6 Matriz de los 27 Atributos Técnicos Auditables Soportados

| # | Atributo Auditable | Bloque Técnico | Descripción Funcional |
| :-: | :--- | :--- | :--- |
| 1 | `codigo_unico_id` | Identificación / Sitio | Código Único del sitio físico portante donde se ubica la celda. |
| 2 | `sector_fisico` | Red / Sectorización | Posición física o número de sector en la estructura de torre. |
| 3 | `sector_logico` | Red / Sectorización | Sector lógico configurado en la unidad de procesamiento BBU. |
| 4 | `ci_sac` | Red / Identificadores | Cell Identifier / Service Area Code. |
| 5 | `tilt_mecanico` | Antena / RF | Inclinación mecánica del soporte físico de la antena en grados. |
| 6 | `tilt_electrico` | Antena / RF | Inclinación eléctrica del lóbulo principal de radiación en grados. |
| 7 | `altura_antena` | Antena / Infraestructura | Altura del centro de radiación sobre el nivel del suelo en metros. |
| 8 | `azimuth` | Antena / RF | Orientación angular respecto al norte geográfico (0° a 360°). |
| 9 | `jumper_id` | Conectividad / Cableado | Modelo de cable coaxial flexible de conexión (jumper). |
| 10 | `longitud_jumper` | Conectividad / Cableado | Longitud física del jumper en metros. |
| 11 | `perdida_conector` | Conectividad / RF | Pérdida de inserción o atenuación en conectores en dB. |
| 12 | `estado_servicio_id` | Operatividad | Estado operativo de la celda (ej: En Servicio, Fuera de Servicio). |
| 13 | `fecha_puesta_servicio` | Hito Temporal | Fecha oficial de puesta en producción / activación comercial. |
| 14 | `modelo_antena_id` | Antena / Hardware | Modelo de antena de transmisión homologado instalado. |
| 15 | `nombre_nodo` | Identificación | Nombre identificador del nodo técnico de red. |
| 16 | `lac_tac` | Red / Identificadores | Local Area Code (GSM/UMTS) o Tracking Area Code (LTE). |
| 17 | `enode_b` | Red / Identificadores | Identificador de estación base eNodeB en tecnología LTE. |
| 18 | `potencia` | Antena / RF | Potencia de transmisión nominal en Watts o dBm. |
| 19 | `origen` | Auditoría / Ingesta | Vía de ejecución del cambio ("Carga masiva", "Manual", "API"). |
| 20 | `amplitud_beam` | Ingeniería RF | Ancho del haz horizontal de radiación derivado en grados. |
| 21 | `ganancia_antena` | Ingeniería RF | Ganancia nominal de la antena en dBi. |
| 22 | `pire` | Ingeniería RF | Potencia Isótropa Radiada Equivalente calculada. |
| 23 | `id` | Sistema | Identificador primario relacional del registro de celda. |
| 24 | `codigo` | Identificación | Código asignado a la celda celular (ej: `C000193381`). |
| 25 | `tecnologia` | Red / Frecuencia | Tecnología celular de acceso (1X, GSM, UMTS, LTE, CAMBIUM, NR). |
| 26 | `banda_frecuencia` | Red / Frecuencia | Rango de frecuencia operativa (ej: 850, 1900, AWS, 3500). |
| 27 | `modelo_equipo` | Hardware | Modelo de unidad base de procesamiento (ej: BBU5900). |

### 4.7 Componente de Paginación Inferior (`RN-SIT-172`)
* **Ubicación:** Pie de la pantalla de tarjetas de eventos.
* **Tamaño de Página:** Bloques fijos de **10 eventos por página**.
* **Controles:**
  - Botón `<` (Anterior): Deshabilitado en la página 1.
  - Botones numéricos de página: Destaca visualmente la página activa.
  - Botón `>` (Siguiente): Deshabilitado en la última página.
* **Persistencia de Filtros:** Al cambiar de página, se conservan intactos los filtros de Usuario y Fecha aplicados.

---

## 5. Reglas de Negocio Aplicables

* **`RN-SIT-005` [Seguridad y Segregación por Empresa - Bloqueante]:**
  - Los usuarios internos de Telefónica e Integratel tienen acceso a la consulta del log de auditoría a nivel nacional.
  - Las empresas colaboradoras (contratistas, proveedores y torreras externas) **no tienen permisos de auditoría bajo ninguna circunstancia**, quedando restringido su acceso sin importar la titularidad del sitio portante.
* **`RN-SIT-168` [Control de Acceso y Autorización RBAC en Backend - Bloqueante]:**
  - La opción "Ver Log" en la tabla de celdas y el acceso a `/cell-inventory/logdetails/:codigoCelda` exigen el permiso `Visualizar Log Auditoria Cell`.
  - Si el usuario carece de este permiso, la opción se oculta en la tabla y cualquier acceso directo por URL o petición al backend es denegado con `HTTP 403 Forbidden` y el mensaje oficial `MSG-SIT-ERR-121`: *"No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas."*.
* **`RN-SIT-169` [Inmutabilidad del Registro de Auditoría de Celdas - Mandatorio]:**
  - La bitácora y los eventos de auditoría histórica son estrictamente de solo lectura e inmutables (*Write-Once, Read-Only*).
  - Bajo ninguna circunstancia se permite modificar, sobrescribir, depurar o eliminar registros de log desde la interfaz de usuario ni mediante endpoints de servicio. No se habilitan acciones de reversión automática (rollback).
* **`RN-SIT-170` [Ordenamiento Cronológico Descendente por Defecto]:**
  - La visualización de los eventos de auditoría se presenta ordenada de forma predeterminada en orden cronológico descendente estricto (del evento más reciente al más antiguo, según marca temporal).
  - Cada tarjeta o entrada del historial debe exponer la fecha y hora exacta con precisión de segundos (`DD/MM/YYYY HH:mm:ss`), la acción ejecutada (`creacion`, `actualizacion`, `eliminacion`) y el usuario que realizó la operación.
  - En caso de fallas de conectividad durante la consulta, emite `MSG-SIT-ERR-119`: *"Ocurrió un error al obtener el historial de auditoría de la celda. Por favor, intente nuevamente."*.
* **`RN-SIT-171` [Cálculo y Visualización Delta en Eventos de Actualización]:**
  - Para eventos de auditoría clasificados como `actualizacion`, el sistema calcula y presenta exclusivamente el subconjunto diferencial (cálculo delta) de aquellos atributos técnicos que hayan sufrido modificaciones respecto a su estado inmediatamente anterior, mostrando en paralelo las columnas "Valores antiguos" y "Valores nuevos".
  - Para eventos de tipo `creacion`, la columna "Valores antiguos" se presenta vacía y la columna "Valores nuevos" detalla la totalidad de los atributos iniciales registrados de la celda.
* **`RN-SIT-172` [Paginación Obligatoria a Nivel de Servidor en Log de Celdas]:**
  - La recuperación y consulta de eventos de auditoría debe ejecutarse de forma paginada a nivel de servidor con un tamaño de bloque predeterminado de 10 eventos por página para preservar el rendimiento y optimizar el consumo de red.
  - El componente de paginación inferior debe permitir navegar entre páginas manteniendo los criterios de filtro aplicados.
* **`RN-SIT-173` [Filtrado Multicriterio Combinado y Acumulativo de Eventos de Log]:**
  - La pantalla permite acotar la consulta mediante dos criterios independientes y acumulativos:
    1. `Usuario`: Requiere ingresar el nombre exacto del usuario a consultar (no soporta autocompletado reactivo). Cuenta con botón individual `(X)` para limpiar el valor.
    2. `Fecha`: Selector de fecha calendario en formato `DD/MM/YYYY`. La validación se restringe únicamente al formato sintáctico de calendario sin bloquear fechas futuras. Cuenta con botón individual `(X)` para limpiar el valor.
  - Ambos filtros son opcionales. Al presionar "FILTRAR" sin parámetros ingresados, el sistema reinicia la consulta y presenta el historial completo paginado.
  - Si la fecha ingresada no cumple la sintaxis válida, emite `MSG-SIT-ERR-120`: *"El formato de la fecha seleccionada no es válido."*.
  - Si la búsqueda no arroja registros coincidentes, presenta el mensaje informativo `MSG-SIT-INF-013`: *"No se encontraron registros de auditoría para la celda seleccionada con los criterios aplicados."*.
  - Se habilita la exportación a formatos CSV y Excel del historial consultado.

---

## 6. Catálogo Oficial de Mensajería

| Código Mensaje | Tipo | Texto Oficial | Disparador / Causa Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-INF-013`** | Informativo | *"No se encontraron registros de auditoría para la celda seleccionada con los criterios aplicados."* | Desplegado cuando la celda no registra eventos con los filtros ingresados o la bitácora se encuentra vacía (`RN-SIT-173`). |
| **`MSG-SIT-ERR-119`** | Error | *"Ocurrió un error al obtener el historial de auditoría de la celda. Por favor, intente nuevamente."* | Notificación o alerta desplegada cuando la llamada asíncrona de consulta falla por indisponibilidad o timeout de red (`RN-SIT-170`). |
| **`MSG-SIT-ERR-120`** | Error / Validación | *"El formato de la fecha seleccionada no es válido."* | Alerta de validación en frontend cuando el usuario introduce una fecha que no cumple la sintaxis `DD/MM/YYYY` o es inexistente (`RN-SIT-173`). |
| **`MSG-SIT-ERR-121`** | Error / Seguridad | *"No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas."* | Alerta de seguridad y denegación de acceso cuando un usuario sin permiso intenta consultar la ruta o consumir el servicio (`RN-SIT-168`). |
| **`MSG-SIT-ERR-070`** | Error | *"La celda con código {codigo_celda} no existe o no se encuentra disponible."* | Desplegado al intentar consultar el log de un código de celda inexistente o dado de baja permanentemente. |

---

## 7. Flujo Operativo y Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Grilla General (Cell Inventory)"]
        A(["🟢 Inicio: Usuario autenticado"]) --> B["Navega a Cell Inventory (HU-SIT-013)"]
        B --> C["Ubica celda y hace clic en menú de fila (⋮)"]
        C --> D{"¿Tiene permiso<br>Visualizar Log Auditoria Cell?<br>(RN-SIT-168)"}
        D -- "No" --> E["🚫 Oculta opción 'Ver Log' en menú contextual"]
        D -- "Sí" --> F["Muestra opción 'Ver Log' y usuario hace clic"]
    end

    subgraph G2 ["2. Carga y Presentación de Auditoría"]
        F --> G["Navega a /cell-inventory/logdetails/:codigoCelda"]
        G --> H["Frontend solicita eventos al servidor (GET, page=0, size=10)"]
        H --> I{"¿Celda existe y<br>usuario autorizado?"}
        I -- "No Autorizado (403)" --> J["🔴 Bloquea acceso y emite MSG-SIT-ERR-121"]
        I -- "No Existe (404)" --> K["🔴 Emite MSG-SIT-ERR-070"]
        I -- "Exitoso (200 OK)" --> L["Renderiza cabecera 'LOG CELDA: {codigo}',<br>filtros y primeras 10 tarjetas cronológicas"]
    end

    subgraph G3 ["3. Interacción con Filtros y Delta"]
        L --> M{"¿Desea filtrar<br>o navegar?"}
        M -- "Filtrar por Usuario / Fecha" --> N["Ingresa usuario exacto o selecciona fecha DD/MM/YYYY"]
        N --> O{"¿Formato fecha válido?<br>(RN-SIT-173)"}
        O -- "Inválido" --> P["⚠️ Alerta: MSG-SIT-ERR-120"]
        O -- "Válido" --> Q["Hace clic en botón 'FILTRAR'"]
        Q --> R["Servidor aplica filtros combinados y retorna resultados"]
        R --> S{"¿Existen registros?"}
        S -- "No" --> T["ℹ️ Muestra: MSG-SIT-INF-013"]
        S -- "Sí" --> U["Renderiza tarjetas con comparativa delta (RN-SIT-171)"]
        
        M -- "Limpiar Filtro" --> V["Presiona botón (X) individual de campo y hace clic en FILTRAR"]
        V --> L

        M -- "Cambiar Página" --> W["Presiona control de paginación (<, >, pág)"]
        W --> X["Servidor entrega bloque solicitado preservando filtros (RN-SIT-172)"]

        M -- "Exportar Historial" --> Y["Presiona botón 'EXPORTAR' (CSV / Excel)"]
        Y --> Z["Descarga archivo streaming con el historial filtrado"]
    end

    U --> END(["🔴 Fin de la Consulta"])
    T --> END
    Z --> END
```

---

## 8. Escenarios de Aceptación BDD (Gherkin)

```gherkin
Feature: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda (HU-SIT-034)
  Como Auditor Técnico o Ingeniero de RF
  Quiero consultar el historial de auditoría de una celda seleccionada con cálculo diferencial
  Para validar qué atributos técnicos fueron modificados, quién los modificó y en qué fecha/hora exacta

  Background:
    Given el usuario se encuentra autenticado en la plataforma Sites Inventory
    And la celda con código "C000193381" se encuentra registrada en el inventario activo

  @smoke @happy_path
  Scenario: Consulta inicial exitosa del log de auditoría con orden cronológico descendente y paginación
    Given el usuario posee el permiso "Visualizar Log Auditoria Cell"
    And la celda "C000193381" registra 25 eventos históricos de auditoría
    When el usuario accede a la ruta "/cell-inventory/logdetails/C000193381"
    Then el sistema despliega la cabecera "LOG CELDA: C000193381"
    And el breadcrumb muestra la ruta "Inicio / Cell Inventory"
    And se visualizan los primeros 10 eventos de auditoría ordenados del más reciente al más antiguo
    And cada tarjeta presenta fecha y hora en formato "DD/MM/YYYY HH:mm:ss"
    And detalla la acción ejecutada y el usuario responsable
    And el componente de paginación inferior indica 3 páginas en total con la página 1 activa

  @delta @actualizacion
  Scenario: Visualización diferencial (delta) en evento de actualización técnica
    Given el usuario visualiza el log de la celda "C000193381"
    When localiza un evento de tipo "actualizacion" efectuado por "operador_rf_integratel"
    Then la columna "Valores antiguos" muestra únicamente los atributos modificados con su valor previo
    And la columna "Valores nuevos" muestra únicamente dichos atributos con su valor actualizado
    And los atributos que no sufrieron variaciones no se despliegan en la tarjeta

  @delta @creacion
  Scenario: Visualización de evento de creación inicial de celda
    Given el usuario navega a la última página del historial de la celda "C000193381"
    When visualiza el evento inicial de tipo "creacion"
    Then la columna "Valores antiguos" se presenta vacía
    And la columna "Valores nuevos" detalla la totalidad de los 27 atributos técnicos iniciales de la celda

  @filters @multicriterio
  Scenario: Filtrado combinado exitoso por nombre exacto de usuario y fecha calendario
    Given el usuario se encuentra en la pantalla de log de la celda "C000193381"
    When ingresa el usuario exacto "operador_rf_integratel" en el campo "Usuario"
    And selecciona la fecha "12/10/2026" en el selector "Fecha"
    And hace clic en el botón "FILTRAR"
    Then el sistema presenta únicamente los eventos que coincidan simultáneamente con el usuario y la fecha
    And actualiza el paginador inferior en función de las coincidencias encontradas

  @filters @negative @validation
  Scenario: Rechazo de búsqueda por formato de fecha inválido
    Given el usuario se encuentra en la pantalla de log de la celda "C000193381"
    When introduce manualmente "32/13/2026" en el campo "Fecha"
    And presiona el botón "FILTRAR"
    Then el sistema no ejecuta la consulta al servidor
    And despliega la alerta de validación "El formato de la fecha seleccionada no es válido." (MSG-SIT-ERR-120)

  @filters @empty_state
  Scenario: Búsqueda sin registros coincidentes con los filtros aplicados
    Given el usuario ingresa un usuario inexistente "usuario_sin_cambios" en el filtro
    When presiona el botón "FILTRAR"
    Then el sistema limpia la lista de tarjetas
    And presenta el mensaje informativo "No se encontraron registros de auditoría para la celda seleccionada con los criterios aplicados." (MSG-SIT-INF-013)

  @filters @clear
  Scenario: Limpieza individual de filtros mediante botón (X) y recarga completa
    Given el usuario tiene aplicados filtros en "Usuario" y "Fecha"
    When hace clic en el botón "(X)" del campo "Usuario"
    And hace clic en el botón "(X)" del campo "Fecha"
    And presiona el botón "FILTRAR"
    Then los campos de entrada quedan completamente limpios
    And el sistema recarga el listado completo de eventos paginado a 10 registros

  @security @rbac @forbidden
  Scenario: Denegación de acceso a contratista externo o usuario sin permiso
    Given un usuario con rol "TORRERO" o "CONTRATISTA" de empresa colaboradora (EECC)
    When intenta navegar directamente hacia la URL "/cell-inventory/logdetails/C000193381"
    Then el sistema bloquea la visualización
    And retorna código de estado HTTP 403 Forbidden
    And presenta el mensaje de error "No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas." (MSG-SIT-ERR-121)

  @export @csv
  Scenario: Exportación exitosa del historial de auditoría a archivo descargable
    Given el usuario visualiza el log de auditoría con o sin filtros aplicados
    When hace clic en el botón "EXPORTAR" y confirma la descarga en formato "CSV"
    Then el sistema inicia la descarga del archivo "auditoria_celda_C000193381.csv"
    And el archivo contiene la totalidad de los eventos y columnas auditables correspondientes
```

---

## 9. Evidencias Visuales y Trazabilidad As-Is / To-Be

### 9.1 Referencias Visuales As-Is

#### Referencia Visual 01: Botón y Menú de Acciones en Tabla de Celdas
* **Archivo local:** `assets/boton_acciones_celda_ver_log_auditoria.png`
* **Descripción:** Grilla principal de *Cell Inventory* que muestra el menú contextual de tres puntos (`⋮`) desplegado en la columna "Acción", conteniendo las opciones *"Editar celda"* y *"Ver Log"*.
* **Comportamiento To-Be:** Preservar la navegación contextual asegurando que la opción *"Ver Log"* solo se renderice a usuarios que cuenten con el permiso `Visualizar Log Auditoria Cell` (`RN-SIT-168`).

#### Referencia Visual 02: Vista Principal del Log de Auditoría y Barra de Filtros
* **Archivo local:** `assets/log_auditoria_celda_1.png`
* **Descripción:** Pantalla de log de auditoría con cabecera `LOG CELDA: C000193381`, breadcrumb `Inicio / Cell Inventory`, filtros de búsqueda por `Usuario` y `Fecha`, botón `FILTRAR`, y tarjetas de eventos con cálculo diferencial (delta) en eventos de actualización técnica.
* **Comportamiento To-Be:** Interfaz web reactiva y responsive con diseño ergonómico, tarjetas visuales con dos columnas ("Valores antiguos" vs "Valores nuevos") y botones de limpieza rápida `(X)` por campo.

#### Referencia Visual 03: Detalle de Alta/Creación y Paginación Inferior
* **Archivo local:** `assets/log_auditoria_celda_2.png`
* **Descripción:** Detalle de tarjeta de evento de creación inicial con la totalidad de los 27 parámetros técnicos poblados en "Valores nuevos" (columna antigua vacía) y la barra de paginación inferior de 10 en 10 registros.
* **Comportamiento To-Be:** Paginación optimizada a nivel de backend conservando el estado de los filtros durante la navegación.

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
* [x] Borrador funcional traspasado e inspeccionado (`04_borradores/HU-SIT-034/HU-SIT-034-input.md`).
* [x] Preguntas y definiciones de negocio cerradas con el analista funcional (búsqueda por usuario exacto, fecha sin restricción de futuro, limpieza por botón X individual, exportación To-Be incorporada y exclusión absoluta de EECC).
* [x] Reglas de negocio catalogadas y vinculadas formalmente en `01_glosario/reglas_negocio/sites_inventory.md` (`RN-SIT-005`, `RN-SIT-168` a `RN-SIT-173`).
* [x] Catálogo de mensajería oficial verificado (`MSG-SIT-INF-013`, `MSG-SIT-ERR-119`, `MSG-SIT-ERR-120`, `MSG-SIT-ERR-121`, `MSG-SIT-ERR-070`).
* [x] Evidencias visuales As-Is copiadas a la carpeta local de la historia (`assets/`).

### 10.2 Definition of Done (DoD)
* [x] Especificación funcional redactada sin entidades técnicas de base de datos ni sentencias SQL.
* [x] Diagrama de flujo de proceso modelado en Mermaid nativo blindado (sin combinaciones prohibidas de caracteres).
* [x] Escenarios de prueba BDD Gherkin completos (Happy path, cálculo delta, filtros combinados, fechas inválidas, control RBAC y exportación).
* [x] Visor interactivo HTML funcional generado con controles de zoom/pan y badge de estado `Generado`.
