# Especificación Funcional: HU-MAS-088

## Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-088`
* **Título:** Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 8.00 Story Points (24.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En el marco de la gestión presupuestaria y financiera de Más Despliegue, los compromisos de compra se canalizan mediante la modalidad de **Bolsa Móvil (Itemplan Grupal)**. Esta agrupación permite que múltiples obras secundarias o actividades de campo consuman saldo bajo una sola Orden de Compra y Cesta emitida por SAP ERP.

Para que los gestores de red móvil, supervisores de integraciones y analistas financieros de GETEC cuenten con visibilidad integral del ciclo de vida de estas compras, se requiere la **Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal**.

Esta consola centraliza la supervisión operativa del universo de solicitudes de bolsa en estado regular (excluyendo automáticamente aquellas desviadas a quiebre presupuestal). Permite:
1. Filtrar de manera combinada por código de solicitud, Itemplan contenedor y estado operativo.
2. Supervisar en tiempo real el costo cotizado en web frente al costo oficial liquidado por SAP ERP.
3. Auditar la proporción de obras hijas subordinadas que cuentan con cotización aprobada frente al total de obras agrupadas.
4. Habilitar de forma condicional las acciones operativas por fila: mientras que la inspección de auditoría histórica y el desglose de obras hijas están siempre disponibles, las acciones de atención directa y desvío a quiebre se reservan estrictamente para solicitudes en estado **PENDIENTE**.

### 2.2 Actores y Roles Involucrados
* **Gestor Móvil Telefónica / Gestor Integratel:** Usuario de ingeniería y gestión que da seguimiento a las bolsas emitidas para asegurar que las contratas cuenten con respaldo contractual.
* **Analista GETEC (Finanzas / Gestión Económica):** Usuario financiero que monitorea las solicitudes pendientes para coordinar la liquidación de órdenes de compra con SAP ERP.
* **Supervisor de Finanzas:** Audita las discrepancias de costos entre la cotización interna y la liquidación SAP, supervisando los volúmenes en trámite.
* **Administrador del Sistema:** Supervisa el rendimiento global de la bandeja y gestiona privilegios de acceso.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Panel superior con filtros combinados por código correlativo de solicitud, código de Itemplan contenedor y estado operativo.
  * Grilla paginada con 17 columnas de información contractual, económica, jerárquica y temporal.
  * Filtro mandatorio a nivel de servicio para excluir solicitudes retenidas en quiebre presupuestal.
  * Habilitación condicional de botones de acción según el estado de la solicitud (Atender y Quiebre visibles solo en estado Pendiente).
  * Enrutamiento y apertura de modales hacia el log de auditoría (`HU-MAS-090`), desglose de obras hijas (`HU-MAS-089`), desvío a quiebre (`HU-MAS-091`) y atención masiva.
  * Mensajería informativa ante estados vacíos o sesiones expiradas.
* **Fuera del Alcance:**
  * Consulta de solicitudes retenidas en quiebre presupuestal (atendido en la Bandeja de Quiebres Grupales).
  * Desglose modal de partidas de obras hijas (atendido en `HU-MAS-089`).
  * Desvío a quiebre presupuestal (atendido en `HU-MAS-091`).
  * Consultas de órdenes de compra individuales para obras no asociadas a bolsas.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario navega a Bandeja de Solicitudes OC Grupal"]) --> ValidarSesion{"¿Sesión y Scope Activos?"}
    
    ValidarSesion -- No --> BloquearAcceso["Bloquear acceso con mensaje 'MSG-MAS-OCG-002' y redirigir"]
    BloquearAcceso --> FinBloqueado(["🔴 Fin: Acceso denegado"])
    
    ValidarSesion -- Sí --> CargarConsola["Cargar interfaz y ejecutar consulta inicial serverSide"]
    CargarConsola --> FiltrarQuiebres["Excluir automáticamente solicitudes retenidas en quiebre"]
    FiltrarQuiebres --> DesplegarGrilla["Renderizar grilla 'tblBandejaSolicitudesGrupal'"]
    
    DesplegarGrilla --> InteraccionUsuario{"¿Qué acción realiza el usuario?"}
    
    InteraccionUsuario -- Modifica Filtros --> AplicarFiltros["Ingresar código solicitud, Itemplan o estado"]
    AplicarFiltros --> ClickBuscar["Usuario pulsa 'btnBuscarSolicitudesGrupal'"]
    ClickBuscar --> EjecutarBusqueda["Consultar backend con criterios combinados"]
    EjecutarBusqueda --> EvaluarResultados{"¿Existen resultados coincidentes?"}
    
    EvaluarResultados -- No --> MostrarVacio["Desplegar estado vacío con 'MSG-MAS-ERR-088'"]
    MostrarVacio --> InteraccionUsuario
    
    EvaluarResultados -- Sí --> ActualizarGrilla["Poblar grilla con registros y actualizar paginador"]
    ActualizarGrilla --> InteraccionUsuario
    
    InteraccionUsuario -- Limpiar Filtros --> ClickLimpiar["Usuario pulsa 'btnLimpiarFiltrosGrupal'"]
    ClickLimpiar --> ResetFiltros["Restablecer campos y recargar listado completo"]
    ResetFiltros --> InteraccionUsuario
    
    InteraccionUsuario -- Acción en Fila --> EvaluarAccionFila{"Seleccionar acción en fila"}
    
    EvaluarAccionFila -- Ver Log --> ClickLog["Usuario pulsa 'btnAccionVerLog'"]
    ClickLog --> AbrirModalLog["Abrir modal de trazabilidad histórica (HU-MAS-090)"]
    AbrirModalLog --> InteraccionUsuario
    
    EvaluarAccionFila -- Ver Hijos --> ClickHijos["Usuario pulsa 'btnAccionVerHijos'"]
    ClickHijos --> AbrirModalHijos["Abrir modal de desglose de obras hijas (HU-MAS-089)"]
    AbrirModalHijos --> InteraccionUsuario
    
    EvaluarAccionFila -- Atender Solicitud --> VerificarPendienteAtender{"¿Estado es PENDIENTE?"}
    VerificarPendienteAtender -- No --> DeshabilitarAtender["Botón no disponible para este estado"]
    VerificarPendienteAtender -- Sí --> ClickAtender["Usuario pulsa 'btnAccionAtender'"]
    ClickAtender --> RedirigirAtencion["Redirigir a consola de atención masiva (HU-MAS-085..086)"]
    RedirigirAtencion --> FinNavegacion(["🟢 Fin: Transición a módulo de atención"])
    
    EvaluarAccionFila -- Enviar a Quiebre --> VerificarPendienteQuiebre{"¿Estado es PENDIENTE?"}
    VerificarPendienteQuiebre -- No --> DeshabilitarQuiebre["Botón no disponible para este estado"]
    VerificarPendienteQuiebre -- Sí --> ClickQuiebre["Usuario pulsa 'btnAccionEnviarQuiebre'"]
    ClickQuiebre --> AbrirModalQuiebre["Abrir modal de envío a quiebre presupuestal (HU-MAS-091)"]
    AbrirModalQuiebre --> InteraccionUsuario
```

---

## 4. Matriz de Componentes de Interfaz y Controles de Pantalla

| Identificador de Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `pnlFiltrosBandejaGrupal` | Panel Contenedor de Filtros | **Sí** | Agrupa los campos de búsqueda y botones de control superior. | Tarjeta con elevación y distribución responsiva. |
| `txtCodigoSolicitudFiltro` | Cuadro de Entrada de Texto | **No** | Permite filtrar por código correlativo de solicitud. Dispara `input`, `blur`. | Alfanumérico hasta 14 caracteres. Permite búsqueda exacta o parcial. |
| `txtIpBolsaFiltro` | Cuadro de Entrada de Texto | **No** | Permite filtrar por código de Itemplan contenedor. Dispara `input`, `blur`. | Alfanumérico hasta 12 caracteres (ejemplo: `24-0010000001`). |
| `cboEstadoSolicitudFiltro` | Selector Dropdown | **No** | Permite filtrar por estado operativo. Dispara `selectionChange`. | Opciones: Todos, PENDIENTE (1), ATENDIDO (2), CANCELADO (3), EN QUIEBRE (4). |
| `btnBuscarSolicitudesGrupal` | Botón de Acción Principal | **Sí** | Dispara la consulta paginada al servidor. Dispara `onClick`. | Reinicia el paginador a la página 1 y activa indicador de carga. |
| `btnLimpiarFiltrosGrupal` | Botón de Acción Secundaria | **No** | Restablece los filtros a valores por defecto. Dispara `onClick`. | Limpia campos de entrada y recarga la bandeja completa. |
| `tblBandejaSolicitudesGrupal` | Grilla de Datos Principal | **Sí** | Despliega las solicitudes de bolsa con paginación serverSide. | Soporta ordenamiento por columnas y tamaño de página (10, 25, 50, 100). |
| `btnAccionVerLog` | Botón de Icono en Fila | **Sí** | Abre la bitácora de auditoría histórica. Dispara `onClick`. | Siempre visible y habilitado independientemente del estado. |
| `btnAccionVerHijos` | Botón de Icono en Fila | **Sí** | Abre el desglose de obras hijas vinculadas. Dispara `onClick`. | Siempre visible y habilitado independientemente del estado. |
| `btnAccionAtender` | Botón de Icono en Fila | **No** | Redirige al flujo de atención de la solicitud. Dispara `onClick`. | **Visible exclusivamente si el estado es PENDIENTE (1)**. |
| `btnAccionEnviarQuiebre` | Botón de Icono en Fila | **No** | Abre el cuadro para desviar la solicitud a quiebre. Dispara `onClick`. | **Visible exclusivamente si el estado es PENDIENTE (1)**. |
| `lblCantidadHijosFraccion` | Etiqueta de Resumen en Fila | **Sí** | Informa el avance de aprobación de obras secundarias. | Muestra la proporción: `{aprobadas} de {total}` (ejemplo: `12 de 12`). |
| `lblCostoTotalSolicitud` | Etiqueta Numérica en Fila | **Sí** | Presenta el importe acumulado cotizado de mano de obra. | Formato moneda con 3 decimales (`S/ 48,500.000`). |
| `lblCostoSapImputado` | Etiqueta Numérica en Fila | **Sí** | Muestra el costo oficial liquidado por SAP ERP. | Muestra guion doble (`--`) si aún no ha sido atendida en SAP. |
| `lblEstadoSolicitudBadge` | Indicador Visual de Estado | **Sí** | Distingue visualmente el estado de la solicitud. | Amarillo para `PENDIENTE`, Verde para `ATENDIDO`, Gris para `CANCELADO`. |
| `lblTipoPresupuestoBadge` | Indicador Visual Financiero | **Sí** | Informa la naturaleza presupuestaria de la bolsa. | Badge azul para `CAPEX` y badge verde para `OPEX`. |
| `spnCargandoBandejaGrupal` | Indicador Visual de Progreso | **No** | Feedback visual mientras se ejecuta la consulta al servidor. | Superposición modal que bloquea la grilla durante la llamada HTTP. |

---

## 5. Reglas de Negocio Funcionales (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La grilla visualiza de manera explícita la naturaleza presupuestaria inmutable de la bolsa (CAPEX o OPEX), garantizando que los usuarios identifiquen de inmediato las reglas de imputación aplicables.
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal):** Cada fila de la grilla representa una solicitud formalmente asociada a un Itemplan contenedor activo en la estructura maestro-detalle.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** La solicitud de bolsa consolida los costos de cotización de todas sus obras hijas bajo una única posición contractual (`posicion = 1`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal y Contrato Marco):** La bandeja expone el estado de los contratos marco vigentes y la correspondencia económica entre la cotización interna y la liquidación SAP.
* **`RN-GLO-001` (Auditoría Inmutable del Sistema):** Las consultas respetan la trazabilidad de usuarios emisores, analistas validadores y marcas temporales registradas en base de datos.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** El acceso a la bandeja exige contar con sesión activa y poseer el privilegio de lectura en compras de Más Despliegue (Permiso DB Legacy 452).

---

## 6. Mensajería Oficial del Sistema

| Código de Mensaje | Tipo de Mensaje | Texto Oficial del Sistema | Criterio de Activación |
|---|:---:|---|---|
| `MSG-MAS-OCG-001` | Error de Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Disparado cuando el token de seguridad del usuario ha caducado. |
| `MSG-MAS-OCG-002` | Bloqueo de Acceso | `"Acceso denegado: no cuenta con privilegios para la Bandeja de Orden de Compra Grupal."` | Presentado cuando el usuario carece de los roles o scopes requeridos. |
| `MSG-MAS-ERR-088` | Advertencia de Búsqueda | `"No se encontraron solicitudes de bolsa que coincidan con los criterios de búsqueda ingresados."` | Desplegado en la grilla cuando la consulta retorna cero registros. |

---

## 7. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-088 @smoke @happy_path
Escenario: Consulta general exitosa de la bandeja de solicitudes de bolsa
  Dado que el gestor de red móvil con rol "ROLE_GESTOR_MOVIL" está autenticado con permisos de lectura
  Cuando accede a la ruta de la bandeja de solicitudes de orden de compra grupal
  Entonces el sistema valida satisfactoriamente los privilegios de acceso
  Y despliega la grilla "tblBandejaSolicitudesGrupal" con las solicitudes activas
  Y filtra automáticamente para excluir solicitudes retenidas en quiebre presupuestal
  Y muestra las columnas SOLICITUD, TRANSACCIÓN, PROVEEDOR, # IP INDIVIDUALES, COSTO TOTAL, ESTADO y ACCIÓN

@HU-MAS-088 @happy_path @conditional_actions
Escenario: Habilitación condicional de botones de acción según el estado de la solicitud
  Dado que la grilla muestra una solicitud en estado "PENDIENTE" y otra en estado "ATENDIDO"
  Entonces en la fila de la solicitud "PENDIENTE" se muestran activos los botones "Atender" y "Enviar a Quiebre"
  Y en la fila de la solicitud "ATENDIDO" los botones "Atender" y "Enviar a Quiebre" permanecen ocultos o deshabilitados
  Y los botones "Ver Log" y "Ver Hijos" se encuentran disponibles en ambas filas

@HU-MAS-088 @happy_path @filter
Escenario: Filtrado dinámico por código de Itemplan Grupal contenedor
  Dado que la bandeja contiene múltiples solicitudes de distintas bolsas
  Cuando el operador ingresa "24-0010000001" en el filtro de Itemplan contenedor
  Y presiona el botón "btnBuscarSolicitudesGrupal"
  Entonces la grilla se actualiza mostrando únicamente las solicitudes vinculadas a dicho Itemplan
  Y el conteo de paginación se sincroniza con los resultados coincidentes

@HU-MAS-088 @negative @empty_results
Escenario: Búsqueda sin coincidencias en catálogo de solicitudes
  Dado que el operador ingresa un criterio inexistente "SOL-BOL-9999" en el filtro de solicitud
  Cuando presiona el botón "btnBuscarSolicitudesGrupal"
  Entonces la grilla muestra un estado vacío con el mensaje "MSG-MAS-ERR-088"
  Y el paginador indica "0 de 0 registros"

@HU-MAS-088 @negative @security @rbac
Escenario: Bloqueo de acceso por carencia de privilegios de lectura
  Dado que un usuario autenticado carece de los roles autorizados para la bandeja
  Cuando intenta acceder a la URL de la bandeja grupal
  Entonces el sistema bloquea la visualización con alerta "MSG-MAS-OCG-002"
  Y redirige la sesión hacia la página de inicio
```

---

## 8. Casos Extremos y Condiciones de Borde

1. **Consulta con Cero Solicitudes en el Sistema:**
   - *Comportamiento Esperado:* La grilla despliega un componente de estado vacío estilizado con el mensaje `MSG-MAS-ERR-088`, indicando amigablemente que no existen registros en curso.
2. **Paginación en Páginas Fuera de Rango por Filtro Concurrente:**
   - *Comportamiento Esperado:* Si el usuario se encuentra en la página 5 y aplica un filtro que solo produce 1 página de resultados, el componente reactivo resetea automáticamente el índice a la página 1.
3. **Solicitudes con Obras Hijas en Cero (Bolsa Vacía):**
   - *Comportamiento Esperado:* La columna `# IP INDIVIDUALES` reporta `0 de 0` sin generar excepciones de división por cero ni alterar el cálculo del costo.
4. **Solicitudes con Costo Liquidado SAP Parcial:**
   - *Comportamiento Esperado:* Si la Orden de Compra se encuentra atendida pero el costo liquidado en SAP es nulo, la columna expone `--` preservando la legibilidad.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historias Previas Relacionadas:** Módulo de Registro y Configuración de Subproyectos Móviles (`HU-MAS-010`, `HU-MAS-013`).
* **Historias Posteriores Conectadas:**
  * [`HU-MAS-089`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-089/HU-MAS-089-input.md) (Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa).
  * [`HU-MAS-090`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-090/HU-MAS-090-input.md) (Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa).
  * [`HU-MAS-091`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-091/HU-MAS-091-input.md) (Desvío Controlado y Asignación de Solicitud de Bolsa a Bandeja de Quiebres).
  * Consola de Atención Masiva de Solicitudes (`HU-MAS-085`, `HU-MAS-086`).

---

## 10. Matriz de Control de Calidad y Criterios de Aceptación (DoD)

| Criterio de Calidad | Verificación Funcional | Estado |
|---|---|:---:|
| **Control de Acceso y Roles** | Exige rol `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS` o `ROLE_ADMINISTRADOR`. | ✅ Cumple |
| **Exclusión de Quiebres** | Filtrado automático obligatorio para no mostrar solicitudes retenidas en quiebre presupuestal. | ✅ Cumple |
| **Acciones Condicionales** | Botones de Atención y Quiebre visibles exclusivamente cuando el estado de la solicitud sea `PENDIENTE`. | ✅ Cumple |
| **Paginación y Rendimiento** | Carga paginada en servidor (serverSide) con controles de tamaño de página y ordenamiento. | ✅ Cumple |
| **Trazabilidad Inmutable** | Exposición clara de usuarios emisores, analistas de atención, fechas y montos cotizados vs. liquidados. | ✅ Cumple |
| **Integridad del Documento** | Redacción en Markdown puro libre de código HTML o sintaxis técnica de base de datos. | ✅ Cumple |

