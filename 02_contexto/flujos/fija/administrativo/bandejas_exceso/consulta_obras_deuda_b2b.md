---
domain: fija
subdomain: administrativo
route: https://development.plandeobras.com/banPrepMo
permission_db_id: 276
fg_modulo: 5
parent_flow: FL-FIJ-PADRE-270
controllers:
  - application/controllers/cf_liquidacion_mo/C_bandeja_presupuestal_mo.php
views:
  - application/views/vf_liquidacion_mo/v_bandeja_presupuestal_mo.php
participants:
  - sub_gestor
  - sub_eecc
  - sub_quiebres
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
---

# Flujo Oficial de Bandeja Presupuestal de Mano de Obra (`banPrepMo`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANPREPMO`  
> **Flujo Padre:** `FL-FIJ-PADRE-270` (`Bandejas de Exceso`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Administrativo y Liquidación de Mano de Obra)  
> **Permiso BD:** `276` | **Módulo:** `5` (`ID_MODULO_ADMINISTRATIVO`) | **Visibilidad:** Visible en Menú (`visible_fg: 1`)  
> **Fondo / Invocaciones Reales:** 28 ejecuciones registradas (Gestores de Presupuesto, Jefaturas de Liquidación y Supervisores EECC)

---

## 📋 1. Propósito y Alcance del Proceso de Negocio

La **Bandeja Presupuestal de Mano de Obra** constituye la consola especializada para la auditoría, evaluación contable y dictamen de solicitudes de exceso presupuestal asociadas a Peticiones de Trabajo (PO / PTR) de Mano de Obra (MO) en proyectos de Red Fija.

Este módulo permite a los Gestores de Presupuesto, Jefaturas de Liquidación y Auditores de Contratas:
1. **Filtro y Rastreo de Solicitudes de Exceso:** Consultar solicitudes por clave única de Itemplan, Código de Solicitud o Estado de Evaluación (`PENDIENTE`, `APROBADO`, `RECHAZADO`).
2. **Auditoría Detallada de Partidas y Baremos:** Inspeccionar el desglose atómico de partidas de mano de obra en el modal de detalle, comparando la cantidad y costo actual contratado frente a la cantidad final y costo nuevo solicitado por la EECC.
3. **Dictamen de Aprobación o Rechazo Presupuestal:** Registrar la resolución formal de la solicitud, convalidando el nuevo techo financiero de la PO de Mano de Obra en la Base de Datos transaccional y bitácora de auditoría inmutable.
4. **Liberación de Expediente para Certificación:** Autorizar la actualización del costo final de la obra para habilitar su pase a la fase de liquidación contable y pago a la Empresa Colaboradora.

---

## 🔀 2. Diagrama de Flujo de Negocio (Mermaid Flowchart)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor accede a Consola Bandeja Presupuestal MO"]) --> IngresarFiltros["Ingresar Código de Solicitud, Itemplan o Filtrar por Estado"]
    
    IngresarFiltros --> ConsultarBandeja["Cargar Grilla con Solicitudes de Exceso de Mano de Obra"]
    ConsultarBandeja --> SeleccionarSolicitud{"¿Gestor selecciona Solicitud de Exceso?"}
    
    SeleccionarSolicitud -- "Ver Detalle" --> AbrirModalDetalle["Cargar Consola de Detalle de Solicitud y Comparativo de Partidas"]
    AbrirModalDetalle --> AuditarPartidas["Auditar Baremos, Costo Actual y Nuevo Costo Solicitado de Mano de Obra"]
    
    AuditarPartidas --> EvaluarSolicitud{"¿Dictamen del Gestor sobre Solicitud de Exceso?"}
    
    EvaluarSolicitud -- "Rechazar" --> ExigirComentarioRechazo["Exigir Comentario Obligatorio de Sustento de Rechazo"]
    ExigirComentarioRechazo --> ConfirmarRechazo["Registrar Estado RECHAZADO y notificar a EECC"]
    
    EvaluarSolicitud -- "Aprobar" --> ExigirComentarioAprobacion["Exigir Comentario Obligatorio de Sustento de Aprobación"]
    ExigirComentarioAprobacion --> ActualizarCostoPO["Actualizar Costo Final de PO MO y registrar Estado APROBADO"]
    
    ConfirmarRechazo --> ActualizarGrilla["Actualizar Estado en Grilla Principal"]
    ActualizarCostoPO --> ActualizarGrilla
    ActualizarGrilla --> Fin(["🔴 Fin: Dictamen Presupuestal Registrado Exitósamente"])
```

---

## 🔄 3. Diagrama de Secuencia E2E y Matriz de Componentes UI

### 3.1 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Presupuesto
    participant Consola as Consola Bandeja Presupuestal MO
    participant Servidor as Servidor de Aplicación
    participant BD as Base de Datos PlanObra

    Gestor ->> Consola: Ingresa a /banPrepMo y define criterios de filtro
    Consola ->> Servidor: Transmitir parámetros (itemplan, codSolicitud, estado)
    Servidor ->> BD: Consultar solicitudes de exceso de mano de obra
    BD -->> Servidor: Retornar lista de solicitudes con costos y EECC
    Servidor -->> Consola: Cargar tabla de datos con solicitudes
    
    Gestor ->> Consola: Selecciona ver detalle de solicitud (#openModalDetSol)
    Consola ->> Servidor: Solicitar desglose de partidas (codigo_po, codigo_solicitud)
    Servidor ->> BD: Consultar partidas, baremos y cantidades solicitadas
    BD -->> Servidor: Retornar matriz comparativa de costo actual vs costo final
    Servidor -->> Consola: Cargar modal con tabla comparativa y área de comentario
    
    Gestor ->> Consola: Ingresa comentario y presiona APROBAR o RECHAZAR
    Consola ->> Servidor: Enviar solicitud de dictamen (flgValida, comentario)
    Servidor ->> BD: Actualizar estado de solicitud y techo financiero de PO MO
    BD -->> Servidor: Confirmación de actualización
    Servidor -->> Consola: Desplegar notificación de éxito y refrescar grilla
```

### 3.2 Matriz de Componentes UI / Vistas Internas

| ID del Elemento HTML / Componente | Etiqueta / Nombre Funcional | Tipo de Componente | Descripción Funcional de Negocio |
|:---|:---|:---|:---|
| `#txtCodSoli` | **Código de Solicitud** | Campo de Texto | Criterio de búsqueda por identificador numérico de solicitud de exceso. |
| `#txtItemplan` | **Código de Itemplan** | Campo de Texto | Criterio de búsqueda por clave única de obra de Red Fija. |
| `#cmbSituacion` | **Estado / Situación de Solicitud** | Desplegable (Dropdown) | Filtro por estado de evaluación (`0=PENDIENTE`, `1=APROBADO`, `2=RECHAZADO`). |
| `#contTabla` | **Grilla de Solicitudes Presupuestales** | Tabla de Datos | Lista las solicitudes de exceso con proyecto, EECC, costo actual y costo final. |
| `#modDetalleSolicitud` | **Modal Detalle de Solicitud** | Ventana Modal | Despliega la auditoría atómica comparativa de partidas de mano de obra. |
| `#tbDetalleSolicitud` | **Tabla Comparativa de Partidas MO** | Tabla de Datos Interna | Detalla código de partida, descripción, baremo, cantidad actual y cantidad nueva. |
| `#txtComentario` | **Comentario del Gestor** | Área de Texto (Obligatorio) | Campo para registrar la justificación técnica del dictamen presupuestal. |
| `#btnValidarSolicitud` | **Confirmar Dictamen Presupuestal** | Botón de Acción Principal | Procesa la aprobación o rechazo del exceso de mano de obra en la obra. |

---

## ⚙️ 4. Reglas de Negocio, Excepciones y Mensajes del Sistema

### 4.1 Reglas de Negocio Aplicables

| Código RN | Nombre de Regla de Negocio | Condición / Criterio de Activación | Acción / Efecto en el Proceso |
|:---|:---|:---|:---|
| **`RN-FIJ-276-01`** | **Permiso de Auditoría Presupuestal** | Acceso a la consola por usuario con perfil autorizado. | Verificar el permiso DB `276` en el módulo administrativo previo al despliegue. |
| **`RN-FIJ-276-02`** | **Obligatoriedad de Comentario de Sustento** | Intento de aprobar o rechazar una solicitud sin ingresar texto de comentario. | Impedir el procesamiento y exigir la justificación formal del dictamen. |
| **`RN-FIJ-276-03`** | **Reajuste Inmutable de Techo Presupuestal** | Confirmación de dictamen en estado `APROBADO`. | Actualizar el costo total autorizado de la PO MO y registrar la traza del gestor. |

### 4.2 Catálogo de Mensajes del Sistema

| Código Mensaje | Texto del Mensaje | Tipo | Criterio de Desencadenamiento |
|:---|:---|:---|:---|
| **`MSG-276-01`** | `Su sesión expiro, por favor vuelva a ingresar al sistema.` | Error | Pérdida de datos de sesión de usuario durante la validación. |
| **`MSG-276-02`** | `Debe ingresar un comentario para registrar el dictamen.` | Advertencia | Intento de procesar la solicitud con el campo de comentario vacío. |
| **`MSG-276-03`** | `Solicitud presupuestal evaluada exitosamente.` | Éxito | Confirmación correcta de aprobación o rechazo en base de datos. |

---

## 📊 5. Transición de Estados y Trazabilidad de Negocio

| Estado Inicial | Evento / Operación del Gestor | Estado Final | Rol Responsable | Sistema Impactado |
|:---|:---|:---|:---|:---|
| `PENDIENTE` | Dictamen de Aprobación con comentario | `APROBADO` | Gestor de Presupuesto | Base de Datos PlanObra |
| `PENDIENTE` | Dictamen de Rechazo con comentario | `RECHAZADO` | Gestor de Presupuesto | Base de Datos PlanObra |
