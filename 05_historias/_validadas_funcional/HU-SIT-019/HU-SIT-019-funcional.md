---
id: HU-SIT-019
title: "Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-019 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-019
* **Título:** Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas
* **Épica:** Operaciones Masivas y Actualización en Lote de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación y Control de Acceso RBAC)
* **Historias Prerrequisito:** HU-SIT-014 (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-22

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-22 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional basada en el borrador auditado, definiciones consolidadas (tolerancias técnicas As-Is de tilts/altura hasta 999.99, azimut e identificadores lógicos hasta 999999999 sin restricción de 360°, consistencia tecnológica condicional y aislamiento sin recálculo de PIRE) y catálogo de reglas de negocio oficial. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Durante el ciclo operativo de una red celular, las estaciones base experimentan constantes ajustes derivados de campañas de optimización de cobertura (RF tuning), auditorías físicas en torre o correcciones mecánicas tras contingencias climatológicas. Estas intervenciones requieren actualizar masivamente parámetros físicos (tilts mecánicos, tilts eléctricos, altura de centro de radiación y azimut) e identificadores lógicos de red (EUTRAN y Cell ID / CI-SAC).

En la operativa previa existían riesgos de integridad y sobrecarga de procesamiento:
1. **Riesgo de Modificación Colateral de Parámetros RF:** Utilizar la matriz general de 26 columnas ponía en riesgo la consistencia de frecuencias, potencias o modelos de antena al manipular hojas de cálculo masivas.
2. **Incertidumbre en Tolerancias y Rangos:** No se encontraban formalmente documentados los límites numéricos reales aplicados por el sistema, existiendo dudas sobre si el azimut debía acotarse a 360° o si los tilts debían restringirse a rangos estrechos de radiofrecuencia (ej. [-15° a +15°]).
3. **Cómputo Innecesario:** Actualizar parámetros físicos no altera la potencia del transmisor ni la ganancia teórica de la antena, por lo que detonar recálculos electromagnéticos colaterales constituía un desperdicio de recursos del servidor.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la **Opción 5: "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth"** dentro del Asistente de Carga Masiva (`HU-SIT-014`):
1. **Plantilla Especializada de 7 Columnas:** Proporcionar una estructura focalizada conteniendo exclusivamente `Celda`, `Eutran`, `Cell ID / CI-SAC`, `Tilt Mecánico`, `Tilt Eléctrico`, `Altura Antena` y `Azimuth`.
2. **Tolerancias Técnicas y Límites Máximos As-Is (`RN-SIT-231`):**
   - Tilts mecánicos/eléctricos y altura de antena: validan exclusivamente que sean números válidos y no superen `999.99` (sin rangos teóricos acotados).
   - EUTRAN, Cell ID / CI-SAC y Azimuth: validan enteros positivos hasta `999999999` (sin restricción geográfica convencional de 0° a 360° para azimut).
3. **Aislamiento Funcional e Independencia de Cálculos RF (`RN-SIT-118`):** Garantizar contractualmente que no se detonen recálculos de PIRE, haz ni ganancia, ya que estos parámetros no dependen de los tilts ni identificadores lógicos.
4. **Validación Condicionada por Tecnología (`RN-SIT-117`):**
   - Celdas `LTE`: el campo `EUTRAN` no puede dejarse vacío ni nulo.
   - Celdas `GSM` y `UMTS`: el campo `Cell ID / CI-SAC` es requerido y no puede anularse.
5. **Preservación ante Blancos y Omisión Sin Cambios (`RN-SIT-103`, `RN-SIT-105`):** Columnas recibidas en blanco en el CSV retienen intacto el valor registrado previamente en BD, y filas idénticas se omiten de la persistencia transaccional.

### 2.3 Valor de Negocio y Beneficios
* **Focalización Operativa:** Los ingenieros de optimización ejecutan campañas de retilt y reorientación de paneles en segundos sin interactuar con parámetros ajenos a su especialidad.
* **Seguridad de Inventario:** Cero riesgo de desconfigurar frecuencias o sectores durante auditorías de infraestructura física.
* **Consistencia de Datos:** Límites numéricos claros que previenen ingresos accidentales de números astronómicos o valores incompatibles.

---

## 3. Casos de Uso y Actores de Negocio

### 3.1 Actores Involucrados
* **Ingeniero de Optimización RF / Auditor de Campo (Usuario Operativo):** Responsable de preparar y cargar el archivo CSV con las mediciones físicas y parámetros de celda. Cuenta con el permiso `Editar celdas`.
* **Motor Backend Transaccional (`ms-cell-inventory`):** Microservicio encargado de validar tipos numéricos, verificar límites técnicos y persistir coordinadamente en las tablas `celdas` y `antenas_celda`.
* **Broker de Eventos (`Apache Kafka MSK`):** Notifica a los sistemas de inventario y monitoreo la actualización física de las celdas.

### 3.2 Diagrama de Flujo del Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Wizard de Carga Masiva"]) --> SelOpcion["Selecciona: 'Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth'"]
    SelOpcion --> Descarga["Descarga Plantilla Base de 7 Columnas"]
    Descarga --> CargaCSV["Sube archivo CSV diligenciado"]
    CargaCSV --> Paso2["Paso 2: Mapeo y Verificación"]
    Paso2 --> ValidaCelda{"¿Celda existe en inventario?"}
    ValidaCelda -- No --> ErrorCelda["Marca fila con ERROR: 'MSG-SIT-ERR-078'"]
    ValidaCelda -- Sí --> ValidaTipos{"¿Formatos numéricos conformes?"}
    ValidaTipos -- No --> ErrorTipo["Marca fila con ERROR: 'MSG-SIT-ERR-084' / 'MSG-SIT-ERR-085'"]
    ValidaTipos -- Sí --> ValidaLimites{"¿Tilts/Altura <= 999.99 y Eutran/CellID/Azimuth <= 999999999?"}
    ValidaLimites -- No --> ErrorLimite["Marca fila con ERROR: 'Valor fuera de rango permitido'"]
    ValidaLimites -- Sí --> ValidaTecno{"¿Eutran no nulo en LTE y Cell ID no nulo en GSM/UMTS?"}
    ValidaTecno -- No --> ErrorTecno["Marca fila con ERROR: 'MSG-SIT-ERR-086'"]
    ValidaTecno -- Sí --> RevisaCambios{"¿Valores difieren del estado actual?"}
    RevisaCambios -- No --> FilaSinCambios["Marca fila como SIN_CAMBIOS"]
    RevisaCambios -- Sí --> FilaOK["Marca fila como OK (Aislamiento de RF sin recálculo de PIRE)"]
    ErrorCelda --> GrillaPrev["Muestra Grilla de Resultados (OK / ERROR / SIN_CAMBIOS)"]
    ErrorTipo --> GrillaPrev
    ErrorLimite --> GrillaPrev
    ErrorTecno --> GrillaPrev
    FilaSinCambios --> GrillaPrev
    FilaOK --> GrillaPrev
    GrillaPrev --> Confirmar{"¿Usuario pulsa 'Confirmar e importar'?"}
    Confirmar -- Sí --> Persistencia["Paso 3: UPDATE atómico coordinado en tabla celdas y antenas_celda"]
    Persistencia --> Auditoria["Registra origen = 'carga masiva' y auditoría desacoplada"]
    Auditoria --> Fin(["🔴 Fin: Grilla con registros ACTUALIZADOS y Toast MSG-SIT-SUC-011"])
```

---

## 4. Especificación del Flujo Operativo y Matriz de Datos

### 4.1 Flujo Paso a Paso en el Asistente

1. **Paso 1: Importar Archivo**
   - El usuario selecciona la opción **"Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth"**.
   - Descarga la **"Plantilla Base"** conteniendo los encabezados: `Celda`, `Eutran`, `Cell ID`, `Tilt Mecánico`, `Tilt Eléctrico`, `Altura Antena`, `Azimuth`.
   - Adjunta el archivo CSV completado y presiona "Continuar".

2. **Paso 2: Verificar y Validar (Mapeo)**
   - La interfaz despliega los 7 selectores dinámicos para mapear las columnas.
   - Al presionar "Validar", el motor ejecuta:
     * Verifica la existencia de `Celda` en base de datos (`RN-SIT-107`).
     * Valida tipos numéricos: enteros para `Eutran`, `Cell ID` y `Azimuth`; enteros o decimales con punto para `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena` (`RN-SIT-116`).
     * Valida límites máximos: ningún tilt ni altura debe superar `999.99`; ningún identificador ni azimut debe superar `999999999` (`RN-SIT-115`, `RN-SIT-231`).
     * Valida obligatoriedad técnica: si es celda `LTE`, comprueba que `Eutran` no quede nulo (`RN-SIT-117`). Si es `GSM` o `UMTS`, comprueba que `Cell ID` no quede nulo.
     * Si alguna columna viene en blanco, preserva el valor preexistente en BD (`RN-SIT-103`).
     * Si los valores resultantes coinciden con los de BD, cataloga la fila como `SIN_CAMBIOS` (`RN-SIT-105`).
   - La grilla visualiza los estados mediante badges:
     * `OK`: Fila válida lista para persistir.
     * `ERROR`: Fila rechazada con el detalle en la columna respectiva.
     * `SIN_CAMBIOS`: Fila idéntica al estado actual.
   - El botón **"Confirmar e importar"** se habilita si existe al menos una fila `OK` (`RN-SIT-095`).

3. **Paso 3: Confirmar e Importar**
   - Al pulsar "Confirmar e importar", el backend persiste atómicamente las filas `OK`.
   - Actualiza `eutran` y `ci_sac` en la tabla `celdas`, y actualiza `tilt_mecanico`, `tilt_electrico`, `altura_antena` y `azimuth` en `antenas_celda` (`RN-SIT-118`).
   - Graba el metadato inmutable `origen = "carga masiva"` (`RN-SIT-099`).
   - La grilla final presenta los registros persistidos con badge `ACTUALIZADO`.
   - Emite el toast corporativo `MSG-SIT-SUC-011` y habilita la descarga del reporte de errores si existieron filas observadas.

---

### 4.2 Matriz de Datos de Entrada (Plantilla Ligera de 7 Columnas)

| Columna | Tipo de Dato / Control | Obligatoriedad | Reglas de Validación y Tolerancias |
| :--- | :--- | :---: | :--- |
| **Celda / Código Celda** | Alfanumérico | **MANDATORIO (Sí)** | Identificador principal en formato `C00000000X`. Debe existir en el catálogo `celdas`. Si está vacío o no existe, la fila es rechazada (`RN-SIT-107`). |
| **EUTRAN** | Entero numérico | Opcional (Mandatorio en LTE) | Entero positivo hasta `999999999` (`RN-SIT-115`, `RN-SIT-231`). En celdas LTE no puede quedar nulo (`RN-SIT-117`). Si viene en blanco, preserva dato anterior (`RN-SIT-103`). |
| **Cell ID / CI-SAC** | Entero numérico | Opcional (Mandatorio en GSM/UMTS) | Entero positivo hasta `999999999` (`RN-SIT-115`, `RN-SIT-231`). Requerido en GSM/UMTS (`RN-SIT-117`). Si viene en blanco, preserva dato anterior (`RN-SIT-103`). |
| **Tilt Mecánico** | Decimal numérico | Opcional | Decimal con punto hasta `999.99` (`RN-SIT-115`, `RN-SIT-231`). Sin límites acotados de RF. Si está en blanco, preserva dato anterior (`RN-SIT-103`). |
| **Tilt Eléctrico** | Decimal numérico | Opcional | Decimal con punto hasta `999.99` (`RN-SIT-115`, `RN-SIT-231`). Sin límites acotados de RF. Si está en blanco, preserva dato anterior (`RN-SIT-103`). |
| **Altura Antena** | Decimal numérico | Opcional | Decimal con punto hasta `999.99` metros (`RN-SIT-115`, `RN-SIT-231`). Si está en blanco, preserva dato anterior (`RN-SIT-103`). |
| **Azimuth** | Entero numérico | Opcional | Entero positivo hasta `999999999` (`RN-SIT-115`, `RN-SIT-231`). No se restringe a 360°. Si está en blanco, preserva dato anterior (`RN-SIT-103`). |

---

### 4.3 Matriz de Casuísticas de Validación y Tratamiento

| Parámetro CSV | Valor en CSV | Valor en BD | Regla Evaluada | Acción del Sistema | Estado Fila |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Tilt Mecánico** | `2.50` | `1.00` | Rango válido $\le 999.99$ | Actualización conforme | `OK` |
| **Tilt Mecánico** | `1200.00` | `1.00` | Límite superado ($> 999.99$) | Rechazo por valor fuera de rango (`RN-SIT-231`) | `ERROR` |
| **Tilt Eléctrico** | `45.00` | `2.00` | Rango válido $\le 999.99$ | Acepta valor sin restricción acotada [-15°, +15°] | `OK` |
| **Altura Antena** | *(En blanco)* | `35.00` | Regla campo vacío (`RN-SIT-103`) | Preserva valor original de BD (35.00) | `SIN_CAMBIOS` |
| **Azimuth** | `720` | `180` | Límite entero $\le 999999999$ | Acepta valor sin restricción de 360° (`RN-SIT-231`) | `OK` |
| **Azimuth** | `1000000000` | `180` | Límite superado ($> 999999999$) | Rechazo por valor fuera de rango (`RN-SIT-231`) | `ERROR` |
| **EUTRAN** | *(En blanco)* | `12345` | Celda LTE con EUTRAN vacío | Rechazo por obligatoriedad en LTE (`RN-SIT-117`) | `ERROR` |
| **Cell ID** | `ABC` | `10` | Validación de entero (`RN-SIT-116`) | Rechazo por tipo no numérico (`MSG-SIT-ERR-084`) | `ERROR` |

---

## 5. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-115` [Reglas de Rango Estricto para Parámetros Físicos y Lógicos]:** Los parámetros informados deben cumplir con los rangos numéricos admitidos: tilts y altura no superan `999.99`; EUTRAN, Cell ID y Azimuth no superan `999999999`.
* **`RN-SIT-116` [Validación de Tipos Numéricos en Parámetros Físicos]:** Exige enteros para `EUTRAN`, `Cell ID` y `Azimuth`; y números decimales con punto para `Tilt Mecánico`, `Tilt Eléctrico` y `Altura Antena`.
* **`RN-SIT-117` [Consistencia de Vaciado Condicionado por Tecnología]:** Para celdas LTE el campo EUTRAN es mandatorio. Para celdas GSM y UMTS el campo Cell ID es requerido. Campos en blanco preservan el dato original.
* **`RN-SIT-118` [Independencia de Cálculos RF en Edición Física]:** La modificación física no altera balances de potencia, ganancia ni dispara recálculos automáticos de PIRE, ancho de haz ni ganancia.
* **`RN-SIT-107` [Validación de Existencia de Celda]:** La celda informada debe existir en la base de datos (`MSG-SIT-ERR-078`).
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:** Columnas recibidas en blanco en el CSV retienen intacto el valor registrado previamente en BD.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:** Filas que no presenten modificaciones frente a los valores vigentes se marcan como `SIN_CAMBIOS` y se descartan de la escritura transaccional.
* **`RN-SIT-231` [Tolerancias Técnicas y Límites Máximos As-Is]:**
  - No aplican límites acotados sugeridos de RF (como [-15° a +15°] para tilts); valida que no superen `999.99`.
  - Para `Azimuth`, no se impone la restricción de 0° a 360°; valida cualquier número entero hasta `999999999`.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:** Errores individuales en ciertas filas no interrumpen la ejecución de las filas válidas (`OK`).
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:** Se marca la celda con `origen = "carga masiva"` y se audita el usuario ejecutor.

---

## 6. Catálogo de Mensajería del Sistema y Feedback Visual

### 6.1 Badges de Estado en Grilla
* `OK`: Fila válida que presenta cambios conformes para persistir.
* `ERROR`: Fila rechazada por formato no numérico, límite excedido o existencia.
* `SIN_CAMBIOS`: Fila válida que no introduce ninguna alteración frente a la BD.
* `ACTUALIZADO`: Fila persistida exitosamente tras pulsar "Confirmar e importar".

### 6.2 Mensajes de Interfaz y Notificaciones (Toast)
* **`MSG-SIT-SUC-011`:** `"Archivo procesado con éxito."` (Toast flotante emitido al finalizar el Paso 3).
* **`MSG-SIT-ERR-078`:** `"Celda no existe en el sistema."` (Detalle de error cuando el código de celda no se encuentra en inventario).
* **`MSG-SIT-ERR-084`:** `"Valor inválido: EUTRAN / Cell ID / Azimuth debe ser un número entero."`
* **`MSG-SIT-ERR-085`:** `"Valor inválido: Tilts y Altura deben ser números decimales válidos."`
* **`MSG-SIT-ERR-086`:** `"EUTRAN es mandatorio para celdas con tecnología LTE y no puede ser nulo."`
* **`MSG-SIT-ERR-087`:** `"Valor fuera de rango permitido: máximo 999.99 para tilts/altura o 999999999 para identificadores/azimut."`

---

## 7. Criterios de Aceptación Funcionales (BDD / Gherkin)

```gherkin
Feature: Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas

  Background:
    Given el usuario se encuentra autenticado en Sites Inventory con permiso "Editar celdas"
    And se posiciona en el módulo "Cell Inventory > Importador Masivo"
    And selecciona la opción "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth"

  @smoke @happy_path
  Scenario: Actualización masiva exitosa de parámetros físicos y de radio
    Given el usuario descarga la plantilla base de 7 columnas
    When completa el archivo con la celda "C000193382", "Tilt Mecánico = 2.5", "Tilt Eléctrico = 4.0", "Altura = 32.5", "Azimuth = 180", "EUTRAN = 1234567" y "Cell ID = 12"
    And sube el archivo CSV y avanza a la verificación del Paso 2
    Then la grilla muestra la fila en estado "OK"
    When el usuario pulsa "Confirmar e importar" en el Paso 3
    Then el backend actualiza en celdas el EUTRAN y Cell ID, y en antenas_celda los tilts, altura y azimut
    And los parámetros de radiofrecuencia (PIRE, Ganancia) permanecen intactos sin recálculos
    And la fila se despliega con el badge "ACTUALIZADO"
    And se emite el toast de confirmación "MSG-SIT-SUC-011: Archivo procesado con éxito."

  @happy_path @tolerancia_azimuth
  Scenario: Permisividad de Azimuth superior a 360 grados según regla As-Is
    When el usuario carga en el archivo para la celda "C000193383" el valor "Azimuth = 720"
    And valida el archivo en el Paso 2
    Then el sistema aprueba la fila con badge "OK" bajo la regla RN-SIT-231
    When confirma la importación en el Paso 3
    Then la base de datos almacena "azimuth = 720" sin bloqueos por ángulo geográfico

  @happy_path @tolerancia_tilts_amplios
  Scenario: Aceptación de tilts amplios dentro de la tolerancia técnica de 999.99
    When el usuario carga "Tilt Mecánico = 45.0" y "Tilt Eléctrico = 25.5" para la celda "C000193384"
    And valida el archivo en el Paso 2
    Then la fila es aprobada con badge "OK" bajo la regla RN-SIT-231 sin restringirse al rango típico [-15°, +15°]
    And consolida la actualización con estado "ACTUALIZADO"

  @negative @tilt_fuera_de_rango
  Scenario: Rechazo de fila ante tilt superior a 999.99
    When el usuario envía para la celda "C000193385" un "Tilt Mecánico = 1200.50"
    And valida el archivo en el Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "Valor fuera de rango permitido: máximo 999.99"
    And la fila se excluye de la persistencia transaccional

  @negative @eutran_fuera_de_limite
  Scenario: Rechazo de fila ante EUTRAN mayor a 999999999
    When el usuario carga en el archivo la celda "C000193382" con "EUTRAN = 1000000000"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el motivo de rechazo detalla "Valor fuera de rango permitido: máximo 999999999"
```

---

## 8. Requisitos No Funcionales y Restricciones Operativas

* **Rendimiento y Latencia:** La validación en memoria y persistencia de 1,000 registros físicos debe completarse en menos de $1.6\text{ s}$ en $p95$.
* **Concurrencia y Aislamiento:** Transacciones coordinadas JDBC con nivel `READ COMMITTED`, bloqueando exclusivamente las filas de celdas y antenas modificadas.
* **Integridad Referencial:** Coherencia de tipos de datos en PostgreSQL: `NUMERIC(5,2)` para tilts/altura y `BIGINT` para EUTRAN y azimut.
* **Disponibilidad:** $99.9\%$ en alta disponibilidad multi-AZ sobre Amazon ECS Fargate.

---

## 9. Evidencias Visuales y Trazabilidad del Sistema Legado

* [Configuración Inicial del Wizard (Paso 1)](assets/carga_masiva_cell_inventory_1.png): Selección de tipo de archivo y descarga de plantillas.
* [Selección de Opción de Parámetros Físicos](assets/carga_masiva_cell_inventory_2.png): Selección de la opción de EUTRAN, Cell ID, Tilts, Altura y Azimuth.
* [Verificación y Mapeo Dinámico (Paso 2)](assets/carga_masiva_cell_inventory_4.png): Grilla de previsualización con badges de estado y selectores dinámicos de las 7 columnas.
* [Resultado Final de Ejecución (Paso 3)](assets/carga_masiva_cell_inventory_5.png): Visualización de registros con badge `ACTUALIZADO` y opción de exportación de errores.

---

## 10. Definiciones de Aceptación y Quality Gate Funcional

### 10.1 Definition of Ready (DoR)
- [x] Reglas de tolerancia As-Is (tilts/altura hasta 999.99, azimut/identificadores hasta 999999999) formalizadas (`RN-SIT-231`).
- [x] Regla de aislamiento sin recálculo de RF aprobada (`RN-SIT-118`).
- [x] Reglas condicionales por tecnología (LTE y GSM/UMTS) acordadas (`RN-SIT-117`).
- [x] Plantilla base de 7 columnas definida.

### 10.2 Definition of Done (DoD)
- [x] Especificación funcional en Markdown limpio y puro completada.
- [x] Criterios de aceptación BDD Gherkin cubriendo casos felices, azimut > 360°, tilts amplios y negativos de límite.
- [x] Visor interactivo HTML funcional generado con diagrama nativo Mermaid interactivo.
- [x] Trazabilidad completa con las capturas de pantalla del flujo As-Is.
