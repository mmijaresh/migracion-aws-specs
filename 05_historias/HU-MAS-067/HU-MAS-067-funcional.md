# Especificación Funcional: HU-MAS-067 - Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro

## 1. Información General y Metadatos del Negocio
- **Código de Historia:** HU-MAS-067
- **Título de la Historia:** Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro
- **Dominio:** Más Despliegue (`mas_despliegue`)
- **Bounded Context:** Presupuesto y Configuración Financiera OPEX (`presupuesto`)
- **Épica Padre:** HL-134 - Configuración de Presupuestos y Enlaces Operativos OPEX
- **Módulo Operativo:** Mantenimiento Línea OPEX por Fase y Transferencias (`linea_opex_fase`)
- **Actores de Negocio:**
  - **Analista GETEC:** Formulador operativo que evalúa el consumo presupuestal y configura las transferencias de fondos entre partidas.
  - **Supervisor Financiero OPEX:** Autorizador superior de movimientos presupuestales y auditor de balances anualizados.
- **Flujo de Proceso Vinculado:** `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`)
- **Complejidad / Estimación:** Media (Prioridad Alta) / 8.00 Story Points (12h Dev, 2h QA, 6h Arq = 28h Totales)
- **Estado:** Generado (`Generated`)

---

## 2. Descripción de Negocio y Alcance Operativo

### 2.1 Contexto de Negocio
Durante el año operativo en **+Despliegue**, los distintos contratos marco de gasto corriente (OPEX) presentan ritmos de consumo dispares. Mientras que algunos contratos mantienen una ejecución lenta con excedentes de fondos disponibles, otros experimentan una alta demanda imprevista (por ejemplo, incremento en el mantenimiento correctivo por averías de redes móviles), quedando al borde del sobregiro y bloqueando la emisión de nuevas órdenes de compra.

Para evitar tramitar costosas y dilatadas ampliaciones de presupuesto corporativo ante el Directorio, el equipo de gestión operativa y finanzas requiere rebalancear los fondos existentes. Esta operación traslada saldo desde una **Línea Emisora** con holgura financiera hacia una **Línea Receptora** con déficit, garantizando que el techo global corporativo se mantenga inalterado y que la línea cedente no incurra en sobregiro.

### 2.2 Declaración de Historia de Usuario (Rol / Beneficio / Necesidad)
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** acceder a un diálogo modal para seleccionar una Línea OPEX emisora y una Línea OPEX receptora, ingresar un importe y transferir fondos con validación atómica en caliente,  
**Para** rebalancear oportunamente partidas presupuestarias entre contratos con holgura hacia líneas deficitarias con demanda operativa urgente, evitando bloqueos en la cotización y emisión de órdenes de compra sin alterar el techo presupuestal global corporativo (`RN-MAS-022`, `RN-GLO-001`).

### 2.3 Objetivos Operativos
1. Proveer un diálogo modal interactivo (`mdlTransferenciaPresupuestal`) invocado desde la consola principal de presupuestos (`HU-MAS-065`).
2. Implementar listas desplegables filtradas:
   - **Línea Emisora:** Solo muestra líneas operativas con saldo disponible estrictamente mayor a cero.
   - **Línea Receptora:** Muestra las líneas activas de destino, validando en caliente que no coincida con la línea emisora.
3. Incorporar cálculo dinámico y en tiempo real de los saldos proyectados resultantes:
   - *Saldo Proyectado Emisora:* $\text{Saldo Actual Emisora} - \text{Monto a Transferir}$.
   - *Saldo Proyectado Receptora:* $\text{Saldo Actual Receptora} + \text{Monto a Transferir}$.
4. Aplicar validaciones financieras bloqueantes:
   - Rechazar transferencias donde $\text{Monto a Transferir} > \text{Saldo Disponible Emisora}$ (`MSG-MAS-LNF-002`).
   - Rechazar transferencias entre la misma línea y fase (`MSG-MAS-LNF-003`).
5. Ejecutar la operación de forma atómica (débito y crédito simultáneos) y auditar el movimiento en la bitácora histórica (`RN-GLO-001`).

---

## 3. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento Esperado | Tipo |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-010`** | **Exclusividad de Fondos OPEX** | La transferencia opera de forma estricta entre cuentas de gasto corriente (**OPEX**). Se prohíbe reasignar fondos hacia o desde órdenes de inversión de capital (CAPEX). | Clasificación de Dominio |
| **`RN-MAS-022`** | **Control de Sobregiro y Exclusión Mutua** | 1. La línea emisora debe contar con saldo disponible suficiente ($\text{Saldo Disponible} \ge \text{Monto a Transferir}$). Si el monto supera el saldo, el sistema emite el bloqueo `MSG-MAS-LNF-002`.<br>2. La línea emisora y receptora deben ser estrictamente distintas ($\text{idEmisora} \ne \text{idReceptora}$). Si coinciden, se bloquea con `MSG-MAS-LNF-003`. | Control Financiero Bloqueante |
| **`RN-GLO-001`** | **Auditoría Transaccional Inmutable** | Toda transferencia genera un registro inmutable en la bitácora histórica indicando la línea emisora, la línea receptora, el importe transferido, el usuario autenticado y la fecha/hora del servidor. | Auditoría y Trazabilidad |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | Solo usuarios autenticados con roles autorizados (`Analista GETEC` o `Supervisor Finanzas`) que posean el scope `mas_despliegue:presupuesto:linea_fase:transfer` pueden ejecutar transferencias. | Seguridad y Permisos |

---

## 4. Diagrama de Flujo de Negocio (Swimlanes Operativos)

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Modal mdlTransferenciaPresupuestal)"]
        UI_OPEN["1. Clic en 'Transferir' en HU-MAS-065"]
        UI_SELECT["2. Selección de Línea Emisora y Receptora"]
        UI_MONTO["3. Ingreso de Monto y Cálculo de Saldos Proyectados"]
        UI_CONFIRM["4. Clic en 'Confirmar Transferencia'"]
        UI_ERR["5a. Despliegue de Alerta de Bloqueo / Sobregiro"]
        UI_OK["5b. Notificación Toast MSG-MAS-SUC-067 y recarga de grilla"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_SCOPE{"¿Usuario cuenta con scope transfer? (RN-GLO-002)"}
        VAL_MISMA{"¿Línea Emisora == Línea Receptora? (RN-MAS-022)"}
        VAL_FONDOS{"¿Saldo Disponible Emisora >= Monto? (RN-MAS-022)"}
        TX_ATOMIC["Transacción Atómica: Débito en Emisora + Crédito en Receptora"]
        AUDIT_LOG["Persistir histórico en lineaopex_fase_transferencia (RN-GLO-001)"]
    end

    A --> UI_OPEN
    UI_OPEN --> UI_SELECT
    UI_SELECT --> UI_MONTO
    UI_MONTO --> UI_CONFIRM
    UI_CONFIRM --> VAL_SCOPE

    VAL_SCOPE -- "No autorizado" --> UI_ERR
    VAL_SCOPE -- "Autorizado" --> VAL_MISMA

    VAL_MISMA -- "Es la misma línea" --> UI_ERR
    VAL_MISMA -- "Distintas" --> VAL_FONDOS

    VAL_FONDOS -- "Saldo insuficiente" --> UI_ERR
    VAL_FONDOS -- "Saldo suficiente" --> TX_ATOMIC

    TX_ATOMIC --> AUDIT_LOG
    AUDIT_LOG --> UI_OK
    UI_OK --> A
```

---

## 5. Diseño y Comportamiento de la Interfaz de Usuario (UI/UX)

### 5.1 Estructura del Modal de Transferencia (`mdlTransferenciaPresupuestal`)
El diálogo modal se estructura en 3 secciones organizadas para una visualización equilibrada:

1. **Cabecera del Modal:**
   - Icono institucional de rebalanceo presupuestal.
   - Título: *"Transferencia Presupuestal entre Líneas OPEX"*.
   - Botón de cierre superior derecho (`✕`).
2. **Cuerpo del Formulario (Distribución en Columnas):**
   - **Columna Izquierda (Línea Emisora / Origen):**
     - Selector `cboLineaEmisora`: Dropdown con autocompletado; lista únicamente líneas activas con $\text{Saldo Disponible} > 0$.
     - Etiqueta `lblSaldoDisponibleEmisora`: Muestra el saldo disponible actual en color verde (`S/ #,##0.00`).
     - Etiqueta `lblSaldoProyectadoEmisora`: Proyecta el saldo restante tras la deducción del monto ingresado.
   - **Columna Derecha (Línea Receptora / Destino):**
     - Selector `cboLineaReceptora`: Dropdown con autocompletado; valida que no coincida con la emisora.
     - Etiqueta `lblSaldoActualReceptora`: Muestra el saldo actual disponible antes de la transferencia.
     - Etiqueta `lblSaldoProyectadoReceptora`: Proyecta el saldo resultante incrementado en color azul de holgura.
   - **Panel Central (Captura de Monto):**
     - Campo `txtMontoTransferir`: Input numérico con máscara monetaria (`S/ #,##0.00`). Valida que el valor sea mayor a cero y no sobrepase el saldo de la emisora.
     - Alertas reactivas en línea: Mensajes de advertencia en rojo si se detecta intento de sobregiro o misma línea.
3. **Pie del Modal (Acciones):**
   - **Botón `btnCancelarTransferencia`:** Cierra el modal sin enviar solicitudes.
   - **Botón `btnConfirmarTransferencia`:** Botón principal que envía la transacción al backend; se desactiva reactivamente si hay inconsistencias o durante el procesamiento (`spnProcesandoTransferencia`).

### 5.2 Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Oficial / Plantilla | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-MAS-SUC-067`** | Éxito | *"Transferencia presupuestal exitosa."* | Transacción de débito y crédito completada satisfactoriamente. |
| **`MSG-MAS-LNF-002`** | Bloqueo Financiero | *"No existe el monto suficiente."* | El monto a transferir excede el saldo disponible de la línea emisora (`RN-MAS-022`). |
| **`MSG-MAS-LNF-003`** | Validación de Entidad | *"No se puede transferir a la misma linea y fase."* | El usuario selecciona la misma línea como emisora y receptora (`RN-MAS-022`). |
| **`MSG-MAS-ERR-067`** | Validación de Monto | *"El monto a transferir debe ser mayor a cero y no puede superar el saldo disponible de la línea emisora."* | Ingreso de valores negativos, cero o montos no numéricos. |
| **`MSG-MAS-CNF-067`** | Confirmación | *"¿Está seguro de transferir S/ {monto} desde la línea {linea_origen} hacia la línea {linea_destino}?"* | Diálogo de advertencia antes de ejecutar el movimiento de fondos. |

---

## 6. Escenarios de Aceptación Funcional (Formato BDD / Gherkin)

### Escenario 1: Transferencia presupuestal exitosa entre dos líneas OPEX distintas (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:transfer" está autenticado en la consola,
- **Y** la línea emisora "MANTENIMIENTO RED FIBRA 2026" cuenta con un saldo disponible de S/ 100,000.00,
- **Y** la línea receptora "SOPORTE TÉCNICO SITIOS 2026" cuenta con un saldo disponible de S/ 20,000.00,
- **Cuando** abre el modal de transferencia, selecciona ambas líneas e ingresa un monto de S/ 30,000.00,
- **Y** presiona el botón "btnConfirmarTransferencia",
- **Entonces** el sistema valida que las líneas son distintas y que el saldo es suficiente,
- **Y** ejecuta la transferencia transaccional atómica debitando S/ 30,000.00 en la emisora y acreditando S/ 30,000.00 en la receptora,
- **Y** registra el movimiento en la bitácora histórica (`RN-GLO-001`),
- **Y** cierra el modal de transferencia,
- **Y** despliega la confirmación oficial `MSG-MAS-SUC-067`: *"Transferencia presupuestal exitosa."*,
- **Y** actualiza la grilla mostrando los saldos recalculados (Emisora: S/ 70,000.00, Receptora: S/ 50,000.00).

### Escenario 2: Bloqueo de transferencia por saldo insuficiente en la línea emisora (`RN-MAS-022`)
- **Dado que** la línea emisora cuenta con un saldo disponible de S/ 15,000.00,
- **Cuando** el usuario intenta transferir un monto de S/ 25,000.00,
- **Entonces** el sistema bloquea la operación con código HTTP 422 Unprocessable Entity,
- **Y** despliega la alerta oficial `MSG-MAS-LNF-002`: *"No existe el monto suficiente."*,
- **Y** no realiza ningún débito ni crédito en la base de datos.

### Escenario 3: Bloqueo de transferencia hacia la misma línea y fase (`RN-MAS-022`)
- **Dado que** el usuario selecciona una línea como emisora,
- **Cuando** intenta seleccionar exactamente la misma línea como receptora,
- **Entonces** el sistema valida la regla de exclusión mutua,
- **Y** muestra la alerta oficial `MSG-MAS-LNF-003`: *"No se puede transferir a la misma linea y fase."*,
- **Y** mantiene inactivo el botón de confirmación.

### Escenario 4: Cancelación de la transferencia y preservación de saldos
- **Dado que** el usuario seleccionó líneas e ingresó un monto en el modal,
- **Cuando** hace clic en el botón `btnCancelarTransferencia`,
- **Entonces** el modal se cierra sin enviar datos al backend,
- **Y** los saldos de ambas líneas permanecen inalterados.

---

## 7. Dependencias y Trazabilidad de Negocio
- **Historia Prerrequisito:**
  - `HU-MAS-065`: Consola de consulta y monitoreo de presupuestos OPEX por fase (pantalla invocadora).
- **Historias Conectadas:**
  - `HU-MAS-066`: Asignación unitaria y ajuste de techo presupuestal OPEX.
  - `HU-MAS-068`: Carga masiva de presupuestos anuales vía Excel.
- **Microservicio Asignado:** `ms-obras-mas-despliegue` (Módulo Finanzas y Presupuesto).

---

## 8. Controles de Seguridad y Auditoría Operativa
1. **Control de Acceso RBAC:** Acción restringida a roles autorizados con scope `mas_despliegue:presupuesto:linea_fase:transfer`.
2. **Integridad Transaccional:** La operación se ejecuta bajo una transacción atómica con bloqueo pesimista en base de datos para impedir que dos transferencias concurrentes sobregiren la línea emisora.
3. **Auditoría Inmutable:** Cada transferencia queda asentada con identificador de emisor, receptor, monto, fecha/hora oficial y usuario operador en la bitácora `lineaopex_fase_transferencia`.

