---
id: HU-MAS-009-funcional
title: Especificación Funcional -- Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: validacion_cotizacion
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-008
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-002
  - RN-MAS-013
  - RN-MAS-021
  - RN-MAS-022
status: Ready_for_Development
priority: High
---

# HU-MAS-009 -- Especificación Funcional
## Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`) con permisos de supervisión técnica y aprobación presupuestal de obras de despliegue.
* **Quiero:** Visualizar en la bandeja de obras aquellas solicitudes en estado `EN APROBACIÓN`, verificar la pertinencia de las partidas y montos cotizados por la contrata, y ejecutar la decisión de evaluación (`validar` o `Rechazar`) desde un modal interactivo de confirmación.
* **Para:** Asegurar el cumplimiento de los contratos marco vigentes, controlar la suficiencia presupuestal corporativa, derivar de forma ágil e inmediata a ejecución en campo (`EN OBRA`) a las obras bajo modalidad de Bolsa mediante Fast-Track sin trámites redundantes de compra, canalizar obras regulares hacia la generación de Orden de Compra (`PDT. OC`), y devolver a corrección (`REGISTRADO`) las cotizaciones inconsistentes.

---

## 2. Justificación y Necesidad de Negocio

En el ciclo operativo de despliegue de redes móviles (+Despliegue), tras la cotización de partidas de Mano de Obra por parte de la contratista (`HU-MAS-008`), es indispensable un control formal de calidad económica antes de comprometer fondos presupuestales.

La presente especificación establece un mecanismo de decisión interactivo que optimiza los tiempos de gestión mediante:
1. **Validación Contractual y de Costo:** Bloqueo automático ante empresas colaboradoras sin contrato marco vigente o solicitudes por debajo del umbral mínimo de facturación (S/ 30.00).
2. **Control Presupuestal Automatizado:** Validación de saldos en elementos PEP (CAPEX) o bolsas presupuestales (OPEX) antes de generar órdenes de compra.
3. **Mecanismo Fast-Track para Obras Bolsa:** Eliminación de cuellos de botella en obras dependientes de contratos bolsa o ítems hijos, permitiendo su avance directo al estado `EN OBRA` reutilizando la Orden de Compra global.
4. **Ciclo de Subsanación Transparente:** Retorno inmediato al estado `REGISTRADO` ante rechazo, permitiendo que la contrata recotice sin fricción administrativa.

---

## 3. Matriz de Controles y Comportamiento de Pantalla

### 3.1 Grilla de Obras: Módulo `Consulta +Despliegues`

| Control / Columna | Tipo de Elemento | Obligatorio | Comportamiento en Interfaz |
| :--- | :--- | :---: | :--- |
| **Filtro GESTOR** | Selector desplegable | No | Permite al gestor filtrar las obras asignadas a su supervisión. |
| **Filtro ESTADO** | Selector desplegable | No | Permite acotar por el estado operativo de la obra (`En Aprobación`). |
| **Botón CONSULTAR** | Botón de acción primaria | Sí | Ejecuta la búsqueda reactiva y puebla la grilla de resultados. |
| **ITEMPLAN** | Enlace / Texto destacado | No | Identificador único de la obra (ej. `26-1920000015`). Al hacer clic despliega el resumen ejecutivo. |
| **ESTADO PLAN** | Etiqueta de estado (Badge) | No | Muestra el estado actual. El icono de validación solo se activa si el estado es `En Aprobación`. |
| **TIPO PRESUP** | Etiqueta informativa | No | Señala la fuente de financiamiento: `CAPEX` o `OPEX`. |
| **IMPORTE COTIZADO** | Numérico monetario (PEN) | No | Monto total valorizado presentado por la Empresa Colaboradora. |
| **CONTRATO MARCO** | Texto alfanumérico | No | Código del contrato suscrito con la contratista asignada. |
| **PROVEEDOR** | Texto informativo | No | Razón social de la Empresa Colaboradora asignada. |
| **Acción: Validar Cotización** | Botón / Icono interactivo | Sí | Icono de verificación circular. Habilitado exclusivamente en estado `En Aprobación`. Al pulsarlo abre el modal de decisión. |

### 3.2 Modal Interactivo: `SELECCIONAR UNA OPCIÓN`

| Opción / Botón | Tipo de Acción | Estilo Visual | Efecto Funcional |
| :--- | :--- | :--- | :--- |
| **validar** | Aprobación | Énfasis principal | Dispara las validaciones de contrato, costo mínimo y presupuesto. Si cumple, aprueba y transiciona a `PDT. OC` o `EN OBRA` (Fast-Track). |
| **Rechazar** | Desaprobación | Alerta / Peligro | Cancela la cotización actual, transiciona la obra a `REGISTRADO` y habilita a la contrata para recotizar. |
| **Cancelar** | Salida neutra | Borde secundario | Cierra el cuadro de diálogo sin alterar datos ni estados. |

---

## 4. Catálogo Detallado de Reglas de Negocio

### `RN-GLO-001` -- Auditoría Transaccional
Toda acción de validación o rechazo debe registrar en la bitácora de auditoría el identificador del Gestor Integratel, la fecha y hora exacta en UTC, la dirección IP del cliente y el estado inicial y final de la obra.

### `RN-GLO-002` -- Control de Acceso por Roles (RBAC)
Únicamente los usuarios autenticados con el rol `ROLE_GESTOR_INTEGRATEL` y permiso específico de decisión de cotizaciones pueden visualizar y accionar el modal de aprobación.

### `RN-MAS-002` -- Retorno por Rechazo de Cotización a la Contrata
Si el Gestor Integratel determina que la cotización contiene partidas improcedentes o discrepancias de metrado, selecciona `Rechazar`. El sistema cancela la propuesta económica y retorna la obra automáticamente al estado `REGISTRADO`, emitiendo la notificación oficial `MSG-MAS-029`.

### `RN-MAS-013` -- Gestión Presupuestal en Obras Bolsa
Las obras catalogadas como ítems hijos de una bolsa presupuestal operan bajo el marco financiero del contenedor principal, quedando exentas de la tramitación de una Orden de Compra externa individual.

### `RN-MAS-021` -- Enrutamiento Fast-Track para Obras Bolsa e Itemplans Hijos
Al momento de la aprobación (`validar`):
* Si la obra es de tipo OC Bolsa o es un Itemplan Hijo: El sistema asigna automáticamente la Orden de Compra y código de Cesta de la bolsa contenedora, marca la orden como atendida y transiciona la obra directamente al estado **`EN OBRA`** emitiendo `MSG-MAS-028`.
* Si es una obra estándar: El sistema transiciona al estado **`PDT. OC`** emitiendo `MSG-MAS-SUC-003` para su gestión de compra ante el área correspondiente.

### `RN-MAS-022` -- Verificación Concurrente Presupuestal y Contractual
Antes de formalizar cualquier aprobación, el sistema valida obligatoriamente:
1. **Contrato Marco Activo:** La contrata asignada debe poseer un contrato marco en estado vigente. Si está vencido o inactivo, bloquea con `MSG-MAS-025`.
2. **Umbral de Costo Mínimo:** La cotización debe ser estrictamente superior a S/ 30.00 (salvo exenciones parametrizadas de subproyecto). Si no alcanza el umbral, bloquea con `MSG-MAS-026`.
3. **Disponibilidad de Fondos:** En CAPEX, verifica existencia de saldo suficiente en la bolsa o elemento PEP. Si no hay saldo, bloquea y transfiere a la bandeja de quiebres presupuestales emitiendo `MSG-MAS-027`. En OPEX, corrobora la cuota presupuestal proyectada.

---

## 5. Flujo Operativo y Máquina de Estados

```mermaid
flowchart TD
    subgraph S1 ["1. Consulta y Selección"]
        A(["🟢 Inicio: Obra en Revisión"]) --> B["Consultar Obra en Bandeja<br>Estado: EN APROBACIÓN"]
        B --> C["Hacer clic en acción: Validar Cotización"]
        C --> D["Desplegar Modal: SELECCIONAR UNA OPCIÓN"]
    end

    subgraph S2 ["2. Decisión del Gestor"]
        D --> E{"¿Qué acción selecciona el Gestor?"}
        E -->|Cancelar| F(["🔴 Cierre sin cambios"])
        E -->|Rechazar| G["Cancelar PO de Cotización"]
        G --> H["Transicionar Estado a: REGISTRADO"]
        H --> I["Emitir Notificación: MSG-MAS-029"]
        I --> J(["🔴 Fin: Retorno a Contrata"])
        E -->|Validar| K["Evaluar Reglas Pre-Aprobación"]
    end

    subgraph S3 ["3. Verificaciones de Negocio"]
        K --> L{"¿Contrato Marco Vigente?"}
        L -->|No| M["Bloquear Aprobación: MSG-MAS-025"]
        L -->|Sí| N{"¿Monto Total > S/ 30.00?"}
        N -->|No| O["Bloquear Aprobación: MSG-MAS-026"]
        N -->|Sí| P{"¿Existe Presupuesto en PEP / Bolsa?"}
        P -->|No| Q["Bloquear y Derivar a Quiebre: MSG-MAS-027"]
        P -->|Sí| R["Aprobar PO de Mano de Obra"]
    end

    subgraph S4 ["4. Bifurcación y Transición"]
        R --> S{"¿Modalidad OC Bolsa o Itemplan Hijo?"}
        S -->|Sí: Ruta Fast-Track| T["Heredar OC y Cesta de la Bolsa"]
        T --> U["Transicionar Estado a: EN OBRA"]
        U --> V["Emitir Mensaje: MSG-MAS-028"]
        V --> W(["🟢 Fin: Obra en Ejecución"])
        S -->|No: Ruta Estándar| X["Generar Solicitud Creación OC"]
        X --> Y["Transicionar Estado a: PDT. OC"]
        Y --> Z["Emitir Mensaje: MSG-MAS-SUC-003"]
        Z --> AA(["🟢 Fin: En Espera de OC"])
    end
```

---

## 6. Prototipo y Especificación de Interfaz To-Be

### 6.1 Bandeja de Consulta +Despliegues (Comportamiento To-Be)
* **Barra de Filtros:** Controles de búsqueda responsivos (Gestor, Proyecto, Subproyecto, Itemplan y Rango de Fechas).
* **Grilla Reactiva:** Tabla con ordenamiento dinámico, paginación server-side y badges cromáticos por estado:
  * `EN APROBACIÓN`: Amarillo ámbar con animación de atención.
  * `PDT. OC`: Azul corporativo.
  * `EN OBRA`: Verde esmeralda.
  * `REGISTRADO`: Gris neutro.
* **Columna de Acciones:** Agrupador de iconos con tooltips explicativos:
  * `Validar Cotización` (Check activo únicamente en `EN APROBACIÓN`).
  * `Ver Detalle` (Visualización de partidas cotizadas).

### 6.2 Modal de Decisión: `SELECCIONAR UNA OPCIÓN`
* **Cabecera:** Título claro `SELECCIONAR UNA OPCIÓN` acompañado del código del Itemplan evaluado.
* **Cuerpo:** Resumen ejecutivo de la cotización:
  * Monto cotizado total en moneda local.
  * Nombre de la contratista y contrato marco.
  * Tipo de presupuesto (`CAPEX` / `OPEX`).
* **Botonera de Acción:**
  * Botón `validar` (Púrpura corporativo, spinner al pulsar).
  * Botón `Rechazar` (Rojo suave / Borde destructivo).
  * Botón `Cancelar` (Gris neutro de descarte).

---

## 7. Escenarios de Negocio y Casos de Excepción

### 7.1 Escenario Óptimo: Aprobación Estándar a `PDT. OC`
El Gestor revisa una obra individual CAPEX con contrato marco activo y saldo disponible. Selecciona `validar`. El sistema aprueba la cotización, descuenta la reserva del PEP, crea la solicitud de compra y transiciona la obra a `PDT. OC`. La grilla se refresca y la obra queda lista para atención por compras.

### 7.2 Escenario Fast-Track: Aprobación Inmediata a `EN OBRA`
El Gestor valida una obra tipificada como Itemplan Hijo de un contrato marco bolsa. Al pulsar `validar`, el sistema detecta la jerarquía, asocia la OC macro de la bolsa y promueve la obra directamente a `EN OBRA`. La contratista queda facultada para comenzar la ejecución de inmediato sin esperar emisión de OC en SAP.

### 7.3 Escenario de Rechazo con Subsanación
El Gestor identifica partidas sobredimensionadas. Presiona `Rechazar`. El sistema cancela la PO, devuelve la obra a `REGISTRADO` y envía una notificación automática a la contrata indicando el rechazo para que corrija su archivo de partidas y vuelva a cotizar.

### 7.4 Caso de Excepción: Quiebre Presupuestal
Al intentar validar, el servicio de control presupuestal reporta saldo insuficiente en la PEP asignada. El sistema interrumpe la transacción, no modifica el estado a `PDT. OC` y cataloga la obra en la bandeja de quiebres presupuestales, mostrando la alerta explicativa `MSG-MAS-027`.

---

## 8. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @funcional @validacion_cotizacion
Característica: Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track

  @smoke @happy_path
  Escenario: Validación exitosa de cotización individual pasando a estado Pendiente de OC
    Dado que el Gestor Integratel visualiza una obra en estado "EN APROBACIÓN"
    Y la contrata tiene su contrato marco activo
    Y el monto de cotización es superior a S/ 30.00
    Y existe presupuesto suficiente en el elemento PEP asignado
    Cuando el gestor pulsa "validar" en el modal de decisión
    Entonces el sistema confirma la aprobación de la cotización
    Y actualiza el estado de la obra a "PDT. OC"
    Y muestra la notificación de éxito "MSG-MAS-SUC-003"
    Y la bandeja de obras se actualiza automáticamente

  @happy_path @fast_track
  Escenario: Aprobación Fast-Track para obra bajo modalidad Bolsa transicionando directamente a EN OBRA
    Dado que la obra en estado "EN APROBACIÓN" pertenece a una modalidad de "OC Bolsa"
    Y el contrato marco y el saldo de la bolsa se encuentran conformes
    Cuando el gestor selecciona la acción "validar"
    Entonces el sistema hereda la Orden de Compra de la bolsa principal
    Y avanza el estado de la obra directamente a "EN OBRA"
    Y emite el mensaje informativo "MSG-MAS-028"

  @happy_path @rechazo
  Escenario: Rechazo de cotización retornando la obra a estado REGISTRADO
    Dado que el gestor detecta metrados incorrectos en la cotización presentada
    Cuando pulsa "Rechazar" en el cuadro de decisión
    Entonces el sistema anula la cotización vigente
    Y retorna el estado de la obra a "REGISTRADO"
    Y emite la confirmación "MSG-MAS-029" habilitando a la contrata para recotizar

  @negative @contrato_vencido
  Escenario: Bloqueo de validación cuando el contrato marco no se encuentra activo
    Dado que la empresa colaboradora posee su contrato marco inactivo o vencido
    Cuando el gestor intenta pulsar "validar"
    Entonces el sistema bloquea el avance de la obra
    Y muestra el mensaje de restricción "MSG-MAS-025" manteniendo el estado "EN APROBACIÓN"

  @validation @saldo_agotado
  Escenario: Bloqueo por saldo presupuestal insuficiente y derivación a quiebres
    Dado que la bolsa o elemento PEP no dispone de fondos suficientes para cubrir el importe
    Cuando el gestor solicita "validar"
    Entonces el sistema interrumpe el trámite
    Y canaliza la obra a la bandeja de quiebres presupuestales con la notificación "MSG-MAS-027"
```

---

## 9. Evidencias Visuales As-Is

### Referencia 01: Modal de Decisión en Bandeja de Obras
* **Ubicación del archivo:** `assets/01_modal_validacion_cotizacion.png`
* **Descripción funcional:** Captura del sistema actual evidenciando la fila de la obra `26-1920000015` en estado `En Aprobación`, el tipo de presupuesto `CAPEX`, importe cotizado de `S/ 2,742.14`, proveedor `SETELSA` y el cuadro modal emergente con los botones `validar`, `Rechazar` y `Cancelar`.

---

## 10. Dependencias y Quality Gates Funcionales

### 10.1 Dependencias del Negocio
* **Entrada:** La obra debe haber concluido satisfactoriamente la cotización de partidas de Mano de Obra en la estación móvil (`HU-MAS-008`).
* **Salida Estándar:** Conexión con el proceso de creación y atención de Orden de Compra por GETEC (`HU-MAS-010`).
* **Salida Fast-Track:** Habilitación directa para inicio de ejecución física y liquidación de obra (`HU-MAS-011`).

### 10.2 Quality Gates de Aceptación Funcional
* [x] Aprobación formal del Product Owner sobre las condiciones de bifurcación Fast-Track vs. Estándar.
* [x] Validación de no regresión en la máquina de estados de +Despliegue (`obras_despliegue.md`).
* [x] Catálogo de mensajes y advertencias homologado con el glosario oficial.
