---
id: HU-SIT-007
title: "Especificación Funcional: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-043
  - RN-SIT-044
  - RN-SIT-045
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-048
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-007 -- Especificación Funcional: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Bounded Context:** `gestion_codigos_unicos`  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Operaciones, Administrador) autorizados para actualización masiva de georreferenciación y cumplimiento regulatorio según matriz RBAC. Resto de secciones preservadas íntegramente.

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Las casuísticas de ubicación y cumplimiento regulatorio](#22-las-casuísticas-de-ubicación-y-cumplimiento-regulatorio)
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

**Como** Usuario autenticado con rol `Operaciones` o `Administrador` autorizado para la actualización masiva de georreferenciación, parámetros de ubicación y cumplimiento regulatorio,  
**Quiero** Actualizar en bloque las coordenadas geográficas (latitud y longitud en WGS84 decimal), dirección física, altitud (m.s.n.m.), estructura político-administrativa (departamento, provincia, distrito y centro poblado) y la condición regulatoria de proximidad a centros penitenciarios de múltiples códigos únicos mediante plantillas Excel (`.xlsx`) o CSV (`.csv`),  
**Para** Garantizar la georreferenciación exacta del parque de infraestructura celular, evitar inconsistencias en el ubigeo nacional, automatizar la asignación de centros poblados por proximidad espacial, salvaguardar la bitácora técnica de inspecciones y cumplir rigurosamente con las normativas sectoriales del MTC y el INPE sobre estaciones en áreas de influencia penitenciaria, sin requerir edición manual registro a registro.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
La precisión de la información geográfica y el cumplimiento normativo en recintos carcelarios son aspectos críticos para la red de telecomunicaciones. En campañas de saneamiento territorial, actualización de cartografía o adecuación de potencias por normativas de bloqueo de señal en recintos penitenciarios (MTC / INPE), los operadores deben modificar decenas o cientos de registros simultáneamente.

Efectuar estos cambios registro por registro en los formularios unitarios genera sobrecostos operativos y alto riesgo de errores tipográficos en nombres de distritos o formatos de coordenadas. Esta historia formaliza dos opciones especializadas del selector "¿Qué vas a actualizar?" sobre el motor base `HU-SIT-005`.

### 2.2 Las casuísticas de ubicación y cumplimiento regulatorio

#### Casuística 1: "Leyenda de ubicación"
* **Rol requerido:** `Operaciones` / Permiso: `Edit Leyenda ubicacion`
* **Columnas de la plantilla:** `Codigo Unico`, `direccion` (opcional), `latitud` (obligatoria, decimal WGS84), `longitud` (obligatoria, decimal WGS84), `msnm` (opcional, numérico), `departamento` (obligatorio), `provincia` (obligatoria), `ditrito` (obligatorio), `centro_poblado` (opcional con fallback), `tipo_inspeccion` (opcional según catálogo) y `fecha_inspeccion` (opcional, entre 01/01/1990 y fecha actual).
* **Comportamiento Funcional:**
  - Valida el formato numérico decimal estricto de coordenadas con punto (`/^-?\d+\.\d+$/`). Se prohíben comas y grados sexagesimales.
  - Valida la integridad territorial jerárquica en cascada: el departamento debe existir en catálogo oficial, la provincia debe pertenecer al departamento, el distrito a la provincia y el centro poblado al distrito.
  - **Mecanismo de Fallback Espacial Automático (`RN-SIT-045`):** Si la columna `centro_poblado` viene vacía en el archivo, pero se proporcionan coordenadas válidas y distrito (o el sitio ya registra coordenadas), el sistema calcula por proximidad espacial y asigna automáticamente el centro poblado más cercano sin detener el procesamiento ni marcar error.
  - **Bitácora de Inspección Técnica (`RN-SIT-047`):** Registra de forma atómica en la entidad de inspecciones el tipo de inspección, fecha, gestor en sesión y fuente `'actualizacion_masiva_codigos_unicos'`.

#### Casuística 2: "Alrededor penitenciarios"
* **Rol requerido:** `Operaciones`
* **Columnas de la plantilla:** `Codigo Unico`, `alrededor_penitenciarios` ('SI' / 'NO' o vacío).
* **Comportamiento Funcional:**
  - Valida la existencia del sitio y normaliza el valor provisto a un indicador booleano en la ficha técnica del sitio.
  - Permite calificar rápidamente el estatus regulatorio del sitio ante normativas de inhibición o bloqueo de señal en perímetros carcelarios del INPE/MTC.

### 2.3 Delimitación estricta de alcance
* **Incluido:** Validaciones numéricas de coordenadas WGS84, validación territorial en cascada (Ubigeo), resolución espacial automática de centro poblado, registro de inspecciones técnicas, calificación de alrededor penitenciario, procesamiento parcial seguro y bitácora atómica de auditoría con origen `"IMPORTACIÓN MASIVA"`.
* **Excluido:** Creación de nuevos Códigos Únicos, geocodificación inversa hacia direcciones textuales, modificación de polígonos de penales y eliminación física de registros.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código de Regla | Nombre Canónico | Tipo | Comportamiento Funcional Esperado |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-043`** | Validación Decimal de Coordenadas WGS84 | Formato | Latitud y Longitud deben cumplir regex `/^-?\d+\.\d+$/`. Se prohíben comas y grados/minutos/segundos (`MSG-SIT-ERR-032` a `035`). Altitud `msnm` debe ser numérico $\ge 0$ (`MSG-SIT-ERR-036`). |
| **`RN-SIT-044`** | Jerarquía Territorial en Cascada (Ubigeo) | Validación | Departamento debe existir en catálogo oficial. Provincia debe pertenecer al departamento (`MSG-SIT-ERR-037`). Distrito a la provincia (`MSG-SIT-ERR-038`). Centro poblado al distrito (`MSG-SIT-ERR-039`). |
| **`RN-SIT-045`** | Resolución Automática de Centro Poblado | Espacial | Si `centro_poblado` viene vacío pero hay coordenadas válidas y distrito, el sistema calcula por proximidad espacial y asigna el centro poblado más cercano automáticamente sin error. |
| **`RN-SIT-046`** | Rango Temporal de Inspección Técnica | Formato | La fecha de inspección (`fecha_inspeccion`) debe encontrarse entre `01/01/1990` y la fecha actual. Se prohíben fechas futuras (`MSG-SIT-ERR-040`). |
| **`RN-SIT-047`** | Persistencia de Datos de Inspección | Auditoría | Registra una fila en la entidad de inspecciones con `codigo_unico`, `tipo_inspeccion`, `fecha_inspeccion`, `usuario` y `fuente = 'actualizacion_masiva_codigos_unicos'`. |
| **`RN-SIT-048`** | Calificación de Influencia Penitenciaria | Regulatorio | Flag regulatorio para estaciones en zonas de penales (INPE/MTC). Admite valores 'SI' / 'NO' o vacío y se normaliza a booleano en la ficha técnica del sitio. |
| **`RN-SIT-005`** | Control RBAC y Denegación Silenciosa | Seguridad | Exige rol `Operaciones` para mostrar y procesar las casuísticas de ubicación y penitenciarios. La opción se oculta silenciosamente en el combo si el usuario no tiene el rol. Backend responde 403 Forbidden. |
| **`RN-SIT-027`** | Políticas de Edición de Ubicación | Formulario | Homologa las validaciones de campos de localización física y georreferenciación. |
| **`RN-SIT-031`** | Auditoría Transaccional Obligatoria | Auditoría | Toda persistencia sobre la ficha del sitio debe estar atada de forma atómica a la bitácora histórica. |
| **`RN-SIT-032`** | Existencia en Inventario Activo | Validación | Todo Código Único debe existir en inventario activo. Códigos inexistentes o de BYS emiten `MSG-SIT-ERR-014`. |
| **`RN-SIT-033`** | Validación Estricta contra Catálogos | Validación | Valores de departamento, provincia, distrito y tipo de inspección deben coincidir con catálogos oficiales (`MSG-SIT-ERR-015`). |
| **`RN-SIT-034`** | Obligatoriedad de Identificadores | Validación | `Codigo Unico`, coordenadas y ubigeo son obligatorios según el mapeo activo (`MSG-SIT-ERR-016`). |
| **`RN-SIT-035`** | Procesamiento Parcial Seguro | Tolerancia a Fallos | Persistencia exclusiva de filas con estado previo `OK`. Filas con `ERROR` se omiten automáticamente sin abortar el lote. |
| **`RN-SIT-036`** | Auditoría Integral Obligatoria | Auditoría | Todo cambio masivo persiste log histórico atómico indicando usuario, timestamp y canal `"IMPORTACIÓN MASIVA"`. Falla aborta guardado con `MSG-SIT-ERR-013`. |
| **`RN-GLO-002`** | Seguridad en Capa de Sesión | Seguridad | Petición respaldada por token JWT Bearer con claims de rol verificados. |

### Catálogo de Mensajes de la Historia

| Código | Tipo | Mensaje Oficial | Disparador Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-003`** | Éxito | `Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros.` | Confirmación final tras persistir registros válidos en Paso 3. |
| **`MSG-SIT-CNF-002`** | Confirmación | `¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario.` | Diálogo modal previo a la ejecución en Paso 3. |
| **`MSG-SIT-ERR-014`** | Error | `No se pudo procesar ya que no existe o pertenece a BYS.` | Código inexistente o perteneciente a B&S en inventario activo. |
| **`MSG-SIT-ERR-032`** | Error | `El valor de latitud no es correcto, porfavor revise: {latitud_value}` | Latitud contiene caracteres inválidos o no numéricos. |
| **`MSG-SIT-ERR-033`** | Error | `El campo latitud debe tener el formato correcto (ejemplo: -14.958982).` | Latitud no cumple con el formato decimal con punto WGS84. |
| **`MSG-SIT-ERR-034`** | Error | `El valor de longitud no es correcto, porfavor revise: {longitud_value}` | Longitud contiene caracteres inválidos o no numéricos. |
| **`MSG-SIT-ERR-035`** | Error | `El campo longitud debe tener el formato correcto (ejemplo: -14.958982).` | Longitud no cumple con el formato decimal con punto WGS84. |
| **`MSG-SIT-ERR-036`** | Error | `El valor de msnm no es correcto, porfavor revise: {msnm_value}` | Altitud msnm no es numérico entero o decimal válido. |
| **`MSG-SIT-ERR-037`** | Error | `No existe la provincia para ese departamento, porfavor verifique` | Inconsistencia en ubigeo: provincia no pertenece al departamento. |
| **`MSG-SIT-ERR-038`** | Error | `No existe el distrito para esa provincia, porfavor verifique ` | Inconsistencia en ubigeo: distrito no pertenece a la provincia. |
| **`MSG-SIT-ERR-039`** | Error | `No existe el centro poblado para ese distrito, porfavor verifique ` | Inconsistencia en ubigeo: centro poblado no pertenece al distrito. |
| **`MSG-SIT-ERR-040`** | Error | `Fecha inspección - El valor de fecha no es correcto: {fecha_inspeccion_value}` | Fecha de inspección fuera del rango admitido (1990 hasta fecha actual). |
| **`MSG-SIT-ERR-015`** | Error | `{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}.` | Discrepancia tipográfica contra catálogos territoriales o penitenciarios. |
| **`MSG-SIT-ERR-016`** | Error | `{nombre_columna} - Este campo es obligatorio.` | Celda vacía en columna requerida. |
| **`MSG-SIT-ERR-013`** | Error | `No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario.` | Falla transaccional en bitácora histórica. |
| **`MSG-SIT-INF-005`** | Informativo | `Archivo procesado.` | Toast al ingresar al Paso 2 del asistente. |
| **`MSG-SIT-INF-006`** | Informativo | `Tabla de resultados: Cantidad de errores: {total_errores}.` | Badge numérico superior destacado con resumen de inconsistencias. |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Módulo Importador Masivo"]) --> EvaluaRBAC{"¿Usuario cuenta con<br>Rol Operaciones?"}
    
    EvaluaRBAC -- "No" --> DeniegaOpciones["Dropdown oculta silenciosamente 'Leyenda de ubicación' y 'Alrededor penitenciarios'"]
    DeniegaOpciones --> FinDenegado(["🔴 Fin: Opciones no disponibles"])
    
    EvaluaRBAC -- "Sí" --> MuestraOpciones["Paso 1: Muestra opciones autorizadas en el selector"]
    MuestraOpciones --> SeleccionaCasuistica["Usuario escoge 'Leyenda de ubicación' o 'Alrededor penitenciarios'"]
    
    SeleccionaCasuistica --> CargaArchivo["Descarga plantilla base y carga archivo .xlsx / .csv"]
    CargaArchivo --> ClicContinuar["Usuario presiona 'CONTINUAR'"]
    
    ClicContinuar --> Paso2["Paso 2: Toast 'Archivo procesado' y mapeo de columnas"]
    Paso2 --> ClicValidar["Usuario presiona 'VERIFICAR Y VALIDAR'"]
    
    ClicValidar --> ValidaCoordenadas{"¿Coordenadas cumplen<br>decimal WGS84?"}
    ValidaCoordenadas -- "No" --> ErrorCoordenadas["Marca fila ERROR con MSG-SIT-ERR-032..035"]
    
    ValidaCoordenadas -- "Sí" --> ValidaUbigeo{"¿Jerarquía territorial<br>Depto->Prov->Dist es válida?"}
    ValidaUbigeo -- "No" --> ErrorUbigeo["Marca fila ERROR con MSG-SIT-ERR-037..039"]
    
    ValidaUbigeo -- "Sí" --> EvaluaCCPP{"¿Centro poblado<br>viene informado?"}
    EvaluaCCPP -- "No" --> FallbackEspacial["Aplica RN-SIT-045: Resuelve CCPP más cercano por proximidad espacial"]
    EvaluaCCPP -- "Sí" --> FilaValida["Fila en estado OK"]
    FallbackEspacial --> FilaValida
    
    ErrorCoordenadas --> GrillaResultados["Grilla de resultados con estados OK / ERROR"]
    ErrorUbigeo --> GrillaResultados
    FilaValida --> GrillaResultados
    
    GrillaResultados --> DespliegaBadge["Muestra badge: Cantidad de errores [N]"]
    DespliegaBadge --> Paso3["Paso 3: Habilita 'Confirmar e iniciar importación'"]
    
    Paso3 --> ClicConfirmar["Usuario presiona 'CONFIRMAR Y COMENZAR IMPORTACIÓN'"]
    ClicConfirmar --> ModalConfirmacion["Modal MSG-SIT-CNF-002 con total de sitios válidos"]
    
    ModalConfirmacion --> UsuarioConfirma{"¿Usuario confirma acción?"}
    UsuarioConfirma -- "No" --> CierraModal["Permanece en Paso 3"]
    
    UsuarioConfirma -- "Sí" --> ProcesaParcial["Persistencia Parcial Segura: procesa solo filas OK (RN-SIT-035)"]
    ProcesaParcial --> InsertaInspeccion["Inserta bitácora de inspección técnica con fuente 'actualizacion_masiva_codigos_unicos'"]
    InsertaInspeccion --> InsertaAuditoria["Inserta bitácora atómica con origen 'IMPORTACIÓN MASIVA' (RN-SIT-036)"]
    
    InsertaAuditoria --> ActualizaGrillaFinal["Grilla marca filas conformes como 'ACTUALIZADO CORRECTAMENTE'"]
    ActualizaGrillaFinal --> EmiteToastExito["Emite MSG-SIT-SUC-003: Importación masiva completada"]
    EmiteToastExito --> FinExito(["🟢 Fin: Ubicación y Regulación Actualizadas"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Paso 1: "Importar archivo" con RBAC Operaciones
- Wizard secuencial de 3 pestañas.
- Selector **"¿Qué vas a actualizar?"** muestra únicamente las opciones autorizadas:
  - Opción *"Leyenda de ubicación"* (visible con rol `Operaciones`).
  - Opción *"Alrededor penitenciarios"* (visible con rol `Operaciones`).
- Botones de apoyo: **"DESCARGAR CATALOGOS"** (catálogos de departamentos, provincias, distritos y tipos de inspección) y **"DESCARGAR PLANTILLA BASE"**.
- Selector de archivo local `.xlsx`/`.csv` con botón primario **"CONTINUAR"**.

### 5.2 Paso 2: "Verificar y validar" con Mapeo y Observaciones Geográficas
- Toast informativo al ingresar: *"Archivo procesado."* (`MSG-SIT-INF-005`).
- Selectores de columnas con botón de deselección rápida (`x`). Columna `Codigo Unico` inmutable y fija.
- Botones de acción: **"VERIFICAR Y VALIDAR"** (primario) y **"EXPORTAR"** (secundario).
- Badge destacado en rojo superior derecho: *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`).
- Grilla paginada (10 filas por defecto) con columnas:
  - `Codigo Unico`: Texto en negrita.
  - `Estado`: Badge semántico verde `OK` o rojo `ERROR`.
  - `Observación`: Detalle explicativo del error (ej: *"El campo latitud debe tener el formato correcto (ejemplo: -14.958982)"* o *"No existe la provincia para ese departamento, porfavor verifique"*).

### 5.3 Paso 3: "Confirmar e iniciar importación" con Inspecciones y Auditoría
- Botón primario **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**.
- Modal de confirmación `MSG-SIT-CNF-002` con recuento de sitios válidos.
- Al confirmar:
  - Registros válidos se persisten y cambian su badge a verde `ACTUALIZADO CORRECTAMENTE`.
  - Registros observados se conservan en rojo `ERROR` con su observación.
  - Se registra la inspección técnica en la bitácora del sitio.
  - Emite notificación Toast de éxito: `MSG-SIT-SUC-003`.
- Botón **"EXPORTAR"** para descargar el resumen consolidado de ejecución.

### 5.4 Reflejo en Grilla Principal (`HU-SIT-001`) y Ficha Técnica (`HU-SIT-002`)
- **Grilla Principal:** Las columnas de `Departamento`, `Provincia` y `Distrito` reflejan los valores actualizados.
- **Ficha Técnica:**
  - Pestaña **"Ubicación"**: Muestra las coordenadas decimales actualizadas, altitud, dirección física y centro poblado asignado explícitamente o inferido por georreferenciación.
  - Pestaña **"Información Básica"**: Muestra el badge de *Alrededor Penitenciario* en `SI` o `NO`.
  - Pestaña **"Inspecciones Técnicas"**: Muestra el nuevo registro de inspección con fecha, tipo, gestor y fuente `'actualizacion_masiva_codigos_unicos'`.

---

## 6. Posibles Escenarios Operativos

| ID Escenario | Casuística | Casuística en Archivo | Comportamiento en Paso 2 | Comportamiento en Paso 3 |
| :--- | :--- | :--- | :--- | :--- |
| **ESC-01** | Leyenda Ubicación | Coordenadas con formato sexagesimal o coma decimal (`-12,046374`) | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-033`. | Fila omitida. No se altera la geolocalización del sitio. |
| **ESC-02** | Leyenda Ubicación | Provincia "TRUJILLO" indicada bajo departamento "LIMA" | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-037`. | Fila omitida. Se preserva el ubigeo previo en sistema. |
| **ESC-03** | Leyenda Ubicación | Coordenadas y distrito válidos, pero columna `centro_poblado` vacía | Algoritmo `RN-SIT-045` calcula CCPP más cercano. Fila marcada con `OK`. | Se persiste la ubicación completa incluyendo el CCPP auto-resuelto. |
| **ESC-04** | Leyenda Ubicación | Fecha de inspección con año futuro (`12/12/2030`) | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-040`. | Fila omitida. |
| **ESC-05** | Penitenciarios | Valor 'TAL VEZ' en columna `alrededor_penitenciarios` | Fila marcada con `ERROR` por discrepancia de catálogo (`MSG-SIT-ERR-015`). | Fila omitida del guardado. |
| **ESC-06** | Acceso RBAC | Usuario con rol distinto a `Operaciones` accede al importador | Opciones de ubicación y penitenciarios no visibles en el selector. | Bloqueo preventivo de la operación. |

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

  Background:
    Given un usuario autenticado con Rol "Operaciones"
    And se ubica en el módulo "/uniquecodes/import-masive" en el Paso 1

  @HU-SIT-007 @smoke @happy_path
  Scenario: Actualización masiva exitosa de coordenadas y jerarquía de ubicación con fallback espacial
    Given el usuario selecciona "¿Qué vas a actualizar?" = "Leyenda de ubicación"
    When carga el archivo "ubicacion_sitios_lima_norte.xlsx" con 25 registros
    And 5 registros no tienen especificado el Centro Poblado pero cuentan con coordenadas válidas y distrito
    And pulsa el botón "CONTINUAR"
    Then el sistema avanza al Paso 2 desplegando el toast "Archivo procesado." (MSG-SIT-INF-005)
    When pulsa "VERIFICAR Y VALIDAR"
    Then el sistema valida la coherencia territorial departamento -> provincia -> distrito (RN-SIT-044)
    And calcula por proximidad espacial el Centro Poblado más cercano para los 5 registros vacíos (RN-SIT-045)
    And la grilla de resultados muestra los 25 registros en estado "OK"
    When el usuario confirma la importación en el Paso 3
    Then los 25 sitios actualizan sus coordenadas y estructura territorial en base de datos
    And se registra una entrada de inspección técnica con fuente "actualizacion_masiva_codigos_unicos" (RN-SIT-047)
    And cada sitio registra su asiento en la bitácora con origen "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se emite el toast de éxito MSG-SIT-SUC-003

  @HU-SIT-007 @validation @negative
  Scenario: Rechazo de coordenadas en formato no decimal WGS84
    Given el usuario se encuentra en el Paso 2 de validación de "Leyenda de ubicación"
    When el archivo contiene para el sitio "LI07395" en latitud el valor "-12,046374" con coma
    Then la fila correspondiente al código "LI07395" se marca con estado "ERROR"
    And la columna Observación detalla "El campo latitud debe tener el formato correcto (ejemplo: -14.958982)." (MSG-SIT-ERR-033)

  @HU-SIT-007 @validation @ubigeo
  Scenario: Rechazo de provincia que no pertenece al departamento indicado
    Given el usuario carga una fila con departamento "LIMA" y provincia "TRUJILLO"
    When se ejecuta la validación en el Paso 2
    Then la fila es marcada con estado "ERROR"
    And la observación detalla "No existe la provincia para ese departamento, porfavor verifique" (MSG-SIT-ERR-037)

  @HU-SIT-007 @validation @negative
  Scenario: Rechazo de fecha de inspección técnica con fecha futura
    Given el usuario carga una fila con fecha de inspección "15/10/2030"
    When se valida el archivo en el Paso 2
    Then la fila se marca con estado "ERROR"
    And la observación detalla "Fecha inspección - El valor de fecha no es correcto: 15/10/2030" (MSG-SIT-ERR-040)

  @HU-SIT-007 @penitenciarios @regulatory
  Scenario: Calificación masiva exitosa de alrededor penitenciario
    Given el usuario selecciona "¿Qué vas a actualizar?" = "Alrededor penitenciarios"
    When carga un archivo con valores "SI" y "NO" válidos para 15 sitios
    And ejecuta la validación y confirma la importación en el Paso 3
    Then los 15 sitios actualizan su condición de influencia carcelaria en la ficha técnica
    And se registran los asientos de auditoría con origen "IMPORTACIÓN MASIVA"
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Referencia Visual 01: Paso 1 - Selector de Casuísticas y Carga
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra el selector desplegable "¿Qué vas a actualizar?" con las opciones `change-ubication` ("Leyenda de ubicación") y `alrededor-penitenciarios` ("Alrededor penitenciarios"), botones de descarga de plantilla y catálogos, uploader de archivo y botón "CONTINUAR".

### 8.2 Referencia Visual 02: Paso 2 - Mapeo Dinámico y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra los selectores de columnas mapeadas con opción de deselección ('x'), botón "VERIFICAR Y VALIDAR", botón "EXPORTAR", badge superior de total de errores y grilla con estados `OK` y `ERROR` exponiendo observaciones de coordenadas y ubigeo.

### 8.3 Referencia Visual 03: Paso 3 - Confirmación, Procesamiento Parcial y Persistencia
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra la ejecución tras confirmar en modal `MSG-SIT-CNF-002`, con persistencia exclusiva de filas válidas marcadas con badge verde `ACTUALIZADO CORRECTAMENTE` y omisión de filas con error.

---

## 9. Dependencias Funcionales

- **Dependencias Previas (Upstream):**
  - `HU-SIT-001` (Listado general de Códigos Únicos): Muestra en sus columnas el departamento, provincia y distrito actualizados.
  - `HU-SIT-002` (Ficha Técnica): Consume las coordenadas, ubigeo y alrededor penitenciario en la pestaña "Ubicación".
  - `HU-SIT-005` (Motor Base de Importación Masiva): Provee el asistente en 3 pasos, la carga multipart y el procesamiento por lotes.
  - Dominio `usuarios`: Catálogo de roles para validar el rol `Operaciones`.
- **Impacto Subsecuente (Downstream):**
  - Módulos de Cartografía y Planificación: Consumen las nuevas coordenadas WGS84 para mapas de cobertura y análisis de tráfico.
  - Fiscalización Regulatoria: El flag de alrededor penitenciario regula protocolos de inspección del MTC y el INPE.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional - Cumplido
- [x] Reglas de negocio `RN-SIT-043` a `RN-SIT-048` formalizadas en glosario SSOT.
- [x] Estructura de plantillas de ubicación y alrededor penitenciario acordada con el Product Owner.
- [x] Catálogo de mensajes de error de georreferenciación `MSG-SIT-ERR-032` a `040` validado.
- [x] 3 evidencias visuales As-Is inspeccionadas y enlazadas localmente.
- [x] Criterios BDD Gherkin estructurados cubriendo flujo feliz, fallback de CCPP, errores de ubigeo y calificación penitenciaria.

### Definition of Done (DoD) Funcional - Criterios de Aceptación
- [ ] Selector "¿Qué vas a actualizar?" implementa denegación silenciosa para usuarios sin rol `Operaciones`.
- [ ] Validación numérica estricta de coordenadas WGS84 con punto probada en QA.
- [ ] Validación jerárquica en cascada (departamento -> provincia -> distrito) verificada con catálogo oficial.
- [ ] Fallback espacial de centro poblado operando correctamente cuando la celda está vacía.
- [ ] Inserción de inspecciones técnicas con fuente `'actualizacion_masiva_codigos_unicos'` probada en base de datos.
- [ ] Auditoría atómica con origen `"IMPORTACIÓN MASIVA"` persistida para cada registro.
- [ ] Aprobación formal del Product Owner tras demo en ambiente de Staging.
