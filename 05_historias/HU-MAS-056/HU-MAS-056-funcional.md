# Historia de Usuario HU-MAS-056: Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-056` |
| **Título** | Carga y Procesamiento Masivo de Solicitudes de Edición de OC CAPEX (Adendas) vía Archivo Excel |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX) |
| **Módulo Funcional** | Consola de Gestión Masiva de Solicitudes de OC CAPEX / Edición Masiva de OC (Adendas) |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Administrativo - Certificación y Compras CAPEX) |
| **Actores Principales** | Gestor Móvil Telefónica (Operador / Aprobador), Gestor Integratel (Contratista / Solicitante) |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-SOL-MAS-CAPEX` (`02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (28 horas ideales) |
| **Estado** | `Validado Funcional` |
| **Historial de Versiones** | 1.0.0 (Migración Cloud Nativa Spring Boot 3 / AWS Aurora PostgreSQL) |

### 1.1. Contexto de Negocio
Durante la ejecución de proyectos de despliegue móvil, las obras sufren modificaciones de alcance, variaciones en replanteos de ingeniería o adicionales de obra imprevistos que requieren ampliar o rectificar el presupuesto comprometido mediante una Orden de Compra previa. Esta variación formal se conoce como **Adenda de Edición de OC CAPEX**.

Actualmente, cuando se aprueba una serie de modificaciones presupuestales para decenas o cientos de obras simultáneas, tramitar cada adenda de manera individual representa una carga administrativa ineficiente con alto riesgo de inconsistencias contables frente a SAP. 

La presente historia de usuario proporciona una consola funcional especializada que permite al Gestor de Telefónica o Gestor Contratista descargar una plantilla oficial de Microsoft Excel (`.xlsx`), cargar una lista de obras (`Itemplan`) junto con su nuevo `Costo Solicitud`, validar en tiempo real el cumplimiento del estado de liquidación de la obra, calcular automáticamente el diferencial financiero ($\Delta$), verificar la cobertura presupuestal disponible en el elemento PEP de SAP, y generar en bloque solicitudes formales de adenda para su posterior aprobación y emisión por el robot RPA SAP.

---

## 2. Descripción de la Historia de Usuario

### 2.1. Formato Estándar Ágil
```text
COMO:    Gestor Móvil de Telefónica o Gestor Contratista Integratel con privilegios de gestión de compras CAPEX,
QUIERO:  Cargar de manera masiva un archivo Excel con el listado de Itemplans y sus nuevos costos solicitados de adenda,
PARA:    Validar en lote que las obras cumplan los estados operativos requeridos, comprobar la disponibilidad presupuestal del saldo PEP ante variaciones de costo, y registrar automáticamente las solicitudes de edición de OC CAPEX sin transcripciones manuales.
```

### 2.2. Criterios Generales de Éxito
- **Descarga de Plantilla Oficial:** El sistema provee un botón directo para descargar el formato oficial `.xlsx` de 2 columnas estandarizadas (`Itemplan`, `Costo Solicitud`), asegurando tipos de datos consistentes.
- **Prevalidación en Dos Fases:**
  1. *Fase Estructural:* Validación del formato de archivo, peso máximo (hasta 10 MB) y encabezados de columna.
  2. *Fase de Diagnóstico de Negocio:* Verificación registro por registro sin guardar cambios prematuros en la base de datos, retornando una grilla con diagnósticos claros (`APTO` vs `NO APTO`).
- **Verificación de Variación Efectiva:** Rechazo automático de solicitudes donde el nuevo costo sea idéntico al costo de la OC vigente (`flg_solicitud_edic = 1`), evitando adendas superfluas.
- **Control de Cobertura PEP en SAP:** Si el nuevo costo representa un incremento ($\Delta > 0$), se valida que el elemento PEP asociado cuente con saldo disponible suficiente.
- **Registro Seguro y Atómico:** La confirmación final genera registros con `tipo_solicitud = 2` (Edición) en estado `PENDIENTE` para ser tramitados en la bandeja de aprobación y despacho hacia SAP.

---

## 3. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Descripción y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-GLO-001** | Trazabilidad y Auditoría Transaccional | Toda operación de carga masiva debe registrar de forma inmutable el usuario autenticado, fecha/hora exacta en zona horaria local (`America/Lima`) y la dirección IP de origen en la bitácora del sistema. |
| **RN-GLO-002** | Validación y Sanitización de Insumos | El sistema debe verificar la extensión `.xlsx`, tamaño máximo de 10 MB y sanitizar las celdas para prevenir inyecciones de fórmulas o datos maliciosos. |
| **RN-MAS-006** | Condiciones Operativas para Edición de OC CAPEX | Una obra solo admite solicitud de edición de OC si se encuentra en estado operativo `PRE-LIQUIDADO` o `TERMINADO`, y si cuenta con una Orden de Compra previa generada y aprobada. Si el nuevo costo coincide con el costo original registrado (`flg_solicitud_edic = 0`), la fila se rechaza con error de "Costo idéntico al original". |
| **RN-MAS-010** | Unicidad de Solicitudes Pendientes por Obra | No se permite registrar una nueva solicitud de edición masiva si la obra ya posee una solicitud de OC (creación, edición, anulación o certificación) en estado `PENDIENTE` de aprobación o en cola de atención SAP. |
| **RN-MAS-022** | Cobertura de Saldo PEP ante Incrementos Presupuestales | Cuando el nuevo costo supera el costo de la OC vigente ($\Delta = \text{Costo Solicitud} - \text{Costo Actual} > 0$), el valor del $\Delta$ no puede exceder el saldo disponible del elemento PEP 1 o PEP 2 registrado en el balance contable de SAP. Si no hay saldo, se bloquea la fila emitiendo `MSG-MAS-PEP-004`. Si $\Delta \le 0$ (reducción de alcance), la validación de saldo disponible es aprobada de oficio. |
| **RN-MAS-024** | Registro Tipificado de Solicitudes de Adenda | Cada registro aprobado de edición masiva se genera con `tipo_solicitud = 2` (Edición / Adenda), `estado = 1` (PENDIENTE de Aprobación), asociando el código de producto corporativo `5000045046` y el nuevo costo propuesto para su liquidación contable. |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Edición Masiva de OC"]) --> DescargaPlantilla["Descargar Plantilla Oficial Excel (.xlsx)<br>Columnas: Itemplan | Costo Solicitud"]
    DescargaPlantilla --> SeleccionArchivo["Usuario adjunta archivo Excel diligenciado"]
    SeleccionArchivo --> ClickValidar["Clic en 'Validar Archivo'"]
    
    ClickValidar --> ValidaEstructura{"¿Archivo válido?<br>(Formato .xlsx, <= 10MB,<br>columnas correctas)"}
    ValidaEstructura -- No --> MuestraErrorEstructura["Mostrar Notificación de Error Estructural<br>(Archivo no legible o cabeceras corruptas)"]
    MuestraErrorEstructura --> SeleccionArchivo

    ValidaEstructura -- Sí --> ProcesaRegistros["Motor de Diagnóstico analiza filas en memoria"]
    
    subgraph DiagnosticoFila ["Validación Fila por Fila (RN-MAS-006, RN-MAS-010, RN-MAS-022)"]
        VerificaObra{"¿Itemplan existe y tiene<br>OC aprobada vigente?"} -- No --> FilaRechazada["Marcar Fila como NO APTO:<br>'Obra inexistente o sin OC base'"]
        VerificaObra -- Sí --> VerificaEstado{"¿Estado de Obra en<br>PRE-LIQUIDADO o TERMINADO?"}
        VerificaEstado -- No --> FilaRechazada2["Marcar Fila como NO APTO:<br>'Estado de obra no permite adenda'"]
        VerificaEstado -- Sí --> VerificaPendiente{"¿Tiene solicitud previa<br>en PENDIENTE?"}
        VerificaPendiente -- Sí --> FilaRechazada3["Marcar Fila como NO APTO:<br>'Solicitud previa en trámite (RN-MAS-010)'"]
        VerificaPendiente -- No --> ComparaCosto{"¿Costo Solicitado != Costo Original?"}
        ComparaCosto -- No --> FilaRechazada4["Marcar Fila como NO APTO:<br>'Costo idéntico, no genera variación (RN-MAS-006)'"]
        ComparaCosto -- Sí --> EvaluaDelta{"¿Delta > 0?"}
        EvaluaDelta -- Sí --> ValidaSaldoPEP{"¿Saldo Disponible PEP >= Delta?<br>(RN-MAS-022)"}
        ValidaSaldoPEP -- No --> FilaRechazada5["Marcar Fila como NO APTO:<br>'Saldo PEP insuficiente en SAP (MSG-MAS-PEP-004)'"]
        ValidaSaldoPEP -- Sí --> FilaApta["Marcar Fila como APTO<br>Calcular Delta y Balance PEP"]
        EvaluaDelta -- No --> FilaApta
    end

    ProcesaRegistros --> RenderizaGrilla["Presentar Grilla de Diagnóstico:<br>- Resumen Total: Aptos vs No Aptos<br>- Detalle con badges y descripciones de error"]
    
    RenderizaGrilla --> DecisionUsuario{"¿Existen registros APTOS<br>y el usuario confirma?"}
    DecisionUsuario -- Cancelar --> FinCancelado(["🔴 Operación Cancelada por el Usuario"])
    DecisionUsuario -- Confirmar Procesamiento --> EjecutaPersistencia["Generar Solicitudes de Edición (tipo_solicitud = 2, estado = PENDIENTE)"]
    
    EjecutaPersistencia --> NotificaExito["Mostrar Modal de Éxito con N° de Solicitudes Generadas<br>y enlace para descargar reporte final"]
    NotificaExito --> FinExito(["🟢 Fin: Solicitudes encoladas para Aprobación"])
```

---

## 5. Especificación de la Interfaz de Usuario (UI/UX Funcional)

### 5.1. Estructura y Navegación
- **Ruta en Aplicación:** `Gestión Administrativa` $\rightarrow$ `Gestión Masiva de Solicitudes OC CAPEX` $\rightarrow$ `Subida Masiva de Edición (Adendas)`.
- **Identificador de Vista:** `VIEW-SOL-MAS-EDI-01` (Ruta técnica: `/solicitudes-oc-capex/edicion-masiva`).

### 5.2. Componentes de la Pantalla

#### A. Barra de Cabecera y Herramientas
- **Título de la Vista:** *"Carga Masiva de Solicitudes de Edición de OC CAPEX (Adendas)"*.
- **Subtítulo:** *"Permite tramitar modificaciones de costo sobre OCs vigentes en estado Pre-Liquidado o Terminado con validación de saldo PEP"*.
- **Botón "Descargar Plantilla Oficial":**
  - Acción: Descarga un archivo de ejemplo denominado `Plantilla_Edicion_OC_CAPEX.xlsx`.
  - Estructura del archivo:
    - Fila 1 (Encabezados): `Itemplan` | `Costo Solicitud`
    - Fila 2 (Ejemplo): `24-0010020031` | `15450.50`
    - Fila 3 (Ejemplo): `24-0010020032` | `8920.00`

#### B. Zona de Arrastre y Carga de Archivo (Dropzone)
- Caja interactiva con soporte para arrastrar y soltar (Drag & Drop) o exploración local del explorador de archivos de Windows/macOS.
- Formatos permitidos: Exclusivamente `.xlsx` (MIME: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
- Tamaño máximo permitido: `10.0 MB` (hasta 1,000 registros por archivo).
- Muestra el nombre del archivo seleccionado, peso en KB/MB y botón de remoción rápida ("Quitar archivo").
- Botón principal de acción: **"Validar Archivo"** (con spinner de carga mientras se procesa el diagnóstico).

#### C. Panel de Métricas de Diagnóstico (Post-Validación)
Se despliega inmediatamente tras completar la validación:
- Tarjeta 1: **Total de Filas Procesadas** (número entero neutral).
- Tarjeta 2: **Registros Aptos para Adenda** (número en verde con ícono de verificación).
- Tarjeta 3: **Registros con Errores / No Aptos** (número en rojo con ícono de advertencia).
- Tarjeta 4: **Variación Presupuestal Neta ($\sum \Delta$)** (monto formateado en PEN `S/`).

#### D. Grilla de Diagnóstico y Previsualización
Tabla interactiva con paginación local (10, 25, 50 registros por página), búsqueda rápida y filtros por estado de diagnóstico (`Todos`, `Solo Aptos`, `Solo Errores`).

Columnas de la Grilla:
1. `# Fila`: Número de fila en el archivo Excel origen.
2. `Itemplan`: Código de obra (enlace funcional para inspección).
3. `Subproyecto`: Nombre del subproyecto móvil asociado.
4. `Estado Obra`: Estado operativo actual (`PRE-LIQUIDADO`, `TERMINADO`, u otro).
5. `OC Base Vigente`: Número de la Orden de Compra previa aprobada.
6. `Costo Original OC (S/)`: Monto de la OC actual registrada en SAP.
7. `Costo Solicitud (S/)`: Nuevo monto propuesto ingresado en el Excel.
8. `Variación Delta (S/)`: Diferencial calculado ($\text{Costo Solicitud} - \text{Costo Original}$). Se resalta en verde si $\Delta \le 0$ y en ámbar si $\Delta > 0$.
9. `Elemento PEP`: Código PEP 1 o PEP 2 asociado a la obra.
10. `Saldo Disp. PEP (S/)`: Saldo presupuestal disponible en SAP.
11. `Diagnóstico`: Badge visual:
    - `🟢 APTO`: Cumple todas las reglas de negocio.
    - `🔴 NO APTO`: Bloqueado por incumplimiento de regla.
12. `Motivo / Detalle`: Explicación detallada del motivo de rechazo (ej. *"Saldo PEP insuficiente para cubrir incremento de S/ 2,450.00"*, *"Obra en estado REGISTRADO no admite adenda"*).

#### E. Barra de Acciones Finales
- **Botón "Descargar Reporte de Diagnóstico":** Exporta un archivo Excel con la grilla completa y las columnas de motivo de error para facilitar la subsanación por parte del contratista.
- **Botón "Cancelar":** Limpia la grilla y reinicia la carga sin alterar registros en base de datos.
- **Botón "Confirmar y Procesar Solicitudes":**
  - Habilitado únicamente si existe al menos un registro en estado `APTO`.
  - Despliega un modal de confirmación:
    > *"¿Está seguro de procesar [X] solicitudes de adenda de OC CAPEX por un incremento neto total de S/ [Y]? Las solicitudes se encolarán en estado PENDIENTE para aprobación de jefatura."*
  - Si existen registros con error, una casilla de verificación obligatoria exige: *"Comprendo que [Z] registros no aptos serán omitidos de la operación"*.

---

## 6. Catálogo de Mensajes Funcionales del Sistema

| Código de Mensaje | Tipo | Texto del Mensaje al Usuario | Causa / Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-ADM-001` | Informativo | *Plantilla oficial descargada exitosamente.* | El usuario pulsa el enlace de descarga de plantilla `.xlsx`. |
| `MSG-MAS-ADM-002` | Error | *Formato de archivo inválido. Solo se admiten archivos Excel (.xlsx) de hasta 10 MB.* | Carga de archivo `.xls`, `.csv` o superior a 10 MB. |
| `MSG-MAS-ADM-003` | Error | *La estructura del archivo no coincide con la plantilla oficial. Se requieren las columnas: 'Itemplan' y 'Costo Solicitud'.* | Cabeceras de columnas alteradas o faltantes en el Excel. |
| `MSG-MAS-ADM-004` | Advertencia | *El archivo cargado no contiene registros válidos para procesar.* | Archivo Excel con solo cabeceras o filas vacías. |
| `MSG-MAS-ADM-005` | Informativo | *Diagnóstico finalizado: {aptos} registros listos para generar y {errores} registros con inconsistencias.* | Finalización del análisis en memoria de las filas cargadas. |
| `MSG-MAS-ADM-006` | Éxito | *Se generaron exitosamente {total} solicitudes de edición de OC CAPEX en estado PENDIENTE.* | Confirmación y persistencia batch de las adendas válidas. |
| `MSG-MAS-PEP-004` | Error Fila | *Saldo insuficiente en Elemento PEP {pep}. Variación requerida: S/ {delta}, Saldo disponible: S/ {saldo}.* | Fila rechazada por vulneración de la regla de balance `RN-MAS-022`. |
| `MSG-MAS-EDI-001` | Error Fila | *La obra {itemplan} se encuentra en estado '{estado}'. Solo se admiten obras en PRE-LIQUIDADO o TERMINADO.* | Fila rechazada por incumplimiento de estado de liquidación (`RN-MAS-006`). |
| `MSG-MAS-EDI-002` | Error Fila | *El costo solicitado (S/ {costo}) es idéntico al costo original de la OC. No genera variación presupuestal.* | Fila rechazada por regla de edición `RN-MAS-006` (`flg_solicitud_edic = 0`). |
| `MSG-MAS-EDI-003` | Error Fila | *La obra {itemplan} ya posee una solicitud de OC previa en estado PENDIENTE.* | Fila rechazada por regla de unicidad `RN-MAS-010`. |
| `MSG-MAS-EDI-004` | Error Fila | *La obra {itemplan} no cuenta con una Orden de Compra previa aprobada en el sistema.* | Fila rechazada por ausencia de OC base sobre la cual emitir adenda. |

---

## 7. Escenarios de Aceptación BDD (Cucumber / Gherkin)

### Escenario 1: Carga y diagnóstico exitoso con adenda aprobada por incremento con saldo PEP suficiente (Camino Feliz)
```gherkin
Característica: Carga masiva de solicitudes de edición de OC CAPEX (Adendas)
  Como Gestor Móvil de Telefónica
  Quiero cargar un archivo Excel con solicitudes de edición de OC
  Para registrar adendas presupuestales sobre obras culminadas

  Escenario: Carga de adenda de incremento presupuestal con saldo PEP suficiente
    Dado que el usuario autenticado tiene el rol "Gestor Móvil Telefónica"
    Y la obra "24-0010020031" se encuentra en estado "PRE-LIQUIDADO"
    Y la obra tiene una Orden de Compra base aprobada por un costo original de S/ 10,000.00
    Y el Elemento PEP asociado "P/00123.01" tiene un saldo disponible en SAP de S/ 5,000.00
    Y no existen solicitudes previas en estado PENDIENTE para dicha obra
    Cuando el usuario carga el archivo "Adendas_Lote_Noviembre.xlsx" conteniendo:
      | Itemplan      | Costo Solicitud |
      | 24-0010020031 | 12500.00        |
    Y presiona el botón "Validar Archivo"
    Entonces el sistema muestra la fila en la grilla con diagnóstico "APTO"
    Y calcula una variación Delta de S/ +2,500.00
    Y muestra el saldo disponible PEP restante proyectado en S/ 2,500.00
    Y el botón "Confirmar y Procesar Solicitudes" se encuentra habilitado
```

### Escenario 2: Rechazo de fila por saldo PEP insuficiente ante incremento de costo (Vulneración RN-MAS-022)
```gherkin
  Escenario: Rechazo de adenda por superación del saldo disponible del Elemento PEP
    Dado que la obra "24-0010020032" se encuentra en estado "TERMINADO"
    Y la obra tiene una Orden de Compra base aprobada por un costo de S/ 8,000.00
    Y el Elemento PEP asociado "P/00123.02" tiene un saldo disponible en SAP de S/ 1,000.00
    Cuando el usuario procesa un archivo donde la obra solicita un nuevo costo de S/ 11,000.00
    Entonces el sistema detecta que la variación Delta es de S/ +3,000.00
    Y constata que la variación supera el saldo disponible de S/ 1,000.00
    Y marca la fila en la grilla con diagnóstico "NO APTO"
    Y muestra el mensaje de error "MSG-MAS-PEP-004: Saldo insuficiente en Elemento PEP P/00123.02"
    Y excluye el registro del total apto para confirmación
```

### Escenario 3: Rechazo de fila por costo idéntico al original (Vulneración RN-MAS-006)
```gherkin
  Escenario: Rechazo de solicitud de edición cuando el costo no presenta variación
    Dado que la obra "24-0010020033" se encuentra en estado "PRE-LIQUIDADO"
    Y tiene una Orden de Compra vigente por S/ 15,000.00
    Cuando el usuario incluye en el archivo Excel la fila:
      | Itemplan      | Costo Solicitud |
      | 24-0010020033 | 15000.00        |
    Y solicita la validación del archivo
    Entonces el sistema identifica que el costo solicitado es idéntico al costo base
    Y marca la fila como "NO APTO"
    Y muestra el motivo "MSG-MAS-EDI-002: El costo solicitado es idéntico al costo original de la OC"
```

### Escenario 4: Rechazo por estado operativo inválido de la obra (Vulneración RN-MAS-006)
```gherkin
  Escenario: Rechazo de obra en ejecución que no ha alcanzado la fase de liquidación
    Dado que la obra "24-0010020034" se encuentra en estado "EN OBRA"
    Cuando el usuario intenta cargar una adenda de edición para dicha obra
    Entonces el sistema marca la fila como "NO APTO"
    Y muestra el detalle "MSG-MAS-EDI-001: La obra se encuentra en estado 'EN OBRA'. Solo se admiten obras en PRE-LIQUIDADO o TERMINADO"
```

### Escenario 5: Procesamiento parcial de lote mixto con omisión de registros no aptos
```gherkin
  Escenario: Confirmación de lote mixto omitiendo filas con inconsistencias
    Dado que un archivo de 50 registros contiene 45 registros en estado "APTO" y 5 registros en estado "NO APTO"
    Cuando el usuario presiona "Confirmar y Procesar Solicitudes"
    Y marca la casilla de consentimiento de omisión de los 5 registros erróneos
    Y confirma el diálogo modal
    Entonces el sistema genera exactamente 45 solicitudes de edición de OC en estado PENDIENTE
    Y emite la notificación "MSG-MAS-ADM-006: Se generaron exitosamente 45 solicitudes de edición de OC CAPEX"
    Y permite descargar el reporte de auditoría con el resumen de procesados y descartados
```

---

## 8. Matriz de Trazabilidad de Requerimientos (RTM)

| ID Caso de Prueba | Escenario de Negocio | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-056-01** | Descarga de plantilla oficial Excel | Estándar UI | Archivo `.xlsx` de 2 columnas descargado con tipos numéricos correctos | Menor |
| **TC-MAS-056-02** | Validación estructural de archivo corrupto o inválido | RN-GLO-002 | Bloqueo inmediato con `MSG-MAS-ADM-002` o `003` sin consultar BD | Media |
| **TC-MAS-056-03** | Adenda con incremento y saldo PEP disponible | RN-MAS-006, RN-MAS-022 | Diagnóstico `APTO`, cálculo de $\Delta$ y balance de saldo | Crítica |
| **TC-MAS-056-04** | Adenda con incremento y saldo PEP insuficiente | RN-MAS-022 | Diagnóstico `NO APTO`, mensaje `MSG-MAS-PEP-004` | Crítica |
| **TC-MAS-056-05** | Adenda con disminución de costo ($\Delta < 0$) | RN-MAS-006, RN-MAS-022 | Diagnóstico `APTO` sin restricción de saldo PEP positivo | Alta |
| **TC-MAS-056-06** | Adenda con costo idéntico ($\Delta = 0$) | RN-MAS-006 | Diagnóstico `NO APTO`, mensaje `MSG-MAS-EDI-002` | Alta |
| **TC-MAS-056-07** | Obra en estado no liquidable (ej. `EN OBRA`, `REGISTRADO`) | RN-MAS-006 | Diagnóstico `NO APTO`, mensaje `MSG-MAS-EDI-001` | Crítica |
| **TC-MAS-056-08** | Obra con solicitud previa en estado `PENDIENTE` | RN-MAS-010 | Diagnóstico `NO APTO`, mensaje `MSG-MAS-EDI-003` | Crítica |
| **TC-MAS-056-09** | Obra inexistente o sin OC previa registrada | Integridad | Diagnóstico `NO APTO`, mensaje `MSG-MAS-EDI-004` | Alta |
| **TC-MAS-056-10** | Confirmación y persistencia batch atómica | RN-MAS-024, RN-GLO-001 | Generación de registros `tipo_solicitud = 2` y auditoría completa | Crítica |

---

## 9. Consideraciones Operativas y Supuestos de Negocio

### 9.1. Supuestos de Operación
1. **Sincronización de Saldo PEP en SAP:** El saldo disponible consultado durante la validación corresponde al valor reflejado en la tabla de balance presupuestal de SAP. Si entre el momento de la prevalidación y la confirmación final otra transacción consume el saldo, el robot de atención SAP rechazará la solicitud en segunda instancia.
2. **Volumetría Máxima por Lote:** El límite máximo de filas por archivo Excel es de 1,000 registros para garantizar tiempos de respuesta inferiores a 3 segundos en el diagnóstico visual.
3. **Manejo de Variaciones Negativas ($\Delta \le 0$):** Cuando una adenda disminuye el monto de la OC (desistimiento de partidas o reducción de alcance), el sistema no exige saldo PEP disponible, ya que la operación liberará fondos en lugar de comprometerlos.

### 9.2. Dependencias con Otros Procesos
- **Predecesoras:**
  - `HU-MAS-053`: Consola Hub y Menú Dinámico de Solicitudes Masivas de OC CAPEX (provee acceso y enrutamiento a esta sub-consola).
  - `HU-MAS-054`: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX.
- **Sucesoras:**
  - `HU-MAS-038`: Bandeja de Validación y Aprobación de Solicitudes de Edición de OC CAPEX (donde la jefatura aprueba formalmente las solicitudes generadas en estado `PENDIENTE`).
  - `HU-MAS-029`: Integración y Atención Masiva vía Robot RPA SAP para Creación y Edición de OC.

---

## 10. Glosario Funcional Específico

- **Adenda de Orden de Compra:** Documento o registro formal de modificación sobre una Orden de Compra previamente emitida ante SAP, que altera el costo total pactado debido a variaciones en la ejecución de la obra.
- **Costo Solicitud:** Nuevo valor económico propuesto para la Orden de Compra en moneda Soles (PEN), que sustituirá al costo original una vez aprobada la adenda.
- **Delta de Variación ($\Delta$):** Diferencia algebraica resultante de restar el costo original de la OC al nuevo costo propuesto ($\Delta = \text{Costo Solicitud} - \text{Costo Original}$).
- **Elemento PEP (Plan de Estructura de Proyecto):** Código alfanumérico jerárquico en SAP utilizado para la imputación contable de gastos de capital (CAPEX) y control presupuestario de las obras móviles.
- **Saldo Disponible PEP:** Importe presupuestario libre en SAP contra el cual se pueden comprometer nuevas obligaciones de pago o incrementos de costo de obra.
- **Pre-Liquidado:** Estado operativo de una obra de despliegue donde los trabajos de campo han culminado y se inicia el balance formal de materiales, mano de obra y partidas ejecutadas.
- **Terminado:** Estado operativo que certifica el cierre físico y técnico de la obra, facultada para la emisión de adendas de regularización final.

