---
flow_id: "FL-FIJ-RT-REG-SALVOCONDUCTO-PQT"
name: "Sub-Flujo de Emisión de Salvoconducto y Desbloqueo Operativo de Obra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/regSalvoconductoPqt"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_plan_obra/C_consulta.php"
  view: "vf_pqt_plan_obra/v_consulta.php"
  model: "mf_pqt_plan_obra/m_pqt_consulta.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-006"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Emisión de Salvo Conducto y Excepción de Reembolso (`/salvoConductoReembolso`)

> **Identificador del Flujo:** `FL-FIJ-RT-SALVO-CONDUCTO-REEMBOLSO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Ruta:** `/salvoConductoReembolso`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar el otorgamiento excepcional de **Salvo Conducto de Reembolso** sobre expedientes de obra de Red Fija desde la consola de Consulta de Obras (`/pqt_consulta`), permitiendo activar una dispensa temporal (`flg_exception_reembolso = 1`) en la tabla maestra `planobra` para exonerar de validaciones previas de comprobantes a proyectos estratégicos o de urgencia operativa, viabilizando el reintegro financiero expedito a la contratista.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Jefe de Despliegue / Administrador Contratos | Analista Financiero / EECC | Soporte TI / Administrador | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Salvo Conducto (`exceptionReembolso`)** | **A / R** | C | I | **S** (Valida sesión y despliega confirmación operativa) |
| **2. Confirmación de Dispensa de Reembolso** | **A / R** | I | I | **S** (Transmite solicitud de asignación de salvo conducto) |
| **3. Persistencia de Bandera en Base de Datos** | I | I | **A** | **S** (Actualiza indicador de excepción en expediente de obra) |
| **4. Re-consulta y Refresco Dinámico de Grilla** | I | I | I | **S** (Recupera datos actualizados y renderiza fila en consola) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Válida:** Usuario con sesión activa y Permiso DB `201` (`Gestion de Obra`).
2. **Itemplan Existente:** Código de obra inmutable de 13 dígitos registrado en `planobra`.
3. **Perfil Jerárquico Autorizado:** Atribución ejecutiva de Jefe de Despliegue o Administrador de Contratos para otorgar dispensas financieras.

### 2.2 Inventario de Base de Datos
| Tipo Operación | Tabla MySQL | Descripción Funcional |
|:---:|---|---|
| **SELECT** | `planobra` | Lectura de estado actual y atributos de obra. |
| **UPDATE** | `planobra` | Actualización de la bandera de excepción de reembolso en la obra. |
| **SELECT** | `subproyecto`, `proyecto`, `zonal`, `central`, `empresacolab`, `estadoplan` | Re-consulta multicriterio en caliente para renderizar la fila actualizada. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Disparo, Confirmación y Mutación Operativa

```mermaid
flowchart TD
    subgraph Fase1["Fase 1: Disparo desde Menú de Acciones"]
        nodo_f1_click["Clic en icono de acción en grilla"] --> nodo_f1_dialog["Desplegar confirmación: ¿Está seguro de otorgar salvo conducto?"]
    end

    subgraph Fase2["Fase 2: Confirmación de Operación"]
        nodo_f1_dialog --> nodo_f2_choice{"¿Usuario confirma?"}
        nodo_f2_choice -- "Cancelar" --> nodo_f2_cancel["Cerrar diálogo sin cambios"]
        nodo_f2_choice -- "Confirmar" --> nodo_f2_send["Transmitir solicitud de excepción de reembolso"]
    end

    subgraph Fase3["Fase 3: Persistencia y Refresco"]
        nodo_f2_send --> nodo_f3_upd["Actualizar indicador de excepción de reembolso en expediente"]
        nodo_f3_upd --> nodo_f3_query["Recuperar expediente actualizado de obra"]
        nodo_f3_query --> nodo_f3_render["Reemplazar fila en grilla de obras y notificar éxito"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Gestor pulsa icono Salvo Conducto Reembolso"] --> nodo_eval_sesion{"¿Sesión activa y usuario autenticado?"}
    
    nodo_eval_sesion -- "No" --> nodo_err_sesion["🔴 Su sesión ha expirado, ingrese nuevamente!!"]
    
    nodo_eval_sesion -- "Sí" --> nodo_confirm_box["Desplegar confirmación modal"]
    nodo_confirm_box --> nodo_user_choice{"¿Usuario confirma el otorgamiento?"}
    
    nodo_user_choice -- "Cancelar" --> nodo_end_cancel["🔴 Operación cancelada"]
    nodo_user_choice -- "Confirmar" --> nodo_envia_peticion["Transmitir solicitud de salvo conducto"]
    
    nodo_envia_peticion --> nodo_eval_params{"¿Parámetros itemplan y flag recibidos?"}
    nodo_eval_params -- "No" --> nodo_err_params["🔴 Hubo un error al recibir los datos"]
    
    nodo_eval_params -- "Sí" --> nodo_registra_dispensa["Actualizar excepción de reembolso en expediente de obra"]
    
    nodo_registra_dispensa --> nodo_eval_bd{"¿Persistencia conforme?"}
    nodo_eval_bd -- "Fallo" --> nodo_err_bd["🔴 Error al actualizar en base de datos"]
    nodo_eval_bd -- "Éxito" --> nodo_recupera_fila["Consultar expediente actualizado de la obra"]
    
    nodo_recupera_fila --> nodo_render_html["Construir estructura actualizada de la fila"]
    nodo_render_html --> nodo_actualiza_grilla["Actualizar fila en grilla y notificar al usuario"]
    nodo_actualiza_grilla --> nodo_end_ok["🟢 Fin: Salvo conducto otorgado conforme"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Jefe de Despliegue [92]
    participant UI as Consola Web de Consulta
    participant BE as Orquestador Backend de Gestión de Obra
    participant DB as Base de Datos

    U->>UI: 1. Clic en icono Salvo Conducto en grilla
    UI->>UI: 2. Despliega confirmación modal
    U->>UI: 3. Confirma otorgamiento
    UI->>BE: 4. Transmitir solicitud de salvo conducto
    BE->>BE: 5. Valida sesión activa y permisos ejecutivos
    BE->>DB: 6. Actualizar indicador flg_exception_reembolso en planobra
    DB-->>BE: 7. Confirmación de persistencia
    BE->>DB: 8. Consultar expediente y relaciones del Itemplan
    DB-->>BE: 9. Atributos actualizados de la obra
    BE-->>UI: 10. Responde confirmación de éxito y estructura de fila
    UI-->>U: 11. Muestra notificación flotante de éxito y refresca la fila en pantalla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Interfaz y Selectores
| Selector / Elemento UI | Tipo de Componente | Etiqueta en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `[onclick*="exceptionReembolso"]` | Icono Acción Grilla | `<i class="zmdi zmdi-fast-forward" title="Salvo conducto reembolso"></i>` | Disparador por fila que pasa el atributo `data-itemplan`. |
| `SweetAlert` | Cuadro de Diálogo | Confirmación de Salvo Conducto | Solicita ratificación explícita del usuario antes de la mutación. |
| `#data-table` | Grilla DataTables | Grilla Maestra de Obras | Recibe la fila re-renderizada en caliente. |

### 5.2 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_pqt_plan_obra/C_consulta.php`
- **Vista Legacy:** `vf_pqt_plan_obra/v_consulta.php`
- **Modelos SQL Legacy:** `mf_pqt_plan_obra/m_pqt_planobra.php`, `mf_pqt_plan_obra/m_pqt_consulta.php`

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Falta código Itemplan** | `MSG-FIJ-008A` | `itemplan == null` | Validación de Parámetros | Bloqueo en servidor | Hubo un error al recibir el itemplan |
| **Falta flag salvoconducto**| `MSG-FIJ-008B` | `flg_exception == null` | Validación de Parámetros | Bloqueo en servidor | Hubo un error al recibir el flag de salvoconducto!! |
| **Sesión expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión ha expirado, ingrese nuevamente!! |
| **Permiso insuficiente** | `MSG-GLO-001` | `Sin permisos ejecutivos` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El otorgamiento del salvo conducto no altera el estado de despliegue del expediente.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La dispensa sólo puede ser concedida por perfiles gerenciales autorizados con sesión activa.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** La bandera se asocia de forma inmutable al código de Itemplan en `planobra`.
* **`RN-FIJ-004` (Excepción de Reembolso Preferencial):** Exonera de la validación previa de comprobantes para que la EECC pueda tramitar la liquidación de gastos de obra de manera expedita.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Otorgamiento de Salvo Conducto y Excepción de Reembolso [HU-FIJ-022]
* **Propósito Operativo:** Proveer la funcionalidad de autorización excepcional y dispensa temporal de comprobantes de reembolso sobre expedientes de obra de Red Fija, actualizando la bandera de excepción de reembolso en la ficha de obra y refrescando la grilla en tiempo real.
* **Criterios de Entrada:** Usuario con perfil Jefe de Despliegue con Permiso DB `201`. Clic en el icono de acción de salvo conducto en la grilla de consulta. Confirmación positiva en el diálogo modal.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Credenciales:** Verifica que el usuario cuente con sesión activa y atributos ejecutivos.
  - **Eje 2: Mutación Transaccional de la Obra:** Actualiza la excepción de reembolso en el expediente maestro de la obra garantizando consistencia transaccional.
  - **Eje 3: Refresco Dinámico sin Recarga:** Consulta el expediente actualizado de la obra y refresca la fila en la grilla del cliente sin recargar la página.
* **Resultado y Efecto de Negocio:** Habilitación expedita de liquidaciones financieras prioritarias, eliminación de cuellos de botella por demoras burocráticas de comprobantes y continuidad operativa de obras críticas.
* 📌 **Traza Legacy de Verificación:** Método `salvoConductoReembolso()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, vista `views/vf_pqt_plan_obra/v_consulta.php` y modelos `models/mf_pqt_plan_obra/m_pqt_planobra.php` y `models/mf_pqt_plan_obra/m_pqt_consulta.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Liquidación y Reembolsos:** Permite aprobar solicitudes de reembolso omitiendo la regla de bloqueo por falta de comprobante municipal.
2. **Auditoría Financiera Interna:** Registra qué usuario concedió la dispensa excepcional y la fecha exacta del evento.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Activación Exitosa de Salvo Conducto de Reembolso
* **Dado que** un Jefe de Despliegue con Permiso DB `201` selecciona el icono de salvo conducto para una obra estratégica,
* **Cuando** confirma la operación en el diálogo modal,
* **Entonces** el sistema persiste la excepción de reembolso en el expediente, notifica `"Se actualizó el itemplan correctamente!!"` y refresca la fila en la grilla.

#### Escenario 2: Bloqueo por Sesión Expirada
* **Dado que** la sesión del usuario expiró mientras navegaba en la consola,
* **Cuando** intenta confirmar la concesión del salvo conducto,
* **Entonces** el backend rechaza la transacción y emite: `"Su sesión ha expirado, ingrese nuevamente!!"`.
