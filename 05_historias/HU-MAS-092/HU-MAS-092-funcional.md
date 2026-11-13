# Especificación Funcional: HU-MAS-092

## Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-092`
* **Título:** Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 8.00 Story Points (24.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En la gestión administrativa de Más Despliegue, cuando una solicitud de orden de compra en modalidad de **Bolsa (Itemplan Grupal)** presenta contingencias de financiamiento —como saldo insuficiente en elementos PEP (CAPEX) o falta de cupo en la combinatoria CECO/Cuenta/Línea OPEX (OPEX)—, la solicitud es retenida preventivamente desde la bandeja regular (`HU-MAS-091`), quedando congelada bajo la condición de quiebre presupuestal (`flg_quiebre = 1`).

Dicha condición impide que el lote de obras continúe hacia la atención masiva en SAP ERP (`RN-MAS-024`). Por consiguiente, el equipo de **GETEC (Gestión Económica / Finanzas)** y la supervisión de despliegue móvil requieren una consola de monitoreo especializada que segregue con nitidez todas las solicitudes en situación de quiebre.

La **Bandeja de Quiebres de OC Grupal** provee una interfaz unificada donde los analistas pueden:
1. Inspeccionar de manera focalizada el universo de solicitudes de bolsa en quiebre, sin interferencia de las solicitudes regulares.
2. Identificar a simple vista la causal catalogada del quiebre (ej. *DÉFICIT PRESUPUESTAL SAP PS*, *VENCIMIENTO CONTRATO MARCO EECC*), el comentario de justificación documentado y la fecha exacta del desvío.
3. Evaluar el impacto económico contrastando el importe cotizado acumulado con la disponibilidad presupuestaria.
4. Servir de punto de partida para la inspección de causa raíz de las obras hijas (`HU-MAS-093`) y el dictamen resolutivo de liberación transaccional (`HU-MAS-094`).

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas / Gestión Económica):** Actor principal de la bandeja. Revisa las bolsas con déficit de fondos, gestiona las ampliaciones de saldo con las áreas de control presupuestal y decide la viabilidad de la liberación.
* **Gestor Móvil Telefónica / Gestor Integratel:** Consulta el estado de las bolsas que envió a quiebre para verificar si ya fueron regularizadas o si requieren ajustes en las cotizaciones de las obras subordinadas.
* **Supervisor de Finanzas:** Supervisa los tiempos de permanencia de las solicitudes en quiebre para mitigar retrasos en el calendario de despliegue de infraestructura.
* **Administrador del Sistema:** Administra la integridad de los catálogos y supervisa los permisos de acceso al módulo de contingencias.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Acceso seguro al módulo condicionado a privilegios de quiebres grupales (Permiso Legacy DB ID 453).
  * Formulario reactivo de filtrado multicriterio por Código de Solicitud, Itemplan Contenedor y Estado.
  * Grilla de resultados que filtra exclusivamente registros con quiebre activo (`flg_quiebre = 1`).
  * Despliegue de 12 columnas informativas con destaque tipográfico de la causal de quiebre y badges distintivos para Estado (`EN QUIEBRE`) y Tipo de Presupuesto (`CAPEX` / `OPEX`).
  * Botones contextuales por fila para "Liberar Solicitud", "Ver Hijos" y "Log de Movimientos".
  * Manejo reactivo de estados de carga, paginación serverSide y mensaje de cortesía ante cero resultados (`MSG-MAS-OCG-014`).
* **Fuera del Alcance:**
  * Desglose jerárquico de obras hijas en ventana modal (especificado en `HU-MAS-093`).
  * Ejecución del dictamen de liberación transaccional (especificado en `HU-MAS-094`).
  * Desvío de solicitudes desde la bandeja regular (especificado en `HU-MAS-091`).

---

## 3. Diagramas de Flujo y Casos de Uso

### 3.1 Flujo Funcional de Consulta en Bandeja de Quiebres

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario navega a Bandeja de Quiebres"]) --> ValidarPermiso{"¿Cuenta con Permiso de Quiebres (453)?"}
    
    ValidarPermiso -- "No" --> DenegarAcceso["Bloquea navegación y muestra: MSG-MAS-OCG-003<br>(Acceso denegado)"]
    DenegarAcceso --> RedirigirLogin["Redirige a pantalla de inicio o login"]
    RedirigirLogin --> FinBloqueo(["🔴 Fin con Bloqueo"])
    
    ValidarPermiso -- "Sí" --> CargarVista["Renderiza consola: Bandeja Quiebres OC Grupal"]
    CargarVista --> CargarEstados["Carga catálogo de estados en selector"]
    CargarEstados --> ConsultaAutomatica["Ejecuta consulta inicial serverSide (flg_quiebre = 1)"]
    
    ConsultaAutomatica --> EvaluarResultados{"¿Existen solicitudes en quiebre?"}
    
    EvaluarResultados -- "No" --> MensajeVacio["Despliega mensaje: MSG-MAS-OCG-014<br>(No se encontraron solicitudes en quiebre)"]
    MensajeVacio --> EsperarAccion["Esperar interacción del usuario"]
    
    EvaluarResultados -- "Sí" --> RenderizarTabla["Renderiza grilla con 12 columnas y badges"]
    RenderizarTabla --> EsperarAccion
    
    EsperarAccion --> AccionUsuario{"¿Qué acción ejecuta el operador?"}
    
    AccionUsuario -- "Filtrar / Buscar" --> AplicarFiltros["Aplica filtros de búsqueda y pulsa 'Consultar'"]
    AplicarFiltros --> ConsultaAutomatica
    
    AccionUsuario -- "Limpiar Filtros" --> ResetFiltros["Pulsa 'Limpiar Filtros'"]
    ResetFiltros --> LimpiarForm["Restablece campos y recarga grilla completa"]
    LimpiarForm --> ConsultaAutomatica
    
    AccionUsuario -- "Ver Hijos" --> InvocarModalHijos["Abre modal de desglose de obras hijas (HU-MAS-093)"]
    AccionUsuario -- "Ver Log" --> InvocarModalLog["Abre modal de bitácora cronológica (HU-MAS-090)"]
    AccionUsuario -- "Liberar Solicitud" --> InvocarLiberacion["Abre flujo de dictamen de liberación (HU-MAS-094)"]
```

### 3.2 Diagrama de Casos de Uso del Negocio

```mermaid
flowchart LR
    subgraph Actores ["Actores de Negocio"]
        Analista["Analista GETEC (Finanzas)"]
        Gestor["Gestor Móvil / Integratel"]
        Supervisor["Supervisor de Finanzas"]
    end

    subgraph Modulo ["Consola de Quiebres Grupales (HU-MAS-092)"]
        UC1["Acceder a Bandeja de Quiebres con RBAC"]
        UC2["Filtrar Solicitudes por Código o Itemplan"]
        UC3["Monitorear Causa Raíz y Tiempos de Quiebre"]
        UC4["Navegar hacia Inspección de Hijos (HU-MAS-093)"]
        UC5["Navegar hacia Liberación Transaccional (HU-MAS-094)"]
        UC6["Inspeccionar Bitácora Histórica (HU-MAS-090)"]
    end

    Analista --> UC1
    Gestor --> UC1
    Supervisor --> UC1

    UC1 --> UC2
    UC1 --> UC3
    UC3 --> UC4
    UC3 --> UC5
    UC3 --> UC6
```

---

## 4. Reglas de Negocio Funcionales

| Código Regla | Nombre de Regla | Descripción Funcional y Comportamiento Esperado |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La grilla debe identificar mediante distintivos visuales si el financiamiento corresponde a capital (**CAPEX**, chip azul) o gasto operativo (**OPEX**, chip verde), facilitando al analista la orientación de la auditoría. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las filas corresponden exclusivamente a bolsas contenedoras (`planobra_bolsa`), las cuales gobiernan solidariamente a todas las obras secundarias subordinadas. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Costo Mínimo | El módulo permite a GETEC contrastar el costo total acumulado cotizado contra la capacidad de inyección presupuestaria en SAP ERP. |
| `RN-MAS-024` | Control de Quiebres en Circuitos Masivos de Compra | Toda solicitud en esta bandeja (`flg_quiebre = 1`) queda terminantemente bloqueada para cualquier trámite en la interfaz de Atención Masiva de compras hasta que sea liberada. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Trazabilidad Inmutable | La bandeja refleja estrictamente los expedientes en contingencia activa y preserva la inmutabilidad de la auditoría histórica. |
| `RN-GLO-002` | Control de Acceso y Perfilamiento (Permiso 453) | Es mandatorio que el usuario posea credenciales activas y el permiso formal asignado a la bandeja de quiebres de bolsas. |

---

## 5. Definición de Interfaz y Comportamiento de Usuario (UI/UX)

### 5.1 Estructura General de la Consola
* **Cabecera de Página:** Título *"Bandeja de Quiebres de Orden de Compra Grupal"* con subtítulo explicativo de control financiero y breadcrumb de navegación (`Inicio > Administrativo > Bandeja Quiebres OC Grupal`).
* **Panel Superior de Filtros (`pnlFiltrosQuiebre`):** Tarjeta con diseño adaptable que agrupa:
  * **Código de Solicitud (`txtFiltroSolicitud`):** Campo alfanumérico para búsqueda exacta (ej. `SOL-BOL-2026-0001`).
  * **Itemplan Grupal (`txtFiltroIpBolsa`):** Campo para acotar la búsqueda por código de bolsa contenedor.
  * **Estado de Solicitud (`cboFiltroEstado`):** Selector desplegable con estados operativos (por defecto preselecciona *"Todos los Estados en Quiebre"*).
  * **Botón Consultar (`btnBuscarQuiebres`):** Dispara la consulta reactiva serverSide.
  * **Botón Limpiar Filtros (`btnLimpiarFiltros`):** Restablece el formulario y recarga el listado completo.

### 5.2 Grilla de Solicitudes en Quiebre (`tblBandejaQuiebres`)
Tabla interactiva con ordenamiento de columnas, paginador integrado (10, 25, 50 registros) y 12 columnas:

| Nro | Cabecera | Tipo de Dato | Descripción y Comportamiento Funcional |
|:---:|---|---|---|
| 1 | **Acción** | Botones de Ícono | Agrupa `btnLiberarFila` (liberar quiebre), `btnVerHijosFila` (ver hijos) y `btnVerLogFila` (ver log). |
| 2 | **Solicitud** | Texto Monospace | Código correlativo de la solicitud en quiebre. |
| 3 | **Itemplan Grupal** | Texto Monospace | Código del Itemplan contenedor de la bolsa. |
| 4 | **Motivo Quiebre** | Texto Destacado | Denominación de la causal catalogada de quiebre (`flg_tipo = 7`), resaltada en negrita y tono ámbar. |
| 5 | **Comentario Quiebre** | Texto con Tooltip | Justificación documentada al desviar a quiebre. Truncado con elipsis y tooltip con texto completo. |
| 6 | **Fecha Quiebre** | Fecha y Hora | Timestamp en que la bolsa ingresó a quiebre (`DD/MM/YYYY HH:mm:ss`). |
| 7 | **Proveedor** | Texto | Razón social de la Empresa Colaboradora asignada al contrato. |
| 8 | **Contrato Marco** | Texto | Código del contrato marco contractual vigente. |
| 9 | **# IP Individuales** | Texto Formateado | Relación de obras aprobadas respecto al total (ej. `12 de 12`). |
| 10 | **Costo Total** | Numérico Moneda | Sumatoria acumulada del costo cotizado de mano de obra (`S/` a 3 decimales). |
| 11 | **Estado** | Badge Visual | Insignia destacada en color rojo con la leyenda `EN QUIEBRE`. |
| 12 | **Tipo Presupuesto** | Badge Visual | Distintivo de imputación: `CAPEX` (chip azul) u `OPEX` (chip verde). |

---

## 6. Catálogo de Mensajes al Usuario

| Código Mensaje | Nivel / Tipo | Texto del Mensaje al Usuario | Causa / Contexto de Disparo |
|---|:---:|---|---|
| `MSG-MAS-OCG-003` | Error / Seguridad | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal." | El usuario intenta acceder a la consola sin contar con el permiso DB 453 o scope requerido. |
| `MSG-MAS-OCG-014` | Informativo | "No se encontraron solicitudes de bolsa en situación de quiebre para los filtros aplicados." | La consulta retorna cero registros para los filtros ingresados. |
| `MSG-MAS-OCG-001` | Error | "Su sesión ha expirado, ingrese nuevamente." | Token de autenticación vencido durante la sesión del operador. |
| `MSG-MAS-OCG-005` | Error | "Solicitud Grupal inválido." | El identificador de solicitud seleccionado carece de valor válido para abrir modales dependientes. |
| `MSG-MAS-OCG-013` | Error | "Hubo un error al traer la información de la Solicitud Grupal." | Falla de conectividad o error en el microservicio backend. |

---

## 7. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
Característica: Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal
  Como Analista de GETEC o Gestor Móvil Telefónica
  Quiero acceder a una bandeja especializada para consultar exclusivamente las solicitudes grupales en quiebre
  Para auditar las causales presupuestarias y gestionar su regularización o liberación

  @HU-MAS-092 @smoke @happy_path
  Escenario: Consulta conforme de solicitudes de bolsa en quiebre presupuestal
    Dado que el usuario autenticado posee el permiso formal para la bandeja de quiebres grupales
    Y existen solicitudes de bolsa retenidas con quiebre activo en el sistema
    Cuando accede a la consola de quiebres y presiona el botón "Consultar"
    Entonces el sistema recupera únicamente registros con condición de quiebre activa
    Y despliega la grilla con 12 columnas informativas resaltando el motivo de quiebre en tono ámbar
    Y expone para cada fila los botones de acción para "Liberar Solicitud", "Ver Hijos" y "Ver Log"
    Y formatea los importes monetarios a 3 decimales en moneda nacional Soles

  @HU-MAS-092 @seguridad @bloqueo
  Escenario: Bloqueo de acceso por carencia de privilegios de quiebres
    Dado que un usuario intenta acceder a la consola sin el permiso RBAC correspondiente
    Cuando se evalúa el guardia de seguridad de navegación
    Entonces el sistema bloquea el acceso mostrando el mensaje "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal."
    Y redirige al usuario a la página de inicio

  @HU-MAS-092 @filtros @cero_resultados
  Escenario: Búsqueda con filtros sin registros coincidentes
    Dado que el analista aplica un filtro de código de solicitud que no existe en quiebre
    Cuando pulsa el botón "Consultar"
    Entonces el sistema responde con una lista vacía
    Y despliega en la grilla el mensaje informativo "No se encontraron solicitudes de bolsa en situación de quiebre para los filtros aplicados."

  @HU-MAS-092 @limpiar_filtros
  Escenario: Limpieza reactiva de filtros de búsqueda
    Dado que el analista tiene filtros diligenciados en pantalla
    Cuando hace clic en el botón "Limpiar Filtros"
    Entonces todos los campos del panel de filtros se restablecen a vacío
    Y el sistema recarga automáticamente el listado completo de solicitudes en quiebre
```

---

## 8. Casos Extremos, Contingencias y Manejo de Errores

### 8.1 Casos Extremos y Soluciones
1. **Volumen Elevado de Quiebres:** La paginación serverSide garantiza que el navegador cargue exclusivamente bloques de 10, 25 o 50 registros, optimizando la memoria y tiempo de renderizado.
2. **Solicitud Liberada Concurrentemente:** Si otro analista libera una solicitud (`HU-MAS-094`) mientras el operador visualiza la grilla, al pulsar una acción el sistema valida el estado y notifica la actualización reactiva.
3. **Comentarios de Justificación Extensos:** La celda de comentario de quiebre recorta textos largos mediante puntos suspensivos y despliega el contenido íntegro al posicionar el cursor sobre la misma.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Antecesora:** [`HU-MAS-091`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-091/HU-MAS-091.md) (Desvío Preventivo y Retención por Quiebre Presupuestal).
* **Historias Sucesoras Directas:**
  * [`HU-MAS-093`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-093/HU-MAS-093-input.md) (Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Quiebre).
  * [`HU-MAS-094`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-094/HU-MAS-094-input.md) (Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre).
* **Políticas Globales Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`, `RN-GLO-002`.

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Analista Funcional** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Product Owner (+Despliegue)** | Roberto Sánchez | APROBADO | 11/11/2026 |
| **Líder Técnico de Arquitectura** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |

