---
id: HU-FIJ-004
title: "Motor de Banderas de Automatización Operativa, Imputación Contable y Excepciones de Red"
domain: fija
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-013
  - RN-FIJ-014
  - RN-FIJ-015
  - RN-FIJ-026
  - RN-FIJ-029
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-004 — Motor de Banderas de Automatización Operativa, Imputación Contable y Excepciones de Red

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero configurar el motor de 6 banderas de automatización del subproyecto (aprobación automática de vales de reserva de materiales, adjudicación automática de contratas, modalidad paquetizada, tipificación contable OPEX vs CAPEX, procesamiento desatendido de órdenes de compra mediante robots RPA y obligatoriedad o excepción de validación técnica en SIROPE) para orquestar de forma dinámica el nivel de automatización e intervención humana en el ciclo de vida de las obras, agilizando los tiempos de respuesta y garantizando la correcta imputación contable y validación de red.

---

## Sección 2: Especificación Funcional

### Matriz de Banderas de Automatización

| Bandera | Control UI | Efecto en Estado Activo | Efecto en Estado Inactivo |
| :--- | :--- | :--- | :--- |
| **Aprobación VR Automática** | Switch | Aprobación automática de Vale de Reserva de materiales | Exige aprobación manual de gestor en almacén |
| **Adjudicación Automática** | Switch | Asignación desatendida de EECC según matriz zonal | Requiere selección manual de contratista |
| **¿Paquetizado?** | Switch | Habilita gestión de obras paquetizadas | Opera bajo modalidad de obra unitaria estándar |
| **¿OPEX? (Imputación)** | Switch | Modalidad OPEX: exige Combinatoria presupuestal | Modalidad CAPEX: exige Código PEP corporativo |
| **Robot OC** | Switch | Solicitudes de OC tramitadas vía RPA desatendido | Tramitación manual en módulo de abastecimiento |
| **Validación SIROPE** | Switch | Exige certificación de potencia y enlace (Estados 3 y 4) | Excepción técnica (bypass) para liquidar sin SIROPE |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-FIJ-013` | Validación SIROPE | Si está activa, no permite liquidar obra sin certificación de Estados 3 y 4 |
| `RN-FIJ-014` | Despacho Inmediato | Aprobación VR automática permite retiro expedito de materiales |
| `RN-FIJ-015` | Consistencia Contable | Rige la obligatoriedad de estructura PEP (CAPEX) o Combinatoria (OPEX) |
| `RN-FIJ-026` | Orquestación de Banderas | Las 6 banderas condicionan de forma síncrona los flujos automáticos |
| `RN-FIJ-029` | Excepción SIROPE | Bypass autorizado de validación de potencia óptica |

---

## Sección 4: Mensajería

- `MSG-FIJ-026`: "Banderas de automatización actualizadas. El comportamiento de VR, Robot OC y adjudicación ha sido reconfigurado."
- `MSG-FIJ-029`: "Excepción SIROPE actualizada para el subproyecto {subproyecto_id}."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-004 @smoke
Escenario: Configuración de procesamiento desatendido por Robot OC
  Dado que el gestor edita las banderas operativas del subproyecto "FTTH MASIVO LIMA"
  Cuando activa el switch "Robot OC" y "Aprobación VR Automática"
  Y guarda los cambios
  Entonces el sistema procesa de forma automática los vales de reserva y las órdenes de compra vía RPA (RN-FIJ-026)

@HU-FIJ-004 @happy_path
Escenario: Excepción técnica de validación SIROPE
  Dado que el gestor desactiva el switch "Validación SIROPE"
  Cuando una obra de este subproyecto alcanza la fase de liquidación
  Entonces el sistema permite finalizar la obra sin exigir validación de estados ópticos 3 y 4 (RN-FIJ-029)
```
