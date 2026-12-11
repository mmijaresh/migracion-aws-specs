---
id: HU-SIT-018
title: "Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-018 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-018
* **Título:** Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora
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
| **1.0.0** | 2026-10-22 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional basada en el borrador auditado, definiciones consolidadas (independencia operativa banda vs. modelo de antena, universalidad tecnológica de bandas sin exclusividad, recálculo síncrono de derivados RF y obligatoriedad condicional en UMTS) y catálogo de reglas de negocio oficial. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Las operadoras de telecomunicaciones ejecutan periódicamente planes de reordenamiento del espectro radioeléctrico (*spectrum refarming*), asignando bandas de frecuencias superiores (ej: 700 MHz, AWS, 2.5 GHz o 3.5 GHz) para migrar tráfico hacia tecnologías de mayor eficiencia espectral (LTE y 5G NR), o reconfigurando las portadoras UMTS asignadas a cada sector.

En el sistema legado existían tres restricciones y riesgos operativos:
1. **Riesgo de Manipulación Accidental:** Utilizar la plantilla general de 26 columnas exponía al usuario a modificar inadvertidamente coordenadas, tilts, azimuths o equipamiento al trabajar sobre grandes volúmenes de celdas.
2. **Incertidumbre en la Compatibilidad Antena-Banda:** No estaba explícito si el sistema debía verificar que la nueva banda correspondiera al rango del modelo de antena preexistente o si debía operar de forma flexible permitiendo desacoplamiento de inventario.
3. **Consistencia de Parámetros Electromagnéticos:** Toda modificación de banda altera intrínsecamente la longitud de onda y la ganancia física de la radiación; si el sistema no actualiza síncronamente el PIRE y el haz, los reportes regulatorios ante el organismo supervisor de telecomunicaciones quedan desfasados.

### 2.2 Solución Propuesta
Digitalizar e independizar la **Opción 4: "Editar celdas: Banda Frecuencia y Número Portadora"** dentro del Asistente de Carga Masiva (`HU-SIT-014`):
1. **Plantilla Especializada de 3 Columnas:** Disponer de una estructura CSV focalizada conteniendo únicamente `Celda`, `Banda Frecuencia` y `Número Portadora`.
2. **Acceso Rápido a Catálogos Maestros:** Permitir desde el Paso 1 la descarga directa de los catálogos oficiales de Bandas y Portadoras.
3. **Universalidad Tecnológica de Bandas (`RN-SIT-230`):** Permitir asociar libremente cualquier banda del catálogo maestro a celdas de cualquier tecnología (`LTE`, `GSM`, `UMTS`, `CAMBIUM`, `NR`) según el lineamiento As-Is.
4. **Independencia Operativa Banda vs. Antena (`RN-SIT-229`):** No bloquear la actualización si la nueva banda cae fuera del rango teórico del modelo de antena preexistente.
5. **Recálculo Automático Derivado de Radiofrecuencia (`RN-SIT-113`):** Al modificar la banda, deducir síncronamente la nueva Ganancia de Antena, Amplitud Beam y el nuevo $\text{PIRE} = \text{Potencia} + \text{Ganancia} - \text{Pérdida}$.
6. **Validación Condicional para UMTS (`RN-SIT-112`):** Exigir de forma mandatoria la portadora cuando la celda pertenezca a la tecnología UMTS.

### 2.3 Valor de Negocio y Beneficios
* **Agilidad en Refarming Nacional:** Habilita la actualización masiva de frecuencias sobre miles de celdas en minutos con mínimo esfuerzo operativo.
* **Cumplimiento Regulatorio y Técnico:** Garantiza la sincronización inmediata del PIRE ante auditorías técnicas del ente regulador.
* **Seguridad de Inventario:** El aislamiento estricto protege la configuración física de las estaciones de manipulaciones no deseadas.

---

## 3. Casos de Uso y Actores de Negocio

### 3.1 Actores Involucrados
* **Ingeniero de RF / Planificador de Frecuencias (Usuario Operativo):** Responsable de preparar y cargar la matriz con la nueva distribución de espectro y portadoras. Cuenta con el permiso `Editar celdas`.
* **Motor Backend Transaccional (`ms-cell-inventory`):** Microservicio encargado de validar contra catálogos maestros, ejecutar el motor de cálculo electromagnético y persistir en PostgreSQL.
* **Broker de Eventos (`Apache Kafka MSK`):** Notifica a los sistemas de monitoreo y auditoría la actualización de bandas en la red.

### 3.2 Diagrama de Flujo del Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Wizard de Carga Masiva"]) --> SelOpcion["Selecciona: 'Editar celdas: Banda Frecuencia y Número Portadora'"]
    SelOpcion --> Descarga["Descarga Plantilla Base de 3 Columnas (Celda, Banda, Portadora) y Catálogos"]
    Descarga --> CargaCSV["Sube archivo CSV diligenciado"]
    CargaCSV --> Paso2["Paso 2: Mapeo y Verificación"]
    Paso2 --> ValidaCelda{"¿Celda existe en inventario?"}
    ValidaCelda -- No --> ErrorCelda["Marca fila con ERROR: 'MSG-SIT-ERR-078'"]
    ValidaCelda -- Sí --> ValidaBanda{"¿Banda existe en catálogo maestro?"}
    ValidaBanda -- No --> ErrorBanda["Marca fila con ERROR: 'MSG-SIT-ERR-081'"]
    ValidaBanda -- Sí --> ValidaPortadora{"¿Portadora informada y existe en catálogo?"}
    ValidaPortadora -- No --> CheckUMTS{"¿Celda es tecnología UMTS?"}
    ValidaPortadora -- Sí --> CheckUMTS
    CheckUMTS -- Sí, sin portadora --> ErrorUMTS["Marca fila con ERROR: 'MSG-SIT-ERR-083'"]
    CheckUMTS -- No / Portadora OK --> RevisaCambios{"¿Valores difieren del estado actual?"}
    RevisaCambios -- No --> FilaSinCambios["Marca fila como SIN_CAMBIOS"]
    RevisaCambios -- Sí --> RecalculoRF["Invoca RfEngineeringCalculator -> Recalcula Ganancia, Beam y PIRE"]
    RecalculoRF --> FilaOK["Marca fila como OK (con previsualización de nuevo PIRE)"]
    ErrorCelda --> GrillaPrev["Muestra Grilla de Resultados (OK / ERROR / SIN_CAMBIOS)"]
    ErrorBanda --> GrillaPrev
    ErrorUMTS --> GrillaPrev
    FilaSinCambios --> GrillaPrev
    FilaOK --> GrillaPrev
    GrillaPrev --> Confirmar{"¿Usuario pulsa 'Confirmar e importar'?"}
    Confirmar -- Sí --> Persistencia["Paso 3: UPDATE en tabla celdas (banda, portadora) y antenas_celda (PIRE)"]
    Persistencia --> Auditoria["Registra origen = 'carga masiva' y auditoría desacoplada"]
    Auditoria --> Fin(["🔴 Fin: Grilla con registros ACTUALIZADOS y Toast MSG-SIT-SUC-011"])
```

---

## 4. Especificación del Flujo Operativo y Matriz de Datos

### 4.1 Flujo Paso a Paso en el Asistente

1. **Paso 1: Importar Archivo**
   - El usuario selecciona en el dropdown **"Editar celdas: Banda Frecuencia y Número Portadora"**.
   - Dispone del botón **"Descargar Plantilla Base"** conteniendo: `Celda`, `Banda Frecuencia`, `Número Portadora`.
   - Dispone del botón **"Descargar Catálogos"** para obtener los listados de bandas y portadoras vigentes.
   - Adjunta el archivo CSV completado y presiona "Continuar".

2. **Paso 2: Verificar y Validar (Mapeo)**
   - La interfaz despliega los selectores dinámicos para asociar las 3 columnas.
   - Al pulsar "Validar", el motor ejecuta:
     * Verifica la existencia de `Celda` en la base de datos (`RN-SIT-107`).
     * Valida que `Banda Frecuencia` exista en la tabla maestra `bandas_frecuencia` (`RN-SIT-111`).
     * Aplica la regla de universalidad tecnológica: no restringe bandas según la tecnología de la celda (`RN-SIT-230`).
     * Aplica la regla de independencia operativa: no restringe si la banda es compatible con el modelo de antena (`RN-SIT-229`).
     * Valida que `Número Portadora` exista en `portadoras` (`RN-SIT-111`). Si la celda es UMTS y no se informa portadora, bloquea con `MSG-SIT-ERR-083` (`RN-SIT-112`).
     * Si no se informa un campo (en blanco), retiene el valor original de BD (`RN-SIT-103`).
     * Si se modifica la banda, calcula en memoria el nuevo valor de PIRE, Ganancia y Beam Width (`RN-SIT-113`).
     * Si la fila no presenta ninguna alteración frente a BD, la clasifica como `SIN_CAMBIOS` (`RN-SIT-105`).
   - La grilla visualiza los estados mediante badges:
     * `OK`: Fila válida lista para persistir (muestra nuevo PIRE calculado).
     * `ERROR`: Fila rechazada con el detalle en la columna respectiva.
     * `SIN_CAMBIOS`: Fila idéntica al estado actual.
   - El botón **"Confirmar e importar"** se habilita si existe al menos una fila `OK` (`RN-SIT-095`).

3. **Paso 3: Confirmar e Importar**
   - Al pulsar "Confirmar e importar", el backend persiste atómicamente las filas `OK`.
   - Actualiza `banda_frecuencia` y `numero_portadora` en `celdas`, y actualiza `ganancia_antena`, `amplitud_beam` y `pire` en `antenas_celda` (`RN-SIT-114`).
   - Graba el metadato inmutable `origen = "carga masiva"` (`RN-SIT-099`).
   - La grilla final presenta los registros persistidos con badge `ACTUALIZADO`.
   - Emite el toast corporativo `MSG-SIT-SUC-011` y habilita la descarga del reporte de errores si existieron filas observadas.

---

### 4.2 Matriz de Datos de Entrada (Plantilla Ligera de 3 Columnas)

| Columna | Tipo de Control / Dato | Obligatoriedad | Reglas de Validación y Dominio |
| :--- | :--- | :---: | :--- |
| **Celda / Código Celda** | Alfanumérico | **MANDATORIO (Sí)** | Identificador principal en formato `C00000000X`. Debe existir en el catálogo `celdas`. Si está vacío o no existe, la fila es rechazada (`RN-SIT-107`). |
| **Banda Frecuencia** | Selector / Catálogo | Opcional | Debe existir en catálogo maestro de bandas (`RN-SIT-111`). No se valida contra la antena (`RN-SIT-229`) ni contra la tecnología (`RN-SIT-230`). Dispara recálculo de RF (`RN-SIT-113`). Si está en blanco, preserva dato anterior (`RN-SIT-103`). |
| **Número Portadora** | Selector / Catálogo | Opcional (Mandatorio en UMTS) | Debe existir en catálogo de portadoras (`RN-SIT-111`). Mandatorio si la celda es UMTS (`RN-SIT-112`). Si está en blanco (en no UMTS), preserva dato anterior (`RN-SIT-103`). |

---

### 4.3 Matriz de Casuísticas de Validación y Tratamiento

| Celda en CSV | Tecnología Celda | Banda CSV | Portadora CSV | Acción del Sistema | PIRE Calculado | Estado Fila |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `C000193382` | LTE | `700` (Válida) | `1` (Válida) | Actualización completa de banda y portadora. | Recalculado síncrono | `OK` |
| `C000193383` | GSM | `700` (Válida) | *(En blanco)* | Aplica universalidad tecnológica (`RN-SIT-230`). Preserva portadora anterior. | Recalculado síncrono | `OK` |
| `C000193384` | UMTS | `850` (Válida) | *(En blanco)* | Rechaza por incumplimiento de portadora en UMTS (`RN-SIT-112`). | No aplica | `ERROR` |
| `C000193385` | LTE | `9999` (Inválida) | `1` (Válida) | Rechaza por banda no registrada en catálogo (`RN-SIT-111`). | No aplica | `ERROR` |
| `C000193386` | LTE | `700` (Misma en BD) | `1` (Misma en BD) | Detecta datos idénticos; omite sentencia SQL (`RN-SIT-105`). | No aplica | `SIN_CAMBIOS` |
| `C000999999` | Desconocida | `700` (Válida) | `1` (Válida) | Rechaza por celda inexistente en inventario (`RN-SIT-107`). | No aplica | `ERROR` |

---

## 5. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-111` [Validación Estricta de Catálogos Maestros]:** Toda banda de frecuencia y número de portadora informado debe existir y coincidir exactamente con los códigos vigentes en los catálogos maestros `bandas_frecuencia` y `portadoras`.
* **`RN-SIT-112` [Dependencia Condicional Tecnológica para UMTS]:** Para celdas con tecnología `UMTS`, la portadora es mandatoria para la conmutación de circuitos y paquetes. Si se envía nula o vacía en celda UMTS, se rechaza la fila emitiendo `MSG-SIT-ERR-083`.
* **`RN-SIT-113` [Recálculo Automático Derivado por Cambio de Banda]:** Toda modificación de `banda_frecuencia` detona el recálculo síncrono en memoria de la Ganancia de Antena, Amplitud Beam y Potencia Efectiva Irradiada ($\text{PIRE} = \text{Potencia} + \text{Ganancia} - \text{Pérdida}$).
* **`RN-SIT-114` [Aislamiento Estricto de Atributos]:** La edición masiva segmentada modifica exclusivamente `banda_frecuencia`, `numero_portadora` y las derivadas de antena. No altera sectores, azimuth, tilts, alturas, modelos ni sitios.
* **`RN-SIT-107` [Validación de Existencia de Celda]:** La celda informada debe existir en la base de datos (`MSG-SIT-ERR-078`).
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:** Columnas recibidas en blanco en el CSV retienen intacto el valor registrado previamente en BD.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:** Filas que no presenten modificaciones frente a los valores vigentes se marcan como `SIN_CAMBIOS` y se descartan de la escritura transaccional.
* **`RN-SIT-229` [Independencia Operativa Banda vs. Modelo Antena As-Is]:** No existe validación de compatibilidad electromagnética entre la nueva banda asignada y el modelo de antena preexistente instalado.
* **`RN-SIT-230` [Universalidad de Bandas sin Restricción Tecnológica As-Is]:** Cualquier banda del catálogo maestro puede asociarse libremente a celdas `LTE`, `GSM`, `UMTS`, `CAMBIUM` o `NR`.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:** Errores individuales en ciertas filas no interrumpen la ejecución de las filas válidas (`OK`).
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:** Se marca la celda con `origen = "carga masiva"` y se audita el usuario ejecutor.

---

## 6. Catálogo de Mensajería del Sistema y Feedback Visual

### 6.1 Badges de Estado en Grilla
* `OK`: Fila válida que presenta cambios conformes para persistir (muestra nuevo PIRE calculado).
* `ERROR`: Fila rechazada por incumplimiento de catálogo, existencia o tecnología.
* `SIN_CAMBIOS`: Fila válida que no introduce ninguna alteración frente a la BD.
* `ACTUALIZADO`: Fila persistida exitosamente tras pulsar "Confirmar e importar".

### 6.2 Mensajes de Interfaz y Notificaciones (Toast)
* **`MSG-SIT-SUC-011`:** `"Archivo procesado con éxito."` (Toast flotante emitido al finalizar el Paso 3).
* **`MSG-SIT-ERR-078`:** `"Celda no existe en el sistema."` (Detalle de error cuando el código de celda no se encuentra en inventario).
* **`MSG-SIT-ERR-081`:** `"Banda de frecuencia no válida según catálogo maestro."` (Detalle de error cuando la banda no existe).
* **`MSG-SIT-ERR-082`:** `"Número de portadora no válido según catálogo maestro."` (Detalle de error cuando la portadora no existe).
* **`MSG-SIT-ERR-083`:** `"Portadora es obligatoria para celdas UMTS y no puede ser nula."` (Detalle de error ante portadora ausente en celda UMTS).

---

## 7. Criterios de Aceptación Funcionales (BDD / Gherkin)

```gherkin
Feature: Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora

  Background:
    Given el usuario se encuentra autenticado en Sites Inventory con permiso "Editar celdas"
    And se posiciona en el módulo "Cell Inventory > Importador Masivo"
    And selecciona la opción "Editar celdas: Banda Frecuencia y Número Portadora"

  @smoke @happy_path
  Scenario: Actualización masiva exitosa de banda y portadora con recálculo de PIRE
    Given el usuario descarga la plantilla base de 3 columnas
    When completa el archivo con la celda "C000193382", "Banda Frecuencia = 700" y "Número Portadora = 1"
    And sube el archivo CSV y avanza a la verificación del Paso 2
    Then la grilla muestra la fila en estado "OK" y visualiza el nuevo PIRE calculado
    When el usuario pulsa "Confirmar e importar" en el Paso 3
    Then el sistema actualiza en base de datos la celda con banda 700 y portadora 1
    And actualiza en antenas_celda la nueva ganancia, beam width y PIRE
    And la fila se despliega con el badge "ACTUALIZADO"
    And se emite el toast de confirmación "MSG-SIT-SUC-011: Archivo procesado con éxito."

  @happy_path @universalidad_tecnologica
  Scenario: Asignación libre de banda sin restricción de tecnología
    Given la celda "C000193383" es de tecnología "GSM"
    When el usuario asigna la banda "700" existente en catálogo
    And valida el archivo en el Paso 2
    Then la fila es aprobada con badge "OK" bajo la regla RN-SIT-230
    And permite persistir la actualización exitosamente

  @happy_path @independencia_antena
  Scenario: Asignación de banda sin restricción por modelo de antena instalado
    Given la celda "C000193384" tiene instalada una antena de 850 MHz
    When el usuario asigna la banda "1900" existente en catálogo
    And valida el archivo en el Paso 2
    Then el sistema no bloquea la fila y aplica la regla permisiva RN-SIT-229
    And consolida la fila en estado "OK"

  @negative @umts_portadora_mandatoria
  Scenario: Rechazo de fila en celda UMTS ante portadora ausente
    Given la celda "C000193385" pertenece a la tecnología "UMTS"
    When el usuario envía la celda con "Banda Frecuencia = 850" y deja la portadora vacía
    And valida el archivo en el Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-083: Portadora es obligatoria para celdas UMTS y no puede ser nula."
    And la fila se excluye de la persistencia transaccional

  @negative @banda_invalida
  Scenario: Rechazo de fila ante banda no registrada en catálogo maestro
    When el usuario carga en el archivo la celda "C000193382" con "Banda Frecuencia = 9999"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el motivo de rechazo detalla "MSG-SIT-ERR-081: Banda de frecuencia no válida según catálogo maestro."
```

---

## 8. Requisitos No Funcionales y Restricciones Operativas

* **Rendimiento y Latencia:** La validación en memoria y recálculo electromagnético de 500 registros debe completarse en menos de $1.8\text{ s}$ en $p95$.
* **Concurrencia y Aislamiento:** Transacciones atómicas JDBC con nivel `READ COMMITTED`, bloqueando exclusivamente las filas de celdas y antenas modificadas.
* **Integridad Referencial:** Coincidencia estricta de llaves foráneas con `bandas_frecuencia` y `portadoras`.
* **Disponibilidad:** $99.9\%$ en alta disponibilidad multi-AZ sobre Amazon ECS Fargate.

---

## 9. Evidencias Visuales y Trazabilidad del Sistema Legado

* [Configuración Inicial del Wizard (Paso 1)](assets/carga_masiva_cell_inventory_1.png): Selección de tipo de archivo y descarga de plantillas.
* [Selección de Opción de Banda y Portadora](assets/carga_masiva_cell_inventory_2.png): Selección de la opción en el dropdown de importaciones.
* [Descarga de Catálogos Específicos](assets/carga_masiva_cell_inventory_3.png): Acceso a catálogos oficiales de Banda y Portadora.
* [Verificación y Mapeo Dinámico (Paso 2)](assets/carga_masiva_cell_inventory_4.png): Grilla de previsualización con badges de estado y selectores dinámicos.
* [Resultado Final de Ejecución (Paso 3)](assets/carga_masiva_cell_inventory_5.png): Visualización de registros con badge `ACTUALIZADO` y opción de exportación de errores.

---

## 10. Definiciones de Aceptación y Quality Gate Funcional

### 10.1 Definition of Ready (DoR)
- [x] Regla de universalidad tecnológica de bandas formalizada (`RN-SIT-230`).
- [x] Regla de independencia operativa banda vs. antena formalizada (`RN-SIT-229`).
- [x] Restricción condicional de portadora para celdas UMTS aprobada (`RN-SIT-112`).
- [x] Algoritmo de recálculo derivado de PIRE alineado con el equipo de ingeniería RF (`RN-SIT-113`).

### 10.2 Definition of Done (DoD)
- [x] Especificación funcional en Markdown limpio y puro completada.
- [x] Criterios de aceptación BDD Gherkin cubriendo casos felices, universalidad, UMTS y negativos.
- [x] Visor interactivo HTML funcional generado con diagrama nativo Mermaid interactivo.
- [x] Trazabilidad completa con las capturas de pantalla del flujo As-Is.
