---
id: HU-SIT-029
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Canalización Radio (ARFCN) en Celdas"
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
  - RN-SIT-148
  - RN-SIT-149
  - RN-SIT-150
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Edición Segmentada de Canalización Radio (ARFCN) en Celdas

## 1. Identificación y Objetivos de Negocio

### 1.1 Resumen Ejecutivo
La presente funcionalidad permite a los usuarios de operaciones y planificación de frecuencias actualizar masiva, segmentada y ágilmente los **Canales Absolutos de Radiofrecuencia** (ARFCN, UARFCN, EARFCN) asignados a celdas celulares en servicio dentro del inventario de infraestructura. Esta actualización se gestiona mediante un archivo CSV ultraligero de dos columnas, validando que la cadena informada no exceda la longitud técnica máxima permitida (200 caracteres), facilitando la reconfiguración espectral sin alterar el hardware, las antenas ni los sectores de las celdas.

### 1.2 Objetivos de Negocio
* **Agilidad en Planes de Frecuencia:** Permitir la actualización masiva de canales de radio tras rebalanceos espectrales o mitigación de interferencias co-canal y canal adyacente.
* **Permisividad y Flexibilidad de Formato:** Admitir cadenas compuestas, listas de canales o identificadores mixtos (números enteros, decimales, negativos, letras o texto descriptivo) de hasta 200 caracteres sin validaciones restrictivas de tipo entero.
* **Vaciado Condicional y Desasignación:** Proveer un mecanismo explícito para desasociar canales de radio mediante el valor `"null"`, preservando el valor original ante celdas en blanco.
* **Aislamiento Técnico:** Garantizar que la modificación del ARFCN no altere potencias, diagramas de radiación (haz, tilt, azimut), bandas de frecuencia ni balances de PIRE.

---

## 2. Actores y Matriz de Permisos

| Rol de Usuario | Permisos / Acciones Permitidas | Restricciones Operativas |
| :--- | :--- | :--- |
| **Usuario Operativo / Planificación de Frecuencias** | Carga de archivos CSV, validación de longitud de ARFCN, pre-visualización y confirmación de importación masiva. | Requiere permiso explícito de "Edición de Celdas". Debe respetar el límite de 200 caracteres. |
| **Ingeniero de Optimización / Acceso Móvil** | Descarga de plantilla base, verificación de celdas y exportación de reportes de validación. | No puede forzar cadenas que superen 200 caracteres. |
| **Auditor / Consulta** | Visualización en modo solo lectura de configuraciones de canales y reportes históricos. | Bloqueado para ejecutar modificaciones masivas de canalización. |

---

## 3. Flujo Funcional del Proceso E2E

El proceso sigue la mecánica del asistente wizard en 3 pasos:

```mermaid
flowchart TD
    Inicio(["🟢 Inicio"]) --> Paso1["Paso 1: Importar Archivo<br>- Seleccionar opción 'Editar celdas: ARFCN'<br>- Descargar Plantilla Base<br>- Cargar archivo CSV"]
    Paso1 --> ClickContinuar{"¿Archivo cargado y opción seleccionada?"}
    ClickContinuar -- No --> ErrorPaso1["Mostrar advertencia y solicitar selección"]
    ClickContinuar -- Sí --> Paso2["Paso 2: Verificar y Validar<br>- Mapear columnas: Celda, ARFCN<br>- Presionar botón 'Validar'"]
    
    Paso2 --> ValidaCelda{"¿Existe la Celda en inventario?<br>(RN-SIT-107)"}
    ValidaCelda -- No --> ErrorCelda["Marcar fila ERROR:<br>MSG-SIT-ERR-078"]
    ValidaCelda -- Sí --> ValidaLongitud{"¿ARFCN supera 200 caracteres?<br>(RN-SIT-148)"}
    
    ValidaLongitud -- Sí (> 200 cars) --> ErrorLongitud["Marcar fila ERROR:<br>MSG-SIT-ERR-107"]
    ValidaLongitud -- No (<= 200 cars) --> ValidaVacio{"¿Valor es blanco o 'null'?<br>(RN-SIT-149)"}
    
    ValidaVacio -- "null" explícito --> DesasociaCanal["Admitido: Vaciar canal asignado<br>(RN-SIT-149)"]
    ValidaVacio -- Celda en blanco --> ConservaOriginal["Preservar canal actual de la celda<br>(RN-SIT-103)"]
    ValidaVacio -- Con valor válido --> FilaConforme["Marcar fila con estado OK"]
    
    DesasociaCanal --> FilaConforme
    ConservaOriginal --> FilaConforme
    
    ErrorCelda --> ResumenValidacion["Generar Resumen de Validación<br>- Conteo OK / ERROR<br>- Exportación a Excel"]
    ErrorLongitud --> ResumenValidacion
    FilaConforme --> ResumenValidacion
    
    ResumenValidacion --> Paso3["Paso 3: Confirmar e Importar<br>- Presionar botón 'Confirmar Carga'"]
    Paso3 --> Persistencia["Actualizar celdas conformes<br>- Registrar auditoría de cambios<br>- Omitir filas sin cambios (RN-SIT-105)"]
    Persistencia --> NotificaExito["Desplegar Toast de Éxito<br>MSG-SIT-SUC-011<br>Estado: ACTUALIZADO"]
    NotificaExito --> Fin(["🔴 Fin"])
```

---

## 4. Especificación de la Interfaz y Asistente en 3 Pasos

### 4.1 Paso 1: Importar Archivo
* **Selector de Acción:** El usuario despliega la lista de tipos de operación masiva y selecciona la opción: **"Editar celdas: ARFCN"**.
* **Descarga de Plantilla Base:** Enlace disponible para descargar el formato CSV simplificado, conteniendo exclusivamente los encabezados: `Celda` y `ARFCN`.
* **Zona de Carga:** Control drag & drop que admite archivos en formato `.csv` delimitados por comas.

### 4.2 Paso 2: Verificar y Validar
* **Selectores de Mapeo:** Dos desplegables que vinculan los encabezados del archivo con los atributos de negocio:
  - Selector 1: *Celda* (Mandatorio).
  - Selector 2: *ARFCN*.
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
| **ARFCN** | Texto libre | Opcional | Número o lista de canales de radiofrecuencia (ARFCN, UARFCN, EARFCN). Admite cualquier valor alfanumérico, numérico (positivo/negativo/decimal) o símbolos hasta `200 caracteres` (`RN-SIT-148`). No valida concordancia con la banda de frecuencia activa. Admite `"null"` explícito para vaciar el canal (`RN-SIT-149`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | [Dato Entregado] |

---

## 6. Catálogo de Reglas de Negocio Aplicables

### `RN-SIT-148`: Control de Longitud Máxima y Permisividad de Formato (ARFCN)
* El campo `ARFCN` no está restringido a un número entero rígido; admite cualquier combinación de texto (valores numéricos enteros, decimales, negativos, letras o códigos mixtos) con una extensión máxima de hasta 200 caracteres. Si el valor supera los 200 caracteres, la fila se rechaza con `MSG-SIT-ERR-107`.
* **Comportamiento As-Is:** El sistema no valida concordancia matemática ni correlación técnica entre el ARFCN y la banda de frecuencia activa de la celda; ambos parámetros operan de manera totalmente independiente.

### `RN-SIT-149`: Preservación y Vaciado Condicional (ARFCN)
* Si la columna ARFCN viene en blanco (vacía), el sistema no altera el valor registrado previamente en la celda (`RN-SIT-103`).
* Si se envía expresamente la cadena literal `"null"`, el sistema procede con la desasignación y vaciado del canal en el inventario.

### `RN-SIT-150`: Aislamiento de Atributos (ARFCN)
* La actualización del canal ARFCN no modifica bandas, antenas, potencias, azimuth, tilts ni cálculos de balance de enlace PIRE (cero impacto electromagnético).

### `RN-SIT-107`: Validación de Existencia de Celda
* El código de celda ingresado debe existir de forma previa y activa en el inventario. Si no existe, se rechaza con `MSG-SIT-ERR-078`.

### `RN-SIT-103`: Regla de No Alteración por Campo Vacío
* Las columnas que se dejen en blanco en el archivo CSV no eliminan ni sobreescriben la información existente en la celda; el sistema conserva intacto el valor registrado previamente.

### `RN-SIT-105`: Omisión Segura de Filas Sin Cambios
* Si el valor de ARFCN informado en el archivo coincide exactamente con el vigente en la celda, el sistema no ejecuta operaciones de actualización redundantes.

---

## 7. Catálogo de Mensajes al Usuario

| Código de Mensaje | Tipo | Texto del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | `Celda inexistente en el inventario de celdas.` | El código de celda informado no se encuentra en el inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-107`** | Error | `ARFCN: Longitud excedida (máx. 200 caracteres): {valor}` | La cadena informada en ARFCN supera los 200 caracteres (`RN-SIT-148`). |
| **`MSG-SIT-SUC-011`** | Éxito | `Carga procesada exitosamente. Se actualizaron {total} registros.` | Confirmación de persistencia de las celdas válidas en el Paso 3. |

---

## 8. Casos de Uso Detallados y Escenarios Gherkin BDD

### Caso de Uso 1: Actualización exitosa de canal ARFCN compuesto
* **Actor:** Usuario de Operaciones / Planificación de Frecuencias.
* **Flujo Principal:** El usuario carga un CSV asignando la cadena compuesta `1850;1875;EARFCN_1200`. El sistema valida que la longitud no supere 200 caracteres y confirma la actualización sin alterar parámetros de radiofrecuencia.

```gherkin
Escenario: Actualización exitosa de canal ARFCN compuesto
  Dado que el usuario accede al importador masivo en la opción "Editar celdas: ARFCN"
  Cuando sube un archivo CSV con la fila:
    | Celda           | ARFCN                 |
    | LIM-SJL-0010-L1 | 1850;1875;EARFCN_1200 |
  Y presiona "Validar"
  Entonces el sistema confirma la existencia de la celda (RN-SIT-107)
  Y valida que la longitud de ARFCN es menor o igual a 200 caracteres (RN-SIT-148)
  Y marca la fila con badge verde "OK"
  Cuando el usuario presiona "Confirmar Carga"
  Entonces el sistema actualiza la celda y muestra el mensaje MSG-SIT-SUC-011
```

### Caso de Uso 2: Rechazo por longitud excedida en ARFCN
* **Actor:** Usuario de Planificación de Frecuencias.
* **Flujo Principal:** El usuario envía una cadena de texto en ARFCN que supera los 200 caracteres. El sistema bloquea la fila y notifica el exceso de tamaño.

```gherkin
Escenario: Rechazo de fila por longitud de ARFCN superior a 200 caracteres
  Dado que el usuario procesa un archivo CSV
  Cuando la fila contiene un valor de ARFCN de 205 caracteres
  Y presiona "Validar"
  Entonces el sistema detecta que se supera el límite de 200 caracteres (RN-SIT-148)
  Y marca la fila con estado "ERROR"
  Y despliega MSG-SIT-ERR-107: "ARFCN: Longitud excedida (máx. 200 caracteres): {valor}"
```

### Caso de Uso 3: Vaciado explícito de canal ARFCN mediante "null"
* **Actor:** Usuario de Operaciones.
* **Flujo Principal:** El usuario coloca `"null"` en la columna ARFCN para desasignar el canal de una celda. El sistema aplica la regla `RN-SIT-149` y acepta la operación.

```gherkin
Escenario: Vaciado exitoso de canal ARFCN mediante el valor "null"
  Dado que la celda "LIM-MFL-0005-U1" tiene asignado el canal "UARFCN_10562"
  Cuando el usuario sube una fila con:
    | Celda           | ARFCN |
    | LIM-MFL-0005-U1 | null  |
  Y presiona "Validar"
  Entonces el sistema reconoce que el envío de "null" está permitido para vaciado (RN-SIT-149)
  Y marca la fila con estado "OK"
  Cuando confirma la carga
  Entonces el sistema limpia el canal ARFCN de la celda satisfactoriamente
```

### Caso de Uso 4: Preservación de canal preexistente ante columna en blanco
* **Actor:** Ingeniero de Acceso Móvil.
* **Flujo Principal:** El usuario deja en blanco la columna ARFCN para una celda con canal configurado. El sistema preserva el valor original sin modificarlo.

```gherkin
Escenario: Preservación de canal ARFCN preexistente ante campo vacío
  Dado que la celda "LIM-LIN-0033-L1" tiene registrado el ARFCN "625"
  Cuando el usuario sube una fila con:
    | Celda           | ARFCN |
    | LIM-LIN-0033-L1 |       |
  Y presiona "Validar"
  Entonces el sistema aplica la regla de preservación RN-SIT-103
  Y marca la fila con estado "OK"
  Cuando el usuario confirma la carga
  Entonces el sistema conserva intacto el valor "625" en el inventario
```

---

## 9. Evidencias Visuales del Proceso

* **Paso 1 - Selección de Opción:**
  `assets/carga_masiva_cell_inventory_1.png` y `assets/carga_masiva_cell_inventory_2.png` muestran el menú de opciones del importador masivo con la opción *"Editar celdas: ARFCN"*.
* **Paso 2 - Mapeo y Grilla de Validación:**
  `assets/carga_masiva_cell_inventory_4.png` ilustra los selectores de columnas y la grilla de verificación con los estados `OK` y `ERROR`.
* **Paso 3 - Confirmación Final:**
  `assets/carga_masiva_cell_inventory_5.png` visualiza el resumen consolidado de filas actualizadas y notificación final.

---

## 10. Matriz de Trazabilidad Funcional

| Requerimiento Funcional | Regla de Negocio Asociada | Mensaje Oficial | Caso de Prueba / Escenario |
| :--- | :---: | :---: | :---: |
| Validación de celda existente en inventario | `RN-SIT-107` | `MSG-SIT-ERR-078` | Escenario 1 |
| Control de longitud máxima en ARFCN (máx. 200 caracteres) | `RN-SIT-148` | `MSG-SIT-ERR-107` | Escenario 2 |
| Vaciado explícito mediante "null" | `RN-SIT-149` | N/A (Permitido) | Escenario 3 |
| Aislamiento electromagnético (cero recálculo de PIRE) | `RN-SIT-150` | N/A (Aislamiento) | Escenario 1 |
| Preservación de valores preexistentes ante campo vacío | `RN-SIT-103` | N/A (Preservación) | Escenario 4 |
| Omisión de transacciones redundantes sin cambios | `RN-SIT-105` | N/A (No-Op) | Escenario 1 |
