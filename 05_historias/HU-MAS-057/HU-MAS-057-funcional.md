# Historia de Usuario HU-MAS-057: Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-057` |
| **Título** | Carga y Procesamiento Masivo de Solicitudes de Anulación de Posición OC CAPEX vía Archivo Excel |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX) |
| **Módulo Funcional** | Consola de Gestión Masiva de Solicitudes de OC CAPEX / Anulación Masiva de OC |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Administrativo - Certificación y Compras CAPEX) |
| **Actores Principales** | Gestor Móvil Telefónica, Gestor Integratel (Contratista), Gestor Presupuestal GETEC |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-SOL-MAS-CAPEX` (`02_contexto/flujos/mas_despliegue/administrativo/gestion_masiva_oc_capex.md`) |
| **Complejidad / Estimación** | Media / **8.00 Story Points** (24 horas ideales) |
| **Estado** | `Validado Funcional` |
| **Historial de Versiones** | 1.0.0 (Migración Cloud Nativa Spring Boot 3 / AWS Aurora PostgreSQL) |

### 1.1. Contexto de Negocio
Durante el ciclo de despliegue de infraestructura móvil, diversas circunstancias operativas —como denegatorias de permisos municipales o ambientales, inviabilidad técnica en sitio, desistimiento de arrendadores de predios o cambios estratégicos de cobertura— obligan a cancelar obras de inversión que ya contaban con una Orden de Compra formal emitida en SAP.

Cuando una obra se cancela sin haber iniciado trabajos o sin registrar avance físico susceptible de pago, la Orden de Compra previa no debe quedar abierta indefinidamente, ya que retiene un compromiso presupuestal en los grafos y elementos PEP de SAP. La presente historia de usuario estandariza y automatiza el trámite de baja mediante la subida de un archivo Excel diligenciado, permitiendo a los gestores auditar en previsualización la viabilidad de la anulación, certificar que no haya avance liquidado, verificar que el motivo administrativo cuente con el debido sustento (mínimo 10 caracteres) y cuantificar en tiempo real el monto presupuestal exacto que será descomprometido y retornado a la bolsa financiera del proyecto.

---

## 2. Descripción de la Historia de Usuario

### 2.1. Formato Estándar Ágil
```text
COMO:    Gestor Móvil de Telefónica o Gestor Contratista Integratel con permisos de administración de compras CAPEX,
QUIERO:  Cargar un archivo Excel con el listado de Itemplans y sus respectivos motivos justificados de anulación,
PARA:    Auditar en previsualización la viabilidad de la baja, confirmar que las obras no estén certificadas, cuantificar el presupuesto que se liberará en el elemento PEP de SAP, y encolar masivamente las solicitudes de anulación de OC en estado PENDIENTE.
```

### 2.2. Criterios Generales de Éxito
- **Descarga de Plantilla Estandarizada:** El gestor cuenta con un acceso rápido para descargar la plantilla oficial `plantilla_anulacion_oc_capex.xlsx` con dos columnas: `Itemplan` y `Motivo de Anulación`.
- **Prevalidación en Dos Fases:**
  1. *Fase Estructural:* Control de formato `.xlsx`, peso máximo (hasta 10 MB) y encabezados inalterados.
  2. *Fase de Diagnóstico de Negocio:* Verificación registro por registro en memoria, clasificando cada fila en `APTO` o `NO APTO` sin modificar la base de datos de manera prematura.
- **Auditoría de Motivo Obligatorio:** Se exige que cada fila incluya una justificación administrativa explícita de al menos 10 caracteres de longitud.
- **Protección contra Obras Certificadas:** Bloqueo de solicitudes de anulación sobre obras que ya completaron su ciclo formal de certificación (`RN-GLO-001`).
- **Control de Solicitudes Previas:** Bloqueo de obras que ya registren una solicitud previa en trámite (`RN-MAS-010`).
- **Métricas de Liberación Financiera:** Despliegue de un indicador consolidado que suma el valor económico de todas las órdenes de compra aptas para anulación, proyectando los fondos que se liberarán en SAP.
- **Confirmación y Encolamiento Batch:** Persistencia de solicitudes de baja en estado `PENDIENTE` para su atención por el robot RPA SAP o analistas GETEC.

---

## 3. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Descripción y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-GLO-001** | Secuencia Obligatoria de Estados del Itemplan | Se prohíbe generar solicitudes de anulación directa para obras que se encuentren en estado operativo `CERTIFICADO` o que no dispongan de una Orden de Compra previa activa y aprobada en el sistema. |
| **RN-GLO-002** | Validación de Insumos y Sanitización de Archivos | La plataforma restringe la subida exclusivamente a archivos con formato Microsoft Excel (`.xlsx`), tamaño máximo de 10 MB y sanitización de celdas contra caracteres de inyección. |
| **RN-MAS-010** | Unicidad de Solicitudes Pendientes por Obra | No se permite registrar una solicitud de anulación si el Itemplan ya registra cualquier otra solicitud de OC previa (creación, edición, anulación o certificación) en estado `PENDIENTE` de resolución. |
| **RN-MAS-024** | Tipificación de Solicitud de Anulación Masiva | Toda anulación aprobada en lote se persiste en la bandeja de solicitudes con tipo de solicitud correspondiente a Anulación (`tipo_solicitud = 4`) y estado inicial `PENDIENTE`, registrando el usuario solicitante, fecha y motivo para auditoría. |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Anulación Masiva"]) --> DescargarPlantilla["Descargar Plantilla Oficial Excel (.xlsx)<br>Columnas: Itemplan | Motivo de Anulación"]
    DescargarPlantilla --> AdjuntarArchivo["Gestor adjunta archivo diligenciado"]
    AdjuntarArchivo --> ClicValidar["Clic en 'Validar Archivo'"]

    ClicValidar --> ValidaEstructura{"¿Archivo .xlsx legible<br>y cabeceras correctas?"}
    ValidaEstructura -- No --> MuestraErrorEstructura["Mostrar MSG-MAS-GMC-005 (Formato no conforme)"]
    MuestraErrorEstructura --> AdjuntarArchivo

    ValidaEstructura -- Sí --> DiagnosticaFilas["Motor de Diagnóstico analiza filas en memoria"]

    subgraph Diagnostico ["Evaluación Fila por Fila (RN-GLO-001, RN-MAS-010, Motivo)"]
        ValidaMotivo{"¿Motivo diligenciado<br>y >= 10 caracteres?"} -- No --> RechazaMotivo["NO APTO: Motivo obligatorio o insuficiente<br>(MSG-MAS-ERR-057)"]
        ValidaMotivo -- Sí --> ValidaOC{"¿Itemplan tiene OC previa aprobada?"}
        ValidaOC -- No --> RechazaSinOC["NO APTO: Obra sin OC activa para anular<br>(MSG-MAS-ERR-059)"]
        ValidaOC -- Sí --> ValidaCertificado{"¿Estado de obra es CERTIFICADO?"}
        ValidaCertificado -- Sí --> RechazaCert["NO APTO: Obra ya certificada (RN-GLO-001)<br>(MSG-MAS-ERR-058)"]
        ValidaCertificado -- No --> ValidaPendiente{"¿Tiene solicitud previa en PENDIENTE?"}
        ValidaPendiente -- Sí --> RechazaPend["NO APTO: Solicitud previa en trámite (RN-MAS-010)<br>(MSG-MAS-ERR-060)"]
        ValidaPendiente -- No --> MarcaApto["🟢 APTO: Computar Monto Liberable en PEP"]
    end

    DiagnosticaFilas --> MuestraGrilla["Presentar Grilla de Previsualización y Métricas:<br>- Total Obras Aptas vs Rechazadas<br>- Total Monto a Liberar en Soles (S/)"]
    
    MuestraGrilla --> DecisionGestor{"¿Existen obras APTAS<br>y el gestor confirma?"}
    DecisionGestor -- Cancelar / Descartar --> FinCancelado(["🔴 Operación Descartada sin cambios"])
    DecisionGestor -- Confirmar Anulaciones --> ModalConfirmacion["Desplegar Modal MSG-MAS-CNF-057 con Resumen Financiero"]
    ModalConfirmacion --> Persistencia["Generar Solicitudes de Anulación (tipo_solicitud=4, estado=PENDIENTE)"]
    Persistencia --> NotificaExito["Mostrar Toast de Éxito MSG-MAS-SUC-057"]
    NotificaExito --> FinExito(["🟢 Fin: Solicitudes encoladas para baja en SAP"])
```

---

## 5. Especificación de la Interfaz de Usuario (UI/UX Funcional)

### 5.1. Estructura y Navegación
- **Ruta de Acceso:** `Gestión Administrativa` $\rightarrow$ `Gestión Masiva de Solicitudes OC CAPEX` $\rightarrow$ `Anulación Masiva de OC`.
- **Ruta del Frontend:** `/solicitudes-oc-capex/anulacion-masiva`.

### 5.2. Componentes de la Pantalla

#### A. Barra Superior y Acciones Principales
- **Título de la Vista:** *"Carga y Procesamiento Masivo de Solicitudes de Anulación de OC CAPEX"*.
- **Subtítulo:** *"Permite desestimar órdenes de compra vigentes sobre proyectos móviles cancelados o desestimados, liberando saldo en el grafo PEP de SAP"*.
- **Botón `btnDescargarPlantillaAnulacion`:**
  - Acción: Descarga el archivo de ejemplo `plantilla_anulacion_oc_capex.xlsx`.
  - Columnas:
    - Fila 1: `Itemplan` | `Motivo de Anulación`
    - Fila 2 (Ejemplo): `24-0010020031` | `Cancelación de sitio por inviabilidad municipal de licencias`
    - Fila 3 (Ejemplo): `24-0010020032` | `Replanteo técnico de red con cobertura absorbida por sitio adyacente`

#### B. Área de Carga de Archivos (Dropzone)
- **Control `fupPlantillaAnulacionOc`:**
  - Permite arrastrar y soltar el archivo o seleccionarlo mediante explorador local.
  - Valida extensión `.xlsx` y peso máximo de 10 MB.
  - Muestra etiqueta del archivo cargado y botón para removerlo.
- **Botón `btnProcesarArchivoAnulacion`:**
  - Envía el archivo para la validación y diagnóstico en memoria.
  - Despliega indicador visual de progreso (`spnProcesandoLoteAnulacion`).

#### C. Panel de Resumen Consolidado (Métricas en Tiempo Real)
Se visualiza inmediatamente tras procesar el diagnóstico:
- **Tarjeta 1 (Total Obras Procesadas):** Cantidad de filas analizadas del Excel.
- **Tarjeta 2 (Obras Aptas para Anulación):** Cantidad de obras viables (resaltado en verde).
- **Tarjeta 3 (Obras con Inconsistencias):** Cantidad de obras rechazadas (resaltado en rojo).
- **Tarjeta 4 (Presupuesto Total a Liberar S/):** Sumatoria de los montos de las órdenes de compra que serán descomprometidas en SAP ($\sum \text{Monto OC Vigente}$).

#### D. Grilla de Diagnóstico y Previsualización (`tblPrevisualizacionAnulacionOc`)
Tabla interactiva con paginación local (10, 25, 50 registros por página), búsqueda rápida y filtros por diagnóstico (`Todos`, `Solo Aptos`, `Solo Rechazados`).

Columnas:
1. `# Fila`: Número de fila en el archivo Excel origen.
2. `Itemplan`: Código de obra en formato enlace de consulta.
3. `Proyecto`: Macroproyecto de inversión móvil.
4. `Subproyecto`: Subproyecto móvil específico.
5. `Orden Compra`: Número de la OC activa registrada en SAP.
6. `Monto OC (S/)`: Importe económico comprometido que será liberado.
7. `Motivo Anulación`: Texto explicativo ingresado en el Excel (con tooltip para lectura completa si excede el ancho de celda).
8. `Estado Plan`: Estado operativo del Itemplan (`EN OBRA`, `PRE-LIQUIDADO`, `TERMINADO`, etc.).
9. `Diagnóstico`: Explicación detallada del motivo de exclusión en caso de rechazo.
10. `Estado`: Badge visual:
    - `🟢 APTO`: Cumple todos los requisitos para baja.
    - `🔴 NO APTO`: Bloqueado por incumplimiento de regla.

#### E. Barra de Acciones Transaccionales
- **Botón `btnDescartarLoteAnulacion`:** Limpia el archivo y la grilla sin impacto en la base de datos.
- **Botón `btnConfirmarGeneracionAnulacion`:**
  - Habilitado únicamente si existe al menos un registro en estado `APTO`.
  - Despliega el diálogo modal `mdlConfirmacionAnulacion`:
    > *"¿Está seguro de generar las solicitudes de anulación de OC para las {X} obras válidas procesadas? Se liberará un monto presupuestal total de S/ {Y} en el balance PEP de SAP."*
  - Si existen registros no aptos, se informa: *"Los {Z} registros con inconsistencias serán omitidos del lote"*.
  - Tras la confirmación, se genera el toast `MSG-MAS-SUC-057`.

---

## 6. Catálogo de Mensajes Funcionales del Sistema

| Código de Mensaje | Tipo | Texto Oficial del Mensaje | Causa / Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-057` | Éxito | *Se generaron exitosamente {total} solicitudes de anulación de OC en estado PENDIENTE.* | Confirmación y persistencia batch exitosa de las bajas solicitadas. |
| `MSG-MAS-GMC-005` | Error | *El archivo cargado no cumple con el formato estructurado requerido.* | Encabezados de columnas alterados, archivo no legible o formato ajeno a `.xlsx`. |
| `MSG-MAS-ERR-057` | Error Fila | *El archivo contiene Itemplans no válidos o filas sin motivo de anulación justificado (mínimo 10 caracteres).* | Celda de motivo vacía o con texto de longitud menor a 10 caracteres. |
| `MSG-MAS-ERR-058` | Error Fila | *La obra {itemplan} se encuentra en estado CERTIFICADO y no admite anulación masiva directa.* | Fila rechazada por encontrarse la obra en estado final certificado (`RN-GLO-001`). |
| `MSG-MAS-ERR-059` | Error Fila | *La obra {itemplan} no registra una Orden de Compra vigente para anular.* | Fila rechazada por no contar con una OC previa aprobada sobre la cual tramitar la baja. |
| `MSG-MAS-ERR-060` | Error Fila | *La obra {itemplan} ya posee una solicitud de OC previa en estado PENDIENTE.* | Fila rechazada por existir una solicitud en trámite según `RN-MAS-010`. |
| `MSG-MAS-CNF-057` | Confirmación | *¿Está seguro de generar las solicitudes de anulación de OC para las {total_aptas} obras válidas procesadas? Se liberará un monto total de S/ {monto_liberar}.* | Diálogo modal que solicita el consentimiento del gestor antes de persistir. |

---

## 7. Escenarios de Aceptación BDD (Cucumber / Gherkin)

### Escenario 1: Carga y generación masiva exitosa de solicitudes de anulación (Camino Feliz)
```gherkin
Característica: Carga y procesamiento masivo de solicitudes de anulación de OC CAPEX
  Como Gestor Móvil de Telefónica
  Quiero cargar un archivo Excel con solicitudes de anulación de OC
  Para desestimar órdenes de obras canceladas y liberar saldo presupuestal en SAP

  Escenario: Carga y confirmación exitosa de lote con motivos válidos y obras con OC activa
    Dado que el gestor con rol "ROLE_GESTOR_MOVIL" y permisos de compras CAPEX está autenticado
    Y la obra "24-0010020031" se encuentra en estado "EN OBRA" con una OC activa de S/ 25,000.00
    Y la obra "24-0010020032" se encuentra en estado "PRE-LIQUIDADO" con una OC activa de S/ 18,500.00
    Y ninguna de las obras tiene solicitudes previas en estado "PENDIENTE"
    Cuando el usuario carga un archivo Excel diligenciado conteniendo:
      | Itemplan      | Motivo de Anulación                                              |
      | 24-0010020031 | Cancelación por denegatoria definitiva de licencia municipal     |
      | 24-0010020032 | Desestimación técnica por rediseño de cobertura con sitio vecino |
    Y presiona el botón "btnProcesarArchivoAnulacion"
    Entonces el sistema diagnostica las 2 filas con estado "APTO"
    Y calcula un monto total a liberar de S/ 43,500.00
    Cuando el usuario presiona "btnConfirmarGeneracionAnulacion" y acepta el modal "MSG-MAS-CNF-057"
    Entonces el sistema genera 2 solicitudes de anulación de OC en estado "PENDIENTE"
    Y muestra la notificación de éxito "MSG-MAS-SUC-057: Se generaron exitosamente 2 solicitudes de anulación"
```

### Escenario 2: Rechazo de fila por motivo de anulación vacío o insuficiente
```gherkin
  Escenario: Rechazo de fila por incumplimiento de longitud mínima del motivo
    Dado que una fila del archivo Excel contiene el Itemplan "24-0010020033"
    Y el campo "Motivo de Anulación" contiene el texto "Cancelado" de 9 caracteres
    Cuando el sistema procesa el diagnóstico del archivo
    Entonces clasifica la fila con badge "NO APTO"
    Y muestra el motivo de rechazo "MSG-MAS-ERR-057: Motivo de anulación obligatorio (mínimo 10 caracteres)"
    Y excluye la obra del conteo de obras aptas para anulación
```

### Escenario 3: Bloqueo de anulación para obra en estado CERTIFICADO (Vulneración RN-GLO-001)
```gherkin
  Escenario: Bloqueo de anulación sobre obra certificada
    Dado que la obra "24-0010020034" se encuentra en estado "CERTIFICADO"
    Cuando el usuario intenta procesar una solicitud de anulación para dicha obra
    Entonces el sistema identifica la violación de la regla "RN-GLO-001"
    Y marca la fila con badge "NO APTO"
    Y muestra el mensaje de error "MSG-MAS-ERR-058: La obra se encuentra en estado CERTIFICADO y no admite anulación masiva directa"
```

### Escenario 4: Bloqueo de anulación por ausencia de Orden de Compra previa vigente
```gherkin
  Escenario: Rechazo de obra sin orden de compra aprobada
    Dado que la obra "24-0010020035" no cuenta con una Orden de Compra emitida y aprobada
    Cuando el usuario envía el archivo conteniendo dicho Itemplan
    Entonces el sistema detecta la ausencia de contrato base
    Y marca la fila como "NO APTO"
    Y visualiza el mensaje "MSG-MAS-ERR-059: La obra no registra una Orden de Compra vigente para anular"
```

### Escenario 5: Descarte voluntario del lote previsualizado
```gherkin
  Escenario: Cancelación de la operación sin persistencia en base de datos
    Dado que el gestor procesó el archivo y visualiza la grilla con 10 obras aptas
    Cuando hace clic en el botón "btnDescartarLoteAnulacion"
    Entonces el sistema limpia el archivo adjunto y resetea la grilla de previsualización
    Y no se inserta ninguna solicitud en el sistema
```

---

## 8. Matriz de Trazabilidad de Requerimientos (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-057-01** | Descarga de plantilla oficial Excel | Usabilidad | Descarga de `.xlsx` con columnas `Itemplan` y `Motivo de Anulación` | Menor |
| **TC-MAS-057-02** | Validación estructural de archivo corrupto o inválido | RN-GLO-002 | Bloqueo con `MSG-MAS-GMC-005` sin impacto en base de datos | Media |
| **TC-MAS-057-03** | Fila con motivo menor a 10 caracteres | Calidad Datos | Diagnóstico `NO APTO` con mensaje `MSG-MAS-ERR-057` | Alta |
| **TC-MAS-057-04** | Obra en estado `CERTIFICADO` | RN-GLO-001 | Diagnóstico `NO APTO` con mensaje `MSG-MAS-ERR-058` | Crítica |
| **TC-MAS-057-05** | Obra sin Orden de Compra previa | Integridad | Diagnóstico `NO APTO` con mensaje `MSG-MAS-ERR-059` | Alta |
| **TC-MAS-057-06** | Obra con solicitud previa en `PENDIENTE` | RN-MAS-010 | Diagnóstico `NO APTO` con mensaje `MSG-MAS-ERR-060` | Crítica |
| **TC-MAS-057-07** | Obra válida con OC activa y motivo justificado | Camino Feliz | Diagnóstico `APTO` y acumulación de monto liberable | Crítica |
| **TC-MAS-057-08** | Descarte de lote previsualizado | UI/UX | Grilla reiniciada sin mutación en base de datos | Media |
| **TC-MAS-057-09** | Confirmación y persistencia batch | RN-MAS-024 | Inserción en `solicitud_orden_compra` con tipo 4 y estado `PENDIENTE` | Crítica |

---

## 9. Consideraciones Operativas y Supuestos de Negocio

### 9.1. Supuestos Operativos
1. **Atención Posterior por GETEC:** El registro de la solicitud masiva en estado `PENDIENTE` no ejecuta de inmediato la baja técnica en SAP; las solicitudes se transfieren a la bandeja de anulación para que el robot RPA SAP o un analista financiero ejecute la transacción correspondiente en SAP ECC/S4HANA.
2. **Descompromiso de Fondos en SAP:** La liberación efectiva del presupuesto en el elemento PEP de SAP ocurrirá una vez que la anulación sea atendida y confirmada por SAP.
3. **Volumen de Procesamiento:** El tamaño máximo sugerido por archivo es de 1,000 filas para garantizar que el diagnóstico en memoria responda en menos de 2.5 segundos.

### 9.2. Dependencias con Otras Historias
- **Predecesoras:**
  - `HU-MAS-053`: Consola Hub y Menú Dinámico de Solicitudes Masivas de OC CAPEX (punto de entrada a la funcionalidad).
  - `HU-MAS-054`: Selector y Despacho Operativo de Modalidades Batch de Compra CAPEX.
- **Sucesoras:**
  - `HU-MAS-037`: Bandeja de Validación y Atención de Solicitudes de Anulación de OC CAPEX.
  - `HU-MAS-030`: Integración con Robot RPA SAP para Procesamiento de Bajas y Anulaciones de OC.

---

## 10. Glosario Funcional Específico

- **Anulación de Posición de OC:** Transacción administrativa mediante la cual se desestima una Orden de Compra o una posición de pedido en SAP que no registró entrega de obra o facturación, extinguiendo el compromiso contractual.
- **Descompromiso Presupuestal:** Liberación contable de fondos previamente reservados en un elemento PEP de inversión, reintegrándolos al saldo disponible para asignación a otras obras.
- **Motivo de Anulación:** Sustento administrativo y técnico exigido al gestor (mínimo 10 caracteres) que justifica la baja del requerimiento contractual ante auditorías internas y control de gestión.
- **Estado Certificado:** Condición de cierre contractual y contable en la que una obra ha sido formalmente recibida y valorizada en SAP, impidiendo anulaciones directas de oficio.

