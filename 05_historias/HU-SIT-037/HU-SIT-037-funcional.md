---
id: HU-SIT-037
title: "Especificación Funcional: Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-037 -- Especificación Funcional: Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-037
* **Título:** Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas
* **Épica:** Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Perfiles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Vista de Listado General de Celdas)
* **Prioridad:** Media
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, incorporando acuerdos de auditoría: sin sort en encabezados, disparo de filtro por clic en botón y modal estándar de frecuencias. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la infraestructura de red móvil de Sites Inventory, las celdas y sectores radioeléctricos requieren antenas debidamente homologadas por las áreas de ingeniería de red corporativa. Parámetros como los diagramas de radiación (apertura de haz vertical y horizontal), las bandas y sub-bandas de frecuencia en MHz y las ganancias directivas en dBi son insumos indispensables para el diseño de cobertura, cálculo de interferencias y generación de reportes regulatorios ante el Ministerio de Transportes y Comunicaciones (MTC) y OSIPTEL.

En la operativa previa, los ingenieros de radiofrecuencia (RF) y operadores se enfrentaban a las siguientes dificultades:
* **Falta de Visibilidad Centralizada:** Dificultad para consultar de forma rápida las especificaciones de radiación y ganancias de los modelos de antena instalados en campo o en fase de proyecto.
* **Inconsistencia en la Parametrización:** Existencia de múltiples variantes de nomenclatura técnica de antenas sin un catálogo maestro oficial y consultable.
* **Complejidad en la Auditoría de Frecuencias:** Ausencia de un visor ágil y desacoplado que permita revisar en una sola vista las distintas frecuencias configuradas para una misma antena multibanda o multihaz.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la funcionalidad de **Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas** en Sites Inventory:
1. **Bandeja Centralizada de Modelos de Antenas:** Disposición de una grilla tabular moderna en la ruta `/cell-inventory/antenna-models` que lista los 133 modelos de antena homologados en el catálogo nacional, ordenados cronológicamente por fecha de registro descendente (`RN-SIT-186`).
2. **Filtrado Dinámico Combinado:** Inclusión de campos de búsqueda por texto libre ("Nombre") y selectores desplegables para "Proveedor Antena" (25 fabricantes) y "Tipo Antena" (6 tipologías), combinados con lógica `AND` mediante clic explícito en el botón "FILTRAR".
3. **Limpieza Selectiva de Criterios:** Mecanismo de borrado individual con icono `X` en cada selector para permitir reajustar los filtros sin reiniciar la búsqueda completa (`RN-SIT-187`).
4. **Modal Dedicado de Consulta de Frecuencias:** Ventana emergente modal ("Tabla de frecuencias") accesible desde el menú contextual (`⋮`) de cada fila, que presenta las cotas de frecuencia inferior y superior en MHz, los anchos de haz vertical y horizontal en grados y las ganancias mínima y máxima en dBi (`RN-SIT-188`).
5. **Renderizado Preciso de Datos Técnicos:** Formateo estricto con dos decimales en todas las métricas numéricas y despliegue de un guion (`-`) para indicar ganancia mínima no especificada o nula (`RN-SIT-189`).
6. **Seguridad RBAC Estandarizada:** Control de acceso fundamentado en el permiso oficial `Visualizar Modelo Antenas`, sin restricciones arbitrarias entre personal interno y colaboradores externos autorizados (`RN-SIT-185`).

### 2.3 Valor de Negocio y Beneficios
* **Consistencia Técnica de Red:** Garantía de que los parámetros de radiofrecuencia utilizados en celdas provengan de modelos formalmente homologados.
* **Eficiencia Operativa:** Reducción del tiempo requerido por los ingenieros de RF para verificar especificaciones técnicas de antenas.
* **Auditabilidad y Cumplimiento:** Registro transparente de la fecha de alta de cada modelo y disponibilidad inmediata de datos para fiscalización regulatoria.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en el Catálogo de Antenas |
| :--- | :--- | :--- |
| **Ingeniero RF / Planificador de Red** | Personal Interno / Autorizado | Consulta especificaciones de modelos de antenas para asignación en celdas y cálculo de ganancias. |
| **Auditor de Telecomunicaciones** | Personal Interno / Autorizado | Valida la coherencia de los modelos y cotas de frecuencia reportados ante entes reguladores. |
| **Administrador de Sites Inventory** | Personal Interno | Gestiona el acceso al catálogo y supervisa la correcta catalogación de modelos y proveedores. |
| **Contratista / Empresa Colaboradora (EECC)** | Personal Externo Autorizado | Consulta el catálogo técnico exclusivamente si su perfil tiene asignado el permiso oficial. |
| **Usuario sin permiso específico** | Sin privilegio asignado | **Acceso Denegado.** No visualiza la opción en el menú lateral y cualquier intento de acceso es bloqueado (`MSG-SIT-ERR-128`). |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Visualiza Bandeja "Modelo Antenas"? | ¿Accede a "Ver Frecuencias"? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador** | `Visualizar Modelo Antenas` | **Sí** | **Sí** | Acceso total a la bandeja de modelos y al modal de frecuencias. |
| **Ingeniero RF (con permiso)** | `Visualizar Modelo Antenas` | **Sí** | **Sí** | Acceso completo de consulta, filtrado y visualización técnica. |
| **Contratista EECC (con permiso)** | `Visualizar Modelo Antenas` | **Sí** | **Sí** | Acceso habilitado para consulta técnica de especificaciones de antenas. |
| **Usuario Operativo (sin permiso)** | Ninguno en modelos antena | **No** | **No** | Acceso denegado; redirección con mensaje de error `MSG-SIT-ERR-128`. |
| **Contratista EECC (sin permiso)** | Ninguno en modelos antena | **No** | **No** | Bloqueo absoluto de acceso por matriz de seguridad RBAC. |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Cabecera y Bloque de Filtros de Búsqueda

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Filtro "Nombre"** | Campo de texto libre | Cabecera | Permite ingresar texto alfanumérico o nomenclatura parcial del modelo (ej: `AAU5356`). No distingue mayúsculas/minúsculas. Requiere presionar "FILTRAR" para buscar (Enter no dispara la búsqueda). |
| **Filtro "Proveedor Antena"** | Selector Desplegable con 'X' | Cabecera | Despliega los 25 fabricantes homologados (Huawei, ESB, Comba, etc.). Cuenta con icono `X` para borrado individual del filtro (`RN-SIT-187`). |
| **Filtro "Tipo Antena"** | Selector Desplegable con 'X' | Cabecera | Despliega las 6 clasificaciones técnicas (Sectorial X/Y/Z, Multibeam, etc.). Cuenta con icono `X` para anular la selección individualmente (`RN-SIT-187`). |
| **Botón "FILTRAR"** | Botón Secundario (Azul corporativo) | Cabecera | Combina los filtros activos mediante operador `AND` y actualiza reactivamente la grilla, paginador y totalizador (`RN-SIT-186`). |
| **Botón "CREAR MODELO ANTENA"** | Botón Primario Destacado (Fucsia/Magenta) | Extremo derecho | Dispara el flujo para dar de alta un nuevo modelo de antena (alcance formal de la historia `HU-SIT-038`). |

### 4.2 Grilla Principal de Modelos de Antena

| Columna en Tabla | Tipo de Visualización | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Acción** | Botón de tres puntos verticales (`⋮`) | Despliega el menú flotante con las opciones contextuales: "Editar modelo antena" y "Ver Frecuencias". |
| **Nombre** | Texto alfanumérico estándar | Nombre técnico oficial del modelo (ej: `AAU5356`, `ATR4518R25v06`). Encabezado estático sin ordenamiento (sort) interactivo (`RN-SIT-186`). |
| **Proveedor** | Texto en mayúsculas | Nombre comercial del fabricante homologado (ej: `HUAWEI`, `ESB`). Encabezado estático sin sort. |
| **Tipo** | Texto en mayúsculas | Clasificación técnica de la antena (ej: `SECTORIAL X/Y/Z`). Encabezado estático sin sort. |
| **Fecha Creación** | Formato fecha y hora (`D/MM/YYYY H:MM AM/PM`) | Marca temporal de registro en inventario (ej: `1/06/2026 10:51 AM`). Encabezado estático sin sort. |

### 4.3 Controles de Paginación y Resumen de Grilla

| Control | Formato de Visualización | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Botón Retroceso (`←`)** | Flecha de navegación izquierda | Retrocede a la página previa; se deshabilita en la primera página. |
| **Indicador de Página** | `Página X de Y` (ej: `Página 1 de 14`) | Indica la página activa y el total de páginas según los registros visibles. |
| **Botón Avance (`→`)** | Flecha de navegación derecha | Avanza a la página siguiente; se deshabilita en la última página. |
| **Totalizador General** | `de un total de {N}` (ej: `de un total de 133`) | Informa dinámicamente el universo total de registros coincidentes. |

### 4.4 Menú Contextual de Fila (Columna Acción)

| Opción de Menú | Icono | Comportamiento Funcional |
| :--- | :---: | :--- |
| **"Editar modelo antena"** | Lápiz (✏️) | Dirige al flujo de modificación de datos del modelo (alcance de `HU-SIT-039`). La operación es libre y no se bloquea por celdas activas en inventario. |
| **"Ver Frecuencias"** | Lista/Detalle (📋) | Abre la ventana modal "Tabla de frecuencias" correspondiente al modelo seleccionado (`RN-SIT-188`). |

### 4.5 Modal Secundario: "Tabla de frecuencias"

| Componente / Columna | Formato de Visualización | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Encabezado Modal** | Título estático: `Tabla de frecuencias` | Título centrado estándar sin interpolación del nombre del modelo (`RN-SIT-188`). |
| **Frecuencia Inferior** | Decimal en MHz (ej: `690.00`, `1695.00`) | Cota inferior del rango operativo de radiofrecuencia (`RN-SIT-189`). |
| **Frecuencia Superior** | Decimal en MHz (ej: `803.00`, `1990.00`) | Cota superior del rango operativo de radiofrecuencia (`RN-SIT-189`). |
| **Ancho Haz Vertical** | Decimal en grados (ej: `8.80`, `6.00`) | Ángulo de apertura del lóbulo de radiación en el plano vertical. |
| **Ancho Haz Horizontal** | Decimal en grados (ej: `68.00`, `60.00`) | Ángulo de apertura del lóbulo en el plano horizontal (utilizado por cálculos de beam). |
| **Ganancia Minima dBi** | Decimal o guion `-` (ej: `-`, `14.20`) | Ganancia mínima. Si es nula o no especificada, se muestra un guion `-` (`RN-SIT-189`). |
| **Ganancia Máxima dBi** | Decimal en dBi (ej: `15.50`, `16.80`) | Ganancia directiva máxima de antena en dBi (utilizada por cálculos de enlace). |
| **Paginador del Modal** | `← Página X de Y → de un total de {N}` | Permite navegar de 10 en 10 registros cuando un modelo tiene múltiples sub-bandas. |
| **Botón "CERRAR"** | Botón Primario (Azul corporativo) | Cierra el modal y restablece el foco en la grilla principal conservando la página y filtros previos. |

---

## 5. Reglas de Negocio y Lógica de Operación

### `RN-SIT-185`: Control de Acceso y Autorización RBAC al Catálogo de Modelos de Antenas
* **Regla de Autorización:** El acceso a la vista `/cell-inventory/antenna-models` y al modal de frecuencias técnicas exige que el perfil del usuario contenga el permiso oficial `Visualizar Modelo Antenas`.
* **Universalidad RBAC:** Aplica para personal interno y para usuarios de empresas colaboradoras (EECC / contratistas) que cuenten con este permiso explícito.
* **Bloqueo y Respuesta:** Si el usuario no cuenta con el permiso, el sistema deniega el acceso y presenta el mensaje oficial `MSG-SIT-ERR-128`.

### `RN-SIT-186`: Criterio de Búsqueda y Filtrado Dinámico de Modelos de Antenas
* **Comportamiento Inicial:** En la carga inicial de pantalla, el sistema lista el catálogo completo de 133 modelos ordenados por fecha de creación descendente (`created_at DESC`), con paginador en "Página 1 de 14" y totalizador "de un total de 133".
* **Filtros Opcionales Combinados (`AND`):** El usuario puede filtrar por `Nombre` (búsqueda parcial insensible a mayúsculas/minúsculas), `Proveedor Antena` y `Tipo Antena`. Los criterios se combinan mediante operador `AND`.
* **Disparo Obligatorio por Clic:** La búsqueda se activa exclusivamente al hacer clic sobre el botón "FILTRAR". Presionar la tecla `Enter` dentro del input de texto no acciona el filtrado automáticamente.
* **Encabezados Estáticos sin Sort:** Las columnas de la grilla (`Nombre`, `Proveedor`, `Tipo`, `Fecha Creación`) poseen encabezados estáticos que no realizan ordenamiento interactivo (sort) al hacer clic.
* **Sin Resultados Coincidentes:** Si la combinación de filtros no arroja ningún modelo, la grilla no muestra filas y despliega el mensaje informativo `MSG-SIT-INF-017`.

### `RN-SIT-187`: Limpieza y Reseteo Selectivo de Filtros de Antenas
* **Borrado Individual en Selectores:** Cada selector desplegable (`Proveedor Antena` y `Tipo Antena`) cuenta con un icono de borrado rápido (`X`) que anula la selección de dicho campo sin afectar a los demás.
* **Borrado en Input de Texto:** El campo "Nombre" permite eliminar el texto manualmente o mediante su botón de limpieza.
* **Momento de Refresco:** La limpieza individual o general de los campos no dispara la consulta de inmediato; el refresco de los datos se produce al pulsar el botón "FILTRAR".

### `RN-SIT-188`: Integridad Relacional y Consulta de Frecuencias Asociadas por Modelo
* **Relación Maestro-Detalle:** Cada modelo de antena se relaciona de 1 a N con sus especificaciones de radiofrecuencia en sub-bandas.
* **Acceso y Modal:** Al seleccionar "Ver Frecuencias" en el menú contextual de una fila, se despliega una ventana emergente modal superpuesta con fondo bloqueante (backdrop).
* **Título Estático Oficial:** El modal muestra el encabezado estático `"Tabla de frecuencias"`, sin interpolar el nombre del modelo.
* **Paginación Interna:** Si el modelo posee más de 10 sub-bandas configuradas, el modal incluye su propia barra de paginación de 10 en 10 registros.
* **Sin Frecuencias Parametrizadas:** Si el modelo seleccionado no tiene frecuencias asociadas, se presenta el mensaje `MSG-SIT-INF-020`.
* **Cierre Inocuo:** Al presionar el botón "CERRAR", el modal desaparece y la grilla principal conserva exactamente la misma página y filtros aplicados previamente.

### `RN-SIT-189`: Formato, Tratamiento de Valores Nulos y Renderizado de Ganancia Mínima en Frecuencias
* **Formato Numérico Decimal:** Todas las magnitudes de frecuencia inferior y superior (MHz), anchos de haz vertical y horizontal (grados) y ganancias directivas (dBi) se presentan en formato decimal con exactamente dos dígitos (`0.00`).
* **Representación de Ganancia Nula:** Cuando la ganancia mínima dBi no está configurada o es nula, el sistema renderiza obligatoriamente un **guion plano (`-`)** en la celda correspondiente, en lugar de mostrar `0.00`, `null` o un espacio en blanco.
* **Consistencia de Rango:** La frecuencia inferior debe ser estrictamente menor que la frecuencia superior (`frecuencia_inferior < frecuencia_superior`).

### `RN-SIT-005`: Permisos de Acceso, Segregación y Confidencialidad por Empresa
* **Gobernanza RBAC:** El acceso al catálogo técnico nacional se rige exclusivamente por el permiso oficial `Visualizar Modelo Antenas`, sin distinciones ad-hoc de titularidad.

---

## 6. Diagrama de Flujo del Proceso Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Navegación y Consulta de Catálogo de Antenas"]
        A(["🟢 Inicio: Usuario navega a Modelo Antenas"]) --> B{"¿Posee permiso 'Visualizar Modelo Antenas'?"}
        B -- "No" --> C["Bloquear acceso y mostrar mensaje MSG-SIT-ERR-128"]
        C --> D(["🔴 Fin: Acceso Denegado"])
        B -- "Sí" --> E["Cargar catálogo inicial sin filtros (133 modelos)"]
        E --> F["Mostrar grilla paginada (Página 1 de 14) y totalizador"]
        F --> G{"¿Usuario interactúa con filtros?"}
        G -- "No" --> H["Usuario examina grilla principal"]
        G -- "Sí" --> I["Ingresar texto en Nombre y/o seleccionar Proveedor/Tipo"]
        I --> J{"¿Hace clic en botón 'FILTRAR'?"}
        J -- "No" --> I
        J -- "Sí" --> K["Consultar modelos combinando filtros con operador AND"]
        K --> L{"¿Existen registros coincidentes?"}
        L -- "No" --> M["Mostrar mensaje informativo MSG-SIT-INF-017 en grilla"]
        L -- "Sí" --> N["Actualizar grilla y recalcular paginador y totalizador"]
        N --> H
    end

    subgraph S2 ["2. Menú Contextual y Consulta Modal de Frecuencias"]
        H --> O["Usuario hace clic en menú de fila '⋮'"]
        O --> P{"¿Qué opción selecciona?"}
        P -- "Editar modelo antena" --> Q["Redirigir a flujo de edición (HU-SIT-039)"]
        P -- "Ver Frecuencias" --> R["Abrir modal 'Tabla de frecuencias' con fondo bloqueante"]
        R --> S["Consultar frecuencias asociadas al modelo de antena"]
        S --> T{"¿Posee frecuencias configuradas?"}
        T -- "No" --> U["Mostrar mensaje informativo MSG-SIT-INF-020 en modal"]
        T -- "Sí" --> V["Mostrar columnas con cotas, anchos de haz y ganancias"]
        V --> W{"¿Ganancia mínima es nula o vacía?"}
        W -- "Sí" --> X["Renderizar guion plano '-' en celda de ganancia mínima"]
        W -- "No" --> Y["Renderizar valor decimal con 2 dígitos (ej: 14.20)"]
        X --> Z["Usuario revisa parámetros de radiofrecuencia"]
        Y --> Z
        U --> Z
        Z --> AA["Usuario presiona botón 'CERRAR'"]
        AA --> AB["Cerrar modal y restituir foco a grilla principal"]
        AB --> AC(["🔴 Fin: Consulta Completada"])
    end
```

---

## 7. Catálogo de Mensajes del Sistema

### 7.1 Mensajes de Error y Bloqueo
* **`MSG-SIT-ERR-128`**: *"No cuenta con los permisos necesarios para visualizar el catálogo de modelos de antenas."*  
  - **Tipo:** Pantalla de error o notificación Toast roja de acceso denegado.  
  - **Detonante:** Al intentar ingresar a la ruta `/cell-inventory/antenna-models` o invocar la API sin el permiso `Visualizar Modelo Antenas`.
* **`MSG-SIT-ERR-129`**: *"Ocurrió un error al consultar las frecuencias técnicas del modelo de antena {modelo_nombre}. Por favor, intente nuevamente."*  
  - **Tipo:** Alerta en capa modal o Toast de error.  
  - **Detonante:** Falla de red o caída temporal de servicio al solicitar los datos del modal "Tabla de frecuencias".

### 7.2 Mensajes Informativos y Estados de Carga
* **`MSG-SIT-INF-017`**: *"No se encontraron modelos de antena que coincidan con los criterios de búsqueda seleccionados."*  
  - **Tipo:** Mensaje central en grilla de datos vacía.  
  - **Detonante:** Cuando la combinación de filtros ingresada en cabecera no arroja registros coincidentes tras presionar "FILTRAR".
* **`MSG-SIT-INF-018`**: *"Cargando catálogo de modelos de antenas..."*  
  - **Tipo:** Skeleton loader o spinner de carga en grilla principal.  
  - **Detonante:** Durante la carga inicial de la bandeja o refresco tras pulsar "FILTRAR".
* **`MSG-SIT-INF-019`**: *"Cargando tabla de frecuencias..."*  
  - **Tipo:** Indicador visual de progreso en la capa modal emergente.  
  - **Detonante:** Durante los milisegundos en que se recuperan los datos técnicos de frecuencias del modelo seleccionado.
* **`MSG-SIT-INF-020`**: *"No se registran frecuencias técnicas parametrizadas para este modelo de antena."*  
  - **Tipo:** Mensaje central en la tabla modal vacía.  
  - **Detonante:** Cuando un modelo de antena registrado no cuenta con registros hijos de frecuencia asociados.

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-SIT-037 @smoke @ui @happy_path
Scenario: Carga inicial de la bandeja de Modelos de Antena sin filtros aplicados
  Given que el usuario cuenta con el permiso oficial "Visualizar Modelo Antenas"
  When ingresa al módulo Cell Inventory y selecciona la opción "MODELO ANTENAS"
  Then el sistema presenta la grilla con 133 modelos de antena ordenados por fecha de creación descendente
  And la paginación refleja "Página 1 de 14" y el totalizador muestra "de un total de 133"
  And los encabezados de columna "Nombre", "Proveedor", "Tipo" y "Fecha Creación" son estáticos y no accionan ordenamiento
  And los selectores "Proveedor Antena" y "Tipo Antena" se muestran en estado inicial sin valor seleccionado

@HU-SIT-037 @ui @filter
Scenario: Filtrado combinado de modelos por Proveedor y Tipo de Antena
  Given que el usuario se encuentra en la pantalla "Modelo Antenas"
  When selecciona en el selector "Proveedor Antena" el fabricante "HUAWEI"
  And selecciona en el selector "Tipo Antena" la clasificación "SECTORIAL X/Y/Z"
  And hace clic sobre el botón "FILTRAR"
  Then el sistema ejecuta la consulta aplicando ambos criterios mediante operador "AND"
  And la grilla se actualiza mostrando exactamente 18 modelos de antena coincidentes
  And el paginador se recalcula mostrando "Página 1 de 2" y el totalizador muestra "de un total de 18"
  And cada selector desplegable muestra su respectivo icono "X" para borrado individual

@HU-SIT-037 @ui @filter @empty
Scenario: Búsqueda de modelo sin coincidencias en catálogo
  Given que el usuario ingresa en el campo Nombre el texto "MODELO_INEXISTENTE_999"
  When hace clic sobre el botón "FILTRAR"
  Then la grilla no presenta filas de datos
  And despliega en el cuerpo de la tabla el mensaje informativo "No se encontraron modelos de antena que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-017)

@HU-SIT-037 @modal @frequencies @happy_path
Scenario: Consulta y apertura exitosa de la Tabla de Frecuencias de un modelo
  Given que la grilla muestra el modelo de antena "AAU5356"
  When el usuario hace clic sobre el botón de tres puntos "⋮" en la columna Acción
  And selecciona la opción "Ver Frecuencias"
  Then el sistema despliega la ventana modal superpuesta con fondo bloqueante y título estático "Tabla de frecuencias"
  And la tabla interna muestra las columnas "Frecuencia Inferior", "Frecuencia Superior", "Ancho Haz Vertical", "Ancho Haz Horizontal", "Ganancia Minima dBi" y "Ganancia Máxima dBi"
  And todas las métricas numéricas se visualizan en formato decimal con dos dígitos
  And si la ganancia mínima no tiene valor configurado se renderiza obligatoriamente con un guion plano "-"
  And al presionar el botón "CERRAR" el modal desaparece y la grilla principal conserva sus filtros intactos

@HU-SIT-037 @security @rbac @negative
Scenario: Bloqueo de acceso por carencia del permiso oficial
  Given que el usuario no tiene configurado el permiso "Visualizar Modelo Antenas" en su perfil
  When intenta acceder a la ruta "/cell-inventory/antenna-models"
  Then el sistema deniega el acceso a la pantalla
  And presenta el mensaje de error "No cuenta con los permisos necesarios para visualizar el catálogo de modelos de antenas." (MSG-SIT-ERR-128)
```

---

## 9. Matriz de Trazabilidad de Requerimientos

| Requerimiento Funcional | Componente UI / Proceso | Reglas de Negocio Asociadas | Mensajes Involucrados | Criterio de Aceptación BDD |
| :--- | :--- | :--- | :--- | :--- |
| **Carga inicial de catálogo** | Grilla Principal | `RN-SIT-186`, `RN-SIT-185` | `MSG-SIT-INF-018` | `Scenario: Carga inicial de la bandeja de Modelos de Antena sin filtros aplicados` |
| **Filtrado combinado (AND)** | Cabecera y Botón FILTRAR | `RN-SIT-186`, `RN-SIT-187` | `MSG-SIT-INF-017` | `Scenario: Filtrado combinado de modelos por Proveedor y Tipo de Antena`, `Scenario: Búsqueda de modelo sin coincidencias...` |
| **Borrado individual de filtros** | Icono 'X' en selectores | `RN-SIT-187` | N/A (UI interactiva) | `Scenario: Filtrado combinado de modelos por Proveedor y Tipo de Antena` |
| **Consulta Modal de Frecuencias** | Menú `⋮` y Modal "Tabla de frecuencias" | `RN-SIT-188`, `RN-SIT-189` | `MSG-SIT-INF-019`, `MSG-SIT-INF-020` | `Scenario: Consulta y apertura exitosa de la Tabla de Frecuencias de un modelo` |
| **Renderizado de Ganancia Nula (-)**| Celda Ganancia Minima dBi | `RN-SIT-189` | N/A (Formato visual) | `Scenario: Consulta y apertura exitosa de la Tabla de Frecuencias de un modelo` |
| **Control de Acceso RBAC** | Rutas y Menú Lateral | `RN-SIT-185`, `RN-SIT-005` | `MSG-SIT-ERR-128` | `Scenario: Bloqueo de acceso por carencia del permiso oficial` |

---

## 10. Evidencias Visuales y Referencias de Pantalla

### Referencia Visual 01: Bandeja Principal de "Modelo Antenas"
* **Ubicación:** `assets/vista_modelo_antenas.png`
* **Descripción:** Vista completa con breadcrumb, cabecera de filtros con campos Nombre, Proveedor Antena, Tipo Antena, botón FILTRAR y botón CREAR MODELO ANTENA, grilla con 133 registros y paginador inferior en Página 1 de 14.

### Referencia Visual 02: Bandeja con Filtros Aplicados
* **Ubicación:** `assets/vista__con_filtros_modelo_antenas.png`
* **Descripción:** Comportamiento reactivo tras filtrar por Proveedor = HUAWEI y Tipo = SECTORIAL X/Y/Z, mostrando 18 resultados distribuidos en 2 páginas con totalizador dinámico.

### Referencia Visual 03: Menú Contextual de Fila
* **Ubicación:** `assets/vista_con_menu_acciones_modelo_antenas.png`
* **Descripción:** Despliegue del menú emergente al hacer clic en el botón de tres puntos `⋮`, exponiendo las opciones "Editar modelo antena" y "Ver Frecuencias".

### Referencia Visual 04: Modal "Tabla de frecuencias"
* **Ubicación:** `assets/vista_con_modal_detalle_frecuencias_modelo_antenas.png`
* **Descripción:** Ventana modal emergente con fondo bloqueante, título estático "Tabla de frecuencias", tabla con métricas decimales y guion plano `-` en ganancia mínima no especificada, paginador interno y botón CERRAR.

