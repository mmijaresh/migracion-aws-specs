# Especificación Funcional: HU-MAS-093

## Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-093`
* **Título:** Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** Certificación y Compras
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL` (`02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Media
* **Estimación:** 8.00 Story Points (22.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
En el modelo operativo de Más Despliegue, una **Bolsa de Compras (Itemplan Grupal)** agrupa decenas o cientos de obras secundarias individuales (obras hijas) bajo un único techo financiero. Cuando una solicitud es enviada a la **Bandeja de Quiebres** (`HU-MAS-092`), el motivo general indica una contingencia de fondos o normativa (ej. *DÉFICIT PRESUPUESTAL SAP PS* o *VENCIMIENTO CONTRATO MARCO EECC*).

Sin embargo, para poder gestionar una ampliación presupuestal o emitir un dictamen de liberación transaccional (`HU-MAS-094`), los analistas de gestión económica de GETEC y los gestores de red requieren una herramienta interactiva que permita auditar la causa raíz **a nivel granular, obra por obra**:
1. Conocer exactamente qué obras individuales y qué partidas cotizadas componen el total en disputa.
2. Identificar la imputación contable específica de cada obra según su naturaleza (`RN-MAS-010`):
   - En **CAPEX**: el elemento PEP 2 individual donde impacta el activo fijo.
   - En **OPEX**: el Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX.
3. Contrastar de forma inmediata el diagnóstico del quiebre mediante una tarjeta de resumen en cabecera (`pnlResumenQuiebre`) que expone el motivo, la justificación textual del desvío, la fecha y el usuario que retuvo el expediente.
4. Aplicar un tratamiento contable riguroso: si alguna obra hija fue cancelada (`idEstadoPlan == 6`), se resalta visualmente en tono rosado de advertencia y **se excluye de forma automática de la sumatoria consolidada de Mano de Obra** en el pie de tabla, garantizando que el total acumulado refleje con precisión matemática los fondos netos necesarios a inyectar en SAP ERP.

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas / Gestión Económica):** Examina la composición de PEPs o CECOs de cada obra subordinada para gestionar inyecciones de fondos ante Finanzas Corporativas.
* **Gestor Móvil Telefónica / Gestor Integratel:** Revisa si existen desviaciones en las cotizaciones de mano de obra de estaciones específicas.
* **Supervisor de Finanzas:** Audita las obras canceladas para verificar que no distorsionen los compromisos financieros de la bolsa.
* **Administrador del Sistema:** Supervisa la consistencia de los vínculos relacionales entre la bolsa y sus ítems derivados.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Diálogo modal interactivo `mdlDetalleHijosQuiebre` invocado desde el botón "Ver Hijos" (`btnVerHijosFila`) de la bandeja de quiebres.
  * Tarjeta de diagnóstico contextual en cabecera con el motivo formal tipificado, justificación y marcas temporales.
  * Grilla de obras hijas con renderizado condicional de imputación contable CAPEX vs OPEX.
  * Formateo de costos cotizados a 3 decimales (`es-PE`).
  * Estilo de advertencia visual para obras hijas canceladas (`.row-cancelada`) y exclusión automática en el pie de tabla.
  * Validación del código de Itemplan contenedor (`MSG-MAS-OCG-006`).
* **Fuera del Alcance:**
  * Edición de montos, desvinculación o cancelación de obras secundarias desde este visor de solo lectura.
  * Liberación transaccional del quiebre (atendido en `HU-MAS-094`).

---

## 3. Diagramas de Flujo y Casos de Uso

### 3.1 Flujo Funcional de Inspección de Obras Hijas en Quiebre

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador en Bandeja de Quiebres (HU-MAS-092)"]) --> ClicVerHijos["Pulsa botón 'Ver Hijos' en fila de bolsa en quiebre"]
    ClicVerHijos --> ValidarItemplan{"¿Código de Itemplan contenedor válido?"}
    
    ValidarItemplan -- "No" --> ErrorParametro["Notificar error: MSG-MAS-OCG-006<br>(Itemplan Grupal inválido)"]
    ErrorParametro --> FinError(["🔴 Fin con Error"])
    
    ValidarItemplan -- "Sí" --> AbrirModal["Abre diálogo modal 'mdlDetalleHijosQuiebre'"]
    AbrirModal --> ActivarSpinner["Muestra indicador de carga asíncrona"]
    ActivarSpinner --> ConsultarHijos["Recupera resumen de quiebre y desglose de obras hijas"]
    
    ConsultarHijos --> EvaluarHijos{"¿Existen obras hijas asociadas?"}
    
    EvaluarHijos -- "No" --> MensajeVacio["Despliega mensaje: MSG-MAS-OCG-015<br>(Sin obras hijas activas)"]
    MensajeVacio --> TotalCero["Fija total consolidado en S/ 0.000"]
    TotalCero --> EsperarCierre["Esperar acción del usuario"]
    
    EvaluarHijos -- "Sí" --> RenderizarCabecera["Renderiza tarjeta de diagnóstico (Motivo, Justificación, Fecha)"]
    RenderizarCabecera --> RenderizarGrilla["Renderiza tabla de obras hijas según régimen (CAPEX/OPEX)"]
    RenderizarGrilla --> EvaluarCanceladas{"¿Existen obras canceladas?"}
    
    EvaluarCanceladas -- "Sí" --> ResaltarCanceladas["Aplica estilo visual de advertencia (fondo rosado suave)"]
    EvaluarCanceladas -- "No" --> EstiloRegular["Estilo visual regular"]
    
    ResaltarCanceladas --> ComputarTotal["Calcula reactivamente sumatoria en pie de tabla (Excluye canceladas)"]
    EstiloRegular --> ComputarTotal
    ComputarTotal --> EsperarCierre
    
    EsperarCierre --> ClicCerrar["Usuario presiona botón 'Cerrar' o tecla Esc"]
    ClicCerrar --> CerrarModal["Cierra modal y devuelve foco a la fila de la bandeja"]
    CerrarModal --> FinExito(["🟢 Fin: Retorno a Bandeja"])
```

### 3.2 Diagrama de Casos de Uso del Negocio

```mermaid
flowchart LR
    subgraph Actores ["Actores de Negocio"]
        Analista["Analista GETEC (Finanzas)"]
        Gestor["Gestor Móvil / Integratel"]
        Supervisor["Supervisor de Finanzas"]
    end

    subgraph Modulo ["Inspección de Causa Raíz en Quiebre (HU-MAS-093)"]
        UC1["Abrir Modal de Desglose desde Fila en Quiebre"]
        UC2["Revisar Diagnóstico Contextual de Quiebre"]
        UC3["Auditar Imputación PEP 2 o CECO por Obra"]
        UC4["Verificar Sumatoria Consolidada de Mano de Obra"]
        UC5["Identificar Obras Canceladas Excluidas"]
        UC6["Cerrar Diálogo Modal"]
    end

    Analista --> UC1
    Gestor --> UC1
    Supervisor --> UC1

    UC1 --> UC2
    UC1 --> UC3
    UC1 --> UC4
    UC1 --> UC5
    UC1 --> UC6
```

---

## 4. Reglas de Negocio Funcionales

| Código Regla | Nombre de Regla | Descripción Funcional y Comportamiento Esperado |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La grilla presenta columnas adaptativas: en bolsas CAPEX muestra el elemento PEP 2; en bolsas OPEX muestra CECO, Cuenta, Área Funcional y Línea OPEX. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras individuales expuestas mantienen vínculo relacional estricto con el Itemplan contenedor a través de `planobra_bolsa_x_solicitud_oc`. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco | El acumulador del pie de tabla en `lblTotalMontoMo` excluye automáticamente las obras en estado `CANCELADO` (`idEstadoPlan == 6`), garantizando el monto neto exacto a contrastar con Finanzas. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Auditoría Inmutable | Las obras hijas reflejan su estado operativo real y la inspección no altera el ciclo de vida de ninguna de ellas. |
| `RN-GLO-002` | Control de Acceso y Perfilamiento | Requiere sesión activa y el permiso RBAC formal para consultar el desglose de quiebres grupales. |

---

## 5. Definición de Interfaz y Comportamiento de Usuario (UI/UX)

### 5.1 Estructura del Diálogo Modal (`mdlDetalleHijosQuiebre`)
* **Encabezado del Diálogo:** Título reactivo *"Desglose de Obras Hijas - Bolsa: [Código Itemplan Grupal]"*.
* **Tarjeta de Diagnóstico de Quiebre (`pnlResumenQuiebre`):** Tarjeta destacada con fondo ámbar suave en la parte superior que expone:
  * **Causal de Quiebre (`lblResumenMotivo`):** Texto en negrita con la tipificación catalogada (ej. *DÉFICIT PRESUPUESTAL SAP PS*).
  * **Justificación / Comentario (`lblResumenComentario`):** Texto explicativo documentado al derivar a quiebre.
  * **Fecha y Usuario:** Timestamp exacto del desvío y nombre del operador responsable.
* **Grilla de Obras Secundarias (`tblDetalleHijosQuiebre`):**
  * **Columnas Comunes:** Código de Obra Hija (`itemplan`), Costo Cotizado de Mano de Obra (`monto_mo`), Estado (`estado_plan`).
  * **Columnas CAPEX:** Elemento PEP 2 individual (`pep2`).
  * **Columnas OPEX:** Centro de Costos (`ceco`), Cuenta Contable (`cuenta`), Área Funcional (`area_funcional`) y Línea OPEX (`linea_opex`).
  * **Tratamiento de Canceladas:** Obras con estado `CANCELADO` muestran fila resaltada en rosado suave y texto tachado en el monto.
* **Pie Fijo de Tabla (`pnlTotalesBolsa`):**
  * **Contador de Obras:** `Total: X obras activas (Y canceladas)`.
  * **Monto Consolidado:** Total acumulado en Soles formateado a 3 decimales, sumando exclusivamente las obras activas.
* **Control de Cierre:** Botón *"Cerrar"* (`btnCerrarModalHijos`) y soporte de cierre directo por tecla `Escape`.

---

## 6. Catálogo de Mensajes al Usuario

| Código Mensaje | Nivel / Tipo | Texto del Mensaje al Usuario | Causa / Contexto de Disparo |
|---|:---:|---|---|
| `MSG-MAS-OCG-006` | Error | "Itemplan Grupal inválido." | El código de Itemplan no fue proporcionado o no cumple con el formato estándar. |
| `MSG-MAS-OCG-015` | Informativo | "El Itemplan Grupal no cuenta con obras hijas vinculadas activas." | La bolsa en quiebre no posee ítems secundarios asociados en base de datos. |
| `MSG-MAS-OCG-010` | Error | "Hubo un error al traer la información del Ip Grupal." | Error de comunicación o falla en el servicio de consulta de obras secundarias. |
| `MSG-MAS-OCG-003` | Error / Seguridad | "Acceso denegado: no cuenta con privilegios para la Bandeja de Quiebres de OC Grupal." | Usuario sin privilegios RBAC asignados. |
| `MSG-MAS-OCG-001` | Error | "Su sesión ha expirado, ingrese nuevamente." | Token de autenticación vencido durante la interacción. |

---

## 7. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
Característica: Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre
  Como Analista de GETEC o Gestor Móvil Telefónica
  Quiero auditar en una ventana modal la composición detallada de obras hijas bajo una bolsa en quiebre
  Para determinar la causa raíz del déficit financiero y contrastar el monto neto a regularizar

  @HU-MAS-093 @smoke @happy_path
  Escenario: Desglose y cálculo reactivo exitoso de obras hijas en bolsa en quiebre
    Dado que el Analista de GETEC visualiza en la bandeja de quiebres la bolsa "26-0110900010"
    Cuando hace clic en el botón "Ver Hijos" en la fila correspondiente
    Entonces el sistema abre el diálogo modal "mdlDetalleHijosQuiebre"
    Y despliega en la cabecera el Motivo de Quiebre "DÉFICIT PRESUPUESTAL SAP PS" y el comentario justificativo
    Y lista en la grilla las obras hijas subordinadas mostrando su imputación contable y costo unitario de mano de obra
    Y calcula reactivamente en el pie de tabla la sumatoria exacta del costo de mano de obra excluyendo obras canceladas

  @HU-MAS-093 @obras_canceladas @calculo_neto
  Escenario: Tratamiento visual y exclusión de obras canceladas en la sumatoria
    Dado que una bolsa en quiebre posee 12 obras hijas, de las cuales 2 se encuentran en estado "CANCELADO"
    Cuando se abre el modal de desglose
    Entonces las 2 obras canceladas se resaltan visualmente con fondo rosado de advertencia
    Y el contador en el pie muestra "Total: 10 obras activas (2 canceladas)"
    Y el monto consolidado de mano de obra suma exclusivamente el importe de las 10 obras activas

  @HU-MAS-093 @validacion @itemplan_invalido
  Escenario: Bloqueo de apertura por código de Itemplan inválido
    Dado que la fila seleccionada carece de un código de Itemplan Grupal válido
    Cuando se intenta abrir el detalle de obras hijas
    Entonces el sistema cancela la invocación y notifica el mensaje "Itemplan Grupal inválido."
    Y mantiene cerrado el diálogo modal

  @HU-MAS-093 @cierre_modal
  Escenario: Cierre de modal y retorno a la consola de quiebres
    Dado que el analista concluyó la inspección de obras hijas en el modal
    Cuando pulsa el botón "Cerrar" o presiona la tecla Escape
    Entonces el modal se cierra sin modificar el estado del sistema
    Y el foco interactivo retorna a la fila de origen en la bandeja de quiebres
```

---

## 8. Casos Extremos, Contingencias y Manejo de Errores

### 8.1 Casos Extremos y Soluciones
1. **Bolsas con Centenares de Obras Hijas:** La grilla dispone de contenedor con scroll vertical virtualizado para permitir una navegación fluida sin degradar la memoria del navegador.
2. **Todas las Obras Hijas Canceladas:** Si todas las obras de la bolsa se encuentran canceladas, el pie de tabla calcula `S/ 0.000` y alerta al analista sobre la necesidad de cancelar formalmente la solicitud en lugar de inyectar fondos.
3. **Imputación Mixta Anómala:** Si se detectan inconsistencias en el producto de imputación, el servicio prioriza el régimen registrado a nivel del contenedor macro (`planobra_bolsa.id_producto_capex`).

---

## 9. Trazabilidad y Dependencias de Negocio

* **Historia Prerrequisito:** [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) (Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre).
* **Historia Sucesora Directa:** [`HU-MAS-094`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-094/HU-MAS-094-input.md) (Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre).
* **Políticas Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`.

---

## 10. Aprobación y Firmas de Aceptación

| Rol de Validación | Nombre del Responsable | Estado | Fecha de Conformidad |
|---|---|:---:|:---:|
| **Analista Funcional** | Carlos Alvarado | APROBADO | 11/11/2026 |
| **Product Owner (+Despliegue)** | Roberto Sánchez | APROBADO | 11/11/2026 |
| **Líder Técnico de Arquitectura** | Equipo CoE Cloud Genesis | APROBADO | 11/11/2026 |

