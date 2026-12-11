---
id: HU-MAS-007
title: "Especificación Técnica: Opciones Adicionales Móvil y Guardado Global Transaccional"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-007 -- Especificación Técnica: Opciones Adicionales y Guardado Global Atómico

> **Microservicio:** `ms-subproyectos-mas-despliegue`  
> **Integración SAP:** Bandera `flg_posicion_fija_po1` consumida por flujo de emisión de OC  
> **Última Actualización:** 2026-10-07  

---

## 1. Contrato REST OpenAPI

```http
PUT /api/v1/mas/subproyectos/movil/{id}/opciones-adicionales
Content-Type: application/json
Body: {
  "correlativoPep2": "001",
  "posicionFijaPo1": false,
  "sinContrato": false
}
→ 200 OK: SubproyectoMovilDTO actualizado
→ 400 Bad Request: MSG-MAS-ERR-011 (formato PEP 2 inválido)

PUT /api/v1/mas/subproyectos/movil/{id}/guardar-global
Content-Type: application/json
Body: {
  "datos": { ...Tab1DTO... },
  "firmas": { ...Tab2DTO... },
  "opcionesAdicionales": { ...Tab3DTO... }
}
→ 200 OK: Transacción completa exitosa
→ 422: { "tabConError": "Tab1|Tab2|Tab3", "errores": [...] }
```

---

## 2. Modelo Relacional (DDL PostgreSQL)

```sql
ALTER TABLE subproyectos_movil ADD COLUMN IF NOT EXISTS
    correlativo_pep2 CHAR(3) DEFAULT '001'
        CONSTRAINT chk_pep2_formato CHECK (correlativo_pep2 ~ '^[0-9]{3}$'),
    flg_posicion_fija_po1 BOOLEAN DEFAULT FALSE,
    flg_sin_contrato BOOLEAN DEFAULT FALSE;
```

---

## 3. Lógica de Guardado Global Atómico

El endpoint `PUT /api/v1/mas/subproyectos/movil/{id}/guardar-global` coordina:

1. Valida Tab 1 (parámetros técnicos + cupos) — `RN-MAS-001`, `RN-MAS-014`.
2. Valida Tab 2 (firmantes) — `RN-MAS-007`, `RN-MAS-015`.
3. Valida Tab 3 (opciones adicionales) — `RN-MAS-016`, `RN-MAS-017`.
4. Si cualquier validación falla → `422` con `{ tabConError, errores }` y **rollback total**.
5. Si todas pasan → ejecuta UPDATE en una única transacción de base de datos.
6. Registra evento de auditoría delta por cada campo modificado.

---

## 4. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Admin Despliegue
    participant UI as Angular SPA
    participant GW as API Gateway
    participant MS as ms-subproyectos-mas
    participant DB as PostgreSQL Aurora

    Admin->>UI: Completa Tab 3 (PEP 2, PO=1, Sin Contrato) y presiona Guardar Global
    UI->>GW: PUT /api/v1/mas/subproyectos/movil/42/guardar-global
    GW->>MS: Validar scope write
    MS->>MS: Validar Tab 1 (RN-MAS-001, RN-MAS-014)
    MS->>MS: Validar Tab 2 (RN-MAS-007, RN-MAS-015)
    MS->>MS: Validar Tab 3 (RN-MAS-016, RN-MAS-017 regex PEP2)
    alt Alguna validación falla
        MS-->>UI: 422 con tabConError y lista de errores
        UI-->>Admin: Señala pestaña con error
    else Todas válidas
        MS->>DB: BEGIN TRANSACTION
        MS->>DB: UPDATE datos técnicos, cupos, firmas, opciones adicionales
        MS->>DB: INSERT auditoria delta (todos los campos modificados)
        MS->>DB: COMMIT
        DB-->>MS: OK
        MS-->>UI: 200 OK
        UI-->>Admin: MSG-MAS-SUC-005 y actualiza grilla
    end
```

---

## 5. Integración SAP: Bandera `flg_posicion_fija_po1`

Al emitir solicitudes de compra hacia GETEC/SAP, `ms-obras-mas-despliegue` lee `flg_posicion_fija_po1` del subproyecto. Si `TRUE`, sobreescribe el campo `posicion_item` de la solicitud de compra al valor fijo `1` antes de enviar al adaptador SAP, garantizando compatibilidad con esquemas de liquidación consolidada.
