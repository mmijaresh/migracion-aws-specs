---
id: HU-FIJ-006
title: "Gobernanza del Circuito de Firmas Digitales y Parametrización de Aprobación de Contratista"
domain: fija
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-006 — Gobernanza del Circuito de Firmas Digitales y Parametrización de Aprobación de Contratista

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero configurar el circuito de suscripción digital del Acta de Certificación para el subproyecto, definiendo si se exige u omite la firma del Jefe de la contrata (EECC) y asignando los usuarios autorizados para los niveles de Supervisión, Jefatura y Gerencia TDP para adecuar los flujos de certificación al modelo operativo y agilizar la liquidación económica y pago de contratistas sin cuellos de botella.

---

## Sección 2: Especificación Funcional

### Parámetros del Circuito de Firmas (Tab 2)

| Control en Pantalla | Tipo | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Permite firma de jefe EECC** | Switch | **SÍ:** Nivel 1 obligatorio previo a revisión interna.<br>**NO:** Se omite a la contrata y el circuito inicia en Supervisor TDP (`RN-FIJ-024`). |
| **SUPERVISOR** | Multiselect Usuarios | Usuarios autorizados con rol Supervisor de Obra Fija |
| **JEFE TDP** | Multiselect Usuarios | Usuarios autorizados con rol Jefatura TDP |
| **GERENTE** | Multiselect Usuarios | Usuarios autorizados con rol Gerencia de Operaciones TDP |

### Secuencia Jerárquica de Aprobación

| Nivel | Rol Firmante | Condición | Comportamiento |
| :---: | :--- | :--- | :--- |
| 1 | Jefe EECC (Contrata) | Si `Permite firma jefe EECC = SÍ` | Conformidad técnica de liquidación de la contrata |
| 2 | Supervisor TDP | Siempre activo | Validación técnica y de metrados en campo |
| 3 | Jefe TDP | Siempre activo (tras N2) | Aprobación presupuestal y técnica de jefatura |
| 4 | Gerente Operaciones | Siempre activo (tras N3) | Aprobación corporativa final para cierre económico |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-005` | Circuito Universal de Firmas | Estándar de hasta 4 niveles secuenciales para cierre de actas |
| `RN-FIJ-020` | Circuito Secuencial Fija | Ningún nivel superior puede firmar si el nivel previo no suscribió el acta |
| `RN-FIJ-024` | Condicionamiento Firma EECC | Exclusión dinámica del Nivel 1 si el subproyecto opera sin contrata externa |
| `RN-GLO-002` | Control RBAC | Solo usuarios administradores o gestores autorizados pueden configurar firmas |

---

## Sección 4: Mensajería

- `MSG-FIJ-024`: "Configuración de firmas actualizada: Se omite la firma de Jefe EECC para este subproyecto en el Acta de Certificación."
- `MSG-FIJ-ERR-007`: "Debe asignar al menos un usuario firmante para cada nivel corporativo obligatorio (Supervisor, Jefe y Gerente)."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-006 @smoke
Escenario: Configuración exitosa de circuito de firmas con EECC
  Dado que el gestor ingresa al Tab 2 "Firmas" del subproyecto "FTTH LIMA SUR"
  Cuando activa "Permite firma de jefe EECC" y asigna usuarios a Supervisor, Jefe y Gerente
  Y presiona "Guardar"
  Entonces el sistema registra el circuito secuencial de 4 niveles (RN-FIJ-020)

@HU-FIJ-006 @negative
Escenario: Bloqueo de guardado por ausencia de firmante corporativo obligatorio
  Dado que el gestor omite asignar usuarios en el nivel "GERENTE"
  Cuando intenta guardar la configuración
  Entonces el sistema rechaza el guardado emitiendo el mensaje MSG-FIJ-ERR-007
```
