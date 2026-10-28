---
id: HU-SIT-028
title: "Especificación Funcional: Carga Masiva: Edición Segmentada del Modelo de Equipo en Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-145
  - RN-SIT-146
  - RN-SIT-147
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Edición Segmentada del Modelo de Equipo en Celdas

## 1. Identificación y Objetivos de Negocio

### 1.1 Resumen Ejecutivo
La presente funcionalidad permite a los usuarios de operaciones y gestión de hardware actualizar masiva, segmentada y ágilmente el **Modelo de Equipo de hardware** (BTS, BBU, eNodeB) asociado a celdas celulares en servicio dentro del inventario de infraestructura. Esta actualización se gestiona mediante un archivo CSV simplificado, validando rigurosamente que los valores informados correspondan al catálogo maestro de equipos homologados, garantizando la consistencia de inventario de activos físicos sin alterar la configuración lógica de celdas ni los parámetros electromagnéticos de radiofrecuencia.

### 1.2 Objetivos de Negocio
* **Soporte en Modernizaciones de Hardware (Hardware Swap):** Facilitar el registro masivo de sustituciones de equipamiento físico en campo tras renovaciones tecnológicas o cambios de proveedor.
* **Control de Equipos Homologados:** Validar en tiempo de carga que cada modelo informado pertenezca a la lista de equipamiento debidamente homologado por la corporación, previniendo la inserción de denominaciones no estandarizadas o erróneas.
* **Granularidad y Flexibilidad Operativa:** Permitir la actualización puntual a nivel de código de celda de forma independiente, sin obligar a sincronizaciones forzadas en las demás celdas que conviven en el mismo nodo físico.
* **Aislamiento Técnico:** Garantizar que la modificación del modelo de hardware no altere potencias, diagramas de radiación (haz, tilt, azimut) ni provoque recálculos de PIRE.

---

## 2. Actores y Matriz de Permisos

| Rol de Usuario | Permisos / Acciones Permitidas | Restricciones Operativas |
| :--- | :--- | :--- |
| **Usuario Operativo / Gestión de Hardware** | Carga de archivos CSV, validación de catálogo, visualización de pre-reportes y confirmación de importación masiva. | Requiere permiso explícito de "Edición de Celdas". No puede forzar modelos de equipo ajenos al catálogo maestro. |
| **Ingeniero de Acceso Móvil / Despliegue** | Descarga de plantilla base, consulta y descarga del catálogo maestro de equipos, exportación de reportes de validación. | No puede anular el carácter obligatorio del modelo de equipo. |
| **Auditor / Consulta** | Visualización en modo solo lectura de los estados de celdas y reportes históricos. | Bloqueado para ejecutar cargas masivas o confirmar modificaciones de hardware. |

---

## 3. Flujo Funcional del Proceso E2E

El proceso sigue la mecánica del asistente wizard en 3 pasos:

```mermaid
flowchart TD
    Inicio(["🟢 Inicio"]) --> Paso1["Paso 1: Importar Archivo<br>- Seleccionar opción 'Editar celdas: Modelo Equipo'<br>- Descargar Plantilla y Catálogo de Equipos<br>- Cargar archivo CSV"]
    Paso1 --> ClickContinuar{"¿Archivo cargado y opción seleccionada?"}
    ClickContinuar -- No --> ErrorPaso1["Mostrar advertencia y solicitar selección"]
    ClickContinuar -- Sí --> Paso2["Paso 2: Verificar y Validar<br>- Mapear columnas: Celda, Modelo Equipo<br>- Presionar botón 'Validar'"]
    
    Paso2 --> ValidaCelda{"¿Existe la Celda en inventario?<br>(RN-SIT-107)"}
    ValidaCelda -- No --> ErrorCelda["Marcar fila ERROR:<br>MSG-SIT-ERR-078"]
    ValidaCelda -- Sí --> ValidaVacio{"¿Modelo de Equipo vacío o 'null'?<br>(RN-SIT-146)"}
    
    ValidaVacio -- "null" explícito --> ErrorNull["Marcar fila ERROR:<br>MSG-SIT-ERR-106"]
    ValidaVacio -- Celda en blanco --> ConservaOriginal["Preservar modelo actual de la celda<br>(RN-SIT-103)"]
    ValidaVacio -- Con valor --> ValidaCatalogo{"¿Existe en catálogo de Equipos?<br>(RN-SIT-145)"}
    
    ValidaCatalogo -- No --> ErrorCatalogo["Marcar fila ERROR:<br>MSG-SIT-ERR-105"]
    ValidaCatalogo -- Sí --> FilaConforme["Marcar fila con estado OK"]
    ConservaOriginal --> FilaConforme
    
    ErrorCelda --> ResumenValidacion["Generar Resumen de Validación<br>- Conteo OK / ERROR<br>- Exportación a Excel"]
    ErrorNull --> ResumenValidacion
    ErrorCatalogo --> ResumenValidacion
    FilaConforme --> ResumenValidacion
    
    ResumenValidacion --> Paso3["Paso 3: Confirmar e Importar<br>- Presionar botón 'Confirmar Carga'"]
    Paso3 --> Persistencia["Actualizar celdas conformes<br>- Registrar auditoría de cambios<br>- Omitir filas sin cambios (RN-SIT-105)"]
    Persistencia --> NotificaExito["Desplegar Toast de Éxito<br>MSG-SIT-SUC-011<br>Estado: ACTUALIZADO"]
    NotificaExito --> Fin(["🔴 Fin"])
```

---

## 4. Especificación de la Interfaz y Asistente en 3 Pasos

### 4.1 Paso 1: Importar Archivo
* **Selector de Acción:** El usuario despliega la lista de tipos de operación masiva y selecciona la opción: **"Editar celdas: Modelo Equipo"**.
* **Descarga de Plantilla Base:** Enlace disponible para descargar el formato CSV simplificado, conteniendo exclusivamente los encabezados: `Celda` y `Modelo Equipo`.
* **Descarga de Catálogo Maestro:** Modal que permite descargar en hojas de cálculo o listados de texto el catálogo oficial de **Modelo Equipo** con todos los modelos homologados y vigentes.
* **Zona de Carga:** Control drag & drop que admite archivos en formato `.csv` delimitados por coma.

### 4.2 Paso 2: Verificar y Validar
* **Selectores de Mapeo:** Dos desplegables que vinculan los encabezados del archivo con los atributos de negocio:
  - Selector 1: *Celda* (Mandatorio).
  - Selector 2: *Modelo Equipo* (Con ícono distintivo de catálogo maestro).
* **Acción Validar:** Al pulsar el botón, el sistema ejecuta las comprobaciones de reglas en memoria y muestra:
  - **Tarjetas de Resumen:** Indicadores numéricos de *Total de Filas*, *Filas Conformes (OK)* y *Filas con Observaciones (ERROR)*.
  - **Tabla de Pre-visualización:** Grilla paginada con badges semafóricos (`OK` en verde, `ERROR` en rojo) y detalle de la observación detectada.
  - **Exportar a Excel:** Permite descargar el resultado de la validación para corrección offline de inconsistencias.

### 4.3 Paso 3: Confirmar e Importar
* **Botón Confirmar Carga:** Disponible cuando existe al menos una fila con estado `OK`.
* **Procesamiento de Persistencia:** Aplica las modificaciones en el inventario exclusivamente para los registros conformes.
* **Resumen Final:** Despliega el badge de estado `ACTUALIZADO` y emite la notificación flotante de confirmación.

---

## 5. Matriz de Campos y Reglas de Entrada

| Campo / Columna | Tipo de Dato | Obligatoriedad | Reglas de Validación y Comportamiento Funcional | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda** | Alfanumérico | **MANDATORIO** | Identificador unívoco de la celda existente. Si está vacío o la celda no existe en el inventario activo, la fila es rechazada (`RN-SIT-107`). | [Dato Entregado] |
| **Modelo Equipo** | Texto / Catálogo | Opcional | Si se informa, debe coincidir estrictamente con un modelo registrado en el catálogo maestro de Equipos (`RN-SIT-145`). Se prohíbe el envío del valor `"null"` o vaciado deliberado (`RN-SIT-146`). Si viene en blanco, se preserva el valor original de la celda (`RN-SIT-103`). No se valida compatibilidad con la tecnología de la celda y opera de forma granular por código de celda (`RN-SIT-147`). | [Dato Entregado] |

---

## 6. Catálogo de Reglas de Negocio Aplicables

### `RN-SIT-145`: Validación Estricta de Catálogo de Equipos (Modelo Equipo)
* Todo `Modelo Equipo` informado debe encontrarse activo en el catálogo maestro de equipos homologados. Si el valor enviado no coincide, la fila se rechaza con el mensaje `MSG-SIT-ERR-105`.
* **Comportamiento As-Is:** El sistema no valida coherencia entre el fabricante o modelo de equipo y la tecnología móvil de la celda (ej. no restringe asociar un equipo de 4G a una celda 3G). Asimismo, la actualización opera de manera puntual e independiente por código de celda, sin sincronizar forzosamente a las demás celdas del mismo nodo físico.

### `RN-SIT-146`: Prohibición de Vaciado en Modelo Equipo
* Toda celda requiere estar asociada a un modelo de equipo físico en el inventario. Se prohíbe terminantemente el envío de la cadena `"null"` o vaciado explícito; de presentarse, se rechaza con `MSG-SIT-ERR-106`.

### `RN-SIT-147`: Aislamiento Técnico (Modelo Equipo)
* La modificación del modelo de equipo de hardware no altera antenas, potencias, tilt, azimut, banda, sectores ni cálculos de PIRE (cero impacto electromagnético).

### `RN-SIT-107`: Validación de Existencia de Celda
* El código de celda ingresado debe existir de forma previa y activa en el inventario. Si no existe, se rechaza con `MSG-SIT-ERR-078`.

### `RN-SIT-103`: Regla de No Alteración por Campo Vacío
* Las columnas que se dejen en blanco en el archivo CSV no eliminan ni sobreescriben la información existente en la celda; el sistema conserva intacto el valor registrado previamente.

### `RN-SIT-105`: Omisión Segura de Filas Sin Cambios
* Si el modelo de equipo informado en el archivo coincide exactamente con el vigente en la celda, el sistema no ejecuta operaciones de actualización redundantes.

---

## 7. Catálogo de Mensajes al Usuario

| Código de Mensaje | Tipo | Texto del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | `Celda inexistente en el inventario de celdas.` | El código de celda informado no se encuentra en el inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-105`** | Error | `Modelo Equipo: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | El modelo de equipo informado no se encuentra en el catálogo maestro (`RN-SIT-145`). |
| **`MSG-SIT-ERR-106`** | Error | `Modelo Equipo: No se permite vaciar el modelo de equipo de la celda.` | Intento de enviar `"null"` o vaciar el modelo de equipo (`RN-SIT-146`). |
| **`MSG-SIT-SUC-011`** | Éxito | `Carga procesada exitosamente. Se actualizaron {total} registros.` | Confirmación de persistencia de las celdas válidas en el Paso 3. |

---

## 8. Casos de Uso Detallados y Escenarios Gherkin BDD

### Caso de Uso 1: Actualización exitosa de modelo de hardware
* **Actor:** Usuario de Operaciones de Hardware.
* **Flujo Principal:** El usuario carga un CSV asignando el modelo homologado `BBU5900_HUAWEI_V2`. El sistema valida la pertenencia al catálogo maestro y confirma la actualización sin alterar parámetros de radiofrecuencia.

```gherkin
Escenario: Actualización exitosa de modelo de equipo con valor homologado
  Dado que el usuario accede al importador masivo en la opción "Editar celdas: Modelo Equipo"
  Cuando sube un archivo CSV con la fila:
    | Celda           | Modelo Equipo     |
    | LIM-SJL-0010-L1 | BBU5900_HUAWEI_V2 |
  Y presiona "Validar"
  Entonces el sistema confirma la existencia de la celda (RN-SIT-107)
  Y valida que "BBU5900_HUAWEI_V2" existe en el catálogo maestro de equipos (RN-SIT-145)
  Y marca la fila con badge verde "OK"
  Cuando el usuario presiona "Confirmar Carga"
  Entonces el sistema actualiza la celda y muestra el mensaje MSG-SIT-SUC-011
```

### Caso de Uso 2: Rechazo por modelo de equipo no registrado en catálogo
* **Actor:** Usuario de Operaciones de Hardware.
* **Flujo Principal:** El usuario envía un modelo de equipo inexistente (ej. `BTS_GENERICA_CUSTOM`). El sistema bloquea la fila y notifica el error.

```gherkin
Escenario: Rechazo de fila por modelo de equipo no existente en catálogo
  Dado que el usuario procesa un lote de actualización
  Cuando la fila contiene:
    | Celda           | Modelo Equipo       |
    | LIM-ATE-0022-L1 | BTS_GENERICA_CUSTOM |
  Y presiona "Validar"
  Entonces el sistema detecta que el modelo no existe en el catálogo maestro
  Y marca la fila con estado "ERROR"
  Y despliega MSG-SIT-ERR-105: "Modelo Equipo: El valor no coincide con nuestro catálogo, por favor verifique: BTS_GENERICA_CUSTOM"
```

### Caso de Uso 3: Rechazo por intento de vaciar el modelo de equipo
* **Actor:** Usuario de Operaciones de Hardware.
* **Flujo Principal:** El usuario coloca `"null"` en la columna Modelo Equipo. El sistema rechaza la fila aplicando la regla `RN-SIT-146`.

```gherkin
Escenario: Rechazo de fila por vaciado deliberado de modelo de equipo
  Dado que el usuario procesa un archivo CSV
  Cuando la fila contiene:
    | Celda           | Modelo Equipo |
    | LIM-MFL-0005-U1 | null          |
  Y presiona "Validar"
  Entonces el sistema detecta el valor "null" en Modelo Equipo
  Y marca la fila con estado "ERROR"
  Y despliega MSG-SIT-ERR-106: "Modelo Equipo: No se permite vaciar el modelo de equipo de la celda."
```

### Caso de Uso 4: Preservación de valor preexistente ante columna en blanco
* **Actor:** Ingeniero de Despliegue.
* **Flujo Principal:** El usuario deja en blanco la columna Modelo Equipo para una celda con hardware existente. El sistema preserva el valor original sin modificarlo.

```gherkin
Escenario: Preservación de modelo de equipo preexistente ante campo vacío
  Dado que la celda "LIM-LIN-0033-L1" tiene registrado el modelo "DBS3900"
  Cuando el usuario sube una fila con:
    | Celda           | Modelo Equipo |
    | LIM-LIN-0033-L1 |               |
  Y presiona "Validar"
  Entonces el sistema aplica la regla de preservación RN-SIT-103
  Y marca la fila con estado "OK"
  Cuando el usuario confirma la carga
  Entonces el sistema conserva intacto el valor "DBS3900" en el inventario
```

---

## 9. Evidencias Visuales del Proceso

* **Paso 1 - Selección de Opción:**
  `assets/carga_masiva_cell_inventory_1.png` y `assets/carga_masiva_cell_inventory_2.png` muestran el menú de opciones del importador masivo con la opción *"Editar celdas: Modelo Equipo"*.
* **Modal de Catálogos:**
  `assets/carga_masiva_cell_inventory_3.png` exhibe el acceso centralizado al catálogo descargable de Modelo Equipo.
* **Paso 2 - Mapeo y Grilla de Validación:**
  `assets/carga_masiva_cell_inventory_4.png` ilustra los selectores de columnas y la grilla de verificación con los estados `OK` y `ERROR`.
* **Paso 3 - Confirmación Final:**
  `assets/carga_masiva_cell_inventory_5.png` visualiza el resumen consolidado de filas actualizadas y notificación final.

---

## 10. Matriz de Trazabilidad Funcional

| Requerimiento Funcional | Regla de Negocio Asociada | Mensaje Oficial | Caso de Prueba / Escenario |
| :--- | :---: | :---: | :---: |
| Validación de celda existente en inventario | `RN-SIT-107` | `MSG-SIT-ERR-078` | Escenario 1 |
| Validación de modelo de equipo contra catálogo maestro | `RN-SIT-145` | `MSG-SIT-ERR-105` | Escenario 2 |
| Prohibición de vaciado de modelo de equipo mediante "null" | `RN-SIT-146` | `MSG-SIT-ERR-106` | Escenario 3 |
| Aislamiento electromagnético (cero recálculo de PIRE) | `RN-SIT-147` | N/A (Aislamiento) | Escenario 1 |
| Preservación de valores preexistentes ante campo vacío | `RN-SIT-103` | N/A (Preservación) | Escenario 4 |
| Omisión de transacciones redundantes sin cambios | `RN-SIT-105` | N/A (No-Op) | Escenario 1 |
