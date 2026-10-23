---
id: HU-SIT-017
title: "Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-017 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-017
* **Título:** Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas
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
| **1.0.0** | 2026-10-22 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional basada en el borrador auditado, definiciones consolidadas (rango 1..255, preservación por valor cero o blanco, clamping automático a 255 ante valores superiores, aislamiento estricto de atributos y permisividad de duplicidad intra-sitio) y catálogo de reglas de negocio oficial. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Durante el ciclo de vida y la optimización continua de la red móvil de acceso, los ingenieros de RF y planificadores requieren reorganizar con alta frecuencia la topología lógica y física de sectores (reordenamiento de portadoras, ampliación de sectores por adición de paneles o reconfiguraciones de enrutamiento LTE/5G). 

En el sistema tradicional, realizar estas modificaciones a través de la opción de edición general de celdas acarreaba tres riesgos operacionales significativos:
1. **Riesgo de Corrupción Colateral:** Obligar al usuario a manejar plantillas complejas de 26 columnas conllevaba la probabilidad de alterar accidentalmente parámetros sensibles de radiofrecuencia (potencias, pérdidas, tilts o modelos de antena) al manipular masivamente hojas de cálculo.
2. **Carga Innecesaria de Cómputo:** La edición integral evalúa disparadores y recalcula variables electromagnéticas derivadas (PIRE, Ganancia y Haz) que resultan totalmente redundantes cuando la reconfiguración involucra exclusivamente la numeración de sectores.
3. **Incertidumbre en Límites Numéricos y Duplicidad:** No se encontraban formalmente documentados el comportamiento ante valores desbordados (mayores a 255), el impacto de ingresar valor cero o si dos celdas del mismo emplazamiento podían tener asignado el mismo sector.

### 2.2 Solución Propuesta
Digitalizar e independizar la **Opción 3: "Editar celdas: Sector Físico y Sector Lógico"** dentro del Asistente de Carga Masiva (`HU-SIT-014`):
1. **Plantilla Ligera de 3 Columnas:** Proporcionar una estructura CSV focalizada conteniendo únicamente la clave de búsqueda (`Celda`) y los dos atributos a editar (`Sector Físico` y `Sector Lógico`).
2. **Aislamiento Funcional Estricto (`RN-SIT-108`):** Garantizar contractualmente que solo se actualicen los sectores en la base de datos, manteniendo intactos todos los demás atributos técnicos y evitando recálculos innecesarios de RF.
3. **Reglas Claras de Dominio para Sectores (`RN-SIT-227`):**
   - Rango operativo permitido de `1` a `255`.
   - Ingresar `0` preserva el dato preexistente en la celda (no se modifica).
   - Ingresar valores superiores a `255` (ej. `2133`) aplica un tope automático (*clamping*) persistiendo el valor máximo de `255`.
4. **Política Permisiva de Duplicidad Intra-Sitio (`RN-SIT-228`):** Permitir bajo la regla As-Is que múltiples celdas pertenecientes a la misma estación física compartan el mismo sector físico o lógico sin emitir errores de bloqueo.
5. **Preservación ante Blancos y Omisión Sin Cambios (`RN-SIT-103`, `RN-SIT-105`):** Ignorar celdas en blanco en el CSV para no sobreescribir la BD y omitir escrituras transaccionales sobre filas que ya tengan asignados los mismos valores.

### 2.3 Valor de Negocio y Beneficios
* **Cero Riesgo de Error Humano:** Al exponer exclusivamente 3 columnas, se elimina la posibilidad de sobreescribir inadvertidamente parámetros electromagnéticos de la red.
* **Velocidad y Agilidad Operativa:** Los ingenieros de despliegue ejecutan cambios masivos en segundos con un archivo ligero de rápida validación.
* **Eficiencia en Infraestructura:** Reduce el consumo de CPU y transacciones en base de datos al desacoplar el motor de cálculo de radiofrecuencia.

---

## 3. Casos de Uso y Actores de Negocio

### 3.1 Actores Involucrados
* **Ingeniero de RF / Gestor de Optimización (Usuario Operativo):** Responsable de preparar y subir la plantilla con la nueva asignación de sectores. Debe contar con el permiso `Editar celdas`.
* **Motor Backend Transaccional (`ms-cell-inventory`):** Microservicio encargado de validar la existencia de celdas, verificar tipos numéricos, aplicar el clamping y persistir en la base de datos PostgreSQL.
* **Broker de Eventos (`Apache Kafka MSK`):** Notifica la finalización del lote para auditoría y analítica.

### 3.2 Diagrama de Flujo del Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Wizard de Carga Masiva"]) --> SelOpcion["Selecciona: 'Editar celdas: Sector Físico y Sector Lógico'"]
    SelOpcion --> Descarga["Descarga Plantilla Base de 3 Columnas (Celda, Sector Físico, Sector Lógico)"]
    Descarga --> CargaCSV["Sube archivo CSV diligenciado"]
    CargaCSV --> Paso2["Paso 2: Mapeo y Verificación"]
    Paso2 --> ValidaCelda{"¿Celda existe en inventario?"}
    ValidaCelda -- No --> ErrorCelda["Marca fila con ERROR: 'MSG-SIT-ERR-078'"]
    ValidaCelda -- Sí --> ValidaNum{"¿Sectores son números enteros?"}
    ValidaNum -- No --> ErrorNum["Marca fila con ERROR: 'MSG-SIT-ERR-079'"]
    ValidaNum -- Sí --> ReglaCero{"¿Sector informado es 0 o vacío?"}
    ReglaCero -- Sí --> Preserva["Preserva valor actual en base de datos"]
    ReglaCero -- No --> ReglaClamping{"¿Sector informado > 255?"}
    ReglaClamping -- Sí --> Clamping["Ajusta automáticamente a 255 (Clamping)"]
    ReglaClamping -- No --> ValorNormal["Mantiene valor informado [1..255]"]
    Preserva --> ValidaLTE{"¿Celda LTE vacía sector lógico?"}
    Clamping --> ValidaLTE
    ValorNormal --> ValidaLTE
    ValidaLTE -- Sí --> ErrorLTE["Marca fila con ERROR: 'MSG-SIT-ERR-080'"]
    ValidaLTE -- No --> RevisaCambios{"¿Valores difieren del estado actual?"}
    RevisaCambios -- No --> FilaSinCambios["Marca fila como SIN_CAMBIOS"]
    RevisaCambios -- Sí --> FilaOK["Marca fila como OK"]
    ErrorCelda --> GrillaPrev["Muestra Grilla de Resultados (OK / ERROR / SIN_CAMBIOS)"]
    ErrorNum --> GrillaPrev
    ErrorLTE --> GrillaPrev
    FilaSinCambios --> GrillaPrev
    FilaOK --> GrillaPrev
    GrillaPrev --> Confirmar{"¿Usuario pulsa 'Confirmar e importar'?"}
    Confirmar -- Sí --> Persistencia["Paso 3: UPDATE atómico de sectores en tabla celdas (filas OK)"]
    Persistencia --> Auditoria["Registra origen = 'carga masiva' y auditoría desacoplada"]
    Auditoria --> Fin(["🔴 Fin: Grilla con registros ACTUALIZADOS y Toast MSG-SIT-SUC-011"])
```

---

## 4. Especificación del Flujo Operativo y Matriz de Datos

### 4.1 Flujo Paso a Paso en el Asistente

1. **Paso 1: Importar Archivo**
   - El usuario accede al Asistente y en el dropdown de tipo de importación selecciona **"Editar celdas: Sector Físico y Sector Lógico"**.
   - Presiona el botón de **Descarga de Plantilla**, recibiendo un archivo `.csv` con los encabezados: `Celda`, `Sector Físico`, `Sector Lógico`.
   - Adjunta el archivo diligenciado mediante el componente de carga (Drag & Drop o explorador, máx. 10 MB).
   - Presiona "Continuar".

2. **Paso 2: Verificar y Validar (Mapeo)**
   - La interfaz despliega 3 selectores dinámicos correspondientes a los 3 campos de sector.
   - El motor ejecuta la validación en memoria:
     * Verifica la existencia del `Código de Celda` en el inventario (`RN-SIT-107`).
     * Valida que los valores de sector sean enteros (`RN-SIT-109`).
     * Si el valor es `0` o está en blanco, retiene el valor original de BD (`RN-SIT-103`, `RN-SIT-227`).
     * Si el valor es superior a `255`, aplica clamping fijándolo en `255` (`RN-SIT-227`).
     * Si es una celda LTE, comprueba que no se anule el sector lógico (`RN-SIT-110`).
     * Si los valores resultantes coinciden con los de BD, marca la fila como `SIN_CAMBIOS` (`RN-SIT-105`).
   - La grilla visualiza los estados mediante badges:
     * `OK`: Fila válida lista para persistir.
     * `ERROR`: Fila observada con el detalle del error en la celda respectiva.
     * `SIN_CAMBIOS`: Fila idéntica al estado actual en BD.
   - El botón **"Confirmar e importar"** se habilita si existe al menos una fila con badge `OK` (`RN-SIT-095`).

3. **Paso 3: Confirmar e Importar**
   - Al pulsar "Confirmar e importar", el backend ejecuta la persistencia atómica exclusiva sobre las filas `OK`.
   - Aplica la sentencia `UPDATE` sobre `sector_fisico` y `sector_logico` en la entidad `celdas`, sin tocar otras columnas ni recalcular parámetros de RF (`RN-SIT-108`).
   - Actualiza el metadato inmutable `origen = "carga masiva"` (`RN-SIT-099`).
   - La grilla final presenta los registros persistidos con badge `ACTUALIZADO`.
   - Se emite el toast corporativo de confirmación `MSG-SIT-SUC-011` y se habilita el botón de exportación de errores si existieron filas observadas.

---

### 4.2 Matriz de Datos de Entrada (Plantilla Ligera de 3 Columnas)

| Columna | Tipo de Dato | Obligatoriedad | Reglas de Validación / Dominio |
| :--- | :--- | :---: | :--- |
| **Celda / Código Celda** | Alfanumérico | **MANDATORIO (Sí)** | Identificador principal en formato `C00000000X`. Debe existir en el catálogo `celdas`. Si está vacío o no existe, la fila es rechazada (`RN-SIT-107`). |
| **Sector Físico** | Entero numérico | Opcional | Rango operativo [1..255]. Si viene vacío o con valor `0`, preserva el dato preexistente en BD (`RN-SIT-103`, `RN-SIT-227`). Si es mayor a 255, se ajusta automáticamente a 255 (`RN-SIT-227`). Rechaza no enteros (`RN-SIT-109`). Permite sectores duplicados intra-sitio (`RN-SIT-228`). |
| **Sector Lógico** | Entero numérico | Opcional | Rango operativo [1..255]. Si viene vacío o con valor `0`, preserva el dato preexistente en BD (`RN-SIT-103`, `RN-SIT-227`). Si es mayor a 255, se ajusta automáticamente a 255 (`RN-SIT-227`). Para celdas LTE no puede anularse (`RN-SIT-110`). Permite duplicidad intra-sitio (`RN-SIT-228`). |

---

### 4.3 Matriz de Casuísticas de Tratamiento de Valores

| Valor Ingresado en CSV | Valor Preexistente en BD | Tecnología Celda | Acción del Sistema | Valor Final Persistido | Estado Fila |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `3` | `1` | LTE / UMTS / GSM | Asignación directa dentro de rango [1..255]. | `3` | `OK` |
| `0` | `2` | LTE / UMTS / GSM | Regla de cero: preserva valor preexistente (`RN-SIT-227`). | `2` | `SIN_CAMBIOS` |
| *(Vacío / Blanco)* | `4` | LTE / UMTS / GSM | Regla de campo vacío: preserva valor de BD (`RN-SIT-103`). | `4` | `SIN_CAMBIOS` |
| `255` | `10` | LTE / UMTS / GSM | Asignación del valor límite permitido. | `255` | `OK` |
| `2133` | `5` | LTE / UMTS / GSM | Clamping: valor > 255 se ajusta automáticamente a 255. | `255` | `OK` |
| `300` | `255` | LTE / UMTS / GSM | Clamping a 255. Como BD ya tenía 255, detecta sin cambios. | `255` | `SIN_CAMBIOS` |
| `-5` | `1` | LTE / UMTS / GSM | Número negativo fuera de rango entero positivo. | Sin cambio | `ERROR` |
| `3.5` | `2` | LTE / UMTS / GSM | Decimal no permitido; exige entero (`RN-SIT-109`). | Sin cambio | `ERROR` |
| `"ABC"` | `3` | LTE / UMTS / GSM | Caracteres no numéricos rechazados (`RN-SIT-109`). | Sin cambio | `ERROR` |

---

## 5. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-108` [Aislamiento Estricto de Atributos]:** La edición masiva segmentada de sectores actúa como un bypass de ingeniería: modifica exclusivamente las columnas `sector_fisico` y/o `sector_logico`. No ejecuta ninguna actualización sobre las entidades de antenas ni dispara el recálculo algorítmico de PIRE, Ganancia o Haz.
* **`RN-SIT-109` [Validación de Tipo Numérico]:** Los valores ingresados en las columnas de sector deben ser interpretables como números enteros de 32 bits con signo. Cualquier valor con punto decimal, coma, caracteres alfabéticos o símbolos provocará el rechazo automático de la fila.
* **`RN-SIT-110` [Restricción de Vaciado Condicionado para LTE]:** Las celdas con tecnología LTE requieren de forma obligatoria un sector lógico válido para el enrutamiento del eNodeB. Si una celda LTE recibe una instrucción de vaciado de sector lógico, el sistema bloquea la fila emitiendo `MSG-SIT-ERR-080`.
* **`RN-SIT-107` [Validación de Existencia de Celda]:** La celda informada en la primera columna debe existir en la tabla `celdas`. Si el código no es localizado, se rechaza la fila con `MSG-SIT-ERR-078`.
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:** Columnas recibidas en blanco en el CSV no anulan ni limpian datos en la base de datos; retienen intacto el valor registrado previamente.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:** Si tras aplicar las reglas de preservación y clamping los sectores resultantes son idénticos a los almacenados en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite del `UPDATE`.
* **`RN-SIT-227` [Rango Numérico, Tratamiento de Cero y Clamping Máximo a 255]:**
  - Rango operativo: $[1 \dots 255]$.
  - El valor `0` equivale a no informar cambio; retiene el valor previo.
  - Valores enteros $> 255$ son ajustados automáticamente a $255$ sin rechazar la fila.
* **`RN-SIT-228` [Política Permisiva de Duplicidad Intra-Sitio As-Is]:** Múltiples celdas dependientes del mismo `Código Único` pueden compartir el mismo sector físico o lógico sin restricción de unicidad.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:** Errores individuales en ciertas filas no interrumpen la ejecución de las filas válidas (`OK`).
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:** Se marca la celda con `origen = "carga masiva"` y se audita el usuario ejecutor.

---

## 6. Catálogo de Mensajería del Sistema y Feedback Visual

### 6.1 Badges de Estado en Grilla
* `OK`: Fila válida que presenta cambios conformes para persistir.
* `ERROR`: Fila rechazada por incumplimiento de formato, rango o existencia.
* `SIN_CAMBIOS`: Fila válida que no introduce ninguna alteración frente a la BD.
* `ACTUALIZADO`: Fila persistida exitosamente tras pulsar "Confirmar e importar".

### 6.2 Mensajes de Interfaz y Notificaciones (Toast)
* **`MSG-SIT-SUC-011`:** `"Archivo procesado con éxito."` (Toast flotante emitido al finalizar el Paso 3).
* **`MSG-SIT-ERR-078`:** `"Celda no existe en el sistema."` (Detalle de error cuando el código de celda no se encuentra en inventario).
* **`MSG-SIT-ERR-079`:** `"Valor inválido: Sector Físico / Lógico debe ser un número entero."` (Detalle de error cuando se envían caracteres o decimales).
* **`MSG-SIT-ERR-080`:** `"Sector Lógico: El sector lógico es mandatorio para celdas con tecnología LTE y no puede ser nulo."` (Detalle de error ante vaciado en LTE).

---

## 7. Criterios de Aceptación Funcionales (BDD / Gherkin)

```gherkin
Feature: Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas

  Background:
    Given el usuario se encuentra autenticado en Sites Inventory con permiso "Editar celdas"
    And se posiciona en el módulo "Cell Inventory > Importador Masivo"
    And selecciona la opción "Editar celdas: Sector Físico y Sector Lógico"

  @smoke @happy_path
  Scenario: Actualización masiva exitosa de sectores en celdas existentes
    Given el usuario descarga la plantilla base de 3 columnas
    When completa el archivo con la celda "C000193382", "Sector Físico = 2" y "Sector Lógico = 10"
    And sube el archivo CSV y avanza a la verificación del Paso 2
    Then la grilla muestra la fila en estado "OK"
    When el usuario pulsa "Confirmar e importar" en el Paso 3
    Then el sistema actualiza en base de datos la celda "C000193382" con sector físico 2 y lógico 10
    And los parámetros de antena y radiofrecuencia no sufren recálculos ni modificaciones
    And la fila se despliega con el badge "ACTUALIZADO"
    And se emite el toast de confirmación "MSG-SIT-SUC-011: Archivo procesado con éxito."

  @happy_path @clamping_maximo
  Scenario: Clamping automático a 255 cuando el valor supera el límite permitido
    When el usuario carga en el archivo CSV la celda "C000193383" con "Sector Físico = 2133"
    And valida el archivo en el Paso 2
    Then el sistema ajusta automáticamente el sector físico a 255 bajo la regla RN-SIT-227
    And la fila se clasifica como "OK"
    When confirma la importación en el Paso 3
    Then la base de datos almacena "sector_fisico = 255" para dicha celda

  @happy_path @tratamiento_cero
  Scenario: Ingreso de valor 0 preserva el valor original de la celda
    Given la celda "C000193384" tiene asignado "Sector Físico = 4" y "Sector Lógico = 8"
    When el usuario carga para dicha celda "Sector Físico = 0" y "Sector Lógico = 0"
    And valida el archivo en el Paso 2
    Then el sistema omite cualquier modificación según RN-SIT-227
    And cataloga la fila como "SIN_CAMBIOS"
    And la celda mantiene intactos sus valores originales 4 y 8 en base de datos

  @happy_path @permisividad_intra_sitio
  Scenario: Asignación permisiva de sectores homólogos en el mismo sitio base
    Given el sitio "LI07185" alberga las celdas "C000193382" y "C000193385"
    And la celda "C000193382" ya posee "Sector Físico = 1"
    When el usuario sube el archivo asignando a "C000193385" el valor "Sector Físico = 1"
    And ejecuta la validación
    Then la fila es aprobada con badge "OK" bajo la regla permisiva RN-SIT-228
    And el sistema consolida el sector duplicado sin bloqueos de integridad

  @negative @celda_inexistente
  Scenario: Rechazo de fila ante código de celda inexistente
    When el usuario carga en el archivo una fila con la celda "C999999999" inexistente en inventario
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el motivo de rechazo detalla "MSG-SIT-ERR-078: Celda no existe en el sistema."
    And la fila es excluida de la persistencia transaccional en el Paso 3
```

---

## 8. Requisitos No Funcionales y Restricciones Operativas

* **Rendimiento y Latencia:** La validación en memoria de un archivo de 1,000 registros de sectores no debe superar los 800 ms. La persistencia transaccional en bloque no debe exceder $1.5\text{ s}$ en $p95$.
* **Concurrencia y Aislamiento:** Ejecución bajo transacciones JDBC con nivel de aislamiento `READ COMMITTED`, previniendo bloqueos prolongados sobre la tabla `celdas`.
* **Integridad Referencial:** Cero impacto sobre llaves foráneas ni tablas satélites de ingeniería RF (`antenas_celda`, `frecuencias_celda`).
* **Disponibilidad:** El servicio debe estar disponible $99.9\%$ en el cluster Amazon ECS Fargate con autoescalado.

---

## 9. Evidencias Visuales y Trazabilidad del Sistema Legado

Las evidencias operativas del flujo de importación masiva se encuentran documentadas en la carpeta de recursos de la historia:

* [Configuración Inicial del Wizard (Paso 1)](assets/carga_masiva_cell_inventory_1.png): Selección de tipo de archivo y descarga de plantillas.
* [Selección de Opción de Sectores](assets/carga_masiva_cell_inventory_2.png): Selección de la opción específica en el catálogo de importaciones.
* [Verificación y Mapeo Dinámico (Paso 2)](assets/carga_masiva_cell_inventory_4.png): Grilla de previsualización con badges de estado y selectores dinámicos.
* [Resultado Final de Ejecución (Paso 3)](assets/carga_masiva_cell_inventory_5.png): Visualización de registros con badge `ACTUALIZADO` y opción de exportación de errores.

---

## 10. Definiciones de Aceptación y Quality Gate Funcional

### 10.1 Definition of Ready (DoR)
- [x] Reglas de rango [1..255], valor cero y clamping máximo a 255 formalizadas (`RN-SIT-227`).
- [x] Regla permisiva As-Is de sectores duplicados por sitio aprobada (`RN-SIT-228`).
- [x] Aislamiento de atributos sin recálculo de RF validado con el equipo de radiofrecuencia (`RN-SIT-108`).
- [x] Plantilla base de 3 columnas definida.

### 10.2 Definition of Done (DoD)
- [x] Especificación funcional en Markdown limpio y puro completada.
- [x] Criterios de aceptación BDD Gherkin cubriendo casos felices, clamping, ceros y negativos.
- [x] Visor interactivo HTML funcional generado con diagrama nativo Mermaid interactivo.
- [x] Trazabilidad completa con las capturas de pantalla del flujo As-Is.
