---
flow_id: "FL-FIJ-RT-OBT-FORM-EN-LICENCIA"
name: "Sub-Flujo Estación En Licencia de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-024"
  antecessor_stories:
    - "HU-FIJ-023"
  successor_stories:
    - "HU-FIJ-025"
legacy_trace:
  route: "/obtFormularioEnLicencia"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_en_licencia/C_bandeja_licencias.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-010"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación En Licencia de Obra (`/obtFormularioEnLicencia`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-EN-LICENCIA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_en_licencia/C_bandeja_licencias.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioEnLicencia`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-024`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-010`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento de gestión, tramitación municipal y vial, acreditación de pagos de tasas y carga de resoluciones de permisos requeridos para la ejecución física de obras de Red Fija desde la consola de Gestión de Obra. La estación permite registrar los expedientes radicados ante municipalidades distritales, provinciales o entidades viales (MTC / Provías), auditar los comprobantes de pago de derechos de vía y habilitar el pase de la obra a la fase de Aprobación o Ejecución.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Licencias [92] | Tramitador Municipal EECC [91] | Jefe de Despliegue [92] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Registro de expediente y entidad municipal | **R** | **C** | **I** | **A** (Validación de Parámetros) |
| Carga de comprobante de tasa y resolución | **R** | **C** | **A** | **A** (Persistencia y Auditoría) |
| Activación de parada de reloj por demora municipal | **C** | **R** | **A** | **A** (Suspensión de Plazo SLA) |
| Liberación de estación hacia En Aprobación | **A** | **I** | **R** | **A** (Transición de Estado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión válida en el sistema.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el perfil activo.
3. **Estación Previa Conforme:** La obra debe haber culminado satisfactoriamente la estación de Diseño Oficial (`subflujo_02_diseno.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Entidades Municipales y Viales:** Municipalidades provinciales, distritales, MTC, Provías Nacional.
- **Tipos de Licencia:** Pase aéreo, canalización subterránea, apertura de zanja, calicata, ocupación de vía pública.
- **Catálogo de Estados de Trámite:** Solicitado, En Observación, Tasa Pagada, Otorgada, Denegada.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga del Formulario de Licencias
1. **Invocación Asíncrona:** El operador selecciona el hito *"En Licencia"* en la consola de gestión de obra.
2. **Recuperación de Parámetros:** El backend extrae los antecedentes territoriales del Itemplan, zonal y datos de contacto de la contrata.
3. **Renderizado de Campos:** Se despliega el panel de licencias con el historial de permisos gestionados previamente.

### 3.2 Registro de Expediente y Sustentos
1. **Ingreso de Metadatos:** Se consigna número de expediente municipal, fecha de radicación, importe de tasa tributaria y fecha límite estimada.
2. **Adjunto de Archivos Digitales:** Se cargan los documentos de cargo de ingreso, comprobante de pago de tasa o resolución oficial de otorgamiento.
3. **Validación y Persistencia:** El sistema comprueba los formatos admitidos (PDF / ZIP) y almacena la traza transaccional.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Licencias [92]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Licencias (C_bandeja_licencias)
    participant Model as Modelo de Licencias (m_pqt_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Operador->>UI: Selecciona estacion En Licencia para el Itemplan
    UI->>Ctrl: Solicitar formulario de gestion de licencias
    Ctrl->>Model: Consultar antecedentes de licencias del Itemplan
    Model->>Repositorio: Consultar expedientes registrados y zonales
    Repositorio-->>Model: Retorna lista de permisos y estados
    Model-->>Ctrl: Antecedentes de tramitacion
    Ctrl-->>UI: Renderizar formulario de ingreso de licencias
    
    Operador->>UI: Registra numero de expediente, tasa y adjunta resolucion
    UI->>Ctrl: Remitir datos de licencia y archivo sustentatorio
    Ctrl->>Model: Validar extension y registrar autorizacion municipal
    Model->>Repositorio: Actualizar tablas de permisos y bitacora de auditoria
    Repositorio-->>Model: Confirmacion de actualizacion conforme
    Model-->>Ctrl: Notificacion de exito
    Ctrl-->>UI: Desplegar confirmacion y habilitar siguiente estacion
    UI-->>Operador: Visualizar estado En Licencia culminado con exito
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#txtNroExpediente` | Campo de Texto | Número oficial del expediente otorgado por la entidad | Obligatorio; longitud máxima de 50 caracteres |
| `#selectEntidadMunicipal` | Dropdown Select | Identificación de la municipalidad o entidad vial | Catálogo maestro de entidades públicas |
| `#txtMontoTasa` | Numérico / Moneda | Importe monetario abonado por derecho de trámite de licencia | Numérico positivo en moneda nacional (Soles) |
| `#filExpedienteLicencia` | Selector de Archivo | Permite adjuntar la resolución de licencia o cargo de ingreso | Extensiones admitidas: `.pdf`, `.zip` |
| `#btnGuardarLicencia` | Botón Primario | Confirma y registra la información de la licencia municipal | Disparador de persistencia transaccional |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Omisión de número de expediente municipal | `MSG-FIJ-024A` | `VALIDATION_ERROR` | Gestión de Licencias | Bloqueo en cliente y foco en el campo | "Debe ingresar el número de expediente municipal de la obra." |
| Formato de archivo de licencia no autorizado | `MSG-FIJ-024B` | `INVALID_FORMAT` | Control Documentario | Rechaza la carga y resalta el componente | "Solo se admiten documentos en formato PDF o ZIP." |
| Monto de tasa municipal en formato inválido | `MSG-FIJ-024C` | `AMOUNT_ERROR` | Gestión de Licencias | Bloquea el envío y alerta al usuario | "El monto de la tasa municipal debe ser un valor numérico positivo." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-024D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa a login | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo registro de expediente, actualización de tasas o adjunto de resoluciones debe consignar usuario, marca de tiempo y metadatos en la bitácora del sistema.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El ingreso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación de Licencias solo puede habilitarse sobre obras que cuenten con diseño oficial aprobado en el sistema.
* **RN-FIJ-005 (Acreditación Obligatoria de Licencias):** Las obras de planta externa que intervienen la vía pública no pueden avanzar a la fase de construcción física sin el registro formal de la autorización municipal o comprobante de trámite legal.
* **RN-FIJ-010 (Suspensión Temporal de SLA por Permisos):** Si la demora en la emisión de la licencia es imputable a la entidad pública, el gestor puede activar la suspensión del cómputo de SLA mediante la parada de reloj correspondiente.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Registro y Tramitación de Licencias Municipales [HU-FIJ-024]
* **Propósito Operativo:** Administrar la radicación, fiscalización y archivo digital de licencias y permisos viales para la liberación constructiva de obras de Red Fija.
* **Criterios de Entrada:** Selección de la estación En Licencia sobre un Itemplan con diseño técnico aprobado.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Verificar presencia de número de expediente municipal y adjunto de archivo válido.
  - Almacenar los datos de la tasa y el registro del permiso en la base transaccional.
  - Actualizar la traza de avance del Itemplan hacia la siguiente estación de ciclo de vida.
* **Resultado y Efecto de Negocio:** Regularización legal y cumplimiento normativo municipal para el despliegue de infraestructura física.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioEnLicencia` en `controllers/cf_pqt_gestion_obra_en_licencia/C_bandeja_licencias.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 4: En Aprobación (`subflujo_04_en_aprobacion.md` / `HU-FIJ-025`):** Recepción de obras con respaldo documental completo de permisos para emisión de actas de aprobación ejecutiva.
2. **Comité de Relaciones Institucionales:** Fiscalización de convenios municipales y control de multas por intervención no autorizada de vía pública.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro Exitoso de Licencia Municipal (Happy Path)
* **Dado que** un Gestor de Licencias con Permiso DB `201` accede a la estación En Licencia de un Itemplan con diseño aprobado,
* **Cuando** ingresa el número de expediente, selecciona la municipalidad distrital, consigna el monto de la tasa y adjunta la resolución en formato `.pdf`,
* **Entonces** el sistema valida los datos, registra la licencia en el repositorio transaccional y habilita la transición del Itemplan a la siguiente estación.

#### Escenario 2: Bloqueo por Falta de Número de Expediente
* **Dado que** el operador intenta guardar los datos de licencia sin ingresar el número de expediente,
* **Cuando** confirma el envío,
* **Entonces** el sistema detiene la persistencia y emite la notificación `"Debe ingresar el número de expediente municipal de la obra."`.
