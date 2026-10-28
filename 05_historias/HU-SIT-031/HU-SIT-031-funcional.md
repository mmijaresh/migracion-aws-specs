---
id: HU-SIT-031
title: "Especificación Funcional: Carga Masiva: Baja y Eliminación Masiva de Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-107
  - RN-SIT-154
  - RN-SIT-155
  - RN-SIT-156
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Baja y Eliminación Masiva de Celdas

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito y Justificación Operativa
La presente especificación funcional define el comportamiento de la opción *"Eliminar celdas"* dentro del importador masivo del módulo Cell Inventory. Esta funcionalidad permite dar de baja de forma simultánea múltiples celdas de telefonía móvil mediante un archivo plano CSV, agilizando procesos operativos como el apagado de tecnologías legadas (redes 2G y 3G), desmontaje de sitios por compartición o consolidación de espectro, y depuración masiva de configuraciones obsoletas.

El proceso se ejecuta bajo un estricto principio de control de acceso por permisos (RBAC), aplicando un borrado lógico (*soft delete*) que oculta los registros de la vista operativa de inventario pero preserva la trazabilidad histórica, auditoría y vínculos de datos, sin requerir ventanas modales de advertencia adicionales en la confirmación final y operando de manera independiente respecto al tráfico activo o tickets de avería en sistemas externos.

### 1.2 Declaración de Historia de Usuario
* **Como:** Usuario de Operaciones / Administrador con permiso crítico de "Eliminación de Celdas".
* **Quiero:** Cargar un archivo CSV con una lista de identificadores de celdas para validar su existencia en una etapa preliminar sin afectación en base de datos, y posteriormente confirmar su eliminación o baja masiva en el sistema.
* **Para:** Agilizar procesos de desmantelamiento, apagado de tecnologías legadas (como 2G/3G) o depuración masiva de celdas obsoletas de manera controlada, auditada y tolerante a fallos individuales.

---

## 2. Actores y Matriz de Permisos RBAC

| Rol / Perfil Operativo | Nivel de Acceso | Operaciones Permitidas |
| :--- | :---: | :--- |
| **Administrador de Inventario / Jefe de Operaciones** | Eliminación / Ejecución | Acceso completo a la opción "Eliminar celdas", carga de archivo, pre-validación y ejecución de la baja masiva. |
| **Gestor de Despliegue Móvil / Desmontajes** | Eliminación / Ejecución | Carga de archivos de apagado tecnológico, verificación previa y confirmación de baja lógica. |
| **Operador de Inventario / Soporte Técnico** | Solo Consulta | No visualiza la opción "Eliminar celdas" en el menú desplegable del importador masivo. |
| **Usuario sin Permiso "Eliminación de Celdas"** | Bloqueado | La opción no se renderiza en la interfaz. Peticiones directas son rechazadas con error de acceso denegado. |

---

## 3. Flujo Funcional del Proceso (Wizard de 3 Pasos)

El proceso se estructura en el asistente de 3 pasos estándar del motor transaccional:

### 3.1 Paso 1: Carga de Archivo y Selección de Operación
1. El usuario accede al módulo **Cell Inventory > Importador Masivo**.
2. En el menú desplegable de operaciones selecciona: **"Eliminar celdas"**.
   - *Control de Acceso:* Si el usuario carece del permiso "Eliminación de Celdas", esta opción no se muestra en el listado (`RN-SIT-154`).
3. El sistema habilita la descarga de la **"Plantilla Base"**, la cual contiene únicamente la columna requerida: `Celda`.
4. El usuario adjunta o arrastra el archivo CSV delimitado por comas y presiona el botón **"Continuar"**.

### 3.2 Paso 2: Verificación, Mapeo y Pre-validación
1. La interfaz despliega la grilla de mapeo dinámico con un único selector: `Código de Celda`.
2. Al presionar el botón **"Validar"**, el sistema evalúa cada registro del lote:
   - Verifica la existencia y operatividad del código de celda en el inventario (`RN-SIT-107`).
   - Comprueba que la celda no se encuentre previamente dada de baja.
   - Aplica el principio de no bloqueo: la presencia de tráfico activo o tickets de avería en sistemas externos no restringe la eliminación de la celda (`RN-SIT-156`).
3. La interfaz presenta la grilla de verificación preliminar con dos estados:
   - **`OK`**: La celda existe activamente y está apta para la baja lógica.
   - **`ERROR`**: Celda no encontrada en el inventario o campo en blanco (`MSG-SIT-ERR-078`).
4. El usuario puede exportar los resultados a un archivo Excel para auditoría o corrección.

### 3.3 Paso 3: Confirmación e Importación Definitiva
1. El usuario pulsa directamente el botón **"Confirmar e importar"**.
   - *Comportamiento As-Is:* No se despliegan ventanas modales de advertencia ni confirmaciones críticas destructivas adicionales, dado que el acceso a la funcionalidad ya fue filtrado rigurosamente por el permiso RBAC del perfil (`RN-SIT-156`).
2. El sistema procesa la baja lógica (*soft delete*) exclusivamente sobre las celdas en estado `OK` (`RN-SIT-155`), preservando su histórico y datos de auditoría.
3. Se despliega la grilla final con el estado `ELIMINADO` para los registros procesados y `ERROR` para los omitidos, y se emite la notificación flotante (Toast) de éxito con el conteo consolidado.

### 3.4 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    id_start(["🟢 Inicio"]) --> Step1["Paso 1: Carga de Archivo CSV"]
    Step1 --> OptSelect["Seleccionar Opción: Eliminar celdas"]
    OptSelect --> RBACCheck{"¿Usuario posee permiso de Eliminación? (RN-SIT-154)"}
    
    RBACCheck -- No --> ErrRBAC["Bloquear opción en UI (MSG-SIT-ERR-110)"]
    RBACCheck -- Sí --> TemplateDL["Descargar Plantilla Base (Columna única: Celda)"]
    
    TemplateDL --> UploadFile["Adjuntar Archivo CSV delimitado por comas"]
    UploadFile --> Step2["Paso 2: Validación y Mapeo Dinámico"]
    
    Step2 --> MapCol["Mapear selector: Código de Celda"]
    MapCol --> CheckCell{"¿Celda existe y está activa en inventario? (RN-SIT-107)"}
    
    CheckCell -- No --> ErrCell["Marcar ERROR: MSG-SIT-ERR-078"]
    CheckCell -- Sí --> CheckTraffic["Verificar independencia de tráfico y tickets (RN-SIT-156)"]
    CheckTraffic --> RowOK["Marcar fila OK (Apta para baja)"]
    
    RowOK --> Step3["Paso 3: Confirmación e Importación Definitiva"]
    ErrCell --> Step3Summary["Resumen de Validación (Exportable a Excel)"]
    
    Step3 --> DirectConfirm["Confirmar e Importar (Sin modales adicionales - RN-SIT-156)"]
    DirectConfirm --> SoftDelete["Baja Lógica (Soft Delete): Celda pasa a estado Eliminado (RN-SIT-156)"]
    SoftDelete --> PartialExec["Procesamiento Parcial Tolerante a Fallos (RN-SIT-155)"]
    PartialExec --> AuditLog["Registro de auditoría histórica con fecha y usuario"]
    AuditLog --> id_end(["🔴 Fin: Grilla final ELIMINADO + Toast MSG-SIT-SUC-011"])
```

---

## 4. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Control | Obligatoriedad | Comportamiento Funcional y Validaciones | Estado / Trazabilidad |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador único de la celda a dar de baja. Debe existir activamente en el inventario. Si no existe, viene vacío o ya fue dada de baja con anterioridad, la fila se rechaza con estado `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). Si existe, se procesa la baja lógica preservando el histórico (`RN-SIT-156`). | ✅ [Dato Entregado] |

---

## 5. Reglas de Negocio Detalladas

### `RN-SIT-154`: Control de Permisos Específicos (Eliminación de Celdas)
* **Descripción:** La acción de eliminación masiva exige que el usuario posea el permiso explícito de "Eliminación de Celdas" en su perfil de seguridad.
* **Comportamiento ante Incumplimiento:** Si el usuario no cuenta con este privilegio, la opción "Eliminar celdas" no se renderiza en el selector de operaciones del Paso 1. En caso de invocación directa no autorizada, el sistema bloquea la solicitud y notifica con `MSG-SIT-ERR-110`.

### `RN-SIT-107`: Validación de Existencia de Celda
* **Descripción:** Todo código de celda procesado debe existir y encontrarse en estado operativo activo en el inventario.
* **Comportamiento ante Incumplimiento:** Si la celda no se encuentra en el sistema, la fila se marca con estado `ERROR` en el Paso 2 y se reporta el mensaje `MSG-SIT-ERR-078`.

### `RN-SIT-155`: Comportamiento Transaccional y Parcial (Eliminación)
* **Descripción:** El motor transaccional procesa el lote bajo un principio de tolerancia a fallos por fila. Si el archivo CSV combina celdas existentes con celdas inexistentes o corruptas, el sistema procede con la eliminación de las celdas válidas (`OK`) y reporta el rechazo individual de las inválidas, sin cancelar ni revertir el lote completo.

### `RN-SIT-156`: Política de Baja Lógica (Soft Delete) e Independencia de Tráfico
* **Descripción:**
  1. **Baja Lógica (Soft Delete):** La celda no se elimina físicamente de la base de datos; pasa a un estado de baja/inactivo y deja de visualizarse en la grilla operativa principal de Cell Inventory, preservando el histórico y la auditoría.
  2. **Ausencia de Modales Adicionales:** En el Paso 3, al pulsar "Confirmar e importar", el proceso se dispara de forma directa sin solicitar confirmaciones críticas adicionales en ventanas emergentes, asumiendo la responsabilidad del operador autorizado.
  3. **Independencia de Tráfico y Averías:** El sistema no condiciona ni detiene la baja si la celda registra tráfico activo o incidencias en sistemas externos. Las métricas operativas y de tráfico residen en el Código Único del sitio, para el cual las celdas actúan como componentes de alimentación independientes.

---

## 6. Catálogo de Mensajería y Feedback al Usuario

| Código Mensaje | Nivel / Tipo | Texto Oficial / Plantilla | Condición Disparadora |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | *"La celda '{codigo_celda}' no existe en el inventario."* | Se envía un identificador de celda inexistente o previamente dada de baja (`RN-SIT-107`). |
| **`MSG-SIT-ERR-110`** | Error | *"El usuario no posee permisos para ejecutar la eliminación de celdas."* | Intento de acceso sin permiso de eliminación (`RN-SIT-154`). |
| **`MSG-SIT-SUC-011`** | Éxito | *"Carga procesada exitosamente. Se eliminaron {n} celdas de {total} evaluadas."* | Conclusión satisfactoria de la baja masiva en el Paso 3. |

---

## 7. Escenarios de Aceptación (BDD Gherkin)

```gherkin
Característica: Carga Masiva - Baja y Eliminación Masiva de Celdas
  Como Usuario de Operaciones o Administrador con permiso de eliminación
  Quiero cargar un archivo CSV con una lista de celdas para darles de baja masiva
  Para agilizar el desmantelamiento de celdas obsoletas preservando la trazabilidad histórica

  Escenario: Validación y baja lógica conforme de celdas existentes
    Dado que el usuario cuenta con el permiso activo de "Eliminación de Celdas"
    Y accede al importador masivo seleccionando la opción "Eliminar celdas"
    Cuando sube un archivo CSV con las celdas "LIM-SJL-0010-L1" y "LIM-MFL-0005-U1"
    Y pulsa el botón "Validar" en el Paso 2
    Entonces el sistema comprueba que ambas celdas existen activamente en el inventario
    Y clasifica las dos filas con el estado "OK"
    Y al pulsar "Confirmar e importar" en el Paso 3 sin modales adicionales
    Entonces el sistema ejecuta la baja lógica (soft delete) de ambas celdas
    Y presenta las filas en estado "ELIMINADO" emitiendo el mensaje MSG-SIT-SUC-011

  Escenario: Detección y rechazo de celdas inexistentes en el inventario
    Dado que el usuario procesa un archivo CSV en el Paso 2 de validación
    Cuando una fila contiene el identificador "CEL-INEXISTENTE-01"
    Entonces el sistema constata que el código no existe en el inventario
    Y marca la fila con estado "ERROR"
    Y reporta el mensaje oficial MSG-SIT-ERR-078

  Escenario: Ejecución parcial tolerante ante lotes mixtos
    Dado que el archivo CSV incluye 2 celdas existentes y 1 inexistente
    Cuando el usuario confirma la operación en el Paso 3
    Entonces el sistema elimina lógicamente las 2 celdas válidas
    Y omite la celda inexistente sin bloquear el procesamiento del resto
    Y muestra el resumen final con 2 celdas eliminadas y 1 rechazada

  Escenario: Control preventivo por falta de permiso de eliminación
    Dado que un operador no posee el permiso RBAC de "Eliminación de Celdas"
    Cuando abre el importador masivo de Cell Inventory
    Entonces la opción "Eliminar celdas" no se visualiza en el selector de operaciones
    Y cualquier consumo directo de la funcionalidad se bloquea con el mensaje MSG-SIT-ERR-110

  Escenario: Baja masiva independiente de tráfico activo o incidencias
    Dado que una celda existente registra tráfico activo o averías abiertas en sistemas de red
    Cuando el usuario autorizado procesa su eliminación masiva
    Entonces el sistema no detiene la operación y ejecuta la baja lógica con éxito
```

---

## 8. Evidencias Visuales y Maquetas de Interfaz

### 8.1 Selección de la Opción en Menú del Importador Masivo
El usuario inicia el asistente seleccionando la opción destructiva autorizada:

![Paso 1: Selección de opción Eliminar celdas](assets/carga_masiva_cell_inventory_2.png)

### 8.2 Descarga de Plantilla Base
La plantilla base contiene exclusivamente la columna obligatoria `Celda`:

![Acceso a Plantilla Base](assets/carga_masiva_cell_inventory_3.png)

### 8.3 Mapeo y Verificación Previa (Paso 2)
Grilla interactiva que expone las celdas validadas en estado `OK` (listas para baja) o `ERROR`:

![Paso 2: Mapeo y Verificación Previa](assets/carga_masiva_cell_inventory_4.png)

### 8.4 Confirmación e Importación Definitiva (Paso 3)
Resumen consolidado tras la persistencia de la baja masiva, con estado `ELIMINADO`:

![Paso 3: Confirmación Final y Notificación](assets/carga_masiva_cell_inventory_5.png)

---

## 9. Casos de Prueba Funcionales

| ID Caso | Tipo | Condición de Entrada | Resultado Esperado | Regla Validada |
| :---: | :---: | :--- | :--- | :---: |
| **TC-SIT-31-01** | Positivo | Celda existente en inventario (`LIM-SJL-0010-L1`). | Fila `OK`, baja lógica exitosa y mensaje `MSG-SIT-SUC-011`. | `RN-SIT-107`, `RN-SIT-156` |
| **TC-SIT-31-02** | Negativo | Celda inexistente (`CEL-NO-EXISTE-999`). | Fila `ERROR`, no se procesa y mensaje `MSG-SIT-ERR-078`. | `RN-SIT-107` |
| **TC-SIT-31-03** | Positivo | Lote mixto con 2 celdas válidas y 1 inexistente. | Ejecución parcial: 2 celdas eliminadas, 1 rechazada. | `RN-SIT-155` |
| **TC-SIT-31-04** | Negativo | Usuario sin permiso de "Eliminación de Celdas". | Opción oculta en UI; llamada API bloqueada con `MSG-SIT-ERR-110`. | `RN-SIT-154` |
| **TC-SIT-31-05** | Positivo | Celda existente con tráfico de red activo. | Eliminación procesada exitosamente sin bloqueos de tráfico. | `RN-SIT-156` |
| **TC-SIT-31-06** | Positivo | Confirmación en Paso 3. | Proceso directo sin ventanas modales de advertencia adicionales. | `RN-SIT-156` |
| **TC-SIT-31-07** | Positivo | Verificación post-baja en inventario. | Celda desaparece de la vista activa de Cell Inventory y se audita. | `RN-SIT-156` |

---

## 10. Trazabilidad y Control de Cambios

### 10.1 Dependencias
- **Historia Base:** `HU-SIT-014` (Motor Transaccional y Wizard de Importación Masiva de Celdas).
- **Módulo Superior:** Cell Inventory / Gestión de Celdas de Telefonía Móvil.
- **Entidades de Negocio Relacionadas:** Inventario de Celdas Móviles y Bitácora de Auditoría.

### 10.2 Bitácora de Versiones

| Versión | Fecha | Autor | Alcance y Cambios Principales |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-10-28 | IA Antigravity | Elaboración funcional completa basada en `HU-SIT-031-input.md`. Incorpora baja lógica (`RN-SIT-156`), RBAC estricto (`RN-SIT-154`), procesamiento parcial (`RN-SIT-155`) y evidencias visuales. Estado: `Generated`. |
