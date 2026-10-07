---
id: HU-SIT-009
title: "Especificación Funcional: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-056
  - RN-SIT-057
  - RN-SIT-058
  - RN-SIT-059
  - RN-SIT-060
  - RN-SIT-061
  - RN-SIT-062
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-009 -- Especificación Funcional: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, Gestores de Despliegue Móvil y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Bounded Context:** `gestion_codigos_unicos`  
> **Módulo:** Códigos Únicos > Submódulo Importador Masivo (`/uniquecodes/import-masive`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-07  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario en Sección 1 conforme a los roles operativos del sistema (Implementador/Despliegue, Planning, Operaciones, Administrador) autorizados para la administración masiva de hitos de obra, P.E.S., truncos y leyendas de estación según matriz RBAC. Resto de secciones preservadas íntegramente.

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Casuística de ciclo de vida de despliegue](#22-casuística-de-ciclo-de-vida-de-despliegue)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Actores, Perfiles y Matriz de Permisos (RBAC)](#3-actores-perfiles-y-matriz-de-permisos-rbac)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
  - [4.1 Diagrama de Flujo de Negocio (Mermaid)](#41-diagrama-de-flujo-de-negocio-mermaid)
  - [4.2 Paso a Paso Detallado en el Asistente en 3 Pasos](#42-paso-a-paso-detallado-en-el-asistente-en-3-pasos)
- [5. Comportamiento Detallado de Interfaz de Usuario (UI/UX)](#5-comportamiento-detallado-de-interfaz-de-usuario-uiux)
  - [5.1 Paso 1: Selector y Descarga de Recursos](#51-paso-1-selector-y-descarga-de-recursos)
  - [5.2 Paso 2: Mapeo y Grilla de Validación](#52-paso-2-mapeo-y-grilla-de-validación)
  - [5.3 Paso 3: Confirmación y Persistencia Parcial](#53-paso-3-confirmación-y-persistencia-parcial)
  - [5.4 Impacto en Grilla Principal (HU-SIT-001) y Ficha Técnica (HU-SIT-002)](#54-impacto-en-grilla-principal-hu-sit-001-y-ficha-técnica-hu-sit-002)
- [6. Matriz de Datos y Estructura de la Plantilla Leyenda de Estación](#6-matriz-de-datos-y-estructura-de-la-plantilla-leyenda-de-estación)
- [7. Catálogo de Reglas de Negocio Aplicables](#7-catálogo-de-reglas-de-negocio-aplicables)
- [8. Catálogo Oficial de Mensajería y Notificaciones](#8-catálogo-oficial-de-mensajería-y-notificaciones)
- [9. Criterios de Aceptación (Gherkin BDD para QA)](#9-criterios-de-aceptación-gherkin-bdd-para-qa)
- [10. Evidencias Visuales de Referencia (As-Is)](#10-evidencias-visuales-de-referencia-as-is)
- [11. Trazabilidad, Dependencias y Quality Gates](#11-trazabilidad-dependencias-y-quality-gates)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Implementador` (o `Despliegue Implementador`), `Planning`, `Operaciones` o `Administrador` facultado para la administración masiva de hitos de obra, puesta en servicio (P.E.S.), truncos y leyendas de estación,  
**Quiero** Importar en bloque archivos estructurados (Excel `.xlsx` o `.csv`) para actualizar masivamente el estado de requerimiento de alta de despliegue, la Fecha Inicial de Puesta en Servicio (PES), la Fecha de Trunco y los datos de inspección técnica de múltiples códigos únicos en una única operación de lote,  
**Para** Alinear la entrada en operación comercial de las estaciones celulares con el inventario oficial, formalizar el cierre o desistimiento de proyectos de despliegue en campo, certificar la puesta en servicio ante las áreas de Operaciones y Mantenimiento, y evitar inconsistencias de sitios activos que mantengan proyectos truncos pendientes.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
La expansión de red celular requiere coordinar hitos constructivos, instalaciones de radio y formalizaciones de encendido comercial entre las áreas de Despliegue, Operaciones y Mantenimiento. Cuando una estación celular concluye su instalación física e inicia la radiación de tráfico comercial, se requiere registrar formalmente su hito de Puesta en Servicio (PES). De manera análoga, si un proyecto de despliegue es cancelado, desestimado por inviabilidad técnica o rechazado municipalmente, debe asentarse formalmente la condición de Trunco de Implementación o Trunco en Búsqueda y Saneamiento (BYS).

Efectuar estas actualizaciones sitio por sitio mediante la ficha técnica individual genera retrasos en la regularización masiva de proyectos concluidos e inconsistencias en los reportes ejecutivos de cobertura. Esta historia implementa la lógica de negocio y validación de coherencia de ciclo de vida para la opción **"Leyenda de estación"** del selector masivo (`HU-SIT-005`).

### 2.2 Casuística de ciclo de vida de despliegue

#### Casuística: "Leyenda de estación"
* **Rol requerido:** `Despliegue` (o `Administrador` con control total).
* **Columnas de la plantilla:** `Código Único`, `Estado de Requerimiento de Alta`, `Fecha Puesta en Servicio (PES)`, `Fecha Trunco`, `Tipo de Inspección`, `Fecha de Inspección`.
* **Comportamiento Funcional:**
  1. **Precondición de Estación Celular:** El sitio debe contar con al menos una estación celular física (EBC o HBTS) registrada en el inventario. Sitios sin estaciones vinculadas o que pertenezcan al flujo preliminar de Búsqueda y Saneamiento (BYS) son rechazados.
  2. **Transición a "Finalizado Implementación":**
     - Es mandatorio registrar una Fecha Puesta en Servicio (PES) válida.
     - Se prohíbe ingresar o mantener registrada una Fecha Trunco previa o en archivo.
     - Certifica que la obra civil e instalación de radio está concluida y radiando tráfico comercial.
  3. **Transición a "Trunco Implementación" o "Trunco BYS":**
     - Es mandatorio registrar una Fecha Trunco válida.
     - Se prohíbe ingresar una Fecha Puesta en Servicio.
     - Si el sitio ya registraba previamente una Fecha PES en el inventario, se bloquea la transición a trunco (salvo anulación explícita previa con `'NULL'`).
     - Si el sitio registra una Fecha de Baja Global previa en el inventario, se bloquea la operación para evitar sobreescritura de desmantelamientos.
  4. **Estados de Despliegue Iniciales o En Curso (Diseño, Obras, etc.):**
     - No se permite consignar ni Fecha PES ni Fecha Trunco activas, garantizando que fases intermedias no ostenten hitos terminales anticipados.
  5. **Inspección Técnica Asociada:**
     - Si se actualiza el estado de requerimiento o las fechas de servicio/trunco, los campos Tipo de Inspección y Fecha de Inspección son estrictamente mandatorios para avalar técnicamente el cambio.

### 2.3 Delimitación estricta de alcance
* **Incluido:** Validaciones cruzadas de ciclo de vida de despliegue (PES vs. Trunco), verificación de presencia de estación celular física, control de bajas previas, validación de inspección técnica en rango temporal 1990-hoy, procesamiento tolerante a fallos de registros conformes y bitácora atómica de auditoría con origen `"IMPORTACIÓN MASIVA"`.
* **Excluido:** Creación de nuevos códigos únicos (alcance de `HU-SIT-003`), actualización de características de torres o alturas (alcance de `HU-SIT-005` "Leyenda de torre"), actualización de coordenadas geográficas o límites penitenciarios (alcance de `HU-SIT-007`), contratos inmobiliarios (alcance de `HU-SIT-008`), y desmantelamiento físico de equipos (alcance de `HU-SIT-006`).

---

## 3. Actores, Perfiles y Matriz de Permisos (RBAC)

El acceso a la opción "Leyenda de estación" se rige estrictamente por la matriz oficial de seguridad y roles institucionales (`RN-SIT-005`):

| Rol / Perfil RBAC | Opción Habilitada en Selector | Permisos Asociados | Comportamiento en Pantalla |
| :--- | :--- | :--- | :--- |
| **Rol `Despliegue`** | Opción "Leyenda de estación" | `IMPORTADOR_MASIVO_DESPLIEGUE`, `EDIT_HITOS_DESPLIEGUE` | Visualiza y selecciona la opción "Leyenda de estación" en el selector "¿Qué vas a actualizar?". Permite la descarga de la plantilla y la ejecución del wizard. |
| **Rol `Operaciones`** (sin Despliegue) | Ninguna de Despliegue | `IMPORTADOR_MASIVO_OPERACIONES` | La opción "Leyenda de estación" no aparece en el menú desplegable (denegación silenciosa en frontend). |
| **Rol `Administrador`** | Todas las opciones del importador | Control total | Acceso sin restricciones a todas las casuísticas del importador masivo. |
| **Usuario sin Rol Autorizado** | Ninguna opción | Ninguno | Acceso denegado en navegación y bloqueo con error de autorización en backend. |

---

## 4. Flujo Operativo y Proceso End-to-End

### 4.1 Diagrama de Flujo de Negocio (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor accede a Importador Masivo"]) --> P1["Paso 1: Selector ¿Qué vas a actualizar?"]
    P1 --> EvalRBAC{"¿Posee Rol Despliegue?"}
    EvalRBAC -- "No" --> Denegacion["Opción Leyenda de estación oculta en selector"]
    EvalRBAC -- "Sí" --> MuestraOpcion["Muestra opción Leyenda de estación"]

    MuestraOpcion --> DescargaP1["Descarga Plantilla Base / Catálogos de Despliegue"]
    DescargaP1 --> CargaArchivo["Gestor adjunta archivo .xlsx o .csv y pulsa CONTINUAR"]
    CargaArchivo --> ValSintaxis{"¿Archivo válido y con registros?"}
    ValSintaxis -- "No" --> ErrArchivo["Muestra notificación de error y detiene avance"]
    ValSintaxis -- "Sí" --> P2["Paso 2: Mapeo de Columnas y Grilla de Validación"]

    P2 --> BotonValidar["Gestor pulsa VERIFICAR Y VALIDAR"]
    BotonValidar --> ValPrecondicion{"¿Código existe y tiene estación celular?"}
    ValPrecondicion -- "No existe o es BYS" --> ErrNoExiste["Marca ERROR: MSG-SIT-ERR-014 o 041"]
    ValPrecondicion -- "Sin estación celular" --> ErrNoEstacion["Marca ERROR: MSG-SIT-ERR-050"]
    ValPrecondicion -- "Conforme" --> ValHitos{"¿Coherencia de Estado vs Fechas PES / Trunco?"}

    ValHitos -- "Finalizado sin PES o con Trunco" --> ErrFinalizado["Marca ERROR: MSG-SIT-ERR-051 o 052"]
    ValHitos -- "Trunco con PES previa o Baja previa" --> ErrTrunco["Marca ERROR: MSG-SIT-ERR-053 o 055"]
    ValHitos -- "Estado en curso con fechas terminales" --> ErrEnCurso["Marca ERROR: MSG-SIT-ERR-060"]
    ValHitos -- "Inspección inválida o fuera de rango" --> ErrInspeccion["Marca ERROR: MSG-SIT-ERR-058 o 059"]
    ValHitos -- "Cumple todas las reglas" --> FilaOK["Fila marcada con badge OK"]

    FilaOK --> P3["Paso 3: Confirmación y Persistencia Parcial Segura"]
    ErrNoExiste --> P3
    ErrNoEstacion --> P3
    ErrFinalizado --> P3
    ErrTrunco --> P3
    ErrEnCurso --> P3
    ErrInspeccion --> P3

    P3 --> BotonConfirmar["Gestor pulsa CONFIRMAR Y COMENZAR IMPORTACIÓN"]
    BotonConfirmar --> ModalConf{"¿Confirma modal con total de registros válidos?"}
    ModalConf -- "Cancelar" --> P3
    ModalConf -- "Aceptar" --> Persistencia["Persiste exclusivamente registros OK en base de datos"]

    Persistencia --> Inspeccion["Inserta registros en histórico de inspecciones técnicas"]
    Inspeccion --> Auditoria["Registra traza inmutable en bitácora con origen IMPORTACIÓN MASIVA"]
    Auditoria --> Fin(["🔴 Fin: Emite toast de éxito y habilita EXPORTAR informe"])
```

### 4.2 Paso a Paso Detallado en el Asistente en 3 Pasos

1. **Paso 1 ("Importar archivo"):**
   - El sistema valida que el token del usuario contenga el rol `Despliegue`. De ser conforme, la opción "Leyenda de estación" figura disponible en el selector.
   - El usuario selecciona "Leyenda de estación", descarga la plantilla oficial y los catálogos de estados de requerimiento.
   - Adjunta el archivo (.xlsx o .csv) completado y hace clic en **"CONTINUAR"**.
   - Se emite el toast informativo *"Archivo procesado."* (`MSG-SIT-INF-005`), avanzando al Paso 2.

2. **Paso 2 ("Verificar y validar"):**
   - El sistema despliega el mapeo de columnas con las 6 cabeceras de la entidad.
   - El usuario pulsa **"VERIFICAR Y VALIDAR"**, activando el motor de consistencia de ciclo de vida:
     * Verifica la existencia en inventario activo y la presencia de al menos una estación celular física asociada (`RN-SIT-056`, `MSG-SIT-ERR-050`).
     * Valida que para 'Finalizado Implementación', la Fecha PES sea mandatoria y no exista Fecha Trunco (`RN-SIT-057`).
     * Valida que para estados 'Trunco', la Fecha Trunco sea mandatoria, no exista Fecha PES y el sitio no tenga fecha de baja global previa (`RN-SIT-058`, `RN-SIT-059`).
     * Valida que estados en curso no presenten fechas terminales activas (`RN-SIT-060`).
     * Valida la obligatoriedad y rango de fechas de la inspección técnica (`RN-SIT-061`, `RN-SIT-046`).
   - Muestra el badge resumen de cantidad de errores (`MSG-SIT-INF-006`) y llena la grilla con badges `OK` o `ERROR`.
   - El usuario puede descargar el informe de errores mediante el botón **"EXPORTAR"**.

3. **Paso 3 ("Confirmar e iniciar importación"):**
   - El usuario presiona **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**.
   - Se interrumpe la acción mediante el diálogo modal `MSG-SIT-CNF-002` indicando el conteo de registros válidos.
   - Tras la confirmación, el sistema persiste de forma transaccional **únicamente los registros con estado OK** (`RN-SIT-035`), omitiendo las filas con error.
   - Inserta atómicamente la bitácora técnica de inspecciones (`RN-SIT-047`) y la traza en la bitácora de auditoría histórica bajo el canal `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`, `RN-SIT-062`).
   - Las filas exitosas conmutan su badge a verde `ACTUALIZADO CORRECTAMENTE`, se notifica el toast `MSG-SIT-SUC-003` y se habilita el botón **"EXPORTAR"** del reporte final consolidado.

---

## 5. Comportamiento Detallado de Interfaz de Usuario (UI/UX)

### 5.1 Paso 1: Selector y Descarga de Recursos
* **Selector "¿Qué vas a actualizar?":** Dropdown reactivo con búsqueda integrada, filtrado dinámicamente según roles JWT.
* **Botón "DESCARGAR PLANTILLA BASE":** Entrega el archivo Excel preformateado con las 6 columnas oficiales.
* **Botón "DESCARGAR CATALOGOS":** Descarga el archivo Excel con las listas homologadas de estados de requerimiento de alta y tipos de inspección técnica.
* **Zona de Carga (Drag & Drop):** Soporta archivos `.xlsx` y `.csv` de hasta 1 MB o 15,000 filas.

### 5.2 Paso 2: Mapeo y Grilla de Validación
* **Mapeo Dinámico de Columnas:** Cabeceras con deselección rápida (`x`). `Código Único` permanece fijo y mandatorio.
* **Botón "VERIFICAR Y VALIDAR":** Dispara las validaciones de negocio en el backend.
* **Badge Cantidad de Errores:** Resumen en color ámbar/rojo del total de inconsistencias detectadas.
* **Tabla de Resultados:** Grilla con paginación local, búsqueda y filtros por estado (`Todos`, `Solo OK`, `Solo Errores`).

### 5.3 Paso 3: Confirmación y Persistencia Parcial
* **Modal de Confirmación (`MSG-SIT-CNF-002`):** Cuadro de diálogo modal informando el número de registros válidos a procesar.
* **Grilla con Estados Finales:** Las filas con `OK` transicionan a badge verde `ACTUALIZADO CORRECTAMENTE`. Las filas con error permanecen en `ERROR` con su observación.
* **Botón "EXPORTAR" Final:** Permite descargar el informe de ejecución consolidado.

### 5.4 Impacto en Grilla Principal (HU-SIT-001) y Ficha Técnica (HU-SIT-002)
1. **Grilla Principal de Códigos Únicos (`HU-SIT-001`):**
   - Actualiza inmediatamente las columnas *Estado Requerimiento*, *Fecha P.E.S.* y *Operatividad*.
2. **Ficha Técnica de Detalle (`HU-SIT-002`):**
   - En la pestaña **"Información Básica" > Fieldset "Estación Móvil"**, los controles *Estado de Requerimiento de Alta*, *Fecha Inicial de Puesta en Servicio (PES)* y *Fecha de Trunco* reflejan los nuevos valores.
   - En la pestaña **"Actividades / Inspecciones" > Fieldset "Inspecciones Técnicas"**, se agrega una nueva fila con la fecha, tipo de inspección y origen `"IMPORTACIÓN MASIVA - LEYENDA ESTACIÓN"`.
3. **Visor de Log de Auditoría ("Ver Log de Código"):**
   - Registra la transacción con timestamp, identificador del usuario, canal masivo y tabla comparativa de valores anteriores versus nuevos.

---

## 6. Matriz de Datos y Estructura de la Plantilla Leyenda de Estación

| Nombre de Columna en Archivo | Tipo de Dato / Formato | ¿Obligatorio? | Comportamiento y Validación Funcional | Regla Asociada | Mensaje de Error en Rechazo |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `Código Único` | Alfanumérico | **Sí** | Identificador del sitio. Valida existencia en inventario activo, exclusión de BYS y presencia de al menos una estación celular física activa. | `RN-SIT-032`, `RN-SIT-056` | `MSG-SIT-ERR-041` / `MSG-SIT-ERR-014` / `MSG-SIT-ERR-050` |
| `Estado de Requerimiento de Alta` | Texto (catálogo) | **Sí** | Catálogo oficial: `Finalizado Implementación`, `Trunco Implementación`, `Trunco BYS`, `En proceso de implementación`, `Inicio de implementación`, `En proceso B&S`, `Finalizado B&S`, `Asignado`, `Por asignar`. | `RN-SIT-033`, `RN-SIT-057`, `RN-SIT-058`, `RN-SIT-060` | `MSG-SIT-ERR-015` / `MSG-SIT-ERR-016` |
| `Fecha Puesta en Servicio (PES)` | Fecha (`DD/MM/YYYY`) o `'NULL'` | **Condicional** | Obligatoria si estado = `Finalizado Implementación`. Prohibida si estado es Trunco o en curso. Admite valor `'NULL'`. Validada $\ge 01/01/1990$. | `RN-SIT-057`, `RN-SIT-058`, `RN-SIT-060` | `MSG-SIT-ERR-051` / `MSG-SIT-ERR-052` / `MSG-SIT-ERR-057` / `MSG-SIT-ERR-060` |
| `Fecha Trunco` | Fecha (`DD/MM/YYYY`) o `'NULL'` | **Condicional** | Obligatoria si estado es Trunco. Prohibida si estado es Finalizado o en curso. Prohibida si el sitio tiene fecha de baja global previa en inventario. Admite valor `'NULL'`. Validada $\ge 01/01/1990$. | `RN-SIT-057`, `RN-SIT-058`, `RN-SIT-059`, `RN-SIT-060` | `MSG-SIT-ERR-052` / `MSG-SIT-ERR-053` / `MSG-SIT-ERR-054` / `MSG-SIT-ERR-055` / `MSG-SIT-ERR-056` / `MSG-SIT-ERR-060` |
| `Tipo de Inspección` | Texto (catálogo) | **Condicional** | Obligatorio si se actualiza estado o fechas de servicio/trunco. Catálogo: `Gabinete`, `Campo`. | `RN-SIT-033`, `RN-SIT-061` | `MSG-SIT-ERR-015` / `MSG-SIT-ERR-059` |
| `Fecha de Inspección` | Fecha (`DD/MM/YYYY`) | **Condicional** | Obligatoria si se actualiza estado o fechas. Debe encontrarse entre `01/01/1990` y la fecha actual del sistema. Prohíbe fechas futuras. | `RN-SIT-046`, `RN-SIT-061` | `MSG-SIT-ERR-040` / `MSG-SIT-ERR-058` |

---

## 7. Catálogo de Reglas de Negocio Aplicables

| Identificador | Título Canónico | Tipo | Resumen del Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **`RN-SIT-056`** | Precondición de Estación Celular Activa | Topología | El código debe existir en inventario y contar con al menos una estación celular física activa (EBC o HBTS) (`MSG-SIT-ERR-050`). Sitios sin estación o pertenecientes a BYS son rechazados (`MSG-SIT-ERR-014`). |
| **`RN-SIT-057`** | Obligatoriedad de PES y Exclusión de Trunco en Finalización | Ciclo de Vida | Si estado = `Finalizado Implementación`, Fecha PES es obligatoria (`MSG-SIT-ERR-051`) y se prohíbe Fecha Trunco en archivo (`MSG-SIT-ERR-052`) o previa en inventario (`MSG-SIT-ERR-054`). |
| **`RN-SIT-058`** | Exclusión Mutua de Hitos Terminales y Restricciones de Trunco | Ciclo de Vida | Si estado es Trunco, Fecha Trunco es obligatoria (`MSG-SIT-ERR-056`), se prohíbe Fecha PES en archivo (`MSG-SIT-ERR-052`) y se bloquea si el sitio ya tenía Fecha PES registrada en inventario (`MSG-SIT-ERR-053`). |
| **`RN-SIT-059`** | Prioridad de Baja de Sitio (Global) sobre Trunco | Jerarquía | Si el sitio tiene Fecha formal de Baja Global registrada en inventario, se bloquea la transición a estado Trunco para preservar la trazabilidad de la baja definitiva (`MSG-SIT-ERR-055`). |
| **`RN-SIT-060`** | Restricción en Estados Iniciales o en Curso | Consistencia | Requerimientos de despliegue en fases preliminares o en ejecución no pueden registrar fechas finales de puesta en servicio ni de trunco activas (`MSG-SIT-ERR-060`). |
| **`RN-SIT-061`** | Validación y Obligatoriedad Condicional de Inspección Técnica | Técnico | Al modificar estado o fechas de servicio/trunco, Tipo de Inspección en catálogo (`MSG-SIT-ERR-059`) y Fecha de Inspección entre 1990 y hoy (`MSG-SIT-ERR-058`) son obligatorios. |
| **`RN-SIT-062`** | Trazabilidad y Auditoría de Despliegue | Auditoría | Registro atómico e inmutable en la bitácora histórica bajo el canal `"IMPORTACIÓN MASIVA"` y en la tabla de inspecciones técnicas (`RN-SIT-047`). |
| **`RN-SIT-005`** | Permisos de Acceso y Segregación RBAC | Seguridad | Acceso restringido al rol `Despliegue` (o `Administrador`) con denegación silenciosa en frontend y HTTP 403 en backend (`MSG-SIT-ERR-009`). |
| **`RN-SIT-032`** | Existencia de Código Único y Exclusión BYS | Referencial | El código debe existir en inventario activo y no pertenecer a BYS (`MSG-SIT-ERR-014`, `MSG-SIT-ERR-041`). |
| **`RN-SIT-035`** | Procesamiento Parcial Seguro | Resiliencia | En el Paso 3 solo se persisten las filas con estado previo `OK`. Las filas con `ERROR` se omiten sin abortar el lote. |
| **`RN-SIT-036`** | Auditoría Integral de Importación Masiva | Auditoría | Inserción atómica en la bitácora con etiqueta `"IMPORTACIÓN MASIVA"`. Falla de log produce rollback (`MSG-SIT-ERR-013`). |
| **`RN-SIT-046`** | Rango Temporal de Inspección Técnica | Temporal | Fecha de inspección en formato `DD/MM/YYYY`, $\ge 01/01/1990$ y $\le \text{fecha actual}$ (`MSG-SIT-ERR-040`). |
| **`RN-SIT-047`** | Persistencia de Inspección Técnica | Técnico | Creación sincronizada de la fila de inspección con usuario en sesión y fuente `'actualizacion_masiva_codigos_unicos'`. |

---

## 8. Catálogo Oficial de Mensajería y Notificaciones

### 8.1 Mensajes de Éxito e Informativos
* **`MSG-SIT-SUC-003`:** *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
* **`MSG-SIT-INF-005`:** *"Archivo procesado."*
* **`MSG-SIT-INF-006`:** *"Tabla de resultados: Cantidad de errores: {total_errores}."*

### 8.2 Mensajes de Confirmación Modal
* **`MSG-SIT-CNF-002`:** *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*

### 8.3 Mensajes de Error Específicos
* **`MSG-SIT-ERR-009`:** *"No cuenta con los permisos requeridos para modificar este campo o sección del sitio."*
* **`MSG-SIT-ERR-013`:** *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*
* **`MSG-SIT-ERR-014`:** *"No se pudo procesar ya que no existe o pertenece a BYS."*
* **`MSG-SIT-ERR-015`:** *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*
* **`MSG-SIT-ERR-016`:** *"{nombre_columna} - Este campo es obligatorio."*
* **`MSG-SIT-ERR-017`:** *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*
* **`MSG-SIT-ERR-018`:** *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*
* **`MSG-SIT-ERR-040`:** *"Fecha inspección - El valor de fecha no es correcto: {inspectiondate_value}"*
* **`MSG-SIT-ERR-041`:** *"El código único no existe en el inventario activo de sitios."*
* **`MSG-SIT-ERR-050`:** *"No existen estaciones registradas para este código único en el inventario."*
* **`MSG-SIT-ERR-051`:** *"Fecha puesta en servicio no corresponde con el estado de requerimiento de alta: Para estado Finalizado Implementación la fecha es obligatoria."*
* **`MSG-SIT-ERR-052`:** *"Inconsistencia de ciclo de vida: La fecha puesta en servicio no corresponde a un estado Trunco."*
* **`MSG-SIT-ERR-053`:** *"El código único tiene registrado una Fecha puesta en servicio, por favor verifique antes de truncar el sitio."*
* **`MSG-SIT-ERR-054`:** *"El código único tiene registrado una Fecha trunco, por favor verifique antes de finalizar la implementación."*
* **`MSG-SIT-ERR-055`:** *"El código único tiene registrado una fecha de Baja de Site (global), por favor verifique."*
* **`MSG-SIT-ERR-056`:** *"Fecha trunco requerida: Debe consignar una fecha válida de trunco para este estado."*
* **`MSG-SIT-ERR-057`:** *"Fecha puesta en servicio inválida: Debe cumplir el formato DD/MM/YYYY y ser una fecha calendario válida."*
* **`MSG-SIT-ERR-058`:** *"Fecha de inspección inválida: La fecha no puede ser futura ni anterior al año 1990."*
* **`MSG-SIT-ERR-059`:** *"Tipo de inspección requerido: Debe seleccionar un tipo de inspección homologado."*
* **`MSG-SIT-ERR-060`:** *"Inconsistencia de hito: No se permite registrar Fecha Puesta en Servicio ni Fecha Trunco para estados de despliegue iniciales o en curso."*

---

## 9. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
Feature: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

  Background:
    Given un usuario autenticado en la plataforma Sites Inventory
    And se ubica en el submódulo "/uniquecodes/import-masive" en el Paso 1 ("Importar archivo")

  @HU-SIT-009 @smoke @happy_path
  Scenario: Finalización masiva exitosa de implementación con Fecha PES e inspección técnica
    Given el usuario posee el Rol "Despliegue"
    When selecciona "¿Qué vas a actualizar?" = "Leyenda de estación"
    And carga un archivo con 20 sitios con estaciones celulares activas
    And cada fila especifica Estado = "Finalizado Implementación", Fecha PES válida y datos de inspección técnica
    And presiona "CONTINUAR" y luego "VERIFICAR Y VALIDAR" en el Paso 2
    Then el sistema verifica que todos los sitios cuentan con estaciones celulares activas (RN-SIT-056)
    And valida la obligatoriedad de la Fecha PES y la ausencia de Fecha Trunco (RN-SIT-057)
    And valida el tipo y rango de la fecha de inspección técnica (RN-SIT-061)
    And la grilla muestra los 20 registros con badge "OK"
    When el usuario pulsa "CONFIRMAR Y COMENZAR IMPORTACIÓN" en el Paso 3 y acepta el modal MSG-SIT-CNF-002
    Then los 20 sitios actualizan su estado a "Finalizado Implementación" y su Fecha PES
    And se insertan 20 registros atómicos en la tabla de inspecciones técnicas (RN-SIT-047)
    And se registra la traza histórica con origen "IMPORTACIÓN MASIVA" (RN-SIT-036)
    And se emite el toast de éxito MSG-SIT-SUC-003

  @HU-SIT-009 @rbac @denegacion_silenciosa
  Scenario: Denegación reactiva en selector para usuario sin rol Despliegue
    Given el usuario posee el Rol "Operaciones" (sin Rol "Despliegue")
    When despliega la lista del selector "¿Qué vas a actualizar?" en el Paso 1
    Then la opción "Leyenda de estación" NO aparece en el menú desplegable (RN-SIT-005)

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo por ausencia de estación celular física asociada al sitio
    Given el usuario carga una fila con el Código Único "LI99999" que no tiene estaciones celulares activas vinculadas
    When se ejecuta la validación en el Paso 2
    Then la fila es marcada con estado "ERROR"
    And la observación muestra MSG-SIT-ERR-050: "No existen estaciones registradas para este código único en el inventario."

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo de Finalizado Implementación con Fecha Trunco informada
    Given el usuario carga una fila con Estado = "Finalizado Implementación", Fecha PES = "15/08/2026" y Fecha Trunco = "10/08/2026"
    When se ejecuta la validación en el Paso 2
    Then la fila se clasifica como "ERROR"
    And la columna Observación detalla MSG-SIT-ERR-052: "Inconsistencia de ciclo de vida: La fecha puesta en servicio no corresponde a un estado Trunco."

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo de transición a Trunco para sitio con fecha de baja global previa
    Given el archivo contiene una fila con Estado = "Trunco Implementación" para un sitio que ya tiene Fecha de Baja de Site en inventario
    When se valida el archivo en el Paso 2
    Then la fila se clasifica como "ERROR"
    And se muestra MSG-SIT-ERR-055: "El código único tiene registrado una fecha de Baja de Site (global), por favor verifique."

  @HU-SIT-009 @validation @negative
  Scenario: Rechazo de Fecha PES o Trunco en estados en curso
    Given el usuario carga una fila con Estado = "En proceso de implementación" y Fecha PES = "20/09/2026"
    When se ejecuta la validación en el Paso 2
    Then la fila se marca con estado "ERROR"
    And la columna Observación muestra MSG-SIT-ERR-060: "Inconsistencia de hito: No se permite registrar Fecha Puesta en Servicio ni Fecha Trunco para estados de despliegue iniciales o en curso."
```

---

## 10. Evidencias Visuales de Referencia (As-Is)

### Referencia Visual 01: Wizard Paso 1 con Selector "Leyenda de estación"
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional:** Muestra el Asistente de Importación Masiva en el Paso 1 ("Importar archivo"), con el selector "¿Qué vas a actualizar?" posicionado en la opción "Leyenda de estación", los enlaces de descarga de plantilla base y catálogos, y la zona de carga de archivos (`.xlsx` / `.csv`).  
* **Comportamiento esperado en el nuevo sistema:** Mantener la experiencia guiada en Angular 17+ con validación reactiva de formato y peso de archivo.  

![Referencia Visual 01: Paso 1 Selector](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)

### Referencia Visual 02: Grilla Paso 2 con Validación de Hitos de Despliegue e Incoherencias
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional:** Presenta la grilla de validación del Paso 2 mostrando las columnas de Requerimiento de Alta, Fecha PES, Fecha Trunco y datos de inspección, destacando badges de `ERROR` ante la detección de inconsistencias cruzadas (ej: PES en estado trunco o ausencia de fecha en finalizado) junto al mensaje descriptivo oficial en la columna `Observación`.  
* **Comportamiento esperado en el nuevo sistema:** Grilla interactiva con filtrado rápido por estado (OK / ERROR) y descarga inmediata del reporte de inconsistencias en formato Excel.  

![Referencia Visual 02: Paso 2 Validación](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)

### Referencia Visual 03: Grilla Paso 3 con Confirmación Exitosa de Despliegue
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional:** Confirma la persistencia exitosa en lote en el Paso 3, visualizando las filas validadas con el badge verde `ACTUALIZADO CORRECTAMENTE`, el conteo total de registros actualizados y el botón para exportar el reporte final.  
* **Comportamiento esperado en el nuevo sistema:** Actualización atómica en base de datos, notificación Toast de éxito y redirección opcional a la grilla general de códigos únicos.  

![Referencia Visual 03: Paso 3 Persistencia](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)

### Referencia Visual 04: Plantilla de Ejemplo de Actualización Tabular
* **Archivo local:** [`assets/plantilla_ejemplo_actualizacion_leyenda_torre.png`](assets/plantilla_ejemplo_actualizacion_leyenda_torre.png)  
* **Tipo de Referencia:** `[Plantilla Tabular - Formato de Archivo]`  
* **Descripción Funcional:** Estructura de cabeceras de columnas y formato tabular para la carga masiva en formato Excel/CSV.  

![Referencia Visual 04: Plantilla de Ejemplo](assets/plantilla_ejemplo_actualizacion_leyenda_torre.png)

---

## 11. Trazabilidad, Dependencias y Quality Gates

### 11.1 Trazabilidad de Requerimientos
* **Historia Madre:** `HL-SIT-001` (Gestión Maestra de Sitios e Infraestructura Celular)
* **Motor Base de Importación:** `HU-SIT-005` (Motor de Importación y Actualización Masiva en 3 Pasos)
* **Historias Relacionadas:**
  - `HU-SIT-001`: Listado de Códigos Únicos y filtros por estado de requerimiento.
  - `HU-SIT-002`: Ficha técnica de detalle (pestaña Información Básica > Estación Móvil e Inspecciones).
  - `HU-SIT-006`: Actualización masiva de estados, operatividad y ciclo de vida de sitios.

### 11.2 Quality Gates (Definition of Ready - DoR Funcional)
- [x] Reglas de negocio catalogadas unívocamente (`RN-SIT-056` a `RN-SIT-062`, `RN-SIT-005`, `RN-SIT-031` a `RN-SIT-036`, `RN-SIT-046`, `RN-SIT-047`).
- [x] Catálogo oficial de mensajería mapeado (`MSG-SIT-ERR-050` a `060`, `MSG-SIT-SUC-003`, etc.).
- [x] Matriz de permisos RBAC delimitada con denegación silenciosa para el rol `Despliegue`.
- [x] Criterios de aceptación expresados en sintaxis BDD Gherkin para automatización QA.
- [x] Evidencias visuales de pantallas As-Is referenciadas e insertadas localmente en el documento y visor HTML.
