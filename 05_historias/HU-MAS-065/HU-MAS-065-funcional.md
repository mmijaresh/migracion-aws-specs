# Especificación Funcional: HU-MAS-065 - Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual

## 1. Información General y Metadatos del Negocio
- **Código de Historia:** HU-MAS-065
- **Título de la Historia:** Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual
- **Dominio:** Más Despliegue (`mas_despliegue`)
- **Bounded Context:** Presupuesto y Configuración Financiera OPEX (`presupuesto`)
- **Épica Padre:** HL-134 - Configuración de Presupuestos y Enlaces Operativos OPEX
- **Módulo Operativo:** Mantenimiento Línea OPEX por Fase y Transferencias (`linea_opex_fase`)
- **Actores de Negocio:**
  - **Analista GETEC:** Responsable de formular y monitorear la disponibilidad y ritmo de consumo presupuestal de cada línea operativa.
  - **Supervisor Financiero OPEX:** Validador superior que audita balances y coordina ampliaciones o transferencias entre líneas deficitarias.
  - **Gestor Integratel / Gestor Móvil:** Consultor operativo que verifica si existe cupo disponible antes de ingresar cotizaciones de obras.
- **Flujo de Proceso Vinculado:** `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`)
- **Complejidad / Estimación:** Baja / 6.00 Story Points (8h Dev, 2h QA, 4h Arq = 20h Totales)
- **Estado:** Generado (`Generated`)

---

## 2. Descripción de Negocio y Alcance Operativo

### 2.1 Contexto de Negocio
En el modelo operativo de **+Despliegue**, los contratos de servicios, mantenimiento preventivo y correctivo de infraestructuras de red móvil se financian mediante partidas presupuestarias de gasto corriente (**OPEX**). Cada año fiscal (fase anual), la Dirección Financiera de Telefónica asigna un techo de presupuesto a cada Línea OPEX formalizada.

A lo largo del ejercicio, los fondos se van consumiendo a través de órdenes de compra ejecutadas (**Monto Real**) o comprometidas en trámite (**Monto Proyectado**). Esta consola actúa como el centro de control financiero único donde los analistas pueden auditar en tiempo real el saldo disponible remanente, identificar tempranamente líneas con riesgo de sobregiro y tomar decisiones oportunas de rebalanceo o inyección de presupuesto antes de que se bloquee la creación de nuevas obras operativas.

### 2.2 Declaración de Historia de Usuario (Rol / Beneficio / Necesidad)
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** acceder a una consola interactiva de consulta para filtrar por Línea OPEX y Fase Anual, y visualizar en una grilla de datos el balance presupuestal de cada línea con el detalle de Presupuesto Base, Monto Real ejecutado, Monto Proyectado y Saldo Disponible,  
**Para** supervisar en tiempo real la salud financiera de las operaciones de Más Despliegue, previniendo sobregiros presupuestales y asegurando la cobertura económica para la emisión de nuevas órdenes de compra (`RN-MAS-022`).

### 2.3 Objetivos Operativos
1. Proveer un panel de filtros intuitivo (`pnlFiltrosLineaFase`) para delimitar las líneas presupuestarias por nombre y fase anual.
2. Desplegar una grilla financiera (`tblPresupuestosLineaFase`) con cálculo dinámico y en tiempo real del saldo disponible remanente.
3. Incorporar un semáforo visual de alerta que clasifique el estado de cada línea según su porcentaje de disponibilidad:
   - **Verde:** Saldo remanente $> 20\%$ del presupuesto base (Saludable).
   - **Ámbar:** Saldo remanente entre $0\%$ y $20\%$ (Alerta de agotamiento).
   - **Rojo:** Saldo remanente $\le 0$ (Agotado / Sobregirado).
4. Servir como consola central anfitriona para invocar las acciones modales de alta/ajuste unitario (`HU-MAS-066`), transferencias entre líneas (`HU-MAS-067`) y carga masiva anual vía Excel (`HU-MAS-068`).

---

## 3. Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Comportamiento Esperado | Tipo |
| :--- | :--- | :--- | :--- |
| **`RN-MAS-010`** | **Exclusividad de Presupuestos OPEX por Fase** | Los presupuestos consultados en esta consola corresponden estrictamente a gasto operativo corriente anualizado. No se mezclan con presupuestos de inversión de capital (CAPEX). | Clasificación de Dominio |
| **`RN-MAS-022`** | **Validación de Disponibilidad y Control de Saldo** | El saldo disponible remanente de cada línea condiciona el cupo máximo para autorizar cotizaciones de obras. Si una línea entra en semáforo rojo ($\text{Disponible} \le 0$), el sistema bloquea automáticamente la aprobación de nuevas obras asociadas a sus subproyectos. | Control Financiero Bloqueante |
| **`RN-GLO-001`** | **Auditoría Inmutable de Balances** | Todo registro visualizado en la consola conserva la trazabilidad histórica de usuario y fecha de última actualización del techo presupuestal. | Auditoría y Trazabilidad |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | Solo usuarios autenticados con roles autorizados (`Analista GETEC`, `Supervisor Finanzas`, `Gestor Integratel`) y scope `mas_despliegue:presupuesto:linea_fase:read` pueden acceder a la consulta. | Seguridad y Permisos |

---

## 4. Diagrama de Flujo de Negocio (Swimlanes Operativos)

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas / Gestores"])
    end

    subgraph UI ["Interfaz de Usuario (Consola de Presupuestos)"]
        UI_NAV["1. Acceso a /presupuesto/linea-opex/fases"]
        UI_FILT["2. Selección opcional de Línea OPEX o Fase"]
        UI_BTN["3. Clic en 'btnFiltrarPresupuestos'"]
        UI_GRID["4. Despliegue de grilla con semáforo de saldo"]
        UI_MODALS["5. Clic en botones de acción: Alta, Transferencia o Excel"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_RBAC{"¿Sesión activa y scope read? (RN-GLO-002)"}
        FETCH_DATA["Consultar presupuestos en lineaopex_fase (RN-MAS-010)"]
        CALC_SALDO["Calcular: Saldo = Presupuesto - (Real + Proyectado) (RN-MAS-022)"]
        APPLY_SEMAFORO["Clasificar color semáforo: Verde (>20%), Ámbar (<=20%), Rojo (<=0)"]
        AUDIT_LOG["Registrar log de consulta (RN-GLO-001)"]
    end

    A --> UI_NAV
    UI_NAV --> VAL_RBAC
    VAL_RBAC -- "No autorizado" --> A
    VAL_RBAC -- "Autorizado" --> FETCH_DATA

    FETCH_DATA --> CALC_SALDO
    CALC_SALDO --> APPLY_SEMAFORO
    APPLY_SEMAFORO --> UI_GRID

    UI_GRID --> UI_FILT
    UI_FILT --> UI_BTN
    UI_BTN --> FETCH_DATA

    UI_GRID --> UI_MODALS
    UI_MODALS --> A
```

---

## 5. Diseño y Comportamiento de la Interfaz de Usuario (UI/UX)

### 5.1 Estructura de la Consola Principal
La vista se organiza en 3 paneles funcionales:

1. **Barra Superior y Acciones Globales:**
   - Migas de pan (*Breadcrumb*): `Inicio > Presupuesto > Línea OPEX por Fase`.
   - Botón `btnAbrirModalAsignacionPresupuesto`: *"Asignar / Modificar Techo"* (`HU-MAS-066`).
   - Botón `btnAbrirModalTransferencia`: *"Transferencia entre Líneas"* (`HU-MAS-067`).
   - Botón `btnAbrirModalCargaMasiva`: *"Carga Masiva Excel"* (`HU-MAS-068`).
2. **Panel de Filtros Dinámicos (`pnlFiltrosLineaFase`):**
   - Selector `cboFiltroLineaOpex`: Desplegable con buscador integrado para elegir una línea específica.
   - Selector `cboFiltroFase`: Desplegable para seleccionar el año fiscal (por defecto selecciona el año en curso, ej. `2026`).
   - Botón `btnFiltrarPresupuestos`: Acción primaria que refresca la cuadrícula.
   - Botón `btnLimpiarFiltros`: Restablece los filtros y consulta todas las líneas del ejercicio actual.
3. **Grilla de Consulta Financiera (`tblPresupuestosLineaFase`):**
   - **Columnas:**
     1. *Línea OPEX:* Nombre descriptivo de la partida.
     2. *Fase:* Año operativo (ej. `2026`).
     3. *Presupuesto Base:* Techo formal autorizado en Soles (`S/ #,##0.00`).
     4. *Monto Real:* Importe liquidado en SAP (`S/ #,##0.00`).
     5. *Monto Proyectado:* Compromisos en órdenes de compra pendientes (`S/ #,##0.00`).
     6. *Saldo Disponible:* Monto remanente con badge semafórico de color.
     7. *Acción:* Icono `icnAccionEditarPresupuesto` para invocar el modal de ajuste de techo.

### 5.2 Semáforo de Disponibilidad Financiera
- **🟢 Verde:** Saldo remanente $> 20\%$ del techo presupuestal. Indica operación fluida sin restricciones de compras.
- **🟡 Ámbar:** Saldo remanente entre $0\%$ y $20\%$. Advierte a los supervisores que la línea está próxima a agotarse y requiere rebalanceo.
- **🔴 Rojo:** Saldo remanente $\le 0$ Soles. Indica agotamiento total o sobregiro presupuestal; bloquea de inmediato la aprobación de nuevas órdenes de compra (`RN-MAS-022`).

### 5.3 Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Oficial / Plantilla | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-MAS-SUC-065`** | Éxito | *"Presupuestos de Líneas OPEX por Fase consultados exitosamente. Se encontraron {total} registros."* | Datos recuperados y desplegados correctamente en la grilla. |
| **`MSG-MAS-ERR-065`** | Informativo | *"No se encontraron presupuestos OPEX para los criterios de búsqueda especificados."* | La búsqueda filtrada no arrojó resultados. |
| **`MSG-MAS-LNF-001`** | Bloqueo | *"Su sesión ha expirado, ingrese nuevamente."* | Token caducado o sesión inactiva. |
| **`MSG-MAS-SEC-002`** | Seguridad | *"Acceso denegado: no cuenta con privilegios para consultar presupuestos de líneas OPEX."* | Usuario sin rol ni scope autorizado intenta ingresar. |

---

## 6. Escenarios de Aceptación Funcional (Formato BDD / Gherkin)

### Escenario 1: Consulta general exitosa de presupuestos de Líneas OPEX por Fase (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:read" está autenticado en la consola,
- **Cuando** accede a la ruta "/presupuesto/linea-opex/fases",
- **Entonces** el sistema valida los privilegios RBAC,
- **Y** despliega la grilla con las columnas LÍNEA OPEX, FASE, PRESUPUESTO, REAL, PROYECTADO, DISPONIBLE y ACCIÓN,
- **Y** calcula correctamente el monto disponible aplicando el semáforo condicional de alerta,
- **Y** muestra el mensaje de éxito `MSG-MAS-SUC-065`: *"Presupuestos de Líneas OPEX por Fase consultados exitosamente. Se encontraron {total} registros."*.

### Escenario 2: Filtrado por Fase anual activa
- **Dado que** el usuario se encuentra en la consola de presupuestos OPEX,
- **Cuando** selecciona la fase "2026" en `cboFiltroFase` y presiona `btnFiltrarPresupuestos`,
- **Entonces** el sistema realiza la consulta filtrada,
- **Y** actualiza la grilla mostrando únicamente las líneas presupuestarias de la fase 2026.

### Escenario 3: Bloqueo de acceso por sesión expirada
- **Dado que** la sesión del usuario ha caducado,
- **Cuando** intenta interactuar con la consola de presupuestos,
- **Entonces** el sistema intercepta la petición con código HTTP 401 Unauthorized,
- **Y** redirige a la pantalla de login con el mensaje `MSG-MAS-LNF-001`: *"Su sesión ha expirado, ingrese nuevamente."*.

### Escenario 4: Búsqueda sin registros coincidentes
- **Dado que** el usuario aplica filtros que no coinciden con ningún registro configurado,
- **Cuando** presiona `btnFiltrarPresupuestos`,
- **Entonces** la grilla se visualiza vacía y muestra el mensaje informativo `MSG-MAS-ERR-065`: *"No se encontraron presupuestos OPEX para los criterios de búsqueda especificados."*.

---

## 7. Dependencias y Trazabilidad de Negocio
- **Historias Prerrequisito:** Ninguna (Consola raíz del módulo de presupuestos OPEX por fase).
- **Historias Conectadas / Modales Anfitriones:**
  - `HU-MAS-066`: Asignación unitaria y ajuste de techo presupuestal OPEX.
  - `HU-MAS-067`: Transferencia y rebalanceo de fondos entre líneas OPEX.
  - `HU-MAS-068`: Carga masiva de presupuestos vía Excel.
- **Microservicio Asignado:** `ms-obras-mas-despliegue` (Módulo Finanzas y Presupuesto).

---

## 8. Controles de Seguridad y Auditoría Operativa
1. **Seguridad RBAC:** Vista restringida por claim de perfil y scope JWT de lectura financiera.
2. **Auditoría de Lectura:** Se registran eventos de consulta financiera en los logs de observabilidad para trazabilidad de acceso a información presupuestaria sensible.
3. **Integridad de Datos:** Los montos reales y proyectados se sincronizan desde los módulos transaccionales de órdenes de compra y facturación, garantizando la consistencia frente al ERP.

