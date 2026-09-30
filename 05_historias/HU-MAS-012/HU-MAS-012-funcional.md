---
id: HU-MAS-012-funcional
title: Especificación Funcional -- Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-011
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-027
  - RN-MAS-028
  - RN-MAS-029
status: Ready_for_Development
priority: High
---

# HU-MAS-012 -- Especificación Funcional
## Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL` / Gestor Validador de obras).
* **Quiero:** Visualizar en la Bandeja de Validación aquellas obras en estado `PRE-LIQUIDADO`, auditar las partidas de Mano de Obra ejecutadas y los archivos de evidencias fotográficas, y dictaminar la aprobación o rechazo de la liquidación.
* **Para:** Certificar la conformidad técnica y documental de los trabajos en campo, generar de forma automática la solicitud de Edición de OC si existieron variaciones económicas (`RN-MAS-006`), generar la solicitud de Certificación de OC para dar inicio a la suscripción digital de actas (`HL-119`), promoviendo la obra al estado `TERMINADO` (con edición requerida) o `EN CERTIFICACIÓN` (sin edición), o retornándola a `EN OBRA` ante observaciones no resueltas.

---

## 2. Justificación y Necesidad de Negocio

La validación de la obra representa el hito de control de calidad más crítico previo al desembolso económico y cierre contable de los proyectos de despliegue móvil.
A través de este módulo:
1. **Auditoría Responsable:** Se exige mandatoriamente la revisión de las evidencias fotográficas antes de emitir la aprobación, garantizando que ninguna obra sea aprobada a ciegas.
2. **Bifurcación Financiera Automatizada:**
   - Si la liquidación presenta variaciones frente a la Orden de Compra inicial, se genera la solicitud de Edición de OC (Tipo 2) y la obra pasa a `TERMINADO` para gestionar la adenda en SAP en paralelo a las firmas.
   - Si la liquidación es exacta, se omite el trámite de adenda y la obra pasa directamente a `EN CERTIFICACIÓN`.
3. **Control de Quiebres Presupuestales:** Validación estricta de saldo en SAP PEP 1 y control de topes porcentuales para aumentos de obra.
4. **Ciclo de Subsanación Transparente:** En caso de rechazo, el sistema retorna la obra a `EN OBRA` con el detalle explícito de observaciones para que la contrata corrija de inmediato.

---

## 3. Matriz de Controles y Comportamiento de Pantalla

### 3.1 Consola Principal: `Bandeja de Validación`

| Control / Filtro | Tipo de Control | Obligatorio | Comportamiento en Interfaz |
| :--- | :--- | :---: | :--- |
| **Filtro ITEMPLAN** | Input de texto | No | Búsqueda por código de obra específico (ej: `24-4916100001`). |
| **Filtro SUB PROYECTO** | Selector desplegable | No | Permite acotar por tipología o subproyecto móvil. |
| **Botón Filtrar** | Botón de acción primaria | Sí | Ejecuta la consulta de obras en estado `Pre Liquidado`. |
| **Columna ACCIÓN** | Conjunto de iconos | Sí | Agrupa las acciones: `Editar PTR`, `Evidencias`, `Aprobar Validación` y `Rechazar`. |
| **Columna ESTADO** | Badge informativo | No | Inicialmente `Pre Liquidado`. Tras la aprobación pasa a `Terminado` o `En Certificación`. |

### 3.2 Acciones por Fila en la Grilla

| Acción | Icono | Comportamiento y Validación |
| :--- | :--- | :--- |
| **`Editar PTR`** | Símbolo de Dólar | Despliega el visor de partidas de Mano de Obra para auditar metrados cotizados vs. finales. |
| **`Evidencias`** | Documento / Carpeta | Descarga el archivo comprimido de evidencias. Su interacción es obligatoria para autorizar la aprobación (`RN-MAS-027`). |
| **`Aprobar Validación`** | Círculo con Check | Verifica auditoría previa de evidencias y ausencia de solicitudes pendientes; abre el modal `MSG-MAS-CNF-007`. |
| **`Rechazar`** | Tacho de Basura | Abre el modal `MSG-MAS-CNF-008` exigiendo motivo de disconformidad y retorna la obra a `EN OBRA`. |

### 3.3 Modal Interactivo de Aprobación (`MSG-MAS-CNF-007`)

| Opción | Tipo | Comportamiento |
| :--- | :--- | :--- |
| **`Aceptar`** | Botón Primario | Aprueba la validación, bifurca las solicitudes (Edición/Certificación) y transiciona el estado de la obra. |
| **`Cerrar`** | Botón Neutro | Cierra el diálogo sin aplicar modificaciones. |

---

## 4. Catálogo Detallado de Reglas de Negocio

### `RN-GLO-001` -- Auditoría Transaccional
Registro obligatorio de usuario gestor validador, timestamp UTC, dirección IP, dictamen (`Aprobado` o `Rechazado`), motivo de rechazo si aplica, y nuevo estado transicionado.

### `RN-GLO-002` -- Control de Acceso por Roles (RBAC)
Acceso exclusivo a usuarios de Integratel con rol `ROLE_GESTOR_INTEGRATEL` y scope `mas-despliegue:obra:validar`.

### `RN-MAS-004` -- Premisa de Estado Pre-Liquidado
Solo se habilitan las acciones de validación si la obra se encuentra estrictamente en estado `PRE-LIQUIDADO`.

### `RN-MAS-006` -- Detección de Discrepancia Financiera para Edición de OC
Si el costo final liquidado de la PO difiere del costo inicial de la Orden de Compra, el sistema activa la marca `flg_solicitud_edic = 1`, generando de forma obligatoria la solicitud de Edición de OC (Tipo 2).

### `RN-MAS-027` -- Auditoría Obligatoria de Evidencias
Para procesar la aprobación unitaria, el sistema verifica que el gestor haya interactuado con la descarga del archivo de evidencias (`MSG-MAS-035`) y que la obra no posea solicitudes de edición previas pendientes de resolución (`MSG-MAS-036`).

### `RN-MAS-028` -- Bifurcación de Solicitudes y Transición de Estados
Al aprobar:
* **Con Edición (`flg_solicitud_edic = 1`):** Genera Solicitud de Edición de OC (Tipo 2), Solicitud de Certificación de OC (Tipo 3) y transiciona la obra al estado **`TERMINADO`**.
* **Sin Edición (`flg_solicitud_edic = 0`):** Genera únicamente la Solicitud de Certificación de OC (Tipo 3) y transiciona la obra directamente al estado **`EN CERTIFICACIÓN`**.
* **Rechazo:** Exige ingreso de motivo y retorna la obra a **`EN OBRA`** (`MSG-MAS-037`).

### `RN-MAS-029` -- Control de Quiebre por Exceso de Porcentaje
Si el incremento de costo de la edición excede el tope porcentual paramétrico configurado para el contrato, la obra se desvía a la bandeja de Quiebre por Porcentaje de Edición (`MSG-MAS-038`).

---

## 5. Flujo Operativo de Validación y Bifurcación

```mermaid
flowchart TD
    subgraph S1 ["1. Búsqueda y Auditoría"]
        A(["🟢 Inicio: Obra en PRE-LIQUIDADO"]) --> B["Gestor accede a Bandeja Validación"]
        B --> C["Inspeccionar partidas: Editar PTR"]
        B --> D["Descargar expediente: Evidencias"]
        D --> E["Registrar marca de auditoría documental"]
    end

    subgraph S2 ["2. Decisión del Gestor"]
        C --> F{"¿Dictamen del Gestor?"}
        E --> F
        F -->|Rechazar| G["Ingresar motivo de no conformidad"]
        G --> H["Transicionar Itemplan a: EN OBRA"]
        H --> I["Emitir Notificación: MSG-MAS-037"]
        I --> J(["🔴 Fin: Retorno a Contrata"])
        F -->|Aprobar| K{"¿Evidencias fueron revisadas?"}
    end

    subgraph S3 ["3. Verificaciones Pre-Aprobación"]
        K -->|No| L["Bloquear con MSG-MAS-035"]
        K -->|Sí| M{"¿Solicitudes pendientes activas?"}
        M -->|Sí| N["Bloquear con MSG-MAS-036"]
        M -->|No| O["Aprobar PO de Mano de Obra"]
    end

    subgraph S4 ["4. Bifurcación Transaccional"]
        O --> P{"¿Monto Liquidado != Monto Inicial OC?"}
        P -->|Sí: Con Variación Económica| Q["Generar Solicitud EDICIÓN OC (Tipo 2)"]
        Q --> R["Generar Solicitud CERTIFICACIÓN OC (Tipo 3)"]
        R --> S["Transicionar Estado a: TERMINADO"]
        S --> T["Emitir Mensaje: MSG-MAS-SUC-006"]
        T --> U(["🟢 Fin: Obra Terminada en Espera de Adenda y Firma"])
        P -->|No: Monto Idéntico| V["Generar Solicitud CERTIFICACIÓN OC (Tipo 3)"]
        V --> W["Transicionar Estado a: EN CERTIFICACIÓN"]
        W --> X["Emitir Mensaje: MSG-MAS-SUC-006"]
        X --> Y(["🟢 Fin: Habilitada para Firma Digital"])
    end
```

---

## 6. Prototipo y Especificación de Interfaz To-Be

### 6.1 Bandeja de Validación
* Grilla con paginación server-side, ordenamiento por fecha de pre-liquidación y badges de estado:
  * `Pre Liquidado`: Púrpura suave.
  * `Terminado`: Verde oliva.
  * `En Certificación`: Azul cielo.
* Columna `ACCIÓN` con iconos interactivos y tooltips descriptivos.

### 6.2 Modal de Confirmación de Aprobación
* Cuadro de diálogo modal centrado con el mensaje *"¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra"*.
* Botón de confirmación con spinner mientras se procesa la bifurcación de solicitudes.

---

## 7. Escenarios de Negocio y Casos de Excepción

### 7.1 Escenario de Obra con Edición (Pase a `TERMINADO`)
El gestor audita una obra cuyo costo final liquidado ascendió a S/ 3,120.50 frente a una OC de S/ 2,742.14. Revisa las evidencias, pulsa `Aprobar Validación` y confirma. El sistema genera la solicitud de Edición de OC (Tipo 2) y la de Certificación (Tipo 3), pasando la obra al estado `TERMINADO`.

### 7.2 Escenario de Obra sin Edición (Pase a `EN CERTIFICACIÓN`)
Una obra liquidada exactamente por el monto de la OC inicial es validada por el gestor. Al no haber variaciones presupuestales, el sistema genera únicamente la solicitud de Certificación (Tipo 3) y transiciona la obra de forma directa a `EN CERTIFICACIÓN`, dejándola lista para la firma del acta.

### 7.3 Escenario de Rechazo de Liquidación
El gestor detecta fotos no concluyentes de la instalación de antenas. Hace clic en `Rechazar`, ingresa: *"Fotografías de conectores sin rotulación técnica"*. La obra retrocede a `EN OBRA` y la contrata recibe la notificación `MSG-MAS-037` para corregir.

---

## 8. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @funcional @validacion_obra
Característica: Validación de la Obra en Bandeja y Bifurcación de Solicitudes

  @smoke @happy_path @con_edicion
  Escenario: Validación aprobada con variación de costo pasando a estado TERMINADO
    Dado que el gestor audita una obra en estado "PRE-LIQUIDADO"
    Y descargó previamente las evidencias fotográficas
    Y el costo final liquidado difiere del monto de creación de la OC
    Cuando el gestor aprueba la validación en el modal interactivo
    Entonces se genera la solicitud de Edición de OC en estado "PENDIENTE"
    Y se genera la solicitud de Certificación en estado "EN ESPERA DE ACTA"
    Y el Itemplan transiciona al estado "TERMINADO"

  @happy_path @sin_edicion
  Escenario: Validación aprobada sin discrepancia económica pasando a EN CERTIFICACIÓN
    Dado que la obra pre-liquidada tiene costo final idéntico al de compra
    Cuando el gestor confirma la aprobación
    Entonces se genera únicamente la solicitud de Certificación
    Y el Itemplan avanza directamente a "EN CERTIFICACIÓN"

  @happy_path @rechazo
  Escenario: Rechazo de liquidación con retorno a EN OBRA
    Dado que el gestor detecta evidencias fotográficas no conformes
    Cuando presiona "Rechazar" e ingresa el motivo de disconformidad
    Entonces la obra retorna al estado "EN OBRA" con notificación "MSG-MAS-037"

  @negative @sin_revision_evidencia
  Escenario: Bloqueo de validación si no se descargaron las evidencias previamente
    Dado que el gestor no ha interactuado con la descarga de evidencias
    Cuando intenta presionar "Aprobar Validación"
    Entonces el sistema bloquea la acción con el mensaje "MSG-MAS-035"
```

---

## 9. Evidencias Visuales As-Is

### Referencias del Proceso en Pantalla
* `assets/01_bandeja_validacion_acceso.png`: Acceso a la Bandeja de Validación en el menú.
* `assets/02_filtro_itemplan_bandeja_validacion.png`: Filtros de búsqueda por Itemplan y Subproyecto.
* `assets/03_acciones_disponibles_validacion_obra.png`: Iconos de acción por fila en la grilla.
* `assets/04_confirmacion_aprobacion_transicion_estado.png`: Modal de confirmación de aprobación.

---

## 10. Dependencias y Quality Gates Funcionales

### 10.1 Dependencias del Negocio
* **Entrada:** La obra debe encontrarse pre-liquidada con partidas y evidencias cargadas (`HU-MAS-011`).
* **Salida con Edición:** Gestión de la adenda de OC por GETEC en SAP (`HL-118`).
* **Salida General:** Circuito secuencial de 4 niveles de firmas digitales del Acta de Certificación (`HL-119`).

### 10.2 Quality Gates de Aceptación Funcional
* [x] Verificación de la bifurcación de estados (`TERMINADO` vs. `EN CERTIFICACIÓN`).
* [x] Auditoría obligatoria de evidencias como candado de calidad.
