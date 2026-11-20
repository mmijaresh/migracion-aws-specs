---
id: "HU-MAS-074"
code: "HU-MAS-074"
title: "Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 10.00
qa_hours: 4.00
infra_hours: 2.00
total_hours: 24.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-073"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-074"
  - "MSG-MAS-CNF-074"
  - "MSG-MAS-MAR-001"
  - "MSG-MAS-MAR-002"
  - "MSG-MAS-MAR-003"
  - "MSG-MAS-ERR-074"
flow_reference: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-074: Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-074` |
| **Título** | Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas CAPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-MARGEN-PEP` (`02_contexto/flujos/mas_despliegue/administrativo/margen_pep.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 4h QA, 2h Infra = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero CAPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** abrir un diálogo modal interactivo para ingresar o modificar el importe de Margen de Maniobra de un elemento PEP 1 específico, previsualizando el recálculo dinámico del Saldo Proyectado ($\text{Saldo Disponible SAP} + \text{Margen}$) y confirmando su persistencia en la base de datos,  
**Para** flexibilizar de forma gobernada el techo de autorización para obras de capitalización CAPEX ante desviaciones técnicas menores o cotizaciones de emergencia, evitando bloqueos operativos inmediatos en la validación de órdenes de compra (`RN-MAS-010`, `RN-MAS-013`, `RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Denominación Oficial | Enunciado Lógico y Comportamiento Esperado | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Margen de Maniobra aplica exclusivamente a elementos de inversión CAPEX (`pep1_margen`). Queda prohibida su aplicación sobre cuentas operativas OPEX. | Negocio / Bloqueante |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Techo Proyectado | El motor de autorización presupuestal evalúa: $\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen}$. El monto del margen debe ser un valor numérico mayor o igual a cero ($\ge 0$). | Financiero / Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | Al confirmar el nuevo margen, el Saldo Proyectado entra en vigencia de inmediato para el motor de aprobación de cotizaciones y emisión de órdenes de compra. | Consistencia / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Toda modificación en `pep1_margen` registra de forma inmutable la fecha, hora y usuario ejecutor (`id_usuario_modificacion`, `fecha_modificacion`) obtenidos del JWT. | Auditoría / No Bloqueante |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles con scope `mas_despliegue:presupuesto:margen_pep:write` (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`). | Seguridad / Bloqueante |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-074`: *"Margen de maniobra registrado exitosamente para el elemento PEP {pep1}."* (Toast verde de éxito).
* `MSG-MAS-CNF-074`: *"¿Está seguro de asignar un margen de maniobra de S/ {margen} al elemento PEP {pep1}?"* (Diálogo modal de confirmación).
* `MSG-MAS-MAR-001`: *"Su sesión ha caducado, actualizar la página."* (HTTP 401 Unauthorized).
* `MSG-MAS-MAR-002`: *"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."* (HTTP 403 Forbidden).
* `MSG-MAS-MAR-003`: *"Error al registrar el margen de maniobra."* (HTTP 500 Internal Error).
* `MSG-MAS-ERR-074`: *"El monto de margen de maniobra debe ser un valor numérico mayor o igual a cero."* (Alerta de validación reactiva).

---

## 3. Criterios de Aceptación (Gherkin BDD Exhaustivos)

```gherkin
@HU-MAS-074 @smoke @happy_path
Escenario: Asignación exitosa de nuevo margen de maniobra para elemento PEP 1
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:margen_pep:write" está autenticado
  Y abrió el modal "mdlAddMargenPep" para el PEP "P-2026-001" con saldo disponible SAP de S/ 10,000.00
  Cuando ingresa el monto "5000.00" en "txtModalMontoMargen"
  Entonces el sistema calcula reactivamente el saldo proyectado en "S/ 15,000.00" en "lblModalSaldoProyectadoCalculado"
  Cuando presiona el botón "btnGuardarMargenPep" y confirma el diálogo "dlgConfirmarMargenPep"
  Entonces el sistema persiste el nuevo margen en "pep1_margen"
  Y cierra el modal de margen
  Y despliega la notificación toast de éxito "MSG-MAS-SUC-074"
  Y la grilla principal actualiza la columna MARGEN y DISP. PROYECTADO reflejando los nuevos valores

@HU-MAS-074 @happy_path @update
Escenario: Reducción o puesta a cero del margen de maniobra
  Dado que un elemento PEP cuenta con un margen asignado de S/ 8,000.00
  Cuando el analista abre el modal, ingresa "0.00" en el campo de margen y confirma la operación
  Entonces el sistema actualiza el registro fijando el margen en cero
  Y el saldo proyectado queda igualado al saldo disponible en SAP
  Y emite el mensaje oficial de éxito "MSG-MAS-SUC-074"

@HU-MAS-074 @negative @validation
Escenario: Bloqueo por ingreso de monto negativo o texto inválido
  Dado que el analista tiene abierto el modal "mdlAddMargenPep"
  Cuando ingresa un valor negativo "-2500" o caracteres alfabéticos en "txtModalMontoMargen"
  Entonces el formulario marca el campo como inválido
  Y muestra la alerta reactiva "lblErrorMontoInvalido" con el mensaje oficial "MSG-MAS-ERR-074"
  Y el botón "btnGuardarMargenPep" se mantiene deshabilitado

@HU-MAS-074 @alternative @cancel
Escenario: Cancelación voluntaria del ajuste de margen sin persistir
  Dado que el analista modificó el valor de margen en el modal
  Cuando presiona el botón "btnCancelarMargenPep" o la tecla Escape
  Entonces el diálogo se cierra inmediatamente
  Y la base de datos no sufre alteraciones, preservando el margen previo
```

---

## 4. Arquitectura Target y Diseño Técnico de Alto Nivel

### 4.1 Componentes del Ecosistema
* **Frontend:** Modal Angular Material (`MatDialogModule`) reactivo, formulario con `FormBuilder` y Signals para recálculo instantáneo de $\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen}$.
* **Backend:** Microservicio `ms-obras-mas-despliegue` (Spring Boot 3.3.x, Java 21 LTS), controlador REST con método `@PutMapping("/margen-pep/{pep1}/margen")`, servicio de dominio con `@Transactional` y persistencia JPA sobre `presupuesto.pep1_margen`.
* **Base de Datos:** PostgreSQL Aurora Serverless v2 con constraint check `margen >= 0`.

### 4.2 Contrato RESTful OpenAPI 3.0
* `PUT /api/v1/mas-despliegue/presupuesto/margen-pep/{pep1}/margen`:
  * **Path Variable:** `pep1` (String, obligatorio).
  * **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
  * **Request Body:**
    ```json
    {
      "margen": 15000.00
    }
    ```
  * **Respuesta 200 OK:** `SaldoMargenPepResponseDTO` con los valores actualizados y nuevo saldo proyectado.
  * **Respuestas de Error:** 400 Bad Request / 422 Unprocessable Entity (`MSG-MAS-ERR-074`), 401 Unauthorized (`MSG-MAS-MAR-001`), 403 Forbidden (`MSG-MAS-MAR-002`), 404 Not Found.

---

## 5. Diagramas de Proceso y Secuencia (Mermaid Nativo)

### 5.1 Flujo Operativo de Asignación y Recálculo de Margen

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo e Inicialización del Modal"]
        start_node(["🟢 Inicio: Clic en icnAccionAsignarMargen"]) --> check_auth{"❓ ¿Scope de Escritura?"}
        check_auth -- "No" --> err_auth["🔴 Error MSG-MAS-MAR-002"]
        check_auth -- "Sí" --> open_modal["📋 Cargar mdlAddMargenPep"]
        open_modal --> display_info["Exhibir PEP1 y Saldo Disponible SAP"]
    end

    subgraph S2 ["2. Captura y Recálculo Reactivo"]
        display_info --> input_val["📝 Digitar Monto de Margen en txtModalMontoMargen"]
        input_val --> validate_num{"❓ ¿Es Numérico y >= 0?"}
        validate_num -- "No" --> show_err["⚠️ Mostrar MSG-MAS-ERR-074 y Deshabilitar Guardar"]
        show_err --> input_val
        validate_num -- "Sí" --> calc_proj["🧮 Calcular: Saldo Proyectado = Disponible SAP + Margen"]
        calc_proj --> update_label["Actualizar lblModalSaldoProyectadoCalculado"]
    end

    subgraph S3 ["3. Confirmación y Persistencia"]
        update_label --> click_save["👆 Clic en btnGuardarMargenPep"]
        click_save --> confirm_dlg{"❓ ¿Confirma en dlgConfirmarMargenPep?"}
        confirm_dlg -- "Cancelar" --> close_modal["Cerrar Modal sin Guardar"]
        confirm_dlg -- "Aceptar" --> send_put["🚀 PUT /margen-pep/{pep1}/margen"]
        send_put --> persist_db["⚙️ Actualizar presupuesto.pep1_margen"]
        persist_db --> toast_success["✅ Toast MSG-MAS-SUC-074"]
        toast_success --> refresh_parent["🔄 Refrescar Grilla Principal HU-MAS-073"]
    end

    refresh_parent --> end_node(["🔴 Fin: Margen Actualizado"])
    close_modal --> end_node
```

### 5.2 Secuencia E2E: Asignación y Actualización Atómica de Margen de Maniobra

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Modal Angular (mdlAddMargenPep)
    participant Gateway as AWS API Gateway / Envoy
    participant MS as ms-obras-mas-despliegue
    participant DB as PostgreSQL Aurora (presupuesto)

    Operador->>UI: 1. Abre modal, escribe nuevo margen="15000.00"
    UI->>UI: 2. Recálculo en tiempo real: Saldo Proyectado = Disponible SAP + 15000.00
    Operador->>UI: 3. Presiona "Guardar" y confirma en diálogo modal
    UI->>Gateway: 4. PUT /api/v1/mas-despliegue/presupuesto/margen-pep/P-2026-001/margen + JWT
    Gateway->>Gateway: 5. Valida token y scope "mas_despliegue:presupuesto:margen_pep:write"
    Gateway->>MS: 6. Enruta solicitud a controlador REST
    MS->>DB: 7. UPDATE presupuesto.pep1_margen SET margen = 15000.00, fecha_modificacion = NOW(), id_usuario_modificacion = :user WHERE pep1 = 'P-2026-001'
    DB-->>MS: 8. Filas actualizadas = 1 (Commit)
    MS->>DB: 9. Consulta saldos consolidados actualizados
    DB-->>MS: 10. Dataset consolidado con nuevo saldo proyectado
    MS-->>Gateway: 11. HTTP 200 OK + SaldoMargenPepResponseDTO
    Gateway-->>UI: 12. HTTP 200 OK
    UI->>UI: 13. Cierra modal y emite toast MSG-MAS-SUC-074
    UI->>Operador: 14. Grilla principal actualizada con nuevo margen y semáforo recalculado
```

