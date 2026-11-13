# Especificación Funcional: HU-MAS-063 - Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel

## 1. Información General y Metadatos del Negocio
- **Código de Historia:** HU-MAS-063
- **Título de la Historia:** Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel
- **Dominio:** Más Despliegue (`mas_despliegue`)
- **Bounded Context:** Presupuesto y Configuración Financiera OPEX (`presupuesto`)
- **Épica Padre:** HL-134 - Configuración de Presupuestos y Enlaces Operativos OPEX
- **Módulo Operativo:** Configuración Línea OPEX - Subproyecto (`linea_opex_fase_subproyecto`)
- **Actores de Negocio:**
  - **Analista GETEC:** Formulador operativo que recopila las plantillas presupuestarias de inicio de año y las importa masivamente al sistema.
  - **Supervisor Financiero OPEX:** Auditor y validador de las relaciones y consistencia contable del lote cargado.
- **Flujo de Proceso Vinculado:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md`)
- **Complejidad / Estimación:** Media / 8.00 Story Points (12h Dev, 4h QA, 6h Arq = 30h Totales)
- **Estado:** Generado (`Generated`)

---

## 2. Descripción de Negocio y Alcance Operativo

### 2.1 Contexto de Negocio
Al inicio de cada ejercicio fiscal o cuando se incorporan nuevos programas de obras y servicios en **+Despliegue**, la Unidad de Gestión Operativa (GETEC) debe dar de alta masivamente decenas o cientos de vinculaciones entre subproyectos de mantenimiento operativo y sus correspondientes líneas presupuestarias y combinatorias contables (Cuentas, Centros de Costo, Áreas Funcionales). Realizar esta tarea de forma unitaria resulta ineficiente y propenso a errores humanos de digitación.

Por ello, se requiere una funcionalidad de procesamiento por lotes que permita descargar una plantilla estructurada en formato Excel (`.xlsx`), cargar los registros de forma masiva, inspeccionar un diagnóstico detallado fila a fila antes de la confirmación y persistir de manera atómica únicamente las filas aptas, previniendo duplicidades y asegurando la integridad referencial.

### 2.2 Declaración de Historia de Usuario (Rol / Beneficio / Necesidad)
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** disponer de un diálogo modal para cargar archivos Excel con múltiples vinculaciones de Subproyecto, Línea OPEX, Fase y Combinatoria Contable, previsualizar los resultados con diagnósticos automáticos y confirmar la inserción por lotes,  
**Para** agilizar la configuración masiva de financiamiento operativo al inicio del año o ante nuevos contratos marco, minimizando el esfuerzo administrativo y asegurando la consistencia e integridad referencial sin colisiones (`RN-MAS-022`).

### 2.3 Objetivos Operativos
1. Facilitar la descarga de la plantilla oficial estandarizada (`formato_subproyecto_linea_opex.xlsx`) con columnas validadas y filas guía.
2. Permitir la carga interactiva de archivos mediante arrastrar y soltar (*drag & drop*) con validación de extensión y peso límite.
3. Desplegar una grilla de previsualización con semáforo de aptitud:
   - `APTO` (Verde): Registro válido y listo para inserción.
   - `RECHAZADO` (Rojo): Subproyecto o línea inexistente en catálogos maestros o no clasificado como OPEX (`RN-MAS-010`).
   - `DUPLICADO` (Ámbar): Relación ya existente y activa en el sistema (`RN-MAS-022`).
4. Proveer un contador reactivo de balance general (Total filas, Total aptas, Duplicadas, Erróneas).
5. Confirmar e insertar de forma transaccional únicamente las filas en estado `APTO`, auditando el usuario de sesión y la fecha de registro (`RN-GLO-001`).

---

## 3. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento Esperado | Tipo |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-010`** | **Exclusividad de Subproyectos de Naturaleza OPEX** | Toda fila procesada debe vincular a un subproyecto registrado con clasificación de gasto operativo (OPEX). Si el subproyecto no existe o es de clasificación CAPEX, la fila se clasifica como `RECHAZADO` con diagnóstico `MSG-MAS-CFS-004`. | Validación de Dominio |
| **`RN-MAS-022`** | **Unicidad de Enlaces Subproyecto - Línea - Combinatoria** | Se audita la no-duplicidad de la relación entre el Subproyecto, la Línea OPEX Fase y la Combinatoria Contable. Filas que coincidan con relaciones activas existentes en el sistema son marcadas como `DUPLICADO` y excluidas del lote de inserción. | Control de Unicidad / Bloqueo |
| **`RN-GLO-001`** | **Auditoría Transaccional Obligatoria** | Cada registro insertado en base de datos almacena el identificador del usuario responsable autenticado, la fecha y hora oficial del servidor, y el estado inicial ACTIVO (`1`). | Trazabilidad y Auditoría |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | Solo usuarios con roles autorizados (`Analista GETEC` o `Supervisor Finanzas`) y sesión activa pueden procesar el archivo Excel y confirmar la importación masiva. | Seguridad / Permisos |

---

## 4. Diagrama de Flujo de Negocio (Swimlanes Operativos)

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Modal mdlImportacionSubproyectoLinea)"]
        UI_OPEN["1. Clic en 'Carga Masiva' en HU-MAS-061"]
        UI_TEMP["2. Descarga de Plantilla Excel (Opcional)"]
        UI_UPLOAD["3. Carga y Subida de Archivo .xlsx"]
        UI_PREV["4. Visualización de Grilla de Diagnóstico y Balance"]
        UI_CONFIRM["5. Clic en 'Confirmar Importación'"]
        UI_CLOSE["6. Cierre de Modal y Notificación de Éxito"]
    end

    subgraph Core ["Motor de Negocio y Validación (+Despliegue)"]
        PARSE_XLSX["Parsing de Archivo Streaming (Apache POI)"]
        VAL_ESTRUCT{"¿Estructura y cabeceras válidas?"}
        VAL_MAESTROS{"¿Subproyecto y Línea existen en Catálogos? (RN-MAS-010)"}
        VAL_UNICIDAD{"¿Relación es única y no duplicada? (RN-MAS-022)"}
        GEN_DIAGNOSTICO["Generar resumen de diagnóstico por fila (APTO / RECHAZADO / DUPLICADO)"]
        BATCH_INSERT["Persistencia Batch en subproyecto_lineaopex_combinatoria (RN-GLO-001)"]
    end

    A --> UI_OPEN
    UI_OPEN --> UI_TEMP
    UI_TEMP --> UI_UPLOAD
    UI_UPLOAD --> PARSE_XLSX

    PARSE_XLSX --> VAL_ESTRUCT
    VAL_ESTRUCT -- "Inválido" --> UI_PREV
    VAL_ESTRUCT -- "Válido" --> VAL_MAESTROS

    VAL_MAESTROS --> VAL_UNICIDAD
    VAL_UNICIDAD --> GEN_DIAGNOSTICO
    GEN_DIAGNOSTICO --> UI_PREV

    UI_PREV --> UI_CONFIRM
    UI_CONFIRM --> BATCH_INSERT
    BATCH_INSERT --> UI_CLOSE
    UI_CLOSE --> A
```

---

## 5. Diseño y Comportamiento de la Interfaz de Usuario (UI/UX)

### 5.1 Estructura del Modal Asistido (`mdlImportacionSubproyectoLinea`)
El modal se presenta con un diseño de 3 fases progresivas que guían al usuario sin saturar la pantalla:

1. **Fase 1: Carga y Descarga de Plantilla:**
   - **Botón `btnDescargarFormatoSubproyecto`:** Ubicado en la esquina superior del modal con el texto *"Descargar Plantilla Excel"*. Al pulsar, descarga el archivo oficial con las 6 columnas canónicas (`SUBPROYECTO`, `LINEA_OPEX`, `FASE`, `CECO`, `CUENTA`, `AREA_FUNCIONAL`).
   - **Área `fupPlantillaSubproyectoLinea`:** Zona Drag & Drop con borde discontinuo; admite soltar o explorar archivos `.xlsx`. Al adjuntar, muestra una tarjeta con el nombre, tamaño y botón para remover.
   - **Botón `btnProcesarArchivoExcelSubproyecto`:** Se activa únicamente al adjuntar un archivo válido. Inicia el análisis sin persistir información.
2. **Fase 2: Previsualización y Diagnóstico:**
   - **Barra de Resumen `lblResumenLoteSubproyecto`:** Bloques con indicadores numéricos:
     - *Total de Filas Procesadas* (Gris).
     - *Filas Aptas para Inserción* (Verde).
     - *Filas Duplicadas Excluidas* (Ámbar).
     - *Filas Rechazadas con Error* (Rojo).
   - **Grilla `tblPrevisualizacionLoteSubproyecto`:** Tabla con paginador (10, 25, 50 registros) y columnas:
     - Nro. Fila
     - Subproyecto
     - Línea OPEX
     - Fase Anual
     - Combinatoria Contable (CECO / Cuenta / Área)
     - Diagnóstico / Motivo de exclusión
     - Estado (Badge `APTO`, `RECHAZADO`, `DUPLICADO`)
3. **Fase 3: Confirmación y Persistencia:**
   - **Botón `btnConfirmarImportacionSubproyecto`:** Habilitado si `total_aptas > 0`. Despliega el diálogo de confirmación con el texto `MSG-MAS-CNF-063`. Al confirmar, bloquea la interfaz con un indicador de procesamiento y persiste el lote.
   - **Botón `btnCancelarImportacionSubproyecto`:** Cierra el modal y limpia el estado sin alterar la base de datos.

### 5.2 Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Oficial / Plantilla | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-MAS-SUC-063`** | Éxito | *"Se importaron exitosamente {total} configuraciones de subproyecto y línea OPEX."* | Inserción batch completada con éxito. |
| **`MSG-MAS-CNF-063`** | Confirmación | *"¿Está seguro de procesar el archivo Excel e importar las {total_aptas} configuraciones válidas?"* | Diálogo previo al guardado definitivo en base de datos. |
| **`MSG-MAS-CFS-004`** | Advertencia / Negocio | *"No existe el subproyecto o línea en el catálogo maestro."* | Fila con entidades inexistentes o no activas (`RN-MAS-010`). |
| **`MSG-MAS-ERR-063`** | Error Crítico | *"El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido."* | Archivo corrupto, sin cabeceras o vacío. |

---

## 6. Escenarios de Aceptación Funcional (Formato BDD / Gherkin)

### Escenario 1: Carga e importación masiva exitosa de enlaces Subproyecto - Línea OPEX (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:import" está autenticado en la consola,
- **Y** dispone de un archivo Excel con 12 enlaces válidos contra los catálogos maestros,
- **Cuando** carga el archivo en `fupPlantillaSubproyectoLinea` y presiona `btnProcesarArchivoExcelSubproyecto`,
- **Entonces** el sistema procesa el lote y muestra las 12 filas en `tblPrevisualizacionLoteSubproyecto` con badge `APTO`,
- **Y** al presionar `btnConfirmarImportacionSubproyecto` y aceptar el mensaje `MSG-MAS-CNF-063`,
- **Entonces** el sistema persiste los 12 registros con estado ACTIVO y datos de auditoría (`RN-GLO-001`),
- **Y** cierra el modal de importación,
- **Y** despliega la confirmación oficial `MSG-MAS-SUC-063`: *"Se importaron exitosamente 12 configuraciones de subproyecto y línea OPEX."*,
- **Y** actualiza la grilla principal con las nuevas configuraciones.

### Escenario 2: Detección y clasificación de filas con entidades inexistentes en catálogo maestro
- **Dado que** el archivo Excel contiene 8 enlaces válidos y 3 filas con subproyectos no registrados o no OPEX en el sistema (`RN-MAS-010`),
- **Cuando** el usuario procesa el archivo,
- **Entonces** la grilla clasifica 8 filas como `APTO` y 3 filas como `RECHAZADO` con diagnóstico `MSG-MAS-CFS-004`: *"No existe el subproyecto o línea en el catálogo maestro."*,
- **Y** permite confirmar la importación exclusivamente para las 8 filas válidas, excluyendo las erróneas.

### Escenario 3: Detección y exclusión de enlaces previamente registrados (`RN-MAS-022`)
- **Dado que** el archivo Excel incluye 2 filas cuya relación Subproyecto, Línea y Combinatoria ya se encuentra activa en el sistema,
- **Cuando** el sistema ejecuta la validación de unicidad,
- **Entonces** marca dichas filas con badge `DUPLICADO` y diagnóstico *"Enlace ya registrado previamente"*,
- **Y** las excluye automáticamente del lote a insertar.

### Escenario 4: Cancelación de la importación y descarte del lote analizado
- **Dado que** el usuario procesó un archivo y visualiza la grilla de previsualización,
- **Cuando** hace clic en `btnCancelarImportacionSubproyecto`,
- **Entonces** el modal se cierra y descarta todos los datos analizados,
- **Y** no se realiza ninguna modificación en la base de datos.

---

## 7. Dependencias y Trazabilidad de Negocio
- **Historias Prerrequisito:**
  - `HU-MAS-058`: Catálogo y consulta de Combinatorias Contables OPEX.
  - `HU-MAS-061`: Consola de consulta y visualización de enlaces Subproyecto - Línea OPEX (pantalla invocadora).
- **Historia Complementaria:**
  - `HU-MAS-062`: Asignación unitaria interactiva de enlaces.
- **Historia Posterior:**
  - `HU-MAS-064`: Desvinculación controlada de enlaces con auditoría inmutable.
- **Microservicio Asignado:** `ms-obras-mas-despliegue` (Módulo Finanzas y Presupuesto).

---

## 8. Controles de Seguridad y Auditoría Operativa
1. **Control de Acceso RBAC:** Solo usuarios con permiso para importar configuraciones presupuestarias pueden abrir y ejecutar el proceso.
2. **Validación Antivirus y Sanitización:** Los archivos cargados pasan por inspección de tipo MIME y tamaño máximo (10 MB).
3. **Auditoría por Lote:** Cada registro persistido lleva el usuario autenticado que ejecutó la confirmación y la fecha y hora oficial del servidor.

