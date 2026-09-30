---
flow_id: "FLUJO-HUB-001"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Dashboard"
title: "Control De Tramas"
route: "getControlTramas"
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-GLO-001
participants:
  - "Analista de Control de Calidad / Integraciones"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-074"
---

# Especificación de Flujo de Proceso: Control De Tramas

## 1. Objetivo y Alcance

### 1.1 Objetivo
Monitoreo operacional, auditoría de eficiencia de bots RPA/SAP y reenvío asíncrono de tramas de integración fallidas hacia los sistemas SIROPE, SMART y SAP desde la consola `getControlTramas`.

### 1.2 Alcance y Consolas de Control
Aplica a los procesos de auditoría y remediación de tramas en la vista `v_control_tramas.php` y controlador `C_control_tramas.php`, estructurado en 5 consolas especializadas:
1. **Consola Trama SIROPE (`#tbDetalleSiropeDet`)**: Auditoría de envíos OT SIROPE y reenvío manual con validación de Fecha Prevista FO y Fecha Inicio.
2. **Consola Bot RPA/SAP (`#tbDetalleSirope`)**: Indicadores de efectividad y volumen de tramas procesadas por los bots de SAP/Materiales.
3. **Consola Bot Cotización (`#tbDetalleSirope`)**: Control de tramas automáticas de cotización de proyectos.
4. **Consola Bot VR (`#tbDetalleSirope`)**: Control de tramas de Vistas Rápidas de valorización.
5. **Consola Bitácora Log CTO (`#tbLogCTO`)**: Auditoría de archivos transmitidos y horarios de ejecución.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Analista de Control de Calidad / Integraciones** | Responsable (R) / Aprobador (A) | Monitorea la eficiencia de tramas, gestiona excepciones y ejecuta el reenvío manual de OTs SIROPE. |
| **Supervisor de Obra / Coordinador** | Consultado (C) | Consulta los motivos de quiebre de tramas y verifica fechas previstas de atención FO. |
| **Sistema PlanObra HubLean** | Informado (I) | Valida precondiciones de trama, despacha WebServices y actualiza los indicadores de eficiencia. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo de Control de Tramas
```mermaid
flowchart TD
    A["🟢 Inicio: Consola de Control de Tramas"] --> B["Carga Inicial de Bandeja de Tramas (Consola)"]
    B --> C{"¿Acción de Gestión sobre Trama SMART/SIROPE?"}
    C -- "Filtrar por Fecha / Proyecto / Estado" --> D1["Ejecutar Búsqueda Dinámica de Tramas en Consola"]
    C -- "Procesar / Validar Trama" --> D2["Desplegar Detalle de Trama y Validar Estructura XML/Respuesta Backend"]
    C -- "Reprocesar Trama Fallida" --> D3["Invocación de Reprocesamiento Asíncrono de Trama"]
    C -- "Exportar Reporte Excel" --> D4["Exportar Matriz Consolidada Excel de Estado de Tramas"]
    
    D1 --> E1["Actualizar Grilla Consola con Filtros Aplicados"]
    D2 --> E2{"¿Trama Válida para Integración?"}
    E2 -- "No" --> F1["🔴 Registrar Marca de Inconsistencia en Trama y Notificar"]
    E2 -- "Sí" --> F2["Inyectar Trama a Sistema Destino (SMART / SIROPE / SAP)"]
    D3 --> F2
    D4 --> G["Descargar Consolidado Excel de Tramas"]
    F2 --> H["🟢 Fin: Estado de Trama Actualizado a PROCESADO"]
```

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#tbDetalleSiropeDet` | Tabla DataGrid | Grilla Detalle SIROPE | Presenta el listado de OTs enviadas a SIROPE y permite el reenvío manual. |
| `#tbDetalleSirope` | Tabla DataGrid | Grilla Eficiencia RPA/SAP | Muestra volumen de tramas procesadas, tasa de éxito y porcentaje de eficiencia. |
| `#tbLogCTO` | Tabla DataGrid | Grilla Bitácora Log CTO | Muestra la auditoría de archivos de texto transmitidos por horario. |
| `#modal_detalle_sirope` | Formulario Modal | Detalle Trama SIROPE | Modal emergente para previsualizar respuesta XML/Respuesta Backend de SIROPE. |
| `#btnReenviarSirope` | Botón Acción | Reenviar Trama | Desencadena el reenvío asíncrono de trama a SIROPE. |

### 3.2 Campos y Datos de Negocio (Grillas Físicas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `ITEMPLAN` | Itemplan | Alfanumérico (13) | Código único de la obra o proyecto de infraestructura. |
| `CODIGO OT` | Código OT | Alfanumérico | Orden de Trabajo generada en el sistema SIROPE. |
| `FECHA ENVIO` | Fecha Envío | Timestamp | Marca de tiempo exacta del despacho de la trama hacia el WS. |
| `MENSAJE` | Respuesta WS / Mensaje | Texto | Texto descriptivo devuelto por SIROPE o el bot RPA/SAP. |
| `EFICIENCIA` | Eficiencia (%) | Porcentaje | Métrica calculada: `(exitosos / total_enviados) * 100`. |

### 3.3 Estructura de Campos Exportados en Excel (`getExcelControlTramas`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `ITEMPLAN` | Código único de la obra | `t.itemplan` |
| `SUBPROYECTO` | Nombre del subproyecto | `sp.subProyectoDesc` |
| `ZONAL` | Zonal geográfica | `z.zonalDesc` |
| `EECC` | Empresa Colaboradora asignada | `e.empresa` |
| `CODIGO_OT` | Orden de Trabajo SIROPE | `t.codigo_ot` |
| `FECHA_ENVIO` | Marca de tiempo de despacho WS | `t.fecha_envio` |
| `ESTADO_TRAMA` | Estado de integración (EXITOSO / ERROR) | `t.flg_estado` |
| `MENSAJE_RESPUESTA` | Respuesta o motivo de rechazo devuelto | `t.mensaje_respuesta` |
| `EFICIENCIA_RPA` | Porcentaje de efectividad del Bot RPA | Calculado en controlador `C_control_tramas` |

### 3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-TRM-001` | Sesión del operador expirada al reenviar | Detener transacción y exigir re-autenticación | `"Su sesión ha finalizado, cargar la página."` |
| `ESC-TRM-002` | Itemplan sin Fecha Prevista de Atención FO | Cancelar envío SIROPE por falta de precondición | `"No cuenta con fecha prevista de Atencion FO."` |
| `ESC-TRM-003` | Itemplan sin Fecha Inicio configurada | Cancelar envío SIROPE por falta de fecha de inicio | `"El itemplan no cuenta con fechaInicio."` |
| `ESC-TRM-004` | Información de Itemplan no encontrada en BD | Bloquear despacho asíncrono | `"Hubo Problemas para obtener la Informacion del itemplan"` |

---

## 4. Auditoría y Trazabilidad

Todo evento de reenvío de trama o consulta de eficiencia queda registrado en la bitácora del sistema y en los logs del servidor (`log_message('error', 'REENVIO SIROPE...')`), permitiendo la trazabilidad completa del ciclo de vida de la integración.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-074`**: Consola de Control de Tramas SMART y SIROPE (Estado: Draft)
