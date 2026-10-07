---
id: HU-SIT-005
title: "Especificación Funcional: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos"
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-005
  - RN-SIT-025
  - RN-SIT-026
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-005 -- Especificación Funcional: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se sincroniza y homologa formalmente la taxonomía del rol de usuario en la declaración funcional acorde a los roles operativos del sistema (`Administrador`, `Operaciones`, `Implementador`) autorizados para la importación en lote. Resto de secciones preservadas íntegramente.  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional del asistente guiado en 3 pasos](#22-solución-funcional-del-asistente-guiado-en-3-pasos)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Administrador`, `Operaciones` o `Implementador` autorizado para la importación y actualización masiva de atributos de inventario en lote  
**Quiero** Cargar un archivo estructurado en Excel (`.xlsx`) o CSV (`.csv`) con múltiples Códigos Únicos y sus atributos técnicos, validar su consistencia mediante un asistente guiado de 3 pasos (Wizard) y ejecutar la actualización en lote de los registros conformes  
**Para** Actualizar masivamente el inventario de sitios en minutos, evitar la edición manual registro a registro en los formularios individuales, mitigar el error humano y garantizar la consistencia estricta contra los catálogos oficiales descargables.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En la gestión corporativa de infraestructura celular y fija, las campañas de regularización técnica (adecuación de tipos de torre, reemplazos de antenas, cambios de arrendador de predios, sincronización masiva de tráfico o auditorías de inspección) requieren actualizar decenas o cientos de sitios simultáneamente. 

La actualización unitaria formulario por formulario representa una carga operativa insostenible con alto riesgo de inconsistencias tipográficas. El motor de importación masiva resuelve esta necesidad mediante un asistente guiado en tres pasos secuenciales que permite descargar catálogos y plantillas oficiales, pre-validar fila por fila contra el inventario antes de aplicar cualquier persistencia y aislar los errores para no detener los registros conformes.

### 2.2 Solución funcional del asistente guiado en 3 pasos
El usuario autorizado accede desde el menú lateral a **"CÓDIGO UNICOS"** > **"IMPORTADOR MASIVO"** (`/uniquecodes/import-masive`). La interfaz despliega un asistente estructurado en 3 pasos:

#### Paso 1: "Importar archivo"
1. **Selector "¿Qué vas a actualizar?":** Permite escoger entre las 24 entidades o atributos oficiales del sistema (ej: *Fecha de baja de sitio*, *Estado y operatividad global*, *Código anterior y reubicado*, *Última fecha de tráfico*, *Leyenda de ubicación*, *Leyenda de torre*, *Leyenda de estación*, *Propietario de infraestructura*, *Propietario de suministro eléctrico*, etc.).
2. **Acciones de Soporte:**
   - Botón **"DESCARGAR CATALOGOS"**: Descarga un archivo Excel con las listas de valores válidos de la entidad seleccionada.
   - Botón **"DESCARGAR PLANTILLA BASE"**: Descarga la plantilla oficial en Excel (`.xlsx`) con las cabeceras predefinidas y formateadas para la entidad.
3. **Carga de Archivo:** Control para seleccionar un archivo local con extensión `.xlsx` o `.csv` (hasta 1,000 KB o hasta 15,000 filas).
4. **Botón "CONTINUAR":** Valida la presencia de archivo y entidad, procesa la estructura tabular preliminar y avanza al Paso 2.

#### Paso 2: "Verificar y validar"
1. **Toast de bienvenida:** Notificación informativa efímera *"Archivo procesado."* (`MSG-SIT-INF-005`).
2. **Mapeo Dinámico de Columnas:** Expone los encabezados detectados en el archivo en selectores individuales con botón de deselección rápida (`x`). Permite omitir columnas no deseadas. La columna *Código Único* es fija, mandatoria e ineludible.
   - *Ejemplo en Leyenda de Torre:* Código Único, ubicación de torre, clasificación de torre, tipo de torre, altura de torre, altura de edificio, mimetizado tipo, mimetizado, tipo inspección y fecha inspección.
3. **Botón "VERIFICAR Y VALIDAR":** Dispara la validación fila a fila del archivo contra el inventario y catálogos maestros:
   - Valida preexistencia del Código Único en inventario activo (`RN-SIT-032`).
   - Valida coincidencia exacta contra catálogos descargables sin errores tipográficos (`RN-SIT-033`).
   - Valida obligatoriedad de campos clave por entidad (`RN-SIT-034`).
4. **Grilla de Resultados de Validación:**
   - Badge destacado superior en rojo: *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`).
   - Columnas de la grilla: `Codigo Unico`, `Estado` (Badge verde `OK` o rojo `ERROR`) y `Observación` (detalle técnico de la falla en filas con `ERROR`).
   - Botón **"EXPORTAR"**: Permite descargar en Excel la tabla de resultados completa para que el usuario pueda corregir las filas observadas.
   - Paginación integrada con tamaño predeterminado de 10 registros por página.

#### Paso 3: "Confirmar e iniciar importación"
1. Se activa al concluir la validación del Paso 2.
2. Botón primario **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**: Despliega el modal de confirmación `MSG-SIT-CNF-002` notificando la cantidad de registros válidos a procesar.
3. **Regla de Procesamiento Parcial Seguro (`RN-SIT-035`):** Únicamente se actualizan en base de datos los registros cuyo estado en el Paso 2 haya sido `OK`. Las filas marcadas con `ERROR` son omitidas automáticamente sin detener el lote válido.
4. **Auditoría Transaccional (`RN-SIT-036`):** Para cada registro actualizado, se genera un asiento en la bitácora histórica indicando usuario, fecha/hora y origen explícito `"IMPORTACIÓN MASIVA"`.
5. **Resultado Final:** La grilla se refresca mostrando los registros válidos con badge verde `ACTUALIZADO CORRECTAMENTE` y emite el toast de éxito: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."* (`MSG-SIT-SUC-003`).

### 2.3 Delimitación estricta de alcance
- **Incluido:** Asistente guiado de 3 pasos, descarga de plantillas/catálogos de 24 entidades, validación fila a fila con mapeo dinámico de columnas, procesamiento parcial seguro tolerante a fallos, auditoría transaccional y exportación de informes.
- **Excluido:** Creación de nuevos Códigos Únicos (debe realizarse mediante `HU-SIT-003`), actualización masiva de candidatos no regularizados de Búsqueda y Saneamiento (`BYS`) y eliminación masiva de sitios.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código de Regla | Nombre Canónico | Tipo | Comportamiento Funcional Esperado |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-032`** | Existencia y Validación de Sitio | Validación | Todo Código Único debe existir en inventario activo. Códigos inexistentes o de BYS son marcados como `ERROR` con `MSG-SIT-ERR-014`. |
| **`RN-SIT-033`** | Validación Estricta contra Catálogos | Validación | Valores de texto deben coincidir exactamente con catálogos oficiales descargables. Errores tipográficos (ej. `INDOR`) se marcan como `ERROR` con `MSG-SIT-ERR-015`. |
| **`RN-SIT-034`** | Obligatoriedad de Campos Clave | Validación | `Codigo Unico` es siempre mandatorio. En plantillas con inspección, `Tipo inspección` y `Fecha inspección` son obligatorios (`MSG-SIT-ERR-016`). |
| **`RN-SIT-035`** | Procesamiento Parcial Seguro | Tolerancia a Fallos | Filas con error no bloquean el lote. Solo se persisten los registros con estado previo `OK`. Registros erróneos se omiten sin abortar. |
| **`RN-SIT-036`** | Auditoría Integral Obligatoria | Auditoría | Todo cambio registra en bitácora inmutable el usuario, timestamp y canal `"IMPORTACIÓN MASIVA"`. Falla en log aborta guardado con `MSG-SIT-ERR-013`. |
| **`RN-SIT-005`** | Control de Acceso y Segregación | Seguridad RBAC | Requiere permisos de actualización masiva por entidad (`Edit Leyenda torre`, etc.) y roles autorizados. |
| **`RN-SIT-025`** | Reactividad Torre Indoor/Outdoor | Formulario | Si ubicación de torre es `INDOOR`, clasificación y tipo estructural no aplican y se limpian. |
| **`RN-SIT-026`** | Formato Decimal de Alturas | Formato | Altura de torre y edificio exigen formato numérico decimal con punto (`.`). |
| **`RN-GLO-002`** | Seguridad en Capa de Sesión | Seguridad | Petición respaldada por token JWT Bearer vigente con claims autorizados. |

### Catálogo de Mensajes de la Historia

| Código | Tipo | Mensaje Oficial | Disparador Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-003`** | Éxito | `Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros.` | Confirmación final tras persistir los registros válidos en Paso 3. |
| **`MSG-SIT-CNF-002`** | Confirmación | `¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario.` | Diálogo modal previo a la ejecución y persistencia de registros en Paso 3. |
| **`MSG-SIT-ERR-014`** | Error | `No se pudo procesar ya que no existe o pertenece a BYS.` | Falla cuando el Código Único no existe en inventario o es candidato de B&S. |
| **`MSG-SIT-ERR-015`** | Error | `{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}.` | Discrepancia o error tipográfico contra catálogo oficial descargable. |
| **`MSG-SIT-ERR-016`** | Error | `{nombre_columna} - Este campo es obligatorio.` | Celda vacía en columna obligatoria para la entidad seleccionada. |
| **`MSG-SIT-ERR-017`** | Error | `Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv).` | Archivo cargado con extensión no compatible en Paso 1. |
| **`MSG-SIT-ERR-018`** | Error | `El archivo cargado no contiene registros válidos para procesar o se encuentra vacío.` | Archivo sin filas de datos o con cabeceras ilegibles en Paso 1. |
| **`MSG-SIT-ERR-013`** | Error | `No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario.` | Falla transaccional en la bitácora de auditoría inmutable. |
| **`MSG-SIT-INF-005`** | Informativo | `Archivo procesado.` | Notificación Toast al ingresar exitosamente al Paso 2 del asistente. |
| **`MSG-SIT-INF-006`** | Informativo | `Tabla de resultados: Cantidad de errores: {total_errores}.` | Badge numérico superior destacado en rojo con el resumen de fallas detectadas. |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Módulo Importador Masivo"]) --> Paso1["Paso 1: Selecciona '¿Qué vas a actualizar?' y carga archivo Excel/CSV"]
    Paso1 --> AccionOpcional{"¿Requiere plantilla o catálogos?"}
    
    AccionOpcional -- "Sí" --> Descargas["Descarga Plantilla Base o Catálogos oficiales en Excel"]
    Descargas --> CargaArchivo["Selecciona archivo estructurado (.xlsx/.csv)"]
    AccionOpcional -- "No" --> CargaArchivo
    
    CargaArchivo --> ClicContinuar["Usuario pulsa botón 'CONTINUAR'"]
    ClicContinuar --> ValidaFormatoArchivo{"¿Archivo tiene extensión<br>.xlsx o .csv válida?"}
    
    ValidaFormatoArchivo -- "No" --> ErrorFormato["Emite MSG-SIT-ERR-017: Formato no admitido"]
    ErrorFormato --> Paso1
    
    ValidaFormatoArchivo -- "Sí" --> Paso2["Paso 2: Sistema emite toast 'Archivo procesado' y mapea columnas"]
    Paso2 --> AjusteColumnas["Usuario mapea o desmarca columnas opcionales con 'x'"]
    AjusteColumnas --> ClicValidar["Usuario pulsa botón 'VERIFICAR Y VALIDAR'"]
    
    ClicValidar --> ValidacionFilas["Backend valida fila por fila contra BD y catálogos maestros"]
    ValidacionFilas --> EvaluaResultados["Genera grilla con estados OK y ERROR con observaciones"]
    
    EvaluaResultados --> DespliegaBadge["Muestra badge rojo: Cantidad de errores [N]"]
    DespliegaBadge --> OpcionExportar{"¿Usuario desea exportar errores?"}
    
    OpcionExportar -- "Sí" --> DescargaReporte["Descarga grilla en Excel con detalle de observaciones"]
    DescargaReporte --> Paso3
    OpcionExportar -- "No" --> Paso3
    
    Paso3["Paso 3: Asistente habilita 'Confirmar e iniciar importación'"] --> ClicConfirmar["Usuario pulsa 'CONFIRMAR Y COMENZAR IMPORTACIÓN'"]
    ClicConfirmar --> ModalConfirmacion["Despliega Modal MSG-SIT-CNF-002 con total de registros válidos"]
    
    ModalConfirmacion --> UsuarioConfirma{"¿Usuario confirma acción?"}
    UsuarioConfirma -- "No" --> CancelaModal["Cierra modal y permanece en Paso 3"]
    CancelaModal --> Paso3
    
    UsuarioConfirma -- "Sí" --> ProcesaLote["Backend ejecuta persistencia parcial en lote: solo registros OK"]
    ProcesaLote --> InsertaAuditoria["Inserta bitácora atómica para cada sitio con origen 'IMPORTACIÓN MASIVA'"]
    
    InsertaAuditoria --> ActualizaEstadoGrilla["Grilla marca filas válidas con badge verde 'ACTUALIZADO CORRECTAMENTE'"]
    ActualizaEstadoGrilla --> EmiteToastExito["Emite MSG-SIT-SUC-003: Importación completada exitosamente"]
    EmiteToastExito --> FinExito(["🟢 Fin: Inventario Actualizado y Auditado"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Paso 1: "Importar archivo"
- Encabezado con títulos y asistente secuencial en 3 tabs horizontales (Paso 1 activo con icono de nube).
- Selector desplegable **"¿Qué vas a actualizar?"** con las 24 entidades oficiales.
- Botones de apoyo: **"DESCARGAR CATALOGOS"** y **"DESCARGAR PLANTILLA BASE"**.
- Uploader de archivo con botón *"Seleccionar archivo"*, indicador del nombre cargado y validación de extensión `.xlsx`/`.csv`.
- Botón primario de avance: **"CONTINUAR"**.

### 5.2 Paso 2: "Verificar y validar"
- Toast informativo al cargar: *"Archivo procesado."* (`MSG-SIT-INF-005`).
- Bloque de Mapeo de Columnas: Selectores individuales por cabecera detectada en el archivo. La columna *Codigo Unico* se presenta fija sin botón de eliminación. Las demás columnas cuentan con botón `x` para deseleccionar y omitir en la actualización.
- Barra de acciones: Botón primario **"VERIFICAR Y VALIDAR"** y botón secundario **"EXPORTAR"** (Excel).
- Badge destacado en rojo superior derecho: *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`).
- Tabla de resultados:
  - `Codigo Unico`: Texto en negrita (ej. `LI07395`).
  - `Estado`: Badge semántico verde `OK` o rojo `ERROR`.
  - `Observación`: Texto detallado con la causa del rechazo (ej. *"Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR"* o *"No se pudo procesar ya que no existe o pertenece a BYS"*).
- Paginador reactivo: *"Página X de Y - de un total de N"*, con tamaño de página predeterminado de 10 registros.

### 5.3 Paso 3: "Confirmar e iniciar importación"
- Pestaña 3 habilitada con icono de check.
- Botón primario: **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**.
- Modal de confirmación: Diálogo modal con `MSG-SIT-CNF-002` indicando el conteo de registros válidos que se persistirán.
- Tabla final post-ejecución:
  - Filas válidas con badge verde `ACTUALIZADO CORRECTAMENTE`.
  - Filas erróneas con badge rojo `ERROR` y su observación técnica conservada.
- Notificación Toast de éxito: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."* (`MSG-SIT-SUC-003`).

---

## 6. Posibles Escenarios Operativos

| ID Escenario | Casuística en Archivo | Comportamiento en Paso 2 | Comportamiento en Paso 3 |
| :--- | :--- | :--- | :--- |
| **ESC-01** | Archivo con 50 registros: 48 válidos y 2 con error tipográfico | 48 filas con badge verde `OK`, 2 filas con badge rojo `ERROR` y mensaje de discrepancia. | Se actualizan atómicamente los 48 sitios válidos. Las 2 filas erróneas se omiten. Emite éxito para 48. |
| **ESC-02** | Código Único en archivo pertenece a BYS (no regularizado) | Fila marcada con `ERROR` y observación *"No se pudo procesar ya que no existe o pertenece a BYS"*. | Fila omitida. No se altera el inventario para ese código. |
| **ESC-03** | Celda obligatoria vacía en columna mandatoria (Tipo inspección) | Fila marcada con `ERROR` y observación *"{columna} - Este campo es obligatorio"*. | Fila omitida del guardado final. |
| **ESC-04** | Usuario desmarca una columna opcional en Paso 2 (con botón `x`) | La columna omitida se exime de validación y de actualización en todos los registros. | Se actualizan únicamente las columnas conservadas. |
| **ESC-05** | Archivo supera el límite o formato inválido (.pdf) | En Paso 1 se bloquea el avance emitiendo alerta de formato no admitido. | No avanza a los pasos subsiguientes. |

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos

  Background:
    Given un usuario autenticado con permiso de actualización masiva "sites-import-masivo"
    And se ubica en el submódulo "/uniquecodes/import-masive" con el asistente en el Paso 1

  @HU-SIT-005 @smoke @happy_path
  Scenario: Flujo integral exitoso de actualización masiva de Leyenda de Torre en 3 pasos
    Given el usuario selecciona en "¿Qué vas a actualizar?" la entidad "Leyenda de torre"
    When carga el archivo válido "actualizacion_torres_lote1.xlsx" de 50 registros
    And pulsa el botón "CONTINUAR"
    Then el sistema avanza al Paso 2 desplegando el toast "Archivo procesado." (MSG-SIT-INF-005)
    And muestra los selectores de mapeo de columnas reconocidas
    When pulsa el botón "VERIFICAR Y VALIDAR"
    Then el sistema valida fila por fila contra el inventario y catálogos oficiales
    And despliega la tabla de resultados con 48 registros en estado "OK" y 2 en estado "ERROR"
    And muestra el badge destacado "Tabla de resultados: Cantidad de errores: 2" (MSG-SIT-INF-006)
    When el usuario avanza al Paso 3 y pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN"
    Then se abre el modal de confirmación con el mensaje MSG-SIT-CNF-002
    When el usuario confirma la operación en el modal
    Then el sistema actualiza de forma segura los 48 registros válidos
    And omite las 2 filas con error sin interrumpir el procesamiento
    And inserta en la bitácora de auditoría de cada sitio el registro con origen "IMPORTACIÓN MASIVA"
    And despliega la notificación Toast MSG-SIT-SUC-003: "Importación masiva completada exitosamente. Se actualizaron 48 registros."
    And la grilla final muestra los 48 registros con badge verde "ACTUALIZADO CORRECTAMENTE"

  @HU-SIT-005 @validation @negative
  Scenario: Detección y señalamiento de error tipográfico contra catálogo maestro
    Given el usuario se encuentra en el Paso 2 de validación
    When el archivo contiene para el sitio "LI07395" en "Ubicación de torre" el valor "INDOR"
    Then la fila correspondiente al código "LI07395" se marca con estado "ERROR"
    And la columna Observación detalla "Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR" (MSG-SIT-ERR-015)
    And el contador del badge superior de errores se incrementa

  @HU-SIT-005 @validation @negative
  Scenario: Rechazo de código único perteneciente a Búsqueda y Saneamiento
    Given el archivo cargado contiene el código "BYS_CANDIDATO_04" que no ha culminado el proceso de alta
    When se ejecuta la validación en el Paso 2
    Then la fila es marcada con estado "ERROR"
    And muestra en la columna Observación "No se pudo procesar ya que no existe o pertenece a BYS." (MSG-SIT-ERR-014)

  @HU-SIT-005 @export @audit
  Scenario: Exportación de informe de validación con errores en Excel
    Given la grilla de validación en el Paso 2 presenta registros con estado "ERROR"
    When el usuario pulsa el botón secundario "EXPORTAR"
    Then el sistema genera y descarga un archivo Excel conteniendo todas las filas procesadas con sus estados OK/ERROR y sus observaciones detalladas

  @HU-SIT-005 @security @negative
  Scenario: Restricción de acceso a entidad no autorizada en importador
    Given un usuario que no cuenta con el permiso para actualizar "Leyenda de torre"
    When accede al selector "¿Qué vas a actualizar?"
    Then la opción "Leyenda de torre" no se muestra en la lista desplegable
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Referencia Visual 01: Paso 1 - Formulario Inicial de Selección y Carga
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra la vista inicial del importador con el selector desplegable "¿Qué vas a actualizar?", los botones "DESCARGAR CATALOGOS" y "DESCARGAR PLANTILLA BASE", el uploader de archivo (.xlsx/.csv) y el botón "CONTINUAR".

### 8.2 Referencia Visual 02: Plantilla Oficial en Excel para Leyenda de Torre
* **Archivo local:** [`assets/plantilla_ejemplo_actualizacion_leyenda_torre.png`](assets/plantilla_ejemplo_actualizacion_leyenda_torre.png)  
* **Descripción Funcional:** Muestra las cabeceras oficiales de la plantilla Excel: Codigo Único, ubicación de torre, clasificación de torre, tipo de torre, altura de torre, altura de edificio, mimetizado tipo, mimetizado, tipo inspección y fecha inspección.

### 8.3 Referencia Visual 03: Paso 2 - Mapeo Dinámico de Columnas y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Vista del Paso 2 mostrando los selectores de columnas con opción de deselección ('x'), el botón "VERIFICAR Y VALIDAR", el botón "EXPORTAR", el badge rojo "Tabla de resultados: Cantidad de errores: [N]" y la grilla con estados `OK` y `ERROR` con sus observaciones descriptivas.

### 8.4 Referencia Visual 04: Paso 3 - Confirmación, Ejecución y Resultado Final
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Vista del Paso 3 tras presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", evidenciando la persistencia de registros válidos con badge verde `ACTUALIZADO CORRECTAMENTE` y la omisión segura de las filas en `ERROR`.

---

## 9. Dependencias Funcionales

- **Dependencias Previas:**
  - `HU-SIT-001` (Listado general de Códigos Únicos): Módulo donde se alojan los códigos a actualizar.
  - `HU-SIT-003` y `HU-SIT-004`: Define las reglas de consistencia de datos de los atributos actualizados.
  - Dominio `usuarios`: Catálogo de roles gestores y permisos por entidad para filtrado en "¿Qué vas a actualizar?".
- **Impacto Subsecuente:**
  - `HU-SIT-002` (Ficha Técnica): Los sitios actualizados reflejan de inmediato sus nuevos valores.
  - Bitácora de Log Details (`HU-SIT-004`): Los cambios se auditan con la etiqueta `"IMPORTACIÓN MASIVA"`.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional
- [x] Reglas `RN-SIT-032` a `RN-SIT-036` formalizadas en glosario SSOT.
- [x] Flujo de 3 pasos (Wizard) y catálogo de 24 entidades acordados con el Product Owner.
- [x] Catálogo de mensajes `MSG-SIT` validado sin textos hardcodeados.
- [x] Capturas de pantalla As-Is inspeccionadas para los 3 pasos y la plantilla base.
- [x] Criterios BDD Gherkin estructurados cubriendo flujo feliz, errores de catálogo y procesamiento parcial.

### Definition of Done (DoD) Funcional
- [ ] Implementación del Wizard de 3 pasos en Angular 17 con diseño reactivo.
- [ ] Mapeo dinámico de columnas y deselección con botón 'x' operando.
- [ ] Procesamiento tolerante a fallos verificado: persistencia exclusiva de filas `OK`.
- [ ] Auditoría transaccional con etiqueta `"IMPORTACIÓN MASIVA"` registrada en base de datos.
- [ ] Funcionalidad de descarga de plantillas y exportación de informes probada.
- [ ] Aprobación formal del Product Owner tras demo en ambiente de Staging.
