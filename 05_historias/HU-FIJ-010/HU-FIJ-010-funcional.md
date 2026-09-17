---
id: HU-FIJ-010
title: "Especificación Funcional: Padrón de Firmantes EECC con Segmentación por Ámbitos"
domain: fija
bounded_context: padron_firmantes_eecc
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
  - RN-FIJ-033
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-010 — Especificación Funcional: Padrón de Firmantes EECC con Segmentación por Ámbitos

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Mantenimiento de Proyectos → Tab "FIRMA EECC"

---

## 1. Declaración de la Historia

**Como** Administrador de Seguridad / Gestor Integratel de Red Fija  
**Quiero** Gestionar el padrón oficial de usuarios firmantes de empresas colaboradoras (EECC) mediante una tabla con capacidad de edición directa en fila (inline), asignando tipo de planta (Externa/Interna), estado operativo y ámbitos específicos de firma (Despliegue, Operaciones, Calidad Red)  
**Para** Autorizar y gobernar con precisión qué personas de las contratas tienen facultad legal para suscribir digitalmente las Actas de Certificación según la tipología operativa de la obra.

---

## 2. Descripción del Requerimiento

### 2.1 Grilla con Edición Inline
La grilla permite edición directa sobre la fila sin necesidad de abrir ventanas modales flotantes:

| Columna | Modo Lectura | Modo Edición Inline | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **#** | Ordinal | Ordinal | Secuencial de registro |
| **RESPONSABLE** | Texto | Texto | Nombre y apellido del firmante |
| **USUARIO** | Texto / Badge | Texto | Login de acceso corporativo |
| **EECC** | Texto | Selector Dropdown | Razón social: `COBRA`, `COMFICA`, `DOMINION`, `ERICSSON`, `HF TELECOM`, `HUAWEI`, `INDRA`, `LARI`, `LITEYCA` |
| **TIPO PLANTA** | Badge | Selector Dropdown | `PLANTA EXTERNA` / `PLANTA INTERNA` |
| **DESPLIEGUE** | Icono Check / Guion | Checkbox interactivo | Firma autorizada para obras de repliegue, infraestructura y ampliación |
| **OPERACIONES** | Icono Check / Guion | Checkbox interactivo | Firma autorizada para mantenimiento correctivo/preventivo y O&M |
| **CALIDAD RED** | Icono Check / Guion | Checkbox interactivo | Firma autorizada para aseguramiento y monitoreo de enlace |
| **ESTADO** | Badge | Dropdown | `ACTIVO` / `INACTIVO` |
| **ACCION** | Botón Lápiz | Botones Guardar / Cancelar | Dispara persistencia o descarta cambios en fila |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios administradores de seguridad o gestores de red fija |
| `RN-GLO-005` | Circuito Universal de Firmas | Estándar de 4 niveles para la suscripción formal de actas de obra |
| `RN-FIJ-020` | Circuito Secuencial Fija | La firma del responsable EECC es el Nivel 1 del circuito cuando está configurada |
| `RN-FIJ-024` | Condicionamiento Contrata | El firmante debe pertenecer a la contrata asignada formalmente a la obra |
| `RN-FIJ-033` | Segmentación por Ámbitos | Todo firmante en estado ACTIVO debe contar con al menos un ámbito seleccionado |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-033` | Éxito | "Permisos y ámbitos del firmante EECC {usuario} actualizados correctamente." |
| `MSG-FIJ-ERR-010` | Error | "Debe seleccionar al menos un ámbito operativo (Despliegue, Operaciones o Calidad Red) para mantener al firmante en estado ACTIVO." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Administrador accede a pestaña FIRMA EECC"]) --> LocateRow["Localiza al firmante en la grilla y pulsa icono Lápiz"]
    LocateRow --> UnlockInline["Desbloquea controles interactivos en la fila seleccionada"]
    UnlockInline --> EditFields["Modifica EECC, Tipo Planta, Ámbitos (Despliegue/Ops/Calidad) o Estado"]
    EditFields --> CheckSave{"¿Presiona Guardar?"}
    CheckSave -- "Cancelar" --> RevertRow["Restaura valores anteriores en la fila"]
    CheckSave -- "Guardar" --> ValidateActiveScope{"¿Estado ACTIVO y al menos 1 ámbito marcado?"}
    ValidateActiveScope -- "No" --> ShowErrScope["Bloquea guardado: MSG-FIJ-ERR-010 (RN-FIJ-033)"]
    ValidateActiveScope -- "Sí" --> PersistRow["Persiste cambios inline y emite MSG-FIJ-033"]
    PersistRow --> LockInline["Bloquea fila y muestra valores en modo lectura"]
    LockInline --> End(["🔴 Padrón de firmantes actualizado"])
    RevertRow --> End
    ShowErrScope --> End
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-010 @smoke @happy_path
Escenario: Edición inline exitosa de firmante de contrata
  Dado que el administrador activa la edición inline de un firmante de "DOMINION"
  Cuando selecciona Tipo Planta "PLANTA EXTERNA", marca "Despliegue" y "Calidad Red"
  Y presiona el botón Guardar de la fila
  Entonces el sistema valida los ámbitos y persiste los cambios de inmediato (RN-FIJ-033)
  Y muestra el mensaje de confirmación MSG-FIJ-033

@HU-FIJ-010 @negative
Escenario: Bloqueo de firmante activo sin ámbito operativo
  Dado un firmante en estado "ACTIVO" en modo edición inline
  Cuando el usuario desmarca las tres casillas de ámbitos (Despliegue, Operaciones, Calidad Red)
  Y presiona Guardar
  Entonces el sistema rechaza la operación mostrando el mensaje MSG-FIJ-ERR-010
```
