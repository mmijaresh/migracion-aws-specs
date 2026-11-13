---
id: HU-MAS-045
title: "Especificación Funcional: Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-045 -- Especificación Funcional: Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas Contables y Supervisores Financieros (TDP / GETEC / Finanzas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/openModalLiberarSol`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres OPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el componente interactivo de consulta y selección unívoca de **combinatorias contables autorizadas** para la reasignación de solicitudes de **Orden de Compra bajo gasto corriente (OPEX)** en estado de quiebre. Operando como un subcomponente especializado dentro del diálogo modal de liberación, permite al Analista Financiero inspeccionar en tiempo real el catálogo de combinaciones habilitadas para el subproyecto y la fase activa de la obra (Centro de Costos / CECO, Cuenta Contable, Área Funcional y denominación de la Línea OPEX), exhibiendo el presupuesto disponible proyectado mediante un semáforo visual. El operador puede seleccionar una única combinatoria contable mediante casillas de verificación excluyentes (o ingresar los datos en un formulario de entrada libre si el subproyecto está tipificado como manual), garantizando que las solicitudes no sean imputadas a líneas deficitarias o no autorizadas y bloqueando cualquier intento de modificación de cuenta en solicitudes de certificación técnica.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC o Supervisor Financiero OPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Consultar en tiempo real las combinatorias contables autorizadas para el Itemplan según su subproyecto y fase activa, visualizando el presupuesto y saldo disponible proyectado por Línea OPEX, y seleccionando de forma unívoca la estructura contable de reasignación (o ingresándola en modo manual).
* **Para:** Prevenir la imputación de gastos en líneas OPEX deficitarias o combinatorias no habilitadas por finanzas, asegurando la consistencia entre CECO, Cuenta, Área Funcional y Fase antes de confirmar la liberación de la compra.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista Financiero GETEC** | `ROLE_ANALISTA_GETEC` | Inspección de combinatorias autorizadas, evaluación de saldos proyectados y selección de la fila contable de reasignación. |
| **Supervisor Financiero OPEX** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Validación de combinatorias de gasto corriente y aprobación de reasignaciones presupuestales. |
| **Auditor de Control de Gestión** | `ROLE_AUDITOR_FINANCIERO` | Verificación de la correspondencia entre fases operativas y líneas de presupuesto OPEX asignadas. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe encontrarse autenticado con permisos de consulta sobre combinatorias y quiebres OPEX.
2. La solicitud de compra debe registrarse en la Bandeja de Quiebres OPEX y tener activo el diálogo modal de liberación.
3. La obra debe pertenecer a un subproyecto de gasto corriente con al menos una combinatoria activa asociada a su fase.

### 3.2 Disparadores
* El usuario abre el diálogo modal de liberación de solicitud y selecciona la opción **"CAMBIAR CUENTA"**.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Carga e Inspección de Combinatorias"]
        start_node(["🟢 Inicio: Apertura de Modal de Liberación"]) --> check_cert{"¿Tipo de Solicitud = Certificación?"}
        check_cert -- "Sí" --> lock_cert["🔒 Inhabilitar Cambio de Cuenta MSG-MAS-INF-045"]
        lock_cert --> end_cert(["🔴 Fin: Obliga Modalidad SOLO LIBERAR"])
        check_cert -- "No" --> check_mode{"¿Tipo de Subproyecto?"}
        check_mode -- "Registro Manual" --> show_manual["📝 Desplegar Formulario de Entrada Libre pnlModoManualContable"]
        check_mode -- "Registro Regular" --> fetch_combos["🔍 Consultar Combinatorias Autorizadas y Saldos de la Fase"]
        fetch_combos --> render_grid["📊 Renderizar Grilla tblCombinatoriasOpex"]
    end

    subgraph S2 ["2. Interacción y Selección Excluyente"]
        render_grid --> wait_user["👆 Analista selecciona una fila"]
        wait_user --> click_check["☑️ Clic en Casilla de Fila chkSeleccionarCombinatoria"]
        click_check --> uncheck_others["🔄 Desmarcar automáticamente las demás filas"]
        uncheck_others --> highlight_row["🟩 Resaltar Fila Seleccionada en Verde Claro"]
        highlight_row --> emit_data["📤 Transmitir CECO, Cuenta, Área Funcional y Línea al Formulario Padre"]
    end

    subgraph S3 ["3. Validación de Saldo"]
        show_manual --> input_manual["✍️ Digitar CECO, Cuenta, AF y Seleccionar Línea OPEX"]
        input_manual --> emit_data
        emit_data --> check_saldo{"¿Saldo Proyectado >= Importe de la Solicitud?"}
        check_saldo -- "No" --> warn_saldo["⚠️ Alerta Visual: Línea Deficitaria (Texto en Rojo)"]
        check_saldo -- "Sí" --> ok_saldo["✅ Saldo Suficiente (Texto en Verde)"]
        ok_saldo --> ready_parent["🚀 Habilitar Confirmación en Modal Padre"]
        warn_saldo --> ready_parent
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Inicialización y Detección de Reglas de Negocio
1. Al abrirse el diálogo modal de liberación, el subcomponente detecta el tipo de solicitud de compra.
2. Si la solicitud corresponde a una certificación de obra, se bloquea la posibilidad de modificar la combinatoria contable emitiendo el mensaje informativo `MSG-MAS-INF-045`.
3. Si la solicitud es de creación o edición, el subcomponente evalúa la tipificación del subproyecto:
   * **Modo Regular:** Consulta y lista el catálogo de combinaciones habilitadas para la fase de la obra.
   * **Modo Manual:** Despliega los campos de texto y selector de línea para captura directa.

### Paso 2: Presentación de la Grilla y Análisis de Saldos
1. En modo regular, se despliega la tabla interactiva `tblCombinatoriasOpex` con 8 columnas: Centro de Costos (CECO), Cuenta Contable, Área Funcional, Fase Operativa, Monto de Presupuesto, Saldo Disponible Proyectado, Denominación de la Línea OPEX y Casilla de Selección.
2. Cada saldo disponible proyectado se presenta formateado en moneda nacional (`S/ #,##0.00`) y con codificación semafórica:
   * **Verde:** Si el saldo proyectado es suficiente para cubrir el importe de la solicitud.
   * **Rojo:** Si la línea de gasto resultaría deficitaria tras la atención de la compra.

### Paso 3: Selección Unívoca y Resaltado Visual
1. El analista revisa las líneas disponibles y marca la casilla de verificación correspondiente a la combinatoria elegida.
2. El sistema aplica de forma reactiva la regla de selección unívoca: desmarca inmediatamente cualquier otra casilla previamente seleccionada y aplica un resaltado en color verde claro (`#aee4ae`) sobre la fila activa.
3. Los valores de la combinatoria seleccionada pueblan de inmediato los campos de resumen del formulario padre de liberación.

### Paso 4: Captura en Modo Manual
1. Si el subproyecto requiere registro manual, el analista digita el CECO (alfanumérico de hasta 10 caracteres), la Cuenta Contable (numérico de 10 dígitos) y el Área Funcional, seleccionando la Línea OPEX desde el menú desplegable.
2. Si el usuario intenta confirmar omitiendo la Línea OPEX, el sistema bloquea el avance con el mensaje de advertencia `MSG-MAS-QBO-005`.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Establece que las combinatorias contables listadas corresponden exclusivamente a imputaciones de gasto corriente (CECO, Cuenta Contable, Área Funcional y Línea OPEX), prohibiendo la mezcla con elementos PEP.
* **`RN-MAS-022` -- Disponibilidad Presupuestal OPEX:** Exige que el analista verifique la suficiencia de fondos en el saldo disponible proyectado antes de destrabar la solicitud de compra.
* **`RN-MAS-024` -- Consistencia Contable OPEX y Unicidad de OC:** Asegura que la combinatoria elegida pertenezca al catálogo activo y autorizado para la fase de la obra.
* **Regla de Bloqueo en Certificación:** Prohíbe terminantemente la alteración de la cuenta contable en solicitudes de certificación técnica, preservando la imputación original de la obra.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados e Integridad de Ciclo de Vida:** Mantiene la coherencia histórica de la obra sin regresiones arbitrarias.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Controla el acceso mediante perfiles facultados para la consulta y selección presupuestal.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-045` | Éxito | `"Combinatorias autorizadas de Línea OPEX y saldos proyectados cargados exitosamente."` | Notificación toast informativa en la esquina superior derecha. |
| `MSG-MAS-QBO-005` | Advertencia | `"Debe seleccionar una linea opex para guardar."` | Alerta visual en modo manual si se omite el selector de línea. |
| `MSG-MAS-QBO-006` | Advertencia | `"No hay cuenta nueva a asignar."` | Alerta al intentar confirmar en modo regular sin marcar una combinatoria. |
| `MSG-MAS-QBO-007` | Advertencia | `"Solo se puede asignar una cuenta."` | Advertencia si se intenta forzar selección múltiple. |
| `MSG-MAS-INF-045` | Informativo | `"Las solicitudes de certificación no permiten modificación de combinatoria contable."` | Banner azul informativo en el encabezado del modal de certificación. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`pnlCombinatoriasAutorizadas` (Panel Contenedor):**
  * *Estructura:* Tarjeta reactiva integrada dentro del modal de liberación, que conmuta dinámicamente entre la grilla regular y el panel manual.
* **`tblCombinatoriasOpex` (Grilla de Selección Regular):**
  * *Estructura:* Tabla interactiva con columnas para CECO, Cuenta, Área Funcional, Fase, Presupuesto, Disp. Proyectado, Línea OPEX y Selección.
* **`chkSeleccionarCombinatoria` (Checkbox Excluyente):**
  * *Comportamiento:* Casilla individual con deselección automática de competidores y aplicación de estilo `#aee4ae` sobre la fila seleccionada.
* **`lblDispProyectadoFila` (Etiqueta de Saldo Proyectado):**
  * *Comportamiento:* Muestra el monto disponible proyectado en formato monetario con resaltado condicional verde/rojo según disponibilidad.
* **`pnlModoManualContable` (Panel de Registro Manual):**
  * *Controles:* `txtManualCeco`, `txtManualCuenta`, `txtManualAreaFuncional` y `cboManualLineaOpex`.
* **`spnCargandoCombinatorias` (Indicador de Progreso):**
  * *Comportamiento:* Spinner visual centrado durante la recuperación de datos desde el microservicio.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-045 @smoke @happy_path
Escenario: Carga y selección unívoca de combinatoria contable OPEX en modo regular
  Dado que el analista abre el modal de liberación para una solicitud de creación OPEX de un subproyecto regular
  Cuando el subcomponente consulta las combinatorias autorizadas para el Itemplan
  Entonces renderiza la grilla con las columnas CECO, Cuenta, AF, Fase, Presupuesto, Disp. Proyectado y Línea OPEX
  Y cuando el usuario marca la casilla de verificación de la fila con CECO "PE102030" y Línea "MANTENIMIENTO_FO"
  Entonces dicha fila se resalta en verde
  Y se desmarcan automáticamente las demás filas de la grilla
  Y los datos contables quedan asociados al formulario de liberación

@HU-MAS-045 @negative @no_selection
Escenario: Bloqueo por confirmar cambio de cuenta sin seleccionar ninguna combinatoria
  Dado que el usuario tiene activo el modo cambiar cuenta en un subproyecto regular
  Cuando intenta confirmar la operación sin haber marcado ningún checkbox en la grilla
  Entonces el sistema detiene el avance
  Y muestra la alerta oficial "MSG-MAS-QBO-006"

@HU-MAS-045 @business_rule @certification_lock
Escenario: Inhabilitación automática de cambio de cuenta en solicitudes de certificación
  Dado que la solicitud a liberar es de tipo Certificación (tipo_solicitud == 3)
  Cuando se despliega el modal de liberación
  Entonces la opción "CAMBIAR CUENTA" queda oculta e inhabilitada
  Y se muestra el mensaje informativo "MSG-MAS-INF-045"
  Y el sistema fuerza la modalidad "LIBERAR" para preservar la imputación contable original
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Invocador:** [`Dictamen de Liberación Presupuestal OPEX (HU-MAS-044)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md) — Modal principal que aloja este subcomponente.
* **Módulo Precedente:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) — Consola desde donde se inicia el flujo resolutivo.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

