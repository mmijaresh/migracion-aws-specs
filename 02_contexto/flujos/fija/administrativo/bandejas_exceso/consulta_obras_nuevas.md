---
domain: fija
subdomain: administrativo
route: https://development.plandeobras.com/consBanje
permission_db_id: 275
fg_modulo: 5
parent_flow: FL-FIJ-PADRE-270
controllers:
  - application/controllers/cf_control_presupuestal/C_bandeja_presupuestal.php
views:
  - application/views/vf_control_presupuestal/v_bandeja_presupuestal.php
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

# Flujo Oficial de Bandeja de Excesos Presupuestales (`consBanje`)

> **Identificador del Flujo:** `FL-FIJ-RT-CONSBANJE`  
> **Flujo Padre:** `FL-FIJ-PADRE-270` (`Bandejas de Exceso`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Administrativo y Control Presupuestal)  
> **Permiso BD:** `275` | **Módulo:** `5` (`ID_MODULO_ADMINISTRATIVO`) | **Visibilidad:** Visible en Menú (`visible_fg: 1`)  
> **Fondo / Invocaciones Reales:** 874 ejecuciones registradas (Gestores de Presupuesto, Coordinadores de Control de Obras y Supervisores EECC)

---

## 📋 1. Propósito y Alcance del Proceso de Negocio

La **Bandeja de Excesos Presupuestales** constituye la consola central de auditoría y aprobación de solicitudes de exceso presupuestal de obras de Red Fija, cubriendo tanto solicitudes de Mano de Obra (MO) como de Materiales (MAT).

Este módulo permite a los Gestores de Presupuesto, Coordinadores de Control de Obras y Auditores Financieros:
1. **Búsqueda Multicriterio de Solicitudes:** Filtrar peticiones por clave única de Itemplan, Tipo de Área (`MO` / `MAT`) y Estado de Evaluación (`PENDIENTE`, `APROBADO`, `RECHAZADO`).
2. **Auditoría de Variación de Costos:** Analizar el costo inicial autorizado, el costo ejecutado actual, el exceso solicitado por la EECC y el costo final resultante.
3. **Descarga de Evidencias y Documentos de Sustento:** Acceder y descargar el expediente digital de sustento (`url_archivo`) adjuntado por la EECC o el gestor solicitante.
4. **Dictamen y Reajuste Presupuestal de Obra:** Validar la solicitud emitiendo el dictamen de Aprobación o Rechazo con comentario obligatorio, reajustando automáticamente el presupuesto oficial del Itemplan en la Base de Datos.

---

## 🔀 2. Diagrama de Flujo de Negocio (Mermaid Flowchart)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Gestor accede a Consola Bandeja de Excesos Presupuestales"]) --> IngresarFiltros["Ingresar Itemplan, Seleccionar Tipo de Área o Estado de Solicitud"]
    
    IngresarFiltros --> ConsultarBandeja["Cargar Grilla con Solicitudes de Exceso Presupuestal"]
    ConsultarBandeja --> EvaluarRegistro{"¿Gestor selecciona Solicitud de Exceso?"}
    
    EvaluarRegistro -- "Descargar Sustento" --> DescargarArchivo["Descargar Expediente Adjunto de Justificación Presupuestal"]
    EvaluarRegistro -- "Ver Detalle" --> AbrirModalDetalle["Cargar Consola de Detalle de Solicitud y Comparativo de Partidas"]
    
    AbrirModalDetalle --> AnalizarCostos["Auditar Costo Actual, Excedente Solicitado y Nuevo Costo Final"]
    DescargarArchivo --> AnalizarCostos
    
    AnalizarCostos --> DictaminarSolicitud{"¿Dictamen del Gestor sobre Solicitud de Exceso?"}
    
    DictaminarSolicitud -- "Rechazar" --> ExigirSustentoRechazo["Exigir Comentario Obligatorio de Sustento de Rechazo"]
    ExigirSustentoRechazo --> ConfirmarRechazo["Registrar Estado RECHAZADO y notificar a EECC"]
    
    DictaminarSolicitud -- "Aprobar" --> ExigirSustentoAprobacion["Exigir Comentario Obligatorio y Validar Techo Financiero"]
    ExigirSustentoAprobacion --> ActualizarCostoItemplan["Actualizar Costo Unitario de Materiales/Mano de Obra del Itemplan"]
    ActualizarCostoItemplan --> ConfirmarAprobacion["Registrar Estado APROBADO y notificar a Sistemas Financieros"]
    
    ConfirmarRechazo --> ActualizarGrilla["Actualizar Estado en Grilla Principal"]
    ConfirmarAprobacion --> ActualizarGrilla
    ActualizarGrilla --> Fin(["🔴 Fin: Dictamen Presupuestal Concluido Exitósamente"])
```

---

## 🔄 3. Diagrama de Secuencia E2E y Matriz de Componentes UI

### 3.1 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Presupuesto
    participant Consola as Consola Bandeja de Excesos
    participant Servidor as Servidor de Aplicación
    participant BD as Base de Datos PlanObra

    Gestor ->> Consola: Ingresa a /consBanje y define filtros (situacion, area, itemplan)
    Consola ->> Servidor: Transmitir parámetros de consulta
    Servidor ->> BD: Consultar solicitudes de exceso presupuestal MO/MAT
    BD -->> Servidor: Retornar lista de solicitudes con costos y archivos de soporte
    Servidor -->> Consola: Cargar tabla de datos con solicitudes
    
    Gestor ->> Consola: Selecciona ver detalle de solicitud (#openMdlDetalleExceso)
    Consola ->> Servidor: Solicitar detalle de exceso (id_solicitud, origen)
    Servidor ->> BD: Consultar partidas y sustentos adjuntos
    BD -->> Servidor: Retornar desglose de partidas y montos
    Servidor -->> Consola: Cargar modal de auditoría (#modDetalleSolicitud)
    
    Gestor ->> Consola: Ingresa comentario y presiona APROBAR o RECHAZAR
    Consola ->> Servidor: Enviar solicitud de dictamen (accion, solicitud, comentario, costoFinal)
    Servidor ->> BD: Actualizar estado de solicitud y costo unitario del Itemplan
    BD -->> Servidor: Confirmación de actualización en base de datos
    Servidor -->> Consola: Mostrar mensaje de éxito y refrescar grilla
```

### 3.2 Matriz de Componentes UI / Vistas Internas

| ID del Elemento HTML / Componente | Etiqueta / Nombre Funcional | Tipo de Componente | Descripción Funcional de Negocio |
|:---|:---|:---|:---|
| `#txtItemplan` | **Código de Itemplan** | Campo de Texto | Criterio de búsqueda por clave única de proyecto de Red Fija. |
| `#cmbSituacion` | **Estado / Situación de Solicitud** | Desplegable (Dropdown) | Filtro por estado de evaluación (`0=PENDIENTE`, `1=APROBADO`, `2=RECHAZADO`). |
| `#cmbArea` | **Tipo de Área / Tipo PO** | Desplegable (Dropdown) | Filtro por especialidad de exceso (`1=MATERIALES`, `2=MANO DE OBRA`). |
| `#contTabla` | **Grilla de Solicitudes Presupuestales** | Tabla de Datos | Lista las solicitudes de exceso con proyecto, EECC, costo actual y costo final. |
| `#modDetalleSolicitud` | **Modal Detalle de Solicitud** | Ventana Modal | Despliega la auditoría técnica comparativa de costos y sustentos. |
| `#costoFinal` | **Nuevo Costo Final Aprobado** | Campo Numérico (Moneda) | Muestra/ingresa el nuevo techo financiero autorizado para el Itemplan. |
| `#txtComentario` | **Comentario del Gestor** | Área de Texto (Obligatorio) | Campo para registrar la justificación técnica del dictamen presupuestal. |
| `#btnValidarSolicitud` | **Confirmar Dictamen Presupuestal** | Botón de Acción Principal | Procesa la aprobación o rechazo del exceso de presupuesto. |

### 3.3 Estructura de Campos Exportados y Expedientes Descargables (PDF / ZIP)

| Nº | Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `itemplan` | **Código de Itemplan** | Alfanumérico (13) | Clave única del proyecto de Red Fija bajo auditoría. |
| 2 | `tipo_origen` | **Tipo de Solicitud / Origen** | Texto | Indica si la solicitud proviene de Mano de Obra o Materiales. |
| 3 | `codigo_po` | **Código de Orden de Trabajo** | Alfanumérico | Petición de trabajo o PO sobre la cual se solicita el exceso. |
| 4 | `proyectoDesc` | **Nombre de Proyecto** | Texto | Proyecto macro de Red Fija asociado al Itemplan. |
| 5 | `subProyectoDesc` | **Subproyecto** | Texto | Subproyecto específico en ejecución. |
| 6 | `estacionDesc` | **Estación** | Texto | Estación de trabajo o nodo técnico impactado. |
| 7 | `empresaColabDesc` | **EECC** | Texto | Empresa colaboradora contratista responsable. |
| 8 | `zonalDesc` | **Zonal** | Texto | Demarcación territorial u oficina zonal. |
| 9 | `costoActualPo` | **Costo Actual (S/)** | Decimal | Presupuesto acumulado aprobado previamente. |
| 10 | `excesoPo` | **Excedente Solicitado (S/)** | Decimal | Incremento presupuestal requerido por la EECC. |
| 11 | `costo_final` | **Costo Final Resultante (S/)** | Decimal | Nuevo techo financiero total proyectado. |
| 12 | `usua_solicita` | **Usuario Solicitante** | Texto | Nombre/ID del operador que registró la solicitud. |
| 13 | `fecha_solicita` | **Fecha de Solicitud** | Timestamp | Fecha y hora inmutable de registro. |
| 14 | `url_archivo` | **Archivo Adjunto de Sustento** | Ruta URL (PDF/ZIP) | Expediente digital con la justificación técnica descargable. |

---

## ⚙️ 4. Reglas de Negocio, Excepciones y Mensajes del Sistema

### 4.1 Reglas de Negocio Aplicables

| Código RN | Nombre de Regla de Negocio | Condición / Criterio de Activación | Acción / Efecto en el Proceso |
|:---|:---|:---|:---|
| **`RN-FIJ-275-01`** | **Permiso de Control Presupuestal** | Acceso a la consola por usuario con perfil autorizado. | Verificar el permiso DB `275` en el módulo administrativo previo al despliegue. |
| **`RN-FIJ-275-02`** | **Obligatoriedad de Sustento Documental** | Carga de solicitud de exceso por la EECC. | Requerir el adjunto de expediente digital de sustento (`url_archivo`) descargable. |
| **`RN-FIJ-275-03`** | **Invariante de Techo Financiero Incremental** | Aprobación de exceso presupuestal por el gestor. | Validar que el nuevo costo final sea estrictamente mayor al costo actual del Itemplan. |

### 4.2 Catálogo de Mensajes del Sistema

| Código Mensaje | Texto del Mensaje | Tipo | Criterio de Desencadenamiento |
|:---|:---|:---|:---|
| **`MSG-275-01`** | `Su sesión expiro, por favor vuelva a ingresar al sistema.` | Error | Pérdida de datos de sesión de usuario durante la validación. |
| **`MSG-275-02`** | `Debe ingresar un comentario para registrar el dictamen.` | Advertencia | Intento de procesar la solicitud con el campo de comentario vacío. |
| **`MSG-275-03`** | `El costo ingresado es menor al costo actual, favor de ingresar un costo mayor.` | Error | Intento de aprobar un costo final inferior al costo actual de la obra. |
| **`MSG-275-04`** | `Solicitud presupuestal evaluada exitosamente.` | Éxito | Confirmación correcta de aprobación o rechazo en base de datos. |

---

## 📊 5. Transición de Estados y Trazabilidad de Negocio

| Estado Inicial | Evento / Operación del Gestor | Estado Final | Rol Responsable | Sistema Impactado |
|:---|:---|:---|:---|:---|
| `PENDIENTE` | Dictamen de Aprobación con incremento presupuestal | `APROBADO` | Gestor de Presupuesto | Base de Datos PlanObra |
| `PENDIENTE` | Dictamen de Rechazo con comentario | `RECHAZADO` | Gestor de Presupuesto | Base de Datos PlanObra |
