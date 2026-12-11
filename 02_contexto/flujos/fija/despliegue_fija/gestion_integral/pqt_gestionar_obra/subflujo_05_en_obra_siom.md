---
flow_id: "FL-FIJ-RT-OBT-FORM-EN-OBRA-SIOM"
name: "Sub-Flujo Estación En Obra y Sincronización SIOM"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-026"
  antecessor_stories:
    - "HU-FIJ-025"
  successor_stories:
    - "HU-FIJ-027"
legacy_trace:
  route: "/obtFormularioEnObra"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/pqt_gestionar_obra.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-012"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo Estación En Obra y Sincronización SIOM (`/obtFormularioEnObra`)

> **Identificador del Flujo:** `FL-FIJ-RT-OBT-FORM-EN-OBRA-SIOM`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php`  
> **Permiso ID:** `201` (`Consulta Obra`, Módulo Paquetizado) | **Ruta:** `/obtFormularioEnObra`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-026`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-012`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar el procedimiento de fiscalización del avance constructivo en campo, la integración de órdenes de trabajo con la plataforma móvil SIOM de las contratistas y la validación de hitos físicos para obras de Red Fija desde la consola de Gestión de Obra. La estación permite sincronizar estados de avance, validar porcentajes de ejecución física y habilitar la transición del Itemplan hacia la fase de Pre-Liquidación técnica al alcanzar el 100% de despliegue.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Supervisor de Campo [92] | Jefe de Cuadrilla EECC [91] | Gestor SIOM [10] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| Apertura y sincronización de orden SIOM | **C** | **R** | **I** | **A** (Integración WS) |
| Registro de reportes de avance físico en campo | **I** | **R** | **C** | **A** (Actualización de Métricas) |
| Validación de término de actividades físicas | **R** | **C** | **A** | **A** (Validación de Reglas) |
| Liberación de estación hacia Pre-Liquidado | **A** | **I** | **R** | **A** (Transición de Estado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos Previos y Sesión Activa
1. **Autenticación en la Plataforma:** El usuario debe disponer de una sesión válida en el sistema corporativo.
2. **Asignación de Permiso RBAC:** Contar con el Permiso ID `201` habilitado en el perfil operativo.
3. **Aprobación Previa Otorgada:** La obra debe contar con aprobación corporativa formal en la estación En Aprobación (`subflujo_04_en_aprobacion.md`).

### 2.2 Catálogos de Dominio Aplicables
- **Catálogo de Estados SIOM:** Creado, Despachado, En Ruta, En Proceso, Concluido, Cancelado.
- **Códigos de Cierre de Estación:** Hitos operativos de culminación de tendido de fibra, empalmes y pruebas de potencia.
- **Porcentajes de Avance:** Rangos métricos del 0% al 100% calculados sobre el metrado oficial.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta de Estado de Campo y Sincronización
1. **Acceso al Formulario:** El operador selecciona el hito *"En Obra"* en la barra de gestión del Itemplan.
2. **Consulta de Órdenes SIOM:** El sistema recupera el código de orden SIOM asociado y su porcentaje de avance reportado desde la aplicación móvil.
3. **Despliegue de Bitácora:** Se muestran las novedades de campo, evidencias preliminares y marcas de tiempo de las cuadrillas.

### 3.2 Cierre Físico y Transición a Pre-Liquidación
1. **Verificación de Cumplimiento:** El supervisor comprueba que el tendido y conexionado alcancen el 100% y que las pruebas reflectométricas resulten conformes.
2. **Cierre de Orden SIOM:** Se valida el cierre de la orden en el aplicativo de contratistas.
3. **Avance de Ciclo:** El sistema sella la fase física de obra y transfiere el expediente a la estación de Pre-Liquidación.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Secuencia Operativa

```mermaid
sequenceDiagram
    autonumber
    actor Cuadrilla as Jefe de Cuadrilla EECC [91]
    actor Supervisor as Supervisor de Campo [92]
    participant UI as Consola de Gestion (v_gestion_obra)
    participant Ctrl as Controlador SIOM (C_bandeja_siom)
    participant Model as Modelo Obra (m_pqt_consulta)
    participant SIOM as Servicio Externo SIOM
    participant Repositorio as Almacen de Datos Transaccional

    Cuadrilla->>SIOM: Reporta inicio de labores y avances porcentuales
    SIOM-->>Model: Sincroniza estado de avance y evidencias de campo
    Supervisor->>UI: Accede a la estacion En Obra para el Itemplan
    UI->>Ctrl: Solicitar estado de avance fisico y ordenes SIOM
    Ctrl->>Model: Consultar registros de orden SIOM y avance
    Model->>Repositorio: Extraer porcentaje y novedades de campo
    Repositorio-->>Model: Retorna datos de ejecucion
    Model-->>Ctrl: Informacion consolidada
    Ctrl-->>UI: Desplegar grilla de ordenes SIOM y porcentaje
    
    Cuadrilla->>SIOM: Registra culminacion de labores (100% avance)
    SIOM-->>Model: Notifica cierre fisico de orden de trabajo
    Supervisor->>UI: Valida culminacion fisica y confirma cierre en obra
    UI->>Ctrl: Remitir validacion de culminacion fisica
    Ctrl->>Model: Actualizar estado de estacion hacia Pre-Liquidado
    Model->>Repositorio: Registrar avance de ciclo de vida en base de datos
    Repositorio-->>Model: Confirmacion de actualizacion conforme
    Model-->>Ctrl: Notificacion de transicion
    Ctrl-->>UI: Desplegar confirmacion y avanzar barra de gestion
    UI-->>Supervisor: Visualizar obra en estado Pre-Liquidado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles Principales del Formulario
| Control / Identificador DOM | Tipo de Control | Descripción Funcional | Origen de Datos / Validación |
|---|---|---|---|
| `#txtCodigoSIOM` | Campo de Texto | Código unívoco de la orden de trabajo registrada en SIOM | Alfanumérico provisto por la plataforma móvil |
| `#lblPorcentajeAvance` | Etiqueta Informativa | Porcentaje acumulado de ejecución física de la obra | Porcentaje del 0% al 100% |
| `#btnSincronizarSIOM` | Botón Acción | Fuerza la consulta y actualización de estados con SIOM | Disparador de sincronización web service |
| `#btnConfirmarFinObra` | Botón Éxito | Confirma el 100% de ejecución física y avanza a Pre-Liquidado | Disparador de transición de estación |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Intento de cierre físico con avance menor al 100% | `MSG-FIJ-026A` | `INCOMPLETE_PROGRESS` | Supervisión de Campo | Bloquea el cierre y alerta al usuario | "La obra no puede avanzar a Pre-Liquidado sin alcanzar el 100% de avance físico." |
| Orden SIOM no vinculada o inexistente | `MSG-FIJ-026B` | `SIOM_NOT_FOUND` | Gestión SIOM | Bloquea la acción y exige orden válida | "No se encontró una orden de trabajo SIOM activa vinculada al Itemplan." |
| Fallo en la comunicación con servicio SIOM | `MSG-FIJ-026C` | `WS_TIMEOUT` | Soporte Técnico / TI | Notifica incidencia y sugiere reintentar | "No se pudo sincronizar con la plataforma SIOM. Intente nuevamente." |
| Sesión inactiva o credenciales expiradas | `MSG-FIJ-026D` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Integral de Operaciones):** Todo reporte de avance físico, sincronización externa o confirmación de fin de obra debe quedar registrado con fecha, hora y usuario en la bitácora.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al módulo exige validación activa de sesión y posesión del Permiso DB `201` en el árbol de seguridad.
* **RN-FIJ-001 (Consistencia de Estados del Itemplan):** La estación En Obra solo puede ser procesada sobre expedientes que cuenten con aprobación ejecutiva formal concedida.
* **RN-FIJ-010 (Registro de Incidencias y Paradas de Obra):** Toda interrupción en campo imputable a terceros (falta de permisos, oposiciones vecinales) debe registrarse formalmente para paralizar el SLA de ejecución.
* **RN-FIJ-012 (Condición de Pase a Pre-Liquidación):** Es condición indispensable que todas las estaciones de trabajo vinculadas en SIOM se encuentren en estado liquidado o concluido para permitir el paso a la fase contable.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo de Campo y Cierre Físico de Obra [HU-FIJ-026]
* **Propósito Operativo:** Administrar la supervisión física de trabajos de despliegue, la sincronización de novedades con SIOM y la habilitación de la pre-liquidación técnica de obras.
* **Criterios de Entrada:** Selección de la estación En Obra sobre un Itemplan aprobado para campo.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de usuario y permisos en el árbol de seguridad.
  - Sincronizar el porcentaje de ejecución física y estados de órdenes SIOM.
  - Verificar que el avance alcance el 100% de metrado proyectado.
  - Actualizar el estado del Itemplan hacia Pre-Liquidado y asentar la transacción en la bitácora.
* **Resultado y Efecto de Negocio:** Culminación física de la infraestructura en campo y pase a la liquidación financiera y de materiales.
* 📌 *Traza Legacy de Verificación:* Endpoint `/obtFormularioEnObra` en `controllers/cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Estación 6: Pre-Liquidado (`subflujo_06_pre_liquidado.md` / `HU-FIJ-027`):** Recepción de obras culminadas en campo para conformación de la orden de pedido de mano de obra (PO MO).
2. **Gestión de Calidad y Pruebas:** Inicio de fiscalización de enlaces ópticos y protocolos de reflectometría.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Confirmación Exitosa de Culminación Física de Obra (Happy Path)
* **Dado que** un Supervisor de Campo con Permiso DB `201` accede a la estación En Obra de un Itemplan en ejecución,
* **Cuando** verifica que el avance físico reportado alcanza el 100% y confirma el fin de obra,
* **Entonces** el sistema valida los cierres técnicos en SIOM, registra la culminación física y transfiere el Itemplan a la estación Pre-Liquidado.

#### Escenario 2: Bloqueo de Avance por Incompletitud Física
* **Dado que** el avance físico reportado en el sistema se encuentra en 85%,
* **Cuando** el usuario intenta presionar el botón de confirmar fin de obra,
* **Entonces** el sistema cancela la transición y despliega la notificación `"La obra no puede avanzar a Pre-Liquidado sin alcanzar el 100% de avance físico."`.
