# Especificación Funcional: HU-MAS-089

## Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-089`
* **Título:** Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 8.00 Story Points (22.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En el modelo operativo de Más Despliegue, una **Bolsa de Compras (Itemplan Grupal)** agrupa decenas o cientos de obras de telecomunicaciones individuales (obras hijas) bajo un único techo presupuestal consolidado. Al momento de evaluar o auditar una solicitud de bolsa en la bandeja principal (`HU-MAS-088`), los analistas de gestión económica y los gestores de red requieren una herramienta interactiva para verificar con exactitud matemática qué obras específicas conforman el monto cotizado.

El **Desglose Jerárquico de Obras Hijas** provee una ventana modal de inspección detallada que expone:
1. La relación completa de obras secundarias vinculadas a la bolsa contenedora.
2. La imputación contable individual según la naturaleza financiera del proyecto (`RN-MAS-010`):
   - En régimen de inversión (**CAPEX**): se expone el elemento PEP 2 asignado para control de activos fijos.
   - En régimen de gasto (**OPEX**): se exponen el Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX.
3. El costo cotizado de Mano de Obra (`monto_mo`) de cada obra individual.
4. Un tratamiento contable riguroso para obras en condición cancelada: si alguna obra secundaria fue dada de baja o cancelada durante el ciclo de vida, se resalta visualmente en fondo rojizo y **se excluye de forma automática de la sumatoria consolidada** en el pie de tabla, garantizando que el total acumulado refleje exclusivamente los compromisos vigentes a liquidar ante SAP ERP.

### 2.2 Actores y Roles Involucrados
* **Gestor Móvil Telefónica / Gestor Integratel:** Audita la coherencia de las obras agrupadas y corrobora que todas las estaciones requeridas formen parte del lote.
* **Analista GETEC (Finanzas / Gestión Económica):** Valida la exactitud contable del importe total acumulado y comprueba la imputación de PEPs o CECOs antes de autorizar la orden de compra.
* **Supervisor de Finanzas:** Audita obras canceladas para verificar que no existan desviaciones financieras en las solicitudes en trámite.
* **Administrador del Sistema:** Supervisa la consistencia de los vínculos maestro-detalle entre la bolsa y sus ítems derivados.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Apertura del diálogo modal `mdlDetalleHijosBolsa` desde el botón "Ver Hijos" de cualquier fila de la bandeja grupal.
  * Recuperación asíncrona no bloqueante de las obras secundarias subordinadas.
  * Presentación condicional de columnas contables según la modalidad CAPEX u OPEX de la bolsa (`RN-MAS-010`).
  * Resaltado visual en fondo rojizo de advertencia para obras en estado `CANCELADO`.
  * Cálculo dinámico del importe total en el pie de tabla con exclusión automática de obras canceladas.
  * Validación del código de Itemplan contenedor (`MSG-MAS-OCG-006`).
* **Fuera del Alcance:**
  * Modificación de montos cotizados o edición de partidas (gestionado en el módulo de cotización de Itemplan).
  * Adición o retiro de obras de la bolsa desde el modal (atendido en gestión de Itemplan Grupal).
  * Liquidación o cambio de estado operativo de las obras desde esta ventana.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador pulsa 'btnAccionVerHijos' en bandeja"]) --> ValidarItemplan{"¿Código de Itemplan es válido?"}
    
    ValidarItemplan -- No --> NotificarInvalido["Desplegar alerta 'MSG-MAS-OCG-006' y abortar apertura"]
    NotificarInvalido --> FinError(["🔴 Fin: Consulta cancelada"])
    
    ValidarItemplan -- Sí --> AbrirModal["Desplegar diálogo modal 'mdlDetalleHijosBolsa'"]
    AbrirModal --> ActivarSpinner["Mostrar spinner de carga 'spnCargandoHijos'"]
    ActivarSpinner --> ConsultarBackend["Solicitar obras hijas subordinadas al servidor"]
    
    ConsultarBackend --> EvaluarRespuesta{"¿Respuesta exitosa del servidor?"}
    
    EvaluarRespuesta -- Falla / Error --> NotificarFallo["Mostrar alerta 'MSG-MAS-OCG-010' en pantalla"]
    NotificarFallo --> CerrarModalFallo["Cerrar diálogo modal"]
    CerrarModalFallo --> FinError
    
    EvaluarRespuesta -- Éxito --> EvaluarRegimen{"Evaluar Régimen de la Bolsa (RN-MAS-010)"}
    
    EvaluarRegimen -- CAPEX --> ConfigurarCapex["Mostrar columna PEP 2 y ocultar columnas OPEX"]
    EvaluarRegimen -- OPEX --> ConfigurarOpex["Mostrar columnas CECO, Cuenta, Área Funcional y Línea OPEX"]
    
    ConfigurarCapex --> RenderizarObras["Poblar grilla 'tblDetalleHijos'"]
    ConfigurarOpex --> RenderizarObras
    
    RenderizarObras --> EvaluarObrasCanceladas{"¿Existen obras en estado CANCELADO?"}
    
    EvaluarObrasCanceladas -- Sí --> ResaltarFilaCancelada["Aplicar fondo rojizo de advertencia y etiqueta CANCELADO"]
    ResaltarFilaCancelada --> ExcluirDeSumatoria["Excluir costo de la obra cancelada del acumulador"]
    
    EvaluarObrasCanceladas -- No --> SumarObrasActivas["Sumar costos de todas las obras activas"]
    
    ExcluirDeSumatoria --> MostrarPieTabla["Renderizar total consolidado en pie de tabla (tfoot)"]
    SumarObrasActivas --> MostrarPieTabla
    
    MostrarPieTabla --> AccionOperador{"¿Operador interactúa con el modal?"}
    
    AccionOperador -- Audita Partidas --> RevisarDetalle["Operador verifica correlativos, códigos y costos"]
    RevisarDetalle --> AccionOperador
    
    AccionOperador -- Cierra Modal --> ClickCerrar["Operador pulsa 'btnCerrarModalHijos' o tecla Escape"]
    ClickCerrar --> CerrarModal["Cerrar diálogo modal y retornar foco a la bandeja"]
    CerrarModal --> FinExito(["🟢 Fin: Auditoría concluida exitosamente"])
```

---

## 4. Matriz de Componentes de Interfaz y Controles de Pantalla

| Identificador de Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `mdlDetalleHijosBolsa` | Diálogo Modal (Material Dialog) | **Sí** | Ventana modal bloqueante que contiene la grilla de obras hijas. | Backdrop estático. Impide interacciones en la bandeja de fondo mientras está abierto. |
| `lblTituloModalHijos` | Etiqueta de Encabezado | **Sí** | Identifica el Itemplan contenedor consultado. | Texto: "Detalle de Obras Hijas - Bolsa {itemplanBolsa} ({totalHijos} obras)". |
| `tblDetalleHijos` | Grilla de Datos Secundaria | **Sí** | Despliega el desglose pormenorizado de las obras secundarias. | Grilla con scroll vertical y encabezados fijos. |
| `lblFilaHijoCorrelativo` | Etiqueta en Fila | **Sí** | Conteo ordinal secuencial de la fila. | Número ascendente (1, 2, 3...). |
| `lblItemplanHijoIndividual` | Etiqueta en Fila | **Sí** | Código unívoco del Itemplan hijo individual. | Tipografía monospace destacada en negrita (ejemplo: `24-0100000101`). |
| `lblPep2Hijo` | Etiqueta en Fila | **No** | Elemento WBS PEP 2 imputado a la obra. | Visible exclusivamente en proyectos con régimen CAPEX (`RN-MAS-010`). |
| `lblCecoHijo` | Etiqueta en Fila | **No** | Centro de Costos financiero imputado. | Visible exclusivamente en proyectos con régimen OPEX (`RN-MAS-010`). |
| `lblCuentaHijo` | Etiqueta en Fila | **No** | Cuenta contable mayor imputada. | Visible en proyectos con régimen OPEX. |
| `lblAreaFuncionalHijo` | Etiqueta en Fila | **No** | Área funcional asignada. | Visible en proyectos con régimen OPEX. |
| `lblLineaOpexHijo` | Etiqueta en Fila | **No** | Denominación de la línea de gasto operativo. | Visible en proyectos con régimen OPEX. |
| `lblMontoMoHijo` | Etiqueta Numérica en Fila | **Sí** | Costo cotizado de Mano de Obra de la obra individual. | Formato moneda con 3 decimales (`S/ 28,500.000`). |
| `pnlAdvertenciaObrasCanceladas`| Estilo Condicional de Fila | **No** | Alerta visual ante obras canceladas (`idEstadoPlan == 6`). | Fondo rojizo claro (`#ffcece`) con badge de advertencia `CANCELADO`. |
| `lblMontoTotalConsolidadoFooter`| Etiqueta Numérica en Pie | **Sí** | Sumatoria total consolidada de costos. | Pie de tabla resaltado en amarillo. Excluye automáticamente obras canceladas. |
| `btnCerrarModalHijos` | Botón de Acción | **No** | Cierra la ventana modal. Dispara `onClick`. | Ubicado en la cabecera (icono X) y en el pie del diálogo ("Cerrar"). |
| `spnCargandoHijos` | Indicador Visual de Progreso | **No** | Informa el estado de recuperación asíncrona. | Spinner centrado que se oculta al finalizar la carga de datos. |

---

## 5. Reglas de Negocio Funcionales (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** El modal adapta sus columnas según la naturaleza de la bolsa: en CAPEX muestra PEP 2 y oculta los atributos OPEX; en OPEX muestra CECO, Cuenta, Área Funcional y Línea OPEX, ocultando PEP 2.
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal):** Todas las obras desplegadas en la tabla deben encontrarse formalmente subordinadas en la relación maestro-detalle al `itemplan_bolsa` consultado.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** La sumatoria consolidada del pie de tabla representa el compromiso financiero global a amparar bajo la Orden de Compra de bolsa.
* **`RN-MAS-020` (Transición de Estado Condicional de Itemplan Bolsa):** Permite verificar que las obras hijas cuenten con cotización registrada y aprobada como paso previo a la aprobación de la bolsa.
* **`RN-MAS-021` (Fast-Track de Obras Hijas en Aprobación):** Identifica aquellas obras secundarias en estado `EN APROBACIÓN` que serán promovidas de inmediato a `EN OBRA` al liquidarse la Creación de OC.
* **`RN-GLO-001` (Auditoría Inmutable del Sistema):** La información expuesta refleja fielmente los montos y estados registrados en base de datos sin distorsión.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La apertura del modal exige contar con privilegios de lectura en el módulo de compras de Más Despliegue.

---

## 6. Mensajería Oficial del Sistema

| Código de Mensaje | Tipo de Mensaje | Texto Oficial del Sistema | Criterio de Activación |
|---|:---:|---|---|
| `MSG-MAS-OCG-001` | Error de Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Disparado cuando el token de seguridad del usuario ha caducado. |
| `MSG-MAS-OCG-006` | Validación de Parámetro | `"Itemplan Grupal inválido."` | Presentado cuando el código de Itemplan Bolsa es nulo, vacío o malformado. |
| `MSG-MAS-OCG-010` | Error de Consulta | `"Hubo un error al traer la información del Ip Grupal."` | Mostrado cuando ocurre una falla en el servidor al intentar recuperar los hijos. |

---

## 7. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-089 @smoke @happy_path @modal
Escenario: Despliegue exitoso del detalle de obras hijas de una bolsa activa
  Dado que el gestor visualiza la solicitud de bolsa para el Itemplan "24-0010000001" en la grilla principal
  Cuando pulsa el botón "Ver Hijos" (.btn-ver)
  Entonces el sistema abre el diálogo modal "mdlDetalleHijosBolsa"
  Y consulta al backend el desglose de obras hijas
  Y despliega la tabla "tblDetalleHijos" con todas las obras vinculadas
  Y muestra el pie de tabla "lblMontoTotalConsolidadoFooter" con la sumatoria consolidada de Mano de Obra

@HU-MAS-089 @happy_path @capex_view
Escenario: Visualización de columnas de imputación estructural para bolsa CAPEX
  Dado que la bolsa consultada corresponde a régimen presupuestal "CAPEX"
  Cuando se despliega el modal de detalle de hijos
  Entonces la tabla muestra visible la columna "PEP2" con el código de elemento WBS asignado
  Y oculta las columnas contables específicas de gasto corriente (CECO, Cuenta, Área Funcional)

@HU-MAS-089 @happy_path @opex_view
Escenario: Visualización de columnas de imputación contable para bolsa OPEX
  Dado que la bolsa consultada corresponde a régimen presupuestal "OPEX"
  Cuando se despliega el modal de detalle de hijos
  Entonces la tabla muestra visibles las columnas "CECO", "CUENTA", "ÁREA FUNCIONAL" y "LÍNEA OPEX"
  Y oculta la columna PEP 2

@HU-MAS-089 @happy_path @canceled_subworks
Escenario: Exclusión de obras hijas canceladas en el cálculo del total consolidado
  Dado que la bolsa contiene 5 obras hijas, de las cuales 1 se encuentra en estado "CANCELADO" con costo de 2,000.00 PEN
  Y las 4 obras restantes suman 8,000.00 PEN
  Cuando el sistema renderiza el modal de detalle de hijos
  Entonces la fila de la obra cancelada se resalta con fondo rojizo de advertencia
  Y el pie de tabla calcula el monto consolidado total en exactamente "8,000.00 PEN", excluyendo la obra cancelada

@HU-MAS-089 @negative @not_found
Escenario: Error al consultar un identificador de Itemplan Grupal no existente
  Dado que se invoca la acción con un identificador de Itemplan vacío o inexistente
  Cuando se envía la petición al backend
  Entonces el sistema responde con error de validación "MSG-MAS-OCG-006" ("Itemplan Grupal inválido.")
  Y no abre la ventana modal de detalle
```

---

## 8. Casos Extremos y Condiciones de Borde

1. **Bolsa sin Obras Hijas Vinculadas:**
   - *Comportamiento Esperado:* La grilla modal despliega un mensaje amigable indicando que la bolsa aún no registra obras hijas asociadas, y el pie de tabla reporta total en `0.000 PEN`.
2. **Todas las Obras Hijas en Condición Cancelada:**
   - *Comportamiento Esperado:* Todas las filas se tiñen de color rojizo y el total consolidado en el pie de tabla reporta `0.000 PEN`, alertando a Finanzas de que no existen actividades activas que justifiquen la liquidación de la orden de compra.
3. **Cierre Involuntario de Modal con Datos en Carga:**
   - *Comportamiento Esperado:* Si el usuario cierra el modal o pulsa Escape antes de que el servidor responda, se cancela la suscripción HTTP activa sin generar fugas de memoria en la interfaz.

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Previa Requerida:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal).
* **Historias Posteriores Conectadas:**
  * [`HU-MAS-090`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-090/HU-MAS-090-input.md) (Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa).
  * [`HU-MAS-091`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-091/HU-MAS-091-input.md) (Desvío Controlado y Asignación de Solicitud de Bolsa a Bandeja de Quiebres).
  * Consola de Atención Masiva de Solicitudes (`HU-MAS-085`, `HU-MAS-086`).

---

## 10. Matriz de Control de Calidad y Criterios de Aceptación (DoD)

| Criterio de Calidad | Verificación Funcional | Estado |
|---|---|:---:|
| **Control de Acceso y Roles** | Exige roles autorizados de gestores de red o analistas financieros con permiso DB 452. | ✅ Cumple |
| **Adaptabilidad Visual Presupuestal** | Visualización dinámica de columnas CAPEX (PEP 2) vs OPEX (CECO/Cuenta) según `RN-MAS-010`. | ✅ Cumple |
| **Exclusión Contable de Cancelados** | Exclusión estricta de obras con estado `CANCELADO` en la sumatoria del pie de tabla con alerta visual. | ✅ Cumple |
| **Integridad Transaccional** | Validación de pertenencia de obras hijas al Itemplan contenedor activo (`RN-MAS-011`). | ✅ Cumple |
| **Integridad del Documento** | Redacción en Markdown puro libre de código HTML o sintaxis técnica de base de datos. | ✅ Cumple |

