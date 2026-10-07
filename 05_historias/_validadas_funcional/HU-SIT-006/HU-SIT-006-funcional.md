---
id: HU-SIT-006
title: "Especificación Funcional: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-037
  - RN-SIT-038
  - RN-SIT-039
  - RN-SIT-040
  - RN-SIT-041
  - RN-SIT-042
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-006 -- Especificación Funcional: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Bounded Context:** `gestion_codigos_unicos`  
> **Módulo:** Códigos Únicos > Importador Masivo (`/uniquecodes/import-masive`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se sincroniza y homologa formalmente la taxonomía del rol de usuario en la declaración funcional acorde a los roles operativos del sistema (`Operaciones`, `Reubicador`, `Desmontador`, `Regulatorio`, `Implementador`, `Administrador`) y las capacidades específicas del ciclo de vida. Resto de secciones preservadas íntegramente.  

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Las 6 casuísticas especializadas de ciclo de vida](#22-las-6-casuísticas-especializadas-de-ciclo-de-vida)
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

**Como** Usuario autenticado con rol `Operaciones`, `Reubicador`, `Desmontador`, `Regulatorio`, `Implementador` o `Administrador` que cuente con las capacidades específicas del ciclo de vida (`Edit estado sitio`, `Edit operatividad sitio`, `Edit fecha baja sitio`, `Edit fecha trafico`, `Edit Codigo anterior`),  
**Quiero** Actualizar en bloque la situación operativa, fechas clave de ciclo de vida (baja, tráfico, master plan), correlación histórica de reubicaciones y nombres de estación de múltiples códigos únicos mediante la carga de archivos estructurados (Excel `.xlsx` o `.csv`), aplicando validaciones cruzadas de consistencia semántica antes de su persistencia,  
**Para** Garantizar la consistencia operativa y regulatoria del parque de sitios a nivel nacional, sincronizar estados reales de cese o reactivación de tráfico, aplicar reglas de infraestructura móvil sin recurrir a ediciones manuales propensas a error, y salvaguardar la integridad de la bitácora de auditoría histórica.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
El motor base de importación masiva (`HU-SIT-005`) implementó el asistente interactivo de tres pasos (Wizard) y las reglas transversales de carga y tolerancia a fallos. Sin embargo, la gestión del ciclo de vida de la red exige aplicar lógicas de negocio altamente especializadas para seis casuísticas críticas del selector "¿Qué vas a actualizar?".

Cada casuística atiende una fase puntual del ciclo de vida de los sitios, desde su denominación y planificación prospectiva, pasando por la correlación genealógica entre sitios desmantelados y reubicados, hasta la declaración de baja administrativa y el apagado automático de su disponibilidad operativa.

### 2.2 Las 6 casuísticas especializadas de ciclo de vida

#### Casuística 1: "Estado y operatividad global"
* **Rol requerido:** `Operaciones`
* **Columnas de la plantilla:** `Codigo Unico`, `Estado Global` (1 = Activo, 0 = Inactivo), `Operatividad Global` (1 = Operativo, 0 = Inoperativo), `fecha baja sitio` (d/m/Y o vacío), `Tipo inspeccion` (opcional según catálogo) y `Fecha inspeccion` (opcional, entre 01/01/1990 y fecha actual).
* **Comportamiento:** Concilia la condición administrativa con la disponibilidad técnica. Un sitio inactivo no puede estar operativo y exige obligatoriamente fecha de baja. Un sitio activo exige fecha de baja vacía tanto en el archivo como en el sistema.

#### Casuística 2: "Fecha de baja de sitio"
* **Permiso requerido:** `Edit fecha baja sitio`
* **Columnas de la plantilla:** `Codigo Unico`, `fecha baja sitio` (fecha válida `d/m/Y` o texto literal `'NULL'`).
* **Comportamiento:** 
  - Si es fecha válida: Exige requerimiento trunco o finalizado en Capa Móvil y apaga automáticamente el Estado Global a Inactivo y la Operatividad a Inoperativo.
  - Si es `'NULL'` (reversión de baja): Se prohíbe si el código fue reubicado. En familias de códigos similares, solo el código principal (`parent=true`) puede revertir la baja.

#### Casuística 3: "Última fecha de tráfico"
* **Permiso requerido:** `Edit fecha trafico`
* **Columnas de la plantilla:** `Codigo Unico`, `Última fecha tráfico` (fecha válida `d/m/Y` o `'NULL'`).
* **Comportamiento:** Permite actualizar masivamente la fecha de tráfico de la red. Resuelve duplicidades en el archivo aplicando desduplicación inteligente: si un código se repite con fechas distintas, toma determinísticamente la más reciente (`max(fecha)`). Si es `'NULL'`, blanquea el atributo. Actualiza reactivamente el badge de tráfico móvil en la grilla principal ($\le 90$ días = verde).

#### Casuística 4: "Código anterior y reubicado"
* **Rol requerido:** `Reubicador`
* **Columnas de la plantilla:** `Codigo Unico`, `Codigo Anterior`, `Codigo Reubicado`.
* **Comportamiento:** Establece la genealogía de reubicaciones evitando bucles y colisiones. Prohíbe autorreferencia (el código anterior o reubicado no puede ser el mismo sitio), duplicidad en la misma columna del archivo y reutilización de códigos ya asociados en el sistema. Excluye sitios nacidos de B&S.

#### Casuística 5: "Fecha de master plan"
* **Rol requerido:** `Despliegue`
* **Columnas de la plantilla:** `Codigo Unico` (o Código de Seguimiento BYS), `fecha master plan` (fecha `d/m/Y` o `'null'`).
* **Comportamiento:** Planificación prospectiva con identificación dual: admite búsqueda por Código Único o por Código de Seguimiento de B&S. Permite registrar fechas futuras a partir de `01/01/1990`.

#### Casuística 6: "Nombre de estación"
* **Permiso requerido:** `Edit Nombre estacion`
* **Columnas de la plantilla:** `Codigo Unico`, `nombre estacion`.
* **Comportamiento:** Normaliza la denominación oficial aplicando trim de espacios y mayúsculas, garantizando unicidad en todo el inventario activo.

### 2.3 Delimitación estricta de alcance
* **Incluido:** Validaciones semánticas especializadas para las 6 casuísticas, filtrado silencioso en interfaz por permisos RBAC, soporte de roles múltiples en sesión, desduplicación heurística de tráfico, identificación dual en master plan, procesamiento parcial seguro y bitácora atómica de auditoría con origen `"IMPORTACIÓN MASIVA"`.
* **Excluido:** Creación de nuevos Códigos Únicos, actualización de atributos estructurales de torres o predios (cubiertos en `HU-SIT-005` y módulos posteriores), reversión de baja en códigos similares no principales y eliminación física de registros.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código de Regla | Nombre Canónico | Tipo | Comportamiento Funcional Esperado |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-037`** | Consistencia Estado y Operatividad | Validación | Si Estado = 0, fuerza Operatividad = 0 (`MSG-SIT-ERR-022`) y exige fecha de baja (`MSG-SIT-ERR-020`). Si Estado = 1, fecha de baja debe venir vacía en archivo (`MSG-SIT-ERR-020`) y en sistema (`MSG-SIT-ERR-021`). En Capa Móvil exige requerimiento trunco/finalizado (`MSG-SIT-ERR-019`). Fecha inspección entre 1990 y hoy. |
| **`RN-SIT-038`** | Reversión Condicional de Baja | Validación | Reversión mediante `'NULL'` se prohíbe si el código fue reubicado (`MSG-SIT-ERR-024`). En códigos similares, solo el código principal (`parent=true`) puede revertir la baja (`MSG-SIT-ERR-023`). |
| **`RN-SIT-039`** | Cascada Automática por Baja | Cascada | Asignar fecha de baja conmuta automáticamente el Estado Global a Inactivo (0) y la Operatividad a Inoperativo (0). En Capa Móvil exige requerimiento trunco o finalizado (`MSG-SIT-ERR-019`). |
| **`RN-SIT-040`** | Desduplicación Inteligente de Tráfico | Algoritmo | Si el mismo código viene repetido en el archivo, se selecciona automáticamente la fecha más reciente (`max(fecha)`). Si viene `'NULL'`, blanquea el campo. Procesa en bloques de 500 filas. |
| **`RN-SIT-041`** | Anti-Colisión en Reubicaciones | Validación | Prohíbe autorreferencia (`MSG-SIT-ERR-027`/`030`), repetición en columna (`MSG-SIT-ERR-026`/`029`) y reutilización de códigos ya enlazados (`MSG-SIT-ERR-025`/`028`). Excluye sitios BYS (`MSG-SIT-ERR-014`). |
| **`RN-SIT-042`** | Identificación Dual en Master Plan | Búsqueda | Admite Código Único o Código de Seguimiento BYS (`MSG-SIT-ERR-031` si no existe). Admite fechas futuras $\ge 01/01/1990$ y blanqueo con `'null'`. |
| **`RN-SIT-005`** | Control RBAC y Denegación Silenciosa | Seguridad | El combo "¿Qué vas a actualizar?" solo muestra las opciones autorizadas para los roles/permisos del usuario. Admite asignación múltiple de roles combinables. Backend responde 403 Forbidden. |
| **`RN-SIT-006`** | Unicidad de Nombre de Estación | Validación | Valida que el nombre de estación no colisione con otro sitio activo del inventario (`MSG-SIT-ERR-007`). |
| **`RN-SIT-032`** | Existencia en Inventario Activo | Validación | Todo Código Único debe existir en inventario activo. Códigos inexistentes o de BYS emiten `MSG-SIT-ERR-014`. |
| **`RN-SIT-033`** | Validación Estricta contra Catálogos | Validación | Valores de texto (ej. tipo inspección) deben coincidir exactamente con catálogos oficiales (`MSG-SIT-ERR-015`). |
| **`RN-SIT-034`** | Obligatoriedad de Identificadores | Validación | `Codigo Unico` y campos clave por casuística son obligatorios (`MSG-SIT-ERR-016`). |
| **`RN-SIT-035`** | Procesamiento Parcial Seguro | Tolerancia a Fallos | Persistencia exclusiva de filas con estado previo `OK`. Filas con `ERROR` se omiten automáticamente sin abortar el lote. |
| **`RN-SIT-036`** | Auditoría Integral Obligatoria | Auditoría | Todo cambio masivo registra bitácora atómica indicando usuario, timestamp y canal `"IMPORTACIÓN MASIVA"`. Falla aborta guardado con `MSG-SIT-ERR-013`. |
| **`RN-GLO-002`** | Seguridad en Capa de Sesión | Seguridad | Petición respaldada por token JWT Bearer con claims de rol verificados. |

### Catálogo de Mensajes de la Historia

| Código | Tipo | Mensaje Oficial | Disparador Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-003`** | Éxito | `Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros.` | Confirmación final tras persistir registros válidos en Paso 3. |
| **`MSG-SIT-CNF-002`** | Confirmación | `¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario.` | Diálogo modal previo a la ejecución en Paso 3. |
| **`MSG-SIT-ERR-014`** | Error | `No se pudo procesar ya que no existe o pertenece a BYS.` | Código inexistente o perteneciente a B&S en inventario activo. |
| **`MSG-SIT-ERR-019`** | Error | `Estado global del sitio: revise el estado de requerimiento de alta(capa movil) la fecha de baja de sitio o reubicación` | Inconsistencia en requerimiento de alta móvil ante baja de sitio. |
| **`MSG-SIT-ERR-020`** | Error | `Estado global del sitio: revise la fecha de baja de sitio en el template` | Sitio inactivo sin fecha de baja en archivo, o sitio activo con fecha provista. |
| **`MSG-SIT-ERR-021`** | Error | `Estado global del sitio: revise la fecha de baja de sitio en el sistema` | Intento de activar sitio que ya posee fecha de baja en inventario. |
| **`MSG-SIT-ERR-022`** | Error | `Operatividad global del sitio: revise el estado y la operatividad del sitio` | Intento de registrar sitio inactivo con operatividad operativa. |
| **`MSG-SIT-ERR-023`** | Error | `El codigo unico tiene codigos unicos similares pero este codigo no es el codigo unico principal` | Intento de revertir baja en código hijo similar sin ser el principal. |
| **`MSG-SIT-ERR-024`** | Error | `Revise si el codigo único ha sido reubicado` | Intento de revertir baja en un código que ya fue reubicado. |
| **`MSG-SIT-ERR-025`** | Error | `Codigo unico anterior ya esta asociado a un codigo unico en el sistema ` | Código anterior ya vinculado previamente en el inventario. |
| **`MSG-SIT-ERR-026`** | Error | `Codigo unico anterior repetido en la columna` | Mismo código anterior aparece duplicado en el archivo cargado. |
| **`MSG-SIT-ERR-027`** | Error | `Codigo unico es el mismo que el codigo unico anterior, porfavor corrija` | Autorreferencia: Código Único idéntico a Código Anterior. |
| **`MSG-SIT-ERR-028`** | Error | `Codigo unico reubicado ya esta asociado a un codigo unico anterior en el sistema ` | Código reubicado ya asociado como código anterior en inventario. |
| **`MSG-SIT-ERR-029`** | Error | `Codigo unico reubicado repetido en la columna` | Mismo código reubicado aparece duplicado en el archivo cargado. |
| **`MSG-SIT-ERR-030`** | Error | `Codigo unico es el mismo que el codigo unico reubicado, porfavor corrija` | Autorreferencia: Código Único idéntico a Código Reubicado. |
| **`MSG-SIT-ERR-031`** | Error | `Codigo seguimiento - No procesado ya que no existe el codigo de seguimiento` | Búsqueda por código de seguimiento BYS no hallado en inventario. |
| **`MSG-SIT-ERR-007`** | Error | `El nombre de estación o código único ya se encuentra registrado en el inventario.` | Colisión de nombre de estación contra otro sitio activo. |
| **`MSG-SIT-ERR-013`** | Error | `No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario.` | Falla transaccional en la bitácora inmutable. |
| **`MSG-SIT-INF-005`** | Informativo | `Archivo procesado.` | Notificación Toast al ingresar exitosamente al Paso 2. |
| **`MSG-SIT-INF-006`** | Informativo | `Tabla de resultados: Cantidad de errores: {total_errores}.` | Badge numérico superior destacado con resumen de inconsistencias. |

---

## 4. Flujo Operativo y Proceso End-to-End

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario en Módulo Importador Masivo"]) --> EvaluaRBAC{"¿Qué roles y permisos<br>posee el usuario?"}
    
    EvaluaRBAC --> FiltroCombo["Paso 1: Selector '¿Qué vas a actualizar?' filtra silenciosamente opciones no autorizadas"]
    FiltroCombo --> SeleccionaCasuistica["Usuario escoge una de las 6 casuísticas autorizadas"]
    
    SeleccionaCasuistica --> CargaArchivo["Descarga plantilla oficial y carga archivo .xlsx / .csv"]
    CargaArchivo --> ClicContinuar["Usuario presiona 'CONTINUAR'"]
    
    ClicContinuar --> Paso2["Paso 2: Toast 'Archivo procesado' y mapeo de columnas"]
    Paso2 --> ClicValidar["Usuario presiona 'VERIFICAR Y VALIDAR'"]
    
    ClicValidar --> MotorSemantico["Validación Semántica según Casuística (RN-SIT-037 a 042)"]
    MotorSemantico --> EvaluaResultados["Genera grilla de resultados con estados OK y ERROR"]
    
    EvaluaResultados --> DespliegaBadge["Muestra badge: Cantidad de errores [N]"]
    DespliegaBadge --> Paso3["Paso 3: Habilita 'Confirmar e iniciar importación'"]
    
    Paso3 --> ClicConfirmar["Usuario presiona 'CONFIRMAR Y COMENZAR IMPORTACIÓN'"]
    ClicConfirmar --> ModalConfirmacion["Modal MSG-SIT-CNF-002 con total de sitios válidos"]
    
    ModalConfirmacion --> UsuarioConfirma{"¿Usuario confirma acción?"}
    UsuarioConfirma -- "No" --> CierraModal["Permanece en Paso 3"]
    
    UsuarioConfirma -- "Sí" --> ProcesaParcial["Persistencia Parcial Segura: procesa solo filas OK (RN-SIT-035)"]
    ProcesaParcial --> CascadaEstados["Aplica cascadas (apagado por baja, recalculo tráfico, etc.)"]
    CascadaEstados --> InsertaAuditoria["Inserta bitácora atómica con origen 'IMPORTACIÓN MASIVA' (RN-SIT-036)"]
    
    InsertaAuditoria --> ActualizaGrillaFinal["Grilla marca filas conformes como 'ACTUALIZADO CORRECTAMENTE'"]
    ActualizaGrillaFinal --> EmiteToastExito["Emite MSG-SIT-SUC-003: Importación masiva completada"]
    EmiteToastExito --> FinExito(["🟢 Fin: Inventario Actualizado y Auditado"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Paso 1: "Importar archivo" con Filtrado RBAC Dinámico
- Asistente guiado en 3 pestañas horizontales.
- Selector **"¿Qué vas a actualizar?"** implementa denegación silenciosa:
  - Opción *"Estado y operatividad global"* visible solo con rol `Operaciones`.
  - Opción *"Fecha de baja de sitio"* visible solo con permiso `Edit fecha baja sitio`.
  - Opción *"Última fecha de tráfico"* visible solo con permiso `Edit fecha trafico`.
  - Opción *"Código anterior y reubicado"* visible solo con rol `Reubicador`.
  - Opción *"Fecha de master plan"* visible solo con rol `Despliegue`.
  - Opción *"Nombre de estación"* visible solo con permiso `Edit Nombre estacion`.
- Botones superiores **"DESCARGAR CATALOGOS"** y **"DESCARGAR PLANTILLA BASE"**.
- Componente de subida de archivo `.xlsx`/`.csv` con botón de selección y botón primario **"CONTINUAR"**.

### 5.2 Paso 2: "Verificar y validar" con Mapeo y Observaciones Semánticas
- Toast informativo al ingresar: *"Archivo procesado."* (`MSG-SIT-INF-005`).
- Mapeo dinámico de columnas específicas según la casuística seleccionada.
- Botones de acción: **"VERIFICAR Y VALIDAR"** (primario) y **"EXPORTAR"** (secundario).
- Badge destacado superior derecho en rojo: *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`).
- Grilla de resultados paginada (10 filas por defecto) con columnas:
  - `Codigo Unico`: Texto en negrita.
  - `Estado`: Badge semántico verde `OK` o rojo `ERROR`.
  - `Observación`: Texto explicativo con la causa oficial del rechazo (`MSG-SIT-ERR-019` a `031`).

### 5.3 Paso 3: "Confirmar e iniciar importación" con Auditoría
- Botón primario **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**.
- Modal de confirmación `MSG-SIT-CNF-002` detallando el número exacto de registros válidos a impactar.
- Al confirmar:
  - Registros válidos se persisten y conmutan su badge a verde `ACTUALIZADO CORRECTAMENTE`.
  - Registros erróneos se conservan con badge rojo `ERROR` y su observación original.
  - Emisión de notificación Toast de éxito: `MSG-SIT-SUC-003`.
- Botón **"EXPORTAR"** disponible para descargar el resumen consolidado de ejecución.

### 5.4 Reflejo en Grilla Principal (`HU-SIT-001`) y Ficha Técnica (`HU-SIT-002`)
- **Grilla Principal:** Los badges de `Estado` (Activo/Inactivo), `Operatividad` (Operativo/Inoperativo) y `Tráfico` (Verde si $\le 90$ días) se sincronizan de inmediato. La columna `Estación` refleja el nuevo nombre.
- **Ficha Técnica:** Pestaña "Información Básica" muestra la situación operativa actualizada, fechas clave y códigos de reubicación enlazados.
- **Log de Auditoría:** Muestra las filas modificadas con fecha, hora, usuario en sesión, campos anteriores vs. nuevos y origen `"IMPORTACIÓN MASIVA"`.

---

## 6. Posibles Escenarios Operativos

| ID Escenario | Casuística | Casuística en Archivo | Comportamiento en Paso 2 | Comportamiento en Paso 3 |
| :--- | :--- | :--- | :--- | :--- |
| **ESC-01** | Estado y Operatividad | Archivo contiene un sitio con `Estado=0` (Inactivo) y `Operatividad=1` (Operativo) | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-022`. | Fila omitida. El sitio no se actualiza en base de datos. |
| **ESC-02** | Fecha de Baja | Asigna fecha válida a sitio con requerimiento trunco en Capa Móvil | Fila marcada con `OK`. | Actualiza fecha de baja y conmuta automáticamente Estado=0 y Operatividad=0 (`RN-SIT-039`). |
| **ESC-03** | Fecha de Baja | Carga `'NULL'` para revertir baja en un código similar hijo (`parent=false`) | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-023`. | Fila omitida. Se preserva la fecha de baja en el inventario. |
| **ESC-04** | Tráfico Móvil | Archivo contiene el código `LI07395` en 3 filas con fechas distintas | Algoritmo desduplica determinísticamente seleccionando `max(fecha)`. Fila única en `OK`. | Se persiste la fecha más reciente y se recalcula el badge de tráfico (`RN-SIT-040`). |
| **ESC-05** | Reubicación | Columna `Codigo Anterior` presenta un código ya vinculado a otro sitio | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-025`. | Fila omitida para proteger la topología genealógica. |
| **ESC-06** | Master Plan | Fila utiliza Código de Seguimiento BYS inexistente en inventario | Fila marcada con `ERROR` y observación `MSG-SIT-ERR-031`. | Fila omitida de la actualización. |

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

  Background:
    Given un usuario autenticado con roles y permisos específicos para ciclo de vida de sitios
    And se ubica en el módulo "/uniquecodes/import-masive" en el Paso 1

  @HU-SIT-006 @smoke @happy_path
  Scenario: Actualización masiva exitosa de Estado y Operatividad global
    Given el usuario posee el rol "Operaciones" y selecciona "¿Qué vas a actualizar?" = "Estado y operatividad global"
    When carga el archivo "estados_lote_operaciones.xlsx" con 30 registros
    And pulsa el botón "CONTINUAR"
    Then el sistema avanza al Paso 2 con el toast "Archivo procesado." (MSG-SIT-INF-005)
    When pulsa "VERIFICAR Y VALIDAR"
    Then el sistema valida la coherencia entre Estado y Operatividad (RN-SIT-037)
    And muestra 28 registros en estado "OK" y 2 en estado "ERROR"
    When avanza al Paso 3 y confirma la importación en el modal MSG-SIT-CNF-002
    Then se actualizan en base de datos los 28 sitios válidos y se omiten los 2 erróneos
    And cada sitio válido registra su asiento de auditoría con origen "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se despliega la notificación Toast MSG-SIT-SUC-003

  @HU-SIT-006 @validation @negative
  Scenario: Rechazo de reversión de baja para código no principal en códigos similares
    Given el usuario posee el permiso "Edit fecha baja sitio" y selecciona "Fecha de baja de sitio"
    When carga un archivo con el código "LI00045" con fecha "NULL" para revertir la baja
    And el sitio "LI00045" posee códigos similares pero no es el código principal (parent=false)
    And pulsa "VERIFICAR Y VALIDAR" en el Paso 2
    Then la fila se marca con estado "ERROR"
    And la observación detalla "El codigo unico tiene codigos unicos similares pero este codigo no es el codigo unico principal" (MSG-SIT-ERR-023)

  @HU-SIT-006 @cascade @lifecycle
  Scenario: Cascada automática de apagado por asignación de fecha de baja
    Given el usuario selecciona "Fecha de baja de sitio" y carga fecha válida "15/10/2026" para el sitio "LI01044"
    When se ejecuta la importación en el Paso 3
    Then el sitio "LI01044" actualiza su fecha de baja a "15/10/2026"
    And su Estado Global se conmuta automáticamente a "Inactivo" (0)
    And su Operatividad Global se conmuta automáticamente a "Inoperativo" (0) (RN-SIT-039)

  @HU-SIT-006 @deduplication @traffic
  Scenario: Desduplicación inteligente por fecha máxima en última fecha de tráfico
    Given el usuario con permiso "Edit fecha trafico" selecciona "Última fecha de tráfico"
    When el archivo incluye el código "LI07395" en 3 filas con fechas "10/08/2026", "02/09/2026" y "25/07/2026"
    Then en el Paso 2 el sistema desduplica el código seleccionando "02/09/2026" (RN-SIT-040)
    And muestra una única fila en estado "OK" para "LI07395" con dicha fecha máxima

  @HU-SIT-006 @anticollision @reubicacion
  Scenario: Restricción anti-colisión en código anterior repetido en la columna
    Given el usuario con rol "Reubicador" selecciona "Código anterior y reubicado"
    When el archivo contiene el mismo "Codigo Anterior" en dos filas para códigos únicos distintos
    Then ambas filas son marcadas con estado "ERROR" en el Paso 2
    And la observación indica "Codigo unico anterior repetido en la columna" (MSG-SIT-ERR-026)

  @HU-SIT-006 @security @rbac
  Scenario: Denegación silenciosa de casuística en interfaz por falta de rol
    Given un usuario que no cuenta con el rol "Reubicador"
    When accede al selector "¿Qué vas a actualizar?" en el Paso 1
    Then la opción "Código anterior y reubicado" no aparece visible en la lista desplegable (RN-SIT-005)
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Referencia Visual 01: Paso 1 - Selector de Casuísticas y Carga
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra el selector desplegable "¿Qué vas a actualizar?" con las opciones de ciclo de vida (`change-situation-site`, `fecha-baja-sitio`, `last-trafic-date`, `uniquecode-before`, `fecha-master-plan`, `edit-nombre-estacion`), botones de descarga de plantilla y catálogos, uploader de archivo y botón "CONTINUAR".

### 8.2 Referencia Visual 02: Paso 2 - Mapeo Dinámico y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra los selectores de columnas mapeadas con opción de deselección ('x'), botón "VERIFICAR Y VALIDAR", botón "EXPORTAR", badge superior de total de errores y grilla con estados `OK` y `ERROR` exponiendo observaciones semánticas de rechazo.

### 8.3 Referencia Visual 03: Paso 3 - Confirmación, Procesamiento Parcial y Persistencia
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Descripción Funcional:** Muestra la ejecución tras confirmar en modal `MSG-SIT-CNF-002`, con persistencia exclusiva de filas válidas marcadas con badge verde `ACTUALIZADO CORRECTAMENTE` y omisión tolerante de filas con error.

### 8.4 Referencia Visual 04: Asignación Múltiple de Roles de Usuario (RBAC)
* **Archivo local:** [`assets/asignacion_multiple_roles_usuario.png`](assets/asignacion_multiple_roles_usuario.png)  
* **Descripción Funcional:** Muestra la asignación múltiple de roles y permisos en el módulo de seguridad mediante chips (`Operaciones`, `Reubicador`, `Despliegue`, etc.), ratificando que los permisos son acumulativos y combinables en sesión.

---

## 9. Dependencias Funcionales

- **Dependencias Previas (Upstream):**
  - `HU-SIT-001` (Listado general de Códigos Únicos): Provee el catálogo de sitios donde se visualizan los atributos actualizados.
  - `HU-SIT-002` (Ficha Técnica): Consume los atributos actualizados en sus fieldsets de situación y reubicación.
  - `HU-SIT-005` (Motor Base de Importación Masiva): Provee el Wizard de 3 pasos, el motor multipart y la lógica base de chunks.
  - Dominio `usuarios`: Catálogo de roles (`Operaciones`, `Reubicador`, `Despliegue`) y permisos granulares.
- **Impacto Subsecuente (Downstream):**
  - Módulos de Planificación y B&S: Sincronizan las fechas de baja y master plan para suspender o activar actividades de campo.
  - Auditoría Transaccional (`HU-SIT-004`): Las bitácoras reflejan los cambios con canal `"IMPORTACIÓN MASIVA"`.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional - Cumplido
- [x] Reglas de negocio `RN-SIT-037` a `RN-SIT-042` formalizadas en glosario SSOT.
- [x] Matriz de las 6 casuísticas con columnas, obligatoriedad y roles RBAC acordada con el Product Owner.
- [x] Catálogo de mensajes de error `MSG-SIT-ERR-019` a `031` validado sin textos libres.
- [x] 4 evidencias visuales As-Is inspeccionadas y enlazadas localmente.
- [x] Criterios BDD Gherkin estructurados cubriendo flujo feliz, cascadas de baja, desduplicación y anti-colisión.

### Definition of Done (DoD) Funcional - Criterios de Aceptación
- [ ] Selector "¿Qué vas a actualizar?" implementa denegación silenciosa por permisos RBAC en Angular 17.
- [ ] Validaciones semánticas de consistencia (Estado vs Operatividad vs Baja) verificadas en pruebas QA.
- [ ] Cascada de apagado automático por fecha de baja operando en base de datos.
- [ ] Algoritmo de desduplicación temporal de tráfico (`max(fecha)`) verificado en lotes con registros duplicados.
- [ ] Reglas anti-colisión de reubicaciones (autorreferencia y duplicidad) probadas con casos negativos.
- [ ] Auditoría atómica con origen `"IMPORTACIÓN MASIVA"` verificada en tabla de bitácora.
- [ ] Aprobación formal del Product Owner tras demo en ambiente de Staging.
