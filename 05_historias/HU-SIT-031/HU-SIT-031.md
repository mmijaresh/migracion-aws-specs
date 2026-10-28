---
id: HU-SIT-031
title: "Carga Masiva: Baja y Eliminación Masiva de Celdas"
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

# HU-SIT-031: Carga Masiva - Baja y Eliminación Masiva de Celdas

## Sección 1: Descripción de la Historia de Usuario y Criterios de Aceptación (BDD)

### 1.1 Narrativa de Negocio
* **Como:** Usuario de Operaciones / Administrador con permiso crítico de "Eliminación de Celdas".
* **Quiero:** Cargar un archivo CSV con una lista de identificadores de celdas para validar su existencia en una etapa preliminar sin afectación en base de datos, y posteriormente confirmar su eliminación o baja masiva en el sistema.
* **Para:** Agilizar procesos de desmantelamiento, apagado de tecnologías legadas (como 2G/3G) o depuración masiva de celdas obsoletas de manera controlada, auditada y tolerante a fallos individuales.

### 1.2 Criterios de Aceptación (Escenarios BDD Gherkin)

#### Escenario 1: Validación y baja lógica exitosa de celdas existentes
* **Dado que** el usuario cuenta con el permiso activo de "Eliminación de Celdas" (`RN-SIT-154`),
* **Y** selecciona la opción "Eliminar celdas" en el asistente del Importador Masivo,
* **Cuando** adjunta un archivo CSV con la columna `Celda` conteniendo `LIM-SJL-0010-L1` y `LIM-MFL-0005-U1`,
* **Y** presiona el botón "Validar",
* **Entonces** el sistema comprueba la existencia de cada celda en el inventario sin modificar la base de datos (`RN-SIT-107`),
* **Y** marca ambas filas con estado `OK`, habilitando el botón "Confirmar Carga",
* **Y** al confirmar la carga en el Paso 3, ejecuta la baja lógica (*soft delete*) de ambas celdas (`RN-SIT-156`),
* **Y** registra la trazabilidad en la bitácora de auditoría y emite el mensaje de confirmación `MSG-SIT-SUC-011`.

#### Escenario 2: Rechazo por celda inexistente o ya dada de baja (`RN-SIT-107`)
* **Dado que** el usuario procesa un lote de eliminación en el Paso 2 de verificación,
* **Cuando** el archivo incluye la celda `CEL-DESCONOCIDA-999`,
* **Entonces** el sistema constata que el identificador no existe o no se encuentra activo en el inventario,
* **Y** marca la fila con estado `ERROR`, reportando el mensaje oficial `MSG-SIT-ERR-078`.

#### Escenario 3: Ejecución parcial tolerante a fallos (`RN-SIT-155`)
* **Dado que** el archivo CSV contiene 3 filas: 2 celdas existentes y 1 celda inexistente,
* **Cuando** el usuario confirma la importación en el Paso 3,
* **Entonces** el sistema procesa la baja lógica exclusivamente sobre las 2 celdas válidas (`OK`),
* **Y** omite la celda observada sin bloquear la eliminación del resto (`RN-SIT-155`),
* **Y** presenta la grilla final con 2 registros en estado `ELIMINADO` y 1 en `ERROR`.

#### Escenario 4: Bloqueo de acceso por carencia de permiso RBAC (`RN-SIT-154`)
* **Dado que** un usuario no posee en su perfil el permiso específico de "Eliminación de Celdas",
* **Cuando** accede a la interfaz del Importador Masivo de Cell Inventory,
* **Entonces** la opción "Eliminar celdas" no se presenta en el menú desplegable de operaciones (`RN-SIT-154`),
* **Y** cualquier intento de consumo directo de la API devuelve denegación con código HTTP 403 Forbidden y mensaje `MSG-SIT-ERR-110`.

#### Escenario 5: Independencia de tráfico activo y tickets de avería (`RN-SIT-156`)
* **Dado que** una celda existente registra tráfico de datos activo o tickets de avería en sistemas integrados,
* **Cuando** el usuario autorizado procesa su eliminación masiva,
* **Entonces** el sistema no bloquea ni condiciona la baja de la celda (`RN-SIT-156`),
* **Y** procede con la baja lógica en Cell Inventory, dado que las métricas operativas y de tráfico se gestionan a nivel del Código Único del sitio.

---

## Sección 2: Diagrama de Proceso de Negocio

```mermaid
flowchart TD
    id_start(["🟢 Inicio"]) --> Step1["Paso 1: Carga de Archivo CSV"]
    Step1 --> OptSelect["Seleccionar Opción: Eliminar celdas"]
    OptSelect --> RBACCheck{"¿Usuario posee permiso de Eliminación? (RN-SIT-154)"}
    
    RBACCheck -- No --> ErrRBAC["Bloquear opción en UI / HTTP 403 (MSG-SIT-ERR-110)"]
    RBACCheck -- Sí --> TemplateDL["Descargar Plantilla Base (Columna única: Celda)"]
    
    TemplateDL --> UploadFile["Adjuntar Archivo CSV delimitado por comas"]
    UploadFile --> Step2["Paso 2: Validación y Mapeo Dinámico"]
    
    Step2 --> MapCol["Mapear selector: Código de Celda"]
    MapCol --> CheckCell{"¿Celda existe y está activa en BD? (RN-SIT-107)"}
    
    CheckCell -- No --> ErrCell["Marcar ERROR: MSG-SIT-ERR-078"]
    CheckCell -- Sí --> CheckTraffic["Verificar independencia de tráfico y tickets (RN-SIT-156)"]
    CheckTraffic --> RowOK["Marcar fila OK (Lista para baja)"]
    
    RowOK --> Step3["Paso 3: Confirmación e Importación Definitiva"]
    ErrCell --> Step3Summary["Resumen de Validación (Exportable a Excel)"]
    
    Step3 --> DirectConfirm["Confirmar e Importar (Sin modales adicionales - RN-SIT-156)"]
    DirectConfirm --> SoftDelete["Baja Lógica (Soft Delete): estado = 'ELIMINADO' (RN-SIT-156)"]
    SoftDelete --> PartialExec["Procesamiento Parcial Tolerante a Fallos (RN-SIT-155)"]
    PartialExec --> AuditLog["Inserción de bitácora en tbl_auditoria_celdas"]
    AuditLog --> EmitKafka["Publicar Evento cell.inventory.cell.deleted.v1"]
    EmitKafka --> id_end(["🔴 Fin: Grilla final ELIMINADO + Toast MSG-SIT-SUC-011"])
```

---

## Sección 3: Reglas de Negocio Aplicables y Mensajería

### 3.1 Catálogo de Reglas de Negocio

| Código | Nombre de la Regla | Condición Funcional y Comportamiento |
| :--- | :--- | :--- |
| **`RN-SIT-154`** | Control de Permisos Específicos (Eliminación de Celdas) | La acción de eliminación exige obligatoriamente el permiso RBAC de "Eliminación de Celdas" (`sites:cells:delete`). De no poseerlo, la opción no se renderiza en la UI y el backend deniega la petición con HTTP 403 (`MSG-SIT-ERR-110`). |
| **`RN-SIT-107`** | Validación de Existencia de Celda | Todo identificador debe corresponder a una celda existente y activa en el inventario. Celdas no encontradas son rechazadas en el Paso 2 con `MSG-SIT-ERR-078`. |
| **`RN-SIT-155`** | Comportamiento Transaccional y Parcial (Eliminación) | Opera fila por fila. Si un lote combina celdas válidas e inválidas, el motor elimina las celdas en estado `OK` y reporta el rechazo de las observadas sin abortar el lote. |
| **`RN-SIT-156`** | Política de Baja Lógica (Soft Delete) e Independencia de Tráfico | La eliminación se ejecuta mediante baja lógica (*soft delete*), ocultando la celda de la vista activa pero preservando su registro y auditoría histórica. No requiere modales de advertencia adicionales en el Paso 3 ni se bloquea por tráfico activo o tickets de avería en sistemas externos. |

### 3.2 Mensajería Oficial

| Código Mensaje | Tipo | Texto Oficial / Plantilla | Momento de Activación |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | *"La celda '{codigo_celda}' no existe en el inventario."* | Validación Paso 2: celda no localizada en base de datos (`RN-SIT-107`). |
| **`MSG-SIT-ERR-110`** | Error | *"El usuario no posee permisos para ejecutar la eliminación de celdas."* | Paso 1 / Invocación API sin scope `sites:cells:delete` (`RN-SIT-154`). |
| **`MSG-SIT-SUC-011`** | Éxito | *"Carga procesada exitosamente. Se eliminaron {n} celdas de {total} evaluadas."* | Confirmación Paso 3: fin de persistencia de baja masiva. |

---

## Sección 4: Especificación de Arquitectura de Integración y Servicios Cloud Target

### 4.1 Contratos de Integración REST / OpenAPI

* **Validación Masiva de Eliminación:** `POST /api/v1/celdas/masivo/eliminar/validar`
  - *Consumes:* `multipart/form-data` (archivo CSV delimitado por comas con columna `Celda`).
  - *Produces:* `application/json` (`ResumenValidacionDTO` con filas `OK` listas para baja y `ERROR`).
* **Ejecución de Baja Masiva:** `POST /api/v1/celdas/masivo/eliminar/ejecutar`
  - *Consumes:* `multipart/form-data` o `application/json` con token de validación.
  - *Produces:* `application/json` (`ResumenEjecucionDTO` con conteo de eliminadas y omitidas).

### 4.2 Arquitectura Cloud Target (AWS)
* **Microservicio:** `ms-cell-inventory` desplegado en Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x).
* **Base de Datos:** Amazon Aurora PostgreSQL Serverless v2.
  - Tabla principal: `tbl_celdas` (actualización de baja lógica: `estado = 'ELIMINADO'`, `fecha_eliminacion = NOW()`, `usuario_eliminacion = ?`).
  - Tabla de auditoría: `tbl_auditoria_celdas`.
* **Mensajería EDA:** Apache Kafka MSK emitiendo el evento `cell.inventory.cell.deleted.v1` bajo el estándar CloudEvents v1.0.

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Dependencias del Módulo
* **Épica Madre:** `HL-SIT-002` (Operaciones Masivas y Actualización en Lote de Celdas).
* **Historia Base:** `HU-SIT-014` (Motor Transaccional y Asistente Wizard de Importación Masiva).
* **Dominio Compartido:** `usuarios` (Permiso RBAC crítico: `sites:cells:delete`).

### 5.2 Control de Cambios

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-10-28 | IA Antigravity | Generación inicial basada en requerimiento funcional consolidado (`HU-SIT-031-input.md`). Incorpora baja lógica (`RN-SIT-156`), RBAC estricto (`RN-SIT-154`) y tolerancia parcial (`RN-SIT-155`). Estado: `Generated`. |
