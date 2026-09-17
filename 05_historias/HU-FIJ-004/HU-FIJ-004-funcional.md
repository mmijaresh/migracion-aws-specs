---
id: HU-FIJ-004
title: "Especificación Funcional: Motor de Banderas de Automatización Operativa y Reglas de Negocio"
domain: fija
bounded_context: mantenimiento_subproyectos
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

# HU-FIJ-004 — Especificación Funcional: Motor de Banderas de Automatización Operativa y Reglas de Negocio

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Reportes → Mantenimiento → Subproyecto (Fija) → Modal Configuración (Sección: Banderas de Automatización)

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Administrador de Red Fija  
**Quiero** Configurar el conjunto de 6 banderas de automatización del subproyecto (aprobación automática de vales de reserva de materiales, adjudicación automática de contratas, modalidad de obras paquetizadas, tipificación contable OPEX vs CAPEX, procesamiento desatendido de órdenes de compra mediante robots RPA y obligatoriedad o excepción de validación técnica en SIROPE)  
**Para** Orquestar de forma dinámica el nivel de automatización e intervención humana en el ciclo de vida de las obras, agilizando los tiempos de respuesta y garantizando la correcta imputación contable y validación de red.

---

## 2. Descripción del Requerimiento

### 2.1 Catálogo de Banderas Operativas

| Bandera | Control en Pantalla | Efecto Activo (SÍ) | Efecto Inactivo (NO) |
| :--- | :--- | :--- | :--- |
| **Aprobación VR Automática** | Switch / Checkbox | Aprueba automáticamente vales de reserva sin requerir visto bueno manual de almacén (`RN-FIJ-014`) | Requiere autorización manual de gestor en almacén |
| **Adjudicación Automática** | Switch / Checkbox | Asigna desatendidamente la contratista según disponibilidad y capacidad zonal | Requiere selección manual de EECC al formalizar la obra |
| **¿Paquetizado?** | Switch / Checkbox | Habilita gestión de obras por paquetes masivos | Manejo estándar por obra unitaria individual |
| **¿OPEX? (Tipo Imputación)** | Switch / Checkbox | Modalidad Gasto Operativo (OPEX): exige Combinatoria presupuestal (`RN-FIJ-015`) | Modalidad Inversión (CAPEX): exige Código PEP corporativo |
| **Robot OC** | Switch / Checkbox | Solicitudes y modificaciones de órdenes de compra son atendidas por RPA desatendido | Atención manual en módulo de compras |
| **Validación SIROPE** | Switch / Checkbox | Exige validación obligatoria de enlace y potencia óptica en Estados 3 y 4 (`RN-FIJ-013`) | Aplica excepción técnica (bypass) permitiendo liquidar sin consultar SIROPE (`RN-FIJ-029`) |

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Solo usuarios autenticados con rol de administración de red fija |
| `RN-FIJ-013` | Validación SIROPE | Si la bandera está activa, la obra no puede pasar a terminado sin certificación óptica |
| `RN-FIJ-014` | Despacho Inmediato | Aprobación automática de materiales para obras críticas o de emergencia |
| `RN-FIJ-015` | Consistencia Contable | Controla si la obra exige estructura PEP o Combinatoria según OPEX/CAPEX |
| `RN-FIJ-026` | Orquestación de Banderas | Las 6 banderas coordinan las transiciones automáticas en el ciclo de vida de la obra |
| `RN-FIJ-029` | Excepción SIROPE | Bypass autorizado que exime de consulta a SIROPE para liquidación |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-026` | Alerta | "Banderas de automatización actualizadas. El comportamiento de VR, Robot OC y adjudicación ha sido reconfigurado." |
| `MSG-FIJ-029` | Informativo | "Excepción SIROPE actualizada para el subproyecto {subproyecto_id}." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a Banderas de Automatización"]) --> ToggleSwitches["Configura switches: Aprobación VR, Adjudicación, Paquetizado, OPEX, Robot OC, SIROPE"]
    ToggleSwitches --> ValidateOpex{"¿Bandera OPEX activa?"}
    ValidateOpex -- "SÍ" --> SetOpexMode["Exige Combinatoria presupuestal en creación de obras (RN-FIJ-015)"]
    ValidateOpex -- "NO" --> SetCapexMode["Exige Código PEP corporativo (RN-FIJ-015)"]
    SetOpexMode --> ValidateSirope{"¿Validación SIROPE activa?"}
    SetCapexMode --> ValidateSirope
    ValidateSirope -- "SÍ" --> RequireSirope["Exige certificación óptica de Estados 3 y 4 (RN-FIJ-013)"]
    ValidateSirope -- "NO" --> BypassSirope["Aplica excepción técnica bypass (RN-FIJ-029)"]
    RequireSirope --> SaveFlags["Guarda configuración operativa"]
    BypassSirope --> SaveFlags
    SaveFlags --> ShowSuccess["Emite mensaje MSG-FIJ-026"]
    ShowSuccess --> End(["🔴 Automatización configurada"])
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-004 @smoke
Escenario: Configuración de automatización integral de órdenes y materiales
  Dado que el gestor edita el subproyecto "MANTENIMIENTO FO METROPOLITANA"
  Cuando activa "Aprobación VR Automática", "Adjudicación Automática" y "Robot OC"
  Y presiona "Guardar"
  Entonces el sistema actualiza el motor de automatización emitiendo MSG-FIJ-026 (RN-FIJ-026)
  Y las nuevas obras creadas bajo este subproyecto asignan contrata y despachan materiales de forma desatendida

@HU-FIJ-004 @validation
Escenario: Excepción de validación óptica en SIROPE
  Dado que el gestor desactiva el interruptor "Validación SIROPE"
  Cuando una obra de este subproyecto se envía a liquidación
  Entonces el sistema permite certificar y liquidar la obra sin consultar estados ópticos en SIROPE (RN-FIJ-029)
```
