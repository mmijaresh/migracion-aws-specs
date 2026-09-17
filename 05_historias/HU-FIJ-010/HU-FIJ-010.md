---
id: HU-FIJ-010
title: "Gobernanza, Edición Inline y Padrón de Firmantes EECC con Segmentación por Ámbitos"
domain: fija
bounded_context: padron_firmantes_eecc
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-006
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
  - RN-FIJ-033
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-010 — Gobernanza, Edición Inline y Padrón de Firmantes EECC por Ámbitos

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Administrador de Seguridad / Gestor Integratel de Red Fija** quiero gestionar el padrón oficial de usuarios firmantes de empresas colaboradoras (EECC) mediante una tabla con edición inline en fila, asignando tipo de planta (Externa/Interna), estado operativo y ámbitos específicos de firma (Despliegue, Operaciones, Calidad Red) para autorizar con precisión qué personas de las contratas tienen facultad para suscribir digitalmente las Actas de Certificación según la tipología de la obra.

---

## Sección 2: Especificación Funcional

### Grilla con Edición Inline

| Columna | Modo Lectura | Modo Edición Inline | Regla |
| :--- | :--- | :--- | :--- |
| **# / Responsable / Usuario** | Texto estático | Texto estático | Datos de identidad corporativa |
| **EECC** | Texto | Selector Dropdown (COBRA, COMFICA, DOMINION, ERICSSON, etc.) | Empresa colaboradora |
| **Tipo Planta** | Badge | Dropdown: `PLANTA EXTERNA` / `PLANTA INTERNA` | Tipología de red |
| **Despliegue** | Icono Check / Guion | Checkbox interactivo | Habilita obras de despliegue y modernización |
| **Operaciones** | Icono Check / Guion | Checkbox interactivo | Habilita obras de mantenimiento y O&M |
| **Calidad Red** | Icono Check / Guion | Checkbox interactivo | Habilita aseguramiento y calidad |
| **Estado** | Badge (Verde/Gris) | Dropdown: `ACTIVO` / `INACTIVO` | Estado del firmante |
| **Acción** | Botón Lápiz (Editar) | Botones **Guardar** (Check) / **Cancelar** (Cruz) | Confirma o descarta cambios inline |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo administradores de seguridad o gestores de red fija autorizados |
| `RN-FIJ-020` | Circuito Secuencial Fija | La firma del responsable EECC constituye el Nivel 1 del circuito cuando está habilitado |
| `RN-FIJ-024` | Condicionamiento Firma EECC | El firmante debe pertenecer a la contrata asignada formalmente a la obra |
| `RN-FIJ-033` | Segmentación por Ámbitos | Todo firmante en estado ACTIVO debe tener al menos un ámbito operativo habilitado |

---

## Sección 4: Mensajería

- `MSG-FIJ-033`: "Permisos y ámbitos del firmante EECC {usuario} actualizados correctamente."
- `MSG-FIJ-ERR-010`: "Debe seleccionar al menos un ámbito operativo (Despliegue, Operaciones o Calidad Red) para mantener al firmante en estado ACTIVO."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-010 @smoke @happy_path
Escenario: Edición inline exitosa de ámbitos de firma
  Dado que el administrador activa la edición inline de un firmante de "COBRA"
  Cuando marca las casillas "Despliegue" y "Operaciones" manteniendo estado "ACTIVO"
  Y presiona el botón Guardar de la fila
  Entonces el sistema persiste los permisos de inmediato emitiendo MSG-FIJ-033 (RN-FIJ-033)

@HU-FIJ-010 @negative
Escenario: Rechazo de firmante activo sin ámbitos seleccionados
  Dado un firmante en estado "ACTIVO" en edición inline
  Cuando el administrador desmarca Despliegue, Operaciones y Calidad Red
  Y presiona Guardar
  Entonces el sistema interrumpe la acción emitiendo el mensaje MSG-FIJ-ERR-010
```
