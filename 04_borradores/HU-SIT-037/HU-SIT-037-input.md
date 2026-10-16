---
id: HU-SIT-037
title: Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas
epic: Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-185
  - RN-SIT-186
  - RN-SIT-187
  - RN-SIT-188
  - RN-SIT-189
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-13  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el levantamiento funcional y validada en capturas de pantalla As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o decisiones funcionales pendientes de precisión por el analista funcional.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-037`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la gestión y respaldo de reportes de Cell Inventory HU-SIT-036).*
- **Título de la Historia:** Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo Web Legacy Cell Inventory).  
  *(✅ Identificado en el contexto operativo y evidencias visuales).*
- **Módulo Funcional:** Cell Inventory / Catálogos Técnicos de Red Móvil / Submódulo "MODELO ANTENAS" (Ruta sugerida: `/cell-inventory/antenna-models`).  
  *(✅ Módulo indicado en el borrador).*
- **Ruta de Navegación (Breadcrumb):** `Inicio / Cell Inventory`.  
  *(✅ Entregado en el levantamiento).*
- **Ruta de Menú Lateral:**
  1. El usuario accede al menú lateral izquierdo y despliega la sección **"CELL INVENTORY"** (icono de celdas/torre).
  2. Selecciona la opción de submenú **"MODELO ANTENAS"** (opciones hermanas en el módulo: *Importador Masivo*, *Controladores*, *Repositorio Reportes*).  
  *(✅ Entregado en el levantamiento).*
- **Rol de Usuario (Como):** Administrador Técnico, Gestor de Despliegue Móvil (`DESPLIEGUE_MOVIL_GESTOR`), Controlador de Planificación (`PLANESTRATEGICA_CONTROLADOR`) o perfil de administración técnica (`SOPORTE | Administrador`).  
  *(✅ Roles identificados; ⚠️ El analista funcional debe confirmar si las empresas colaboradoras [EECC] o contratistas tendrán visibilidad de este catálogo técnico en modo solo lectura).*
- **Acción / Necesidad (Quiero):** Consultar, filtrar y explorar el catálogo de modelos de antenas activos y visualizar el detalle de frecuencias técnicas configuradas por modelo.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Verificar las especificaciones técnicas homologadas de las antenas instaladas o proyectadas en los sitios de la red móvil, asegurando la consistencia de parámetros de radiofrecuencia (haces de radiación vertical y horizontal, rangos de frecuencia y ganancias) utilizados en la asignación de celdas y sectores para reportes ante el MTC y tareas de optimización de red.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Los sitios de telecomunicaciones requieren equipamiento de radiofrecuencia debidamente homologado por ingeniería de red. Este catálogo maestro centraliza los modelos de antenas y sus parámetros de radiofrecuencia (haces, rangos y ganancias), sirviendo de fuente única de verdad (SSOT) para la parametrización de celdas y sectores en los nodos de la red móvil, así como para la ejecución de funciones de ingeniería de radiofrecuencia (como el cálculo de ganancia máxima y amplitud de haz horizontal).

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales corporativas válidas y token JWT con los claims requeridos (`RN-SIT-005`, `RN-SIT-185`).
  2. En el menú de navegación lateral, despliega "CELL INVENTORY" y hace clic en la opción "MODELO ANTENAS".

- **Paso posterior en la operación (✅ Entregado):**  
  Desde esta bandeja de consulta, el usuario puede disparar tres acciones operativas:
  1. **Creación de Nuevo Modelo:** Hacer clic en el botón principal "CREAR MODELO ANTENA" para iniciar el flujo de alta técnica de un nuevo modelo (futura historia `HU-SIT-038`).
  2. **Edición de Modelo Existente:** Accionar la opción contextual "Editar modelo antena" desde el menú de fila (`⋮`) para modificar la denominación técnica, proveedor o tipo de antena (futura historia `HU-SIT-039`).
  3. **Auditoría Técnica de Frecuencias:** Accionar la opción contextual "Ver Frecuencias" desde el menú de fila (`⋮`) para auditar en ventana modal las cotas de frecuencia, apertura de haz y ganancias dBi del modelo seleccionado.

- **Flujo Operativo Paso a Paso (✅ Entregado):**  
  1. **Carga Inicial de Bandeja:** Al acceder a la vista, el sistema valida los privilegios del usuario (`RN-SIT-185`) y ejecuta la consulta de modelos de antenas sin filtros, desplegando 133 registros distribuidos en páginas de 10 registros cada una (14 páginas iniciales), ordenados por fecha de creación descendente (`RN-SIT-186`).
  2. **Ingreso de Criterios de Búsqueda (Opcional):** El usuario puede ingresar texto libre en el campo "Nombre" (ej: `AAU5356`), seleccionar un fabricante en "Proveedor Antena" (ej: `HUAWEI`) y/o una clasificación en "Tipo Antena" (ej: `SECTORIAL X/Y/Z`).
  3. **Ejecución del Filtrado:** El usuario pulsa el botón secundario "FILTRAR". El sistema consulta el backend aplicando operadores lógicos `AND`, actualiza la grilla y recalcula la paginación y el totalizador (ej: reduce a 18 registros en 2 páginas).
  4. **Limpieza Selectiva de Filtros:** Si el usuario desea retirar un criterio específico, puede presionar el icono de borrado (`X`) en el selector respectivo sin necesidad de resetear los demás campos (`RN-SIT-187`).
  5. **Despliegue de Menú de Acciones:** En cualquier fila de la grilla, el usuario presiona el botón de tres puntos verticales (`⋮`) de la columna "Acción", desplegando el menú contextual flotante con las opciones "Editar modelo antena" y "Ver Frecuencias".
  6. **Apertura de Modal "Tabla de frecuencias":** Al seleccionar "Ver Frecuencias", el sistema abre una ventana emergente modal superpuesta con fondo bloqueante (backdrop) y consulta de manera asíncrona las frecuencias vinculadas al modelo (`RN-SIT-188`).
  7. **Exploración de Parámetros RF en Modal:** El usuario examina las cotas inferior/superior, apertura de haz y ganancias en formato decimal (`RN-SIT-189`). Si el listado excede 10 registros, navega entre páginas mediante el paginador interno del modal.
  8. **Cierre de Modal:** El usuario presiona el botón primario "CERRAR" en la esquina inferior derecha del modal. El modal se cierra y el usuario retoma el control sobre la grilla principal conservando la página y los filtros previamente aplicados.

- **Premisa de Estado Operativo y Seguridad (✅ Entregado):**  
  - La consulta exige rol con permiso explícito de visualización sobre Cell Inventory (`RN-SIT-185`). Usuarios no autorizados reciben denegación de acceso `HTTP 403 Forbidden` (`MSG-SIT-ERR-128`).
  - La consulta del modal es de solo lectura y está estrictamente acotada al identificador del modelo seleccionado (`RN-SIT-188`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Cabecera y Bloque de Filtros de Búsqueda

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional en el Borrador | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Filtro "Nombre"** | Input de Texto con placeholder flotante | No | Permite ingresar texto libre o nomenclatura técnica exacta/parcial del modelo de antena (ej: `AAU5356`, `ATR4518R25v06`). Permite borrar el texto ingresado. Búsqueda insensible a mayúsculas/minúsculas. | ✅ [Dato Entregado]. ⚠️ Confirmar si la tecla `Enter` debe accionar automáticamente el botón FILTRAR. |
| **Filtro "Proveedor Antena"** | Selector Desplegable (Dropdown / Select) con etiqueta flotante | No | Despliega el catálogo de fabricantes homologados (`proveedor_antenas`, 25 registros: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`, etc.). Incluye icono de flecha y botón de borrado (`X`) para anular la selección (`RN-SIT-187`). | ✅ [Dato Entregado]. |
| **Filtro "Tipo Antena"** | Selector Desplegable (Dropdown / Select) con etiqueta flotante | No | Despliega las tipologías de antena homologadas (`tipo_antenas`, 6 registros: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`). Incluye botón de borrado individual (`X`) (`RN-SIT-187`). | ✅ [Dato Entregado]. |
| **Botón "FILTRAR"** | Botón Secundario (Azul corporativo) | No | Dispara la consulta al backend combinando los filtros no vacíos mediante `AND`. Actualiza reactivamente la tabla de datos, el paginador y el totalizador (`RN-SIT-186`). | ✅ [Dato Entregado]. |
| **Botón "CREAR MODELO ANTENA"** | Botón Primario Destacado (Magenta / Fucsia corporativo) | No | Ubicado en la esquina superior derecha de la cabecera. Dispara el flujo/modal de registro de un nuevo modelo técnico de antena. | ✅ [Dato Entregado]. *(Alcance detallado en HU-SIT-038).* |

---

### 3.2 Grilla Principal (Tabla de Modelos de Antena)

| Columna en Tabla | Tipo de Dato / Control | Formato / Visualización | Comportamiento Funcional | ⚠️ Estado de Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| **Acción** | Botón de Acción por Fila | Icono de tres puntos verticales (`⋮`) | Despliega el menú contextual flotante con opciones para el registro (`Editar modelo antena`, `Ver Frecuencias`). | ✅ [Dato Entregado]. |
| **Nombre** | Texto Alfanumérico | Texto estándar (ej: `AAU5356`, `ESBANT2R4Y65M`, `ATR4518R25v06`, `HLSNM-1003-150B`, `5UPX0805F`) | Muestra la denominación técnica oficial del modelo de antena registrado. | ✅ [Dato Entregado]. ⚠️ Confirmar si se habilitará ordenamiento (sort) ascendente/descendente al hacer clic en el encabezado. |
| **Proveedor** | Texto | Texto en mayúsculas (ej: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, `COMMSCOPE`) | Nombre comercial del fabricante homologado asociado al modelo. | ✅ [Dato Entregado]. ⚠️ Confirmar si se habilitará ordenamiento por proveedor. |
| **Tipo** | Texto | Texto en mayúsculas (ej: `SECTORIAL X/Y/Z`, `MULTIBEAM`) | Clasificación funcional y estructural de la antena. | ✅ [Dato Entregado]. ⚠️ Confirmar si se habilitará ordenamiento por tipo. |
| **Fecha Creación** | Timestamp / Fecha y Hora | `D/MM/YYYY H:MM AM/PM` (ej: `1/06/2026 10:51 AM`) | Fecha y hora en que se registró el modelo en el inventario. | ✅ [Dato Entregado]. ⚠️ Confirmar si se habilitará ordenamiento por fecha de creación. |

---

### 3.3 Controles de Paginación y Resumen de Grilla Principal

| Control / Elemento | Tipo de Control | Comportamiento Funcional en Pantalla | ⚠️ Estado de Auditoría |
| :--- | :--- | :--- | :--- |
| **Botón Retroceso (`←`)** | Botón de Paginación | Navega a la página anterior. Se deshabilita automáticamente cuando la página actual es la primera (`Página 1`). | ✅ [Dato Entregado]. |
| **Indicador de Página** | Microtexto informativo | Formato: `Página X de Y` (ej: `Página 1 de 14` en estado inicial; `Página 1 de 2` tras filtrar). | ✅ [Dato Entregado]. |
| **Botón Avance (`→`)** | Botón de Paginación | Navega a la página siguiente. Se deshabilita automáticamente cuando la página actual es la última (`Página Y`). | ✅ [Dato Entregado]. |
| **Totalizador General** | Microtexto informativo | Formato: `de un total de {total}` (ej: `de un total de 133` en listado general; `de un total de 18` con filtros). | ✅ [Dato Entregado]. |

---

### 3.4 Menú Contextual de Fila (Acciones por Registro)

| Opción de Menú | Icono Asociado | Tipo de Disparador | Comportamiento al Accionar | ⚠️ Estado de Auditoría |
| :--- | :---: | :--- | :--- | :--- |
| **"Editar modelo antena"** | Icono de lápiz (✏️) | Ítem de Menú Flotante | Dirige al flujo de modificación de datos del modelo seleccionado (nombre, proveedor, tipo). | ✅ [Dato Entregado]. *(Alcance detallado en HU-SIT-039).* ⚠️ Confirmar si se valida bloqueo si el modelo tiene celdas activas en inventario. |
| **"Ver Frecuencias"** | Icono de lista / detalle (📄/📋) | Ítem de Menú Flotante | Abre la ventana modal "Tabla de frecuencias" vinculada al identificador del modelo (`RN-SIT-188`). | ✅ [Dato Entregado]. |

---

### 3.5 Modal Secundario: "Tabla de frecuencias"

| Componente / Columna | Tipo de Control / Dato | Formato / Visualización | Comportamiento Funcional | ⚠️ Estado de Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| **Backdrop Bloqueante** | Capa superpuesta | Fondo oscuro translúcido bloqueante | Impide la interacción con la pantalla de fondo mientras el modal permanece abierto. | ✅ [Dato Entregado]. |
| **Encabezado Modal** | Título de Nivel 2 | Texto: `Tabla de frecuencias` | Titular centrado/alineado en la cabecera del modal. | ✅ [Dato Entregado]. ⚠️ Indicar si conviene mostrar en el título el nombre del modelo consultado (ej: *Tabla de frecuencias - AAU5356*). |
| **Frecuencia Inferior** | Numérico Decimal | `DECIMAL(7,2)` en MHz (ej: `690.00`, `790.00`, `824.00`, `1695.00`) | Cota inferior del rango operativo de radiofrecuencia (`RN-SIT-189`). | ✅ [Dato Entregado]. |
| **Frecuencia Superior** | Numérico Decimal | `DECIMAL(7,2)` en MHz (ej: `803.00`, `862.00`, `894.00`, `1990.00`) | Cota superior del rango operativo de radiofrecuencia (`RN-SIT-189`). | ✅ [Dato Entregado]. |
| **Ancho Haz Vertical** | Numérico Decimal | `DECIMAL(5,2)` en grados (ej: `8.80`, `8.00`, `7.80`, `6.00`) | Ángulo de apertura del lóbulo de radiación en el plano vertical. | ✅ [Dato Entregado]. |
| **Ancho Haz Horizontal** | Numérico Decimal | `DECIMAL(7,2)` en grados (ej: `68.00`, `65.00`, `62.00`, `60.00`) | Ángulo de apertura del lóbulo de radiación en el plano horizontal (utilizado por `CalcularAmplitudBeam`). | ✅ [Dato Entregado]. |
| **Ganancia Minima dBi** | Numérico Decimal / Guion | `DECIMAL(5,2)` o guion plano (`-`) (ej: `-`) | Ganancia mínima de antena en dBi. Si no está configurada o es nula, se representa obligatoriamente con un guion `-` (`RN-SIT-189`). | ✅ [Dato Entregado]. |
| **Ganancia Máxima dBi** | Numérico Decimal | `DECIMAL(5,2)` en dBi (ej: `15.50`, `16.30`, `16.50`, `16.80`) | Ganancia directiva máxima de antena en dBi (utilizada por `CalcularGananciaAntena`). | ✅ [Dato Entregado]. |
| **Paginador del Modal** | Barra de Paginación | `← Página X de Y → de un total de {N}` (ej: `de un total de 8`) | Pagina de 10 en 10 registros cuando un modelo posee múltiples haces o sub-bandas configuradas. | ✅ [Dato Entregado]. |
| **Botón "CERRAR"** | Botón Primario (Azul corporativo) | Texto: `CERRAR` en esquina inferior derecha | Cierra el modal y restablece el foco a la tabla principal sin alterar su estado ni sus filtros (`RN-SIT-188`). | ✅ [Dato Entregado]. |

---

> 🚫 **Fuera de Alcance para esta HU:**  
> - El formulario de registro o alta de un nuevo modelo de antena (detallado en la historia `HU-SIT-038`).  
> - El formulario modal de edición o actualización de atributos del modelo de antena (detallado en la historia `HU-SIT-039`).  
> - La inserción, edición o eliminación directa de rangos de frecuencias desde la ventana modal de consulta (el modal es estrictamente de lectura).  
> - La asignación masiva o reasignación de modelos de antena sobre celdas existentes (cubierto por la importación masiva de Cell Inventory).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeo hacia las reglas oficiales registradas en el catálogo `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-185`** | **Control de Acceso y Autorización RBAC al Catálogo de Modelos de Antenas** | Solo usuarios con roles autorizados (`DESPLIEGUE_MOVIL_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `SOPORTE \| Administrador`) y permiso `Visualizar modelos de antenas` pueden acceder a la vista. Acceso denegado responde `HTTP 403 Forbidden` y `MSG-SIT-ERR-128`. *(Homologa RN-ANT-001).* | ✅ [Dato Entregado]. ⚠️ Confirmar si usuarios con rol de auditoría externa o contratistas tendrán acceso en solo lectura. |
| **`RN-SIT-186`** | **Criterio de Búsqueda y Filtrado Dinámico de Modelos de Antenas** | Los filtros (Nombre, Proveedor, Tipo) son opcionales. Sin filtros se lista el catálogo completo (133 registros). Orden inicial por fecha de creación descendente (`created_at DESC`). Búsqueda con operadores `AND` y totalizador reactivo. Si no hay datos, emite `MSG-SIT-INF-017`. *(Homologa RN-ANT-002).* | ✅ [Dato Entregado]. ⚠️ Definir si se habilitará ordenamiento dinámico por columnas al hacer clic en los encabezados. |
| **`RN-SIT-187`** | **Limpieza y Reseteo Selectivo de Filtros de Antenas** | Cada selector desplegable dispone de un icono `X` para anular su valor sin reiniciar los demás filtros. El input de texto permite borrado manual. La limpieza no recarga la grilla hasta pulsar "FILTRAR". *(Homologa RN-ANT-003).* | ✅ [Dato Entregado]. |
| **`RN-SIT-188`** | **Integridad Relacional y Consulta de Frecuencias Asociadas por Modelo** | Relación relacional 1 a N (`modelo_antena_frecuencias`). La acción "Ver Frecuencias" consulta exclusivamente los registros asociados a ese modelo. Paginación interna de 10 en 10. Si no posee frecuencias, emite `MSG-SIT-INF-020`. Cerrar modal no altera la tabla principal. *(Homologa RN-ANT-004).* | ✅ [Dato Entregado]. |
| **`RN-SIT-189`** | **Formato, Tratamiento de Valores Nulos y Renderizado de Ganancia Mínima en Frecuencias** | Parámetros numéricos en formato decimal estricto con dos decimales. Si `ganancia_minima_dbi` es nula, se renderiza obligatoriamente un guion (`-`) en lugar de `0.00`, `null` o vacío. Cota inferior debe ser menor a cota superior. *(Homologa RN-ANT-005).* | ✅ [Dato Entregado]. |
| **`RN-SIT-005`** | **Permisos de Acceso, Segregación y Confidencialidad por Empresa** | Segregación general de datos y soporte multi-rol en la plataforma Sites Inventory. | ✅ [Dato Entregado]. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeo hacia los códigos oficiales registrados en el catálogo `01_glosario/dominios/sites_inventory.md`)*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-128`: *"No cuenta con los permisos necesarios para visualizar el catálogo de modelos de antenas."*  
    *(Control de acceso y autorización RBAC para el módulo de modelos de antenas al intentar acceso directo no autorizado, responde `HTTP 403 Forbidden`).*
  - `MSG-SIT-ERR-129`: *"Ocurrió un error al consultar las frecuencias técnicas del modelo de antena {modelo_nombre}. Por favor, intente nuevamente."*  
    *(Falla de consulta asíncrona de frecuencias en el modal secundario por timeout o caída temporal de servicio).*

- **Mensajes Informativos y Estados de Carga:**
  - `MSG-SIT-INF-017`: *"No se encontraron modelos de antena que coincidan con los criterios de búsqueda seleccionados."*  
    *(Visualización en el cuerpo de la grilla principal cuando la combinación de filtros no arroja ningún registro coincidente).*
  - `MSG-SIT-INF-018`: *"Cargando catálogo de modelos de antenas..."*  
    *(Indicador visual de progreso / skeleton / spinner durante la recuperación asíncrona de la grilla de modelos).*
  - `MSG-SIT-INF-019`: *"Cargando tabla de frecuencias..."*  
    *(Indicador visual de progreso en la capa modal mientras se recupera el detalle técnico de frecuencias del modelo).*
  - `MSG-SIT-INF-020`: *"No se registran frecuencias técnicas parametrizadas para este modelo de antena."*  
    *(Visualización en el cuerpo de la tabla modal cuando el modelo de antena no posee registros hijos en `modelo_antena_frecuencias`).*

---

## 6. Evidencias Visuales (Capturas As-Is)

### Referencia Visual 01: Bandeja Principal de "Modelo Antenas" (Catálogo Completo)
* **Archivo local:** [`assets/vista_modelo_antenas.png`](assets/vista_modelo_antenas.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista principal completa de "Modelo Antenas" dentro de Cell Inventory:
  1. Breadcrumb superior: `Inicio / Cell Inventory`.
  2. Cabecera de filtros con campos "Nombre", selector desplegable "Proveedor Antena" y selector desplegable "Tipo Antena", botón azul "FILTRAR" y botón magenta "CREAR MODELO ANTENA".
  3. Grilla de datos con 133 registros totales, paginada de 10 en 10 (Página 1 de 14), mostrando las columnas: `Acción` (botón de tres puntos `⋮`), `Nombre` (ej: `AAU5356`, `ESBANT2R4Y65M`, `ATR4518R25v06`), `Proveedor` (ej: `HUAWEI`, `ESB`, `COMBA`), `Tipo` (ej: `SECTORIAL X/Y/Z`, `MULTIBEAM`) y `Fecha Creación` (ej: `1/06/2026 10:51 AM`).
* **Comportamiento esperado en el nuevo sistema:** Reproducir la misma estructura tabular en Angular 17+ con diseño corporativo y tipografía moderna.

### Referencia Visual 02: Bandeja con Filtros Aplicados
* **Archivo local:** [`assets/vista__con_filtros_modelo_antenas.png`](assets/vista__con_filtros_modelo_antenas.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Demostración del comportamiento tras aplicar filtros en cabecera:
  1. Proveedor Antena seleccionado = `HUAWEI` (con icono `X` visible).
  2. Tipo Antena seleccionado = `SECTORIAL X/Y/Z` (con icono `X` visible).
  3. Grilla actualizada reactivamente mostrando 18 resultados totales, organizados en 2 páginas (`Página 1 de 2`, `de un total de 18`).
* **Comportamiento esperado en el nuevo sistema:** Mantener el filtrado reactivo combinado (`AND`) con recálculo dinámico de paginador y totalizador.

### Referencia Visual 03: Menú Contextual de Fila (Opciones por Registro)
* **Archivo local:** [`assets/vista_con_menu_acciones_modelo_antenas.png`](assets/vista_con_menu_acciones_modelo_antenas.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Despliegue del menú emergente al pulsar el botón `⋮` de la columna "Acción" de una fila:
  1. Opción 1: **"Editar modelo antena"** (icono de lápiz ✏️).
  2. Opción 2: **"Ver Frecuencias"** (icono de lista/detalle 📋).
* **Comportamiento esperado en el nuevo sistema:** Implementar componente de menú desplegable flotante con posicionamiento contextual y cierre automático al hacer clic fuera.

### Referencia Visual 04: Modal "Tabla de frecuencias"
* **Archivo local:** [`assets/vista_con_modal_detalle_frecuencias_modelo_antenas.png`](assets/vista_con_modal_detalle_frecuencias_modelo_antenas.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal emergente con fondo bloqueante al accionar "Ver Frecuencias":
  1. Título modal: `Tabla de frecuencias`.
  2. Grilla técnica con 6 columnas: `Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Minima dBi` (mostrando guion `-` cuando no aplica) y `Ganancia Máxima dBi` (valores decimales con dos dígitos).
  3. Paginador inferior del modal: `← Página 1 de 2 → de un total de 8`.
  4. Botón de acción primario: `CERRAR` en azul corporativo ubicado en la esquina inferior derecha.
* **Comportamiento esperado en el nuevo sistema:** Modal accesible con backdrop, soporte de cierre por tecla `Escape` o botón "CERRAR", conservando el estado previo de la grilla de origen.

---

## 7. Referencias Documentales y Trazabilidad

- **PATH / Ruta en Sistema Actual:** `/cell-inventory/antenna-models`  
- **Tablas y Entidades de Base de Datos Relacionadas:**  
  - `modelo_antenas` (Id, nombre, proveedor_antena_id, tipo_antena_id, created_at).  
  - `proveedor_antenas` (25 proveedores homologados: `HUAWEI`, `ESB`, `COMBA`, `ANDREW`, etc. - Ref: [`catalogo_proveedor_tipo_antenas.md`](../../02_contexto/sites_inventory/cell_inventory/catalogo_proveedor_tipo_antenas.md)).  
  - `tipo_antenas` (6 tipos: `SECTORIAL X/Y/Z`, `MULTIBEAM`, `OMNIDIRECCIONAL`, `QUASI OMNIDIRECCIONAL`, `INDOOR`, `ACCESS POINT SECTOR`).  
  - `modelo_antena_frecuencias` (Id, modelo_antena_id, frecuencia_inferior, frecuencia_superior, ancho_haz_vertical, ancho_haz_horizontal, ganancia_minima_dbi, ganancia_maxima_dbi).  
  - Procedimientos Almacenados que consumen esta parametrización:  
    - `CalcularGananciaAntena(bandaFrecuencia, modeloAntenaId)`  
    - `CalcularAmplitudBeam(bandaFrecuencia, modeloAntenaId)`  
- **Dependencias Funcionales Directas e Historias Relacionadas:**  
  - `HU-SIT-001`: Consulta de Códigos Únicos y arquitectura base de Sites Inventory.  
  - `HU-SIT-013`: Consulta y edición de inventario de celdas (consumidor del catálogo de antenas).  
  - `HU-SIT-038` *(Siguiente en Roadmap)*: Creación y Alta Manual de Nuevo Modelo de Antena (acción botón "CREAR MODELO ANTENA").  
  - `HU-SIT-039` *(Siguiente en Roadmap)*: Edición y Actualización de Atributos de Modelo de Antena (acción contextual "Editar modelo antena").  
- **Jira / Ticket Origen:** *(⚠️ Pendiente de registro formal de ticket en backlog por el PO)*.  
- **Figma / UX:** En proceso de homologación con el Design System Corporativo de Telefónica / Integratel.

---

### ⚠️ Puntos a Auditar / Por Definir para el Analista Funcional:
1. **Ordenamiento por Columnas (Sort):** Confirmar si en la grilla principal se implementará ordenamiento interactivo (ascendente/descendente) al hacer clic sobre los encabezados de columna (`Nombre`, `Proveedor`, `Tipo`, `Fecha Creación`).
2. **Disparo de Búsqueda con Tecla `Enter`:** Definir si presionar la tecla `Enter` dentro del campo de texto "Nombre" debe ejecutar inmediatamente la acción de filtrado equivalente a presionar el botón "FILTRAR".
3. **Capacidad de Exportación:** Definir si en la versión To-Be se requerirá habilitar botones de exportación a Excel / CSV para el catálogo de modelos de antenas y/o el listado de frecuencias de un modelo.
4. **Reglas de Integridad Referencial ante Edición/Baja:** Precisar si existe una regla de bloqueo que impida modificar o eliminar modelos de antena que ya se encuentren asociados a celdas activas en el inventario celular de producción.
5. **Título Contextual en Modal de Frecuencias:** Precisar si en el encabezado del modal de frecuencias se debe interpolar la nomenclatura del modelo consultado (ej: `Tabla de frecuencias - AAU5356`) para mejorar la orientación contextual del usuario.
