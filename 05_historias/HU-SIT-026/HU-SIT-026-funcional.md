---
id: HU-SIT-026
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Tecnología y Controlador de Red en Celdas"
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
  - RN-SIT-137
  - RN-SIT-138
  - RN-SIT-139
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Edición Segmentada de Tecnología y Controlador de Red en Celdas

## 1. Identificación y Objetivos de Negocio

### 1.1 Resumen Ejecutivo
La presente funcionalidad permite a los usuarios de operaciones e ingeniería de acceso móvil actualizar de forma masiva, segmentada y controlada la **Tecnología móvil** y/o el **Equipo Controlador de red** asociado a celdas celulares en servicio dentro del inventario de infraestructura. Esta actualización se gestiona mediante un archivo CSV estructurado, validando rigurosamente que los valores informados correspondan a catálogos maestros homologados, garantizando la integridad de la topología sin alterar la estructura física ni los parámetros electromagnéticos de las estaciones base.

### 1.2 Objetivos de Negocio
* **Agilidad en Migraciones Tecnológicas:** Facilitar la modernización y recategorización tecnológica de celdas celulares (ej. migraciones de GSM o UMTS hacia LTE o 5G) sin requerir reingresos manuales celda por celda.
* **Reorganización Topológica de Red:** Permitir la reasignación en lote de celdas hacia nuevos equipos controladores (BSC, RNC) o su desasociación en arquitecturas con control distribuido (eNodeB / gNodeB).
* **Consistencia e Integridad Operativa:** Validar en tiempo de carga que toda denominación informada coincida exactamente con los catálogos maestros vigentes, evitando la inserción de registros huérfanos o inconsistentes.
* **Aislamiento Técnico:** Garantizar que la modificación de tecnología o controlador no recalcule potencias, balances de radiofrecuencia (PIRE) ni afecte parámetros de orientación física.

---

## 2. Actores y Matriz de Permisos

| Rol de Usuario | Permisos / Acciones Permitidas | Restricciones Operativas |
| :--- | :--- | :--- |
| **Usuario Operativo / Ingeniería de Acceso Móvil** | Carga de archivos CSV, validación de catálogos, visualización de pre-reportes y confirmación de importación masiva. | Requiere permiso explícito de "Edición de Celdas". No puede forzar tecnologías no homologadas. |
| **Gestor de Optimización de Red** | Descarga de plantilla base, consulta de catálogos maestros de tecnología y controladores, exportación de reportes de validación. | No puede anular el requerimiento mandatorio de tecnología. |
| **Auditor / Consulta** | Visualización en modo solo lectura de los estados de celdas y reportes históricos. | Bloqueado para ejecutar cargas masivas o confirmar modificaciones. |

---

## 3. Flujo Funcional del Proceso E2E

El proceso sigue la mecánica del asistente wizard en 3 pasos:

```mermaid
flowchart TD
    Inicio(["🟢 Inicio"]) --> Paso1["Paso 1: Importar Archivo<br>- Seleccionar opción 'Editar celdas: Tecnología y Controlador'<br>- Descargar Plantilla y Catálogos<br>- Cargar archivo CSV"]
    Paso1 --> ClickContinuar{"¿Archivo cargado y opción seleccionada?"}
    ClickContinuar -- No --> ErrorPaso1["Mostrar mensaje de advertencia y solicitar selección"]
    ClickContinuar -- Sí --> Paso2["Paso 2: Verificar y Validar<br>- Mapear columnas: Celda, Tecnología, Controlador<br>- Presionar botón 'Validar'"]
    
    Paso2 --> ValidaCelda{"¿Existe la Celda en inventario?<br>(RN-SIT-107)"}
    ValidaCelda -- No --> ErrorCelda["Marcar fila ERROR:<br>MSG-SIT-ERR-078"]
    ValidaCelda -- Sí --> ValidaVacioTech{"¿Tecnología vacía o 'null'?<br>(RN-SIT-138)"}
    
    ValidaVacioTech -- "null" explícito --> ErrorNullTech["Marcar fila ERROR:<br>MSG-SIT-ERR-100"]
    ValidaVacioTech -- Celda en blanco --> ConservaTech["Preservar tecnología actual en BD<br>(RN-SIT-103)"]
    ValidaVacioTech -- Con valor --> ValidaCatTech{"¿Existe en catálogo de Tecnologías?<br>(RN-SIT-137)"}
    
    ValidaCatTech -- No --> ErrorCatTech["Marcar fila ERROR:<br>MSG-SIT-ERR-098"]
    ValidaCatTech -- Sí --> CheckControlador{"¿Campo Controlador informado?"}
    
    ConservaTech --> CheckControlador
    
    CheckControlador -- "null" explícito --> DesasociaCtrl["Admitido: Desasociar controlador<br>(RN-SIT-139)"]
    CheckControlador -- Celda en blanco --> ConservaCtrl["Preservar controlador actual en BD<br>(RN-SIT-103)"]
    CheckControlador -- Con valor --> ValidaCatCtrl{"¿Existe en catálogo de Controladores?<br>(RN-SIT-137)"}
    
    ValidaCatCtrl -- No --> ErrorCatCtrl["Marcar fila ERROR:<br>MSG-SIT-ERR-099"]
    ValidaCatCtrl -- Sí --> FilaConforme["Marcar fila con estado OK"]
    DesasociaCtrl --> FilaConforme
    ConservaCtrl --> FilaConforme
    
    ErrorCelda --> ResumenValidacion["Generar Resumen de Validación<br>- Conteo OK / ERROR<br>- Exportación a Excel"]
    ErrorNullTech --> ResumenValidacion
    ErrorCatTech --> ResumenValidacion
    ErrorCatCtrl --> ResumenValidacion
    FilaConforme --> ResumenValidacion
    
    ResumenValidacion --> Paso3["Paso 3: Confirmar e Importar<br>- Presionar botón 'Confirmar Carga'"]
    Paso3 --> Persistencia["Actualizar celdas conformes<br>- Registrar auditoría de cambios<br>- Omitir filas sin cambios (RN-SIT-105)"]
    Persistencia --> NotificaExito["Desplegar Toast de Éxito<br>MSG-SIT-SUC-011<br>Estado: ACTUALIZADO"]
    NotificaExito --> Fin(["🔴 Fin"])
```

---

## 4. Especificación de la Interfaz y Asistente en 3 Pasos

### 4.1 Paso 1: Importar Archivo
* **Selector de Acción:** El usuario despliega la lista de tipos de operación masiva y selecciona la opción: **"Editar celdas: Tecnología y Controlador"**.
* **Descarga de Plantilla Base:** Enlace disponible para descargar el formato CSV simplificado, conteniendo exclusivamente los encabezados: `Celda`, `Tecnología` y `Controlador`.
* **Descarga de Catálogos Maestros:** Modal que permite descargar en hojas de cálculo o listados de texto los catálogos de referencia:
  - **Catálogo de Tecnologías:** Valores vigentes (ej: `GSM`, `UMTS`, `LTE`, `CAMBIUM`, `NR`).
  - **Catálogo de Controladores:** Listado oficial de controladores asignados (ej: `BSC_LIMA_NORTE`, `RNC_CENTRO_01`, etc.).
* **Zona de Carga:** Control drag & drop que admite archivos en formato `.csv` delimitados por coma.

### 4.2 Paso 2: Verificar y Validar
* **Selectores de Mapeo:** Tres desplegables que vinculan los encabezados del archivo con los atributos de negocio:
  - Selector 1: *Celda* (Mandatorio).
  - Selector 2: *Tecnología* (Con ícono de catálogo maestro).
  - Selector 3: *Controlador* (Con ícono de catálogo maestro).
* **Acción Validar:** Al pulsar el botón, el sistema ejecuta las comprobaciones de reglas de negocio en memoria y muestra:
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
| **Celda** | Alfanumérico | **MANDATORIO** | Identificador unívoco de la celda existente. Si el campo está vacío o la celda no existe en el inventario activo, la fila es rechazada (`RN-SIT-107`). | [Dato Entregado] |
| **Tecnología** | Texto / Catálogo | Opcional | Si se informa, debe coincidir exactamente con una tecnología activa del catálogo maestro (`RN-SIT-137`). Se prohíbe el envío del valor `"null"` o vaciado explícito (`RN-SIT-138`). Si viene en blanco, se preserva el valor original de la celda (`RN-SIT-103`). No se valida la presencia de atributos específicos de la nueva tecnología (ej. Sector Lógico o EUTRAN). | [Dato Entregado] |
| **Controlador** | Texto / Catálogo | Opcional | Si se informa con un nombre, debe coincidir con un controlador vigente en el catálogo (`RN-SIT-137`). Admite expresamente el valor `"null"` para desasociar el equipo controlador (`RN-SIT-139`). Si viene en blanco, se preserva el valor actual (`RN-SIT-103`). No se valida relación ni compatibilidad técnica con la tecnología asignada. | [Dato Entregado] |

---

## 6. Catálogo de Reglas de Negocio Aplicables

### `RN-SIT-137`: Validación Estricta de Catálogos (Tecnología y Controlador)
* Si la tecnología informada no coincide con el catálogo maestro (`GSM`, `UMTS`, `LTE`, `CAMBIUM`, `NR`), la fila se rechaza con el mensaje `MSG-SIT-ERR-098`.
* Si el controlador informado no coincide con el catálogo maestro de controladores, la fila se rechaza con el mensaje `MSG-SIT-ERR-099`.
* **Comportamiento As-Is:** No se evalúan atributos mandatorios de la nueva tecnología (como Sector Lógico o EUTRAN) ni se valida compatibilidad entre el tipo de controlador y la generación tecnológica de la celda.

### `RN-SIT-138`: Prohibición de Vaciado en Tecnología
* La tecnología es un atributo esencial y obligatorio de la celda en el inventario. Se prohíbe terminantemente el envío de la cadena `"null"` o vaciado deliberado para este campo; de presentarse, se rechaza con `MSG-SIT-ERR-100`.

### `RN-SIT-139`: Vaciado Condicional en Controlador
* El sistema admite de manera explícita el envío del literal `"null"` en el campo Controlador, permitiendo la desasociación del controlador en arquitecturas de control distribuido (eNodeB / gNodeB).

### `RN-SIT-107`: Validación de Existencia de Celda
* El código de celda ingresado debe existir de forma previa y activa en el inventario. Si no existe, se rechaza con `MSG-SIT-ERR-078`.

### `RN-SIT-103`: Regla de No Alteración por Campo Vacío
* Las columnas que se dejen en blanco en el archivo CSV no eliminan ni sobreescriben la información existente en la celda; el sistema conserva intacto el valor registrado previamente.

### `RN-SIT-105`: Omisión Segura de Filas Sin Cambios
* Si los valores de tecnología y controlador informados en el archivo coinciden exactamente con los registrados en la celda, el sistema no ejecuta operaciones de actualización redundantes.

---

## 7. Catálogo de Mensajes al Usuario

| Código de Mensaje | Tipo | Texto del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | `Celda inexistente en el inventario de celdas.` | El código de celda informado no se encuentra en el inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-098`** | Error | `Tecnología: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | La tecnología informada no se encuentra homologada en el catálogo maestro (`RN-SIT-137`). |
| **`MSG-SIT-ERR-099`** | Error | `Controlador: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | El controlador informado no coincide con ningún registro del catálogo maestro (`RN-SIT-137`). |
| **`MSG-SIT-ERR-100`** | Error | `Tecnología: No se permite vaciar la tecnología de la celda.` | Intento de enviar `"null"` o vaciar la tecnología (`RN-SIT-138`). |
| **`MSG-SIT-SUC-011`** | Éxito | `Carga procesada exitosamente. Se actualizaron {total} registros.` | Confirmación de la persistencia de las celdas válidas en el Paso 3. |

---

## 8. Casos de Uso Detallados y Escenarios Gherkin BDD

### Caso de Uso 1: Actualización conjunta de Tecnología y Controlador
* **Actor:** Usuario de Operaciones de Red.
* **Flujo Principal:** El usuario carga un CSV asignando la tecnología `LTE` y el controlador `RNC_LIMA_02`. El sistema valida la pertenencia de ambos a sus respectivos catálogos maestros y confirma la actualización.

```gherkin
Escenario: Actualización exitosa con valores homologados de catálogo
  Dado que el usuario tiene acceso al importador masivo en la opción "Editar celdas: Tecnología y Controlador"
  Cuando sube un archivo CSV con la fila:
    | Celda           | Tecnología | Controlador |
    | LIM-SJL-0010-L1 | LTE        | RNC_LIMA_02 |
  Y presiona "Validar"
  Entonces el sistema confirma la existencia de la celda (RN-SIT-107)
  Y valida que "LTE" existe en el catálogo maestro de tecnologías (RN-SIT-137)
  Y valida que "RNC_LIMA_02" existe en el catálogo maestro de controladores (RN-SIT-137)
  Y marca la fila con badge verde "OK"
  Cuando el usuario presiona "Confirmar Carga"
  Entonces el sistema actualiza la celda y muestra el mensaje MSG-SIT-SUC-011
```

### Caso de Uso 2: Detección y rechazo de tecnología inválida
* **Actor:** Usuario de Operaciones de Red.
* **Flujo Principal:** El usuario envía una tecnología inexistente (ej. `6G_PROT`). El sistema bloquea la fila y notifica el valor erróneo.

```gherkin
Escenario: Rechazo de fila por tecnología no existente en catálogo
  Dado que el usuario procesa un lote de actualización
  Cuando la fila contiene:
    | Celda           | Tecnología | Controlador |
    | LIM-ATE-0022-L1 | 6G_PROT    | BSC_ATE_01  |
  Y presiona "Validar"
  Entonces el sistema rechaza la fila con estado "ERROR"
  Y muestra el mensaje MSG-SIT-ERR-098: "Tecnología: El valor no coincide con nuestro catálogo, por favor verifique: 6G_PROT"
```

### Caso de Uso 3: Rechazo por intento de vaciar la tecnología
* **Actor:** Usuario de Operaciones de Red.
* **Flujo Principal:** El usuario coloca `"null"` en la columna Tecnología. El sistema rechaza la fila aplicando la regla `RN-SIT-138`.

```gherkin
Escenario: Rechazo de fila por vaciado deliberado de tecnología
  Dado que el usuario procesa un archivo CSV
  Cuando la fila contiene:
    | Celda           | Tecnología | Controlador |
    | LIM-MFL-0005-U1 | null       | BSC_SURCO   |
  Y presiona "Validar"
  Entonces el sistema detecta el valor "null" en Tecnología
  Y marca la fila con estado "ERROR"
  Y despliega el mensaje MSG-SIT-ERR-100: "Tecnología: No se permite vaciar la tecnología de la celda."
```

### Caso de Uso 4: Desasociación permitida de controlador con valor "null"
* **Actor:** Ingeniero de Acceso Móvil.
* **Flujo Principal:** En una migración a LTE donde el control pasa a ser distribuido en el eNodeB, el usuario coloca `"null"` en la columna Controlador. El sistema acepta la desasociación.

```gherkin
Escenario: Desasociación exitosa de controlador mediante valor "null"
  Dado que el usuario procesa la migración de una celda
  Cuando la fila contiene:
    | Celda           | Tecnología | Controlador |
    | LIM-LIN-0033-L1 | LTE        | null        |
  Y presiona "Validar"
  Entonces el sistema valida que "LTE" existe en el catálogo maestro
  Y valida que el valor "null" en Controlador está permitido (RN-SIT-139)
  Y marca la fila con estado "OK"
  Cuando el usuario presiona "Confirmar Carga"
  Entonces el sistema desvincula el controlador de la celda satisfactoriamente
```

---

## 9. Evidencias Visuales del Proceso

* **Paso 1 - Selección de Opción y Descarga de Catálogos:**
  `assets/carga_masiva_cell_inventory_1.png` y `assets/carga_masiva_cell_inventory_2.png` muestran el menú de opciones del importador masivo con la opción *"Editar celdas: Tecnología y Controlador"*.
* **Modal de Catálogos:**
  `assets/carga_masiva_cell_inventory_3.png` exhibe el acceso centralizado a los catálogos maestros de referencia.
* **Paso 2 - Verificación y Validación:**
  `assets/carga_masiva_cell_inventory_4.png` ilustra los selectores de columnas y la grilla de verificación con los estados `OK` y `ERROR`.
* **Paso 3 - Confirmación Final:**
  `assets/carga_masiva_cell_inventory_5.png` visualiza el resumen consolidado de filas actualizadas y notificación final.

---

## 10. Matriz de Trazabilidad Funcional

| Requerimiento Funcional | Regla de Negocio Asociada | Mensaje Oficial | Caso de Prueba / Escenario |
| :--- | :---: | :---: | :---: |
| Validación de celda existente en inventario | `RN-SIT-107` | `MSG-SIT-ERR-078` | Escenario 1 |
| Validación de tecnología contra catálogo maestro | `RN-SIT-137` | `MSG-SIT-ERR-098` | Escenario 2 |
| Validación de controlador contra catálogo maestro | `RN-SIT-137` | `MSG-SIT-ERR-099` | Escenario 1 |
| Prohibición de vaciado de tecnología mediante "null" | `RN-SIT-138` | `MSG-SIT-ERR-100` | Escenario 3 |
| Desasociación permitida de controlador con "null" | `RN-SIT-139` | N/A (Permitido) | Escenario 4 |
| Preservación de valores preexistentes ante campo vacío | `RN-SIT-103` | N/A (Preservación) | Escenario 1 |
| Omisión de transacciones redundantes sin cambios | `RN-SIT-105` | N/A (No-Op) | Escenario 1 |
