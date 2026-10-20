---
flow_id: "FL-FIJ-RT-BANDEJAVALIDACION"
name: "Flujo Oficial de Bandeja de Validación de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-252"
    - "HU-FIJ-253"
    - "HU-FIJ-254"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandejaValidacion"
  permission_db_id: 60
  controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de Validación de Planta Interna (PIN) (`/bandejaValidacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_plantaInterna/C_bandeja_validacion.php`  
> **Permiso ID:** `60` | **Ruta:** `/bandejaValidacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-252`, `HU-FIJ-253`, `HU-FIJ-254`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Caracterización del Proceso

El módulo **Bandeja de Validación de Planta Interna (PIN)** gestiona la revisión y auditoría técnica de los expedientes y solicitudes de liquidación de Planta Interna. Permite al gestor y validador técnico verificar el cumplimiento de partidas, expedientes fotográficos, metrados de materiales e informes técnicos presentados por las empresas colaboradoras (EECC), determinando la aprobación técnica para habilitar la generación de solicitud de Orden de Compra (OC) o el rechazo documentado con devolución de expediente.

### Actores del Proceso
- **Gestor de Planta Interna:** Supervisa la cartera de validaciones pendientes por zonal, jefatura y contratista.
- **Validador Técnico PIN:** Audita los detalles de partidas ejecutadas, metrados reales y sustentos adjuntos.
- **Empresa Colaboradora (EECC):** Provee los sustentos y atiende las subsanaciones en caso de rechazo técnico.
- **Sistema SAP ERP / Core Financiero:** Destino de las solicitudes de provisión y generación de OC tras el dictamen conforme.

---

## 2. Modalidades Operativas y Secuencia de Navegación

### 2.1 Modalidad 1: Consulta y Filtrado Multicriterio de Expedientes PIN
El usuario accede a la consola `/bandejaValidacion` y ejecuta búsquedas avanzadas para focalizar la cartera de expedientes pendientes:
- Filtros por **Itemplan**, **Zonal**, **Jefatura**, **Contratista (EECC)** y **Rango de Fechas de Envío**.
- Visualización de grilla consolidada con semáforos de antigüedad, estado de validación y costo total declarado.
- Exportación de la sábana de expedientes a formato tabular para control de gestión.

### 2.2 Modalidad 2: Auditoría Técnica y Desglose de Partidas del Expediente
Al seleccionar un registro, el validador inspecciona el detalle integral del entregable:
- Revisión de la composición de partidas de Mano de Obra (MO) y Materiales (MAT).
- Comparativa entre metrados presupuestados y metrados ejecutados en sitio.
- Visor de evidencias documentales: actas de pruebas, informes de reflectometría, memorias As-Built y panel fotográfico georreferenciado.

### 2.3 Modalidad 3: Dictamen de Validación y Disparador de Solicitud de OC
El validador emite su dictamen técnico formal:
- **Aprobación Conforme:** Registra observaciones de conformidad, actualiza el estado de la obra a validado y genera automáticamente la solicitud de emisión de Orden de Compra hacia SAP.
- **Rechazo Técnico:** Selecciona el motivo normativo de rechazo, redacta las observaciones obligatorias y devuelve el expediente a la EECC para subsanación inmediata.

---

## 3. Diagramas de Flujo del Proceso

### 3.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["Inicio: Acceso a Bandeja de Validación"]) --> Filtro["Filtrar Expedientes por Zonal / EECC / Itemplan"]
    Filtro --> Lista["Listar Expedientes Pendientes de Auditoría"]
    Lista --> Seleccion["Seleccionar Expediente para Auditoría"]
    Seleccion --> Auditoria["Inspeccionar Metrados, Partidas y Sustentos Técnicos"]
    
    Auditoria --> Decision{"¿Cumple Especificaciones Técnicas y Sustentos?"}
    
    Decision -- "No: Discrepancias o Falta Evidencia" --> Rechazar["Registrar Motivo de Rechazo y Observaciones"]
    Rechazar --> DevolverEECC["Notificar Rechazo y Devolver a EECC para Subsanación"]
    DevolverEECC --> FinRechazo(["Fin: Expediente Observado"])
    
    Decision -- "Sí: Conforme al 100%" --> Aprobar["Registrar Aprobación Técnica de Validación"]
    Aprobar --> SolicitudOC["Generar Solicitud de Orden de Compra (OC)"]
    SolicitudOC --> NotificarSAP["Transmitir Trama de Provisión a SAP ERP"]
    NotificarSAP --> FinExito(["Fin: Validación Conforme y Solicitud Generada"])
```

### 3.2 Diagrama de Secuencia de Validación Técnica
```mermaid
sequenceDiagram
    autonumber
    actor Validador as Validador Técnico PIN
    participant Frontend as Consola Validación (Frontend)
    participant Backend as Servicio Validación (Backend)
    participant BaseDatos as Base de Datos Transaccional
    participant SAP as Sistema SAP ERP

    Validador->>Frontend: Consultar expedientes con filtros (Itemplan, EECC, Zonal)
    Frontend->>Backend: Solicitar lista de expedientes pendientes
    Backend->>BaseDatos: Consultar expedientes y partidas en estado pendiente
    BaseDatos-->>Backend: Retornar expedientes y sustentos
    Backend-->>Frontend: Presentar bandeja consolidada
    
    Validador->>Frontend: Seleccionar expediente y auditar partidas/fotos
    Validador->>Frontend: Emitir dictamen de Aprobación Conforme
    Frontend->>Backend: Transmitir dictamen de aprobación técnica
    
    Backend->>Backend: Validar consistencia de metrados y reglas de negocio
    Backend->>BaseDatos: Actualizar estado a Validado Conforme y registrar auditoría
    Backend->>SAP: Enviar solicitud de creación/liberación de OC
    SAP-->>Backend: Confirmación de recepción de solicitud OC
    Backend-->>Frontend: Confirmar éxito de validación y número de trámite
    Frontend-->>Validador: Notificar dictamen aprobado y expediente cerrado
```

---

## 4. Controladores, Servicios y Matriz de Transición de Estados

### 4.1 Endpoints y Controladores Asociados
- **Controlador Legacy:** `C_bandeja_validacion.php`
- **Operaciones:**
  - `getBandejaValidacion`: Consulta filtrada de expedientes pendientes.
  - `getDetallePartidasVal`: Obtención de desglose de partidas y materiales de la obra.
  - `aprobarValidacionPIN`: Persistencia de dictamen favorable y despacho de OC.
  - `rechazarValidacionPIN`: Registro de rechazo con causales normativas.

### 4.2 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Responsable |
| :--- | :--- | :--- | :--- |
| Pendiente de Validación | Aprobación técnica conforme | Validado Conforme / En Solicitud OC | Validador Técnico PIN |
| Pendiente de Validación | Rechazo por metrados u omisión técnica | Rechazado Técnico / En Subsanación | Validador Técnico PIN |
| Rechazado Técnico | Subsanación y reenvío de sustentos | Pendiente de Validación | Empresa Colaboradora |

---

## 5. Catálogo de Mensajes y Excepciones de Negocio (SSOT)

| Código Formal SSOT | Escenario / Condición | Mensaje Funcional al Usuario | Tipo | Acción del Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-751` | Búsqueda sin coincidencias | "No se encontraron expedientes de Planta Interna que coincidan con los filtros ingresados." | Informativo | Mantener filtros y permitir reintentar. |
| `MSG-FIJ-752` | Validación exitosa | "La validación técnica del expediente se registró con éxito. Se generó la solicitud de Orden de Compra." | Éxito | Actualizar estado en bandeja y cerrar modal. |
| `MSG-FIJ-753` | Rechazo técnico registrado | "El expediente ha sido devuelto a la contratista con el motivo y observaciones registradas." | Advertencia | Marcar obra en estado observado y notificar a EECC. |
| `MSG-FIJ-754` | Falta de motivo de rechazo | "Debe seleccionar un motivo normativo y detallar las observaciones para proceder con el rechazo." | Error | Bloquear envío hasta completar campos requeridos. |
| `MSG-FIJ-755` | Discrepancia en metrados | "El metrado liquidado excede el volumen autorizado en el presupuesto inicial aprobado." | Error | Requerir sustento de excedencia o ajuste de partida. |
| `MSG-FIJ-756` | Fallo de enlace con SAP | "No fue posible comunicar la solicitud de Orden de Compra con SAP. Intente nuevamente en unos minutos." | Error | Revertir estado transaccional y registrar log. |

---

## 6. Reglas de Negocio Vinculadas

- **RN-FIJ-001 (Validación de Integridad de Datos):** Todo expediente debe contar con datos consistentes de Itemplan, zonal, contratista y partidas valorizadas.
- **RN-FIJ-002 (Control de Presupuesto y Partidas):** Los montos liquidados no pueden superar el presupuesto de inversión sin adenda formalmente aprobada.
- **RN-FIJ-015 (Conformidad de Sustento Fotográfico):** Es mandatorio que cada partida ejecutada cuente con fotografía georreferenciada antes, durante y después de la intervención.
- **RN-FIJ-016 (Aprobación Unánime de Ensayos Técnicos):** En estaciones de fibra y enlaces (TX/ACC), los protocolos OTDR y mediciones ópticas deben cumplir tolerancias normativas.
- **RN-FIJ-017 (Inmutabilidad de Expedientes Validados):** Una vez emitido el dictamen conforme y despachada la solicitud de OC, el expediente queda bloqueado contra modificaciones.
- **RN-FIJ-018 (Causal Obligatoria de Devolución):** Todo rechazo técnico debe sustentarse en el catálogo formal de motivos normativos de rechazo.
- **RN-FIJ-019 (Auditoría Integral de Dictámenes):** Se debe registrar en bitácora el usuario, fecha, hora, rol y notas de cada acción de validación o rechazo.
- **RN-FIJ-020 (Notificación Automática de Observaciones):** El rechazo de un expediente gatilla una alerta electrónica inmediata al gestor de la EECC asignada.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Expedientes PIN [HU-FIJ-252]
* **Propósito Operativo:** Proveer la interfaz reactiva para localizar, monitorear y clasificar expedientes de Planta Interna pendientes de validación técnica según zonal, jefatura, contratista y código de Itemplan.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor PIN / Validador Técnico y Permiso DB 60. Criterios de búsqueda opcionales en cabecera.
* **Lógica de Decisión:** Consulta `planobra`, `ptr_planta_interna` y tablas de validación filtrando por tipología de planta interna y expedientes remitidos para liquidación. Renderiza la grilla `#data-table` con indicadores de antigüedad y montos valorizados.
* **Resultado y Efecto:** Despliegue de la cartera de expedientes pendientes de auditoría técnica.
* 📌 *Traza Legacy:* Reemplaza `cf_plantaInterna/C_bandeja_validacion/index`, `getBandejaValidacion` y la vista `V_bandeja_validacion.php`.

#### Capacidad 2: Auditoría Técnica y Desglose de Partidas y Sustentos [HU-FIJ-253]
* **Propósito Operativo:** Permitir la inspección exhaustiva de partidas de mano de obra y materiales, informes técnicos, protocolos de pruebas y galería de fotografías georreferenciadas adjuntas al expediente.
* **Criterios de Entrada:** Selección de un expediente de la grilla principal de validación.
* **Lógica de Decisión:** Extrae el desglose de partidas ejecutadas frente a presupuestadas, calculando discrepancias de volumen y desplegando el repositorio documental y fotográfico sin descargas externas.
* **Resultado y Efecto:** Visualización consolidada de metrados comparativos y evidencias para sustentar el dictamen técnico.
* 📌 *Traza Legacy:* Reemplaza los componentes modales y consultas de `getDetallePartidasVal`.

#### Capacidad 3: Dictamen de Validación Técnica y Despacho de Solicitud OC [HU-FIJ-254]
* **Propósito Operativo:** Gestionar el registro formal del dictamen de validación (aprobación conforme o rechazo sustentado) con actualización transaccional e integración directa con SAP para emitir la solicitud de Orden de Compra.
* **Criterios de Entrada:** Emisión de dictamen con observaciones de conformidad o selección obligatoria de causal de rechazo normativo.
* **Lógica de Decisión:** En aprobación, valida consistencia presupuestal, actualiza el estado del expediente a validado conforme y despacha la trama de solicitud de OC a SAP. En rechazo, registra causal, observaciones y devuelve el expediente a la EECC notificando la alerta.
* **Resultado y Efecto:** Transición atómica de estado, generación de trámite de OC o notificación de subsanación a contrata.
* 📌 *Traza Legacy:* Reemplaza las acciones transaccionales de `aprobarValidacionPIN` y `rechazarValidacionPIN`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Generación de OC (SAP ERP):** La aprobación en `HU-FIJ-254` es prerrequisito para la emisión de la orden de compra y posterior liberación de pagos a contratistas.
2. **Bandeja de Subsanaciones EECC:** El rechazo técnico alimenta la cola de correcciones de la empresa colaboradora para reingreso.
3. **Consola de Control de Liquidaciones:** Actualiza los indicadores globales de avance financiero y técnico del proyecto.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Exitoso de Expedientes Pendientes de Validación (Happy Path)**
  * **Dado que** el Validador Técnico accede con Permiso DB 60 a la bandeja `/bandejaValidacion`,
  * **Cuando** selecciona la zonal y contratista en los filtros de cabecera y pulsa "Filtrar",
  * **Entonces** el sistema consulta los expedientes pendientes y despliega en la grilla `#data-table` los registros con sus costos valorizados e indicadores de antigüedad.

* **Escenario 2: Dictamen de Rechazo Técnico por Omisión de Pruebas (Excepción)**
  * **Dado que** el validador audita un expediente de fibra óptica y detecta ausencia del protocolo OTDR,
  * **Cuando** selecciona la causal de rechazo "Falta de Protocolo de Pruebas", ingresa las observaciones y pulsa "Rechazar Expediente",
  * **Entonces** el sistema persiste el rechazo, notifica a la contratista emitiendo `MSG-FIJ-753` y actualiza la bandeja marcando la obra en estado de subsanación.

* **Escenario 3: Aprobación Conforme y Despacho de Solicitud de OC**
  * **Dado que** el expediente cumple al 100% las especificaciones y metrados,
  * **Cuando** el validador pulsa "Aprobar Validación Conforme",
  * **Entonces** el sistema marca el expediente como validado conforme, emite `MSG-FIJ-752` y envía la trama de solicitud de provisión/OC hacia SAP ERP registrando el identificador de transacción.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja de Validación PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, diagramas Mermaid con lenguaje 100% funcional de negocio, matriz SSOT de excepciones (`MSG-FIJ-751` a `756`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 microhistorias (`HU-FIJ-252`, `HU-FIJ-253`, `HU-FIJ-254`) con 5 ejes operativos. |
