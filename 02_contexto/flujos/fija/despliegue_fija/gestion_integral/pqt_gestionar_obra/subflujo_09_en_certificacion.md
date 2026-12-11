---
flow_id: "FL-FIJ-RT-OBT-FORM-EN-CERTIFICACION"
name: "Sub-Flujo Estación En Certificación de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-030"
  antecessor_stories:
    - "HU-FIJ-029"
  successor_stories:
    - "HU-FIJ-031"
legacy_trace:
  route: "/obtFormularioEnCertificacion"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_en_certificacion/C_en_certificacion.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-003"
  - "RN-FIJ-004"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación En Certificación de Obra (`/obtFormularioEnCertificacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-EN-CERTIFICACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_en_certificacion/C_en_certificacion.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioEnCertificacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-030`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-003`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento de liquidación económica definitiva, generación de la Solicitud de Certificación sobre la Orden de Compra (OC SAP), fiscalización de saldos comprometidos de mano de obra y remisión del expediente financiero a la bandeja de certificación corporativa desde la consola de Gestión de Obra. La estación permite a los gestores de certificación validar la coincidencia entre los montos liquidados en PlanObra y las imputaciones en el sistema SAP ERP, iniciando la gestión de pago a la empresa colaboradora.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Certificación [110] | Jefe de Despliegue [92] | Analista de Cuentas por Pagar | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Verificación de costos liquidados y saldo de OC | **R** | **C** | **I** | **A** (Cálculo de Saldos) |
| Generación de solicitud de certificación OC | **R** | **A** | **I** | **A** (Emisión de Código) |
| Envío de expediente a bandeja corporativa | **R** | **I** | **C** | **A** (Integración WS) |
| Transición hacia estación final Certificado | **A** | **I** | **R** | **A** (Transición de Estado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el perfil activo.
3. **Obra Terminada Conforme:** La obra debe contar con recepción definitiva y fecha de término oficial registrada en la estación Terminado (`subflujo_08_terminado.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Órdenes de Compra (OC SAP):** Número de orden, posición de imputación, monto contratado y saldo disponible.
- **Tipos de Certificación:** Certificación parcial de obra, certificación total de cierre definitivo.
- **Estados de Solicitud de Certificación:** Solicitado, En Aprobación Contable, Aprobado SAP, Rechazado por Saldo Insuficiente.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta de Liquidación y Saldo de Orden de Compra
1. **Invocación Asíncrona:** El operador selecciona el hito *"En Certificación"* en la barra de gestión del Itemplan.
2. **Cálculo de Saldos:** El sistema extrae el costo total de mano de obra aprobado y consulta el saldo remanente de la OC en SAP.
3. **Despliegue de Formulario:** Se presentan los datos de la orden de compra, el importe a certificar y el resumen de partidas ejecutadas.

### 3.2 Generación de Solicitud de Certificación
1. **Validación Financiera:** El gestor comprueba que el saldo de la OC cubra exactamente el importe liquidado de mano de obra.
2. **Emisión de Solicitud:** Se pulsa el botón de certificar, generando el código correlativo de solicitud de certificación.
3. **Transmisión y Bloqueo:** El sistema congela las partidas de mano de obra para impedir alteraciones contables y envía la trama al robot SAP.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Certificacion [110]
    actor Jefe as Jefe de Despliegue [92]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Certificacion (C_en_certificacion)
    participant Model as Modelo Certificacion (m_pqt_consulta)
    participant RobotSAP as Servicio Robot SAP ERP
    participant Repositorio as Almacen de Datos Transaccional

    Gestor->>UI: Accede a la estacion En Certificacion del Itemplan
    UI->>Ctrl: Solicitar formulario de certificacion y saldos OC
    Ctrl->>Model: Consultar montos liquidados y OC vinculada
    Model->>Repositorio: Extraer costos finales y datos de SAP
    Repositorio-->>Model: Retorna datos financieros
    Model-->>Ctrl: Informacion consolidada
    Ctrl-->>UI: Renderizar formulario con montos y saldo de OC
    
    Gestor->>UI: Confirma emision de solicitud de certificacion
    UI->>Ctrl: Remitir orden de certificacion financiera
    Ctrl->>Model: Generar codigo de solicitud y verificar suficiencia
    Model->>Repositorio: Registrar solicitud de certificacion y sellar costos
    Repositorio-->>Model: Confirmacion de persistencia
    Model->>RobotSAP: Transmitir expediente contable para aprobacion SAP
    RobotSAP-->>Model: Aceptacion de trama en procesamiento
    Model-->>Ctrl: Solicitud generada con exito
    Ctrl-->>UI: Desplegar confirmacion y avanzar barra de gestion
    UI-->>Jefe: Visualizar obra en proceso de certificacion SAP
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#txtNroOrdenCompra` | Campo de Texto | Número oficial de la Orden de Compra SAP vinculada | Alfanumérico provisto por el sistema SAP |
| `#lblMontoACertificar` | Etiqueta Informativa | Importe exacto de mano de obra liquidado a certificar | Moneda nacional (Soles) inmutable |
| `#lblSaldoDisponibleOC` | Etiqueta Informativa | Saldo remanente actual disponible en la orden de compra | Moneda nacional (Soles) consultado de SAP |
| `#btnGenerarCertificacion` | Botón Éxito | Dispara la creación de la solicitud de certificación contable | Disparador de transacción financiera |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Saldo de Orden de Compra insuficiente | `MSG-FIJ-030A` | `INSUFFICIENT_BALANCE` | Control Presupuestal | Bloquea la acción y alerta al gestor | "El saldo disponible en la Orden de Compra es menor al monto a certificar." |
| Obra sin orden de compra vinculada | `MSG-FIJ-030B` | `OC_NOT_LINKED` | Gestión de Compras | Impide la certificación y exige gestión | "El Itemplan no cuenta con una Orden de Compra activa asignada." |
| Fallo en la transmisión hacia SAP | `MSG-FIJ-030C` | `SAP_TRANSMISSION_ERROR` | Soporte Técnico / TI | Notifica incidencia técnica | "Error al comunicar la solicitud de certificación con el sistema SAP." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-030D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo registro de solicitud de certificación, respuesta de tramas SAP o validación de saldos debe quedar registrado con fecha, hora y usuario en la bitácora.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación En Certificación solo puede operar sobre obras que cuenten con fecha oficial de término registrada en la estación previa.
* **RN-FIJ-003 (Correspondencia de Baremos y Precios Unitarios):** El monto total certificado debe ser exactamente igual a la suma aritmética de las partidas de mano de obra validadas técnicamente.
* **RN-FIJ-004 (Control Presupuestal y Techos de Inversión):** No se permite la emisión de solicitudes de certificación cuyo importe supere el saldo de la orden de compra asignada a la contratista.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Emisión y Conciliación de Solicitudes de Certificación [HU-FIJ-030]
* **Propósito Operativo:** Administrar la liquidación financiera de órdenes de compra, la validación de saldos en SAP y la emisión de solicitudes de certificación contable.
* **Criterios de Entrada:** Selección de la estación En Certificación sobre un Itemplan formalmente terminado.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Verificar suficiencia de saldo en la orden de compra vinculada.
  - Generar el código unívoco de solicitud de certificación contable.
  - Enviar el expediente al robot de procesamiento SAP y avanzar a la estación final Certificado.
* **Resultado y Efecto de Negocio:** Regularización financiera del compromiso contractual y habilitación para emisión de factura de la contratista.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioEnCertificacion` en `controllers/cf_pqt_gestion_obra_en_certificacion/C_en_certificacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 10: Certificado (`subflujo_10_certificado.md` / `HU-FIJ-031`):** Cierre definitivo del activo contable y registro de la hoja de entrada de servicios (HES).
2. **Comité de Cierre Financiero:** Liquidación tributaria, balance de costos reales versus presupuestados y conciliación con SAP ERP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Solicitud de Certificación Generada Exitosamente (Happy Path)
* **Dado que** un Gestor de Certificación con Permiso DB `201` accede a la estación En Certificación de una obra terminada,
* **Cuando** comprueba que el saldo de la OC cubre el importe liquidado y acciona el botón de certificar,
* **Entonces** el sistema genera la solicitud de certificación, transmite la información al robot SAP y transfiere el Itemplan a la estación Certificado.

#### Escenario 2: Bloqueo por Saldo Insuficiente en Orden de Compra
* **Dado que** el saldo disponible en la OC es menor al costo de mano de obra liquidado,
* **Cuando** el gestor intenta procesar la certificación,
* **Entonces** el sistema cancela la operación y despliega el mensaje `"El saldo disponible en la Orden de Compra es menor al monto a certificar."`.
