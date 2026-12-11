---
id: HU-FIJ-006
title: "Especificación Funcional: Gobernanza del Circuito de Firmas Digitales"
domain: fija
bounded_context: mantenimiento_subproyectos
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-006 — Especificación Funcional: Gobernanza del Circuito de Firmas Digitales

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Reportes → Mantenimiento → Subproyecto (Fija) → Modal Configuración (Tab 2: Firmas del Sub-Proyecto)

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Configurar el circuito de suscripción electrónica del Acta de Certificación para el subproyecto, definiendo si se exige o se omite la firma del Jefe de la contrata (EECC) y asignando uno o varios usuarios autorizados para los niveles de Supervisión, Jefatura y Gerencia de Operaciones  
**Para** Adecuar los flujos de certificación según el modelo operativo del subproyecto y garantizar la redundancia de firmantes corporativos para agilizar la liquidación económica y pago de contratistas sin cuellos de botella.

---

## 2. Descripción del Requerimiento

### 2.1 Controles de Configuración del Tab 2: "Firmas del Sub-Proyecto"

| Control | Tipo | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Permite firma de jefe EECC** | Switch | Sí | - **SÍ:** Activa Nivel 1 obligatorio para la empresa colaboradora.<br>- **NO:** O酵ite a la contrata; el circuito arranca directamente en Supervisión TDP (`RN-FIJ-024`). |
| **SUPERVISOR** | Selector Múltiple | Sí | Asigna usuarios habilitados con perfil Supervisor TDP |
| **JEFE TDP** | Selector Múltiple | Sí | Asigna usuarios habilitados con perfil Jefatura TDP |
| **GERENTE** | Selector Múltiple | Sí | Asigna usuarios habilitados con perfil Gerencia TDP |

### 2.2 Secuencia Jerárquica Dinámica de Aprobación

| Nivel | Rol Firmante | Condición de Activación | Alcance Operativo |
| :---: | :--- | :--- | :--- |
| **Nivel 1** | Jefe EECC (Contratista) | Solo si `Permite firma jefe EECC = SÍ` | Conformidad técnica de liquidación por la contrata |
| **Nivel 2** | Supervisor TDP | Siempre activo | Validación técnica y revisión de metrados |
| **Nivel 3** | Jefe de Departamento TDP | Siempre activo (tras Nivel 2) | Autorización presupuestaria y visto bueno de jefatura |
| **Nivel 4** | Gerente de Operaciones TDP | Siempre activo (tras Nivel 3) | Aprobación corporativa final y pase a pago |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios administradores o gestores autorizados pueden configurar firmas |
| `RN-GLO-005` | Circuito Universal Jerárquico | Estándar transversal de hasta 4 niveles secuenciales de suscripción |
| `RN-FIJ-020` | Circuito Secuencial Fija | Bloqueo estricto: ningún nivel firma hasta que el nivel anterior concluya |
| `RN-FIJ-024` | Condicionamiento Firma EECC | Exclusión opcional del Nivel 1 para subproyectos sin contrata externa |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-024` | Informativo | "Configuración de firmas actualizada: Se omite la firma de Jefe EECC para este subproyecto en el Acta de Certificación." |
| `MSG-FIJ-ERR-007` | Error | "Debe asignar al menos un usuario firmante para cada nivel corporativo obligatorio (Supervisor, Jefe y Gerente)." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Tab 2: Firmas"]) --> SwitchEECC{"¿Permite firma Jefe EECC?"}
    SwitchEECC -- "SÍ" --> EnableNivel1["Habilita Nivel 1: Jefe EECC obligatorio en actas"]
    SwitchEECC -- "NO" --> DisableNivel1["Omite Nivel 1: flujo arranca en Nivel 2 (RN-FIJ-024)"]
    EnableNivel1 --> AssignUsers["Asigna usuarios en pools de Supervisor, Jefe TDP y Gerente"]
    DisableNivel1 --> AssignUsers
    AssignUsers --> ValidatePools{"¿Al menos 1 usuario en cada nivel corporativo?"}
    ValidatePools -- "No" --> ShowErrMissing["Bloquea guardado: MSG-FIJ-ERR-007"]
    ValidatePools -- "Sí" --> SaveSignatures["Guarda matriz de firmantes del subproyecto"]
    SaveSignatures --> End(["🔴 Circuito de firmas configurado exitosamente"])
    ShowErrMissing --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-006 @smoke
Escenario: Configuración del circuito de firmas con omisión de EECC
  Dado que el gestor desmarca "Permite firma de jefe EECC"
  Y asigna al menos un usuario para Supervisor, Jefe y Gerente
  Cuando guarda los cambios en el Tab 2
  Entonces el sistema actualiza la matriz omitiendo el Nivel 1 (RN-FIJ-024)
  Y muestra el mensaje informativo MSG-FIJ-024

@HU-FIJ-006 @negative
Escenario: Rechazo de guardado por nivel corporativo sin firmantes
  Dado que el gestor deja vacío el selector de "JEFE TDP"
  Cuando presiona "Guardar"
  Entonces el sistema cancela la operación y despliega el mensaje MSG-FIJ-ERR-007
```
