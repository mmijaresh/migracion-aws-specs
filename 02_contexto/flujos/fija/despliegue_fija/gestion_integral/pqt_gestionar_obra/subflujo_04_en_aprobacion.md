---
flow_id: "FL-FIJ-RT-OBT-FORM-EN-APROBACION"
name: "Sub-Flujo Estación En Aprobación de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-025"
  antecessor_stories:
    - "HU-FIJ-024"
  successor_stories:
    - "HU-FIJ-026"
legacy_trace:
  route: "/obtFormularioEnAprobacion"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_en_aprobacion/C_en_aprobacion.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-004"
  - "RN-FIJ-011"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación En Aprobación de Obra (`/obtFormularioEnAprobacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-EN-APROBACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_en_aprobacion/C_en_aprobacion.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioEnAprobacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-025`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-004`, `RN-FIJ-011`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la fase de revisión técnica ejecutiva, verificación de partidas y aprobación presupuestal corporativa previa a la liberación de las órdenes de trabajo para campo en obras de Red Fija. La estación permite a la jefatura de operaciones inspeccionar techos de inversión, validar la empresa colaboradora asignada, confirmar la regularización de solicitudes de variación de presupuesto (VR) y suscribir la aprobación final que habilita la fase de Ejecución en Obra (SIOM).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Jefe de Despliegue [92] | Analista de Control Presupuestal [110] | Supervisor de Red Fija | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Evaluación de expediente de obra y permisos | **R** | **C** | **I** | **A** (Verificación de Reglas) |
| Validación de partidas y presupuesto aprobado | **C** | **R** | **A** | **A** (Cálculo de Techos) |
| Dictamen de aprobación ejecutiva de obra | **R** | **C** | **A** | **A** (Firma y Transición) |
| Devolución con observaciones a diseño/licencias | **R** | **I** | **I** | **A** (Reversión de Hito) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión activa en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el árbol de seguridad.
3. **Estación de Licencias Culminada:** En proyectos que requieran intervención de vía pública, la estación En Licencia (`subflujo_03_en_licencia.md`) debe encontrarse formalmente concluida.

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Decisiones de Aprobación:** Aprobado para Campo, Observado por Presupuesto, Devuelto por Licencias.
- **Catálogo de Contratistas Ejecutoras (EECC):** Empresas colaboradoras homologadas para el despliegue técnico.
- **Catálogo de Zonas y Jefaturas:** Zonas territoriales de Red Fija.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga del Formulario de Aprobación Ejecutiva
1. **Invocación Asíncrona:** El operador selecciona el hito *"En Aprobación"* en la consola de gestión de obra.
2. **Inspección de Techos Presupuestales:** El sistema compila los costos valorizados de diseño, materiales y mano de obra proyectada.
3. **Despliegue de Expediente:** Se visualiza la relación de partidas técnicas y la asignación contratista.

### 3.2 Dictamen de Aprobación o Devolución
1. **Validación Técnica:** El supervisor confirma la concordancia entre los planos, la factibilidad municipal y el presupuesto asignado.
2. **Emisión de Dictamen:** El responsable selecciona *"Aprobar"* para avanzar a la fase de obra o *"Observar"* para devolver el expediente a la estación técnica de origen.
3. **Persistencia y Actualización:** El sistema sella la transacción en la bitácora e inicia los preparativos para la ejecución física.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Jefe de Despliegue [92]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador Aprobacion (C_en_aprobacion)
    participant Model as Modelo Aprobacion (m_pqt_consulta)
    participant Repositorio as Almacen de Datos Transaccional

    Operador->>UI: Accede a la estacion En Aprobacion para el Itemplan
    UI->>Ctrl: Solicitar formulario de evaluacion ejecutiva
    Ctrl->>Model: Consultar expediente integral y partidas del Itemplan
    Model->>Repositorio: Extraer costos de diseno, licencias y contrata
    Repositorio-->>Model: Retorna datos de presupuestos y estados
    Model-->>Ctrl: Resumen ejecutivo consolidado
    Ctrl-->>UI: Renderizar formulario de aprobacion con montos
    
    alt Aprobacion Ejecutiva Conforme
        Operador->>UI: Confirma aprobacion ejecutiva de la obra
        UI->>Ctrl: Remitir confirmacion de aprobacion
        Ctrl->>Model: Actualizar estado de estacion hacia En Obra
        Model->>Repositorio: Registrar estado En Obra y bitacora de auditoria
        Repositorio-->>Model: Confirmacion de actualizacion conforme
        Model-->>Ctrl: Transicion exitosa
        Ctrl-->>UI: Desplegar confirmacion y avanzar barra de progreso
        UI-->>Operador: Visualizar obra habilitada para ejecucion en campo
    else Devolucion por Observaciones
        Operador->>UI: Registra motivo de observacion y devuelve obra
        UI->>Ctrl: Enviar rechazo con observaciones
        Ctrl->>Model: Revertir hito a estacion previa
        Model->>Repositorio: Actualizar log de observaciones
        Repositorio-->>Model: Confirmacion de reversor
        Model-->>Ctrl: Notificacion de devolucion
        Ctrl-->>UI: Notificar que la obra fue devuelta a revision
        UI-->>Operador: Visualizar alerta de devolucion tecnica
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#txtComentarioAprobacion` | Área de Texto | Justificación u observaciones de la revisión ejecutiva | Opcional en aprobación, obligatorio en rechazo |
| `#lblMontoTotalObra` | Etiqueta Informativa | Sumatoria total valorizada de mano de obra y materiales | Monto económico en moneda nacional (Soles) |
| `#lblContrataAsignada` | Etiqueta Informativa | Razón social de la empresa colaboradora ejecutora | Catálogo oficial de contratistas |
| `#btnAprobarObra` | Botón Éxito | Ejecuta la aprobación ejecutiva y habilita el paso a campo | Disparador de avance de estado |
| `#btnDevolverObra` | Botón Warning | Devuelve el expediente a la estación técnica correspondiente | Disparador de reversión con comentarios |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Intento de devolver obra sin sustento | `MSG-FIJ-025A` | `VALIDATION_ERROR` | Jefatura de Despliegue | Bloquea la acción y exige comentario | "Debe ingresar el motivo de observación para devolver la obra." |
| Techo presupuestal de obra excedido | `MSG-FIJ-025B` | `BUDGET_OVERFLOW` | Control Presupuestal | Alerta al usuario y bloquea aprobación | "El costo total de la obra excede el techo presupuestal asignado." |
| Error en actualización transaccional | `MSG-FIJ-025C` | `DB_TRANSACTION_ERROR` | Soporte Técnico / TI | Reversa la transacción y emite alerta | "Error al procesar la aprobación ejecutiva del Itemplan." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-025D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al formulario de acceso | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Toda decisión de aprobación ejecutiva o devolución con observaciones debe quedar inmutablemente asentada en la bitácora con usuario y marca temporal.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso a la pantalla exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación En Aprobación solo puede ser procesada sobre expedientes que cuenten con diseño oficial y licencias municipales completadas.
* **RN-FIJ-004 (Control Presupuestal y Techos de Inversión):** Toda aprobación que supere el importe original autorizado exige la existencia de una solicitud de variación presupuestal (VR) validada.
* **RN-FIJ-011 (Segregación de Funciones en Aprobación):** El usuario que formuló el diseño técnico de la obra no puede ser el mismo que suscriba la aprobación ejecutiva de la misma.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Evaluación y Aprobación Ejecutiva de Obras [HU-FIJ-025]
* **Propósito Operativo:** Conceder el visado corporativo y la autorización presupuestal para el pase de obras de Red Fija a la fase constructiva en campo.
* **Criterios de Entrada:** Selección de la estación En Aprobación en un Itemplan con licencias y diseño cerrados.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Verificar que los montos proyectados respeten los techos de inversión.
  - Actualizar el estado del Itemplan hacia En Obra y registrar la aprobación en la bitácora.
* **Resultado y Efecto de Negocio:** Autorización formal para el inicio de actividades de construcción y despliegue en campo.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioEnAprobacion` en `controllers/cf_pqt_gestion_obra_en_aprobacion/C_en_aprobacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 5: En Obra SIOM (`subflujo_05_en_obra_siom.md` / `HU-FIJ-026`):** Apertura de la orden de trabajo en el sistema de gestión de campo de contratistas.
2. **Gestión de Materiales y Logística:** Liberación para retiro y reserva física de materiales en almacenes.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Aprobación Ejecutiva Exitosa (Happy Path)
* **Dado que** un Jefe de Despliegue con Permiso DB `201` accede a la estación En Aprobación de una obra con licencias y diseño conformes,
* **Cuando** revisa el resumen presupuestal y acciona el botón de aprobar obra,
* **Entonces** el sistema valida los parámetros, registra la aprobación y avanza el estado del Itemplan a En Obra.

#### Escenario 2: Devolución por Inconsistencia con Observación
* **Dado que** el revisor detecta observaciones técnicas y decide devolver la obra,
* **Cuando** ingresa el comentario sustentatorio y confirma la devolución,
* **Entonces** el sistema registra el motivo en la bitácora y retrocede la obra a la estación correspondiente para subsanación.
