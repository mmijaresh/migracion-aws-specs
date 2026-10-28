---
id: HU-SIT-032
title: "Especificación Funcional: Carga Masiva: Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-145
  - RN-SIT-157
  - RN-SIT-158
  - RN-SIT-159
  - RN-SIT-160
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito y Justificación Operativa
La presente especificación funcional define el comportamiento de la opción *"Crear frecuencias"* dentro del importador masivo del módulo Cell Inventory. Esta funcionalidad permite registrar de manera estructurada y masiva mediante un archivo CSV los rangos de frecuencia operativa, aperturas de haz de radiación y ganancias nominales asociados a los modelos de antena homologados en la plataforma.

El maestro técnico resultante es fundamental para el funcionamiento automatizado de la ingeniería de radiofrecuencia, ya que alimenta los algoritmos que determinan la apertura de haz, ganancia de antena y balance de enlace (PIRE) en los procesos de creación y actualización de celdas en toda la red celular de Telefónica.

### 1.2 Declaración de Historia de Usuario
* **Como:** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Creación de Frecuencias".
* **Quiero:** Cargar un archivo CSV estructurado para dar de alta masivamente rangos de frecuencia operativa (inferior y superior), aperturas de haz (horizontal y vertical) y rangos de ganancia (mínima y máxima) asociados a modelos de antena existentes.
* **Para:** Poblar y mantener la base de conocimiento técnico y maestros de radiofrecuencia que utiliza el backend para calcular automáticamente la ganancia, apertura de haz y PIRE durante el alta y edición de celdas en toda la plataforma.

---

## 2. Actores y Matriz de Permisos RBAC

| Rol / Perfil Operativo | Nivel de Acceso | Operaciones Permitidas |
| :--- | :---: | :--- |
| **Ingeniero de RF / Planificador de Frecuencias** | Creación / Edición | Carga masiva de frecuencias, mapeo dinámico, validación de consistencias lógicas y confirmación de importación. |
| **Administrador de Inventario / Catálogos** | Creación / Consulta | Alta masiva de especificaciones de antena, descarga de plantillas base y consulta de catálogos. |
| **Operador de Mantenimiento / Soporte Técnico** | Solo Consulta | Consulta de registros creados en el maestro técnico sin privilegios para ejecutar la carga masiva. |
| **Usuario sin Permiso "Creación de Frecuencias"** | Bloqueado | La opción "Crear frecuencias" no se lista en la interfaz del importador masivo. |

---

## 3. Flujo Funcional del Proceso (Wizard de 3 Pasos)

El proceso se ejecuta a través del asistente estándar de 3 pasos:

### 3.1 Paso 1: Carga de Archivo y Selección de Operación
1. El usuario accede al módulo **Cell Inventory > Importador Masivo**.
2. En el menú desplegable de operaciones selecciona: **"Crear frecuencias"**.
   - *Control de Acceso:* Si el usuario carece del permiso "Creación de Frecuencias", esta opción no se muestra en el menú desplegable (`RN-SIT-157`).
3. El sistema habilita la descarga de la **"Plantilla Base"**, la cual contiene las 7 columnas técnicas requeridas: `Modelo Antena`, `Frecuencia Inferior`, `Frecuencia Superior`, `Ancho Haz Vertical`, `Ancho Haz Horizontal`, `Ganancia Mínima` y `Ganancia Máxima`.
4. El usuario puede acceder al modal de **"Catálogos"** para descargar el catálogo maestro de **Modelo Antena**.
5. El usuario selecciona o arrastra el archivo CSV delimitado por comas y presiona **"Continuar"**.

### 3.2 Paso 2: Verificación, Mapeo y Pre-validación
1. La interfaz despliega la grilla de mapeo dinámico con 7 selectores para confirmar la correlación de columnas del archivo.
2. Al presionar **"Validar"**, el sistema evalúa cada registro del lote aplicando las reglas de negocio:
   - Existencia del modelo de antena en el catálogo maestro (`RN-SIT-145`).
   - Comprobación de que todos los valores numéricos se ubiquen en el rango `[-9999.99 a 9999.99]`, admitiendo magnitudes negativas (`RN-SIT-158`, `RN-SIT-159`).
   - Consistencia lógica: `Frecuencia Inferior < Frecuencia Superior` (`RN-SIT-158`).
   - Consistencia lógica: `Ganancia Mínima <= Ganancia Máxima` si se informa ganancia mínima (`RN-SIT-159`).
   - Tolerancia a solapamiento (*overlapping*) y registros idénticos para un mismo modelo sin bloqueos de unicidad (`RN-SIT-158`, `RN-SIT-160`).
3. La interfaz presenta la tabla de resultados con estados:
   - **`OK`**: Registro conforme listo para ser incorporado al maestro.
   - **`ERROR`**: Registro observado (modelo no catalogado, campos vacíos o inconsistencias de rango).
4. El usuario puede exportar los resultados a un archivo Excel para auditoría o corrección.

### 3.3 Paso 3: Confirmación e Importación Definitiva
1. El usuario pulsa el botón **"Confirmar e importar"**.
2. El sistema persiste en el maestro técnico de radiofrecuencia exclusivamente las filas en estado `OK` (`RN-SIT-160`).
3. Se despliega la grilla final con el estado `CREADO` para los registros persistidos y `ERROR` para los omitidos, y se emite la notificación flotante (Toast) de éxito con el conteo consolidado.

### 3.4 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    id_start(["🟢 Inicio"]) --> Step1["Paso 1: Carga de Archivo CSV"]
    Step1 --> OptSelect["Seleccionar Opción: Crear frecuencias"]
    OptSelect --> RBACCheck{"¿Usuario posee permiso Creación de Frecuencias? (RN-SIT-157)"}
    
    RBACCheck -- No --> ErrRBAC["Bloquear opción en UI (MSG-SIT-ERR-110)"]
    RBACCheck -- Sí --> TemplateDL["Descargar Plantilla Base (7 Columnas Técnicas)"]
    
    TemplateDL --> UploadFile["Adjuntar Archivo CSV delimitado por comas"]
    UploadFile --> Step2["Paso 2: Validación y Mapeo Dinámico"]
    
    Step2 --> MapCols["Mapear 7 selectores técnicos"]
    MapCols --> CheckAnt{"¿Modelo Antena existe en catálogo maestro? (RN-SIT-145)"}
    
    CheckAnt -- No --> ErrAnt["Marcar ERROR: MSG-SIT-ERR-070"]
    CheckAnt -- Sí --> CheckRangeNum{"¿Valores numéricos dentro de [-9999.99 a 9999.99]? (RN-SIT-158)"}
    
    CheckRangeNum -- No --> ErrNum["Marcar ERROR: MSG-SIT-ERR-113"]
    CheckRangeNum -- Sí --> CheckFrec{"¿Frecuencia Inferior < Frecuencia Superior? (RN-SIT-158)"}
    
    CheckFrec -- No --> ErrFrec["Marcar ERROR: MSG-SIT-ERR-112"]
    CheckFrec -- Sí --> CheckGan{"¿Ganancia Mínima <= Ganancia Máxima? (RN-SIT-159)"}
    
    CheckGan -- No --> ErrGan["Marcar ERROR: MSG-SIT-ERR-112"]
    CheckGan -- Sí --> AllowOverlap["Admitir solapamiento y duplicidad técnica (RN-SIT-158, RN-SIT-160)"]
    AllowOverlap --> RowOK["Marcar fila OK"]
    
    RowOK --> Step3["Paso 3: Confirmación e Importación Definitiva"]
    ErrAnt --> Step3Summary["Resumen de Validación (Exportable a Excel)"]
    ErrNum --> Step3Summary
    ErrFrec --> Step3Summary
    ErrGan --> Step3Summary
    
    Step3 --> PersistDB["Persistencia en Maestro de Radiofrecuencia"]
    PersistDB --> FeedCalc["Alimentar motor de cálculo de PIRE y azimut (RN-SIT-160)"]
    FeedCalc --> id_end(["🔴 Fin: Grilla final CREADO + Toast MSG-SIT-SUC-011"])
```

---

## 4. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Control | Obligatoriedad | Comportamiento Funcional y Validaciones | Estado / Trazabilidad |
| :--- | :--- | :---: | :--- | :--- |
| **Modelo Antena** | Selector / Catálogo | **MANDATORIO (Sí)** | Modelo homologado de antena. Debe existir en el catálogo maestro (`RN-SIT-145`, `MSG-SIT-ERR-070`). Tolera múltiples rangos idénticos o solapados (`RN-SIT-158`, `RN-SIT-160`). | ✅ [Dato Entregado] |
| **Frecuencia Inferior** | Decimal numérico | **MANDATORIO (Sí)** | Límite inferior en MHz. Admite magnitudes negativas en el rango `[-9999.99 a 9999.99]`. Debe ser estrictamente menor a Frecuencia Superior (`RN-SIT-158`, `MSG-SIT-ERR-112`). | ✅ [Dato Entregado] |
| **Frecuencia Superior** | Decimal numérico | **MANDATORIO (Sí)** | Límite superior en MHz. Admite magnitudes negativas en el rango `[-9999.99 a 9999.99]`. Debe ser estrictamente mayor a Frecuencia Inferior (`RN-SIT-158`). | ✅ [Dato Entregado] |
| **Ancho Haz Vertical** | Decimal numérico | **MANDATORIO (Sí)** | Apertura vertical del lóbulo en grados. Admite magnitudes negativas en el rango `[-9999.99 a 9999.99]`. | ✅ [Dato Entregado] |
| **Ancho Haz Horizontal** | Decimal numérico | **MANDATORIO (Sí)** | Apertura horizontal del lóbulo en grados. Admite magnitudes negativas en el rango `[-9999.99 a 9999.99]`. | ✅ [Dato Entregado] |
| **Ganancia Mínima** | Decimal numérico | Opcional | Ganancia mínima en dBi. Admite magnitudes negativas en `[-9999.99 a 9999.99]`. Si se informa, debe ser menor o igual a Ganancia Máxima (`RN-SIT-159`, `MSG-SIT-ERR-112`). | ✅ [Dato Entregado] |
| **Ganancia Máxima** | Decimal numérico | **MANDATORIO (Sí)** | Ganancia máxima en dBi. Admite magnitudes negativas en `[-9999.99 a 9999.99]`. | ✅ [Dato Entregado] |

---

## 5. Reglas de Negocio Detalladas

### `RN-SIT-157`: Control de Permisos (Creación de Frecuencias)
* **Descripción:** La operación de alta masiva de frecuencias exige que el usuario posea el permiso explícito de "Creación de Frecuencias" en su perfil RBAC. De no contar con él, la opción se oculta en la interfaz y la petición es bloqueada por el sistema.

### `RN-SIT-145`: Validación Estricta de Catálogo de Modelos de Antena
* **Descripción:** Todo modelo de antena informado debe coincidir activamente con un registro existente en el catálogo maestro de modelos de antena. Si el modelo no se localiza, la fila es rechazada con `MSG-SIT-ERR-070`.

### `RN-SIT-158`: Consistencia Lógica de Frecuencias (Inf < Sup) y Rango Numérico
* **Descripción:** 
  1. Se valida que la `Frecuencia Inferior` sea estrictamente menor a la `Frecuencia Superior`.
  2. Todos los campos numéricos admiten valores negativos y decimales dentro del rango `[-9999.99 a 9999.99]`.
  3. El sistema tolera el solapamiento (*overlapping*) y el registro de datos idénticos de frecuencia para un mismo modelo de antena sin emitir alertas ni bloqueos.

### `RN-SIT-159`: Consistencia Lógica de Ganancias (Min <= Max)
* **Descripción:** Si se ingresa el valor opcional de `Ganancia Mínima`, el sistema valida que este sea menor o igual al valor de `Ganancia Máxima`. Admite valores numéricos negativos y decimales en el rango `[-9999.99 a 9999.99]`.

### `RN-SIT-160`: Impacto en Motor de Cálculos (Maestro Técnico)
* **Descripción:** Los rangos registrados alimentan el maestro técnico de radiofrecuencia, permitiendo al sistema derivar automáticamente el ancho de haz, ganancia nominal y calcular la PIRE durante el alta y edición de celdas según su modelo de antena y banda operativa.

---

## 6. Catálogo de Mensajería y Feedback al Usuario

| Código Mensaje | Nivel / Tipo | Texto Oficial / Plantilla | Condición Disparadora |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-070`** | Error | *"El modelo de antena '{modelo_antena}' no existe en el catálogo maestro."* | Modelo de antena no encontrado en catálogo maestro (`RN-SIT-145`). |
| **`MSG-SIT-ERR-111`** | Error | *"El campo '{campo}' es obligatorio y no puede quedar vacío."* | Campo mandatorio sin valor en el CSV. |
| **`MSG-SIT-ERR-112`** | Error | *"Inconsistencia lógica de rango: El valor inferior ({val_inf}) debe ser menor que el valor superior ({val_sup})."* | `Frecuencia Inferior >= Superior` o `Ganancia Mínima > Máxima` (`RN-SIT-158`, `RN-SIT-159`). |
| **`MSG-SIT-ERR-113`** | Error | *"Valor numérico fuera del rango técnico permitido [-9999.99 a 9999.99]."* | Magnitud fuera del límite técnico (`RN-SIT-158`). |
| **`MSG-SIT-SUC-011`** | Éxito | *"Carga procesada exitosamente. Se crearon {n} rangos de frecuencia de {total} evaluados."* | Conclusión satisfactoria de la creación masiva en el Paso 3. |

---

## 7. Escenarios de Aceptación (BDD Gherkin)

```gherkin
Característica: Carga Masiva - Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena
  Como Usuario de Ingeniería de Radiofrecuencia
  Quiero cargar un archivo CSV con especificaciones de frecuencia y ganancia por antena
  Para mantener el maestro técnico que calcula automáticamente la ganancia y PIRE en celdas

  Escenario: Registro exitoso de rangos de frecuencia para antena homologada
    Dado que el usuario posee el permiso de "Creación de Frecuencias"
    Y accede al importador masivo con la opción "Crear frecuencias"
    Cuando sube un archivo CSV con el modelo "APXVLL19P-C", Frecuencia Inferior "1710.00" y Frecuencia Superior "2170.00"
    Y Anchos de Haz "6.50" (Vertical) y "65.00" (Horizontal), con Ganancias "17.20" (Mínima) y "18.50" (Máxima)
    Y ejecuta la acción "Validar" en el Paso 2
    Entonces el sistema confirma que el modelo de antena existe en el catálogo maestro
    Y comprueba que la Frecuencia Inferior es menor a la Superior
    Y marca la fila con estado "OK"
    Y al confirmar en el Paso 3, persiste el rango en el maestro y emite el mensaje MSG-SIT-SUC-011

  Escenario: Rechazo de fila por modelo de antena no encontrado en catálogo
    Dado que el usuario procesa un archivo CSV en el Paso 2 de verificación
    Cuando una fila indica el modelo "ANT-NO-EXISTE-XYZ"
    Entonces el sistema constata que el modelo no figura en el catálogo maestro
    Y marca la fila con estado "ERROR" y código MSG-SIT-ERR-070

  Escenario: Rechazo de fila por inconsistencia en límites de frecuencia
    Dado que el usuario valida un lote en el Paso 2
    Cuando una fila registra Frecuencia Inferior "2600.00" y Frecuencia Superior "2500.00"
    Entonces el sistema detecta que el límite inferior supera al superior
    Y marca la fila con estado "ERROR" y mensaje MSG-SIT-ERR-112

  Escenario: Aceptación de parámetros técnicos con magnitudes numéricas negativas
    Dado que ciertos parámetros técnicos operan con magnitudes negativas
    Cuando el archivo CSV incluye Frecuencia Inferior "-100.00" y Superior "50.00" dentro de [-9999.99 a 9999.99]
    Entonces el sistema clasifica la fila con estado "OK" sin restringir a valores positivos

  Escenario: Admisión de rangos solapados y registros idénticos para una misma antena
    Dado que un modelo de antena ya tiene registrado el rango "1710.00 a 2170.00"
    Cuando se ingresa un nuevo registro con exactamente los mismos valores o con solapamiento
    Entonces el sistema admite la fila con estado "OK" sin emitir bloqueos por duplicidad
```

---

## 8. Evidencias Visuales y Maquetas de Interfaz

### 8.1 Selección de la Opción en Menú del Importador Masivo
El usuario inicia el asistente seleccionando la opción técnica de frecuencias:

![Paso 1: Selección de opción Crear frecuencias](assets/carga_masiva_cell_inventory_2.png)

### 8.2 Descarga de Plantilla Base y Acceso a Catálogos
El sistema facilita la descarga de la plantilla CSV y la consulta del catálogo de modelos de antena:

![Acceso a Plantilla Base y Catálogos](assets/carga_masiva_cell_inventory_3.png)

### 8.3 Mapeo y Verificación Previa (Paso 2)
Grilla interactiva que expone las 7 columnas del archivo CSV y valida su consistencia:

![Paso 2: Mapeo y Verificación Previa](assets/carga_masiva_cell_inventory_4.png)

### 8.4 Confirmación e Importación Definitiva (Paso 3)
Resumen consolidado tras la persistencia en el maestro técnico, con estado `CREADO`:

![Paso 3: Confirmación Final y Notificación](assets/carga_masiva_cell_inventory_5.png)

---

## 9. Casos de Prueba Funcionales

| ID Caso | Tipo | Condición de Entrada | Resultado Esperado | Regla Validada |
| :---: | :---: | :--- | :--- | :---: |
| **TC-SIT-32-01** | Positivo | Modelo homologado + Frec Inf < Sup + Gan Min <= Max. | Fila `OK`, persistencia exitosa y mensaje `MSG-SIT-SUC-011`. | `RN-SIT-145`, `RN-SIT-158` |
| **TC-SIT-32-02** | Negativo | Modelo no catalogado (`ANT-DESCONOCIDA`). | Fila `ERROR`, rechazo con `MSG-SIT-ERR-070`. | `RN-SIT-145` |
| **TC-SIT-32-03** | Negativo | Frecuencia Inferior >= Frecuencia Superior. | Fila `ERROR`, rechazo lógico con `MSG-SIT-ERR-112`. | `RN-SIT-158` |
| **TC-SIT-32-04** | Negativo | Ganancia Mínima > Ganancia Máxima. | Fila `ERROR`, rechazo lógico con `MSG-SIT-ERR-112`. | `RN-SIT-159` |
| **TC-SIT-32-05** | Negativo | Valor numérico fuera de rango (`12500.00`). | Fila `ERROR`, rechazo con `MSG-SIT-ERR-113`. | `RN-SIT-158` |
| **TC-SIT-32-06** | Positivo | Magnitudes negativas dentro de `[-9999.99 a 9999.99]`. | Fila `OK`, persistencia permitida. | `RN-SIT-158`, `RN-SIT-159` |
| **TC-SIT-32-07** | Positivo | Rangos solapados o duplicados para un mismo modelo. | Fila `OK`, persistencia sin restricciones de unicidad. | `RN-SIT-158`, `RN-SIT-160` |

---

## 10. Trazabilidad y Control de Cambios

### 10.1 Dependencias
- **Historia Base:** `HU-SIT-014` (Motor Transaccional y Wizard de Importación Masiva de Celdas).
- **Módulo Superior:** Cell Inventory / Catálogos Maestros de Radiofrecuencia.
- **Módulos Consumidores:** Cálculo automático de PIRE, aperturas de haz y ganancia en celdas (`RN-SIT-101`, `RN-SIT-143`, `RN-SIT-160`).

### 10.2 Bitácora de Versiones

| Versión | Fecha | Autor | Alcance y Cambios Principales |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-10-28 | IA Antigravity | Elaboración funcional completa basada en `HU-SIT-032-input.md`. Incorpora tolerancia a solapamiento (`RN-SIT-158`, `RN-SIT-160`), magnitudes negativas, consistencias lógicas y evidencias visuales. Estado: `Generated`. |
