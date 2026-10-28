---
id: HU-SIT-027
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE"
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
  - RN-SIT-140
  - RN-SIT-141
  - RN-SIT-142
  - RN-SIT-143
  - RN-SIT-144
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Edición Segmentada de Identificadores de Red y Potencia con Recálculo de PIRE

## 1. Identificación y Objetivos de Negocio

### 1.1 Resumen Ejecutivo
La presente funcionalidad permite a los usuarios de operaciones e ingeniería de radiofrecuencia actualizar masiva y segmentadamente los identificadores de red móvil (**LAC/TAC**, **eNodeB**) y la **Potencia de transmisión**, recalculando de manera automatizada y síncrona la **Potencia Efectiva Irradiada (PIRE)** para celdas celulares en servicio. Esta operación se gestiona a través de un archivo CSV especializado, validando tolerancias de rango numérico y restricciones por tecnología móvil sin alterar la estructura física ni las frecuencias de radiación de las estaciones base.

### 1.2 Objetivos de Negocio
* **Sincronización Rápida ante Cambios de Red Core:** Facilitar la actualización masiva de códigos de área de localización y rastreo (LAC para 2G/3G y TAC para 4G) tras reconfiguraciones de la red central.
* **Consistencia de Identificadores eNodeB:** Garantizar la correcta identificación lógica de estaciones base LTE en formato flexible, protegiendo las celdas de cuarta generación contra vaciados accidentales.
* **Precisión en Balances de Enlace RF:** Recalcular automáticamente el valor de PIRE en dBm (`Potencia + Ganancia de Antena - Pérdida de Conector`), asegurando que todo cambio de potencia de transmisión mantenga la consistencia electromagnética de la cobertura celular.
* **Trazabilidad y Control Operativo:** Proveer retroalimentación visual en pre-visualización (estados `OK` y `ERROR`) y persistencia selectiva de filas conformes.

---

## 2. Actores y Matriz de Permisos

| Rol de Usuario | Permisos / Acciones Permitidas | Restricciones Operativas |
| :--- | :--- | :--- |
| **Usuario Operativo / Ingeniería de RF** | Carga de archivos CSV, validación de rangos numéricos, verificación de estados y confirmación de importación. | Requiere permiso explícito de "Edición de Celdas". Debe respetar rangos técnicos oficiales. |
| **Planificador de Red / Acceso Móvil** | Descarga de plantilla base, consulta de parámetros electromagnéticos de celdas y exportación de reportes de validación. | No puede forzar potencias fuera del rango operativo de [-999.99 a 999.99] dBm. |
| **Auditor / Consulta** | Visualización en modo solo lectura de configuraciones de celdas y auditoría histórica. | Bloqueado para ejecutar modificaciones masivas o recálculos de PIRE. |

---

## 3. Flujo Funcional del Proceso E2E

El flujo sigue la estructura del asistente wizard en 3 pasos:

```mermaid
flowchart TD
    Inicio(["🟢 Inicio"]) --> Paso1["Paso 1: Importar Archivo<br>- Seleccionar opción 'Editar celdas: Lac Tac, eNodeB y potencia'<br>- Descargar Plantilla Base<br>- Cargar archivo CSV"]
    Paso1 --> ClickContinuar{"¿Archivo cargado y opción seleccionada?"}
    ClickContinuar -- No --> ErrorPaso1["Mostrar advertencia y solicitar selección"]
    ClickContinuar -- Sí --> Paso2["Paso 2: Verificar y Validar<br>- Mapear columnas: Celda, Lac Tac, Enode B, Potencia<br>- Presionar botón 'Validar'"]
    
    Paso2 --> ValidaCelda{"¿Existe la Celda en inventario?<br>(RN-SIT-107)"}
    ValidaCelda -- No --> ErrorCelda["Marcar fila ERROR:<br>MSG-SIT-ERR-078"]
    ValidaCelda -- Sí --> ValidaLacTac{"¿Lac Tac informado y en rango?<br>[-9999.99 a 9999.99]<br>(RN-SIT-140)"}
    
    ValidaLacTac -- Fuera de rango --> ErrorLacTac["Marcar fila ERROR:<br>MSG-SIT-ERR-101"]
    ValidaLacTac -- Válido o en blanco --> ValidaENodeB{"¿eNodeB informado?<br>(RN-SIT-142)"}
    
    ValidaENodeB -- "null" en celda LTE --> ErrorNullLTE["Marcar fila ERROR:<br>MSG-SIT-ERR-104<br>(RN-SIT-144)"]
    ValidaENodeB -- Válido o en blanco --> ValidaPotencia{"¿Potencia informada y en rango?<br>[-999.99 a 999.99] dBm<br>(RN-SIT-141)"}
    
    ValidaPotencia -- Fuera de rango --> ErrorPotencia["Marcar fila ERROR:<br>MSG-SIT-ERR-102"]
    ValidaPotencia -- Válida o en blanco --> FilaConforme["Marcar fila con estado OK"]
    
    ErrorCelda --> ResumenValidacion["Generar Resumen de Validación<br>- Conteo OK / ERROR<br>- Exportación a Excel"]
    ErrorLacTac --> ResumenValidacion
    ErrorNullLTE --> ResumenValidacion
    ErrorPotencia --> ResumenValidacion
    FilaConforme --> ResumenValidacion
    
    ResumenValidacion --> Paso3["Paso 3: Confirmar e Importar<br>- Presionar botón 'Confirmar Carga'"]
    Paso3 --> Persistencia["Actualizar celdas conformes<br>- Recalcular PIRE síncronamente (RN-SIT-143)<br>- Registrar auditoría de cambios<br>- Omitir filas sin cambios (RN-SIT-105)"]
    Persistencia --> NotificaExito["Desplegar Toast de Éxito<br>MSG-SIT-SUC-011<br>Estado: ACTUALIZADO"]
    NotificaExito --> Fin(["🔴 Fin"])
```

---

## 4. Especificación de la Interfaz y Asistente en 3 Pasos

### 4.1 Paso 1: Importar Archivo
* **Selector de Acción:** El usuario despliega la lista de tipos de operación masiva y selecciona la opción: **"Editar celdas: Lac Tac, eNodeB y potencia"**.
* **Descarga de Plantilla Base:** Enlace disponible para descargar el formato CSV simplificado, conteniendo exclusivamente los encabezados: `Celda`, `Lac Tac`, `Enode B` y `Potencia`.
* **Zona de Carga:** Control interactivo para arrastrar o examinar el archivo CSV delimitado por comas.

### 4.2 Paso 2: Verificar y Validar
* **Selectores de Mapeo:** Cuatro desplegables que vinculan los encabezados del archivo con los atributos de negocio:
  - Selector 1: *Celda* (Mandatorio).
  - Selector 2: *Lac Tac*.
  - Selector 3: *Enode B*.
  - Selector 4: *Potencia*.
* **Acción Validar:** Al presionar el botón, el sistema ejecuta las comprobaciones de reglas en memoria y muestra:
  - **Tarjetas de Resumen:** Indicadores numéricos de *Total de Filas*, *Filas Conformes (OK)* y *Filas con Observaciones (ERROR)*.
  - **Tabla de Pre-visualización:** Grilla paginada con badges semafóricos (`OK` en verde, `ERROR` en rojo) y detalle de la observación detectada.
  - **Exportar a Excel:** Permite descargar el resultado de la validación para corrección offline.

### 4.3 Paso 3: Confirmar e Importar
* **Botón Confirmar Carga:** Disponible cuando existe al menos una fila con estado `OK`.
* **Procesamiento de Persistencia y Recálculo:** Aplica las modificaciones en el inventario y calcula automáticamente el nuevo balance PIRE si se informó la potencia.
* **Resumen Final:** Despliega el badge de estado `ACTUALIZADO` y emite la notificación flotante de confirmación.

---

## 5. Matriz de Campos y Reglas de Entrada

| Campo / Columna | Tipo de Dato | Obligatoriedad | Reglas de Validación y Comportamiento Funcional | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda** | Alfanumérico | **MANDATORIO** | Identificador unívoco de la celda existente. Si está vacío o la celda no existe en inventario, la fila es rechazada (`RN-SIT-107`). | [Dato Entregado] |
| **Lac Tac** | Numérico decimal / entero | Opcional | Código de área de localización / rastreo. Admite valores positivos y negativos dentro del rango `[-9999.99 a 9999.99]` (`RN-SIT-140`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | [Dato Entregado] |
| **Enode B** | Texto libre | Opcional | Identificador de estación base LTE en formato libre (`RN-SIT-142`). Se prohíbe el envío de `"null"` si la celda es tecnología LTE (`RN-SIT-144`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | [Dato Entregado] |
| **Potencia** | Decimal numérico | Opcional | Potencia de transmisión expresada directamente en **dBm** (sin conversiones). Admite valores positivos y negativos en rango `[-999.99 a 999.99]` (`RN-SIT-141`). Dispara recálculo automático de PIRE (`RN-SIT-143`). Si viene en blanco, preserva original (`RN-SIT-103`). | [Dato Entregado] |

---

## 6. Catálogo de Reglas de Negocio Aplicables

### `RN-SIT-140`: Validación de Rango (LAC/TAC)
* El campo `LAC/TAC` admite valores numéricos enteros o decimales, tanto positivos como negativos.
* Su rango permitido es estrictamente `[-9999.99 a 9999.99]`. Valores fuera de este rango se rechazan con `MSG-SIT-ERR-101`.

### `RN-SIT-141`: Validación de Rango y Unidad de Medida (Potencia)
* El campo `Potencia` representa la potencia de transmisión expresada directamente en **dBm** (sin conversión automática de unidades).
* Admite valores decimales o enteros, positivos o negativos, en el rango `[-999.99 a 999.99] dBm`. Valores fuera de este rango se rechazan con `MSG-SIT-ERR-102`.

### `RN-SIT-142`: Formato Libre de Identificador (eNodeB)
* El campo `eNodeB` admite formato libre (alfanumérico o numérico) sin restricción rígida de número entero.

### `RN-SIT-143`: Recálculo de PIRE por Actualización de Potencia
* Al actualizarse el campo `Potencia`, el backend reevalúa automáticamente la ecuación de balance de enlace:
  $$\text{PIRE (dBm)} = \text{Nueva Potencia (dBm)} + \text{Ganancia de Antena (dBi)} - \text{Pérdida de Conector (dB)}$$
* Se actualiza síncronamente el valor de PIRE registrado en la celda y se asegura la consistencia de los parámetros electromagnéticos.

### `RN-SIT-144`: Prohibición de Vaciado en eNodeB para Tecnología LTE
* Si la celda destino pertenece a la tecnología LTE, el envío explícito del valor `"null"` para vaciar el campo `eNodeB` está prohibido y la fila se rechaza con `MSG-SIT-ERR-104`.

### `RN-SIT-107`: Validación de Existencia de Celda
* El código de celda ingresado debe existir de forma previa y activa en el inventario. Si no existe, se rechaza con `MSG-SIT-ERR-078`.

### `RN-SIT-103`: Regla de No Alteración por Campo Vacío
* Las columnas que se dejen en blanco en el archivo CSV no eliminan ni sobreescriben la información existente en la celda; el sistema conserva intacto el valor registrado previamente.

### `RN-SIT-105`: Omisión Segura de Filas Sin Cambios
* Si los valores informados en el archivo coinciden exactamente con los vigentes en la celda, el sistema no ejecuta transacciones ni recálculos redundantes.

---

## 7. Catálogo de Mensajes al Usuario

| Código de Mensaje | Tipo | Texto del Mensaje | Desencadenante Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | `Celda inexistente en el inventario de celdas.` | El código de celda informado no se encuentra en el inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-101`** | Error | `LAC/TAC: Valor fuera de rango permitido (-9999.99 a 9999.99): {valor}` | El valor de LAC/TAC supera los límites numéricos permitidos (`RN-SIT-140`). |
| **`MSG-SIT-ERR-102`** | Error | `Potencia: Valor fuera de rango permitido (-999.99 a 999.99): {valor}` | La potencia informada supera el rango técnico en dBm (`RN-SIT-141`). |
| **`MSG-SIT-ERR-103`** | Error | `Enode B: Se esperaba un valor numérico entero y se recibió: {valor}` | Formato no admitido en el identificador eNodeB. |
| **`MSG-SIT-ERR-104`** | Error | `Enode B: No se permite vaciar el identificador eNodeB para celdas de tecnología LTE.` | Intento de enviar `"null"` en eNodeB para celda LTE (`RN-SIT-144`). |
| **`MSG-SIT-SUC-011`** | Éxito | `Carga procesada exitosamente. Se actualizaron {total} registros.` | Confirmación de persistencia y recálculo de celdas válidas en el Paso 3. |

---

## 8. Casos de Uso Detallados y Escenarios Gherkin BDD

### Caso de Uso 1: Actualización completa y recálculo de PIRE
* **Actor:** Ingeniero de Radiofrecuencia.
* **Flujo Principal:** El usuario carga un CSV actualizando `LAC/TAC`, `eNodeB` y `Potencia` (43 dBm). El sistema valida rangos, actualiza la celda y recalcula el PIRE sumando la ganancia y restando pérdidas de conectores.

```gherkin
Escenario: Actualización exitosa y recálculo automático de PIRE
  Dado que el usuario accede a "Editar celdas: Lac Tac, eNodeB y potencia"
  Cuando sube un archivo CSV con la fila:
    | Celda           | Lac Tac | Enode B    | Potencia |
    | LIM-SJL-0015-L1 | 4501.00 | ENB_SJL_01 | 43.00    |
  Y la celda posee Ganancia de Antena = 17.5 dBi y Pérdida de Conector = 0.5 dB
  Y presiona "Validar"
  Entonces la fila es evaluada con estado "OK"
  Cuando el usuario presiona "Confirmar Carga"
  Entonces el sistema actualiza la celda en inventario
  Y calcula automáticamente el nuevo PIRE = 43.00 + 17.5 - 0.5 = 60.00 dBm (RN-SIT-143)
  Y despliega el mensaje MSG-SIT-SUC-011 con estado ACTUALIZADO
```

### Caso de Uso 2: Rechazo por LAC/TAC fuera de rango permitido
* **Actor:** Usuario de Operaciones.
* **Flujo Principal:** El usuario envía un valor de LAC/TAC que excede 9999.99 (ej. 15000.50). El sistema bloquea la fila y emite error.

```gherkin
Escenario: Rechazo de fila por valor de LAC/TAC fuera de rango
  Dado que el usuario procesa un lote de actualización
  Cuando la fila contiene:
    | Celda           | Lac Tac  | Enode B    | Potencia |
    | LIM-ATE-0020-L1 | 15000.50 | ENB_ATE_02 | 40.00    |
  Y presiona "Validar"
  Entonces el sistema detecta que 15000.50 supera el límite máximo de 9999.99 (RN-SIT-140)
  Y marca la fila con estado "ERROR"
  Y despliega el mensaje MSG-SIT-ERR-101: "LAC/TAC: Valor fuera de rango permitido (-9999.99 a 9999.99): 15000.50"
```

### Caso de Uso 3: Rechazo por Potencia fuera de rango en dBm
* **Actor:** Usuario de Operaciones.
* **Flujo Principal:** El usuario envía un valor de potencia de 1200.00 dBm. El sistema valida el rango y rechaza la fila.

```gherkin
Escenario: Rechazo de fila por potencia fuera de rango
  Dado que el usuario procesa un archivo CSV
  Cuando la fila contiene:
    | Celda           | Lac Tac | Enode B    | Potencia |
    | LIM-MFL-0008-L1 | 2100.00 | ENB_MFL_01 | 1200.00  |
  Y presiona "Validar"
  Entonces el sistema detecta que 1200.00 supera el rango [-999.99 a 999.99] dBm (RN-SIT-141)
  Y marca la fila con estado "ERROR"
  Y muestra MSG-SIT-ERR-102: "Potencia: Valor fuera de rango permitido (-999.99 a 999.99): 1200.00"
```

### Caso de Uso 4: Rechazo por intento de vaciar eNodeB en celda LTE
* **Actor:** Ingeniero de Acceso Móvil.
* **Flujo Principal:** El usuario coloca `"null"` en eNodeB para una celda de tecnología LTE. El sistema aplica la regla `RN-SIT-144` y bloquea la operación.

```gherkin
Escenario: Rechazo por intento de vaciado de eNodeB en celda LTE
  Dado que la celda "LIM-LIN-0012-L1" es de tecnología LTE
  Cuando el usuario sube una fila con:
    | Celda           | Lac Tac | Enode B | Potencia |
    | LIM-LIN-0012-L1 | 3200.00 | null    | 43.00    |
  Y presiona "Validar"
  Entonces el sistema identifica la violación de la regla RN-SIT-144
  Y marca la fila con estado "ERROR"
  Y muestra MSG-SIT-ERR-104: "Enode B: No se permite vaciar el identificador eNodeB para celdas de tecnología LTE."
```

---

## 9. Evidencias Visuales del Proceso

* **Paso 1 - Selección de Opción:**
  `assets/carga_masiva_cell_inventory_1.png` y `assets/carga_masiva_cell_inventory_2.png` muestran el menú de opciones del importador masivo con la opción *"Editar celdas: Lac Tac, eNodeB y potencia"*.
* **Paso 2 - Mapeo y Grilla de Validación:**
  `assets/carga_masiva_cell_inventory_4.png` ilustra los 4 selectores de columnas y la grilla de verificación con los estados `OK` y `ERROR`.
* **Paso 3 - Confirmación y Persistencia:**
  `assets/carga_masiva_cell_inventory_5.png` visualiza el resumen consolidado de filas actualizadas y notificación final.

---

## 10. Matriz de Trazabilidad Funcional

| Requerimiento Funcional | Regla de Negocio Asociada | Mensaje Oficial | Caso de Prueba / Escenario |
| :--- | :---: | :---: | :---: |
| Validación de existencia de celda en inventario | `RN-SIT-107` | `MSG-SIT-ERR-078` | Escenario 1 |
| Validación de rango numérico en LAC/TAC | `RN-SIT-140` | `MSG-SIT-ERR-101` | Escenario 2 |
| Validación de rango numérico y unidad en Potencia | `RN-SIT-141` | `MSG-SIT-ERR-102` | Escenario 3 |
| Formato libre de identificador eNodeB | `RN-SIT-142` | N/A (Permisivo) | Escenario 1 |
| Recálculo automático de PIRE en balance de enlace | `RN-SIT-143` | N/A (Cálculo) | Escenario 1 |
| Prohibición de vaciado de eNodeB en tecnología LTE | `RN-SIT-144` | `MSG-SIT-ERR-104` | Escenario 4 |
| Preservación de valores preexistentes ante campo vacío | `RN-SIT-103` | N/A (Preservación) | Escenario 1 |
| Omisión de transacciones redundantes sin cambios | `RN-SIT-105` | N/A (No-Op) | Escenario 1 |
