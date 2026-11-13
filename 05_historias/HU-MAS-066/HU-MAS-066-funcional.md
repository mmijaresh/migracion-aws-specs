# Especificación Funcional: HU-MAS-066 - Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase

## 1. Información General y Metadatos del Negocio
- **Código de Historia:** HU-MAS-066
- **Título de la Historia:** Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase
- **Dominio:** Más Despliegue (`mas_despliegue`)
- **Bounded Context:** Presupuesto y Configuración Financiera OPEX (`presupuesto`)
- **Épica Padre:** HL-134 - Configuración de Presupuestos y Enlaces Operativos OPEX
- **Módulo Operativo:** Mantenimiento Línea OPEX por Fase y Transferencias (`linea_opex_fase`)
- **Actores de Negocio:**
  - **Analista GETEC:** Formulador operativo responsable de capturar los techos presupuestales autorizados y aplicar ampliaciones o reducciones acordadas.
  - **Supervisor Financiero OPEX:** Auditor de control presupuestal que valida que los ajustes no generen inconsistencias ni saldos en sobregiro.
- **Flujo de Proceso Vinculado:** `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`)
- **Complejidad / Estimación:** Media / 8.00 Story Points (10h Dev, 2h QA, 4h Arq = 24h Totales)
- **Estado:** Generado (`Generated`)

---

## 2. Descripción de Negocio y Alcance Operativo

### 2.1 Contexto de Negocio
Durante el ciclo de vida fiscal en **+Despliegue**, los contratos marco operativos (como el contrato SBE y mantenimiento de fibra óptica o radiobases) requieren ajustes dinámicos de sus techos presupuestales. Cuando la dirección corporativa autoriza inyecciones de fondos por incremento de demanda o, por el contrario, requiere reducciones controladas de gastos no ejecutados, el equipo de gestión operativa (GETEC) debe actualizar formalmente los montos en la plataforma.

Para evitar que una reducción de presupuesto deje al descubierto órdenes de compra ya emitidas o en trámite de liquidación con proveedores, el sistema debe gobernar estrictamente que ningún nuevo techo pueda fijarse por debajo del importe ya comprometido ($\text{Monto Real} + \text{Monto Proyectado}$). Asimismo, cada alta o modificación debe registrarse con trazabilidad inmutable de auditoría.

### 2.2 Declaración de Historia de Usuario (Rol / Beneficio / Necesidad)
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** acceder a un formulario modal interactivo para registrar un nuevo techo presupuestal o ajustar el importe vigente de una Línea OPEX en una Fase anual específica,  
**Para** gobernar formalmente la capacidad de gasto de las operaciones ante ampliaciones o reducciones presupuestales, garantizando que el nuevo techo cubra los compromisos preexistentes y manteniendo la integridad financiera del sistema (`RN-MAS-022`, `RN-GLO-001`).

### 2.3 Objetivos Operativos
1. Proveer un formulario emergente modal asistido (`mdlGestionPresupuestoLinea`) que opere de forma contextual en dos modos:
   - **Modo Creación:** Alta de techo presupuestal para una Línea OPEX y Fase que no tengan registro previo.
   - **Modo Edición / Ajuste:** Modificación del techo financiero para una línea y fase ya existentes.
2. Validar en tiempo real que el monto presupuestado sea un valor positivo mayor a cero y formateado con máscara monetaria en Soles (`S/ #,##0.00`).
3. En modo edición, mostrar al operador el umbral mínimo obligatorio ($\text{Monto Real} + \text{Monto Proyectado}$) y bloquear el guardado si el valor ingresado es inferior a dicho umbral (`RN-MAS-022`).
4. Auditar inmutablemente la operación registrando el usuario operador, fecha y hora oficial del servidor (`RN-GLO-001`).
5. Actualizar reactivamente la consola principal (`HU-MAS-065`) recalculando el saldo disponible y el semáforo de alerta.

---

## 3. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento Esperado | Tipo |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-010`** | **Exclusividad de Gasto Operativo OPEX** | Los techos parametrizados aplican exclusivamente a líneas de gasto corriente anualizado. Queda prohibida la imputación o mezcla con fondos de inversión de capital (CAPEX). | Clasificación de Dominio |
| **`RN-MAS-022`** | **Techo Mínimo Comprometido y Control de Sobregiro** | Al modificar un presupuesto existente, el nuevo techo no puede ser inferior a la suma del monto real liquidado y el monto proyectado comprometido: $\text{Presupuesto Nuevo} \ge \text{Monto Real} + \text{Monto Proyectado}$. Se prohíbe generar saldos disponibles negativos por ajuste de techo. Si se incumple, se bloquea la operación con `MSG-MAS-ERR-066`. | Control Financiero Bloqueante |
| **`RN-GLO-001`** | **Auditoría Transaccional Obligatoria** | Todo registro o actualización de techo persiste inmutablemente el identificador del usuario autenticado, la fecha/hora del servidor y el estado activo (`1`). | Trazabilidad y Auditoría |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | Solo usuarios autenticados con roles autorizados (`Analista GETEC` o `Supervisor Finanzas`) que posean el scope `mas_despliegue:presupuesto:linea_fase:write` pueden guardar o ajustar presupuestos. | Seguridad y Permisos |

---

## 4. Diagrama de Flujo de Negocio (Swimlanes Operativos)

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Modal mdlGestionPresupuestoLinea)"]
        UI_OPEN["1. Clic en 'Asignar Techo' o icono de edición en HU-MAS-065"]
        UI_FORM["2. Formulario: Selección de Línea, Fase y Captura de Monto"]
        UI_VERIF["3. Validación reactiva de monto en cliente"]
        UI_SAVE["4. Clic en 'Guardar Presupuesto'"]
        UI_ERR["5a. Alerta de error: Monto inferior a comprometido"]
        UI_OK["5b. Notificación de éxito MSG-MAS-SUC-066 y recarga de grilla"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_AUTH{"¿Usuario cuenta con scope write? (RN-GLO-002)"}
        VAL_OPEX{"¿Línea es de naturaleza OPEX? (RN-MAS-010)"}
        VAL_MINIMO{"¿Monto >= Real + Proyectado? (RN-MAS-022)"}
        PERSIST_DB["Insertar o Actualizar lineaopex_fase con auditoría (RN-GLO-001)"]
    end

    A --> UI_OPEN
    UI_OPEN --> UI_FORM
    UI_FORM --> UI_VERIF
    UI_VERIF --> UI_SAVE
    UI_SAVE --> VAL_AUTH

    VAL_AUTH -- "No autorizado" --> UI_ERR
    VAL_AUTH -- "Autorizado" --> VAL_OPEX

    VAL_OPEX -- "Válido" --> VAL_MINIMO
    VAL_MINIMO -- "Monto inferior (Inválido)" --> UI_ERR
    VAL_MINIMO -- "Monto suficiente (Válido)" --> PERSIST_DB

    PERSIST_DB --> UI_OK
    UI_OK --> A
```

---

## 5. Diseño y Comportamiento de la Interfaz de Usuario (UI/UX)

### 5.1 Estructura del Modal Asistido (`mdlGestionPresupuestoLinea`)
El formulario se despliega como un diálogo modal centrado con bloqueo de fondo (*backdrop overlay*) y las siguientes secciones:

1. **Cabecera Dinámica:**
   - En Modo Creación: *"Asignar Nuevo Presupuesto de Línea OPEX por Fase"*.
   - En Modo Edición: *"Ajustar Techo Presupuestal de Línea OPEX"*.
   - Botón de cierre superior derecho (`✕`).
2. **Cuerpo del Formulario (Campos y Controles):**
   - **Campo 1: Línea OPEX (`cboLineaOpex`):**
     - Selector desplegable con autocompletado.
     - En Modo Edición: Se presenta bloqueado (`disabled/read-only`) para proteger la clave de imputación.
   - **Campo 2: Fase Anual (`cboFase`):**
     - Selector de año fiscal.
     - En Modo Edición: Se presenta bloqueado (`disabled/read-only`).
   - **Panel Informativo de Compromisos (`lblMontoComprometidoActual` - Solo Modo Edición):**
     - Despliega en recuadro informativo el detalle de:
       - *Monto Real Liquidado:* `S/ #,##0.00`
       - *Monto Proyectado en OC:* `S/ #,##0.00`
       - *Total Mínimo Comprometido Requerido:* `S/ #,##0.00` (Destacado en negrita).
   - **Campo 3: Monto de Presupuesto Base (`txtMontoPresupuesto`):**
     - Input numérico con máscara de moneda (`S/ #,##0.00`).
     - Validación en cliente: Requiere valor numérico $> 0$. En modo edición, valida reactivamente que el valor sea mayor o igual al total comprometido.
3. **Pie del Modal (Acciones):**
   - **Botón `btnCancelarPresupuesto`:** Cierra el diálogo sin guardar cambios.
   - **Botón `btnGuardarPresupuesto`:** Botón principal que envía los datos al backend mostrando un indicador de progreso (`spnGuardandoPresupuesto`). Se deshabilita si el formulario es inválido.

### 5.2 Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Oficial / Plantilla | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-MAS-SUC-066`** | Éxito | *"Presupuesto de Línea OPEX registrado/actualizado exitosamente."* | Guardado o ajuste completado con éxito. |
| **`MSG-MAS-ERR-066`** | Bloqueo Financiero | *"El monto de presupuesto ingresado debe ser mayor a cero y no puede ser inferior a la suma del monto real y proyectado ya comprometido."* | Intento de fijar un techo inferior al umbral comprometido (`RN-MAS-022`). |
| **`MSG-MAS-CFS-001`** | Bloqueo de Sesión | *"Su sesión ha expirado, ingrese nuevamente."* | Token JWT caducado. |
| **`MSG-MAS-CNF-066`** | Confirmación | *"¿Está seguro de asignar un presupuesto de S/ {monto} a la línea {linea_opex} para la fase {fase}?"* | Diálogo de advertencia antes de persistir cambios de impacto financiero. |

---

## 6. Escenarios de Aceptación Funcional (Formato BDD / Gherkin)

### Escenario 1: Asignación unitaria exitosa de nuevo presupuesto para Línea OPEX y Fase (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:write" está autenticado en la consola,
- **Y** abrió el modal `mdlGestionPresupuestoLinea` en modo creación,
- **Cuando** selecciona la línea "Mantenimiento Fibra", la fase "2026" e ingresa el monto "1500000.00",
- **Y** presiona el botón `btnGuardarPresupuesto`,
- **Entonces** el sistema valida que no existe techo previo activo para dicha combinación,
- **Y** persiste el registro con estado ACTIVO y datos de auditoría (`RN-GLO-001`),
- **Y** cierra el modal mostrando la confirmación oficial `MSG-MAS-SUC-066`,
- **Y** actualiza la grilla principal reflejando el nuevo presupuesto y saldo disponible.

### Escenario 2: Ajuste y ampliación exitosa de techo presupuestal vigente
- **Dado que** una línea OPEX cuenta con un presupuesto de S/ 1,000,000.00 y un monto comprometido ($\text{Real} + \text{Proyectado}$) de S/ 650,000.00,
- **Cuando** el analista abre el modal de edición, ingresa un nuevo presupuesto de S/ 1,200,000.00 y presiona "Guardar Presupuesto",
- **Entonces** el sistema valida que el nuevo techo supera el umbral comprometido (`RN-MAS-022`),
- **Y** actualiza el registro recalculando el saldo disponible a S/ 550,000.00,
- **Y** cierra el modal emitiendo la notificación oficial `MSG-MAS-SUC-066`.

### Escenario 3: Bloqueo de ajuste por monto inferior a lo ya comprometido (`RN-MAS-022`)
- **Dado que** una línea OPEX registra una suma de Monto Real + Proyectado de S/ 650,000.00,
- **Cuando** el usuario intenta reducir el presupuesto ingresando un valor de S/ 500,000.00,
- **Entonces** el sistema rechaza la operación,
- **Y** despliega la alerta `lblErrorMontoInvalido` con el mensaje oficial `MSG-MAS-ERR-066`: *"El monto de presupuesto ingresado debe ser mayor a cero y no puede ser inferior a la suma del monto real y proyectado ya comprometido."*,
- **Y** mantiene el modal abierto sin alterar los valores en base de datos.

### Escenario 4: Cancelación de la gestión presupuestal sin guardar cambios
- **Dado que** el usuario modificó el monto en el modal de presupuesto,
- **Cuando** hace clic en el botón `btnCancelarPresupuesto`,
- **Entonces** el modal se cierra y descarta los valores editados sin impacto en la base de datos.

---

## 7. Dependencias y Trazabilidad de Negocio
- **Historia Prerrequisito:**
  - `HU-MAS-065`: Consola de consulta y monitoreo de presupuestos OPEX por fase (pantalla invocadora).
- **Historias Conectadas:**
  - `HU-MAS-067`: Transferencia y rebalanceo presupuestal entre líneas y fases OPEX.
  - `HU-MAS-068`: Carga masiva de presupuestos anuales vía Excel.
- **Microservicio Asignado:** `ms-obras-mas-despliegue` (Módulo Finanzas y Presupuesto).

---

## 8. Controles de Seguridad y Auditoría Operativa
1. **Control de Acceso (RBAC):** El modal y las operaciones transaccionales de escritura exigen el scope OAuth2 `mas_despliegue:presupuesto:linea_fase:write`.
2. **Auditoría Inmutable:** Todo registro de nuevo techo o ajuste de importe guarda el usuario de sesión y la fecha/hora del servidor en `lineaopex_fase`.
3. **Consistencia Contable:** Se previene cualquier modificación arbitraria que genere saldos negativos o comprometa obras preexistentes.

