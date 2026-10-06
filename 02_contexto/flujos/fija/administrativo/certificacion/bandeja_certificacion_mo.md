---
domain: fija
subdomain: administrativo
route: https://development.plandeobras.com/banCerMO
permission_db_id: 110
fg_modulo: 5
parent_flow: FL-FIJ-PADRE-109
controllers:
  - application/controllers/cf_liquidacion/C_bandeja_certificacion.php
views:
  - application/views/vf_liquidacion/v_bandeja_certificacion.php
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

# Flujo Oficial de Bandeja de Certificación de Mano de Obra (`banCerMO`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANCERMO`  
> **Flujo Padre:** `FL-FIJ-PADRE-109` (`Certificación MO`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Administrativo y Liquidación / Certificación MO)  
> **Permiso BD:** `110` | **Módulo:** `5` (`ID_MODULO_ADMINISTRATIVO`) | **Visibilidad:** Visible en Menú (`visible_fg: 1`)  
> **Fondo / Invocaciones Reales:** 14 ejecuciones registradas (Auditores de Certificación, Gestores de Liquidación y Jefaturas EECC)

---

## 📋 1. Propósito y Alcance del Proceso de Negocio

La **Bandeja de Certificación de Mano de Obra** constituye la consola especializada para la agrupación, auditoría de antigüedad de expedientes por rangos de días (`0-3 DÍAS`, `4-7 DÍAS`, `> 7 DÍAS`), liquidación mediante Hoja de Gestión y emisión de paquetes de certificación de Peticiones de Trabajo (PTR) de Mano de Obra (MO).

Este módulo permite a los Auditores de Certificación, Jefaturas de Liquidación y Coordinadores de Contratas:
1. **Agrupación y Control de PTRs por Antigüedad:** Agrupar el universo de PTRs de Mano de Obra asignadas a PEP1 y Subproyecto en 3 tramos temporales de gestión (`0-3 días`, `4-7 días` y `más de 7 días`).
2. **Inspección Físico-Contable de Detalle:** Desplegar el modal de auditoría de PTRs (`#modal_detalle`) para examinar la lista de obras, PEPs, montos valorizados (S/) y áreas operativas asignadas a la Empresa Colaboradora.
3. **Generación de Hoja de Gestión y Certificación Masiva:** Asignar el código único de Hoja de Gestión (`inputHojaGestion`) a un paquete de PTRs aprobadas y transicionar el estado de las obras a `CERTIFICADO`.
4. **Exportación Multiformato de Detalle:** Descargar el reporte plano estructurado CSV (`Detalle_Certificacion_MO.csv`) para conciliación financiera con el sistema ERP SAP.

---

## 🔀 2. Diagrama de Flujo de Negocio (Mermaid Flowchart)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador accede a Consola Bandeja Certificación MO"]) --> IngresarFiltros["Filtrar por EECC o Fecha de Validación de Expediente"]
    
    IngresarFiltros --> CargarBandeja["Cargar Grilla con Agrupamiento de PTRs por Proyecto, PEP1 y Rango de Días"]
    CargarBandeja --> SeleccionarRango{"¿Gestor selecciona cantidad de PTRs por Rango?"}
    
    SeleccionarRango -- "Ver Detalle" --> CargarModalDetalle["Cargar Modal de Auditoría de PTRs (#modal_detalle)"]
    CargarModalDetalle --> AuditarPTRs["Auditar Código de Itemplan, PEP, Monto MO (S/) y Fecha de Registro"]
    
    AuditarPTRs --> EvaluarCertificacion{"¿Gestor aprueba liquidación del grupo de PTRs?"}
    
    EvaluarCertificacion -- "Exportar CSV" --> GenerarReporteCSV["Generar y descargar archivo Detalle_Certificacion_MO.csv"]
    GenerarReporteCSV --> Fin(["🔴 Fin: Reporte generado sin cambios de estado"])
    
    EvaluarCertificacion -- "Liquidar y Certificar" --> ExigirHojaGestion["Ingresar Código Obligatorio de Hoja de Gestión (#inputHojaGestion)"]
    ExigirHojaGestion --> ConfirmarLiquidacion["Asignar Hoja de Gestión y transicionar PTRs a Estado CERTIFICADO"]
    
    ConfirmarLiquidacion --> ActualizarGrilla["Actualizar Estado y Totales en Grilla Principal"]
    ActualizarGrilla --> Fin
```

---

## 🔄 3. Diagrama de Secuencia E2E y Matriz de Componentes UI

### 3.1 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Auditor de Certificación
    participant Consola as Consola Bandeja Certificación MO
    participant Servidor as Servidor de Aplicación
    participant BD as Base de Datos PlanObra

    Gestor ->> Consola: Ingresa a /banCerMO y aplica filtros (eecc, fechaValidacion)
    Consola ->> Servidor: Solicitar matriz de certificación por rangos de días
    Servidor ->> BD: Consultar PTRs agrupadas por PEP1, Subproyecto y antigüedad
    BD -->> Servidor: Retornar resumen de conteos (# PTR) y montos totales (S/)
    Servidor -->> Consola: Cargar tabla de resumen (#data-table)
    
    Gestor ->> Consola: Selecciona celda de rango (#getDetalle)
    Consola ->> Servidor: Solicitar detalle de PTRs (pep, eecc, subp, rango)
    Servidor ->> BD: Consultar PTRs específicas asignadas al rango
    BD -->> Servidor: Retornar lista de PTRs con montos y fechas
    Servidor -->> Consola: Cargar modal (#modal_detalle) con grilla (#data-table2)
    
    Gestor ->> Consola: Ingresa Hoja de Gestión y presiona LIQUIDAR (#btnLiquidar)
    Consola ->> Servidor: Enviar solicitud de liquidación (hoja, pep, eecc, subp, rango)
    Servidor ->> BD: Registrar Hoja de Gestión, cambiar estado a CERTIFICADO y traza log
    BD -->> Servidor: Confirmación de actualización en base de datos
    Servidor -->> Consola: Desplegar notificación de éxito y refrescar grilla
```

### 3.2 Matriz de Componentes UI / Vistas Internas

| ID del Elemento HTML / Componente | Etiqueta / Nombre Funcional | Tipo de Componente | Descripción Funcional de Negocio |
|:---|:---|:---|:---|
| `#selectEECC` | **Empresa Colaboradora (EECC)** | Desplegable (Dropdown) | Filtro por Contrata o Empresa Colaboradora responsable de la obra. |
| `#fechaValidacion` | **Fecha de Validación** | Campo de Fecha (Datepicker) | Criterio de filtro por fecha de aprobación de la Petición de Trabajo. |
| `#contTabla` | **Grilla Resumen por Rangos de Antigüedad** | Tabla de Datos | Muestra PTRs y montos en tramos: `0-3 DÍAS`, `4-7 DÍAS`, `> 7 DÍAS`. |
| `#modal_detalle` | **Modal Detalle de PTRs** | Ventana Modal | Despliega el listado individualizado de PTRs incluidas en el rango seleccionado. |
| `#contTablaDetalle` | **Grilla de Detalle de PTRs** | Tabla de Datos Interna | Muestra PEP1, Itemplan, EECC, código PTR, monto MO (S/) y fecha. |
| `#inputHojaGestion` | **Código de Hoja de Gestión** | Campo de Texto (Obligatorio) | Clave única asignada al paquete de certificación contable. |
| `#btnLiquidar` | **Liquidar y Certificar Paquete** | Botón de Acción Principal | Procesa el cambio de estado a `CERTIFICADO` e inyecta la Hoja de Gestión. |

### 3.3 Estructura de Campos Exportados (Reporte CSV `Detalle_Certificacion_MO.csv`)

| Nº | Columna SQL | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `proyectoDesc` | **Proyecto Macro** | Texto | Nombre del proyecto macro de Red Fija (FTTH, HFC, PIN). |
| 2 | `subProyectoDesc` | **Subproyecto** | Texto | Tipología o subproyecto específico de ejecución. |
| 3 | `empresaColabDesc` | **Empresa Colaboradora** | Texto | Contrata o EECC asignada al trabajo de mano de obra. |
| 4 | `areaDesc` | **Área Operativa** | Texto | Especialidad técnica (Fibra Óptica, Planta Externa, Centrales). |
| 5 | `pep1` | **Elemento PEP 1** | Alfanumérico (24) | Elemento de estructura de proyecto SAP/CAPEX. |
| 6 | `itemplan` | **Código de Itemplan** | Alfanumérico (13) | Identificador único de la obra en PlanObra. |
| 7 | `ptr` | **Código de PTR / PO** | Alfanumérico | Número de Petición de Trabajo de Mano de Obra. |
| 8 | `monto_mo` | **Monto MO (S/)** | Decimal | Valorización total de mano de obra a certificar. |
| 9 | `fecha` | **Fecha de Registro** | Timestamp | Fecha y hora de emisión del expediente de certificación. |

---

## ⚙️ 4. Reglas de Negocio, Excepciones y Mensajes del Sistema

### 4.1 Reglas de Negocio Aplicables

| Código RN | Nombre de Regla de Negocio | Condición / Criterio de Activación | Acción / Efecto en el Proceso |
|:---|:---|:---|:---|
| **`RN-FIJ-110-01`** | **Permiso de Certificación MO** | Acceso a la consola por usuario autorizado. | Verificar el permiso DB `110` en el módulo administrativo previo al despliegue. |
| **`RN-FIJ-110-02`** | **Obligatoriedad de Hoja de Gestión** | Intento de liquidar/certificar un paquete de PTRs sin código de Hoja. | Bloquear la transacción y exigir el número de Hoja de Gestión (`inputHojaGestion`). |
| **`RN-FIJ-110-03`** | **Transición a Estado CERTIFICADO** | Ejecución exitosa de la función `liquidarHojaGes`. | Actualizar el estado de la PTR a `PO_CERTIFICADO` y registrar la traza en bitácora. |

### 4.2 Catálogo de Mensajes del Sistema

| Código Mensaje | Texto del Mensaje | Tipo | Criterio de Desencadenamiento |
|:---|:---|:---|:---|
| **`MSG-110-01`** | `Su sesión expiro, por favor vuelva a ingresar al sistema.` | Error | Pérdida de datos de sesión de usuario durante el proceso de liquidación. |
| **`MSG-110-02`** | `Ingrese el código de Hoja de Gestión para continuar.` | Advertencia | Intento de certificar sin ingresar la Hoja de Gestión obligatoria. |
| **`MSG-110-03`** | `PTRs liquidadas y certificadas exitosamente.` | Éxito | Confirmación correcta de actualización de estado y Hoja de Gestión en base de datos. |

---

## 📊 5. Transición de Estados y Trazabilidad de Negocio

| Estado Inicial | Evento / Operación del Gestor | Estado Final | Rol Responsable | Sistema Impactado |
|:---|:---|:---|:---|:---|
| `POR CERTIFICAR` | Asignación de Hoja de Gestión y Liquidación | `CERTIFICADO` | Auditor de Certificación | Base de Datos PlanObra, SAP / Sirope |
| `POR CERTIFICAR` | Descarga de Reporte CSV de Detalle | `POR CERTIFICAR` | Auditor de Certificación | Cliente Local (Archivo CSV) |
